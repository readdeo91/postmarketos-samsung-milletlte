# Linux photo frame on a Samsung Galaxy Tab 4 8.0 LTE

Runs [postmarketOS](https://postmarketos.org) on the Samsung Galaxy Tab 4 8.0 LTE
(**SM-T335**, codename `milletlte`) and turns it into a photo frame. It needs no
working touchscreen, so it gives a tablet with a broken digitizer a second life.

## The slideshow

![The slideshow with the clock, weather forecast and departures](docs/images/slideshow.jpg)

*Photo: "Evening Glow" by Ian Hex, from the KDE wallpapers (LGPLv3).*

The photos come with a clock, a weather forecast and the next departures nearby, each of
them optional. The slideshow has its own repository,
[photoframe-slideshow](https://github.com/readdeo91/photoframe-slideshow), and also runs on
other Linux devices. The setup here installs it from there.

![The tablet's desktop over VNC, showing its system information](docs/images/desktop-vnc.png)

## What it does

- Shows a full-screen photo slideshow without a login or touch input, and starts it
  again by itself after a restart
- Shows the time, the date and when each photo was taken
- Shows a small weather forecast, if you set a town
- Shows the next public transport departures nearby, in Budapest
- Scales down large photos and converts iPhone photos by itself
- Provides a light XFCE desktop (Wayland, labwc) underneath the slideshow
- Can be controlled remotely over SSH and VNC. VNC is reachable only through SSH.
- Adds the hardware description that postmarketOS and
  [lk2nd](https://github.com/msm8916-mainline/lk2nd) need for the LTE model,
  based on their support for the Wi-Fi model (SM-T330)

## Hardware support

Tested on one SM-T335 with Samsung bootloader `T335XXS1BPL3`, postmarketOS v26.12
and Linux 6.16.12.

| Feature | State |
|---|---|
| Boot from internal storage | Works |
| System upgrade (`apk upgrade`) | Works, tested on 2026-12-23 |
| Screen and backlight | Works, using the bootloader's screen setup (`simpledrm`) |
| Changing the brightness | Works, see [backlight.md](docs/backlight.md) |
| Wi-Fi | Works |
| SD card (exFAT) | Works for reading, tested on 2026-12-24 |
| Charging | Works |
| USB networking | Works |
| Graphics acceleration | Off by default. Works in a temporary test, see [Graphics chip](#graphics-chip-experimental) |
| Battery level | Not supported |
| Touchscreen | Disabled on purpose, not tested |
| Cellular | Disabled on purpose, not tested |
| Light sensor | Listed by Samsung, but does not respond on the tested tablet |
| Sound, Bluetooth, cameras | Not tested |

## Before you start

> [!WARNING]
> Installing this **erases everything on the tablet**, stops Android from starting
> and permanently trips Samsung's Knox flag. Going back to Android has not been
> tested. You do this at your own risk.

- Check the model in Download mode (hold Power + Home + Volume Down). It must say
  **SM-T335**. Other Galaxy Tab 4 models use different pins and memory layouts.
- Back up the small partitions before installing Linux. `efs` and the modem
  partitions hold the tablet's identity, including its IMEI. **Never publish them.**

You need a Linux PC with `heimdall`, `fastboot`, `pmbootstrap` 3.13.0, `dtc`,
`git` and `arm-none-eabi-gcc`.

## Installation

The [full guide](docs/build-flash-recover.md) has the details and what to do when a
step fails. In short:

1. **Get this repository**, then build the bootloader and the image as described in
   the guide. Ready-made images are not provided.

   ```bash
   git clone https://github.com/readdeo91/postmarketos-samsung-milletlte.git
   ```

2. **Flash the bootloader** from Download mode:

   ```bash
   heimdall flash --BOOT images/lk2nd-sm-t335.img
   ```

3. **Back up** partitions from lk2nd, for example `efs`:

   ```bash
   mkdir -p backup/partitions
   fastboot fetch efs backup/partitions/efs.img
   ```

4. **Install Linux.** This erases the tablet and takes several minutes. Do not
   interrupt it.

   ```bash
   fastboot flash userdata images/postmarketos-sm-t335.img
   fastboot reboot
   ```

5. **Set up Wi-Fi, the desktop and VNC** over the USB cable. The last argument is
   the keyboard layout.

   ```bash
   sh tools/prepare-desktop.sh
   scp -r tools/desktop user@172.16.42.1:setup
   ssh -t user@172.16.42.1 'sh setup/run.sh "Wi-Fi name" us'
   ```

   The tablet restarts when it is done.

## Usage

Replace `TABLET-IP` with the tablet's address, or use `172.16.42.1` over USB.

| Task | How |
|---|---|
| Add photos | See [Adding photos](#adding-photos) |
| Open the desktop remotely (TigerVNC) | `vncviewer -via user@TABLET-IP 127.0.0.1:0` |
| Close the slideshow | Esc, `q` or a double click |
| Start it again | "Photo frame" icon on the desktop |
| Change the slideshow settings | See [Slideshow settings](#slideshow-settings) |

The screen is set up for a tablet lying on its left side. The guide explains how to
turn it the other way.

### Slideshow settings

The settings are in `~/.config/photoframe-slideshow/config.toml` on the tablet. Close the
slideshow and start it again after a change. The
[slideshow's README](https://github.com/readdeo91/photoframe-slideshow#settings) explains
all of them: time per photo, transitions, clock, weather forecast and departures.

The departures need a key from BKK. Copy `.env.example` to `.env`, fill in the key and your
point, and copy it to the tablet. Git ignores `.env`, so it cannot end up in the repository
by accident.

```bash
scp .env user@TABLET-IP:.config/photoframe-slideshow/.env
```

To update the slideshow later:

```bash
scp -r tools/desktop user@TABLET-IP:setup
```

```bash
ssh user@TABLET-IP sh setup/install-slideshow.sh
```

### Logging in without the password

Add your computer's SSH key to the tablet once. `ssh` and `scp` then no longer ask for the
tablet password; `sudo` on the tablet still does. If you have no key yet, create one with
`ssh-keygen` first.

```bash
ssh-copy-id user@TABLET-IP
```

## Adding photos

Photos live in `/srv/photos` on the tablet. The slideshow shows **JPG, PNG and WebP**
files, including those in subfolders, in random order. Other formats are skipped.

**1. Copy them from your computer.** Enter the tablet password when asked:

```bash
scp ~/Pictures/frame/* user@TABLET-IP:/srv/photos/
```

To copy a whole folder, use `scp -r`. A file manager that supports SFTP also works:
open `sftp://user@TABLET-IP/srv/photos`.

**2. That is all.** The slideshow looks for new and deleted photos every 30 seconds and
adds them to the running round.

### Large photos and iPhone photos

Copy these to `photo-input` in the user's home folder instead. The tablet prepares
them for the slideshow by itself:

```bash
scp ~/Pictures/frame/* user@TABLET-IP:photo-input/
```

- Photos wider or higher than 1920 pixels are scaled down to fit, keeping their shape,
  and saved as JPG.
- Smaller photos are used as they are. Only a PNG that gets smaller as JPG, and formats
  the slideshow cannot read (HEIC, AVIF, TIFF, BMP), are converted.
- The originals in `photo-input` are never changed. The results are in
  `/srv/photos/converted`.
- Photos that are already there are not converted again. To replace a photo, give the
  new one another name.
- A photo you delete from `photo-input` is also removed from `converted`. If
  `photo-input` is completely empty, nothing is removed, in case that was a mistake.
  Photos directly in `/srv/photos` are never touched.

This happens each time the slideshow opens, so at the latest at its planned reopening
after 12 hours. To do it right away:

```bash
ssh user@TABLET-IP 'cd .local/share/photoframe-slideshow && python3 -m photoframe.importer'
```

### Photos from an SD card

The tablet can take the photos from an SD card instead of `photo-input`. It prepares them
the same way and stores the results on the internal storage.

1. Format the card as exFAT or FAT32 and name it `PHOTOS`. **This erases the card.**
2. Copy the photos onto it, subfolders included, and put it in the tablet.
3. In `~/.config/photoframe-slideshow/config.toml` on the tablet, set:

   ```toml
   input_folder = "/media/photo-card"
   ```

- The card is opened read-only at `/media/photo-card`, so nothing on it is changed.
- Putting the card in also starts preparing its photos. Large ones take about 5 seconds
  each.
- Without the card, the slideshow keeps showing the photos that were already prepared.
- Photos deleted from the card are removed from the slideshow when the card is back in.
  The same goes for photos prepared from `photo-input` before the switch. An empty card
  removes nothing.

### Removing photos

Delete photos you added through `photo-input` there. For the others, list them, then
delete the ones you no longer want. Deleted photos cannot be restored:

```bash
ssh user@TABLET-IP ls /srv/photos
ssh user@TABLET-IP rm /srv/photos/PHOTO.jpg
```

Landscape photos fill the most space. Portrait photos get black bars at the sides.

## Graphics chip (experimental)

The tablet's graphics chip (Adreno 305) is **off by default**, and the setup script does
not turn it on. It can be tried in a temporary system that starts from memory. A restart
brings the normal system back.

| Effect of the first versions | Processor (normal) | Graphics chip (test) |
|---|---|---|
| fade | about 3 pictures per second | 38 on average |
| crossfade | 2 to 3 | 34 |
| slide | about 3 | 36 |
| zoom | about 2 | 28 |

In short, on the PC:

1. Copy the tablet's `/boot` folder to `backup/boot`.
2. Run `sh tools/gpu-test/build.sh backup/boot`.
3. Restart the tablet with Volume Down held, then run
   `fastboot boot images/gpu-test/gpu-test.img`.
4. Copy `images/gpu-test/gpu` to `/tmp/` on the tablet, then run `check.sh` (as root) and
   `desk.sh` there.

The slideshow then uses the chip by itself. With `effects = "all"` in its settings it plays
476 transitions, such as a photo that develops like an instant picture or a turning book
page.

**[docs/gpu.md](docs/gpu.md)** has the exact commands and explains how it works, what to
expect, what can go wrong and what a permanent version would need.

> [!WARNING]
> The chip runs without memory protection. A faulty or hostile graphics program could
> crash the tablet or damage its data.

## Security

- VNC listens only on the tablet itself. SSH tunnels are allowed for one user and
  to the VNC port only.
- SSH accepts passwords, so choose a strong one. Do not expose the tablet to the
  internet.

## Project layout

| Path | Contents |
|---|---|
| [`docs/`](docs/) | Guide, hardware notes, decisions and a full log |
| [`kernel/`](kernel/), [`lk2nd/`](lk2nd/) | Patches against the upstream sources |
| [`pmaports/`](pmaports/) | postmarketOS packages for the device and the slideshow |
| [`tools/desktop/`](tools/desktop/) | Desktop, slideshow and VNC setup that runs on the tablet |
| [`tools/gpu-test/`](tools/gpu-test/) | Optional graphics chip test, not used by the setup |
| [`tools/`](tools/) | Port generator and build helpers |

## Known limitations

- Nobody has repeated the whole installation from a fresh copy of this repository.
- Heavy web pages are slow.

## Credits

This builds on the work of the [postmarketOS](https://postmarketos.org),
[lk2nd](https://github.com/msm8916-mainline/lk2nd) and
[msm8226-mainline](https://github.com/msm8226-mainline/linux) projects. The hardware
description derives from the Wi-Fi model's, by Matti Lehtimäki and Bryant Mairs.

This project is not affiliated with Samsung or postmarketOS.

## License

[MIT](LICENSE), except for work derived from other projects:

- The hardware description (`kernel/` and the `.dts` file in `pmaports/`) is under
  BSD-3-Clause, as in the Linux kernel. Its authors are named in the files.
- The patches in `lk2nd/` and `tools/pmbootstrap-*.patch` follow the license of the
  project they change.
