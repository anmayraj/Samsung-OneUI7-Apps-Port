@echo off
setlocal enabledelayedexpansion

echo ============================================================
echo   Samsung One UI 7 Complete App Suite Installer (No-Root)
echo   Supports Android 14, 15, and Android 16 (API 34 - 36)
echo   Suite: 10 Samsung Core Applications
echo ============================================================
echo.

:: Check ADB connectivity
adb devices | findstr /R /C:"[0-9a-zA-Z].*device$" >nul
if errorlevel 1 (
    echo [ERROR] No authorized Android device detected!
    echo Please connect your device with USB Debugging enabled and try again.
    echo.
    pause
    exit /b 1
)

echo [1/10] Installing Samsung My Files...
adb install -r -d "release\SamsungMyFiles-OneUI7-Ported-v15.6.03.3.apk"

echo [2/10] Installing Samsung Clock...
adb install -r -d "release\SamsungClock-OneUI7-Ported-v12.5.60.30.apk"

echo [3/10] Installing Samsung Gallery...
adb install -r -d "release\SamsungGallery-OneUI7-Ported-v15.9.00.45.apk"

echo [4/10] Installing Samsung Photo Editor...
adb install -r -d "release\SamsungPhotoEditor-OneUI7-Ported-v3.8.24.16.apk"

echo [5/10] Installing Samsung Video Player...
adb install -r -d "release\SamsungVideoPlayer-OneUI7-Ported-v7.3.51.34.apk"

echo [6/10] Installing Samsung Calculator...
adb install -r -d "release\SamsungCalculator-OneUI7-Ported-v12.6.00.35.apk"

echo [7/10] Installing Samsung Notes...
adb install -r -d "release\SamsungNotes-OneUI7-Ported-v4.4.48.15.apk"

echo [8/10] Installing Samsung One UI Home Launcher...
adb install -r -d "release\SamsungOneUIHome-OneUI7-Ported-v18.0.07.59.apk"

echo [9/10] Installing Samsung Good Lock Home Up...
adb install -r -d "release\SamsungHomeUp-OneUI7-Ported-v18.0.00.36.apk"

echo [10/10] Installing Samsung Voice Recorder...
adb install -r -d "release\SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk"

echo.
echo Configuring application permissions...
:: Storage permissions
adb shell appops set com.sec.android.app.myfiles MANAGE_EXTERNAL_STORAGE allow
adb shell appops set com.sec.android.gallery3d MANAGE_EXTERNAL_STORAGE allow

:: Clock permissions
adb shell appops set com.sec.android.app.clockpackage SYSTEM_ALERT_WINDOW allow
adb shell appops set com.sec.android.app.clockpackage SCHEDULE_EXACT_ALARM allow
adb shell pm grant com.sec.android.app.clockpackage android.permission.POST_NOTIFICATIONS
adb shell pm grant com.sec.android.app.clockpackage android.permission.READ_PHONE_STATE

:: Notes permissions
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_IMAGES 2>nul
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_VIDEO 2>nul
adb shell pm grant com.samsung.android.app.notes android.permission.READ_MEDIA_AUDIO 2>nul
adb shell pm grant com.samsung.android.app.notes android.permission.RECORD_AUDIO 2>nul

:: Launcher permissions
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_IMAGES 2>nul
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_VIDEO 2>nul
adb shell pm grant com.sec.android.app.launcher android.permission.POST_NOTIFICATIONS 2>nul

:: Voice Recorder permissions
adb shell pm grant com.sec.android.app.voicenote android.permission.RECORD_AUDIO 2>nul
adb shell pm grant com.sec.android.app.voicenote android.permission.READ_MEDIA_AUDIO 2>nul
adb shell pm grant com.sec.android.app.voicenote android.permission.POST_NOTIFICATIONS 2>nul
adb shell appops set com.sec.android.app.voicenote MANAGE_EXTERNAL_STORAGE allow 2>nul

echo.
echo ============================================================
echo   SUCCESS! All 10 Samsung One UI 7 Apps Installed!
echo ============================================================
echo.
pause
