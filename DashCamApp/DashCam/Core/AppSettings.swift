import Foundation

enum VideoQuality: String, CaseIterable, Identifiable {
    case hd720 = "720p"
    case hd1080 = "1080p"
    var id: String { rawValue }
    /// Largest frame width to use for the road (back) camera.
    var backMaxWidth: Int32 { self == .hd1080 ? 1920 : 1280 }
}

enum SpeedUnit: String, CaseIterable, Identifiable {
    case mph, kmh
    var id: String { rawValue }
    var label: String { self == .mph ? "mph" : "km/h" }
    func convert(metersPerSecond v: Double) -> Double { self == .mph ? v * 2.23694 : v * 3.6 }
}

enum CrashSensitivity: String, CaseIterable, Identifiable {
    case off, low, medium, high
    var id: String { rawValue }
    var label: String { rawValue.capitalized }
    /// Impact force (in g) that counts as an incident.
    var threshold: Double? {
        switch self {
        case .off: return nil
        case .low: return 3.5
        case .medium: return 2.5
        case .high: return 1.8
        }
    }
}

enum CloudChoice: String, CaseIterable, Identifiable {
    case none, googleDrive, oneDrive
    var id: String { rawValue }
    var label: String {
        switch self {
        case .none: return "Off"
        case .googleDrive: return "Google Drive"
        case .oneDrive: return "OneDrive"
        }
    }
}

enum UploadPolicy: String, CaseIterable, Identifiable {
    case savedOnly, everything
    var id: String { rawValue }
    var label: String { self == .savedOnly ? "Saved & crash clips only" : "Every clip" }
}

private let defaults = UserDefaults.standard
private func loadBool(_ key: String, _ fallback: Bool) -> Bool { defaults.object(forKey: key) as? Bool ?? fallback }
private func loadInt(_ key: String, _ fallback: Int) -> Int { defaults.object(forKey: key) as? Int ?? fallback }
private func loadString(_ key: String, _ fallback: String) -> String { defaults.string(forKey: key) ?? fallback }
private func loadEnum<T: RawRepresentable>(_ key: String, _ fallback: T) -> T where T.RawValue == String {
    defaults.string(forKey: key).flatMap(T.init(rawValue:)) ?? fallback
}

/// All user settings, saved automatically.
@MainActor
final class AppSettings: ObservableObject {
    static let shared = AppSettings()

    // Recording
    @Published var dualCamera = loadBool("dualCamera", true) { didSet { defaults.set(dualCamera, forKey: "dualCamera") } }
    @Published var quality = loadEnum("quality", VideoQuality.hd1080) { didSet { defaults.set(quality.rawValue, forKey: "quality") } }
    @Published var segmentMinutes = loadInt("segmentMinutes", 3) { didSet { defaults.set(segmentMinutes, forKey: "segmentMinutes") } }
    @Published var recordAudio = loadBool("recordAudio", true) { didSet { defaults.set(recordAudio, forKey: "recordAudio") } }
    @Published var backgroundAudio = loadBool("backgroundAudio", true) { didSet { defaults.set(backgroundAudio, forKey: "backgroundAudio") } }
    @Published var autoResume = loadBool("autoResume", true) { didSet { defaults.set(autoResume, forKey: "autoResume") } }
    @Published var overlayEnabled = loadBool("overlayEnabled", true) { didSet { defaults.set(overlayEnabled, forKey: "overlayEnabled") } }
    @Published var overlayLabel = loadString("overlayLabel", "") { didSet { defaults.set(overlayLabel, forKey: "overlayLabel") } }

    // Storage
    @Published var storageLimitGB = loadInt("storageLimitGB", 10) { didSet { defaults.set(storageLimitGB, forKey: "storageLimitGB") } }

    // Safety
    @Published var crashSensitivity = loadEnum("crashSensitivity", CrashSensitivity.medium) { didSet { defaults.set(crashSensitivity.rawValue, forKey: "crashSensitivity") } }
    @Published var speedLimit = loadInt("speedLimit", 0) { didSet { defaults.set(speedLimit, forKey: "speedLimit") } }
    @Published var speedUnit = loadEnum("speedUnit", Locale.current.measurementSystem == .metric ? SpeedUnit.kmh : SpeedUnit.mph) { didSet { defaults.set(speedUnit.rawValue, forKey: "speedUnit") } }
    @Published var emergencyContact = loadString("emergencyContact", "") { didSet { defaults.set(emergencyContact, forKey: "emergencyContact") } }

    // Cloud
    @Published var cloud = loadEnum("cloud", CloudChoice.none) { didSet { defaults.set(cloud.rawValue, forKey: "cloud") } }
    @Published var uploadPolicy = loadEnum("uploadPolicy", UploadPolicy.savedOnly) { didSet { defaults.set(uploadPolicy.rawValue, forKey: "uploadPolicy") } }
    @Published var wifiOnly = loadBool("wifiOnly", true) { didSet { defaults.set(wifiOnly, forKey: "wifiOnly") } }
    @Published var cloudFolder = loadString("cloudFolder", "DashCam") { didSet { defaults.set(cloudFolder, forKey: "cloudFolder") } }

    var storageLimitBytes: Int64 { Int64(storageLimitGB) * 1_000_000_000 }
    var segmentSeconds: Double { Double(max(1, segmentMinutes) * 60) }
}
