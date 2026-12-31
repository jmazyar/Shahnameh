"""Bahram Gur and Farshidvard, the rich beggar."""
from cast import *
from sets import *
from stage import Film
from arezu import play
from bahram_dragon import axe
from cobbler import JAR
from ferdowsi_son import pen
from lonbak import CUP, MUCK, bricks, coins, feast
from manuchehr import aim, later
from milk import bread, cow, dish
from shirin import panther, tears

SKIN, RAG = "#ecc7a2", "#a89a84"
STAND = {"front": (34, -108), "back": (-28, -102)}
SCRIBE = {"front": (60, -108), "back": (46, -96)}


def bahram(x, y, **k):
    """King Bahram Gur in the red of the painting."""
    return Person(x, y, "#c4382f", None, "crown", "#241914", **{"s": 1.14, "motif": "#f0d078", **k})


def king_rides(x, y, rider=True, **k):
    """Bahram's brown horse of the painting; the king has a golden sword."""
    if rider:
        k = {"robe": "#c4382f", "trousers": "#2b4fa0", "hat": "crown", "beard": "#241914", **k}
    h = Horse(x, y, **{"s": .84, "col": "#a8562a", "cloth": "#1f6f78", "mane": "#3b2016", **k})
    if rider:
        sheath = P("M-6 -14L-10 -128Q0 -136 10 -128L6 -14Z", GOLD, INK, 1.6) + vine(0, -20, 0, -122, 5, "#7d1f14", 30, "#7d1f14") + P("M-18 -14H18V-4H-18Z", GOLD, INK, 1.4) + rect(-5, -4, 10, 28, "#8a2433", INK, 1.3)
        h.rider.kids.insert(2, Node(G(sheath, "translate(-10 -18) rotate(236)"), size=1))
    return h


def beggar(x, y, bowed=False, **k):
    """Farshidvard: white hair, a torn shirt with patches, bare arms and feet."""
    p = Person(x, y, RAG, None, "none", "#f1ece2", **{"skin": SKIN, "s": 1.1, "front": (30, -108), "back": (-26, -104), **k})
    legs = "".join(P(rib([(a, -62), (a + 1, -30), (a, 8)], [12, 9, 7]), SKIN, INK, 1.4) for a in (-17, 17))
    d = cr([(-36, -54), (-28, -104), (-34, -158), (-24, -184), (0, -190), (24, -184), (34, -158), (28, -104), (40, -54)], True)[:-1] + "L30 -34L22 -50L12 -26L2 -46L-8 -24L-18 -48L-28 -32Z"
    o = P(d, RAG, INK, 1.7) + clip(d, "".join(P(f"M{a} {b}h9M{a + 4.5} {b - 4}v8", "none", "#8a7c68", 1) for a in range(-40, 44, 15) for b in range(-184, -24, 15)) + rect(6, -90, 24, 26, "#8a5a3c", INK, 1, 'transform="rotate(8 18 -77)"') + rect(-32, -146, 20, 22, "#5f7a86", INK, 1, 'transform="rotate(-9 -22 -135)"') + "".join(P(q, "none", "#fbf0dc", 1.4) for q in ("M7 -92l3 5M14 -92l3 5M21 -91l3 5M8 -62l3 -5M18 -61l3 -5", "M-31 -146l3 4M-22 -148l3 4M-30 -124l3 -4M-20 -126l3 -4"))) + P(d, "none", INK, 1.7)
    o += P(cr([(-30, -106), (0, -98), (30, -106)]), "none", INK, 6) + P(cr([(-30, -106), (0, -98), (30, -106)]), "none", "#c9a86a", 3.4) + P("M4 -98l8 26M0 -98l-3 22", "none", "#c9a86a", 3) + P(rib([(1, -184), (2, -204)], [8, 8], 4), SKIN, INK, 1.1)
    p.body.art = legs + o
    for foot in p.shoes:
        foot.art = P(cr([(-9, 4), (7, 2), (24, 14), (20, 20), (-8, 18)], True), SKIN, INK, 1.2)
    head = "".join(P(rib([(a, -240), (a + q, -228), (a + q * .7, -212)], [2, 5, 1], 8), "#e6e0d6", INK, 1.1) for a, q in ((-14, -4), (18, 3))) + face(2, -226, 1.12, skin=SKIN, beard="#f1ece2", hair="#8d8478") + P("M6 -238q6 -4 12 2M-8 -238q5 -5 9 -1", "none", "#8d8478", 2)
    p.head.art = G(head, "translate(-1 196)")
    for a in (p.front, p.back):
        a.lower.art = a.lower.art.replace(RAG, SKIN).replace(GOLD, SKIN)
    return p


def cutter(x, y, **k):
    """Delafruz, who cuts the thorns."""
    return Person(x, y, "#b58a4a", None, "cap", "#241914", **{"skin": SKIN, "motif": "#7d5a2a", "hatc": "#2f7a56", "sash": "#c4382f", "s": 1.1, **STAND, **k})


def cutter_rides(x, y, **k):
    return Horse(x, y, **{"s": .78, "col": "#e9e2d6", "cloth": "#7a559c", "mane": "#b9ada0", "robe": "#b58a4a", "trousers": "#5a3620", "hat": "cap", "hatc": "#2f7a56", "beard": "#241914", "skin": SKIN, "motif": "#7d5a2a", **k})


def scribe(x, y, i=0, **k):
    robe, coat, beard = (("#2b4fa0", "#fbf0dc", "#8d8478"), ("#7a559c", None, "#241914"), ("#1f6f78", "#e6bf73", None))[i % 3]
    return Person(x, y, robe, coat, "turban", beard, **{"hatc": ("#c98f28", "#c4382f", "#2f7a56")[i % 3], "s": 1.08, **STAND, **k})


