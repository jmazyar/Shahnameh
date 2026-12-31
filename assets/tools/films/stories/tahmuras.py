"""Tahmuras, the Binder of Demons."""
from cast import *
from sets import *
from stage import Film
from ferdowsi_son import desk, pen
from haftvad import spindle
from ruzbeh import farmer
from shirin import carry, falcon

DEMONS = [("#8a6fa8", "#c4382f"), ("#5b8a6a", "#f0c25a"), ("#b9803f", "#1f6f78"), ("#a8566a", "#d9762b")]
AHRIMAN = "#4d4766"


def tahmuras(x, y, **k):
    return Person(x, y, "#2b4fa0", None, "crown", k.pop("beard", "#241914"), **{"motif": "#f0d078", "sash": "#7c1f2c", "s": 1.14, **k})


def shahrasp(x, y, **k):
    """The good minister."""
    return Person(x, y, "#fbf6ea", "#2f7a56", "turban", "#f7f3ea", **{"hatc": "#c98f28", "motif": "#d9c08a", "s": 1.1, "front": (30, -110), "back": (-26, -106), **k})


def demon(x, y, n=0, s=.56, flip=1, **k):
    """A demon of the paintings: violet, green, brown or red."""
    c, skirt = DEMONS[n % 4]
    return Div(x, y, s, flip, c, "#4d3a5a", mix(c, "#2a2233", .6), mix(c, "#2a2233", .72), skirt, **{"club": False, **k})


def black_demon(x, y, s=.74, flip=1, **k):
    return Div(x, y, s, flip, "#2b2833", "#6b6480", "#0f0c14", "#15121c", "#8a2433", **k)


def evil(x, y, s=.8, flip=1, **k):
    """Ahriman, the spirit of evil, on two feet."""
    return Div(x, y, s, flip, AHRIMAN, "#2f2a44", "#2f2a44", "#5d567a", "#c4382f", club=False, **k)


class Ahriman(Horse):
    """Ahriman bound under the saddle, with Tahmuras on his back."""

    def __init__(self, x, y, s=.78, flip=1, **k):
        super().__init__(x, y, **{"s": s, "flip": flip, "robe": "#2b4fa0", "trousers": "#7c1f2c", "beard": "#241914", "motif": "#f0d078", "front": (108, -130), **k})
        r = lib.R
        for i, (up, low, hind) in enumerate(self.legs):
            c = AHRIMAN if i > 1 else mix(AHRIMAN, "#000000", .25)
            up.art = P(rib([(0, -20), (6 if hind else 0, 30), (0, 78)], [50 if hind else 42, 32, 19], 14), c, INK, 1.6)
            low.art = P(rib([(0, -4), (-3, 34), (0, 66)], [19, 14, 13], 12), c, INK, 1.6) + "".join(P(rib([(q, 62), (q + 7, 76), (q + 17, 79)], [9, 7, 0], 8), "#e9e4ea", INK, 1) for q in (-12, 2))
        self.tail.art = P(rib([(10, 6), (-54, -30), (-94, 30), (-144, 0)], [16, 11, 8, 4]), AHRIMAN, INK, 1.6)
        o = P(cr([(-190, -20), (-120, -70), (0, -58), (120, -72), (190, -40), (176, 50), (40, 76), (-120, 74), (-188, 40)], True), AHRIMAN, INK, 1.8)
        o += "".join(C(r.uniform(-160, 160), r.uniform(-40, 60), r.uniform(4, 9), "#2f2a44", INK, .6) for _ in range(40))
        self.body.art = o + cloth("M-62 -64C-20 -52 50 -52 78 -72C96 -20 96 30 84 74C40 88 -30 84 -66 70C-80 20 -76 -30 -62 -64Z", "#c4382f")
        h = P(rib([(-46, 60), (14, 0), (30, -50)], [58, 46, 36]), AHRIMAN, INK, 1.8)
        for q in (-1, 1):
            h += G(P(rib([(24, -34), (62, -66), (66, -118), (40, -140)], [15, 13, 8, 0], 16), "#d9a93a", INK, 1.6), f"translate(40 -70) scale({q} 1)")
        h += P(rib([(-10, -80), (-36, -102), (-48, -90)], [10, 8, 0], 8), "#5d567a", INK, 1.4) + P(cr([(-16, -94), (10, -128), (70, -128), (100, -90), (106, -46), (68, -18), (16, -22), (-14, -52)], True), "#5d567a", INK, 1.8)
        h += "".join(C(q, -80, 13, "#f9d35c", INK, 1.3) + C(q + 3, -79, 5, "#c4382f") + C(q + 3, -79, 2.2, "#111") for q in (28, 74))
        h += P("M16 -50Q52 -30 92 -52Q80 -22 52 -22Q24 -22 16 -50Z", "#c4382f", "#fff", 1.4) + "".join(P(f"M{q} -44l5 -15l6 15Z", "#fff", INK, .9) for q in (26, 72))
        self.skull = Node(h, 216, -70, size=self.body.size).swing("r", 5, 1.3)
        rein = P(cr([(250, -98), (206, -70), (150, -66), (104, -92)]), "none", INK, 7) + P(cr([(250, -98), (206, -70), (150, -66), (104, -92)]), "none", "#e6bf73", 4.4)
        kids = self.hold.kids
        kids[kids.index(self.body) + 1:kids.index(self.body) + 1] = [self.skull, Node(rein, size=self.body.size)]


def mace(r=160, s=1):
    o = P("M0 40V-130", "none", INK, 12) + P("M0 40V-130", "none", "#c98f28", 8)
    o += P(cr([(-32, -146), (-24, -178), (0, -192), (24, -178), (32, -146), (18, -118), (-18, -118)], True), "#8793a3", INK, 2)
    return extra(o + "".join(P(f"M{q} -120Q{q * 2.6} -150 {q * .8} -188", "none", INK, 1.6) for q in (-9, 0, 9)) + P("M-20 -118H20", "none", GOLD, 6), 0, 0, s, r=r)


def farr(p, o=1):
    """The light of God around a king: stands behind him, and can grow or fade."""
    rays = "".join(P(f"M{math.cos(q * math.pi / 14) * 50:.1f} {math.sin(q * math.pi / 14) * 50:.1f}L{math.cos(q * math.pi / 14) * (92 if q % 2 else 74):.1f} {math.sin(q * math.pi / 14) * (92 if q % 2 else 74):.1f}", "none", "#f9d35c", 3) for q in range(28))
    light = Node(None, 0, p.top - 34, o=o, kids=[Node(None, glow=[210, "#fff0b0cc"]).swing("s", .06, 2.2), Node(C(0, 0, 46, "#fbe7a0"), size=1.2), Node(rays, size=1.2).to(0, 40, LINEAR, r=80)])
    p.hold.kids.insert(0, light)
    return light


