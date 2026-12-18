#!/bin/sh
set -eu
mkdir -p /runtime/opt /runtime/etc /runtime/usr/lib /runtime/usr/bin /runtime/usr/share/doc /runtime/tmp
chmod 1777 /runtime/tmp
cp -a /project /runtime/project
cp -a /opt/bolt /opt/bolt-baseline /runtime/opt/
cp -a /usr/lib/python3.12 /runtime/usr/lib/
cp -a /usr/bin/python3 /usr/bin/python3.12 /usr/bin/x86_64-linux-gnu-readelf /usr/bin/readelf /usr/bin/dash /usr/bin/sh /runtime/usr/bin/
ln -s usr/bin /runtime/bin
cp -L /etc/os-release /runtime/etc/os-release
cp /etc/passwd /etc/group /runtime/etc/
for target in /usr/bin/python3.12 /usr/bin/readelf /usr/bin/dash /usr/lib/python3.12/lib-dynload/*.so /opt/bolt/bin/* /opt/bolt-baseline/bin/* /project/workloads/prebuilt/sqlite3 /project/workloads/prebuilt/bzip2; do
    ldd "$target"
done | awk '/=> \// { print $3 } /^\s*\/lib64\// { print $1 }' | sort -u > /dependencies
printf '%s\n' /lib64/ld-linux-x86-64.so.2 >> /dependencies
while IFS= read -r dependency; do
    cp -L --parents "$dependency" /runtime
    package=$(dpkg-query --search "$dependency" 2>/dev/null | cut -d: -f1 | head -1)
    if [ -n "$package" ] && [ -f "/usr/share/doc/$package/copyright" ]; then
        mkdir -p "/runtime/usr/share/doc/$package"
        cp -L "/usr/share/doc/$package/copyright" "/runtime/usr/share/doc/$package/"
    fi
done < /dependencies
for package in dash binutils-x86-64-linux-gnu python3.12-minimal libpython3.12-stdlib libc6; do
    if [ -f "/usr/share/doc/$package/copyright" ]; then
        mkdir -p "/runtime/usr/share/doc/$package"
        cp -L "/usr/share/doc/$package/copyright" "/runtime/usr/share/doc/$package/"
    fi
done
