#!/bin/sh
# Opens a shared SSH connection to the tablet and keeps asking until it works.
# With an SSH key on the tablet it does not ask for the password.
# Usage: sh tools/tablet-login.sh [address]
cd "$(dirname "$0")/.." || exit 1
n=0
until ssh -fN -o ControlMaster=yes -o ControlPath=work/tablet2.sock -o ControlPersist=8h \
	-o ServerAliveInterval=30 -o UserKnownHostsFile=work/known_hosts \
	"user@${1:-172.16.42.1}"; do
	n=$((n + 1))
	[ $n -ge 20 ] && exit 1
	echo "Not logged in yet. Asking again for the TABLET password."
	sleep 1
done
echo "Logged in. Nothing more to do here."
