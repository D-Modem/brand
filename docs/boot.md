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

## UEFI boot splash

The power-on logo of a PC is in the firmware of the board. An installer
does not change it. D-PBX shows its own logo after that logo: the
kernel boots as a unified kernel image (UKI), and the image has
`boot/splash.bmp` in its `.splash` section. The UEFI stub
(systemd-efistub) shows the splash in the middle of a black screen
until the kernel starts.

![The UEFI boot splash](../boot/splash.png)

The splash is 560x240, thus it fits a 640x480 screen. UEFI reads only
uncompressed BMP, thus the file is a 24-bit BMP.

On Alpine, install `systemd-efistub` and `ukify`, then make the image:

    ukify build \
      --linux=/boot/vmlinuz-lts \
      --initrd=/boot/initramfs-lts \
      --cmdline=@/etc/kernel/cmdline \
      --splash=/usr/share/d-pbx/splash.bmp \
      --output=/boot/efi/EFI/Linux/d-pbx.efi

A BIOS machine has no UEFI stub. There, the boot menu picture is the
logo.

## Make the pictures again

    python3 tools/boot.py && node tools/render.js boot/*.svg && python3 tools/bmp.py boot/splash.png

`tools/boot.py` writes the SVG files. `tools/bmp.py` converts the
splash PNG to BMP. The colors come from the Purple
Book of `pbx` in `tools/gen.py`.
