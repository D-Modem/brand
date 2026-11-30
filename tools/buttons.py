#!/usr/bin/env python3
"""Makes the 88x31 web buttons of the D-Modem suite (buttons/*.png and buttons/*.gif).

The buttons are pixel art. The script draws each pixel with Pillow and two
bitmap fonts in this file. It does not use a browser or a TrueType font, thus
the output is the same on each computer. The colours and the Rainbow Books
come from tools/gen.py.

    python3 tools/buttons.py              # all buttons
    python3 tools/buttons.py --sheet out.png   # also a preview sheet (3x, with labels)
"""
import argparse
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import BG, BG2, BOOKS, DIM, GREEN, INK, REPOS, ROOT  # noqa: E402

W, H = 88, 31
OUT = os.path.join(ROOT, "buttons")

# Small font: capitals, digits and some marks, 5 rows high. "#" is a pixel.
SMALL = {
    "A": ".#.|#.#|###|#.#|#.#", "B": "##.|#.#|##.|#.#|##.", "C": ".##|#..|#..|#..|.##",
    "D": "##.|#.#|#.#|#.#|##.", "E": "###|#..|##.|#..|###", "F": "###|#..|##.|#..|#..",
    "G": ".##|#..|#.#|#.#|.##", "H": "#.#|#.#|###|#.#|#.#", "I": "###|.#.|.#.|.#.|###",
    "J": "..#|..#|..#|#.#|.#.", "K": "#.#|#.#|##.|#.#|#.#", "L": "#..|#..|#..|#..|###",
    "M": "#...#|##.##|#.#.#|#...#|#...#", "N": "#..#|##.#|#.##|#..#|#..#", "O": ".#.|#.#|#.#|#.#|.#.",
    "P": "##.|#.#|##.|#..|#..", "Q": ".#.|#.#|#.#|##.|.##", "R": "##.|#.#|##.|#.#|#.#",
    "S": ".##|#..|.#.|..#|##.", "T": "###|.#.|.#.|.#.|.#.", "U": "#.#|#.#|#.#|#.#|###",
    "V": "#.#|#.#|#.#|#.#|.#.", "W": "#...#|#...#|#.#.#|##.##|#...#", "X": "#.#|#.#|.#.|#.#|#.#",
    "Y": "#.#|#.#|.#.|.#.|.#.", "Z": "###|..#|.#.|#..|###",
    "0": "###|#.#|#.#|#.#|###", "1": ".#.|##.|.#.|.#.|###", "2": "##.|..#|.#.|#..|###",
    "3": "##.|..#|.#.|..#|##.", "4": "#.#|#.#|###|..#|..#", "5": "###|#..|##.|..#|##.",
    "6": ".##|#..|###|#.#|###", "7": "###|..#|.#.|.#.|.#.", "8": "###|#.#|###|#.#|###",
    "9": "###|#.#|###|..#|##.",
    ".": ".|.|.|.|#", ":": ".|#|.|#|.", "!": "#|#|#|.|#", "-": "...|...|###|...|...",
    "/": "..#|..#|.#.|#..|#..", "+": "...|.#.|###|.#.|...", " ": "..|..|..|..|..",
    "_": "...|...|...|...|###",
}

