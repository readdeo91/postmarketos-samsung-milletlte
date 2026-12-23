# Graphics chip test files

Experimental, and not used by the normal setup. The full guide is
[docs/gpu.md](../../docs/gpu.md).

| File | Runs on | Purpose |
|---|---|---|
| `build.sh` | PC | builds everything below into `images/gpu-test/` |
| `enable-gpu.patch` | PC | the two changed lines in the device tree |
| `gbmfix.c` | PC | helper that makes the desktop take its screen buffers from the chip |
| `check.sh` | tablet, as root | adds the firmware, loads the driver, runs `draw.py` |
| `draw.py` | tablet | draws in memory with the chip and checks the pixels |
| `desk.sh` | tablet | restarts the desktop on the chip, once, and times it with `comp.py` |
| `chip.sh` | tablet | starts `photo-slideshow-chip.py`, the first version for the chip, and times its effects |
| `photo-slideshow-chip.py` | tablet | the slideshow, drawing on the chip |
| `get-effects.sh` | PC | downloads 12 effects from GL Transitions |
| `gltransitions.py` | tablet | prepares those effects for the slideshow |
| `measure-effects.py` | tablet | tries effects in memory and measures their speed |
| `eff.sh` | tablet | times the effects of the old slideshow, drawn by the processor, for comparison |
