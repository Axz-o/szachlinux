#!/bin/bash
set -eu
# In an isolated user namespace, root maps to the calling user.
chroot "$1" /bin/sh -e <<'IN'
/bin/busybox --install -s
mkdir -p /var/log /var/lib/xkb /tmp/.X11-unix /usr/local/bin /home/player/Documents
chmod 1777 /tmp /tmp/.X11-unix
echo 'player:x:1000:1000:SzachLinux:/home/player:/bin/zsh' >> /etc/passwd
echo 'player:!:20000:0:99999:7:::' >>/etc/shadow
echo 'player:x:1000:' >> /etc/group
echo '127.0.0.1 szachlinux' >>/etc/hosts
echo szachlinux >/etc/hostname
ln -sf /usr/share/zoneinfo/Europe/Warsaw /etc/localtime
glib-compile-schemas /usr/share/glib-2.0/schemas
gdk-pixbuf-query-loaders --update-cache
udevadm hwdb --update
fc-cache -f
IN
