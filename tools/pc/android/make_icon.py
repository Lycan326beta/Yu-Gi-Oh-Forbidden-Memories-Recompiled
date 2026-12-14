#!/usr/bin/env python3
"""The Android app's icon files from one square picture (needs Pillow):

    python tools/pc/android/make_icon.py <picture.png>

Writes src/pc/platform/android/res/mipmap-xxxhdpi/icon_art.png, the whole
picture for Android 8 and later (icon.xml: they show its middle two thirds,
cut to the phone's shape), and icon.png beside it, that middle with rounded
corners, for older ones. package_android.py puts the folder in the APK."""
import os, sys
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))),
                   "src", "pc", "platform", "android", "res", "mipmap-xxxhdpi")
ART, PLAIN, CORNER = 432, 192, 36   # 108 dp, 48 dp and its corners at 4 pixels a dp


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    picture = Image.open(sys.argv[1]).convert("RGB")
    if picture.width != picture.height or picture.width < ART:
        sys.exit(f"{sys.argv[1]} is {picture.width} x {picture.height}: a square of {ART} pixels or more is needed")
    os.makedirs(OUT, exist_ok=True)
    picture.resize((ART, ART), Image.LANCZOS).save(os.path.join(OUT, "icon_art.png"), optimize=True)
    side = picture.width
    middle = picture.crop((side // 6, side // 6, side - side // 6, side - side // 6)).resize((PLAIN, PLAIN), Image.LANCZOS)
    mask = Image.new("L", (PLAIN * 4, PLAIN * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, PLAIN * 4 - 1, PLAIN * 4 - 1), CORNER * 4, fill=255)
    middle.putalpha(mask.resize((PLAIN, PLAIN), Image.LANCZOS))
    middle.save(os.path.join(OUT, "icon.png"), optimize=True)


if __name__ == "__main__":
    main()
