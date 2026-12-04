import os, re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")
SMALI13_DIR = os.path.join(DECOMPILED_DIR, "smali_classes13")

# 1. Create SemClipData stub
clip_data_dir = os.path.join(SMALI13_DIR, "com", "samsung", "android", "content", "clipboard", "data")
os.makedirs(clip_data_dir, exist_ok=True)
with open(os.path.join(clip_data_dir, "SemClipData.smali"), "w", encoding="utf-8") as f:
    f.write(""".class public Lcom/samsung/android/content/clipboard/data/SemClipData;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public getClipData()Landroid/content/ClipData;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method
""")
print("[OK] Created SemClipData stub")

# 2. Create SemClipboardManager and OnPasteListener stubs
cb_dir = os.path.join(SMALI13_DIR, "com", "samsung", "android", "content", "clipboard")
os.makedirs(cb_dir, exist_ok=True)
with open(os.path.join(cb_dir, "SemClipboardManager$OnPasteListener.smali"), "w", encoding="utf-8") as f:
    f.write(""".class public interface abstract Lcom/samsung/android/content/clipboard/SemClipboardManager$OnPasteListener;
.super Ljava/lang/Object;

.method public abstract onPaste(Lcom/samsung/android/content/clipboard/data/SemClipData;)V
.end method
""")
print("[OK] Created SemClipboardManager$OnPasteListener stub")

with open(os.path.join(cb_dir, "SemClipboardManager.smali"), "w", encoding="utf-8") as f:
    f.write(""".class public Lcom/samsung/android/content/clipboard/SemClipboardManager;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static getInstance(Landroid/content/Context;)Lcom/samsung/android/content/clipboard/SemClipboardManager;
    .locals 1
    new-instance v0, Lcom/samsung/android/content/clipboard/SemClipboardManager;
    invoke-direct {v0}, Lcom/samsung/android/content/clipboard/SemClipboardManager;-><init>()V
    return-object v0
.end method

.method public isEnabled()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public filterClip(ILcom/samsung/android/content/clipboard/SemClipboardManager$OnPasteListener;)V
    .locals 0
    return-void
.end method
""")
print("[OK] Created SemClipboardManager stub")

# 3. Patch ClipboardManagerCompatImplFactory to PureImpl
cb_factory = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "context", "ClipboardManagerCompatImplFactory.smali")
if os.path.exists(cb_factory):
    with open(cb_factory, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/context/AbsClipboardManagerCompatImplFactory\$IClipboardManagerCompatImpl;.*?\.end method",
               """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/context/AbsClipboardManagerCompatImplFactory$IClipboardManagerCompatImpl;
    .locals 1
    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/context/AbsClipboardManagerCompatImplFactory$ClipboardManagerCompatPureImpl;
    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/context/AbsClipboardManagerCompatImplFactory$ClipboardManagerCompatPureImpl;-><init>()V
    return-object v0
.end method""", c, flags=re.DOTALL)
    with open(cb_factory, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched ClipboardManagerCompatImplFactory.smali")

# 4. Patch setClipboardFilter in ClipboardController files
cc_files = [
    os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "samsung", "android", "support", "senl", "nt", "composer", "main", "base", "presenter", "controller", "ClipboardController.smali"),
    os.path.join(DECOMPILED_DIR, "smali_classes10", "com", "samsung", "android", "support", "senl", "nt", "base", "extension", "stickymemo", "composer", "sip", "ClipboardController.smali"),
    os.path.join(DECOMPILED_DIR, "smali_classes3", "com", "samsung", "android", "support", "senl", "nt", "composer", "main", "base", "presenter", "menu", "ai", "result", "view", "control", "sip", "ClipboardController.smali"),
]
for cc in cc_files:
    if os.path.exists(cc):
        with open(cc, "r", encoding="utf-8") as f:
            c = f.read()
        c = re.sub(r"\.method public (?:final )?setClipboardFilter\(ILjava/lang/String;\)V.*?\.end method",
                   """.method public setClipboardFilter(ILjava/lang/String;)V
    .locals 0
    return-void
.end method""", c, flags=re.DOTALL)
        with open(cc, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"[OK] Patched setClipboardFilter in {os.path.basename(os.path.dirname(cc))}/ClipboardController.smali")

print("All Round 4 Clipboard patches applied successfully!")
