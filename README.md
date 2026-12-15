
<p align="center">
  <img src="./szach-mat-logo.png" width="180" alt="Szach Linux Logo">
</p>

<h1 align="center">SZACH LINUX</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Version-0.2.0-blue">
  <img src="https://img.shields.io/badge/Platform-Linux-black">
  <img src="https://img.shields.io/badge/Status-Live_Release-green">
  <img src="https://img.shields.io/badge/Architecture-x86__64-lightgrey">
</p>

---

## Gambit · 0.2.0

**Make your next move.** A self-contained x86_64 live desktop for a 500 MB USB stick. Boot it with 2 GB of RAM or more. Files and preferences live only in RAM and disappear when the session ends.

[Bootable ISO](https://github.com/Axz-o/szachlinux/releases/download/v0.2.0/SzachLinux-0.2.0-amd64.iso) · [SHA-256](dist/SHA256SUMS) · [Instrukcja po polsku](RUFUS-PL.md) · [Test evidence](tests/RESULTS.md)

## About

Szach Linux is a custom Linux distribution designed to deliver a unique desktop experience with a personalized interface, custom terminal and bootable USB support.

Built for experimentation, creativity and fun.

---

## Screenshots

<p align="center">
  <img src="./tests/0.2.0/welcome.png" width="100%">
  <img src="./tests/0.2.0/chess.png" width="100%">
  <img src="./tests/0.2.0/terminal.png" width="100%">
</p>

---

## Features

- Two-player offline chess, legal move hints, board rotation and PGN export
- Custom desktop appearance
- Personalized terminal
- Custom wallpapers
- Live USB support

---

## Try it in a window

On Windows, download the release ISO into the repository’s `dist` folder and double-click `Uruchom-SzachLinux.cmd`. It verifies the ISO and boots it read-only from virtual USB with 2 GiB of RAM. It looks for a native QEMU build with GTK in `.cache/qemu-win` or `%ProgramFiles%\qemu` first. The fallback uses Ubuntu 26.04 WSL2, WSLg, Python 3.11+ and GTK 3, fetching missing tools on first use. If WSLg displays a blank window, use native QEMU. No physical disk is attached. Close the window or choose Power off to end the session.

## Before class

Use a PC where USB boot is permitted. The image supports legacy BIOS and 64-bit UEFI with Secure Boot off. It has no signed Secure Boot chain. School firmware restrictions and real Intel graphics remain untested. Have the [terminal screenshot](tests/0.2.0/terminal.png) and [Python demonstration](tests/python.png) available as a backup.

To verify the ISO from PowerShell in this folder, run

```powershell
Get-FileHash -Algorithm SHA256 .\dist\SzachLinux-0.2.0-amd64.iso
```

Expected SHA-256 is `dd26236cb5de418040598896d7368708b7eb1fd76f110ad77c90cd3308710a48`. The image is 187,695,104 bytes or 179 MiB.

## Write the stick manually

1. Back up the stick. **Writing an image erases the selected device.** Disconnect other removable drives. Open [Rufus](https://rufus.ie/).
2. In **Device**, verify the USB model and capacity. Under **Boot selection**, click **SELECT** and open the ISO in `dist`.
3. Click **START**. When prompted for the hybrid image write method, select **Write in DD Image mode** to preserve the tested layout. Recheck the device before confirming. The [Rufus FAQ](https://github.com/pbatard/rufus/wiki/FAQ#why-doesnt-rufus-recommend-dd-mode-over-iso-mode-for-isohybrid-images-surely-dd-is-better) discusses the tradeoffs.
4. Wait for completion, dismiss any Windows prompt to format the stick and safely eject. Use the target PC's one-time boot menu and select the USB entry. Leave Windows boot settings alone.
5. The desktop starts automatically. Reading the compressed system can take time on a slow stick. If the screen stays dark, try **Compatibility graphics** in GRUB or type `safe` at the BIOS prompt. For a terminal-only boot choose **Text console** or type `text`. These fallback paths are unverified.

## Demo

The Windows logo key is **Super**. The first screen is also the launcher. Right-click the desktop for its menu. Click the SzachLinux name to reopen the launcher. The separate rook button opens Chess. The initial layout is Polish (programmer), the interface is in English and the clock uses Europe/Warsaw.

| Keys | Action |
| --- | --- |
| Super + Enter | Open the Zsh terminal |
| Super + Space | Open Welcome |
| Super + G | Play local chess |
| Super + E | Browse files |
| Super + N | Start a new text file |
| Super + C | Calculator |
| Super + I | Live system information |
| Super + S | Display, wallpaper and keyboard settings |
| Super + D | Show desktop |
| Alt + Tab / Alt + F4 | Switch / close windows |
| Super + Esc | Power off or restart |

Play against another person on one board. Select a piece and click a highlighted destination. Use **F** to rotate, **Ctrl+Z** to undo and **Ctrl+S** to save PGN in Documents. Saved games disappear at shutdown. You can also type `chess` in the terminal.

Try `fetch`, `uname -a`, `id`, `ll`, `free -m`, `ip link`, `xinput` and `mount`. Open **Files → Documents → gambit.py** and press **F5** to run Python. The output window stays open until closed. Use Ctrl+O and Ctrl+S in Editor. Press Ctrl+Alt+F2 for a second console and Ctrl+Alt+F1 to return. The console accepts `poweroff` and `reboot`.

## How this works

The BIOS entry uses ISOLINUX. The UEFI entry boots GRUB from an embedded FAT image. Both load Alpine's Linux 6.18.68 kernel and the same Zstandard-compressed initramfs. That archive is the whole live system. BusyBox init starts eudev and Xorg. Openbox, tint2, the Python/Tk applications and Zsh run as `player`. A fixed two-command pipe requests a restart or power off.

There is no installer, persistence, swap setup or disk discovery service for the desktop. The live startup mounts only kernel and memory filesystems. The module list excludes normal SATA, SCSI, NVMe, MMC and USB storage drivers. The firmware and bootloader still need to read the boot medium. See [test results](tests/RESULTS.md) for what was measured.

## Rebuild on this Windows machine

From PowerShell in the project directory, with the existing Ubuntu WSL2 distribution and its retained build cache, run

```powershell
wsl.exe -d Ubuntu -- env OFFLINE=1 bash build.sh
```

On an empty cache run `wsl.exe -d Ubuntu -- bash build.sh` with internet access. This downloads locked inputs, checks SHA-256, verifies Alpine signatures, extracts tools privately, stages the guest inside an unprivileged user namespace and builds the ISO. No sudo, mounts, raw disks or changes to Windows boot settings are required. The output is a separate `dist/candidate-<hash prefix>.iso`. The release file is never overwritten. Compare its hash with the release before use.

Tested on Ubuntu 26.04 x86_64 with Python 3.14, GNU tar and coreutils, dpkg-deb, unshare with user namespaces and Windows curl.exe via WSL interop. Python 3.11+ is needed for hashlib.file_digest. Allow about 3 GB free space on the Linux filesystem. Other hosts may differ. The exact tool and package archives are cached in `~/.cache/szach/debs` and `~/.cache/szach/packages` in Ubuntu. Preserve those directories to rebuild offline. Upstream mirrors may eventually remove old versions.

- `src/apk.sha256`, `src/keys` and `src/tools.lock` pin package and build inputs. `src/world` documents the original requested package set. Changing that file alone does not regenerate the lock.
- `scripts/modules.py` selects drivers and dependencies. `scripts/prepare.sh` configures the guest. `scripts/desktop.py` generates the Openbox configuration and icons. `scripts/pack.sh` builds the hybrid layout.
- `src/root` contains the live init, session, terminal, theme, apps and sample. The original JPEG is copied unchanged from `assets`.
- [Release notes](RELEASE_NOTES.md), [project status](PROJECT_STATUS.md), [third-party notices](THIRD_PARTY_NOTICES.md) and [QEMU instructions](tests/RESULTS.md) accompany this release.

## Development

Szach Linux is currently in active development.
Features and system appearance are subject to change.

---

<p align="center">
  <strong>© 2026 Szach Linux</strong>
  <br>
  Created by <a href="https://github.com/Axz-o">Axz-o</a>.
</p>
