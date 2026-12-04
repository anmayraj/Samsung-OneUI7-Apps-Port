@echo off
setlocal enabledelayedexpansion

echo ============================================================
echo   Samsung One UI 7 Home Suite Installer (No-Root)
echo   One UI Home v18 + Good Lock Home Up v18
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

echo [1/3] Installing Samsung One UI Home (v18.0.07.59)...
adb install -r -d "release\SamsungOneUIHome-OneUI7-Ported-v18.0.07.59.apk"
if errorlevel 1 (
    echo [ERROR] Failed to install Samsung One UI Home!
    pause
    exit /b 1
)

echo [2/3] Installing Samsung Good Lock Home Up (v18.0.00.36)...
adb install -r -d "release\SamsungHomeUp-OneUI7-Ported-v18.0.00.36.apk"
if errorlevel 1 (
    echo [ERROR] Failed to install Samsung Home Up!
    pause
    exit /b 1
)

echo [3/3] Granting launcher permissions...
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_IMAGES 2>nul
adb shell pm grant com.sec.android.app.launcher android.permission.READ_MEDIA_VIDEO 2>nul
adb shell pm grant com.sec.android.app.launcher android.permission.POST_NOTIFICATIONS 2>nul

echo.
echo ============================================================
echo   SUCCESS! Samsung One UI Home Suite Installed!
echo.
echo   To launch Home Up settings directly:
echo     adb shell am start -n com.samsung.android.app.homestar/.v2.ui.MainActivity
echo.
echo   To set One UI Home as default launcher:
echo     Go to Settings ^> Apps ^> Default apps ^> Home app
echo ============================================================
echo.
pause
