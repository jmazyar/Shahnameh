"""Alexander at the edge of the world."""
from cast import *
from sets import *
from stage import Film
from kaveh import smith
from rostam_born import bed, quilt


def alexander(x, y, **k):
    return Person(x, y, "#dfe7ee", "#c4382f", "crown", None, **{"s": 1.16, "motif": "#f0d078", "front": (34, -106), **k})


def rides(x, y, **k):
    """Alexander on his white horse."""
    return Horse(x, y, **{"s": .82, "col": "#e9e2d6", "cloth": "#2b4fa0", "mane": "#b9ada0", "robe": "#c4382f", "trousers": "#dfe7ee", "hat": "crown", "motif": "#f0d078", **k})


def ox(x, y, s=1, flip=1, c="#a8703f", stuffed=False, **k):
    o = union([rib([(X, -70), (X + 2, -36), (X, 0)], [16, 10, 8]) for X in (-82, -58, 50, 76)] + [cr([(-104, -90), (-96, -142), (-20, -152), (60, -150), (104, -128), (96, -76), (30, -56), (-70, -56)], True), rib([(88, -120), (124, -140), (140, -156)], [30, 24, 18]), cr([(120, -180), (150, -186), (186, -158), (196, -136), (182, -126), (140, -136), (122, -154)], True)], c, 1.8)
    o += P(rib([(128, -180), (122, -206), (140, -222)], [8, 6, 0]), "#f3efe2", INK, 1.2) + P(rib([(146, -184), (152, -210), (168, -220)], [8, 6, 0]), "#f3efe2", INK, 1.2) + P(rib([(-100, -136), (-122, -100), (-118, -50)], [4, 3, 7]), c, INK, 1.2)
    if stuffed:
        o += P("M-84 -84Q0 -70 84 -92", "none", INK, 2) + "".join(P(f"M{X - 6} -88l12 16M{X + 6} -88l-12 16", "none", "#f3e2c2", 2.2) for X in range(-66, 80, 26)) + P("M150 -168l12 10M162 -168l-12 10", "none", INK, 2.4)
    else:
        o += C(156, -164, 3.6, "#111")
    return Beast(o, x, y, s, flip, **k)


def soft_foot(x, y, robe, **k):
    """A man with feet as soft as straps."""
    p = Person(x, y, robe, None, "none", "#4a3626", **{"skin": "#e0b48a", "motif": "#f3e2c2", **k})
    for i, foot in enumerate(p.shoes):
        foot.art = P(rib([(-2, 4), (18, 12), (44, 8), (72, 16)], [9, 10, 9, 4], 20), "#e0b48a", INK, 1.4)
        foot.wave = [9, 1, 1.1, i * .4, 0, 0]
    return p


def green_light(x, y, **k):
    """Khezr is not drawn: a green light goes before the king."""
    return Node(None, x, y, kids=[Node(None, glow=[230, "#8fe0a08c"]).swing("s", .08, 1.7), Node(None, glow=[80, "#f4ffe6ee"]), Node(None, 0, 40, dust=dict(n=26, box=[-30, -20, 30, 90], vx=-30, vy=-26, sway=18, life=1.7, size=[1.6, 4], colors=["#dff7c4", "#8fe0a0"]))], **k)


class Tree(Node):
    """The tree with two trunks. .man and .woman are heads that can talk."""

    def __init__(self, x, y, **k):
        super().__init__(None, x, y, **k)
        self.add(Node(union([rib([(-30, 10), (-50, -160), (-150, -300), (-160, -440)], [62, 46, 36, 24]), rib([(34, 10), (50, -170), (150, -290), (165, -440)], [58, 44, 34, 24]), rib([(-90, -220), (-210, -300), (-270, -330)], [22, 14, 6]), rib([(95, -230), (210, -290), (280, -320)], [22, 14, 6])], "#8a5a3c", 2) + "".join(P(f"M{a} -20q{b} -80 {b * 2} -150", "none", "#5a3620", 2) for a, b in ((-40, -6), (-20, -10), (24, 8), (46, 6))), size=1.1))
        self.crowns = []
        for X, col, beard in ((-165, "#f0c25a", "#7a3a1c"), (170, "#dfeaf3", None)):
            r = 150
            leaves = P("M" + "L".join(f"{math.cos(i * .3) * r * (1 + .08 * math.sin(i * 2.1)):.1f} {math.sin(i * .3) * r * .86 * (1 + .08 * math.sin(i * 2.1)):.1f}" for i in range(21)) + "Z", "#4f8a5a", INK, 2)
            leaves += "".join(P(f"M{math.cos(q + v) * r * v:.1f} {math.sin(q + v) * r * .86 * v:.1f}q9 -15 20 0q-10 13 -20 0Z", "#8fc07a", "#24502f", .9) for q in [n * .42 for n in range(15)] for v in (.66, .88))
            for i in range(12):
                leaves += G(P("M0 -66Q17 -86 0 -112Q-17 -86 0 -66Z", "#7fb07a" if i % 2 else "#3f7a4a", INK, 1.2), f"rotate({i * 30})")
            leaves += C(0, 0, 70, col, INK, 2) + C(0, 0, 62, "none", GOLD, 2.4)
            top = Node(leaves, X, -475, size=1.2)
            top.light = Node(None, glow=[290, "#fff3b0aa" if beard else "#dfe9ffaa"], o=0)
            head = Head(G(face(1, -30, 1.12, beard=beard, female=not beard) + ("" if beard else P(cr([(-18, -20), (-20, -46), (2, -58), (23, -46), (22, -20), (30, 2), (20, 6), (16, -14), (17, -34), (4, -46), (-13, -36), (-14, -14), (-18, 8), (-28, 4)], True), "#241914", INK, 1)), ""), -6, 72, 1.12, "#f6d9bd", 3 if beard else 5, size=2.8, face_at=(1, -30))
            head.at["s"] = 2.3
            top.add(top.light, head)
            top.head = head
            self.crowns.append(top)
            self.add(top)
        self.man, self.woman = self.crowns


