"""stage.py — the words that the films are written with: pieces, movements, shots, and saving them for web/js/film.js.

Coordinates are those of the paintings: a person is about 250 high. The stage is 1600 × 900, times are seconds in the shot.
"""
import math, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "paintings"))
import lib  # noqa: E402

W, H = 1600, 900
LINEAR, SOFT, IN, OUT, JUMP, BACK = range(6)
# Letters read in a second, for each language: a paragraph stays as long as the slower needs.
PACE = {"en": 14, "fa": 13}


class Node:
    """A piece of the picture with everything that hangs on it. `behind` puts it behind the piece it hangs on."""

    def __init__(self, art=None, x=0, y=0, r=0, s=1, sx=1, sy=1, o=1, k=0, depth=1, behind=False, over=False, size=1.1, wave=None, glow=None, dust=None, gate=None, wash=None, kids=()):
        self.art, self.size, self.at = art, size, dict(x=x, y=y, r=r, s=s, sx=sx, sy=sy, o=o, k=k)
        self.keys, self.swings, self.kids = {}, [], list(kids)
        self.depth, self.behind, self.over, self.wave, self.glow, self.dust, self.gate, self.wash = depth, behind, over, wave, glow, dust, gate, wash

    def add(self, *kids):
        self.kids += kids
        return self

    def to(self, t, dur=.8, ease=SOFT, **values):
        """Moves to new values, from t on, in dur seconds."""
        for name, value in values.items():
            keys = self.keys.setdefault(name, [(0, self.at[name], SOFT)])
            if t < keys[-1][0] - 1e-6:  # the new movement takes over from the one that is under way
                (t0, v0, _), (t1, v1, how) = keys[-2:]
                assert t >= t0 - 1e-6, f"{name}: a movement at {t:.2f} starts before the one before it ({t0:.2f})"
                u = (t - t0) / (t1 - t0)
                keys[-1] = (t, v0 + (v1 - v0) * (u if how == LINEAR else u * u * (3 - 2 * u)), LINEAR if how == LINEAR else SOFT)
            if t > keys[-1][0]:
                keys.append((t, keys[-1][1], LINEAR))
            keys.append((t + max(dur, .01), value, ease))
        return self

    def now(self, name):
        """Where the last movement ends."""
        return self.keys[name][-1][1] if name in self.keys else self.at[name]

    def swing(self, name, size, period, phase=0, t0=None, t1=None):
        self.swings.append([name, size, period, phase] + ([] if t0 is None else [t0, t1]))
        return self

    def show(self, t, dur=.4):
        return self.to(t, dur, o=1)

    def hide(self, t, dur=.4):
        return self.to(t, dur, o=0)

    def data(self, film):
        out = {}
        if self.art:
            out["i"] = film.part(self.art, self.size)
        for name, value in self.at.items():
            if value != (0 if name in "xyrk" else 1) and name not in self.keys:
                out[name] = num(value)
        if self.keys:
            out["K"] = {name: [[num(t), num(v)] + ([] if e == SOFT else [e]) for t, v, e in keys] for name, keys in self.keys.items()}
        if self.swings:
            out["W"] = [[w[0]] + [num(v) for v in w[1:]] for w in self.swings]
        for name in ("wave", "glow", "dust", "gate", "wash"):
            if getattr(self, name):
                out[name] = getattr(self, name)
        if self.depth != 1:
            out["d"] = self.depth
        if self.behind:
            out["z"] = 1
        if self.over:
            out["over"] = 1
        if self.kids:
            out["c"] = [kid.data(film) for kid in self.kids]
        return out


def num(v):
    v = round(float(v), 3)
    return int(v) if v == int(v) else v


def sentences(text):
    return [s.strip() for s in re.findall(r"[^.!?]+[.!?]+[”’]*\s*|[^.!?]+$", text)]


