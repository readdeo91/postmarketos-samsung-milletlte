#!/bin/sh
# As the normal user: restart the desktop on the graphics chip, only in test 2
grep -q photoframe.test=2 /proc/cmdline || { echo "not test 2"; exit; }
b=~/.local/bin; cd /tmp/gpu; cp -p $b/photodesktop-session session.orig
sed -e 's|^export WLR_RENDERER=pixman|export WLR_RENDERER=gles2 WLR_DRM_DEVICES=/dev/dri/card0 WLR_RENDER_DRM_DEVICE=/dev/dri/renderD128 LD_PRELOAD=/tmp/gpu/gbmfix.so|' -e '/LIBGL_ALWAYS_SOFTWARE/d' session.orig > session.gpu
diff session.orig session.gpu; l=$(wc -l < /var/log/photodesktop.log); old=$(pgrep -x labwc)
cp session.gpu $b/.s && chmod 755 $b/.s && mv $b/.s $b/photodesktop-session; kill $old
i=0; until new=$(pgrep -x labwc) && [ "$new" != "$old" ] && pgrep -f "^python3 $b/photo-slideshow.py" >/dev/null; do i=$((i+1)); [ $i -gt 30 ] && break; sleep 1; done
cp -p session.orig $b/.s && mv $b/.s $b/photodesktop-session; cmp session.orig $b/photodesktop-session && echo "saved settings restored"
echo "desktop: old $old, new $(pgrep -x labwc), after $i s"; sleep 4
grep -E "renderD|msm_dri|libgallium" /proc/$(pgrep -x labwc)/maps | awk '{print $6}' | sort -u
tail -n +$((l+1)) /var/log/photodesktop.log | grep -vE "libxfce4windowing|power state" | cut -c1-170 | head -30
export XDG_RUNTIME_DIR=/run/photodesktop WAYLAND_DISPLAY=$(basename $(ls /run/photodesktop/wayland-? | head -1)) PYTHONDONTWRITEBYTECODE=1
timeout 5 grim -t jpeg shot.jpg; echo "screenshot: $?"
# No picture: go back to the normal desktop at once
wlr-randr 2>/dev/null | grep -q current || { echo "NO OUTPUT, going back"; kill $(pgrep -x labwc); sleep 8; wlr-randr | grep current; exit; }
for a in full part; do timeout 12 python3 comp.py $a $(pgrep -x labwc); done
