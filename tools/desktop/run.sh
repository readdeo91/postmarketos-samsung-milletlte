#!/bin/sh
# Asks for the tablet password again if sudo gives up waiting, then runs setup.
n=0
until sudo -v; do
	n=$((n + 1))
	[ $n -ge 20 ] && exit 1
	echo "Still waiting for the TABLET password."
done
[ "$1" = --start ] && exec sudo sh "$(dirname "$0")/enable-desktop.sh" start
exec sudo sh "$(dirname "$0")/setup.sh" "$@"
