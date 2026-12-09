#!/usr/bin/env python3
"""Put Bitcoin Design Guide screens into a Twibbit UX review. Standard library only, no network.

List the screens for one or more flows:
    python3 add-guide-screens.py --list receive fees

Add up to four chosen screens to a review:
    python3 add-guide-screens.py ux-review-app.html picks.json

picks.json: [{"file": "receive/requesting--SetupFee@2x.png",
              "why": "Your case: no channel yet",
              "points": ["The fee is stated before sharing"]}]
"""
import base64, json, re, sys
from pathlib import Path

LIBRARY = Path(__file__).resolve().parent / "guide-screens"
DATA = re.compile(r'(<script type="application/json" id="data">\n)(.*?)(</script>)', re.S)
TYPES = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp", ".svg": "svg+xml"}
CREDIT = "Guide images: Bitcoin Design Community, CC BY 4.0."


def screens():
    index = json.loads((LIBRARY / "index.json").read_text(encoding="utf-8"))
    found = {}
    for item in index["screens"]:
        found.setdefault(item["local"], item)
    return found


def main(args):
    known = screens()
    if args[:1] == ["--list"]:
        flows = args[1:] or sorted({s["flow"] for s in known.values()})
        for name, item in known.items():
            if item["flow"] in flows:
                print(f'{name} | {item["caption"] or item["alt"]}')
        return 0
    if len(args) != 2:
        print(__doc__)
        return 2
    review = Path(args[0])
    picks = json.loads(Path(args[1]).read_text(encoding="utf-8"))
    if not 1 <= len(picks) <= 4:
        print("Choose one to four screens.")
        return 1
    guide = []
    for pick in picks:
        item = known.get(pick.get("file"))
        if not item:
            print(f'Not in the library: {pick.get("file")}')
            return 1
        image = LIBRARY / item["local"]
        encoded = base64.b64encode(image.read_bytes()).decode("ascii")
        page = item["url"].rstrip("/").rsplit("/", 1)[-1].replace("-", " ").capitalize()
        guide.append({
            "img": f"data:image/{TYPES[image.suffix.lower()]};base64,{encoded}",
            "alt": item["alt"] or item["caption"],
            "why": pick.get("why") or item["caption"],
            "points": pick.get("points", []),
            "link": {"label": f"Guide: {page}", "url": item["url"]},
        })
    html = review.read_text(encoding="utf-8")
    matches = list(DATA.finditer(html))
    if not matches:
        print("No data block found in the review.")
        return 1
    match = matches[-1]
    data = json.loads(match.group(2))
    data["guide"] = guide
    if CREDIT not in data.get("footer", ""):
        data["footer"] = (data.get("footer", "") + " " + CREDIT).strip()
    block = json.dumps(data, indent=1).replace("<", "\\u003c") + "\n"
    review.write_text(html[:match.start(2)] + block + html[match.end(2):], encoding="utf-8")
    mark_updated(review)
    print(f"Added {len(guide)} Guide screens to {review.name}.")
    return 0


def mark_updated(page):
    """Write the stamp file an open review page watches, so it reloads by itself. Same as mark-updated.py."""
    import datetime
    from pathlib import Path
    page = Path(page)
    stamp = datetime.datetime.now().isoformat(timespec="milliseconds")
    page.with_name(page.stem + ".live.js").write_text(f'window.TWIBBIT_REV="{stamp}";\n', encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
