#!/bin/sh
# Runs on the tablet as root. Every step is logged, so a freeze shows where it happened.
cd /tmp/gpu; exec > log 2>&1; chmod 644 log
step() { echo "== $*"; sync; }
step "test system: $(grep -o 'photoframe.test=.' /proc/cmdline)"
grep -q photoframe.test=2 /proc/cmdline || { echo "not test 2, stopping"; echo FINISHED; exit; }
step "firmware"; i=0; until apk add firmware-qcom-adreno-a330; do i=$((i + 1)); [ $i -ge 6 ] && { echo 'no firmware'; echo FINISHED; exit; }; sleep 5; done; find /lib/firmware /usr/lib/firmware -name 'a3*' 2>/dev/null | sort -u
step "before: $(ls /dev/dri | tr '\n' ' ') $(grep Cma /proc/meminfo | tr -s ' ' | tr '\n' ' ')"
n=$(dmesg | wc -l)
step "loading the driver"; timeout 30 modprobe msm; echo "modprobe: $?"; sleep 2
dmesg | tail -n +$((n + 1)) | tail -50
step "after: $(ls /dev/dri | tr '\n' ' ')"; lsmod | grep -E '^(msm|gpu_sched|ocmem)'
node=$(ls /dev/dri/renderD* 2>/dev/null | head -1)
[ -n "$node" ] || { echo "no graphics chip device"; echo FINISHED; exit; }
n=$(dmesg | wc -l)
step "drawing test"; PYTHONDONTWRITEBYTECODE=1 timeout 60 python3 draw.py $node; echo "result: $?"
step "kernel messages"; dmesg | tail -n +$((n + 1)) | tail -40
cat /sys/class/devfreq/*gpu*/cur_freq 2>/dev/null
echo FINISHED
