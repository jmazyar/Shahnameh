"""King Piruz, who rode past his grandfather's pillar."""
from cast import *
from sets import *
from stage import Film
from bahram_khaqan import pillar, poor, rides as bahram_rides
from darab import rain
from ferdowsi_son import desk, pen, poet
from luri import sack
from manuchehr import aim, later
from mazdak import bare_tree, cracked, qobad as king_qobad, store
from shirin import tears

RED, GREEN, BLUE, TEAL, YELLOW, PURPLE, ORANGE = "#c4382f", "#2f7a56", "#2b4fa0", "#1f6f78", "#f0c25a", "#7a559c", "#d9762b"
PLAIN = ("#ead9b0", "#cfd6a2")


def piruz(x, y, **k):
    return Person(x, y, PURPLE, None, "crown", "#241914", **{"motif": "#f6dc8b", "s": 1.16, "front": (34, -108), "back": (-28, -102), **k})


def piruz_rides(x, y, **k):
    """On the black horse of the painting."""
    return Horse(x, y, **{"s": .82, "col": "#26222d", "cloth": RED, "mane": "#0f0c14", "robe": PURPLE, "trousers": RED, "hat": "crown", "beard": "#241914", "motif": "#f6dc8b", **k})


def qobad(x, y, hat="diadem", **k):
    """Piruz's son, still young."""
    return king_qobad(x, y, **k) if hat == "crown" else Person(x, y, TEAL, "#c98f28", hat, None, **{"motif": "#f0d078", "s": 1.1, "front": (32, -108), "back": (-26, -104), **k})


def qobad_rides(x, y, **k):
    return Horse(x, y, **{"s": .74, "col": "#c98f5a", "cloth": BLUE, "mane": "#5a3620", "robe": TEAL, "trousers": "#c98f28", "hat": "diadem", "motif": "#f0d078", **k})


def leader(x, y, **k):
    """Khoshnavaz, the leader of the Turks."""
    return Person(x, y, "#14504f", None, "cap", "#241914", **{"hatc": RED, "sash": ORANGE, "motif": YELLOW, "s": 1.14, "front": (34, -108), "back": (-28, -102), **k})


def leader_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#8a5a3c", "cloth": YELLOW, "mane": "#3b2016", "robe": "#14504f", "trousers": ORANGE, "hat": "cap", "hatc": RED, "beard": "#241914", "motif": YELLOW, **k})


def sufaray(x, y, **k):
    """The hero from Iran."""
    return Person(x, y, RED, "#5d6a80", "helmet", "#8d8478", **{"s": 1.18, "motif": "#f0d078", "front": (34, -108), "back": (-28, -102), **k})


def sufaray_rides(x, y, **k):
    return Horse(x, y, **{"s": .84, "col": "#e0b56a", "cloth": BLUE, "mane": "#7a4a20", "robe": RED, "trousers": "#5d6a80", "hat": "helmet", "beard": "#8d8478", "motif": "#f0d078", **k})


def balash(x, y, hat="crown", **k):
    """Qobad's brother."""
    return Person(x, y, "#a8396b", YELLOW, hat, "#5a3620", **{"s": 1.12, "front": (32, -108), "back": (-26, -104), **k})


def envoy(x, y, **k):
    """The messenger of Khoshnavaz, a wise man."""
    return Person(x, y, "#fbf0dc", ORANGE, "cap", "#8d8478", **{"hatc": TEAL, "s": 1.08, "front": (32, -108), "back": (-26, -104), **k})


def turk_foot(x, y, n=0, **k):
    return Person(x, y, (ORANGE, "#8a5a3c", "#5d5580", GREEN)[n % 4], None, "cap", "#241914" if n % 2 else None, **{"hatc": (YELLOW, RED, TEAL, ORANGE)[n % 4], "s": 1.02, "front": (40, -120), **k})


def turk_rides(x, y, n=0, **k):
    return Horse(x, y, **{"s": .64, "col": ("#8a5a3c", "#2b2630", "#e9e2d6", "#c76a3a")[n % 4], "cloth": (RED, YELLOW, TEAL, BLUE)[n % 4], "mane": ("#3b2016", "#0f0c14", "#b9ada0", "#5a2416")[n % 4], "robe": (ORANGE, "#8a5a3c", "#5d5580", GREEN)[n % 4], "trousers": (TEAL, RED, YELLOW, PURPLE)[n % 4], "hat": "cap", "hatc": (YELLOW, RED, TEAL, ORANGE)[n % 4], "beard": "#241914" if n % 2 else None, "front": (98, -160), **k})


def mace():
    """The great golden mace of the painting."""
    return P("M-7 70V-110H7V70Z", "#c98f28", INK, 2) + "".join(P(f"M0 -190L{a} -150L0 -106Z", lg("#f6dc8b", "#c98f28"), INK, 1.6) for a in (-42, 42, -22, 22)) + P("M0 -192V-106", "none", "#7d5312", 2) + C(0, -196, 7, GOLD, INK, 1.4)


