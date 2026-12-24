# Log

## 2026-12-23

### Finding a route
- The PC saw the tablet over USB in Download mode (`04e8:685d`), so flashing is
  possible without touch.
- postmarketOS has a test-stage package for the Wi-Fi model (SM-T330,
  `milletwifi`). No package was found for the LTE model (SM-T335, `milletlte`).
- The postmarketOS wiki and GitLab web pages showed an anti-bot check, and XDA
  refused automated reads (HTTP 403). Neither was worked around. The git
  repositories and kernel sources were used instead.
- Git reported a redirect from `gitlab.postmarketos.org` to `gitlab.nura.eco`.
  It was checked before use: both names resolve to the same server, both have
  valid certificates, and Arch's own pmbootstrap package uses the new address.
- The owner chose internal storage, accepting that everything on the tablet
  will be erased.

### Porting
- Samsung's original LTE kernel source was compared with the Wi-Fi model's.
  See [hardware-port.md](hardware-port.md).
- The kernel description compiles. Its three warnings also appear for the
  existing 10.1" LTE model, and come from a shared upstream file.
- A first test compile of the lk2nd description failed because the test command
  omitted `_DTB_NAME_`, which lk2nd's build passes in. The file itself was fine.
- The stock postmarketOS kernel already has the needed drivers, so the kernel is
  not rebuilt. Only the hardware description is added.

### Building
- The partition layout was read with heimdall. This is read-only.
- lk2nd 23.1 was built. The image was inspected: it holds entries for SM-T335
  hardware revisions 0 to 4 and is 305 KB (BOOT holds 10 MB).
- pmbootstrap first refused the package tree because it expects the new
  `nura/pmaports` address. The address was changed after confirming that both
  serve the same commit (`c1ee6478d`).
- The slideshow package did not enable its own service. A post-install script
  was added before the first build.
- **First image build failed.** The boot partition had been set to 256 MB to
  save space, but pmbootstrap requires 512 MB. This was a configuration mistake.
  It was changed to 512 and the build restarted.
- **Second image build failed.** pmbootstrap 3.13.0 crashed with "Key provides
  specified twice". Alpine 3.25 splits very long lists over two lines for two
  OCaml packages, `ocaml-compiler-libs` and `rocq`, which this project does not
  use. The newest release and the development version have no fix, so a private
  copy is patched to join the lines (`tools/pmbootstrap-split-lists.patch`). It
  was tested on all downloaded package lists: 2 failures per affected list
  before, none after. The system install is unchanged.
- **Third image build failed.** The pmbootstrap patch worked, but the slideshow
  package was rejected: Alpine packages may not put files under `/srv`, and it
  created `/srv/photos`. This was a packaging mistake. The folder is now created
  by the package's post-install script. Both packages were then dry-run against
  the builder's own check function before trying again.
- The build now makes the two packages first and only then asks for the tablet
  password, so package errors show up earlier.
- **Fourth image build failed.** A placeholder maintainer line, added to silence
  a harmless warning, was rejected because its address was not valid. It was
  unnecessary and has been removed. The earlier dry run missed it because it
  covered only the final packaging check, not the header check.
- Testing was then changed to use the real tools without `sudo`, in the build
  environment already on disk:
  - Both packages build fully with `abuild` in the ARM environment.
  - A complete trial install into temporary memory succeeded: 454 packages,
    about 440 MB. The boot config points to the SM-T335 description, the
    slideshow, SSH, firewall and NetworkManager start at boot, `/srv/photos`
    belongs to the login user, and mpv can draw directly to the screen.
- **The PC must be restarted before the next build.** Its kernel was updated
  from 7.3.8 to 7.3.9 that morning without a restart, so the modules for the
  running kernel are gone. Creating the image needs the `loop` module, so the
  build would have failed at the last stage.
