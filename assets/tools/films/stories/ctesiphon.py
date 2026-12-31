"""The palace of Ctesiphon, and the builder who asked for time."""
from cast import *
from sets import *
from stage import Film
from darab import bricks
from lonbak import bricks as brickwork
from shirin import MEN, carry, khosrow
from ruzbeh import purse

TEAL, WOOD, SILK = "#1f6f78", "#a8743f", "#e5405a"
PALE = "#fff6dae6"  # behind thoughts that stand before tiles
APEX, WALL = 600, 400  # how high the vault and the walls of the palace are


# ---- the people

def farghan(x, y, **k):
    return Person(x, y, TEAL, "#dfe7ee", "cap", "#7a3a1c", **{"s": 1.12, "hatc": "#2b4fa0", "front": (34, -108), "back": (-28, -104), **k})


def wise(x, y, n=0, **k):
    """The old men who watch the measuring."""
    robe, coat, beard, tip = [("#7a559c", "#e6bf73", "#f7f3ea", "#c4382f"), ("#fbf0dc", "#f3e3b8", "#8d8478", "#d9a93a"), ("#1f6f78", "#fbf6ea", "#f7f3ea", "#7a559c")][n]
    return Person(x, y, robe, coat, "turban", beard, **{"s": 1.08, "hatc": tip, "front": (34, -108), "back": (-28, -104), **k})


def mason(x, y, n=0, **k):
    """0 to 3 are Romans, 4 comes from India, 5 from China."""
    robe, coat, hat, beard, tip, skin = [("#c98f28", "#8a5a3c", "cap", "#241914", "#c4382f", "#f6d9bd"), ("#8a5a3c", None, "cap", "#241914", "#2f7a56", more.SK2), ("#2b4fa0", "#e39f8f", "cap", None, "#d9762b", "#f6d9bd"), ("#a8396b", None, "cap", "#8d8478", "#1f6f78", "#f6d9bd"), ("#fbf0dc", "#d9762b", "turban", "#1b1118", "#2f7a56", "#c08a5e"), ("#2f7a86", "#f0c25a", "none", None, None, "#f3dcae")][n]
    p = Person(x, y, robe, coat, hat, beard, **{"s": 1.04, "hatc": tip, "skin": skin, "front": (34, -108), "back": (-28, -104), **k})
    if n == 5:
        p.head.add(Node(P("M-42 -34Q-8 -62 2 -84Q12 -62 46 -34Q2 -22 -42 -34Z", "#e6c36a", INK, 1.5) + "".join(P(f"M2 -82L{q} -31", "none", "#a8743f", 1.1) for q in (-26, -10, 6, 24)), size=1.5))
    return p


def treasurer(x, y, **k):
    return Person(x, y, "#2f7a56", "#f0c25a", "turban", "#5a3620", **{"s": 1.1, "hatc": "#2b4fa0", "front": (34, -108), "back": (-28, -104), **k})


# ---- what they hold

def load():
    return Node("".join(rect(-23 + k * 3, -17 - k * 18, 46, 17, "#d79a5c", INK, 1.3) for k in range(3)), size=1.4)


def hammer():
    return Node(P("M0 16V-70", "none", INK, 8) + P("M0 16V-70", "none", WOOD, 5) + rect(-22, -88, 44, 24, "#6f7f97", INK, 1.6), size=1.3)


def spade():
    return Node(P("M0 60V-90", "none", INK, 9) + P("M0 60V-90", "none", WOOD, 6) + P("M-18 56H18V92Q0 114 -18 92Z", "#9aa8b8", INK, 1.6), size=1.2)


def line(d, w=5):
    return P(d, "none", INK, w + 3.4) + P(d, "none", SILK, w) + P(d, "none", "#fff", 1.6, x='stroke-dasharray="5 7"')


def coil(sealed=True):
    """The cord, wound up; .seal is the wax."""
    a = Node("".join(line(cr([(math.cos(i * .7) * rx, math.sin(i * .7) * ry) for i in range(9)], True), 4) for rx, ry in ((31, 19), (24, 13))) + line(cr([(24, 10), (32, 28), (22, 44)]), 4), size=1.7)
    a.seal = Node(C(20, 46, 13, "#8a2433", INK, 1.5) + shamseh(20, 46, 9, 8), o=1 if sealed else 0, size=1.8)
    return a.add(a.seal)


# ---- the palace: 0, 0 is the middle of its foot

def inner(h):
    """Half the width of the great opening at a height."""
    return 200 * math.sqrt(max(0, 1 - h / APEX))


def niche(x, h, w=52, high=96):
    return P(archp(x, -h, w, high), "#a8713f", GOLD, 3)


def scaffold(x0=270, x1=500, top=470):
    def pole(a, b, c, d, w=5):
        return P(f"M{a} {-b}L{c} {-d}", "none", INK, w + 2.6) + P(f"M{a} {-b}L{c} {-d}", "none", WOOD, w)
    mid = (x0 + x1) / 2
    return "".join(pole(x, 0, x, top) for x in (x0, mid, x1)) + "".join(pole(x0 - 16, h, x1 + 16, h, 8) for h in (130, 270, 410)) + pole(x0, 0, mid, 130, 3) + pole(mid, 130, x1, 270, 3) + pole(x0, 270, mid, 410, 3)


def walls(poles=True):
    """The two walls, still without the vault."""
    o = ""
    for q in (-1, 1):
        top = [(470, 372), (430, 372), (430, WALL - 12), (330, WALL - 12), (330, WALL)] if q < 0 else [(470, 340), (420, 340), (420, 372), (350, 372), (350, WALL)]
        side = [(inner(h), h) for h in range(WALL, -1, -40)]
        o += bricks("M470 0".replace("470", str(470 * q)) + "".join(f"L{x * q:.1f} {-h}" for x, h in top + side) + "Z", -470 if q < 0 else 110, -WALL, -110 if q < 0 else 470, 0)
        o += P(cr([((x + 9) * q, -h) for x, h in side]), "none", TEAL, 8)
        for k, h in enumerate((20, 146, 272)):
            o += "".join(niche(x if q > 0 else -x - 52, h, 52, 96 if h < 272 or x < 340 else 60) for x in (262, 332, 402))
            if k:
                a, b = inner(h - 14) + 14, 470
                o += rect(a if q > 0 else -b, -h + 8, b - a, 12, TEAL, INK, 1.2)
    return o + (scaffold() if poles else "")


