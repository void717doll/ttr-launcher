# toontown rewritten for linux

this project repackages the [official toontown rewritten launcher](https://cdn.toontownrewritten.com/launcher/linux/launcher.flatpakref) for x86_64 linux so you can play without installing flatpak or bubblewrap. the packages are unofficial. the launcher still downloads and updates the game directly from toontown rewritten.

## install

[download the latest release](https://github.com/void717doll/ttr-launcher/releases/latest) and run the matching command from your downloads folder.

| system | package | command |
| --- | --- | --- |
| debian or ubuntu | deb | `sudo apt install ./ttr-launcher_*_amd64.deb` |
| fedora | rpm | `sudo dnf install ./ttr-launcher-*.x86_64.rpm` |
| arch linux | arch | `sudo pacman -U ./ttr-launcher-*-x86_64.pkg.tar.zst` |
| other x86_64 linux desktops | appimage | `chmod +x ./ttr-launcher-*.AppImage && ./ttr-launcher-*.AppImage` |

the rpm is unsigned. each release includes `SHA256SUMS` for checking downloads.

open **Toontown Rewritten** from the applications menu or run the appimage directly. you need opengl and x11 or xwayland. game files and settings go in `~/.local/share/ttr-launcher` unless you set `XDG_DATA_HOME`.

## launcher updates

the [release workflow](.github/workflows/release.yml) checks the [official linux repository](packaging/launcher.flatpakref) every six hours. when it changes, the workflow verifies the signature, builds all four packages and tests startup before publishing.

the launcher checks for new packages when it opens. follow the update link to download and install the new version.

## build from source

on debian 13 amd64, install ostree, apt, dpkg, [appimagetool](https://github.com/AppImage/appimagetool/releases) and [nfpm](https://github.com/goreleaser/nfpm/releases). run [`./build`](build) to create the packages in `dist/`. see [packages](packaging/packages) for the bundled dependencies.