def treaty(s=1, light=True, pole=250):
    """The old treaty on the point of a spear, shining like the sun. The hand holds the pole at 0, 0."""
    o = P(cr([(-44, -50), (0, -56), (44, -48), (40, 0), (46, 52), (0, 46), (-44, 54), (-38, 0)], True), "#fff8e4", INK, 2) + "".join(P(f"M-28 {-32 + i * 12}q7 -6 14 0t14 0t14 0t12 0", "none", "#3b2016", 2.2) for i in range(5)) + C(0, 38, 7, RED, INK, 1.2)
    o += "".join(rect(-54, y - 6, 108, 12, GOLD, INK, 1.6) + C(-56, y, 7, RED, INK, 1.2) + C(56, y, 7, RED, INK, 1.2) for y in (-54, 54)) + P("M-9 -58L0 -104L9 -58Z", "#dfe7ee", INK, 1.6)
    a = Node(None, s=s)
    if pole:
        a.add(Node(P(f"M0 70V{60 - pole}", "none", INK, 9) + P(f"M0 70V{60 - pole}", "none", "#c98f28", 6), size=1.2))
    top = Node(None, 0, -pole)
    if light:
        rays = "".join(P(rib([(math.cos(q) * 72, math.sin(q) * 72), (math.cos(q) * r_, math.sin(q) * r_)], [6, 0], 4), GOLD, "none", 0) for q, r_ in ((i * math.pi / 12, 122 if i % 2 else 100) for i in range(24)))
        top.add(Node(None, glow=[190, "#fff3c0bb"]).swing("s", .07, 2), Node(rays, size=1.2).to(0, 60, LINEAR, r=300))
    return a.add(top.add(Node(o, size=1.4)))


def rainbow():
    colours = ("#c4382f", "#e8923a", "#f0d078", "#5f9a5a", "#4f7fc0", "#7a559c")
    return Node("".join(P(f"M{-560 + i * 20} 0A{560 - i * 20} {430 - i * 18} 0 0 1 {560 - i * 20} 0", "none", c, 20, .75) for i, c in enumerate(colours)), 800, 640, size=.7, depth=.35)


def rain_cloud(x, y, s=1):
    return Node("".join(G(cloud(0, 0, 1, 1, "#aab4cc", "#3d4f80"), f"translate({a} {b}) scale({z})") for a, b, z in ((-150, 0, 1.5), (130, 14, 1.4), (0, -46, 1.7), (0, 36, 1.5))), x, y, s=s, size=.9, depth=.4)


def irons(n=5):
    """A chain for the feet; its two rings lie at both ends."""
    o = "".join(P(f"M{-34 + i * 17} {8 * math.sin(math.pi * i / (n - 1)):.0f}m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", INK if q else "#aab6c4", 6 if q else 3) for q in (1, 0) for i in range(n))
    return o + "".join(rect(x, -14, 26, 13, "#8793a3", INK, 1.6) for x in (-62, 36))


def ditch(shut=True):
    """The plain cut open, with the ditch in it; .lid hides the hole until .crack(t)."""
    hole = "M600 640L650 880H1010L1060 640Z"
    soil = rect(L, 640, WIDE, 520, lg("#c9a26a", "#7a5334"), INK, 2) + "".join(P(cr([(L, y), (200, y + 10), (700, y - 8), (1200, y + 9), (L + WIDE, y)]), "none", "#a87a4a", 3) for y in (720, 780, 840)) + "".join(lump(L + (i * 263) % WIDE, 700 + (i * 71) % 180, 40, 22, ROCK[(1, 3)[i % 2]]) for i in range(30))
    soil += P(hole, lg("#3a2a30", "#150e1a"), INK, 3)
    grass = rect(L, 628, 840 + 0, 22, "#9db56a", INK, 1.6) + rect(1060, 628, WIDE + L - 1060, 22, "#9db56a", INK, 1.6) + "".join(tuft(x, 632, 1.1) for x in range(L, L + WIDE, 54) if not 590 < x < 1070)
    a = Node(soil + grass, size=.95)
    a.lid = []
    if shut:
        for i in range(6):
            x = 600 + i * 77
            bit = P(f"M{-2} -4H79L{74} 10H4Z", "#9db56a", INK, 1.5) + "".join(P(f"M{q} 8l26 6", "none", "#7a4a2a", 4) for q in (6, 34)) + tuft(20, 0, 1) + tuft(56, 0, 1)
            a.lid.append(Node(bit, x, 634, size=1.1))
        a.add(*a.lid)
    return a


def crack(d, t):
    """The cover of the ditch gives way."""
    for i, bit in enumerate(d.lid):
        bit.to(t + abs(i - 2.5) * .05, .8, IN, y=870 - (i % 3) * 12, x=bit.at["x"] + (2.5 - i) * 16, r=(i % 2 * 2 - 1) * (40 + i * 9))


def camp(s, kind="gold", seed=0):
    """The tents of the Iranians."""
    s.add(sky(kind), drift(160, 1, 300, 10), far_hills([ROCK[1], ROCK[3], ROCK[4]], 430, .35, 60 + seed), meadow(640, *PLAIN, step=90), Node(more.tent(120, 730, 1.1, RED, YELLOW) + more.tent(400, 690, .8, BLUE, "#e39f8f"), depth=.88, size=.9))


