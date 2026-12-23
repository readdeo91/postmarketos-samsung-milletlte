# Hardware port: SM-T330 (Wi-Fi) to SM-T335 (LTE)

The base is the upstream kernel file `qcom-apq8026-samsung-milletwifi.dts`. The
differences come from Samsung's kernel source (GalaxyTab4/android_kernel_samsung_millet).

| Item | Wi-Fi | LTE | If copied unchanged |
|---|---|---|---|
| Chip | APQ8026 | MSM8926 | wrong modem description |
| Backlight enable pin | GPIO 74 | GPIO 56 | screen would probably stay dark (GPIO 56 confirmed on the tablet) |
| Charger interrupt pin | GPIO 115 | GPIO 119, not supported by the kernel, so left out | charger driver does not start |
| Modem memory | `0x08400000`, 31 MB | `0x08000000`, 81 MB | firmware and Linux could clash |
| Secure firmware memory | not listed | `0x0ff00000`-`0x10700000` | Linux could touch protected memory and crash |

Unchanged: 800x1280 panel, LP8556 backlight chip, USB switch, buttons, touch wiring.

The bootloader picks a description by board revision. Samsung's source has LTE
revisions 0 to 4, so lk2nd lists all five. Revisions 1 to 4 are nearly identical.

Known gaps:
- The battery gauge is not described, so battery level may be missing.
- The picture relies on the screen setup left by the bootloader (`simpledrm`),
  not on a full display driver.

The first packaged description was byte-identical to one compiled in the kernel
tree. The current one (package version 2) differs from it only in leaving out the
charger interrupt. On the tablet it was copied in by `tools/desktop/setup.sh`, so
the package manager there still lists version 1.
