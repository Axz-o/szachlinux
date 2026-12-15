# SzachLinux 0.1.0 · Gambit

First x86_64 classroom release, 15 December 2026. **Make your next move.**

The 179 MiB hybrid ISO boots to a RAM-only desktop from either BIOS or 64-bit UEFI. The supplied photo collage is preserved byte for byte. A gold rook, charcoal window frames and cool blue line icons connect the launcher, menus, panel and terminal.

- Alpine Linux 3.23 packages, LTS kernel 6.18.68, eudev and Xorg with Openbox and tint2.
- A live CPU and memory panel, clock, tray area and app buttons. The tray can be empty until a client uses it.
- JetBrains Mono in xterm with Zsh, syntax highlighting, useful aliases and a custom ASCII rook. Run `fetch` to refresh measured information.
- Files, Editor with Python execution, Calculator, System, Settings and power controls. Python 3.12.16 and Nano are included. The user account is `player` and the hostname is `szachlinux`.

## Limits for the demonstration

- Tested in QEMU at 2 GiB RAM. Physical Intel PCs, firmware policies and the actual USB stick are unverified. Secure Boot is unsupported. Some firmware may reject hybrid USB media.
- Includes i915 and Xe modules, Intel firmware, generic modesetting and framebuffer fallback. The desktop uses software rendering with GLX disabled. No 3D acceleration or proprietary NVIDIA stack.
- No persistent storage or installer. Changes are lost on shutdown or restart. The desktop deliberately has no disk automounter. No audio setup, browser or Wi-Fi manager.
- Selected Ethernet drivers plus ip, ping and curl are present. Only loopback is configured by default. All supplied demonstration activities work offline.
- The clock relies on the machine RTC and Europe/Warsaw timezone. There is no network time synchronization. A PC using local RTC time may show an offset.

[Getting started](README.md) · [Polish USB guide](RUFUS-PL.md) · [Verification](tests/RESULTS.md)
