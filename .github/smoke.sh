#!/bin/bash
set -eu
if [[ $# == 0 ]]; then
    set -- ttr-launcher
    if command -v dpkg >/dev/null; then
        dpkg -i /packages/*.deb
    else
        dnf -y --disable-repo="*" install /packages/*.rpm
    fi
fi

export XDG_DATA_HOME=$(mktemp -d)
export QT_QPA_PLATFORM=offscreen
status=0
timeout 8 "$@" || status=$?
test "$status" = 124
grep -h 'Starting v' "$XDG_DATA_HOME"/ttr-launcher/logs_launcher/*.log
