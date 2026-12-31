"""How Alexander was born, and how he got his name."""
import tales
from cast import *
from sets import *
from stage import Film
from alexander_wonders import alexander, coffin
from manuchehr import aim, later
from rostam_born import bed, quilt
from shirin import tears

WINE, PLUM, WHITE = "#7a1f2a", "#7a559c", "#fbf6ea"


def darab(x, y, beard=None, **k):
    return Person(x, y, "#2b4fa0", "#c4382f", "crown", beard, **{"s": 1.18, "motif": "#e6bf73", "front": (34, -106), "back": (-28, -102), **k})


def darab_rides(x, y, **k):
    return Horse(x, y, **{"s": .86, "col": "#2b2630", "cloth": "#d9762b", "robe": "#c4382f", "trousers": "#2b4fa0", "hat": "crown", "motif": "#e6bf73", **k})


def philip(x, y, **k):
    return Person(x, y, WINE, PLUM, "crown", "#8d8478", **{"s": 1.2, "hair": "#4a3626", "motif": "#f0d078", "sash": GOLD, "front": (34, -106), "back": (-28, -102), **k})


def philip_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#8793a3", "cloth": "#d9a93a", "mane": "#4a4560", "robe": PLUM, "trousers": WINE, "hat": "crown", "beard": "#8d8478", "motif": "#f0d078", **k})


def nahid(x, y, hat="diadem", **k):
    return Person(x, y, "#a8396b", "#f0c25a", hat, female=True, **{"motif": "#c4382f", "step": 18, "s": 1.12, "front": (30, -108), "back": (-26, -104), **k})


def girl(x, y, **k):
    """Nahid's maid, in green and rose."""
    return Person(x, y, "#2f7a56", "#f3a9c0", "veil", female=True, **{"hatc": WHITE, "motif": "#fbf0dc", "step": 16, "s": 1.02, "front": (28, -108), "back": (-24, -104), **k})


def groom(x, y, **k):
    return Person(x, y, "#1f6f78", None, "cap", "#8d8478", **{"hatc": "#d9a93a", "sash": "#c4382f", "s": 1.06, "front": (54, -150), "back": (-30, -96), **k})


def doctor(x, y, **k):
    return Person(x, y, WHITE, "#2f7a56", "turban", "#f7f3ea", **{"hatc": "#c98f28", "s": 1.12, "front": (60, -120), "back": (-26, -102), **k})


def sage(x, y, **k):
    """Philip's wise messenger."""
    return Person(x, y, "#5d6fb0", "#d9b27a", "turban", "#b9ada0", **{"hatc": WHITE, "s": 1.1, "front": (34, -106), "back": (-28, -102), **k})


def dara(x, y, hat="diadem", **k):
    return Person(x, y, "#e0b040", PLUM, hat, None, **{"motif": "#8a2433", "s": .86, "front": (34, -106), "back": (-28, -102), **k})


def mare(x, y, **k):
    return Horse(x, y, **{"s": .92, "col": "#c98a4a", "cloth": "#2b4fa0", "mane": "#4a2a1c", **k})


def foal(x, y, s=.42, **k):
    """The white foal, without saddle and bridle."""
    white, grey = "#fbf8f2", "#cfc6d6"
    h = Horse(x, y, s, col=white, mane=grey, **k)
    h.body.art = tales.jz_bare(scenes.horse(0, 0, 1, white, 1, "#c4382f", grey, legs=False)[0]) + P(cr([(130, -30), (152, 4), (140, 44)]), "none", grey, 3)
    for _, low, _ in h.legs:
        low.art = low.art.replace(GOLD, "#6b5f78")
    return h


def herb(s=1, **k):
    """The herb iskandar: long leaves and small red flowers."""
    o = ""
    for a, b in ((-30, -58), (-14, -84), (4, -96), (22, -80), (34, -52)):
        o += P(f"M0 10Q{a * .2} {b * .6} {a} {b}", "none", "#2f6239", 3)
        for q in (.4, .62):
            x, y = a * q * .8, 10 + (b - 10) * q
            o += P(f"M{x:.0f} {y:.0f}q14 -16 26 -10q-8 14 -26 10ZM{x:.0f} {y:.0f}q-14 -16 -26 -10q8 14 26 10Z", "#6fa04a", "#2f6239", 1)
        o += flower(a, b, 9, "#d8432f", "#f9d35c", 5)
    return Node(o, s=s, size=max(1.3, 1.3 * s), **k)


def egg(x, y, r=11):
    return P(f"M{x} {y - r * 1.25:.1f}C{x + r * 1.1:.1f} {y - r:.1f} {x + r * 1.1:.1f} {y + r:.1f} {x} {y + r:.1f}C{x - r * 1.1:.1f} {y + r:.1f} {x - r * 1.1:.1f} {y - r:.1f} {x} {y - r * 1.25:.1f}Z", lg("#fff0b0", "#d9a93a"), INK, 1.3) + P(f"M{x - r * .4:.1f} {y - r * .6:.1f}q-3 5 -1 9", "none", "#fffbe6", 2)


