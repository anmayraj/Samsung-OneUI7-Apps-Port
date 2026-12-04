#!/usr/bin/env python3
"""
Samsung Voice Recorder (One UI 7 / Android 15/16 Base) - Automated Build & Patch Pipeline
Ported for Non-Samsung Android 14+ Devices (AOSP, Pixel, Lenovo, Motorola, Xiaomi, OnePlus)

Target Package: com.sec.android.app.voicenote
Version: 21.5.95.44 (2021595440)
"""

import os
import sys
import shutil
import re
import subprocess

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOOLS_DIR = os.path.join(ROOT_DIR, "tools")
VOICENOTE_DIR = os.path.join(ROOT_DIR, "voicenote")
DECOMPILED_DIR = os.path.join(VOICENOTE_DIR, "decompiled_voicenote")
OUTPUT_APK_UNSIGNED = os.path.join(VOICENOTE_DIR, "SamsungVoiceRecorder_Ported_Unsigned.apk")
RELEASE_DIR = os.path.join(ROOT_DIR, "release")
RELEASE_APK = os.path.join(RELEASE_DIR, "SamsungVoiceRecorder-OneUI7-Ported-v21.5.95.44.apk")
APKTOOL_JAR = os.path.join(TOOLS_DIR, "apktool.jar")
UBER_SIGNER_JAR = os.path.join(TOOLS_DIR, "uber-apk-signer.jar")
FILEMANAGER_SMALI = os.path.join(ROOT_DIR, "filemanager", "decompiled_myfiles", "smali")
GALLERY_SMALI = os.path.join(ROOT_DIR, "gallery", "decompiled_gallery", "smali")

def ensure_dir(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def write_file(path, content):
    ensure_dir(path)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def run_cmd(cmd, cwd=ROOT_DIR):
    print(f"[*] Running: {cmd}")
    res = subprocess.run(cmd, shell=True, cwd=cwd)
    if res.returncode != 0:
        print(f"[!] Error: Command exited with code {res.returncode}")
        sys.exit(res.returncode)

def patch_manifest_and_yml():
    print("=" * 60)
    print(" [1/6] Patching apktool.yml & AndroidManifest.xml")
    print("=" * 60)
    
    # 1. Patch apktool.yml
    yml_path = os.path.join(DECOMPILED_DIR, "apktool.yml")
    with open(yml_path, "r", encoding="utf-8") as f:
        yml = f.read()
    yml = re.sub(r'minSdkVersion:\s*35', 'minSdkVersion: 34', yml)
    yml = re.sub(r'targetSdkVersion:\s*37', 'targetSdkVersion: 34', yml)
    with open(yml_path, "w", encoding="utf-8") as f:
        f.write(yml)
    print("  Updated apktool.yml to minSdkVersion: 34, targetSdkVersion: 34")

    # 2. Patch AndroidManifest.xml
    manifest_path = os.path.join(DECOMPILED_DIR, "AndroidManifest.xml")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = f.read()
    
    manifest = manifest.replace('compileSdkVersion="37"', 'compileSdkVersion="34"')
    manifest = manifest.replace('compileSdkVersionCodename="17"', 'compileSdkVersionCodename="14"')
    manifest = manifest.replace('platformBuildVersionCode="37"', 'platformBuildVersionCode="34"')
    manifest = manifest.replace('platformBuildVersionName="17"', 'platformBuildVersionName="14"')

    # Mark Samsung proprietary features as optional
    manifest = re.sub(
        r'<uses-feature\s+android:name="com\.samsung\.android\.api\.version\.3701"\s*/>',
        r'<uses-feature android:name="com.samsung.android.api.version.3701" android:required="false"/>',
        manifest
    )
    manifest = re.sub(
        r'<uses-feature\s+android:name="com\.samsung\.feature\.samsung_experience_mobile"\s*/>',
        r'<uses-feature android:name="com.samsung.feature.samsung_experience_mobile" android:required="false"/>',
        manifest
    )

    with open(manifest_path, "w", encoding="utf-8") as f:
        f.write(manifest)
    print("  Updated AndroidManifest.xml successfully.")

def copy_framework_stubs():
    print("=" * 60)
    print(" [2/6] Copying & Injecting SEM / Knox Framework Stubs")
    print("=" * 60)

    # Relative paths to copy from filemanager smali root into voicenote smali root
    stub_rel_dirs = [
        os.path.join("com", "samsung", "android", "feature"),
        os.path.join("com", "samsung", "android", "util"),
        os.path.join("com", "samsung", "android", "desktopmode"),
        os.path.join("com", "samsung", "android", "view"),
        os.path.join("com", "samsung", "android", "widget"),
        os.path.join("com", "samsung", "android", "knox"),
        os.path.join("com", "samsung", "android", "app"),
        os.path.join("com", "samsung", "android", "media"),
        os.path.join("com", "samsung", "android", "cover"),
        os.path.join("android", "app"),
        os.path.join("android", "os"),
        os.path.join("android", "view"),
        os.path.join("android", "widget"),
    ]

    copied_count = 0
    dst_root = os.path.join(DECOMPILED_DIR, "smali")

    for rel_d in stub_rel_dirs:
        src_d = os.path.join(FILEMANAGER_SMALI, rel_d)
        if not os.path.exists(src_d):
            continue
        for root, dirs, files in os.walk(src_d):
            rel_from_src_root = os.path.relpath(root, FILEMANAGER_SMALI)
            target_dir = os.path.join(dst_root, rel_from_src_root)
            os.makedirs(target_dir, exist_ok=True)
            for f in files:
                if f.endswith(".smali"):
                    shutil.copy2(os.path.join(root, f), os.path.join(target_dir, f))
                    copied_count += 1

    # Copy SemEnterpriseDeviceManager from gallery
    gallery_edm = os.path.join(GALLERY_SMALI, "com", "samsung", "android", "knox", "SemEnterpriseDeviceManager.smali")
    if os.path.exists(gallery_edm):
        dst_edm = os.path.join(dst_root, "com", "samsung", "android", "knox", "SemEnterpriseDeviceManager.smali")
        ensure_dir(dst_edm)
        shutil.copy2(gallery_edm, dst_edm)
        copied_count += 1

    print(f"  Copied {copied_count} base SEM/Knox stubs.")

    # Write additional specific stubs needed for Voice Note
    additional_stubs = {
        os.path.join("smali", "com", "samsung", "android", "nfc", "adapter", "SamsungNfcAdapter.smali"): """\
.class public Lcom/samsung/android/nfc/adapter/SamsungNfcAdapter;
.super Ljava/lang/Object;
.source "SamsungNfcAdapter.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static getDefaultAdapter(Landroid/content/Context;)Lcom/samsung/android/nfc/adapter/SamsungNfcAdapter;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public enable()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public enableReaderOption(Z)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "chimera", "genie", "SemSmartMemoryManager.smali"): """\
.class public Lcom/samsung/android/chimera/genie/SemSmartMemoryManager;
.super Ljava/lang/Object;
.source "SemSmartMemoryManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static getInstance(Landroid/content/Context;)Lcom/samsung/android/chimera/genie/SemSmartMemoryManager;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method

.method public prepare()V
    .locals 0
    return-void
.end method

.method public request(Lcom/samsung/android/chimera/genie/SemMemRequest;)V
    .locals 0
    return-void
.end method

.method public release()V
    .locals 0
    return-void
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "chimera", "genie", "SemMemRequest.smali"): """\
.class public Lcom/samsung/android/chimera/genie/SemMemRequest;
.super Ljava/lang/Object;
.source "SemMemRequest.java"

.method public constructor <init>(II)V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "media", "SemHiddenSoundManager.smali"): """\
.class public Lcom/samsung/android/media/SemHiddenSoundManager;
.super Ljava/lang/Object;
.source "SemHiddenSoundManager.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static setPlaybackRecorderVolume(I)V
    .locals 0
    return-void
.end method

.method public static setPlaybackRecorderPackage(I)V
    .locals 0
    return-void
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "media", "SemMediaPlayer$AudioEraserConfig.smali"): """\
.class public Lcom/samsung/android/media/SemMediaPlayer$AudioEraserConfig;
.super Ljava/lang/Object;
.source "SemMediaPlayer.java"

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "media", "SemMediaPlayer$OnSeekCompleteListener.smali"): """\
.class public interface abstract Lcom/samsung/android/media/SemMediaPlayer$OnSeekCompleteListener;
.super Ljava/lang/Object;
.source "SemMediaPlayer.java"

