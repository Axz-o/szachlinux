#!/bin/bash
set -euo pipefail
U=${H:-/usr}
mkdir -p iso/{isolinux,EFI/BOOT,boot/grub}
cp "$U/lib/ISOLINUX/isolinux.bin" "$U/lib/syslinux/modules/bios/ldlinux.c32" "$SRC/src/isolinux.cfg" iso/isolinux
cp "$SRC/src/grub.cfg" iso/boot/grub
# Preserve the original hybrid ISO Rock Ridge permissions on native Linux.
chmod 755 iso/boot/grub/grub.cfg iso/isolinux/isolinux.cfg
cp kernel/boot/vmlinuz-lts iso/boot/gambit
grub-mkimage -O x86_64-efi -d "$U/lib/grub/x86_64-efi" -p /boot/grub -o iso/EFI/BOOT/BOOTX64.EFI -c "$SRC/src/early.cfg" part_gpt part_msdos fat iso9660 normal linux search search_fs_file configfile all_video echo test reboot halt
truncate -s 4M iso/boot/efi.img
mkfs.vfat --invariant -n SZACHEFI iso/boot/efi.img >/dev/null
mmd -i iso/boot/efi.img ::/EFI ::/EFI/BOOT
mcopy -i iso/boot/efi.img iso/EFI/BOOT/BOOTX64.EFI ::/EFI/BOOT
cp -a base stage
# The APK log contains an absolute temporary directory and build timestamps.
: > stage/var/log/apk.log
cp -r "$SRC/src/root/." stage/
mkdir -p stage/usr/share/szach
archive="$SRC/vendor/chess-1.11.2.tar.gz"
echo "a8b43e5678fdb3000695bdaa573117ad683761e5ca38e591c4826eba6d25bb39  $archive" | sha256sum -c
tar -xOf "$archive" chess-1.11.2/chess/__init__.py >stage/usr/share/szach/chess.py
cp -r "$SRC/licenses" stage/usr/share/szach/
cp "$SRC/assets/SzachLinux-wallpaper.jpg" stage/usr/share/szach/wallpaper.jpg
python3 "$SRC/scripts/desktop.py"
find stage/home/player stage/usr/share/szach stage/usr/share/themes/Gambit -type f -exec chmod 644 {} +
chmod 644 stage/etc/{inittab,os-release} stage/etc/X11/xorg.conf.d/20-modesetting.conf
chmod 755 stage/init stage/usr/local/bin/*
find stage -exec touch -h -d "@$SOURCE_DATE_EPOCH" {} +
find iso -exec touch -h -d "@$SOURCE_DATE_EPOCH" {} +
(cd stage; find . -print0 | LC_ALL=C sort -z | cpio --null -o -H newc --owner=0:0 --reproducible | zstd -q -T4 -5 -c) >iso/boot/live
xorriso -as mkisofs --modification-date=2026121500000000 --set_all_file_dates 2026121500000000 -o candidate.iso -V SZACH_020 -r -J -isohybrid-mbr "$U/lib/ISOLINUX/isohdpfx.bin" -c isolinux/boot.cat -b isolinux/isolinux.bin -no-emul-boot -boot-load-size 4 -boot-info-table -eltorito-alt-boot -e boot/efi.img -no-emul-boot -isohybrid-gpt-basdat iso
stat -c '%s bytes' candidate.iso
