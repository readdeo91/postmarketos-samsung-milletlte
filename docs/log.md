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