def eggs(s=1, rows=3, **k):
    """A dish heaped with golden eggs."""
    n = rows + 3
    o = "".join(egg((i - (n - 1 - j) / 2) * 23, -14 - j * 18) for j in range(rows) for i in range(n - j))
    return Node(o + P(f"M{-n * 14} -10H{n * 14}Q{n * 9} 22 0 24Q{-n * 9} 22 {-n * 14} -10Z", "#1f6f78", INK, 1.8) + vine(-n * 11, 3, n * 11, 3, 6, GOLD, 30), s=s, size=1.4 * s, **k)


def goblet():
    """A golden cup full of jewels."""
    return Node(P("M-16 -22C-14 -2 -6 2 -4 4V14H-11V19H11V14H4V4C6 2 14 -2 16 -22Z", GOLD, INK, 1.4) + "".join(C(X, Y, 5, c, INK, .8) for X, Y, c in ((-10, -24, "#c4382f"), (0, -27, "#2b4fa0"), (10, -24, "#2f7a56"), (-5, -31, "#fbf6ea"), (6, -32, "#c4382f"))), size=1.6)


def litter(x, y, face=True, **k):
    """A golden litter that hangs between two mules. .mules walk with go()."""
    a = Node(None, x, y, **k)
    a.mules = [Horse(q * 262, 0, .6, col="#8a7a70", cloth="#c4382f", mane="#4a3f3a") for q in (-1, 1)]
    poles = P("M-330 -112H330", "none", INK, 11) + P("M-330 -112H330", "none", GOLD, 7)
    box_ = P("M-104 -84H104L96 -260H-96Z", "#d9a93a", INK, 2) + vine(-92, -98, 92, -98, 9, "#7c1f2c", 40) + P(archp(-66, -114, 132, 134), "#5a1f2b", GOLD, 4)
    roof = P(cr([(-122, -256), (-84, -296), (0, -330), (84, -296), (122, -256)], True), GOLD, INK, 2) + vine(-88, -274, 88, -274, 10, "#7c1f2c", 40) + C(0, -334, 9, "#c4382f", INK, 1.4)
    bust_ = cloth(cr([(-58, 100), (-44, 66), (-14, 54), (18, 54), (48, 66), (62, 100)], True), "#f0c25a", "#c4382f", 14) + P("M-10 54L2 82L16 54Z", "#a8396b", INK, 1.2)
    a.lady = Node(clip("M-80 -120H80V92H-80Z", bust_ + portrait("diadem", None, True).art), 0, -202, s=.94, size=1.3)
    silk = cloth("M-66 -114V-206Q-60 -238 -22 -246Q-30 -190 -56 -160L-52 -114Z", "#c4382f", GOLD, 15) + cloth("M66 -114V-206Q60 -238 22 -246Q30 -190 56 -160L52 -114Z", "#c4382f", GOLD, 15)
    a.hold = Node(None, kids=[Node(box_, size=1.2), *([a.lady] if face else []), Node(silk + rect(-74, -126, 148, 16, GOLD, INK, 1.4), size=1.2), Node(roof, size=1.2)])
    return a.add(a.mules[0], a.mules[1], Node(poles, size=1), a.hold)


def go(a, t, dur, x):
    a.to(t, dur, LINEAR, x=x)
    a.hold.swing("y", -4, .6, 0, t, t + dur).swing("r", .8, 1.2, 0, t, t + dur)
    for m in a.mules:
        m.step(t, dur, period=1.05)
    return a


def in_arms(p):
    """The baby in his mother's arms, with his face to be seen."""
    b = Node(more.baby(0, 0), 4, -120, s=.66, r=-10, size=1.3)
    p.hold.add(b)
    p.front.hold(0, 50, -98, .01)
    p.back.hold(0, 0, -96, .01)
    return b


def frown(p, t):
    p.head.add(Node(P("M-11 -14L3 -8M19 -14L8 -8", "none", INK, 2.6), *p.head.face_at, s=p.head.scale, size=1.6, o=0).to(t, .3, o=1))


def courtyard():
    """The palace of the painting: a garden behind a red fence, the painted arch, and turquoise tiles."""
    green = Node(rect(L, 500, WIDE, 200, "#cfe2b4") + field(L, 520, L + WIDE, 640, 50, .8), depth=.8, size=.75)
    wood = Node(tales.chenar(330, 640, 420, 8, -.05), depth=.8, size=.9)
    fence = Node(tales.ab_fence(L, 646, 1330), depth=.88, size=1)
    house = Node(tales.sb_iwan(1090, 420, 130, 650) + tiles(1510, 130, 400, 520, "#1f6f78", "#c4382f", "#e9b98f", 22), depth=.88, size=1)
    floor = Node(tales.ab_pave(L, 650, WIDE, 440) + rect(L, 642, WIDE, 14, "#1f3a8a", GOLD, 2), depth=.95, size=.8)
    return [far_hills(None, 420, .35, 8), green, wood, trees(("cypress", 130, 640, 360), ("blossom", 640, 645, 330), ("cypress", 900, 640, 300), depth=.8), fence, house, floor]


