#!/bin/sh
# time each effect in the real slideshow
b=~/.local/bin; export XDG_RUNTIME_DIR=/run/photodesktop WAYLAND_DISPLAY=$(basename $(ls /run/photodesktop/wayland-? | head -1))
for p in $(pgrep -f "^/bin/sh $b/photo-slideshow"); do kill $p; done; pkill -f "^python3 $b/photo-slideshow.py"; pkill -f "^python3 -m photoframe$"; pkill -f photoframe.viewer; sleep 1
[ -x $b/photo-slideshow ] || { echo "copy photo-slideshow and *.py from tools/desktop to $b first"; exit; }
PHOTO_STATS=1 setsid nohup $b/photo-slideshow > /tmp/gpu/eff.log 2>&1 </dev/null & sleep 4
k() { awk '{print $14+$15}' /proc/$1/stat; }; l=$(pgrep -x labwc); v=$(pgrep -f "^python3 $b/photo-slideshow.py"); a=$(k $l); c=$(k $v); head -1 /proc/stat > /tmp/gpu/s1; sleep 42
echo "processor time over 42 s: desktop $(( ($(k $l)-a) ))/100 s, slideshow $(( ($(k $v)-c) ))/100 s"; head -1 /proc/stat | cat /tmp/gpu/s1 - | awk '{for(i=2;i<=9;i++)x[NR,i]=$i} END{for(i=2;i<=9;i++)t+=x[2,i]-x[1,i]; printf "whole tablet busy: %.0f%%\n",100*(1-(x[2,5]-x[1,5]+x[2,6]-x[1,6])/t)}'
grep -v load /tmp/gpu/eff.log | sort; cat /sys/class/thermal/thermal_zone*/temp 2>/dev/null | head -2 | tr '\n' ' '; free -m | sed -n 2p
