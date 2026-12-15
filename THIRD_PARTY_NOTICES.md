# Third-party notices

SzachLinux combines original scripts, configuration and artwork with independently licensed software. Upstream names belong to their owners. No upstream endorsement is implied.

[Package manifest](licenses/packages.tsv) lists all 202 guest packages and the Linux kernel with versions, declared licenses, source projects and Alpine packaging revisions. See [Alpine aports](https://gitlab.alpinelinux.org/alpine/aports) for the corresponding recipes. Look up the origin in main or community at the listed revision. Exact binary inputs are recorded in [the package lock](src/apk.sha256). The apk-tools-static archive is a build tool. The guest uses a selected subset of the kernel modules.

- Linux and BusyBox use GPLv2. Openbox uses GPLv2 or later. Tint2 uses GPLv2. Xorg and xterm use permissive licenses. Zsh includes MIT-style and GPL code. Python uses the PSF license. Consult the package manifest for component-specific details.
- ISOLINUX, its hybrid MBR and ldlinux.c32 are from Ubuntu's Syslinux packages. GRUB is built from Ubuntu x86_64 EFI modules. See the [Syslinux notices](licenses/syslinux-common.txt), [ISOLINUX notices](licenses/isolinux.txt), [GRUB notices](licenses/grub-common.txt) and [EFI notices](licenses/grub-efi-amd64-bin.txt). [Ubuntu source packages](https://launchpad.net/ubuntu/+source/grub2) and the [Syslinux source package](https://launchpad.net/ubuntu/+source/syslinux) provide packaging sources. [Tool lock](src/tools.lock) lists the versions used.
- [JetBrains Mono](licenses/JetBrainsMono-OFL.txt) and [Inter](licenses/Inter-OFL.txt) use SIL Open Font License 1.1. See [DejaVu notices](licenses/DejaVu.txt) for fallback fonts. Capitaine cursors use LGPLv3 or later.
- Intel and Realtek firmware is provided under separate binary redistribution terms. See [WHENCE](licenses/WHENCE), [i915](licenses/LICENSE.i915), [Xe](licenses/LICENSE.xe), [r8169](licenses/LICENSE.r8169) and [USB Ethernet](licenses/LICENCE.rtlwifi_firmware.txt) from [linux-firmware 20251125](https://gitlab.com/kernel-firmware/linux-firmware/-/tree/20251125).
- Common license texts and notices are under [licenses](licenses/) and in the guest at `/usr/share/szach/licenses`. QEMU and OVMF are test tools outside the live image.
- The wallpaper is supplied by the user. No public redistribution license for the photographs is assumed. The screenshots also contain this wallpaper.

This project includes the distribution build sources and configuration. It does not bundle all upstream corresponding source archives. Before redistributing binaries, collect the required sources and complete notices for the applicable licenses and check the rights to share the photographs.

## Gambit chess

The board UI in `src/root/usr/share/szach/gambit.py` is GPL-3.0-or-later. Chess rules use [chess 1.11.2](https://pypi.org/project/chess/1.11.2/) by Niklas Fiekas and contributors under GPL-3.0-or-later. See [notice](licenses/chess.txt), [license](licenses/GPL-3) and [original source](vendor/chess-1.11.2.tar.gz). The package is separate from the Alpine package inventory.
