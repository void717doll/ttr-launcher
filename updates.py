import os
import re
import sys
from threading import Thread

import httpx

REF = "https://cdn.toontownrewritten.com/flatpak/refs/heads/app/com.toontownrewritten.Launcher/x86_64/master"


def check(get=httpx.get):
    repo = os.environ["TTR_RELEASE_REPO"]
    if not repo:
        response = get(REF, timeout=5)
        response.raise_for_status()
        revision = response.text.strip()
        if not re.fullmatch("[0-9a-f]{64}", revision):
            raise ValueError("invalid launcher revision")
        return "upstream" if revision != os.environ["TTR_REVISION"] else None

    response = get(f"https://api.github.com/repos/{repo}/releases/latest", timeout=5)
    response.raise_for_status()
    tag = response.json()["tag_name"]
    if not re.fullmatch(r"v[0-9]+(?:\.[0-9]+){2,3}", tag):
        raise ValueError("invalid release tag")
    latest = tuple(map(int, tag[1:].split(".")))
    current = tuple(map(int, os.environ["TTR_BUILD"].split(".")))
    return tag if latest > current else None


def watch(label):
    from PySide2.QtCore import QObject, Signal, Slot

    class Checker(QObject):
        available = Signal(str)

        def run(self):
            try:
                update = check()
            except (httpx.HTTPError, ValueError, KeyError, TypeError):
                return
            if update:
                self.available.emit(update)

        @Slot(str)
        def show_update(self, update):
            if update == "upstream":
                label.setText("Launcher update available")
                label.setToolTip("Rebuild the launcher to get the latest version.")
            else:
                repo = os.environ["TTR_RELEASE_REPO"]
                url = f"https://github.com/{repo}/releases/tag/{update}"
                del (
                    label.mouseReleaseEvent
                )  # restore qt link handling instead of panel dragging
                label.setOpenExternalLinks(True)
                label.setText(
                    f'<a style="color:white" href="{url}">Update to {update}</a>'
                )

    checker = Checker(label)
    checker.available.connect(checker.show_update)
    Thread(target=checker.run, daemon=True).start()


if __name__ == "__main__":
    try:
        update = check()
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        sys.exit("launcher update check failed")
    if update == "upstream":
        print("upstream launcher changed. rebuild with ./build")
    elif update:
        print(
            f"https://github.com/{os.environ['TTR_RELEASE_REPO']}/releases/tag/{update}"
        )
    else:
        print("launcher is up to date")
