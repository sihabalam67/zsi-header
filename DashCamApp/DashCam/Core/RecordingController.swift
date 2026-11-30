import AVFoundation
import SwiftUI
import UIKit
import CoreLocation
import AudioToolbox

enum RecState { case stopped, recording, paused }

/// The brain of the app: starts/stops everything and keeps recording going
/// until the driver presses Pause or Stop.
@MainActor
final class RecordingController: ObservableObject {
    static let shared = RecordingController()

    @Published private(set) var state: RecState = .stopped
    @Published private(set) var dualActive = false
    @Published private(set) var cameraReady = false
    @Published private(set) var inBackground = false
    @Published private(set) var speedText = "--"
    @Published private(set) var elapsedText = "00:00"
    @Published private(set) var thermalWarning: String?
    @Published private(set) var permissionProblem: String?
    @Published var banner: String?
    @Published var showCrashAlert = false
    @Published var swapPreviews = false
    @Published private(set) var dimmed = false
    @Published private(set) var lastImpactG: Double = 0

    let engine = CameraEngine()
    private let audioRecorder = BackgroundAudioRecorder()
    private let location = LocationService()
    private let motion = MotionService()
    private let trip = TripLogger()

    private var settings: AppSettings { AppSettings.shared }
    private var store: ClipStore { ClipStore.shared }

    private var prepareTask: Task<Bool, Never>?
    private var needsReconfigure = false
    private var recordingStart: Date?
    private var eventWindows: [ClosedRange<Date>] = []
    private var lastSpeedWarning = Date.distantPast
    private var lastWatchdogSchedule = Date.distantPast
    private var lastRestartAttempt = Date.distantPast
    private var hudTimer: Timer?
    private var bannerTask: Task<Void, Never>?
    private var savedBrightness: CGFloat = 0.5
    private var frontPausedForHeat = false
    private var tokens: [NSObjectProtocol] = []

    private let wantRecordingKey = "wantRecording"
    private let timeFormatter: DateFormatter = {
        let f = DateFormatter()
        f.dateFormat = "yyyy-MM-dd  HH:mm:ss"
        return f
    }()

    init() {
        engine.urlProvider = { kind, date in ClipStore.makeURL(kind: kind, start: date) }
        engine.onSegmentFinished = { [weak self] url, kind, start, duration in
            self?.segmentFinished(url: url, kind: kind, start: start, duration: duration)
        }
        engine.onError = { [weak self] message in self?.flash(message) }

        audioRecorder.urlProvider = { date in ClipStore.makeURL(kind: .audio, start: date) }
        audioRecorder.onFinished = { [weak self] url, start, duration in
            DispatchQueue.main.async {
                self?.segmentFinished(url: url, kind: .audio, start: start, duration: duration)
            }
        }

        location.onUpdate = { [weak self] loc in
            DispatchQueue.main.async { self?.locationUpdated(loc) }
        }
        motion.onImpact = { [weak self] g in
            DispatchQueue.main.async { self?.impactDetected(g) }
        }
        observeSystem()
        startHUD()
    }

    // MARK: Lifecycle

    func appLaunched() {
        Notifier.requestPermission()
        if UserDefaults.standard.bool(forKey: wantRecordingKey) && settings.autoResume {
            start()
            flash("Recording resumed automatically")
        } else {
            Task { _ = await prepareCamera() }
        }
    }

    func scenePhaseChanged(_ phase: ScenePhase) {
        switch phase {
        case .background:
            inBackground = true
            if state == .recording {
                // iPhone pauses the camera now. Close the video file and keep sound, GPS and crash detection going.
                engine.finishCurrentSegment()
                if settings.backgroundAudio { audioRecorder.start(segmentDuration: settings.segmentSeconds) }
            }
        case .active:
            let wasInBackground = inBackground
            inBackground = false
            audioRecorder.stop()
            if cameraReady { engine.startRunning() }
            if wasInBackground && state == .recording { flash("Video recording resumed") }
        default:
            break
        }
    }

    // MARK: Camera setup

    private func ensurePermissions() async -> (video: Bool, audio: Bool) {
        let video = await AVCaptureDevice.requestAccess(for: .video)
        var audio = false
        if settings.recordAudio || settings.backgroundAudio {
            audio = await AVCaptureDevice.requestAccess(for: .audio)
        }
        location.requestPermission()
        return (video, audio)
    }

    @discardableResult
    func prepareCamera() async -> Bool {
        if needsReconfigure, state != .recording {
            needsReconfigure = false
            prepareTask = nil
            cameraReady = false
        }
        if let task = prepareTask { return await task.value }
        let task = Task { @MainActor () -> Bool in
            let granted = await self.ensurePermissions()
            guard granted.video else {
                self.permissionProblem = "Camera access is off. Turn it on in Settings › DashCam."
                return false
            }
            self.permissionProblem = nil
            self.configureAudioSession()
            let config = CameraConfig(wantDual: self.settings.dualCamera, quality: self.settings.quality,
                                      recordAudio: self.settings.recordAudio && granted.audio)
            let result: (Bool, String?) = await withCheckedContinuation { cont in
                self.engine.configure(config) { dual, error in cont.resume(returning: (dual, error)) }
            }
            if let error = result.1 {
                self.permissionProblem = error
                return false
            }
            self.dualActive = result.0
            self.cameraReady = true
            self.engine.startRunning()
            return true
        }
        prepareTask = task
        let ok = await task.value
        if !ok { prepareTask = nil }
        return ok
    }

