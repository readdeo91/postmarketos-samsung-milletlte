"""Runs on the tablet as root, see docs/backlight.md. Lets the backlight chip follow Linux, steps through brightness
values, then puts the old mode and value back. Nothing is stored."""
import fcntl, glob, os, signal, sys, time
B, LOG = "/sys/class/backlight/lcd-backlight/brightness", "/tmp/backlight-test.log"
MODE, LINUX_BIT = 0x01, 0x05        # register 1: bits 2-1 = 10 follow register 0, bit 0 = on
bus = next(os.path.basename(p) for p in glob.glob("/sys/bus/i2c/devices/i2c-*") if "i2c-backlight" in os.path.realpath(p))
fd = os.open("/dev/" + bus, os.O_RDWR); fcntl.ioctl(fd, 0x0706, 0x2c)     # I2C_SLAVE_FORCE
def get(reg): os.write(fd, bytes([reg])); return os.read(fd, 1)[0]
def put(reg, value): os.write(fd, bytes([reg, value]))
def light(value): open(B, "w").write(str(value))
def note(*words):
    with open(LOG, "a") as f: print(*words, file=f)
def stop(*_): raise SystemExit(1)
for s in (signal.SIGTERM, signal.SIGHUP): signal.signal(s, stop)
open(LOG, "w").close(); os.chmod(LOG, 0o644)
old, mode = int(open(B).read()), get(MODE)
new = (mode & ~0x07) | LINUX_BIT
note(time.ctime(), "registers 0-3:", [hex(get(r)) for r in range(4)], "a0-a7:", [hex(get(r)) for r in range(0xa0, 0xa8)])
if mode != 0x80:
    note("unexpected mode", hex(mode)); print("Stopped: the chip is in an unexpected mode, nothing changed."); sys.exit(1)
turn = 0
try:
    while True:
        turn += 1
        print("\nWatch the tablet. It starts in 3 seconds and takes about 40.", flush=True); time.sleep(3)
        light(128); put(MODE, new); note("run", turn, "mode now", hex(get(MODE)))
        for n, v in enumerate((255, 128, 63, 30, 10, 3), 1):
            print(f"Step {n} of 6: brightness {v} of 255", flush=True); light(v); time.sleep(.3)
            note("step", n, "asked", v, "chip has", get(0), "mode", hex(get(MODE)), "status", hex(get(2))); time.sleep(3.7)
        print("Now a slow fade: up to 255, then down to 10.", flush=True)
        for v in [*range(10, 256, 7), *range(250, 9, -7)]: light(v); time.sleep(.1)
        put(MODE, mode); light(old); note("back", hex(get(MODE)), get(0)); note("finished")
        if input("Finished, everything is back as it was. Enter = repeat, q and Enter = stop: ").strip(): break
except (EOFError, KeyboardInterrupt): pass
finally:
    put(MODE, mode); light(old)
