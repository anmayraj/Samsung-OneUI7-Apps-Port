import os

path = r'videoplayer\decompiled_videoplayer\smali\android\widget\SeekBar$SemOnSeekBarHoverListener.smali'
os.makedirs(os.path.dirname(path), exist_ok=True)
content = """.class public interface abstract Landroid/widget/SeekBar$SemOnSeekBarHoverListener;
.super Ljava/lang/Object;
.source "SeekBar.java"

# virtual methods
.method public abstract onHoverChanged(Landroid/widget/SeekBar;IZ)V
.end method

.method public abstract onStartTrackingHover(Landroid/widget/SeekBar;I)V
.end method

.method public abstract onStopTrackingHover(Landroid/widget/SeekBar;)V
.end method
"""
with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('Created', path)