# Large font: capitals 7 rows high, small letters with descenders, 9 rows in all.
LARGE = {
    "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#", "B": "####.|#...#|#...#|####.|#...#|#...#|####.",
    "C": ".###.|#...#|#....|#....|#....|#...#|.###.", "D": "####.|#...#|#...#|#...#|#...#|#...#|####.",
    "E": "#####|#....|#....|####.|#....|#....|#####", "F": "#####|#....|#....|####.|#....|#....|#....",
    "G": ".###.|#...#|#....|#.###|#...#|#...#|.####", "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#",
    "I": "###|.#.|.#.|.#.|.#.|.#.|###", "J": "..###|...#.|...#.|...#.|#..#.|#..#.|.##..",
    "K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#", "L": "#....|#....|#....|#....|#....|#....|#####",
    "M": "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#", "N": "#...#|##..#|#.#.#|#..##|#...#|#...#|#...#",
    "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.", "P": "####.|#...#|#...#|####.|#....|#....|#....",
    "Q": ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#", "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
    "S": ".####|#....|#....|.###.|....#|....#|####.", "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..",
    "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.", "V": "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
    "W": "#...#|#...#|#...#|#.#.#|#.#.#|#.#.#|.#.#.", "X": "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
    "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..", "Z": "#####|....#|...#.|..#..|.#...|#....|#####",
    "a": ".....|.....|.###.|....#|.####|#...#|.####", "b": "#....|#....|####.|#...#|#...#|#...#|####.",
    "c": "....|....|.###|#...|#...|#...|.###", "d": "....#|....#|.####|#...#|#...#|#...#|.####",
    "e": ".....|.....|.###.|#...#|#####|#....|.###.", "f": "..##|.#..|####|.#..|.#..|.#..|.#..",
    "g": ".....|.....|.####|#...#|#...#|#...#|.####|....#|.###.",
    "h": "#....|#....|####.|#...#|#...#|#...#|#...#", "i": ".#.|...|##.|.#.|.#.|.#.|###",
    "j": "..#|...|.##|..#|..#|..#|..#|#.#|.#.", "k": "#...|#...|#..#|#.#.|##..|#.#.|#..#",
    "l": "##.|.#.|.#.|.#.|.#.|.#.|###", "m": ".....|.....|##.#.|#.#.#|#.#.#|#.#.#|#.#.#",
    "n": ".....|.....|####.|#...#|#...#|#...#|#...#", "o": ".....|.....|.###.|#...#|#...#|#...#|.###.",
    "p": ".....|.....|####.|#...#|#...#|#...#|####.|#....|#....",
    "q": ".....|.....|.####|#...#|#...#|#...#|.####|....#|....#",
    "r": "....|....|#.##|##..|#...|#...|#...", "s": ".....|.....|.####|#....|.###.|....#|####.",
    "t": ".#..|.#..|###.|.#..|.#..|.#..|..##", "u": ".....|.....|#...#|#...#|#...#|#..##|.##.#",
    "v": ".....|.....|#...#|#...#|#...#|.#.#.|..#..", "w": ".....|.....|#...#|#...#|#.#.#|#.#.#|.#.#.",
    "x": ".....|.....|#...#|.#.#.|..#..|.#.#.|#...#",
    "y": ".....|.....|#...#|#...#|#...#|#...#|.####|....#|.###.",
    "z": ".....|.....|#####|...#.|..#..|.#...|#####",
    "0": ".###.|#...#|#..##|#.#.#|##..#|#...#|.###.", "1": "..#..|.##..|..#..|..#..|..#..|..#..|.###.",
    "2": ".###.|#...#|....#|...#.|..#..|.#...|#####", "3": "#####|...#.|..#..|...#.|....#|#...#|.###.",
    "4": "...#.|..##.|.#.#.|#..#.|#####|...#.|...#.", "5": "#####|#....|####.|....#|....#|#...#|.###.",
    "6": "..##.|.#...|#....|####.|#...#|#...#|.###.", "7": "#####|....#|...#.|..#..|.#...|.#...|.#...",
    "8": ".###.|#...#|#...#|.###.|#...#|#...#|.###.", "9": ".###.|#...#|#...#|.####|....#|...#.|.##..",
    "-": "...|...|...|###|...|...|...", ".": ".|.|.|.|.|.|#", " ": "..|..|..|..|..|..|..",
}


# Bold forms of large glyphs that lose their gaps when each pixel is doubled.
# The bold text uses these glyphs as they are.
LARGE_BOLD = {
    "M": "##...##|###.###|#######|##.#.##|##...##|##...##|##...##",
    "W": "##...##|##...##|##...##|##.#.##|#######|###.###|##...##",
    "m": "........|........|#######.|##.##.##|##.##.##|##.##.##|##.##.##",
    "w": "........|........|##....##|##....##|##.##.##|##.##.##|.######.",
}


def glyph(ch, font, bold):
    """Return (rows, double) for one character: the glyph rows, and True if each pixel must be doubled."""
    if bold and font is LARGE and ch in LARGE_BOLD:
        return LARGE_BOLD[ch].split("|"), False
    return font[ch].split("|"), bold


