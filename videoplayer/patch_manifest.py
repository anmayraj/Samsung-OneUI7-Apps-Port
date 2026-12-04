import os, re

PORT_DIR = r"c:\Users\anmay\ANMAY\galaxy port"
VP_DIR = os.path.join(PORT_DIR, "videoplayer")
DECOMPILED_DIR = os.path.join(VP_DIR, "decompiled_videoplayer")

# 1. Update apktool.yml
apktool_yml = os.path.join(DECOMPILED_DIR, "apktool.yml")
with open(apktool_yml, "r", encoding="utf-8") as f:
    yml_content = f.read()
yml_content = re.sub(r'targetSdkVersion:\s*\d+', 'targetSdkVersion: 34', yml_content)
yml_content = re.sub(r'minSdkVersion:\s*\d+', 'minSdkVersion: 33', yml_content)
with open(apktool_yml, "w", encoding="utf-8") as f:
    f.write(yml_content)
print("Updated apktool.yml targetSdkVersion -> 34, minSdkVersion -> 33")

# 2. Update AndroidManifest.xml
manifest_xml = os.path.join(DECOMPILED_DIR, "AndroidManifest.xml")
with open(manifest_xml, "r", encoding="utf-8") as f:
    manifest = f.read()

# Remove sharedUserId
manifest = re.sub(r'\s+android:sharedUserId="com\.samsung\.android\.uid\.video"', '', manifest)

# Change compileSdkVersion & platformBuildVersionCode to 34
manifest = re.sub(r'compileSdkVersion="36"', 'compileSdkVersion="34"', manifest)
manifest = re.sub(r'platformBuildVersionCode="36"', 'platformBuildVersionCode="34"', manifest)

# Set uses-feature required="false"
manifest = re.sub(r'<uses-feature android:name="com\.samsung\.android\.api\.version\.2403"/>',
                  r'<uses-feature android:name="com.samsung.android.api.version.2403" android:required="false"/>', manifest)
manifest = re.sub(r'<uses-feature android:name="com\.samsung\.feature\.samsung_experience_mobile"/>',
                  r'<uses-feature android:name="com.samsung.feature.samsung_experience_mobile" android:required="false"/>', manifest)

# Change signature / signatureOrSystem permissions to normal
manifest = re.sub(r'android:protectionLevel="signatureOrSystem"', 'android:protectionLevel="normal"', manifest)
manifest = re.sub(r'android:protectionLevel="signature"', 'android:protectionLevel="normal"', manifest)

# Add LAUNCHER category to MoviePlayer so it can also be opened directly
if '<category android:name="android.intent.category.LAUNCHER"/>' not in manifest:
    manifest = manifest.replace(
        '<category android:name="com.samsung.android.intent.category.HIDDEN_LAUNCHER"/>',
        '<category android:name="com.samsung.android.intent.category.HIDDEN_LAUNCHER"/>\n                <category android:name="android.intent.category.LAUNCHER"/>'
    )

with open(manifest_xml, "w", encoding="utf-8") as f:
    f.write(manifest)
print("Updated AndroidManifest.xml successfully")