class Sheep(Node):
    """A sheep of the painting; it bends its head to the grass now and then."""

    def __init__(self, x, y, s=1.4, flip=1, i=0, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        c, dark = ("#8a6a4e", "#3b2a20") if i % 4 == 0 else ("#fbf6ea", "#5a4636")
        o = "".join(P(rib([(a, -22), (a + 1, -8), (a, 2)], [5, 4, 4]), dark, INK, 1) for a in (-24, -14, 16, 26))
        o += P(cr([(math.cos(q * math.tau / 15) * 42 * (1.07 if q % 2 else .95), -38 + math.sin(q * math.tau / 15) * 23 * (1.1 if q % 2 else .93)) for q in range(15)], True), c, INK, 1.4) + "".join(P(f"M{a} {b}q5 -6 10 0q-2 5 -6 3", "none", "#a8987f", 1.1) for a, b in ((-30, -38), (-14, -46), (4, -48), (18, -40), (-20, -28), (-2, -32), (14, -26))) + P(cr([(-38, -48), (-54, -40), (-52, -22), (-40, -22)], True), c, INK, 1.2)
        h = P(cr([(-8, -12), (8, -14), (24, 2), (22, 10), (8, 8), (-8, 4)], True), dark, INK, 1.2) + P(cr([(-4, -10), (-16, -6), (-12, 0)], True), dark, INK, 1) + C(8, -4, 2, "#fff") + P(rib([(0, -12), (-10, -20), (-18, -8), (-8, -2)], [4, 4, 3, 0]), "#c9a27a", INK, 1)
        self.hold = Node(o, size=1.4)
        self.head = Node(h, 44, -50, size=1.6)
        self.add(self.hold, self.head)
        for k_ in range(4):
            t = 1 + i * .7 % 2.2 + k_ * 3.4
            self.head.to(t, .6, r=52, y=-28).to(t + 1.7, .5, r=0, y=-50)

    def walk(self, t, dur, x, pace=.5):
        self.to(t, dur, LINEAR, x=x)
        self.hold.swing("y", -3, pace / 2, 0, t, t + dur).swing("r", 2, pace, 0, t, t + dur)
        return self


def thorns(x, y, s=1, **k):
    r = random.Random(int(x * 3 + y))
    o = ""
    for i in range(9):
        a, l = -math.pi * (.12 + .76 * i / 8) + r.uniform(-.08, .08), r.uniform(46, 70)
        way = [(0, 0), (math.cos(a + .2) * l * .5, math.sin(a + .2) * l * .5), (math.cos(a) * l, math.sin(a) * l)]
        o += P(rib(way, [3.4, 2.4, .4], 8), "#8a7a3a", INK, .8) + "".join(P(f"M{u:.1f} {v:.1f}l{math.cos(a + q * .9) * 10:.1f} {math.sin(a + q * .9) * 10:.1f}", "none", "#3f6a35", 2) for u, v in sample(way, 7)[2:] for q in (-1, 1))
    return Node(o, x, y, s=s, size=max(1.2, 1.2 * s), **k)


def ruin():
    """The high broken gate of the painting; 0 is the ground in the middle of its arch."""
    r = random.Random(9)
    d = "M90 1120V452L128 430L150 462L196 440L214 476L262 466L276 500L330 494L346 540L392 548L398 596L440 612L432 690L452 720L444 1120Z"
    wall = "".join(P(f"M{84 + (j % 2) * 17 + c * 34} {430 + j * 17}h34v17", "none", "#b07f52", 1.1) for j in range(41) for c in range(12))
    o = P(d, "#e0b485", INK, 2.2) + clip(d, wall + clip("M90 420H300L280 520L320 560L262 600L286 660L200 640L170 700L120 690L90 740Z", tiles(80, 420, 300, 330, "#1f6f78", "#c4382f", "#f3e2c2", 24)) + clip("M400 1120V880L424 850L452 870V1120Z", tiles(380, 840, 80, 290, "#1f6f78", "#c4382f", "#f3e2c2", 24)) + "".join(P(q, "none", INK, 2) for q in ("M330 500l-14 40l20 30l-18 44", "M432 700l-22 34l14 30l-20 40", "M110 760l20 40l-14 40"))) + P(d, "none", INK, 2.2)
    a = archp(146, 1120, 226, 480)
    o += P(archp(132, 1120, 254, 512), "#1a3277", INK, 2) + P(archp(140, 1120, 238, 494), "none", GOLD, 3) + P(a, lg("#3a2a3a", "#6b4a3f"), INK, 2)
    o += clip("M146 1040H372V1130H146Z", P("M146 1030L372 1030V1130H146Z", "#9a7454", INK, 1.4) + "".join(C(r.uniform(156, 364), r.uniform(1046, 1112), 3.6, "#3b2618") for _ in range(34)))
    o += "".join(P(rib([(X, Y), (X + q * .4, Y - h * .6), (X + q, Y - h)], [2.6, 2, 0], 6), "#6f9a5a", "#2f6239", .7) for X, Y in ((140, 446), (204, 452), (268, 480), (338, 520), (396, 574), (440, 640)) for q, h in ((-14, 26), (-5, 36), (6, 32), (16, 22)))
    o += "".join(P(cr([(X - z * .5, Y), (X - z * .45, Y - z * .5), (X + z * .1, Y - z * .62), (X + z * .55, Y - z * .3), (X + z * .5, Y + 2)], True), "#d0a070", INK, 1.6) for X, Y, z in ((420, 1136, 44), (462, 1130, 30), (112, 1140, 40)))
    return G(o, "translate(-259 -1120)")


def broken_gate(x, y, s=1):
    """What is left of the wooden gate, hanging and lying."""
    leaf = P("M0 0V-250L30 -286L64 -240L82 -262L96 -210V0Z", "#7a4a2a", INK, 2) + "".join(P(f"M{q} -4V-226", "none", "#4a2a18", 2.4) for q in (30, 62)) + P("M4 -60H92M4 -190H92", "none", "#8793a3", 8)
    return Node(leaf, x, y, r=14, s=s, size=1.1).swing("r", 1.6, 2.7)


def inside(night=False):
    """The house from within: broken walls, one old arch, and sheep dung."""
    r = random.Random(4)
    o = bricks(L, T, WIDE, 700, "#d8ac7c", "#a87a50", 64, 32)
    hole = "M930 560V300L960 240L1000 262L1030 200L1090 226L1130 190L1190 236L1230 214L1270 290L1300 330V560Z"
    view = rect(900, 100, 460, 480, lg("#1f2a5a", "#8a6a9a", "#e9a98a") if not night else lg("#0d1a47", "#3a68b5")) + rect(900, 470, 460, 100, "#7f9a78") + cypress(1010, 490, 150) + cypress(1240, 500, 120) + (C(1180, 330, 24, "#f6e7b0", GOLD, 2) if night else "")
    o += clip(hole, view) + P(hole, "none", INK, 3)
    o += P(archp(300, 570, 330, 460), "#1a3277", INK, 2) + P(archp(312, 570, 306, 438), "none", GOLD, 3) + P(archp(326, 570, 278, 416), lg("#2b2030", "#6b4a3f"), INK, 2)
    o += "".join(P(q, "none", INK, 2.4) for q in ("M150 60l30 90l-24 60l40 80", "M760 90l-26 70l34 60l-20 90", "M1420 100l-20 90l36 60"))
    floor = rect(L, 560, WIDE, 520, lg("#b98f62", "#a07850"), INK, 2) + "".join(P(f"M{X:.0f} {Y:.0f}q10 -8 22 0q12 5 -2 9q-18 4 -20 -9Z", "#5a3f22", INK, .9) for X, Y in ((r.uniform(L, L + WIDE), r.uniform(590, 900)) for _ in range(110)))
    floor += "".join(G(MUCK, f"translate({X} {Y}) scale(.8)") for X, Y in ((120, 700), (560, 640), (900, 690), (1240, 640), (1450, 730), (330, 860)))
    return [Node(o, depth=.8, size=.8), Node(floor, depth=.95, size=.8)]


def book_(**k):
    return extra(more.book(0, 0), 0, 0, .5, size=1.2, **k)


def film():
    f = Film("farshidvard", "#2f5a3a")
    violet = Node(rect(L, T, WIDE, HIGH, lg("#3b3f86", "#c07f9a", "#f4cf94")), depth=.15, size=.3)
    hills = far_hills([ROCK[1], ROCK[0], ROCK[3], ROCK[2]], 420, .35, 15)
    green, sand = meadow(640, "#d3e2bd", "#a3c08c"), meadow(640, "#ecd3a4", "#d6b377", step=84)
    day = sky("day")
    gate = ruin()

    # home from the hunt
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), hills, sand)
    for i in range(6):
        h = s.add(knight(-420 + i * 230, 716 + i % 2 * 14, i, s=.46))
        h.step(0, s.D, x=h.at["x"] + 620, period=.9)
        if i % 2:
            s.add(flag(h.at["x"] + 80, 720, 280, ("#2b4fa0", "#c4382f", "#2f7a56")[i // 2], seed=i, w=86).to(0, s.D, LINEAR, x=h.at["x"] + 700))
    load = s.add(camel(40, 806, .92, 1, "#2f7a56", load=False))
    load.hold.add(Node(G(more.goat(0, 0, 1, 1, "#d9a066"), "rotate(180) translate(0 60)"), 0, -156, s=.9, size=1.2))
    load.walk(0, s.D, x=560)
    s.add(panther(1010, 846, 1.1)).to(0, s.D, LINEAR, x=1500).swing("y", -6, .5)
    lord = s.add(king_rides(420, 852, s=.88))
    lord.step(0, s.D, x=960, period=.95)
    s.add(dustcloud(600, 850, 1400, n=34))
    s.cam((0, -70, 20, 1.14), (s.D, 80, 30, 1.2))

    # a village in the evening
    s = f.shot(0, 1, 3)
    s.add(violet, drift(170, 1, 200, 9), hills)
    s.add(Node(more.house(560, 650, 250, 180) + more.house(860, 640, 220, 170) + more.house(1420, 660, 260, 200), depth=.8, size=.9), sand)
    s.add(Node(gate, 1210, 700, s=.52, size=.8, depth=.9))
    a = s.at(1)
    crew = [s.add(knight(-60 - i * 190, 730 + i % 2 * 12, i, s=.5)) for i in range(4)]
    lord = s.add(king_rides(-120, 852, s=.84))
    lord.step(0, a - .2, x=480, period=.95)
    lord.front.hold(a, 116, -180, .5).hold(a + 1.6, 90, -110, .6)
    lord.head.talk((a, a + 1.4))
    for i, h in enumerate(crew):
        h.step(0, a, x=h.at["x"] + 480, period=.9)
        h.gallop(a + .5 + i * .12, 2.4, x=2100 - i * 100)
    lord.step(a + 2.2, s.D - a - 2.2, x=980, y=812, s=.68, period=.95)
    s.wash("#1a1f4a", (0, 0), (a, .04), (s.D, .2))
    s.cam((0, -60, 30, 1.12), (a, -30, 30, 1.14), (s.D, 110, 30, 1.34))

    # the broken gate, and a man in rags
    s = f.shot(0, 3)
    s.add(violet, hills, green, trees(("blossom", 1440, 760, 330)))
    s.add(Node(gate, 470, 800, s=.86, size=1), broken_gate(610, 806, .9), Node(G(P("M0 0V-200L40 -230L84 -190V0Z", "#7a4a2a", INK, 2) + P("M28 -4V-200M58 -4V-196", "none", "#4a2a18", 2.4), "rotate(82)"), 60, 822, size=1.1))
    a, b = s.at(1), s.at(2)
    horse = s.add(king_rides(1250, 846, rider=False, flip=-1, s=.8))
    horse.hold.swing("sy", .012, 1.5)
    lord = s.add(bahram(1060, 832, flip=-1, **STAND))
    lord.walk(.2, a - .4, x=925, pace=.5)
    lord.lean(a + .3, 12, .7).lean(b - .3, 0, .5)
    lord.front.hold(a + .4, 40, -150, .6).hold(b, 30, -108, .6)
    lord.head.to(a + 1.2, .4, r=10).to(b - .2, .4, r=0)
    man = s.add(beggar(455, 790, s=.9, o=0))
    man.show(b - .2, .5)
    man.walk(b, 1.6, x=710, y=834, s=1.1, pace=.5)
    man.lean(b + 1.7, 16, .5).lean(b + 2.6, 0, .5)
    s.cam((0, -30, 20, 1.1), (a, -80, 20, 1.14), (a + 1.6, -330, 90, 1.7), (b - .2, -330, 90, 1.7), (b + 1.8, -90, 30, 1.24), (s.D, -90, 30, 1.26))

    # warm milk and a little bread
    s = f.shot(1, 0, 4)
    s.add(*inside())
    a, b, c = s.at(1), s.at(2), s.at(3)
    lord = s.add(bahram(560, 832, **STAND))
    man = s.add(beggar(960, 832, flip=-1))
    lord.talk((.2, a - .2), (b, c - .2))
    lord.front.hold(.3, 74, -80, .5).hold(a, 34, -108, .5).hold(b, 84, -150, .5)
    lord.lean(.3, 7, .5).lean(a, 0, .5)
    man.talk((a, b - .2), (c, s.D - .2))
    man.front.hold(a, 92, -150, .4).hold(b, 40, -108, .6).hold(c, 90, -190, .5)
    man.back.hold(a, -84, -150, .4).hold(b, -26, -104, .6).hold(c, -84, -170, .5)
    meal = Node(None, kids=[dish(-50, 60, s=1.2), bread(62, 58, s=1.3), Node(None, -50, 0, dust=dict(n=14, box=[-30, -8, 30, 0], vy=-40, sway=12, life=1.8, size=[6, 15], colors=["#ffffff66"]))])
    s.add(thought(720, 285, meal, t=b + .1, s=.9).to(c + .9, .12, sx=1.25, sy=.7).to(c + 1.02, .2, o=0))
    puff = Node(None, 720, 290, o=0, dust=dict(n=26, box=[-60, -30, 60, 30], vy=-30, sway=60, life=.8, size=[6, 18], colors=["#ffffff88"]))
    s.add(puff.to(c + .95, .1, o=1).to(c + 1.4, .5, o=0))
    lord.head.to(c + 1.1, .4, r=-8)
    s.cam((0, -20, 30, 1.16), (s.D, -20, 20, 1.36))

    # who left this dung here?
    s = f.shot(1, 4, 6)
    s.add(*inside(), Node(rect(L, T, WIDE, HIGH, "#0d1a47"), o=0, size=.2).to(1, s.D - 1, o=.34))
    a = s.at(1)
    heap = Node(MUCK, 770, 822, s=1.5, size=1.9)
    s.add(heap)
    lord = s.add(bahram(570, 832, **STAND))
    man = s.add(beggar(980, 832, flip=-1))
    lord.talk((.1, a - .2))
    lord.front.hold(.3, 96, -84, .5).shake(.8, a - .3, 10, .6)
    lord.head.to(.3, .4, r=9)
    lord.hold.swing("y", 2.5, .3, 0, a, s.D)
    man.head.to(.6, .4, r=12)
    man.front.hold(.8, 60, -120, .5).hold(a, 22, -224, .5)
    man.back.hold(a, -18, -224, .5)
    man.talk((a, s.D - .2))
    man.head.to(a, .4, r=0).swing("r", 9, 1.2, 0, a + .3, s.D)
    man.hold.swing("r", 5, 1.2, .2, a + .3, s.D)
    swirl = Node(P(cr([(math.cos(q * .5) * (20 + q * 4), math.sin(q * .5) * (7 + q * 1.2)) for q in range(22)]), "none", "#fff3c4", 4), 980, 500, o=0, size=1.4).to(a + .4, .3, o=.9).swing("r", 14, 1.1).swing("sx", .3, .9)
    s.add(swirl)
    s.cam((0, -20, 50, 1.34), (a, 60, 30, 1.34), (s.D, 100, 20, 1.44))

    # he weeps so loudly that the king flees
    s = f.shot(1, 6)
    s.add(violet, Node(rect(L, T, WIDE, HIGH, lg("#1f2a5a", "#5a4a86", "#b98a9a")), depth=.15, size=.3, o=0).to(1, s.D - 1, o=1), hills, green)
    s.add(Node(gate, 330, 800, s=.86, size=1), broken_gate(450, 806, .9))
    a, b, c = s.at(1), s.at(2), s.at(3)
    man = s.add(beggar(630, 834))
    man.talk((.1, c - .3))
    man.front.hold(.1, 20, -120, .4).hold(a, 92, -150, .5).hold(b, 96, -180, .3).hold(c, 22, -204, .4)
    man.back.hold(a, -84, -150, .5).hold(b, -30, -100, .4).hold(c, 0, -120, .4)
    man.lean(b, 12, .3).lean(c, -6, .4)
    man.head.to(c, .4, r=-14)
    tears(man, c + .1, s.D)
    man.hold.swing("y", 5, .4, 0, c, s.D)
    for i in range(6):
        t = c + .2 + i * .45
        s.add(Node(P("M0 -70A70 70 0 0 1 0 70", "none", "#2b4fa0", 6), 690, 600, o=0, s=.4, size=1.2).to(t, .1, o=.7).to(t, 1.3, OUT, s=2.6, x=890).to(t + 1.2, .2, o=0))
    horse = s.add(king_rides(1150, 850, rider=False, s=.84))
    lord = s.add(bahram(830, 832, flip=-1, **STAND))
    lord.lean(b, -8, .3)
    lord.back.hold(b, -50, -140, .4)
    lord.turn(c, 1)
    lord.lean(c, 8, .3)
    lord.walk(c + .1, .9, x=1080, pace=.24)
    lord.hide(c + 1, .15)
    ride = s.add(king_rides(1150, 850, o=0).show(c + .95, .15))
    horse.hide(c + 1, .15)
    ride.gallop(c + 1.3, s.D - c - 1.3, x=2000, ease=IN)
    ride.head.to(c + 1.2, .3, r=-13)
    ride.head.talk((c + 1.2, s.D))
    ride.rider.swing("y", 5, .3, 0, c + 1.1, s.D)
    s.cam((0, -120, 30, 1.24), (b, -80, 30, 1.2), (c + .6, 40, 30, 1.12), (s.D, 90, 30, 1.12))

    # the man who cuts thorns
    s = f.shot(2, 0, 3)
    s.add(day, drift(150, 1, 700, 10), hills, sand)
    s.add(Node(more.house(80, 660, 220, 160) + more.house(330, 650, 180, 130), depth=.75, size=.9))
    a, b = s.at(1), s.at(2)
    s.add(thorns(1010, 760, 1.6), thorns(1330, 770, 1.9), thorns(1180, 750, 1.4))
    man = s.add(cutter(960, 832))
    tool = axe()
    man.front.hand.add(tool)
    target = s.add(thorns(1090, 846, 1.8))
    end = a - .3
    for k in range(int((end - .2) / .9)):
        t = .2 + k * .9
        man.front.hold(t, 50, -236, .3).hold(t + .42, 92, -100, .14, IN)
        man.lean(t, -5, .3).lean(t + .42, 13, .14)
        target.to(t + .54, .06, r=7).to(t + .62, .2, r=0)
        s.add(Node(None, 1080, 800, o=0, dust=dict(n=12, box=[-20, -30, 20, 0], vy=-60, sway=70, life=.5, size=[3, 6], colors=["#3f6a35", "#8a7a3a"], shape="petal")).to(t + .54, .05, o=1).to(t + .75, .2, o=0))
    man.turn(a, -1)
    man.front.hold(a, 40, -90, .4)
    man.lean(a, 0, .3)
    man.talk((a, s.D - .2))
    lord = s.add(king_rides(-160, 850))
    lord.step(0, a - .3, x=500, period=.9)
    lord.front.hold(a - .6, 112, -160, .5)
    man.back.hold(b - .2, 74, -150, .5)
    s.add(thorns(760, 852, 1.1), thorns(1300, 856, 1.5))
    s.cam((0, 60, 30, 1.18), (s.D, 0, 30, 1.24))

    # sheep above, gold below
    s = f.shot(2, 3, 5)
    s.add(day, hills, meadow(470, "#d3e2bd", "#a3c08c", step=70))
    a = s.at(1)
    for i in range(17):
        s.add(Sheep(60 + i * 97 + i % 3 * 14, 520 + i * 37 % 90, .8 + (i * 37 % 90) / 300, -1 if i % 2 else 1, i))
    earth = P(cr([(L, 660), (100, 640), (420, 652), (800, 636), (1200, 654), (1600, 640), (L + WIDE, 656), (L + WIDE, 1040), (L, 1040)], True), lg("#a87850", "#6b4630"), INK, 2) + "".join(C(R.uniform(L, L + WIDE), R.uniform(680, 1000), R.uniform(3, 9), "#8a6040", "#5a3a28", 1) for _ in range(110))
    s.add(Node(earth, size=.8))
    for i, x in enumerate((180, 430, 680, 1180, 1420)):
        t = .5 + i * .35
        y = 806 + i % 2 * 10
        den = P(cr([(-100, 24), (-96, -66), (-30, -108), (50, -104), (102, -50), (98, 26), (0, 38)], True), "#3a2418", INK, 2)
        gold = "".join(C(-52 + j * 21 + k * 10, 6 - k * 15, 11, GOLD, INK, 1.3) for k in range(4) for j in range(6 - k)) + (crown(0, -52, 1.5) if i % 2 else G(more.box(0, 0, 70, 40, "#7c1f2c"), "translate(6 -44)"))
        s.add(Node(den, x, y, size=1.1), Node(gold, x, y, o=0, size=1.4, kids=[Node(None, 0, -20, glow=[120, "#ffe9a0aa"]).swing("s", .1, 1.6, i * .2)]).to(t, .4, o=1))
    home = s.add(Node(P(cr([(-130, 26), (-128, -170), (-40, -236), (60, -232), (134, -160), (130, 28), (0, 40)], True), "#4a3020", INK, 2), 930, 806, size=1.1, o=0).to(a - .4, .4, o=1))
    man = s.add(beggar(930, 832, s=.82, seated=False, o=0).show(a - .3, .4))
    crust = Node(P(cr([(-14, 0), (-6, -9), (10, -8), (15, 2), (0, 7)], True), "#b98a50", INK, 1.2), size=2)
    man.front.hand.add(crust)
    man.front.hold(a, 56, -120, .4).hold(a + 1.2, 26, -190, .6)
    man.back.hold(a + .6, 8, -120, .5)
    man.head.to(a + .5, .5, r=13)
    man.hold.swing("x", 2, .2, 0, a + .4, s.D)
    s.cam((0, 0, 50, 1.12), (a - .3, 0, 70, 1.16), (s.D, 110, 170, 1.7))

    # now you will harvest gold
    s = f.shot(2, 5)
    s.add(day, drift(150, 1, 300, 10), hills, sand)
    a, b = s.at(1), s.at(2)
    for i in range(6):
        k = s.add(knight(1010 + i * 120, 716 + i % 2 * 14, i, s=.44, flip=-1))
        k.to(0, 1.4, x=k.at["x"] - 60)
    s.add(thorns(120, 760, 1.6), thorns(260, 780, 1.4))
    lord = s.add(bahram(420, 832, **STAND))
    man = s.add(cutter(760, 832, flip=-1))
    gift = s.add(Horse(1500, 836, .74, -1, "#e9e2d6", "#7a559c", "#b9ada0"))
    gift.step(0, 1.6, x=1040, period=.85)
    pen_man = s.add(scribe(1380, 836, 0, flip=-1, **SCRIBE))
    pen_man.front.hand.add(book_())
    pen_man.walk(.3, 1.6, x=1270, pace=.45)
    lord.front.hold(.4, 100, -160, .6).hold(a, 60, -120, .5).hold(b, 96, -170, .5)
    lord.talk((a, s.D - .2))
    man.front.hold(1.4, 18, -132, .5)
    man.lean(1.6, 16, .5).lean(2.8, 0, .5)
    ears = Node("".join(P(rib([(x, 80), (x + q, -10), (x + q * 2, -80)], [3, 2.4, 1]), "#c98f28", INK, .9) + "".join(C(x + q * 2 + d * 8, -80 + j * 15 - abs(d) * 4, 9, GOLD, INK, 1.2) for j in range(4) for d in (-1, 1)) for x, q in ((-40, -8), (0, 1), (40, 9))), size=1.5).swing("r", 4, 1.8)
    prick = thorns(0, 60, 1.7)
    s.add(thought(600, 285, prick, t=a - .1, s=.9).to(b - .3, .4, o=0))
    s.add(thought(600, 285, ears, t=b, s=.9))
    man.turn(b + 1.4, 1)
    man.head.to(b + .3, .5, r=-9)
    s.cam((0, 60, 30, 1.14), (a, -10, 20, 1.24), (s.D, -90, 10, 1.32))

    # over mountains and plains
    s = f.shot(3, 0, 1)
    s.add(sky("dawn"), sun(1230, 200, 1.1), ridge([(-240, 420), (200, 300), (560, 400), (900, 260), (1300, 380), (1860, 280)], .5, 520, 122, [ROCK[1], ROCK[0], ROCK[2], ROCK[3]], 6), green)
    lead = s.add(cutter_rides(260, 846, s=.8))
    writer = s.add(Horse(-60, 836, .74, 1, "#8a5a3c", "#c98f28", "#3b2016", robe="#fbf0dc", trousers="#2b4fa0", hat="turban", beard="#8d8478", motif="#c98f28"))
    lead.gallop(0, s.D, x=1280)
    lead.front.hold(.3, 116, -180, .4)
    writer.gallop(0, s.D, x=880, period=.56)
    for i in range(5):
        k = s.add(knight(-420 - i * 170, 750 + i % 2 * 14, i, s=.5))
        k.gallop(0, s.D, x=k.at["x"] + 1100, period=.5 + i * .02)
    s.nodes += [s.nodes.pop(s.nodes.index(n)) for n in (writer, lead)]
    s.add(dustcloud(600, 850, 1400, n=34))
    s.cam((0, -60, 10, 1.12), (s.D, 60, 20, 1.16))

    # sheep, cows, camels, butter
    s = f.shot(3, 1, 2)
    s.add(day, drift(150, 1, 200, 12), hills, green, trees(("blossom", 90, 740, 330)))
    for i in range(12):
        s.add(Sheep(620 + i * 88, 668 + i * 29 % 44, .72, -1 if i % 3 else 1, i))
    train = [s.add(camel(1100 + i * 280, 742 + i % 2 * 8, .74, -1, ("#c4382f", "#2f7a56", "#2b4fa0")[i])) for i in range(3)]
    for i, c in enumerate(train):
        c.walk(0, s.D, x=c.at["x"] - 340, pace=1)
    herd = [s.add(cow(180 + i * 250, 806 + i % 2 * 12, .9)) for i in range(2)]
    for c in herd:
        c.walk(0, s.D, x=c.at["x"] + 90, pace=1.2)
    for i in range(8):
        jar = s.add(Node(JAR + P("M-26 -128Q0 -152 26 -128Z", "#f7e08a", INK, 1.5), 760 + i * 100, 846 - i % 2 * 26, s=.86, size=1.2))
    lad = s.add(cutter(620, 838, s=1.06))
    lad.front.hold(.4, 92, -150, .5).hold(s.D * .55, 60, -230, .5)
    lad.talk((.4, s.D - .3))
    s.cam((0, -130, 20, 1.18), (s.D, 150, 40, 1.18))

    # the scribes' bent backs
    s = f.shot(3, 2)
    s.add(sky("dusk"), hills, green)
    for i in range(16):
        s.add(Sheep(-60 + i * 112, 676 + i * 29 % 44, .74, -1 if i % 2 else 1, i))
    for i in range(3):
        c = s.add(camel(-200 - i * 330, 750, .72, 1, ("#7a559c", "#c4382f", "#1f6f78")[i]))
        c.walk(0, s.D, x=c.at["x"] + 900, pace=1)
    for i, x in enumerate((400, 760, 1120)):
        p = s.add(scribe(x, 822 + i % 2 * 10, i, s=1.18, seated=True, front=(66, -70), back=(40, -40)))
        s.add(Node(P("M-70 -40H70L84 0H-84Z", "#a8562a", INK, 1.8), x + 92, 842, size=1.3), Node(more.book(0, 0), x + 88, 792, s=.8, size=1.3))
        p.front.hand.add(pen())
        p.front.shake(0, s.D - 1.6 + i * .2, 11, .32)
        p.lean(.3, 26 + i * 2, s.D * .55)
        p.head.at["r"] = 8
        t = s.D - 1.5 + i * .2
        p.lean(t, -6, .5)
        p.back.hold(t, -34, -50, .5)
        p.head.to(t, .4, r=-8)
        roll = P(rib([(0, 0), (30, 26), (70, 30), (110, 34)], [15, 15, 15, 15], 12), "#fffaf0", INK, 1.4) + "".join(P(f"M{q} {18 + q * .1:.0f}v18", "none", "#8d8478", 2) for q in range(20, 104, 10))
        s.add(Node(roll, x + 140, 806, sx=.1, size=1.3).to(.5, s.D - 2, sx=1))
    s.cam((0, 0, 40, 1.12), (s.D, -40, 60, 1.34))

    # the king reads, and writes
    court = [violet, hills, green]
    canopy = Node(P("M-330 -430C-200 -520 200 -520 330 -430L346 -380L300 -396L250 -376L200 -396L150 -376L100 -396L50 -376L0 -396L-50 -376L-100 -396L-150 -376L-200 -396L-250 -376L-300 -396L-346 -380Z", "#c4382f", INK, 2) + P("M-326 -412C-200 -496 200 -496 326 -412", "none", GOLD, 5) + P("M-320 -386V0M320 -386V0", "none", INK, 11) + P("M-320 -386V0M320 -386V0", "none", "#d9a93a", 7), 760, 750, size=1.1)
    s = f.shot(4, 0, 2)
    s.add(*court, canopy, rug(760, 690, 900, 150), candle(1130, 720, 1))
    a = s.at(1)
    lord = s.add(bahram(760, 812, s=1.24, seated=True, front=(66, -110), back=(48, -80)))
    letter = lord.front.hand.add(extra(more.scroll(0, 0), 4, -4, .8, size=1.3)).kids[-1]
    aim(lord.front, letter, 0, 0, .1)
    lord.head.to(.6, .6, r=10)
    tears(lord, 1.4, a + 1)
    letter.to(a - .4, .3, o=0)
    table = s.add(Node(P("M-70 -46H100L114 0H-84Z", "#a8562a", INK, 1.8) + vine(-64, -20, 96, -20, 10, GOLD, 40) + P("M-40 -52L56 -58L84 -48L-10 -44Z", "#fffaf0", INK, 1.4), 880, 836, o=0, size=1.4).to(a - .5, .4, o=1))
    quill = later(pen(), a - .2)
    lord.front.hand.add(quill)
    lord.front.hold(a - .4, 96, -70, .5).shake(a + .2, s.D, 9, .36)
    lord.head.to(a, .4, r=13)
    jewel = Node(P("M-34 0L-18 -28H18L34 0L0 40Z", "#c4382f", INK, 1.8) + P("M-34 0H34M-18 -28L0 0L18 -28M0 0V40", "none", "#fff", 1.4), -70, 20, s=1.3, size=1.6, kids=[Node(None, glow=[80, "#ffd0c0aa"])])
    dirt = Node(P(cr([(-76, 48), (-64, -24), (-10, -60), (50, -44), (78, 10), (70, 52), (0, 62)], True), "#8a6040", INK, 1.8), -70, 22, size=1.5, o=0)
    stone = Node(P(cr([(-52, 40), (-46, -10), (-8, -36), (38, -24), (54, 14), (44, 42)], True), "#9aa0ac", INK, 1.8) + P("M-20 -10l20 12M10 8l18 -8", "none", "#6d7380", 2.4), 84, 26, size=1.6)
    s.add(thought(1290, 300, jewel, dirt.to(a + 1.6, .6, o=1), stone, t=a + .2, s=.9))
    s.wash("#1a1f4a", (0, .16), (s.D, .16))
    s.cam((0, -20, 60, 1.3), (a, 60, 60, 1.24), (s.D, 170, 40, 1.2))

    # to the old, the orphans and the poor
    s = f.shot(4, 2, 3)
    s.add(sky("dawn"), sun(300, 200, 1.1), hills, sand, Node(more.house(80, 650, 240, 170) + more.house(1240, 650, 260, 180), depth=.8, size=.9))
    man = s.add(cutter(620, 832))
    s.add(Node(JAR, 420, 846, s=.8, size=1.2), extra(more.box(0, 0, 130, 74), 520, 848, 1))
    for i in range(3):
        s.add(Sheep(120 + i * 110, 790 + i % 2 * 26, 1.15, 1, i + 1))
    poor = [("veil", "#a88a5a", None, True, 1.02, 850), ("none", "#c9a06f", None, False, .64, 960), ("none", "#7a8a6a", None, False, .56, 1050), ("cap", "#8a7a5a", "#f7f3ea", False, 1.04, 1170), ("veil", "#7a6a55", None, True, 1, 1310)]
    for i, (hat, c, beard, fem, z, x) in enumerate(poor):
        p = s.add(Person(x + 160, 836 - i % 2 * 12, c, None, hat, beard, female=fem, flip=-1, s=z, hatc="#d9c3b0" if fem else "#5a3620", motif="#b99762", **STAND))
        p.walk(0, 1, x=x, pace=.4)
        t = 1 + i * .45
        p.front.hold(t, 76, -130, .4).hold(t + .9, 24, -124, .5)
        s.add(coins(700, 690, 3, o=0).to(t, .06, o=1).to(t, .55, x=x - 60 * z, y=836 - 130 * z).to(t + .6, .2, o=0))
        man.front.hold(t - .14, 100, -150, .16).hold(t + .04, 74, -124, .24)
        p.head.to(t + .9, .4, r=-6)
    lamb = s.add(Sheep(740, 846, .9, 1, 3))
    lamb.walk(s.D * .55, 1.6, 930)
    s.cam((0, 0, 40, 1.16), (s.D, 90, 40, 1.24))

    # leave him the gold that he has hidden
    s = f.shot(4, 3)
    s.add(sky("night"), twinkle(), moonlight(1180, 180), far_hills(more.NIGHT, 420, .35, 15), meadow(640, "#7f9a88", "#4f7468"))
    s.add(Node(gate, 360, 790, s=.8, size=1), candle(690, 830, .8))
    pit = P(cr([(-130, 0), (-90, -20), (0, -28), (100, -18), (136, 2), (80, 26), (-80, 28)], True), "#2a1a14", INK, 2) + "".join(P(cr([(X - 34, 4), (X - 20, -18), (X + 14, -20), (X + 34, 4)], True), "#8a6040", INK, 1.4) for X in (-150, 150))
    s.add(Node(pit, 990, 806, size=1.2), Node("".join(C(-66 + j * 22 + k * 11, -4 - k * 15, 11, GOLD, INK, 1.3) for k in range(3) for j in range(7 - k)), 990, 806, size=1.5), Node(None, 990, 770, glow=[210, "#ffe28acc"]).swing("s", .08, 1.8))
    man = s.add(beggar(800, 834))
    m = s.D * .42
    man.front.hold(.5, 60, -120, .6)
    man.lean(.4, 14, .6)
    man.head.to(.6, .5, r=9)
    man.hold.swing("x", 2, .24, 0, .3, m)
    man.front.hold(m, 24, -150, .6)
    man.back.hold(m, 8, -140, .6)
    man.lean(m, 0, .7)
    man.head.shut(m + .5, s.D - .8)
    s.add(sparks(990, 780, 160, 170, 14))
    s.cam((0, -40, 40, 1.2), (s.D, 90, 100, 1.4))

    # the spring garden
    s = f.shot(5)
    a, b = s.at(1), s.at(2)
    s.add(day, sun(260, 180), drift(150, 1, 420, 9), hills, meadow(620), trees(("cypress", 80, 740, 380), ("cypress", 1530, 740, 380)))
    s.add(Node(blossom(0, 0, 640, seed=31, lean=-.06), 940, 720, size=1).swing("r", .6, 4))
    s.add(rug(800, 660, 1180, 190, "#7c1f2c", "#1a3277"), seat(800, 742, "#2b9aa8", s=1.16))
    lord = s.add(bahram(800, 698, s=1.16, seated=True, front=(60, -100), back=(-54, -70)))
    cup_ = Node(CUP, size=1.7)
    lord.front.hand.add(cup_)
    aim(lord.front, cup_, 0, 0, .1)
    lord.talk((a, s.D - 1.8))
    lord.front.hold(a - .2, 64, -160, .5).hold(b, 72, -120, .6)
    aim(lord.front, cup_, a - .2, 0, .5)
    aim(lord.front, cup_, b, 0, .6)
    lord.back.hold(b, -70, -140, .6)
    for i, (x, n) in enumerate(((330, 0), (500, 1), (1110, 3), (1270, 5))):
        p = s.add(noble(x, 826 + i % 2 * 8, n, s=1.06, seated=True, flip=1 if x < 800 else -1, front=(56, -84), back=(-46, -60)))
        c = Node(CUP, size=1.6)
        p.front.hand.add(c)
        aim(p.front, c, 0, 0, .1)
        t = a + .6 + i * .15
        p.front.hold(t, 58, -140, .5)
        aim(p.front, c, t, 0, .5)
        p.head.to(.6 + i * .3, .5, r=-6)
    girl = s.add(lady(180, 836, 0, s=1.04, seated=True, front=(20, -70), back=(48, -108)))
    girl.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
    play(girl, 0, s.D)
    s.add(feast(800, 846, True), petals(900, 330, 1100, 46))
    two = Node(None, kids=[Node(crown(0, 40, 2.8), -80, 0, size=1.3), Node(P(cr([(-44, 40), (-36, -20), (-10, -44), (24, -36), (44, 6), (40, 42), (0, 50)], True), RAG, INK, 1.8) + rect(-14, -8, 26, 24, "#5f7a86", INK, 1.2) + P("M-12 -4l5 5M0 -5l5 5M-10 18l5 -5M4 18l5 -5", "none", "#fbf0dc", 1.8), 80, 0, size=1.5)])
    s.add(thought(520, 285, two, t=b + .1, s=.86).to(s.D - 2.4, .9, o=0))
    s.cam((0, 0, 0, 1.1), (a, 0, 20, 1.14), (s.D, 0, 10, 1.3))
    return f
