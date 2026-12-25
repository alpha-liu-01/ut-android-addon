# Android apps addon for Ubuntu Touch 24.04-2.x

Android apps next to Ubuntu Touch's own, each in a window of its own, with your phone's graphics,
cameras and video hardware. It builds on Waydroid, which Ubuntu Touch already has, and adds:

- a window and an icon for each Android app; the Back gesture, a swipe up from the bottom edge;
  landscape;
- your phone's hardware, found by itself each time Android starts;
- a strength for all of Android's vibrations (on phones with a Qualcomm motor);
- Android's location from Ubuntu Touch;
- a folder shared with Android, on phones with kernel 5.12 or later.

**This is an early version.** So far it is made for phones with a Qualcomm chip and Android 11 or later
underneath. It has been used on the OnePlus Ace 5 (as part of its Ubuntu Touch) and the Nothing Phone (1).
Back up what you would not want to lose.

## Before you start

- Ubuntu Touch 24.04-2.x, and about 3 GB free.
- The [graphics addon](https://github.com/alpha-liu-01/ut-graphics-addon) with `--compositor`, for a window for each app. Without its fix
  Lomiri, and all open apps with it, can end when you come back to an Android app that you left with Back.
  Android then starts in one window.
- Developer mode, and a terminal: the Terminal app, or `adb shell` from a computer.
- If you use Waydroid already: your Android apps and data stay, but they will run on another Android
  image. That is not tested when coming from an older Android, so make a backup of
  `~/.local/share/waydroid` first.

## Install

Get `ut-android-addon-VERSION.tar.xz` from the [releases](https://github.com/alpha-liu-01/ut-android-addon/releases) and copy it to the phone. Then in a
terminal, in the folder where it is:

```sh
tar -xf ut-android-addon-VERSION.tar.xz
cd ut-android-addon-VERSION
sudo sh install.sh --check
```

The last line writes nothing. It says what your phone would get, and warns if something does not fit.
If you are happy with it:

```sh
sudo sh install.sh
```

If your phone has no Android image yet, the installer downloads one (over 1 GB) and starts Android once, in your
language and time zone. After a minute or two **Android Settings** and **Android Browser** are in the app list, and every
app you install in Android appears there too.

If you use Waydroid already, its image stays, but it does not know your phone's hardware. This gets the addon's:

```sh
sudo sh install.sh --images https://raw.githubusercontent.com/alpha-liu-01/giuliac-ut/main/waydroid/ota
```

If the download fails, `sudo /userdata/ut-android-addon/bin/addon images` tries again. The image is a release of its own, in
[giuliac-ut](https://github.com/alpha-liu-01/giuliac-ut/releases).

To update the addon later, stop Android first, because the installer refuses while it runs. Then install the new one from
its own folder. The Android image stays.

```sh
waydroid session stop
sudo sh install.sh
```

## Shared folder

On phones with kernel 5.12 or later, `Android` in your home folder can show Android's Download, pictures and the rest. You can
put files into its Download folder. It is off at first. In a terminal, without `sudo`:

```sh
touch ~/.local/share/waydroid/shared-folder     # on
rm ~/.local/share/waydroid/shared-folder        # off
```

[Waydroid Helper](https://github.com/alpha-liu-01/WaydroidHelper/releases) has switches for this, for app windows and notifications, and for the strength of
vibrations. It is an app of its own.

## Vibration strength

100 % is what an Android app asks for, 0 % is off, and 200 % is the most. Above 100 % the motor never gets
more than the phone's vendor allows: what is at the limit already lasts a little longer or becomes a
heavier tap instead. On the
Nothing Phone (1), whose motor is very strong, it starts at 50 %. To change it:
`echo 80 > ~/.config/ut-android-addon/vibration-strength`. Android's last
vibration then comes again at the new strength, or a sample if there was none yet.

This is only for Android; Ubuntu Touch's own vibrations stay as they are.

## If something is wrong

`sudo /userdata/ut-android-addon/bin/addon status` says what is in use, which hardware was found, and
what is missing. Please add its output to a report.

- **Android does not get past its start.** Run `waydroid session stop`, then
  `sudo waydroid log` shows where it stopped.
- **After an Ubuntu Touch update, all of Android is in one window again.** The update brought a Waydroid
  that this addon does not know. Nothing is broken; install a newer addon.

## Remove

```sh
waydroid session stop
sudo /userdata/ut-android-addon/bin/addon uninstall
```

Android, its apps and its data stay. The addon's Android image finds your phone's hardware only with the
addon, so install another image afterwards, or remove Waydroid's data too.

## What it changes on the phone

| Where | What |
| --- | --- |
| `/userdata/ut-android-addon/` | the addon |
| `/etc/systemd/system/` | `ut-android-addon.service`, `waydroid-share.path`, `waydroid-share.service`, `waydroid-container.service.d/ut-android-addon.conf` |
| `~/.config/systemd/user/` | `waydroid-session.service`, `waydroid-gnss.service`, `waydroid-vibrator.service` |
| `~/.config/ut-android-addon/` | the vibration strength |
| `/var/lib/waydroid/overlay/` | the files for your phone's hardware, written at each start of Android, and a mark that hides Android's setup assistant |

Ubuntu Touch's own files are not touched. The changed Waydroid is only shown in place of the system's
while the addon runs, and only over the exact version it was made from.

## Build

On an x86-64 Linux computer: `./build.sh VERSION`. The archive is then in `out/`. The Android image is built by giuliac-ut's
[tools/waydroid/build.sh](https://github.com/alpha-liu-01/giuliac-ut/blob/main/tools/waydroid/build.sh). [AGENTS.md](https://github.com/alpha-liu-01/ut-android-addon/blob/main/AGENTS.md) has what to know
before a change.

## Licence

The addon's own files are under the MIT licence. The changed Waydroid is GPL-3.0-or-later, as Waydroid is, and the Android
libraries for older phones keep theirs. The list is in
[NOTICE.md](https://github.com/alpha-liu-01/ut-android-addon/blob/main/NOTICE.md) and, on the phone, in the archive's `licenses/`.

Not made or supported by UBports, Waydroid or LineageOS. Please report problems
[here](https://github.com/alpha-liu-01/ut-android-addon/issues), not to them.
