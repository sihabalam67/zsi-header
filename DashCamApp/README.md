# DashCam for iPhone

This app turns an iPhone into a dashcam. It records the road camera and the cabin camera at the same time, overwrites old clips in a loop, notices crashes, and backs clips up to Google Drive or OneDrive.

## Features

| | |
|---|---|
| **Front + back cameras together** | On iPhone XS / XR and newer. Older phones record the road camera only. The small preview can be tapped to swap the two views. |
| **Loop recording** | Video is saved in 1, 3, 5 or 10-minute clips. When the storage limit you choose is reached, the oldest clips are deleted. |
| **Survives crashes and dead batteries** | Video is written to the file every 4 seconds, so a clip is kept even if the phone dies mid-recording. |
| **Records until you press Stop or Pause** | Stopping asks you to confirm. Recording restarts by itself after a phone call or a camera error. If iPhone closes the app, recording resumes when you reopen it. |
| **Alert if iPhone closes the app** | While recording, the app keeps a notification scheduled 90 seconds ahead and keeps pushing it back. If the app is closed, the notification fires, and tapping it restarts recording. |
| **Crash / hard-brake detection** | The motion sensor saves the last 60 seconds and the next 30 seconds. Saved clips are never deleted automatically and upload straight away. |
| **SOS after a big impact** | A 30-second "Are you OK?" countdown. Then a text with your map location opens, addressed to your emergency contact. There's also a button to call emergency services. |
| **Save clip button** | Also works by voice: "Hey Siri, save clip in DashCam". |
| **Text on the video** | Date, time, speed, GPS position and your own label (for example your plate number). |
| **Route log** | A GPX file for each drive, with a map, distance and top speed. |
| **Speed warning** | A sound and a vibration above a speed you choose. |
| **Overheat protection** | When the phone gets hot, the app lowers the frame rate. If it gets very hot, it pauses the cabin camera so the road camera keeps recording. |
| **Dim screen mode** | Darkens the screen to save battery and heat while still recording. |
| **Cloud backup** | Google Drive or OneDrive, whichever you pick. Saved and crash clips upload right away, even on mobile data. Other clips upload on Wi-Fi only, or never, as you choose. |
| **Auto-start in the car** | A Shortcuts automation can start recording when the phone connects to the car's Bluetooth or CarPlay. Siri commands work too: "Start DashCam", "Stop DashCam". |
| **Clip library** | Play, save, share, save to Photos, upload now, delete. Clips also appear in the **Files** app under On My iPhone › DashCam. |

## What iPhone doesn't allow (no app can do these)

- **Video can't keep recording while you're in another app.** When you switch to Uber, YouTube or anything else, iOS pauses the camera for every app. Even FaceTime's video pauses. While you're in another app, DashCam keeps recording:
  - sound
  - your GPS route
  - crash detection

  Video starts again the moment you return to DashCam.
- **iPhone can't show three apps on screen at once**, and floating windows can't use the camera.
- **To get video non-stop while using Uber and YouTube**, mount a second phone, such as an old iPhone, running DashCam.
- When you switch back from another app, YouTube or Uber audio may briefly interrupt DashCam's background sound recording. DashCam starts a new sound file as soon as the interruption ends.

## Installing it on your iPhone

Apple only lets apps onto an iPhone if they're signed. There are three ways to do that.

### Option A: with a Mac (best)
1. Install **Xcode** from the Mac App Store, then [XcodeGen](https://github.com/yonaskolb/XcodeGen) by running `brew install xcodegen`.
2. Run `cd DashCamApp && xcodegen generate`, then open `DashCam.xcodeproj`.
3. In **Signing & Capabilities**, choose your Apple ID as the Team. Change the bundle ID from `com.example.dashcam` to something unique, such as `com.yourname.dashcam`.
4. Plug in your iPhone, select it at the top of the window and press **Run** ▶.
   - With a free Apple ID, the app must be re-installed every 7 days.
   - A paid developer account ($99/year) removes that limit and lets you use TestFlight.

### Option B: no Mac (Windows or Mac)
1. On GitHub, open **Actions › DashCam iOS build** and pick the latest green run. Download **DashCam-unsigned-ipa**.
2. Install **[Sideloadly](https://sideloadly.io)** on your computer and plug in your iPhone.
3. Drag the `.ipa` into Sideloadly and sign in with your Apple ID. It signs and installs the app.
4. On the iPhone, open Settings › General › VPN & Device Management and trust your Apple ID. On iOS 16 and newer, also turn on Settings › Privacy & Security › Developer Mode.
   - With a free Apple ID, re-install every 7 days.

### Option C: publish on the App Store / TestFlight
This needs a paid Apple Developer account.

## Cloud setup (one time, free)

Google and Microsoft require every app to have its own ID before it can upload to your Drive. Paste the IDs into `DashCam/Cloud/CloudProviders.swift`, then rebuild.

**Google Drive**
1. Go to <https://console.cloud.google.com> and create a project.
2. Go to **APIs & Services › Library** and enable the **Google Drive API**.
3. Go to **OAuth consent screen**:
   - Choose External and fill in the app name.
   - Add yourself as a test user.
4. Go to **Credentials › Create credentials › OAuth client ID**:
   - Type: **iOS**.
   - Bundle ID: the same one you used in Xcode.
5. Copy the client ID (`…apps.googleusercontent.com`) into `googleClientID`.

The app only asks for the `drive.file` permission. It can see the files it creates, but nothing else in your Drive.

**OneDrive**
1. Go to <https://entra.microsoft.com> › **App registrations › New registration**.
   - Supported accounts: *Any Entra ID tenant + personal Microsoft accounts*.
2. Go to **Authentication › Add a platform › Mobile and desktop applications**.
   - Add the redirect URI `dashcam-auth://auth`.
3. Copy the **Application (client) ID** into `microsoftClientID`.

Then, in the app, open Settings › Cloud backup and pick a service. Sign in, and clips go into a folder named **DashCam**. You can rename the folder there.

**How much data uploads use:** a 3-minute 1080p road clip is about 140 MB, plus about 50 MB for the cabin camera. Uploading only saved and crash clips is the default.

## Auto-start when you get in the car
1. Open the Shortcuts app and go to **Automation › + › Bluetooth** (choose your car) or **CarPlay**.
2. Choose **Is Connected** and **Run Immediately**.
3. Add the action **Start Dashcam Recording**.

## Legal note
Recording laws differ by place. Many places require passengers, including rideshare passengers, to be told about recording, especially sound. A visible "This vehicle is audio & video recorded" sticker is common. Check your local rules and your rideshare company's policy.

## Code map
```
DashCam/
  App/        App entry point, Siri & Shortcuts actions
  Core/       CameraEngine (both cameras, file segments, text on video), RecordingController,
              ClipStore (loop storage), background sound / GPS / crash services
  Cloud/      Sign-in (OAuth with PKCE, Keychain), Google Drive & OneDrive uploaders, upload queue
  UI/         Camera screen, recordings library, settings, crash/SOS screen
```
