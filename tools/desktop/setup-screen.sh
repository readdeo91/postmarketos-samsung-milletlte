#!/bin/sh
# Runs on the tablet as root: lets the user "user" control the screen light without a
# password. Safe to run again. To undo it, delete the rule and restart.
cd "$(dirname "$0")" || exit 1
install -D -m 644 90-backlight.rules /etc/udev/rules.d/90-backlight.rules || exit 1
udevadm control --reload && udevadm trigger --action=change --subsystem-match=backlight && udevadm settle
ls -la /sys/class/backlight/lcd-backlight/brightness
