import SwiftUI
import AVFoundation

struct SettingsView: View {
    @EnvironmentObject var settings: AppSettings
    @EnvironmentObject var rec: RecordingController
    @EnvironmentObject var cloud: CloudManager
    @EnvironmentObject var uploads: UploadQueue
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        NavigationStack {
            Form {
                recordingSection
                storageSection
                safetySection
                cloudSection
                autoStartSection
                limitsSection
            }
            .navigationTitle("Settings")
            .toolbar { ToolbarItem(placement: .confirmationAction) { Button("Done") { dismiss() } } }
        }
    }

    private var recordingSection: some View {
        Section {
            Toggle("Front + back cameras together", isOn: $settings.dualCamera)
                .disabled(!AVCaptureMultiCamSession.isMultiCamSupported)
                .onChange(of: settings.dualCamera) { _, _ in rec.cameraSettingsChanged() }
            Picker("Road camera quality", selection: $settings.quality) {
                ForEach(VideoQuality.allCases) { Text($0.rawValue).tag($0) }
            }
            .onChange(of: settings.quality) { _, _ in rec.cameraSettingsChanged() }
            Picker("Clip length", selection: $settings.segmentMinutes) {
                Text("1 minute").tag(1)
                Text("3 minutes").tag(3)
                Text("5 minutes").tag(5)
                Text("10 minutes").tag(10)
            }
            Toggle("Record sound", isOn: $settings.recordAudio)
                .onChange(of: settings.recordAudio) { _, _ in rec.cameraSettingsChanged() }
            Toggle("Keep recording sound in other apps", isOn: $settings.backgroundAudio)
            Toggle("Resume recording if the app restarts", isOn: $settings.autoResume)
            Toggle("Stamp date, speed & GPS on video", isOn: $settings.overlayEnabled)
                .onChange(of: settings.overlayEnabled) { _, on in rec.engine.setOverlayEnabled(on) }
            TextField("Text on video (e.g. plate number)", text: $settings.overlayLabel)
        } header: {
            Text("Recording")
        } footer: {
            if !AVCaptureMultiCamSession.isMultiCamSupported {
                Text("This iPhone can't use both cameras at once, so DashCam records the road camera only.")
            } else {
                Text("If your phone gets hot, DashCam lowers the frame rate and then pauses the cabin camera so road recording keeps going.")
            }
        }
    }

    private var storageSection: some View {
        Section {
            Picker("Loop recording limit", selection: $settings.storageLimitGB) {
                ForEach([2, 5, 10, 20, 32, 50, 100], id: \.self) { Text("\($0) GB").tag($0) }
            }
        } header: {
            Text("Storage")
        } footer: {
            Text("When the limit is reached, the oldest clips are deleted. Saved and crash clips are never deleted automatically. Recordings also appear in the Files app › On My iPhone › DashCam.")
        }
    }

    private var safetySection: some View {
        Section {
            Picker("Crash detection", selection: $settings.crashSensitivity) {
                ForEach(CrashSensitivity.allCases) { Text($0.label).tag($0) }
            }
            Picker("Speed unit", selection: $settings.speedUnit) {
                ForEach(SpeedUnit.allCases) { Text($0.label).tag($0) }
            }
            Stepper(value: $settings.speedLimit, in: 0...200, step: 5) {
                Text(settings.speedLimit == 0 ? "Speed warning: off" : "Warn above \(settings.speedLimit) \(settings.speedUnit.label)")
            }
            TextField("Emergency contact phone", text: $settings.emergencyContact)
                .keyboardType(.phonePad)
        } header: {
            Text("Safety")
        } footer: {
            Text("A hard jolt saves the last 60 s and next 30 s. A big impact also offers to text your location to your emergency contact.")
        }
    }

    private var cloudSection: some View {
        Section {
            Picker("Save to", selection: $settings.cloud) {
                ForEach(CloudChoice.allCases) { Text($0.label).tag($0) }
            }
            .onChange(of: settings.cloud) { _, _ in uploads.kick() }
            if let provider = cloud.provider(for: settings.cloud) {
                if !provider.oauth.isConfigured {
                    Text("\(provider.name) needs a one-time setup in the app's code (client ID). See README.md › Cloud setup.")
                        .font(.footnote).foregroundStyle(.orange)
                } else if cloud.signedIn[settings.cloud] == true {
                    Label("Signed in to \(provider.name)", systemImage: "checkmark.circle.fill").foregroundStyle(.green)
                    Button("Sign out", role: .destructive) { cloud.signOut(settings.cloud) }
                } else {
                    Button("Sign in to \(provider.name)") { Task { await cloud.signIn(settings.cloud) } }
                }
                if let error = cloud.lastError { Text(error).font(.caption).foregroundStyle(.red) }
                Picker("Upload", selection: $settings.uploadPolicy) {
                    ForEach(UploadPolicy.allCases) { Text($0.label).tag($0) }
                }
                Toggle("Normal clips on Wi-Fi only", isOn: $settings.wifiOnly)
                    .onChange(of: settings.wifiOnly) { _, _ in uploads.kick() }
                TextField("Folder name", text: $settings.cloudFolder)
                LabeledContent("Waiting to upload", value: "\(uploads.pending.count)")
            }
        } header: {
            Text("Cloud backup")
        } footer: {
            Text("Saved and crash clips upload right away, even on mobile data. A 3-minute 1080p clip is about 150 MB, so uploading every clip uses a lot of data — Wi-Fi only is recommended for those.")
        }
    }

    private var autoStartSection: some View {
        Section("Start automatically in the car") {
            Text("""
            1. Open the Shortcuts app › Automation › New Automation.
            2. Choose “Bluetooth” (your car) or “CarPlay” › “Is Connected”, and “Run Immediately”.
            3. Add the action “Start Dashcam Recording”.
            You can also say “Hey Siri, start DashCam” or “Hey Siri, save clip in DashCam”.
            """)
            .font(.footnote)
        }
    }

    private var limitsSection: some View {
        Section("How iPhone limits this app") {
            Text("""
            • When you switch to Uber, YouTube or any other app, iPhone pauses the camera for every app — Apple doesn't allow background video. DashCam keeps recording sound, GPS route and crash detection, and video restarts the moment you come back.
            • For video non-stop while using other apps, mount a second (old) phone running DashCam.
            • If iPhone ever closes DashCam, you'll get an alert within about 90 seconds. Tap it to restart recording.
            • In many places you must tell passengers they are being recorded. A “This vehicle is recorded” sticker is common.
            """)
            .font(.footnote)
        }
    }
}
