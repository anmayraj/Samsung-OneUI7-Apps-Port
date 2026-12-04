import os, time
from concurrent.futures import ThreadPoolExecutor

base_dir = 'notes/decompiled_notes'

def check_file(path):
    hits = []
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            if 'SEM_INT' in content or 'SEM_PLATFORM_INT' in content:
                hits.append(('sem_int', path))
            if 'SemFloatingFeature' in content:
                hits.append(('floating', path))
            if 'SemCscFeature' in content:
                hits.append(('csc', path))
            if 'MANUFACTURER' in content or 'BRAND' in content:
                if 'samsung' in content.lower():
                    hits.append(('mfr', path))
            if 'samsung.account' in content.lower():
                hits.append(('account', path))
    except Exception:
        pass
    return hits

all_files = []
t0 = time.time()
for root, dirs, files in os.walk(base_dir):
    for f in files:
        if f.endswith('.smali'):
            all_files.append(os.path.join(root, f))

t1 = time.time()
print(f'Found {len(all_files)} smali files in {t1-t0:.2f}s')

results = {'sem_int': [], 'floating': [], 'csc': [], 'mfr': [], 'account': []}
with ThreadPoolExecutor(max_workers=16) as pool:
    for file_hits in pool.map(check_file, all_files):
        for kind, path in file_hits:
            results[kind].append(path)

t2 = time.time()
print(f'Scanned all files in {t2-t1:.2f}s')

for k, v in results.items():
    print(f'{k}: {len(v)} matches')
    for p in v[:10]:
        print(f'   {os.path.relpath(p, base_dir)}')