    /// Camera options changed in Settings. Applied now if idle, otherwise at the next start.
    func cameraSettingsChanged() {
        needsReconfigure = true
        if state != .recording {
            Task { await prepareCamera() }
        } else {
            flash("New camera settings apply after you stop or pause")
        }
    }

    private func configureAudioSession() {
        let session = AVAudioSession.sharedInstance()
        do {
            // Mix with others so Uber's voice directions and YouTube keep playing.
            try session.setCategory(.playAndRecord, mode: .default,
                                    options: [.mixWithOthers, .defaultToSpeaker, .allowBluetoothA2DP])
            try session.setActive(true)
        } catch {
            flash("Audio setup problem: \(error.localizedDescription)")
        }
    }

    // MARK: Controls

    func start() {
        guard state != .recording else { return }
        Task {
            guard await prepareCamera() else { return }
            beginRecording()
        }
    }

    private func beginRecording() {
        guard state != .recording else { return }
        UserDefaults.standard.set(true, forKey: wantRecordingKey)
        state = .recording
        recordingStart = Date()
        frontPausedForHeat = false
        engine.startRecording(segmentDuration: settings.segmentSeconds, overlay: settings.overlayEnabled)
        location.start()
        motion.threshold = settings.crashSensitivity.threshold
        motion.start()
        if !trip.isActive { trip.begin(at: Date()) }
        UIApplication.shared.isIdleTimerDisabled = true
        applyThermalState()
        scheduleWatchdog(force: true)
        if inBackground, settings.backgroundAudio {
            audioRecorder.start(segmentDuration: settings.segmentSeconds)
        }
    }

    func pause() {
        guard state == .recording else { return }
        state = .paused
        haltCapture(endTrip: false)
    }

    func stop() {
        guard state != .stopped else { return }
        state = .stopped
        haltCapture(endTrip: true)
        if needsReconfigure { Task { await prepareCamera() } }
    }

    private func haltCapture(endTrip: Bool) {
        UserDefaults.standard.set(false, forKey: wantRecordingKey)
        engine.stopRecording()
        audioRecorder.stop()
        motion.stop()
        recordingStart = nil
        elapsedText = "00:00"
        Notifier.cancel(Notifier.watchdogID)
        UIApplication.shared.isIdleTimerDisabled = false
        if endTrip {
            location.stop()
            speedText = "--"
            if let log = trip.end() {
                store.addFile(log.0, kind: .trip, start: log.1, duration: log.2, locked: false)
            }
        }
    }

    /// Protects the last minute and the next 30 seconds from loop deletion and uploads them.
    func saveClip(reason: String = "Clip saved") {
        let now = Date()
        let window = now.addingTimeInterval(-60)...now.addingTimeInterval(30)
        eventWindows.append(window)
        for clip in store.lockClips(overlapping: window) {
            UploadQueue.shared.enqueue(clip, priority: true)
        }
        UINotificationFeedbackGenerator().notificationOccurred(.success)
        flash("\(reason) — last 60s + next 30s protected")
    }

    func toggleDim() {
        if dimmed {
            UIScreen.main.brightness = savedBrightness
            dimmed = false
        } else {
            savedBrightness = UIScreen.main.brightness
            UIScreen.main.brightness = 0.02
            dimmed = true
        }
    }

    func flash(_ message: String) {
        banner = message
        bannerTask?.cancel()
        bannerTask = Task {
            try? await Task.sleep(nanoseconds: 4_000_000_000)
            if !Task.isCancelled { self.banner = nil }
        }
    }

    // MARK: Events

    private func segmentFinished(url: URL, kind: ClipKind, start: Date, duration: Double) {
        let range = start...start.addingTimeInterval(max(duration, 1))
        let locked = eventWindows.contains { $0.overlaps(range) }
        if let clip = store.addFile(url, kind: kind, start: start, duration: duration, locked: locked) {
            UploadQueue.shared.consider(clip)
        }
        store.enforceLimit(maxBytes: settings.storageLimitBytes)
        let cutoff = Date().addingTimeInterval(-900)
        eventWindows.removeAll { $0.upperBound < cutoff }
    }

    private func impactDetected(_ g: Double) {
        guard state == .recording else { return }
        lastImpactG = g
        saveClip(reason: String(format: "Impact %.1fg detected", g))
        let severe = g >= max(3.0, (settings.crashSensitivity.threshold ?? 3) * 1.5)
        if severe {
            showCrashAlert = true
            Notifier.post("Possible crash detected", "Your clip is saved. Open DashCam if you need to send an SOS.")
            AudioServicesPlayAlertSound(SystemSoundID(1005))
        } else if inBackground {
            Notifier.post("Incident saved", String(format: "A %.1fg jolt was detected. That recording is protected.", g))
        }
    }

