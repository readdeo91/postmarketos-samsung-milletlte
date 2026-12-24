# Screen brightness

**Problem:** Linux offers a brightness control, `/sys/class/backlight/lcd-backlight`. It
accepts every value, but the screen does not get brighter or darker.

**Solution:** set the backlight chip to follow Linux: `dev-ctrl` `0x85` instead of `0x80`.

**State (2026-12-24):** confirmed on the tablet by switching the chip while the system ran.
The change is now in the hardware description and installed on the tablet. After a normal
restart the chip was in the new mode, with 128 as the brightness.

## Why it did not work

The tablet has an LP8556 backlight chip. It can take its brightness from two places:

- a dimming signal on a wire, which comes from the screen panel
- a number that Linux writes into the chip's register 0

Register 1 (`dev-ctrl` in the hardware description) decides which one counts:

| Bits | Meaning | `0x80` (before) | `0x85` (solution) |
|---|---|---|---|
| 7 | keep the chip's settings when it wakes from low power | 1 | 1 |
| 2-1 | brightness source: `00` = signal, `10` = register 0 | `00` | `10` |
| 0 | backlight on, only used with register 0 as the source | 0 | 1 |

With `0x80` the chip listens only to the signal. Linux still writes register 0, without an
error, and the chip ignores it.

Samsung's Android set the brightness through the panel: its hardware description says
`bl_ctrl_dcs`, which means by commands to the panel. This system uses the picture the
bootloader set up (`simpledrm`) and cannot send such commands. The signal therefore most
likely stays as the bootloader left it.

The value `0x80` comes from the Wi-Fi model's description, which this port is based on.

## How it was found

1. Values from 3 to 255 were written to the brightness control. All were accepted, and the
   screen did not change.
2. The Linux driver reported `register based`: it writes the brightness into the chip.
   Comparing `0x80` with the driver's definitions showed that the chip was set to the signal.
3. Register 1 was set to `0x85` in the running system. The chip took the values 255, 128,
   63, 30, 10 and 3, and the owner saw the screen dim. Then the old mode was put back.

## Try it without changing anything permanently

[`tools/backlight-test.py`](../tools/backlight-test.py) switches the mode, steps through the
brightness, fades up and down, and puts everything back. A restart also restores the old
state.

```bash
scp tools/backlight-test.py user@TABLET-IP:/tmp/
```

```bash
ssh -t user@TABLET-IP 'sudo python3 -I /tmp/backlight-test.py'
```

It writes directly to the chip at address `0x2c`. Use it only on this tablet.
It stops if the chip is not in the mode `0x80`, so also on a system that already has the
solution.

## The permanent change

In the hardware description, under `backlight@2c`:

```dts
dev-ctrl = /bits/ 8 <0x85>;
init-brt = /bits/ 8 <0x80>;
```

- `init-brt` is the brightness at startup, from 0 to 255. It was `0x3f` (63), which had no
  visible effect with the old mode. The owner chose 128 (`0x80`) as the new start value.
- The change is in `pmaports/device-samsung-milletlte/qcom-msm8926-samsung-milletlte.dts`,
  `kernel/0001-ARM-dts-qcom-add-samsung-milletlte.patch` and `tools/generate-port.py`.
- `setup.sh` installs it. On the owner's tablet only this file was replaced, and the one
  before it is kept as `/boot/qcom-msm8926-samsung-milletlte.dtb.before-brightness`.

## Changing the brightness

[`brightness-change.sh`](../tools/desktop/brightness-change.sh) is a menu with fixed steps,
brighter, darker and a value of your own. Copy it to the tablet once:

```bash
scp tools/desktop/brightness-change.sh user@TABLET-IP:
```

