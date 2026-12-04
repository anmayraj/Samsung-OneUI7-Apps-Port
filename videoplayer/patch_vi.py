import re

path_e = r"videoplayer\decompiled_videoplayer\smali\d5.1\e.smali"
with open(path_e, "r", encoding="utf-8") as f:
    content = f.read()

pattern_t = r"\.method public final t\(Landroid/app/Activity;\)V[\s\S]*?\.end method"
replacement_t = """.method public final t(Landroid/app/Activity;)V
    .locals 0

    return-void
.end method"""

new_content, count_t = re.subn(pattern_t, replacement_t, content, count=1)
print(f"Method t replaced: {count_t}")

with open(path_e, "w", encoding="utf-8") as f:
    f.write(new_content)
