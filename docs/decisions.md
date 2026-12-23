# Decisions

| Decision | Why |
|---|---|
| postmarketOS, not Android | Linux was the request, and the near-identical Wi-Fi model is already supported. Unofficial LineageOS 17.1 is the fallback if the screen or Wi-Fi cannot be made to work. |
| Internal storage, not microSD | Owner's choice. No card needed, but it erases all data. |
| lk2nd in the BOOT partition | Samsung's bootloader stays in place, so Download mode should remain available for recovery. lk2nd adds fastboot, used to install Linux. |
| Linux in the USERDATA partition | It is the largest partition. The modem, EFS and Samsung bootloader partitions are left alone. |
| Release v26.12, not edge | Stable release. A photo frame should not need frequent repairs. |
| OpenRC, not systemd | The slideshow's service file is written for OpenRC. |
| Prebuilt kernel plus own hardware description | Avoids a full kernel build and keeps normal kernel updates working. |
| mpv drawing directly to the screen | No desktop needed, which suits an old tablet with no touch. **Replaced** when the owner asked for a desktop, see below. |
| Touch and cellular disabled | The touch layer is broken and could send false touches. Cellular is not needed. |
| This tablet's own Wi-Fi calibration file | Taken from its Android system partition. It differs from the packaged Wi-Fi model file, which was the first choice and is kept as a fallback. |
| Flash the bootloader first, alone | Tests the riskiest unknown before any personal data is erased. |
| Patched private copy of pmbootstrap | Works around a crash without changing the system install. Can go once upstream fixes it. |

## Desktop: XFCE on Wayland (labwc), not on X11
XFCE is a light, ordinary desktop. The tablet's screen is driven by `simpledrm`,
which has no graphics acceleration, and screen rotation under X11 looked risky
there. labwc can rotate and draw using only the processor. The desktop runs as a
small service (`photodesktop`) that starts without a login. The slideshow became
a normal full-screen window, so the old `photoframe` service is switched off.

## VNC only through SSH
VNC itself listens only inside the tablet (`127.0.0.1:5900`) and has no password
of its own. The only way in is an SSH login, which encrypts everything.
postmarketOS blocks SSH tunnels by default. `10-photoframe-vnc.conf` allows them
for `user`, to that one port only.

## Browser: BadWolf
The owner chose BadWolf. NetSurf was suggested as a lighter first choice and is not
installed. Raspberry Pi's Chromium was ruled out: it needs Debian's glibc, while
postmarketOS uses musl, and its tuning is mostly for the Pi's own video chip.

Memory measured on the PC in the isolated x86 copy, 22 seconds after opening the
page. The tablet's 32-bit versions will differ somewhat.

| Browser | Wikipedia article | openstreetmap.org |
|---|---|---|
| NetSurf | 56 MB | 35 MB, layout broken, no map |
| BadWolf (JavaScript off by default) | 351 MB | 386 MB, layout fine, no map |
| Vimb | 446 MB | not tested |
| Firefox ESR | 729 MB | 814 MB, everything works |

The tablet had about 790 MB available with the desktop running. Dillo did not
open in the test, so it was not measured. Chromium, Falkon, Midori and surf are
not in this release for the tablet.

## Slideshow: own viewer instead of mpv
The owner asked for transitions, a clock and the date each photo was taken. mpv cannot
do the transitions well, so `photo-slideshow.py` draws everything itself with GTK and
cairo, which the desktop already uses. Pillow reads the photos and their dates. The
three added packages are about 3 MB.

The transitions are off by default because they are choppy on the tablet: 2 to 4
pictures per second. The drawing is not the slow part (6 to 34 ms per picture, depending
on the effect). The desktop needs about 200 ms to bring each full picture to the screen.
Turning it for the sideways tablet is probably a large part of that, but this was not
measured separately.

### Effects that repaint only what changes
`wipe`, `blinds` and `tiles` were added because small changes reach the screen much
faster than full pictures. Measured on the tablet without the graphics chip:

| Effect | Pictures per second | Longest pause |
|---|---|---|
| wipe | 10.7 to 14.8 | 0.25 s |
| blinds | 8.2 to 11.2 | 0.18 s |
| tiles | 8.6 to 11.7 | 0.57 s |
| crossfade, for comparison | 2.5 to 3.4 | 0.52 s |

- **Each step uncovers at most 1/12 of the photo.** Without this limit, one late picture
  made the next change larger and later still, down to 2 pictures per second.
- **Wipe and blinds move only up or down.** Sideways was slower on the turned screen: 8 to
  14 pictures per second instead of mostly 15 to 16 in the first comparison.
