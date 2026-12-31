"""Young Khosrow, his blind father Hormozd, and Bahram Chubin."""
from bandui import bandui
from bandui import rides as uncle_rides
from cast import *
from dara import canvas
from gordieh import gostaham
from hushang import hammer
from kalila import hoard
from kamus import coil, double, hand, line, whirl
from kaveh import smith
from manuchehr import aim, later
from nushzad import ensign, palace
from rostam_born import bed, quilt
from sets import *
from shapur_rome import cell, column
from shirin import carry, cup, table, tears
from stage import Film
from twelve import buckle

GOLDEN, WHITE, BLACK, RED = "#e8b84a", "#fbf7ef", "#1b1720", "#c4382f"
STAND = dict(front=(30, -110), back=(-26, -106))
SEATED = dict(seated=True, front=(56, -80), back=(-54, -70))
COURT = dict(a="#1f6f78", b="#c98f28", bg="#f0e4d0")


def khosrow(x, y, **k):
    """Young Khosrow in golden brocade: a prince, and then a king."""
    return Person(x, y, GOLDEN, None, k.pop("hat", "crown"), None, **{"s": 1.14, "motif": RED, **STAND, **k})


def khosrow_rides(x, y, **k):
    return Horse(x, y, **{"s": .82, "col": "#f8f1de", "cloth": RED, "mane": "#d9cba8", "robe": GOLDEN, "trousers": "#7a559c", "hat": "crown", "motif": RED, **k})


def bahram(x, y, **k):
    """Bahram Chubin in his white coat with the black belt across the chest."""
    p = Person(x, y, WHITE, None, "helmet", "#1b1420", **{"s": 1.22, "motif": "#c9c3d6", "sash": BLACK, **STAND, **k})
    top = p.top
    p.body.add(Node(P(rib([(-29, top + 10), (2, top + 46), (29, top + 86)], [6, 7, 6], 12), BLACK, INK, 1.2), size=1.4))
    p.head.add(Node(P("M-9 -39L3 -34M8 -34L16 -39", "none", "#1b1420", 3), size=1.6))
    return p


def piebald(h):
    """Black patches for a white horse."""
    d = cr([(-168, -20), (-120, -62), (-30, -52), (70, -62), (150, -46), (182, 10), (150, 66), (60, 72), (-40, 62), (-120, 80), (-172, 38)], True)
    o = clip(d, "".join(P(cr([(X - a, Y), (X - a * .2, Y - e), (X + a, Y - e * .5), (X + a * .6, Y + e * .8), (X - a * .4, Y + e)], True), BLACK, "none", 0) for X, Y, a, e in ((-140, -26, 34, 26), (-116, 42, 26, 24), (118, 36, 30, 26), (134, -34, 26, 22), (-90, -50, 20, 12))))
    o += P(cr([(176, -62), (190, -92), (200, -84), (196, -60), (180, -44)], True), BLACK, "none", 0) + P(cr([(256, -172), (272, -158), (284, -138), (272, -140), (262, -150)], True), BLACK, "none", 0)
    h.hold.kids.insert(h.hold.kids.index(h.body) + 1, Node(o, size=1))
    return h


def bahram_rides(x, y, rider=True, **k):
    look = {"robe": WHITE, "trousers": RED, "hat": "helmet", "beard": "#1b1420", "motif": "#c9c3d6"} if rider else {}
    h = piebald(Horse(x, y, **{"s": .82, "flip": -1, "col": "#fbf8f2", "cloth": "#2f7a56", "mane": "#17131d", **look, **k}))
    if rider:
        strap = P(rib([(-36, -128), (4, -80), (42, -34)], [7, 8, 7], 12), BLACK, INK, 1.2) + P("M-36 -32C-10 -22 20 -22 42 -30L41 -16C20 -7 -10 -7 -34 -18Z", BLACK, INK, 1.3) + C(4, -18, 7, GOLD, INK, 1)
        h.rider.kids.insert(2, Node(strap, size=1.3))
        h.head.add(Node(P("M-9 -33L4 -27M9 -27L18 -33", "none", "#1b1420", 3), size=1.6))
    return h


def hormozd(x, y, blind=False, **k):
    """The old king. When he is blind he has no crown, and his eyes stay shut."""
    p = Person(x, y, "#1f3f4a", "#7a559c", "none" if blind else k.pop("hat", "crown"), "#8d8478", **{"s": 1.14, "motif": "#e6bf73", "hair": "#8d8478", **SEATED, **k})
    if blind:
        p.head.shut(0)
    return p


def rebel(x, y, n=0, **k):
    """One of Bahram's riders."""
    robe, trousers, col = (("#d9762b", RED, "#8a5a3c"), ("#7a559c", "#2f7a56", "#2b2630"), ("#c98f28", "#2b4fa0", "#a8673f"))[n % 3]
    return Horse(x, y, **{"s": .5, "flip": -1, "col": col, "cloth": "#1a3277", "mane": mix(col, "#000000", .45), "robe": robe, "trousers": trousers, "hat": "cap" if n % 3 == 0 else "helmet", "hatc": "#2f7a56", "beard": "#241914", "front": (98, -160), **k})