def spell(x, y, t, s=1, w=112, o=1):
    """Golden rings of a spell that close around someone; without t they are closed already. loose(t) opens them."""
    g = Node(None, x, y, s=s, o=o)
    g.loose = lambda t: [ring.to(t, .7, s=1.9, o=0) for ring in g.kids]
    for i, dy in enumerate((-60, 0, 60)):
        ring = P(f"M{-w} 0Q{-w} 30 0 34Q{w} 30 {w} 0", "none", INK, 11) + P(f"M{-w} 0Q{-w} 30 0 34Q{w} 30 {w} 0", "none", "#f0c25a", 8) + "".join(C(q * w / 4, 34 - (q / 4) ** 2 * 18, 3.4, "#fff6da") for q in range(-3, 4))
        g.add(Node(ring, 0, dy, size=1.3) if t is None else Node(ring, 0, dy, s=2.6, o=0, size=1.3).to(t + i * .25, .2, o=1).to(t + i * .25 + .2, .7, IN, s=1))
    return g if t is None else g.add(Node(None, o=0, glow=[190, "#ffe08a99"]).to(t, .4, o=1).to(t + 1.6, .8, o=.35))


def puff(x, y, t, c=("#ffe9a0aa", "#ffffff88"), w=60, **k):
    return Node(None, x, y, o=0, dust=dict(n=26, box=[-w, -w, w, w], vy=-50, sway=20, life=1, size=[4, 14], colors=list(c)), **k).to(t, .1, o=1).to(t + .7, .6, o=0)


def wool(places, r=17):
    d = "".join(P(f"M{x - 6} {y}q6 -8 11 -1q-2 7 -7 3", "none", "#c9b99a", 1.5) for x, y in places)
    return union([more.C2(x, y, r) for x, y in places], "#fdf9f0", 1.5) + d