def hoard():
    """A chest full of gold."""
    return "".join(C(-66 + i * 12 + j * 6, -84 - j * 13, 12, GOLD, INK, 1.4) for j in range(3) for i in range(12 - j * 2)) + more.box(0, 0, 170, 80, "#7a3b22")


def coffin(s=1):
    return Node(P("M-122 0L-108 -62H108L122 0Z", GOLD, INK, 2.2) + P("M-108 -62L-84 -96H84L108 -62Z", "#f0cf74", INK, 2.2) + vine(-104, -30, 104, -30, 12, "#7c1f2c", 46) + shamseh(0, -79, 13, 12) + rect(-130, 0, 260, 14, "#8a2433", GOLD, 2), s=s, size=1.4)


def film():
    f = Film("alexander-wonders", "#3a4a7a")

    # to the edge of the world
    s = f.shot(0, 0, 2)
    s.add(sky("dawn"), sun(1270, 210, 1.2), drift(170, 1, 200, 14))
    s.add(ridge([(-240, 430), (200, 380), (560, 480), (900, 600), (1200, 660), (1860, 700)], .5, 380, 116, None, 5), meadow(660, *SAND, step=92))
    a = s.at(1)
    for i in range(5):
        k = s.add(knight(-60 + i * 130, 752 + (i % 2) * 14, i, s=.5))
        k.front.hand.add(spear(220))
        k.step(0, a - 2.4, x=250 + i * 130)
        k.gallop(a, s.D - a, x=1500 + i * 130)
    lord = s.add(rides(200, 850))
    lord.step(0, a - 2.4, x=880)
    lord.front.hold(a - 2.2, 140, -190, .6).hold(a, 108, -104, .5)
    lord.head.talk((a - 2, a - .2))
    old = s.add(noble(40, 836, 0, s=1.06))
    old.walk(0, a - 2.4, x=600, pace=.4)
    old.front.hold(a - 1.8, 30, -194, .5)
    s.add(Node(None, 1300, 600, glow=[420, "#fff0b066"], o=0).to(a - 2.4, 1.4, o=1))
    lord.gallop(a, s.D - a + .2, x=1800)
    s.cam((0, -160, 50, 1.2), (a - 2, 110, 40, 1.16), (s.D, 190, 40, 1.2))

    # houses on reeds
    s = f.shot(0, 2, 2.42)
    s.add(sky("day"), drift(150, 1, 300, 14), far_hills([ROCK[4], ROCK[2]], 470, .3, 8), meadow(600, "#bfe0a8", "#7fb07a", flowers=False), water(650, 330, "#8fc0c4", "#5d9da3"))
    for i, (x, y, z) in enumerate(((560, 700, .86), (870, 740, 1), (1200, 690, .9))):
        reeds = "".join(P(rib([(q, 60), (q + 5, -120), (q - 3, -300)], [8, 7, 6], 10), "#8fb04a", INK, 1.4) + "".join(P(f"M{q - 6} {h}h13", "none", "#4f7d2a", 2) for h in (0, -70, -140, -210)) for q in range(-110, 120, 44))
        house = Node(reeds + rect(-140, -312, 280, 16, "#a8743f", INK, 1.6) + G(more.house(-105, -312, 210, 110), ""), x, y, s=z, size=1).swing("r", .8, 3, i * .3)
        s.add(house)
        if i < 2:
            house.add(lady(-60, -312, i + 1, s=.62).swing("r", 1, 2))
            house.kids[0].front.hold(.6, 40, -196, .5).shake(1, s.D, 14, .5)
    s.add(Node("".join(P(cr([(x, 0), (x + 5, -60), (x + (i * 13) % 30 - 12, -130 - (x * 7) % 60)]), "none", ("#4f7a4a", "#6f9a5a")[i % 2], 5) for i, x in enumerate(range(0, 420, 17))), 30, 840, wave=[8, .4, 3, 0, 1, 1]))
    boat = s.add(Boat(120, 800, .5))
    boat.deck.add(alexander(30, -40, s=1.2, front=(90, -170)), soldier(-120, -40, 1, s=1.1))
    boat.to(0, s.D, LINEAR, x=420)
    s.cam((0, -60, 10, 1.1), (s.D, 40, 0, 1.18))

    # the men with soft feet
    s = f.shot(0, 2.42, 2.72)
    s.add(sky("gold"), far_hills([ROCK[1], ROCK[3], ROCK[0]], 420, .3, 18), meadow(640, *SAND, step=92))
    wild = [s.add(soft_foot(1420 + i * 130, 826 - (i % 2) * 26, c, s=1.04, flip=-1)) for i, c in enumerate(("#6f8a4a", "#a8703f", "#5d7a8a", "#8a5a3c"))]
    stone = Node(lump(0, 14, 34, 28, ROCK[2]), size=1.4)
    from gordafarid import shield
    for i, x in enumerate((270, 400, 530)):
        m = s.add(soldier(x, 836 - (i % 2) * 24, i, s=1.04))
        m.front.hand.add(shield(.8))
        m.front.hold(0, 74, -130, .01)
        m.lean(1.1 + i * .3, -8, .15).lean(1.4 + i * .3, 0, .4)
    for i, m in enumerate(wild):
        m.walk(0, .8, x=880 + i * 130, pace=.3)
        m.front.hold(.4 + i * .15, -4, -250, .3).hold(.9 + i * .15, 100, -160, .15, IN)
        for q in range(2):
            t = .98 + i * .15 + q * 1.1
            s.add(Node(stone.art, 800 + i * 120, 610, o=0, size=1.4).to(t, .02, o=1).to(t, .5, LINEAR, x=330 + (i % 3) * 130, r=-300).to(t, .24, OUT, y=540).to(t + .25, .25, IN, y=690).to(t + .5, .3, y=850, x=370 + (i % 3) * 130))
            m.front.hold(1.3 + i * .15, -4, -250, .4).hold(2 + i * .15, 100, -160, .15, IN) if q else None
    s.cam((0, 0, 50, 1.14), (s.D, 20, 50, 1.24))

    # the dragon and the five skins
    s = f.shot(0, 2.72)
    s.add(sky("dusk"), far_hills([ROCK[1], ROCK[3]], 400, .35, 28), ridge([(-240, 330), (60, 420), (300, 560), (480, 700)], .8, 560, 118, [ROCK[3], ROCK[1]], 6), meadow(670, "#d5c69a", "#b09a68"))
    a = s.at(1)
    alive = s.add(ox(760, 800, .9))
    alive.walk(0, 1.2, x=800)
    skins = [s.add(ox(730 + i * 96, 812 + (i % 2) * 14, .62, -1, "#c98f5a", True, o=0)) for i in range(5)]
    beast = s.add(Dragon(-160, 640, .86, 1, "#3f8a5a", "#e6d79a"))
    beast.to(.1, 1.5, x=640, y=660).to(1.7, .3, IN, x=690).to(2.1, 1.1, x=330, y=600)
    alive.to(1.7, .35, x=770, y=760, s=.15, sx=1).hide(1.95, .1)
    lord = s.add(alexander(1270, 836, flip=-1))
    crew = [s.add(soldier(1590 - i * 105, 822 + (i % 2) * 14, i, s=1, flip=-1)) for i in range(3)]
    lord.front.hold(a, 84, -170, .5)
    lord.talk((a, a + 1.6))
    for i, m in enumerate(crew):
        m.walk(a - .9 + i * .1, .9, x=1130 - i * 150, pace=.3)
        m.front.hold(a - .6, 80, -80, .4)
        m.lean(a - .5, 14, .4).lean(a + .8, 0, .3)
        m.turn(a + 1, 1)
        m.walk(a + 1.1 + i * .1, 1, x=1570 - i * 95, pace=.25)
        m.turn(a + 2.3, -1)
    for i, k in enumerate(skins):
        k.to(a - .1 + i * .12, .25, o=1)
        t = a + 1.9 + i * .42
        beast.to(t, .4, x=640 + i * 94, y=690)
        beast.head.to(t, .2, r=12).to(t + .2, .2, r=-6)
        k.to(t + .2, .2, s=.1, y=730).hide(t + .35, .1)
    b = a + 4.3
    beast.head.to(b, .5, r=-46)
    beast.swing("x", 7, .2, 0, b, b + 1)
    beast.to(b, .5, y=590)
    s.add(Node(None, 1130, 560, o=0, dust=dict(n=36, box=[-40, -30, 40, 30], vx=30, vy=-90, sway=30, life=1.5, size=[8, 26], colors=["#4a3a5a88", "#7fa03a88", "#2a223377"])).to(b, .3, o=1).to(b + 1.5, .8, o=.3))
    beast.to(b + 1, .7, IN, y=770)
    beast.head.to(b + 1, .7, IN, r=26)
    for i, m in enumerate(crew + [lord]):
        m.front.hold(b + 1.6 + i * .05, 60, -236, .3)
    s.cam((0, -60, 50, 1.1), (a, 60, 50, 1.12), (b, 120, 50, 1.2), (s.D, 130, 50, 1.2))

    # the land of darkness
    s = f.shot(1, 0, 1)
    s.add(sky("dusk"), drift(170, 1, 100, 10), far_hills(more.NIGHT, 430, .35, 8), meadow(660, "#c4b58c", "#8a8a6a"))
    dark_ = Node(None, 0, 0)
    for i in range(6):
        dark_.add(Node(cloud(0, 0, 1, 1, "#2a2140", "#0d0b1a"), 1240 + (i % 3) * 130, 160 + i * 130, s=2.6 + (i % 2) * .5, sx=-1, size=1.2).swing("x", 24, 4 + i * .3, i * .2))
    s.add(Node(rect(1180, T, 700, HIGH, lg("#0d0b1a", "#1b1730")), size=.4), dark_)
    lord = s.add(rides(330, 850))
    sage = s.add(Person(760, 832, "#7a559c", None, "turban", "#f7f3ea", s=1.12, flip=-1, hatc="#1f6f78"))
    lord.step(0, 1, x=430)
    sage.talk((.6, s.D - .6))
    sage.front.hold(.6, 80, -150, .5)
    sage.turn(2.6, 1)
    sage.front.hold(2.8, 100, -180, .5)
    sage.head.to(3, .4, r=-4)
    drops = "".join(P(cr([(-70 + q * 26, 40), (-70 + q * 26 + (q - 2.6) * 6, -30 - (q % 2) * 24), (-70 + q * 26 + (q - 2.6) * 15, 24)]), "none", "#bfe0f0", 5) for q in range(6))
    pool_ = P(cr([(-130, 56), (-70, 38), (60, 36), (130, 56), (70, 80), (-80, 80)], True), "#8fb0cf", "#4b5f74", 2)
    s.add(thought(800, 280, Node(pool_ + drops, size=1.3), t=1.3, s=.9))
    lord.head.to(2, .5, r=-6)
    s.cam((0, -120, 50, 1.2), (s.D, 90, 40, 1.2))

    # their ways part
    s = f.shot(1, 1, 4)
    deep = [("#4a4a78", "#2e2f58", "#17183a"), ("#3d5a78", "#26405a", "#13253a"), ("#5a4a72", "#3a2f52", "#1c1733")]
    s.add(Node(rect(L, T, WIDE, HIGH, lg("#080818", "#1c1f40")), depth=.15, size=.3), far_hills(deep, 330, .4, 21), meadow(560, "#2f3f5a", "#1b2540", flowers=False))
    way = Node(P(cr([(L, 760), (300, 740), (640, 720), (900, 650), (1160, 560), (1300, 530), (1240, 560), (960, 690), (900, 740), (1200, 800), (L + WIDE, 830), (L + WIDE, 930), (1100, 890), (700, 830), (300, 850), (L, 860)], True), "#4a5578", "#6f7ca0", 2), size=.8)
    s.add(way)
    a, b = s.at(1), s.at(2)
    source = Node(None, 1290, 540, s=.8, kids=[Node(P(cr([(-150, 0), (-80, -24), (60, -28), (150, -4), (90, 24), (-90, 26)], True), "#6f9cc4", "#bcd8ec", 2) + "".join(lump(X, Y, 50, 34, deep[k % 3]) for k, (X, Y) in enumerate(((-160, 14), (-120, -18), (160, 8), (120, -20), (130, 26)))), size=1.2)])
    s.add(source)
    lord = s.add(rides(60, 850, s=.8))
    lord.step(0, a, x=640, period=1)
    lord.step(a, s.D - a, x=860, period=1.5)
    s.wash("#080818", (0, .42), (s.D, .5))
    lamp = s.add(Node(None, 150, 640, glow=[250, "#f9d38c55"]))
    lamp.to(0, a, LINEAR, x=730).to(a, s.D - a, LINEAR, x=950)
    guide = s.add(green_light(420, 640))
    guide.to(0, a, LINEAR, x=900, y=600).to(a, b - a, x=1290, y=450, s=.7).to(b, .8, y=490)
    s.add(Node(None, 1290, 520, o=0, kids=[Node(None, glow=[250, "#bff5ffaa"]).swing("s", .07, 1.5), Node(None, dust=dict(n=40, box=[-70, -10, 70, 10], vy=-110, sway=16, life=1.5, size=[2, 5], colors=["#ffffff", "#bff5ff", "#dff7c4"]))]).to(b, .8, o=1))
    lord.head.to(a + .8, .4, r=8).to(a + 1.6, .4, r=-8).to(a + 2.4, .4, r=6)
    lord.front.hold(a + .6, 60, -200, .4)
    s.cam((0, -140, 60, 1.2), (a, 60, 40, 1.12), (s.D, 170, 0, 1.24))

    # out again without it
    s = f.shot(1, 4)
    s.add(sky("dawn"), sun(1250, 190), drift(180, 1, 700, 12), far_hills([ROCK[4], ROCK[2]], 430, .35, 8), meadow(660, "#dcd6a0", "#b0aa74"))
    s.add(Node(rect(L, T, 560, HIGH, lg("#0d0b1a", "#1b1730")), size=.4), *[Node(cloud(0, 0, 1, 1, "#2a2140", "#0d0b1a"), 300 - (i % 3) * 110, 160 + i * 130, s=2.6, size=1.2).swing("x", 24, 4 + i * .3, i * .2) for i in range(6)])
    lord = s.add(rides(330, 850))
    lord.step(0, s.D, x=860, period=1.3)
    lord.head.at["r"] = 14
    lord.front.hold(0, 70, -90, .01)
    for i, x in enumerate((1230, 1340)):
        m = s.add(soldier(x, 826 + i * 12, i, s=1.02, flip=-1))
        m.lean(.8 + i * .2, 16, .6)
    s.cam((0, -40, 50, 1.16), (s.D, 80, 50, 1.26))

    # Gog and Magog
    s = f.shot(2, 0, 1)
    s.add(sky("storm"), drift(150, 1.2, 300, 14, c="#a9b3c4", c2="#3b4568"))
    s.add(ridge([(-240, 380), (200, 330), (500, 400), (800, 520), (1100, 420), (1400, 340), (1860, 380)], .5, 420, 112, more.NIGHT, 5))
    horde = Node(None, depth=.6)
    for i, x in enumerate((560, 700, 830, 960, 1090)):
        d = Div(x, 700 - (i % 2) * 30, .42 + (i % 3) * .04, -1 if i % 2 else 1, "#4a3f5a", "#2a2233", "#1b1730", "#0f0c18", "#5a2a2a")
        d.stamp(0, s.D, .8 + i * .07)
        d.pose(1 + i * .2, (-170, 10), (-150, -20), .5).pose(2.4 + i * .2, (-130, 40), (30, -50), .5).pose(4 + i * .2, (-170, 10), (-150, -20), .5)
        horde.add(d)
    s.add(horde.to(0, s.D, LINEAR, y=34))
    s.add(ridge([(-240, 460), (100, 440), (380, 560), (560, 690)], .8, 400, 116, None, 5), ridge([(1060, 700), (1250, 560), (1500, 430), (1860, 420)], .8, 400, 116, None, 5), meadow(690))
    lord = s.add(rides(1500, 850, flip=-1))
    lord.step(0, 1.6, x=1270)
    folk = [s.add(Person(x, 830 + d, c, None, h, b, female=h == "veil", seated=q, s=1.06, hatc="#d9c3b0", motif="#d9c08a", front=(24, -146), back=(4, -140))) for x, d, c, h, b, q in ((270, 0, "#8a7a5a", "veil", None, False), (400, 4, "#6f8a6a", "cap", "#f7f3ea", False), (550, 6, "#a8703f", "veil", None, True), (700, 6, "#5d7a8a", "none", "#4a3626", True))]
    for i, p in enumerate(folk):
        p.hold.swing("r", 2.4, 1.2, i * .2)
        p.head.to(.3, .4, r=11)
    folk[1].front.hold(2.2, -10, -204, .6)
    folk[1].back.hold(2.2, -70, -200, .6)
    folk[1].head.to(2.2, .4, r=0)
    folk[1].talk((2.2, s.D - .3))
    folk[3].front.hold(3, 80, -150, .6)
    folk[3].head.to(3, .5, r=-6)
    lord.head.to(3.5, .6, r=-5)
    s.cam((0, 0, 20, 1.08), (s.D, 0, 50, 1.2))

    # the walls of iron and copper
    s = f.shot(2, 1)
    s.add(sky("dusk"), drift(150, 1, 300, 8))
    a = s.at(1)
    horde2 = Node(None, depth=.9)
    for i, x in enumerate((620, 800, 970)):
        d = Div(x, 720, .5, 1 if i % 2 else -1, "#4a3f5a", "#2a2233", "#1b1730", "#0f0c18", "#5a2a2a")
        d.stamp(0, a + 4, .8 + i * .1)
        horde2.add(d)
    s.add(horde2)
    n, tall = 6, 62

    def plates(w, c1, c2):
        return [rect(-w / 2, -tall, w, tall, c1 if k % 2 else c2, INK, 1.8) + "".join(C(-w / 2 + 24 + j * 48, -tall / 2, 5, GOLD, INK, 1) for j in range(int(w / 48))) + P(f"M{-w / 2} {-tall + 6}H{w / 2}", "none", "#ffffff", 1.6, .4) for k in range(n)]
    for wall, y, w, late in ((0, 700, 560, 0), (1, 742, 620, .3)):
        for k, art in enumerate(plates(w, "#6f7f97", "#c4743c")):
            t = .4 + late + k * (a - .6) / n
            s.add(Node(art, 800, y - k * tall - 300, o=0, size=1, depth=.9 if wall == 0 else 1).to(t, .1, o=1).to(t, .6, IN, y=y - k * tall))
    hot = Node(rect(-310, -tall * n, 620, tall * n, lg("#f9b84c", "#e2552c")), 800, 742, o=0, size=.6)
    s.add(hot.to(a + 1.4, 2.4, o=.82).to(a + 5.4, 2, o=.12))
    s.add(ridge([(-240, 230), (100, 250), (330, 330), (490, 640)], 1, 640, 120, None, 7), ridge([(1110, 640), (1270, 330), (1500, 250), (1860, 240)], 1, 640, 120, None, 7), meadow(735, depth=1))
    blaze = s.add(fire(800, 800, 620, 210, 18, 5, 30))
    blaze.at["o"] = 0
    blaze.to(a + .3, .9, o=1).to(a + 5.2, 1.2, o=0)
    s.add(Node(None, 800, 600, glow=[560, "#f9a03c77"], o=0).to(a + .6, 1.4, o=1).to(a + 5.4, 1.4, o=0), sparks(800, 760, 600, 420, 60, o=0).to(a + .8, .5, o=1).to(a + 5, 1, o=0))
    anvil = P("M-44 -52H52Q40 -36 18 -32V-14H34V0H-34V-14H-18V-32H-44Z", "#5d6880", INK, 2)
    for i, (x, fl) in enumerate(((300, 1), (1290, -1), (520, 1))):
        m = s.add(smith(x, 836, s=1.06, flip=fl, beard=(None, "#241914", "#8d8478")[i]))
        s.add(Node(anvil, x + 96 * fl, 836, size=1.2))
        m.front.hand.add(Node(P("M0 20V-84", "none", INK, 9) + P("M0 20V-84", "none", "#a8743f", 6) + rect(-26, -108, 52, 30, "#6f7f97", INK, 1.8), r=100, size=1.2))
        for q in range(int((a + 1.6 - .3 * i) / 1)):
            t = .3 * i + q
            m.front.hold(t, 54, -230, .4).hold(t + .5, 96, -116, .16, IN)
            s.add(Node(None, x + 96 * fl, 776, o=0, dust=dict(n=10, box=[-8, -4, 8, 4], vy=-90, sway=50, life=.5, size=[2, 4], colors=["#fff6c0", "#f9d35c"])).to(t + .64, .04, o=1).to(t + .8, .2, o=0))
        m.front.hold(a + 2.4, 40, -110, .5)
        m.front.hold(a + 6.6 + i * .1, 50, -236, .4)
    lord = s.add(alexander(1080, 836, flip=-1, s=1.12))
    lord.front.hold(.5, 90, -170, .5).hold(a, 60, -236, .4).hold(a + .7, 100, -160, .3).hold(a + 2.4, 40, -110, .6)
    lord.talk((.5, 2.4))
    s.add(petals(800, 200, 1400, 30, o=0).to(a + 6.4, .8, o=1))
    s.cam((0, 0, 30, 1.08), (a, 0, 20, 1.1), (s.D, 0, 30, 1.18))

    # the tree by day
    s = f.shot(3, 0, 5)
    s.add(sky("day"), Node(None, 250, 170, depth=.2, kids=[Node(None, glow=[230, "#fbe08a4d"]), Node(sunny(0, 0, 52)).to(0, 60, LINEAR, r=60)]).to(0, s.at(2), x=800, y=130))
    s.add(far_hills(None, 470, .35, 31), meadow(660))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    tree = s.add(Tree(1080, 800))
    lord = s.add(rides(-120, 850))
    lord.step(0, 2.4, x=330)
    sage = s.add(Person(760, 832, "#2f7a56", "#e6bf73", "turban", "#f7f3ea", s=1.08, flip=-1, hatc="#d9762b"))
    sage.front.hold(1.8, -60, -190, .5).hold(a + 3.6, 34, -108, .5)
    sage.talk((a, a + 3), (c, s.D - .4))
    tree.man.light.to(a, .7, o=1)
    tree.man.head.talk((a + .4, a + 2.8), (b + .4, c), (c, s.D - .3))
    tree.woman.head.shut(0)
    for i, t in enumerate(tree.crowns):
        t.swing("r", 4, .5, i * .3, b, b + 3.4).swing("x", 6, .4, i * .3, b, b + 3.4)
    s.add(Node(None, 1080, 340, o=0, dust=dict(n=36, box=[-330, -140, 330, 140], vx=-40, vy=90, sway=40, life=3, size=[5, 9], colors=["#8fc07a", "#4f8a5a", "#c9dd6a"], shape="petal")).to(b, .5, o=1).to(d, 1, o=.4))
    lord.front.hold(b + 2, 116, -190, .5).hold(c + .6, 108, -110, .5)
    lord.head.talk((b + 2, c - .4))
    lord.head.to(c + 1, .5, r=5).to(d, .6, r=13)
    sage.front.hold(c, 80, -130, .5)
    s.cam((0, 30, 0, 1.02), (a, 20, 0, 1.06), (b, 40, 10, 1.1), (s.D, -10, 20, 1.12))

    # the tree by night
    s = f.shot(3, 5)
    s.add(sky("night"), twinkle(40), moonlight(420, 180), far_hills(more.NIGHT, 470, .35, 31), meadow(660, "#7fa58c", "#4f7d6c"))
    a = s.at(1)
    tree = s.add(Tree(1080, 800))
    tree.woman.light.to(.2, .7, o=1)
    tree.woman.head.talk((.4, s.D - .6))
    tree.man.head.shut(0)
    s.add(candle(850, 836, .8))
    lord = s.add(alexander(600, 836, s=1.2))
    sage = s.add(Person(380, 832, "#2f7a56", "#e6bf73", "turban", "#f7f3ea", s=1.08, hatc="#d9762b"))
    sage.head.to(1, .6, r=9)
    lord.head.to(.5, .5, r=-9)
    lord.front.hold(.8, 60, -150, .6).hold(a + 1.4, 18, -140, .7)
    lord.head.to(a + 1.2, .7, r=14)
    s.add(thought(620, 290, portrait("crown", None, True, s=1.1), t=a, s=.85).to(s.D - 1.3, 1, o=.1))
    s.cam((0, 60, 10, 1.08), (s.D, -30, 30, 1.2))

    # the letter to his mother
    s = f.shot(4, 0, 3)
    s.add(*hall(560, a="#1f6f78", b="#d9a93a", night=True), rug(800, 640, 1000, 210, "#1f3f4a", "#d9762b"), candle(1110, 730, 1.1), candle(330, 730, 1.1))
    a, b = s.at(1), s.at(2)
    s.add(bed(760, 790, 560))
    s.add(Node(P(cr([(-60, 30), (-64, -40), (-20, -58), (30, -46), (40, 30)], True), "#d9762b", INK, 1.8), 540, 716, size=1.3))
    lord = s.add(alexander(640, 752, s=1.14, seated=True, front=(84, -70), back=(48, -60)))
    s.add(quilt(790, 756, 420, 84, "#7c1f2c"))
    lord.lean(0, -14, .01).lean(a - .6, 2, .8)
    lord.head.shut(0, 1.2)
    lord.head.to(a - .4, .6, r=11)
    doctor = s.add(noble(1010, 832, 2, s=1.1, flip=-1, beard="#f7f3ea"))
    doctor.front.hold(.4, 96, -140, .6).hold(a, 30, -108, .7)
    doctor.lean(.4, 10, .6).lean(a, 0, .6)
    doctor.head.to(b, .6, r=12)
    s.add(Node(more.scroll(0, 0), 740, 668, s=.8, r=80, sy=.6, o=0, size=1.2).to(a - .7, .4, o=1))
    lord.front.hand.add(extra(P("M0 8L-7 -56L4 -62L6 6Z", "#f7f3ea", INK, 1.2), 0, 0, 1, r=30, o=0).to(a - .6, .3, o=1))
    lord.front.hold(a - .3, 92, -100, .5).shake(a + .3, s.D, 7, .4)
    lord.talk((a + .2, s.D - .3))
    s.add(thought(960, 290, portrait("crown", None, True, s=1.1), t=a, s=.85))
    s.cam((0, -40, 50, 1.2), (s.D, 30, 40, 1.28))

    # the army weeps
    s = f.shot(4, 3, 4)
    s.add(sky("gold"), drift(170, 1, 200, 12), Node(more.castle(300, 620, 420, 300, more.TE, more.YE) + more.castle(900, 620, 420, 300, more.TE, more.YE), depth=.6, size=.8), meadow(630, *SAND, step=92))
    for i in range(9):
        m = s.add(soldier(120 + i * 172, 728 + (i % 2) * 16, i, s=.86, flip=1 if i < 5 else -1, front=(18, -146)))
        m.head.at["r"] = 12
        m.hold.swing("r", 2, 1.3, i * .17)
    litter = Node(None, -300, 822)
    poles = P("M-330 -128H330", "none", INK, 13) + P("M-330 -128H330", "none", "#a8743f", 9)
    ill = alexander(-40, -150, s=1.04, seated=True, front=(60, -90))
    ill.hold.at["r"] = -16
    litter.add(Node(poles, size=1), Node(P("M-150 -128H150V-164Q0 -178 -150 -164Z", "#fbf0dc", INK, 1.8) + rect(-158, -134, 316, 24, GOLD, INK, 1.8), size=1.2), ill, quilt(40, -150, 230, 62, "#7c1f2c"))
    for x, i in ((-270, 0), (-205, 2)):
        litter.add(soldier(x, 10, i, s=1, front=(20, -150)))
    for x, i in ((215, 4), (285, 1)):
        litter.add(soldier(x, 10, i, s=1, front=(20, -150)))
    s.add(litter)
    for q in litter.kids[-4:]:
        q.walk(0, s.D, pace=.7)
    litter.to(0, s.D, LINEAR, x=880)
    ill.front.hold(1.6, 60, -190, .8).shake(2.6, s.D - .6, 9, 1)
    ill.head.to(1.6, .7, r=8)
    for i, x in enumerate((60, 1560)):
        m = s.add(soldier(x, 846, i + 1, s=1.14, flip=1 if x < 800 else -1, front=(18, -146)))
        m.hold.swing("r", 2, 1.2, i * .4)
    s.cam((0, -120, 50, 1.14), (s.D, 90, 60, 1.28))

    # gold holds him in its arms
    s = f.shot(4, 4)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(6, 6, o=.8), twinkle(30, o=0).to(10, 3, o=1))
    s.add(Node(rect(L, 470, WIDE, 200, lg("#4d7ba8", "#8fb0cf"), "#eef5fb", 2) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(490, 580):.0f}q20 -9 40 0", "none", "#eef5fb", 2) for _ in range(60)), depth=.4, size=.6))
    s.add(Boat(360, 540, .4, depth=.45).to(0, 40, LINEAR, x=700), Node(more.castle(1020, 640, 460, 280, more.BL, more.YE), depth=.7, size=.8), meadow(620, "#cfc9a0", "#a09a70"))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(rug(800, 690, 700, 120, "#3a1f4a", "#7c1f2c"))
    casket = s.add(coffin(1.25))
    casket.at.update(x=800, y=440, o=1)
    casket.to(.2, 2, y=790)
    for i in (-1, 1):
        s.add(candle(800 + i * 215, 820, .85))
    wise = [s.add(noble(x, 822 + d, n, s=1.08, flip=fl, beard="#f7f3ea" if n != 3 else "#8d8478")) for x, d, n, fl in ((290, 0, 2, 1), (430, 12, 0, 1), (1170, 12, 3, -1), (1310, 0, 5, -1))]
    for i, p in enumerate(wise):
        p.lean(1.2 + i * .15, 12, .6).lean(2.8 + i * .15, 0, .6)
        p.head.to(1.2 + i * .15, .5, r=10)
    for i, p in enumerate((wise[3], wise[0])):
        p.head.to(a + i * 1.4, .4, r=0)
        p.talk((a + i * 1.4, a + 1.3 + i * 1.3))
        p.front.hold(a + i * 1.4, 70, -140, .5).hold(a + 1.6 + i * 1.4, 30, -108, .5)
    one = wise[1]
    one.head.to(b, .5, r=-4)
    one.talk((b, s.D - 2.4))
    one.front.hold(b, 84, -190, .6).hold(c, 104, -120, .6)
    world = Node(None, 800, 330, o=0, s=1.15, kids=[Node(None, glow=[230, "#fff0b077"]), Node(hoard(), 0, 60, size=1.6)])
    s.add(world.to(b, .9, o=1).to(c, 1.2, y=600, s=.5).hide(c + 1, .4))
    for i in range(26):
        x, y = 800 + (i - 12.5) * 14, 792 + R.uniform(-6, 26)
        s.add(Node(C(0, 0, 11, GOLD, INK, 1.4) + C(0, 0, 6, "none", "#a87a1c", 1.2), 800 + (i - 12.5) * 5, 560, o=0, size=1.6).to(c + .5 + i % 7 * .1, .1, o=1).to(c + .5 + i % 7 * .1, .8, IN, x=x, y=y))
    s.add(Node(None, 800, 700, glow=[260, "#ffe9a099"], o=0).to(c + 1.6, .4, o=1).to(c + 2.6, 1.4, o=.3))
    s.cam((0, 0, 30, 1.1), (b, 0, 30, 1.14), (s.D, 0, 60, 1.3))
    return f
