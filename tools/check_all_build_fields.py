import os, re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")

build_field_pattern = re.compile(r'sget[a-z0-9/]*\s+([pv0-9]+),\s+Landroid/os/Build(?:\$VERSION)?;->([A-Za-z0-9_]+):')

found = {}
for root, _, files in os.walk(DECOMPILED_DIR):
    for f in files:
        if f.endswith(".smali"):
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8", errors="ignore") as fp:
                for idx, line in enumerate(fp):
                    m = build_field_pattern.search(line)
                    if m:
                        field_name = m.group(2)
                        if field_name not in found:
                            found[field_name] = []
                        found[field_name].append((path, idx + 1, line.strip()))

print("Summary of Build/Build$VERSION fields found:")
for fld, occurrences in sorted(found.items()):
    print(f"  Field: {fld} (count: {len(occurrences)})")
    if fld.startswith("SEM") or fld.startswith("sem") or fld in ["CODENAME", "PREVIEW_SDK_INT"]:
        for occ in occurrences[:5]:
            print(f"    {occ[0]}:{occ[1]} -> {occ[2]}")
