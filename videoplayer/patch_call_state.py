import os

# 1. Patch g5.1/s0.1.smali
path_s0 = r"videoplayer\decompiled_videoplayer\smali\g5.1\s0.1.smali"
with open(path_s0, "r", encoding="utf-8") as f:
    content = f.read()

target_pswitch_1 = """    :pswitch_1
    check-cast p1, Landroid/telephony/TelephonyManager;

    invoke-virtual {p1}, Landroid/telephony/TelephonyManager;->getCallState()I

    move-result p0

    if-ne p0, v2, :cond_2

    move v1, v2

    :cond_2
    invoke-static {v1}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object p0

    return-object p0"""

repl_pswitch_1 = """    :pswitch_1
    sget-object p0, Ljava/lang/Boolean;->FALSE:Ljava/lang/Boolean;
    return-object p0"""

if target_pswitch_1 in content:
    content = content.replace(target_pswitch_1, repl_pswitch_1)
    print("Patched pswitch_1 in s0.1.smali")
else:
    print("WARNING: target_pswitch_1 not found in s0.1.smali")

target_pswitch_0 = """    :pswitch_0
    check-cast p1, Landroid/telephony/TelephonyManager;

    invoke-virtual {p1}, Landroid/telephony/TelephonyManager;->getDataState()I

    move-result p0

    const/4 p1, 0x2

    if-ne p0, p1, :cond_1

    move v1, v2

    :cond_1
    invoke-static {v1}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object p0

    return-object p0"""

repl_pswitch_0 = """    :pswitch_0
    sget-object p0, Ljava/lang/Boolean;->TRUE:Ljava/lang/Boolean;
    return-object p0"""

if target_pswitch_0 in content:
    content = content.replace(target_pswitch_0, repl_pswitch_0)
    print("Patched pswitch_0 in s0.1.smali")
else:
    print("WARNING: target_pswitch_0 not found in s0.1.smali")

with open(path_s0, "w", encoding="utf-8") as f:
    f.write(content)

# 2. Patch S4/d.1.smali
path_d = r"videoplayer\decompiled_videoplayer\smali\S4\d.1.smali"
with open(path_d, "r", encoding="utf-8") as f:
    content_d = f.read()

target_d = """    :cond_2
    const-string v3, "phone"

    invoke-virtual {v0, v3}, Landroid/content/Context;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/telephony/TelephonyManager;

    invoke-static {v0}, Ljava/util/Optional;->ofNullable(Ljava/lang/Object;)Ljava/util/Optional;

    move-result-object v0

    new-instance v3, Lg5/s0;

    const/16 v4, 0x1b

    invoke-direct {v3, v4}, Lg5/s0;-><init>(I)V

    invoke-virtual {v0, v3}, Ljava/util/Optional;->map(Ljava/util/function/Function;)Ljava/util/Optional;

    move-result-object v0

    sget-object v3, Ljava/lang/Boolean;->FALSE:Ljava/lang/Boolean;

    invoke-virtual {v0, v3}, Ljava/util/Optional;->orElse(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Ljava/lang/Boolean;

    invoke-virtual {v0}, Ljava/lang/Boolean;->booleanValue()Z

    move-result v0

    :goto_1"""

repl_d = """    :cond_2
    const/4 v0, 0x0

    :goto_1"""

if target_d in content_d:
    content_d = content_d.replace(target_d, repl_d)
    print("Patched S4/d.1.smali")
else:
    print("WARNING: target_d not found in S4/d.1.smali")

with open(path_d, "w", encoding="utf-8") as f:
    f.write(content_d)

print("Done patching.")
