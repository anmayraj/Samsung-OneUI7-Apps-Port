# Samsung One UI 7 Apps Port — Installation Guide

This guide covers installation instructions and permission setup for all **10 Samsung One UI 7 ported applications** (+ **Notes Paper Edition**) running on non-Samsung devices on **Android 14, Android 15, and Android 16 (API 34–36)** (with several modules also supporting Android 10–13 as listed below).

---

## 📱 Compatibility Requirements

- **Operating System**: Android 14 (API 34), Android 15 (API 35), or Android 16 Preview (API 36). *(Notes `minSdk 29`, Gallery/Photo Editor `minSdk 30`, Video Player `minSdk 33`, remaining 6 suite apps `minSdk 34`.)*
- **Architecture**: 64-bit ARM (`arm64-v8a`).
- **Root Required?**: **No.** All apps run in user space without root or custom ROMs.
- **Compatibility**: Lenovo, Google Pixel, Motorola, Xiaomi / Redmi / POCO, OnePlus, OPPO, Realme, Sony, ASUS, Nothing, and AOSP / LineageOS ROMs.

---

## 📦 App Package Directory

Place downloaded release APKs in the `release/` folder:

| Application | APK Filename | Package Name | Min Android | Key Permissions |
|---|---|---|---|---|
| **Samsung My Files** | `SamsungMyFiles-OneUI7-Ported-v15.6.03.3.apk` | `com.sec.android.app.myfiles` | Android 14+ | All Files Access (`MANAGE_EXTERNAL_STORAGE`) |
| **Samsung Clock** | `SamsungClock-OneUI7-Ported-v12.5.60.30.apk` | `com.sec.android.app.clockpackage` | Android 14+ | Display over other apps, Alarms & reminders, Notifications, Phone |
| **Samsung Gallery** | `SamsungGallery-OneUI7-Ported-v15.9.00.45.apk` | `com.sec.android.gallery3d` | Android 11+ | All Files Access (`MANAGE_EXTERNAL_STORAGE`) |
| **Samsung Photo Editor** | `SamsungPhotoEditor-OneUI7-Ported-v3.8.24.16.apk` | `com.sec.android.mimage.photoretouching` | Android 11+ | Companion editor invoked from Gallery |
| **Samsung Video Player** | `SamsungVideoPlayer-OneUI7-Ported-v7.3.51.34.apk` | `com.samsung.android.video` | Android 13+ | Media / Storage permission |
| **Samsung Calculator** | `SamsungCalculator-OneUI7-Ported-v12.6.00.35.apk` | `com.sec.android.app.popupcalculator` | Android 14+ | Standard user permissions |
| **Samsung Notes** | `SamsungNotes-OneUI7-Ported-v4.4.48.15.apk` | `com.samsung.android.app.notes` | Android 10+ | Media storage, Microphone (voice notes) |
| **Samsung Notes (Paper Edition)** | `SamsungNotes-PaperEdition-v4.4.48.15.apk` | `com.samsung.android.app.notes` | Android 10+ | Alternate variant (replaces standard Samsung Notes if installed) |
| **Samsung One UI Home** | `SamsungOneUIHome-OneUI7-Ported-v18.0.07.59.apk` | `com.sec.android.app.launcher` | Android 14+ | Default Home app, Media storage, Notifications |
| **Samsung Home Up (Good Lock)** | `SamsungHomeUp-OneUI7-Ported-v18.0.00.36.apk` | `com.samsung.android.app.homestar` | Android 14+ | Standard user permissions (pairs with One UI Home) |
| **Samsung Voice Recorder** | `SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk` | `com.sec.android.app.voicenote` | Android 14+ | Microphone, Media audio, Notifications, All Files Access |

---

## ⚡ Method 1: Automated 1-Click ADB Install (Recommended)

Connect your device via USB with **USB Debugging** enabled:

### Windows (Batch Script or PowerShell)
Run the included installer:
```bat
.\install_all.bat
```

