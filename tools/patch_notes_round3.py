import os, re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")

# 1. Patch PopOverUtils.smali
po_utils = os.path.join(DECOMPILED_DIR, "smali_classes10", "com", "samsung", "android", "support", "senl", "nt", "base", "winset", "app", "popover", "PopOverUtils.smali")
if os.path.exists(po_utils):
    with open(po_utils, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"\.method public static final canSupportSemSetAnchor\(\)Z.*?\.end method",
               """.method public static final canSupportSemSetAnchor()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isPopOverSupportLayout\(Landroid/content/Context;\)Z.*?\.end method",
               """.method public static final isPopOverSupportLayout(Landroid/content/Context;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""", c, flags=re.DOTALL)
    c = re.sub(r"\.method public static final isAbleToSetAnchor\(Landroid/content/Context;\)Z.*?\.end method",
               """.method public static final isAbleToSetAnchor(Landroid/content/Context;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""", c, flags=re.DOTALL)
    with open(po_utils, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched PopOverUtils.smali")

# 2. Patch PopOverActivityWrapper$Builder.smali
builder_smali = os.path.join(DECOMPILED_DIR, "smali_classes10", "com", "samsung", "android", "support", "senl", "nt", "base", "winset", "app", "popover", "PopOverActivityWrapper$Builder.smali")
if os.path.exists(builder_smali):
    with open(builder_smali, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"invoke-virtual\s+\{[^}]+\},\s+Landroid/app/ActivityOptions;->semSetPopOverOptions\(.*?\).*?",
               "# semSetPopOverOptions commented out", c)
    with open(builder_smali, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched PopOverActivityWrapper$Builder.smali")

# 3. Patch PopOverActivityWrapper$ChooserBuilder.smali
chooser_smali = os.path.join(DECOMPILED_DIR, "smali_classes10", "com", "samsung", "android", "support", "senl", "nt", "base", "winset", "app", "popover", "PopOverActivityWrapper$ChooserBuilder.smali")
if os.path.exists(chooser_smali):
    with open(chooser_smali, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"invoke-virtual\s+\{[^}]+\},\s+Landroid/app/ActivityOptions;->semSetChooserPopOverPosition\(.*?\).*?",
               "# semSetChooserPopOverPosition commented out", c)
    with open(chooser_smali, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched PopOverActivityWrapper$ChooserBuilder.smali")

# 4. Patch DrawingToolkitsPopOverUtils.smali
dt_smali = os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "samsung", "android", "support", "senl", "nt", "composer", "main", "base", "presenter", "menu", "ai", "drawing", "common", "DrawingToolkitsPopOverUtils.smali")
if os.path.exists(dt_smali):
    with open(dt_smali, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"invoke-virtual\s+\{[^}]+\},\s+Landroid/app/ActivityOptions;->semSetPopOverOptions\(.*?\).*?",
               "# semSetPopOverOptions commented out", c)
    with open(dt_smali, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched DrawingToolkitsPopOverUtils.smali")

print("All Round 3 PopOver patches applied successfully!")
