"""python3 speak.py LANG [ID…]   records the films' words with a synthetic voice, on this computer (README.md in this folder).
Without an ID: every film that has no recording yet, or whose words have changed.

Writes web/voice/LANG/ID.mp3 and web/voice/LANG.json: {ID: {"from": the film's time when each caption begins,
"points": pairs of a time in the recording and the film's time that belongs to it, "mark": see captions.mjs}}. The film follows the recording."""
import fcntl, json, os, subprocess, sys
from pathlib import Path
import lameenc
import numpy as np
import sherpa_onnx as sherpa

HERE = Path(__file__).parent
WEB = HERE.parents[2] / "web"
MODELS = Path(os.environ.get("VOICES", HERE / "models"))
RATE = 24000
GAP, REST = .3, .7  # least silence after a caption and after a paragraph, in seconds
VOICES = {  # model, number of the speaker, speed
    "en": ("kokoro-multi-lang-v1_0", 16, .92),
    "fa": ("matcha-tts-fa_en-khadijah", 0, 1),
}


def load(name, lang):
    at = MODELS / name
    file = lambda n: str(at / n)
    if lang == "en":
        model = dict(kokoro=sherpa.OfflineTtsKokoroModelConfig(model=file("model.onnx"), voices=file("voices.bin"), tokens=file("tokens.txt"), data_dir=file("espeak-ng-data"), lexicon=file("lexicon-gb-en.txt")))
    else:
        model = dict(matcha=sherpa.OfflineTtsMatchaModelConfig(acoustic_model=file("model.onnx"), vocoder=file("vocos-22khz-univ.onnx"), tokens=file("tokens.txt"), data_dir=file("espeak-ng-data")))
    return sherpa.OfflineTts(sherpa.OfflineTtsConfig(model=sherpa.OfflineTtsModelConfig(num_threads=int(os.environ.get("THREADS", 2)), **model)))


def say(voice, text, speaker, speed):
    """The spoken text at RATE, without the silence around it and equally loud each time."""
    sound = voice.generate(text, sid=speaker, speed=speed)
    x, rate = np.array(sound.samples), sound.sample_rate
    loud = np.flatnonzero(np.abs(x) > .01)
    if not len(loud):
        raise SystemExit(f"no sound for: {text}")
    x = x[max(0, loud[0] - rate // 50):loud[-1] + rate // 12]
    x = np.interp(np.arange(int(len(x) * RATE / rate)) * rate / RATE, np.arange(len(x)), x)
    return np.clip(x * .1 / np.sqrt((x ** 2).mean()), -.98, .98)


def record(film, speak):
    """Speaks a film's captions, each paragraph in its own time. A paragraph that needs longer than the film gives it makes the film wait."""
    parts, points, starts, now = [], [[0, 0]], [], 0
    paragraphs = {}
    for c in film["captions"]:
        paragraphs.setdefault(c["paragraph"], []).append(c)
    for i, said in enumerate(paragraphs.values()):
        begin, end = said[0]["from"], said[-1]["to"]
        rest = begin - points[-1][1]
        parts.append(np.zeros(int(rest * RATE)))
        now += rest
        points.append([now, begin])
        sounds = [speak(c.get("say") or c["text"]) for c in said]
        need = sum(len(s) for s in sounds) / RATE
        gap = max(GAP, min(REST + .5, (end - begin - need) / len(said)))
        lasts = max(end - begin, need + gap * len(said))
        at = 0
        for s in sounds:
            starts.append(begin + at * (end - begin) / lasts)
            parts += [s, np.zeros(int(gap * RATE))]
            at += len(s) / RATE + gap
        parts.append(np.zeros(max(0, int((lasts - at) * RATE))))
        now += lasts
        points.append([now, end])
    points.append([now + film["length"] - end, film["length"]])
    return np.concatenate(parts), {"from": [round(t, 2) for t in starts], "points": [[round(a, 2), round(b, 2)] for a, b in points]}


def mp3(x, kilobits=40):
    encoder = lameenc.Encoder()
    encoder.set_bit_rate(kilobits)
    encoder.set_in_sample_rate(RATE)
    encoder.set_channels(1)
    encoder.set_quality(2)
    return bytes(encoder.encode((x * 32767).astype("<i2").tobytes()) + encoder.flush())


if __name__ == "__main__":
    lang, *ids = sys.argv[1:]
    films = json.loads(subprocess.run(["node", HERE / "captions.mjs", lang, *ids], check=True, capture_output=True, text=True).stdout)
    name, speaker, speed = VOICES[lang]
    index = WEB / "voice" / f"{lang}.json"
    times = json.loads(index.read_text()) if index.exists() else {}
    if not ids:  # only what is missing or no longer fits
        films = {id: film for id, film in films.items() if times.get(id, {}).get("mark") != film["mark"]}
    voice = load(name, lang) if films else None
    (WEB / "voice" / lang).mkdir(parents=True, exist_ok=True)
    for id, film in films.items():
        sound, said = record(film, lambda text: say(voice, text, speaker, speed))
        (WEB / "voice" / lang / f"{id}.mp3").write_bytes(mp3(sound))
        with open(WEB / "voice" / f".{lang}.lock", "w") as lock:  # another run may have added films meanwhile
            fcntl.flock(lock, fcntl.LOCK_EX)
            times = json.loads(index.read_text()) if index.exists() else {}
            times[id] = {**said, "mark": film["mark"]}
            index.write_text(json.dumps(dict(sorted(times.items())), separators=(",", ":")) + "\n")
        print(id, f"{len(sound) / RATE:.0f} s, the film {film['length']:.0f} s", flush=True)
