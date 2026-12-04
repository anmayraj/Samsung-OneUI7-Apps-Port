# Samsung Gallery & Photo Editor Port (One UI 7 / Android 11+)

### Status: Completed (Gallery `v15.9.00.45` & Photo Editor `v3.8.24.16`)

Port of Samsung One UI 7 **Gallery** (`com.sec.android.gallery3d`) and **Photo Editor** (`com.sec.android.mimage.photoretouching`) running on non-Samsung Android devices (`minSdk 30`, tested through Android 16 Preview).

### Features
- **Full Gallery Browsing & Albums**: Organizes local photos, videos, albums, and stories via standard Android `MediaStore` + `MANAGE_EXTERNAL_STORAGE`.
- **Integrated Photo Editor**: Editing directly inside Gallery launches Samsung Photo Editor seamlessly once both APKs are installed.
- **No Samsung Framework / Root Required**: Patched `SEM` API calls and system stubs run in standard user-space.

### Release APKs
- `release/SamsungGallery-OneUI7-Ported-v15.9.00.45.apk` (`com.sec.android.gallery3d`, v15.9.00.45)
- `release/SamsungPhotoEditor-OneUI7-Ported-v3.8.24.16.apk` (`com.sec.android.mimage.photoretouching`, v3.8.24.16)
