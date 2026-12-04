@echo off
setlocal enabledelayedexpansion

echo ============================================================
echo   Samsung Voice Recorder (One UI 7) Installer
echo   Supports Android 14+ (Non-Samsung / AOSP / Pixel / Lenovo)
echo   Version: 21.5.95.44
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

echo [1/1] Installing Samsung Voice Recorder...
adb install -r -d "release\SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk"

echo.
echo Configuring application permissions...
adb shell pm grant com.sec.android.app.voicenote android.permission.RECORD_AUDIO 2>nul
adb shell pm grant com.sec.android.app.voicenote android.permission.READ_MEDIA_AUDIO 2>nul
adb shell pm grant com.sec.android.app.voicenote android.permission.READ_EXTERNAL_STORAGE 2>nul
adb shell pm grant com.sec.android.app.voicenote android.permission.WRITE_EXTERNAL_STORAGE 2>nul
adb shell pm grant com.sec.android.app.voicenote android.permission.POST_NOTIFICATIONS 2>nul
adb shell appops set com.sec.android.app.voicenote MANAGE_EXTERNAL_STORAGE allow 2>nul

echo.
echo ============================================================
echo   SUCCESS! Samsung Voice Recorder Installed Successfully!
echo ============================================================
echo.
pause
