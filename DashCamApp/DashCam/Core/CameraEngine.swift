import AVFoundation
import UIKit

struct CameraConfig {
    var wantDual: Bool
    var quality: VideoQuality
    var recordAudio: Bool
    var fps: Int32 = 30
}

/// Runs the cameras. Uses both cameras at once on iPhones that support it (XS / XR and newer),
/// otherwise the back camera only. Records into back-to-back segments for loop recording.
final class CameraEngine: NSObject, AVCaptureVideoDataOutputSampleBufferDelegate, AVCaptureAudioDataOutputSampleBufferDelegate {
    let backPreviewLayer = AVCaptureVideoPreviewLayer()
    let frontPreviewLayer = AVCaptureVideoPreviewLayer()
    let overlay = OverlayRenderer()

    /// Called on the capture queue to pick where a new segment goes.
    var urlProvider: ((ClipKind, Date) -> URL)?
    /// Called on the main queue when a segment file is complete.
    var onSegmentFinished: ((URL, ClipKind, Date, Double) -> Void)?
    /// Called on the main queue for problems worth telling the driver about.
    var onError: ((String) -> Void)?

    private let sessionQueue = DispatchQueue(label: "dashcam.session")
    private let dataQueue = DispatchQueue(label: "dashcam.capture", qos: .userInitiated)

    private var session: AVCaptureSession?
    private var backDevice: AVCaptureDevice?
    private var frontDevice: AVCaptureDevice?
    private var frontInput: AVCaptureDeviceInput?
    private var backOutput: AVCaptureVideoDataOutput?
    private var frontOutput: AVCaptureVideoDataOutput?
    private var audioOutput: AVCaptureAudioDataOutput?
    private var backDataConnection: AVCaptureConnection?
    private var frontDataConnection: AVCaptureConnection?
    private var coordinators: [AVCaptureDevice.RotationCoordinator] = []
    private var observations: [NSKeyValueObservation] = []
    private var notificationTokens: [NSObjectProtocol] = []
    private var fps: Int32 = 30

    // State owned by dataQueue
    private var recording = false
    private var segmentDuration: Double = 180
    private var overlayEnabled = true
    private var withAudio = true
    private var frontEnabled = true
    private var backWriter: SegmentWriter?
    private var frontWriter: SegmentWriter?
    private var splitRequested = false

    private let frameLock = NSLock()
    private var _lastFrameTime = Date.distantPast
    /// When the last camera frame arrived. Used by the watchdog to restart a stalled camera.
    var lastFrameTime: Date {
        frameLock.lock(); defer { frameLock.unlock() }
        return _lastFrameTime
    }

    // MARK: Setup

