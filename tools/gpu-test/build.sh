#!/bin/sh
# Runs on the PC: builds the graphics chip test. Nothing else calls this script, and it
# changes nothing on the tablet. See docs/gpu.md.
# Usage: sh tools/gpu-test/build.sh BOOT_FOLDER     (a copy of the tablet's /boot)
# Needs dtc, patch, python3, clang and lld.
[ -e "$1/vmlinuz" ] || { echo "Usage: sh $0 BOOT_FOLDER (a copy of the tablet's /boot)"; exit 1; }
boot=$(cd "$1" && pwd) || exit 1
cd "$(dirname "$0")/../.." || exit 1
name=qcom-msm8926-samsung-milletlte out=images/gpu-test
mkdir -p $out || exit 1
# Hardware description with the graphics chip switched on
cp pmaports/device-samsung-milletlte/$name.dts $out/$name-gpu.dts &&
	patch -s $out/$name-gpu.dts tools/gpu-test/enable-gpu.patch &&
	dtc -q -I dts -O dtb -o $out/$name-gpu.dtb $out/$name-gpu.dts || exit 1
# Helper that makes the desktop take its screen buffers from the chip
clang --target=armv7-linux-musleabihf -mfloat-abi=hard -mfpu=vfpv3 -O2 -fPIC -shared \
	-nostdlib -fuse-ld=lld -Wl,-soname,gbmfix.so -Wl,--allow-shlib-undefined \
	-Wno-incompatible-library-redeclaration -o $out/gbmfix.so tools/gpu-test/gbmfix.c || exit 1
# System that starts from memory
python3 tools/make-test-image.py "$boot" $out/$name-gpu.dtb $out/gpu-test.img \
	photoframe.test=2 cma=128M msm.vram=64m || exit 1
# Everything the tablet needs in /tmp/gpu
mkdir -p $out/gpu && cp $out/gbmfix.so tools/gpu-test/*.sh tools/gpu-test/*.py \
	tools/desktop/weather.py tools/desktop/deskclock.py tools/desktop/departures.py $out/gpu/ &&
	rm $out/gpu/build.sh $out/gpu/get-effects.sh && echo "Ready: $out/gpu-test.img and the folder $out/gpu"
