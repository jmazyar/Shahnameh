"""Finds old paintings for the stories in the open collection of the Metropolitan Museum of Art, and adds them.

    python3 miniature.py find Rustam Rakhsh     lists free pages of the poem with these words, by their number
    python3 miniature.py add rakhsh 452419      saves web/miniatures/rakhsh.avif and prints the start of its line for src/miniatures.txt

Needs Python 3 with Pillow 11.3 or newer. In the line, write the place in the short form of the other lines, and what is seen in English and Persian.
"""
import io, json, sys, time, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image

API = "https://collectionapi.metmuseum.org/public/collection/"
OUT = Path(__file__).resolve().parents[3] / "web" / "miniatures"
WIDEST = 1100


def load(address):
    for wait in (1, 3, 0):
        try:
            return urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(address, safe=":/?&=%+"), headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
        except OSError as error:
            problem = error
            time.sleep(wait)
    raise SystemExit(f"{address}: {problem}")


def find(*words):
    ids = json.loads(load(f"{API}v1.1/search?hasImages=true&q={'+'.join(['Shahnama', *words])}"))["objectIDs"] or []
    for number in ids[:40]:
        page = json.loads(load(f"{API}v1/objects/{number}"))
        if page.get("isPublicDomain") and page.get("primaryImage") and "shahnam" in f"{page['title']} {page.get('creditLine')}".lower():
            print(number, page["title"], page["objectDate"], sep=" | ", flush=True)


def add(story, number):
    page = json.loads(load(f"{API}v1/objects/{number}"))
    if not page.get("isPublicDomain"):
        raise SystemExit("This page is not free to use.")
    picture = Image.open(io.BytesIO(load(page["primaryImage"]))).convert("RGB")
    wide = min(WIDEST, picture.width)
    high = round(picture.height * wide / picture.width)
    picture.resize((wide, high), Image.LANCZOS).save(OUT / f"{story}.avif", quality=55, speed=6)
    print(f"{story}|{number}|{wide}|{high}|PLACE YEARS|   ({page['title']}, {page['objectDate']})")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("find", "add") or (sys.argv[1] == "add" and len(sys.argv) != 4):
        raise SystemExit(__doc__)
    {"find": find, "add": add}[sys.argv[1]](*sys.argv[2:])
