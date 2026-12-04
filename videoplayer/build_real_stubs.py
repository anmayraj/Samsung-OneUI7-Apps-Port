import os, sys, shutil, subprocess, zipfile

PORT_DIR = r"c:\Users\anmay\ANMAY\galaxy port"
VP_DIR = os.path.join(PORT_DIR, "videoplayer")
BUILD_SRC = os.path.join(VP_DIR, "stubs_build_src")
BUILD_CLASSES = os.path.join(VP_DIR, "stubs_build_classes")
ANDROID_JAR = r"C:\Users\anmay\AppData\Local\Android\Sdk\platforms\android-34\android.jar"
D8_BAT = r"C:\Users\anmay\AppData\Local\Android\Sdk\build-tools\35.0.0\d8.bat"
APKTOOL_JAR = os.path.join(PORT_DIR, "tools", "apktool.jar")
VP_SMALI = os.path.join(VP_DIR, "decompiled_videoplayer", "smali")

shutil.rmtree(BUILD_SRC, ignore_errors=True)
shutil.rmtree(BUILD_CLASSES, ignore_errors=True)
os.makedirs(BUILD_SRC, exist_ok=True)
os.makedirs(BUILD_CLASSES, exist_ok=True)

# 1. SemMediaPlayer.java
media_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "media")
os.makedirs(media_dir, exist_ok=True)

