#!/bin/sh
# Runs on the tablet as root. Refreshes OpenRC's saved list of services, which
# misses new ones when the clock was wrong (1970) while they were installed.
# With "start", also starts the desktop straight away.
touch /etc/init.d/seatd /etc/init.d/photodesktop
rc-update -u
for s in seatd photodesktop; do
	grep -q "'$s'" /run/openrc/deptree || { echo "STOPPED: $s is still not in the service list."; exit 1; }
done
mkdir -p /var/cache/rc && cp /run/openrc/deptree /var/cache/rc/deptree
echo "Service list refreshed."
[ "$1" = start ] || exit 0
rc-service seatd start && rc-service photodesktop start || { echo "STOPPED: the desktop service did not start."; exit 1; }
sleep 8
rc-service photodesktop status
echo "Finished. You can leave this tab."
