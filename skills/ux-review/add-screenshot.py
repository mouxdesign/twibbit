#!/usr/bin/env python3
"""Put the builder's real screenshot into a UX review, as the Today screen.

Usage:
  python3 add-screenshot.py ux-review-app.html SCREEN IMAGE [BOXES.json]

SCREEN  the screen number in the review, starting at 1
IMAGE   the screenshot: PNG, JPEG or WebP
BOXES   optional. A JSON object that maps a block id to the pixel box around it
        on the screenshot, as [left, top, right, bottom]. Example:
        {"notice": [28, 948, 856, 1080], "button": [36, 1780, 862, 1892]}
        A change or note shows its number on a box when it lists that block id.

The image is stored inside the HTML, so the page still opens on its own with no
network requests. Needs Python 3 only.
"""
import base64, json, re, struct, sys

MAX_BYTES = 3 * 1024 * 1024


def size_of(data):
    """Width and height of a PNG, JPEG or WebP, read from its header."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "png", struct.unpack(">II", data[16:24])
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X":
            w = int.from_bytes(data[24:27], "little") + 1
            h = int.from_bytes(data[27:30], "little") + 1
            return "webp", (w, h)
        if chunk == b"VP8 ":
            w, h = struct.unpack("<HH", data[26:30])
            return "webp", (w & 0x3FFF, h & 0x3FFF)
        if chunk == b"VP8L":
            b = int.from_bytes(data[21:25], "little")
            return "webp", ((b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1)
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return "jpeg", (w, h)
            i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    sys.exit("The image must be a PNG, JPEG or WebP file.")


def mark_updated(page):
    """Write the stamp file an open review page watches, so it reloads by itself. Same as mark-updated.py."""
    import datetime
    from pathlib import Path
    page = Path(page)
    stamp = datetime.datetime.now().isoformat(timespec="milliseconds")
    page.with_name(page.stem + ".live.js").write_text(f'window.TWIBBIT_REV="{stamp}";\n', encoding="utf-8")


def main():
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    page, screen, image = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    raw = open(image, "rb").read()
    if len(raw) > MAX_BYTES:
        sys.exit("The image is over 3 MB. Save a smaller copy, for example as JPEG or WebP, and try again.")
    kind, (w, h) = size_of(raw)

    boxes = {}
    if len(sys.argv) == 5:
        for bid, b in json.load(open(sys.argv[4], encoding="utf-8")).items():
            l, t, r, btm = [float(v) for v in b]
            boxes[bid] = [round(l / w * 100, 2), round(t / h * 100, 2),
                          round((r - l) / w * 100, 2), round((btm - t) / h * 100, 2)]

    html = open(page, encoding="utf-8").read()
    m = re.search(r'(<script type="application/json" id="data">\n?)(.*?)(\n?</script>)', html, re.S)
    if not m:
        sys.exit("No data block found. Is this a page made from review-template.html?")
    data = json.loads(m.group(2))
    if not 1 <= screen <= len(data["screens"]):
        sys.exit(f"The review has {len(data['screens'])} screen(s). Pick a number from 1.")
    s = data["screens"][screen - 1]
    known = {b["id"] for b in s.get("today", {}).get("blocks", [])}
    unknown = sorted(set(boxes) - known)
    if unknown:
        print("Note: these ids are not in the Today blocks, so no change can point at them yet:", ", ".join(unknown))
    s["shot"] = {
        "img": f"data:image/{kind};base64," + base64.b64encode(raw).decode(),
        "alt": "Today: the real " + s.get("name", "") + " screen",
        "boxes": boxes,
    }
    payload = json.dumps(data, indent=1, ensure_ascii=False).replace("<", "\\u003c")
    html = html[:m.start(2)] + payload + html[m.end(2):]
    open(page, "w", encoding="utf-8").write(html)
    mark_updated(page)
    print(f"Added the screenshot ({w} x {h}) to screen {screen} with {len(boxes)} outline box(es).")


if __name__ == "__main__":
    main()
