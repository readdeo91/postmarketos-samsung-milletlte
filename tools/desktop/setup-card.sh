#!/bin/sh
# Runs on the tablet as root: opens an SD card named PHOTOS by itself, read-only, at
# /media/photo-card. Safe to run again.
cd "$(dirname "$0")" || exit 1
install -D -m 755 photo-card /usr/local/bin/photo-card &&
	install -D -m 644 90-photo-card.rules /etc/udev/rules.d/90-photo-card.rules &&
	mkdir -p /media/photo-card || { echo "STOPPED: the card support was not installed."; exit 1; }
udevadm control --reload
udevadm trigger --action=add --subsystem-match=block --property-match=ID_FS_LABEL=PHOTOS
udevadm settle
grep " /media/photo-card " /proc/mounts || echo "No card named PHOTOS is in the slot now."
