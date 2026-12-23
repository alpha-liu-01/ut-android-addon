# Instructions for AI agents

You are helping someone put this Android addon on an Ubuntu Touch phone, or change it. Read `README.md` first.

## Rules

- **Ask before each thing that changes the phone:** installing, removing, replacing the Android image, restarting Lomiri (it
  closes all open apps), rebooting. One yes is for one action. Reading is fine.
- **`install.sh --check` first.** It writes nothing. Show the person what it says.
- **Android's data is the person's.** It is in `~/.local/share/waydroid`. Never delete it, and offer a copy before another image
  goes over it.
- **Motors can break.** Do not play vibrations without the person's yes. Start weak and short, and never go over what the vendor's
  own program uses.
- **Never try to get past the lock screen.** Ask the person to unlock it.
- **Do not guess facts about a phone; read them.** Say what you measured, on which phone, and how. A test in the container is not
  a result from a phone.
- **Logs and screenshots can hold private things:** messages, places, names of networks. Filter them on the phone, and open only
  Android's own apps or your own test windows.
- UBports does not merge AI-written changes. Do not open merge requests or write comments there for the person.

## What is where

- `package/`: the installer, `addon` (what runs on the phone, with `status`), the units.
- `autoconfig/waydroid-autoconfig`: finds the phone's hardware in its vendor partition, at each start of Android.
- `waydroid/`: changes to Waydroid, and the versions of UBports' package they are made for. A phone with another version keeps its
  own files. For a new version, add its line to `waydroid.lock`, and adapt the patches if one no longer applies.
- `vibration/`, `location/`, `shared-folder/`: small services beside Android.
- `vndk-compat/`: Android's old libraries for phones with an older vendor partition; one folder for each version.

## Change it

- What runs on the phone is plain `sh` and Python 3 with what Ubuntu Touch has. The system's own files are never written to.
- Patches apply without fuzz, in the order of their names, and say why they exist. Keep where they came from.
- After a change, run `tests/` in a real Ubuntu Touch root filesystem; the head of each test says what it needs.
- A new file that ships needs a line in `package/LICENSES.md`, and in `NOTICE.md` if it comes from another project.
- After the bridge in `vibration/` is replaced on a phone, Android has to start again before it uses it.
