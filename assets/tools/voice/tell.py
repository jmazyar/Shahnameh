"""python3 tell.py LANG [ID…]   reads the long stories aloud with a synthetic voice, on this computer (README.md in this folder).
Without an ID: every story that has no recording yet, or whose words have changed.

Writes web/listen/LANG/ID.mp3 and web/listen/LANG.json: {ID: {"seconds": length, "from": the second when each paragraph begins, "mark": of the words and the voice}}.
Persian is read from tell-fa/ID.txt, the same paragraphs with their vowels; `python3 tell.py check [ID…]` compares its letters with the story."""
import fcntl, json, re, sys, zlib
from pathlib import Path

HERE = Path(__file__).parent
WEB = HERE.parents[2] / "web"
PAUSE, REST, LEAD = .32, .85, .25  # silence after a sentence, after a paragraph and at the beginning, in seconds
SENTENCE = re.compile(r"(?<=[.!?؟…])[”»’\"]*\s+")
letters = lambda text: re.sub(r"[^\w]|[\u064b-\u0655\u0670\u200c_]", "", text.replace("ۀ", "ه").replace("أ", "ا"))


def sentences(paragraph):
    ends = [m.end() for m in SENTENCE.finditer(paragraph)]
    return [s for a, b in zip([0, *ends], [*ends, None]) if re.search(r"\w", s := paragraph[a:b].strip())]


def told(lang, id, text):
    """The paragraphs as the voice has to read them; None while the reading copy is missing."""
    copy = HERE / f"tell-{lang}" / f"{id}.txt"
    if not copy.parent.exists():
        return text
    return copy.read_text("utf8").strip().split("\n") if copy.exists() else None


def check(ids, stories):
    wrong = 0
    for id in ids or stories:
        lines, text = told("fa", id, stories[id]["text"]), stories[id]["text"]
        if lines is None or len(lines) != len(text):
            print(id, "missing" if lines is None else f"{len(lines)} lines for {len(text)} paragraphs"); wrong += 1
            continue
        for i, (a, b) in enumerate(zip(text, lines), 1):
            if letters(a) != letters(b):
                x, y = a.split(), b.split()
                at = next((k for k, (p, q) in enumerate(zip(x, y)) if letters(p) != letters(q)), min(len(x), len(y)))
                print(f"{id} line {i}, word {at + 1}: {' '.join(x[at:at + 4])} | {' '.join(y[at:at + 4])}"); wrong += 1
            bare = [w for w in re.findall(r"[\w\u064b-\u0655\u0670]+", b) if len(letters(w)) > 3 and not re.search(r"[\u064b-\u0652\u0670]", w) and not re.search("[اویآ]", w)]
            if bare:
                print(f"{id} line {i}, no vowels: {' '.join(bare[:6])}"); wrong += 1
    return wrong


if __name__ == "__main__":
    lang, *ids = sys.argv[1:]
    stories = json.loads((WEB / "data" / "stories" / f"{'fa' if lang == 'check' else lang}.json").read_text("utf8"))
    stories = {id: s if isinstance(s, dict) else {"text": s} for id, s in stories.get("stories", stories).items()}
    if lang == "check":
        sys.exit(bool(check(ids, stories)))
    import numpy as np, speak
    folder, index = WEB / "listen" / lang, WEB / "listen" / f"{lang}.json"
    folder.mkdir(parents=True, exist_ok=True)
    known = lambda: json.loads(index.read_text()) if index.exists() else {}
    name, speaker, speed = speak.VOICES[lang]
    voice, silence = None, lambda s: np.zeros(int(s * speak.RATE), "float32")
    for id in ids or stories:
        lines = told(lang, id, stories[id]["text"])
        mark = lines and zlib.crc32("\n".join([name, str(speaker), str(speed), *lines]).encode())
        if not lines or (known().get(id, {}).get("mark") == mark and (folder / f"{id}.mp3").exists()):
            continue
        voice = voice or speak.load(name, lang)
        parts, begins, now = [silence(LEAD)], [], LEAD
        for line in lines:
            begins.append(round(now, 1))
            for sentence in sentences(line):
                parts += [speak.say(voice, sentence, speaker, speed).astype("float32"), silence(PAUSE)]
                now += (len(parts[-2]) + len(parts[-1])) / speak.RATE
            parts.append(silence(REST - PAUSE)); now += REST - PAUSE
        (folder / f"{id}.mp3").write_bytes(speak.mp3(np.concatenate(parts), 32))
        with open(folder.parent / f".{lang}.lock", "w") as lock:  # several runs may write at the same time
            fcntl.flock(lock, fcntl.LOCK_EX)
            all = {**known(), id: {"seconds": round(now, 1), "from": begins, "mark": mark}}
            index.write_text(json.dumps({k: all[k] for k in stories if k in all}, separators=(",", ":")) + "\n")
        print(id, f"{now:.0f} s", flush=True)
