# GitHub badges

The badges are small images for the top of a README, in the shape of
[shields.io](https://shields.io) badges. Put one in your README to show that
your project uses or works with D-Modem.

## The badges

| Badge | File | Use |
| --- | --- | --- |
| ![powered by D-Modem](../badges/powered-by-d-modem.svg) | `badges/powered-by-d-modem.svg` | Your project uses D-Modem. |
| ![powered by D-Modem](../badges/powered-by-d-modem-for-the-badge.svg) | `badges/powered-by-d-modem-for-the-badge.svg` | The same badge, large |
| ![works with D-Modem](../badges/works-with-d-modem.svg) | `badges/works-with-d-modem.svg` | Your project works with D-Modem, for example a BBS or a terminal program. |
| ![works with D-Modem](../badges/works-with-d-modem-for-the-badge.svg) | `badges/works-with-d-modem-for-the-badge.svg` | The same badge, large |
| ![part of the D-Modem suite](../badges/d-modem-suite.svg) | `badges/d-modem-suite.svg` | A repository of the D-Modem suite. |
| ![part of the D-Modem suite](../badges/d-modem-suite-for-the-badge.svg) | `badges/d-modem-suite-for-the-badge.svg` | The same badge, large |
| ![D-Modem V.92 56K](../badges/v92.svg) | `badges/v92.svg` | The project supports V.92 calls at 56K. |
| ![D-Modem V.92 56K](../badges/v92-for-the-badge.svg) | `badges/v92-for-the-badge.svg` | The same badge, large |

Each badge has the mark and a label on a dark part, and a value on a part
in colour. A strip in the six Rainbow Book colours is at the bottom of the
dark part. There are two styles:

- **flat** (20 px high): the shape of the default shields.io badge.
- **for-the-badge** (28 px high): capitals, as the shields.io style of the
  same name.

The text uses the brand monospace font (Sauce Code Pro). If the computer of
the reader does not have the font, the browser uses a different monospace
font. Each text has a fixed width, thus the badge keeps its shape.

## How to put a badge in a README

Copy this Markdown. Change the file name to the badge that you want.

```markdown
[![powered by D-Modem](https://raw.githubusercontent.com/D-Modem/brand/main/badges/powered-by-d-modem.svg)](https://github.com/D-Modem/D-Modem)
```

GitHub shows the image through its image proxy, thus the link to the
`main` branch is safe to use in a README. On a web page that is not on
GitHub, copy the SVG file to your own site.

## How to make the badges again

`tools/badges.py` makes all the badges. The labels, values and colours are
in `BADGES` at the top of the script. The two styles are in `STYLES`.

    python3 tools/badges.py