.method public abstract onSeekComplete(Lcom/samsung/android/media/SemMediaPlayer;)V
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "voicerecognition", "WakeupAudioListener.smali"): """\
.class public interface abstract Lcom/samsung/android/voicerecognition/WakeupAudioListener;
.super Ljava/lang/Object;
""",

        os.path.join("smali", "com", "samsung", "android", "voicerecognition", "WakeupAudio.smali"): """\
.class public Lcom/samsung/android/voicerecognition/WakeupAudio;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static prepareWakeupAudioBuffer(Landroid/content/Context;Lcom/samsung/android/voicerecognition/WakeupAudioListener;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static startWakeupAudioBuffer()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public static stopWakeupAudioBuffer()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "recognizer", "ondevice", "stt", "func", "LangPackServiceManager.smali"): """\
.class public Lcom/samsung/android/recognizer/ondevice/stt/func/LangPackServiceManager;
.super Ljava/lang/Object;

.method public constructor <init>(Landroid/content/Context;Ljava/lang/String;)V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method
""",

        os.path.join("smali", "com", "samsung", "android", "recognizer", "ondevice", "stt", "OnDeviceSttRecognizerFactory.smali"): """\
.class public Lcom/samsung/android/recognizer/ondevice/stt/OnDeviceSttRecognizerFactory;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static getFactory(Ljava/util/function/Supplier;Ljava/nio/file/Path;)Ljava/util/function/Supplier;
    .locals 1
    const/4 v0, 0x0
    return-object v0
.end method
"""
    }

    for rel_path, code in additional_stubs.items():
        full_p = os.path.join(DECOMPILED_DIR, rel_path)
        write_file(full_p, code)
    print(f"  Injected {len(additional_stubs)} specialized voice recorder stubs.")

    # Enhance SemBlurInfo$Builder methods
    blur_builder_path = os.path.join(dst_root, "android", "view", "SemBlurInfo$Builder.smali")
    if os.path.exists(blur_builder_path):
        with open(blur_builder_path, "r", encoding="utf-8") as fp:
            blur_code = fp.read()
        needed_methods = [
            ("setBackgroundCornerRadius(F)", """.method public setBackgroundCornerRadius(F)Landroid/view/SemBlurInfo$Builder;
    .locals 0
    return-object p0
.end method
"""),
            ("setBackgroundCornerRadius(FFFF)", """.method public setBackgroundCornerRadius(FFFF)Landroid/view/SemBlurInfo$Builder;
    .locals 0
    return-object p0
.end method
"""),
            ("setBackgroundColor(I)", """.method public setBackgroundColor(I)Landroid/view/SemBlurInfo$Builder;
    .locals 0
    return-object p0
.end method
"""),
            ("setCanvasScale(I)", """.method public setCanvasScale(I)Landroid/view/SemBlurInfo$Builder;
    .locals 0
    return-object p0
