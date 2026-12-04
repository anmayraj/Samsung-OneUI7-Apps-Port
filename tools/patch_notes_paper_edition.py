import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")


def replace_method(content: str, signature_prefix: str, new_body: str, label: str) -> str:
    """Replace an exact smali method block idempotently."""
    pattern = re.compile(
        re.escape(signature_prefix) + r".*?\.end method",
        flags=re.DOTALL,
    )
    matches = pattern.findall(content)
    if len(matches) != 1:
        raise RuntimeError(f"Expected 1 match for {label} ({signature_prefix}), found {len(matches)}")
    return pattern.sub(new_body.strip(), content, count=1)


def patch_latency_configuration() -> None:
    """Unlock stylus support, level-3 prediction, unbuffered dispatch, 120Hz cadence, and safe FBR probe."""
    path = os.path.join(
        DECOMPILED_DIR,
        "smali_classes9",
        "com",
        "samsung",
        "android",
        "sdk",
        "pen",
        "engine",
        "SpenLatencyConfiguration.smali",
    )
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    # 1. isDeviceSupportStylus() -> always true for non-Samsung Android 16 stylus tablets
    text = replace_method(
        text,
        ".method private final isDeviceSupportStylus()Z",
        """
.method private final isDeviceSupportStylus()Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method
""",
        "isDeviceSupportStylus",
    )

    # 2. getSupportPredictionInModel() -> always level 3 (highest trajectory prediction tier)
    text = replace_method(
        text,
        ".method private final getSupportPredictionInModel()I",
        """
.method private final getSupportPredictionInModel()I
    .locals 1

    const/4 v0, 0x3

    return v0
.end method
""",
        "getSupportPredictionInModel",
    )

    # 3. isSupportUnbufferedDispatchTouch() -> enable immediate View.requestUnbufferedDispatch()
    text = replace_method(
        text,
        ".method private final isSupportUnbufferedDispatchTouch()Z",
        """
.method private final isSupportUnbufferedDispatchTouch()Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method
""",
        "isSupportUnbufferedDispatchTouch",
    )

    # 4. getHwRefreshRate() -> report 120.0f baseline instead of 0.0f ("NOT IN LIST")
    text = replace_method(
        text,
        ".method private final getHwRefreshRate()F",
        """
.method private final getHwRefreshRate()F
    .locals 1

    const/high16 v0, 0x42f00000    # 120.0f

    return v0
.end method
""",
        "getHwRefreshRate",
    )

    # 5. isSupportFrontBufferRendering() -> delegate cleanly to native SpenFbrDrawPad capability check
    # Main canvas uses AOSP AGLL (GLFrontBufferedRenderer); this prevents Samsung-only FBR overlay crashes.
    text = replace_method(
        text,
        ".method private final isSupportFrontBufferRendering()Z",
        """
.method private final isSupportFrontBufferRendering()Z
    .locals 1

    sget-object v0, Lcom/samsung/android/sdk/pen/engine/fbrDrawPad/SpenFbrDrawPad;->Companion:Lcom/samsung/android/sdk/pen/engine/fbrDrawPad/SpenFbrDrawPad$Companion;

    invoke-virtual {v0}, Lcom/samsung/android/sdk/pen/engine/fbrDrawPad/SpenFbrDrawPad$Companion;->isSupported()Z

    move-result v0

    return v0
.end method
""",
        "isSupportFrontBufferRendering",
    )

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"[OK] Patched {path}")


