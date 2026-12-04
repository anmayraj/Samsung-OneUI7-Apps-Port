import os, sys, shutil, subprocess, zipfile, glob

PORT_DIR = r"c:\Users\anmay\ANMAY\galaxy port"
VP_DIR = os.path.join(PORT_DIR, "videoplayer")
BUILD_SRC = os.path.join(VP_DIR, "stubs_build_src2")
BUILD_CLASSES = os.path.join(VP_DIR, "stubs_build_classes2")
ANDROID_JAR = r"C:\Users\anmay\AppData\Local\Android\Sdk\platforms\android-34\android.jar"
D8_BAT = r"C:\Users\anmay\AppData\Local\Android\Sdk\build-tools\35.0.0\d8.bat"
APKTOOL_JAR = os.path.join(PORT_DIR, "tools", "apktool.jar")
VP_SMALI = os.path.join(VP_DIR, "decompiled_videoplayer", "smali")
GALLERY_SMALI = os.path.join(PORT_DIR, "gallery", "decompiled_gallery", "smali")

# 1. Copy files from gallery with os.makedirs
for f in glob.glob(os.path.join(GALLERY_SMALI, "com/samsung/android/app/sdk/deepsky/textextraction/result/OcrResult*.smali")):
    dst = os.path.join(VP_SMALI, "com/samsung/android/app/sdk/deepsky/textextraction/result", os.path.basename(f))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(f, dst)
    print(f"Copied {os.path.basename(f)}")

for f in glob.glob(os.path.join(GALLERY_SMALI, "com/samsung/android/app/sdk/deepsky/textextraction/util/OcrUtil*.smali")):
    dst = os.path.join(VP_SMALI, "com/samsung/android/app/sdk/deepsky/textextraction/util", os.path.basename(f))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(f, dst)
    print(f"Copied {os.path.basename(f)}")

dvc = os.path.join(GALLERY_SMALI, "com/samsung/android/media/SemMediaPlayer.smali")
dst_dvc = os.path.join(VP_SMALI, "com/samsung/android/media/SemMediaPlayer.smali")
os.makedirs(os.path.dirname(dst_dvc), exist_ok=True)
shutil.copy2(dvc, dst_dvc)

for f in glob.glob(os.path.join(GALLERY_SMALI, "com/samsung/android/media/SemMediaResourceHelper$*.smali")):
    dst = os.path.join(VP_SMALI, "com/samsung/android/media", os.path.basename(f))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(f, dst)
    print(f"Copied {os.path.basename(f)}")

# 2. Generate Java sources for AllShare and Look
shutil.rmtree(BUILD_SRC, ignore_errors=True)
shutil.rmtree(BUILD_CLASSES, ignore_errors=True)
os.makedirs(BUILD_SRC, exist_ok=True)
os.makedirs(BUILD_CLASSES, exist_ok=True)