def finished():
    """The palace with its great vault."""
    way = [(inner(h), h) for h in range(0, APEX, 25)] + [(0, APEX)]
    way = way + [(-x, h) for x, h in way[-2::-1]]
    opening = "M" + "L".join(f"{x:.1f} {-h}" for x, h in way) + "Z"
    o = bricks("M-470 0V-500H470V0Z", -470, -500, 470, 0) + merlons(-470, -500, 940, TEAL)
    for q in (-1, 1):
        for h in (20, 146, 272, 392):
            o += "".join(niche(x if q > 0 else -x - 52, h, 52, 96 if h < 390 else 84) for x in (262, 332, 402))
        for h in (138, 264, 384):
            a = inner(h) + 14
            o += rect(a if q > 0 else -470, -h, 470 - a, 12, TEAL, INK, 1.2)
    o += "".join(P(block(k), "#e3bd86", INK, 1.4) for k in range(8))
    o += P(cr([(-250 * math.sqrt(1 - h / 645), -h) for h in range(0, 400, 30)]) + f"L{-inner(390):.1f} -390L-200 0Z", "#e3bd86", INK, 1.4) + P(cr([(250 * math.sqrt(1 - h / 645), -h) for h in range(0, 400, 30)]) + f"L{inner(390):.1f} -390L200 0Z", "#e3bd86", INK, 1.4)
    o += P(opening, lg("#5a3620", "#c98f4a", "#f6dfa4"), INK, 2)
    for k, c in ((.82, "#8a5a3c"), (.64, "#a8743f"), (.46, "#d9a45c")):
        o += P("M" + "L".join(f"{x * k:.1f} {-h * k:.1f}" for x, h in way), "none", c, 7)
    o += P("M" + "L".join(f"{x:.1f} {-h}" for x, h in way), "none", TEAL, 13) + P("M" + "L".join(f"{x * 1.05:.1f} {-h * 1.012:.1f}" for x, h in way), "none", GOLD, 4)
    return o + P(f"M0 {-APEX}V-330", "none", GOLD, 3) + crown(0, -308, 1.5)


def block(k, n=8):
    """One of the n stones of the vault."""
    def q(u, out):
        x, w, a = (157 * u, 250, APEX + 45) if out else (115 * u, 200, APEX)
        return x, -a * (1 - (x / w) ** 2)
    a, b = -1 + 2 * k / n, -1 + 2 * (k + 1) / n
    m = (a + b) / 2
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in (q(a, 0), q(m, 0), q(b, 0), q(b, 1), q(m, 1), q(a, 1))) + "Z"


class Vault(Node):
    """The vault alone, stone by stone."""

    def __init__(self, size=1, **k):
        super().__init__(None, **k)
        self.stones = []
        for i in range(8):
            u = (-1 + 2 * (i + .5) / 8) * 136
            cx, cy = u, -622 * (1 - (u / 225) ** 2)
            box = bricks(block(i), -160, -650, 160, -380)
            self.stones.append(Node(G(box, f"translate({-cx:.1f} {-cy:.1f})"), cx, cy, size=size))
        self.add(*self.stones)

    def build(self, t, step):
        for i, n in enumerate((0, 7, 1, 6, 2, 5, 3, 4)):
            stone = self.stones[n]
            y = stone.at["y"]
            stone.at.update(y=y - 60, o=0)
            stone.to(t + i * step, step, OUT, y=y, o=1)
        return self

    def fall(self, t):
        for i, n in enumerate((3, 4, 2, 5, 1, 6, 0, 7)):
            stone = self.stones[n]
            stone.to(t + i * .09, .8, IN, y=-20 - (i % 3) * 22, x=stone.at["x"] * .8, r=(-60, 50, 80, -40)[i % 4])
        return self


def small(art, y=106, s=.3, **k):
    """A palace for the thoughts."""
    return Node(art, 0, y, s=s, size=.62, **k)


def dream_of_haste(t, broken, art):
    """What would happen to a vault that is built too early."""
    v = Vault(.62)
    v.fall(broken)
    left, right = Node(None, 0, 0, kids=[Node(art, size=.62)]), Node(None, -30, -60, o=0, dust=dict(n=26, box=[-190, -60, 260, 40], vy=-60, sway=30, life=1.4, size=[14, 40], colors=["#e8cfaeaa", "#c99a5a88"]))
    right.to(broken + .5, .3, o=1)
    left.swing("x", 7, .16, 0, broken - .4, broken + 1)
    return Node(None, 0, 118, s=.38, kids=[v, left, right])


# ---- places

def cliff(top, art=None):
    """One wall from near, with its slanting edge; its top is at y = top."""
    o = bricks(f"M{L} 900V0H820L872 900Z", L, 0, 880, 900) + P("M811 0L863 900", "none", TEAL, 9)
    for h in (26, 246, 466):
        o += "".join(P(archp(x, h + 176, 92, 152), "#a8713f", GOLD, 4) for x in (-150, -10, 130, 270, 410)) + rect(L, h + 184, 1062 + h * .058, 18, TEAL, INK, 1.4)
    return Node(o, 0, top, size=.95)


