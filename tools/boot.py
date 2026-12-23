#!/usr/bin/env python3
"""Makes the D-PBX bootloader backgrounds: the installer CD and the installed system.

Writes boot/<kind>-<W>x<H>.svg and .png for each kind and size:

    kind   installer   the boot menu of the installer CD
           system      the boot menu of an installed D-PBX system
    size   1920x1080   GRUB (UEFI) on a wide screen
           1024x768    GRUB on a 4:3 screen
           640x480     SYSLINUX vesamenu (BIOS boot of the CD); it needs this exact size

    python3 tools/boot.py && node tools/render.js boot/*.svg && python3 tools/bmp.py boot/splash.png

The middle of each picture is empty: the bootloader draws its menu there (docs/boot.md).

It also writes boot/splash.svg, the UEFI boot splash: the mark and the name on black, small
enough for a 640x480 screen. tools/bmp.py converts its PNG to boot/splash.bmp for the kernel
image (docs/boot.md#uefi-boot-splash).
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen  # noqa: E402
from gen import BG, BG2, INK, DIM, FONT  # noqa: E402

SIZES = [(1920, 1080), (1024, 768), (640, 480)]
KINDS = {
    "installer": "Installer",
    "system": None,
}


def background(kind, W, H):
    """Return the SVG of one background.

    kind: a key of KINDS; its label goes in a chip after the name.
    W, H: the size in pixels.
    """
    r = gen.REPOS["pbx"]
    c = r["color"]
    u = H / 1080  # one unit: all lengths scale with the height
    pad = 72 * u
    spine = 22 * u
    chip = KINDS[kind]

    # Head: the mark, the name and the tagline, in the top band.
    mark = 112 * u
    tx = pad + spine + mark + 28 * u
    head = [
        f'<g transform="translate({pad + spine:.1f} {pad:.1f})">{gen.mark(mark, bg=False)}</g>',
        f'<text x="{tx:.1f}" y="{pad + 66 * u:.1f}" font-family="{FONT}" font-weight="800" '
        f'font-size="{72 * u:.1f}" fill="{INK}">D-PBX</text>',
        f'<text x="{tx:.1f}" y="{pad + 108 * u:.1f}" font-family="{FONT}" font-weight="700" '
        f'font-size="{28 * u:.1f}" fill="{c}">{r["tag"]}</text>',
    ]
    if chip:
        cx, cw = tx + 270 * u, 30 * u * len(chip) * 0.62 + 36 * u
        head.append(f'<rect x="{cx:.1f}" y="{pad + 14 * u:.1f}" width="{cw:.1f}" height="{56 * u:.1f}" '
                    f'rx="{12 * u:.1f}" fill="{BG2}" stroke="{c}" stroke-opacity="0.6" stroke-width="{2 * u:.1f}"/>')
        head.append(f'<text x="{cx + cw / 2:.1f}" y="{pad + 52 * u:.1f}" text-anchor="middle" font-family="{FONT}" '
                    f'font-weight="700" font-size="{30 * u:.1f}" fill="{c}">{chip}</text>')

    # The switchboard icon, large and faint, in the lower right corner.
    big = 520 * u
    icon = (f'<g transform="translate({W - big - pad * 0.4:.1f} {H - big - 60 * u:.1f}) scale({big / 300:.3f})" '
            f'opacity="0.10">{gen.icon("pbx", c)}</g>')

    # Foot: the carrier wave over the full width, and one line of muted text.
    wy = H - 70 * u
    foot = (f'<path d="{gen.wave_path(spine, W, wy, 9 * u, 24, 0.5)}" fill="none" stroke="{c}" '
            f'stroke-opacity="0.45" stroke-width="{3 * u:.1f}"/>'
            f'<text x="{pad + spine:.1f}" y="{H - 28 * u:.1f}" font-family="{FONT}" font-size="{20 * u:.1f}" '
            f'fill="{DIM}">D-Modem / pbx  ·  github.com/D-Modem/pbx</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{gen.defs(c, W, H)}
<defs>
  <radialGradient id="glow1" gradientUnits="userSpaceOnUse" cx="{W * 0.82:.1f}" cy="{H * 0.78:.1f}" r="{H * 0.75:.1f}">
    <stop offset="0" stop-color="{c}" stop-opacity="0.16"/>
    <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow2" gradientUnits="userSpaceOnUse" cx="{W * 0.12:.1f}" cy="{H * 0.05:.1f}" r="{H * 0.55:.1f}">
    <stop offset="0" stop-color="{c}" stop-opacity="0.10"/>
    <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
  </radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect width="{W}" height="{H}" fill="url(#qam)"/>
<rect width="{W}" height="{H}" fill="url(#glow1)"/>
<rect width="{W}" height="{H}" fill="url(#glow2)"/>
<rect width="{spine:.1f}" height="{H}" fill="{c}"/>
{icon}
{"".join(head)}
{foot}
</svg>'''


def splash(W=560, H=240):
    """Return the SVG of the UEFI boot splash.

    W, H: the size in pixels. The UEFI stub draws it in the middle of a black screen, so the
    background is black and the size fits the smallest screen mode (640x480).
    """
    c = gen.REPOS["pbx"]["color"]
    m = 150
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{gen.defs(c, W, H)}
<rect width="{W}" height="{H}" fill="#000000"/>
<g transform="translate(24 {(H - m) / 2 - 12})">{gen.mark(m, bg=False)}</g>
<text x="186" y="{H / 2 + 14}" font-family="{FONT}" font-weight="800" font-size="84" fill="{INK}">D-PBX</text>
<path d="{gen.wave_path(186, W - 30, H / 2 + 52, 6, 9, 0.5)}" fill="none" stroke="{c}" stroke-opacity="0.8" stroke-width="3"/>
</svg>'''


def main():
    """Write each background SVG and the splash SVG to boot/."""
    gen.write("boot/splash.svg", splash())
    print("boot/splash.svg")
    for kind in KINDS:
        for W, H in SIZES:
            gen.write(f"boot/{kind}-{W}x{H}.svg", background(kind, W, H))
            print(f"boot/{kind}-{W}x{H}.svg")


if __name__ == "__main__":
    main()
