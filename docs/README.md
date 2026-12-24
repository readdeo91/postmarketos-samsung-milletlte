# Galaxy Tab 4 8.0 LTE (SM-T335) as a photo frame

The tablet's touch layer is broken. It now runs Linux (postmarketOS v26.12), shows
a photo slideshow that needs no touch, and has a desktop that can be controlled
from another computer.

![The tablet's desktop, as seen over VNC](images/desktop-vnc.png)

*The tablet's desktop as VNC shows it, taken on the tablet on 2026-12-23. The terminal shows `fastfetch`.*

## Status (2026-12-24)

| Part | State |
|---|---|
| Bootloader (lk2nd) in BOOT | working |
| Linux in USERDATA | working; Android and the old files are gone |
| Screen and backlight | working, landscape, for a tablet lying on its left side |
| Power button switches the screen off and on | working, see [backlight.md](backlight.md) |
| Changing the brightness | working, starts at 50%, see [backlight.md](backlight.md) |
| Light sensor | does not respond, see [backlight.md](backlight.md#light-sensor) |
| Preparing large photos from `photo-input` | working, including iPhone photos (HEIC) |
| Photos from an SD card named `PHOTOS` | working, also after a normal restart |
| Slideshow | working, the version from photoframe-slideshow. Starts by itself with the desktop |
| Weather forecast on the slideshow | working |
| Clock in the style of two KDE desktop widgets | working |
| Public transport departures in Budapest | working, needs a key from BKK |
| Desktop (XFCE) | working |
| VNC through SSH | working over Wi-Fi and USB |
| SSH | working: `user@TABLET-IP` (Wi-Fi), `user@172.16.42.1` (USB cable) |
| Wi-Fi | working, reconnects after a restart |
| Charging | working |
| Clock | set over the internet by `chronyd`, starts by itself |
| System upgrade (`apk upgrade`) | working |
| BadWolf browser, htop, fastfetch | installed and working |
| Touch, cellular | switched off on purpose |
| Graphics acceleration | not in use; off by default; works in a temporary test, see [gpu.md](gpu.md) |

Not tested yet:
- putting the SD card back with new photos on it while the tablet runs
- the complete `setup.sh` since it also installs the new slideshow and SD card support
- going back to Android
- a full build and install from a fresh copy of the repository

`TABLET-IP` is the address the router gives the tablet. It can change.

## Documents

- [log.md](log.md): what happened, in order, including mistakes and dead ends
- [decisions.md](decisions.md): what was chosen and why
- [hardware-port.md](hardware-port.md): how the SM-T335 differs from the Wi-Fi model
- [backlight.md](backlight.md): why the brightness could not be changed, and the solution
- [gpu.md](gpu.md): how to turn on the graphics chip for a test, and how it works
- [build-flash-recover.md](build-flash-recover.md): commands to rebuild, install and go back

## Folders

| Path | Contents |
|---|---|
| `kernel/`, `lk2nd/` | patches against the upstream sources |
| `pmaports/` | the two postmarketOS packages made for this project |
| `tools/desktop/` | desktop, slideshow and VNC setup that runs on the tablet |
| `tools/gpu-test/` | optional graphics chip test, not used by the setup |
| `tools/` (other files) | port generator, pmbootstrap launcher and fixes, tablet login helper |
| `docs/images/` | pictures used in these documents |
| `backup/` | partition layout and partition copies from the tablet. Private, do not share (git-ignored) |
| `images/` | files to flash (git-ignored) |
| `work/` | pmbootstrap's working folder, can be rebuilt (git-ignored) |
