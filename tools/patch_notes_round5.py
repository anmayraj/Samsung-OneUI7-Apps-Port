import os, re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")
SMALI13_DIR = os.path.join(DECOMPILED_DIR, "smali_classes13")

print("=== Starting Notes Round 5 Patches ===")

# -------------------------------------------------------------
# 1. Patch SEM_PLATFORM_INT, SEM_FIRST_SDK_INT, SEM_INT field reads
# -------------------------------------------------------------
build_patches = [
    (re.compile(r'sget(?:-boolean|-byte|-char|-short)?\s+([pv0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_PLATFORM_INT:I'), r'const \1, 0x27100'),
    (re.compile(r'sget(?:-boolean|-byte|-char|-short)?\s+([pv0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_FIRST_SDK_INT:I'), r'const/16 \1, 0x22'),
    (re.compile(r'sget(?:-boolean|-byte|-char|-short)?\s+([pv0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_INT:I'), r'const \1, 0x27100'),
]

patched_fields = 0
for root, _, files in os.walk(DECOMPILED_DIR):
    for f in files:
        if f.endswith(".smali"):
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8", errors="ignore") as fp:
                content = fp.read()
            modified = False
            for pat, repl in build_patches:
                if pat.search(content):
                    content = pat.sub(repl, content)
                    modified = True
            if modified:
                with open(path, "w", encoding="utf-8") as fp:
                    fp.write(content)
                patched_fields += 1
                print(f"[OK] Patched Build field access in: {path}")

print(f"Total files patched for Build fields: {patched_fields}")

