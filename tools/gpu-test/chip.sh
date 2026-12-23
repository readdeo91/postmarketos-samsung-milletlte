#!/bin/sh
# start the chip version of the slideshow, time its effects, leave it running
# Usage: sh chip.sh [EFFECTS], for example gl for all GL Transitions here, with names.
# Without it the effects from the settings are used.
grep -q photoframe.test=2 /proc/cmdline || { echo "not test 2"; exit; }
l=$(pgrep -x labwc); grep -q renderD128 /proc/$l/maps && echo "desktop on the chip" || { echo "desktop NOT on the chip"; exit; }
b=~/.local/bin; export XDG_RUNTIME_DIR=/run/photodesktop WAYLAND_DISPLAY=$(basename $(ls /run/photodesktop/wayland-? | head -1))
for p in $(pgrep -f "^/bin/sh $b/photo-slideshow"); do kill $p; done; pkill -f "^python3 .*photo-slideshow"; pkill -f "^python3 -m photoframe$"; pkill -f photoframe.viewer; sleep 1
set -a; for f in /etc/photoframe.conf ~/.config/photoframe.conf ~/.config/photoframe.env; do [ -r $f ] && . $f; done; set +a; export PHOTO_STATS=1 PYTHONDONTWRITEBYTECODE=1
[ -n "$1" ] && export EFFECTS="$1" EFFECT_NAME=yes TRANSITION=2
setsid nohup sh -c 'while python3 /tmp/gpu/photo-slideshow-chip.py; [ $? = 11 ]; do :; done' > /tmp/gpu/chip.log 2>&1 </dev/null & sleep 5
v=$(pgrep -f "^python3 /tmp/gpu/photo-slideshow-chip.py"); [ -n "$v" ] || { echo "did not start"; cat /tmp/gpu/chip.log; exit; }
k() { awk '{print $14+$15}' /proc/$1/stat; }; a=$(k $l); c=$(k $v); head -1 /proc/stat > /tmp/gpu/s1; sleep 40
echo "processor time over 40 s: desktop $(( ($(k $l)-a) ))/100 s, slideshow $(( ($(k $v)-c) ))/100 s"; head -1 /proc/stat | cat /tmp/gpu/s1 - | awk '{for(i=2;i<=9;i++)x[NR,i]=$i} END{for(i=2;i<=9;i++)t+=x[2,i]-x[1,i]; printf "whole tablet busy: %.0f%%\n",100*(1-(x[2,5]-x[1,5]+x[2,6]-x[1,6])/t)}'
tail -40 /tmp/gpu/chip.log; cat /sys/class/thermal/thermal_zone*/temp 2>/dev/null | head -2 | tr '\n' ' '; free -m | sed -n 2p; grim -t jpeg /tmp/gpu/shot.jpg; echo "screenshot $?"; pgrep -x labwc