- PC restarted. It now runs kernel 7.3.9 and the `loop` module is available.
- **Fifth image build failed.** The tablet package was built, but pmbootstrap
  could not unmount the build environment's `/proc` folder ("target is busy")
  and gives up after one attempt. Nothing was using it moments later. The cause
  is not proven. KDE's file indexer (Baloo) was scanning the home folder at the
  time and is a likely suspect.
  - The private pmbootstrap copy now retries for 10 seconds, then still stops
    with an error (`tools/pmbootstrap-retry-umount.patch`). Tested with a folder
    busy for 2 seconds (unmounted) and for 60 seconds (error, as intended).
  - The build uses `--lax`, which skips an optional cleanup between packages.
- **Sixth image build succeeded.** The image is 1.2 GB; USERDATA holds about
  4.5 GB. Inspected before flashing:
  - both filesystems pass a read-only check, and their IDs match the boot config
  - `extlinux.conf` points to the kernel, initramfs and SM-T335 description
  - slideshow, SSH, firewall and NetworkManager start at boot
  - `/srv/photos` belongs to the login user
  - pmbootstrap could not tell whether the kernel supports its firewall, so
    whether the firewall works is unknown
- Image and checksums saved in `images/`. Nothing has been flashed yet.

### Bootloader flashed
- **First change to the tablet.** The owner approved flashing only the
  bootloader. `heimdall flash --BOOT` succeeded, replacing Android's boot
  partition. Android no longer starts. User files were not touched.
- **lk2nd works on the SM-T335.** The tablet appeared in fastboot about 6
  seconds later, and lk2nd's log says "Detected device: Samsung Galaxy Tab 4 8.0
  LTE (SM-T335)". The Samsung bootloader version is `T335XXS1BPL3`.
- The log reports the screen memory at `0x3200000`, 800x1280, stride 2400, 3
  bytes per pixel. This matches the hardware description exactly.
- USERDATA is really about 12.7 GB. The partition layout file gives it no size,
  and the 4.5 GB noted earlier was a wrong estimate based on that file.
- lk2nd can read partitions back (`fastboot fetch`). The small partitions were
  copied to `backup/partitions/`. `backup`, `fsc` and `ssd` are empty. Android's
  original BOOT partition was already overwritten and is not in the backup.
- `efs` and the modem partitions hold this tablet's identity (such as its IMEI).
  **Do not share the backup folder.**
- Android's system partition was copied too (2.4 GB, 88 seconds). It holds this
  model's own Wi-Fi calibration file, which differs from the borrowed one. The
  finished image was changed to use it, with the borrowed file kept beside it as
  `WCNSS_qcom_wlan_nv.bin.wifi-model`. The filesystem still checks clean. A
  package update could bring the borrowed file back, so check this first if
  Wi-Fi gets worse after an update. The right copy is in `backup/wifi/`.

### Installing Linux
- The owner chose to erase the user storage without copying it first.
- **First install attempt was cut off.** The write command had a 110-second time
  limit, which was too short. This was a mistake: a write to the tablet should
  never have a time limit. Only USERDATA was being written, so the old files are
  gone but Linux is incomplete. The bootloader is not affected.
- The bootloader then stopped answering, because it was still waiting for the
  rest of the data. Resetting the USB connection from the PC did not help, so
  the tablet needs a manual restart into fastboot (Volume Down).
- The owner restarted the tablet by hand (Power + Volume Down).
- **Second install attempt succeeded.** Sending took 16 seconds and writing 142
  seconds, with no time limit. A message about a missing `super` partition is
  harmless; this tablet has none.
- **Linux boots on the SM-T335.** It answered over USB 33 seconds after the
  restart, at `172.16.42.1`. SSH took a little longer on this first start.
- **The screen and backlight work.** The owner reports readable text on the
  tablet: "Welcome to Nura!", the kernel version and a `photoframe login:`
  prompt. This confirms the LTE backlight pin (GPIO 56). The login prompt is
  expected, because there are no photos yet.
- A photo from the owner shows a sharp, full-width picture. Startup messages
  include three "No such file or directory" lines about 5 seconds in, for
  `st_sensors_i2c`, `qcom_pil_info` and `qcom-vadc-common`. All three files exist
  in the installed system. The likely reason is that the small startup system
  (initramfs) does not carry them. Whether they load later is still to be
  checked; `qcom_pil_info` matters for Wi-Fi.

