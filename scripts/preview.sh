#!/bin/bash
# Open the verified release in a WSLg window without disks or network from the host.
set -euo pipefail
project=$(cd "$(dirname "$0")/.." && pwd)
cache="$HOME/.cache/szach"
H="$cache/host/usr"
iso=SzachLinux-0.1.0-amd64.iso
cd "$project/dist"
if [[ ! -f $iso ]]; then
 echo "Download $iso from https://github.com/Axz-o/szachlinux/releases/tag/v0.1.0 into dist first."
 exit 1
fi
sha256sum --check SHA256SUMS
mkdir -p "$cache/gui"
cd "$cache"
export QEMU_MODULE_DIR="$H/lib/x86_64-linux-gnu/qemu"
if [[ ! -f "$QEMU_MODULE_DIR/ui-gtk.so" || ! -x "$H/bin/qemu-system-x86_64" ]]; then
 PREVIEW_ONLY=1 python3 "$project/scripts/cache.py"
fi
export LD_LIBRARY_PATH="$H/lib/x86_64-linux-gnu"
export GDK_BACKEND=x11
cd "$cache/gui"
expected=$(cut -d' ' -f1 "$project/dist/SHA256SUMS")
if ! echo "$expected  live.iso" | sha256sum --check --status; then
 cp "$project/dist/$iso" "live-$$.iso"
 mv "live-$$.iso" live.iso
fi
echo "$expected  live.iso" | sha256sum -c
exec "$H/bin/qemu-system-x86_64" -name "SzachLinux 0.1.0 - Gambit" -L "$H/share/qemu" -L "$H/share/seabios" \
 -machine pc,accel=tcg -cpu max -smp 2 -m 2048 -vga std -display gtk,gl=off,zoom-to-fit=on \
 -nic none -device qemu-xhci -device usb-kbd -device usb-tablet \
 -drive if=none,id=stick,format=raw,readonly=on,file=live.iso -device usb-storage,drive=stick,bootindex=1 \
 -audiodev none,id=silent -monitor none -serial none
