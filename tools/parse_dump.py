import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')

path = sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/anmay/.gemini/antigravity/brain/e44eee25-774c-4264-b268-2187f7f42e86/scratch/notes_main.xml'
tree = ET.parse(path)
for n in tree.iter('node'):
    text = n.attrib.get('text', '')
    desc = n.attrib.get('content-desc', '')
    res_id = n.attrib.get('resource-id', '')
    bounds = n.attrib.get('bounds', '')
    clickable = n.attrib.get('clickable', '')
    if text or desc or ('btn' in res_id) or ('create' in res_id):
        print(f"{res_id} | text='{text}' | desc='{desc}' | click={clickable} | bounds={bounds}")
