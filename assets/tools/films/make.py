"""Makes the films of the app: draws their pieces, packs them, and saves them in web/films.

    python3 make.py                 all films (about an hour)
    python3 make.py zal rostam      only these

Needs the same as ../paintings/paint.py. Each film is a file in stories/; see README.md there for how to write one.
"""
import importlib, json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
FILMS = HERE.parents[2] / "web" / "films"
sys.path[:0] = [str(HERE), str(HERE / "stories")]
import stage, puppets  # noqa: E402


def picture(png, avif, quality):
    from PIL import Image
    Image.open(png).save(avif, quality=quality, speed=5, subsampling="4:4:4", advanced={"tune-content": "screen"})


def make(name):
    puppets.Person.count = 0  # sets the rhythm of the figures: a film must not depend on those made before it
    if name == "border":
        import sets
        stage.lib.defs.clear()
        drawings, data = list(stage.Film.drawings(sets.border())), None
    else:
        film = importlib.import_module(name.replace("-", "_")).film()
        data = film.data()
        drawings = list(film.drawings())
    (OUT / f"{name}.pieces.json").write_text(json.dumps(drawings))
    (OUT / f"{name}.film.json").write_text(json.dumps(data))
    subprocess.run(["node", "pack.mjs", f"out/{name}"], cwd=HERE, check=True)
    if name == "border":
        picture(OUT / "border-1.png", FILMS / "border.avif", 60)
        return "border"
    data["parts"] = json.loads((OUT / f"{name}.places.json").read_text())
    sheets = [f"{name}-{i + 1}" for i in range(1 + max(p[0] for p in data["parts"]))]
    data["sheets"] = [f"{s}.avif" for s in sheets]
    for old in FILMS.glob(f"{name}-[0-9].avif"):
        old.unlink()
    for s in sheets:
        picture(OUT / f"{s}.png", FILMS / f"{s}.avif", 50)
    text = json.dumps(data, separators=(",", ":"))
    assert not re.search("NaN|Infinity", text), name
    (FILMS / f"{name}.json").write_text(text)
    size = sum((FILMS / f"{s}.avif").stat().st_size for s in sheets)
    return f"{name}: {data['length']:.0f} s, {len(data['parts'])} pieces, {len(sheets)} sheets, {size // 1024} + {len(text) // 1024} KB"


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    FILMS.mkdir(exist_ok=True)
    names = sys.argv[1:] or ["border"] + sorted(p.stem.replace("_", "-") for p in (HERE / "stories").glob("*.py"))
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        for line in pool.map(make, names):
            print(line, flush=True)
    (FILMS / "list.json").write_text(json.dumps(sorted(p.stem for p in FILMS.glob("*.json") if p.stem != "list")))
