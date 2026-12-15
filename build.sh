#!/bin/bash
set -euo pipefail
umask 022
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=1797292800
export SRC=$(cd "$(dirname "$0")" && pwd)
export B="$HOME/.cache/szach" H="$HOME/.cache/szach/host/usr"
mkdir -p "$B" "$SRC/dist"
cd "$B"
python3 "$SRC/scripts/cache.py"
export LD_LIBRARY_PATH=$H/lib/x86_64-linux-gnu PATH=$H/bin:$H/sbin:$PATH
work=$(mktemp -d "$B/build.XXXXXXXX")
cd "$work"
echo "Staging in $work"
mkdir kernel base
mapfile -t apks < <(awk -v prefix="$B/" '{print prefix $2}' "$SRC/src/apk.sha256")
tar --warning=no-unknown-keyword -xf "$B"/packages/main/x86_64/apk-tools-static-3.0.12-r0.apk sbin/apk.static
sbin/apk.static --keys-dir "$SRC/src/keys" verify "${apks[@]}" </dev/null >verified.log
tar --warning=no-unknown-keyword -xf "$B"/packages/main/x86_64/linux-lts-6.18.68-r0.apk -C kernel boot lib/modules
pkgs=()
for file in "${apks[@]}"; do
 case "$file" in */linux-lts-*|*/apk-tools-static-*) continue;; esac
 pkgs+=("$file")
done
unshare -Ur sbin/apk.static -p "$work/base" --keys-dir "$SRC/src/keys" --initdb --no-network --no-scripts add "${pkgs[@]}" </dev/null >install.log
tail -1 install.log
python3 "$SRC/scripts/modules.py" base
unshare -Ur chroot base /sbin/depmod 6.18.68-0-lts
grep -q /evdev.ko base/lib/modules/*/modules.dep
find base/usr/share/fonts -type d -exec touch -d "@$SOURCE_DATE_EPOCH" {} +
unshare -Ur bash "$SRC/scripts/prepare.sh" base
bash "$SRC/scripts/pack.sh"
test "$(stat -c %s candidate.iso)" -lt 350000000
hash=$(sha256sum candidate.iso | cut -d' ' -f1)
target="$SRC/dist/candidate-${hash:0:16}.iso"
[[ -e "$target" ]] || cp candidate.iso "$target"
echo "$hash  $target" | sha256sum --check
echo "Build SHA256 $hash"
# Only dispose of the freshly created private staging tree on success.
if [[ "$PWD" == "$B"/build.???????? ]]; then
 cd "$B"
 python3 -c 'import shutil,sys;shutil.rmtree(sys.argv[1])' "$work"
fi