class Shot:
    def __init__(self, film, t, starts, length, sky, cut):
        self.film, self.t, self.starts, self.D, self.sky, self.cut = film, t, starts, length, sky, cut
        self.nodes, self.camera = [], Node()

    def add(self, *nodes):
        self.nodes += nodes
        return nodes[0] if len(nodes) == 1 else nodes

    def at(self, sentence, part=0):
        """When a sentence of this shot begins (part=1: ends)."""
        a, b = self.starts[sentence]
        return a + (b - a) * part

    def cam(self, *views):
        """views: (time, x, y, zoom) — x and y move the view away from the middle of the stage."""
        t, x, y, s = views[0]
        self.camera = Node(x=x, y=y, s=s)
        last = t
        for t, x, y, s in views[1:]:
            self.camera.to(last, t - last, x=x, y=y, s=s)
            last = t

    def wash(self, color, *keys):
        """A colour over everything added so far: keys are (time, strength)."""
        veil = Node(wash=color, o=keys[0][1])
        last = keys[0][0]
        for t, v in keys[1:]:
            veil.to(last, t - last, o=v)
            last = t
        return self.add(veil)


class Film:
    def __init__(self, id, ground="#1a3277"):
        self.id, self.ground, self.shots, self.parts, self.art = id, ground, [], [], {}
        lib.R.seed(sum(map(ord, id)) * 7)
        lib.defs.clear()
        tales = {lang: tale(lang, id) for lang in PACE}
        self.text = [sentences(p) for p in tales["en"]]
        self.paragraphs, t = [], .8
        for i, p in enumerate(tales["en"]):
            need = max(len(tales[lang][i]) / pace for lang, pace in PACE.items()) + .35 * len(self.text[i])
            self.paragraphs.append([t, t + need])
            t += need + .5
        self.length = t + 2.2

    def shot(self, paragraph, first=0, end=None, sky="#1a3277", cut=False):
        """A new shot for sentences first … end-1 of a paragraph (all of them when end is left out).
        first and end may lie within a sentence: 1.5 is the middle of the second one."""
        said = self.text[paragraph]
        end = len(said) if end is None else end
        a, b = self.paragraphs[paragraph]
        total = sum(len(s) + 8 for s in said)
        times = [a]
        for s in said:
            times.append(times[-1] + (b - a) * (len(s) + 8) / total)
        def when(i):
            return times[int(i)] + (times[int(i) + 1] - times[int(i)]) * (i % 1) if i % 1 else times[int(i)]
        begin = 0 if not self.shots else when(first) - (.5 if first == 0 else 0)
        if self.shots:
            before = self.shots[-1]
            assert abs(before.t + before.D - begin) < .02, f"{self.id}: the shots before paragraph {paragraph}, sentence {first} do not reach it"
        last = paragraph == len(self.text) - 1 and end == len(said)
        starts = [(max(times[i], when(first)) - begin, min(times[i + 1], when(end)) - begin) for i in range(int(first), math.ceil(end))]
        shot = Shot(self, begin, starts, (self.length if last else when(end)) - begin, sky, cut)
        self.shots.append(shot)
        return shot

    def part(self, art, size):
        key = (art, size)
        if key not in self.art:
            self.art[key] = len(self.parts)
            self.parts.append(dict(svg=art, size=size))
        return self.art[key]

    def data(self):
        shots = []
        for s in self.shots:
            one = dict(t=num(s.t), sky=s.sky, c=[n.data(self) for n in s.nodes])
            if s.camera.keys or any(s.camera.at[n] != v for n, v in (("x", 0), ("y", 0), ("s", 1))):
                one["camera"] = s.camera.data(self)
            if s.cut:
                one["cut"] = 1
            shots.append(one)
        assert abs(self.shots[-1].t + self.shots[-1].D - self.length) < .02, f"{self.id}: the last shot does not reach the end"
        return dict(length=num(self.length), ground=self.ground, paragraphs=[[num(a), num(b)] for a, b in self.paragraphs], shots=shots)

    def drawings(self):
        """Every piece as an SVG of its own, with the colours and clips it uses."""
        known = {re.search(r'id="([^"]+)"', d)[1]: d for d in lib.defs}
        for part in self.parts:
            need, look = {}, [part["svg"]]
            while look:
                for i in re.findall(r"url\(#([^)]+)\)", look.pop()):
                    if i not in need:
                        need[i] = known[i]
                        look.append(known[i])
            yield dict(svg=part["svg"], defs="".join(need.values()), size=part["size"])


def tale(lang, id):
    text = (ROOT / f"assets/tools/text/src/tales/{lang}.txt").read_text()
    return re.search(rf"^## {re.escape(id)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)[1].strip().split("\n")