# -------------------------------------------------------------
# 2. Patch SeslBuildReflector$SeslVersionReflector.smali
# -------------------------------------------------------------
sesl_reflector = os.path.join(DECOMPILED_DIR, "smali_classes6", "androidx", "reflect", "os", "SeslBuildReflector$SeslVersionReflector.smali")
if os.path.exists(sesl_reflector):
    with open(sesl_reflector, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(
        r'\.method public static getField_SEM_PLATFORM_INT\(\)I.*?\.end method',
        """.method public static getField_SEM_PLATFORM_INT()I
    .locals 1

    const v0, 0x27100

    return v0
.end method""",
        c,
        flags=re.DOTALL
    )
    with open(sesl_reflector, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("[OK] Patched SeslBuildReflector$SeslVersionReflector.smali")

# -------------------------------------------------------------
# 3. Patch ConfigurationModelCompatImplFactory.smali
# -------------------------------------------------------------
config_factory = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "app", "ConfigurationModelCompatImplFactory.smali")
if os.path.exists(config_factory):
    with open(config_factory, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(
        r'\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/app/AbsConfigurationModelCompatImplFactory\$IConfigurationModelCompatImpl;.*?\.end method',
        """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/app/AbsConfigurationModelCompatImplFactory$IConfigurationModelCompatImpl;
    .locals 1

    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/app/AbsConfigurationModelCompatImplFactory$ConfigurationModelCompatPureImpl;

    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/app/AbsConfigurationModelCompatImplFactory$ConfigurationModelCompatPureImpl;-><init>()V

    return-object v0
.end method""",
        c,
        flags=re.DOTALL
    )
    with open(config_factory, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("[OK] Patched ConfigurationModelCompatImplFactory.smali")

# -------------------------------------------------------------
# 4. Patch ViewCompatImplFactory.smali
# -------------------------------------------------------------
view_factory = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "view", "ViewCompatImplFactory.smali")
if os.path.exists(view_factory):
    with open(view_factory, "r", encoding="utf-8") as fp:
        c = fp.read()
    c = re.sub(
        r'\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsViewCompatImplFactory\$IViewCompatImpl;.*?\.end method',
        """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsViewCompatImplFactory$IViewCompatImpl;
    .locals 1

    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsViewCompatImplFactory$ViewCompatPureImpl;

    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsViewCompatImplFactory$ViewCompatPureImpl;-><init>()V

    return-object v0
.end method""",
        c,
        flags=re.DOTALL
    )
    with open(view_factory, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("[OK] Patched ViewCompatImplFactory.smali")

# -------------------------------------------------------------
# 5. Patch PlatformUtils.smali
# -------------------------------------------------------------
platform_utils = os.path.join(DECOMPILED_DIR, "smali_classes9", "com", "samsung", "android", "spen", "libwrapper", "utils", "PlatformUtils.smali")
if os.path.exists(platform_utils):
    with open(platform_utils, "r", encoding="utf-8") as fp:
        c = fp.read()
    
    # isSamsungDevice(Context) -> return true
    c = re.sub(
        r'\.method public static final isSamsungDevice\(Landroid/content/Context;\)Z.*?\.end method',
        """.method public static final isSamsungDevice(Landroid/content/Context;)Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method""",
        c,
        flags=re.DOTALL
    )
    
    # isSemDevice() -> return true
    c = re.sub(
        r'\.method public static final isSemDevice\(\)Z.*?\.end method',
        """.method public static final isSemDevice()Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method""",
        c,
        flags=re.DOTALL
    )

    # isSemDevice(Context) -> return true
    c = re.sub(
        r'\.method public static final isSemDevice\(Landroid/content/Context;\)Z.*?\.end method',
        """.method public static final isSemDevice(Landroid/content/Context;)Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method""",
        c,
        flags=re.DOTALL
    )

    with open(platform_utils, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("[OK] Patched PlatformUtils.smali")

# -------------------------------------------------------------
# 6. Patch SeView.smali
# -------------------------------------------------------------
se_view = os.path.join(DECOMPILED_DIR, "smali_classes9", "com", "samsung", "android", "spen", "libse", "SeView.smali")
if os.path.exists(se_view):
    with open(se_view, "r", encoding="utf-8") as fp:
        c = fp.read()

    # Neutralize performHapticFeedback
    c = re.sub(
        r'\.method public performHapticFeedback\(I\)V.*?\.end method',
        """.method public performHapticFeedback(I)V
    .locals 2

    iget-object v0, p0, Lcom/samsung/android/spen/libse/SeView;->instance:Landroid/view/View;

    if-eqz v0, :cond_0

    const/4 v1, 0x0

    invoke-virtual {v0, v1}, Landroid/view/View;->performHapticFeedback(I)Z

    :cond_0
    return-void
.end method""",
        c,
        flags=re.DOTALL
    )

    # Neutralize isSupportDcHaptic
    c = re.sub(
        r'\.method public isSupportDcHaptic\(\)Z.*?\.end method',
        """.method public isSupportDcHaptic()Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method""",
        c,
        flags=re.DOTALL
    )

    # Neutralize setHoverPopupType
    c = re.sub(
        r'\.method public setHoverPopupType\(I\)V.*?\.end method',
        """.method public setHoverPopupType(I)V
    .locals 0

    return-void
.end method""",
        c,
        flags=re.DOTALL
    )

    # Neutralize setPointerIcon methods
    c = re.sub(
        r'\.method public setPointerIcon\(ILandroid/view/PointerIcon;\)V.*?\.end method',
        """.method public setPointerIcon(ILandroid/view/PointerIcon;)V
    .locals 0

    return-void
.end method""",
        c,
        flags=re.DOTALL
    )

    c = re.sub(
        r'\.method public setPointerIcon\(Landroid/content/Context;I\)V.*?\.end method',
        """.method public setPointerIcon(Landroid/content/Context;I)V
    .locals 0

    return-void
.end method""",
        c,
        flags=re.DOTALL
    )

    c = re.sub(
        r'\.method public setPointerIcon\(Landroid/content/res/Resources;Landroid/graphics/Bitmap;FF\)V.*?\.end method',
        """.method public setPointerIcon(Landroid/content/res/Resources;Landroid/graphics/Bitmap;FF)V
    .locals 0

    return-void
.end method""",
        c,
        flags=re.DOTALL
    )

    with open(se_view, "w", encoding="utf-8") as fp:
        fp.write(c)
    print("[OK] Patched SeView.smali")

# -------------------------------------------------------------
# 7. Add missing methods to SemShim.smali
# -------------------------------------------------------------
sem_shim_path = os.path.join(SMALI13_DIR, "com", "samsung", "android", "util", "SemShim.smali")
with open(sem_shim_path, "r", encoding="utf-8") as fp:
    shim_c = fp.read()

additional_shim_methods = """
.method public static semGetDeviceOwner(Ljava/lang/Object;)Ljava/lang/String;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetSystemFeatureLevel(Ljava/lang/Object;Ljava/lang/String;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semSetUserDataRecoveryEnabled(Ljava/lang/Object;Z)V
    .locals 0
    return-void
.end method

.method public static semGetFontPathOfCurrentFontStyle(Landroid/content/Context;I)Ljava/lang/String;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semSetBiometricType(Ljava/lang/Object;I)Landroid/hardware/biometrics/BiometricPrompt;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetWifiDisplayStatus(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetSituationVolume(Ljava/lang/Object;II)F
    .locals 1
    const/high16 v0, 0x3f800000    # 1.0f
    return v0
.end method

.method public static semGetStreamType(I)I
    .locals 1
    return p0
.end method

.method public static semSeekTo(Ljava/lang/Object;II)V
    .locals 0
    return-void
.end method

.method public static semSetDurationInterval(Ljava/lang/Object;I)V
    .locals 0
    return-void
.end method

.method public static semSetSituationType(Ljava/lang/Object;ILjava/lang/String;)V
    .locals 0
    return-void
.end method

.method public static semGoToSleep(Ljava/lang/Object;J)V
    .locals 0
    return-void
.end method

.method public static semWakeUp(Ljava/lang/Object;JILjava/lang/String;)V
    .locals 0
    return-void
.end method

.method public static semGetIdentifier(Ljava/lang/Object;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetSemUserInfo(Ljava/lang/Object;I)Ljava/lang/Object;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semIsGuestUser(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetNumberOfSupportedPatterns(Ljava/lang/Object;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetPath(Ljava/lang/Object;)Ljava/lang/String;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetHoverPopup(Ljava/lang/Object;Z)Ljava/lang/Object;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semSetPointerIcon(Ljava/lang/Object;ILjava/lang/Object;)V
    .locals 0
    return-void
.end method

.method public static semSetPointerIcon(Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 0
    return-void
.end method

.method public static semIsInputMethodShown(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semSetHoverScrollEnabled(Ljava/lang/Object;Z)V
    .locals 0
    return-void
.end method

.method public static semSetRoundedCorners(Ljava/lang/Object;ILjava/lang/Object;)V
    .locals 0
    return-void
.end method

.method public static semSetAnchor(Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 0
    return-void
.end method

.method public static semSetAnchor(Ljava/lang/Object;Ljava/lang/Object;I)V
    .locals 0
    return-void
.end method

.method public static semExitMultiWindowMode(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semForceHideSoftInput(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetApplicationIconForIconTray(Ljava/lang/Object;Ljava/lang/String;I)Ljava/lang/Object;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetPrefixCharForSpan(Landroid/text/TextPaint;Ljava/lang/CharSequence;[C)[C
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semCreateWaveform(IILjava/lang/Object;)Ljava/lang/Object;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method
"""

# Append missing methods to SemShim if not present
for method_block in additional_shim_methods.strip().split(".method public static "):
    if not method_block.strip():
        continue
    method_name = method_block.split("(")[0].strip()
    if method_name not in shim_c:
        shim_c += f"\n.method public static {method_block}\n"

with open(sem_shim_path, "w", encoding="utf-8") as fp:
    fp.write(shim_c)
print("[OK] Updated SemShim.smali with all required methods")

# -------------------------------------------------------------
# 8. Rewrite remaining direct Landroid/...;->sem calls
# -------------------------------------------------------------
static_methods = {
    'semCreateWaveform',
    'semGetFontPathOfCurrentFontStyle',
    'semGetIntForUser',
    'semGetPrefixCharForSpan',
    'semGetStreamType',
    'semGetVibrationIndex'
}

pattern = re.compile(r'invoke-(virtual|static)(/range)?\s+(\{[^}]+\}),\s*Landroid/[a-zA-Z0-9_/$]+;->(sem[a-zA-Z0-9_]+)\(([^)]*)\)([a-zA-Z0-9_/[;]*)')

total_rewrites = 0
files_modified = 0

for root, _, files in os.walk(DECOMPILED_DIR):
    for f in files:
        if f.endswith('.smali') and f != 'SemShim.smali':
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
            
            def replace_call(m):
                global total_rewrites
                itype, is_range, regs, name, args, ret = m.groups()
                range_str = is_range if is_range else ""
                
                # Check if this method exists in SemShim
                # If virtual, first arg is Ljava/lang/Object;
                if itype == 'virtual':
                    # If args is empty
                    if args:
                        new_args = "Ljava/lang/Object;" + args
                    else:
                        new_args = "Ljava/lang/Object;"
                else:
                    new_args = args
                
                total_rewrites += 1
                return f"invoke-static{range_str} {regs}, Lcom/samsung/android/util/SemShim;->{name}({new_args}){ret}"
            
            new_content, count = pattern.subn(replace_call, content)
            if count > 0:
                files_modified += 1
                with open(path, 'w', encoding='utf-8') as fp:
                    fp.write(new_content)

print(f"[OK] Rewrote {total_rewrites} framework sem calls across {files_modified} files")
print("=== Notes Round 5 Complete ===")
