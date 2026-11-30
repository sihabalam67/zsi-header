import AVFoundation

/// Writes one video segment (one file) with HEVC video and optional AAC audio.
/// Files are written in fragments every few seconds, so a clip survives a crash or a dead battery.
final class SegmentWriter {
    let url: URL
    let kind: ClipKind
    let startDate: Date
    let width: Int
    let height: Int

    private let writer: AVAssetWriter
    private let videoInput: AVAssetWriterInput
    private let audioInput: AVAssetWriterInput?
    private var sessionStarted = false
    private var firstPTS = CMTime.invalid
    private var lastPTS = CMTime.invalid

    init(url: URL, kind: ClipKind, width: Int, height: Int, fps: Int, withAudio: Bool) throws {
        self.url = url
        self.kind = kind
        self.width = width
        self.height = height
        self.startDate = Date()

        writer = try AVAssetWriter(outputURL: url, fileType: .mov)
        writer.movieFragmentInterval = CMTime(seconds: 4, preferredTimescale: 600)

        // About 0.1 bits per pixel with HEVC: ~6 Mbps for 1080p30, ~2.8 Mbps for 720p30.
        let bitrate = max(1_000_000, Int(Double(width * height * fps) * 0.1))
        let videoSettings: [String: Any] = [
            AVVideoCodecKey: AVVideoCodecType.hevc,
            AVVideoWidthKey: width,
            AVVideoHeightKey: height,
            AVVideoCompressionPropertiesKey: [
                AVVideoAverageBitRateKey: bitrate,
                AVVideoExpectedSourceFrameRateKey: fps,
                AVVideoMaxKeyFrameIntervalKey: fps * 2,
            ] as [String: Any],
        ]
        videoInput = AVAssetWriterInput(mediaType: .video, outputSettings: videoSettings)
        videoInput.expectsMediaDataInRealTime = true
        guard writer.canAdd(videoInput) else { throw SegmentError.cannotAddInput }
        writer.add(videoInput)

        if withAudio {
            let audioSettings: [String: Any] = [
                AVFormatIDKey: kAudioFormatMPEG4AAC,
                AVNumberOfChannelsKey: 1,
                AVSampleRateKey: 44_100,
                AVEncoderBitRateKey: 64_000,
            ]
            let input = AVAssetWriterInput(mediaType: .audio, outputSettings: audioSettings)
            input.expectsMediaDataInRealTime = true
            if writer.canAdd(input) {
                writer.add(input)
                audioInput = input
            } else {
                audioInput = nil
            }
        } else {
            audioInput = nil
        }

        guard writer.startWriting() else { throw writer.error ?? SegmentError.cannotStart }
    }

    var failed: Bool { writer.status == .failed }
    var errorDescription: String { writer.error?.localizedDescription ?? "Unknown error" }

    /// Seconds of video written so far.
    var duration: Double {
        guard firstPTS.isValid, lastPTS.isValid else { return 0 }
        return max(0, CMTimeGetSeconds(CMTimeSubtract(lastPTS, firstPTS)))
    }

    func appendVideo(_ sample: CMSampleBuffer) {
        guard writer.status == .writing else { return }
        let pts = CMSampleBufferGetPresentationTimeStamp(sample)
        if !sessionStarted {
            writer.startSession(atSourceTime: pts)
            sessionStarted = true
            firstPTS = pts
        }
        if videoInput.isReadyForMoreMediaData, videoInput.append(sample) {
            lastPTS = pts
        }
    }

    func appendAudio(_ sample: CMSampleBuffer) {
        guard sessionStarted, writer.status == .writing, let input = audioInput, input.isReadyForMoreMediaData else { return }
        let pts = CMSampleBufferGetPresentationTimeStamp(sample)
        guard CMTimeCompare(pts, firstPTS) >= 0 else { return }
        input.append(sample)
    }

    func finish(_ completion: @escaping (Bool) -> Void) {
        guard sessionStarted, writer.status == .writing else {
            writer.cancelWriting()
            try? FileManager.default.removeItem(at: url)
            completion(false)
            return
        }
        videoInput.markAsFinished()
        audioInput?.markAsFinished()
        writer.finishWriting { [writer] in
            completion(writer.status == .completed)
        }
    }

    enum SegmentError: Error { case cannotAddInput, cannotStart }
}