def jail(shut=True):
    """A dark cell behind a grating, and the yard before it. Returns the layers behind the prisoners, the grating, and the wall."""
    back = Node(rect(200, 200, 740, 520, lg("#2b2740", "#4a4560")) + P(archp(520, 420, 100, 130), lg("#6d9bd6", "#f9ecc4"), INK, 6) + P("M553 420V310M587 420V310", "none", INK, 6), size=.8)
    ground = Node(rect(L, 690, WIDE, 500, lg("#cbb99a", "#a8946f"), INK, 2) + "".join(P(f"M{L + i * 130 + (r % 2) * 65} {690 + r * 44}v44M{L} {690 + r * 44}H{L + WIDE}", "none", "#8a7654", 1.4) for r in range(8) for i in range(17)), size=.75)
    bars = "".join(P(f"M{x} 250V712", "none", INK, 13) + P(f"M{x} 250V712", "none", "#8793a3", 8) for x in range(270, 900, 62)) + "".join(P(f"M230 {y}H910", "none", INK, 13) + P(f"M230 {y}H910", "none", "#8793a3", 8) for y in (330, 500, 670))
    c, l = "#8f8aa0", "#625c78"
    front = Node(brickwork(L, T, WIDE, 390, c, l, 70, 36) + brickwork(L, 260, 470, 432, c, l, 70, 36) + brickwork(910, 260, 930, 432, c, l, 70, 36) + rect(222, 252, 696, 16, "#4a4560", INK, 1.6) + P(archp(1240, 690, 150, 270), "#5a3620", INK, 5) + P("M1315 420V690", "none", INK, 3), size=.8)
    return [back, ground], Node(bars, y=0 if shut else -440, size=1), front


def great_hall():
    """Under the finished vault."""
    def arch(w, top, foot=560):
        pts = [(800 + w * math.sin(a), foot - (foot - top) * math.cos(a) ** 2) for a in (-math.pi / 2 + math.pi * i / 40 for i in range(41))]
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    o = brickwork(L, T, WIDE, 560 - T, "#e3bd86", "#b07f4a", 54, 27)
    for x in (-150, 0, 1510, 1660):
        o += P(archp(x, 540, 92, 210), "#a8713f", GOLD, 4)
    for k in range(6):
        d = arch(700 - k * 72, -330 + k * 62)
        o += P(d, mix("#d9a765", "#7a4a2a", k / 6), INK, 1.6) + P(d, "none", (TEAL, GOLD)[k % 2], 14 if k % 2 == 0 else 6)
    d = arch(270, 44)
    o += P(d, "#1a3277", INK, 2) + clip(d, tiles(520, 40, 560, 520, TEAL, "#c98f28", "#f3e2c2", 26)) + P(d, "none", GOLD, 8)
    return Node(o + rect(L, 540, WIDE, 22, "#1a3277", GOLD, 2.4), depth=.9, size=.8)


def hanging_crown(x=800, y=-120, length=500):
    """The crown on its golden chain, with a jewel in every link."""
    links = "".join(C(0, 20 + i * 24, 11, "none", INK, 7) + C(0, 20 + i * 24, 11, "none", GOLD, 4.4) + C(0, 32 + i * 24, 4.6, ("#c4382f", "#2b4fa0", "#fbf6ea", "#2f7a56")[i % 4], INK, 1) for i in range(int((length - 90) / 24)))
    top = Node(None, 0, length - 24, kids=[Node(None, 0, -20, glow=[170, "#ffe9a0aa"]).swing("s", .07, 2.3), Node(crown(0, 0, 3.5) + P("M-60 -70L0 -92L60 -70", "none", GOLD, 4), size=1.5)])
    return Node(links, x, y, size=1.2, kids=[top]).swing("r", .7, 4.2)