    /// Builds the capture session. Completion runs on the main queue with whether both cameras are active.
    func configure(_ config: CameraConfig, completion: @escaping (_ dual: Bool, _ error: String?) -> Void) {
        sessionQueue.async {
            self.teardown()
            self.fps = config.fps
            let multi = config.wantDual && AVCaptureMultiCamSession.isMultiCamSupported
            let session: AVCaptureSession = multi ? AVCaptureMultiCamSession() : AVCaptureSession()
            session.automaticallyConfiguresApplicationAudioSession = false
            session.beginConfiguration()
            if !multi {
                let preset: AVCaptureSession.Preset = config.quality == .hd1080 ? .hd1920x1080 : .hd1280x720
                if session.canSetSessionPreset(preset) { session.sessionPreset = preset }
            }

            guard let back = AVCaptureDevice.default(.builtInWideAngleCamera, for: .video, position: .back) else {
                session.commitConfiguration()
                DispatchQueue.main.async { completion(false, "No camera found.") }
                return
            }

            var dual = false
            do {
                let (_, output, conn) = try self.addCamera(back, to: session, preview: self.backPreviewLayer, multi: multi)
                self.backDevice = back
                self.backOutput = output
                self.backDataConnection = conn
                if multi {
                    self.applyFormat(back, maxWidth: config.quality.backMaxWidth)
                }
            } catch {
                session.commitConfiguration()
                DispatchQueue.main.async { completion(false, "Could not start the camera: \(error.localizedDescription)") }
                return
            }

            if multi, let front = AVCaptureDevice.default(.builtInWideAngleCamera, for: .video, position: .front) {
                if let (input, output, conn) = try? self.addCamera(front, to: session, preview: self.frontPreviewLayer, multi: true) {
                    self.frontDevice = front
                    self.frontInput = input
                    self.frontOutput = output
                    self.frontDataConnection = conn
                    self.applyFormat(front, maxWidth: 1280)
                    dual = true
                }
            }

            if config.recordAudio, let mic = AVCaptureDevice.default(for: .audio) {
                self.addMicrophone(mic, to: session)
            }
            session.commitConfiguration()

            // Two cameras can be too much for the chip at high quality: step down, then drop the cabin camera.
            if let mc = session as? AVCaptureMultiCamSession, dual {
                if mc.hardwareCost > 1.0 || mc.systemPressureCost > 1.0 {
                    mc.beginConfiguration()
                    self.applyFormat(back, maxWidth: 1280)
                    if let front = self.frontDevice { self.applyFormat(front, maxWidth: 640) }
                    mc.commitConfiguration()
                }
                if mc.hardwareCost > 1.0 {
                    mc.beginConfiguration()
                    if let input = self.frontInput { mc.removeInput(input) }
                    if let output = self.frontOutput { mc.removeOutput(output) }
                    mc.commitConfiguration()
                    self.frontInput = nil
                    self.frontOutput = nil
                    self.frontDataConnection = nil
                    self.frontDevice = nil
                    dual = false
                }
            }
            if !multi { self.setFrameRate(back, fps: config.fps) }

            self.session = session
            self.observe(session)
            self.dataQueue.async { self.withAudio = config.recordAudio }
            DispatchQueue.main.async { completion(dual, nil) }
        }
    }

    private func addCamera(_ device: AVCaptureDevice, to session: AVCaptureSession, preview: AVCaptureVideoPreviewLayer,
                           multi: Bool) throws -> (AVCaptureDeviceInput, AVCaptureVideoDataOutput, AVCaptureConnection) {
        let input = try AVCaptureDeviceInput(device: device)
        guard session.canAddInput(input) else { throw EngineError.cannotAdd }
        session.addInputWithNoConnections(input)
        guard let port = input.ports(for: .video, sourceDeviceType: device.deviceType, sourceDevicePosition: device.position).first
        else { throw EngineError.cannotAdd }

        let output = AVCaptureVideoDataOutput()
        output.videoSettings = [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA]
        output.alwaysDiscardsLateVideoFrames = true
        output.setSampleBufferDelegate(self, queue: dataQueue)
        guard session.canAddOutput(output) else { throw EngineError.cannotAdd }
        session.addOutputWithNoConnections(output)

        let connection = AVCaptureConnection(inputPorts: [port], output: output)
        guard session.canAddConnection(connection) else { throw EngineError.cannotAdd }
        session.addConnection(connection)
        if device.position == .front, connection.isVideoMirroringSupported {
            connection.automaticallyAdjustsVideoMirroring = false
            connection.isVideoMirrored = false
        }
        if !multi, connection.isVideoStabilizationSupported {
            connection.preferredVideoStabilizationMode = .standard
        }

        preview.setSessionWithNoConnection(session)
        let previewConnection = AVCaptureConnection(inputPort: port, videoPreviewLayer: preview)
        if session.canAddConnection(previewConnection) {
            session.addConnection(previewConnection)
        }

        // Keep the video upright however the phone is mounted.
        let coordinator = AVCaptureDevice.RotationCoordinator(device: device, previewLayer: preview)
        coordinators.append(coordinator)
        applyCaptureAngle(coordinator.videoRotationAngleForHorizonLevelCapture, to: connection)
        let previewAngle = coordinator.videoRotationAngleForHorizonLevelPreview
        DispatchQueue.main.async {
            if let pc = preview.connection, pc.isVideoRotationAngleSupported(previewAngle) { pc.videoRotationAngle = previewAngle }
        }
        observations.append(coordinator.observe(\.videoRotationAngleForHorizonLevelCapture, options: [.new]) { [weak self] c, _ in
            let angle = c.videoRotationAngleForHorizonLevelCapture
            self?.sessionQueue.async { self?.applyCaptureAngle(angle, to: connection) }
        })
        observations.append(coordinator.observe(\.videoRotationAngleForHorizonLevelPreview, options: [.new]) { c, _ in
            let angle = c.videoRotationAngleForHorizonLevelPreview
            DispatchQueue.main.async {
                if let pc = preview.connection, pc.isVideoRotationAngleSupported(angle) { pc.videoRotationAngle = angle }
            }
        })
        return (input, output, connection)
    }

