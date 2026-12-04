import os, re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")

def replace_in_file(rel_path, pattern, replacement, flags=0):
    full_path = os.path.join(DECOMPILED_DIR, rel_path)
    if not os.path.exists(full_path):
        print(f"[WARN] File not found: {rel_path}")
        return False
    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()
    new_content, count = re.subn(pattern, replacement, content, flags=flags)
    if count > 0:
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"[OK] Patched {rel_path} ({count} replacements)")
        return True
    else:
        print(f"[SKIP] Pattern not matched in {rel_path}")
        return False

print("=== Patching SENL Compat Factories to Pure Implementations ===")

# 1. DesktopModeCompatImplFactory
replace_in_file(
    os.path.join("smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "desktopmode", "DesktopModeCompatImplFactory.smali"),
    r"\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/desktopmode/AbsDesktopModeCompatImplFactory\$IDesktopModeCompatImpl;.*?\.end method",
    """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/desktopmode/AbsDesktopModeCompatImplFactory$IDesktopModeCompatImpl;
    .locals 1
    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/desktopmode/AbsDesktopModeCompatImplFactory$DexModeCompatPureImpl;
    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/desktopmode/AbsDesktopModeCompatImplFactory$DexModeCompatPureImpl;-><init>()V
    return-object v0
.end method""",
    flags=re.DOTALL
)

# 2. DisplayDeviceTypeImplFactory
replace_in_file(
    os.path.join("smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "display", "DisplayDeviceTypeImplFactory.smali"),
    r"\.method public create\(Z\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/display/AbsDisplayDeviceTypeImplFactory\$IDisplayDeviceTypeImpl;.*?\.end method",
    """.method public create(Z)Lcom/samsung/android/support/senl/nt/platform/framework/sem/display/AbsDisplayDeviceTypeImplFactory$IDisplayDeviceTypeImpl;
    .locals 1
    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/display/AbsDisplayDeviceTypeImplFactory$DisplayDevicePureCompat;
    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/display/AbsDisplayDeviceTypeImplFactory$DisplayDevicePureCompat;-><init>()V
    return-object v0
.end method""",
    flags=re.DOTALL
)

# 3. InputMethodCompatImplFactory
replace_in_file(
    os.path.join("smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "view", "InputMethodCompatImplFactory.smali"),
    r"\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsInputMethodCompatImplFactory\$IInputMethodCompatImpl;.*?\.end method",
    """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsInputMethodCompatImplFactory$IInputMethodCompatImpl;
    .locals 1
    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsInputMethodCompatImplFactory$InputMethodCompatPureImpl;
    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsInputMethodCompatImplFactory$InputMethodCompatPureImpl;-><init>()V
    return-object v0
.end method""",
    flags=re.DOTALL
)

# 4. WindowManagerCompatImplFactory
replace_in_file(
    os.path.join("smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "view", "WindowManagerCompatImplFactory.smali"),
    r"\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsWindowManagerCompatImplFactory\$IWindowManagerCompatImpl;.*?\.end method",
    """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsWindowManagerCompatImplFactory$IWindowManagerCompatImpl;
    .locals 1
    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsWindowManagerCompatImplFactory$WindowManagerCompatPureImpl;
    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/view/AbsWindowManagerCompatImplFactory$WindowManagerCompatPureImpl;-><init>()V
    return-object v0
.end method""",
    flags=re.DOTALL
)

print("=== Patching Specific DeX & Search Providers ===")

# 5. SecSearchIndexablesProvider: getSearchContext
replace_in_file(
    os.path.join("smali_classes9", "com", "samsung", "android", "settings", "search", "provider", "SecSearchIndexablesProvider.smali"),
    r"\.method public getSearchContext\(Landroid/content/Context;\)Landroid/content/Context;.*?\.end method",
    """.method public getSearchContext(Landroid/content/Context;)Landroid/content/Context;
    .locals 0
    return-object p1
.end method""",
    flags=re.DOTALL
)

# 6. SeDesktopModeManager: isDesktopMode
replace_in_file(
    os.path.join("smali_classes9", "com", "samsung", "android", "spen", "libse", "SeDesktopModeManager.smali"),
    r"\.method public isDesktopMode\(\)Z.*?\.end method",
    """.method public isDesktopMode()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""",
    flags=re.DOTALL
)

# 7. SdlDesktopModeManager: isDesktopMode
replace_in_file(
    os.path.join("smali_classes9", "com", "samsung", "android", "spen", "libsdl", "SdlDesktopModeManager.smali"),
    r"\.method public isDesktopMode\(\)Z.*?\.end method",
    """.method public isDesktopMode()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""",
    flags=re.DOTALL
)

# 8. SeslConfigurationReflector: isDexEnabled
replace_in_file(
    os.path.join("smali_classes6", "androidx", "reflect", "content", "res", "SeslConfigurationReflector.smali"),
    r"\.method public static isDexEnabled\(Landroid/content/res/Configuration;\)Z.*?\.end method",
    """.method public static isDexEnabled(Landroid/content/res/Configuration;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""",
    flags=re.DOTALL
)

print("=== Neutralizing Direct Configuration Field Reads ===")
for root, dirs, files in os.walk(DECOMPILED_DIR):
    for f in files:
        if f.endswith(".smali"):
            p = os.path.join(root, f)
            with open(p, "r", encoding="utf-8", errors="ignore") as fp:
                txt = fp.read()
            changed = False
            
            if "Landroid/content/res/Configuration;->semDisplayDeviceType:I" in txt:
                txt = re.sub(r"iget\s+([vp]\d+),\s+[vp]\d+,\s+Landroid/content/res/Configuration;->semDisplayDeviceType:I",
                             r"const/4 \1, 0x0", txt)
                changed = True
                
            if "Landroid/content/res/Configuration;->semMobileKeyboardCovered:I" in txt:
                txt = re.sub(r"iget\s+([vp]\d+),\s+[vp]\d+,\s+Landroid/content/res/Configuration;->semMobileKeyboardCovered:I",
                             r"const/4 \1, 0x0", txt)
                changed = True

            if "Landroid/content/res/Configuration;->semDesktopModeEnabled:I" in txt:
                txt = re.sub(r"iget\s+([vp]\d+),\s+[vp]\d+,\s+Landroid/content/res/Configuration;->semDesktopModeEnabled:I",
                             r"const/4 \1, 0x0", txt)
                txt = re.sub(r"iput\s+[vp]\d+,\s+[vp]\d+,\s+Landroid/content/res/Configuration;->semDesktopModeEnabled:I",
                             r"# iput nop", txt)
                changed = True

            if "Landroid/content/res/Configuration;->semIsPopOver()Z" in txt:
                txt = re.sub(r"invoke-virtual\s+\{[vp]\d+\},\s+Landroid/content/res/Configuration;->semIsPopOver\(\)Z\s*\n\s*move-result\s+([vp]\d+)",
                             r"const/4 \1, 0x0", txt)
                changed = True

            if changed:
                with open(p, "w", encoding="utf-8") as fp:
                    fp.write(txt)
                print(f"[OK] Cleaned Configuration->sem in {os.path.relpath(p, DECOMPILED_DIR)}")

print("All DeX and Configuration patches completed successfully!")
