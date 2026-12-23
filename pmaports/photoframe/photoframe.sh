#!/bin/sh
# Full-screen photo slideshow straight on the display (no desktop, no touch).
PHOTO_DIR=/srv/photos
INTERVAL=20
ROTATE=0
BATCH=200
[ -r /etc/photoframe.conf ] && . /etc/photoframe.conf

list=/run/photoframe.m3u
while :; do
	# Rescan every pass so new photos appear without a restart
	find "$PHOTO_DIR" -type f ! -name '.*' \( -iname '*.jpg' -o -iname '*.jpeg' \
		-o -iname '*.png' -o -iname '*.webp' \) 2>/dev/null | shuf -n "$BATCH" > "$list"
	if [ ! -s "$list" ]; then
		sleep 5
		continue
	fi
	mpv --no-config --vo=drm --no-audio --no-osc --osd-level=0 --really-quiet \
		--no-input-terminal --hwdec=no --image-display-duration="$INTERVAL" \
		--video-rotate="$ROTATE" --playlist="$list" || sleep 5
done