def rgb(c):
    """Return the (r, g, b) tuple of a "#rrggbb" colour."""
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, t):
    """Return colour a mixed with colour b; t=0 gives a, t=1 gives b."""
    a, b = rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def text_width(text, font, bold=False):
    """Return the width in pixels of text in font (SMALL or LARGE), with 1 pixel between glyphs."""
    if not text:
        return 0
    total = 0
    for ch in text:
        rows, double = glyph(ch, font, bold)
        total += len(rows[0]) + (1 if double else 0) + 1
    return total - 1


def draw_text(img, x, y, text, font, color, bold=False, shadow=None):
    """Draw text at (x, y) with a bitmap font. Bold draws each glyph two times, 1 pixel apart.

    shadow is a colour for a 1-pixel shadow to the bottom right, or None.
    The text must fit in the button; if it does not, the script stops.
    Return the x position after the text.
    """
    end = x + text_width(text, font, bold) + (1 if shadow else 0)
    if end > W - 2:
        raise SystemExit(f"text {text!r} is {end - (W - 2)} pixels too wide")
    px = img.load()
    col = rgb(color) if isinstance(color, str) else color
    layers = ([(1, 1, rgb(shadow) if isinstance(shadow, str) else shadow)] if shadow else []) + [(0, 0, col)]
    for dx, dy, c in layers:
        cx = x
        for ch in text:
            rows, double = glyph(ch, font, bold)
            for r, row in enumerate(rows):
                for k, bit in enumerate(row):
                    if bit == "#":
                        for b in ((0, 1) if double else (0,)):
                            xx, yy = cx + k + b + dx, y + r + dy
                            if 0 <= xx < img.width and 0 <= yy < img.height:
                                px[xx, yy] = c
            cx += len(rows[0]) + (1 if double else 0) + 1
    return cx - 1


def carrier_y(x, phase, period, amp, split):
    """Return the y offset of the carrier at column x: a sine left of split, square pulses right of it."""
    s = math.sin(2 * math.pi * (x + phase) / period)
    if x < split:
        return -amp * s
    return -amp if s >= 0 else amp


def draw_carrier(img, x0, x1, yc, color, phase=0.0, period=8, amp=1, split=None):
    """Draw a 1-pixel carrier line from column x0 to x1 (not included), centred on row yc.

    The left part is a sine and the right part is square pulses, as on the banners.
    Vertical lines join the steps, thus the line has no gaps.
    """
    split = (x0 + x1) / 2 if split is None else split
    d = ImageDraw.Draw(img)
    prev = None
    for x in range(x0, x1):
        y = yc + round(carrier_y(x, phase, period, amp, split))
        if prev is not None and abs(prev - y) > 1:
            d.line([(x, prev), (x, y)], fill=color)
        d.point((x, y), fill=color)
        prev = y


def ring_dist(u, v):
    """Return the distance from point (u, v) to the centre line of the D (500-unit mark canvas)."""
    best = abs(u - 140) if 100 <= v <= 400 else math.hypot(u - 140, v - (100 if v < 100 else 400))
    for yy in (100, 400):
        if 140 <= u <= 240:
            best = min(best, abs(v - yy))
    if u >= 240:
        best = min(best, abs(math.hypot(u - 240, v - 250) - 150))
    else:
        best = min(best, math.hypot(u - 240, v - 100), math.hypot(u - 240, v - 400))
    return best


def draw_mark(img, ox, oy, h, stripe=None, shift=0, wave=INK):
    """Draw the D-Modem mark with its top left corner at (ox, oy) and a height of h pixels.

    The D has the six Rainbow Book stripes, or one colour if stripe is set.
    shift moves the stripes down by that number of pixels (for animation).
    """
    s = h / 338.0          # the D spans y=81..419 on the 500-unit canvas
    w = math.ceil(288 * s)  # and x=121..409
    px = img.load()
    n = 4
    for j in range(h):
        for i in range(w):
            hit = 0
            for a in range(n):
                for b in range(n):
                    u = 121 + (i + (a + 0.5) / n) / s
                    v = 81 + (j + (b + 0.5) / n) / s
                    hit += ring_dist(u, v) <= 19
            if hit / (n * n) >= 0.45:
                if stripe:
                    c = rgb(stripe)
                else:
                    band = int(((j + shift) % h) * 6 / h)
                    c = rgb(BOOKS[band][2])
                px[ox + i, oy + j] = c
    # The carrier inside the D: one sine bump, then square pulses.
    cy = oy + round((250 - 81) * s)
    x0, x1 = ox + round((178 - 121) * s), ox + round((350 - 121) * s)
    amp = max(1, round(56 * s * 0.75))
    draw_carrier(img, x0, x1 + 1, cy, rgb(wave), phase=-x0 - 1.0, period=(x1 - x0) / 1.5, amp=amp,
                 split=x0 + (x1 - x0) * 0.5)


