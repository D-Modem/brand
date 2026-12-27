<img src=".github/banner.png" alt="D-Modem/brand: Logos, colours and type" width="100%">

# D-Modem brand

[![part of D-Modem suite](https://raw.githubusercontent.com/D-Modem/brand/main/badges/d-modem-suite.svg)](https://github.com/D-Modem)

Logos, colours, type, the naming guide and the shared website theme for the D-Modem organization.

<img src="avatar/org-avatar.png" width="160" alt="D-Modem org avatar"> <img src="avatar/mark.png" width="160" alt="D-Modem mark on a transparent background">

The mark is a **D** with a carrier wave in it. The wave starts as a sine and
ends as square pulses: analog in, digital out. The D has stripes in the
colors of the CD "Rainbow Books", one for each repository. The faint dot grid
behind it is a QAM constellation.

| File | Use |
| --- | --- |
| `avatar/org-avatar.png` (500px), `@2x` (1000px) | GitHub org profile picture |
| `avatar/mark.svg`, `mark.png`, `mark@2x.png` | Transparent mark for READMEs and docs |
| `social/<repo>.png` (1280×640) | GitHub social preview for each repo; `social/suite.png` for the organization |
| `banner/<repo>.png` (1280×320), `@2x` (2560×640) | README header for each repo; `banner/suite.png` for the org profile and website |
| `app-icon/ic_launcher.svg`, `play-store.png` (512px) | Android app launcher icon and Play Store icon |
| `boot/*.png`, `boot/splash.bmp` | D-PBX boot menu backgrounds for the installer CD and an installed system, and the UEFI boot splash ([docs/boot.md](docs/boot.md)) |
| `badges/*.svg` | README badges, for example "powered by D-Modem" ([docs/badges.md](docs/badges.md)) |
| `buttons/*.png`, `*.gif` (88×31) | Web buttons: "powered by D-Modem", "dial in" and D-Modem ([docs/buttons.md](docs/buttons.md)) |

## Quick start

    python3 tools/gen.py && python3 tools/app_icon.py && node tools/render.js && python3 tools/buttons.py && python3 tools/badges.py

This command generates again each SVG and PNG. `python3 tools/art.py <repo>` makes the banner and social preview of one repository ([docs/assets.md](docs/assets.md)).

## Documentation

The documentation is also a website, [d-modem.github.io/brand](https://d-modem.github.io/brand/), with reference pages made from the code.

- [Naming guide](docs/naming.md): how the repositories, programs and boards are named
- [README template](docs/readme-template.md): the landing page that the README of each repository follows
- [Palette, type and the app icon](docs/palette.md)
- [Assets](docs/assets.md): previews, upload to GitHub, how to generate the images again
- [Bootloader backgrounds](docs/boot.md): the D-PBX boot menu backgrounds, the UEFI boot splash and their settings
- [GitHub badges](docs/badges.md): README badges, for example "powered by D-Modem"
- [88x31 buttons](docs/buttons.md): web buttons for your site, and how to make them again
- [Sites](docs/sites.md): the shared theme and workflow of the GitHub Pages site of each repository
- [Documentation style](docs/STYLE.md): the rules for Simplified Technical English

## The D-Modem suite

| Repository | What it is |
| --- | --- |
| [D-Modem](https://github.com/D-Modem/D-Modem) | The open V.92 softmodem: dmodemd, libdmodem and the Asterisk, FreeSWITCH and ARI modules |
| [app](https://github.com/D-Modem/app) | The D-Modem app for Android and iOS: a dial-up modem on a SIP call |
| [gui](https://github.com/D-Modem/gui) | The D-Modem desktop app for Windows, macOS, Linux and Haiku, with the modem built in |
| [hardware](https://github.com/D-Modem/hardware) | pico-serial: RP2040 serial adapters and phone-line USB sticks |
| [login](https://github.com/D-Modem/login) | dmodem-login: the login, menu and LDAP provider for dial-up callers |
| [bbs](https://github.com/D-Modem/bbs) | A bulletin board for telnet, SSH, TN3270, TN5250 and modem callers |
| [pbx](https://github.com/D-Modem/pbx) | D-PBX: a telephone system for modems, fax, dial-up providers and bulletin boards |
| [brand](https://github.com/D-Modem/brand) | Logos, colours, type, the naming guide and the shared website theme |

## Licence

AGPL-3.0-only ([LICENSE](LICENSE)), or a commercial licence from the D-Modem Authors ([COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)). Contributions come with a contributor agreement ([CONTRIBUTING.md](CONTRIBUTING.md)).
