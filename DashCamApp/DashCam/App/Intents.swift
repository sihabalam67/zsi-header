import AppIntents

/// Siri and Shortcuts actions, e.g. "Hey Siri, start DashCam", or an automation that
/// starts recording when the phone connects to the car's Bluetooth or CarPlay.
struct StartRecordingIntent: AppIntent {
    static var title: LocalizedStringResource = "Start Dashcam Recording"
    static var description = IntentDescription("Opens DashCam and starts recording.")
    static var openAppWhenRun: Bool = true

    @MainActor
    func perform() async throws -> some IntentResult {
        RecordingController.shared.start()
        return .result()
    }
}

struct StopRecordingIntent: AppIntent {
    static var title: LocalizedStringResource = "Stop Dashcam Recording"
    static var openAppWhenRun: Bool = true

    @MainActor
    func perform() async throws -> some IntentResult {
        RecordingController.shared.stop()
        return .result()
    }
}

struct SaveClipIntent: AppIntent {
    static var title: LocalizedStringResource = "Save Dashcam Clip"
    static var description = IntentDescription("Protects the last minute of recording from being deleted and uploads it.")
    static var openAppWhenRun: Bool = true

    @MainActor
    func perform() async throws -> some IntentResult {
        RecordingController.shared.saveClip(reason: "Saved by Siri")
        return .result()
    }
}

struct DashCamShortcuts: AppShortcutsProvider {
    static var appShortcuts: [AppShortcut] {
        AppShortcut(intent: StartRecordingIntent(),
                    phrases: ["Start \(.applicationName)", "Start recording in \(.applicationName)"],
                    shortTitle: "Start Recording", systemImageName: "record.circle")
        AppShortcut(intent: SaveClipIntent(),
                    phrases: ["Save clip in \(.applicationName)", "Save that in \(.applicationName)"],
                    shortTitle: "Save Clip", systemImageName: "lock.fill")
        AppShortcut(intent: StopRecordingIntent(),
                    phrases: ["Stop \(.applicationName)", "Stop recording in \(.applicationName)"],
                    shortTitle: "Stop Recording", systemImageName: "stop.circle")
    }
}
