import os
import re

DECOMPILED_DIR = r"c:\Users\anmay\ANMAY\galaxy port\filemanager\decompiled_myfiles"

def ensure_dir(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def write_file(path, content):
    ensure_dir(path)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("[1/5] Generating Samsung Framework Stubs...")

stubs = {
    r"smali\com\samsung\android\app\SemDualAppManager.smali": """\
.class public Lcom/samsung/android/app/SemDualAppManager;
.super Ljava/lang/Object;
.source "SemDualAppManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static isDualAppId(I)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static getDualAppProfileId()I
    .locals 1
    const/4 v0, -0x1
    return v0
.end method
""",

    r"smali\com\samsung\android\desktopmode\SemDesktopModeState.smali": """\
.class public Lcom/samsung/android/desktopmode/SemDesktopModeState;
.super Ljava/lang/Object;
.source "SemDesktopModeState.java"

.field public static final DISABLED:I = 0x0
.field public static final ENABLED:I = 0x1

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public getDisplayType()I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public getEnabled()I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method
""",

    r"smali\com\samsung\android\desktopmode\SemDesktopModeManager.smali": """\
.class public Lcom/samsung/android/desktopmode/SemDesktopModeManager;
.super Ljava/lang/Object;
.source "SemDesktopModeManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public getDesktopModeState()Lcom/samsung/android/desktopmode/SemDesktopModeState;
    .locals 1
    new-instance v0, Lcom/samsung/android/desktopmode/SemDesktopModeState;
    invoke-direct {v0}, Lcom/samsung/android/desktopmode/SemDesktopModeState;-><init>()V
    return-object v0
.end method
""",

    r"smali\com\samsung\android\graphics\spr\SemPathRenderingDrawable.smali": """\
.class public Lcom/samsung/android/graphics/spr/SemPathRenderingDrawable;
.super Landroid/graphics/drawable/Drawable;
.source "SemPathRenderingDrawable.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Landroid/graphics/drawable/Drawable;-><init>()V
    return-void
.end method

.method public getBitmap()Landroid/graphics/Bitmap;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public draw(Landroid/graphics/Canvas;)V
    .locals 0
    return-void
.end method

.method public getOpacity()I
    .locals 1
    const/4 v0, -0x2
    return v0
.end method

.method public setAlpha(I)V
    .locals 0
    return-void
.end method

.method public setColorFilter(Landroid/graphics/ColorFilter;)V
    .locals 0
    return-void
.end method
""",

    r"smali\com\samsung\android\knox\SemRemoteContentManager.smali": """\
.class public Lcom/samsung/android/knox/SemRemoteContentManager;
.super Ljava/lang/Object;
.source "SemRemoteContentManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public moveFiles(ILandroid/net/Uri;II)J
    .locals 2
    const-wide/16 v0, 0x0
    return-wide v0
.end method

.method public moveFiles(ILjava/util/List;Ljava/util/List;I)J
    .locals 2
    const-wide/16 v0, 0x0
    return-wide v0
.end method
""",

    r"smali\com\samsung\android\media\SemBitmapFactory.smali": """\
.class public Lcom/samsung/android/media/SemBitmapFactory;
.super Ljava/lang/Object;
.source "SemBitmapFactory.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static decodeFileDescriptor(Ljava/io/FileDescriptor;Landroid/graphics/BitmapFactory$Options;)Landroid/graphics/Bitmap;
    .locals 1
    invoke-static {p0, p1}, Landroid/graphics/BitmapFactory;->decodeFileDescriptor(Ljava/io/FileDescriptor;Landroid/graphics/BitmapFactory$Options;)Landroid/graphics/Bitmap;
    move-result-object v0
    return-object v0
.end method

.method public static decodeFile(Ljava/lang/String;Landroid/graphics/BitmapFactory$Options;)Landroid/graphics/Bitmap;
    .locals 1
    invoke-static {p0, p1}, Landroid/graphics/BitmapFactory;->decodeFile(Ljava/lang/String;Landroid/graphics/BitmapFactory$Options;)Landroid/graphics/Bitmap;
    move-result-object v0
    return-object v0
.end method

.method public static decodeThumbnailFile(Ljava/lang/String;Landroid/graphics/BitmapFactory$Options;)Landroid/graphics/Bitmap;
    .locals 1
    invoke-static {p0, p1}, Landroid/graphics/BitmapFactory;->decodeFile(Ljava/lang/String;Landroid/graphics/BitmapFactory$Options;)Landroid/graphics/Bitmap;
    move-result-object v0
    return-object v0
.end method
""",

    r"smali\com\samsung\android\media\SemExtendedFormat.smali": """\
.class public Lcom/samsung/android/media/SemExtendedFormat;
.super Ljava/lang/Object;
.source "SemExtendedFormat.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static hasData(Ljava/io/File;Ljava/lang/String;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method
""",

    r"smali\com\samsung\android\os\SemDvfsManager.smali": """\
.class public Lcom/samsung/android/os/SemDvfsManager;
.super Ljava/lang/Object;
.source "SemDvfsManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public setHint(I)V
    .locals 0
    return-void
.end method

.method public acquire(I)V
    .locals 0
    return-void
.end method

.method public acquire()V
    .locals 0
    return-void
.end method

.method public release()V
    .locals 0
    return-void
.end method
""",

    r"smali\com\samsung\android\os\SemTemperatureManager.smali": """\
.class public Lcom/samsung/android/os/SemTemperatureManager;
.super Ljava/lang/Object;
.source "SemTemperatureManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static getThermistor(I)Lcom/samsung/android/os/SemTemperatureManager$Thermistor;
    .locals 1
    new-instance v0, Lcom/samsung/android/os/SemTemperatureManager$Thermistor;
    invoke-direct {v0}, Lcom/samsung/android/os/SemTemperatureManager$Thermistor;-><init>()V
    return-object v0
.end method
""",

    r"smali\com\samsung\android\os\SemTemperatureManager$Thermistor.smali": """\
.class public Lcom/samsung/android/os/SemTemperatureManager$Thermistor;
.super Ljava/lang/Object;
.source "SemTemperatureManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public getTemperature()I
    .locals 1
    const/16 v0, 0x19
    return v0
.end method
""",

    r"smali\com\samsung\android\sepunion\SemEventDelegationManager.smali": """\
.class public Lcom/samsung/android/sepunion/SemEventDelegationManager;
.super Ljava/lang/Object;
.source "SemEventDelegationManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public registerPendingIntent(Landroid/content/IntentFilter;Landroid/app/PendingIntent;ILjava/util/List;)V
    .locals 0
    return-void
.end method

.method public registerContentUri(Landroid/net/Uri;Landroid/app/PendingIntent;)V
    .locals 0
    return-void
.end method
""",

    r"smali\com\samsung\android\widget\SemHoverPopupWindow.smali": """\
.class public Lcom/samsung/android/widget/SemHoverPopupWindow;
.super Ljava/lang/Object;
.source "SemHoverPopupWindow.java"

.method public constructor <init>(Landroid/view/View;)V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public setOffset(II)V
    .locals 0
    return-void
.end method

.method public setTouchable(Z)V
    .locals 0
    return-void
.end method

.method public setGravity(I)V
    .locals 0
    return-void
.end method

.method public setHoverDetectTime(I)V
    .locals 0
    return-void
.end method

.method public setContent(Landroid/view/View;)V
    .locals 0
    return-void
.end method

.method public dismiss()V
    .locals 0
    return-void
.end method

.method public setOnSetContentViewListener(Lcom/samsung/android/widget/SemHoverPopupWindow$OnSetContentViewListener;)V
    .locals 0
    return-void
.end method
""",

    r"smali\com\samsung\android\widget\SemHoverPopupWindow$OnSetContentViewListener.smali": """\
.class public interface abstract Lcom/samsung/android/widget/SemHoverPopupWindow$OnSetContentViewListener;
.super Ljava/lang/Object;
.source "SemHoverPopupWindow.java"

.method public abstract onSetContentView(Landroid/view/View;Lcom/samsung/android/widget/SemHoverPopupWindow;)Z
.end method
""",

    r"smali\com\samsung\android\knox\SemPersonaManager.smali": """\
.class public Lcom/samsung/android/knox/SemPersonaManager;
.super Ljava/lang/Object;
.source "SemPersonaManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static isKnoxId(I)Z
    .locals 0
    const/4 p0, 0x0
    return p0
.end method

.method public static isSecureFolderId(I)Z
    .locals 0
    const/4 p0, 0x0
    return p0
.end method

.method public static getKnoxInfoForApp(Landroid/content/Context;Ljava/lang/String;)Landroid/os/Bundle;
    .locals 0
    new-instance p0, Landroid/os/Bundle;
    invoke-direct {p0}, Landroid/os/Bundle;-><init>()V
    return-object p0
.end method

.method public getMoveToKnoxMenuList(Landroid/content/Context;)Ljava/util/ArrayList;
    .locals 0
    const/4 p0, 0x0
    return-object p0
.end method

.method public getKnoxIds(Z)Ljava/util/List;
    .locals 0
    const/4 p0, 0x0
    return-object p0
.end method
""",

    r"smali\android\content\pm\SemUserInfo.smali": """\
.class public Landroid/content/pm/SemUserInfo;
.super Ljava/lang/Object;
.source "SemUserInfo.java"

.field public id:I
.field public name:Ljava/lang/String;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method
""",

    r"smali\android\os\VibrationEffect$SemMagnitudeType.smali": """\
.class public final enum Landroid/os/VibrationEffect$SemMagnitudeType;
.super Ljava/lang/Enum;
.source "VibrationEffect.java"

.field public static final enum TYPE_MAX:Landroid/os/VibrationEffect$SemMagnitudeType;
.field public static final enum TYPE_MIN:Landroid/os/VibrationEffect$SemMagnitudeType;
.field public static final enum TYPE_TOUCH:Landroid/os/VibrationEffect$SemMagnitudeType;

.method static constructor <clinit>()V
    .locals 5
    new-instance v0, Landroid/os/VibrationEffect$SemMagnitudeType;
    const-string v1, "TYPE_TOUCH"
    const/4 v2, 0x0
    invoke-direct {v0, v1, v2}, Landroid/os/VibrationEffect$SemMagnitudeType;-><init>(Ljava/lang/String;I)V
    sput-object v0, Landroid/os/VibrationEffect$SemMagnitudeType;->TYPE_TOUCH:Landroid/os/VibrationEffect$SemMagnitudeType;
    return-void
.end method

.method private constructor <init>(Ljava/lang/String;I)V
    .locals 0
    invoke-direct {p0, p1, p2}, Ljava/lang/Enum;-><init>(Ljava/lang/String;I)V
    return-void
.end method
"""
}

for rel_path, content in stubs.items():
    full_path = os.path.join(DECOMPILED_DIR, rel_path)
    write_file(full_path, content)
    print(f"  Created stub: {rel_path}")

print("[2/5] Generating SemShim.smali with all 37 exact methods + helpers...")

sem_shim_code = """\
.class public Lcom/samsung/android/util/SemShim;
.super Ljava/lang/Object;
.source "SemShim.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static getSemAll()Landroid/os/UserHandle;
    .locals 1
    invoke-static {}, Landroid/os/Process;->myUserHandle()Landroid/os/UserHandle;
    move-result-object v0
    return-object v0
.end method

.method public static getSemOwner()Landroid/os/UserHandle;
    .locals 1
    invoke-static {}, Landroid/os/Process;->myUserHandle()Landroid/os/UserHandle;
    move-result-object v0
    return-object v0
.end method

.method public static semClearAccessibilityFocus(Ljava/lang/Object;)V
    .locals 0
    return-void
.end method

.method public static semCreatePackageContextAsUser(Ljava/lang/Object;Ljava/lang/String;ILandroid/os/UserHandle;)Landroid/content/Context;
    .locals 1
    :try_start_0
    check-cast p0, Landroid/content/Context;
    invoke-virtual {p0, p1, p2}, Landroid/content/Context;->createPackageContext(Ljava/lang/String;I)Landroid/content/Context;
    move-result-object v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    return-object v0
    :catch_0
    check-cast p0, Landroid/content/Context;
    return-object p0
.end method

.method public static semCreateWaveform(IILandroid/os/VibrationEffect$SemMagnitudeType;)Landroid/os/VibrationEffect;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semForceHideSoftInput(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetAllowStorageCard(Ljava/lang/Object;Landroid/content/ComponentName;)Z
    .locals 1
    const/4 v0, 0x1
    return v0
.end method

.method public static semGetApplicationIconForIconTray(Ljava/lang/Object;Landroid/content/pm/ApplicationInfo;I)Landroid/graphics/drawable/Drawable;
    .locals 1
    :try_start_0
    check-cast p0, Landroid/content/pm/PackageManager;
    invoke-virtual {p0, p1}, Landroid/content/pm/PackageManager;->getApplicationIcon(Landroid/content/pm/ApplicationInfo;)Landroid/graphics/drawable/Drawable;
    move-result-object v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    return-object v0
    :catch_0
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetFontPathOfCurrentFontStyle(Landroid/content/Context;I)Ljava/lang/String;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetHoverPopup(Ljava/lang/Object;Z)Lcom/samsung/android/widget/SemHoverPopupWindow;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetIdentifier(Ljava/lang/Object;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetIntForUser(Landroid/content/ContentResolver;Ljava/lang/String;II)I
    .locals 1
    :try_start_0
    invoke-static {p0, p1, p2}, Landroid/provider/Settings$System;->getInt(Landroid/content/ContentResolver;Ljava/lang/String;I)I
    move-result v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    return v0
    :catch_0
    return p2
.end method

.method public static semGetLidState(Ljava/lang/Object;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetMyUserId()I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetNumberOfSupportedPatterns(Ljava/lang/Object;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetPrefixCharForSpan(Landroid/text/TextPaint;Ljava/lang/CharSequence;[C)[C
    .locals 0
    return-object p2
.end method

.method public static semGetSemUserInfo(Ljava/lang/Object;I)Landroid/content/pm/SemUserInfo;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public static semGetSupportedVibrationType(Ljava/lang/Object;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetSystemFeatureLevel(Ljava/lang/Object;Ljava/lang/String;)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semGetUsers(Ljava/lang/Object;)Ljava/util/List;
    .locals 1
    invoke-static {}, Ljava/util/Collections;->emptyList()Ljava/util/List;
    move-result-object v0
    return-object v0
.end method

.method public static semGetVibrationIndex(I)I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semIsGuestUser(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semIsPopOver(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semIsScreenReaderEnabled(Ljava/lang/Object;)Z
    .locals 1
    :try_start_0
    check-cast p0, Landroid/view/accessibility/AccessibilityManager;
    invoke-virtual {p0}, Landroid/view/accessibility/AccessibilityManager;->isEnabled()Z
    move-result v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    return v0
    :catch_0
    const/4 v0, 0x0
    return v0
.end method

.method public static semManageExternalStorage(Ljava/lang/Object;Ljava/lang/String;I)V
    .locals 0
    return-void
.end method

.method public static semOf(I)Landroid/os/UserHandle;
    .locals 1
    invoke-static {}, Landroid/os/Process;->myUserHandle()Landroid/os/UserHandle;
    move-result-object v0
    return-object v0
.end method

.method public static semOverridePendingTransition(Ljava/lang/Object;II)V
    .locals 1
    :try_start_0
    check-cast p0, Landroid/app/Activity;
    invoke-virtual {p0, p1, p2}, Landroid/app/Activity;->overridePendingTransition(II)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    return-void
.end method

.method public static semRequestAccessibilityFocus(Ljava/lang/Object;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static semSetAnchor(Ljava/lang/Object;II)V
    .locals 0
    return-void
.end method

.method public static semSetAnchor(Ljava/lang/Object;Landroid/view/View;)V
    .locals 0
    return-void
.end method

.method public static semSetAnchor(Ljava/lang/Object;Landroid/view/View;I)V
    .locals 0
    return-void
.end method

.method public static semSetBlurInfo(Ljava/lang/Object;Landroid/view/SemBlurInfo;)V
    .locals 0
    return-void
.end method

.method public static semSetButtonShapeEnabled(Ljava/lang/Object;Z)V
    .locals 0
    return-void
.end method

.method public static semSetChooserPopOverPosition(Ljava/lang/Object;I)Landroid/app/ActivityOptions;
    .locals 0
    check-cast p0, Landroid/app/ActivityOptions;
    return-object p0
.end method

.method public static semSetDefaultPointerIcon(ILandroid/view/PointerIcon;)V
    .locals 0
    return-void
.end method

.method public static semSetHoverPopupType(Ljava/lang/Object;I)V
    .locals 0
    return-void
.end method

.method public static semSetMarginsRelative(Ljava/lang/Object;IIII)V
    .locals 1
    :try_start_0
    check-cast p0, Landroid/view/ViewGroup$MarginLayoutParams;
    invoke-virtual {p0, p1, p2, p3, p4}, Landroid/view/ViewGroup$MarginLayoutParams;->setMargins(IIII)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    return-void
.end method

.method public static semSetPendingIntentAfterUnlock(Ljava/lang/Object;Landroid/app/PendingIntent;Landroid/content/Intent;)V
    .locals 0
    return-void
.end method

.method public static semSetPopOverOptions(Ljava/lang/Object;[I[I[Landroid/graphics/Point;[I)Landroid/app/ActivityOptions;
    .locals 0
    check-cast p0, Landroid/app/ActivityOptions;
    return-object p0
.end method

.method public static semUpdateClipData(Ljava/lang/Object;Landroid/content/ClipData;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method
"""

sem_shim_path = os.path.join(DECOMPILED_DIR, r"smali\com\samsung\android\util\SemShim.smali")
write_file(sem_shim_path, sem_shim_code)
print("  Wrote SemShim.smali successfully.")

print("[3/5] Rewriting framework sem* method calls to SemShim...")

pattern_sem = re.compile(r'invoke-(virtual|static)(/range)?\s+(\{[^}]+\}),\s*Landroid/[a-zA-Z0-9_/$]+;->(sem[a-zA-Z0-9_]+)\(([^)]*)\)([a-zA-Z0-9_/[;]*)')

total_rewrites = 0
files_rewritten = 0

for root, dirs, files in os.walk(DECOMPILED_DIR):
    for f in files:
        if f.endswith('.smali') and f != 'SemShim.smali':
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
            
            def replace_sem(m):
                global total_rewrites
                itype, is_range, regs, name, args, ret = m.groups()
                total_rewrites += 1
                range_str = is_range if is_range else ""
                if itype == 'virtual':
                    new_args = "Ljava/lang/Object;" + args
                else:
                    new_args = args
                return f"invoke-static{range_str} {regs}, Lcom/samsung/android/util/SemShim;->{name}({new_args}){ret}"
            
            new_content, count = pattern_sem.subn(replace_sem, content)
            if count > 0:
                files_rewritten += 1
                with open(path, 'w', encoding='utf-8') as fp:
                    fp.write(new_content)

print(f"  Rewrote {total_rewrites} sem* calls across {files_rewritten} files.")

print("[4/5] Inlining static and instance framework fields...")

re_sem_platform = re.compile(r'sget\s+([vp0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_PLATFORM_INT:I')
re_sem_first = re.compile(r'sget\s+([vp0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_FIRST_SDK_INT:I')
re_sem_int = re.compile(r'sget\s+([vp0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_INT:I')

re_desktop_mode = re.compile(r'iget\s+([vp0-9]+),\s+[vp0-9]+,\s+Landroid/content/res/Configuration;->semDesktopModeEnabled:I')
re_display_type = re.compile(r'iget\s+([vp0-9]+),\s+[vp0-9]+,\s+Landroid/content/res/Configuration;->semDisplayDeviceType:I')

re_sem_all = re.compile(r'sget-object\s+([vp0-9]+),\s+Landroid/os/UserHandle;->SEM_ALL:Landroid/os/UserHandle;')
re_sem_owner = re.compile(r'sget-object\s+([vp0-9]+),\s+Landroid/os/UserHandle;->SEM_OWNER:Landroid/os/UserHandle;')

field_inlines = 0

for root, dirs, files in os.walk(DECOMPILED_DIR):
    for f in files:
        if f.endswith('.smali') and f != 'SemShim.smali':
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
            
            orig = content
            content = re_sem_platform.sub(r'const \1, 0x27100', content)
            content = re_sem_first.sub(r'const/16 \1, 0x22', content)
            content = re_sem_int.sub(r'const/16 \1, 0x7918', content)
            content = re_desktop_mode.sub(r'const/4 \1, 0x0', content)
            content = re_display_type.sub(r'const/4 \1, 0x0', content)
            content = re_sem_all.sub(r'invoke-static {}, Lcom/samsung/android/util/SemShim;->getSemAll()Landroid/os/UserHandle;\n    move-result-object \1', content)
            content = re_sem_owner.sub(r'invoke-static {}, Lcom/samsung/android/util/SemShim;->getSemOwner()Landroid/os/UserHandle;\n    move-result-object \1', content)
            
            if content != orig:
                field_inlines += 1
                with open(path, 'w', encoding='utf-8') as fp:
                    fp.write(content)

print(f"  Inlined fields in {field_inlines} files.")

print("[5/5] Patching Trash provider bypass and EventDelegation...")
pg_c_path = os.path.join(DECOMPILED_DIR, r"smali_classes3\pg\c.smali")
with open(pg_c_path, 'r', encoding='utf-8') as fp:
    pg_content = fp.read()

# Replace method h(I)Z with clean direct-delete:
method_h_pattern = re.compile(r'\.method public static final h\(I\)Z.*?\n\.end method', re.DOTALL)
replacement_h = """.method public static final h(I)Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method"""

if method_h_pattern.search(pg_content):
    pg_content = method_h_pattern.sub(replacement_h, pg_content)
    with open(pg_c_path, 'w', encoding='utf-8') as fp:
        fp.write(pg_content)
    print("  Patched pg/c.smali:h(I)Z -> returns false (Direct Permanent Deletion active)")
else:
    print("  WARNING: Could not find method h(I)Z in pg/c.smali!")

xm_q_path = os.path.join(DECOMPILED_DIR, r"smali_classes3\xm\q.smali")
if os.path.exists(xm_q_path):
    with open(xm_q_path, 'r', encoding='utf-8') as fp:
        xm_q_content = fp.read()
    method_a_pattern = re.compile(r'\.method public static a\(Landroid/content/Context;\)V.*?\n\.end method', re.DOTALL)
    replacement_a = """.method public static a(Landroid/content/Context;)V
    .locals 0

    return-void
.end method"""
    if method_a_pattern.search(xm_q_content):
        xm_q_content = method_a_pattern.sub(replacement_a, xm_q_content)
        with open(xm_q_path, 'w', encoding='utf-8') as fp:
            fp.write(xm_q_content)
        print("  Patched xm/q.smali:a(Context)V -> no-op (Bypassed SemEventDelegationManager NPE)")

print("All modifications completed successfully!")

