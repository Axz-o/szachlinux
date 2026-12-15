# SzachLinux 0.2.0 · Gambit

15 December 2026. Latest working image is `dist/SzachLinux-0.2.0-amd64.iso`, 187,695,104 bytes. [Release downloads](https://github.com/Axz-o/szachlinux/releases/tag/v0.2.0) · [SHA-256](dist/SHA256SUMS).

The previous 0.1.0 ISO remains available separately. The new image adds a two-player chess board, notation and PGN export to the existing live desktop. Welcome, the desktop menu, panel, shell and Super+G all offer chess access. The Windows preview prefers native GTK QEMU and supports WSLg as a fallback.

Last successful USB tests on 15 December 2026 reached the 0.2.0 desktop under SeaBIOS and OVMF in QEMU. The BIOS run ended a chess game in checkmate and opened its saved PGN in Editor. The UEFI run verified undo and rotation. Attached virtual IDE disks retained their original hashes. [Evidence](tests/RESULTS.md).

Run `OFFLINE=1 bash build.sh` in Ubuntu WSL with the populated cache or `bash build.sh` online to populate it. The release ISO is preserved and rebuilds produce separate hash-named candidates. Run `bash scripts/test.sh biosusb` and `bash scripts/test.sh efiusb` to capture smoke test images. Run `py -B tests/game.py` on Windows with Python and Tk to test the chess logic.

Remaining checks include physical USB media, real Intel graphics, school firmware restrictions, network connectivity and fallback graphics. Secure Boot and persistent storage are unsupported. [Rufus guide](RUFUS-PL.md).

The native Windows SDL window stalled at the desktop mode switch. The updated launcher reached Welcome with native Windows GTK QEMU. A clean offline rebuild from the staged repository contents reproduced SHA-256 dd26236cb5de418040598896d7368708b7eb1fd76f110ad77c90cd3308710a48.