.end method
""")
        ]
        for sig, smali_block in needed_methods:
            if sig not in blur_code:
                blur_code += "\n" + smali_block
        with open(blur_builder_path, "w", encoding="utf-8") as fp:
            fp.write(blur_code)
        print("  Verified SemBlurInfo$Builder corner radius & canvas scale methods.")

    # Enhance SemMediaPlayer with missing methods & VOICE_PREFERRED_CONFIG
    smp_path = os.path.join(dst_root, "com", "samsung", "android", "media", "SemMediaPlayer.smali")
    if os.path.exists(smp_path):
        with open(smp_path, "r", encoding="utf-8") as fp:
            smp_code = fp.read()
        
        # Add field if missing
        if "VOICE_PREFERRED_CONFIG" not in smp_code:
            smp_code = smp_code.replace(".super Ljava/lang/Object;", """.super Ljava/lang/Object;

# static fields
.field public static VOICE_PREFERRED_CONFIG:Lcom/samsung/android/media/SemMediaPlayer$AudioEraserConfig;

.method static constructor <clinit>()V
    .locals 1
    new-instance v0, Lcom/samsung/android/media/SemMediaPlayer$AudioEraserConfig;
    invoke-direct {v0}, Lcom/samsung/android/media/SemMediaPlayer$AudioEraserConfig;-><init>()V
    sput-object v0, Lcom/samsung/android/media/SemMediaPlayer;->VOICE_PREFERRED_CONFIG:Lcom/samsung/android/media/SemMediaPlayer$AudioEraserConfig;
    return-void
.end method
""")
        
        needed_smp_methods = [
            ("setAudioEraserConfig", """.method public setAudioEraserConfig(Lcom/samsung/android/media/SemMediaPlayer$AudioEraserConfig;)V
    .locals 0
    return-void
.end method
"""),
            ("setOnSeekCompleteListener", """.method public setOnSeekCompleteListener(Lcom/samsung/android/media/SemMediaPlayer$OnSeekCompleteListener;)V
    .locals 0
    return-void
.end method
"""),
            ("setParameter(ILjava/lang/String;)Z", """.method public setParameter(ILjava/lang/String;)Z
    .locals 0
    const/4 p1, 0x1
    return p1
.end method
"""),
            ("getPlaybackParams()Landroid/media/PlaybackParams;", """.method public getPlaybackParams()Landroid/media/PlaybackParams;
    .locals 1
    new-instance v0, Landroid/media/PlaybackParams;
    invoke-direct {v0}, Landroid/media/PlaybackParams;-><init>()V
    return-object v0
.end method
"""),
            ("setPlaybackParams(Landroid/media/PlaybackParams;)V", """.method public setPlaybackParams(Landroid/media/PlaybackParams;)V
    .locals 0
    return-void
.end method
"""),
            ("reset()V", """.method public reset()V
    .locals 0
    return-void