Or run commands manually in PowerShell:
```powershell
# 1. Install all 10 Core Samsung One UI 7 APKs
adb install -r -d release/SamsungMyFiles-OneUI7-Ported-v15.6.03.3.apk
adb install -r -d release/SamsungClock-OneUI7-Ported-v12.5.60.30.apk
adb install -r -d release/SamsungGallery-OneUI7-Ported-v15.9.00.45.apk
adb install -r -d release/SamsungPhotoEditor-OneUI7-Ported-v3.8.24.16.apk
adb install -r -d release/SamsungVideoPlayer-OneUI7-Ported-v7.3.51.34.apk
adb install -r -d release/SamsungCalculator-OneUI7-Ported-v12.6.00.35.apk
adb install -r -d release/SamsungNotes-OneUI7-Ported-v4.4.48.15.apk
adb install -r -d release/SamsungOneUIHome-OneUI7-Ported-v18.0.07.59.apk
adb install -r -d release/SamsungHomeUp-OneUI7-Ported-v18.0.00.36.apk
adb install -r -d release/SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk

# 2. Grant My Files & Gallery storage permissions
adb shell appops set com.sec.android.app.myfiles MANAGE_EXTERNAL_STORAGE allow
adb shell appops set com.sec.android.gallery3d MANAGE_EXTERNAL_STORAGE allow

# 3. Grant Clock overlay, alarms, notifications & phone state
adb shell appops set com.sec.android.app.clockpackage SYSTEM_ALERT_WINDOW allow
adb shell appops set com.sec.android.app.clockpackage SCHEDULE_EXACT_ALARM allow
adb shell pm grant com.sec.android.app.clockpackage android.permission.POST_NOTIFICATIONS
adb shell pm grant com.sec.android.app.clockpackage android.permission.READ_PHONE_STATE

# 4. Grant Samsung Notes media and recording permissions
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_IMAGES 2>$null
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_VIDEO 2>$null
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_AUDIO 2>$null
adb shell pm grant com.samsung.android.app.notes android.permission.RECORD_AUDIO 2>$null

# 5. Grant Launcher permissions
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_IMAGES 2>$null
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_VIDEO 2>$null
adb shell pm grant com.sec.android.app.launcher android.permission.POST_NOTIFICATIONS 2>$null

# 6. Grant Voice Recorder permissions
adb shell pm grant com.sec.android.app.voicenote android.permission.RECORD_AUDIO 2>$null
adb shell pm grant com.sec.android.app.voicenote android.permission.READ_MEDIA_AUDIO 2>$null
adb shell pm grant com.sec.android.app.voicenote android.permission.POST_NOTIFICATIONS 2>$null
adb shell appops set com.sec.android.app.voicenote MANAGE_EXTERNAL_STORAGE allow 2>$null
```

### Linux / macOS / Android Termux (Bash)
```bash
#!/usr/bin/env bash
set -e

echo "Installing Samsung One UI 7 apps..."

adb install -r -d release/SamsungMyFiles-OneUI7-Ported-v15.6.03.3.apk
adb install -r -d release/SamsungClock-OneUI7-Ported-v12.5.60.30.apk
adb install -r -d release/SamsungGallery-OneUI7-Ported-v15.9.00.45.apk
adb install -r -d release/SamsungPhotoEditor-OneUI7-Ported-v3.8.24.16.apk
adb install -r -d release/SamsungVideoPlayer-OneUI7-Ported-v7.3.51.34.apk
adb install -r -d release/SamsungCalculator-OneUI7-Ported-v12.6.00.35.apk
adb install -r -d release/SamsungNotes-OneUI7-Ported-v4.4.48.15.apk
adb install -r -d release/SamsungOneUIHome-OneUI7-Ported-v18.0.07.59.apk
adb install -r -d release/SamsungHomeUp-OneUI7-Ported-v18.0.00.36.apk
adb install -r -d release/SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk

echo "Granting permissions..."
adb shell appops set com.sec.android.app.myfiles MANAGE_EXTERNAL_STORAGE allow
adb shell appops set com.sec.android.gallery3d MANAGE_EXTERNAL_STORAGE allow
adb shell appops set com.sec.android.app.clockpackage SYSTEM_ALERT_WINDOW allow
adb shell appops set com.sec.android.app.clockpackage SCHEDULE_EXACT_ALARM allow
adb shell pm grant com.sec.android.app.clockpackage android.permission.POST_NOTIFICATIONS
adb shell pm grant com.sec.android.app.clockpackage android.permission.READ_PHONE_STATE
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_IMAGES 2>/dev/null || true
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_VIDEO 2>/dev/null || true
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_AUDIO 2>/dev/null || true
adb shell pm grant com.samsung.android.app.notes android.permission.RECORD_AUDIO 2>/dev/null || true
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_IMAGES 2>/dev/null || true
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_VIDEO 2>/dev/null || true
adb shell pm grant com.sec.android.app.launcher android.permission.POST_NOTIFICATIONS 2>/dev/null || true
adb shell pm grant com.sec.android.app.voicenote android.permission.RECORD_AUDIO 2>/dev/null || true
adb shell pm grant com.sec.android.app.voicenote android.permission.READ_MEDIA_AUDIO 2>/dev/null || true
adb shell pm grant com.sec.android.app.voicenote android.permission.POST_NOTIFICATIONS 2>/dev/null || true
adb shell appops set com.sec.android.app.voicenote MANAGE_EXTERNAL_STORAGE allow 2>/dev/null || true

echo "Installation complete!"
```

---

## 🎯 Individual App Installation Commands

