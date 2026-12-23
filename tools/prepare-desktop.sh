#!/bin/sh
# Compiles the hardware description into tools/desktop, ready to copy to the
# tablet. Needs dtc (the device tree compiler).
cd "$(dirname "$0")/.." || exit 1
name=qcom-msm8926-samsung-milletlte
dtc -q -I dts -O dtb -o "tools/desktop/$name.dtb" \
	"pmaports/device-samsung-milletlte/$name.dts" || exit 1
cd tools/desktop && sha256sum "$name.dtb" > dtb.sha256 && echo "tools/desktop is ready."
