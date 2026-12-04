import os

base = r"videoplayer\decompiled_videoplayer"
files_to_patch = []

for root, dirs, files in os.walk(base):
    for f in files:
        if f.endswith('.smali'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                txt = fp.read()
            changed = False
            
            # 1. SeekBar$SemOnSeekBarHoverListener
            if "Landroid/widget/SeekBar$SemOnSeekBarHoverListener;" in txt:
                # In j5/h.smali remove implements
                if f in ("h.smali", "h.1.smali") and ".implements Landroid/widget/SeekBar$SemOnSeekBarHoverListener;" in txt:
                    txt = txt.replace(".implements Landroid/widget/SeekBar$SemOnSeekBarHoverListener;", "# removed SemOnSeekBarHoverListener")
                    changed = True
                    print(f"Removed implements from {path}")
                # In other files replace with Ljava/lang/Object;
                if "Landroid/widget/SeekBar$SemOnSeekBarHoverListener;" in txt and f != "SeekBar$SemOnSeekBarHoverListener.smali":
                    txt = txt.replace("Landroid/widget/SeekBar$SemOnSeekBarHoverListener;", "Ljava/lang/Object;")
                    changed = True
                    print(f"Replaced SemOnSeekBarHoverListener in {path}")

            # 2. Activity$SemTranslucentConversionListener
            if "Landroid/app/Activity$SemTranslucentConversionListener;" in txt:
                if f in ("C.smali", "C.1.smali") and ".implements Landroid/app/Activity$SemTranslucentConversionListener;" in txt:
                    txt = txt.replace(".implements Landroid/app/Activity$SemTranslucentConversionListener;", "# removed SemTranslucentConversionListener")
                    changed = True
                    print(f"Removed implements from {path}")
                if "Landroid/app/Activity$SemTranslucentConversionListener;" in txt and f != "Activity$SemTranslucentConversionListener.smali":
                    txt = txt.replace("Landroid/app/Activity$SemTranslucentConversionListener;", "Ljava/lang/Object;")
                    changed = True
                    print(f"Replaced SemTranslucentConversionListener in {path}")

            if changed:
                with open(path, 'w', encoding='utf-8') as fp:
                    fp.write(txt)

print("Patching complete.")
