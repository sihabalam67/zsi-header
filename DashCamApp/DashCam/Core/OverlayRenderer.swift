import UIKit
import CoreVideo

/// Burns the date, time, speed and location into each video frame.
/// The text image is rebuilt at most once a second; each frame only gets a fast bitmap copy.
final class OverlayRenderer {
    private let lock = NSLock()
    private var lines: [String] = []
    private var cache: [Int: (key: String, image: CGImage)] = [:]
    private let colorSpace = CGColorSpaceCreateDeviceRGB()

    func update(lines newLines: [String]) {
        lock.lock()
        lines = newLines
        lock.unlock()
    }

    /// Draws onto a BGRA pixel buffer in place. Call from the capture queue only.
    func draw(on buffer: CVPixelBuffer) {
        lock.lock()
        let current = lines
        lock.unlock()
        guard !current.isEmpty else { return }

        let width = CVPixelBufferGetWidth(buffer)
        let height = CVPixelBufferGetHeight(buffer)
        let key = current.joined(separator: "\n")
        let cacheKey = width * 100_000 + height

        let image: CGImage
        if let cached = cache[cacheKey], cached.key == key {
            image = cached.image
        } else {
            guard let made = makeImage(current, frameShortSide: min(width, height)) else { return }
            cache[cacheKey] = (key, made)
            image = made
        }

        CVPixelBufferLockBaseAddress(buffer, [])
        defer { CVPixelBufferUnlockBaseAddress(buffer, []) }
        guard let base = CVPixelBufferGetBaseAddress(buffer),
              let ctx = CGContext(data: base, width: width, height: height, bitsPerComponent: 8,
                                  bytesPerRow: CVPixelBufferGetBytesPerRow(buffer), space: colorSpace,
                                  bitmapInfo: CGImageAlphaInfo.premultipliedFirst.rawValue | CGBitmapInfo.byteOrder32Little.rawValue)
        else { return }
        let margin = CGFloat(min(width, height)) * 0.025
        // Core Graphics' origin is bottom-left, so this lands in the bottom-left corner of the video.
        ctx.draw(image, in: CGRect(x: margin, y: margin, width: CGFloat(image.width), height: CGFloat(image.height)))
    }

    private func makeImage(_ lines: [String], frameShortSide: Int) -> CGImage? {
        let fontSize = max(12, CGFloat(frameShortSide) * 0.032)
        let font = UIFont.monospacedDigitSystemFont(ofSize: fontSize, weight: .semibold)
        let shadow = NSShadow()
        shadow.shadowColor = UIColor.black
        shadow.shadowBlurRadius = 2
        let attrs: [NSAttributedString.Key: Any] = [.font: font, .foregroundColor: UIColor.white, .shadow: shadow]
        let text = lines.joined(separator: "\n") as NSString
        let bounds = text.boundingRect(with: CGSize(width: 10_000, height: 10_000), options: [.usesLineFragmentOrigin],
                                       attributes: attrs, context: nil)
        let pad = fontSize * 0.4
        let size = CGSize(width: ceil(bounds.width + pad * 2), height: ceil(bounds.height + pad * 2))
        let format = UIGraphicsImageRendererFormat()
        format.scale = 1
        format.opaque = false
        let renderer = UIGraphicsImageRenderer(size: size, format: format)
        let image = renderer.image { _ in
            UIColor.black.withAlphaComponent(0.4).setFill()
            UIBezierPath(roundedRect: CGRect(origin: .zero, size: size), cornerRadius: pad).fill()
            text.draw(with: CGRect(x: pad, y: pad, width: bounds.width, height: bounds.height),
                      options: [.usesLineFragmentOrigin], attributes: attrs, context: nil)
        }
        return image.cgImage
    }
}
