import SwiftUI

@main
struct DashCamApp: App {
    @StateObject private var controller = RecordingController.shared
    @StateObject private var settings = AppSettings.shared
    @StateObject private var store = ClipStore.shared
    @StateObject private var uploads = UploadQueue.shared
    @StateObject private var cloud = CloudManager.shared
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup {
            ContentView()
                .environmentObject(controller)
                .environmentObject(settings)
                .environmentObject(store)
                .environmentObject(uploads)
                .environmentObject(cloud)
                .preferredColorScheme(.dark)
                .task { controller.appLaunched() }
        }
        .onChange(of: scenePhase) { _, phase in
            controller.scenePhaseChanged(phase)
        }
    }
}
