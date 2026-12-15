# SzachLinux 0.2.0 · 15 December 2026

The [release checksum](../dist/SHA256SUMS) is for the 187,695,104-byte ISO tested in QEMU 10.2.1 with 2 GiB RAM and no network adapter. Both machines used a simulated 500 MB USB stick and a separate writable 64 MiB virtual IDE disk. The [before](0.2.0/before.sha256) and [after](0.2.0/after.sha256) disk hashes matched.

The Windows preview also reached Welcome in native QEMU using GTK. The SDL backend stalled during the graphics mode change and is no longer selected by the launcher.

| Boot route | Observed outcome |
| --- | --- |
| SeaBIOS USB | [Welcome](0.2.0/welcome.png) launched Chess. Pointer input produced [checkmate](0.2.0/mate.png) with 1. f3 e5 2. g4 Qh4#. Ctrl+S saved a [PGN opened in Editor](0.2.0/pgn.png) with result 0-1. |
| OVMF USB | [Terminal](0.2.0/terminal.png) reported 0.2.0 and UEFI. Super+G opened [Chess with legal move hints](0.2.0/chess.png). Ctrl+Z took back Nc6, and F [rotated the board](0.2.0/flip.png). |

`py -B tests/game.py -v` passed three regression cases including SAN notation, castling, en passant, underpromotion, checkmate, PGN result and board orientation. These special moves were tested through the rules module. Physical boot, fallback modes and CD boot were not retested for 0.2.0.

## Previous release 0.1.0

**Release tested** — [SzachLinux-0.1.0-amd64.iso](https://github.com/Axz-o/szachlinux/releases/download/v0.1.0/SzachLinux-0.1.0-amd64.iso), SHA-256 `03c531d0e6952bade2935201843dd7dca39523f62b85c059ee972accaadd5a04`.

The [first](pass1), [second](pass2) and [third](pass3) independent offline builds used fresh staging directories. All three produced this digest and 187,695,104 bytes. The release was copied from that candidate and verified again. xorriso reported both boot entries, an isohybrid MBR and a FAT EFI image.

QEMU 10.2.1 ran in WSL2 under software emulation with two virtual CPUs, 2 GiB RAM, standard VGA, xHCI USB keyboard/tablet and no network adapter. Secure Boot was off. The USB runs also included a USB mouse and a separate writable, blank 64 MiB virtual IDE disk.

| Boot route | Observed outcome |
| --- | --- |
| SeaBIOS, USB storage | [Welcome and panel](bios-welcome.png), [right-click menu](menu.png), Files, Editor, [F5 Python output](python.png), power off with QEMU exit code 0 |
| OVMF x64, USB storage | [Welcome](uefi-welcome.png), [Super+Enter and shell commands](terminal.png), [42 × 2 = 84](calculator.png), restart through a second firmware boot and back to Welcome |
| SeaBIOS, virtual CD | [Desktop and Legacy BIOS terminal](bios-cd.png) |
| OVMF x64, virtual CD | [Desktop and live system information](uefi-cd.png) |

For each USB boot, the ISO was copied to an ordinary image file padded to 499,999,744 bytes, the largest whole number of 512-byte sectors below 500 MB. QEMU used that file as USB mass storage with a temporary write overlay. Both payloads matched the ISO byte for byte. The independent IDE disks had identical [before](disk-before.sha256) and [after](disk-after.sha256) hashes. The guest [mount and input report](mounts.png) showed virtual filesystems, the USB keyboard, mouse and tablet. Pointer clicks used the virtual tablet. The separate USB mouse was enumerated.

Earlier checkpoints exposed a missing GRUB configuration, an empty module index on Ubuntu and hidden panel buttons. Each was corrected and the affected paths were retested. The first repeat build also exposed a timestamped APK log. Clearing its contents made the two release builds identical. The Settings window was opened during candidate testing. Display changes, network access, tray clients and fallback boot modes were not tested.

## Repeat a smoke test

After building, in WSL from the project directory run one of these commands. The second argument may be a candidate ISO path.

```bash
bash scripts/test.sh biosusb
bash scripts/test.sh efiusb
bash scripts/test.sh bioscd
bash scripts/test.sh eficd
```

The test uses temporary files, starts headless QEMU, waits 65 seconds, takes a screenshot, sends Esc and Super+Enter, takes another screenshot and exits. USB runs also compare the IDE disk hash. Inspect the two PPM files written under tests. Increase the delay with `WAIT=100` on a slow host. Screenshots here were captured from the QEMU monitor and converted to PNG. No physical device or school hardware was tested.
