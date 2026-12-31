# share.py — the pictures that messengers show with a link to the app or a story: web/img/share/ID.jpg. Many of them cannot read AVIF.
#   python3 paintings/share.py               # all, a few seconds. Run it after a painting has changed.
#   python3 paintings/share.py yemen shirin  # only these
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageOps

WEB = Path(__file__).resolve().parents[3] / "web"


def share(name):
    out = WEB / "img/share" / f"{name}.jpg"
    if name == "app":
        picture = ImageOps.fit(Image.open(WEB / "img/hero.avif").convert("RGB"), (1200, 630), Image.LANCZOS)
    else:
        picture = Image.open(WEB / f"img/{name}.avif").convert("RGB").resize((500, 700), Image.LANCZOS)
    picture.save(out, quality=76, optimize=True, progressive=True)


if __name__ == "__main__":
    (WEB / "img/share").mkdir(exist_ok=True)
    names = sys.argv[1:] or ["app"] + [s["id"] for s in json.loads((WEB / "data/index.json").read_text("utf8"))["stories"]]
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(share, names))
    print(f"{len(names)} saved")
