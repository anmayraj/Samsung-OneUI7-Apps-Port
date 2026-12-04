import os, re

PORT_DIR = r"c:\Users\anmay\ANMAY\galaxy port"
VP_SMALI = os.path.join(PORT_DIR, "videoplayer", "decompiled_videoplayer", "smali")

pattern = re.compile(r'invoke-(virtual|static)(/range)?\s+(\{[^}]+\}),\s*Landroid/[a-zA-Z0-9_/$]+;->(sem[a-zA-Z0-9_]+)\(([^)]*)\)([a-zA-Z0-9_/[;]*)')

total_rewrites = 0
files_modified = 0

for root, dirs, files in os.walk(VP_SMALI):
    for f in files:
        if f.endswith('.smali') and f != 'SemShim.smali':
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
            
            def replace_call(m):
                global total_rewrites
                itype, is_range, regs, name, args, ret = m.groups()
                total_rewrites += 1
                range_str = is_range if is_range else ""
                
                if itype == 'virtual':
                    new_args = "Ljava/lang/Object;" + args
                else:
                    new_args = args
                
                return f"invoke-static{range_str} {regs}, Lcom/samsung/android/util/SemShim;->{name}({new_args}){ret}"
            
            new_content, count = pattern.subn(replace_call, content)
            if count > 0:
                files_modified += 1
                with open(path, 'w', encoding='utf-8') as fp:
                    fp.write(new_content)

print(f"Total sem* call sites rewritten: {total_rewrites} across {files_modified} files")

# Now collect all calls to SemShim across the entire videoplayer smali codebase
shim_calls = set()
for root, dirs, files in os.walk(VP_SMALI):
    for f in files:
        if f.endswith('.smali') and f != 'SemShim.smali':
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                for line in fp:
                    if 'Lcom/samsung/android/util/SemShim;->' in line:
                        m = re.search(r'Lcom/samsung/android/util/SemShim;->([a-zA-Z0-9_]+)\(([^)]*)\)([a-zA-Z0-9_/[;]*)', line)
                        if m:
                            shim_calls.add(m.groups())

print(f"Total unique SemShim methods needed: {len(shim_calls)}")

smali_lines = [
    ".class public Lcom/samsung/android/util/SemShim;",
    ".super Ljava/lang/Object;",
    ".source \"SemShim.java\"",
    "",
    ".method public constructor <init>()V",
    "    .locals 0",
    "    invoke-direct {p0}, Ljava/lang/Object;-><init>()V",
    "    return-void",
    ".end method",
    ""
]

for name, args, ret in sorted(list(shim_calls)):
    smali_lines.append(f".method public static {name}({args}){ret}")
    if ret == 'V':
        smali_lines.append("    .locals 0")
        smali_lines.append("    return-void")
    elif ret == 'Z':
        smali_lines.append("    .locals 1")
        if name in ('semIsResumed', 'semIsUriValid', 'semIsDefaultFontStyle'):
            smali_lines.append("    const/4 v0, 0x1")
        else:
            smali_lines.append("    const/4 v0, 0x0")
        smali_lines.append("    return v0")
    elif ret == 'I':
        smali_lines.append("    .locals 1")
        if name == 'semGetVibrationIndex':
            smali_lines = smali_lines[:-1]
            smali_lines.append("    .locals 0")
            smali_lines.append("    return p0")
        elif name == 'semGetActiveStreamType':
            smali_lines.append("    const/4 v0, 0x4")
            smali_lines.append("    return v0")
        else:
            smali_lines.append("    const/4 v0, 0x0")
            smali_lines.append("    return v0")
    elif ret == 'J':
        smali_lines.append("    .locals 2")
        smali_lines.append("    const-wide/16 v0, 0x0")
        smali_lines.append("    return-wide v0")
    elif ret == 'F':
        smali_lines.append("    .locals 1")
        smali_lines.append("    const/4 v0, 0x0")
        smali_lines.append("    return v0")
    elif ret == 'Ljava/lang/String;':
        smali_lines.append("    .locals 1")
        smali_lines.append("    const-string v0, \"\"")
        smali_lines.append("    return-object v0")
    elif ret == 'Landroid/graphics/Rect;':
        smali_lines.append("    .locals 1")
        smali_lines.append("    new-instance v0, Landroid/graphics/Rect;")
        smali_lines.append("    invoke-direct {v0}, Landroid/graphics/Rect;-><init>()V")
        smali_lines.append("    return-object v0")
    elif ret == 'Landroid/app/ActivityOptions;':
        smali_lines.append("    .locals 0")
        smali_lines.append("    check-cast p0, Landroid/app/ActivityOptions;")
        smali_lines.append("    return-object p0")
    else:
        smali_lines.append("    .locals 1")
        smali_lines.append("    const/4 v0, 0x0")
        smali_lines.append("    return-object v0")
    smali_lines.append(".end method")
    smali_lines.append("")

shim_out = os.path.join(VP_SMALI, "com", "samsung", "android", "util", "SemShim.smali")
os.makedirs(os.path.dirname(shim_out), exist_ok=True)
with open(shim_out, "w", encoding="utf-8") as fp:
    fp.write("\n".join(smali_lines))

print(f"Wrote generated SemShim.smali with {len(shim_calls)} methods to {shim_out}")
