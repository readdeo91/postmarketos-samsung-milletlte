#!/bin/sh
# Switches the tablet's screen light off and on: sh screen.sh off | on | toggle
# The power button runs "toggle" (set up in labwc's rc.xml by setup.sh).
# The slideshow keeps running in the dark. Switching on brings the brightness back.
# Uses brightness 0, because the driver ignores the usual switch (bl_power).
# Needs 90-backlight.rules (setup-screen.sh), otherwise it asks for the password.
light=${BACKLIGHT:-/sys/class/backlight/lcd-backlight}/brightness
saved=${SAVED:-$HOME/.cache/screen-brightness}
now=$(cat "$light") || exit 1
want=$1
[ "$want" = toggle ] && { [ "$now" -gt 0 ] && want=off || want=on; }
case $want in
	off)
		value=0
		[ "$now" -gt 0 ] && mkdir -p "${saved%/*}" && echo "$now" > "$saved" ;;
	on)
		[ "$now" -gt 0 ] && { echo "The screen is on already."; exit 0; }
		value=$(cat "$saved" 2>/dev/null)
		[ "$value" -gt 0 ] 2>/dev/null || value=128 ;;
	*) echo "Usage: $0 off | on | toggle"; exit 1 ;;
esac
if [ -w "$light" ]; then echo "$value" > "$light"; else echo "$value" | sudo tee "$light" > /dev/null; fi &&
	echo "The screen is $want." || { echo "The screen could not be switched $want."; exit 1; }
