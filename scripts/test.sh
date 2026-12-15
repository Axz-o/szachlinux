#!/bin/bash
# Run from WSL. Only use ordinary image files in this private test directory.
set -euo pipefail
SRC=$(cd "$(dirname "$0")/.." && pwd)
export H="$HOME/.cache/szach/host/usr"
export LD_LIBRARY_PATH=$H/lib/x86_64-linux-gnu PATH=$H/bin:$H/sbin:$PATH
mode=${1:-biosusb}
case "$mode" in biosusb|efiusb|bioscd|eficd) ;; *) echo "Use biosusb, efiusb, bioscd or eficd"; exit 1;; esac
image=$(realpath "${2:-$SRC/dist/SzachLinux-0.2.0-amd64.iso}")
[[ -f "$image" ]] && [[ $(stat -c %s "$image") -lt 450000000 ]] || exit 1
work=$(mktemp -d "$HOME/.cache/szach/test.XXXXXXXX")
cd "$work"
echo "VM directory $work"
export ISO="$image"
opts=()
if [[ $mode == *usb ]]; then
 cp "$image" stick.img
 truncate -s 499999744 stick.img
 export ISO=stick.img
 truncate -s 64M internal.img
 sha256sum internal.img >before
 opts+=(-drive if=ide,index=0,format=raw,file=internal.img -device usb-mouse)
fi
bash "$SRC/scripts/vm.sh" "$mode" "${opts[@]}" &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
sleep "${WAIT:-65}"
python3 "$SRC/scripts/monitor.py" "$mode" snap
cp "$mode.ppm" "$SRC/tests/$mode-live.ppm"
python3 "$SRC/scripts/monitor.py" "$mode" 'sendkey esc' @0.5 'sendkey meta_l-ret' @4 snap
cp "$mode.ppm" "$SRC/tests/$mode-terminal.ppm"
python3 "$SRC/scripts/monitor.py" "$mode" quit
wait "$pid"
trap - EXIT
if [[ $mode == *usb ]]; then sha256sum -c before; fi
echo "Inspect both $mode PPM screenshots under tests to verify boot and terminal."
cd "$HOME/.cache/szach"
python3 -c 'import shutil,sys;shutil.rmtree(sys.argv[1])' "$work"
