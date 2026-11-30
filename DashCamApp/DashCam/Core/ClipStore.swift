import Foundation
import AVFoundation

enum ClipKind: String, Codable, CaseIterable {
    case back, front, audio, trip

    var fileExtension: String {
        switch self {
        case .back, .front: return "mov"
        case .audio: return "m4a"
        case .trip: return "gpx"
        }
    }

    var mimeType: String {
        switch self {
        case .back, .front: return "video/quicktime"
        case .audio: return "audio/mp4"
        case .trip: return "application/gpx+xml"
        }
    }

    var label: String {
        switch self {
        case .back: return "Road camera"
        case .front: return "Cabin camera"
        case .audio: return "Audio (in background)"
        case .trip: return "Route log"
        }
    }

    var symbol: String {
        switch self {
        case .back: return "car.fill"
        case .front: return "person.fill"
        case .audio: return "waveform"
        case .trip: return "map.fill"
        }
    }

    var isPlayable: Bool { self != .trip }
}

struct Clip: Codable, Identifiable, Hashable {
    var id = UUID()
    var fileName: String
    var kind: ClipKind
    var start: Date
    var duration: Double
    var locked: Bool
    var uploaded: Bool
    var sizeBytes: Int64

    var end: Date { start.addingTimeInterval(duration) }
    func overlaps(_ range: ClosedRange<Date>) -> Bool { start <= range.upperBound && end >= range.lowerBound }
}

/// Keeps track of every recorded file, loop-deletes old ones and protects saved ones.
@MainActor
final class ClipStore: ObservableObject {
    static let shared = ClipStore()

    nonisolated static let directory: URL = {
        let docs = FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
        let dir = docs.appendingPathComponent("Recordings", isDirectory: true)
        try? FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        return dir
    }()

    @Published private(set) var clips: [Clip] = []

    private var indexURL: URL { Self.directory.appendingPathComponent(".index.json") }

    init() {
        load()
        reconcile()
    }

    // MARK: File naming

    nonisolated static func stamp(_ date: Date) -> String {
        let f = DateFormatter()
        f.locale = Locale(identifier: "en_US_POSIX")
        f.dateFormat = "yyyy-MM-dd_HH-mm-ss"
        return f.string(from: date)
    }

    nonisolated static func makeURL(kind: ClipKind, start: Date) -> URL {
        let base = "\(stamp(start))_\(kind.rawValue)"
        var url = directory.appendingPathComponent("\(base).\(kind.fileExtension)")
        var n = 1
        while FileManager.default.fileExists(atPath: url.path) {
            url = directory.appendingPathComponent("\(base)-\(n).\(kind.fileExtension)")
            n += 1
        }
        return url
    }

    func url(for clip: Clip) -> URL { Self.directory.appendingPathComponent(clip.fileName) }

    func clip(id: UUID) -> Clip? { clips.first { $0.id == id } }

    // MARK: Changes

    @discardableResult
    func addFile(_ url: URL, kind: ClipKind, start: Date, duration: Double, locked: Bool) -> Clip? {
        let size = (try? FileManager.default.attributesOfItem(atPath: url.path)[.size] as? NSNumber)?.int64Value ?? 0
        guard size > 0 else {
            try? FileManager.default.removeItem(at: url)
            return nil
        }
        let clip = Clip(fileName: url.lastPathComponent, kind: kind, start: start, duration: duration,
                        locked: locked, uploaded: false, sizeBytes: size)
        clips.append(clip)
        clips.sort { $0.start > $1.start }
        save()
        return clip
    }

    func setLocked(_ id: UUID, _ locked: Bool) {
        guard let i = clips.firstIndex(where: { $0.id == id }) else { return }
        clips[i].locked = locked
        save()
    }

    func markUploaded(_ id: UUID) {
        guard let i = clips.firstIndex(where: { $0.id == id }) else { return }
        clips[i].uploaded = true
        save()
    }

