# 88x31 buttons

The buttons are small web badges of 88×31 pixels. Put one on your web page
to show that your site or service uses D-Modem, or to link to a part of the
suite.

## The buttons

| Button | File | Use |
| --- | --- | --- |
| ![powered by D-Modem](../buttons/powered-by-d-modem.gif) | `buttons/powered-by-d-modem.gif` | Your service uses D-Modem. This button is animated: "Powered by" moves up and shows "D-Modem", with "Modem" in italic. |
| ![powered by D-Modem](../buttons/powered-by-d-modem.png) | `buttons/powered-by-d-modem.png` | The same button, not animated: "Powered by" is above "D-Modem". |
| ![dial in with D-Modem](../buttons/dial-in.gif) | `buttons/dial-in.gif` | Your BBS or service accepts calls from D-Modem. This button is animated: it dials, connects at 56000 and then shows the name. |
| ![powered by D-Modem, classic](../buttons/powered-by-d-modem-classic.gif) | `buttons/powered-by-d-modem-classic.gif` | The "powered by" button in the classic style: grey, with a raised bevel. This button is animated. |
| ![powered by D-Modem, classic](../buttons/powered-by-d-modem-classic.png) | `buttons/powered-by-d-modem-classic.png` | The same button, not animated. |
| ![D-Modem, classic](../buttons/D-Modem-classic.png) | `buttons/D-Modem-classic.png` | A link to the softmodem, in the classic style |
| ![D-Modem](../buttons/D-Modem.png) | `buttons/D-Modem.png` | A link to the softmodem |

Each button has the mark on the left and the spine on the left edge in the
colour of the Red Book ([palette](palette.md)). The bottom
row has the carrier wave of the banners. The "dial in" button uses the
`#3dff9a` terminal green.

The classic buttons have the style of the web buttons of the 1990s: a grey
(`#c0c0c0`) face with a raised bevel of 2 pixels, and the mark in a sunken
dark box. The name is navy (`#000080`) with a white highlight. The small
text and the carrier are maroon (`#800000`).

## How to put a button on a page

Copy the file to your own site. Do not link to the file on GitHub, because
GitHub can change or block those links.

```html
<a href="https://github.com/D-Modem/D-Modem"><img src="powered-by-d-modem.gif" width="88" height="31" alt="Powered by D-Modem"></a>
```

Always set `width="88"` and `height="31"`. If you show a button larger,
use `style="image-rendering: pixelated"`, or the browser makes the pixels
soft.

## How to make the buttons again

`tools/buttons.py` makes all the buttons. It draws each pixel with Pillow
and two bitmap fonts in the script. It does not use a browser or a font
file. Thus the output is the same on each computer.

    python3 tools/buttons.py
    python3 tools/buttons.py --sheet preview.png    # also a preview sheet at 1x and 3x

The colours come from `tools/gen.py`. The text must fit in the button.
If the text is too wide, the script stops and shows the number of pixels
to remove.
