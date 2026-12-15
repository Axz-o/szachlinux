# SzachLinux 0.1.0 · Gambit

**Release built on 15 December 2026.** The latest tested image is [dist/SzachLinux-0.1.0-amd64.iso](https://github.com/Axz-o/szachlinux/releases/download/v0.1.0/SzachLinux-0.1.0-amd64.iso), 187,695,104 bytes (179 MiB). The [checksum](dist/SHA256SUMS) is `03c531d0e6952bade2935201843dd7dca39523f62b85c059ee972accaadd5a04`.

## Last successful boot

15 December 2026, approximately 21:46 Europe/Warsaw. The packaged QEMU BIOS USB smoke test reached Welcome and opened the terminal via Super+Enter. Its simulated internal IDE disk retained its SHA-256. The same release also reached the desktop under UEFI USB, BIOS CD and UEFI CD. [Results and screenshots](tests/RESULTS.md) record the checks and limits.

## Build and verification

Run in Ubuntu WSL2 from the project directory. Cached inputs remain under `~/.cache/szach`.

```bash
OFFLINE=1 bash build.sh
(cd dist && sha256sum -c SHA256SUMS)
bash scripts/test.sh biosusb
bash scripts/test.sh efiusb
```

With a cold cache use `bash build.sh` online. Builds create hash-named candidates separately from the release. [Pass 1](tests/pass1), [pass 2](tests/pass2) and [pass 3](tests/pass3) produced identical SHA-256 values. The third run checked the source packaging adjustment for an initially empty Openbox directory. The interactive QEMU GTK window also reached Welcome on WSLg using a read-only virtual USB stick.

## Completed milestones

1. Located the supplied wallpaper in Downloads, preserved it and verified that the guest JPEG matches the original hash.
2. Assembled Alpine 3.23 packages and a Linux 6.18.68 module subset in an unprivileged user namespace. Built a compressed, RAM-only root filesystem.
3. Booted via ISOLINUX and GRUB. Fixed the EFI menu path and regenerated the module index with Alpine depmod to restore USB input.
4. Implemented the Gambit desktop, launcher, power dialog, terminal, live statistics, Python demo and graphical applications. Fixed panel launchers and decoration padding after visual tests.
5. Verified dual firmware boot, applications, virtual input and disk hashes. Excluded time-dependent build log data. Packaged notices and instructions.

## Remaining checks and known limits

The physical 500 MB stick, Intel graphics hardware, actual school firmware policy, fallback boot modes and network connectivity remain untested. Secure Boot, persistence, Wi-Fi setup, audio and 3D acceleration are unsupported. No physical device was flashed and Windows boot settings were untouched. Use [the manual Rufus guide](RUFUS-PL.md) on a spare stick and test it on an authorized PC before class. For details see [release notes](RELEASE_NOTES.md).
