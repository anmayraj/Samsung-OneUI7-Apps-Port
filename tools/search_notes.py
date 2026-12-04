import os
import sys

def search_files(root_dir, queries):
    results = {q: [] for q in queries}
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            if f.endswith('.smali') or f.endswith('.xml'):
                full_path = os.path.join(dirpath, f)
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as fp:
                        content = fp.read()
                        for q in queries:
                            if q.lower() in content.lower():
                                for i, line in enumerate(content.splitlines(), 1):
                                    if q.lower() in line.lower():
                                        results[q].append((full_path, i, line.strip()))
                except Exception as e:
                    pass
    return results

if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else 'notes/decompiled_notes'
    queries = sys.argv[2:]
    res = search_files(root, queries)
    for q, matches in res.items():
        print(f"=== Query: {q} (Total: {len(matches)}) ===")
        for path, line_no, text in matches[:25]:
            print(f"{path}:{line_no}: {text}")
