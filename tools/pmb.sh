#!/bin/sh
# Runs pmbootstrap with this project's settings and a patched private copy
# (see tools/pmbootstrap-*.patch). The system install is not changed.
cd "$(dirname "$(readlink -f "$0")")/.." || exit 1
if [ ! -f work/pmbootstrap.cfg ]; then
	mkdir -p work
	# Work folder format of pmbootstrap 3.13.0, normally written by "init"
	[ -f work/version ] || echo 9 > work/version
	sed "s|@PROJECT@|$PWD|" tools/pmbootstrap.cfg.example > work/pmbootstrap.cfg
fi
if [ ! -d work/pmb-patched/pmb ]; then
	mkdir -p work/pmb-patched
	cp -r "$(python3 -c 'import pmb,os;print(os.path.dirname(pmb.__file__))')" work/pmb-patched/pmb
	for p in tools/pmbootstrap-*.patch; do
		patch -d work/pmb-patched -p1 < "$p" || exit 1
	done
fi
PYTHONPATH="$PWD/work/pmb-patched" exec pmbootstrap -c work/pmbootstrap.cfg -w work "$@"