    private func applyCaptureAngle(_ angle: CGFloat, to connection: AVCaptureConnection) {
        if connection.isVideoRotationAngleSupported(angle), connection.videoRotationAngle != angle {
            connection.videoRotationAngle = angle
        }
    }

    private func addMicrophone(_ mic: AVCaptureDevice, to session: AVCaptureSession) {
        guard let input = try? AVCaptureDeviceInput(device: mic), session.canAddInput(input) else { return }
        session.addInputWithNoConnections(input)
        let output = AVCaptureAudioDataOutput()
        output.setSampleBufferDelegate(self, queue: dataQueue)
        guard session.canAddOutput(output) else { session.removeInput(input); return }
        session.addOutputWithNoConnections(output)
        for port in input.ports where port.mediaType == .audio {
            let connection = AVCaptureConnection(inputPorts: [port], output: output)
            if session.canAddConnection(connection) {
                session.addConnection(connection)
                audioOutput = output
                return
            }
        }
        session.removeOutput(output)
        session.removeInput(input)
    }

    private func applyFormat(_ device: AVCaptureDevice, maxWidth: Int32) {
        let wanted = Double(fps)
        let candidates = device.formats.filter { format in
            let dims = CMVideoFormatDescriptionGetDimensions(format.formatDescription)
            return format.isMultiCamSupported && dims.width <= maxWidth
                && format.videoSupportedFrameRateRanges.contains { $0.maxFrameRate >= wanted }
        }
        guard let best = candidates.max(by: {
            CMVideoFormatDescriptionGetDimensions($0.formatDescription).width <
                CMVideoFormatDescriptionGetDimensions($1.formatDescription).width
        }) else { return }
        do {
            try device.lockForConfiguration()
            device.activeFormat = best
            let duration = CMTime(value: 1, timescale: fps)
            device.activeVideoMinFrameDuration = duration
            device.activeVideoMaxFrameDuration = duration
            device.unlockForConfiguration()
        } catch {}
    }

    private func setFrameRate(_ device: AVCaptureDevice, fps: Int32) {
        let supported = device.activeFormat.videoSupportedFrameRateRanges.contains {
            $0.minFrameRate <= Double(fps) && $0.maxFrameRate >= Double(fps)
        }
        guard supported, (try? device.lockForConfiguration()) != nil else { return }
        let duration = CMTime(value: 1, timescale: fps)
        device.activeVideoMinFrameDuration = duration
        device.activeVideoMaxFrameDuration = duration
        device.unlockForConfiguration()
    }

    private func observe(_ session: AVCaptureSession) {
        let center = NotificationCenter.default
        notificationTokens.append(center.addObserver(forName: AVCaptureSession.runtimeErrorNotification, object: session, queue: nil) { [weak self] note in
            let error = note.userInfo?[AVCaptureSessionErrorKey] as? AVError
            self?.sessionQueue.asyncAfter(deadline: .now() + 0.5) {
                guard let session = self?.session else { return }
                if !session.isRunning { session.startRunning() }
            }
            if let error {
                let message = "Camera error (\(error.code.rawValue)). Restarting…"
                DispatchQueue.main.async { self?.onError?(message) }
            }
        })
    }

    private func teardown() {
        session?.stopRunning()
        observations.forEach { $0.invalidate() }
        observations.removeAll()
        notificationTokens.forEach { NotificationCenter.default.removeObserver($0) }
        notificationTokens.removeAll()
        coordinators.removeAll()
        session = nil
        backDevice = nil; frontDevice = nil; frontInput = nil
        backOutput = nil; frontOutput = nil; audioOutput = nil
        backDataConnection = nil; frontDataConnection = nil
    }

    // MARK: Control

    func startRunning() {
        sessionQueue.async {
            guard let session = self.session, !session.isRunning else { return }
            session.startRunning()
        }
    }

    func stopRunning() {
        sessionQueue.async { self.session?.stopRunning() }
    }

