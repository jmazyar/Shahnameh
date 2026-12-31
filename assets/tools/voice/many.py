"""python3 many.py part N OF    records part N of OF (1 … OF) of all films and stories, in as many programs as there are processors
python3 many.py join FOLDER   puts the parts, one in each folder there, together in web/voice and web/listen

For the workflow "Record the voices", which shares the work between many computers. Every recording is made anew."""
import json, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
WEB = HERE.parents[2] / "web"
WORK = {"en": 6, "fa": 1}  # how long a voice needs for the same text, compared with the other


def jobs():
    """(work, program, language, ID) for every recording; the largest first."""
    all = []
    for lang, slow in WORK.items():
        films = json.loads((WEB / "data" / "tales" / f"{lang}.json").read_text("utf8"))["stories"]
        stories = json.loads((WEB / "data" / "stories" / f"{lang}.json").read_text("utf8"))
        all += [(slow * len("".join(films[id]["text"])), "speak.py", lang, id) for id in json.loads((WEB / "films" / "list.json").read_text())]
        all += [(slow * len("".join(text)), "tell.py", lang, id) for id, text in stories.items()]
    return sorted(all, reverse=True)


def share(count):
    """All recordings in this many heaps of about the same work."""
    heaps = [[0, []] for _ in range(count)]
    for work, *job in jobs():
        least = min(heaps, key=lambda heap: heap[0])
        least[0] += work
        least[1].append(job)
    return [heap for _, heap in heaps]


def record(heap):
    """Starts one shell that records a heap: one program after the other, each with all its IDs, so that a voice is loaded only once."""
    calls = {}
    for program, lang, id in heap:
        calls.setdefault((program, lang), []).append(id)
    lines = [f"'{sys.executable}' {program} {lang} {' '.join(ids)}" for (program, lang), ids in calls.items()]
    return subprocess.Popen(["bash", "-ec", "\n".join(lines)], cwd=HERE, env={**os.environ, "THREADS": "1", "OMP_NUM_THREADS": "1"})


if __name__ == "__main__":
    if sys.argv[1] == "part":
        number, count = int(sys.argv[2]), int(sys.argv[3])
        for folder in ("voice", "listen"):
            shutil.rmtree(WEB / folder, ignore_errors=True)
        cores = os.cpu_count()
        running = [record(heap) for heap in share(count * cores)[number - 1::count]]
        sys.exit(max([process.wait() for process in running]))
    parts = sorted(Path(sys.argv[2]).iterdir())
    for folder in ("voice", "listen"):
        for lang in WORK:
            index = {}
            (WEB / folder / lang).mkdir(parents=True, exist_ok=True)
            for part in parts:
                if (part / folder / f"{lang}.json").exists():
                    index |= json.loads((part / folder / f"{lang}.json").read_text())
                    for file in (part / folder / lang).glob("*.mp3"):
                        shutil.copy(file, WEB / folder / lang)
            wanted = {id for _, program, its, id in jobs() if its == lang and (program == "speak.py") == (folder == "voice")}
            if set(index) != wanted:
                sys.exit(f"{folder}/{lang}: missing {sorted(wanted - set(index))}")
            (WEB / folder / f"{lang}.json").write_text(json.dumps(dict(sorted(index.items())), separators=(",", ":")) + "\n")
            print(folder, lang, len(index), "recordings")
