# Galaxy Tab 4 8.0 LTE (SM-T335) as a photo frame

The tablet's touch layer is broken. It now runs Linux (postmarketOS v26.12), shows
a photo slideshow that needs no touch, and has a desktop that can be controlled
from another computer.

![The tablet's desktop, as seen over VNC](images/desktop-vnc.png)

*The tablet's desktop as VNC shows it, taken on the tablet on 2026-12-23. The terminal shows `fastfetch`.*

## Status (2026-12-23)

| Part | State |
|---|---|
| Bootloader (lk2nd) in BOOT | working |
| Linux in USERDATA | working; Android and the old files are gone |
| Screen and backlight | working, landscape, for a tablet lying on its left side |
| Slideshow | working with two test pictures, own photos not added yet |
| Desktop (XFCE) | working |
| VNC through SSH | working over Wi-Fi and USB |
| SSH | working: `user@TABLET-IP` (Wi-Fi), `user@172.16.42.1` (USB cable) |
| Wi-Fi | working, reconnects after a restart |
| Charging | working |
| BadWolf browser, htop, fastfetch | installed and working |
| Touch, cellular | switched off on purpose |
| Graphics acceleration | not available, the processor draws everything |

Not tested yet:
- whether the desktop starts by itself after a restart
- a full system upgrade (`apk upgrade`)
- going back to Android

`TABLET-IP` is the address the router gives the tablet. It can change.

## Documents

- [log.md](log.md): what happened, in order, including mistakes and dead ends
- [decisions.md](decisions.md): what was chosen and why
- [hardware-port.md](hardware-port.md): how the SM-T335 differs from the Wi-Fi model
- [build-flash-recover.md](build-flash-recover.md): commands to rebuild, install and go back

## Folders

| Path | Contents |
|---|---|
| `kernel/`, `lk2nd/` | patches against the upstream sources |
| `pmaports/` | the two postmarketOS packages made for this project |
| `tools/desktop/` | desktop, slideshow and VNC setup that runs on the tablet |
| `tools/` (other files) | port generator, pmbootstrap launcher and fixes, tablet login helper |
| `docs/images/` | pictures used in these documents |
| `backup/` | partition layout and partition copies from the tablet. Private, do not share (git-ignored) |
| `images/` | files to flash (git-ignored) |
| `work/` | pmbootstrap's working folder, can be rebuilt (git-ignored) |
