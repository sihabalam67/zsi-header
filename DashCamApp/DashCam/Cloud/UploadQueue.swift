import Foundation
import Network
import UIKit

@MainActor
final class CloudManager: ObservableObject {
    static let shared = CloudManager()

    let google = GoogleDriveProvider()
    let oneDrive = OneDriveProvider()
    @Published private(set) var signedIn: [CloudChoice: Bool] = [:]
    @Published var lastError: String?

    init() { refresh() }

    func provider(for choice: CloudChoice) -> CloudProvider? {
        switch choice {
        case .none: return nil
        case .googleDrive: return google
        case .oneDrive: return oneDrive
        }
    }

    var active: CloudProvider? {
        guard let p = provider(for: AppSettings.shared.cloud), p.oauth.isSignedIn else { return nil }
        return p
    }

    func refresh() {
        signedIn = [.googleDrive: google.oauth.isSignedIn, .oneDrive: oneDrive.oauth.isSignedIn]
    }

    func signIn(_ choice: CloudChoice) async {
        guard let p = provider(for: choice) else { return }
        do {
            try await p.oauth.signIn()
            lastError = nil
        } catch OAuthError.cancelled {
        } catch {
            lastError = error.localizedDescription
        }
        refresh()
        UploadQueue.shared.kick()
    }

    func signOut(_ choice: CloudChoice) {
        provider(for: choice)?.oauth.signOut()
        refresh()
    }
}

/// Uploads clips one by one. Saved/crash clips go first and are allowed on mobile data.
@MainActor
final class UploadQueue: ObservableObject {
    static let shared = UploadQueue()

    @Published private(set) var pending: [UUID] = []
    @Published private(set) var uploadingName: String?
    @Published private(set) var lastError: String?

    private let monitor = NWPathMonitor()
    private var online = false
    private var onWiFi = false
    private var running = false
    private let saveKey = "uploadQueue"

    init() {
        pending = (UserDefaults.standard.stringArray(forKey: saveKey) ?? []).compactMap(UUID.init(uuidString:))
        monitor.pathUpdateHandler = { [weak self] path in
            let online = path.status == .satisfied
            let wifi = online && !path.isExpensive
            DispatchQueue.main.async {
                self?.online = online
                self?.onWiFi = wifi
                self?.kick()
            }
        }
        monitor.start(queue: DispatchQueue(label: "dashcam.network"))
    }

    /// Called for every new clip; queues it if the upload policy says so.
    func consider(_ clip: Clip) {
        let settings = AppSettings.shared
        guard settings.cloud != .none else { return }
        if clip.locked || settings.uploadPolicy == .everything || clip.kind == .trip {
            enqueue(clip, priority: clip.locked)
        }
    }

    func enqueue(_ clip: Clip, priority: Bool) {
        guard !clip.uploaded else { return }
        pending.removeAll { $0 == clip.id }
        if priority { pending.insert(clip.id, at: 0) } else { pending.append(clip.id) }
        save()
        kick()
    }

    func kick() {
        guard !running else { return }
        Task { await run() }
    }

    private func nextEligible() -> Clip? {
        let store = ClipStore.shared
        pending.removeAll { id in store.clip(id: id).map(\.uploaded) ?? true }
        guard online else { return nil }
        let wifiOnly = AppSettings.shared.wifiOnly
        for id in pending {
            guard let clip = store.clip(id: id) else { continue }
            if clip.locked || clip.kind == .trip || onWiFi || !wifiOnly { return clip }
        }
        return nil
    }

    private func run() async {
        running = true
        defer { running = false; uploadingName = nil; save() }
        while let clip = nextEligible() {
            guard let provider = CloudManager.shared.active else { return }
            uploadingName = clip.fileName
            let url = ClipStore.shared.url(for: clip)
            let task = UIApplication.shared.beginBackgroundTask(withName: "upload")
            do {
                try await provider.upload(fileURL: url, name: clip.fileName, mimeType: clip.kind.mimeType,
                                          folder: AppSettings.shared.cloudFolder)
                ClipStore.shared.markUploaded(clip.id)
                pending.removeAll { $0 == clip.id }
                lastError = nil
            } catch {
                lastError = error.localizedDescription
                UIApplication.shared.endBackgroundTask(task)
                // Try again in a minute.
                Task {
                    try? await Task.sleep(nanoseconds: 60_000_000_000)
                    self.kick()
                }
                return
            }
            UIApplication.shared.endBackgroundTask(task)
            save()
        }
    }

    private func save() {
        UserDefaults.standard.set(pending.map(\.uuidString), forKey: saveKey)
    }
}