def film():
    f = Film("alexander-birth", "#5b4a1f")
    iran, iran_night = hall(560, a="#d9762b", b="#2b4fa0"), hall(560, a="#d9762b", b="#2b4fa0", night=True)
    rome, rome_night = hall(560, a="#1f6f78", b="#c4382f", bg="#f0d0b0"), hall(560, a="#1f6f78", b="#c4382f", bg="#f0d0b0", night=True)
    day, hills, green = sky("day"), far_hills(None, 430, .35, 22), meadow(640)
    yard = courtyard()
    seat_at = 742 - 40 * 1.18

    # Philip flees
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 420, .35, 6), meadow(640, *SAND, step=92))
    for i in range(4):
        h = s.add(knight(760 + i * 150, 720 + i * 37 % 80, i + 1, s=.56, hat="none"))
        h.gallop(0, s.D, x=1500 + i * 190)
        h.head.at["r"] = 8
    lost = s.add(philip_rides(700, 812, s=.7))
    lost.gallop(0, s.D, x=1330)
    lost.head.at["r"] = 10
    for i, (x, y) in enumerate(((620, 770), (840, 830), (1050, 790), (420, 836))):
        s.add(Node(helmet(0, 0, 1.1), x, y, r=(80, 100, -86, 70)[i], size=1.5))
    for i in range(3):
        h = s.add(knight(-300 - i * 170, 730 + i * 30, i, s=.56))
        h.front.hand.add(spear(210))
        h.gallop(0, s.D, x=420 - i * 170)
    s.add(flag(-330, 760, 300, "#d9762b").to(0, s.D, LINEAR, x=330))
    lord = s.add(darab_rides(-180, 850))
    lord.front.hand.add(blade(165, 1.15))
    lord.front.hold(0, 60, -250, .01)
    lord.gallop(0, s.D, x=700, ease=OUT)
    s.add(dustcloud(800, 850, 1500, n=30))
    s.cam((0, 0, 40, 1.12), (s.D, 40, 50, 1.22))

    # let us feast
    s = f.shot(0, 1, 2)
    s.add(*rome, rug(800, 640, 1000, 210, "#1f3f4a", "#8a2433"), seat(560, 742, "#8a2433", s=1.18))
    king_ = s.add(philip(560, seat_at, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(sage(950, 826, flip=-1))
    man.lean(.2, 14, .4).lean(s.D - 1.2, 0, .5)
    king_.talk((.2, s.D - .3))
    king_.front.hold(.2, 92, -140, .5).shake(.8, s.D, 9, .6)
    king_.back.hold(.4, 40, -120, .5)
    s.add(extra(more.box(0, 0, 92, 56), 1130, 826, 1.2), extra(more.box(0, 0, 92, 56, "#1f6f78"), 1270, 836, 1.2))
    s.add(thought(900, 262, extra(scenes.fruit(0, 0), 0, 40, 2), extra(scenes.ewer(0, 0, 1, PLUM), -100, 60, 1.7), extra(scenes.ewer(0, 0, 1, "#2f7a56"), 104, 60, 1.7), t=.4, s=.8))
    s.cam((0, -30, 30, 1.16), (s.D, 0, 30, 1.24))

    # as lovely as the spring
    s = f.shot(0, 2, 4)
    a = s.at(1)
    s.add(*iran, rug(), seat(980, 742, "#2b4fa0", s=1.18))
    lord = s.add(darab(980, seat_at, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(sage(330, 832))
    men = [s.add(noble(x, 812 + i * 18, n, s=1.06, flip=fl)) for i, (x, n, fl) in enumerate(((620, 0, 1), (490, 2, 1), (1310, 3, -1)))]
    men[0].talk((.2, a - .3))
    men[0].front.hold(.3, 80, -190, .5)
    men[1].front.hold(.8, 70, -160, .5)
    men[1].talk((a * .5, a - .2))
    bride = portrait("diadem", None, True, s=1.05)
    bride.at["y"] = -44
    ring_ = "".join(flower(math.cos(q * .524) * 118, math.sin(q * .524) * 100 - 6, 17 if q % 2 else 13, ("#f3a9c0", "#fff3f0", "#e58aa0")[q % 3], "#f9d35c", 6) for q in range(12))
    s.add(thought(800, 262, Node(ring_, size=1.2), bride, t=.7, s=.86))
    lord.head.to(1, .6, r=-6)
    lord.front.hold(a, 100, -140, .5).hold(a + 2, 80, -110, .5)
    lord.talk((a, s.D - .3))
    men[0].turn(a, 1)
    men[0].front.hold(a, 20, -130, .6)
    s.cam((0, -40, 30, 1.12), (a, 40, 40, 1.2), (s.D, 60, 40, 1.28))

    # golden eggs and a daughter
    s = f.shot(0, 4)
    s.add(*rome, rug(800, 640, 1000, 210, "#1f3f4a", "#8a2433"))
    m = s.D * .55
    king_ = s.add(philip(760, 826))
    man = s.add(sage(380, 820))
    king_.at["sx"] = -1
    king_.talk((.2, m - .2), (m + .2, s.D - .3))
    king_.front.hold(.3, 88, -120, .5)
    s.add(Node(P("M-110 0L-96 -46H96L110 0H92L82 -30H-82L-92 0Z", "#7a3b22", INK, 1.8), 560, 836, s=1.1, size=1.3), eggs(1.15, 4, x=560, y=770), Node(None, 560, 710, glow=[170, "#fff0a066"]))
    for i in range(2):
        p = s.add(soldier(-120 - i * 170, 840, i * 2, s=1, front=(58, -124), back=(44, -118)))
        p.hold.add(eggs(.62, 2, x=62, y=-124))
        p.walk(0, 1.8, x=235 - i * 140, pace=.42)
    child = s.add(nahid(1700, 830, flip=-1, s=1.16))
    child.walk(m - 1.2, 1.4, x=990, pace=.4)
    child.lean(m + .5, 9, .5)
    king_.turn(m - .2, 1)
    king_.front.hold(m, 80, -130, .5)
    girl_ = s.add(girl(1840, 816, flip=-1))
    girl_.walk(m - 1.2, 1.5, x=1150, pace=.4)
    s.cam((0, -150, 60, 1.24), (m - .6, -40, 50, 1.2), (s.D, 60, 50, 1.34))

    # the bride's journey
    s = f.shot(1, 0, 2)
    a = s.at(1)
    s.add(day, sun(320, 170), drift(170, 1, 700, 12), hills, trees(("cypress", 120, 690, 330), ("blossom", 560, 690, 350), ("cypress", 1240, 690, 320), depth=.8), green)
    far = 1150
    for i in range(5):
        p = s.add(girl(0, 0, s=1.02) if i % 2 == 0 else lady(0, 0, (3, 1)[i // 2], s=1.02))
        p.at.update(x=-690 - i * 112, y=826 + i % 2 * 12)
        cup_ = goblet()
        p.front.hand.add(cup_)
        p.front.hold(0, 62, -128, .01)
        p.back.hold(0, 48, -120, .01)
        aim(p.front, cup_, 0, 0, .01)
        p.walk(0, s.D, x=p.at["x"] + far, pace=.5)
    for i in range(3):
        beast = s.add(camel(120 - i * 310, 806, .96, 1, ("#7a559c", "#1f6f78", "#c4382f")[i], load=False))
        roll = "".join(P(f"M-58 {y}H58", "none", INK, 27) + P(f"M-58 {y}H58", "none", c, 24) + C(58, y, 11, "#f0d078", INK, 1.4) + C(58, y, 5, c, INK, 1) for y, c in ((-184, "#a8396b"), (-210, "#2f7a56"), (-236, "#c98f28")))
        beast.hold.add(Node(roll, size=1.2))
        beast.walk(0, s.D, x=beast.at["x"] + far)
    s.add(go(litter(610, 836), 0, s.D, 610 + far))
    s.cam((0, -60, 50, 1.16), (a, 0, 40, 1.1), (s.D, -150, 60, 1.26))

    # the king is happy
    s = f.shot(1, 2)
    s.add(day, sun(1280, 170), drift(170, 1, 300, 12), hills, Node(more.castle(1040, 670, 420, 330, more.OR, more.BL, win=((1090, 560, 90, 130, ""), (1320, 560, 90, 130, ""))), depth=.8, size=.95), green, trees(("blossom", 250, 760, 440)))
    s.add(rug(760, 700, 900, 130, "#7c1f2c", "#1a3277"))
    lord, bride = s.add(darab(1010, 832, flip=-1)), s.add(nahid(480, 830, s=1.14))
    bride.walk(.1, 1.3, x=700, pace=.42)
    lord.walk(.2, 1.1, x=880, pace=.4)
    lord.front.hold(1.2, 84, -118, .5)
    bride.front.hold(1.3, 76, -118, .5)
    lord.lean(1.5, 8, .5)
    lord.talk((1.6, s.D - .6))
    bride.head.to(1.8, .6, r=7)
    s.add(girl(300, 820), petals(800, 200, 1500, 44))
    s.cam((0, -20, 50, 1.24), (s.D, -10, 70, 1.46))

    # one night
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(*iran_night, rug(800, 660, 1000, 190, "#1a3277", "#7c1f2c"), candle(330, 740, 1))
    s.add(Node(P(cr([(-60, 26), (-64, -30), (-20, -46), (36, -36), (46, 26)], True), "#f0c25a", INK, 1.8), 760, 742, size=1.3), bed(620, 800, 540, "#2b4fa0"))
    bride = nahid(0, 0, "none", s=1.06, flip=-1, front=(20, -70), back=(-14, -70))
    bride.head.shut(0)
    s.add(lying(bride, 490, 752, 84), quilt(528, 772, 370, 108, "#1f6f78"))
    s.add(Node(None, 790, 700, dust=dict(n=11, box=[-6, -6, 6, 6], vx=62, vy=-30, sway=9, life=2.4, size=[5, 13], colors=["#dfe9c855", "#c9d8a855"])).to(a + 2.6, .6, o=0))
    lord = s.add(darab(1010, 826, flip=-1))
    lord.lean(.6, 8, .7)
    lord.head.to(.6, .6, r=9)
    lord.front.hold(a - 1.1, 14, -176, .5)
    lord.lean(a - .9, -5, .5)
    lord.turn(a + .2, 1)
    frown(lord, a)
    lord.front.hold(a + .8, 18, -124, .5)
    lord.back.hold(a + .8, -24, -90, .5)
    lord.head.to(a + .5, .5, r=8)
    lord.walk(a + .8, .7, x=1080, pace=.35)
    s.wash("#0d1a47", (0, .12), (s.D, .2))
    s.cam((0, -20, 70, 1.24), (a, 60, 60, 1.34), (s.D, 120, 60, 1.46))

    # the herb
    s = f.shot(2, 2, 5)
    a, b = s.at(1), s.at(2)
    s.add(*iran, rug(800, 640, 1000, 210, "#1a3277", "#7c1f2c"))
    bride = s.add(nahid(880, 830, s=1.18, flip=-1))
    s.add(girl(1120, 812, flip=-1))
    old = s.add(doctor(200, 832, s=1.18))
    leaf_ = herb(.62)
    old.front.hand.add(leaf_)
    aim(old.front, leaf_, 0, 0, .01)
    old.walk(0, a - 1.2, x=650, pace=.45)
    old.front.hold(a - 1.1, 76, -170, .5)
    aim(old.front, leaf_, a - 1.1, 0, .5)
    old.talk((a - .7, b - .5))
    big = herb(1.25, y=84)
    big.at["sy"] = .1
    s.add(thought(1010, 262, big.to(a, 1.3, OUT, sy=1), t=a - .3, s=.86))
    old.front.hold(b - .9, 98, -150, .6)
    aim(old.front, leaf_, b - .9, 50, .6)
    leaf_.to(b - .2, .3, o=0)
    bride.front.hold(b - .7, 26, -172, .6).hold(b + 2, 40, -122, .8)
    bride.head.to(b - .1, .4, r=10).to(b + 2, .7, r=-4)
    bride.hold.swing("x", 1.6, .25, 0, b - .1, b + 1)
    s.add(Node(None, 868, 620, glow=[70, "#ff7a4a88"], o=0).to(b - .1, .3, o=1).to(b + 1.1, .8, o=0))
    tears(bride, b, b + 2)
    s.add(Node(None, 870, 640, glow=[260, "#fff0b077"], o=0).to(b + 2, .7, o=1), petals(850, 420, 420, 22, o=0).to(b + 2, .5, o=1))
    old.front.hold(b + .8, 40, -140, .6)
    old.nod(b + 2, 10, .4)
    s.cam((0, -120, 50, 1.2), (a, 10, 30, 1.18), (b, 40, 50, 1.3), (s.D, 60, 80, 1.6))

    # sent home
    s = f.shot(2, 5)
    s.add(sky("dawn"), drift(170, 1, 900, 8), far_hills([ROCK[4], ROCK[2]], 430, .35, 5), Node(more.castle(20, 680, 420, 340, more.OR, more.BL, win=((70, 560, 90, 130, ""), (300, 560, 90, 130, ""))), depth=.85, size=.95), meadow(640, "#dcd3a6", "#b3b583"))
    s.add(Node(tales.chenar(1330, 730, 430, 6, .06, ("#d9a23a", "#c9702f", "#e6bf73")), depth=.85, size=.95))
    ride = s.add(litter(840, 822))
    ride.lady.at["r"] = 6
    go(ride, .5, s.D - .5, 1290)
    p = s.add(girl(480, 830))
    p.walk(.5, s.D - .5, x=880, pace=.5)
    p.head.at["r"] = 13
    lord = s.add(darab(330, 838, flip=1, s=1.22))
    lord.front.hold(.1, 80, -150, .5).hold(1.4, 20, -124, .6)
    lord.turn(1.3, -1)
    lord.head.to(1.6, .7, r=12)
    s.add(Node(None, 800, 260, dust=dict(n=26, box=[-800, -160, 800, 60], vx=60, vy=52, sway=34, life=8, size=[4, 8], colors=["#d9a23a", "#c9702f", "#e6bf73"], shape="petal")))
    s.cam((0, -120, 60, 1.24), (s.D, 0, 50, 1.16))

    # her secret
    s = f.shot(3, 0, 1)
    s.add(*rome_night, rug(800, 640, 1000, 210, "#1f3f4a", "#8a2433"), candle(480, 740, 1.05), seat(760, 760, "#8a2433", s=1.1))
    bride = s.add(nahid(760, 760 - 40 * 1.1, seated=True, s=1.16, front=(34, -72), back=(0, -68)))
    bride.head.at["r"] = 12
    p = s.add(girl(1700, 820, flip=-1))
    p.walk(0, 1.4, x=1090, pace=.42)
    p.front.hold(1.4, 70, -140, .5)
    p.talk((1.4, 2.6))
    bride.head.to(1.8, .5, r=-2)
    bride.front.hold(2.2, 16, -128, .5)
    s.add(thought(640, 262, Node(more.baby(-14, 0, 1.2, -6), size=1.7), t=.5, s=.84, light="#c9d8ff66"))
    s.cam((0, -40, 40, 1.24), (s.D, 0, 50, 1.36))

    # as bright as the sun
    s = f.shot(3, 1, 3)
    a = s.at(1)
    s.add(sky("dawn"), sun(800, 360, 1.7).to(0, 4, OUT, y=230), far_hills([ROCK[1], ROCK[4]], 470, .35, 8), Node(rect(L, 560, WIDE, 100, "#b9d3a4") + field(L, 566, L + WIDE, 650, 50, .8), depth=.8, size=.75))
    s.add(trees(("cypress", 420, 640, 330), ("cypress", 1180, 640, 330), ("blossom", 200, 650, 360), ("blossom", 1400, 650, 360), depth=.85), Node(tales.ab_fence(L, 660, WIDE), depth=.92, size=1), Node(tales.ab_pave(L, 660, WIDE, 420) + rect(L, 652, WIDE, 14, "#1f3a8a", GOLD, 2), depth=.95, size=.8))
    bride = s.add(nahid(800, 832, s=1.26))
    babe_ = in_arms(bride)
    babe_.swing("r", 5, 1.8)
    s.add(Node(None, 826, 690, glow=[210, "#fff0a077"]).swing("s", .08, 2.4))
    bride.head.to(.4, .6, r=13)
    p = s.add(girl(1120, 820, flip=-1))
    p.front.hold(.8, 20, -140, .6)
    p.back.hold(.8, -4, -136, .6)
    p.lean(.8, 8, .6)
    bride.talk((a, s.D - 1))
    bride.head.to(a + .2, .5, r=3)
    s.add(thought(500, 280, herb(1.15, y=76), t=a, s=.84))
    s.cam((0, 0, 30, 1.18), (a, 0, 40, 1.24), (s.D, -40, 60, 1.38))

    # a Caesar is born
    s = f.shot(3, 3)
    b = s.at(1)
    s.add(*rome, rug(800, 640, 1000, 210, "#1f3f4a", "#8a2433"), seat(800, 742, "#8a2433", s=1.18))
    men = [s.add(noble(x, 822 + i % 2 * 16, n, s=1.02, flip=-1)) for i, (x, n) in enumerate(((1120, 0), (1240, 2), (1360, 4), (1480, 3)))]
    bride = s.add(nahid(420, 830, s=1.14))
    babe_ = in_arms(bride)
    bride.head.at["r"] = 11
    king_ = s.add(philip(690, 832, flip=-1))
    king_.head.to(.3, .5, r=13)
    king_.front.hold(.3, 16, -170, .5)
    king_.turn(b - 1.6, -1)
    king_.walk(b - 1.7, .4, x=600, pace=.2)
    king_.front.hold(b - 1.6, 82, -108, .4)
    king_.back.hold(b - 1.6, 60, -100, .4)
    babe_.to(b - 1, .15, o=0)
    bride.front.hold(b - .8, 40, -130, .5)
    bride.back.hold(b - .8, -26, -104, .5)
    his = later(Node(more.baby(0, 0), 60, -112, s=.64, r=-6, size=1.2), b - 1.05, .15)
    king_.hold.kids.insert(3, his)
    king_.turn(b - .5, 1)
    king_.head.to(b - .5, .5, r=-5)
    king_.walk(b - .4, .8, x=800, pace=.35)
    his.to(b, .7, x=66, y=-196)
    king_.front.hold(b, 88, -190, .7)
    king_.back.hold(b, 34, -192, .7)
    king_.talk((b + .2, s.D - 1.8))
    for i, p in enumerate(men):
        p.front.hold(b + 1.4 + i * .12, 50, -230, .4).shake(b + 1.9, s.D, 11, .5)
        p.back.hold(b + 1.4 + i * .12, -40, -210, .4)
        p.talk((b + 1.8 + i * .1, s.D - .3))
    s.add(petals(900, 200, 1400, 36, o=0).to(b + 1.4, .6, o=1))
    s.cam((0, -170, 60, 1.34), (b, 0, 40, 1.2), (s.D, 90, 40, 1.26))

    # the white foal
    s = f.shot(4, 0, 1)
    wall = rect(L, T, WIDE, 780, "#b98f5a") + "".join(P(f"M{x} {T}V640", "none", "#8a6238", 2) for x in range(L, L + WIDE, 58)) + "".join(rect(x, T, 34, 780, "#7a4a2a", INK, 1.8) for x in (120, 620, 1300, 1700)) + rect(L, 150, WIDE, 34, "#7a4a2a", INK, 1.8)
    d = archp(800, 520, 300, 320)
    wall += clip(d, rect(760, 180, 400, 360, lg("#0d1a47", "#3a68b5")) + "".join(flower(x, y, 3.4, "#f0d078", "#fff", 5) for x, y in ((850, 330), (900, 270), (980, 300), (1050, 350), (930, 370), (1010, 250))) + C(1020, 420, 30, "#f6e7b0", GOLD, 2)) + P(d, "none", "#5a3620", 10)
    s.add(Node(wall, depth=.85, size=.75), Node(rect(L, 640, WIDE, 440, "#c9a05f", INK, 2) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(660, 1000):.0f}l{R.uniform(18, 44):.0f} {R.uniform(-10, 10):.0f}", "none", c, 2.4) for c in ("#e6c67a", "#a67c3d", "#f0d894") for _ in range(170)), depth=.95, size=.75))
    big = s.add(mare(540, 812, s=.96))
    big.hold.swing("r", .8, 2.6)
    small = s.add(foal(900, 836, .5, flip=-1))
    small.at.update(sy=.56, r=0)
    small.to(1.2, .8, OUT, sy=.8).to(2.1, .25, sy=.66).to(2.5, .9, BACK, sy=1)
    small.hold.swing("r", 3, .5, 0, 1.2, 3.4)
    small.step(3.6, 1.2, x=860)
    s.add(Node(None, 890, 760, glow=[250, "#fff0b066"]).swing("s", .06, 2.4))
    man = s.add(groom(1230, 830, flip=-1, front=(60, -180)))
    lamp = Node(P("M-16 0H16L20 44H-20Z", "#f9d35c", INK, 2) + P("M-22 44H22V52H-22ZM-14 0L0 -18L14 0Z", GOLD, INK, 1.6), 0, 14, size=1.7, kids=[Node(None, 0, 24, glow=[170, "#f9b84c55"])])
    man.front.hand.add(lamp)
    aim(man.front, lamp, 0, 0, .01)
    man.back.hold(2.6, -60, -190, .5)
    man.head.to(.5, .5, r=8)
    man.talk((2.7, s.D - .3))
    s.wash("#0d1a47", (0, .12), (s.D, .06))
    s.cam((0, 0, 50, 1.2), (s.D, 30, 80, 1.4))

    # every morning
    s = f.shot(4, 1, 3)
    a = s.at(1)
    s.add(day, drift(150, 1, 300, 12), *yard)
    p = s.add(girl(1260, 780, flip=-1, s=1))
    bride = s.add(nahid(1420, 826, flip=-1, s=1.2))
    babe_ = in_arms(bride)
    babe_.swing("r", 4, 1.7)
    bride.head.at["r"] = 7
    bride.walk(.2, 1.2, x=1190, pace=.4)
    big = s.add(mare(-250, 786, s=.9))
    small = s.add(foal(-330, 814, .5))
    man = s.add(groom(-20, 800))
    big.step(0, a - .4, x=430, period=1.1)
    small.step(0, a - .2, x=590, period=.8)
    man.walk(0, a - .4, x=190, pace=.45)
    s.nodes.remove(man)
    s.nodes.insert(s.nodes.index(big), man)
    king_ = s.add(philip(960, 838, flip=-1, s=1.26))
    king_.front.hold(.3, 80, -150, .6)
    king_.talk((.6, a - .6))
    king_.walk(a - .4, .6, x=850, pace=.3)
    king_.lean(a, 9, .6)
    king_.front.hold(a, 92, -106, .6).hold(a + .9, 84, -90, .5).hold(a + 1.6, 92, -112, .5).hold(a + 2.3, 84, -90, .5).hold(a + 3, 92, -108, .5)
    king_.head.to(a, .5, r=7)
    small.hold.to(a + .8, .5, r=-4)
    s.add(petals(700, 200, 1300, 18))
    s.cam((0, 0, 40, 1.1), (a, 10, 50, 1.2), (s.D, 0, 80, 1.42))

    # the next king
    s = f.shot(4, 3)
    m = s.D * .5
    s.add(*rome, rug(800, 640, 1000, 210, "#1f3f4a", "#8a2433"), seat(1120, 742, "#8a2433", s=1.18))
    lad = s.add(alexander(660, 832, s=.82))
    lad.head.art = G(looks(lad.top, "none"), f"translate(-1 {6 - lad.top})")
    hero = s.add(alexander(660, 832, s=1.14, o=0))
    hero.head.art = G(looks(hero.top, "none"), f"translate(-1 {6 - hero.top})")
    teacher = s.add(sage(420, 826))
    book_ = Node(more.book(0, 0, .7), 0, 0, size=1.4)
    teacher.front.hand.add(book_)
    teacher.front.hold(0, 72, -120, .01)
    aim(teacher.front, book_, 0, 0, .01)
    teacher.talk((.1, m - .8))
    lad.turn(.1, -1)
    lad.front.hold(.3, 60, -140, .5)
    lad.hide(m - .8, .5)
    hero.show(m - .8, .5)
    king_ = s.add(philip(930, 832, flip=-1))
    king_.front.hold(.4, 30, -112, .5)
    gem = s.add(Node(crown(0, 0, 1.4), 850, 640, o=0, size=1.8, kids=[Node(None, glow=[100, "#fff3b088"])]))
    gem.to(m - .5, .3, o=1).to(m - .1, .9, x=661, y=560).to(m + .9, .1, o=0)
    hero.head.add(later(Node(crown(1, -50, 1.22), size=1.8), m + .85, .1))
    king_.walk(m - .6, .7, x=835, pace=.35)
    king_.front.hold(m - .3, 88, -200, .7).hold(m + 1.2, 60, -140, .6)
    king_.back.hold(m - .3, 70, -196, .7).hold(m + 1.2, -28, -102, .6)
    folk = [s.add(noble(x, 820 + i * 14, n, s=1.02, flip=-1)) for i, (x, n) in enumerate(((1330, 0), (1440, 2)))]
    for i, p in enumerate(folk):
        p.lean(m + 1 + i * .15, 15, .5)
    s.cam((0, -90, 60, 1.3), (s.D, -50, 50, 1.42))

    # the other son
    grey = "#8d8478"
    s = f.shot(5, 0, 1)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 800, 12), hills, Node(more.castle(1080, 670, 420, 330, more.OR, more.BL, win=((1130, 560, 90, 130, ""), (1360, 560, 90, 130, ""))), depth=.8, size=.95), green, trees(("cypress", 130, 750, 380), ("blossom", 330, 760, 400)))
    lord = s.add(darab(960, 832, "#6a5a4a", flip=-1))
    pony = s.add(Horse(320, 846, .62, 1, "#8a5a3c", "#8a2433", "#3b2016", robe=PLUM, trousers="#e0b040", hat="diadem", motif="#e6bf73"))
    pony.gallop(0, s.D * .6, x=690, ease=OUT)
    pony.front.hold(s.D * .5, 80, -210, .4).shake(s.D * .5 + .4, s.D, 14, .5)
    lord.front.hold(.4, 84, -160, .5)
    lord.back.hold(.8, 70, -150, .5)
    lord.talk((.6, s.D - .3))
    s.cam((0, -30, 50, 1.2), (s.D, 20, 60, 1.3))

    # belongs to no one for long
    s = f.shot(5, 1, 4)
    a, b = s.at(1), s.at(2)
    s.add(*iran, rug(), seat(880, 742, "#2b4fa0", s=1.2))
    lord = s.add(darab(880, 742 - 40 * 1.2, grey, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    child = s.add(dara(1080, 826, flip=-1, s=.92))
    men = [s.add(noble(-80 - i * 140, 814 + i % 2 * 18, n, s=1.05)) for i, n in enumerate((0, 2, 3, 5))]
    for i, p in enumerate(men):
        p.walk(.2 + i * .1, a - .8, x=620 - i * 125, pace=.48)
        p.lean(a - .4 + i * .08, 13, .4).lean(a + .4 + i * .08, 0, .5)
        p.nod(b + 1.4 + i * .15, 11, .5, back=False)
    lord.talk((a, b - .2), (b, s.D - .4))
    lord.front.hold(a, 96, -130, .6).hold(a + 1.5, 70, -60, .6).hold(b, 30, -110, .6)
    lord.back.hold(b, -98, -120, .7)
    lord.head.to(a, .5, r=5)
    child.walk(b - .7, .5, x=1050, pace=.25)
    child.head.to(b, .5, r=-6)
    child.front.hold(b + .5, 24, -136, .5)
    s.cam((0, -110, 40, 1.14), (a, 0, 40, 1.24), (s.D, 90, 50, 1.46))

    # farewell, and the crown
    s = f.shot(5, 4, 5)
    s.add(*iran_night, rug(800, 640, 1000, 210), seat(1130, 742, "#2b4fa0", s=1.2), candle(330, 790, 1), candle(790, 790, 1))
    box_ = coffin(1.1)
    box_.at.update(x=560, y=800)
    s.add(box_)
    child = s.add(dara(900, 832, "none", flip=-1, s=.98, front=(18, -140)))
    child.head.at["r"] = 13
    m = s.D * .5
    gem = s.add(Node(crown(0, 0, 1.4), 560, 690, size=1.8, kids=[Node(None, glow=[100, "#fff3b088"])]))
    man = s.add(noble(1330, 826, 2, s=1.08, flip=-1))
    man.nod(.4, 14, .5, back=False)
    gem.to(m - .5, .9, x=897, y=589).to(m + .42, .08, o=0)
    child.head.to(m - .3, .5, r=0)
    child.front.hold(m - .3, 40, -190, .5).hold(m + .6, 34, -106, .5)
    child.head.add(later(Node(crown(1, -50, 1.22), size=1.8), m + .4, .08))
    child.turn(m + .8, 1)
    s.wash("#0d0a18", (0, .5), (m, .16), (s.D, .06))
    s.cam((0, -30, 60, 1.24), (s.D, 60, 60, 1.4))

    # far apart
    s = f.shot(5, 5)
    s.add(sky("dusk"), sun(330, 300, 1.2), moonlight(1300, 190), far_hills(None, 430, .3, 15))
    for x, c, c2 in ((150, more.TE, more.RD), (1100, more.OR, more.BL)):
        s.add(Node(more.castle(x, 610, 360, 260, c, c2, win=((x + 40, 520, 76, 110, ""), (x + 244, 520, 76, 110, ""))), depth=.8, size=.9))
    s.add(meadow(600, "#cfd6a8", "#94a878"))
    river = "M762 594C768 640 706 690 728 770C746 850 650 950 610 1070H1030C970 950 886 850 884 770C882 690 824 640 822 594Z"
    ripples = "".join(P(f"M{800 + (-1) ** i * (4 + i * 5) - 24} {620 + i * 26}q24 -9 48 0", "none", "#eef5fb", 2) for i in range(14))
    s.add(Node(P(river, lg("#cfe2ee", "#5d7da3"), "#4b5f74", 2) + ripples, size=1))
    s.add(flag(120, 720, 250, "#2b4fa0"), flag(1490, 720, 250, PLUM, -1))
    white = s.add(Horse(130, 826, .72, 1, "#fbf8f2", "#2b4fa0", "#cfc6d6"))
    white.hold.swing("r", .9, 2.8)
    one = s.add(alexander(480, 832, s=1.16))
    two = s.add(dara(1110, 832, "crown", flip=-1, s=1.16))
    horse_ = s.add(Horse(1470, 826, .72, -1, "#8a5a3c", "#8a2433", "#3b2016"))
    horse_.hold.swing("r", .9, 3.1)
    m = s.D * .45
    one.front.hold(.8, 84, -150, .7).hold(m + 1, 34, -106, .7)
    two.front.hold(1.6, 84, -150, .7).hold(m + 1.4, 34, -106, .7)
    one.turn(m + 1.6, -1)
    two.turn(m + 1.9, 1)
    one.walk(m + 2, 1.2, x=430, pace=.4)
    two.walk(m + 2.3, 1.2, x=1160, pace=.4)
    s.add(petals(800, 200, 1500, 22))
    s.cam((0, 0, 50, 1.3), (s.D, 0, 20, 1.09))
    return f