def dragon_flag(x, y, h=300, flip=1, w=130, **k):
    """The blue banner with the dragon."""
    o = P(rib([(-46, 14), (-30, -8), (-10, 10), (10, -10), (28, 4)], [0, 6, 8, 8, 6], 24), "#e6bf73", INK, 1.2) + P(cr([(24, -6), (44, -10), (58, 0), (44, 4), (56, 12), (38, 14), (24, 10)], True), "#e6bf73", INK, 1.2) + C(38, -3, 2.4, RED) + flame([(58, 4), (70, 2), (80, 6)], 4)
    return ensign(x, y, h, "#1f3a8a", flip, G(o, f"translate({w * .58:.0f} 0)"), w=w, **k)


def torch():
    return Node(P("M-5 40L-8 -44H8L5 40Z", "#7a4a2a", INK, 1.4), size=1.6, kids=[Node(None, 0, -60, glow=[150, "#f9b84c66"]), Node(flame([(0, 0), (4, -16), (-3, -34), (2, -52)], 11), 0, -42, wave=[4, .6, .7, 0, 1, 1], size=2)])


def silver(s=1, **k):
    """A silver coin with the head of Khosrow."""
    face_ = looks(-190, "crown")
    for a, b in (("#f6d9bd", "#d5dde6"), (GOLD, "#eef3f8"), ("#241914", "#5d6880"), ("#c4382f", "#8793a3"), ("#2b4fa0", "#8793a3"), ("#eb9a86", "#b9c4d0")):
        face_ = face_.replace(a, b)
    o = C(0, 0, 78, "#c3cedb", INK, 2.4) + C(0, 0, 68, "none", "#7d8a9c", 2) + "".join(C(math.cos(i * .2618) * 73, math.sin(i * .2618) * 73, 2.4, "#f5f8fb") for i in range(24))
    return Node(o + G(face_, "translate(0 238) scale(1.02)"), s=s, size=1.7, **k)


def phial():
    """A little bottle of green poison."""
    return Node(P(cr([(-9, 14), (-12, -2), (-4, -14), (-4, -26), (4, -26), (4, -14), (12, -2), (9, 14)], True), "#7fb03a", INK, 1.5) + rect(-6, -33, 12, 8, "#5a3620", INK, 1.2), size=1.8)


DECK = 742  # the road over the bridge


def river_banks(kind="dawn"):
    """The river between its two banks, seen from the side; the bridge is a row of pieces of its own."""
    left = P(cr([(L, DECK - 8), (200, DECK - 4), (500, DECK), (560, DECK + 14), (540, 900), (500, 1000)]) + f"H{L}Z", lg("#d9dfb0", "#9fae72"), INK, 2) + field(L + 20, DECK + 34, 500, 960, 70, .8)
    right = P(cr([(L + WIDE, DECK - 8), (1400, DECK - 4), (1100, DECK), (1040, DECK + 14), (1060, 900), (1100, 1000)]) + f"H{L + WIDE}Z", lg("#d9dfb0", "#9fae72"), INK, 2) + field(1120, DECK + 34, L + WIDE, 960, 70, .8)
    parts = []
    for i in range(6):
        x = 545 + i * 102
        o = "" if i % 2 else P("M-15 10L-19 170H19L15 10Z", "#b98f5a", INK, 1.6)
        parts.append(Node(o + rect(-52, -4, 104, 24, "#a8743f", INK, 1.7) + "".join(P(f"M{q} -4v24", "none", "#7a4a2a", 1.8) for q in (-26, 0, 26)) + P("M-52 -40H52M-34 -4V-40M34 -4V-40", "none", INK, 7) + P("M-52 -40H52M-34 -4V-40M34 -4V-40", "none", "#c98f5a", 4), x, DECK, size=1.1))
    back = [sky(kind), drift(170, 1, 300, 10), far_hills(None, 420, .35, 21), meadow(610, "#e3dcc0", "#c3c795"), water(690, 330, depth=1)]
    return back, Node(left + right, size=.9), parts


