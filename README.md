# toontown rewritten launcher

choose one x86_64 package in `dist/`. launch **Toontown Rewritten** from the applications menu after installation.

| format | command |
| --- | --- |
| appimage | `./dist/ttr-launcher-1.5.11-x86_64.AppImage` |
| deb | `sudo apt install ./dist/ttr-launcher_1.5.11-1_amd64.deb` |
| rpm | `sudo dnf install ./dist/ttr-launcher-1.5.11-1.x86_64.rpm` |
| arch | `sudo pacman -U ./dist/ttr-launcher-1.5.11-1-x86_64.pkg.tar.zst` |

this unofficial repack bundles a private glibc runtime, python 3.13, qt 5 and pyside2. it runs with your user permissions without flatpak or bubblewrap. use a recent glibc desktop with x11 or xwayland, opengl drivers, fonts and system certificates. the launcher uses a fixed 900 × 680 window so dwm floats it. the game manages its own window.

offline startup checks cover debian 11–13, ubuntu 22.04, 24.04 and 26.04, fedora 45 and the fedora 46 prerelease. use dnf for the unsigned local rpm.

downloads and settings live in `$XDG_DATA_HOME/ttr-launcher` or `~/.local/share/ttr-launcher`.

## build

run `./build` on debian 13 amd64 with ostree, apt, dpkg, appimagetool and nfpm available. the build pulls the signed launcher from the repository in `launcher.flatpakref` and downloads the dependencies listed in `packages`.

for a cached build, pass the checked-out application’s files directory (alongside the revision file written by `fetch`) to `./build`. set `DEB_CACHE` to a directory containing one deb per listed package and `APPIMAGE_RUNTIME` to a local x86_64 type 2 runtime.

## updates

the launcher checks in the background at startup. run `ttr-launcher --check-update` for a manual check. local builds compare the official linux revision. github builds link to newer releases from the public repository that built them. updates require manual installation.

github actions checks the official revision every six hours and builds on pushes to main or manual dispatch. filenames use the official launcher version. github actions detects the repository and uses its run number as the package revision. published releases include all four packages and SHA256SUMS.
