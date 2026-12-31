"""sets.py — the places of the films: skies, mountains, gardens, palaces. Wider than the stage, so that the view can move."""
import random
import lib
from lib import *  # noqa: F403
import scenes, more
from stage import Node, Film

L, T, WIDE, HIGH = -240, -130, 2080, 1160  # the space that a set fills
R = lib.R


class Borders(Film):
    def __init__(self):
        self.parts, self.art = [], {}


def border():
    """The illuminated frame around every film, on a see-through ground."""
    lib.R.seed(5)
    b, m, w, h = Borders(), 46, 1600, 900
    o = rect(3, 3, w - 6, h - 6, "none", GOLD, 1.6)
    for a in ((m, 19, w - m, 19), (m, h - 19, w - m, h - 19), (19, m, 19, h - m), (w - 19, m, w - 19, h - m)):
        o += vine(*a, 14, "#e6bd5a", 84, "#f0d078", sw=1.4)
    for x in (22, w - 22):
        for y in (22, h - 22):
            o += shamseh(x, y, 13, 10)
    for off, c, s in ((9, "#1d3b86", 3.5), (6, GOLD, 3), (3, "#c4382f", 1.4), (1, GOLD, 2.6)):
        o += rect(m - off, m - off, w - 2 * m + 2 * off, h - 2 * m + 2 * off, "none", c, s)
    b.part(o + rect(0, 0, w, h, "none", GOLD, .5), 1)
    return b


SKIES = {
    "day": ("#2a52a8", "#6d9bd6", "#cfe2ee"), "gold": ("#e3b548", "#f0d078", "#f6e6b4"), "dusk": ("#5a3a78", "#d98a6f", "#f6dfa4"),
    "night": ("#0d1a47", "#1f3f8c", "#4a76b4"), "dawn": ("#7fa3d6", "#f0c9b0", "#f9ecc4"), "storm": ("#3b4568", "#6f7c9c", "#a9b3c4"), "red": ("#5a1a24", "#b8452f", "#eda04a"),
}


def sky(kind="day", h=HIGH, stars=None, depth=.15):
    o = rect(L, T, WIDE, h, lg(*SKIES[kind]))
    if kind == "gold":
        for i in range(700):
            o += C(R.uniform(L, L + WIDE), R.uniform(T, T + h * .7), R.uniform(.7, 1.9), R.choice(["#fff3c4", "#c98f28"]), x_='opacity=".55"')
    if stars if stars is not None else kind == "night":
        for i in range(220):
            x, y = R.uniform(L, L + WIDE), R.uniform(T, T + h * .62)
            o += flower(x, y, 2.6, "#f0d078", "#fff", 5) if i % 5 == 0 else C(x, y, 1.3, "#f0d078")
    return Node(o, size=.6 if kind in ("gold", "night") else .3, depth=depth)


def twinkle(n=26, **k):
    return Node(None, dust=dict(n=n, box=[0, 0, 1600, 420], life=3.4, size=[1.2, 2.6], colors=["#fff6da", "#f9d35c"]), depth=.15, **k)


def drift(y=170, s=1, x=300, speed=10, flip=1, depth=.35, length=60, c="#f7f3ea", c2="#5d8bc4"):
    """A cloud that sails slowly over the sky."""
    return Node(cloud(0, 0, 1, 1, c, c2), x, y, s=s, sx=flip, depth=depth, size=max(.8, s)).to(0, length, 0, x=x + speed * length)


def sun(x=1240, y=190, s=1, depth=.2):
    return Node(None, x, y, s=s, depth=depth, kids=[Node(glow=[230, "#fbe08a4d"]), Node(sunny(0, 0, 52)).to(0, 200, 0, r=120)])


def moonlight(x=1240, y=180, depth=.2):
    return Node(None, x, y, depth=depth, kids=[Node(glow=[230, "#c9d8ff55"]), Node(C(0, 0, 42, "#f6e7b0", GOLD, 2))])


def ridge(points, depth=.5, deep=430, size=112, pals=None, rows=5, base=None):
    """A mountain range of coral-shaped rocks."""
    return Node(rocks(list(points), deep, size, pals, rows) + (base or ""), depth=depth, size=.75)


def far_hills(kind=None, y=430, depth=.4, seed=0):
    r = random.Random(seed)
    pts = [(L + i * 230, y + r.uniform(-90, 90)) for i in range(11)]
    return ridge(pts, depth, 380, 120, kind, 5)


