import SwiftUI
import AVFoundation

struct ContentView: View {
    @EnvironmentObject var rec: RecordingController
    @EnvironmentObject var settings: AppSettings
    @EnvironmentObject var store: ClipStore
    @EnvironmentObject var uploads: UploadQueue
    @EnvironmentObject var cloud: CloudManager

    @State private var showClips = false
    @State private var showSettings = false
    @State private var confirmStop = false

    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()
            previews
            hud
            if rec.dimmed {
                Color.black.ignoresSafeArea()
                    .overlay(alignment: .center) {
                        VStack(spacing: 8) {
                            Circle().fill(rec.state == .recording ? Color.red : Color.gray).frame(width: 14, height: 14)
                            Text(rec.state == .recording ? "Recording · tap to wake" : "Tap to wake")
                                .font(.footnote).foregroundStyle(.gray)
                        }
                    }
                    .onTapGesture { rec.toggleDim() }
            }
        }
        .sheet(isPresented: $showClips) { injected(ClipsView()) }
        .sheet(isPresented: $showSettings) { injected(SettingsView()) }
        .fullScreenCover(isPresented: $rec.showCrashAlert) { injected(CrashAlertView()) }
        .confirmationDialog("Stop recording?", isPresented: $confirmStop, titleVisibility: .visible) {
            Button("Stop recording", role: .destructive) { rec.stop() }
            Button("Pause instead") { rec.pause() }
            Button("Keep recording", role: .cancel) {}
        } message: {
            Text("DashCam keeps recording until you stop or pause it.")
        }
        .statusBarHidden(rec.dimmed)
    }

    private func injected<V: View>(_ view: V) -> some View {
        view.environmentObject(rec).environmentObject(settings).environmentObject(store)
            .environmentObject(uploads).environmentObject(cloud)
    }

    // MARK: Camera previews

    @ViewBuilder private var previews: some View {
        if rec.cameraReady {
            let main = rec.swapPreviews && rec.dualActive ? rec.engine.frontPreviewLayer : rec.engine.backPreviewLayer
            let small = rec.swapPreviews ? rec.engine.backPreviewLayer : rec.engine.frontPreviewLayer
            PreviewView(previewLayer: main)
                .id(rec.swapPreviews ? "main-front" : "main-back")
                .ignoresSafeArea()
            if rec.dualActive {
                VStack {
                    HStack {
                        Spacer()
                        PreviewView(previewLayer: small)
                            .id(rec.swapPreviews ? "small-back" : "small-front")
                            .frame(width: 120, height: 160)
                            .clipShape(RoundedRectangle(cornerRadius: 12))
                            .overlay(RoundedRectangle(cornerRadius: 12).stroke(.white.opacity(0.6), lineWidth: 1))
                            .onTapGesture { rec.swapPreviews.toggle() }
                            .padding(.top, 64)
                            .padding(.trailing, 12)
                    }
                    Spacer()
                }
            }
        } else {
            VStack(spacing: 12) {
                Image(systemName: "video.slash").font(.largeTitle)
                Text(rec.permissionProblem ?? "Starting camera…").multilineTextAlignment(.center)
                if rec.permissionProblem != nil {
                    Button("Open Settings") {
                        if let url = URL(string: UIApplication.openSettingsURLString) { UIApplication.shared.open(url) }
                    }.buttonStyle(.borderedProminent)
                }
            }
            .foregroundStyle(.white)
            .padding()
        }
    }

    // MARK: Heads-up display

    private var hud: some View {
        VStack(spacing: 10) {
            topBar
            if let warning = rec.thermalWarning {
                pill(warning, systemImage: "thermometer.high", color: .orange)
            }
            if let banner = rec.banner {
                pill(banner, systemImage: "info.circle.fill", color: .blue)
                    .transition(.move(edge: .top).combined(with: .opacity))
            }
            Spacer()
            bottomBar
        }
        .padding(.horizontal, 16)
        .padding(.vertical, 8)
        .animation(.easeInOut, value: rec.banner)
    }

    private var topBar: some View {
        HStack(spacing: 10) {
            HStack(spacing: 6) {
                Circle()
                    .fill(rec.state == .recording ? Color.red : (rec.state == .paused ? Color.yellow : Color.gray))
                    .frame(width: 10, height: 10)
                Text(statusText).font(.subheadline.monospacedDigit().weight(.semibold))
            }
            .padding(.horizontal, 10).padding(.vertical, 6)
            .background(.black.opacity(0.55), in: Capsule())

            Text(rec.dualActive ? "FRONT + BACK" : "BACK CAM")
                .font(.caption2.weight(.bold))
                .padding(.horizontal, 8).padding(.vertical, 5)
                .background(.black.opacity(0.55), in: Capsule())

            Spacer()

            if settings.cloud != .none {
                Image(systemName: uploads.uploadingName != nil ? "icloud.and.arrow.up.fill"
                      : (cloud.active == nil ? "icloud.slash" : "checkmark.icloud"))
                    .padding(8)
                    .background(.black.opacity(0.55), in: Circle())
            }
        }
        .foregroundStyle(.white)
    }

    private var statusText: String {
        switch rec.state {
        case .recording: return "REC \(rec.elapsedText)"
        case .paused: return "PAUSED"
        case .stopped: return "READY"
        }
    }

    private var bottomBar: some View {
        HStack(alignment: .bottom) {
            VStack(alignment: .leading, spacing: 0) {
                Text(rec.speedText).font(.system(size: 44, weight: .bold, design: .rounded).monospacedDigit())
                Text(settings.speedUnit.label).font(.caption.weight(.semibold)).opacity(0.8)
            }
            .frame(minWidth: 70, alignment: .leading)
            .padding(.horizontal, 12).padding(.vertical, 8)
            .background(.black.opacity(0.55), in: RoundedRectangle(cornerRadius: 14))

            Spacer()

            VStack(spacing: 14) {
                HStack(spacing: 14) {
                    if rec.state == .recording {
                        circleButton("lock.fill", label: "Save clip", tint: .orange) { rec.saveClip() }
                        circleButton("pause.fill", label: "Pause") { rec.pause() }
                    } else if rec.state == .paused {
                        circleButton("play.fill", label: "Resume", tint: .green) { rec.start() }
                    }
                }
                recordButton
            }

            Spacer()

            VStack(spacing: 12) {
                if rec.dualActive {
                    circleButton("arrow.triangle.2.circlepath.camera", label: "Swap cameras") { rec.swapPreviews.toggle() }
                }
                circleButton("moon.fill", label: "Dim screen") { rec.toggleDim() }
                circleButton("film.stack", label: "Clips") { showClips = true }
                circleButton("gearshape.fill", label: "Settings") { showSettings = true }
            }
        }
        .foregroundStyle(.white)
    }

    private var recordButton: some View {
        Button {
            if rec.state == .recording { confirmStop = true } else { rec.start() }
        } label: {
            ZStack {
                Circle().stroke(.white, lineWidth: 4).frame(width: 78, height: 78)
                if rec.state == .recording {
                    RoundedRectangle(cornerRadius: 6).fill(.red).frame(width: 30, height: 30)
                } else {
                    Circle().fill(.red).frame(width: 62, height: 62)
                }
            }
        }
        .accessibilityLabel(rec.state == .recording ? "Stop recording" : "Start recording")
    }

    private func circleButton(_ symbol: String, label: String, tint: Color = .white, action: @escaping () -> Void) -> some View {
        Button(action: action) {
            Image(systemName: symbol)
                .font(.system(size: 18, weight: .semibold))
                .foregroundStyle(tint)
                .frame(width: 46, height: 46)
                .background(.black.opacity(0.55), in: Circle())
        }
        .accessibilityLabel(label)
    }

    private func pill(_ text: String, systemImage: String, color: Color) -> some View {
        Label(text, systemImage: systemImage)
            .font(.footnote.weight(.semibold))
            .foregroundStyle(.white)
            .padding(.horizontal, 12).padding(.vertical, 8)
            .background(color.opacity(0.85), in: Capsule())
    }
}

// MARK: - Preview layer host

final class PreviewHostView: UIView {
    var previewLayer: AVCaptureVideoPreviewLayer? {
        didSet {
            guard oldValue !== previewLayer else { return }
            if let old = oldValue, old.superlayer === layer { old.removeFromSuperlayer() }
            if let new = previewLayer {
                layer.addSublayer(new)
                setNeedsLayout()
            }
        }
    }

    override func layoutSubviews() {
        super.layoutSubviews()
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        previewLayer?.frame = bounds
        CATransaction.commit()
    }
}

struct PreviewView: UIViewRepresentable {
    let previewLayer: AVCaptureVideoPreviewLayer

    func makeUIView(context: Context) -> PreviewHostView {
        let view = PreviewHostView()
        view.backgroundColor = .black
        previewLayer.videoGravity = .resizeAspectFill
        view.previewLayer = previewLayer
        return view
    }

    func updateUIView(_ view: PreviewHostView, context: Context) {
        if previewLayer.superlayer !== view.layer {
            view.previewLayer = nil
            view.previewLayer = previewLayer
        }
    }

    static func dismantleUIView(_ view: PreviewHostView, coordinator: ()) {
        view.previewLayer = nil
    }
}
