#!/bin/bash
set -eu
U=${H:-/usr}
mode=$1
shift
args=()
if [[ $mode == efi* ]]; then
 cp "$U/share/OVMF/OVMF_VARS_4M.fd" "$mode-vars.fd"
 args+=(-drive if=pflash,unit=0,format=raw,readonly=on,file="$U/share/OVMF/OVMF_CODE_4M.fd" -drive if=pflash,unit=1,format=raw,file="$mode-vars.fd")
fi
image=${ISO:-candidate.iso}
if [[ $mode == *usb ]]; then
 args+=(-drive file="$image",if=none,id=stick,format=raw,snapshot=on -device usb-storage,drive=stick,bootindex=1)
else
 args+=(-cdrom "$image" -boot d)
fi
exec qemu-system-x86_64 -L "$U/share/qemu" -L "$U/share/seabios" -machine pc,accel=tcg -cpu max -smp 2 -m 2048 -vga std -display none -nic none -qmp unix:"$mode.qmp",server=on,wait=off -serial file:"$mode-serial" -monitor unix:"$mode.sock",server=on,wait=off -device qemu-xhci -device usb-kbd -device usb-tablet "${args[@]}" "$@"
