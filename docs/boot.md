# Bootloader backgrounds

D-PBX has two boot menu backgrounds: one for the installer CD and one
for an installed system. The two are the same, but the installer has an
"Installer" label after the name.

| File | Use |
| --- | --- |
| `boot/installer-640x480.png` | SYSLINUX boot menu (BIOS) of the installer CD |
| `boot/installer-1024x768.png`, `boot/installer-1920x1080.png` | GRUB boot menu (UEFI) of the installer CD |
| `boot/system-640x480.png` | SYSLINUX or extlinux boot menu of an installed system |
| `boot/system-1024x768.png`, `boot/system-1920x1080.png` | GRUB boot menu of an installed system |

Each picture has the mark, the name and the tagline at the top, and the
carrier wave at the bottom. The middle is empty for the menu.

## Preview

With a GRUB menu on top:

![Installed system, 1920x1080, with a menu](../boot/preview-system.png)

## SYSLINUX and extlinux

SYSLINUX shows a background with `vesamenu.c32` only. The picture must
be 640x480. Put these lines in `syslinux.cfg` (the CD) or
`extlinux.conf` (an installed system):

    UI vesamenu.c32
    MENU BACKGROUND installer-640x480.png
    MENU WIDTH 46
    MENU MARGIN 8
    MENU ROWS 6
    MENU VSHIFT 7
    MENU COLOR border       30;44 #80a66bff #00000000 none
    MENU COLOR title        1;36  #ffe8f0ff #00000000 none
    MENU COLOR sel          7;37  #ff0a0f1c #ffa66bff none
    MENU COLOR unsel        37;44 #ffe8f0ff #00000000 none
    MENU COLOR help         37;40 #ff7f8bab #00000000 none
    MENU COLOR timeout_msg  37;40 #ff7f8bab #00000000 none
    MENU COLOR timeout      1;37  #ffe8f0ff #00000000 none

Copy the PNG next to the configuration file.

## GRUB

Use the picture with the same size as the screen mode. Put these lines
in `/etc/default/grub`, then run `grub-mkconfig -o /boot/grub/grub.cfg`:

    GRUB_GFXMODE=1920x1080,1024x768,auto
    GRUB_BACKGROUND=/boot/grub/system-1920x1080.png
    GRUB_TERMINAL_OUTPUT=gfxterm

Use the 1024x768 picture for a 4:3 screen. On the installer CD, set the
same values in the `grub.cfg` of the CD:

    insmod png
    insmod gfxterm
    set gfxmode=1920x1080,1024x768,auto
    terminal_output gfxterm
    background_image /boot/grub/installer-1920x1080.png
    set menu_color_normal=white/black
    set menu_color_highlight=black/magenta

## Make the pictures again

    python3 tools/boot.py && node tools/render.js boot/*.svg

`tools/boot.py` writes the SVG files. The colors come from the Purple
Book of `pbx` in `tools/gen.py`.