### First checks over SSH
- **Wi-Fi hardware works.** Its firmware runs, `wlan0` exists and it sees nearby
  networks. The three files reported missing at startup did load later, so those
  messages were harmless.
- **The slideshow starts by itself.** Two generated test pictures were copied to
  `/srv/photos`, and mpv started and stayed running. Memory use is low (about
  70 MB for mpv).
- **Charging was not visible to Linux. This was a bug in the port.** Samsung's
  source puts the charger's interrupt on GPIO 119, but the kernel's pin driver
  only knows GPIO 0 to 116, so the charger driver could not start. The interrupt
  is optional, so it was removed (device package version 2). `tools/tablet-setup.sh`
  installs the fix, keeps the old file as `.old`, and joins Wi-Fi. Not confirmed yet.
- **The slideshow works on the screen.** A photo from the owner shows the first
  test picture filling the display with good colours. The tablet stands on its
  side with the Home button to the right, so pictures need turning 90 degrees
  clockwise (`ROTATE=90`) to be upright in that position.
- The wide test picture also displays, but small and on its side, because the
  slideshow was set up for an upright tablet. `tools/tablet-setup.sh` now also
  sets `ROTATE=90`. The turn direction was checked with mpv on the PC; not
  confirmed on the tablet yet.

### Desktop and remote control
- The owner uses the tablet lying on its left side and asked for a desktop, SSH,
  secure VNC, htop and fastfetch.
- `tools/desktop/setup.sh` replaces the earlier `tablet-setup.sh`, which was never
  completed. One run does the charging fix, Wi-Fi, desktop, VNC and a restart.
- Tested on the PC in an isolated x86 copy of the same Alpine release with a
  virtual 800x1280 screen: rotation, XFCE, slideshow, VNC greeting and VNC
  restarting after a crash all worked. The setup script was rehearsed twice with
  stand-ins for the network and service commands. The tablet's own display,
  speed and touch-free use could not be tested this way.
- The first desktop setup run did nothing: `sudo` on the tablet stopped waiting
  for the password after about five minutes. The VNC viewer then reported "The
  connection was dropped by the server", because VNC was not installed and the
  tablet still blocked SSH tunnels. `run.sh` now keeps asking for the password.
- Second desktop setup run: charging fix written, Wi-Fi connected
  all packages installed. **It then stopped on a mistake in
  `setup.sh`**, which called `sshd` to check the SSH setting. On postmarketOS the
  program is `sshd.pam`. The PC rehearsal had used a stand-in named `sshd`, so it
  missed this. Fixed and rehearsed with the right name, a missing program and a
  refused setting.
- The tablet's clock showed 1970, although it had internet. To be checked after
  the restart.
- Third desktop setup run finished and the tablet restarted. **Charging works**
  ("Charging", fast charge), Wi-Fi reconnects by itself and the clock is right.
- **The desktop did not start.** OpenRC starts services from a saved list
  (`/var/cache/rc/deptree`). The clock still said 1970 during setup, so the new
  service files looked older than the list and it was not refreshed. The desktop
  itself was fine: a trial with an invisible screen on the tablet ran XFCE, the
  slideshow and VNC using about 540 MB of memory. `enable-desktop.sh` refreshes
  the list, and `setup.sh` now runs it.
- **The desktop and VNC work.** After refreshing the service list, XFCE started
  on the tablet's screen in landscape. The owner connected with TigerVNC over
  Wi-Fi. A separate test over USB fetched full 1280x800 pictures in about 0.4
  seconds each. A tunnel to any port other than VNC is refused, as intended.
- wayvnc logs "No supported buffer formats were found". This looks harmless: the
  picture still arrives.
- Not tested yet: whether the desktop starts by itself after a restart.

### Browser and documentation check
- The owner installed BadWolf 1.4.0 and says it works. In a test on an invisible
  screen on the tablet, a simple page was there at the first check after 14
  seconds. A long Wikipedia article was still blank after 45 seconds, using about
  320 MB. A longer timing test was stopped by the owner, so whether that article
  ever appears is not known. Long pages should be expected to be slow.