def base(accent, dots=True):
    """Return a new button image: background, QAM dots, a frame and the Book spine on the left."""
    img = Image.new("RGB", (W, H), rgb(BG))
    px = img.load()
    if dots:
        dot = mix(BG, accent, 0.22)
        for y in range(2, H - 1, 4):
            for x in range(4, W - 1, 4):
                px[x, y] = dot
    d = ImageDraw.Draw(img)
    # Frame: lighter top and left, darker bottom and right (a bevel).
    d.line([(0, 0), (W - 1, 0)], fill=mix(BG2, accent, 0.55))
    d.line([(0, H - 1), (W - 1, H - 1)], fill=mix(BG, accent, 0.25))
    d.line([(W - 1, 0), (W - 1, H - 1)], fill=mix(BG, accent, 0.25))
    # The spine in the colour of the Book, as on the banners and social previews.
    d.rectangle([0, 0, 1, H - 1], fill=rgb(accent))
    return img


def tile(img, accent, x=4, y=3, size=25):
    """Draw the dark panel with rounded corners that holds the mark. Return its box (x, y, size)."""
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x, y, x + size - 1, y + size - 1], radius=3, fill=rgb(BG2),
                        outline=mix(BG2, accent, 0.45))
    return x, y, size


def put_mark(img, accent, stripe=None, shift=0):
    """Draw the panel and the mark in it, on the left of the button."""
    x, y, size = tile(img, accent)
    h = 19
    w = math.ceil(288 * h / 338)
    draw_mark(img, x + (size - w) // 2 + 1, y + (size - h) // 2, h, stripe=stripe, shift=shift)


TX = 32  # the left edge of the text column
TW = W - 2 - TX  # its width


def text_block(img, top, name, bottom, accent, name_color=INK, bottom_color=None):
    """Draw the three text lines: a small top line, the name in large bold, a small bottom line."""
    if top:
        draw_text(img, TX, 3, top, SMALL, DIM)
    if name:
        bold = text_width(name, LARGE, bold=True) <= TW
        draw_text(img, TX, 10, name, LARGE, name_color, bold=bold, shadow=BG)
    if bottom:
        draw_text(img, TX, 21, bottom, SMALL, bottom_color or text_accent(accent))


def text_accent(accent):
    """Return a colour for small text in the accent colour, lighter if the accent is too dark to read."""
    r, g, b = rgb(accent)
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return mix(accent, INK, 0.35) if lum < 90 else rgb(accent)


# The repositories that have a button: name -> (small line at the bottom).
TAGS = {
    "D-Modem": "V.92 OVER SIP",
    "app": "ANDROID + IOS",
    "gui": "WIN32 DESKTOP",
    "hardware": "PICO-SERIAL",
    "login": "DIAL-UP LOGIN",
    "bbs": "CALL THE BBS!",
    "brand": "LOGOS + TYPE",
}


def repo_button(name):
    """Return the static button of one repository: the mark, "D-MODEM /", the name and its tag."""
    r = REPOS[name]
    accent = r["color"]
    img = base(accent)
    if name == "D-Modem":
        put_mark(img, accent)
        text_block(img, "OPEN SOURCE", "D-Modem", TAGS[name], accent)
    else:
        put_mark(img, accent, stripe=None if name == "brand" else accent)
        text_block(img, "D-MODEM /", name, TAGS[name], accent)
    draw_carrier(img, TX, W - 2, 28, mix(BG, accent, 0.45), period=8, amp=1)
    return img


RED = REPOS["D-Modem"]["color"]


def powered_frame(t, frames):
    """Return frame t of the animated "powered by D-Modem" button.

    The carrier at the bottom moves to the left and the stripes of the D move down.
    """
    img = base(RED)
    put_mark(img, RED, shift=round(t * 19 / frames) if frames > 1 else 0)
    text_block(img, "POWERED BY", "D-Modem", None, RED)
    draw_carrier(img, TX, W - 2, 25, RED, phase=t * 8 / frames * 2, period=8, amp=2)
    return img


def dial_script():
    """Return the frames of the "dial in" button as (top, name, bottom, name colour, handshake, ms) tuples."""
    seq = []
    cmd = "ATDT"
    for i in range(len(cmd) + 1):
        seq.append((cmd[:i] + "_", None, None, INK, False, 160))
    seq.append((cmd, None, "DIALING", INK, False, 450))
    seq.append((cmd, None, "DIALING.", INK, False, 450))
    seq.append((cmd, None, "DIALING..", INK, False, 450))
    for k in range(8):
        seq.append((cmd, None, None, INK, k + 1, 110))
    seq.append((cmd, "CONNECT", "56000/V92", GREEN, False, 1600))
    seq.append(("DIAL IN WITH", "D-Modem", "V.92 OVER SIP", INK, False, 2400))
    return seq


def dial_frame(step):
    """Return one frame of the "dial in" button from one step of dial_script()."""
    top, name, bottom, color, hs, _ = step
    img = base(GREEN)
    put_mark(img, GREEN)
    if top:
        draw_text(img, TX, 3, top, SMALL, DIM if top.startswith("DIAL IN") else GREEN)
    if name:
        draw_text(img, TX, 10, name, LARGE, color, bold=text_width(name, LARGE, True) <= TW, shadow=BG)
    if bottom:
        draw_text(img, TX, 21, bottom, SMALL, GREEN if name != "D-Modem" else RED)
    if hs:
        # The handshake: line probing noise, then the carrier, in the Book colours.
        rnd = (hs * 7919) % 97
        for x in range(TX, W - 2):
            c = rgb(BOOKS[(x // 9 + hs) % 6][2])
            y = 15 + round(4 * math.sin((x + hs * 3) * (0.35 + 0.04 * ((x * rnd) % 5))))
            img.putpixel((x, y), c)
    return img


def save_gif(path, frames, durations):
    """Save frames as a looping GIF with one palette for all frames."""
    colors = set()
    for f in frames:
        colors.update(c for _, c in f.getcolors(W * H))
    colors = sorted(colors)
    if len(colors) > 256:
        raise SystemExit(f"{path}: {len(colors)} colours, a GIF can have 256")
    pal = Image.new("P", (1, 1))
    flat = [v for c in colors for v in c]
    pal.putpalette(flat + [0] * (768 - len(flat)))
    index = {c: i for i, c in enumerate(colors)}
    out = []
    for f in frames:
        p = Image.new("P", (W, H))
        p.putpalette(pal.getpalette())
        p.putdata([index[c] for c in f.get_flattened_data()])
        out.append(p)
    out[0].save(path, save_all=True, append_images=out[1:], duration=durations, loop=0, optimize=False,
                disposal=1)


# The "classic" style: a grey button with a raised bevel, as the web buttons of the 1990s.
GREY, LIGHT, SHADE, DARK = "#c0c0c0", "#ffffff", "#808080", "#000000"
NAVY, MAROON = "#000080", "#800000"


def bevel(img, x0, y0, x1, y1, raised=True):
    """Draw a 2-pixel bevel on the box (x0, y0)-(x1, y1): raised, or sunken if raised is False."""
    d = ImageDraw.Draw(img)
    hi, hi2, lo, lo2 = (LIGHT, "#dfdfdf", DARK, SHADE) if raised else (SHADE, DARK, LIGHT, "#dfdfdf")
    d.line([(x0, y1), (x0, y0), (x1, y0)], fill=rgb(hi))
    d.line([(x0 + 1, y1 - 1), (x0 + 1, y0 + 1), (x1 - 1, y0 + 1)], fill=rgb(hi2))
    d.line([(x0, y1), (x1, y1), (x1, y0)], fill=rgb(lo))
    d.line([(x0 + 1, y1 - 1), (x1 - 1, y1 - 1), (x1 - 1, y0 + 1)], fill=rgb(lo2))


def classic_base(shift=0):
    """Return a grey classic button with a raised bevel and the mark in a sunken dark box."""
    img = Image.new("RGB", (W, H), rgb(GREY))
    bevel(img, 0, 0, W - 1, H - 1)
    x, y, size = 4, 3, 25
    ImageDraw.Draw(img).rectangle([x, y, x + size - 1, y + size - 1], fill=rgb(BG))
    bevel(img, x, y, x + size - 1, y + size - 1, raised=False)
    h = 19
    w = math.ceil(288 * h / 338)
    draw_mark(img, x + (size - w) // 2 + 1, y + (size - h) // 2, h, shift=shift)
    return img


def classic_button(top, bottom, bottom_color=MAROON, shift=0):
    """Return a grey classic button: a small top line, "D-Modem" embossed, and a small bottom line."""
    img = classic_base(shift)
    if top:
        draw_text(img, TX, 4, top, SMALL, DARK)
    # Embossed name: a white highlight 1 pixel down and right, then the name in navy.
    draw_text(img, TX, 11, "D-Modem", LARGE, NAVY, bold=True, shadow=LIGHT)
    if bottom:
        draw_text(img, TX, 22, bottom, SMALL, bottom_color)
    return img


def classic_powered_frame(t, frames):
    """Return frame t of the animated grey "powered by D-Modem" button.

    The stripes of the D move down and a red carrier moves to the left below the name.
    """
    img = classic_button("POWERED BY", None, shift=round(t * 19 / frames))
    draw_carrier(img, TX, W - 3, 25, rgb(MAROON), phase=t * 8 / frames * 2, period=8, amp=2)
    return img


def build():
    """Make each button in buttons/. Return a list of (file name, first frame, label) for the preview."""
    os.makedirs(OUT, exist_ok=True)
    made = []
    for name in TAGS:
        img = repo_button(name)
        fn = f"{name}.png"
        img.save(os.path.join(OUT, fn))
        made.append((fn, img, name))

    frames = [powered_frame(t, 24) for t in range(24)]
    save_gif(os.path.join(OUT, "powered-by-d-modem.gif"), frames, [70] * 24)
    frames[0].save(os.path.join(OUT, "powered-by-d-modem.png"))
    made.append(("powered-by-d-modem.gif", frames[0], "powered by (GIF)"))

    script = dial_script()
    frames = [dial_frame(s) for s in script]
    save_gif(os.path.join(OUT, "dial-in.gif"), frames, [s[-1] for s in script])
    made.append(("dial-in.gif", frames[-1], "dial in (GIF)"))

    frames = [classic_powered_frame(t, 24) for t in range(24)]
    save_gif(os.path.join(OUT, "powered-by-d-modem-classic.gif"), frames, [70] * 24)
    frames[0].save(os.path.join(OUT, "powered-by-d-modem-classic.png"))
    made.append(("powered-by-d-modem-classic.gif", frames[0], "powered by, classic (GIF)"))

    img = classic_button("OPEN SOURCE", "V.92 OVER SIP")
    img.save(os.path.join(OUT, "D-Modem-classic.png"))
    made.append(("D-Modem-classic.png", img, "D-Modem, classic"))
    return made


def sheet(made, path, scale=3):
    """Save a preview sheet: each button at 1x and at scale x (no smoothing), with its file name."""
    font = None
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",):
        if os.path.exists(f):
            font = ImageFont.truetype(f, 14)
    font = font or ImageFont.load_default()
    cols, pad = 2, 24
    cw, ch = W * scale + W + pad * 3, H * scale + 30 + pad
    rows = math.ceil(len(made) / cols)
    out = Image.new("RGB", (cols * cw + pad, rows * ch + pad + 40), rgb(BG2))
    d = ImageDraw.Draw(out)
    d.text((pad, 14), "D-Modem 88x31 buttons: 1x and 3x", fill=rgb(INK), font=font)
    for k, (fn, img, _) in enumerate(made):
        x, y = pad + (k % cols) * cw, 50 + (k // cols) * ch
        out.paste(img.resize((W * scale, H * scale), Image.NEAREST), (x, y))
        out.paste(img, (x + W * scale + pad, y))
        d.text((x, y + H * scale + 6), f"buttons/{fn}", fill=rgb(DIM), font=font)
    out.save(path)


def main():
    """Parse the arguments, make the buttons and, if asked, the preview sheet."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sheet", help="also save a preview sheet to this path")
    a = ap.parse_args()
    made = build()
    if a.sheet:
        sheet(made, a.sheet)
    for fn, _, _ in made:
        print(f"buttons/{fn}")


if __name__ == "__main__":
    main()
