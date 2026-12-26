# ttr launcher

run `./build` on x86_64 linux with flatpak, bash, binutils, tar, appimagetool and nfpm installed. the build installs the supplied reference into your user flatpak installation. use a fresh build account to avoid conflicts with existing installs. set APPIMAGE_RUNTIME to a local type 2 runtime file for offline appimage creation.

to package a previously extracted runtime, run `./build /absolute/path/to/export`. the export needs app/, usr/ and a command file containing the launcher command from flatpak metadata.

check dist/ for the appimage, deb, rpm, arch package and readelf reports. the reports cover the launcher files. game files downloaded later need separate inspection.

the packages need bash and bubblewrap with working user namespaces. the appimage also needs these on the host. bubblewrap maps the bundled runtime onto /usr and the launcher onto /app. it exposes host devices and writable home directories. this does not reproduce flatpak sandbox permissions.

only a test executable has run with the bundled loader and libc. the actual launcher, runtime layout, graphics drivers, desktop integration and native package installs remain unverified. assume opengl and x11 or xwayland are still needed.