- All documents were compared with the tablet and the project files, and outdated
  statements were corrected. A screenshot of the desktop was added.
- `.gitignore` now ignores only the top-level `images/`, `work/` and `backup/`, so
  `docs/images/` is kept if the project is put under git.

### Prepared for publishing
- All files outside the ignored folders were searched for passwords, keys, device
  identifiers and personal details. None were found. The home network address was
  replaced with `TABLET-IP` in the text.
- `.gitignore` now also covers keys, saved Wi-Fi logins, disk images, archives and
  compiled files. The compiled hardware description is made by
  `tools/prepare-desktop.sh` and is identical to the one on the tablet.
- The keyboard layout is now an argument of the desktop setup. Copyright notices
  were added to the one-file hardware description.
- A fresh copy was tested up to the point where building needs `sudo`. pmbootstrap
  first refused the new work folder because its version file was missing;
  `tools/pmb.sh` now creates it. After that it read both packages without errors.
  A full build and install from a fresh copy has not been done.
- Published under the MIT license at
  <https://github.com/readdeo91/postmarketos-samsung-milletlte>. Parts taken from
  other projects keep their own licenses.
- **The owner ran `apk update` and `apk upgrade` and restarted the tablet.**
  Everything works, and the slideshow starts by itself. This also confirms the fix
  for the start-up list.
- **The desktop showed at the end of each round of photos.** The slideshow script
  closed and reopened the player to look for new photos. The player now repeats
  without closing, and `photo-slideshow.lua` adds new photos and drops deleted ones
  while it runs. The owner asked for a planned reopen twice a day, so it closes and
  opens again every 12 hours (`REOPEN_HOURS`). Tested on the PC with short intervals,
  including the planned reopen. On the tablet, one player ran through several rounds
  without the desktop showing. The 12-hour reopen has not been seen there yet.
- **Transitions, clock and date taken.** A new viewer, `photo-slideshow.py`, replaced
  mpv and `photo-slideshow.lua`. On the PC all four effects ran at 30 pictures per
  second. On the tablet they reached 2 to 4, and the owner had them turned off. They
  remain as a setting. See `decisions.md` for the cause and for what the graphics chip
  would need.
- **Boot files backed up to the PC** before any work on the graphics chip:
  `backup/boot-2026-12-23`, 69 files, checksums equal to the tablet's. lk2nd's source
  shows that `fastboot boot` is available. It starts a system from memory without
  writing it, so a new hardware description can be tried that way first. Not tried yet.
- **The new viewer is on the tablet**, without effects and at 5 seconds per photo for
  testing. Watched for 40 seconds: photos switch, the clock is right, Esc closes it.
- **Two temporary graphics tests prepared, not run yet.** Test 1 is today's system.
  Test 2 switches on the Adreno 305 and leaves the screen alone. In kernel 6.16.12 the
  driver runs without a screen when the chip is also marked `amd,imageon`. That and
  `status = "okay"` are the only two changed lines. The tablet has no memory protection
  unit set up for the chip (IOMMU), so the driver uses a reserved 64 MB block. That is
  acceptable for a test, but it means graphics programs are not kept apart from the
  rest of the memory. `tools/make-test-image.py` builds the images.
- **Test 1 passed: a system can be started from memory.** `fastboot boot` started the
  unchanged system; it answered over USB after 12 seconds and took logins after 38.
  Desktop, slideshow, Wi-Fi and charging work. `photoframe.test=1` in `/proc/cmdline`
  shows that it was the test system. The saved kernel, initramfs and device tree still
  match the backup.
- **A mouse pointer stayed on top of the photo after a fresh start.** A labwc window
  rule (`HideCursor`) now hides it when the slideshow opens. Moving the mouse over VNC
  shows it again.