### 1. Samsung My Files
```bash
adb install -r -d release/SamsungMyFiles-OneUI7-Ported-v15.6.03.3.apk
adb shell appops set com.sec.android.app.myfiles MANAGE_EXTERNAL_STORAGE allow
```

### 2. Samsung Clock
```bash
adb install -r -d release/SamsungClock-OneUI7-Ported-v12.5.60.30.apk
adb shell appops set com.sec.android.app.clockpackage SYSTEM_ALERT_WINDOW allow
adb shell appops set com.sec.android.app.clockpackage SCHEDULE_EXACT_ALARM allow
adb shell pm grant com.sec.android.app.clockpackage android.permission.POST_NOTIFICATIONS
adb shell pm grant com.sec.android.app.clockpackage android.permission.READ_PHONE_STATE
```

### 3. Samsung Gallery & Photo Editor
*(Photo Editor is the integrated extension invoked when tapping Edit inside Gallery)*
```bash
adb install -r -d release/SamsungGallery-OneUI7-Ported-v15.9.00.45.apk
adb install -r -d release/SamsungPhotoEditor-OneUI7-Ported-v3.8.24.16.apk
adb shell appops set com.sec.android.gallery3d MANAGE_EXTERNAL_STORAGE allow
```

### 4. Samsung Video Player
```bash
adb install -r -d release/SamsungVideoPlayer-OneUI7-Ported-v7.3.51.34.apk
```

### 5. Samsung Calculator
```bash
adb install -r -d release/SamsungCalculator-OneUI7-Ported-v12.6.00.35.apk
```

### 6. Samsung Notes (+ Optional Paper Edition)
```bash
adb install -r -d release/SamsungNotes-OneUI7-Ported-v4.4.48.15.apk
# Or install the Paper Edition variant instead:
# adb install -r -d release/SamsungNotes-PaperEdition-v4.4.48.15.apk
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_IMAGES 2>/dev/null || true
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_VIDEO 2>/dev/null || true
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_AUDIO 2>/dev/null || true
adb shell pm grant com.samsung.android.app.notes android.permission.RECORD_AUDIO 2>/dev/null || true
```
> **Tip for Finger Drawing**: Samsung Notes defaults to active S-Pen stylus input on Galaxy devices. On tablets/phones using touch or capacitive styluses, open a note, tap the **3-dots menu** (top right), and select **"Turn on finger drawing"**.

### 7. Samsung One UI Home Launcher & Good Lock Home Up
```bash
adb install -r -d release/SamsungOneUIHome-OneUI7-Ported-v18.0.07.59.apk
adb install -r -d release/SamsungHomeUp-OneUI7-Ported-v18.0.00.36.apk
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_IMAGES 2>/dev/null || true
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_VIDEO 2>/dev/null || true
adb shell pm grant com.sec.android.app.launcher android.permission.POST_NOTIFICATIONS 2>/dev/null || true
```
> **Setting Default Launcher**: Open device **Settings** > **Apps** > **Default apps** > **Home app** and choose **One UI Home**.  
> **Launch Home Up Directly**:
> ```bash
> adb shell am start -n com.samsung.android.app.homestar/.v2.ui.MainActivity
> ```

### 8. Samsung Voice Recorder
```bash
adb install -r -d release/SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk
adb shell pm grant com.sec.android.app.voicenote android.permission.RECORD_AUDIO 2>/dev/null || true
adb shell pm grant com.sec.android.app.voicenote android.permission.READ_MEDIA_AUDIO 2>/dev/null || true
adb shell pm grant com.sec.android.app.voicenote android.permission.POST_NOTIFICATIONS 2>/dev/null || true
adb shell appops set com.sec.android.app.voicenote MANAGE_EXTERNAL_STORAGE allow 2>/dev/null || true
```

---

## 📲 Method 2: Manual On-Device Installation (No PC)

1. Copy the desired `.apk` files from `release/` to your device storage and tap each to install.
2. Grant the required permissions manually in Android **Settings**:
   - **My Files / Gallery / Voice Recorder**: **Settings** > **Apps** > **Special app access** > **All files access** -> Enable.
   - **Clock**: Enable **Notifications** & **Phone** permissions, then allow **Display over other apps** and **Alarms & reminders** under **Special app access**, and set **Battery** to **Unrestricted**.
   - **Notes & Voice Recorder**: Allow **Microphone** and **Music and audio / Photos and videos** permissions.

---

## ❓ Frequently Asked Questions

#### Q: Can I install this on a stock Samsung Galaxy device?
**A:** No — these ports are specifically patched for **non-Samsung devices**. Stock Samsung firmware already ships system-signed Samsung packages with Samsung framework/Knox preinstalled, which causes signature conflicts.

#### Q: Why does My Files or Gallery need All Files Access?
**A:** Android 11+ Scoped Storage restricts non-media / cross-directory file management unless `MANAGE_EXTERNAL_STORAGE` is granted.
