#!/bin/bash
set -eu
cd /tmp
curl -fsSL https://github.com/goreleaser/nfpm/releases/download/v2.49.2/nfpm_2.49.2_Linux_x86_64.tar.gz -o nfpm.tar.gz
echo '494554fc9105c0bcea5c5e8e6cb9b4ac155ff5b22f27501c9e9e8d8803ca1c15  nfpm.tar.gz' | sha256sum -c
tar -xzf nfpm.tar.gz -C /usr/local/bin nfpm
curl -fsSL https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage -o tool
curl -fsSL https://github.com/AppImage/type2-runtime/releases/download/continuous/runtime-x86_64 -o runtime-x86_64
echo 'e8c1169c4af66c3184d7ee110713d4be04befe671fa358e2c1591ee840553b03  tool' | sha256sum -c
echo '617aa77314d57c8b8e4fae9c3f0b35af7b30d5529cb69e98f64f92510ed98a46  runtime-x86_64' | sha256sum -c
chmod +x tool
./tool --appimage-extract >/dev/null
ln -s /tmp/squashfs-root/AppRun /usr/local/bin/appimagetool
