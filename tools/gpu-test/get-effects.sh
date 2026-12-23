#!/bin/sh
# Runs on the PC: fetches effects from GL Transitions for the graphics chip slideshow
# into images/gpu-test/gpu/effects, always the version that was tested here.
# Any other name from https://gl-transitions.com can be added to this list.
names="PhotoDevelop Snapshot WaterDrop PaperTear PerlinDissolve BookFlip Gallery
	WatercolorDissolve GoldenHour BokehDissolve InkBleed FrostWipe"
cd "$(dirname "$0")/../.." || exit 1
version=938f483816ad85bfb93d5ea20201e9be211f3d07
to=images/gpu-test/gpu/effects
[ -e "$to" ] && { echo "$to is already there"; exit 0; }
get=$(mktemp -d) && git -C "$get" init -q &&
	git -C "$get" fetch -q --depth 1 https://github.com/gl-transitions/gl-transitions.git $version &&
	git -C "$get" checkout -q FETCH_HEAD && mkdir -p "$to" &&
	for name in $names; do cp "$get/transitions/$name.glsl" "$to/" || exit 1; done &&
	cp "$get/LICENSE" "$to/" || { echo "the download failed"; exit 1; }
rm -rf "$get"
echo "$(ls "$to" | grep -c glsl) effects are in $to"