Then start it. It asks for the tablet password at the first change, unless the rule from
[Without a password](#without-a-password) is installed:

```bash
ssh -t user@TABLET-IP ./brightness-change.sh
```

- It needs the solution above. With the old mode it says so, and the screen does not change.
- The lowest value is 1%, so the picture cannot be switched off by mistake.
- `d` keeps the current brightness for every start. It is saved as a percentage in
  `~/.config/screen-brightness`, and an entry in `~/.config/autostart` sets it when the desktop
  starts. This needs the rule from [Without a password](#without-a-password).
- To forget the saved value, delete `~/.config/screen-brightness`.
- Until the desktop starts, `init-brt` counts (50%). Without a saved value, OpenRC's
  `backlight` service may also bring back the brightness from the last shutdown. It did not do
  so in the one restart that was checked.

Without the menu, this does the same (0 to 255, only root may write it):

```bash
echo 100 | sudo tee /sys/class/backlight/lcd-backlight/brightness
```

## Switching the screen off and on

[`screen.sh`](../tools/desktop/screen.sh) switches the light off, while the slideshow keeps
running, and brings the old brightness back. Copy it to the tablet like the menu, then:

```bash
ssh user@TABLET-IP ./screen.sh off
```

```bash
ssh user@TABLET-IP ./screen.sh on
```

It sets the brightness to 0. The usual switch, `bl_power`, has no effect here, because the
`lp855x` driver does not look at it. A restart also switches the screen on.

**The power button does the same:** one press switches the light off, the next one on. The
window manager (labwc) gets the button and runs `screen.sh toggle`. The line for it is in
`~/.config/xfce4/labwc/rc.xml`, and `setup.sh` writes it. The system itself ignores the
button (`HandlePowerKey=ignore`, already set by postmarketOS), so a press does not shut the
tablet down.

The system saves the brightness when it shuts down. If the screen was off then, it would stay
dark at the next start. That is why `photodesktop-start` runs `screen.sh on` each time.

## Without a password

`setup-screen.sh` installs a udev rule that lets the user `user` change the brightness. The
menu and `screen.sh` then work without the tablet password, also from a script. Copy it and
`90-backlight.rules` from `tools/desktop` to the tablet and run it once:

```bash
ssh -t user@TABLET-IP 'sudo sh setup-screen.sh'
```

`setup.sh` does all of this on a new tablet. To undo it, delete
`/etc/udev/rules.d/90-backlight.rules` and restart.

## Light sensor

**It does not respond, so automatic brightness is not possible on this tablet.** Samsung's
hardware description of the SM-T335 lists a TMD3782 light and proximity sensor, and the
Android system that was on the tablet offered a light sensor. Still, nothing answered:

| Test | Result |
|---|---|
| Installed system, wires driven directly, supplies `l19` and `lvs1` on | no answer |
| The same with the switch `taos,en` on, then off | no answer |
| System started from memory, on the proper bus, with `l15` on as well | no answer at any address |
| The sensor's address tried 320 times, with the switch on and off | refused every time |
| The last two again, after the owner had unplugged and reconnected the sensor's cable | no answer |
| All 128 addresses on the sensor's bus, reading and writing | no answer |
| All usual addresses on the other buses | only the known chips: motion sensor, charger, USB switch, backlight |

The bus itself worked: it reported "no answer" each time, not an error on the wires. The
sensor may be broken, not connected properly, or not fitted. The tests cannot tell which.

Samsung's entry, for trying it on another SM-T335:

- address `0x39` on the bus `i2c@f9923000` (GPIO 2 and 3), interrupt GPIO 65
- supplies `l19`, `lvs1` and `l15`
- the switch `taos,en`: pin 3 of the power chip (PM8226), supply 3. The driver does not use it
  on this family of tablets.
- The [driver LineageOS publishes](https://github.com/LineageOS/android_kernel_samsung_msm8226/blob/lineage-18.1/drivers/sensors/taos_tmd3782.c)
  switches on `l19` at 2.85 V, `l15` at 2.8 V and `lvs1`, waits 30 ms and reads register
  `0x12`. The test had the same three supplies on, with `l15` at 3.3 V, Samsung's start value.
- The touch layer's bus could not be searched, as it is switched off.
- The interrupt pin read low even with a pull-up. That may mean a connected part without power
  or a short circuit, but the reading was not compared with a pin known to be free.
- The kernel has no driver for it. `tsl2772` covers related sensors, but does not list this one.

Two mistakes on the way: the first test seemed to find the sensor, but it read the wire too
early and saw an answer at every address. And `taos,en` was first taken for GPIO 27, because
the entry gives the power chip only as a number.
