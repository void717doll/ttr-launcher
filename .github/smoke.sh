#!/bin/bash
set -eu
if command -v dpkg >/dev/null; then
    dpkg -i /packages/*.deb
else
    dnf -y --disable-repo="*" install /packages/*.rpm
fi

export XDG_DATA_HOME=$(mktemp -d)
export QT_QPA_PLATFORM=offscreen
status=0
timeout 8 ttr-launcher || status=$?
test "$status" = 124
grep -h 'Starting v' "$XDG_DATA_HOME"/ttr-launcher/logs_launcher/*.log