- **Test 2, first try: the chip was recognised but could not draw.** The `msm` driver
  loaded next to the normal screen driver, found the chip (3.0.5.18) and left the
  picture alone. It then missed its firmware: the package named here before was the
  wrong one (`a300`; the driver asks for `a330`), and its download failed anyway because
  the network was not ready. The drawing test fell back to the processor, so its
  result does not count. The test now refuses that fallback.
- The hidden mouse pointer was confirmed after a fresh start.
- **Test 2 passed: the graphics chip draws.** With the `a330` firmware, Mesa reports
  `FD305`. A fill and a crossfade between two photos, turned a quarter, had the right
  colours. The crossfade ran at 28 pictures per second at full size, in memory only.
  Loading a photo took 54 ms, copying a picture back 13 ms. The screen, desktop and
  slideshow were not disturbed.
- **The desktop does not work on the chip yet.** labwc started with `gles2` on
  `renderD128`, but every `gbm_bo_create` for the screen failed (`Invalid argument`),
  so it had no output and the screen got no picture. Probably the chip's render
  device cannot make buffers for a screen it does not own. The normal desktop was put
  back by restarting it; its saved settings were not changed.
- **The owner had the four effects switched on again** (`EFFECTS` in
  `~/.config/photoframe.conf`). They still use the processor.
- **The desktop now draws on the graphics chip, in the test system.** Cause of the
  earlier failure: wlroots asked the plain screen driver (`card0`) for its buffers. A
  small preloaded helper (`gbmfix.c`) makes it ask the chip instead. The normal screen
  driver still shows the result, so the panel was not touched.

  | Pictures per second on the tablet | Processor | Chip |
  |---|---|---|
  | Whole screen, nothing else to draw | 4.8 | 9.8 |
  | Small area | 21 | 59 |
  | fade | 3.3 to 3.5 | 12.5 to 12.9 |
  | crossfade | 2.2 to 2.9 | 11.6 to 12.5 |
  | slide | 3.2 to 3.6 | 12.5 |
  | zoom | 1.7 | 4.0 to 5.2 |

  The slideshow itself still draws with the processor, which holds zoom back most.
  The setting was used for one start of the desktop only. A restart brings back the
  normal system. The test files are in `tools/gpu-test/`.
- **The slideshow draws on the chip too, in the test system.** `photo-slideshow-chip.py`
  uses OpenGL ES on its own Wayland window. It turns each photo for the sideways panel
  when loading it and tells the desktop so, which saves turning every picture again.

  | Pictures per second on the tablet | All on the processor | Desktop on the chip | Both on the chip |
  |---|---|---|---|
  | fade | 3.3 to 3.5 | 12.5 to 12.9 | 24.8 to 42.9 |
  | crossfade | 2.2 to 2.9 | 11.6 to 12.5 | 28.3 to 33.9 |
  | slide | 3.2 to 3.6 | 12.5 | 38.4 to 38.5 |
  | zoom | 1.7 | 4.0 to 5.2 | 32.5 |

  On the PC all effects, dates and the clock were right on a sideways test screen, and
  the planned reopen, Esc and an empty photo folder gave the right exit codes.
- **16-minute check of the chip version passed.** 209 effects, no crashes or errors,
  steady memory use, 46 to 48 °C. Averages: fade 38, slide 36, crossfade 34, zoom 28
  pictures per second; the lowest single result was 20.
- **Guide for the graphics chip written** ([gpu.md](gpu.md)). It is not part of the
  setup script, as the owner asked. Built from a fresh copy with
  `tools/gpu-test/build.sh`, the test image and the helper were identical to the ones
  that had been tested on the tablet.
- **Photos are prepared by the tablet itself.** `photo-import.py` takes photos from
  `~/photo-input`, scales them to at most 1920 pixels and puts them in
  `/srv/photos/converted`. The owner asked for it to run with the 12-hour reopening and
  to remove photos whose original is gone. JPG was chosen after measuring
  ([decisions.md](decisions.md)).
  - On the PC: 16 kinds of photos came out right (wide, high, sideways, transparent,
    grey, CMYK, HEIC, TIFF, WebP, PNG). A damaged one was skipped. A second run wrote
    nothing.
  - On the tablet, in a temporary folder: 7 photos took 15 seconds and 68 MB of memory.
    At the planned reopening a new photo was added and a deleted one removed. A run with
    nothing to do took 1.6 seconds and wrote nothing.
  - After the package `libheif-tools` was installed, a 4000-pixel HEIC photo came out
    right on the tablet too, in 14.5 seconds.