def film():
    f = Film("piruz", "#2f5a3a")
    palace = hall(560, a="#7a559c", b="#2f7a56", bg="#f6e7cc")
    brown, rosy, pale = far_hills([ROCK[1], ROCK[3]], 430, .35, 6), far_hills([ROCK[2], ROCK[0], ROCK[4]], 430, .35, 9), far_hills([ROCK[0], ROCK[2]], 430, .35, 14)

    # no rain
    s = f.shot(0, 0, 2)
    a = s.at(1)
    s.add(sky("gold"), sun(1180, 210, 1.5).swing("s", .05, 1.6), brown, cracked(630))
    s.add(bare_tree(210, 720, 420, depth=.9), bare_tree(1430, 700, 360, depth=.9))
    bed = P(cr([(300, 712), (560, 690), (800, 716), (1080, 694), (1320, 716), (1300, 752), (1060, 742), (800, 762), (540, 740), (310, 750)], True), "#b98f5f", INK, 1.8) + "".join(lump(360 + i * 96, 722 + (i % 2) * 24, 34, 18, ROCK[(1, 3, 4)[i % 3]]) for i in range(10))
    s.add(Node(bed, size=1), Node(P(cr([(-430, 0), (-200, -18), (0, 4), (240, -14), (440, 2), (240, 22), (0, 28), (-210, 14)], True), "#8fb0cf", "#4b5f74", 2), 810, 724, size=1).to(.4, a + .4, sx=.12, sy=.3).to(a + .9, 1, o=0))
    for i, (n, x, y) in enumerate(((1, -60, 822), (0, -190, 828), (3, -310, 836), (2, -430, 820))):
        p = s.add(poor(x, y, n))
        p.walk(0, a + .6, x=x + 880, pace=.66)
        p.lean(0, 7, .01)
        p.head.to(a + .6, .7, r=14)
        if i in (0, 1):
            p.front.hold(a + 1, *((60, -60), (24, -180))[i], .6)
    s.cam((0, -100, 50, 1.16), (s.D, -20, 80, 1.3))

    # open storehouses
    s = f.shot(0, 2, 3)
    s.add(sky("day"), sun(300, 170), brown, cracked(640), store(1060, 720, 1.1), store(560, 700, .8))
    for i, (x, y) in enumerate(((1250, 790), (1330, 800), (1290, 740), (1400, 750))):
        s.add(sack(x, y, 1.05))
    king_ = s.add(piruz(960, 826, flip=-1))
    king_.talk((.2, 2.4))
    king_.front.hold(.2, 60, -200, .5)
    crew = s.add(noble(1130, 822, 1, s=1.04, flip=-1))
    line = [s.add(poor(x, 826 + (i % 2) * 8, n)) for i, (n, x) in enumerate(((0, 790), (3, 690), (1, 580), (2, 460), (4, 380)))]
    for i, p in enumerate(line[:4]):
        t = 1 + i * 1.1
        load = later(sack(16, -84, .62 if p.at["s"] > .9 else .8), t + .5, .1)
        p.hold.kids.insert(3, load)
        fly = s.add(later(sack(890, 726, .66), t, .1))
        fly.to(t + .1, .4, x=p.at["x"] + 40, y=740).to(t + .5, .1, o=0)
        king_.front.hold(t, 100, -120, .3).hold(t + .5, 60, -116, .3)
        p.front.hold(t, 70, -120, .4).hold(t + .5, 50, -92, .4)
        p.back.hold(t + .5, 20, -92, .4)
        p.nod(t + .8, 12, .3)
    crew.front.hold(1, 70, -120, .4).shake(1.4, s.D, 14, .8)
    s.cam((0, 60, 50, 1.16), (s.D, -20, 70, 1.26))

    # with lifted hands
    s = f.shot(0, 3, 4)
    s.add(sky("dusk"), far_hills([ROCK[1], ROCK[0]], 430, .35, 7), cracked(620))
    folk = [(0, 180, 720, .8), (2, 340, 712, .8), (1, 1230, 716, .8), (0, 1390, 722, .8), (2, 300, 822, 1), (3, 440, 830, 1), (0, 560, 826, 1), (1, 1030, 824, 1), (4, 1150, 832, 1), (2, 1280, 822, 1)]
    for i, (n, x, y, z) in enumerate(folk):
        p = s.add(poor(x, y, n, flip=1 if x < 800 else -1, seated=i in (5, 7)))
        p.at["s"] *= z
        out, up = (18, 34) if p.seated else (0, 0)
        p.front.hold(.3 + i * .09, 52 + out, -218 + up, .8).shake(1.4, s.D, 5, 1.4)
        p.back.hold(.3 + i * .09, 34 + out, -214 + up, .8)
        p.head.to(.4 + i * .09, .6, r=-9)
    king_ = s.add(piruz(790, 834, seated=True, s=1.24))
    king_.front.hold(.5, 54, -166, .8)
    king_.back.hold(.5, 38, -162, .8)
    king_.head.to(.6, .6, r=-9)
    king_.head.shut(1.4)
    king_.talk((1, s.D - .3))
    s.cam((0, 0, 60, 1.16), (s.D, 0, 80, 1.3))

    # rain like pearls
    s = f.shot(0, 4)
    m = 2.4
    s.add(sky("day"), Node(rect(L, T, WIDE, HIGH, lg("#5f6f94", "#a9b3c4")), depth=.15, size=.3).to(m + 2, 1.6, o=0))
    s.add(rainbow().to(0, .01, o=0).to(m + 2, 1.4, o=.9), far_hills([ROCK[4], ROCK[3]], 440, .35, 8))
    s.add(cracked(630), Node(None, o=0, kids=[meadow(630)]).to(m + .8, 2, o=1))
    s.add(Node(None, 0, 0, o=0, kids=[Node(blossom(210, 740, 380, seed=5) + cypress(1440, 740, 360), size=1)]).to(m + 1.6, 1.2, o=1))
    s.add(rain_cloud(-500, 210).to(0, m, OUT, x=560), rain_cloud(1900, 190, .9).to(.3, m, OUT, x=1130))
    for i, (n, x) in enumerate(((1, 330), (0, 470), (3, 590), (4, 930), (2, 1040), (0, 1190))):
        p = s.add(poor(x, 822 + (i % 2) * 14, n, flip=1 if x < 800 else -1))
        p.head.to(.4 + i * .1, .5, r=-10)
        p.front.hold(m - .4 + i * .1, 54, -224, .5).shake(m + .4, s.D, 14, .8)
        p.back.hold(m - .4 + i * .1, -48, -216, .5).shake(m + .4, s.D, 14, .8)
        p.hold.swing("y", -10, .55, i * .2, m + .6, s.D)
    king_ = s.add(piruz(770, 832, s=1.18))
    king_.head.to(.5, .5, r=-10)
    king_.front.hold(m, 70, -186, .6)
    king_.back.hold(m, -60, -176, .6)
    s.add(rain(300, o=0).to(m - .2, .5, o=1).to(m + 2.8, 1, o=0))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 30, 1.18))

    # but Piruz wants war
    s = f.shot(1, 0, 1)
    s.add(*palace, rug(), seat(800, 746, "#2b4fa0", s=1.24))
    club = Node(mace(), 0, 0, size=1.4)
    sat, king_ = s.add(piruz(800, 699, s=1.2, seated=True, front=(56, -80)), later(piruz(800, 786, s=1.22), .9, .15))
    sat.hide(.95, .15)
    king_.front.hand.add(club)
    king_.front.hold(0, 70, -110, .01).hold(1.1, 62, -196, .5)
    aim(king_.front, club, .01, 20, .01)
    aim(king_.front, club, 1.1, 8, .5)
    king_.talk((1, s.D))
    for i, x in enumerate((320, 470, 1130, 1280)):
        g = s.add(soldier(x, 816 + (i % 2) * 20, i, s=1.06, flip=1 if x < 800 else -1))
        g.front.hand.add(spear(220))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
        g.front.hold(1.5 + i * .08, 56, -200, .3)
        aim(g.front, g.front.hand.kids[-1], 1.5 + i * .08, 0, .3)
    s.cam((0, 0, 40, 1.14), (s.D, 0, 40, 1.26))

    # the pillar of Bahram Gur
    s = f.shot(1, 1, 3)
    a = s.at(1)
    s.add(sky("dawn"), drift(160, 1, 300, 10), rosy, water(560, 150, depth=.8), meadow(676, *PLAIN, step=90, depth=.95))
    s.add(extra(pillar(330), 1080, 812, 1.12))
    then = Node(None, o=0)
    old = bahram_rides(330, 836, False, s=.76)
    turk_ = turk_rides(790, 832, 3, s=.7, flip=-1)
    s.add(then.add(Node(None, 560, 640, glow=[430, "#fff0b0aa"]), old, turk_).to(a, 1, o=1))
    paper = Node(more.scroll(0, 0), 0, 0, s=.8, size=1.3)
    old.front.hand.add(paper)
    old.front.hold(0, 112, -160, .01)
    aim(old.front, paper, .01, 0, .01)
    turk_.front.hold(a + 1.2, 96, -220, .6).hold(a + 2.8, 92, -150, .6)
    turk_.head.to(a + 3, .5, r=10)
    old.head.talk((a + 1, a + 3.4))
    old.back.hold(a + 1.4, 60, -230, .6)
    s.cam((0, 180, 0, 1.24), (a, 160, 0, 1.24), (a + 1.6, 30, 30, 1.12), (s.D, 0, 30, 1.16))

    # past the pillar and over the river
    s = f.shot(1, 3)
    s.add(sky("day"), sun(300, 170), rosy, meadow(560, "#f0dcc0", "#e3d3a8", depth=.7), water(640, 330, "#8fb0cf", "#5d7da3", depth=1))
    s.add(Node(P(cr([(L, 640), (200, 634), (520, 650), (590, 720), (560, 800), (640, 910), (L, 1000)], True), lg(*PLAIN), INK, 2) + field(L, 690, 480, 880, 80, .9), size=1))
    s.add(extra(pillar(300), 330, 730, .95))
    for i in range(4):
        r = s.add(knight(-300 - i * 190, 776 + (i % 2) * 26, i, s=.6))
        r.front.hand.add(spear(220))
        r.step(0, s.D, x=560 - i * 190, period=.75)
    son = s.add(qobad_rides(-110, 800))
    son.step(0, s.D, x=760, period=.8)
    king_ = s.add(piruz_rides(90, 836))
    club = Node(mace(), 0, 0, size=1.4)
    king_.front.hand.add(club)
    king_.front.hold(0, 92, -176, .01).hold(1.6, 116, -196, .5)
    aim(king_.front, club, .01, -10, .01)
    aim(king_.front, club, 1.6, 40, .5)
    king_.step(0, s.D, x=1050, period=.8)
    s.add(Node(None, 900, 846, dust=dict(n=60, box=[-330, -10, 330, 10], vy=-60, sway=26, life=.7, size=[3, 9], colors=["#eef5fb", "#ffffff"]), o=0).to(1.8, .5, o=1))
    s.cam((0, -130, 50, 1.14), (s.D, 90, 60, 1.18))

    # the treaty shines like the sun
    s = f.shot(2, 0, 1)
    s.add(sky("dawn"), drift(150, 1, 200, 10), ridge([(-240, 460), (300, 410), (700, 470), (1200, 400), (1860, 440)], .4, 320, 112, [ROCK[0], ROCK[2], ROCK[4]], 4), meadow(600, *PLAIN, step=90))
    sage_ = s.add(envoy(230, 826))
    for i in range(5):
        r = s.add(turk_rides(1000 + i * 190, 726 + (i % 2) * 20, i, s=.54, flip=-1))
        r.front.hand.add(extra(more.banner(0, 0, 250, (ORANGE, RED, YELLOW)[i % 3]), 0, 60) if i % 2 else spear(220))
        r.step(1.8, s.D - 1.8, x=700 + i * 190, period=.9)
    lord = s.add(leader_rides(1060, 842, flip=-1))
    sign = treaty(1.05, pole=230)
    lord.front.hand.add(sign)
    lord.front.hold(0, 92, -130, .01).hold(.6, 86, -196, 1)
    aim(lord.front, sign, .01, 66, .01)
    aim(lord.front, sign, .6, 6, 1)
    lord.step(1.8, s.D - 1.8, x=640, period=1)
    lord.head.to(1.2, .6, r=-7)
    sage_.front.hold(1.2, 36, -190, .6)
    sage_.head.to(1.2, .6, r=-8)
    s.cam((0, 160, 20, 1.16), (s.D, -90, -10, 1.12))

    # not even your shadow
    s = f.shot(2, 1)
    a = s.at(1)
    camp(s, "gold", 1)
    king_ = s.add(piruz(1010, 828, flip=-1, s=1.22))
    s.add(qobad(1190, 822, flip=-1), soldier(1330, 812, 2, s=1.04, flip=-1))
    man = s.add(envoy(560, 828, front=(70, -150)))
    man.front.hand.add(Node(more.scroll(0, 0), 0, 0, s=.8, size=1.3))
    aim(man.front, man.front.hand.kids[-1], .01, 0, .01)
    man.lean(.1, 13, .4).lean(1, 0, .4)
    man.talk((.4, a - .2))
    man.back.hold(.6, 40, -200, .5)
    face_ = Node(None, kids=[Node(extra(pillar(200, 90)).art, 70, 96, s=.62, size=1.2), Node(portrait("crown", s=.95).art, -76, -6, s=.95, size=1.3)])
    s.add(thought(740, 300, face_, t=.3, s=.86).to(a - .1, .5, o=0))
    shade = P(cr([(-120, 4), (-60, -12), (40, -10), (130, 0), (60, 14), (-60, 16)], True), "#1b1020", "none", 0, .45)
    s.nodes.insert(-2, Node(shade, 480, 836, size=1))
    king_.lean(a, 8, .3)
    king_.front.hold(a, 100, -170, .3).hold(a + 1, 90, -50, .4).hold(a + 2, 110, -160, .4)
    king_.head.to(a, .3, r=6)
    king_.talk((a, s.D - .5))
    man.back.hold(a, -26, -104, .4)
    man.lean(a + .1, -9, .3)
    man.front.hold(a + 1.4, 34, -108, .6)
    aim(man.front, man.front.hand.kids[-1], a + 1.4, 40, .6)
    man.turn(s.D - 1.5, -1)
    man.walk(s.D - 1.4, 1.6, x=330, pace=.4)
    s.cam((0, -10, 60, 1.18), (a, 60, 70, 1.24), (s.D, 60, 80, 1.42))

    # a ditch, and well covered
    s = f.shot(3, 0, 1)
    s.add(sky("night"), twinkle(), moonlight(1280, 170), ridge([(-240, 430), (300, 370), (700, 440), (1200, 360), (1860, 410)], .4, 300, 112, more.NIGHT, 4))
    trap = ditch()
    s.add(trap)
    for i, bit in enumerate(trap.lid):
        bit.at["o"] = 0
        bit.at["y"] = 560
        bit.to(3 + i * .22, .1, o=1).to(3 + i * .22, .4, IN, y=634)
    spade = P("M0 60V-60", "none", INK, 8) + P("M0 60V-60", "none", "#a8743f", 5) + P("M-15 56H15L12 88Q0 104 -12 88Z", "#8793a3", INK, 1.6)
    for i, x in enumerate((720, 850, 970)):
        d = s.add(turk_foot(x, 872, i, s=.86, flip=(-1) ** i))
        d.front.hand.add(extra(spade, r=-20))
        d.front.hold(0, 60, -80, .01).shake(0, 2.4, 34, .8)
        d.hold.swing("r", 9, .8, i * .3, 0, 2.4)
        d.to(2.4, .7, y=640, x=(510, 400, 1110)[i])
    s.add(Node(None, 830, 800, dust=dict(n=26, box=[-170, 0, 170, 20], vx=50, vy=-190, sway=30, life=.8, size=[4, 11], colors=["#8a5a3c", "#6a4530"])).to(2.2, .3, o=0))
    lord = s.add(leader(1290, 634, flip=-1))
    lord.front.hold(.3, 96, -120, .5).hold(3, 90, -180, .5).hold(4.4, 26, -146, .6)
    lord.back.hold(4.4, 8, -140, .6)
    lord.head.to(4.4, .6, r=-8)
    s.cam((0, 60, 100, 1.14), (s.D, 40, 90, 1.24))

    # he turns his horse
    s = f.shot(3, 1, 3)
    a = s.at(1)
    s.add(sky("storm"), pale, meadow(620, "#ddd0a0", "#b5a878", step=90))
    for i in range(4):
        r = s.add(turk_rides(1020 + i * 150, 716 + (i % 2) * 22, i, s=.52, flip=-1))
        r.front.hand.add(spear(220))
        r.gallop(0, a - .6, x=850 + i * 140)
        r.to(a - .7 + i * .06, .25, sx=1)
        r.gallop(a - .4 + i * .06, 2.6, x=2000 + i * 100)
    for i in range(5):
        r = s.add(knight(-260 - i * 160, 736 + (i % 2) * 24, i, s=.56))
        r.front.hand.add(spear(220))
        r.gallop(0, a - .3, x=330 - i * 150)
        r.gallop(a + .5, s.D - a - .5, x=1050 - i * 190)
    lord = s.add(leader_rides(1240, 828, flip=-1))
    lord.gallop(0, a - 1, x=960)
    lord.front.hold(.4, 120, -190, .4).hold(a - .6, 96, -110, .4)
    lord.to(a - .8, .3, sx=1)
    lord.gallop(a - .4, 2.6, x=1960)
    lord.back.hold(a - .2, -40, -170, .4)
    king_ = s.add(piruz_rides(-140, 848))
    club = Node(mace(), 0, 0, size=1.4)
    king_.front.hand.add(club)
    king_.front.hold(0, 90, -170, .01).hold(a - .2, 76, -238, .4)
    aim(king_.front, club, .01, 10, .01)
    aim(king_.front, club, a - .2, 24, .4)
    king_.gallop(0, a - .8, x=430, ease=OUT)
    king_.gallop(a - .1, s.D - a + .1, x=1240)
    king_.head.talk((a - .4, a + 1.6))
    s.add(dustcloud(700, 800, 1300, n=44))
    s.cam((0, 0, 50, 1.1), (a, 0, 60, 1.16), (s.D, 170, 60, 1.2))

    # the ground breaks
    s = f.shot(3, 3, 4)
    s.add(sky("storm"), ridge([(-240, 430), (300, 370), (700, 440), (1200, 360), (1860, 410)], .4, 300, 112, [ROCK[0], ROCK[2]], 4))
    trap = ditch()
    s.add(trap)
    crack(trap, 1.05)
    lord = s.add(leader_rides(1300, 632, s=.62))
    lord.gallop(0, 1.1, x=1420, ease=OUT)
    lord.to(1.4, .3, sx=-1)
    king_ = s.add(piruz_rides(80, 632, s=.7))
    club = Node(mace(), 0, 0, size=1.4)
    king_.front.hand.add(club)
    king_.front.hold(0, 76, -238, .01)
    aim(king_.front, club, .01, 24, .01)
    king_.gallop(0, 1.1, x=790)
    king_.to(1.1, .75, IN, y=860, x=860, r=24)
    king_.front.hold(1.1, 60, -250, .2)
    s.add(Node(None, 830, 700, o=0, dust=dict(n=70, box=[-220, -40, 220, 60], vy=-120, sway=70, life=1.5, size=[8, 30], colors=["#c9a26a99", "#e8cfaeaa", "#a8855a88"])).to(1.2, .1, o=1).to(3, 1, o=0))
    s.wash("#120a18", (0, 0), (1.5, 0), (2, .86), (2.7, .86), (3.7, .3), (s.D, .3))
    king_.hide(2.05, .2)
    s.add(later(Node(crown(0, 0, 1.6), 600, 610, r=14, size=2), 2.1, .2).to(2.2, .2, y=622))
    lord.front.hold(3.2, 26, -140, .6)
    lord.head.to(3.2, .6, r=14)
    s.camera = Node(x=20, y=80, s=1.14).to(1.1, 2.4, x=-20, y=90, s=1.3).swing("x", 12, .15, 0, 1.15, 1.9).swing("y", 9, .19, 0, 1.15, 1.9)

    # irons for Qobad
    s = f.shot(3, 4)
    s.add(sky("dusk"), pale, meadow(640, "#cdbf98", "#a39a78", step=100), Node(more.tent(1330, 730, 1.1, TEAL, ORANGE), depth=.9, size=.9))
    lad = s.add(qobad(760, 822, s=1.18, front=(24, -92), back=(-16, -92)))
    lad.head.to(.2, .6, r=14)
    smith_ = s.add(turk_foot(600, 836, 1, seated=True, s=1.08, front=(90, -20), back=(70, -24)))
    smith_.lean(.2, 14, .4)
    smith_.front.shake(.6, 2, 12, .4)
    s.add(later(Node(irons(), 764, 834, size=1.5), 1, .2))
    for i, x in enumerate((960, 1080)):
        g = s.add(turk_foot(x, 814 + i * 12, i * 2, s=1.04, flip=-1))
        g.front.hand.add(spear(230))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
    tears(lad, 1.6, s.D)
    s.cam((0, 0, 60, 1.24), (s.D, -10, 100, 1.56))

    # Sufaray comes from Iran
    s = f.shot(4, 0, 1)
    m = 2.8
    s.add(sky("red"), ridge([(-240, 500), (300, 470), (700, 480), (1040, 360), (1400, 330), (1860, 380)], .5, 420, 116, [ROCK[1], ROCK[3]], 5), Node(more.castle(1210, 440, 330, 170, more.TE, more.OR), depth=.55, size=.9), meadow(620, "#d9b98a", "#a98a5f", step=100))
    for i in range(5):
        r = s.add(turk_rides(880 + i * 150, 716 + (i % 2) * 26, i, s=.56, flip=-1))
        r.front.hand.add(blade(165, .9))
        r.front.hold(0, 80, -220, .01).shake(0, m, 16, .5)
        r.gallop(0, m - .4, x=700 + i * 150)
        r.to(m - .3 + i * .07, .25, sx=1)
        r.gallop(m + i * .07, s.D - m, x=1900 + i * 90)
    for i in range(6):
        r = s.add(knight(-60 - i * 170, 736 + (i % 3) * 22, i, s=.6))
        r.front.hand.add(extra(more.banner(0, 0, 250, (RED, BLUE)[i % 2 == 0]), 0, 60) if i % 3 == 1 else spear(220))
        r.gallop(0, s.D, x=900 - i * 170, period=.5 + i * .02)
    hero = s.add(sufaray_rides(-100, 848))
    sword = blade(170, 1.05)
    hero.front.hand.add(sword)
    hero.front.hold(0, 76, -240, .01).shake(.6, s.D, 14, .7)
    hero.gallop(0, m, x=560, ease=OUT)
    hero.gallop(m, s.D - m, x=940)
    for i in range(8):
        s.add(arrow(.4 + i * .28, -60 + i * 40, 330, 760 + i * 70, 560 + (i * 37) % 120, .6, stay=False, drop=16))
    s.add(dustcloud(700, 800, 1400, n=40))
    s.cam((0, -60, 50, 1.1), (s.D, 110, 20, 1.18))

    # a messenger from the fortress
    s = f.shot(4, 1, 5)
    a = s.at(1)
    s.add(sky("day"), drift(150, 1, 800, 10), Node(more.castle(960, 600, 460, 300, more.TE, more.OR, win=((1000, 510, 70, 100, ""), (1310, 510, 70, 100, ""))), depth=.8, size=.9), meadow(610, *PLAIN, step=90))
    rider_ = s.add(Horse(1190, 650, .34, -1, "#e9e2d6", ORANGE, "#b9ada0", robe="#fbf0dc", trousers=ORANGE, hat="cap", hatc=TEAL, beard="#8d8478"))
    rider_.step(.2, a + .4, x=860, y=806, period=.7, s=.7)
    rider_.hide(a + .5, .2)
    man = s.add(later(envoy(880, 826, flip=-1, s=1.14), a + .5, .2))
    hero = s.add(sufaray(480, 828))
    for i, x in enumerate((180, 310)):
        g = s.add(soldier(x, 812 + i * 14, i * 2 + 1, s=1.04))
        g.front.hand.add(spear(230))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
    man.lean(a + .7, 13, .4).lean(a + 1.4, 0, .4)
    man.talk((a + .8, s.D - .3))
    man.front.hold(a + 1, 24, -140, .5).hold(s.at(2), 90, -150, .5).hold(s.at(2) + 1.4, 50, -200, .6).hold(s.at(3), 100, -130, .5).hold(s.at(3) + 1.2, 80, -170, .5)
    man.back.hold(s.at(3), -60, -130, .5)
    ring = P("M0 -56A56 56 0 1 1 -54 16", "none", INK, 13) + P("M0 -56A56 56 0 1 1 -54 16", "none", RED, 8) + P("M-78 20L-52 -10L-34 26Z", RED, INK, 1.6)
    s.add(later(Node(None, 690, 330, kids=[Node(None, glow=[150, "#fff0b066"]), Node(ring, size=1.5).to(0, 60, LINEAR, r=5400)]), s.at(2), .5).to(s.at(3) - .2, .4, o=0))
    free = Node(None, kids=[Node(irons(), 0, 0, size=1.5, s=1.1), Node(P("M-60 -34L60 40M60 -34L-60 40", "none", INK, 11) + P("M-60 -34L60 40M60 -34L-60 40", "none", GOLD, 6), size=1.4)])
    s.add(thought(690, 270, free, t=s.at(3), s=.9))
    hero.head.to(s.at(2), .5, r=8)
    hero.front.hold(s.at(2), 22, -142, .6)
    s.cam((0, 160, -20, 1.16), (a + .6, 0, 40, 1.16), (s.D, -40, 60, 1.3))

    # let us make peace
    s = f.shot(4, 5)
    a, b = s.at(1), s.at(2)
    camp(s, "dawn", 2)
    ranks = [s.add(soldier(x, y, i, s=z, flip=-1)) for i, (x, y, z) in enumerate(((1060, 730, .8), (1180, 734, .8), (1300, 730, .8), (1420, 736, .8), (1120, 822, 1.04), (1260, 828, 1.04), (1400, 822, 1.04)))]
    for i, g in enumerate(ranks):
        g.front.hand.add(spear(220))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
        g.head.to(a + .5 + i * .1, .5, r=9)
        g.front.hold(b + .7 + i * .08, 56, -200, .3)
        aim(g.front, g.front.hand.kids[-1], b + .7 + i * .08, 0, .3)
    hero = s.add(sufaray(760, 828, s=1.22))
    man = s.add(envoy(480, 826))
    hero.head.swing("r", 5, 2.2, 0, .3, a)
    hero.front.hold(.3, 70, -140, .5).hold(a + .2, 60, -150, .5).hold(a + 2.4, 24, -140, .5)
    hero.talk((a, b - .3), (b, s.D - .6))
    child_ = qobad(0, 96, s=.7)
    child_.head.at["r"] = 13
    s.add(thought(960, 285, child_, Node(irons(), 0, 100, s=.8, size=1.5), t=a, s=.8).to(b - .2, .6, o=0))
    hero.turn(b - .2, -1)
    hero.front.hold(b, 104, -124, .5)
    man.front.hold(b + .2, 104, -120, .5)
    man.walk(b - .4, .7, x=560, pace=.35)
    s.add(Node(None, 660, 690, glow=[190, "#fff0b099"], o=0).to(b + .5, .5, o=1))
    man.nod(b + 1)
    s.cam((0, 160, 60, 1.18), (a, 60, 60, 1.2), (s.D, -90, 80, 1.42))

    # the chains fall
    s = f.shot(5, 0, 2)
    a = s.at(1)
    camp(s, "day", 3)
    lad = s.add(qobad(1080, 826, flip=-1, s=1.18, front=(24, -92), back=(-16, -92)))
    iron = irons()
    s.add(Node(iron, 1078, 836, size=1.5).to(1.1, .5, IN, x=1010, y=846, r=14).to(1.7, .4, o=.9))
    good = s.add(leader(1270, 826, flip=-1))
    good.front.hold(.3, 90, -70, .5).hold(1.2, 80, -150, .5)
    good.lean(.3, 16, .4).lean(1.2, 0, .5)
    lad.front.hold(1.4, 50, -190, .5).hold(a + 1.4, 90, -140, .5)
    lad.back.hold(1.4, -50, -180, .5).hold(a + 1.4, -40, -100, .5)
    lad.walk(2, s.D - 2, x=890, pace=.55)
    for i, x in enumerate((300, 430, 560, 690)):
        p = s.add((soldier if i % 2 else noble)(x - 560, 812 + (i % 3) * 12, i, s=1.03))
        p.walk(a - 1.2 + i * .08, 1.7, x=x - 40, pace=.3)
        p.front.hold(a + .6 + i * .08, 54, -228, .4).shake(a + 1.1, s.D, 16, .7)
        p.back.hold(a + .6 + i * .08, -46, -224, .4).shake(a + 1.1, s.D, 16, .7)
        p.hold.swing("y", -10, .5, i * .2, a + 1, s.D)
    s.cam((0, 200, 90, 1.36), (a - .4, 160, 80, 1.32), (s.D, -60, 60, 1.18))

    # his brother's arms, and the crown
    s = f.shot(5, 2, 3)
    m = s.D * .5
    s.add(*palace, rug(), seat(800, 746, "#1f6f78", s=1.24))
    for i, x in enumerate((230, 360, 1240, 1380)):
        p = s.add(noble(x, 806 + (i % 2) * 22, i, s=1.02, flip=1 if x < 800 else -1))
        p.front.hold(.4 + i * .1, 50, -190, .5).hold(m, 32, -108, .5)
        p.lean(s.D - 1.5 + i * .08, 16, .6)
    host, guest_ = s.add(balash(1010, 826, flip=-1), qobad(260, 828, s=1.14))
    guest_.walk(0, 1.4, x=590, pace=.36)
    host.walk(.2, 1.2, x=700, pace=.36)
    for p in (host, guest_):
        p.front.hold(1, 92, -146, .4)
        p.back.hold(1, 72, -150, .4)
        p.lean(1.5, 7, .4).lean(m - .7, 0, .5)
        p.front.hold(m - .6, 34, -108, .5)
        p.back.hold(m - .6, -26, -104, .5)
    guest_.walk(1.4, .4, x=622, pace=.36)
    s.add(Node(None, 660, 640, glow=[280, "#fff0b088"], o=0).to(1.5, .6, o=1).to(m - .6, .6, o=0))
    for p in (host, guest_):
        p.hide(m, .4)
    brother = later(balash(1000, 826, "diadem", flip=-1), m, .4)
    ruler = later(qobad(800, 699, "crown", s=1.2, seated=True, front=(56, -80), back=(-54, -72)), m, .4)
    s.add(ruler, brother)
    brother.front.hold(m + .5, 80, -150, .5)
    brother.lean(m + 1.4, 15, .6)
    ruler.front.hold(m + 1.2, 90, -140, .6)
    s.wash("#1a1440", (0, 0), (m - .5, 0), (m, .7), (m + .8, 0), (s.D, 0))
    s.add(petals(800, 200, 1500, 30, o=0).to(m + .6, .6, o=1))
    s.cam((0, -100, 60, 1.26), (m, -60, 60, 1.26), (s.D, 0, 50, 1.3))

    # take honesty with you
    s = f.shot(5, 3)
    a = s.at(1)
    s.add(sky("dusk"), twinkle(o=0).to(a, 1.5, o=1), sun(1200, 250, 1.1).to(0, s.D, LINEAR, y=430), rosy, water(560, 130, "#9fb0d8", "#6a7bb0", depth=.8), meadow(660, "#d8d0a8", "#a9b58a", step=90), extra(pillar(300), 1300, 760, .9, depth=.95))
    walker_ = s.add(poor(1010, 742, 1, s=.62))
    walker_.front.hand.add(extra(P("M0 -20V120", "none", INK, 7) + P("M0 -20V120", "none", "#a8743f", 4)))
    walker_.walk(0, s.D, x=1560, y=720, pace=.7)
    s.add(Node(None, 930, 640, glow=[150, "#fff0b0aa"]).to(0, s.D, LINEAR, x=1530, y=650))
    s.add(Node(cypress(120, 760, 430) + blossom(330, 750, 330, seed=8), size=1))
    old = s.add(poet(560, 820, seated=True, s=1.22, front=(76, -92), back=(44, -50)))
    s.add(desk(690, 848), candle(860, 846, .9))
    old.front.hand.add(pen())
    old.front.shake(.2, a - .4, 11, .45).hold(a, 92, -124, .6)
    old.head.to(.2, .4, r=9).to(a, .6, r=-5)
    old.talk((a, s.D - 1.8))
    s.cam((0, -190, 80, 1.3), (s.D, 60, 40, 1.14))
    return f
