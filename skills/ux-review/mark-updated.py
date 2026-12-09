#!/usr/bin/env python3
"""Tell an open UX review page that it changed, so it reloads by itself.

Usage:  python3 mark-updated.py ux-review-app.html

Writes ux-review-app.live.js next to the page, holding only the time of this save.
The open page checks that file every second or so and reloads when the time changes,
keeping the reader on the same step. No server, nothing else is read or written.
If the file is missing, the page works as an ordinary page. Needs Python 3 only.
"""
import datetime, sys
from pathlib import Path


def mark(page):
    page = Path(page)
    stamp = datetime.datetime.now().isoformat(timespec="milliseconds")
    live = page.with_name(page.stem + ".live.js")
    live.write_text(f'window.TWIBBIT_REV="{stamp}";\n', encoding="utf-8")
    return live


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(f"Updated {mark(sys.argv[1]).name}. An open review page reloads by itself.")
