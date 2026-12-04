import os, shutil, glob

PORT_DIR = r"c:\Users\anmay\ANMAY\galaxy port"
VP_SMALI = os.path.join(PORT_DIR, "videoplayer", "decompiled_videoplayer", "smali")
GALLERY_SMALI = os.path.join(PORT_DIR, "gallery", "decompiled_gallery", "smali")
PE_SMALI5 = os.path.join(PORT_DIR, "gallery", "decompiled_photoeditor", "smali_classes5")
DECOMPILED_STUBS = os.path.join(PORT_DIR, "decompiled_stubs", "smali")

def copy_file(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Copied {os.path.basename(src)} -> {dst}")

def copy_tree(src, dst):
    if os.path.exists(src):
        os.makedirs(dst, exist_ok=True)
        for root, dirs, files in os.walk(src):
            rel = os.path.relpath(root, src)
            target_dir = os.path.join(dst, rel) if rel != "." else dst
            os.makedirs(target_dir, exist_ok=True)
            for f in files:
                shutil.copy2(os.path.join(root, f), os.path.join(target_dir, f))
        print(f"Copied tree {src} -> {dst}")

# 1. Feature stubs
copy_file(os.path.join(DECOMPILED_STUBS, "com/samsung/android/feature/SemFloatingFeature.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/feature/SemFloatingFeature.smali"))
copy_file(os.path.join(DECOMPILED_STUBS, "com/samsung/android/feature/SemCscFeature.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/feature/SemCscFeature.smali"))

# 2. System / Manager stubs
copy_file(os.path.join(DECOMPILED_STUBS, "android/os/SemSystemProperties.smali"),
          os.path.join(VP_SMALI, "android/os/SemSystemProperties.smali"))
copy_file(os.path.join(DECOMPILED_STUBS, "android/app/SemStatusBarManager.smali"),
          os.path.join(VP_SMALI, "android/app/SemStatusBarManager.smali"))
copy_file(os.path.join(DECOMPILED_STUBS, "com/samsung/android/app/SemMultiWindowManager.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/app/SemMultiWindowManager.smali"))
copy_file(os.path.join(GALLERY_SMALI, "com/samsung/android/app/SemDualAppManager.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/app/SemDualAppManager.smali"))
copy_file(os.path.join(DECOMPILED_STUBS, "com/samsung/android/knox/SemPersonaManager.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/knox/SemPersonaManager.smali"))

# 3. View / Window stubs
for f in glob.glob(os.path.join(DECOMPILED_STUBS, "android/view/SemBlurInfo*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "android/view", os.path.basename(f)))
for f in glob.glob(os.path.join(DECOMPILED_STUBS, "com/samsung/android/view/SemWindowManager*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/view", os.path.basename(f)))
for f in glob.glob(os.path.join(DECOMPILED_STUBS, "com/samsung/android/widget/SemTipPopup*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/widget", os.path.basename(f)))

# 4. AllShare tree
copy_tree(os.path.join(GALLERY_SMALI, "com/samsung/android/allshare"),
          os.path.join(VP_SMALI, "com/samsung/android/allshare"))

# 5. Cover tree
copy_tree(os.path.join(DECOMPILED_STUBS, "com/samsung/android/cover"),
          os.path.join(VP_SMALI, "com/samsung/android/cover"))

# 6. Media stubs from PhotoEditor smali_classes5
for f in glob.glob(os.path.join(PE_SMALI5, "com/samsung/android/media/SemAsyncVideoFrameDecoder*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/media", os.path.basename(f)))
for f in glob.glob(os.path.join(PE_SMALI5, "com/samsung/android/media/SemExtendedFormat*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/media", os.path.basename(f)))
for f in glob.glob(os.path.join(PE_SMALI5, "com/samsung/android/media/SemMediaResourceHelper*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/media", os.path.basename(f)))

# 7. MdnieManager and HoverPopupWindow
copy_file(os.path.join(PE_SMALI5, "com/samsung/android/hardware/display/SemMdnieManager.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/hardware/display/SemMdnieManager.smali"))
for f in glob.glob(os.path.join(PE_SMALI5, "com/samsung/android/widget/SemHoverPopupWindow*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/widget", os.path.basename(f)))

# 8. MediaCapture, BackgroundMusic, and OcrData
for f in glob.glob(os.path.join(GALLERY_SMALI, "com/samsung/android/media/mediacapture/SemMediaCapture*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/media/mediacapture", os.path.basename(f)))
copy_file(os.path.join(GALLERY_SMALI, "com/samsung/android/media/SemBackgroundMusic.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/media/SemBackgroundMusic.smali"))
copy_file(os.path.join(GALLERY_SMALI, "com/samsung/android/media/SemFragmentedBackgroundMusic.smali"),
          os.path.join(VP_SMALI, "com/samsung/android/media/SemFragmentedBackgroundMusic.smali"))
for f in glob.glob(os.path.join(GALLERY_SMALI, "com/samsung/android/app/sdk/deepsky/textextraction/result/OcrData*.smali")):
    copy_file(f, os.path.join(VP_SMALI, "com/samsung/android/app/sdk/deepsky/textextraction/result", os.path.basename(f)))

print("=== Phase 2 Completed: All base stubs copied! ===")
