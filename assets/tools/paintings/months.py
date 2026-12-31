# months.py — scales the paintings of the calendar for the app.
#   python3 paintings/months.py FOLDER
# FOLDER has 1.png to 12.png (Farvardin to Esfand), 3:2, and spring.png, summer.png, autumn.png and winter.png, 3:1, all with a
# transparent background. They were painted with AI, each with its own scene, and are not kept here: the project has only the
# finished pictures in web/img/months.
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parents[3] / "web/img/months"


def save(name, end, size, quality):
    picture = Image.open(Path(sys.argv[1]) / f"{name}.png").convert("RGBA").resize(size, Image.LANCZOS)
    picture.save(OUT / f"{name}{end}.avif", quality=quality, speed=4)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Say which folder: python3 paintings/months.py FOLDER")
    jobs = [(m, end, size, q) for m in range(1, 13) for end, size, q in (("", (1200, 800), 58), ("-small", (480, 320), 55))]
    jobs += [(s, "", (1800, 600), 58) for s in ("spring", "summer", "autumn", "winter")]
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda job: save(*job), jobs))