def meadow(y=640, c1="#cfe2b4", c2="#9dc08c", step=64, depth=.85, flowers=True, wavy=16):
    """The ground, with tufts of flowers."""
    top = [(L - 60 + i * 280, y + wavy * math.sin(i * 1.7 + y)) for i in range(9)]
    d = cr([*top, (L + WIDE + 40, T + HIGH + 40), (L - 40, T + HIGH + 40)], True)
    o = P(d, lg(c1, c2), INK, 1.6)
    if flowers:
        o += field(L + 20, y + 44, L + WIDE, T + HIGH - 20, step, .95)
    return Node(o, depth=depth, size=.75)


SAND = ("#f3dcb8", "#e2bd8c")
ROSE = ("#f3d9c4", "#e8bfae")
WINTER = ("#f7fafd", "#d5e2ef")


def trees(*what, depth=.7):
    """what: ("cypress"|"blossom", x, foot, height)"""
    o = ""
    for i, (kind, x, y, h) in enumerate(what):
        o += cypress(x, y, h) if kind == "cypress" else blossom(x, y, h, seed=int(x) % 17 + 2, lean=.06 * (-1) ** i)
    return Node(o, depth=depth, size=1)


def hall(floor=560, wall="tiles", a="#1f6f78", b="#c4382f", bg="#f3e2c2", arch=(800, 330, 420), night=False, windows=(180, 1420), lamps=False):
    """A palace room: a tiled wall with a wide arch over a garden, windows, and a patterned floor. Returns a list of layers."""
    o = tiles(L, T, WIDE, floor - T, a, b, bg, 32) if wall == "tiles" else rect(L, T, WIDE, floor - T, bg, INK, 1.4)
    o += rect(L, 58, WIDE, 60, "#1a3277", GOLD, 2.4) + vine(L + 8, 88, L + WIDE - 8, 88, 21, GOLD, 82, "#e6c36a")
    glass = lg("#101f52", "#3a68b5") if night else lg("#17306f", "#8fb3e6")

    def opening(x, w, h, seed):
        d, e = archp(x - w / 2, floor - 58, w, h), archp(x - w / 2 + 13, floor - 63, w - 26, h - 22)
        view = rect(x - w, floor - h - 80, w * 2, h + 80, glass) + rect(x - w, floor - 190, w * 2, 140, "#5f8f78" if night else "#a9cb95")
        if night:
            r = random.Random(seed)
            view += "".join(C(r.uniform(x - w / 2, x + w / 2), r.uniform(floor - h, floor - 230), 1.6, "#f0d078") for _ in range(int(w / 7)))
        else:
            view += cloud(x - w * .1, floor - h * .78, .55 if w < 260 else .8)
        view += cypress(x - w * .3, floor - 92, h * .62) + blossom(x + w * .2, floor - 84, h * .6, seed=seed)
        if w > 260:
            view += cypress(x + w * .36, floor - 92, h * .55) + blossom(x - w * .06, floor - 80, h * .5, seed=seed + 3, c="#fff3f0")
        view += field(x - w / 2, floor - 124, x + w / 2, floor - 62, 44, .7)
        return P(d, GOLD, INK, 2) + clip(e, view) + P(e, "none", INK, 1.6)
    if arch:
        o += opening(arch[0], arch[1], arch[2], 7)
    for i, x in enumerate(windows or ()):
        o += opening(x, 190, 380, 11 + i * 4)
    o += rect(L, floor - 56, WIDE, 56, "#14504f", INK, 1.6) + vine(L + 6, floor - 28, L + WIDE - 6, floor - 28, 19, GOLD, 80, "#e6c36a")
    ground = rect(L, floor, WIDE, T + HIGH - floor, "#e9d3b0")
    for r in range(int((T + HIGH - floor) / 34) + 2):
        for c in range(int(WIDE / 70) + 2):
            X, Y = L + c * 70 + (35 if r % 2 else 0), floor + r * 34
            ground += P(f"M{X} {Y}l35 17l-35 17l-35 -17Z", "#dcc095" if (r + c) % 2 else "#f1e0c2", "#b99762", .8) + C(X, Y + 17, 2.6, "#c4382f")
    return [Node(o, depth=.8, size=.75), Node(clip(f"M{L} {floor}H{L + WIDE}V{T + HIGH}H{L}Z", ground) + P(f"M{L} {floor}H{L + WIDE}", "none", INK, 2), depth=.95, size=.75)]


def rug(x=800, y=640, w=900, h=200, c="#7c1f2c", c2="#1a3277", **k):
    return Node(more.carpet(-w / 2, 0, w, h, c, c2), x, y, size=.9, **k)


def seat(x=800, y=700, c="#1f6f78", w=200, h=214, s=1, **k):
    """A throne; whoever sits on it stands at y - 38 * s."""
    return Node(more.throne(w, h, c), x, y, s=s, size=max(1.2, 1.2 * s), **k)


