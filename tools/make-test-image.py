#!/usr/bin/env python3
"""Makes an image that lk2nd can start once with `fastboot boot`, without writing it.

Usage: make-test-image.py BOOT_FOLDER DTB OUTPUT [extra kernel options...]
BOOT_FOLDER is a copy of the tablet's /boot (vmlinuz, initramfs, extlinux/).
lk2nd ignores the addresses in the header on this chip and uses its own:
kernel 0x00008000, device tree 0x01e00000, initramfs 0x02000000.
"""
import re
import struct
import sys
from pathlib import Path

PAGE = 2048
boot, dtb, output = map(Path, sys.argv[1:4])
kernel = (boot / "vmlinuz").read_bytes()
start, end = struct.unpack_from("<2I", kernel, 0x28)
assert struct.unpack_from("<I", kernel, 0x24)[0] == 0x016F2818, "not an ARM kernel"
assert end - start == len(kernel), "the kernel already has something attached"
tree = dtb.read_bytes()
assert tree[:4] == b"\xd0\x0d\xfe\xed" and struct.unpack_from(">I", tree, 4)[0] == len(tree), "bad device tree"
kernel += tree
initramfs = (boot / "initramfs").read_bytes()
assert 0x02000000 + len(initramfs) < 0x03000000, "initramfs too large"
options = re.search(r"^\s*append (.*)$", (boot / "extlinux/extlinux.conf").read_text(), re.M)[1]
options = " ".join([options.strip(), *sys.argv[4:]]).encode()
assert len(options) < 512, "too many kernel options"
header = struct.pack("<8s10I16s512s32s", b"ANDROID!", len(kernel), 0x8000, len(initramfs),
                     0x02000000, 0, 0, 0x01E00000, PAGE, 0, 0, b"", options, b"")
image = b"".join(part + b"\0" * (-len(part) % PAGE) for part in (header, kernel, initramfs))
output.write_bytes(image)
print(f"{output}: {len(image)} bytes\n  {options.decode()}")