# AllShare Caption & Item
as_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "allshare")
os.makedirs(as_dir, exist_ok=True)
with open(os.path.join(as_dir, "Caption.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.allshare;
public class Caption {
    public enum CaptionOperation {
        START, STOP
    }
}
""")

with open(os.path.join(as_dir, "ItemExtra.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.allshare;
public class ItemExtra {
    public enum ContentAttributeType {
        CONTENT_ALL
    }
}
""")

# AllShare media (AVPlayer, MediaInfo)
asm_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "allshare", "media")
os.makedirs(asm_dir, exist_ok=True)
with open(os.path.join(asm_dir, "MediaInfo.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.allshare.media;
public class MediaInfo {
    public long getDuration() { return 0; }
}
""")

with open(os.path.join(asm_dir, "AVPlayer.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.allshare.media;
public class AVPlayer {
    public enum AVPlayerState {
        STOPPED, BUFFERING, PLAYING, PAUSED
    }
    public interface IAVPlayerExtensionResponseListener {}
    public interface IAVPlayerPlaybackResponseListener {}
    public interface IAVPlayerVolumeResponseListener {}
}
""")

# AllShare extension (SECAVPlayer, SECVideoCaption)
ase_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "allshare", "extension")
os.makedirs(ase_dir, exist_ok=True)
with open(os.path.join(ase_dir, "SECVideoCaption.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.allshare.extension;
public class SECVideoCaption {
    public String getSubTitleURL(String s) { return null; }
}
""")

with open(os.path.join(ase_dir, "SECAVPlayer.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.allshare.extension;
import android.content.Context;
import com.samsung.android.allshare.Caption;
import com.samsung.android.allshare.media.AVPlayer;
import com.samsung.android.allshare.media.MediaInfo;

public class SECAVPlayer {
    public interface ISECAVPlayerExtensionEventListener {}
    public interface ISECAVPlayerStateListener {}
    public SECAVPlayer(AVPlayer p, Context c) {}
    public void controlCaption(Caption.CaptionOperation op, Caption c) {}
    public void setExtensionResponseListener(AVPlayer.IAVPlayerExtensionResponseListener l) {}
    public void setSECAVPlayerExtensionEventListener(ISECAVPlayerExtensionEventListener l) {}
    public void zoom360View(float z) {}
    public void getMute() {}
    public void setVolumeResponseListener(AVPlayer.IAVPlayerVolumeResponseListener l) {}
    public void setResponseListener(AVPlayer.IAVPlayerPlaybackResponseListener l) {}
    public MediaInfo getLastReceivedMediaInfo() { return new MediaInfo(); }
}
""")

# Look airbutton (SlookAirButtonAdapter)
lka_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "sdk", "look", "airbutton")
os.makedirs(lka_dir, exist_ok=True)
with open(os.path.join(lka_dir, "SlookAirButtonAdapter.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.sdk.look.airbutton;
import android.graphics.drawable.Drawable;
import android.view.View;

public class SlookAirButtonAdapter {
    public static class AirButtonItem {
        public AirButtonItem(Drawable d, String a, String b, Object c) {}
        public AirButtonItem(Drawable d, String a, Object c) {}
    }
    public SlookAirButtonAdapter() {}
    public void onDismiss(View v) {}
    public void onHide(View v) {}
    public void onShow(View v) {}
}
""")

# Look smartclip
lks_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "sdk", "look", "smartclip")
os.makedirs(lks_dir, exist_ok=True)
with open(os.path.join(lks_dir, "SmartClipTypes.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.sdk.look.smartclip;
public class SmartClipTypes {
    public static class SlookSmartClipCroppedArea {}
    public static class SlookSmartClipDataElement {}
    public static class SlookSmartClipMetaTag {}
}
""")

# SmartClipDataExtractionListener
sc_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "smartclip")
os.makedirs(sc_dir, exist_ok=True)
with open(os.path.join(sc_dir, "SmartClipDataExtractionListener.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.smartclip;
import android.view.View;
public interface SmartClipDataExtractionListener {
    int onExtractSmartClipData(View v, Object data, Object area);
}
""")

# Compile Java
java_files = []
for root, dirs, files in os.walk(BUILD_SRC):
    for file in files:
        if file.endswith(".java"):
            java_files.append(os.path.join(root, file))

cmd_javac = ["javac", "-cp", ANDROID_JAR, "-d", BUILD_CLASSES] + java_files
res = subprocess.run(cmd_javac, capture_output=True, text=True)
if res.returncode != 0:
    print("javac ERROR:", res.stderr)
    sys.exit(1)
print("javac successful.")

# Convert to dex
dex_out = os.path.join(VP_DIR, "stubs_dex_out2")
shutil.rmtree(dex_out, ignore_errors=True)
os.makedirs(dex_out, exist_ok=True)

class_files = []
for root, dirs, files in os.walk(BUILD_CLASSES):
    for file in files:
        if file.endswith(".class"):
            class_files.append(os.path.join(root, file))

cmd_d8 = [D8_BAT, "--lib", ANDROID_JAR, "--output", dex_out] + class_files
res = subprocess.run(cmd_d8, shell=True, capture_output=True, text=True)
if res.returncode != 0:
    print("d8 ERROR:", res.stderr)
    sys.exit(1)
print("d8 successful.")

# Package dex into temporary zip and decompile with apktool
temp_zip = os.path.join(VP_DIR, "temp_stubs2.zip")
with zipfile.ZipFile(temp_zip, "w") as z:
    z.write(os.path.join(dex_out, "classes.dex"), "classes.dex")

decomp_dir = os.path.join(VP_DIR, "temp_stubs_decompiled2")
shutil.rmtree(decomp_dir, ignore_errors=True)
cmd_apktool = ["java", "-jar", APKTOOL_JAR, "d", temp_zip, "-o", decomp_dir, "-f"]
subprocess.run(cmd_apktool, capture_output=True, text=True)

src_smali = os.path.join(decomp_dir, "smali")
for root, dirs, files in os.walk(src_smali):
    rel = os.path.relpath(root, src_smali)
    target_dir = os.path.join(VP_SMALI, rel) if rel != "." else VP_SMALI
    os.makedirs(target_dir, exist_ok=True)
    for f in files:
        if f.endswith(".smali"):
            target_name = f
            if f.startswith("ItemExtra$"):
                target_name = f.replace("ItemExtra$", "Item$")
            if f.startswith("SmartClipTypes$"):
                target_name = f.replace("SmartClipTypes$", "")
            
            with open(os.path.join(root, f), "r", encoding="utf-8") as sfp:
                scontent = sfp.read()
            scontent = scontent.replace("ItemExtra", "Item")
            scontent = scontent.replace("SmartClipTypes$", "")
            scontent = scontent.replace("SmartClipTypes", "")
            
            target_path = os.path.join(target_dir, target_name)
            with open(target_path, "w", encoding="utf-8") as dfp:
                dfp.write(scontent)
            print(f"Injected: {target_name} -> {target_path}")

print("=== All missing classes resolved! ===")
