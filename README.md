# Samsung One UI 7 Complete Apps Suite (Android 14 / 15 / 16 Port — No Root)

[![Android 14+](https://img.shields.io/badge/Android-14%20%7C%2015%20%7C%2016-green.svg)](https://developer.android.com)
[![One UI 7](https://img.shields.io/badge/One%20UI-7.0%20%2F%208.5%20Base-blue.svg)](https://www.samsung.com)
[![No Root Required](https://img.shields.io/badge/Root-Not%20Required-brightgreen.svg)](INSTALL_GUIDE.md)
[![Creator](https://img.shields.io/badge/Creator-Anmay%20(anmayraj)-purple.svg)](https://github.com/anmayraj/Samsung-OneUI7-Apps-Port)

> **A complete, no-root reverse-engineered port of 10 core Samsung One UI 7 applications (+ Notes Paper Edition), patched at the Smali/Dalvik bytecode level to run natively and crash-free on non-Samsung Android devices.**

---

## 📱 Ported Applications Suite

| # | Application | Package Name | Version | Min Android | APK Asset |
|---|---|---|---|---|---|
| 1 | **Samsung My Files** | `com.sec.android.app.myfiles` | `15.6.03.3` | Android 14+ | `SamsungMyFiles-OneUI7-Ported-v15.6.03.3.apk` |
| 2 | **Samsung Clock** | `com.sec.android.app.clockpackage` | `12.5.60.30` | Android 14+ | `SamsungClock-OneUI7-Ported-v12.5.60.30.apk` |
| 3 | **Samsung Gallery** | `com.sec.android.gallery3d` | `15.9.00.45` | Android 11+ | `SamsungGallery-OneUI7-Ported-v15.9.00.45.apk` |
| 4 | **Samsung Photo Editor** | `com.sec.android.mimage.photoretouching` | `3.8.24.16` | Android 11+ | `SamsungPhotoEditor-OneUI7-Ported-v3.8.24.16.apk` |
| 5 | **Samsung Video Player** | `com.samsung.android.video` | `7.3.51.34` | Android 13+ | `SamsungVideoPlayer-OneUI7-Ported-v7.3.51.34.apk` |
| 6 | **Samsung Calculator** | `com.sec.android.app.popupcalculator` | `12.6.00.35` | Android 14+ | `SamsungCalculator-OneUI7-Ported-v12.6.00.35.apk` |
| 7 | **Samsung Notes** | `com.samsung.android.app.notes` | `4.4.48.15` | Android 10+ | `SamsungNotes-OneUI7-Ported-v4.4.48.15.apk` |
| 8 | **Samsung One UI Home** | `com.sec.android.app.launcher` | `18.0.07.59` | Android 14+ | `SamsungOneUIHome-OneUI7-Ported-v18.0.07.59.apk` |
| 9 | **Samsung Home Up (Good Lock)** | `com.samsung.android.app.homestar` | `18.0.00.36` | Android 14+ | `SamsungHomeUp-OneUI7-Ported-v18.0.00.36.apk` |
| 10 | **Samsung Voice Recorder** | `com.sec.android.app.voicenote` | `21.5.95.44` | Android 14+ | `SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk` |

- **Bonus Build:** **Samsung Notes (Paper Edition)** (`v4.4.48.15`, `SamsungNotes-PaperEdition-v4.4.48.15.apk`) is also included as an optional build variant.
- **Downloads:** Download pre-built signed APKs from [**GitHub Releases**](https://github.com/anmayraj/Samsung-OneUI7-Apps-Port/releases).

---

## ✨ App Highlights

- **Samsung Clock (`v12.5.60.30`)**: Full alarm scheduling, Heads-Up Notification (`TYPE_APPLICATION_OVERLAY`) banners with Dismiss/Snooze, lockscreen full-screen alert with tablet/landscape drag-to-dismiss fix, live alarm backgrounds with `SemBlurInfo` shims, AOSP vibration waveforms, World Clock, Stopwatch, and Timers.
- **Samsung Notes (`v4.4.48.15`) + Paper Edition**: Offline local SQLite database, full rich-text editor, vector ink engine (`libspen*.so`) with fountain pen / highlighter / lasso / RGB picker, finger drawing support (`Turn on finger drawing`), PDF annotation import, and tablet navigation rail without Samsung Account or Knox.
- **Samsung My Files (`v15.6.03.3`)**: Full internal/external file management, Recent/Images/Videos/Audio/Documents/Downloads categories, and direct permanent deletion synced cleanly with Android `MediaStore` (bypassing Samsung Recycle Bin `content://sectrash`).
- **Samsung Gallery (`v15.9.00.45`) & Photo Editor (`v3.8.24.16`)**: Full album/media organization paired seamlessly with the integrated One UI Photo Editor extension.
- **Samsung Video Player (`v7.3.51.34`)**: Gesture playback controls, subtitle support, and pop-up/floating video playback via AOSP-patched `SEM` build and `UserHandle` calls.
- **Samsung One UI Home (`v18.0.07.59`) & Good Lock Home Up (`v18.0.00.36`)**: Complete One UI launcher experience paired directly with Good Lock Home Up (DIY Home screen, Task Changer layouts, Gesture animations, Edge panel, Share Manager) with hidden bootclasspath flag lookups neutralized.
- **Samsung Calculator (`v12.6.00.35`)**: Standard/scientific modes, unit converter, and calculation history.
- **Samsung Voice Recorder (`v21.5.95.44`)**: Standard, Interview, and Speech-to-Text UI modes with One UI SEM/Knox framework shims and SDK manifest alignment (`minSdk 34` / `targetSdk 34`).

---

## 🔬 Reverse Engineering & Technical Architecture

Modern Samsung apps built against One UI 7 / Android 15–16 APIs crash immediately on non-Samsung firmware due to missing system services, hidden bootclasspath flags, Samsung platform constants, and signature-level IPC calls. Across the suite, this project resolves those barriers purely in user space:

1. **Universal `SemShim` & Framework Stubs (`stubs_src/`)**: Custom AOSP-safe implementations for missing Samsung SDK classes (`SemFloatingFeature`, `SemCscFeature`, `SemStatusBarManager`, `SemSystemProperties`, `SemWindowManager`, `SemBlurInfo$Builder`, `SemMediaPlayer`, `SemPersonaManager`, `SemTipPopup`, `SemLog`, Cover/SDHMS managers, and `SemShim` reflection/method hooks).
2. **SDK & Hidden Platform Constants**: Rewrote direct field lookups of `Build$VERSION.SEM_INT` / `SEM_PLATFORM_INT` (`0x27100`) and `SEM_FIRST_SDK_INT` (`0x22`), stripped required proprietary `<uses-feature>` / signature metadata requirements, and neutralized hidden bootclasspath flag queries (`com/android/internal/hidden_from_bootclasspath/*`) in One UI Home.
3. **AOSP Windowing, Haptics & Multi-User Fixes**:
   - Converted restricted `TYPE_KEYGUARD_DIALOG` (`0x7d9`) windows to standard `TYPE_APPLICATION_OVERLAY` (`0x7f6`) with safe `WindowManager` exception handling.
   - Rewrote malformed `VibrationEffect.createOneShot(II)` calls into valid `createOneShot(long, int)` signatures.
   - Guarded privileged `IDreamManager.isDreaming()` (`READ_DREAM_STATE`) and replaced `UserHandle.semGetMyUserId` / `sendBroadcastAsUser` calls with standard single-user `Process.myUserHandle()` / `sendBroadcast()`.
4. **SENL Pure Implementations (Samsung Notes)**: Redirected 10 SENL `CompatImplFactory` classes to their built-in `*PureImpl` standard Android classes and neutralized S-Pen Samsung-only haptic calls.

---

## 📥 Quick Installation

For full ADB commands, individual app installs, Shizuku / App Ops steps, and OEM battery tips, see [**INSTALL_GUIDE.md**](INSTALL_GUIDE.md).

### Automated Windows 1-Click Suite Install (ADB)
1. Download the signed APKs from [**GitHub Releases**](https://github.com/anmayraj/Samsung-OneUI7-Apps-Port/releases) into the `release/` folder.
2. Enable **USB Debugging** on your Android 14–16 device.
3. Run:
   ```bat
   .\install_all.bat
   ```
   Or install only the Home + Home Up suite via `.\install_home_suite.bat` or Voice Recorder via `.\install_voicenote.bat`.

---

## 👤 Creator & Credits

**Sole Creator, Reverse Engineer & Developer:** **Anmay (`anmayraj`)**  
All reverse engineering, smali bytecode patching, framework stubs, build pipelines, and testing were created solely by Anmay.

---

## ⚠️ Disclaimer

This is a non-commercial educational reverse-engineering project for Android interoperability on non-Samsung hardware. Original Samsung app copyrights and trademarks belong to Samsung Electronics Co., Ltd.