- **What still slows them down:** the processor sometimes drops from 787 to 300 MHz during
  an effect to save power. Steps then take about 0.2 s instead of 0.07 s. Forcing full
  speed was not tried, because it would use more power and make the tablet warmer.

## Weather: Open-Meteo instead of idokep.hu
The owner asked for data from idokep.hu. Its server refuses requests from programs (error
403), and no official data offer or widget was found, so it is not used and the block was
not worked around. Open-Meteo gives hourly and daily forecasts without an account, free
for private use, and must be named as the source. That is why its name is in the picture.

`weather.py` draws its own icons, so no extra package or font is needed. If more than 12
hours of the day are left, it shows every second one. Without internet the last forecast
stays, and it tries again every 3 minutes.

## Departures: BKK's FUTÁR API
`departures.py` uses the call `arrivals-and-departures-for-location`, which returns
everything near a point in one request. The other official source, GTFS-realtime, sends
the whole city each time and needs the timetable next to it.

- **Once a minute.** It was every 30 seconds at first. The minutes left are counted down
  in between without asking. BKK updates its data every 10 seconds at most often and asks for no
  more than one request in 5 seconds.
- **Each line and destination once, from its nearest stop.** Otherwise a tram would fill
  several lines of the list with neighbouring stops.
- **Old data disappears.** Without an answer for 5 minutes the list is hidden, because wrong
  departure times are worse than none.
- **Key and point are private.** The point is close to someone's home. Both are only in
  `.env` on the PC and `~/.config/photoframe.env` on the tablet. Error messages never
  contain the web address, because the key is part of it.

## Desktop clock: drawn again instead of running the widgets
The owner uses two KDE Plasma widgets on the PC, "Modern Clock" by Prayag Jain and "Petik"
by zayronxio, and wanted them on the tablet. They only run inside Plasma, which is far too
heavy for this tablet. `deskclock.py` draws the same look with the sizes and colours from
the PC, at two thirds of the size. No code of the widgets is used. With `CLOCK=desktop` it
replaces the clock in the corner, which would show the same twice.

The fonts are not in this repository, because the license of Anurati is unclear. Without
them the clock works but looks different. With both widgets installed on a PC (the last
font comes from the package `noto-fonts` on Arch Linux):

```bash
ssh user@172.16.42.1 mkdir -p .local/share/fonts
scp ~/.local/share/plasma/plasmoids/com.github.prayag2.modernclock/contents/fonts/* /usr/share/fonts/noto/NotoSans-Bold.ttf user@172.16.42.1:.local/share/fonts/
```

## Prepared photos: JPG, and no copies of small ones
Measured on the tablet with three test pictures, 1920 pixels wide:

| Format | Opening | Size | Making it from a 4000-pixel photo |
|---|---|---|---|
| JPG, quality 85 | 0.92 s | 412 kB | 4.1 s |
| JPG, progressive | 1.02 s | 394 kB | not measured |
| WebP, quality 80 | 1.32 s | 293 kB | 8.5 s |
| PNG | 1.32 s | 3426 kB | not measured |

JPG opens fastest, and the slideshow opens each photo again and again. WebP would save
about 30% of the space, but the tablet has over 9 GB free, so speed matters more.

The owner then chose **JPG at quality 100**. A second measurement with the same pictures:

| JPG quality | Opening | Size |
|---|---|---|
| 85 | 0.82 s | 412 kB |
| **100** | 0.96 s | 1552 kB |
| 100, with full colour detail | 1.13 s | 2402 kB |

The files are almost four times larger but open only 0.14 s slower. 9 GB still holds
about 6,000 of them, not counting the originals. Full colour detail is not used: cameras
usually do not store it either, and it makes the files half as large again.

- **Runs when the slideshow opens**, not as a separate service, as the owner asked. It
  also runs after a restart of the tablet.
- **Small photos are linked, not copied.** The file gets a second name in
  `/srv/photos/converted` and its data is not written again.
- **Own subfolder.** The owner wants photos removed when their original is gone. Keeping
  the results in `converted` means photos put directly in `/srv/photos` are safe.
- **Nothing is written if nothing changed.** Names are compared, so there is no list to
  keep up to date. The cost: a photo replaced under the same name is not noticed.
- **An empty input folder removes nothing.** It is more likely a mistake than a wish.

## Graphics chip: off by default
The chip works in a test system started from memory, and makes the effects smooth.
[gpu.md](gpu.md) explains how. It stays out of the normal setup because the chip has no
memory protection here and has only run for a short time. The owner asked for it not to
be on by default.

The chip runs next to the bootloader's screen setup. The alternative was a driver for the
LCD panel, which does not exist for this tablet. A mistake there gives a black screen, so
that route was not taken.
