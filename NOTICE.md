# Notice

This repository is under the MIT licence ([LICENSE](LICENSE)), except for the files below. They change other
projects, or come from them, and keep those projects' licences.

| Files | From | Licence |
| --- | --- | --- |
| `waydroid/patches/0001`, `0003` to `0007` | ours, on Waydroid (Erfan Abdi and others) as UBports packages it | GPL-3.0-or-later ([licenses/GPL-3](licenses/GPL-3)) |
| `waydroid/patches/0002` | TheKit's, from UBports' `waydroid` merge request !39 | GPL-3.0-or-later |

`autoconfig/waydroid-autoconfig` comes from droidian-android-addon, `shared-folder/` and `location/` from giuliac-ut. Both are by
the same author, alpha-liu-01, and MIT. `location/` and `vibration/` run with python3-gbinder, which is GPL-3.0 and part of
Ubuntu Touch.

**In the releases, not in this repository.** `build.sh` fetches these:

- Waydroid's own program files, from UBports' packages, changed by the patches above. They are Python, so the archive has
  their source.
- Libraries of Android 11 from the Android Open Source Project (`platform/prebuilts/vndk`), unchanged, under Apache-2.0 and others;
  the texts go along in `vndk-compat/*/NOTICE_FILES/`.

The Android image is neither here nor in the releases. It is built and released by
[giuliac-ut](https://github.com/alpha-liu-01/giuliac-ut), and keeps the licences of LineageOS, Android and Waydroid.
