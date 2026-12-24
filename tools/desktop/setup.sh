#!/bin/sh
# Runs on the tablet as root: charging and SD card fix, Wi-Fi, desktop, VNC, restart.
# Usage: sudo sh setup.sh "Wi-Fi name" [keyboard layout]     (safe to run again)
# Without a layout, the one already set is kept, or "us" the first time.
cd "$(dirname "$0")" || exit 1
die() { echo "STOPPED: $1. The tablet was not restarted."; exit 1; }
put() { install -D -m "$1" -o "$2" -g "$2" "$3" "$4" || die "could not write $4"; }
name=qcom-msm8926-samsung-milletlte.dtb
H=/home/user

echo "1/5 Charging and SD card fix, picture rotation"
sha256sum -c dtb.sha256 || die "damaged file"
[ -e /boot/$name.old ] || cp /boot/$name /boot/$name.old || die "no backup possible"
cp $name /usr/share/dtb/$name && cp $name /boot/$name.new && sync &&
	mv /boot/$name.new /boot/$name && sync || die "could not write /boot"
cmp $name /boot/$name || die "boot file differs"
sed -i 's/^ROTATE=.*/ROTATE=90/' /etc/photoframe.conf

echo "2/5 Wi-Fi '$1'"
tries=0
until nmcli -g GENERAL.STATE device show wlan0 | grep -q '^100'; do
	tries=$((tries + 1))
	[ $tries -gt 3 ] && die "Wi-Fi did not connect"
	echo "Enter the WI-FI password when asked."
	nmcli --ask device wifi connect "$1"
	sleep 2
done
ip -4 -br addr show wlan0

echo "3/5 Downloading and installing the desktop"
tries=0
until apk update && apk add labwc wayvnc seatd seatd-openrc xfce4 xfce4-terminal thunar \
	mousepad ristretto adwaita-icon-theme font-dejavu wlr-randr grim xwayland \
	dbus-x11 gtk+3.0 htop fastfetch py3-gobject3 py3-cairo py3-pillow libheif-tools; do
	tries=$((tries + 1))
	[ $tries -ge 3 ] && die "the download failed"
	sleep 5
done

echo "4/5 Settings"
getent group seat >/dev/null || addgroup -S seat
addgroup user seat
for d in .local .local/bin .config .config/xfce4 .config/xfce4/labwc \
	.config/xfce4/xfconf .config/xfce4/xfconf/xfce-perchannel-xml; do
	install -d -o user -g user "$H/$d"
done
for f in photodesktop-session photodesktop-start; do
	put 755 user $f $H/.local/bin/$f
done
su user -c 'HOME=/home/user sh ./install-slideshow.sh' || die "the slideshow was not installed"
sh ./setup-card.sh || die "SD card support was not installed"
sh ./setup-screen.sh || die "the screen switch was not installed"
put 755 user screen.sh $H/screen.sh
put 755 user brightness-change.sh $H/brightness-change.sh
put 644 user xfce4-power-manager.xml $H/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-power-manager.xml
# The power button switches the screen off and on. The mouse pointer hides when the
# slideshow opens; moving the mouse shows it again
sed -e 's|^  </keyboard>|    <keybind key="XF86PowerOff"><action name="Execute" command="/home/user/screen.sh toggle"/></keybind>\n&|' \
	-e 's|^</labwc_config>|  <windowRules>\n    <windowRule title="Photo slideshow"><action name="HideCursor"/></windowRule>\n  </windowRules>\n&|' \
	/usr/share/xfce4/labwc/labwc-rc.xml > rc.xml
put 644 user rc.xml $H/.config/xfce4/labwc/rc.xml
layout=${2:-$(sed -n 's/^XKB_DEFAULT_LAYOUT=//p' $H/.config/xfce4/labwc/environment 2>/dev/null)}
sed "s/^XKB_DEFAULT_LAYOUT=.*/XKB_DEFAULT_LAYOUT=${layout:-us}/" /usr/share/xfce4/labwc/labwc-environment > environment
put 644 user environment $H/.config/xfce4/labwc/environment
put 644 root logind-frame.conf /etc/elogind/logind.conf.d/photoframe.conf
put 755 root photodesktop.initd /etc/init.d/photodesktop

put 600 root sshd-vnc.conf /etc/ssh/sshd_config.d/10-photoframe-vnc.conf
# The program is called sshd.pam when built with PAM, as on postmarketOS
sshd=$(command -v sshd.pam || command -v sshd) || die "no SSH server program found"
if ! "$sshd" -t; then
	rm /etc/ssh/sshd_config.d/10-photoframe-vnc.conf
	die "the SSH setting was refused and has been removed"
fi
rc-update add seatd default && rc-update add photodesktop default || die "could not enable the desktop"
rc-update del photoframe default
sh ./enable-desktop.sh || exit 1

echo "5/5 Done. Restarting in 5 seconds."
sync
sleep 5
reboot