def curtain(x, flip=1, h=640, c="#c4382f", **k):
    d = cr([(-10, 0), (250, 0), (200, h * .34), (96, h * .6), (70, h), (-10, h)], True)
    return Node(cloth(d, c, GOLD, 24) + P(rib([(66, h * .6), (108, h * .62), (130, h * .55)], [9, 9, 6]), GOLD, INK, 1.2), x, 110, sx=flip, size=1.1, **k)


def candle(x, y, s=1, **k):
    """A candle with a living flame and its light."""
    body = P("M-16 0H16L8 -14H4V-70H-4V-14H-8Z", GOLD, INK, 1.3) + rect(-4, -104, 8, 34, "#fbf6ea", INK, 1)
    fl = Node(flame([(0, 0), (3, -12), (-2, -24), (2, -38)], 7), 0, -103, wave=[3, .6, .9, x * .013 % 1, 1, 1], size=2).swing("sy", .12, .7, x * .017 % 1)
    glow = Node(None, 0, -118, glow=[150, "#f9b84c40"]).swing("s", .06, .8, x * .011 % 1)
    return Node(body, x, y, s=s, size=1.5, kids=[glow, fl], **k)


def flag(x, y, h=260, c="#c4382f", flip=1, w=110, seed=0, **k):
    cloth_ = cloth(cr([(3, -34), (w * .5, -40), (w, -34), (w * 1.35, -4), (w, 30), (w * .5, 36), (3, 34)], True), c, GOLD, 18)
    return Node(P(f"M0 0V{-h}", "none", INK, 7) + P(f"M0 0V{-h}", "none", "#7a4a2a", 5) + P(f"M-8 {-h}L0 {-h - 30}L8 {-h}Z", GOLD, INK, 1.2), x, y, sx=flip, kids=[Node(cloth_, 2, -h + 38, wave=[13, .9, 1.7, seed * .27 % 1, 0, 0], size=1.3)], **k)


def water(y=700, h=170, c="#8fb0cf", c2="#5d7da3", depth=.9, speed=26):
    """A river across the stage; two layers of ripples slide over each other."""
    top = [(L - 40 + i * 220, y + 9 * math.sin(i * 1.9)) for i in range(11)]
    bed = P(cr([*top, *[(X, Y + h) for X, Y in reversed(top)]], True), lg("#b9d3e6", c), "#4b5f74", 2)

    def ripples(seed):
        r, o = random.Random(seed), ""
        for i in range(70):
            x, yy, w = r.uniform(L, L + WIDE + 300), y + r.uniform(16, h - 12), r.uniform(34, 90)
            o += P(cr([(x - w, yy), (x - w / 2, yy - 5), (x, yy), (x + w / 2, yy - 5), (x + w, yy)]), "none", c2 if seed % 2 else "#eef5fb", 1.6)
        return o
    return Node(None, depth=depth, kids=[Node(bed, size=1), Node(ripples(1), -40, size=1).swing("x", speed, 7), Node(ripples(2), size=1).swing("x", -speed, 5.4, .3)])


def cave(mouth=False):
    """The inside of a cave: darkness, with rocks hanging and standing. mouth=True leaves a light opening on the left."""
    o = rect(L, T, WIDE, HIGH, lg("#0d0b1a", "#2a2140"))
    if mouth:
        d = cr([(-60, 700), (-40, 380), (90, 230), (260, 330), (330, 560), (320, 720)], True)
        o += P(d, lg("#f0d078", "#f6e6b4"), "#0d0b1a", 6) + clip(d, field(-60, 560, 330, 720, 50, .8))
    dark = [("#5d5580", "#3a3358", "#1b1730"), ("#4d5f80", "#2e3d5a", "#141d30"), ("#6a4a6a", "#432c46", "#1f1322")]
    back = Node(o, depth=.7, size=.6)
    low = Node(rocks([(L, 700), (100, 660), (400, 720), (800, 700), (1200, 720), (1500, 660), (L + WIDE, 700)], 200, 110, dark, 3) + rect(L, 740, WIDE, 330, lg("#3a3358", "#1b1730"), INK, 1.4) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(760, 960):.0f}q24 -9 50 0", "none", "#6d6590", 1.4) for _ in range(90)), depth=.95, size=.75)
    high = Node(G(rocks([(L, 40), (200, 110), (500, 50), (800, 90), (1150, 40), (1450, 120), (L + WIDE, 60)], 140, 120, dark, 2), "scale(1 -1) translate(0 -130)"), depth=1.15, size=.75)
    return [back, low, high]
