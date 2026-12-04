import os, shutil, re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")
STUBS_SRC_DIR = os.path.join(ROOT_DIR, "stubs", "common", "decompiled_stubs", "smali")
SMALI13_DIR = os.path.join(DECOMPILED_DIR, "smali_classes13")

print("[1/5] Injecting Samsung Framework Stubs into smali_classes13...")
os.makedirs(SMALI13_DIR, exist_ok=True)
if os.path.exists(STUBS_SRC_DIR):
    for root, dirs, files in os.walk(STUBS_SRC_DIR):
        for file in files:
            if file.endswith(".smali"):
                src = os.path.join(root, file)
                rel = os.path.relpath(src, STUBS_SRC_DIR)
                dst = os.path.join(SMALI13_DIR, rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)
    print("  Copied common stubs to smali_classes13.")

# Patch DeviceInfo.smali
print("[2/5] Patching DeviceInfo.smali...")
dev_info = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "support", "DeviceInfo.smali")
if os.path.exists(dev_info):
    with open(dev_info, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(r"\.method public static final isOtherCorpDevice\(\)Z.*?\.end method",
               ".method public static final isOtherCorpDevice()Z\n    .locals 1\n    const/4 v0, 0x0\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isSemDevice\(\)Z.*?\.end method",
               ".method public static final isSemDevice()Z\n    .locals 1\n    const/4 v0, 0x1\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final getSemAPIVersionInt\(I\)I.*?\.end method",
               ".method public static final getSemAPIVersionInt(I)I\n    .locals 1\n    const v0, 0x27100\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final getSemPlatformVersionInt\(I\)I.*?\.end method",
               ".method public static final getSemPlatformVersionInt(I)I\n    .locals 1\n    const v0, 0x27100\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r":try_start_0.*?return-void\n\.end method",
               "const v0, 0x27100\n    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;\n    move-result-object v0\n    sput-object v0, Lcom/samsung/android/support/senl/nt/platform/framework/support/DeviceInfo;->SEM_INT:Ljava/lang/Integer;\n    sput-object v0, Lcom/samsung/android/support/senl/nt/platform/framework/support/DeviceInfo;->SEM_PLATFORM_INT:Ljava/lang/Integer;\n    const/4 v0, 0x0\n    sput v0, Lcom/samsung/android/support/senl/nt/platform/framework/support/DeviceInfo;->misOtherCorpDevice:I\n    return-void\n.end method", c, flags=re.DOTALL)
    with open(dev_info, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("  Patched DeviceInfo.smali")

# Patch DeviceUtils.smali
print("[3/5] Patching DeviceUtils.smali...")
dev_utils = os.path.join(DECOMPILED_DIR, "smali_classes10", "com", "samsung", "android", "support", "senl", "nt", "base", "common", "util", "DeviceUtils.smali")
if os.path.exists(dev_utils):
    with open(dev_utils, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(r"\.method public static final isSpenModel\(\)Z.*?\.end method",
               ".method public static final isSpenModel()Z\n    .locals 1\n    const/4 v0, 0x1\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isSepMainSignature\(Landroid/content/Context;\)Z.*?\.end method",
               ".method public static final isSepMainSignature(Landroid/content/Context;)Z\n    .locals 1\n    const/4 v0, 0x1\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isSepModel\(Landroid/content/Context;\)Z.*?\.end method",
               ".method public static final isSepModel(Landroid/content/Context;)Z\n    .locals 1\n    const/4 v0, 0x1\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isTabletModel\(\)Z.*?\.end method",
               ".method public static final isTabletModel()Z\n    .locals 1\n    const/4 v0, 0x1\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isFlagshipTabletModel\(\)Z.*?\.end method",
               ".method public static final isFlagshipTabletModel()Z\n    .locals 1\n    const/4 v0, 0x1\n    return v0\n.end method", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isSupportedHandWritingRecognition\(Landroid/content/Context;\)Z.*?\.end method",
               ".method public static final isSupportedHandWritingRecognition(Landroid/content/Context;)Z\n    .locals 1\n    const/4 v0, 0x1\n    return v0\n.end method", c, flags=re.DOTALL)
    with open(dev_utils, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("  Patched DeviceUtils.smali")

# Patch HoverCompatImplFactory.smali
print("[4/5] Patching HoverCompatImplFactory.smali...")
hover_factory = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "view", "HoverCompatImplFactory.smali")
if os.path.exists(hover_factory):
    with open(hover_factory, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(r"\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsHoverCompatImplFactory\$IHoverCompatImpl;.*?\.end method",
               ".method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsHoverCompatImplFactory$IHoverCompatImpl;\n    .locals 1\n    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsHoverCompatImplFactory$HoverCompatPureImpl;\n    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsHoverCompatImplFactory$HoverCompatPureImpl;-><init>()V\n    return-object v0\n.end method", c, flags=re.DOTALL)
    with open(hover_factory, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("  Patched HoverCompatImplFactory.smali")

# Patch CscFeatureImplFactory.smali
print("[5/5] Patching CscFeatureImplFactory.smali...")
csc_factory = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "feature", "CscFeatureImplFactory.smali")
if os.path.exists(csc_factory):
    with open(csc_factory, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(r"\.method public final create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/feature/CscFeatureImplFactory\$ICscFeatureCompatImpl;.*?\.end method",
               ".method public final create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/feature/CscFeatureImplFactory$ICscFeatureCompatImpl;\n    .locals 1\n    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/feature/CscFeatureImplFactory$CscFeatureCompatPureImpl;\n    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/feature/CscFeatureImplFactory$CscFeatureCompatPureImpl;-><init>()V\n    return-object v0\n.end method", c, flags=re.DOTALL)
    with open(csc_factory, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("  Patched CscFeatureImplFactory.smali")

# Disable Knox mode in UserHandleCompat
user_handle = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "os", "UserHandleCompat.smali")
if os.path.exists(user_handle):
    with open(user_handle, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(r"\.method public isKnoxMode\(\)Z.*?\.end method",
               ".method public isKnoxMode()Z\n    .locals 1\n    const/4 v0, 0x0\n    return v0\n.end method", c, flags=re.DOTALL)
    with open(user_handle, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("  Patched UserHandleCompat.smali (Knox disabled)")

# Patch AndroidManifest.xml
print("[6/6] Patching AndroidManifest.xml...")
manifest_path = os.path.join(DECOMPILED_DIR, "AndroidManifest.xml")
if os.path.exists(manifest_path):
    with open(manifest_path, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = c.replace('<uses-feature android:name="com.samsung.feature.samsung_experience_mobile"/>',
                  '<uses-feature android:name="com.samsung.feature.samsung_experience_mobile" android:required="false"/>')
    c = c.replace('<uses-library android:name="com.samsung.device" android:required="true"/>',
                  '<uses-library android:name="com.samsung.device" android:required="false"/>')
    with open(manifest_path, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("  Patched AndroidManifest.xml (required=false for Samsung feature & library)")

# Step 7: Patch DeX and Configuration fields
print("[7/9] Patching DeX and Configuration field accesses...")
import subprocess
subprocess.check_call(["python", os.path.join(ROOT_DIR, "tools", "patch_notes_dex_and_config.py")])

# Step 8: Patch Biometrics and Emergency stubs
print("[8/9] Patching Biometrics, UserHandle and Emergency mode...")
subprocess.check_call(["python", os.path.join(ROOT_DIR, "tools", "patch_notes_round2.py")])

# Step 9: Patch PopOver ActivityOptions
print("[9/10] Patching PopOver ActivityOptions...")
subprocess.check_call(["python", os.path.join(ROOT_DIR, "tools", "patch_notes_round3.py")])

# Step 10: Patch Clipboard stubs and controllers
print("[10/11] Patching Clipboard stubs and controllers...")
subprocess.check_call(["python", os.path.join(ROOT_DIR, "tools", "patch_notes_round4.py")])

# Step 11: Patch Build fields, factory pure implementations, and framework shims
print("[11/12] Patching Build fields, factory pure implementations, and framework shims...")
subprocess.check_call(["python", os.path.join(ROOT_DIR, "tools", "patch_notes_round5.py")])

# Step 12: Patch Paper Edition (AGLL low-latency front-buffer rendering, prediction, unbuffered touch, E-Ink paper palette)
print("[12/12] Patching Paper Edition low-latency rendering and E-Ink paper palette...")
subprocess.check_call(["python", os.path.join(ROOT_DIR, "tools", "patch_notes_paper_edition.py")])

print("All Samsung Notes patches applied successfully!")

