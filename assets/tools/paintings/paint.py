"""Paints the pictures of the app: draws them as SVG, turns those into images, and saves them in web/img.

    python3 paint.py                  all pictures (about 15 minutes)
    python3 paint.py yemen shirin     only these stories (also: hero, extras, paper, icon, maskable, mark)

Needs Python 3 with Pillow 11.3 or newer, and `npm ci && npx playwright install chromium` in assets/.
"""
import os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEB = HERE.parents[2] / "web"
OUT = HERE / "out"

import episodes, gilded, icons, more, pages, scenes, tales  # noqa: E402

FIRST = {  # story: the function in scenes.py that draws it; all others are in more.py, episodes.py, tales.py and pages.py
    "zahhak": "plate_zahhak", "zal": "plate_zal", "seven-labours": "plate_div", "flying-throne": "plate_flight",
    "sohrab": "plate_sohrab", "siavash-fire": "plate_fire", "bizhan": "plate_bizhan", "esfandiar": "plate_esfandiar",
    "bahram-dragon": "plate_bahram", "chess": "plate_chess", "shirin": "plate_shirin", "hero": "hero", "extras": "extras",
}


def draw(name):
    """Writes out/NAME.svg. The random numbers start from the name, so a picture always comes out the same."""
    if name not in icons.ICONS:
        gilded.use(name)
    function = FIRST.get(name)
    seed = sum(map(ord, function)) if function else sum(map(ord, name)) * 7
    scenes.R.seed(seed)
    if name == "paper":
        gilded.paper_sheet()
    elif function:
        getattr(scenes, function)()
    elif name in more.D:
        more.D[name]()
    else:
        icons.paint(name)


def save(name):
    from PIL import Image
    if name == "extras":  # used as they are
        (WEB / "img" / "band.svg").write_bytes((OUT / "band.svg").read_bytes())
        return
    picture = Image.open(OUT / f"{name}.png").convert("RGB")
    if name in icons.ICONS:
        for size in icons.ICONS[name]:
            picture.resize((size, size), Image.LANCZOS).save(WEB / "icons" / f"{name}-{size}.png", optimize=True)
        return
    sizes =  [("", 2200, 949, 58)] if name == "hero" else [("", 1000, 1400, 45)] if name == "paper" else [("", 1000, 1400, 56), ("-small", 440, 616, 52)]
    for end, width, height, quality in sizes:
        picture.resize((width, height), Image.LANCZOS).save(WEB / "img" / f"{name}{end}.avif", quality=quality, speed=5, subsampling="4:4:4", advanced={"tune-content": "screen"})  # flat colours, fine patterns


if __name__ == "__main__":
    every = [*FIRST, "paper", *more.D, *icons.ICONS]
    names = sys.argv[1:] or every
    if unknown := set(names) - set(every):
        sys.exit(f"No such picture: {', '.join(sorted(unknown))}")
    OUT.mkdir(exist_ok=True)
    workers = min(4, os.cpu_count() or 1)
    with ProcessPoolExecutor(workers) as pool:
        list(pool.map(draw, names))
    subprocess.run(["node", HERE / "render.mjs", *(n for n in names if n != "extras")], check=True)
    with ProcessPoolExecutor(workers) as pool:
        list(pool.map(save, names))
    print(f"{len(names)} saved in {WEB / 'img'}")