.end method
""")
        ]
        for sig, smali_block in needed_smp_methods:
            if sig not in smp_code:
                smp_code += "\n" + smali_block
        with open(smp_path, "w", encoding="utf-8") as fp:
            fp.write(smp_code)
        print("  Enhanced SemMediaPlayer with AudioEraserConfig & PlaybackParams methods.")

def inject_sem_shim():
    print("=" * 60)
    print(" [3/6] Injecting Comprehensive SemShim")
    print("=" * 60)

    shim_path = os.path.join(DECOMPILED_DIR, "smali", "com", "samsung", "android", "util", "SemShim.smali")
    
    src_shim = os.path.join(FILEMANAGER_SMALI, "com", "samsung", "android", "util", "SemShim.smali")
    if os.path.exists(src_shim):
        ensure_dir(shim_path)
        shutil.copy2(src_shim, shim_path)
        print("  Copied SemShim.smali from filemanager stubs.")
    else:
        print("[!] Warning: source SemShim not found!")

def rewrite_sem_calls_and_inlines():
    print("=" * 60)
    print(" [4/6] Rewriting Framework Calls to SemShim & Inlining Build Constants")
    print("=" * 60)

    pattern_sem = re.compile(r'invoke-(virtual|static)(/range)?\s+(\{[^}]*\})\s*,\s*Landroid/[a-zA-Z0-9_/$]+;->(sem[a-zA-Z0-9_]+)\(([^)]*)\)([a-zA-Z0-9_/[;]*)')
    
    re_sem_platform = re.compile(r'sget\s+([vp0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_PLATFORM_INT:I')
    re_sem_first = re.compile(r'sget\s+([vp0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_FIRST_SDK_INT:I')
    re_sem_int = re.compile(r'sget\s+([vp0-9]+),\s+Landroid/os/Build\$VERSION;->SEM_INT:I')
    re_desktop_mode = re.compile(r'iget\s+([vp0-9]+),\s+[vp0-9]+,\s+Landroid/content/res/Configuration;->semDesktopModeEnabled:I')
    re_desktop_put = re.compile(r'iput\s+[vp0-9]+,\s+[vp0-9]+,\s+Landroid/content/res/Configuration;->semDesktopModeEnabled:I')
    re_button_shape = re.compile(r'iget\s+([vp0-9]+),\s+[vp0-9]+,\s+Landroid/content/res/Configuration;->semButtonShapeEnabled:I')
    re_display_type = re.compile(r'iget\s+([vp0-9]+),\s+[vp0-9]+,\s+Landroid/content/res/Configuration;->semDisplayDeviceType:I')
    re_sem_all = re.compile(r'sget-object\s+([vp0-9]+),\s+Landroid/os/UserHandle;->SEM_ALL:Landroid/os/UserHandle;')
    re_sem_owner = re.compile(r'sget-object\s+([vp0-9]+),\s+Landroid/os/UserHandle;->SEM_OWNER:Landroid/os/UserHandle;')

    total_rewrites = 0
    total_inlines = 0

    for root, dirs, files in os.walk(DECOMPILED_DIR):
        if not any(s in root for s in ['smali', 'smali_classes2', 'smali_classes3']):
            continue
        for f in files:
            if f.endswith('.smali') and f != 'SemShim.smali':
                path = os.path.join(root, f)
                with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                    content = fp.read()
                
                orig = content
                
                # 1. Rewrite sem* methods
                def replace_sem(m):
                    nonlocal total_rewrites
                    itype, is_range, regs, name, args, ret = m.groups()
                    total_rewrites += 1
                    range_str = is_range if is_range else ""
                    if itype == 'virtual':
                        new_args = "Ljava/lang/Object;" + args
                    else:
                        new_args = args
                    return f"invoke-static{range_str} {regs}, Lcom/samsung/android/util/SemShim;->{name}({new_args}){ret}"

                content = pattern_sem.sub(replace_sem, content)

                # 2. Inlines
                content = re_sem_platform.sub(r'const \1, 0x27100', content)
                content = re_sem_first.sub(r'const/16 \1, 0x22', content)
                content = re_sem_int.sub(r'const/16 \1, 0x7918', content)
                content = re_desktop_mode.sub(r'const/4 \1, 0x0', content)
                content = re_desktop_put.sub(r'# inlined iput semDesktopModeEnabled', content)
                content = re_button_shape.sub(r'const/4 \1, 0x0', content)
                content = re_display_type.sub(r'const/4 \1, 0x0', content)
                content = re_sem_all.sub(r'invoke-static {}, Lcom/samsung/android/util/SemShim;->getSemAll()Landroid/os/UserHandle;\n    move-result-object \1', content)
                content = re_sem_owner.sub(r'invoke-static {}, Lcom/samsung/android/util/SemShim;->getSemOwner()Landroid/os/UserHandle;\n    move-result-object \1', content)

                if content != orig:
                    total_inlines += 1
                    with open(path, 'w', encoding='utf-8') as fp:
                        fp.write(content)

    print(f"  Rewrote {total_rewrites} sem* calls and performed inlines across {total_inlines} files.")

    # Ensure every single call to SemShim has a concrete implementation
    ensure_all_shim_signatures()

def ensure_all_shim_signatures():
    pattern = re.compile(r'Lcom/samsung/android/util/SemShim;->([a-zA-Z0-9_]+)\(([^)]*)\)(\S+)')
    signatures = set()
    for root, dirs, files in os.walk(DECOMPILED_DIR):
        for f in files:
            if f.endswith('.smali') and f != 'SemShim.smali':
                path = os.path.join(root, f)
                with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                    for line in fp:
                        m = pattern.search(line)
                        if m:
                            name, args, ret = m.groups()
                            if ('L' in ret) and not ret.endswith(';'):
                                ret += ';'
                            signatures.add((name, args, ret))

    shim_file = os.path.join(DECOMPILED_DIR, r'smali\com\samsung\android\util\SemShim.smali')
    src_shim = os.path.join(FILEMANAGER_SMALI, "com", "samsung", "android", "util", "SemShim.smali")
    shutil.copy2(src_shim, shim_file)
    with open(shim_file, 'r', encoding='utf-8') as fp:
        shim_code = fp.read()

    # Ensure semCreateWaveform never returns null (avoids Kotlin checkNotNull crash)
    shim_code = re.sub(
        r'\.method public static semCreateWaveform\(IILandroid/os/VibrationEffect\$SemMagnitudeType;\)Landroid/os/VibrationEffect;.*?\.end method',
        """.method public static semCreateWaveform(IILandroid/os/VibrationEffect$SemMagnitudeType;)Landroid/os/VibrationEffect;
    .locals 2
    :try_start_0
    const/4 v0, 0x0
    invoke-static {v0}, Landroid/os/VibrationEffect;->createPredefined(I)Landroid/os/VibrationEffect;
    move-result-object v0
    return-object v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    const-wide/16 v0, 0x14
    const/4 p0, -0x1
    invoke-static {v0, v1, p0}, Landroid/os/VibrationEffect;->createOneShot(JI)Landroid/os/VibrationEffect;
    move-result-object v0
    return-object v0
