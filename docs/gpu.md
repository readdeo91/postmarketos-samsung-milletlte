# Turning on the graphics chip (experimental)

The normal installation does not use the tablet's graphics chip, an Adreno 305. The
processor draws everything. This guide starts a **temporary** system that does use the
chip. With it, the slideshow's effects go from 2-4 to about 28-38 pictures per second.

- **It is off by default.** `tools/desktop/setup.sh` does not touch any of this.
- **It is temporary.** The test system starts from memory. Restarting the tablet brings
  the normal system back. Making it permanent has not been done, see
  [below](#making-it-permanent-not-done).
- **It was tested on one SM-T335**, on 2026-12-23, with the versions listed at the end.

> [!WARNING]
> The chip runs **without memory protection** here. A faulty or hostile graphics program
> could read or overwrite any memory, crash the tablet or damage data on it. Use it for
> testing, and do not open untrusted web pages while it is on.

## How it works

### Why the processor is slow

The panel is upright (800x1280), but the tablet lies on its side. For every new picture
the desktop (labwc) has to turn the whole image. With the processor this took about
200 ms, so an effect could show 2 to 4 pictures per second however simple it was.

### What is already there

| Part | State in the normal system |
|---|---|
| Kernel driver `msm` | included as a module |
| Adreno 305 in the hardware description (device tree) | described, but switched off |
| Mesa's driver for the chip (freedreno) | installed with the desktop |
| Firmware for the chip | not installed |
| Driver for the LCD panel | does not exist for this tablet |

Usually `msm` runs both the chip and the screen. Without a panel driver it cannot run
the screen. The picture works only because the bootloader leaves the screen on and
Linux keeps writing to the same memory (`simpledrm`). So the chip has to work **next
to** `simpledrm`, without taking over the screen.

### The four pieces that make it work

1. **Two lines in the device tree** (`enable-gpu.patch`). `status = "okay"` switches the
   chip on. Adding `"amd,imageon"` to `compatible` makes the driver start without a
   screen. That name belongs to an older relative of the chip. In Linux 6.16 it is the
   only way to ask for this ("headless") mode. The real chip version is still read
   from the first name, `qcom,adreno-305.18`.
2. **Kernel options.** Nothing translates or limits the chip's memory access here (no
   IOMMU is set up), so the driver needs one reserved block of memory:
   - `msm.allow_vram_carveout=1` allows that. postmarketOS already sets it.
   - `msm.vram=64m` sets the size of the block. The default is 16 MB, while one
     full-screen picture takes 4 MB and several are needed at once.
   - `cma=128M` makes room for it. This kernel normally reserves only 32 MB.
   - `photoframe.test=2` does nothing in the kernel. The test scripts use it to refuse
     to run in the normal system.
3. **Firmware** from `firmware-qcom-adreno-a330`. This version of the Adreno 305 uses the
   A330 files. The A300 package looks right but does not contain them.
4. **A helper for the desktop** (`gbmfix.c`). labwc's graphics library, wlroots, asks the
   device that owns the *screen* for picture memory. That is `simpledrm`, which has no
   graphics chip, so the request fails. The helper replaces one function,
   `gbm_create_device`, and sends the request to the chip. The finished picture is then
   passed to `simpledrm` as usual.

The desktop is started with these settings (`desk.sh` does it):

| Setting | Meaning |
|---|---|
| `WLR_RENDERER=gles2` | draw with OpenGL ES instead of `pixman` (processor) |
| `WLR_RENDER_DRM_DEVICE=/dev/dri/renderD128` | draw on the chip |
| `WLR_DRM_DEVICES=/dev/dri/card0` | show on the bootloader's screen |
| `LD_PRELOAD=/tmp/gpu/gbmfix.so` | load the helper |
| `LIBGL_ALWAYS_SOFTWARE` removed | it would force the processor |

### The slideshow

