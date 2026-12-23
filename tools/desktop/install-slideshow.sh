#!/bin/sh
# Runs on the tablet as the normal user. Installs the slideshow from
# https://github.com/readdeo91/photoframe-slideshow, with an icon on the desktop, and
# starts it with the desktop. Run it again to update. Your settings are kept.
cd "$(dirname "$0")" || exit 1
[ "$(id -u)" != 0 ] || { echo "Run this as the normal user, without sudo."; exit 1; }
app=$HOME/.local/share/photoframe-slideshow
settings=$HOME/.config/photoframe-slideshow
mkdir -p "$HOME/.local/share" "$settings" "$HOME/.config/autostart" "$HOME/Desktop" "$HOME/photo-input"
new=$(mktemp -d "$app.XXXXXX") || exit 1
trap 'rm -rf "$new"' EXIT

wget -qO- https://github.com/readdeo91/photoframe-slideshow/archive/refs/heads/main.tar.gz |
	tar -xzf - -C "$new" --strip-components=1
[ -x "$new/photoframe-slideshow" ] && [ -e "$new/photoframe/viewer.py" ] ||
	{ echo "The slideshow could not be downloaded."; exit 1; }
"$new/get-effects.sh" >/dev/null || echo "Going on without them. Run $app/get-effects.sh later."
chmod 755 "$new"
rm -rf "$app.old"
[ ! -e "$app" ] || mv "$app" "$app.old" || exit 1
mv "$new" "$app" || { mv "$app.old" "$app"; exit 1; }
rm -rf "$app.old"

[ -e "$settings/config.toml" ] || cp photoframe-config.toml "$settings/config.toml" || exit 1
for f in "$HOME/Desktop/photo-frame.desktop" "$HOME/.config/autostart/photo-frame.desktop"; do
	cat > "$f" <<END || exit 1
[Desktop Entry]
Type=Application
Name=Photo frame
Comment=Show your photos full screen
Exec=$app/photoframe-slideshow
Icon=image-x-generic
Terminal=false
Categories=Graphics;
END
	chmod 755 "$f"
done
# The slideshow that this repository installed before
if [ -e "$HOME/.config/photoframe.env" ] && [ ! -e "$settings/.env" ]; then
	cp -p "$HOME/.config/photoframe.env" "$settings/.env"
fi
rm -f "$HOME/.config/autostart/photo-slideshow.desktop" "$HOME/Desktop/photo-slideshow.desktop"
echo "The slideshow is installed. Its settings are in $settings/config.toml"