    private func locationUpdated(_ loc: CLLocation) {
        if state != .stopped { trip.add(loc) }
        guard loc.speed >= 0 else { speedText = "--"; return }
        let speed = settings.speedUnit.convert(metersPerSecond: loc.speed)
        speedText = String(format: "%.0f", speed)
        if settings.speedLimit > 0, speed > Double(settings.speedLimit), Date().timeIntervalSince(lastSpeedWarning) > 15 {
            lastSpeedWarning = Date()
            AudioServicesPlaySystemSound(SystemSoundID(1057))
            UINotificationFeedbackGenerator().notificationOccurred(.warning)
            if !inBackground { flash("Over \(settings.speedLimit) \(settings.speedUnit.label)") }
        }
    }

    // MARK: HUD, overlay & watchdog (every second)

    private func startHUD() {
        hudTimer = Timer.scheduledTimer(withTimeInterval: 1, repeats: true) { [weak self] _ in
            MainActor.assumeIsolated { self?.tick() }
        }
    }

    private func tick() {
        if let start = recordingStart {
            let s = Int(Date().timeIntervalSince(start))
            elapsedText = s >= 3600 ? String(format: "%d:%02d:%02d", s / 3600, (s / 60) % 60, s % 60)
                                    : String(format: "%02d:%02d", s / 60, s % 60)
        }
        guard state == .recording else { return }

        var first = timeFormatter.string(from: Date())
        if !settings.overlayLabel.isEmpty { first += "  " + settings.overlayLabel }
        var second = ""
        if let loc = location.last {
            if speedText != "--" { second = "\(speedText) \(settings.speedUnit.label)   " }
            second += String(format: "%.5f, %.5f", loc.coordinate.latitude, loc.coordinate.longitude)
        }
        engine.overlay.update(lines: second.isEmpty ? [first] : [first, second])

        scheduleWatchdog(force: false)

        // Camera stalled while we're on screen? Restart it.
        if !inBackground, cameraReady, Date().timeIntervalSince(engine.lastFrameTime) > 5,
           Date().timeIntervalSince(lastRestartAttempt) > 5 {
            lastRestartAttempt = Date()
            engine.startRunning()
        }
    }

    /// Dead-man's switch: if the app is killed, this alert fires and tapping it restarts recording.
    private func scheduleWatchdog(force: Bool) {
        guard force || Date().timeIntervalSince(lastWatchdogSchedule) > 30 else { return }
        lastWatchdogSchedule = Date()
        Notifier.cancel(Notifier.watchdogID)
        Notifier.post("DashCam stopped recording", "iPhone closed DashCam. Tap here to restart recording.",
                      id: Notifier.watchdogID, after: 90)
    }

    // MARK: System events

    private func observeSystem() {
        let center = NotificationCenter.default
        tokens.append(center.addObserver(forName: ProcessInfo.thermalStateDidChangeNotification, object: nil, queue: .main) { [weak self] _ in
            MainActor.assumeIsolated { self?.applyThermalState() }
        })
        tokens.append(center.addObserver(forName: AVAudioSession.interruptionNotification, object: nil, queue: .main) { [weak self] note in
            let typeValue = note.userInfo?[AVAudioSessionInterruptionTypeKey] as? UInt
            MainActor.assumeIsolated {
                guard let self, typeValue == AVAudioSession.InterruptionType.ended.rawValue else { return }
                try? AVAudioSession.sharedInstance().setActive(true)
                self.audioRecorder.resumeIfNeeded()
                if self.cameraReady { self.engine.startRunning() }
            }
        })
        tokens.append(center.addObserver(forName: AVAudioSession.mediaServicesWereResetNotification, object: nil, queue: .main) { [weak self] _ in
            MainActor.assumeIsolated {
                guard let self else { return }
                let wasRecording = self.state == .recording
                self.prepareTask = nil
                self.cameraReady = false
                Task {
                    guard await self.prepareCamera(), wasRecording else { return }
                    self.engine.startRecording(segmentDuration: self.settings.segmentSeconds, overlay: self.settings.overlayEnabled)
                }
            }
        })
        tokens.append(center.addObserver(forName: UIApplication.didReceiveMemoryWarningNotification, object: nil, queue: .main) { [weak self] _ in
            MainActor.assumeIsolated { self?.flash("Phone is low on memory — still recording") }
        })
    }

    private func applyThermalState() {
        switch ProcessInfo.processInfo.thermalState {
        case .nominal, .fair:
            thermalWarning = nil
            engine.setFrameRate(30)
            if frontPausedForHeat {
                frontPausedForHeat = false
                engine.setFrontEnabled(true)
            }
        case .serious:
            thermalWarning = "Phone is hot — frame rate lowered to keep recording"
            engine.setFrameRate(24)
        case .critical:
            thermalWarning = "Phone is very hot — cabin camera paused to keep recording"
            engine.setFrameRate(20)
            if dualActive, !frontPausedForHeat {
                frontPausedForHeat = true
                engine.setFrontEnabled(false)
            }
        @unknown default:
            break
        }
    }

    // MARK: Helpers for the UI

    var currentLocation: CLLocation? { location.last }
}
