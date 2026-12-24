#!/bin/sh
# Menu to change the tablet's screen brightness. Run it on the tablet: sh brightness-change.sh
# Without 90-backlight.rules it asks for the password, as only root may change the brightness.
# "d" keeps the current brightness for every start: it is saved in ~/.config/screen-brightness,
# and the desktop then runs this script with --startup. See docs/backlight.md in the repository.
dir=${BACKLIGHT:-/sys/class/backlight/lcd-backlight}
[ -r "$dir/brightness" ] || { echo "No brightness control found at $dir"; exit 1; }
max=$(cat "$dir/max_brightness")
saved=${XDG_CONFIG_HOME:-$HOME/.config}/screen-brightness
autostart=${XDG_CONFIG_HOME:-$HOME/.config}/autostart/screen-brightness.desktop
note=

percent() { echo $((($(cat "$dir/brightness") * 100 + max / 2) / max)); }

# The saved startup brightness in percent, or nothing
startup() {
	p=$(cat "$saved" 2>/dev/null)
	case $p in '' | *[!0-9]* | ????*) return 1 ;; esac
	[ "$p" -ge 1 ] && [ "$p" -le 100 ] && echo "$p"
}

save_startup() {
	mkdir -p "${autostart%/*}" && echo "$1" > "$saved.new" && mv "$saved.new" "$saved" &&
		cat > "$autostart" <<-ENTRY && sync && note="The tablet will start with $1%." || note="The startup brightness was not saved."
			[Desktop Entry]
			Type=Application
			Name=Screen brightness
			Exec=sh "$(readlink -f "$0")" --startup
			Terminal=false
		ENTRY
}

set_percent() {
	p=$1
	[ "$p" -gt 100 ] && p=100
	[ "$p" -lt 1 ] && p=1		# 0 would switch the picture off
	value=$(((p * max + 50) / 100))
	[ "$value" -lt 1 ] && value=1
	if [ -w "$dir/brightness" ]; then
		echo "$value" > "$dir/brightness"
	else
		echo "$value" | sudo tee "$dir/brightness" > /dev/null
	fi && note="Brightness set to $p%." || note="The brightness was not changed."
}

if [ "$1" = --startup ]; then
	p=$(startup) || exit 0
	[ -w "$dir/brightness" ] || { echo "brightness: no permission, see setup-screen.sh" >&2; exit 1; }
	set_percent "$p"
	exit
fi

# Before the fix from docs/backlight.md, the screen ignores the value
mode=$(od -An -tx1 /proc/device-tree/i2c-backlight/backlight@2c/dev-ctrl 2>/dev/null | tr -d ' ')
[ "$mode" = 80 ] && note="Restart the tablet first: until then the screen ignores changes."

while :; do
	now=$(percent)
	start=$(startup) && start=$start% || start="not set"
	bar=$(printf '%*s' $((now / 5)) '' | tr ' ' '#')
	[ -t 1 ] && clear
	cat <<MENU
  Screen brightness

  [$(printf '%-20s' "$bar")] $now%

  1) Night      5%      +) Brighter
  2) Low       20%      -) Darker
  3) Medium    50%
  4) High      75%      s) Set your own value
  5) Full     100%      d) Start the tablet with $now%
                        q) Quit

  Startup brightness: $start

  $note
MENU
	note=
	printf '  Your choice: '
	read -r choice || { echo; exit 0; }
	case $choice in
		1) set_percent 5 ;;
		2) set_percent 20 ;;
		3) set_percent 50 ;;
		4) set_percent 75 ;;
		5) set_percent 100 ;;
		+) set_percent $((now + 10)) ;;
		-) set_percent $((now - 10)) ;;
		s | S)
			printf '  Brightness in percent (1 to 100): '
			read -r wish || exit 0
			wish=${wish%\%}
			case $wish in
				'' | *[!0-9]* | ????*) note="Please enter a whole number from 1 to 100." ;;
				*) wish=${wish#0}; wish=${wish#0}; set_percent "${wish:-0}" ;;
			esac ;;
		d | D) save_startup "$now" ;;
		q | Q) exit 0 ;;
		'') ;;
		*) note="There is no choice \"$choice\"." ;;
	esac
done
