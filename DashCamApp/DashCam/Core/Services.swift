import AVFoundation
import CoreLocation
import CoreMotion
import UserNotifications

// MARK: - Background audio

/// iPhone stops the camera when you switch apps. This keeps recording sound (in segments)
/// until you come back, so there is still a record of what happened.
final class BackgroundAudioRecorder: NSObject {
    var urlProvider: ((Date) -> URL)?
    var onFinished: ((URL, Date, Double) -> Void)?

    private var recorder: AVAudioRecorder?
    private var startDate: Date?
    private var timer: Timer?
    private(set) var isActive = false

    func start(segmentDuration: Double) {
        guard !isActive else { return }
        isActive = true
        beginSegment()
        timer = Timer.scheduledTimer(withTimeInterval: segmentDuration, repeats: true) { [weak self] _ in
            self?.finishSegment()
            self?.beginSegment()
        }
    }

    func stop() {
        guard isActive else { return }
        isActive = false
        timer?.invalidate()
        timer = nil
        finishSegment()
    }

    /// After a phone call or Siri, start a fresh file.
    func resumeIfNeeded() {
        guard isActive, recorder?.isRecording != true else { return }
        finishSegment()
        beginSegment()
    }

    private func beginSegment() {
        let date = Date()
        let url = urlProvider?(date) ?? ClipStore.makeURL(kind: .audio, start: date)
        let settings: [String: Any] = [
            AVFormatIDKey: kAudioFormatMPEG4AAC,
            AVSampleRateKey: 44_100,
            AVNumberOfChannelsKey: 1,
            AVEncoderBitRateKey: 64_000,
        ]
        guard let rec = try? AVAudioRecorder(url: url, settings: settings) else { return }
        if rec.record() {
            recorder = rec
            startDate = date
        }
    }

    private func finishSegment() {
        guard let rec = recorder, let start = startDate else { return }
        let duration = rec.currentTime
        rec.stop()
        recorder = nil
        startDate = nil
        onFinished?(rec.url, start, duration)
    }
}

// MARK: - Location

final class LocationService: NSObject, CLLocationManagerDelegate {
    private let manager = CLLocationManager()
    var onUpdate: ((CLLocation) -> Void)?
    private(set) var last: CLLocation?
    private(set) var running = false

    override init() {
        super.init()
        manager.delegate = self
        manager.desiredAccuracy = kCLLocationAccuracyBestForNavigation
        manager.activityType = .automotiveNavigation
        manager.pausesLocationUpdatesAutomatically = false
    }

    func requestPermission() {
        if manager.authorizationStatus == .notDetermined {
            manager.requestWhenInUseAuthorization()
        }
    }

    func start() {
        guard !running else { return }
        running = true
        manager.allowsBackgroundLocationUpdates = true
        manager.showsBackgroundLocationIndicator = true
        manager.startUpdatingLocation()
    }

    func stop() {
        running = false
        manager.stopUpdatingLocation()
        manager.allowsBackgroundLocationUpdates = false
    }

    func locationManager(_ manager: CLLocationManager, didUpdateLocations locations: [CLLocation]) {
        for location in locations where location.horizontalAccuracy >= 0 {
            last = location
            onUpdate?(location)
        }
    }

    func locationManager(_ manager: CLLocationManager, didFailWithError error: Error) {}
}

// MARK: - Route log (GPX)

final class TripLogger {
    private var handle: FileHandle?
    private(set) var url: URL?
    private(set) var startDate: Date?
    private var pointCount = 0
    private let iso = ISO8601DateFormatter()

    var isActive: Bool { handle != nil }

    func begin(at date: Date) {
        guard handle == nil else { return }
        let url = ClipStore.makeURL(kind: .trip, start: date)
        let header = """
        <?xml version="1.0" encoding="UTF-8"?>
        <gpx version="1.0" creator="DashCam" xmlns="http://www.topografix.com/GPX/1/0">
        <trk><name>Drive \(ClipStore.stamp(date))</name><trkseg>

        """
        FileManager.default.createFile(atPath: url.path, contents: header.data(using: .utf8))
        handle = try? FileHandle(forWritingTo: url)
        handle?.seekToEndOfFile()
        self.url = url
        startDate = date
        pointCount = 0
    }

    func add(_ loc: CLLocation) {
        guard let handle else { return }
        let speed = max(0, loc.speed)
        let line = String(format: "<trkpt lat=\"%.6f\" lon=\"%.6f\"><ele>%.1f</ele><time>%@</time><speed>%.2f</speed></trkpt>\n",
                          loc.coordinate.latitude, loc.coordinate.longitude, loc.altitude, iso.string(from: loc.timestamp), speed)
        if let data = line.data(using: .utf8) { handle.write(data) }
        pointCount += 1
    }

    /// Closes the log. Returns the file, its start and length, or nil if nothing was logged.
    func end() -> (URL, Date, Double)? {
        guard let handle, let url, let start = startDate else { return nil }
        handle.write("</trkseg></trk>\n</gpx>\n".data(using: .utf8)!)
        try? handle.close()
        self.handle = nil
        self.url = nil
        self.startDate = nil
        if pointCount == 0 {
            try? FileManager.default.removeItem(at: url)
            return nil
        }
        return (url, start, Date().timeIntervalSince(start))
    }
}

// MARK: - Crash / hard-brake detection

final class MotionService {
    private let manager = CMMotionManager()
    private let queue: OperationQueue = {
        let q = OperationQueue()
        q.maxConcurrentOperationCount = 1
        return q
    }()
    private let lock = NSLock()
    private var _threshold: Double?
    private var lastEvent = Date.distantPast

    /// Called on the main queue with the impact force in g.
    var onImpact: ((Double) -> Void)?

    var threshold: Double? {
        get { lock.lock(); defer { lock.unlock() }; return _threshold }
        set { lock.lock(); _threshold = newValue; lock.unlock() }
    }

    func start() {
        guard manager.isDeviceMotionAvailable, !manager.isDeviceMotionActive else { return }
        manager.deviceMotionUpdateInterval = 1.0 / 50.0
        manager.startDeviceMotionUpdates(to: queue) { [weak self] motion, _ in
            guard let self, let motion, let limit = self.threshold else { return }
            let a = motion.userAcceleration
            let g = (a.x * a.x + a.y * a.y + a.z * a.z).squareRoot()
            let now = Date()
            if g >= limit, now.timeIntervalSince(self.lastEvent) > 10 {
                self.lastEvent = now
                DispatchQueue.main.async { self.onImpact?(g) }
            }
        }
    }

    func stop() {
        manager.stopDeviceMotionUpdates()
    }
}

// MARK: - Notifications

enum Notifier {
    static let watchdogID = "dashcam.watchdog"

    static func requestPermission() {
        UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge]) { _, _ in }
    }

    static func post(_ title: String, _ body: String, id: String = UUID().uuidString, after seconds: TimeInterval? = nil) {
        let content = UNMutableNotificationContent()
        content.title = title
        content.body = body
        content.sound = .default
        let trigger = seconds.map { UNTimeIntervalNotificationTrigger(timeInterval: max(1, $0), repeats: false) }
        UNUserNotificationCenter.current().add(UNNotificationRequest(identifier: id, content: content, trigger: trigger))
    }

    static func cancel(_ id: String) {
        UNUserNotificationCenter.current().removePendingNotificationRequests(withIdentifiers: [id])
    }
}