    func startRecording(segmentDuration: Double, overlay: Bool) {
        dataQueue.async {
            self.segmentDuration = segmentDuration
            self.overlayEnabled = overlay
            self.frontEnabled = true
            self.recording = true
        }
    }

    func stopRecording() {
        dataQueue.async {
            self.recording = false
            self.finishWriters()
        }
    }

    /// Closes the current files right away (used when the app goes to the background).
    func finishCurrentSegment() {
        dataQueue.async { self.finishWriters() }
    }

    func setOverlayEnabled(_ on: Bool) {
        dataQueue.async { self.overlayEnabled = on }
    }

    /// Turns the cabin camera off/on, for example when the phone gets too hot.
    func setFrontEnabled(_ on: Bool) {
        sessionQueue.async { self.frontDataConnection?.isEnabled = on }
        dataQueue.async {
            self.frontEnabled = on
            if !on, let writer = self.frontWriter {
                self.frontWriter = nil
                self.finish(writer)
            }
        }
    }

    func setFrameRate(_ newFPS: Int32) {
        sessionQueue.async {
            guard newFPS != self.fps else { return }
            self.fps = newFPS
            if let back = self.backDevice { self.setFrameRate(back, fps: newFPS) }
            if let front = self.frontDevice { self.setFrameRate(front, fps: newFPS) }
        }
    }

    // MARK: Frames

    func captureOutput(_ output: AVCaptureOutput, didOutput sampleBuffer: CMSampleBuffer, from connection: AVCaptureConnection) {
        if output === audioOutput {
            if recording, withAudio { backWriter?.appendAudio(sampleBuffer) }
            return
        }
        let isBack = output === backOutput
        if isBack {
            frameLock.lock(); _lastFrameTime = Date(); frameLock.unlock()
        }
        guard recording, let pixelBuffer = CMSampleBufferGetImageBuffer(sampleBuffer) else { return }
        let width = CVPixelBufferGetWidth(pixelBuffer)
        let height = CVPixelBufferGetHeight(pixelBuffer)

        if isBack {
            if let writer = backWriter {
                let tooLong = writer.duration >= segmentDuration
                let rotated = writer.width != width || writer.height != height
                if tooLong || rotated || splitRequested || writer.failed {
                    if writer.failed {
                        let message = "Recording problem: \(writer.errorDescription). Starting a new clip."
                        DispatchQueue.main.async { self.onError?(message) }
                    }
                    finishWriters()
                }
            }
            if backWriter == nil {
                backWriter = makeWriter(kind: .back, width: width, height: height, audio: withAudio)
            }
            if overlayEnabled { overlay.draw(on: pixelBuffer) }
            backWriter?.appendVideo(sampleBuffer)
        } else {
            guard frontEnabled, backWriter != nil else { return }
            if let writer = frontWriter, writer.width != width || writer.height != height || writer.failed {
                frontWriter = nil
                finish(writer)
            }
            if frontWriter == nil {
                frontWriter = makeWriter(kind: .front, width: width, height: height, audio: false)
            }
            if overlayEnabled { overlay.draw(on: pixelBuffer) }
            frontWriter?.appendVideo(sampleBuffer)
        }
    }

    private func makeWriter(kind: ClipKind, width: Int, height: Int, audio: Bool) -> SegmentWriter? {
        let date = Date()
        let url = urlProvider?(kind, date) ?? ClipStore.makeURL(kind: kind, start: date)
        do {
            return try SegmentWriter(url: url, kind: kind, width: width, height: height, fps: Int(fps), withAudio: audio)
        } catch {
            let message = "Could not create a video file: \(error.localizedDescription)"
            DispatchQueue.main.async { self.onError?(message) }
            return nil
        }
    }

    private func finishWriters() {
        splitRequested = false
        if let writer = backWriter { backWriter = nil; finish(writer) }
        if let writer = frontWriter { frontWriter = nil; finish(writer) }
    }

    private func finish(_ writer: SegmentWriter) {
        let duration = writer.duration
        writer.finish { [weak self] ok in
            guard ok else { return }
            DispatchQueue.main.async {
                self?.onSegmentFinished?(writer.url, writer.kind, writer.startDate, duration)
            }
        }
    }

    enum EngineError: Error { case cannotAdd }
}