def film():
    f = Film("ctesiphon", "#5b4a1f")
    court = hall(560, a=TEAL, b="#c98f28")
    hills, green = far_hills(None, 430, .35, 14), meadow(660)
    bare, whole = walls(), finished()

    def site(x=800, y=690, s=.8):
        return Node(bare, x, y, s=s, size=1)

    # a palace for two hundred years
    s = f.shot(0, 0, 1)
    s.add(*court)
    s.add(rug(), seat(1000, 742, TEAL, s=1.18), thought(610, 262, small(whole), t=.7, s=.95, light=PALE))
    man = s.add(khosrow(1000, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    man.talk((.8, s.D - .5))
    man.front.hold(.7, 100, -150, .6).shake(1.6, s.D, 9, .8)
    for i, (x, g) in enumerate(((330, 1), (480, 1), (1260, -1), (1390, -1))):
        s.add(noble(x, 804 + (i % 2) * 20, MEN[i], s=1.04, flip=g)).nod(2 + i * .5, 9)
    s.cam((0, 0, 40, 1.12), (s.D, -40, 40, 1.24))

    # from Rome, India and China
    s = f.shot(0, 1, 2)
    s.add(sky("gold"), sun(300, 180), drift(170, 1, 700, 10), far_hills([ROCK[1], ROCK[3]], 420, .3, 7), meadow(650, *SAND, step=110))
    big = s.add(elephant(-150, 800, .92, 1, "#c4382f"))
    big.walk(0, s.D, x=460)
    beast = s.add(camel(-380, 826, 1, 1, "#2b4fa0"))
    beast.walk(0, s.D, x=170)
    for i, (n, x, tool) in enumerate(((4, 250, spade), (5, 420, load), (3, 560, hammer), (1, 700, load), (0, 840, hammer))):
        p = s.add(mason(x - 60, 826 + (i % 2) * 10, n))
        p.walk(0, s.D, x=x + 420)
        thing = tool()
        p.front.hand.add(thing)
        carry(p, thing, 0, 66, -112, .01, 0 if tool is load else 14)
    s.cam((0, -150, 50, 1.2), (s.D, -40, 50, 1.14))

    # Farghan
    s = f.shot(0, 2)
    s.add(*court)
    s.add(rug(), seat(1120, 742, TEAL, s=1.18))
    a, b, c = s.at(1), s.at(2), s.at(3)
    man = s.add(khosrow(1120, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    for i, (n, x) in enumerate(((3, 170), (4, 300), (5, 430))):
        p = s.add(mason(x, 806 + (i % 2) * 14, n))
        p.nod(1.2 + i * .3, 10)
    hero = s.add(farghan(480, 830, s=1.16))
    hero.walk(0, 1.5, x=740, pace=.4)
    hero.lean(1.7, 18, .5).lean(2.7, 0, .5)
    man.talk((a, c - .2))
    man.front.hold(a, 96, -150, .5).shake(a + .6, b, 9, .8).hold(c, 56, -80, .6)
    rain_ = Node(None, 0, 0, o=0, kids=[Node(cloud(-10, -92, 1.1, 1, "#aab3c6", "#5d6a85"), size=1), Node(None, dust=dict(n=40, box=[-150, -76, 150, -60], vy=230, vx=-20, life=.8, size=[1.6, 3], colors=["#5f9fdc", "#a9d2f2"], shape="line"))])
    flakes = Node(None, 0, 0, o=0, kids=[Node(cloud(-10, -92, 1.1, -1, "#f7fafd", "#8fa6c4"), size=1), Node(None, dust=dict(n=44, box=[-160, -76, 160, -60], vy=74, sway=14, life=2.4, size=[3, 6], colors=["#ffffff"]))])
    heat = Node(None, 128, -72, o=0, kids=[Node(None, glow=[150, "#fbe08acc"]), Node(sunny(0, 0, 36), size=1.2).to(0, 60, LINEAR, r=300)])
    q = (b - a) / 3
    for i, w in enumerate((rain_, flakes, heat)):
        w.to(a + .5 + i * q * .85, .4, o=1)
        if i < 2:
            w.to(a + .5 + (i + 1) * q * .85, .4, o=0)
    s.add(thought(850, 262, small(whole), rain_, flakes, heat, t=a, s=.92, light=PALE))
    hero.front.hold(c - .2, 16, -128, .5).hold(c + 1, 70, -130, .5)
    hero.talk((c, s.D - .3))
    hero.lean(c, 10, .5).lean(c + .9, 0, .4)
    s.cam((0, -130, 50, 1.2), (a, 60, 40, 1.16), (s.D, 90, 40, 1.24))

    # the foundations and the walls
    s = f.shot(1, 0, 2)
    a = s.at(1)
    s.add(sky("day"), drift(170, 1, 300, 14), Node(sky("night").art, depth=.15, size=.6, o=0).to(a - .3, 1.6, o=1), twinkle(o=0).to(a, 1.4, o=1))
    s.add(moonlight(800, 330).to(a - .2, 2.6, OUT, y=200))
    s.nodes[-1].at["o"] = 0
    s.nodes[-1].to(a - .3, .8, o=1)
    s.add(hills, meadow(570))
    s.add(Node(P(cr([(130, 640), (420, 622), (800, 628), (1180, 622), (1470, 640), (1500, 800), (100, 800)], True), lg("#4a2f1e", "#7a5436"), INK, 2) + "".join(P(f"M{200 + i * 41} {648 + (i * 37) % 60}l22 4", "none", "#a8825a", 2) for i in range(31)), size=.9))
    s.add(Node(bare, 800, 1130, s=.94, size=1).to(a - .6, s.D - a - .1, SOFT, y=712))
    rows = Node("".join(rect(270 + i * 76 + (r % 2) * 30, 734 - r * 30, 72, 28, ("#b7bccb", "#a4aabc", "#c9c3b8")[(i + r) % 3], INK, 1.5) for r in range(2) for i in range(14)), o=0, size=1)
    s.add(rows.to(a - 1.7, .7, o=1).to(a - .1, .5, o=0))
    for i, (n, x, g) in enumerate(((0, 440, 1), (2, 690, -1), (1, 950, 1), (3, 1190, -1))):
        p = s.add(mason(x, 836, n, flip=g, s=1))
        tool = spade()
        p.front.hand.add(tool)
        carry(p, tool, 0, 56, -90, .01, -24)
        p.back.hold(0, 34, -130, .01)
        t = .2 + i * .15
        while t < a - 1.9:
            p.lean(t, 20, .4).lean(t + .5, -4, .4)
            t += 1.05
        p.hide(a - .7, .4)
    for i in range(7):
        s.add(Node(rect(-34, -26, 68, 40, ("#b7bccb", "#c9c3b8")[i % 2], INK, 1.6), 330 + i * 155, 560, o=0, size=1.1).to(a - 2.5 + i * .13, .05, o=1).to(a - 2.45 + i * .13, .5, IN, y=726, r=(-1) ** i * 9).to(a - .4, .3, o=0))
    s.add(Node(green.art, 0, 72, size=.75))
    chief = s.add(farghan(210, 836, s=1.06))
    chief.front.hold(.3, 92, -150, .5).shake(1, a - .4, 10, .7).hold(a, 60, -240, .7)
    chief.head.to(a + .2, .6, r=-9)
    for i, (n, x, g) in enumerate(((1, -80, 1), (4, 1690, -1), (5, 1840, -1))):
        p = s.add(mason(x, 838 - i * 6, n, flip=g))
        stack = load()
        p.front.hand.add(stack)
        carry(p, stack, 0, 66, -108, .01)
        p.walk(a - .8, s.D - a + .8, x=x + g * 640)
    s.cam((0, -40, 60, 1.2), (a, 0, 50, 1.16), (s.D, 0, 0, 1.08))

    # silk becomes a cord
    s = f.shot(1, 2, 3)
    near = Node(bricks(f"M{L} {T}H{L + WIDE}V720H{L}Z", L, T, L + WIDE, 720) + "".join(P(archp(x, 610, 170, 330), "#a8713f", GOLD, 6) for x in range(-130, 1700, 260)) + rect(L, 196, WIDE, 24, TEAL, INK, 1.6), depth=.85, size=.75)
    s.add(near, meadow(640))
    m = s.D * .55
    for x, n, g in ((330, 0, 1), (1270, 1, -1)):
        s.add(wise(x, 806, n, flip=g)).nod(m + .4, 10)
    chief = s.add(farghan(800, 800, s=1.14, front=(36, -120)))
    chief.talk((.3, m))
    chief.head.to(.4, .5, r=8)
    pair = [s.add(mason(x, 836, n, flip=g, s=1.12, front=(84, -112))) for x, n, g in ((480, 0, 1), (1120, 2, -1))]
    strands = Node(None, 574, 710)
    for i, c in enumerate(("#f08aa0", SILK, "#c42a48", "#f3b6c2")):
        d = cr([(k * 45.2, math.sin(k * 1.25 + i * 1.6) * 34) for k in range(11)])
        strands.add(Node(P(d, "none", INK, 7) + P(d, "none", c, 4.6), size=1.1).swing("sy", .3, .7, i * .25))
    s.add(strands.to(.4, m, sy=.1).to(m, .4, o=0))
    s.add(Node(line("M0 0H452"), 574, 710, o=0, size=1.4).to(m - .1, .4, o=1).swing("y", 2.5, .3, 0, m, s.D))
    for p in pair:
        p.front.shake(.2, m + .4, 9, .34)
        p.back.hold(.2, 66, -100, .4).shake(.6, m + .4, 9, .34, )
    s.cam((0, 0, 60, 1.26), (s.D, 0, 90, 1.44))

    # from the top down to the ground
    s = f.shot(1, 3, 4)
    TOP, CORD = 350, 557
    behind = [sky("day"), drift(170, 1, 900, 10), hills, meadow(640), Node(bricks("M1290 760L1260 330H1330V300H1840V760Z", 1240, 300, 1840, 760) + P("M1299 760L1269 330", "none", TEAL, 8) + "".join(P(archp(x, h, 80, 130), "#a8713f", GOLD, 3) for x in (1400, 1520, 1640) for h in (520, 710)), depth=.92, size=.8)]
    s.add(*behind)
    s.add(cliff(TOP), Node(green.art, 0, 130, size=.75))
    chief = s.add(farghan(640, TOP, s=.84, front=(78, -120)))
    s.add(Node(line(f"M0 0V{CORD}", 6), 705, TOP - 101, sy=.02, size=1.3).to(.5, 2, IN, sy=1))
    chief.head.to(.4, .5, r=12)
    first = s.add(wise(800, 834, 0, flip=-1, s=1))
    first.front.hold(2.1, 92, -80, .5)
    first.head.to(.2, .4, r=-12).to(2.2, .6, r=10)
    for i, (x, n) in enumerate(((960, 1), (1100, 2))):
        p = s.add(wise(x, 826 + i * 10, n, flip=-1, s=1))
        p.head.to(.2 + i * .2, .4, r=-12).to(2.8 + i * .2, .5, r=8)
        p.front.hold(.5 + i * .3, 74, -200, .5).hold(2.8 + i * .2, 30, -112, .5)
        p.talk((3 + i * .6, s.D - .3))
    s.cam((0, 0, -10, 1.12), (s.D, 0, 20, 1.14))

    # the seal
    s = f.shot(1, 4)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28", night=True))
    s.add(rug(800, 670, 900, 180, "#1f3f4a", "#d9762b"), candle(1240, 700, 1.1))
    for x, c in ((270, "#7a3b22"), (400, "#2f6239")):
        s.add(Node(more.box(0, 0, 120, 70, c) + "".join(C(-42 + i * 12, -78 - (i % 3) * 8, 8, ("#c4382f", GOLD, "#2b4fa0", "#fbf6ea")[i % 4], INK, 1.1) for i in range(8)), x, 780, size=1.2))
    hero = s.add(farghan(660, 830, s=1.2))
    keeper = s.add(treasurer(960, 830, s=1.18, flip=-1))
    ring, his = coil(False), coil()
    his.at["o"] = 0
    hero.front.hand.add(ring)
    carry(hero, ring, 0, 60, -110, .01)
    hero.back.hold(.3, 66, -118, .5).hold(1.3, -28, -104, .5)
    ring.seal.to(.8, .2, o=1)
    s.add(Node(None, 734, 700, glow=[90, "#ffe9a0cc"], o=0).to(.8, .2, o=1).to(1.2, .6, o=0))
    hero.head.to(.2, .3, r=9).to(1.5, .4, r=0)
    carry(hero, ring, 1.7, 112, -122, .6)
    keeper.front.hold(1.7, 112, -122, .6)
    keeper.front.hand.add(his)
    ring.to(2.5, .05, o=0)
    his.at["r"] = 0
    carry(keeper, his, 1.7, 112, -122, .6)
    his.to(2.5, .05, o=1)
    carry(keeper, his, 2.9, 50, -116, .6)
    hero.front.hold(2.7, 34, -108, .5)
    hero.talk((1.5, s.D - 1))
    keeper.nod(3.2, 12)
    s.cam((0, 0, 70, 1.36), (s.D, 20, 70, 1.5))

    # forty days
    s = f.shot(2, 0, 5)
    s.add(sky("dusk"), drift(170, 1, 300, 9), far_hills([ROCK[4], ROCK[2]], 440, .35, 5), meadow(650, "#c9c68c", "#94955f"), site())
    a, b, d = s.at(1), s.at(2), s.at(4)
    s.add(Node(None, 800, 690, s=.8, o=0, kids=[Node(None, 0, -520, glow=[330, "#ffe9a0aa"]), Vault()]).to(a, 1, o=.85).to(b + .4, .8, o=0))
    s.add(noble(1290, 806, 1, s=1.04, flip=-1), noble(1410, 826, 2, s=1.04, flip=-1))
    man = s.add(khosrow(1070, 830, flip=-1, s=1.16))
    hero = s.add(farghan(570, 830, s=1.14))
    hero.talk((.2, b - .3))
    hero.front.hold(.3, 80, -140, .5).shake(1, a - .3, 9, .7).hold(a - .1, 66, -240, .6).hold(b, 34, -108, .6)
    hero.head.to(a, .5, r=-7).to(b, .5, r=0)
    man.head.to(a + .3, .5, r=-7).to(b - .2, .4, r=0)
    man.talk((b, s.at(3)), (d, s.D - .2))
    man.front.hold(b - .1, 84, -150, .5).hold(d - .1, 100, -170, .3).shake(d + .2, s.D, 16, .36)
    man.back.hold(b - .1, -80, -150, .5).hold(d - .2, -34, -100, .4)
    man.walk(d - .3, .5, x=960, pace=.25)
    hero.lean(d + .2, -6, .3)
    hero.back.hold(d + .3, -60, -130, .4)
    s.cam((0, -60, 30, 1.14), (b, 0, 30, 1.18), (s.D, 30, 60, 1.34))

    # he goes away at night
    s = f.shot(2, 5, 7)
    s.add(sky("night"), twinkle(), moonlight(330, 180), far_hills(more.NIGHT, 440, .35, 28), meadow(650, "#7fa58c", "#4f7d6c"), site(540))
    s.wash("#0d1a47", (0, .3), (s.D, .3))
    a = s.at(1)
    hero = s.add(farghan(700, 830, s=1.16, front=(18, -138)))
    hero.head.to(.3, .5, r=8)
    s.add(thought(1080, 270, dream_of_haste(0, 2.2, walls(False)), t=.3, s=1).to(a - .5, .6, o=0))
    hero.head.to(2.6, .4, r=-4).to(3.6, .5, r=9)
    hero.back.hold(2.5, -66, -150, .4).hold(a - .8, -28, -104, .5)
    hero.front.hold(a - .6, 34, -108, .5)
    hero.turn(a - .3, 1)
    hero.walk(a, s.D - a, x=1330, y=770, s=.84, pace=.5)
    hero.to(s.D - 1.1, .9, o=0)
    s.wash("#0a1030", (0, 0), (a, 0), (s.D, .4))
    s.cam((0, 60, 40, 1.16), (a, 90, 40, 1.2), (s.D, 170, 40, 1.2))

    # prison
    s = f.shot(2, 7, 8)
    back, grate, front = jail(False)
    s.add(*back)
    for i, (n, x) in enumerate(((3, 360), (2, 520), (1, 690))):
        p = s.add(mason(x + 160, 716 + i * 4, n, s=1.04, flip=-1))
        p.walk(0, .9, x=x, pace=.3)
        p.turn(1, 1)
        p.front.hold(1.3 + i * .15, 74, -150, .4)
        p.talk((1.6 + i * .4, 2.8 + i * .4))
    s.add(grate.to(.9, .45, IN, y=0), front)
    guard = s.add(soldier(970, 800, 1, flip=-1, s=1.08))
    guard.front.hold(.5, 76, -150, .4).hold(1.6, 40, -112, .5)
    man = s.add(khosrow(1230, 832, flip=-1, s=1.2, front=(100, -170)))
    man.front.shake(0, s.D, 14, .34)
    man.back.hold(.1, -70, -110, .3)
    man.talk((.1, s.D - .3))
    man.lean(.1, 7, .3)
    s.cam((0, 0, 30, 1.18), (s.D, -10, 50, 1.3))

    # every builder ran away
    s = f.shot(2, 8)
    s.add(sky("storm"), drift(160, 1.2, 200, 26, c="#c9d0dc"), drift(240, .9, 900, 20, -1, c="#c9d0dc"), far_hills([ROCK[4], ROCK[0]], 440, .35, 9), meadow(650, "#b9c4a0", "#87987a"), site(980, 690, .98))
    s.wash("#3b4568", (0, .2), (s.D, .2))
    m = s.D * .46
    for i, (n, x) in enumerate(((5, 700), (0, 520), (4, 340))):
        p = s.add(mason(x - 560, 818 + i * 9, n, s=1.1))
        tool = (hammer, spade, load)[i]()
        p.front.hand.add(tool)
        carry(p, tool, 0, 62, -108, .01, 10 if i < 2 else 0)
        p.walk(0, m - 1.1, x=x, pace=.42)
        p.head.to(m - 1, .4, r=-12)
        tool.to(m - .4, .2, o=0)
        s.add(Node((hammer, spade, load)[i]().art, x + 70, 740, r=80, size=1.2, o=0).to(m - .4, .1, o=1).to(m - .3, .3, IN, y=838 if i < 2 else 850))
        p.front.hold(m - .5, 50, -260, .3)
        p.back.hold(m - .5, -50, -260, .3)
        p.lean(m - .5, -9, .3).lean(m + .3, 8, .3)
        p.talk((m - .4, m + .8))
        p.turn(m + .2 + i * .1, -1)
        p.walk(m + .5 + i * .1, 2.2, x=x - 950, pace=.24)
    s.add(snow(90))
    s.cam((0, -60, 40, 1.12), (m, -20, 20, 1.14), (s.D, 60, 0, 1.12))

    # as fast as dust
    s = f.shot(3, 0, 1)
    s.add(sky("dawn"), sun(1240, 200), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 19))
    s.add(Node(bare, 1180, 660, s=.42, depth=.8, size=.6), meadow(660, *SAND, step=110))
    s.add(Node(None, -170, 838, dust=dict(n=60, box=[-300, -20, 160, 10], vx=-70, vy=-80, sway=20, life=1.4, size=[10, 40], colors=["#d9b98acc", "#c99a5a99", "#f0dcb6cc"])).to(0, s.D, LINEAR, x=930))
    ride = s.add(Horse(20, 850, .84, 1, "#e9e2d6", "#1f6f78", "#b9ada0", robe="#dfe7ee", trousers=TEAL, hat="cap", hatc="#2b4fa0", beard="#7a3a1c"))
    ride.gallop(0, s.D, x=1120, period=.44)
    s.cam((0, -160, 50, 1.2), (s.D, 120, 50, 1.24))

    # guilty man
    s = f.shot(3, 1, 4)
    s.add(*court)
    s.add(rug(), seat(1180, 742, TEAL, s=1.18))
    a = s.at(2)
    for i, x in enumerate((300, 430)):
        s.add(noble(x, 800 + i * 18, MEN[i], s=1.04)).talk((a + i, a + 1 + i))
    man = s.add(khosrow(1060, 828, flip=-1, s=1.18, front=(100, -168)))
    man.front.shake(.1, a, 15, .36).hold(a, 84, -140, .5)
    man.back.hold(a, -80, -146, .5)
    man.talk((.1, a - .2), (a, s.D - .2))
    man.walk(0, .5, x=1000, pace=.25)
    hero = s.add(farghan(700, 830, seated=True, s=1.18, front=(40, -70), back=(24, -66)))
    hero.head.to(.1, .4, r=13).to(a + .8, .6, r=-6)
    hero.front.hold(a + 1.4, 18, -118, .6)
    s.cam((0, 20, 60, 1.24), (s.D, 40, 70, 1.4))

    # the cord is too long
    s = f.shot(3, 4, 7)
    low = TOP + 90
    s.add(*[Node(n.art, n.at["x"], n.at["y"], size=n.size, depth=n.depth) for n in behind if n.art], drift(170, 1, 900, 10))
    a, b = s.at(1), s.at(2)
    ghost = Node(rect(L, TOP, 1058, 90, "#fff0b0", "none", 0) + P(f"M{L} {TOP}H815", "none", "#c4382f", 5, x='stroke-dasharray="16 11"'), o=0, size=.8)
    s.add(ghost.to(b, .6, o=.8))
    s.add(cliff(low), Node(green.art, 0, 130, size=.75))
    rungs = "M-26 0V-470M26 0V-470" + "".join(f"M-26 {-24 - i * 38}H26" for i in range(12))
    s.add(Node(P(rungs, "none", INK, 9) + P(rungs, "none", WOOD, 6), 600, 850, size=1.1))
    chief = s.add(farghan(760, 836, s=.84, flip=-1))
    ring = coil()
    chief.front.hand.add(ring)
    carry(chief, ring, 0, 60, -120, .01)
    chief.walk(.2, .7, x=600, pace=.3)
    up = max(1.6, a - 2.6)
    chief.to(1, up, LINEAR, y=low)
    for i in range(int(up / .4)):
        t = 1 + i * .4
        chief.back.hold(t, 26, -240 if i % 2 else -190, .3)
        chief.hold.to(t, .2, r=2.5 if i % 2 else -2.5)
    top = 1 + up
    chief.hold.to(top, .2, r=0)
    chief.turn(top, 1)
    chief.to(top, .3, x=640)
    chief.back.hold(top, -28, -104, .3)
    ring.to(top + .3, .2, o=0)
    chief.front.hold(top + .1, 78, -120, .3)
    chief.head.to(top + .4, .4, r=12)
    s.add(Node(line(f"M0 0V{CORD - 90}", 6), 705, low - 101, sy=.02, o=0, size=1.3).to(top + .3, .1, o=1).to(top + .4, a - top - .5, IN, sy=1))
    tail = line(cr([(0, 0), (6, 12), (34, 20), (66, 10), (92, 20), (70, 32), (34, 30), (52, 42), (104, 38)]), 6)
    s.add(Node(tail, 705, low - 101 + CORD - 92, s=.05, o=0, size=1.4).to(a - .1, .1, o=1).to(a - .1, .7, OUT, s=1.15))
    s.add(Node(None, 750, 826, glow=[120, "#ffe9a055"], o=0).to(a + .3, .5, o=1).to(b + .5, .8, o=0))
    arrow_ = "M0 6V84M-10 18L0 4L10 18M-10 72L0 86L10 72"
    s.add(Node(P(arrow_, "none", "#fff6da", 11) + P(arrow_, "none", "#c4382f", 6), 470, TOP, o=0, size=1.4).to(b + .4, .5, o=1))
    chief.talk((b, s.D - .2))
    chief.back.hold(b, -80, -190, .5)
    keeper = s.add(treasurer(890, 834, flip=-1, s=1))
    keeper.lean(a + .5, 20, .5).lean(b - .2, 0, .5)
    keeper.front.hold(a + .4, 80, -60, .5).hold(b, 78, -190, .5)
    keeper.talk((a + .5, b))
    for i, (x, n) in enumerate(((1030, 0), (1160, 1))):
        p = s.add(wise(x, 826 + i * 10, n, flip=-1, s=1))
        p.head.to(.8, .5, r=-11).to(a, .4, r=9).to(b, .4, r=-11)
        p.front.hold(a + .2 + i * .2, 40, -180, .4)
        p.back.hold(a + .2 + i * .2, -56, -170, .4)
        p.talk((a + .4 + i * .5, s.D - .4))
    s.cam((0, 40, 40, 1.14), (a, 0, 40, 1.16), (b, 0, 60, 1.26), (s.D, -40, 20, 1.12))

    # no wall and no vault
    s = f.shot(3, 7, 9)
    s.add(*court)
    s.add(rug(), seat(1140, 742, TEAL, s=1.18))
    a = s.at(1)
    man = s.add(khosrow(1140, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(wise(300, 806, 1), treasurer(440, 826))
    hero = s.add(farghan(680, 830, s=1.18))
    ring = coil()
    hero.back.hand.add(ring)
    hero.back.hold(0, -20, -96, .01)
    ring.at["r"] = -(hero.back.now("r") + hero.back.lower.now("r"))
    hero.talk((.2, a - .3))
    hero.front.hold(.3, 84, -150, .5).shake(1, a - .5, 9, .8).hold(a, 34, -108, .5)
    s.add(thought(900, 266, dream_of_haste(0, max(2, a * .5), walls(False)), t=.5, s=.95, light=PALE))
    man.head.to(.8, .5, r=-6)
    man.front.hold(a - .6, 18, -112, .6).hold(a + .8, 90, -120, .6)
    man.nod(a + .3, 12, .5)
    s.cam((0, 0, 40, 1.16), (s.D, 60, 40, 1.28))

    # the prison opens
    s = f.shot(3, 9)
    back, grate, front = jail()
    s.add(*back)
    men = [mason(x, 716 + i * 4, n, s=1.04) for i, (n, x) in enumerate(((3, 380), (2, 540), (1, 700)))]
    s.add(grate.to(.3, .8, y=-440), front)
    s.nodes[2:2] = men
    for i, p in enumerate(men):
        p.walk(1 + i * .15, 1.6, x=p.at["x"] - 40, y=806 + (i % 2) * 14, s=1.1)
        p.front.hold(2.3 + i * .2, 60, -240, .5)
        p.back.hold(2.3 + i * .2, -60, -240, .5)
        p.talk((2.2 + i * .3, s.D - .5))
    man = s.add(khosrow(1220, 832, flip=-1, s=1.2))
    hero = s.add(farghan(970, 832, s=1.16))
    gold = purse()
    kept = purse(o=0)
    man.front.hand.add(gold)
    hero.front.hand.add(kept)
    carry(man, gold, 0, 56, -112, .01)
    carry(man, gold, 1, 104, -118, .7)
    carry(hero, kept, 1, 104, -118, .7)
    gold.to(2, .05, o=0)
    kept.to(2, .05, o=1)
    carry(hero, kept, 2.4, 40, -116, .6)
    man.front.hold(2.4, 60, -100, .6)
    man.talk((.4, 2))
    hero.lean(2.6, 16, .5).lean(3.6, 0, .5)
    s.cam((0, 0, 40, 1.14), (s.D, 30, 50, 1.26))

    # the vault
    s = f.shot(4, 0, 1)
    s.add(sky("gold"), sun(260, 170), drift(200, 1, 1100, 10), far_hills([ROCK[1], ROCK[3], ROCK[0]], 440, .3, 19), meadow(660))
    m = s.D * .52
    s.add(site(800, 700, .9).to(m + .5, .1, o=0), Node(None, 800, 700, s=.9, kids=[Vault().build(.2, (m - .6) / 8)]).to(m + .5, .1, o=0))
    s.add(Node(None, 800, 400, glow=[560, "#ffe9a0aa"], o=0).to(m - .2, .7, o=1).to(m + 1, 1.5, o=.35))
    s.add(Node(whole, 800, 700, s=.9, o=0, size=1).to(m - .3, .8, o=1))
    folk = [farghan(620, 836, s=1.06), mason(490, 826, 0), mason(370, 836, 4), noble(1130, 826, 0, flip=-1), lady(1250, 836, 1, flip=-1)]
    for i, p in enumerate(s.add(*folk)):
        p.head.to(.3, .5, r=-10)
        p.front.hold(m + i * .15, 60, -230 if i else -130, .5)
        p.talk((m + .3 + i * .3, s.D - .3))
    s.add(petals(o=0).to(m, .6, o=1))
    s.cam((0, 0, 40, 1.14), (m, 0, -10, 1.1), (s.D, 0, 0, 1.18))

    # the crown on the golden chain
    s = f.shot(4, 1, 2)
    big, floor = great_hall(), court[1]
    def throne_room(s, y=0):
        s.add(big, floor, rug(), seat(800, 742, "#e9dcc0", s=1.18))
        s.add(hanging_crown(800, -130 + y, 510).to(0, .01, y=-130 + y))
        return s.nodes[-1]
    chain = throne_room(s, -170)
    chain.to(.1, s.D * .55, OUT, y=-130)
    man = s.add(khosrow(800, 698, s=1.14, seated=True, front=(56, -80), back=(-54, -70)))
    man.head.to(.5, .5, r=-9).to(s.D * .6, .6, r=0)
    for x, n, g in ((480, 1, 1), (1120, 5, -1)):
        p = s.add(noble(x, 806, n, s=1.04, flip=g))
        p.front.hold(.6, 60, -220, .6)
        p.head.to(.5, .5, r=-10)
    s.add(Node(None, 800, 380, dust=dict(n=22, box=[-150, -190, 150, 60], vy=14, sway=12, life=1.8, size=[1.6, 4], colors=["#fff6da", "#f9d35c"])))
    s.cam((0, 0, -120, 1.3), (s.D, 0, 20, 1.2))

    # Nowruz
    s = f.shot(4, 2)
    throne_room(s)
    man = s.add(khosrow(800, 698, s=1.14, seated=True, front=(56, -80), back=(-54, -70)))
    a, b = s.at(1), s.at(2)
    lords = [noble(-60, 790, 1, s=1.04), noble(-200, 806, 0, s=1.04)]
    traders = [Person(-340, 826, "#5a2a52", "#e39f8f", "turban", "#5a3620", s=1.04, hatc="#f0c25a", front=(34, -108)), lady(-460, 832, 0)]
    poor = Person(1700, 830, "#8a7a5c", None, "cap", "#b9ada0", flip=-1, s=1.02, motif="#6b5a3c", hatc="#6b5a3c", sash="#5a4a34", front=(24, -112))
    child = Person(1820, 832, "#a8854a", None, "none", None, flip=-1, s=.68, motif="#6b5a3c", sash="#5a4a34")
    for p, x in zip(lords + traders, (570, 460, 340, 220)):
        s.add(p)
        p.walk(0, 2.6, x=x, pace=.42)
        p.lean(2.8, 15, .5).lean(3.7, 0, .5)
    for p, x in ((child, 1400), (poor, 1290)):
        s.add(p)
        p.walk(.3, 2.8, x=x, pace=.5)
        p.lean(3.2, 15, .5).lean(4, 0, .5)
    crier = s.add(Person(1050, 826, "#c4382f", "#fbf0dc", "cap", "#241914", s=1.12, flip=-1, hatc="#c98f28", front=(40, -110)))
    staff = Node(P("M0 116V-150", "none", INK, 9) + P("M0 116V-150", "none", GOLD, 6) + C(0, -158, 13, "#c4382f", INK, 1.6) + C(0, -158, 6, GOLD), size=1.2)
    crier.back.hand.add(staff)
    crier.back.hold(0, -46, -112, .01)
    staff.at["r"] = -(crier.back.now("r") + crier.back.lower.now("r"))
    crier.front.hold(a - .2, 80, -190, .5).shake(a + .5, b, 10, .7).hold(b - .1, 30, -120, .4)
    crier.turn(b, 1)
    crier.front.hold(b + .3, 90, -120, .5)
    crier.head.talk((a, s.D - 2.2))
    man.front.hold(a, 56, -80, .5).hold(b + .4, 100, -130, .7)
    man.nod(a + 1, 9)
    poor.walk(b + .8, 1, x=1230, pace=.5)
    poor.head.to(b + .4, .5, r=-5)
    child.front.hold(b + 1, 50, -230, .4).shake(b + 1.4, s.D, 14, .5)
    for i, p in enumerate(lords + traders):
        p.nod(a + 1.2 + i * .3, 10)
        p.front.hold(b + .6 + i * .15, 20, -122, .6)
    s.add(petals(800, 200, 1500, 34))
    s.cam((0, 0, 40, 1.08), (a, 20, 40, 1.12), (b, 110, 50, 1.2), (s.D, 50, 30, 1.12))
    return f
