# Samsung Notes — One UI 7 Port

Port of official **Samsung Notes** (`com.samsung.android.app.notes` v4.4.48.15) for non-Samsung Android 14+ devices (Android 14, Android 15, and Android 16 Preview).

---

## 📋 Features Working

- **Offline Note Creation & Editing**: Full local SQLite note store (`notes.db`), instant auto-saving.
- **Rich Text Engine**: Full typography toolbar (font sizes, colors, highlight, alignment, lists, checkboxes).
- **S-Pen & Finger Drawing Canvas**:
  - Full vector ink brush engine with native C++ S-Pen libraries (`libspen*.so`).
  - Fountain pen, marker/highlighter, eraser, lasso tool.
  - Quick colors, custom RGB color wheel, adjustable pen thickness.
  - "Turn on finger drawing" toggle for tablets and phones without an active digitizer stylus.
- **Tablet & Phone One UI 7 Winset Layout**: Dual-pane navigation rail, PDF annotation import, search, recycle bin, folders.
- **No Samsung Account / Knox Requirement**: Cloud sync and proprietary Knox attestation bypassed cleanly.

---

## 🛠️ Technical Architecture & Porting Strategy

Samsung Notes relies heavily on the **SENL (Samsung Experience Note Library)** framework and proprietary S-Pen libraries. To make it run natively on AOSP and third-party Android OEMs:

### 1. SENL Pure Implementations
Samsung architected SENL with factory interfaces that have both `SemImpl` (Samsung One UI firmware) and `PureImpl` (standard AOSP fallback). The factory classes were redirected:
- `ViewCompatImplFactory`: Redirected to `AbsViewCompatImplFactory$ViewCompatPureImpl`.
- `ConfigurationModelCompatImplFactory`: Redirected to `AbsConfigurationModelCompatImplFactory$ConfigurationModelCompatPureImpl`.
- `ClipboardManagerCompatImplFactory`: Redirected to `ClipboardManagerCompatPureImpl`.
- `HoverCompatImplFactory`: Redirected to `HoverCompatPureImpl`.
- `CscFeatureImplFactory`: Redirected to `CscFeatureCompatPureImpl`.
- `DesktopModeCompatImplFactory`: Redirected to `DexModeCompatPureImpl`.
- `DisplayDeviceTypeImplFactory`: Redirected to `DisplayDevicePureCompat`.
- `EmergencyManagerCompatImplFactory`: Redirected to `EmergencyManagerCompatPureImpl`.
- `UserHandleCompatImplFactory`: Redirected to `UserHandleCompatPureImpl`.
- `WindowManagerCompatImplFactory`: Redirected to `WindowManagerCompatPureImpl`.

### 2. Universal `SemShim` Framework Redirection
46 distinct proprietary methods on `Landroid/...` classes (e.g., `View.semSetHoverPopupType`, `View.semSetPointerIcon`, `View.semSetBlurInfo`, `Activity.semExitMultiWindowMode`, `Dialog.semSetAnchor`, `Vibrator.semGetSupportedVibrationType`) were rewritten to call safe static methods on `com.samsung.android.util.SemShim`.

### 3. Build & Platform Fields
Non-Samsung Android runtimes lack Samsung-specific fields on `android.os.Build$VERSION`. These direct field accesses were patched to return constants:
- `Build$VERSION.SEM_PLATFORM_INT` -> `0x27100` (160000, One UI 7)
- `Build$VERSION.SEM_INT` -> `0x27100`
- `Build$VERSION.SEM_FIRST_SDK_INT` -> `0x22` (API 34)
- `SeslBuildReflector$SeslVersionReflector.getField_SEM_PLATFORM_INT()` -> returns `0x27100`

### 4. S-Pen Library Compatibility (`com.samsung.android.spen`)
- `PlatformUtils.isSamsungDevice()` and `isSemDevice()` set to return `true`.
- `SeView.performHapticFeedback()` neutralized to call standard `View.performHapticFeedback(0)` to prevent crashes from missing Samsung haptic APIs.
- `SeView.isSupportDcHaptic()` set to return `false`.

---

## 🚀 Re-building from Scratch

To re-run the entire patch pipeline deterministically:
```bash
python tools/patch_notes_all.py
java -Xmx4096m -jar tools/apktool.jar b notes/decompiled_notes -o notes/SamsungNotes_Ported_Unsigned.apk
java -jar tools/uber-apk-signer.jar -a notes/SamsungNotes_Ported_Unsigned.apk -o release/ --allowResign
```
The output signed APK will be generated at:
`release/SamsungNotes-OneUI7-Ported-v4.4.48.15.apk`
