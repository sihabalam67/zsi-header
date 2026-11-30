import SwiftUI
import AVKit
import MapKit
import Photos

struct ClipsView: View {
    @EnvironmentObject var store: ClipStore
    @EnvironmentObject var uploads: UploadQueue
    @EnvironmentObject var settings: AppSettings
    @Environment(\.dismiss) private var dismiss

    enum Filter: String, CaseIterable, Identifiable {
        case all = "All", saved = "Saved", video = "Video", audio = "Audio", trips = "Routes"
        var id: String { rawValue }
    }
    @State private var filter: Filter = .all

    private var filtered: [Clip] {
        store.clips.filter { clip in
            switch filter {
            case .all: return true
            case .saved: return clip.locked
            case .video: return clip.kind == .back || clip.kind == .front
            case .audio: return clip.kind == .audio
            case .trips: return clip.kind == .trip
            }
        }
    }

    private var grouped: [(day: Date, clips: [Clip])] {
        let cal = Calendar.current
        let groups = Dictionary(grouping: filtered) { cal.startOfDay(for: $0.start) }
        return groups.keys.sorted(by: >).map { ($0, groups[$0]!.sorted { $0.start > $1.start }) }
    }

    var body: some View {
        NavigationStack {
            List {
                Section {
                    LabeledContent("Used", value: ByteCountFormatter.string(fromByteCount: store.totalBytes, countStyle: .file))
                    LabeledContent("Saved (never auto-deleted)", value: ByteCountFormatter.string(fromByteCount: store.lockedBytes, countStyle: .file))
                    LabeledContent("Loop limit", value: "\(settings.storageLimitGB) GB")
                    if settings.cloud != .none {
                        LabeledContent("Waiting to upload", value: "\(uploads.pending.count)")
                        if let error = uploads.lastError {
                            Text(error).font(.caption).foregroundStyle(.red)
                        }
                    }
                }
                Picker("Show", selection: $filter) {
                    ForEach(Filter.allCases) { Text($0.rawValue).tag($0) }
                }
                .pickerStyle(.segmented)
                .listRowBackground(Color.clear)

                if filtered.isEmpty {
                    ContentUnavailableView("No recordings yet", systemImage: "video",
                                           description: Text("Clips appear here as you drive."))
                }
                ForEach(grouped, id: \.day) { group in
                    Section(group.day.formatted(date: .complete, time: .omitted)) {
                        ForEach(group.clips) { clip in
                            NavigationLink(value: clip.id) { ClipRow(clip: clip) }
                                .swipeActions(edge: .trailing) {
                                    Button(role: .destructive) { store.delete(clip.id) } label: { Label("Delete", systemImage: "trash") }
                                }
                                .swipeActions(edge: .leading) {
                                    Button { store.setLocked(clip.id, !clip.locked) } label: {
                                        Label(clip.locked ? "Unsave" : "Save", systemImage: clip.locked ? "lock.open" : "lock")
                                    }.tint(.orange)
                                }
                        }
                    }
                }
            }
            .navigationTitle("Recordings")
            .navigationDestination(for: UUID.self) { id in ClipDetailView(clipID: id) }
            .toolbar {
                ToolbarItem(placement: .confirmationAction) { Button("Done") { dismiss() } }
            }
        }
    }
}

struct ClipRow: View {
    let clip: Clip
    var body: some View {
        HStack(spacing: 12) {
            Image(systemName: clip.kind.symbol)
                .frame(width: 34, height: 34)
                .background(Color.accentColor.opacity(0.2), in: RoundedRectangle(cornerRadius: 8))
            VStack(alignment: .leading, spacing: 2) {
                Text(clip.start.formatted(date: .omitted, time: .standard)).font(.body.monospacedDigit())
                Text("\(clip.kind.label) · \(formatDuration(clip.duration)) · \(ByteCountFormatter.string(fromByteCount: clip.sizeBytes, countStyle: .file))")
                    .font(.caption).foregroundStyle(.secondary)
            }
            Spacer()
            if clip.locked { Image(systemName: "lock.fill").foregroundStyle(.orange) }
            if clip.uploaded { Image(systemName: "checkmark.icloud.fill").foregroundStyle(.green) }
        }
    }
}

func formatDuration(_ seconds: Double) -> String {
    let s = Int(seconds.rounded())
    return s >= 3600 ? String(format: "%d:%02d:%02d", s / 3600, (s / 60) % 60, s % 60) : String(format: "%d:%02d", s / 60, s % 60)
}

struct ClipDetailView: View {
    let clipID: UUID
    @EnvironmentObject var store: ClipStore
    @EnvironmentObject var uploads: UploadQueue
    @EnvironmentObject var settings: AppSettings
    @Environment(\.dismiss) private var dismiss
    @State private var player: AVPlayer?
    @State private var message: String?