`photo-slideshow-chip.py` was the first version for the chip. The
[photoframe-slideshow](https://github.com/readdeo91/photoframe-slideshow) that the setup
installs now works the same way. The first version has the settings of the old slideshow
but draws with OpenGL ES. It skips the effects `wipe`, `blinds` and `tiles`. It turns
each photo once, when loading it, and tells the desktop so
(`wl_surface.set_buffer_transform`). The desktop then does not have to turn anything
while an effect runs.

### More effects: GL Transitions

[GL Transitions](https://gl-transitions.com) is an open collection of effects, each one a
small program for the graphics chip. `get-effects.sh` downloads the 12 that were chosen
and tested here. They are not part of this repository. Each file names its author and
license (MIT for these).

`gltransitions.py` adds what the effects expect around them. It turns their coordinates
for the sideways screen and builds in their standard settings. An effect is prepared
while the photo before it is still showing, so it starts without a pause. If one does not
work, the photo changes with a crossfade instead.

In `EFFECTS`, use names from the collection, such as `EFFECTS="PhotoDevelop Snapshot"`, or
`gl` for all that were downloaded. With `EFFECT_NAME=yes` the name stays in the top left
corner until the next effect.

Six of the 12 are too slow for this chip at full size. They are drawn 2 to 6 times
narrower and lower, with photos reduced as much, and then enlarged (`SMALLER` in
`gltransitions.py`). The photo looks softer during the effect. The sharp one is blended
in at the start and the end.

To add another effect, put its name in `get-effects.sh`. `measure-effects.py` shows how
fast it is, and `NAME/2` tries it at half the width and height:

```bash
ssh user@172.16.42.1 'cd /tmp/gpu && python3 measure-effects.py /dev/dri/renderD128 results.tsv NAME NAME/2; cat results.tsv'
```

## Steps

You need the finished installation, a USB cable, and `fastboot`, `dtc`, `patch`,
`python3`, `clang` and `lld` on the PC. Run the PC commands in this repository's folder.
`172.16.42.1` is the tablet's address over USB.

**1. Copy the tablet's boot files to the PC.** They are the backup and the base for the
test system. Repeat this after every kernel upgrade.

```bash
mkdir -p backup/boot
```

```bash
ssh user@172.16.42.1 'cd /boot && tar -cf - vmlinuz initramfs extlinux *.dtb' | tar -xf - -C backup/boot
```

**2. Build the test system.** The result is in `images/gpu-test/`.

```bash
sh tools/gpu-test/build.sh backup/boot
```

For the 12 GL Transitions in the first version of the slideshow (`chip.sh gl`), also run this:

```bash
sh tools/gpu-test/get-effects.sh
```

**3. Restart the tablet into the bootloader.** Hold Volume Down while it restarts, until
the lk2nd menu appears. This must list the tablet:

```bash
fastboot devices
```

**4. Start the test system from memory.** Use `boot`, not `flash`.

```bash
fastboot boot images/gpu-test/gpu-test.img
```

After about 40 seconds the tablet accepts logins. Give Wi-Fi another half a minute,
because the next step downloads the firmware.

**5. Copy the test files to the tablet.** If `/tmp/gpu` is still there from an earlier
test, delete it first with `ssh user@172.16.42.1 rm -r /tmp/gpu`.

```bash
scp -r images/gpu-test/gpu user@172.16.42.1:/tmp/
```

**6. Add the firmware, load the driver and test the chip.** This takes about a minute.

```bash
ssh -t user@172.16.42.1 'sudo sh /tmp/gpu/check.sh; cat /tmp/gpu/log'
```

These lines must appear. `llvmpipe` instead of `FD305` would mean the processor is
drawing.

```text
renderer: FD305 | OpenGL ES 3.0 Mesa 26.3.2
fill: (255, 128, 0) CORRECT
turned crossfade: (128, 128, 0) (0, 128, 128) CORRECT
graphics errors: 0
```

`No memory protection without IOMMU` and `Couldn't initialize GPU devfreq` are expected.

**7. Restart the desktop on the chip.** The screen goes dark for a few seconds. The
script changes the desktop's start file, restarts the desktop, and puts the file back.
If no picture appears, it returns to the normal desktop.

```bash
ssh user@172.16.42.1 'sh /tmp/gpu/desk.sh'
```

`/dev/dri/renderD128` in the output shows that the desktop uses the chip.

**8. Watch the slideshow.** It starts together with the desktop and uses the chip by
itself. For the transitions, set `effects = "all"` or `"twelve"` in
`~/.config/photoframe-slideshow/config.toml` on the tablet, then close the slideshow and
start it again.

The results below come from `photo-slideshow-chip.py`, the first version for the chip. To
repeat them, put `EFFECTS="fade crossfade slide zoom"` in `~/.config/photoframe.conf` and
run this. It closes the normal slideshow and shows the speed of each effect after 45
seconds:

```bash
ssh user@172.16.42.1 'sh /tmp/gpu/chip.sh'
```

With `chip.sh gl` it plays the 12 chosen GL Transitions instead, each with its name.

## Going back

Restart the tablet. If it hangs, hold Power + Volume Down.

Two things may be left behind, and neither does anything in the normal system: the
test files (`rm -r /tmp/gpu`) and the small firmware package
(`sudo apk del firmware-qcom-adreno-a330`).

## Results

Pictures per second on the tablet, 1280x800, at 5 seconds per photo:

| Effect | All on the processor | Desktop on the chip | Slideshow on the chip too |
|---|---|---|---|
| fade | 3.3 to 3.5 | 12.5 to 12.9 | 38 (lowest 23) |
| crossfade | 2.2 to 2.9 | 11.6 to 12.5 | 34 (lowest 23) |
| slide | 3.2 to 3.6 | 12.5 | 36 (lowest 23) |
| zoom | 1.7 | 4.0 to 5.2 | 28 (lowest 20) |

The last column is the average of 52 or 53 runs of each effect. The first column was
measured with larger photos than the other two.

In that 16-minute check there were no crashes or graphics errors. Memory use did not
grow, and the temperature stayed at 46 to 48 °C. The longest pause within an effect was
0.2 seconds. The whole tablet was about 15% busy.

GL Transitions with the desktop and the slideshow on the chip, 2 seconds per effect:

| Effect | Pictures per second | Drawn at |
|---|---|---|
| PerlinDissolve | 32 to 33 | full size |
| PaperTear | 28 | full size |
| WaterDrop | 27 | full size |
| Snapshot | 26 | full size |
| PhotoDevelop | 25 | full size |
| BookFlip | 21 | full size |
| GoldenHour | 18 to 19 | 1/2 width and height |
| Gallery | 15 to 16 | 1/2 width and height |
| BokehDissolve | 24 | 1/4 width and height |
| FrostWipe | 14 to 15 | 1/6 width and height |
| InkBleed | 12 to 13 | 1/5 width and height |
| WatercolorDissolve | 9 | 1/6 width and height |

Drawn at full size, the last four in the list above reached only 0.5 to 2.4 pictures per
second.

The speed of all 501 effects is in [gl-transitions-benchmark.md](gl-transitions-benchmark.md).

The [photoframe-slideshow](https://github.com/readdeo91/photoframe-slideshow) repository
uses this to play 476 of them. Its list `photoframe/effects.tsv` says how small each one is
drawn. Every effect was run once on the tablet's screen for it.

With a VNC viewer connected, effects run at only about half to a third of these speeds,
because every picture is copied for the viewer.

Not tested: large real photos with the chip, running for days, and other graphics
programs.

## If something goes wrong

| What you see | Cause and solution |
|---|---|
| `failed to load a330_pm4.fw` | The firmware is missing. Check Wi-Fi and run step 6 again; no restart is needed. |
| `DNS: transient error` | Wi-Fi was not ready yet. The script tries again by itself. |
| `NOT the graphics chip: the processor is drawing` | The driver or firmware did not load. Read the lines above it in `/tmp/gpu/log`. |
| `gbm_bo_create failed: Invalid argument`, dark screen | The helper `gbmfix.so` was not loaded. |
| `No space left on device` from a graphics program, or `graphics error 0x505` from the slideshow | The 64 MB block is full. |
| `not test 2` | The normal system is running. Start again at step 3. |
| Tablet frozen or screen black | Hold Power + Volume Down. The normal system starts. |

## Making it permanent (not done)

This has not been tried. It would need at least:

- the changed device tree and the two memory options in the saved system, in a way that
  survives kernel upgrades
- `msm` loaded at start, before the desktop
- the helper and the desktop settings installed permanently, with an automatic return to
  the processor if the chip fails
- a decision about the missing memory protection. The real solution is IOMMU support for
  this chip in the kernel.
- a new look at the kernel: how `msm` starts without a screen, and whether it still
  accepts a reserved memory block, can change between versions

A driver for the LCD panel is not needed for any of this. It would let `msm` run the
screen too, but writing it risks a black screen while testing.

## Versions used

Linux 6.16.12 (`linux-postmarketos-qcom-msm8226` r4), Mesa 26.3.2, labwc 0.20.3, wlroots
0.20.2, `firmware-qcom-adreno-a330` 20260110-r1, lk2nd 23.1, postmarketOS v26.12.

What happened along the way, including the wrong turns, is in [log.md](log.md).
