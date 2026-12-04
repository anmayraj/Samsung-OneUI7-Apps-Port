import os
import re

LAUNCHER_DIR = r"c:\Users\anmay\ANMAY\galaxy port\home_port\launcher"

pattern = re.compile(
    r"invoke-static\s*\{\s*\}\s*,\s*Lcom/android/internal/hidden_from_bootclasspath/[^;]+;->[^\n]+\(\)Z\s*\r?\n\s*move-result\s+([vp]\d+)"
)

total_patched = 0
for root, dirs, files in os.walk(LAUNCHER_DIR):
    for f in files:
        if f.endswith(".smali"):
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8") as fp:
                content = fp.read()
            
            matches = pattern.findall(content)
            if matches:
                new_content = pattern.sub(r"const/4 \1, 0x0", content)
                with open(path, "w", encoding="utf-8") as fp:
                    fp.write(new_content)
                print(f"Patched {len(matches)} occurrences in {f}: {matches}")
                total_patched += len(matches)

print(f"Done! Total patched: {total_patched}")
