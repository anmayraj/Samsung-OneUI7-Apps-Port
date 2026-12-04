import os
import subprocess
import shutil

base_dir = r'c:\Users\anmay\ANMAY\galaxy port\videoplayer'
src_dir = os.path.join(base_dir, 'stubs_build_src3', 'android', 'hardware', 'display')
classes_dir = os.path.join(base_dir, 'stubs_build_classes3')
dex_dir = os.path.join(base_dir, 'stubs_dex_out3')
temp_decompiled = os.path.join(base_dir, 'temp_stubs_decompiled3')
android_jar = r'C:\Users\anmay\AppData\Local\Android\Sdk\platforms\android-34\android.jar'
d8_bat = r'C:\Users\anmay\AppData\Local\Android\Sdk\build-tools\35.0.0\d8.bat'
apktool_jar = r'c:\Users\anmay\ANMAY\galaxy port\tools\apktool.jar'

for d in [os.path.join(base_dir, 'stubs_build_src3'), classes_dir, dex_dir, temp_decompiled]:
    if os.path.exists(d):
        shutil.rmtree(d)

os.makedirs(src_dir, exist_ok=True)
os.makedirs(classes_dir, exist_ok=True)
os.makedirs(dex_dir, exist_ok=True)

files = {}
files['SemDeviceStatusListener.java'] = '''package android.hardware.display;

public interface SemDeviceStatusListener {
    void onConnectionStatusChanged(int status);
    void onDlnaConnectionStatusChanged(boolean status);
    void onQosLevelChanged(int level);
    void onScreenSharingStatusChanged(int status);
}
'''

files['SemDisplayVolumeKeyListener.java'] = '''package android.hardware.display;

public interface SemDisplayVolumeKeyListener {
    void onMuteKeyStateChanged(boolean mute);
    void onVolumeKeyDown();
    void onVolumeKeyUp();
}
'''

files['SemWifiDisplayParameterListener.java'] = '''package android.hardware.display;

import java.util.List;

public interface SemWifiDisplayParameterListener {
    void onParametersChanged(List<SemWifiDisplayParameter> list);
}
'''

files['SemWifiDisplayParameter.java'] = '''package android.hardware.display;

public class SemWifiDisplayParameter {
    private String mKey;
    private String mValue;

    public SemWifiDisplayParameter() {
        this("", "");
    }

    public SemWifiDisplayParameter(String key, String value) {
        this.mKey = key;
        this.mValue = value;
    }

    public String getKey() {
        return mKey != null ? mKey : "";
    }

    public String getValue() {
        return mValue != null ? mValue : "";
    }
}
'''

files['SemDlnaDevice.java'] = '''package android.hardware.display;

public class SemDlnaDevice {
    private String mUid;

    public SemDlnaDevice() {
        this("", "", "", "", "", "", 0, false, "");
    }

    public SemDlnaDevice(String s1, String s2, String s3, String s4, String s5, String s6, int i1, boolean b1, String s7) {
        this.mUid = s1;
    }

    public boolean isDlnaSupportType(int type) {
        return false;
    }

    public String getUid() {
        return mUid != null ? mUid : "";
    }
}
'''

files['SemWifiDisplayStatus.java'] = '''package android.hardware.display;

public class SemWifiDisplayStatus {
    public SemWifiDisplay getActiveDisplay() {
        return null;
    }

    public int getActiveDisplayState() {
        return 0;
    }
}
'''

files['SemWifiDisplay.java'] = '''package android.hardware.display;

public class SemWifiDisplay {
    public String getDeviceAddress() {
        return "";
    }

    public boolean isDmrSupportedType(int type) {
        return false;
    }

    public boolean isDmrSupported() {
        return false;
    }
}
'''

for name, content in files.items():
    with open(os.path.join(src_dir, name), 'w', encoding='utf-8') as f:
        f.write(content)

print('Wrote Java source files.')

java_files = [os.path.join(src_dir, name) for name in files.keys()]
cmd_javac = ['javac', '-cp', android_jar, '-d', classes_dir] + java_files
res = subprocess.run(cmd_javac, capture_output=True, text=True)
if res.returncode != 0:
    print('javac failed:', res.stderr)
    exit(1)
print('javac succeeded.')

class_files = []
for r, d, fls in os.walk(classes_dir):
    for f in fls:
        if f.endswith('.class'):
            class_files.append(os.path.join(r, f))

cmd_d8 = [d8_bat, '--output', dex_dir] + class_files
res = subprocess.run(cmd_d8, capture_output=True, text=True)
if res.returncode != 0:
    print('d8 failed:', res.stderr)
    exit(1)
print('d8 succeeded.')

dex_file = os.path.join(dex_dir, 'classes.dex')
cmd_baksmali = ['java', '-jar', apktool_jar, 'd', '-f', dex_file, '-o', temp_decompiled]
res = subprocess.run(cmd_baksmali, capture_output=True, text=True)
if res.returncode != 0:
    print('apktool d failed:', res.stderr)
    exit(1)
print('apktool decompilation succeeded.')

target_display_dir = os.path.join(base_dir, 'decompiled_videoplayer', 'smali', 'android', 'hardware', 'display')
os.makedirs(target_display_dir, exist_ok=True)

decompiled_smali = os.path.join(temp_decompiled, 'smali', 'android', 'hardware', 'display')
for f in os.listdir(decompiled_smali):
    src_file = os.path.join(decompiled_smali, f)
    dst_file = os.path.join(target_display_dir, f)
    shutil.copy2(src_file, dst_file)
    print(f'Copied {f} to {target_display_dir}')

print('ALL DISPLAY STUBS GENERATED AND INJECTED!')
