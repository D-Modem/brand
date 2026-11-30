#!/usr/bin/env python3
"""Makes the D-Modem README badges (badges/*.svg), in the shape of shields.io badges.

Each badge has two parts: a dark label with the mark on the left, and a value
in a colour on the right. There are two styles: "flat" (20 px high, as the
default shields.io badge) and "for-the-badge" (28 px high, capitals). The
text uses the brand monospace font, thus the width of each part comes from
the number of characters. The colours come from tools/gen.py.

    python3 tools/badges.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import BG, BOOKS, DIM, FONT, GREEN, INK, REPOS, ROOT, wave_path  # noqa: E402

OUT = os.path.join(ROOT, "badges")
RED = REPOS["D-Modem"]["color"]

# The badges: file name -> (label, value, colour of the value, colour of the value text).
BADGES = {
    "powered-by-d-modem": ("powered by", "D-Modem", RED, BG),
    "works-with-d-modem": ("works with", "D-Modem", RED, BG),
    "d-modem-suite": ("part of", "D-Modem suite", INK, BG),
    "v92": ("D-Modem", "V.92 56K", GREEN, BG),
}

# The two styles: height, font size, width of one character, side padding, logo size, capitals.
STYLES = {
    "flat": dict(h=20, size=11, cw=6.6, pad=6, logo=14, caps=False, rx=3, weight="400", spacing=0),
    "for-the-badge": dict(h=28, size=10, cw=6.0, pad=10, logo=16, caps=True, rx=0, weight="700", spacing=1.2),
}


def logo(x, y, h, gid):
    """Return SVG for the mark (the D with the Rainbow Book stripes and the carrier), h pixels high, at (x, y)."""
    w = h * 330 / 380
    stops = "".join(f'<stop offset="{i / 6:.4f}" stop-color="{c}"/><stop offset="{(i + 1) / 6:.4f}" stop-color="{c}"/>'
                    for i, (_, _, c) in enumerate(BOOKS))
    return (f'<svg x="{x}" y="{y}" width="{w:.2f}" height="{h}" viewBox="100 60 330 380">'
            f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="78" x2="0" y2="422">'
            f'{stops}</linearGradient></defs>'
            f'<path d="M140 100 H240 A150 150 0 0 1 240 400 H140 Z" fill="none" stroke="url(#{gid})" '
            f'stroke-width="44" stroke-linejoin="round"/>'
            f'<path d="{wave_path(178, 362, 250, 56, 2.5, 0.5)}" fill="none" stroke="{INK}" stroke-width="24" '
            f'stroke-linecap="round" stroke-linejoin="round"/></svg>'), w


def text_len(text, st):
    """Return the width in pixels of text in a style: the number of characters times the character width."""
    return len(text) * (st["cw"] + st["spacing"]) - st["spacing"]


def badge(label, value, color, ink, style):
    """Return the SVG of one badge: label and mark on a dark part, value on a part in colour."""
    st = STYLES[style]
    if st["caps"]:
        label, value = label.upper(), value.upper()
    h, pad = st["h"], st["pad"]
    lsz = st["logo"]
    mark, mw = logo(pad, (h - lsz) / 2, lsz, f"books-{style}")
    lw_text, vw_text = text_len(label, st), text_len(value, st)
    left = pad + mw + 4 + lw_text + pad
    right = pad + vw_text + pad
    total = left + right
    ty = h / 2 + st["size"] * 0.35
    common = (f'font-family="{FONT}" font-size="{st["size"]}" '
              f'letter-spacing="{st["spacing"]}" lengthAdjust="spacingAndGlyphs"')
    # A thin strip with the six Rainbow Book colours at the bottom of the dark part.
    sw = left / 6
    strip = "".join(f'<rect x="{i * sw:.2f}" y="{h - 2}" width="{sw + 0.2:.2f}" height="2" fill="{c}"/>'
                    for i, (_, _, c) in enumerate(BOOKS))
    title = f"{label}: {value}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total:.0f}" height="{h}" viewBox="0 0 {total:.2f} {h}" role="img" aria-label="{title}">
<title>{title}</title>
<clipPath id="r-{style}"><rect width="{total:.2f}" height="{h}" rx="{st["rx"]}"/></clipPath>
<g clip-path="url(#r-{style})">
<rect width="{left:.2f}" height="{h}" fill="{BG}"/>
<rect x="{left:.2f}" width="{right:.2f}" height="{h}" fill="{color}"/>
{strip}
</g>
{mark}
<text x="{pad + mw + 4:.2f}" y="{ty:.2f}" fill="{DIM if not st["caps"] else INK}" textLength="{lw_text:.2f}" font-weight="{st["weight"]}" {common}>{label}</text>
<text x="{left + pad:.2f}" y="{ty:.2f}" fill="{ink}" textLength="{vw_text:.2f}" {common} font-weight="700">{value}</text>
</svg>
'''


def main():
    """Write each badge in each style to badges/<name>.svg and badges/<name>-<style>.svg."""
    os.makedirs(OUT, exist_ok=True)
    for name, (label, value, color, ink) in BADGES.items():
        for style in STYLES:
            fn = f"{name}.svg" if style == "flat" else f"{name}-{style}.svg"
            with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
                f.write(badge(label, value, color, ink, style))
            print(f"badges/{fn}")


if __name__ == "__main__":
    main()
