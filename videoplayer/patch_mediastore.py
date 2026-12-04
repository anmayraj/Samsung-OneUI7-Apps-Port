# 1. Patch D3/c.smali
path_c = r"videoplayer\decompiled_videoplayer\smali\D3\c.smali"
with open(path_c, "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
for line in lines:
    if "sput-boolean v1, LD3/c;->a:Z" in line:
        new_lines.append("    const/4 v1, 0x0\n")
        new_lines.append(line)
    elif "sput-boolean v1, LD3/c;->c:Z" in line:
        new_lines.append("    const/4 v1, 0x0\n")
        new_lines.append(line)
    else:
        new_lines.append(line)

with open(path_c, "w", encoding="utf-8") as f:
    f.writelines(new_lines)
print("D3/c.smali patched!")

# 2. Patch g5/s0.1.smali
path_s0 = r"videoplayer\decompiled_videoplayer\smali\g5.1\s0.1.smali"
with open(path_s0, "r", encoding="utf-8") as f:
    content_s0 = f.read()

target_pswitch9 = """:pswitch_9
    check-cast p1, Ljava/lang/String;

    invoke-static {}, LG3/f;->b()LG3/f;

    move-result-object p0

    invoke-virtual {p0}, LG3/f;->m()Z

    move-result p0

    if-eqz p0, :cond_3

    const-string p0, "^/storage"

    const-string v0, "/mnt/media_rw"

    invoke-virtual {p1, p0, v0}, Ljava/lang/String;->replaceFirst(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object p1

    :cond_3
    new-instance p0, Ljava/io/File;

    invoke-direct {p0, p1}, Ljava/io/File;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0}, Ljava/io/File;->exists()Z

    move-result p0

    if-nez p0, :cond_4

    sget-boolean p0, LL3/a;->a:Z

    const-string p0, "PlayerInfoUtil"

    const-string p1, "isPlayPathValid - file path to play is not valid."

    invoke-static {p0, p1}, Landroid/util/Log;->e(Ljava/lang/String;Ljava/lang/String;)I

    sget-object p0, Ljava/lang/Boolean;->FALSE:Ljava/lang/Boolean;

    goto :goto_1

    :cond_4
    sget-object p0, Ljava/lang/Boolean;->TRUE:Ljava/lang/Boolean;

    :goto_1
    return-object p0"""

repl_pswitch9 = """:pswitch_9
    sget-object p0, Ljava/lang/Boolean;->TRUE:Ljava/lang/Boolean;

    return-object p0"""

if target_pswitch9 in content_s0:
    content_s0 = content_s0.replace(target_pswitch9, repl_pswitch9, 1)
    print("g5/s0.1.smali pswitch_9 patched successfully!")
else:
    print("Warning: target_pswitch9 not matched, using regex replacement")
    import re
    pat = r":pswitch_9[\s\S]*?:goto_1\s+return-object p0"
    content_s0, cnt = re.subn(pat, repl_pswitch9, content_s0, count=1)
    print(f"Regex replaced count: {cnt}")

with open(path_s0, "w", encoding="utf-8") as f:
    f.write(content_s0)

print("All patches applied!")
