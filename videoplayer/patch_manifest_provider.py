import re

path = r'videoplayer\decompiled_videoplayer\AndroidManifest.xml'
with open(path, 'r', encoding='utf-8') as f:
    txt = f.read()

pattern = r'<provider\s+android:authorities="com\.samsung\.android\.video\.player\.provider\.SharedMemoryProvider"[^>]+/>'

replacement = '<provider android:authorities="com.samsung.android.video.player.provider.SharedMemoryProvider" android:enabled="true" android:exported="true" android:grantUriPermissions="true" android:name="com.samsung.android.video.player.provider.SharedMemoryProvider"/>'

if re.search(pattern, txt):
    txt = re.sub(pattern, replacement, txt)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(txt)
    print('Successfully patched SharedMemoryProvider in AndroidManifest.xml')
else:
    print('Error: Pattern not found')