with open(os.path.join(media_dir, "SemMediaPlayer.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.media;

import android.content.Context;
import android.graphics.Bitmap;
import android.media.AudioAttributes;
import android.media.MediaFormat;
import android.media.MediaMetadataRetriever;
import android.media.MediaPlayer;
import android.media.PlaybackParams;
import android.media.TimedText;
import android.net.Uri;
import android.os.Build;
import android.util.Log;
import android.view.Surface;
import android.view.SurfaceHolder;
import android.widget.VideoView;
import java.io.FileDescriptor;
import java.io.InputStream;
import java.util.List;

public class SemMediaPlayer {
    private static final String TAG = "SemMediaPlayerReal";
    private final MediaPlayer mMediaPlayer;
    private OnInitCompleteListener mOnInitCompleteListener;
    private OnPlaybackCompleteListener mOnPlaybackCompleteListener;
    private OnErrorListener mOnErrorListener;
    private OnInfoListener mOnInfoListener;
    private OnVideoSizeChangedListener mOnVideoSizeChangedListener;
    private OnSeekCompleteListener mOnSeekCompleteListener;
    private OnBufferingUpdateListener mOnBufferingUpdateListener;
    private OnTimedTextListener mOnTimedTextListener;
    private Uri mCurrentUri;
    private Context mContext;
    private int mLastRenderedPos = 0;

    public static class TrackInfo {
        private final int mTrackType;
        private final int mVideoWidth;
        private final int mVideoHeight;
        private final int mFrameRate;
        private final String mName;
        private final String mLanguage;

        public TrackInfo(int type, int width, int height, int fps, String name, String lang) {
            this.mTrackType = type;
            this.mVideoWidth = width;
            this.mVideoHeight = height;
            this.mFrameRate = fps;
            this.mName = name;
            this.mLanguage = lang;
        }

        public int getTrackType() { return mTrackType; }
        public int getVideoWidth() { return mVideoWidth; }
        public int getVideoHeight() { return mVideoHeight; }
        public int getFrameRate() { return mFrameRate; }
        public String getName() { return mName != null ? mName : "Track"; }
        public String getLanguage() { return mLanguage != null ? mLanguage : "und"; }
    }

    public interface OnInitCompleteListener {
        void onInitComplete(SemMediaPlayer player, TrackInfo[] trackInfo);
    }
    public interface OnPlaybackCompleteListener {
        void onPlaybackComplete(SemMediaPlayer player);
    }
    public interface OnErrorListener {
        boolean onError(SemMediaPlayer player, int what, int extra);
    }
    public interface OnInfoListener {
        boolean onInfo(SemMediaPlayer player, int what, int extra);
    }
    public interface OnVideoSizeChangedListener {
        void onVideoSizeChanged(SemMediaPlayer player, int width, int height);
    }
    public interface OnSeekCompleteListener {
        void onSeekComplete(SemMediaPlayer player);
    }
    public interface OnBufferingUpdateListener {
        void onBufferingUpdate(SemMediaPlayer player, int percent);
    }
    public interface OnTimedTextListener {
        void onTimedText(SemMediaPlayer player, TimedText text);
    }

    public SemMediaPlayer() {
        mMediaPlayer = new MediaPlayer();
        setupInternalListeners();
    }

    private void setupInternalListeners() {
        mMediaPlayer.setOnPreparedListener(new MediaPlayer.OnPreparedListener() {
            @Override
            public void onPrepared(MediaPlayer mp) {
                Log.d(TAG, "mMediaPlayer onPrepared! Width: " + mp.getVideoWidth() + ", Height: " + mp.getVideoHeight());
                if (mOnInitCompleteListener != null) {
                    TrackInfo[] tracks = buildTrackInfo();
                    mOnInitCompleteListener.onInitComplete(SemMediaPlayer.this, tracks);
                }
            }
        });
        mMediaPlayer.setOnCompletionListener(new MediaPlayer.OnCompletionListener() {
            @Override
            public void onCompletion(MediaPlayer mp) {
                if (mOnPlaybackCompleteListener != null) {
                    mOnPlaybackCompleteListener.onPlaybackComplete(SemMediaPlayer.this);
                }
            }
        });
        mMediaPlayer.setOnErrorListener(new MediaPlayer.OnErrorListener() {
            @Override
            public boolean onError(MediaPlayer mp, int what, int extra) {
                if (mOnErrorListener != null) {
                    return mOnErrorListener.onError(SemMediaPlayer.this, what, extra);
                }
                return false;
            }
        });
        mMediaPlayer.setOnInfoListener(new MediaPlayer.OnInfoListener() {
            @Override
            public boolean onInfo(MediaPlayer mp, int what, int extra) {
                if (mOnInfoListener != null) {
                    return mOnInfoListener.onInfo(SemMediaPlayer.this, what, extra);
                }
                return false;
            }
        });
        mMediaPlayer.setOnVideoSizeChangedListener(new MediaPlayer.OnVideoSizeChangedListener() {
            @Override
            public void onVideoSizeChanged(MediaPlayer mp, int width, int height) {
                if (mOnVideoSizeChangedListener != null) {
                    mOnVideoSizeChangedListener.onVideoSizeChanged(SemMediaPlayer.this, width, height);
                }
            }
        });
        mMediaPlayer.setOnSeekCompleteListener(new MediaPlayer.OnSeekCompleteListener() {
            @Override
            public void onSeekComplete(MediaPlayer mp) {
                if (mOnSeekCompleteListener != null) {
                    mOnSeekCompleteListener.onSeekComplete(SemMediaPlayer.this);
                }
            }
        });
        mMediaPlayer.setOnBufferingUpdateListener(new MediaPlayer.OnBufferingUpdateListener() {
            @Override
            public void onBufferingUpdate(MediaPlayer mp, int percent) {
                if (mOnBufferingUpdateListener != null) {
                    mOnBufferingUpdateListener.onBufferingUpdate(SemMediaPlayer.this, percent);
                }
            }
        });
        mMediaPlayer.setOnTimedTextListener(new MediaPlayer.OnTimedTextListener() {
            @Override
            public void onTimedText(MediaPlayer mp, TimedText text) {
                if (mOnTimedTextListener != null) {
                    mOnTimedTextListener.onTimedText(SemMediaPlayer.this, text);
                }
            }
        });
    }

    private TrackInfo[] buildTrackInfo() {
        int width = mMediaPlayer.getVideoWidth();
        int height = mMediaPlayer.getVideoHeight();
        try {
            MediaPlayer.TrackInfo[] src = mMediaPlayer.getTrackInfo();
            if (src != null && src.length > 0) {
                TrackInfo[] out = new TrackInfo[src.length];
                for (int i = 0; i < src.length; i++) {
                    int type = src[i].getTrackType();
                    String lang = src[i].getLanguage();
                    out[i] = new TrackInfo(type, width > 0 ? width : 1920, height > 0 ? height : 1080, 30, "Track " + (i + 1), lang != null ? lang : "und");
                }
                return out;
            }
        } catch (Exception ignored) {}

        return new TrackInfo[] {
            new TrackInfo(1, width > 0 ? width : 1920, height > 0 ? height : 1080, 30, "Video", "und"),
            new TrackInfo(2, 0, 0, 0, "Audio", "und")
        };
    }

    public void init(Context context, Uri uri) {
        this.mContext = context;
        this.mCurrentUri = uri;
        try {
            mMediaPlayer.reset();
            setupInternalListeners();
            mMediaPlayer.setDataSource(context, uri);
            mMediaPlayer.prepareAsync();
        } catch (Exception e) {
            Log.e(TAG, "init(context, uri) failed", e);
        }
    }

    public void init(FileDescriptor fd) {
        try {
            mMediaPlayer.reset();
            setupInternalListeners();
            mMediaPlayer.setDataSource(fd);
            mMediaPlayer.prepareAsync();
        } catch (Exception e) {
            Log.e(TAG, "init(fd) failed", e);
        }
    }

    public void init(FileDescriptor fd, long offset, long length) {
        try {
            mMediaPlayer.reset();
            setupInternalListeners();
            mMediaPlayer.setDataSource(fd, offset, length);
            mMediaPlayer.prepareAsync();
        } catch (Exception e) {
            Log.e(TAG, "init(fd, offset, length) failed", e);
        }
    }

    public void start() {
        try {
            mMediaPlayer.start();
        } catch (Exception e) {
            Log.e(TAG, "start() failed", e);
        }
    }

    public void pause() {
        try {
            mMediaPlayer.pause();
        } catch (Exception e) {
            Log.e(TAG, "pause() failed", e);
        }
    }

    public void stop() {
        try {
            mMediaPlayer.stop();
        } catch (Exception e) {
            Log.e(TAG, "stop() failed", e);
        }
    }

    public void release() {
        try {
            mMediaPlayer.release();
        } catch (Exception e) {
            Log.e(TAG, "release() failed", e);
        }
    }

    public void reset() {
        try {
            mMediaPlayer.reset();
            setupInternalListeners();
        } catch (Exception e) {
            Log.e(TAG, "reset() failed", e);
        }
    }

    public boolean isPlaying() {
        try {
            return mMediaPlayer.isPlaying();
        } catch (Exception e) {
            return false;
        }
    }

    public boolean isLooping() {
        try {
            return mMediaPlayer.isLooping();
        } catch (Exception e) {
            return false;
        }
    }

    public void setLooping(boolean looping) {
        try {
            mMediaPlayer.setLooping(looping);
        } catch (Exception e) {
            Log.e(TAG, "setLooping failed", e);
        }
    }

    public int getCurrentPosition() {
        try {
            int pos = mMediaPlayer.getCurrentPosition();
            mLastRenderedPos = pos;
            return pos;
        } catch (Exception e) {
            return mLastRenderedPos;
        }
    }

    public int getDuration() {
        try {
            return mMediaPlayer.getDuration();
        } catch (Exception e) {
            return 0;
        }
    }

    public int getLastRenderedVideoPosition() {
        return getCurrentPosition();
    }

    public void seekTo(int msec) {
        try {
            mMediaPlayer.seekTo(msec);
        } catch (Exception e) {
            Log.e(TAG, "seekTo(int) failed", e);
        }
    }

    public void seekTo(int msec, int mode) {
        try {
            if (Build.VERSION.SDK_INT >= 26) {
                mMediaPlayer.seekTo((long) msec, MediaPlayer.SEEK_CLOSEST);
            } else {
                mMediaPlayer.seekTo(msec);
            }
        } catch (Exception e) {
            Log.e(TAG, "seekTo(int, int) failed", e);
        }
    }

    public void setSurface(Surface surface) {
        try {
            mMediaPlayer.setSurface(surface);
        } catch (Exception e) {
            Log.e(TAG, "setSurface failed", e);
        }
    }

    public void setDisplay(SurfaceHolder sh) {
        try {
            mMediaPlayer.setDisplay(sh);
        } catch (Exception e) {
            Log.e(TAG, "setDisplay failed", e);
        }
    }

    public void setVolume(float left, float right) {
        try {
            mMediaPlayer.setVolume(left, right);
        } catch (Exception e) {
            Log.e(TAG, "setVolume failed", e);
        }
    }

    public void setPlaybackParams(PlaybackParams params) {
        try {
            mMediaPlayer.setPlaybackParams(params);
        } catch (Exception e) {
            Log.e(TAG, "setPlaybackParams failed", e);
        }
    }

    public PlaybackParams getPlaybackParams() {
        try {
            return mMediaPlayer.getPlaybackParams();
        } catch (Exception e) {
            return null;
        }
    }

    public void setAudioAttributes(AudioAttributes attributes) {
        try {
            mMediaPlayer.setAudioAttributes(attributes);
        } catch (Exception e) {
            Log.e(TAG, "setAudioAttributes failed", e);
        }
    }

    public void setScreenOnWhilePlaying(boolean screenOn) {
        try {
            mMediaPlayer.setScreenOnWhilePlaying(screenOn);
        } catch (Exception e) {
            Log.e(TAG, "setScreenOnWhilePlaying failed", e);
        }
    }

    public void selectTrack(int index) {
        try {
            mMediaPlayer.selectTrack(index);
        } catch (Exception e) {
            Log.e(TAG, "selectTrack failed", e);
        }
    }

    public void deselectTrack(int index) {
        try {
            mMediaPlayer.deselectTrack(index);
        } catch (Exception e) {
            Log.e(TAG, "deselectTrack failed", e);
        }
    }

    public TrackInfo[] getTrackInfo() {
        return buildTrackInfo();
    }

    public Bitmap getCurrentFrame() {
        return getCurrentFrame(0, 0);
    }

    public Bitmap getCurrentFrame(int mode) {
        return getCurrentFrame(0, 0);
    }

    public Bitmap getCurrentFrame(int width, int height) {
        if (mCurrentUri != null && mContext != null) {
            try {
                MediaMetadataRetriever mmr = new MediaMetadataRetriever();
                mmr.setDataSource(mContext, mCurrentUri);
                long timeUs = ((long) getCurrentPosition()) * 1000L;
                Bitmap bm = mmr.getFrameAtTime(timeUs, MediaMetadataRetriever.OPTION_CLOSEST);
                mmr.release();
                return bm;
            } catch (Exception e) {
                Log.e(TAG, "getCurrentFrame failed", e);
            }
        }
        return null;
    }

    public void setOnInitCompleteListener(OnInitCompleteListener l) { this.mOnInitCompleteListener = l; }
    public void setOnPlaybackCompleteListener(OnPlaybackCompleteListener l) { this.mOnPlaybackCompleteListener = l; }
    public void setOnErrorListener(OnErrorListener l) { this.mOnErrorListener = l; }
    public void setOnInfoListener(OnInfoListener l) { this.mOnInfoListener = l; }
    public void setOnVideoSizeChangedListener(OnVideoSizeChangedListener l) { this.mOnVideoSizeChangedListener = l; }
    public void setOnSeekCompleteListener(OnSeekCompleteListener l) { this.mOnSeekCompleteListener = l; }
    public void setOnBufferingUpdateListener(OnBufferingUpdateListener l) { this.mOnBufferingUpdateListener = l; }
    public void setOnTimedTextListener(OnTimedTextListener l) { this.mOnTimedTextListener = l; }

    public boolean setParameter(int key, int value) { return true; }
    public boolean setParameter(int key, String value) { return true; }
    public void setPlaybackEffect(int a, int b) {}
    public void setAudioVolumeFade(int a, int b, int c, int d, int e) {}
    public void setBackgroundMusic(Object bm) {}
    public void setDynamicViewingConfigurations(List list) {}
    public void setVideoFrc(int a, float b, boolean c) {}
    public void setPlaybackRange(int start, int end) {}
    public void addSubtitleSource(InputStream is, MediaFormat format) {}
    public void addTimedTextSource(String path, String mimeType) {}
    public void removeOutbandSubtitleSources() {}
    public void removeOutbandTimedTextSources() {}
    public void setSubtitleControllerAndAnchor(Context c, VideoView v) {}
}
""")

# 2. SemSoundAssistantManager.java
with open(os.path.join(media_dir, "SemSoundAssistantManager.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.media;
import android.content.Context;
public class SemSoundAssistantManager {
    public SemSoundAssistantManager(Context c) {}
    public boolean isMultiSoundOn() { return false; }
}
""")

# 3. FloatingFeature.java
feat_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "feature")
os.makedirs(feat_dir, exist_ok=True)
with open(os.path.join(feat_dir, "FloatingFeature.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.feature;
public class FloatingFeature {
    private static final FloatingFeature sInstance = new FloatingFeature();
    public static FloatingFeature getInstance() { return sInstance; }
    public boolean getEnableStatus(String tag) { return false; }
}
""")

# 4. SemMenuItem.java
view_dir = os.path.join(BUILD_SRC, "android", "view")
os.makedirs(view_dir, exist_ok=True)
with open(os.path.join(view_dir, "SemMenuItem.java"), "w", encoding="utf-8") as f:
    f.write("""package android.view;
public interface SemMenuItem {
    void setBadgeText(String text);
}
""")

# 5. SlookImpl.java and SlookResourceManager.java
look_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "sdk", "look")
os.makedirs(look_dir, exist_ok=True)
with open(os.path.join(look_dir, "SlookImpl.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.sdk.look;
public class SlookImpl {
    public static boolean isFeatureEnabled(int type) { return false; }
    public static int getVersionCode() { return 1; }
}
""")

with open(os.path.join(look_dir, "SlookResourceManager.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.sdk.look;
import android.content.Context;
public class SlookResourceManager {
    public static int getInt(int id) { return 0; }
    public static CharSequence getText(Context c, int id) { return ""; }
    public static int getDrawableId(int id) { return 0; }
}
""")

# 6. AirButtonImpl, WritingBuddyImpl, SmartClipMetaUtils
air_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "airbutton")
os.makedirs(air_dir, exist_ok=True)
with open(os.path.join(air_dir, "AirButtonImpl.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.airbutton;
import android.view.View;
public class AirButtonImpl {
    public interface OnItemSelectedListener {}
    public AirButtonImpl(View v) {}
}
""")

wb_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "writingbuddy")
os.makedirs(wb_dir, exist_ok=True)
with open(os.path.join(wb_dir, "WritingBuddyImpl.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.writingbuddy;
import android.view.View;
public class WritingBuddyImpl {
    public interface OnImageWritingListener {}
    public interface OnTextWritingListener {}
    public WritingBuddyImpl(View v) {}
}
""")

clip_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "smartclip")
os.makedirs(clip_dir, exist_ok=True)
with open(os.path.join(clip_dir, "SmartClipMetaUtils.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.smartclip;
import android.view.View;
public class SmartClipMetaUtils {
    public static boolean addMetaTag(View v, Object tag) { return false; }
    public static boolean clearAllMetaTag(View v) { return false; }
    public static int extractDefaultSmartClipData(View v, Object data, Object area) { return 0; }
}
""")

# 7. SemEventDelegationManager.java
sep_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "sepunion")
os.makedirs(sep_dir, exist_ok=True)
with open(os.path.join(sep_dir, "SemEventDelegationManager.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.sepunion;
import android.app.PendingIntent;
import android.content.IntentFilter;
import java.util.List;
public class SemEventDelegationManager {
    public void registerPendingIntent(IntentFilter f, PendingIntent p, int i, List l) {}
    public void unregisterPendingIntent(IntentFilter f, PendingIntent p, int i, List l) {}
}
""")

# 8. CocktailBarManager.java and FeedsInfo.java
cocktail_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "cocktailbar")
os.makedirs(cocktail_dir, exist_ok=True)
with open(os.path.join(cocktail_dir, "CocktailBarManager.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.cocktailbar;
import android.content.Context;
public class CocktailBarManager {
    public static class CocktailBarFeedsListener {}
    public static class CocktailBarStateListener {}
    private static final CocktailBarManager sInstance = new CocktailBarManager();
    public static CocktailBarManager getInstance(Context c) { return sInstance; }
}
""")

with open(os.path.join(cocktail_dir, "FeedsInfo.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.cocktailbar;
public class FeedsInfo {
    public static class Builder {
        public FeedsInfo build() { return new FeedsInfo(); }
    }
}
""")

# 9. Missing SemMediaCapture listeners
mc_dir = os.path.join(BUILD_SRC, "com", "samsung", "android", "media", "mediacapture")
os.makedirs(mc_dir, exist_ok=True)
with open(os.path.join(mc_dir, "SemMediaCaptureExtra.java"), "w", encoding="utf-8") as f:
    f.write("""package com.samsung.android.media.mediacapture;
public class SemMediaCaptureExtra {
    public interface OnDecodingCompletionListener {
        void onDecodingCompletion();
    }
    public interface OnDecodingUpdatedListener {
        void onDecodingUpdated(int progress);
    }
    public interface OnPlaybackCompletionListener {
        void onPlaybackCompletion();
    }
    public interface OnRenderingStartedListener {
        void onRenderingStarted();
    }
}
""")

print("All Java source files generated.")

# Compile with javac
java_files = []
for root, dirs, files in os.walk(BUILD_SRC):
    for file in files:
        if file.endswith(".java"):
            java_files.append(os.path.join(root, file))

cmd_javac = ["javac", "-cp", ANDROID_JAR, "-d", BUILD_CLASSES] + java_files
print("Compiling Java files with javac...")
res = subprocess.run(cmd_javac, capture_output=True, text=True)
if res.returncode != 0:
    print("javac ERROR:", res.stderr)
    sys.exit(1)
print("javac compilation successful.")

# Convert to classes.dex using d8.bat
class_files = []
for root, dirs, files in os.walk(BUILD_CLASSES):
    for file in files:
        if file.endswith(".class"):
            class_files.append(os.path.join(root, file))

dex_out_dir = os.path.join(VP_DIR, "stubs_dex_out")
shutil.rmtree(dex_out_dir, ignore_errors=True)
os.makedirs(dex_out_dir, exist_ok=True)

cmd_d8 = [D8_BAT, "--lib", ANDROID_JAR, "--output", dex_out_dir] + class_files
print("Converting classes to dex with d8...")
res = subprocess.run(cmd_d8, shell=True, capture_output=True, text=True)
if res.returncode != 0:
    print("d8 ERROR:", res.stderr)
    sys.exit(1)
print("d8 conversion successful. classes.dex generated.")

# Package dex into temporary zip and decompile with apktool
temp_zip = os.path.join(VP_DIR, "temp_stubs.zip")
with zipfile.ZipFile(temp_zip, "w") as z:
    z.write(os.path.join(dex_out_dir, "classes.dex"), "classes.dex")

decompiled_stubs_dir = os.path.join(VP_DIR, "temp_stubs_decompiled")
shutil.rmtree(decompiled_stubs_dir, ignore_errors=True)

print("Decompiling stubs dex with apktool...")
cmd_apktool = ["java", "-jar", APKTOOL_JAR, "d", temp_zip, "-o", decompiled_stubs_dir, "-f"]
res = subprocess.run(cmd_apktool, capture_output=True, text=True)
if res.returncode != 0:
    print("apktool d ERROR:", res.stderr)
    sys.exit(1)
print("apktool decompiled stubs successfully.")

# Copy decompiled smali into videoplayer/decompiled_videoplayer/smali
src_smali = os.path.join(decompiled_stubs_dir, "smali")
for root, dirs, files in os.walk(src_smali):
    rel = os.path.relpath(root, src_smali)
    target_dir = os.path.join(VP_SMALI, rel) if rel != "." else VP_SMALI
    os.makedirs(target_dir, exist_ok=True)
    for f in files:
        if f.endswith(".smali"):
            # Check for SemMediaCaptureExtra inner classes rename
            target_name = f
            if f.startswith("SemMediaCaptureExtra$"):
                target_name = f.replace("SemMediaCaptureExtra$", "SemMediaCapture$")
            target_path = os.path.join(target_dir, target_name)
            
            with open(os.path.join(root, f), "r", encoding="utf-8") as sfp:
                scontent = sfp.read()
            scontent = scontent.replace("SemMediaCaptureExtra", "SemMediaCapture")
            with open(target_path, "w", encoding="utf-8") as dfp:
                dfp.write(scontent)
            print(f"Injected smali: {target_name} -> {target_path}")

print("=== Phase 3 Completed: Real SemMediaPlayer & stubs compiled and injected! ===")