class Sheep(Node):
    """A sheep; .fleece is its wool."""

    def __init__(self, x, y, s=1, flip=1, seed=0, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        c = "#e6cfae"
        o = union([rib([(q, -40), (q + 1, -18), (q, 0)], [11, 7, 6]) for q in (-36, -22, 24, 38)] + [cr([(-50, -46), (-40, -70), (0, -74), (40, -70), (48, -46), (20, -32), (-34, -32)], True)], c, 1.4)
        head = P(cr([(-14, -6), (0, -20), (24, -8), (34, 8), (26, 16), (4, 12), (-10, 14)], True), "#8a6a4a", INK, 1.4) + C(12, -3, 2.4, "#111") + P("M-6 -10L-22 -2L-8 4Z", "#8a6a4a", INK, 1.1) + wool([(-6, -14), (6, -18)], 9)
        self.head = Node(head, 52, -80, size=1.3).swing("r", 5, 2.4, seed * .3)
        self.fleece = Node(wool([(q, y_) for q in (-46, -24, 0, 24, 44) for y_ in (-70, -48)] + [(-14, -84), (14, -84), (34, -80), (-34, -80)]), size=1.3)
        self.add(Node(o, size=1.3), self.head, self.fleece)


class Cat(Node):
    """A cheetah or a caracal, with legs that walk."""

    def __init__(self, x, y, s=1, flip=1, caracal=False, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        c, ear, z = "#c98352" if caracal else "#ecc067", 40 if caracal else 15, max(1.1, 1.15 * s)
        self.legs = []
        for i, (q, far) in enumerate(((56, 1), (-54, 1), (42, 0), (-68, 0))):
            leg = Node(P(rib([(0, -10), (6 if i % 2 else 3, 24), (0, 54)], [16, 9, 7]) + "", mix(c, "#000000", .16 if far else 0), INK, 1.4) + P(f"M-5 52Q12 48 13 58H-6Z", c, INK, 1.1), q, -57, size=z)
            self.legs.append(leg)
        tail = [(-84, -66), (-112, -52), (-120, -40)] if caracal else [(-84, -66), (-122, -52), (-146, -84), (-130, -110)]
        body = P(cr([(-88, -56), (-76, -82), (-20, -76), (40, -82), (72, -68), (58, -44), (0, -40), (-66, -40)], True), c, INK, 1.5)
        head = P(rib([(-26, 34), (-6, 14), (4, 0)], [27, 22, 18]), c, INK, 1.4)
        for q in (-12, 4):
            head += P(f"M{q} -14L{q + 3} {-24 - ear * .3}L{q + 12} -14Z", "#241914" if caracal else c, INK, 1.2) + (P(f"M{q + 3} {-24 - ear * .3}l-5 -17", "none", "#241914", 3) if caracal else "")
        head += P(cr([(-16, -8), (4, -20), (24, -10), (36, 6), (26, 16), (0, 18)], True), c, INK, 1.4) + P(cr([(20, 4), (36, 5), (28, 15), (18, 13)], True), "#fbf0dc", INK, .9) + C(14, -3, 3, "#111") + C(35, 5, 2.6, "#111")
        if not caracal:
            body += "".join(C(q, y_, 3.6, "#5a3620") for q, y_ in ((-72, -68), (-58, -56), (-44, -68), (-28, -56), (-14, -67), (2, -55), (16, -68), (32, -56), (46, -70), (54, -56)))
            head += P("M16 0Q20 8 18 14", "none", "#241914", 2.4) + C(-2, -8, 2, "#5a3620") + C(-6, 2, 2, "#5a3620")
        head += P(rib([(-22, 14), (-2, 28)], [6, 6]), "#c4382f", GOLD, 1.4)
        self.head = Node(head, 86, -96, size=z)
        self.tail = Node(P(rib(tail, [7, 6, 5, 6][:len(tail)]), c, INK, 1.3), size=z)
        self.hold = Node(None, kids=[self.tail, *self.legs[:2], Node(body, size=z), *self.legs[2:], self.head])
        self.add(self.hold)

    def walk(self, t, dur, x=None, y=None, period=.8, ease=LINEAR):
        self.to(t, dur, ease, **{q: v for q, v in dict(x=x, y=y).items() if v is not None})
        for i, leg in enumerate(self.legs):
            leg.swing("r", 22, period, (0, .5, .5, 0)[i], t, t + dur)
        self.hold.swing("y", -3, period / 2, 0, t, t + dur)
        return self


class Fowl(Node):
    """A hen, or a cock with a long tail. peck and crow move the head."""

    def __init__(self, x, y, s=1, flip=1, cock=False, c="#d9a05a", **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        z = 1.5 * max(1, s)
        o = "".join(P(f"M{q} -26V-3M{q} -3l10 3M{q} -3l-7 3", "none", "#d9762b", 3) for q in (-4, 8))
        if cock:
            o += "".join(P(rib([(-24, -44), (-52 - i * 5, -82 + i * 12), (-84 + i * 5, -78 + i * 22), (-90 + i * 8, -40 + i * 16)], [7, 10, 9, 1], 14), q, INK, 1.2) for i, q in enumerate(("#1f6f78", "#2b4fa0", "#2f7a56")))
        else:
            o += P(cr([(-22, -50), (-46, -72), (-56, -58), (-44, -38), (-24, -30)], True), mix(c, "#5a3620", .3), INK, 1.3)
        o += P(cr([(-34, -44), (-24, -24), (2, -16), (26, -28), (34, -54), (20, -62), (0, -54), (-20, -58)], True), c, INK, 1.5) + P(cr([(-20, -46), (4, -48), (12, -36), (-4, -28), (-20, -34)], True), "#8a2433" if cock else mix(c, "#5a3620", .4), INK, 1.1)
        comb = P("M-4 -34Q-8 -48 -1 -44Q2 -54 6 -45Q14 -50 12 -34Z", "#d8432f", INK, 1.1)
        h = comb + P(rib([(-6, 14), (2, -8), (4, -26)], [22, 15, 11]), GOLD if cock else c, INK, 1.4) + C(5, -27, 9.5, GOLD if cock else c, INK, 1.3) + C(8, -29, 1.8, "#111") + P("M13 -31L26 -26L13 -22Z", "#f0a03c", INK, 1) + P("M11 -21Q15 -8 8 -12Z", "#d8432f", INK, .9)
        self.head = Node(h, 22, -52, size=z)
        self.add(Node(o, size=z), self.head)

    def peck(self, t0, t1, period=.9, phase=0):
        self.head.to(t0, .3, r=48).to(t1, .3, r=0).swing("r", 26, period, phase, t0, t1)
        return self

    def crow(self, t):
        self.head.to(t, .3, r=-30).to(t + 1.3, .4, r=0).swing("r", 4, .16, 0, t + .2, t + 1.2)
        calls = "".join(P(f"M{34 + i * 14} {-70 - i * 9}Q{52 + i * 17} {-50 - i * 6} {46 + i * 16} {-28 + i * 5}", "none", "#fff6da", 4) for i in range(3))
        self.add(Node(calls, 24, -36, o=0, size=1.5).to(t + .15, .2, o=1).swing("s", .08, .3).to(t + 1.2, .3, o=0))
        return self


class Loom(Node):
    """A standing loom; the carpet on it grows from t on, in dur seconds."""

    def __init__(self, x, y, t, dur, s=1, a="#8a2433", b="#1a3277", rows=9, **k):
        super().__init__(None, x, y, s=s, **k)
        wood = "".join(P(d, "none", INK, 17) + P(d, "none", "#8a5a3c", 13) for d in ("M-124 10V-300M124 10V-300", "M-140 -290H140M-140 -22H140"))
        warp = "".join(P(f"M{q} -284V-28", "none", "#fbf0dc", 1.6) for q in range(-106, 107, 7))
        self.add(Node(warp, size=1), Node(wood, size=1))
        full = rect(-108, -254, 216, 226, a, INK, 1.4) + rect(-94, -240, 188, 198, b, GOLD, 3) + vine(-86, -224, 86, -224, 8, GOLD, 42) + vine(-86, -58, 86, -58, 8, GOLD, 42) + shamseh(0, -141, 44, 14) + "".join(flower(q, v, 11, "#d8432f", "#f0d078", 6) for q in (-68, 68) for v in (-180, -104))
        h = 226 / rows
        for i in range(rows):
            y1 = -28 - h * i
            self.add(Node(clip(f"M-110 {y1 - h}H110V{y1 + .6}H-110Z", full), o=0, size=1).to(t + dur * i / rows, .15, o=1))


SCRIPTS = {
    "persian": ["M54 20Q58 40 31 40Q4 40 8 22M22 54v1M31 58v1M40 54v1", "M56 14L18 26Q8 30 22 36Q44 44 40 50Q32 58 6 52M54 4L20 14"],
    "arabic": ["M58 22V32Q54 38 48 32V24V32Q44 38 38 32V24V36Q36 56 20 54Q6 52 8 36", "M54 20Q58 40 31 40Q4 40 8 22M31 54v1"],
    "roman": ["M6 56L30 6L54 56M15 38H45", "M12 56V6H34Q50 8 48 20Q46 32 30 32H12M28 32L50 56"],
    "chinese": ["M12 14H50M6 30H56M31 14Q28 44 6 58M32 32Q42 50 58 58", "M31 8V52M8 24V52H54V24"],
    "wedges": ["M6 10L30 16L6 22ZM36 10L60 16L36 22ZM14 32L22 58L30 32ZM40 32L48 58L56 32Z", "M8 10L16 40L24 10ZM30 14L58 20L30 26ZM30 36L58 42L30 48Z"],
}


def page(kind):
    """A sheet with two letters of one kind of writing."""
    o = P("M-50 -74H50V74H-50Z", "#fffaf0", INK, 1.6) + P(rib([(-58, -74), (58, -74)], [15, 15], 4), GOLD, INK, 1.4) + P(rib([(-58, 74), (58, 74)], [15, 15], 4), GOLD, INK, 1.4)
    return o + "".join(G(P(d, "#1a3277" if kind == "wedges" else "none", "#1a3277", 1 if kind == "wedges" else 5.4), f"translate(-29 {y}) scale(.94)") for d, y in zip(SCRIPTS[kind], (-64, 2)))


def rope(x0, y0, x1, y1, sag=30, **k):
    d = f"M0 0Q{(x1 - x0) / 2} {(y1 - y0) / 2 + sag} {x1 - x0} {y1 - y0}"
    return Node(P(d, "none", INK, 8) + P(d, "none", "#e6bf73", 5), x0, y0, size=1, **k)


def sit(s, walker, seated, t):
    """Someone who has walked to his throne sits down on it."""
    walker.hide(t, .35)
    seated.at["o"] = 0
    s.add(seated.show(t, .35))
    return seated


def film():
    f = Film("tahmuras", "#3a2a5a")
    court = hall(560, a="#2b4fa0", b="#c98f28")

    # on his father's throne
    s = f.shot(0)
    s.add(*court)
    s.add(rug(780, 620, 1050, 220), seat(1060, 742, "#7c1f2c", s=1.18))
    a, b = s.at(1), s.at(2)
    new = s.add(tahmuras(1420, 800, flip=-1, s=1.16))
    new.walk(0, 1.7, x=1090, y=760)
    lord = sit(s, new, tahmuras(1060, 697, flip=-1, s=1.16, seated=True, front=(56, -80), back=(-54, -70)), 1.8)
    old = [noble(-220, 800, 3, s=1.05), shahrasp(-60, 824), noble(-360, 830, 2, s=1.06)]
    s.add(*old)
    for i, p in enumerate(old):
        p.walk(1 + i * .2, 2.4, x=(400, 620, 260)[i], pace=.45)
        p.lean(3.7 + i * .15, 17, .5).lean(4.8 + i * .1, 0, .5)
        p.nod(b + 1.5 + i * .5, 10)
    lord.talk((a, s.D - .5))
    lord.front.hold(a, 92, -150, .6).hold(a + 1.6, 60, -84, .6).hold(b, 90, -160, .6).shake(b + .8, s.D - 1, 9, .9)
    bad = demon(0, 104, 0, .34)
    bad.pose(0, (-120, -30), (120, 30), .01)
    s.add(thought(740, 306, Node(C(0, -10, 128, "#3a1f2f", GOLD, 3), size=1.1), bad.to(a + 1.8, 1.1, o=0), puff(0, 0, a + 1.7, w=70), t=a + .2, s=1.05, light="#7d1f1488").to(b - .5, .5, o=0))
    good = Node(C(0, -10, 128, "#fbe9b8", GOLD, 3), size=1.1, kids=[Sheep(-40, 84, .82), extra(falcon(), -40, -46, 1.4), Node(page("persian"), 62, -20, s=.76, size=1.2)])
    s.add(thought(740, 306, good, t=b + .1, s=1.05))
    s.cam((0, 60, 50, 1.14), (a, 0, 40, 1.2), (s.D, 0, 20, 1.26))

    # wool, clothes and carpets
    s = f.shot(1, 0, 1)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 700, 12), far_hills(None, 430, .35, 8), meadow(630))
    s.add(trees(("blossom", 740, 740, 330), ("cypress", 1680, 740, 330), ("cypress", -120, 740, 300)))
    d = s.D
    flock = s.add(Sheep(80, 742, .9, 1, 1), Sheep(560, 724, .8, -1, 2), Sheep(-60, 800, 1, 1, 3))
    lamb = s.add(Sheep(452, 830, 1.35, -1))
    lord = s.add(tahmuras(262, 834, front=(80, -84), back=(60, -100)))
    lord.lean(0, 9, .1)
    shears = extra(P("M-3 0L22 34L9 40Z", "#c3cdd8", INK, 1.2) + P("M3 0L30 26L22 34Z", "#8793a3", INK, 1.2) + P("M0 0Q-18 -16 -4 -22Q8 -18 2 0Z", "none", "#8793a3", 5), 0, 4, 1.2, r=-20)
    lord.front.hand.add(shears.swing("sx", .25, .32, 0, 0, d * .45))
    lord.front.swing("r", 10, .9, 0, 0, d * .45)
    lamb.fleece.to(.6, d * .3, sy=.86).to(d * .36, .7, OUT, y=-70, x=-60).to(d * .36 + .7, .5, IN, y=30, x=-118, sx=.8, sy=.6)
    s.add(Node(wool([(-50, -10), (-24, -14), (4, -12), (32, -12), (54, -8), (-34, -34), (-4, -38), (28, -34), (0, -56)]), 690, 826, s=1.2, size=1.5))
    for x, n, t in ((850, 1, 0), (1010, 3, .5)):
        w = s.add(farmer(x, 830, n, s=1.06, front=(56, -150), back=(24, -126), flip=1 if n == 1 else -1))
        turn = spindle()
        w.front.hand.add(Node(P("M0 0V66", "none", "#fbf6ea", 2.4), size=1.4, kids=[turn]))
        turn.at.update(y=84)
        turn.swing("sx", .55, .4)
        carry(w, w.front.hand.kids[0], .01, 56, -150, .01)
        w.front.hold(1 + t, 60, -176, .9).hold(2.6 + t, 56, -140, .9).hold(4.2 + t, 60, -176, .9)
        w.front.hand.kids[0].swing("r", 4, 1.7)
    s.add(Loom(1400, 806, d * .3, d * .6, 1.12))
    girl = s.add(farmer(1220, 836, 5, s=1.08, front=(80, -140), back=(66, -110)))
    girl.front.swing("r", 14, .8, 0, 1, d)
    girl.back.swing("r", 10, .8, .5, 1, d)
    s.cam((0, -300, 60, 1.32), (d * .36, -260, 60, 1.32), (d * .66, 180, 60, 1.28), (d, 400, 60, 1.28))

    # the cats, the hawk and the falcon
    s = f.shot(1, 1, 3)
    s.add(sky("gold"), drift(180, 1, 200, 10), ridge([(-240, 300), (120, 220), (460, 400), (800, 470), (1150, 380), (1450, 230), (1860, 200)], .5, 560, 122, None, 6), meadow(650, *SAND, step=90))
    b = s.at(1)
    folk = [s.add(farmer(x, 800 + (i % 2) * 14, n, s=.98, flip=-1)) for i, (x, n) in enumerate(((1180, 1), (1290, 4), (1400, 5), (1510, 3)))]
    lord = s.add(tahmuras(640, 834))
    chee, cara = s.add(Cat(1750, 800, 1.16, -1)), s.add(Cat(-160, 836, 1.05, 1, True))
    chee.walk(0, 2.6, x=880, y=832, ease=OUT)
    cara.walk(.2, 2.6, x=450, ease=OUT)
    lord.front.hold(.4, 84, -110, .6).hold(3, 92, -96, .6)
    lord.lean(2.8, 8, .5).lean(4.3, 0, .5)
    lord.talk((3, 4.4))
    chee.head.to(3.1, .5, r=22).to(4.4, .5, r=0)
    cara.head.to(3.4, .5, r=-10).swing("r", 5, 2.2)
    for c in (chee, cara):
        c.tail.swing("r", 8, 1.7, c.at["x"] * .01 % 1)
    for i, (t, x0, who, xy) in enumerate(((b + 1, 1800, "front", (84, -196)), (b + 2.2, -200, "back", (-78, -186)))):
        bird = Eagle(x0, 180 + i * 60, .62, -1 if i == 0 else 1, .5, i)
        hx = lord.at["x"] + 1.14 * xy[0]
        s.add(bird.to(t - 1.4, 1.5, LINEAR, x=hx + (150 if i == 0 else -140), y=330).to(t + .1, .9, OUT, x=hx, y=834 + 1.14 * xy[1] - 34, s=.36).hide(t + 1, .12))
        arm = getattr(lord, who)
        arm.hold(b - .3 + i * .5, *xy, .7)
        sits = extra(falcon(), 0, -6, 1.15, o=0)
        sits.at["r"] = -(arm.now("r") + arm.lower.now("r"))
        sits.at["sx"] = 1 if i == 0 else -1
        arm.hand.add(sits.to(t + .98, .1, o=1).swing("r", 5, 1.4, i * .4))
    lord.head.to(b, .5, r=-9).to(b + 2.2, .6, r=0)
    for i, p in enumerate(folk):
        p.head.to(b + .2 + i * .1, .5, r=-9)
        p.front.hold(b + 1.5 + i * .25, 40, -196 if i % 2 else -150, .5)
    s.cam((0, -140, 50, 1.2), (b - .4, -80, 50, 1.26), (b + 1.8, 60, 30, 1.12), (s.D, 60, 40, 1.2))

    # hens, and cocks that crow at daybreak
    s = f.shot(1, 3)
    s.add(sky("dawn"), Node(None, 1150, 560, glow=[420, "#ffe08a88"], depth=.2).to(0, 6, y=330), Node(sunny(0, 0, 56), 1150, 620, depth=.2, size=1.1).to(0, 6, OUT, y=270))
    s.add(drift(170, .9, 200, 10), far_hills([ROCK[3], ROCK[1], ROCK[0]], 460, .35, 31), meadow(640))
    s.add(Node(more.house(60, 720, 300, 220) + more.house(1420, 700, 260, 180), depth=.9, size=1), trees(("blossom", 480, 740, 360)))
    b = s.at(1)
    wall = "".join(rect(980 + i * 46 + (r % 2) * 23, 700 + r * 26, 46, 26, "#e2bf8c", "#a87a4a", 1.2) for r in range(3) for i in range(8))
    s.add(Node(wall, size=1.1))
    cock = s.add(Fowl(1070, 700, 1.35, -1, True, "#c4382f"))
    cock.crow(.5).crow(2.9).crow(s.D - 2.4)
    birds = [s.add(Fowl(x, y, z, fl, False, c)) for x, y, z, fl, c in ((700, 830, 1.1, -1, "#d9a05a"), (800, 836, 1.05, 1, "#f3e8d2"), (900, 826, 1.1, -1, "#8a5a3c"))]
    for i, h in enumerate(birds):
        h.peck(.4 + i * .4, b + 1 + i, .8 + i * .1, i * .3).peck(b + 3 + i * .4, s.D - .8, .9, i * .2)
    s.add(Node("".join(C(R.uniform(-150, 150), R.uniform(-6, 12), 2.6, "#d9a93a", INK, .5) for _ in range(40)), 800, 838, size=1.2))
    lord = s.add(tahmuras(520, 834, front=(70, -110)))
    lord.front.hold(.4, 92, -130, .5).hold(1.2, 60, -106, .5).hold(b, 40, -128, .5)
    lord.talk((b + .1, s.D - 1))
    pair = s.add(farmer(1255, 834, 1, s=1.06, flip=-1), farmer(1380, 836, 4, s=1.06, flip=-1))
    small = s.add(Person(1150, 838, "#c98f28", None, "cap", None, s=.74, flip=-1, hatc="#2f7a56"))
    small.lean(b + .8, 16, .6).lean(b + 2.2, 0, .5)
    thank = s.at(1, .52)
    lord.front.hold(thank, 46, -176, .8)
    lord.back.hold(thank, 24, -170, .8)
    lord.head.to(thank, .8, r=-8)
    for i, p in enumerate((*pair, small)):
        p.front.hold(thank + .5 + i * .2, 38, -160, .7)
        p.back.hold(thank + .5 + i * .2, 20, -154, .7)
        p.head.to(thank + .5, .6, r=-7)
    s.cam((0, 180, -10, 1.3), (2.4, 120, 10, 1.24), (b + 1, 20, 50, 1.26), (s.D, 20, 40, 1.34))

    # Shahrasp fasts by day and prays at night
    s = f.shot(2, 0, 1)
    d, half = s.D, s.D * .5
    day, dark = hall(560, a="#1f6f78", b="#7a559c", bg="#f6e7cc"), hall(560, a="#1f6f78", b="#7a559c", bg="#cfc6dd", night=True)
    s.add(*day)
    for n in dark:
        n.at["o"] = 0
        s.add(n.to(half - .5, 1.2, o=1))
    s.add(rug(720, 690, 520, 130, "#14504f", "#8a2433"))
    man = s.add(shahrasp(740, 826, s=1.2, seated=True, front=(38, -88), back=(20, -80)))
    lad = s.add(Person(1500, 822, "#d9762b", None, "cap", None, s=1.02, flip=-1, front=(62, -112), back=(50, -108), hatc="#2b4fa0"))
    tray = Node(P("M-58 0H58L46 12H-46Z", GOLD, INK, 1.6), 0, 6, size=1.4, kids=[Node(scenes.fruit(0, 0), 0, 0, s=.8, size=1.3)])
    lad.front.hand.add(carry(lad, tray, .01, 62, -112, .01))
    lad.walk(0, 1.6, x=980, pace=.4)
    lad.front.hold(1.6, 70, -108, .4)
    man.front.hold(1.7, 66, -130, .5).shake(2.1, 3, 8, .4).hold(3.1, 38, -88, .4)
    man.head.swing("r", 6, .7, 0, 2, 3.2)
    lad.turn(3.1, 1).walk(3.3, 1.6, x=1700, pace=.4)
    cand = s.add(candle(520, 800, 1.1, o=0).to(half, .8, o=1), candle(990, 800, 1.1, o=0).to(half, .8, o=1))
    man.front.hold(half + .2, 34, -128, .8)
    man.back.hold(half + .2, 18, -122, .8)
    man.lean(half + 1.4, 22, 1).lean(half + 3, 0, .9)
    s.add(Node(None, 740, 640, glow=[330, "#fff0b055"], o=0).to(half + .6, 1.4, o=1))
    s.cam((0, 60, 60, 1.24), (half, 0, 60, 1.3), (d, -30, 80, 1.5))

    # the light of God
    s = f.shot(2, 1, 2)
    s.add(sky("dusk"), drift(160, 1, 300, 10), far_hills(None, 420, .35, 22), meadow(630, "#c3d6a4", "#86a878"))
    s.add(trees(("cypress", 160, 750, 380), ("blossom", 380, 760, 360), ("blossom", 1220, 760, 400), ("cypress", 1470, 750, 400)))
    path = P(cr([(560, 1000), (700, 760), (770, 640), (840, 640), (960, 760), (1200, 1000)], True), "#f3dcb8", "#b98f5a", 2)
    s.nodes.insert(4, Node(path, depth=.9, size=.8))
    lord, man = s.add(tahmuras(430, 834, s=1.18)), s.add(shahrasp(600, 830, s=1.14, flip=-1))
    light = farr(lord, 0)
    d = s.D
    man.at["sx"] = 1
    lord.walk(0, 2, x=700, pace=.6)
    man.walk(0, 2, x=900, pace=.6)
    man.turn(2.1, -1)
    man.talk((2.2, d * .62))
    man.front.hold(2.3, 80, -140, .6).hold(3.6, 40, -200, .6).hold(d * .64, 30, -130, .8)
    man.back.hold(d * .64, 18, -124, .8)
    lord.nod(3, 9)
    light.to(d * .45, 1.8, o=1)
    lord.front.hold(d * .5, 34, -124, .8)
    man.lean(d * .68, 14, .8)
    s.wash("#fff0b0", (0, 0), (d * .45, 0), (d * .7, .12))
    s.cam((0, -60, 50, 1.16), (d, 0, 40, 1.42))

    # a spell for Ahriman
    s = f.shot(2, 2, 3)
    s.add(sky("red"), ridge([(-240, 260), (100, 200), (430, 420), (760, 520), (1100, 380), (1400, 180), (1860, 160)], .55, 640, 124, [("#8a5d7a", "#5d3f63", "#3a2647"), ("#7d6a94", "#54497a", "#332c52"), ("#a8685a", "#7a3f4a", "#4a2436")], 7))
    s.add(meadow(680, "#8f7a8a", "#5a4a63", flowers=False))
    d = s.D
    foe = evil(1130, 836, .82, -1)
    foe.pose(0, (-150, -30), (120, 30), .01).pose(d * .42, (12, -14), (-12, -8), .5)
    foe.head.swing("y", 5, .4, 0, 0, d * .5)
    foe.stamp(0, d * .4)
    s.add(foe)
    lord = s.add(tahmuras(420, 834, s=1.16))
    farr(lord, .8)
    lord.front.hold(.4, 92, -170, .5)
    lord.back.hold(.4, 40, -150, .5)
    lord.talk((.5, d * .7))
    s.add(Node(None, 600, 610, o=0, dust=dict(n=46, box=[-20, -30, 20, 30], vx=330, vy=-20, sway=30, life=1.4, size=[3, 8], colors=["#ffe08a", "#fff6da", "#f0a03c"])).to(.8, .3, o=1).to(d * .6, .5, o=0))
    s.add(spell(1130, 652, d * .34, 1.0, 116))
    foe.head.to(d * .6, .8, r=14, y=-336)
    s.add(flash(d * .34 + .9, .45, "#ffe9a0"))
    s.cam((0, 0, 30, 1.12), (d, 80, 30, 1.32))

    # around the world like a swift horse
    s = f.shot(2, 3)
    d = s.D
    s.add(sky("day"), sun(1240, 190), drift(170, 1, 300, -30), drift(270, .8, 1100, -40, -1))
    hills = ridge([(L + i * 230, 440 + 90 * math.sin(i * 1.4)) for i in range(17)], .4, 380, 122, None, 5)
    s.add(hills.to(0, d, LINEAR, x=-900))
    s.add(Node(None, depth=.6, kids=[Node(rect(L, 610, 3600, 130, lg("#5d8fb8", "#8fb0cf"), "#eef5fb", 2) + "".join(P(f"M{L + i * 71} {630 + (i * 37) % 80}q18 -8 36 0", "none", "#eef5fb", 2) for i in range(50)), size=.7), Node(more.castle(1700, 640, 330, 220, more.TE, more.OR), size=.7), Node(more.tent(900, 640, .7), size=.7)]).to(0, d, LINEAR, x=-1300))
    s.add(meadow(716, depth=1))
    s.add(Node(field(L, 730, 3900, 1000, 90, 1), size=.75).to(0, d, LINEAR, x=-2000))
    ride = s.add(Ahriman(300, 840, .86))
    ride.gallop(0, d, x=760, period=.6)
    ride.front.hold(1, 118, -230, .5).hold(3.2, 110, -140, .6)
    ride.head.talk((1, 2.6))
    s.add(dustcloud(300, 836, 300, "#e8dcae88").to(0, d, LINEAR, x=640))
    s.cam((0, -110, 30, 1.12), (d, 20, 30, 1.2))

    # the demons gather
    s = f.shot(3, 0, 1)
    s.add(*cave())
    s.add(fire(800, 846, 200, 140, 8, 2, 30), Node(None, 800, 760, glow=[560, "#f08a2c44"]).swing("s", .05, .8))
    d = s.D
    crew = [s.add(demon(x, y, n, z, fl)) for x, y, n, z, fl in ((560, 770, 3, .5, 1), (1080, 772, 1, .5, -1), (200, 832, 0, .66, 1), (430, 838, 2, .62, 1), (1440, 832, 0, .66, -1))]
    head = s.add(black_demon(1180, 838, .82, -1, club=False))
    for i, c in enumerate(crew):
        c.at["x"] += 260 * (-1 if c.at["x"] < 800 else 1)
        c.to(0, 1.4, OUT, x=c.at["x"] + 260 * (1 if c.at["x"] < 800 else -1)).stamp(0, 1.4, .8)
        c.pose(0, (-20, -30), (20, -20), .01).pose(d * .5 + i * .15, (-155, -20), (20, -20), .5)
        c.back.swing("r", 9, .5, i * .3, d * .55, d)
        c.head.swing("y", 5, .4, i * .2, d * .5, d)
    head.pose(0, (-20, -20), (30, -40), .01).pose(1.2, (-115, -20), (30, -40), .7).pose(d * .55, (-150, -60), (30, -40), .5)
    head.head.swing("y", 5, .4, 0, 1.2, d)
    s.add(thought(760, 290, Node(crown(0, 0, 3.6), 0, 60, size=1.4).swing("r", 4, 2), t=1.3, s=.9, light="#ffb05a77"))
    s.cam((0, 0, 40, 1.12), (d, 20, 20, 1.24))

    # the belt and the heavy mace
    s = f.shot(3, 1, 2)
    s.add(sky("dawn"), far_hills([ROCK[1], ROCK[3], ROCK[2]], 440, .35, 41), meadow(660, *SAND, step=90))
    s.add(Node(more.tent(330, 740, 1.25, more.BL, more.YE), depth=.85, size=1), Node(more.tent(1330, 720, 1, more.RD, more.YE), depth=.85, size=1), flag(560, 760, 300, "#2b4fa0"), flag(1120, 750, 280, "#c4382f", -1))
    d = s.D
    men = [s.add(soldier(x, 806, n, s=1, flip=fl)) for x, n, fl in ((1160, 1, -1), (1290, 2, -1), (430, 3, 1))]
    for m in men:
        lance = extra(more.spear(0, 60, 260, 0))
        m.front.hand.add(carry(m, lance, .01, 48, -120, .01))
        carry(m, lance, d * .62, 60, -150, .4)
    lord = s.add(tahmuras(800, 836, s=1.26, front=(52, -96), back=(-48, -96)))
    band = P("M-30 -112C-12 -104 14 -104 32 -112L32 -96C14 -88 -12 -88 -30 -96Z", GOLD, INK, 1.4) + C(2, -99, 9, "#c4382f", INK, 1.4) + P("M-6 -94L-18 -52M8 -94L16 -56", "none", GOLD, 5)
    lord.hold.kids.insert(2, Node(band, sx=.1, o=0, size=1.4).to(1, .1, o=1).to(1, .5, OUT, sx=1))
    lord.front.hold(.4, 8, -100, .5).hold(1.6, 74, -96, .6)
    lord.back.hold(.4, -6, -100, .5)
    club = mace(0, 1)
    club.at["o"] = 0
    lord.back.hand.add(club.to(1.9, .25, o=1))
    for t, x, y, dur, way in ((1.5, -66, -96, .5, -150), (2.4, -58, -136, .7, -24)):
        lord.back.hold(t, x, y, dur)
        club.to(t, dur, r=way - lord.back.now("r") - lord.back.lower.now("r"))
    lord.head.to(2.6, .5, r=-6)
    s.cam((0, 0, 80, 1.5), (1.6, 0, 80, 1.5), (d, 0, 40, 1.26))

    # the battle
    s = f.shot(3, 2, 5)
    a, b, d = s.at(1), s.at(2), s.D
    s.add(sky("storm"), ridge([(-240, 420), (200, 360), (560, 460), (900, 430), (1300, 330), (1860, 280)], .45, 460, 122, None, 5), meadow(650, "#dccfae", "#b99f7a", step=100))
    s.add(Node(cloud(0, 0, 1, 1, "#5d6480", "#2a2f4a"), 1250, 190, s=1.7, size=1.7, depth=.3).to(0, d, LINEAR, x=1050), Node(cloud(0, 0, 1, -1, "#6d7490", "#2a2f4a"), 700, 150, s=1.3, size=1.3, depth=.3).to(0, d, LINEAR, x=560))
    horde = [demon(x + 900, y, n, z, -1) for x, y, n, z in ((1010, 756, 1, .46), (1200, 750, 3, .46), (1390, 760, 0, .5), (1520, 822, 2, .6))]
    wizards = [Person(x + 900, 800, c, e, "turban", "#d9d3cc", s=1, flip=-1, skin="#b7a8bf", hatc="#7d1f14", motif="#8f7fb8", front=(50, -200)) for x, c, e in ((1090, "#2a2233", "#4a3a5a"), (1300, "#3a1f2f", "#2a2233"))]
    lead = black_demon(1880, 836, .8, -1)
    s.add(*horde[:3], *wizards, horde[3], lead)
    for i, m in enumerate(horde):
        m.to(0, 3, OUT, x=m.at["x"] - 900).stamp(0, 3.2, .7)
        m.pose(0, (-150, -20), (30, -30), .01)
        m.head.swing("y", 6, .35, i * .3, 1.4, b)
        m.back.swing("r", 10, .6, i * .3, 0, b)
    for i, w in enumerate(wizards):
        w.walk(0, 3, x=w.at["x"] - 900, ease=OUT)
        w.talk((1.5, b))
        w.front.hand.add(Node(None, 0, 8, glow=[70, "#b06fe0aa"]).swing("s", .2, .5), Node(None, 0, 0, dust=dict(n=16, box=[-8, -4, 8, 4], vy=-60, sway=18, life=1.2, size=[4, 11], colors=["#8f5fc4aa", "#5dbf8f88"])))
        w.lean(b + 1 + i * .2, 24, .4).to(b + 1.2 + i * .2, .5, o=0)
        s.add(puff(w.now("x"), 700, b + 1 + i * .2, ("#8f5fc4aa", "#2a2233aa")))
    lead.to(0, 3, OUT, x=960).stamp(0, 3.1, .8)
    lead.pose(0, (-60, -40), (30, -30), .01).pose(2.6, (-165, 10), (120, 20), .4)
    lead.head.swing("y", 7, .3, 0, 1.5, a + .5)
    s.add(Node("".join(P(f"M{-70 + i * 50} 0Q{-90 + i * 50} -40 {-64 + i * 46} -80", "none", "#f0c25a", 5) for i in range(4)), 1060, 390, o=0, size=1).to(1.8, .4, o=.8).swing("s", .12, .4).to(a, .4, o=0))
    ride = Ahriman(-320, 842, .76)
    weapon = mace(160, .9)
    ride.front.hand.add(weapon)
    s.add(ride)
    ride.gallop(a - .9, 1.7, x=590, ease=OUT, period=.5)
    ride.front.hold(a - .6, 40, -262, .4)
    hit = max(a + 1, b - .5)
    ride.front.hold(hit, 150, -170, .2, IN).hold(hit + 1, 90, -130, .6)
    weapon.to(hit + 1, .6, r=200)
    s.add(flash(hit + .2, .7))
    lead.pose(hit + .2, (60, 20), (80, 30), .3)
    lead.to(hit + .25, .9, IN, r=82, x=1010, y=852).to(hit + 1.6, 1, o=0)
    s.add(dustcloud(1050, 830, 400, "#cbb99088", 26, o=0).to(hit + .9, .2, o=1).to(hit + 2, .8, o=0))
    for i, m in enumerate(horde):
        x, z = m.now("x"), m.at["s"]
        t = b + 1 + i * .35
        if i == 1:
            m.to(t, .7, IN, r=70, y=790).to(t + 1, .7, o=0)
            continue
        m.pose(t + .5, (10, -10), (-10, -8), .4)
        m.head.to(t + .9, .5, r=14, y=-334)
        s.add(spell(x, m.at["y"] - 225 * z, t, z * 1.12, 116))
    s.cam((0, 120, 20, 1.1), (a - .6, 40, 20, 1.1), (hit + .4, 0, 40, 1.26), (d, 170, 20, 1.18))

    # the prisoners
    s = f.shot(4, 0, 2)
    s.add(*court)
    s.add(rug(780, 620, 1050, 220), seat(1130, 742, "#7c1f2c", s=1.18))
    a, d = s.at(1), s.D
    lord = s.add(tahmuras(1130, 697, flip=-1, s=1.16, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(shahrasp(1350, 806, flip=-1, s=1.08))
    group = Node(None, -760, 0)
    s.add(group)
    for i, (x, y, n, z) in enumerate(((330, 800, 1, .48), (500, 826, 0, .54), (700, 834, 2, .54))):
        m = demon(x, y, n, z)
        m.pose(0, (6, -60), (-4, -60), .01)
        m.head.at["r"] = 14
        m.stamp(0, 2.6, .8)
        ties = spell(x, y - 225 * z, None, z * 1.05, 116)
        group.add(m, ties)
        m.to(2.9 + i * .15, .5, y=y + 34, sy=.86)
        ties.to(2.9 + i * .15, .5, y=y - 225 * z + 54)
        m.head.to(a + i * .2, .5, r=-6).swing("y", 5, .45, i * .3, a, d - .4)
        m.pose(a + .2 + i * .15, (-60, -80), (-30, -90), .5)
    guard = soldier(900, 820, 2, s=1.06)
    guard.back.hold(0, -70, -110, .01)
    group.kids.insert(0, rope(560, 620, 830, 702, 30).to(2.8, .3, o=0))
    group.add(guard)
    guard.walk(0, 2.6)
    group.to(0, 2.6, LINEAR, x=0)
    guard.walk(3, 1, x=915, y=770, pace=.4).turn(4.1, -1)
    learn = Node(None, kids=[Node(page("persian"), -56, 4, r=-8, s=.95, size=1.2), Node(page("roman"), 62, 4, r=8, s=.95, size=1.2)])
    s.add(thought(720, 262, learn, t=a + (d - a) * .42, s=1))
    lord.head.to(a + (d - a) * .5, .5, r=-6)
    lord.front.hold(a + (d - a) * .6, 20, -150, .7)
    s.cam((0, 0, 40, 1.1), (a, 0, 50, 1.2), (d, 20, 30, 1.25))

    # nearly thirty kinds of writing
    s = f.shot(4, 2)
    s.add(*hall(560, a="#1f6f78", b="#c4382f"))
    s.add(rug(800, 660, 1000, 190, "#1a3277", "#7c1f2c"))
    a, d = s.at(1), s.D
    lord = s.add(tahmuras(620, 836, s=1.22, seated=True, front=(20, -100), back=(-40, -70)))
    team = [s.add(demon(x, y, n, z, fl)) for x, y, n, z, fl in ((250, 812, 1, .52, 1), (1360, 812, 0, .54, -1), (1090, 838, 2, .56, -1))]
    for i, m in enumerate(team):
        m.pose(0, (6, -50), (-4, -50), .01)
        s.add(spell(m.at["x"], m.at["y"] - 225 * m.at["s"], None, m.at["s"] * 1.05, 116)).loose(1.2 + i * .15)
        m.pose(1.5 + i * .15, (-100, -40), (100, 40), .5).pose(2.3 + i * .1, (-20, -40), (10, -30), .5)
    lord.front.hold(.5, 84, -150, .5)
    lord.talk((.5, 1.5))
    s.add(desk(800, 846, 1.1))
    lord.front.hand.add(pen(o=0).to(a - .3, .3, o=1))
    lord.front.hold(a - .6, 92, -88, .6).shake(a + .2, d, 8, .4)
    lord.head.to(a - .3, .5, r=10)
    team[2].pose(a, (-55, -50), (10, -30), .5)
    team[2].back.swing("r", 7, 1.2, 0, a + .4, d)
    team[2].head.swing("y", 4, .5, 0, a, d)
    team[1].pose(a + 2, (-150, -20), (10, -30), .6)
    named = [s.at(1, q) for q in (.44, .54, .63, .72, .84)]
    for i, (kind, t) in enumerate(zip(("persian", "arabic", "roman", "chinese", "wedges"), named)):
        x = 460 + i * 170
        s.add(Node(page(kind), 830, 760, s=.2, o=0, size=1.6).to(t - .4, .2, o=1).to(t - .4, .9, OUT, x=x, y=282 + (i % 2) * 34, s=1.12).swing("r", 3, 3, i * .23))
    s.cam((0, 0, 60, 1.16), (a, 0, 40, 1.2), (d, 0, 20, 1.12))

    # the Binder of Demons
    s = f.shot(5)
    a, d = s.at(1), s.D
    s.add(sky("dusk"), sun(300, 260), drift(170, 1, 900, 10, -1), far_hills(None, 440, .35, 61), meadow(640, "#c9d6a4", "#8faa7a"))
    s.add(trees(("cypress", 60, 750, 340), ("blossom", 1500, 760, 380)), seat(800, 770, "#7c1f2c", s=1.2))
    lord = s.add(tahmuras(800, 724, s=1.18, seated=True, beard="#d9d3cc", front=(56, -80), back=(-54, -70)))
    lord.head.to(1, 1.5, r=8)
    lord.hide(2.6, 1.6)
    s.add(Node(crown(0, 0, 2.4), 800, 722, o=0, size=2.4).to(2.8, 1.4, o=1), Node(None, 800, 690, glow=[130, "#fff0b0aa"], o=0).to(2.8, 1.4, o=1).swing("s", .07, 2))
    s.add(Loom(1300, 800, 1, d - 3, .86))
    girl = s.add(farmer(1170, 832, 3, s=1, front=(70, -136), back=(58, -108)))
    girl.front.swing("r", 14, .8)
    hawker = s.add(farmer(330, 826, 4, s=1.02, front=(76, -140)))
    bird = extra(falcon(), 0, -6, 1.15)
    hawker.front.hand.add(carry(hawker, bird, .01, 76, -140, .01).swing("r", 5, 1.3))
    child = s.add(Person(560, 842, "#d9762b", None, "cap", None, s=.84, seated=True, hatc="#2f7a56", front=(62, -80)))
    child.head.at["r"] = 10
    child.front.hand.add(pen())
    child.front.shake(.3, d, 9, .4)
    s.add(desk(664, 846, .72), Fowl(1010, 838, 1.05, -1, True, "#c4382f").crow(d - 2.6), Fowl(930, 842, .9, -1).peck(1, d - 1))
    s.add(Cat(160, 838, .95))
    legend = Node(None, 800, 330, s=.4, o=0, kids=[Node(None, glow=[430, "#ffe08a99"]), Ahriman(0, 190, .86)])
    legend.kids[1].gallop(a, d - a, period=.7)
    s.nodes.insert(4, legend.to(a, 1.2, o=1).to(a, d - a, OUT, s=.52, y=300))
    s.cam((0, 0, 90, 1.4), (2.6, 0, 80, 1.36), (a + 1, 0, 30, 1.1), (d, 0, 20, 1.08))
    return f