- **JPG quality raised from 85 to 100** at the owner's request, also for the step that
  reads HEIC photos. Files are almost four times larger and open 0.14 s slower.
- **Effects wipe, blinds and tiles added**, which are smoother without the graphics chip:
  about 10 to 12 pictures per second instead of 2 to 4
  ([decisions.md](decisions.md)).
  - The first version was uneven, 2 to 10 pictures per second for the wipe. Late pictures
    made the following changes larger. Limiting each step fixed that.
  - On the PC, colour tests showed only the old and new photo during each effect, and a
    complete new photo after it.
  - For the timing the tablet's desktop was restarted on the processor, so the graphics
    chip test ended. The slideshow uses all seven effects for now.
- **Weather forecast added** to both slideshows, bottom left: the rest of today by the hour
  and 7 days. The owner wanted idokep.hu, but its server refuses programs, so it uses
  Open-Meteo ([decisions.md](decisions.md)). Checked on the tablet with live data.
- **12 effects from GL Transitions added** to the graphics chip slideshow, with their names
  on the screen ([gpu.md](gpu.md)).
  - I first misunderstood the request and started measuring all 501 effects of the
    collection. The owner wanted only the 12 that had been suggested. The run was stopped.
  - Four of the 12 were unusable at full size (0.5 to 2.4 pictures per second) and two were
    choppy. Drawing them smaller fixed that, at the cost of a softer picture during the
    effect.
  - The first start on the tablet froze after the first picture. The likely cause is the
    chip's 64 MB memory block being full: the next run reported error 0x505, out of
    memory. Reduced photos are now made without extra copies, and the slideshow goes on
    after a second if the desktop does not ask for the next picture.
- **Pictures:** the two generated test pictures on the tablet were replaced with 21
  wallpapers from the owner's PC. They are not part of this repository.
- **Desktop clock added** to both slideshows (`CLOCK=desktop`), in the style of the owner's
  two KDE widgets ([decisions.md](decisions.md)). It needs about 0.05 s of drawing once a
  minute, and the effects stayed about as fast as before.
- **Public transport departures added** to both slideshows, bottom right
  ([decisions.md](decisions.md)). Tested on the PC and the tablet with a stand-in for BKK's
  server that answers in the documented format, on the PC also with a refused key. The
  heaviest effects still fit in the graphics chip's memory. With the owner's key the live
  data then worked too. The list now shows the next three departures of each line instead
  of two, and metro lines by their full name (M3, not 3).
