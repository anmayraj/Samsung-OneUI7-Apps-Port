import os, re

PORT_DIR = r"c:\Users\anmay\ANMAY\galaxy port"
VP_SMALI = os.path.join(PORT_DIR, "videoplayer", "decompiled_videoplayer", "smali")

total_sem_build = 0

# 1. Patch SEM Build & UserHandle
for root, dirs, files in os.walk(VP_SMALI):
    for f in files:
        if f.endswith(".smali"):
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8", errors="ignore") as fp:
                content = fp.read()
            
            orig = content
            
            # SEM_INT / SEM_PLATFORM_INT / SEM_FIRST_SDK_INT
            content = re.sub(r'sget\s+([a-zA-Z0-9]+),\s*Landroid/os/Build\$VERSION;->SEM_INT:I', r'const \1, 0x27100', content)
            content = re.sub(r'sget\s+([a-zA-Z0-9]+),\s*Landroid/os/Build\$VERSION;->SEM_PLATFORM_INT:I', r'const \1, 0x27100', content)
            content = re.sub(r'sget\s+([a-zA-Z0-9]+),\s*Landroid/os/Build\$VERSION;->SEM_FIRST_SDK_INT:I', r'const/16 \1, 0x22', content)
            
            # semGetMyUserId -> const/4 vx, 0x0
            content = re.sub(r'invoke-static\s*\{\},\s*Landroid/os/UserHandle;->semGetMyUserId\(\)I\s*\n\s*move-result\s+([a-zA-Z0-9]+)',
                             r'const/4 \1, 0x0', content)
            
            # SEM_ALL -> myUserHandle()
            content = re.sub(r'sget-object\s+([a-zA-Z0-9]+),\s*Landroid/os/UserHandle;->SEM_ALL:Landroid/os/UserHandle;',
                             r'invoke-static {}, Landroid/os/Process;->myUserHandle()Landroid/os/UserHandle;\n    move-result-object \1', content)
            
            # sendBroadcastAsUser -> sendBroadcast
            content = re.sub(r'invoke-virtual\s*\{([a-zA-Z0-9]+),\s*([a-zA-Z0-9]+),\s*[a-zA-Z0-9]+\},\s*Landroid/content/Context;->sendBroadcastAsUser\(Landroid/content/Intent;Landroid/os/UserHandle;\)V',
                             r'invoke-virtual {\1, \2}, Landroid/content/Context;->sendBroadcast(Landroid/content/Intent;)V', content)

            if content != orig:
                with open(path, "w", encoding="utf-8") as fp:
                    fp.write(content)
                total_sem_build += 1

print(f"Patched SEM Build & UserHandle across {total_sem_build} files.")