def film():
    f = Film("khosrow-hormozd", "#7a2a4a")
    throne_room = hall(560, **COURT)
    hills = far_hills(None, 420, .35, 7)
    field_ = [hills, meadow(600, "#dcd6ea", "#bcd3b4")]
    night_land = [far_hills(more.NIGHT, 420, .35, 7), meadow(650, "#7fa58c", "#4f7d6c")]

    # the trick with the coins
    s = f.shot(0, 0, 2)
    s.add(*canvas(), rug(860, 680, 1000, 170, "#1a3277", "#7c1f2c"))
    a = s.at(1)
    man = s.add(bahram(930, 826, front=(20, -140)))
    man.head.at["r"] = 10
    s.add(thought(760, 280, portrait("crown", "#8d8478", s=1.15), t=.3, s=.9).to(a - .4, .4, o=0))
    man.walk(.3, 1.8, x=1190, pace=.5)
    man.turn(2.3, -1)
    man.walk(2.6, 1.8, x=930, pace=.5)
    man.head.to(a - .8, .4, r=-5)
    man.front.hold(a - .7, 78, -170, .4).hold(a + .8, 88, -140, .6)
    man.talk((a - .6, a + 1))
    maker = s.add(smith(440, 832, s=1.08))
    tool = maker.front.hand.add(hammer()).kids[-1]
    aim(maker.front, tool, 0, 20, .01)
    s.add(Node(P("M-44 -52H52Q40 -36 18 -32V-14H34V0H-34V-14H-18V-32H-44Z", "#5d6880", INK, 2), 570, 834, s=1.3, size=1.5))
    s.add(Node(hoard("#7a3b22", 130, 62, "#dfe7ee"), 720, 834, size=1.3))
    t = a - .5
    while t < s.D - .4:
        maker.front.hold(t, 60, -226, .3)
        aim(maker.front, tool, t, -10, .3)
        maker.front.hold(t + .34, 88, -96, .14, IN)
        aim(maker.front, tool, t + .34, 80, .14)
        s.add(later(sparks(570, 762, 50, 160, 14), t + .46, .05).to(t + .56, .3, o=0))
        t += .95
    big = silver(.12)
    big.at.update(x=570, y=760, o=0)
    s.add(Node(None, 620, 300, glow=[230, "#ffffff77"], o=0).to(a + .8, .6, o=1), big.to(a + .4, .1, o=1).to(a + .4, 1, OUT, x=620, y=300, s=1.3).swing("r", 5, 2.6))
    s.cam((0, 60, 50, 1.2), (a, 0, 50, 1.16), (s.D, -30, 40, 1.22))

    # so my son wants my throne
    s = f.shot(0, 2)
    s.add(*hall(560, night=True, **COURT), rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(960, 742, "#1f3f4a", s=1.2), candle(1260, 660, 1.1))
    a, b = s.at(1), s.at(2)
    ruler = s.add(hormozd(960, 696, flip=-1, s=1.2))
    man = s.add(noble(560, 826, 3, s=1.08))
    man.lean(.1, 12, .3).lean(b - 1.2, 0, .3)
    small = silver(.24)
    ruler.front.hand.add(small)
    ruler.front.hold(0, 84, -128, .01).hold(a, 104, -176, .4).shake(a + .3, b - .6, 14, .35).hold(b + .5, 80, -110, .5)
    small.to(b, .3, o=0)
    ruler.head.to(.2, .4, r=6).to(a, .4, r=-5)
    ruler.talk((.1, b - .4), (b + .9, s.D - .6))
    ruler.back.hold(a, -80, -140, .4).hold(b, -54, -72, .5)
    s.add(thought(620, 304, khosrow(0, 80, seated=True, s=.86, front=(56, -80), back=(-54, -70)), t=.4, s=.95).to(b - .4, .4, o=0))
    man.turn(b - 1, -1)
    man.walk(b - .8, 1.6, x=-60, pace=.36)
    dark = s.add(Person(80, 834, "#33304a", "#4a3a5a", "cap", "#241914", s=1.08, hatc="#1b1720", **STAND))
    dark.walk(b - .2, 1.3, x=715, pace=.3)
    dark.lean(b + 1.2, 9, .4)
    ruler.lean(b + .9, 14, .5)
    glass = ruler.front.hand.add(later(phial(), b + .8)).kids[-1]
    carry(ruler, glass, b + .8, 88, -100, .5)
    dark.front.hold(b + 1.2, 88, -128, .5)
    s.wash("#120f2a", (0, 0), (b - .4, 0), (b + 1, .36), (s.D, .42))
    s.cam((0, -40, 50, 1.2), (b, 0, 50, 1.24), (s.D, 40, 50, 1.42))

    # a warning in the night
    s = f.shot(1, 0, 1)
    s.add(*hall(560, night=True, a="#7a559c", b="#1f6f78", bg="#e9dfd0"), rug(800, 640, 1000, 200, "#1a3277", "#7c1f2c"), candle(1290, 700, 1.1))
    s.add(bed(960, 800, 500, "#7a559c"))
    boy = s.add(khosrow(860, 748, hat="diadem", seated=True, flip=-1, front=(40, -70), back=(-46, -60)))
    s.add(quilt(1050, 756, 330, 80, "#2b4fa0"))
    man = s.add(Person(60, 832, "#2f7a56", "#e6bf73", "turban", "#4a3626", s=1.1, hatc=RED, **STAND))
    man.walk(0, 1.2, x=560, pace=.28)
    man.front.hold(0, 84, -170, .3).hold(1.3, 88, -140, .4)
    man.back.hold(1.6, 74, -128, .4)
    man.lean(1.2, 12, .3)
    man.talk((1.1, s.D - .3))
    boy.head.at["r"] = 10
    boy.head.to(.7, .3, r=-5)
    boy.front.hold(1.8, 70, -82, .4)
    s.add(thought(560, 280, cup(-40, 40, 3), Node(phial().art, 44, 0, s=2.2, r=-60, size=2.6), t=1.4, s=.9))
    s.wash("#120f2a", (0, .3), (s.D, .2))
    s.cam((0, -60, 50, 1.2), (s.D, -40, 40, 1.34))

    # he vanished in the dark
    s = f.shot(1, 1, 2)
    s.add(sky("night"), twinkle(), moonlight(300, 180), night_land[0], Node(more.castle(-160, 690, 520, 400, "#1f6f78", "#7a559c", win=((-60, 520, 80, 130, ""), (200, 520, 80, 130, ""))), depth=.85, size=.9), night_land[1])
    boy = s.add(khosrow_rides(420, 848, s=.8, hat="diadem"))
    boy.gallop(0, s.D, x=1700, y=800, period=.46, s=.56)
    s.add(dustcloud(330, 850, 300, "#8fa3b577", 30).to(0, s.D, LINEAR, x=1560, y=800))
    boy.head.to(.6, .4, r=-8).to(1.6, .4, r=4)
    boy.to(s.D * .5, s.D * .4, o=0)
    s.wash("#070a1c", (0, .3), (s.D * .4, .34), (s.D, .72))
    s.cam((0, -60, 50, 1.2), (s.D, 90, 40, 1.24))

    # two uncles break out of prison
    s = f.shot(1, 2, 2.45)
    room, door = cell(True)
    s.add(*room)
    one, two = s.add(gostaham(500, 800)), s.add(bandui(700, 826))
    m = s.D * .42
    for i, p in enumerate((one, two)):
        p.front.hold(.1 + i * .3, 60, -210, .4).shake(.5, m - .3, 14, .3)
        p.talk((.2 + i * .7, .9 + i * .7))
        p.walk(m - .3, .7, x=(1010, 1110)[i], y=(716, 740)[i], pace=.2)
        p.front.hold(m - .3, 88, -140, .4)
        p.back.hold(m - .3, 70, -120, .4)
        p.lean(m + .2, 14, .2).lean(m + .7, 4, .3)
    door.to(m + .4, .08, r=3).to(m + .5, .08, r=-2).to(m + .75, .35, IN, sx=.08)
    s.add(flash(m + .75, .4, "#f9d38c"))
    s.add(sparks(1220, 580, 120, 160, 30, o=0).to(m + .7, .1, o=1).to(m + 1.2, .4, o=0))
    for i, p in enumerate((two, one)):
        p.walk(m + 1.2 + i * .3, .8, x=1262, y=612, s=.82, pace=.24)
        p.hide(m + 1.9 + i * .3, .2)
    s.wash("#14102a", (0, .24), (m + .7, .2), (s.D, .06))
    s.cam((0, 20, 60, 1.2), (s.D, 160, 40, 1.3))

    # to the palace
    s = f.shot(1, 2.45, 3)
    front, wings = palace("#1f6f78", "#c98f28")
    s.add(sky("night"), twinkle(), *night_land, front, *wings)
    m = s.D * .55
    for w in wings:
        w.to(m, .3, IN, sx=.14)
    s.wash("#120f2a", (0, .3), (s.D, .2))
    crowd = [s.add(soldier(-120 - (i // 2) * 105, 770 + (i % 2) * 40, i, s=.98)) for i in range(8)]
    lead = [s.add(gostaham(60, 812)), s.add(bandui(180, 838))]
    for i, p in enumerate((*crowd, *lead)):
        p.walk(0, m, x=p.at["x"] + 480, pace=.34)
        p.walk(m + .3, s.D - m, x=p.at["x"] + 700, pace=.3)
        if i % 3 == 0:
            light = p.front.hand.add(torch()).kids[-1]
            carry(p, light, 0, 54, -236, .01, 8)
        elif i < 8:
            p.front.hand.add(blade(165, 1))
        p.front.hold(0, 54, -236, .01).shake(.2, s.D, 12, .4 + i * .02)
        p.talk((.3 + i * .15, s.D - .4))
    s.cam((0, -130, 50, 1.2), (s.D, 0, 50, 1.2))

    # they take his crown, and it grows dark
    s = f.shot(1, 3)
    s.add(*hall(560, night=True, **COURT), rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(800, 742, "#1f3f4a", s=1.2))
    light = s.add(candle(1080, 760, 1.3))
    ruler, bare = s.add(hormozd(800, 696, s=1.2)), s.add(hormozd(800, 696, hat="none", s=1.2, o=0))
    men = [s.add(soldier(x, 806 + (i % 2) * 24, i, s=1.02, flip=1 if x < 800 else -1)) for i, x in enumerate((300, 440, 1180, 1320))]
    grab = s.add(soldier(500, 826, 4, s=1.06))
    grab.walk(0, .8, x=690, pace=.3)
    grab.front.hold(.6, 92, -232, .4)
    m = 1.3
    ruler.hide(m, .1)
    bare.show(m - .05, .1)
    for p in (ruler, bare):
        p.front.hold(.4, 74, -150, .4)
        p.back.hold(.4, -70, -146, .4)
    prize = s.add(later(Node(crown(0, 0, 1.4), 803, 446, size=1.7), m, .05))
    prize.to(m + .1, .7, x=690, y=520).to(m + .9, .7, IN, x=620, y=826, r=-150)
    grab.front.hold(m + .1, 40, -226, .7).hold(m + 1, 50, -110, .5)
    for i, p in enumerate(men):
        p.walk(0, .9, x=p.at["x"] + 60 * p.at["sx"], pace=.3)
        p.front.hold(.5, 60, -190, .4)
    bare.head.to(m + .6, .5, r=14)
    for part in light.kids:
        part.to(m + 1.1, .35, o=0)
    s.wash("#07060f", (0, .12), (m + .9, .14), (m + 1.9, .93), (s.D, .96))
    s.cam((0, 0, 50, 1.2), (s.D, 0, 40, 1.4))

    # no needle would have pricked your finger
    s = f.shot(2, 0, 3)
    room = [*hall(560, a="#7a559c", b="#8fb0cf", bg="#eee6da"), rug(860, 660, 900, 180, "#1f3f4a", "#7a559c")]
    s.add(*room)
    a, b = s.at(1), s.at(2)
    s.add(Node(P("M640 120H960L820 860H300Z", lg("#fff3b0", "#fff3b011"), "none", 0), o=.2, size=.4).to(b, 1.4, o=.55))
    s.add(bed(1000, 806, 420, "#1f3f4a"))
    old = s.add(hormozd(1010, 754, True, flip=-1, front=(44, -70), back=(-44, -62)))
    old.head.at["r"] = 8
    boy = s.add(khosrow(40, 832, hat="diadem"))
    boy.walk(0, 1.5, x=800, pace=.3)
    boy.front.hold(.9, 88, -140, .5)
    boy.hide(1.6, .15)
    low = s.add(later(khosrow(810, 826, hat="diadem", seated=True, front=(50, -80), back=(40, -72)), 1.6, .15))
    tears(low, 1.8, b)
    low.lean(1.8, 18, .6).lean(a, 9, .6)
    low.head.to(1.8, .6, r=10).to(a, .6, r=-4)
    low.front.hold(a, 92, -96, .6)
    low.back.hold(a + .2, 80, -84, .6)
    low.talk((a, b - .3))
    old.front.hold(a - .3, 96, -84, .7).hold(b, 108, -152, .9)
    old.head.to(b, .6, r=2)
    old.talk((b, s.D - .4))
    old.lean(b, 8, .7)
    s.add(thought(640, 280, Node(None, kids=[sun(0, 10, 1.1, 1).kids[0], Node(clip("M-130 -120H130V40H-130Z", sunny(0, 40, 62)) + P("M-120 40Q0 24 120 40V56H-120Z", "#9dc08c", INK, 1.6) + cypress(-86, 46, 90) + cypress(86, 46, 90), size=1.3)]), t=b + .5, s=1))
    s.cam((0, 60, 50, 1.16), (a, 60, 60, 1.28), (s.D, 0, 50, 1.3))

    # the crown
    s = f.shot(2, 3)
    s.add(*throne_room, rug(800, 620, 1000, 230, "#1a3277", "#7c1f2c"), seat(800, 742, "#8a2433", s=1.2))
    boy, ruler = s.add(khosrow(800, 696, hat="diadem", s=1.2, **SEATED)), s.add(khosrow(800, 696, s=1.2, o=0, **SEATED))
    m = s.D * .45
    prize = s.add(Node(crown(0, 0, 1.4), 803, 230, size=1.7, kids=[Node(None, glow=[130, "#fff0b0aa"])]))
    prize.to(.2, m - .2, y=446).to(m, .1, o=0)
    boy.hide(m, .1)
    ruler.show(m - .05, .1)
    ruler.front.hold(m + .5, 84, -128, .6)
    for i, (x, q) in enumerate(((330, 1), (470, 1), (1130, -1), (1270, -1))):
        p = s.add(noble(x, 808 + (i % 2) * 22, i, flip=q))
        p.lean(m + .3 + i * .1, 20, .6)
        p.head.to(m + .3 + i * .1, .6, r=10)
    s.cam((0, 0, 30, 1.18), (s.D, 0, 30, 1.32))

    # a great army at the river
    s = f.shot(3, 0, 1)
    s.add(sky("red"), drift(170, 1, 300, 12, c="#f3d9c4", c2="#a8562a"), *field_)
    for row in range(2):
        for i in range(7):
            k = s.add(rebel(700 + i * 175 + row * 70, 640 + row * 44, i + row, s=.36 + row * .06))
            k.front.hand.add(spear(200))
            k.step(0, s.D - .5, x=k.at["x"] - 330, period=.9)
    s.add(dragon_flag(1100, 716, 330, -1).to(0, s.D - .5, LINEAR, x=770), ensign(1330, 710, 300, "#7a559c", -1, "", 2).to(0, s.D - .5, LINEAR, x=1000))
    man = s.add(bahram_rides(1150, 738, s=.66))
    man.step(0, s.D - .5, x=700, period=.9)
    s.add(dustcloud(900, 730, 1300, n=40), water(756, 230, depth=1))
    s.cam((0, 90, 50, 1.16), (s.D, -60, 50, 1.26))

    # be my guest
    s = f.shot(3, 1, 4)
    a, b = s.at(1), s.at(2)
    s.add(sky("day"), drift(170, 1, 300, 12), *field_)
    s.add(ensign(250, 690, 290, RED, 1, "", 1), ensign(120, 700, 270, "#f0c25a", 1, "", 3), dragon_flag(1390, 700, 300, -1), ensign(1500, 690, 270, "#7a559c", -1, "", 2))
    s.add(water(772, 230, depth=1))
    boy = s.add(khosrow_rides(-140, 778, s=.8))
    man = s.add(bahram_rides(1120, 778, s=.8))
    s.nodes.append(s.nodes.pop(-3))
    boy.step(0, a - .3, x=480, period=.85)
    boy.head.talk((a, b - .3))
    boy.front.hold(a - .2, 118, -150, .5).hold(b + .8, 90, -56, .6)
    boy.back.hold(a, 60, -140, .5).hold(b + .6, 40, -50, .5)
    s.add(thought(560, 270, table(0, 78, .9), Node(scenes.fruit(0, 0), 14, 18, s=1.1, size=1.4), Node(scenes.ewer(0, 0), -52, 24, s=.9, size=1.4), t=a + .2, s=1).to(b - .2, .5, o=0))
    man.head.to(a, .5, r=6).to(b, .4, r=-5)
    man.head.talk((b, s.D - .3))
    loops = man.front.hand.add(later(coil(), b)).kids[-1]
    carry(man, loops, b, 80, -200, .5)
    man.front.shake(b + .7, s.D, 10, .4)
    boy.head.to(b + 1, .6, r=10)
    s.cam((0, -60, 30, 1.16), (a, 0, 30, 1.2), (s.D, 20, 20, 1.3))

    # a rope for the crown
    s = f.shot(3, 4)
    s.add(sky("dusk"), hills, meadow(640, "#dcd6ea", "#bcd3b4"), trees(("cypress", 760, 720, 250), ("blossom", 860, 730, 220)))
    s.add(ensign(150, 740, 320, RED, 1, "", 1), dragon_flag(1450, 740, 320, -1))
    a = s.at(1)
    boy = s.add(khosrow_rides(560, 836, s=.82))
    foe = s.add(rebel(1750, 838, 0, s=.78))
    foe.gallop(0, 1.3, x=1190, period=.46)
    ring_ = foe.front.hand.add(whirl()).kids[-1]
    carry(foe, ring_, 0, 70, -232, .01)
    c = 1.9
    ring_.to(c, .1, o=0)
    foe.front.hold(c - .1, 110, -190, .3)
    top = (566, 836 - .82 * 484)
    far = hand(foe, 110, -190)
    s.add(line((c, *far, far[0] - 40, far[1]), (c + .45, *far, *top), (a + .8, far[0] + 50, far[1], *top)).to(c, .05, o=1).to(a + 1, .05, o=0))
    foe.step(c + .5, a + .3 - c, x=1240, period=.9)
    foe.front.hold(c + .7, 70, -180, .6)
    boy.rider.to(c + .5, .4, r=9).to(a + 1, .4, r=0)
    boy.head.to(c + .5, .3, r=8).to(a + 1.1, .4, r=0)
    boy.front.hold(c + .6, 88, -190, .3).hold(a + 1.3, 104, -50, .5)
    noose_ = Node(double(cr([(-24, 0), (0, 9), (24, -2)])) + double(cr([(-24, 0), (0, -8), (24, -2)])), *top, size=1.5)
    s.add(later(noose_, c + .45, .05).to(a + 1, .6, IN, x=610, y=820, r=60))
    fallen = Node(double(cr([(0, 0), (60, 26), (130, 4), (210, 30), (290, 10)])), 720, 470, size=1.2)
    s.add(later(fallen, a + 1, .03).to(a + 1.02, .7, IN, x=760, y=800))
    s.nodes.insert(-5, uncle_rides(-250, 806, "gostaham", s=.76))
    aid = s.nodes[-6]
    steel = aid.front.hand.add(blade(165, 1.2)).kids[-1]
    carry(aid, steel, 0, 70, -230, .01, 10)
    aid.gallop(a - 1, 1.6, x=810, period=.44)
    carry(aid, steel, a + .75, 108, -170, .2, 100)
    s.add(flash(a + .95, .35, "#ffffff", .3))
    aid.head.talk((a - .6, a + .6))
    s.cam((0, 60, 40, 1.14), (c + .6, 20, 20, 1.2), (s.D, -40, 20, 1.36))

    # the attack in the night
    s = f.shot(4, 0, 1)
    s.add(sky("night"), twinkle(), moonlight(420, 190), *night_land)
    s.add(Node(more.tent(280, 740, 1, RED, "#f0c25a") + more.tent(620, 730, .9, "#c98f28", RED), depth=.95, size=1))
    s.wash("#120f2a", (0, .24), (s.D, .24))
    flee = [s.add(soldier(x, 780 + (i % 2) * 40, i, s=.92, flip=-1)) for i, x in enumerate((520, 640, 760, 880))]
    for i, p in enumerate(flee):
        p.head.to(.3, .3, r=-10)
        p.front.hold(.4, 40, -226, .3)
        p.back.hold(.4, -30, -220, .3)
        p.walk(.5 + i * .08, s.D - .4, x=p.at["x"] - 860, pace=.24)
    for i in range(5):
        k = s.add(rebel(1360 + i * 190, 780 + (i % 2) * 40, i, s=.56))
        carry(k, k.front.hand.add(torch() if i % 2 else blade(0, 1.1)).kids[-1], 0, 60, -190, .01, 8)
        k.gallop(0, s.D, x=k.at["x"] - 820, period=.46)
    man = s.add(bahram_rides(1330, 852, s=.8))
    man.front.hand.add(blade(165, 1.2))
    man.front.hold(0, 60, -236, .01)
    man.gallop(0, s.D, x=700, period=.46)
    s.add(dustcloud(1200, 850, 1200, "#8fa3b566", 50))
    s.cam((0, 40, 50, 1.16), (s.D, -20, 50, 1.22))

    # the bridge
    s = f.shot(4, 1, 3)
    back, banks, bridge = river_banks()
    a = s.at(1)
    s.add(*back, *bridge, banks)
    men = [uncle_rides(1080, DECK - 6, "gostaham", s=.46), uncle_rides(1230, DECK - 6, "bandui", s=.46)] + [knight(1380 + i * 125, DECK - 6 + (i % 2) * 5, i, s=.42) for i in range(8)]
    for i, k in enumerate(men):
        s.add(k)
        k.at["sx"] = -1
        k.gallop(0, a + .7, x=k.at["x"] - 1500 + (320 if i < 2 else 0), period=.44)
    boy = s.add(khosrow_rides(1640, DECK + 2, s=.58, flip=-1))
    boy.gallop(0, a - .1, x=440, period=.44)
    boy.to(a, .3, sx=1)
    drawn = boy.front.hand.add(later(bow(0, 0, 90, 1), a + .2)).kids[-1]
    boy.front.hold(a + .2, 140, -170, .3)
    shot_ = a + 1.5
    drawn.to(shot_, .05, o=0)
    man = s.add(bahram_rides(1980, DECK + 2, s=.6))
    man.gallop(a - .6, 1.7, x=1230, period=.44)
    s.add(arrow(shot_, 560, 560, 1130, 690, .32, stay=False, s=.9))
    buckle(man, shot_ + .32, .4)
    man.rider.to(shot_ + .4, .4, r=12)
    s.add(dustcloud(1190, DECK, 260, o=0).to(shot_ + .3, .3, o=1))
    s.cam((0, 90, 20, 1.2), (a, 0, 20, 1.16), (s.D, 30, 20, 1.24))

    # the bridge is pulled down
    s = f.shot(4, 3)
    s.add(*back)
    for i, piece in enumerate(bridge):
        t = .7 + i * .22
        s.add(Node(piece.art, piece.at["x"], DECK, size=1.1).to(t, .75, IN, y=DECK + 190, r=(-1) ** i * (24 + i * 7)).to(t + .55, .35, o=0))
    s.add(banks)
    down = s.add(bahram_rides(1330, DECK + 6, rider=False, s=.6))
    buckle(down, 0, .01)
    man = s.add(bahram(1160, DECK + 6, s=.84, flip=-1))
    disc = Node(C(0, 0, 44, "#2f7a56", INK, 2) + C(0, 0, 34, "none", GOLD, 3) + shamseh(0, 0, 15, 12), size=1.4)
    man.front.hand.add(disc)
    carry(man, disc, 0, 30, -250, .01)
    carry(man, disc, 1.7, 84, -104, .5)
    man.head.to(1.4, .5, r=8)
    man.back.hold(1.6, -56, -150, .5)
    boy = s.add(khosrow_rides(300, DECK + 2, s=.58))
    pull = [s.add(knight(150, DECK - 8, 1, s=.44)), s.add(bandui(420, DECK - 6, s=.76)), s.add(gostaham(490, DECK, s=.76))]
    for p in pull[1:]:
        p.front.hold(0, 86, -90, .2)
        p.back.hold(0, 74, -80, .2)
        p.lean(.1, 14, .4).lean(.7, -14, .3).lean(1.8, 0, .5)
    s.add(line((0, 505, 660, 600, 712), (.7, 480, 650, 600, 712), (1, 460, 655, 560, 760)).to(0, .05, o=1).to(1.1, .3, o=0))
    boy.front.hold(1.4, 90, -190, .5)
    s.add(Node(None, 800, 880, o=0, dust=dict(n=90, box=[-260, -30, 260, 10], vy=-160, sway=40, life=1, size=[3, 9], colors=["#dfeaf3", "#8fb8d6", "#ffffff"])).to(1.3, .3, o=1).to(3, .6, o=0))
    s.cam((0, 0, 40, 1.2), (s.D, 10, 30, 1.28))

    # where shall I go, father
    s = f.shot(5, 0, 4)
    s.add(*hall(560, night=True, a="#7a559c", b="#8fb0cf", bg="#e3d9d6"), rug(860, 660, 900, 180, "#1f3f4a", "#7a559c"), candle(1290, 700, 1.1), bed(1000, 806, 420, "#1f3f4a"))
    a, b, c = (s.at(i) for i in range(1, 4))
    old = s.add(hormozd(1010, 754, True, flip=-1, front=(44, -70), back=(-44, -62)))
    boy = s.add(khosrow(640, 826, seated=True, front=(60, -96), back=(-40, -66)))
    boy.talk((.1, b - .1))
    boy.back.hold(.2, 74, -88, .5)
    boy.head.at["r"] = -4
    old.talk((b, s.D - .2))
    old.front.hold(b - .1, 92, -140, .4).hold(c + 1.2, 80, -190, .7)
    old.back.hold(c + 1.2, -72, -186, .7)
    old.head.to(c + 1.2, .6, r=-9)
    city = Node(column(-84, 70, 140) + column(0, 70, 150) + column(84, 70, 140) + P("M-146 -76L0 -136L146 -76Z", "#f3e2c2", INK, 2) + rect(-140, 70, 280, 14, "#f3e2c2", INK, 1.6), size=1.1)
    s.add(thought(720, 300, city, t=b, s=.86))
    s.add(Node(None, 1010, 560, glow=[330, "#fff0b066"], o=0).to(c + 1, .8, o=1))
    s.cam((0, 0, 60, 1.2), (b, 20, 40, 1.26), (s.D, 20, 40, 1.3))

    # black dust on the road
    s = f.shot(5, 4, 5)
    s.add(sky("storm"), hills, meadow(620, *SAND, step=92))
    s.add(Node(None, 1000, 640, dust=dict(n=260, box=[-240, -60, 260, 20], vx=-20, vy=-50, sway=30, life=2.2, size=[5, 24], colors=["#2a1f2a44", "#3a2a3533"]), s=.5).to(0, s.D, x=930, y=680, s=1.25))
    host = Node(None, 1010, 634, s=.34, kids=[dragon_flag(-60, 0, 330, -1)] + [rebel(90 + i * 130, (i % 2) * 24, i, s=.5) for i in range(3)])
    s.add(host.to(0, s.D, x=900, y=720, s=1))
    for k in host.kids[1:]:
        k.gallop(0, s.D, period=.5)
    s.add(Node(None, 960, 700, dust=dict(n=170, box=[-240, -40, 360, 40], vx=-20, vy=-34, sway=24, life=1.8, size=[4, 22], colors=["#2a1f2a44", "#3a2a3533"]), s=.5).to(0, s.D, x=940, y=760, s=1.2))
    man = s.add(soldier(330, 730, 2, s=1.06))
    s.add(Node(rect(L, 690, 760, 460, "#e6cfa6", INK, 2) + merlons(L, 690, 750, "#1f6f78", 50) + rect(L, 712, 760, 34, "#1a3277", GOLD, 2) + vine(L + 8, 729, 510, 729, 12, GOLD, 60, "#e6c36a") + "".join(P(f"M{L + (r % 2) * 30 + q * 60} {746 + r * 34}h60v34", "none", "#b98f5a", 1.2) for r in range(9) for q in range(12)), size=1))
    man.front.hold(.5, 92, -200, .4)
    man.turn(s.D * .55, -1)
    man.talk((.6, s.D - .3))
    man.front.hold(s.D * .55, 60, -226, .4).shake(s.D * .55 + .4, s.D, 18, .3)
    s.cam((0, -40, 40, 1.16), (s.D, 0, 50, 1.22))

    # he kissed the ground
    s = f.shot(5, 5, 6)
    s.add(*hall(560, a="#7a559c", b="#8fb0cf", bg="#e3d9d6"), rug(860, 660, 900, 180, "#1f3f4a", "#7a559c"), bed(1000, 806, 420, "#1f3f4a"))
    old = s.add(hormozd(1010, 754, True, flip=-1, front=(60, -96), back=(-44, -62)))
    boy = s.add(khosrow(620, 826, seated=True, front=(76, -30), back=(60, -24)))
    boy.lean(.2, 40, .8)
    boy.head.to(.2, .8, r=16)
    old.front.hold(.9, 92, -130, .7)
    old.head.to(.6, .5, r=8)
    s.cam((0, 0, 60, 1.3), (s.D, -10, 70, 1.42))

    # like the wind
    s = f.shot(5, 6)
    s.add(sky("dusk"), drift(170, 1, 900, 30, -1), hills, meadow(640, *SAND, step=92))
    s.add(Node(None, 260, 690, dust=dict(n=220, box=[-240, -60, 260, 20], vx=-20, vy=-44, sway=28, life=2.2, size=[5, 22], colors=["#2a1f2a44", "#3a2a3533"])).to(0, s.D, LINEAR, x=530))
    s.add(dragon_flag(230, 730, 300).to(0, s.D, LINEAR, x=490))
    for i in range(3):
        k = s.add(rebel(330 - i * 130, 716 + (i % 2) * 20, i, s=.42, flip=1))
        k.front.hand.add(spear(180))
        k.gallop(0, s.D, x=k.at["x"] + 270, period=.5)
    mates = [s.add(uncle_rides(600, 800, "gostaham", s=.62)), s.add(uncle_rides(730, 838, "bandui", s=.66))]
    boy = s.add(khosrow_rides(890, 852, s=.8))
    for k in (*mates, boy):
        k.gallop(0, s.D, x=k.at["x"] + 330, period=.44)
    s.add(dustcloud(700, 850, 800, n=50).to(0, s.D, LINEAR, x=1000))
    m = s.D * .4
    boy.head.to(m, .25, sx=-1).to(m + 1.6, .25, sx=1)
    s.cam((0, -40, 40, 1.14), (s.D, 130, 50, 1.24))
    return f