    var body: some View {
        if let clip = store.clip(id: clipID) {
            let url = store.url(for: clip)
            List {
                Section {
                    if clip.kind.isPlayable {
                        VideoPlayer(player: player)
                            .frame(height: clip.kind == .audio ? 80 : 240)
                            .onAppear { player = AVPlayer(url: url) }
                            .onDisappear { player?.pause() }
                            .listRowInsets(EdgeInsets())
                    } else {
                        TripMapView(url: url, unit: settings.speedUnit)
                            .listRowInsets(EdgeInsets())
                    }
                }
                Section {
                    LabeledContent("Type", value: clip.kind.label)
                    LabeledContent("Started", value: clip.start.formatted(date: .abbreviated, time: .standard))
                    LabeledContent("Length", value: formatDuration(clip.duration))
                    LabeledContent("Size", value: ByteCountFormatter.string(fromByteCount: clip.sizeBytes, countStyle: .file))
                    LabeledContent("Cloud", value: clip.uploaded ? "Uploaded" : (uploads.pending.contains(clip.id) ? "Waiting" : "Not uploaded"))
                }
                Section {
                    Button { store.setLocked(clip.id, !clip.locked) } label: {
                        Label(clip.locked ? "Allow auto-delete" : "Save (never auto-delete)", systemImage: clip.locked ? "lock.open" : "lock.fill")
                    }
                    if settings.cloud != .none && !clip.uploaded {
                        Button { uploads.enqueue(clip, priority: true); message = "Added to upload queue" } label: {
                            Label("Upload now", systemImage: "icloud.and.arrow.up")
                        }
                    }
                    ShareLink(item: url) { Label("Share / Save to Files", systemImage: "square.and.arrow.up") }
                    if clip.kind == .back || clip.kind == .front {
                        Button { saveToPhotos(url) } label: { Label("Save to Photos", systemImage: "photo.on.rectangle") }
                    }
                    Button(role: .destructive) { store.delete(clip.id); dismiss() } label: { Label("Delete", systemImage: "trash") }
                }
                if let message { Section { Text(message).foregroundStyle(.secondary) } }
            }
            .navigationTitle(clip.start.formatted(date: .omitted, time: .shortened))
            .navigationBarTitleDisplayMode(.inline)
        } else {
            ContentUnavailableView("Clip deleted", systemImage: "trash")
        }
    }

    private func saveToPhotos(_ url: URL) {
        PHPhotoLibrary.requestAuthorization(for: .addOnly) { status in
            guard status == .authorized || status == .limited else {
                DispatchQueue.main.async { message = "Photos access is off." }
                return
            }
            PHPhotoLibrary.shared().performChanges({
                PHAssetChangeRequest.creationRequestForAssetFromVideo(atFileURL: url)
            }) { ok, error in
                DispatchQueue.main.async { message = ok ? "Saved to Photos" : (error?.localizedDescription ?? "Couldn't save") }
            }
        }
    }
}

// MARK: - Route map

struct TripMapView: View {
    let url: URL
    let unit: SpeedUnit
    @State private var points: [CLLocationCoordinate2D] = []
    @State private var distance: Double = 0
    @State private var maxSpeed: Double = 0

    var body: some View {
        VStack(spacing: 0) {
            Map {
                if points.count > 1 {
                    MapPolyline(coordinates: points).stroke(.blue, lineWidth: 5)
                }
                if let first = points.first { Marker("Start", systemImage: "flag", coordinate: first).tint(.green) }
                if let last = points.last, points.count > 1 { Marker("End", systemImage: "flag.checkered", coordinate: last).tint(.red) }
            }
            .frame(height: 280)
            HStack {
                Label(unit == .mph ? String(format: "%.1f mi", distance / 1609.34) : String(format: "%.1f km", distance / 1000), systemImage: "road.lanes")
                Spacer()
                Label(String(format: "Top %.0f %@", unit.convert(metersPerSecond: maxSpeed), unit.label), systemImage: "speedometer")
            }
            .font(.footnote)
            .padding()
        }
        .task { load() }
    }

    private func load() {
        guard let text = try? String(contentsOf: url, encoding: .utf8) else { return }
        var coords: [CLLocationCoordinate2D] = []
        var top = 0.0
        for line in text.split(separator: "\n") where line.hasPrefix("<trkpt") {
            guard let lat = value(in: line, after: "lat=\"", until: "\""),
                  let lon = value(in: line, after: "lon=\"", until: "\"") else { continue }
            coords.append(CLLocationCoordinate2D(latitude: lat, longitude: lon))
            if let speed = value(in: line, after: "<speed>", until: "<") { top = max(top, speed) }
        }
        var meters = 0.0
        for (a, b) in zip(coords, coords.dropFirst()) {
            meters += CLLocation(latitude: a.latitude, longitude: a.longitude)
                .distance(from: CLLocation(latitude: b.latitude, longitude: b.longitude))
        }
        points = coords
        distance = meters
        maxSpeed = top
    }

    private func value(in line: Substring, after start: String, until end: Character) -> Double? {
        guard let range = line.range(of: start) else { return nil }
        let rest = line[range.upperBound...]
        guard let stop = rest.firstIndex(of: end) else { return nil }
        return Double(rest[..<stop])
    }
}
