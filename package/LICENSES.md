# Licences

| Files | From | Licence |
| --- | --- | --- |
| `install.sh`, `bin/`, `units/`, `user-units/` without `waydroid-session.service` | ut-android-addon; `bin/waydroid-autoconfig` is based on droidian-android-addon, `bin/waydroid-share` and `bin/waydroid-gnss-bridge.py` are from giuliac-ut (all the same author's). The two bridges use the system's python3-gbinder, which is GPL-3.0 | MIT (`MIT`) |
| `tools/*/`, `user-units/waydroid-session.service` | Waydroid (Erfan Abdi and others) as UBports packages it, changed by ut-android-addon's `waydroid/patches/` (0002 is TheKit's, from UBports). They are Python programs, so this is also their source | GPL-3.0-or-later (`GPL-3`) |
| `vndk-compat/*/` | the Android Open Source Project, `platform/prebuilts/vndk`, unchanged | Apache-2.0 and others: `vndk-compat/*/NOTICE_FILES/` |

Source and build scripts: https://github.com/alpha-liu-01/ut-android-addon.
