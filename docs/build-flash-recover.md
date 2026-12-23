# Build, flash, recover

Run from the project folder. Needs `heimdall`, `pmbootstrap` 3.13.0, `dtc`, `git`,
`arm-none-eabi-gcc` and `fastboot`.

## Rebuild the bootloader (tested)

```bash
git clone --depth 1 -b 23.1 https://github.com/msm8916-mainline/lk2nd.git
git -C lk2nd apply /path/to/project/lk2nd/0001-dts-msm8926-samsung-add-milletlte.patch
make -C lk2nd TOOLCHAIN_PREFIX=arm-none-eabi- lk2nd-msm8226
```

Clone it outside this project, which already has a folder called `lk2nd`.
The result is `build-lk2nd-msm8226/lk2nd.img`, kept here as
`images/lk2nd-sm-t335.img`.

## Build the Linux image (tested)

If the PC's kernel was updated since the last restart, restart first. The image
step needs the `loop` module: `modinfo loop` must not report an error.

Get postmarketOS's package tree and add this project's packages to it:

```bash
git clone -b v26.12 https://gitlab.nura.eco/nura/pmaports.git work/cache_git/pmaports
cp -r pmaports/device-samsung-milletlte work/cache_git/pmaports/device/testing/
cp -r pmaports/photoframe work/cache_git/pmaports/main/
```

`tools/pmb.sh` creates its settings, `work/pmbootstrap.cfg`, from
`tools/pmbootstrap.cfg.example` the first time it runs.

```bash
sh tools/pmb.sh shutdown
sh tools/pmb.sh build --lax photoframe device-samsung-milletlte
sh tools/pmb.sh install
```

The result is kept as `images/postmarketos-sm-t335.img`, with checksums in
`images/SHA256SUMS`.

**The saved image is older than the current setup.** It has the charging bug and no
desktop. After installing it, run the desktop setup below, which fixes both. The
charging fix is already in `pmaports/` (package version 2) for any new build, but
no image has been built with it.

`tools/pmb.sh` runs a patched private copy of pmbootstrap; [log.md](log.md) says why.
It asks for a new password for the tablet's `user` account, then the PC's
`sudo` password.

## Wi-Fi calibration (optional)

The device package borrows the Wi-Fi model's calibration file. Each tablet has its
own in Android's system partition, which can be read with `fastboot fetch` before
or after installing. [log.md](log.md) describes how it was used here.

## Flash (tested)

1. Bootloader, from Download mode. Android stops booting:
   `heimdall flash --BOOT images/lk2nd-sm-t335.img`
2. Check that lk2nd starts and `fastboot devices` lists the tablet.
   Partitions can be copied to the PC with `fastboot fetch <name> <file>`.
3. Linux. **Permanently erases all apps, photos and files:**
   `fastboot flash userdata images/postmarketos-sm-t335.img`

   Takes several minutes. **Do not interrupt it.** If it is interrupted, hold
   Power until the tablet restarts, hold Volume Down to enter fastboot, repeat.

Flashing also permanently trips Samsung's Knox flag.

## Try a new hardware description without saving it

1. Copy the tablet's `/boot` to the PC (`backup/boot-DATE`).
2. `tools/make-test-image.py backup/boot-DATE NEW.dtb images/test.img photoframe.test=1`
3. Restart the tablet, hold Volume Down to enter fastboot, then `fastboot boot images/test.img`

This starts from memory. Restarting (hold Power + Volume Down) brings the normal system
back. `/proc/cmdline` contains `photoframe.test=1` while the test system runs. The test
system uses the normal storage, so changes made inside it stay.

## Go back to Android (not tested)

Enter Download mode (hold Power + Home + Volume Down) and flash stock SM-T335
firmware. SamMobile lists Android 5.1.1 builds. It has not been downloaded.
Erased files do not come back.

## Log in

- Over Wi-Fi: `ssh user@TABLET-IP` (the address your router gives the tablet, it can change)
- With the USB cable: `ssh user@172.16.42.1`

Both ask for the tablet password. A login prompt left open for two minutes is
closed by the tablet; `sh tools/tablet-login.sh` keeps asking.

## Desktop and VNC

On the PC, run `sh tools/prepare-desktop.sh` and copy `tools/desktop/` to the tablet
as `setup`. Then on the tablet run `sh setup/run.sh "Wi-Fi name" LAYOUT`, where
`LAYOUT` is a keyboard layout such as `us`. It is safe to run again.

From the PC (needs the `tigervnc` package):
`vncviewer -via user@TABLET-IP 127.0.0.1:0`

"The connection was dropped by the server" means nothing answers on the VNC port.
That usually means the desktop is not running.

If setup finished but the desktop does not start, run `sh setup/run.sh --start`
on the tablet.

Esc, q or a double click closes the slideshow; the desktop icon starts it again.
Log on the tablet: `/var/log/photodesktop.log`.

## Slideshow

Photos (JPG, PNG or WebP) go in `/srv/photos`:
`scp FOLDER/* user@TABLET-IP:/srv/photos/`

New photos appear by themselves while the slideshow runs. It repeats without closing,
apart from a planned reopen every 12 hours. The settings are listed in the main
README. The user's `~/.config/photoframe.conf` wins over `/etc/photoframe.conf` and
needs no `sudo`.

Large photos and iPhone photos go in `~/photo-input` instead. `photo-import.py` prepares
them each time the slideshow opens. Its messages are in `/var/log/photodesktop.log`.

To add this to a tablet that was set up earlier, without running the whole setup again:

```bash
scp tools/desktop/photo-slideshow tools/desktop/*.py user@TABLET-IP:.local/bin/
```

```bash
ssh -t user@TABLET-IP 'mkdir -p photo-input && sudo apk add libheif-tools'
```

The desktop slideshow ignores `ROTATE`, because the whole screen is turned instead.
To change the direction, create
`~/.config/photodesktop.conf` on the tablet with `TRANSFORM=90` (the opposite
side), then log out of the desktop.

## Add programs

`sudo apk add NAME` on the tablet.

## Update the tablet (tested)

`sudo apk update`, then `sudo apk upgrade`, then restart. An upgrade can replace the
kernel and the Wi-Fi calibration file. If Wi-Fi gets worse afterwards, see
[log.md](log.md).