- **The slideshow got its own repository**,
  [photoframe-slideshow](https://github.com/readdeo91/photoframe-slideshow), with a config
  file. The tablet still runs the version from this repository. It will switch over when
  the transitions work there.
- **All 501 GL Transitions measured** on the graphics chip, in 26 minutes
  ([gl-transitions-benchmark.md](gl-transitions-benchmark.md)). `measure-effects.py` now
  draws each moment three times and also gives the average. 168 effects reach 30 pictures
  per second or more, which is smooth on the screen too.
- **Transitions built into photoframe-slideshow.** The processor and the graphics chip
  version are one program there. It uses the chip if there is one and falls back to simple
  transitions if not.
  - Effects under 30 pictures per second were measured again at smaller sizes, and the
    largest size that is still smooth was chosen.
  - All 499 then ran once on the tablet's screen, in 15 minutes, without an error and with
    steady memory use. 21 stayed below 12 pictures per second and were left out.
  - `LightningFlash` and `PaperPlane` seemed to reach over 100 pictures per second. That
    was wrong: single pictures take over a second, and the chip gives up on them. In a
    longer run both managed about 1 per second. They were left out too.
- **New slideshow installed on the tablet** next to the old one, in
  `~/.local/share/photoframe-slideshow`, with two icons on the desktop:

  | Icon | Settings in `~/.config/photoframe-slideshow` | Shows |
  |---|---|---|
  | Photo frame | `config.toml` | `/srv/photos`, 5 minutes per photo, all transitions |
  | Photo frame demo | `demo.toml` | wallpapers from `~/photoframe-demo`, 5 seconds per photo, names of the effects |

  Both were opened with a double click over VNC and closed with Esc. After a restart the
  tablet runs without the graphics chip, so both then use the simple transitions.
- **Departures once a minute** instead of every 30 seconds, in both slideshows.
- **Switched over to the new slideshow.** "Photo frame" now starts by itself
  (`~/.config/autostart/photo-frame.desktop`). The old autostart entry and the old icon were
  removed. The old program stays in `~/.local/bin`, but nothing starts it.
  - Tested on the tablet with the graphics chip switched off for the slideshow, as after a
    restart: it falls back to `wipe`, `blinds` and `tiles`, at 30 to 90 pictures per second.
- **The setup installs the new slideshow.** `setup.sh` calls the new
  `install-slideshow.sh`, which downloads photoframe-slideshow and its effects, adds the
  icon and the autostart entry, and removes those of the old slideshow. Run alone, without
  `sudo`, it updates the slideshow and keeps the settings.
  - Tested on the tablet in an empty home folder: first install, update, and no network
    (it stops and changes nothing). Then used for the real installation.
  - Restarting the desktop showed that the slideshow starts by itself, on the graphics chip.
    Not tried: a restart of the whole tablet, and the complete `setup.sh`.
  - The files of the old slideshow stay in `tools/desktop`, only for comparing speeds with
    `eff.sh`. The graphics chip test scripts now expect the new slideshow.
- **Order of the transitions:** it was random already, each once before any repeats. The
  last one of a round can no longer come first in the next.
- **SD card prepared** (8 GB): one exFAT partition named `PHOTOS`, so that Windows can use it
  too. It was formatted on the PC, and a test file was written and read back. The tablet's
  kernel has the exFAT driver, and the hardware description includes the card slot. Not
  tried in the tablet yet, and nothing mounts the card for the slideshow so far.
- **SD card could not be read in the tablet.** It was detected, but dropped out several times
  and then every read failed (`error -110`, `Card stuck being busy`, `recovery failed!`). The
  same card worked in the PC.
  - Cause: the slot's power supply `l18` never asked for more current, so it stayed at
    "0 mA requested". That was enough to detect the card, not to read it. The supply of the
    internal storage (`l17`) has the needed setting, the card's did not. The Wi-Fi model's
    description, which this port is based on, lacks it too.
  - Fix: `regulator-system-load` and `regulator-allow-set-load` for `l18`, as in the Lumia
    phones with this chip, and `regulator-allow-set-load` for the signal supply `l21`, as in
    some Motorola and HTC phones.
  - Tested in a system started from memory: 200 MB read at 21 MB/s without an error, with
    800 mA requested for `l18`. A restart and the fix came together, so the restart alone
    could have helped. The requested current makes the fix the likelier reason.
  - The fix is in the hardware description, the kernel patch and the port generator.
  - Installed in the tablet's `/boot` and `/usr/share/dtb` the same day. The new file differs
    from the old one only in these three lines. The old one is kept as
    `/boot/qcom-msm8926-samsung-milletlte.dtb.before-card`. Not tried yet: a normal restart.
- **SD card as input for photos.** `setup-card.sh` opens a card named `PHOTOS` read-only at
  `/media/photo-card` and prepares its photos when it is put in. `setup.sh` now calls it.
  The tablet's `input_folder` is now that folder, and the results still go to
  `/srv/photos/converted` on the internal storage.
  - Read-only, so that pulling the card out cannot damage it.
  - The card holds 392 photos and one video, which is skipped. All 392 were prepared in
    27 minutes, none is damaged, and together they take 702 MB instead of 1.3 GB. The wallpapers left the
    slideshow, as they are not on the card. They are still in `~/photo-input`.
  - The importer now skips hidden folders and `$RECYCLE.BIN`, which Windows leaves on cards.
- **Screen brightness:** Linux accepted every value, but the screen did not change. The
  backlight chip was set to follow a signal from the panel and ignored Linux. Setting its
  mode from `0x80` to `0x85` in the running system fixed it, and the owner saw the screen dim.
  Details in [backlight.md](backlight.md). Then added to the hardware description, with 128
  as the brightness at startup, and installed in `/boot`. Not tried yet: a restart with it.
- **Light sensor:** Samsung's hardware description, found in the backup of the recovery
  partition, lists a TMD3782 at address `0x39`. This port leaves it out.
- **Brightness menu:** `brightness-change.sh` in the tablet's home folder changes the
  brightness from the command line. Every choice was tested on the tablet with a stand-in
  file. Changing the real screen with it was not tried yet, as that needs the restart.
- **Normal restart with both fixes:** the installed system started by itself. The card was
  opened and read at 22 MB/s, the backlight chip was in the new mode at 128, and the
  slideshow came back with the photos from the card. The graphics chip is off, so it uses the
  simple transitions.
- **Card pulled out and put back** while the slideshow ran: the tablet opened the card again
  by itself and read it at 22 MB/s. The slideshow kept running and all 392 prepared photos
  stayed. Not tried yet: putting it back with new photos on it.
- **Switching the screen off and on:** `screen.sh off` and `on` in the tablet's home folder.
  They set the brightness to 0 and back, as the driver ignores `bl_power`. A udev rule lets
  the normal user do this without a password. Run on the tablet: 128, then 0 for 10 seconds,
  then 128 again, with the slideshow running all the time.
- **Light sensor searched for, not found.** Tried directly on its wires, then in a system
  started from memory with its bus and all its power supplies on. Nothing answered. It is
  missing or broken in this tablet, so there is no automatic brightness. The first test wrongly
  seemed to find it. Details in [backlight.md](backlight.md#light-sensor).
- **SSH key:** the owner's PC can log in without the tablet password. Tested with a new
  connection that only allowed the key. `sudo` still asks. `tablet-login.sh` now uses a key if
  there is one.
- **Startup brightness:** the menu can save the current brightness for every start (`d`).
  Tested by saving 40%, changing the brightness and restarting the desktop: it came back at
  40%. Not tried yet with a restart of the whole tablet.
- **Light sensor, second try:** the owner reconnected the sensor's cable and closed the
  tablet. In the same test system it still did not answer.
- **Light sensor, third try:** every address on its bus and the usual ones on the other buses.
  The known chips answered, so the search works, but no light sensor did. Samsung's driver
  uses the same three supplies as the test. What is left is the cable, the connector or the
  sensor itself.
- **Battery ran empty, then the departures were missing** (24 December). The restart was not the
  cause: the slideshow, network, clock and key were fine. BKK answered normally with an empty
  list, because on Christmas Eve the lines near the frame stop in the afternoon and start again
  early the next morning. The panel is hidden when nothing leaves in the next 90 minutes.
  Checked by asking BKK for other times of the day and for the city centre: both had
  departures. Nothing was changed.
- **Row of weekdays removed** from the everyday slideshow, as the owner asked:
  `weekdays = false` under `[widgets]` in the tablet's `config.toml`. The setting already
  existed, so the code did not change. The day, date and time stay. The demo still shows the row.
- **Power button switches the screen off and on.** labwc runs `screen.sh toggle` when the
  button is pressed. Nothing used the button on the desktop before. Tested with simulated
  presses sent through VNC: 63, 0, 63, also when held for 3 seconds, with the slideshow running
  all the time. The real button works too: right after the tests the tablet logged several
  switches that no test had sent, and the button's own interrupt counter was at 12.
- **No dark start:** the desktop now switches the light on when it starts, because a shutdown
  with the screen off saves brightness 0. The command was tested, a full restart not yet.
- `setup.sh` now also installs `screen.sh`, `brightness-change.sh` and the rule for them.