.end method""",
        shim_code,
        flags=re.DOTALL
    )

    missing_methods = []
    for name, args, ret in sorted(signatures):
        exact_sig = f'.method public static {name}({args}){ret}'
        if exact_sig not in shim_code:
            body = [exact_sig]
            if ret == 'V':
                body.append('    .locals 0\n    return-void')
            elif ret == 'Z':
                body.append('    .locals 1\n    const/4 v0, 0x0\n    return v0')
            elif ret == 'I':
                if 'semGetInputSource' in name or 'semGetStreamType' in name:
                    body.append('    .locals 0\n    return p0')
                else:
                    body.append('    .locals 1\n    const/4 v0, 0x0\n    return v0')
            elif ret == 'J':
                body.append('    .locals 2\n    const-wide/16 v0, 0x0\n    return-wide v0')
            elif ret == 'F':
                body.append('    .locals 1\n    const/4 v0, 0x0\n    return v0')
            elif 'Builder;' in ret or ret == 'Landroid/app/ActivityOptions;':
                body.append(f'    .locals 0\n    check-cast p0, {ret}\n    return-object p0')
            elif ret == 'Landroid/media/AudioAttributes;':
                body.append('    .locals 0\n    check-cast p0, Landroid/media/AudioAttributes;\n    return-object p0')
            elif ret == 'Landroid/media/AudioRecord;':
                body.append('    .locals 0\n    check-cast p0, Landroid/media/AudioRecord;\n    return-object p0')
            elif ret == 'Landroid/app/Notification;':
                body.append('    .locals 0\n    check-cast p0, Landroid/app/Notification;\n    return-object p0')
            elif name == 'semGetPath':
                body.append('''    .locals 2
    :try_start_0
    instance-of v0, p0, Landroid/os/storage/StorageVolume;
    if-eqz v0, :cond_0
    check-cast p0, Landroid/os/storage/StorageVolume;
    invoke-virtual {p0}, Landroid/os/storage/StorageVolume;->getDirectory()Ljava/io/File;
    move-result-object v0
    if-eqz v0, :cond_0
    invoke-virtual {v0}, Ljava/io/File;->getAbsolutePath()Ljava/lang/String;
    move-result-object v0
    return-object v0
    :cond_0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    const-string v0, ""
    return-object v0''')
            elif name == 'semGetSubSystem':
                body.append('''    .locals 1
    :try_start_0
    instance-of v0, p0, Landroid/os/storage/StorageVolume;
    if-eqz v0, :cond_0
    check-cast p0, Landroid/os/storage/StorageVolume;
    invoke-virtual {p0}, Landroid/os/storage/StorageVolume;->isRemovable()Z
    move-result v0
    if-eqz v0, :cond_0
    const-string v0, "sd"
    return-object v0
    :cond_0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    const-string v0, "internal"
    return-object v0''')
            elif name == 'semGetAddress':
                body.append('''    .locals 1
    :try_start_0
    instance-of v0, p0, Landroid/media/AudioDeviceInfo;
    if-eqz v0, :cond_0
    check-cast p0, Landroid/media/AudioDeviceInfo;
    invoke-virtual {p0}, Landroid/media/AudioDeviceInfo;->getAddress()Ljava/lang/String;
    move-result-object v0
    return-object v0
    :cond_0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    const-string v0, ""
    return-object v0''')
            else:
                body.append('    .locals 1\n    const/4 v0, 0x0\n    return-object v0')
            body.append('.end method\n')
            missing_methods.append('\n'.join(body))

    if missing_methods:
        print(f"  Generated {len(missing_methods)} missing SemShim methods.")
        shim_code = shim_code.rstrip() + '\n\n' + '\n'.join(missing_methods)
        with open(shim_file, 'w', encoding='utf-8') as fp:
            fp.write(shim_code)
    else:
        with open(shim_file, 'w', encoding='utf-8') as fp:
            fp.write(shim_code)
        print("  All SemShim signatures verified intact.")

def patch_applock_and_haptics():
    print("=" * 60)
    print(" [5/6] Patching AppLock & Direct Vibration Haptics")
    print("=" * 60)

    # 1. Patch AppLockProvider: ensure isAppLockActive and shouldGateLaunch return false safely
    applock_path = os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "sec", "android", "app", "voicenote", "helper", "AppLockProvider.smali")
    if os.path.exists(applock_path):
        with open(applock_path, "r", encoding="utf-8") as fp:
            code = fp.read()
        
        # Replace shouldGateLaunch body with return false
        code = re.sub(
            r'\.method public static final shouldGateLaunch\(Landroid/content/Context;\)Z.*?\.end method',
            """.method public static final shouldGateLaunch(Landroid/content/Context;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""",
            code,
            flags=re.DOTALL
        )

        code = re.sub(
            r'\.method public static final isAppLockActive\(Landroid/content/Context;\)Z.*?\.end method',
            """.method public static final isAppLockActive(Landroid/content/Context;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""",
            code,
            flags=re.DOTALL
        )

        with open(applock_path, "w", encoding="utf-8") as fp:
            fp.write(code)
        print("  Patched AppLockProvider (bypassed launch gating and Samsung AppLock checks).")

    # 2. Patch UiUtil.smali: performHapticFeedback to use safe vibration
    uiutil_path = os.path.join(DECOMPILED_DIR, "smali", "com", "sec", "android", "app", "voicenote", "common", "util", "UiUtil.smali")
    if os.path.exists(uiutil_path):
        with open(uiutil_path, "r", encoding="utf-8") as fp:
            ui_code = fp.read()
        ui_code = re.sub(
            r'\.method public static final performHapticFeedback\(Landroid/content/Context;I\)V.*?\.end method',
            """.method public static final performHapticFeedback(Landroid/content/Context;I)V
    .locals 2
    :try_start_0
    if-eqz p0, :cond_0
    const-string v0, "vibrator"
    invoke-virtual {p0, v0}, Landroid/content/Context;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;
    move-result-object p0
    check-cast p0, Landroid/os/Vibrator;
    if-eqz p0, :cond_0
    const/4 v0, 0x0
    invoke-static {v0}, Landroid/os/VibrationEffect;->createPredefined(I)Landroid/os/VibrationEffect;
    move-result-object v0
    invoke-virtual {p0, v0}, Landroid/os/Vibrator;->vibrate(Landroid/os/VibrationEffect;)V
    :cond_0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    return-void
.end method""",
            ui_code,
            flags=re.DOTALL
        )
        with open(uiutil_path, "w", encoding="utf-8") as fp:
            fp.write(ui_code)
        print("  Patched UiUtil.performHapticFeedback with direct safe vibration.")

    # 3. Patch ControlButtonFactory.smali: enableButton direct alpha & enable
    cbf_path = os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "sec", "android", "app", "voicenote", "ui", "fragment", "ControlButtonFactory.smali")
    if os.path.exists(cbf_path):
        with open(cbf_path, "r", encoding="utf-8") as fp:
            cbf_code = fp.read()
        cbf_code = re.sub(
            r'\.method public final enableButton\(Landroid/view/View;Z\)V.*?\.end method',
            """.method public final enableButton(Landroid/view/View;Z)V
    .locals 1
    if-eqz p1, :cond_1
    invoke-virtual {p1, p2}, Landroid/view/View;->setEnabled(Z)V
    invoke-virtual {p1, p2}, Landroid/view/View;->setFocusable(Z)V
    if-eqz p2, :cond_0
    const/high16 v0, 0x3f800000
    goto :goto_0
    :cond_0
    const v0, 0x3ecccccd
    :goto_0
    invoke-virtual {p1, v0}, Landroid/view/View;->setAlpha(F)V
    :cond_1
    return-void
.end method""",
            cbf_code,
            flags=re.DOTALL
        )
        with open(cbf_path, "w", encoding="utf-8") as fp:
            fp.write(cbf_code)
        print("  Patched ControlButtonFactory.enableButton (safe direct alpha & enable).")

    # 4. Patch ControlButtonFragmentUtils.smali: enableButtonView direct alpha & enable
    cbfu_path = os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "sec", "android", "app", "voicenote", "ui", "fragment", "ControlButtonFragmentUtils.smali")
    if os.path.exists(cbfu_path):
        with open(cbfu_path, "r", encoding="utf-8") as fp:
            cbfu_code = fp.read()
        cbfu_code = re.sub(
            r'\.method private final enableButtonView\(Landroid/view/View;Z\)V.*?\.end method',
            """.method private final enableButtonView(Landroid/view/View;Z)V
    .locals 1
    if-eqz p1, :cond_1
    invoke-virtual {p1, p2}, Landroid/view/View;->setEnabled(Z)V
    invoke-virtual {p1, p2}, Landroid/view/View;->setFocusable(Z)V
    if-eqz p2, :cond_0
    const/high16 v0, 0x3f800000
    goto :goto_0
    :cond_0
    const v0, 0x3ecccccd
    :goto_0
    invoke-virtual {p1, v0}, Landroid/view/View;->setAlpha(F)V
    :cond_1
    return-void
.end method""",
            cbfu_code,
            flags=re.DOTALL
        )
        with open(cbfu_path, "w", encoding="utf-8") as fp:
            fp.write(cbfu_code)
        print("  Patched ControlButtonFragmentUtils.enableButtonView (safe direct alpha & enable).")

def patch_recorder_ticker_and_keyguard():
    print("=" * 60)
    print(" [5.5/6] Injecting Hardware Recording Ticker & Keyguard Shims")
    print("=" * 60)

    # 1. Copy RecorderTicker stubs
    stubs_dir = os.path.join(VOICENOTE_DIR, "stubs")
    dst_engine_dir = os.path.join(DECOMPILED_DIR, "smali", "com", "sec", "android", "app", "voicenote", "engine")
    os.makedirs(dst_engine_dir, exist_ok=True)
    if os.path.exists(stubs_dir):
        for root, _, files in os.walk(stubs_dir):
            rel = os.path.relpath(root, stubs_dir)
            target = os.path.join(DECOMPILED_DIR, "smali", rel)
            os.makedirs(target, exist_ok=True)
            for f in files:
                if f.endswith(".smali"):
                    shutil.copy2(os.path.join(root, f), os.path.join(target, f))
        print("  Injected RecorderTicker smali classes.")

    # 2. Patch Recorder.smali to call RecorderTicker.onStateChanged in setRecorderState
    rec_path = os.path.join(dst_engine_dir, "Recorder.smali")
    if os.path.exists(rec_path):
        with open(rec_path, "r", encoding="utf-8") as fp:
            rec_code = fp.read()
        target = ".method private setRecorderState(I)V\n    .locals 6"
        replacement = """.method private setRecorderState(I)V
    .locals 6

    invoke-static {p0, p1}, Lcom/sec/android/app/voicenote/engine/RecorderTicker;->onStateChanged(Lcom/sec/android/app/voicenote/engine/Recorder;I)V"""
        if "RecorderTicker->onStateChanged" not in rec_code:
            rec_code = rec_code.replace(target, replacement)
            with open(rec_path, "w", encoding="utf-8") as fp:
                fp.write(rec_code)
            print("  Injected RecorderTicker.onStateChanged into Recorder.setRecorderState.")
        else:
            print("  Recorder.smali already has RecorderTicker hook.")

    # 3. Patch KeyguardManagerHelper.smali: replace reflective isUserIdLocked with KeyguardManager.isDeviceLocked()
    kmh_path = os.path.join(DECOMPILED_DIR, "smali", "com", "sec", "android", "app", "voicenote", "helper", "KeyguardManagerHelper.smali")
    if os.path.exists(kmh_path):
        with open(kmh_path, "r", encoding="utf-8") as fp:
            kmh_code = fp.read()
        kmh_code = re.sub(
            r'\.method private static isUserIdLocked\(I\)Z.*?\.end method',
            """.method private static isUserIdLocked(I)Z
    .locals 2
    invoke-static {}, Lcom/sec/android/app/voicenote/common/util/AppResources;->getAppContext()Landroid/content/Context;
    move-result-object v0
    if-eqz v0, :cond_0
    const-string v1, "keyguard"
    invoke-virtual {v0, v1}, Landroid/content/Context;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;
    move-result-object v0
    check-cast v0, Landroid/app/KeyguardManager;
    if-eqz v0, :cond_0
    invoke-virtual {v0}, Landroid/app/KeyguardManager;->isDeviceLocked()Z
    move-result v0
    return v0
    :cond_0
    const/4 v0, 0x0
    return v0
.end method""",
            kmh_code,
            flags=re.DOTALL
        )
        with open(kmh_path, "w", encoding="utf-8") as fp:
            fp.write(kmh_code)
        print("  Patched KeyguardManagerHelper.isUserIdLocked with direct KeyguardManager.isDeviceLocked().")

def patch_recording_modes():
    print("=" * 60)
    print(" [5.6/6] Enabling Mode Switcher & Interview / Stereo Modes")
    print("=" * 60)

    # 1. Update SemFloatingFeature.smali
    sff_path = os.path.join(DECOMPILED_DIR, "smali", "com", "samsung", "android", "feature", "SemFloatingFeature.smali")
    if os.path.exists(sff_path):
        with open(sff_path, "r", encoding="utf-8") as fp:
            sff = fp.read()
        
        sff = re.sub(
            r'\.method public getString\(Ljava/lang/String;\)Ljava/lang/String;.*?\.end method',
            """.method public getString(Ljava/lang/String;)Ljava/lang/String;
    .locals 1
    const-string v0, "SEC_FLOATING_FEATURE_VOICERECORDER_CONFIG_DEF_MODE"
    invoke-virtual {v0, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-eqz v0, :cond_0
    const-string v0, "standard,interview,voicememo"
    return-object v0
    :cond_0
    const-string p1, ""
    return-object p1
.end method""",
            sff,
            flags=re.DOTALL
        )

        sff = re.sub(
            r'\.method public getInt\(Ljava/lang/String;\)I.*?\.end method',
            """.method public getInt(Ljava/lang/String;)I
    .locals 1
    const-string v0, "SEC_FLOATING_FEATURE_AUDIO_CONFIG_MULTI_MIC"
    invoke-virtual {v0, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-eqz v0, :cond_0
    const/4 v0, 0x2
    return v0
    :cond_0
    const/4 p1, 0x0
    return p1
.end method""",
            sff,
            flags=re.DOTALL
        )

        with open(sff_path, "w", encoding="utf-8") as fp:
            fp.write(sff)
        print("  Updated SemFloatingFeature: SEC_FLOATING_FEATURE_VOICERECORDER_CONFIG_DEF_MODE and MULTI_MIC.")

    # 2. Patch VoiceNoteFeature.smali
    vnf_path = os.path.join(DECOMPILED_DIR, "smali", "com", "sec", "android", "app", "voicenote", "common", "util", "VoiceNoteFeature.smali")
    if os.path.exists(vnf_path):
        with open(vnf_path, "r", encoding="utf-8") as fp:
            vnf = fp.read()

        vnf = re.sub(
            r'\.method private static isSupportInterview\(\)Z.*?\.end method',
            """.method private static isSupportInterview()Z
    .locals 1
    const/4 v0, 0x1
    return v0
.end method""",
            vnf,
            flags=re.DOTALL
        )

        vnf = re.sub(
            r'\.method private static isSupportStereo\(\)Z.*?\.end method',
            """.method private static isSupportStereo()Z
    .locals 1
    const/4 v0, 0x1
    return v0
.end method""",
            vnf,
            flags=re.DOTALL
        )

        vnf = re.sub(
            r'\.method private static getSupportModeList\(\)\[Ljava/lang/String;.*?\.end method',
            """.method private static getSupportModeList()[Ljava/lang/String;
    .locals 3
    const/4 v0, 0x3
    new-array v0, v0, [Ljava/lang/String;
    const/4 v1, 0x0
    const-string/jumbo v2, "standard"
    aput-object v2, v0, v1
    const/4 v1, 0x1
    const-string/jumbo v2, "interview"
    aput-object v2, v0, v1
    const/4 v1, 0x2
    const-string/jumbo v2, "voicememo"
    aput-object v2, v0, v1
    return-object v0
.end method""",
            vnf,
            flags=re.DOTALL
        )

        vnf = re.sub(
            r'invoke-static \{\}, Lcom/sec/android/app/voicenote/common/util/VoiceNoteFeature;->isSupportInterview\(\)Z\s+move-result v0\s+sput-boolean v0, Lcom/sec/android/app/voicenote/common/util/VoiceNoteFeature;->FLAG_SUPPORT_INTERVIEW:Z',
            'const/4 v0, 0x1\n    sput-boolean v0, Lcom/sec/android/app/voicenote/common/util/VoiceNoteFeature;->FLAG_SUPPORT_INTERVIEW:Z',
            vnf
        )
        vnf = re.sub(
            r'invoke-static \{\}, Lcom/sec/android/app/voicenote/common/util/VoiceNoteFeature;->isSupportStereo\(\)Z\s+move-result v0\s+sput-boolean v0, Lcom/sec/android/app/voicenote/common/util/VoiceNoteFeature;->FLAG_SUPPORT_STEREO:Z',
            'const/4 v0, 0x1\n    sput-boolean v0, Lcom/sec/android/app/voicenote/common/util/VoiceNoteFeature;->FLAG_SUPPORT_STEREO:Z',
            vnf
        )

        with open(vnf_path, "w", encoding="utf-8") as fp:
            fp.write(vnf)
        print("  Patched VoiceNoteFeature: FLAG_SUPPORT_INTERVIEW and FLAG_SUPPORT_STEREO enabled.")

    # 3. Patch RecordingModeActivity.smali: ensure isSupportInterviewMode returns 0 (VISIBLE)
    rma_path = os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "sec", "android", "app", "voicenote", "activity", "RecordingModeActivity.smali")
    if os.path.exists(rma_path):
        with open(rma_path, "r", encoding="utf-8") as fp:
            rma = fp.read()
        rma = re.sub(
            r'\.method private final isSupportInterviewMode\(\)I.*?\.end method',
            """.method private final isSupportInterviewMode()I
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""",
            rma,
            flags=re.DOTALL
        )
        with open(rma_path, "w", encoding="utf-8") as fp:
            fp.write(rma)
        print("  Patched RecordingModeActivity: Interview mode option set to VISIBLE.")

    # 4. Patch PreferenceSettingFragment.smali: ensure recordingModeSetting is made visible
    psf_path = os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "sec", "android", "app", "voicenote", "ui", "fragment", "PreferenceSettingFragment.smali")
    if os.path.exists(psf_path):
        with open(psf_path, "r", encoding="utf-8") as fp:
            psf = fp.read()
        psf = re.sub(
            r'sget-boolean v1, Lcom/sec/android/app/voicenote/common/util/VoiceNoteFeature;->FLAG_SUPPORT_INTERVIEW:Z\s+invoke-virtual \{v0, v1\}, Landroidx/preference/Preference;->setVisible\(Z\)V',
            'const/4 v1, 0x1\n    invoke-virtual {v0, v1}, Landroidx/preference/Preference;->setVisible(Z)V',
            psf
        )
        with open(psf_path, "w", encoding="utf-8") as fp:
            fp.write(psf)
        print("  Patched PreferenceSettingFragment: recordingModeSetting forced visible.")

    # 5. Patch RecorderMicRouter.smali: safe try-catch for interview audio routing
    rmr_path = os.path.join(DECOMPILED_DIR, "smali_classes2", "com", "sec", "android", "app", "voicenote", "engine", "RecorderMicRouter.smali")
    if os.path.exists(rmr_path):
        with open(rmr_path, "r", encoding="utf-8") as fp:
            rmr = fp.read()
        
        interview_routing = """:cond_3
    :try_start_interview
    const/16 v1, 0x9
    invoke-static {v1}, Lcom/samsung/android/util/SemShim;->semGetInputSource(I)I
    move-result v1
    invoke-virtual {v4, v1}, Landroid/media/MediaRecorder;->setAudioSource(I)V
    invoke-virtual {v4, v9}, Landroid/media/MediaRecorder;->setAudioChannels(I)V
    :try_end_interview
    .catchall {:try_start_interview .. :try_end_interview} :catch_interview
    goto :goto_interview_done
    :catch_interview
    invoke-virtual {v4, v10}, Landroid/media/MediaRecorder;->setAudioSource(I)V
    invoke-virtual {v4, v10}, Landroid/media/MediaRecorder;->setAudioChannels(I)V
    :goto_interview_done
    :try_start_params
    const-string v1, "g_record_beamforming_mode=1"
    invoke-virtual {v5, v1}, Landroid/media/AudioManager;->setParameters(Ljava/lang/String;)V
    :try_end_params
    .catchall {:try_start_params .. :try_end_params} :catch_params
    :catch_params
    iget-object v0, v0, Lcom/sec/android/app/voicenote/engine/RecorderMicRouter;->recorder:Lcom/sec/android/app/voicenote/engine/Recorder;
    iget-object v0, v0, Lcom/sec/android/app/voicenote/engine/Recorder;->mRecorderHelper:Lcom/sec/android/app/voicenote/engine/RecorderHelper;
    if-eqz v0, :cond_14
    invoke-virtual {v0}, Lcom/sec/android/app/voicenote/engine/RecorderHelper;->initSpeechTime()V
    return-void"""
        
        target_pattern = r':cond_3\s+const/16 v1, 0x9\s+invoke-static \{v1\}, Lcom/samsung/android/util/SemShim;->semGetInputSource\(I\)I\s+move-result v1\s+invoke-virtual \{v4, v1\}, Landroid/media/MediaRecorder;->setAudioSource\(I\)V\s+invoke-virtual \{v4, v9\}, Landroid/media/MediaRecorder;->setAudioChannels\(I\)V\s+const-string v1, "g_record_beamforming_mode=1"\s+invoke-virtual \{v5, v1\}, Landroid/media/AudioManager;->setParameters\(Ljava/lang/String;\)V\s+iget-object v0, v0, Lcom/sec/android/app/voicenote/engine/RecorderMicRouter;->recorder:Lcom/sec/android/app/voicenote/engine/Recorder;\s+iget-object v0, v0, Lcom/sec/android/app/voicenote/engine/Recorder;->mRecorderHelper:Lcom/sec/android/app/voicenote/engine/RecorderHelper;\s+if-eqz v0, :cond_14\s+invoke-virtual \{v0\}, Lcom/sec/android/app/voicenote/engine/RecorderHelper;->initSpeechTime\(\)V\s+return-void'
        
        if re.search(target_pattern, rmr):
            rmr = re.sub(target_pattern, interview_routing, rmr)
            with open(rmr_path, "w", encoding="utf-8") as fp:
                fp.write(rmr)
            print("  Enhanced RecorderMicRouter: Added resilient fallback to interview hardware audio routing.")
        else:
            print("  Note: RecorderMicRouter routing pattern already customized or not found.")

def build_and_sign():
    print("=" * 60)
    print(" [6/6] Compiling & Signing Release APK")
    print("=" * 60)

    # Rebuild
    cmd_build = f'java "-Djdk.util.zip.disableZip64ExtraFieldValidation=true" -jar "{APKTOOL_JAR}" b "{DECOMPILED_DIR}" -o "{OUTPUT_APK_UNSIGNED}"'
    run_cmd(cmd_build)

    # Sign with uber-apk-signer
    cmd_sign = f'java -jar "{UBER_SIGNER_JAR}" -a "{OUTPUT_APK_UNSIGNED}" --overwrite'
    run_cmd(cmd_sign)

    os.makedirs(RELEASE_DIR, exist_ok=True)
    shutil.copy2(OUTPUT_APK_UNSIGNED, RELEASE_APK)
    print("=" * 60)
    print(f"[+] BUILD SUCCESSFUL!")
    print(f"[+] Release APK created: {RELEASE_APK}")
    print("=" * 60)

if __name__ == "__main__":
    print("============================================================")
    print("  Samsung Voice Recorder One UI 7 Build & Patch Engine      ")
    print("============================================================")
    patch_manifest_and_yml()
    copy_framework_stubs()
    inject_sem_shim()
    rewrite_sem_calls_and_inlines()
    patch_applock_and_haptics()
    patch_recorder_ticker_and_keyguard()
    patch_recording_modes()
    build_and_sign()
