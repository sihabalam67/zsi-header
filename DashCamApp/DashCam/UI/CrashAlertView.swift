import SwiftUI
import MessageUI

/// Shown after a big impact: "Are you OK?" with a countdown, then helps send an SOS.
/// (iPhone apps can't send a text by themselves — you tap Send — but everything is filled in.)
struct CrashAlertView: View {
    @EnvironmentObject var rec: RecordingController
    @EnvironmentObject var settings: AppSettings
    @Environment(\.dismiss) private var dismiss
    @State private var secondsLeft = 30
    @State private var showComposer = false
    @State private var timer = Timer.publish(every: 1, on: .main, in: .common).autoconnect()

    var body: some View {
        VStack(spacing: 24) {
            Spacer()
            Image(systemName: "car.side.rear.and.collision.and.car.side.front")
                .font(.system(size: 64))
                .foregroundStyle(.red)
            Text("Possible crash detected").font(.title.bold())
            Text(String(format: "Impact of %.1fg. The recording is saved.", rec.lastImpactG))
                .foregroundStyle(.secondary)
            if canSOS {
                Text("Opening an SOS message in \(secondsLeft)s")
                    .font(.headline.monospacedDigit())
            }
            Spacer()
            Button {
                dismiss()
            } label: {
                Text("I'm OK").font(.title2.bold()).frame(maxWidth: .infinity).padding()
            }
            .buttonStyle(.borderedProminent).tint(.green)

            if canSOS {
                Button { showComposer = true } label: {
                    Label("Send SOS now", systemImage: "message.fill").frame(maxWidth: .infinity).padding()
                }
                .buttonStyle(.borderedProminent).tint(.red)
            }
            Button {
                if let url = URL(string: "tel://911") { UIApplication.shared.open(url) }
            } label: {
                Label("Call emergency services", systemImage: "phone.fill").frame(maxWidth: .infinity).padding()
            }
            .buttonStyle(.bordered).tint(.red)
        }
        .padding(24)
        .onReceive(timer) { _ in
            guard canSOS, !showComposer else { return }
            if secondsLeft > 0 { secondsLeft -= 1 }
            if secondsLeft == 0 { showComposer = true }
        }
        .sheet(isPresented: $showComposer, onDismiss: { dismiss() }) {
            MessageComposer(recipients: [settings.emergencyContact], body: sosText)
                .ignoresSafeArea()
        }
    }

    private var canSOS: Bool {
        !settings.emergencyContact.trimmingCharacters(in: .whitespaces).isEmpty && MFMessageComposeViewController.canSendText()
    }

    private var sosText: String {
        var text = "SOS: My DashCam detected a possible car crash."
        if let loc = rec.currentLocation {
            text += String(format: " My location: https://maps.apple.com/?ll=%.6f,%.6f", loc.coordinate.latitude, loc.coordinate.longitude)
        }
        return text
    }
}

struct MessageComposer: UIViewControllerRepresentable {
    let recipients: [String]
    let body: String
    @Environment(\.dismiss) private var dismiss

    func makeCoordinator() -> Coordinator { Coordinator(dismiss: { dismiss() }) }

    func makeUIViewController(context: Context) -> MFMessageComposeViewController {
        let vc = MFMessageComposeViewController()
        vc.recipients = recipients
        vc.body = body
        vc.messageComposeDelegate = context.coordinator
        return vc
    }

    func updateUIViewController(_ vc: MFMessageComposeViewController, context: Context) {}

    final class Coordinator: NSObject, MFMessageComposeViewControllerDelegate {
        let dismiss: () -> Void
        init(dismiss: @escaping () -> Void) { self.dismiss = dismiss }
        func messageComposeViewController(_ controller: MFMessageComposeViewController, didFinishWith result: MessageComposeResult) {
            dismiss()
        }
    }
}