    func delete(_ id: UUID) {
        guard let i = clips.firstIndex(where: { $0.id == id }) else { return }
        try? FileManager.default.removeItem(at: url(for: clips[i]))
        clips.remove(at: i)
        save()
    }

    /// Locks every clip that overlaps the time range. Returns the clips that changed.
    func lockClips(overlapping range: ClosedRange<Date>) -> [Clip] {
        var changed: [Clip] = []
        for i in clips.indices where !clips[i].locked && clips[i].kind != .trip && clips[i].overlaps(range) {
            clips[i].locked = true
            changed.append(clips[i])
        }
        if !changed.isEmpty { save() }
        return changed
    }

    var totalBytes: Int64 { clips.reduce(0) { $0 + $1.sizeBytes } }
    var lockedBytes: Int64 { clips.filter(\.locked).reduce(0) { $0 + $1.sizeBytes } }

    /// Loop recording: delete the oldest unsaved clips until under the limit and the phone has free space.
    func enforceLimit(maxBytes: Int64) {
        let minFree: Int64 = 1_500_000_000
        var total = totalBytes
        var free = Self.freeSpace()
        let candidates = clips.filter { !$0.locked }.sorted { $0.start < $1.start }
        var removed = false
        for clip in candidates {
            guard total > maxBytes || free < minFree else { break }
            try? FileManager.default.removeItem(at: url(for: clip))
            clips.removeAll { $0.id == clip.id }
            total -= clip.sizeBytes
            free += clip.sizeBytes
            removed = true
        }
        if removed { save() }
    }

    nonisolated static func freeSpace() -> Int64 {
        let values = try? directory.resourceValues(forKeys: [.volumeAvailableCapacityForImportantUsageKey])
        return values?.volumeAvailableCapacityForImportantUsage ?? Int64.max
    }

    // MARK: Persistence

    private func load() {
        guard let data = try? Data(contentsOf: indexURL),
              let list = try? JSONDecoder().decode([Clip].self, from: data) else { return }
        clips = list.sorted { $0.start > $1.start }
    }

    private func save() {
        if let data = try? JSONEncoder().encode(clips) {
            try? data.write(to: indexURL, options: .atomic)
        }
    }

    /// Drops entries for missing files and adopts files that were recorded but never indexed
    /// (for example if the app was killed mid-recording — video is written in crash-safe fragments).
    private func reconcile() {
        let fm = FileManager.default
        clips.removeAll { !fm.fileExists(atPath: url(for: $0).path) }
        let known = Set(clips.map(\.fileName))
        let files = (try? fm.contentsOfDirectory(at: Self.directory, includingPropertiesForKeys: [.fileSizeKey])) ?? []
        let parser = DateFormatter()
        parser.locale = Locale(identifier: "en_US_POSIX")
        parser.dateFormat = "yyyy-MM-dd_HH-mm-ss"
        for file in files where !known.contains(file.lastPathComponent) && !file.lastPathComponent.hasPrefix(".") {
            let name = file.deletingPathExtension().lastPathComponent
            let parts = name.split(separator: "_")
            guard parts.count >= 3,
                  let start = parser.date(from: "\(parts[0])_\(parts[1])"),
                  let kind = ClipKind(rawValue: String(parts[2]).components(separatedBy: "-")[0]) else { continue }
            var duration = 0.0
            if kind.isPlayable {
                duration = CMTimeGetSeconds(AVURLAsset(url: file).duration)
                if !duration.isFinite { duration = 0 }
            }
            let size = Int64((try? file.resourceValues(forKeys: [.fileSizeKey]).fileSize) ?? 0)
            if size == 0 { try? fm.removeItem(at: file); continue }
            clips.append(Clip(fileName: file.lastPathComponent, kind: kind, start: start, duration: duration,
                              locked: false, uploaded: false, sizeBytes: size))
        }
        clips.sort { $0.start > $1.start }
        save()
    }
}
