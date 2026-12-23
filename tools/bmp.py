#!/usr/bin/env python3
"""Converts PNG files to 24-bit BMP files next to them, for UEFI firmware and the UEFI stub.

    python3 tools/bmp.py boot/splash.png        writes boot/splash.bmp

UEFI reads only uncompressed BMP with no alpha channel. Needs Pillow.
"""
import sys

from PIL import Image


def main():
    """Convert each PNG named on the command line."""
    for path in sys.argv[1:]:
        out = path.rsplit(".", 1)[0] + ".bmp"
        # A transparent pixel becomes black, the colour of the screen behind the splash.
        img = Image.open(path).convert("RGBA")
        black = Image.new("RGBA", img.size, (0, 0, 0, 255))
        Image.alpha_composite(black, img).convert("RGB").save(out, "BMP")
        print(out)


if __name__ == "__main__":
    main()
