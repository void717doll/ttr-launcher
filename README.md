# ttr launcher

run `./build` on x86_64 linux with ostree, curl, bash, coreutils, binutils, appimagetool and nfpm installed. the build uses the supplied repository reference to pull the signed stable launcher and its base runtime. it assumes the stable branch and a flathub runtime. neither flatpak nor bubblewrap is required.

for a local build, run `./build /absolute/path/to/export`. supply app/, usr/ and a command file containing the launcher command from the application metadata. set APPIMAGE_RUNTIME to a local type 2 runtime file for offline appimage creation.

check dist/ for the appimage, deb, rpm, arch package and readelf reports. the reports cover launcher files only. game files downloaded later need separate inspection.

AppRun starts a dynamically linked x86_64 executable with the bundled loader and library paths. it runs with your normal user permissions. bash, coreutils and host graphics support are required. assume opengl and x11 or xwayland are still needed.

only a test executable has run. repository pulls, native packages, the launcher and the game remain unverified. scripts, absolute /app paths, runtime extensions and subprocesses may require further changes.