def patch_composer_agll() -> None:
    """Keep SpenComposer.mDrawLoopType = 3 (SpenDrawLoopHwBuffer; androidx.graphics.lowlatency is R8-stripped in APK)."""
    path = os.path.join(
        DECOMPILED_DIR,
        "smali_classes8",
        "com",
        "samsung",
        "android",
        "sdk",
        "composer",
        "SpenComposer.smali",
    )
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    new_clinit = """.method static constructor <clinit>()V
    .locals 2

    .line 1
    new-instance v0, Lcom/samsung/android/sdk/composer/SpenComposer$Companion;

    .line 2
    .line 3
    const/4 v1, 0x0

    .line 4
    invoke-direct {v0, v1}, Lcom/samsung/android/sdk/composer/SpenComposer$Companion;-><init>(Lkotlin/jvm/internal/DefaultConstructorMarker;)V

    .line 5
    .line 6
    .line 7
    sput-object v0, Lcom/samsung/android/sdk/composer/SpenComposer;->Companion:Lcom/samsung/android/sdk/composer/SpenComposer$Companion;

    .line 8
    .line 9
    const/4 v0, 0x3

    .line 10
    sput v0, Lcom/samsung/android/sdk/composer/SpenComposer;->mDrawLoopType:I

    .line 11
    .line 12
    return-void
.end method"""

    text = replace_method(text, ".method static constructor <clinit>()V", new_clinit, "SpenComposer.<clinit>")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"[OK] Verified SpenComposer mDrawLoopType = 3 (HwBuffer) in {path}")


def patch_paper_theme_resources() -> None:
    """Apply E-Ink warm paper backdrop and curated paper swatches without altering array lengths."""
    # 1. colors.xml: composer_main_background_light -> Warm Ivory E-Ink Paper (#fff4f1ea)
    colors_path = os.path.join(DECOMPILED_DIR, "res", "values", "colors.xml")
    with open(colors_path, "r", encoding="utf-8") as f:
        colors_text = f.read()

    target_color = '<color name="composer_main_background_light">@color/background_color_white</color>'
    new_color = '<color name="composer_main_background_light">#fff4f1ea</color>'
    if target_color in colors_text:
        colors_text = colors_text.replace(target_color, new_color, 1)
    elif new_color not in colors_text:
        raise RuntimeError("Could not find composer_main_background_light in res/values/colors.xml")
    with open(colors_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(colors_text)
    print(f"[OK] Patched {colors_path}")

    # 2. arrays.xml: background_color_setting1 indices 1 & 2 -> Matte E-Ink (#ffedeae2) & Warm Paper (#fff4f1ea)
    arrays_path = os.path.join(DECOMPILED_DIR, "res", "values", "arrays.xml")
    with open(arrays_path, "r", encoding="utf-8") as f:
        arrays_text = f.read()

    old_block = """    <array name="background_color_setting1">
        <item>@color/background_color_white</item>
        <item>#ffe6e6e6</item>
        <item>#fff4e4d7</item>
        <item>#fff5dddd</item>
        <item>#ffcbdadd</item>
        <item>#ff010101</item>
    </array>"""
    new_block = """    <array name="background_color_setting1">
        <item>@color/background_color_white</item>
        <item>#ffedeae2</item>
        <item>#fff4f1ea</item>
        <item>#fff5dddd</item>
        <item>#ffcbdadd</item>
        <item>#ff010101</item>
    </array>"""
    if old_block in arrays_text:
        arrays_text = arrays_text.replace(old_block, new_block, 1)
    elif new_block not in arrays_text:
        raise RuntimeError("Could not find expected background_color_setting1 block in res/values/arrays.xml")
    with open(arrays_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(arrays_text)
    print(f"[OK] Patched {arrays_path}")

    # 3. strings.xml: label the two E-Ink paper swatches clearly
    strings_path = os.path.join(DECOMPILED_DIR, "res", "values", "strings.xml")
    with open(strings_path, "r", encoding="utf-8") as f:
        strings_text = f.read()

    replacements = [
        (
            '<string name="background_color_light_gray">Light gray</string>',
            '<string name="background_color_light_gray">E-Ink Paper</string>',
        ),
        (
            '<string name="background_color_neutral_beige">Neutral beige</string>',
            '<string name="background_color_neutral_beige">Warm Paper</string>',
        ),
    ]
    for old_s, new_s in replacements:
        if old_s in strings_text:
            strings_text = strings_text.replace(old_s, new_s, 1)
        elif new_s not in strings_text:
            raise RuntimeError(f"Could not find string entry {old_s} in res/values/strings.xml")
    with open(strings_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(strings_text)
    print(f"[OK] Patched {strings_path}")


if __name__ == "__main__":
    print("=== Applying Samsung Notes Paper Edition Patches ===")
    patch_latency_configuration()
    patch_composer_agll()
    patch_paper_theme_resources()
    print("=== Paper Edition patches complete ===")
