"""Gav and Talhand, and how chess began."""
from akvan import sea
from cast import *
from chess import board
from sets import *
from stage import Film

INDIA = "#d9a87c"


def gav(x, y, **k):
    return Person(x, y, "#d9762b", "#fbf0dc", "crown", None, **{"skin": INDIA, "s": 1.14, **k})


def talhand(x, y, **k):
    return Person(x, y, "#2f7a56", "#7a1f2a", "crown", "#241914", **{"skin": INDIA, "s": 1.14, **k})


def boy(x, y, who, **k):
    robe, coat = [("#d9762b", "#fbf0dc"), ("#2f7a56", "#7a1f2a")][who]
    return Person(x, y, robe, coat, "none", None, **{"skin": INDIA, "s": .7, "front": (30, -108), "back": (-24, -104), **k})


def mother(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "veil", female=True, **{"hatc": "#fbf0dc", "motif": "#fbf0dc", "step": 14, "skin": INDIA, "s": 1.08, **k})


def jamhur(x, y, **k):
    return Person(x, y, "#7a559c", "#c98f28", "crown", "#8d8478", **{"skin": INDIA, "s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def mai(x, y, **k):
    return Person(x, y, "#1f6f78", "#c4382f", k.pop("hat", "crown"), "#4a3626", **{"skin": INDIA, "s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def sage(x, y, n=0, **k):
    robe, coat, hat, beard = [("#fbf0dc", "#2b4fa0", "#c98f28", "#f7f3ea"), ("#5d5580", None, "#d9762b", "#8d8478"), ("#c98f28", "#1f6f78", "#c4382f", "#f7f3ea")][n % 3]
    return Person(x, y, robe, coat, "turban", beard, **{"skin": INDIA, "hatc": hat, "s": 1.06, **k})


def war_elephant(x, y, king=None, cl="#c4382f", s=1, flip=1, **k):
    """An elephant with a golden saddle, and a king on it."""
    e = elephant(x, y, s, flip, cl, **k)
    e.hold.add(Node(P("M-92 -196L-84 -238H64L72 -196Z", "#a8562a", GOLD, 3) + vine(-80, -216, 60, -216, 9, GOLD, 40), size=1.1))
    if king:
        e.hold.add(king)
    return e


def carved(kind, c, c2):
    """A chess piece as they were first carved."""
    o = P("M-30 0H30L24 -13H-24Z", c, INK, 1.6)
    if kind == "king":
        o += P("M-22 -13Q-16 -52 -12 -74H12Q16 -52 22 -13Z", c, INK, 1.6) + C(0, -86, 15, c, INK, 1.6) + crown(0, -96, 1.0)
    elif kind == "elephant":
        o += union([rib([(X, -52), (X, -13)], [13, 11]) for X in (-18, 12)] + [cr([(-30, -44), (-24, -74), (4, -80), (24, -66), (18, -40), (-20, -36)], True), rib([(20, -64), (38, -52), (38, -28), (48, -20)], [17, 10, 7, 4])], c, 1.6) + P(cr([(4, -76), (-6, -58), (8, -46), (16, -62)], True), c2, INK, 1.2)
    elif kind == "camel":
        o += union([rib([(X, -46), (X, -13)], [9, 7]) for X in (-20, 14)] + [cr([(-28, -42), (-20, -60), (-4, -82), (12, -58), (22, -46), (6, -36), (-20, -34)], True), rib([(14, -48), (32, -52), (34, -80)], [11, 8, 7]), cr([(28, -88), (38, -92), (54, -82), (50, -76), (32, -76)], True)], c, 1.6)
    elif kind == "horse":
        o += P(cr([(-22, -13), (-20, -46), (-6, -82), (10, -92), (16, -80), (34, -60), (26, -48), (6, -54), (18, -30), (20, -13)], True), c, INK, 1.6) + P(cr([(-20, -40), (-10, -72), (4, -88)]), "none", c2, 5) + C(12, -70, 2.6, INK)
    else:
        o += P("M-16 -13Q-10 -36 -6 -46H6Q10 -36 16 -13Z", c, INK, 1.6) + C(0, -56, 12, c, INK, 1.6)
    return o


IVORY, EBONY = ("#fbf3dc", "#d9b27a"), ("#4a3a44", "#8a6a5a")


def film():
    f = Film("gav-talhand", "#1f5a6a")
    room = dict(a="#d9762b", b="#1f6f78", bg="#f6e7cc")
    throne = lambda x=800: seat(x, 742, "#7a3b6a", s=1.18)

    # Jamhur, and Mai after him
    s = f.shot(0, 0, 2)
    s.add(*hall(560, **room))
    s.add(rug(), throne())
    a = s.at(1)
    old = s.add(jamhur(800, 698, seated=True))
    wife = s.add(mother(1060, 826, flip=-1))
    child = s.add(boy(610, 836, 0, s=.62))
    child.walk(.4, 1.2, x=660, pace=.3)
    child.front.hold(1.8, 60, -190, .4).shake(2.2, a - 1, 14, .5)
    old.front.hold(1.6, 78, -110, .6)
    old.head.to(1.6, .6, r=9)
    s.add(Node(crown(0, 0, 1.2), 800, 455, o=0, size=1.6).to(a + .2, .5, o=1).to(a + 2, .7, x=690, y=570).to(a + 2.7, .2, o=0))
    old.hide(a - .4, .8)
    wife.front.hold(a - .2, 18, -146, .5).hold(a + 2.8, 60, -120, .6)
    wife.head.to(a - .2, .5, r=10).to(a + 2.4, .5, r=0)
    child.front.hold(a, 30, -108, .4)
    child.turn(a + .1, -1)
    folk = [s.add(noble(x, 800 + (i % 2) * 22, i, s=1, skin=INDIA)) for i, x in enumerate((170, 290))]
    bare, new = s.add(mai(330, 836, hat="none")), s.add(mai(690, 836, o=0))
    bare.walk(a, 1.6, x=690, pace=.4)
    bare.hide(a + 2.65, .2)
    new.show(a + 2.6, .15)
    new.front.hold(a + 3, 70, -130, .6)
    child.walk(a + 1, .8, x=540, pace=.3)
    for i, p in enumerate(folk):
        p.lean(a + 2.8 + i * .2, 14, .5)
    s.cam((0, 0, 50, 1.16), (s.D, -40, 50, 1.3))

    # Talhand is born, Mai dies, the mother rules
    s = f.shot(0, 2)
    s.add(*hall(560, night=True, **room))
    s.add(rug(), throne(), candle(430, 650, 1), candle(1170, 650, 1))
    a, b = s.at(1), s.at(2)
    man = s.add(mai(640, 836, front=(40, -120)))
    wife = s.add(mother(860, 836, flip=-1, front=(46, -100), back=(20, -92)))
    babe = extra(more.baby(0, 0), 822, 730, .66)
    s.add(babe.swing("r", 5, 2))
    man.lean(.5, 8, .6).lean(a - .6, 0, .4)
    man.front.hold(.5, 84, -130, .6)
    man.hide(a, 1.1)
    s.add(Node(crown(0, 0, 1.2), 640, 556, size=1.6, o=0).to(a + .1, .5, o=1).to(a + .7, .7, IN, y=822, r=16).to(b - .4, .4, o=0))
    wife.head.to(a + .3, .5, r=13)
    wife.hide(b - .2, .4)
    babe.hide(b - .2, .4)
    rules = s.add(mother(800, 698, seated=True, front=(56, -80), back=(-54, -70), o=0))
    rules.show(b - .1, .4)
    kids = [s.add(boy(x, 836, i, s=(.78, .66)[i], o=0, flip=fl)) for i, (x, fl) in enumerate(((610, 1), (985, -1)))]
    for i, p in enumerate(kids):
        p.show(b - .1, .4)
        p.front.hold(b + .8 + i * .4, 70, -150, .5)
    rules.front.hold(b + 1.2, 90, -110, .6)
    rules.back.hold(b + 1.2, -90, -110, .6)
    rules.talk((b + 1, s.D - .3))
    men = [s.add(noble(x, 806, n, s=1, flip=fl, skin=INDIA, o=0)) for x, n, fl in ((330, 0, 1), (1270, 3, -1), (1390, 5, -1))]
    for p in men:
        p.show(b, .4)
        p.lean(b + 1.4, 14, .5).lean(b + 2.6, 0, .5)
    s.wash("#0d1a47", (0, 0), (a - .2, 0), (a + .8, .4), (b - .3, .3), (b + .6, 0), (s.D, 0))
    s.cam((0, -30, 60, 1.34), (a, -30, 60, 1.34), (b + .5, 0, 50, 1.16), (s.D, 0, 50, 1.24))

    # which of us is better?
    s = f.shot(1, 0, 3)
    s.add(*hall(560, **room))
    s.add(rug(), throne())
    a, b = s.at(1), s.at(2)
    mum = s.add(mother(800, 698, seated=True, front=(56, -80), back=(-54, -70)))
    one, two = s.add(gav(-60, 836)), s.add(talhand(1660, 836, flip=-1))
    one.walk(0, 1.7, x=560, pace=.42)
    two.walk(0, 1.9, x=1040, pace=.42)
    one.talk((1.8, a))
    two.talk((a - .2, b - .2))
    one.front.hold(1.8, 88, -170, .5).hold(a, 50, -110, .5)
    two.front.hold(a - .4, 88, -170, .5).hold(b, 50, -110, .5)
    mum.head.swing("r", 7, 1.6, 0, 1.8, b)
    m = (b + s.D) / 2
    mum.talk((b, s.D - .3))
    for p, who, x, t in ((one, mum.back, 480, b + .3), (two, mum.front, 1120, m)):
        who.hold(t, -92 if who is mum.back else 92, -130, .5)
        p.lean(t + .4, 12, .5)
        s.add(Node(None, x, 270, o=0, kids=[Node(None, glow=[190, "#fff0b088"]), Node(crown(0, 20, 2.2), size=1.4)]).to(t, .7, o=1).swing("y", 6, 3))
    s.cam((0, 0, 50, 1.12), (s.D, 0, 30, 1.2))

    # the brothers grow apart
    s = f.shot(1, 3, 6)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 5), meadow(640))
    s.add(trees(("cypress", 130, 750, 360), ("blossom", 800, 740, 400), ("cypress", 1470, 750, 360)))
    a, b = s.at(1), s.at(2)
    one, two = s.add(gav(700, 830, s=1.2)), s.add(talhand(900, 830, s=1.2, flip=-1))
    one.turn(.5, -1)
    two.turn(.5, 1)
    one.walk(.8, a - 1.1, x=540)
    two.walk(.8, a - 1.1, x=1070)
    one.turn(a - .2, 1)
    two.turn(b - .4, -1)
    one.talk((a, b - .2))
    two.talk((b, s.D - .3))
    one.front.hold(a, 20, -120, .5).hold(a + 1.8, 92, -170, .5).hold(b, 40, -108, .5)
    two.front.hold(b, 30, -124, .4).hold(b + 1.6, 100, -180, .4).shake(b + 2, s.D - .3, 14, .4)
    s.add(thought(330, 262, portrait("crown", "#8d8478", s=1), t=a + .8, s=.85).to(b, .7, o=0))
    s.add(thought(1270, 262, portrait("crown", "#4a3626", s=1), t=b + .5, s=.85))
    s.cam((0, 0, 50, 1.3), (a, -30, 40, 1.14), (s.D, 30, 40, 1.16))

    # the country is divided
    s = f.shot(1, 6)
    s.add(sky("storm"), drift(150, 1.1, 300, 14, c="#c9cfdc", c2="#5d6a88"), far_hills(None, 440, .35, 8))
    s.add(Node(more.castle(60, 690, 300, 280, more.OR, more.TE) + more.castle(1240, 690, 300, 280, more.GR, more.PU), depth=.85, size=.9), meadow(660))
    gap = P(rib([(20, 0), (-24, 28), (34, 62), (-30, 104), (50, 158), (-10, 300)], [2, 9, 16, 26, 38, 60], 40), lg("#6a4a2a", "#1b120c"), INK, 3)
    s.add(Node(gap, 800, 662, sx=.02, o=0, size=1).to(1, .1, o=1).to(1.1, 2.2, sx=1.25))
    s.add(flag(420, 770, 250, "#d9762b", seed=1), flag(1180, 770, 250, "#2f7a56", -1, seed=2))
    folk = [s.add((lady if i % 3 == 1 else noble)(x, 790 + (i % 2) * 34, i, s=.98, skin=INDIA)) for i, x in enumerate((640, 560, 1000, 1080))]
    wise = [s.add(sage(x, 836, i, flip=fl)) for i, (x, fl) in enumerate(((610, -1), (980, 1)))]
    one, two = s.add(gav(420, 836)), s.add(talhand(1180, 836, flip=-1))
    one.turn(.7, -1)
    two.turn(1, 1)
    one.walk(1.2, s.D - 1.2, x=250)
    two.walk(1.5, s.D - 1.5, x=1360)
    for i, p in enumerate(folk):
        way = -1 if i < 2 else 1
        p.turn(1.4 + i * .1, way)
        p.walk(1.8 + i * .1, 2.4, x=p.at["x"] + way * 170)
    for i, p in enumerate(wise):
        p.talk((.3, 2.6))
        p.front.hold(.3, 92, -150, .4).hold(2.7, 60, -84, .6)
        p.turn(3, -p.at["sx"])
        p.head.to(3, .6, r=13)
    s.cam((0, 0, 50, 1.22), (s.D, 0, 40, 1.08))

    # letters of peace
    s = f.shot(2, 0, 4)
    s.add(sky("gold"), sun(800, 180), drift(160, 1, 300, 10), far_hills([ROCK[4], ROCK[2]], 440, .35, 15), meadow(650))
    s.add(Node(more.tent(200, 750, 1.1, "#d9762b", "#fbf0dc") + more.tent(1400, 750, 1.1, "#2f7a56", "#7a1f2a"), depth=.9, size=1))
    a, b, c = s.at(1), s.at(2), s.at(3)
    table = Node(rect(-90, -46, 180, 14, "#7a3b22", INK, 1.6) + P("M-76 -32V6M76 -32V6", "none", INK, 10), 505, 832, size=1.2)
    one = s.add(gav(380, 830, seated=True, s=1.2, front=(76, -90), back=(-40, -60)))
    s.add(table)
    one.front.hand.add(extra(P("M0 8L-7 -56L4 -62L6 6Z", "#fbf6ea", INK, 1.2), 0, 0, 1, r=30))
    one.front.shake(.4, c, 8, .4)
    one.head.to(.4, .5, r=8)
    one.talk((a, c - .3))
    two = s.add(talhand(1190, 830, flip=-1, s=1.18))
    two.front.hold(.1, 20, -120, .1)
    for i, t in enumerate((a, a + 1.9, b + .5)):
        s.add(Node(more.scroll(0, 0), 520, 760, s=.6, o=0, size=1).to(t, .2, o=1).to(t, .8, OUT, x=800, y=470 - i * 20, r=12).to(t + .8, .8, IN, x=1090, y=690, r=0, s=.75).to(t + 1.65, .7, IN, x=1000 + i * 56, y=826, r=170 + i * 40))
        two.front.hold(t + 1.4, 90, -130, .2).hold(t + 1.75, 60, -200, .2).hold(t + 2.1, 20, -120, .3) if i < 2 else two.front.hold(t + 1.4, 90, -130, .2)
    two.head.swing("r", 9, .7, 0, c, s.D)
    two.talk((c, s.D - .2))
    two.front.hold(c + .1, 96, -190, .3).shake(c + .4, s.D, 15, .35)
    s.cam((0, -140, 60, 1.24), (a, 0, 50, 1.12), (s.D, 90, 50, 1.22))

    # nobody may hurt my brother
    s = f.shot(2, 4, 5)
    s.add(sky("dawn"), sun(1260, 180), far_hills([ROCK[1], ROCK[3]], 440, .35, 25), meadow(650, *SAND, step=92))
    for i in range(6):
        k = s.add(knight(120 + i * 270, 740 + (i % 2) * 14, i, s=.5, flip=1 if i < 3 else -1))
        k.front.hand.add(spear(220))
        k.front.hold(.1, 70, -230, .1)
    one = gav(-14, -200, s=.94, seated=True, front=(56, -90))
    s.add(war_elephant(860, 836, one, s=1.04, flip=-1))
    troop = [s.add(soldier(x, 806 + (i % 2) * 30, i, s=1, skin=INDIA)) for i, x in enumerate((230, 350, 470))] + [s.add(soldier(x, 806 + (i % 2) * 30, i + 2, s=1, flip=-1, skin=INDIA)) for i, x in enumerate((1230, 1350))]
    one.talk((.5, s.D - .4))
    one.front.hold(.4, 86, -180, .5).shake(1, s.D * .6, 12, .5)
    one.back.hold(.4, -80, -170, .5)
    for i, p in enumerate(troop):
        p.front.hand.add(spear(170))
        p.front.hold(.1, 54, -130, .1).hold(s.D * .6 + i * .1, 20, -120, .4)
        p.lean(s.D * .6 + i * .1, 14, .4)
    s.cam((0, -40, 60, 1.2), (s.D, 10, 40, 1.24))

    # the battle between the sea and the ditch
    s = f.shot(2, 5, 6)
    s.add(sky("day"), drift(160, 1, 500, 14), *[n for n in sea(450)])
    s.add(Boat(1250, 520, .4, depth=.5).to(0, 40, LINEAR, x=1150))
    s.add(meadow(610, *SAND, step=92))
    ranks = [(knight(300 + i * 150, 706 + (i % 2) * 26, i, s=.5), 1) for i in range(3)] + [(knight(1300 - i * 150, 706 + (i % 2) * 26, i + 1, s=.5, flip=-1), -1) for i in range(3)]
    foes = [(soldier(300 + i * 80, 756 + (i % 2) * 16, 4, s=.78, skin=INDIA), 1) for i in range(5)] + [(soldier(1300 - i * 80, 756 + (i % 2) * 16, 2, s=.78, flip=-1, skin=INDIA), -1) for i in range(5)]
    for i, (k, way) in enumerate(ranks):
        s.add(k)
        k.front.hand.add(spear(220))
        k.gallop(.2, 2, x=k.at["x"] + way * 170)
        k.front.hold(1, 124, -200, .4).shake(2, s.D, 14, .5 + i * .04)
        k.rear(2.6 + i * .5, -18, .3, .2)
    for i, (p, way) in enumerate(foes):
        s.add(p)
        p.front.hand.add(blade(165, .9))
        p.walk(0, 2.2, x=p.at["x"] + way * 80, pace=.5)
        p.front.hold(.8, 46, -220, .4).shake(1.6, s.D, 30, .5 + i * .03)
        p.lean(2.2, 9, .3)
    ditch = P(cr([(L, 8), (200, -6), (600, 8), (1000, -6), (1400, 8), (L + WIDE, 0), (L + WIDE, 66), (1200, 74), (700, 62), (200, 74), (L, 64)], True), lg("#7a5a34", "#1b120c"), INK, 2.4) + "".join(lump(L + 30 + i * 96, -2 + (i % 3) * 3, 54, 18, R.choice([ROCK[1], ROCK[3]])) for i in range(22))
    water = lg("#8fc0e6", "#3f6f9f")
    ditch += P(cr([(L, 26), (200, 14), (600, 27), (1000, 14), (1400, 27), (L + WIDE, 20), (L + WIDE, 50), (1200, 57), (700, 46), (200, 57), (L, 48)], True), water, "#2b4a6a", 1.4)
    for way in (-1, 1):  # up to the sea on both sides
        arm = [(800 + way * x, y) for x, y in ((640, 40), (600, -40), (560, -110), (530, -186))]
        ditch = P(rib(arm, [38, 30, 22, 14], 20), lg("#7a5a34", "#1b120c"), INK, 2) + P(rib(arm, [24, 19, 14, 9], 20), water, "#2b4a6a", 1.2) + ditch
    s.add(Node(ditch, 0, 786, size=1), dustcloud(800, 756, 900, n=40))
    s.cam((0, -60, 40, 1.1), (s.D, 40, 70, 1.3))

    # Talhand on his elephant
    s = f.shot(2, 6)
    s.add(sky("storm"), far_hills([ROCK[1], ROCK[3]], 440, .35, 35), meadow(650, *SAND, step=92))
    a, b, c = s.at(1), s.at(2), s.at(3)
    rider = talhand(-14, -200, s=.94, seated=True, front=(56, -90), back=(-40, -70))
    beast = war_elephant(760, 830, rider, "#2b4fa0", 1.12)
    around = [soldier(x, y, 2, s=.96, flip=fl, skin=INDIA) for x, y, fl in ((470, 790, 1), (1130, 790, -1), (330, 826, 1), (1270, 826, -1), (430, 846, -1), (1130, 846, 1))]
    s.add(*around[:2], beast, *around[2:])
    beast.walk(0, a, x=800)
    for i, p in enumerate(around):
        t = a + .5 + i * (b - a - 1.4) / 6
        p.front.hand.add(spear(170).to(t, .3, o=0))
        p.front.hold(t - .3, 20, -150, .3)
        p.to(t, .9, IN, r=-86 if p.at["sx"] > 0 else 86).to(t + 1.3, .8, o=.0)
    rider.head.to(a + .8, .5, r=-6).to(a + 2, .5, r=8).to(b, .6, r=14)
    rider.to(a + 1.4, .3, sx=-1).to(a + 3.2, .3, sx=1)
    rider.front.hold(a + 1, 40, -170, .4).hold(b, 24, -140, .6)
    s.add(Node(None, dust=dict(n=110, box=[-400, 330, 1500, 860], vx=420, vy=-16, sway=20, life=2.4, size=[6, 26], colors=["#e2bd8c66", "#c9a06f55", "#f3dcb855"]), o=.2).to(a, 1, o=1).to(c, 2, o=.4))
    rider.lean(c, 30, 1)
    rider.head.shut(c + 1)
    rider.to(c + 1, 1.4, r=52, x=-46, y=-206)
    s.add(Node(None, 800, 540, glow=[330, "#f0d07866"], o=0).to(c, 1, o=1))
    s.wash("#1a1030", (0, 0), (c + .8, 0), (s.D - .2, .72), (s.D, .72))
    s.cam((0, 0, 30, 1.12), (b, 0, 10, 1.16), (s.D, 0, -20, 1.5))

    # you killed your brother
    s = f.shot(3)
    s.add(sky("red"), sun(300, 200), far_hills([ROCK[4], ROCK[2]], 440, .35, 45), meadow(650, "#d9c68c", "#a9945f"))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    bier = P("M-190 0V-34H190V0M-160 0V26M160 0V26", "#a8562a", INK, 4) + cloth(cr([(-180, -36), (-170, -66), (-120, -88), (0, -84), (110, -76), (180, -46), (186, -20), (-186, -20)], True), "#2f7a56", GOLD, 18)
    s.add(Node(bier, 760, 788, size=1.2), Node(crown(0, 0, 1.3), 650, 694, size=1.6))
    weeps = s.add(gav(500, 834, seated=True, front=(18, -150), back=(4, -146), s=1.16))
    weeps.hold.swing("r", 3, 1.1, 0, 0, a + 1)
    weeps.head.to(.2, .5, r=12)
    weeps.hide(a + 1.7, .2)
    one = s.add(gav(500, 834, o=0, s=1.16))
    one.show(a + 1.65, .15)
    mum = s.add(mother(1560, 836, s=1.14, flip=-1))
    mum.walk(0, a - .1, x=1060, pace=.4)
    mum.front.hold(a - .2, 34, -190, .4).shake(a, a + 1.5, 16, .3).hold(a + 1.9, 98, -150, .3).shake(a + 2.3, b, 12, .3)
    mum.back.hold(a - .2, -30, -196, .4).shake(a, a + 1.6, 16, .33).hold(b, -40, -100, .5)
    mum.talk((a + .5, b - .1))
    one.talk((b, s.D - .4))
    one.front.hold(b, 70, -140, .4).hold(d, 90, -180, .5)
    one.back.hold(b, -66, -130, .4)
    one.head.swing("r", 7, .8, 0, b, c)
    s.add(Node(None, 700, 262, o=0, kids=[Node(None, glow=[230, "#fff0b088"]), board(0, 20, .95, True), Node(cloud(0, 90, 1.2))]).to(d, .8, o=1))
    mum.front.hold(c, 24, -146, .7)
    s.cam((0, -60, 60, 1.24), (a, 20, 50, 1.16), (s.D, 0, 30, 1.2))

    # ebony and ivory
    s = f.shot(4, 0, 1)
    s.add(*hall(560, **room))
    s.add(rug(800, 650, 1000, 210, "#14504f", "#7a3b22"))
    crew = [s.add(sage(x, y, i, seated=True, flip=fl, s=1.2, front=(70, -100), back=(46, -92))) for i, (x, y, fl) in enumerate(((290, 830, 1), (1310, 830, -1), (800, 704, 1)))]
    s.add(board(800, 806, 1.5, False))
    n = 5
    for j, (c1, c2) in enumerate((IVORY, EBONY)):
        for i, kind in enumerate(("king", "elephant", "camel", "horse", "foot")):
            t = 1.2 + i * (s.D - 3) / n + j * .4
            X, Y = (690 - i % 2 * 84, 910 + i % 2 * 84)[j], 742 + i * 25
            s.add(Node(carved(kind, c1, c2), (390, 1210)[j], 760, s=.3, o=0, sx=1 - 2 * j, size=1.3).to(t, .15, o=1).to(t, .5, OUT, y=640, s=1.1, x=(480, 1120)[j]).to(t + .55, .5, IN, x=X, y=Y, s=.86))
    for i, p in enumerate(crew):
        p.front.hand.add(Node(P("M-4 0L-3 -34L4 -44L5 0Z", "#dfe7ee", INK, 1.3) + rect(-5, 0, 11, 18, "#5a3620", INK, 1), size=1.4, r=130))
        p.front.shake(.2, s.D, 16, .36 + i * .03)
        p.head.to(.3 + i * .2, .5, r=10)
    s.cam((0, 0, 60, 1.18), (s.D, 0, 100, 1.4))

    # one king shut in on every side
    s = f.shot(4, 1, 3)
    s.add(*hall(560, **room))
    s.add(rug(800, 650, 1000, 210, "#14504f", "#7a3b22"))
    a = s.at(1)
    mum = s.add(mother(1230, 826, seated=True, flip=-1, s=1.2, front=(18, -142)))
    one = s.add(gav(360, 826, seated=True, s=1.24, front=(96, -100)))
    old = s.add(sage(800, 690, 0, s=1.04, seated=True))
    s.add(board(800, 806, 1.9, False))
    shut = s.add(Node(carved("king", *EBONY), 800, 808, size=1.4))
    ring = [("foot", 690, 744), ("horse", 800, 702), ("camel", 915, 744), ("elephant", 660, 800), ("foot", 945, 804), ("elephant", 722, 846), ("horse", 880, 848)]
    shut.to(.8, .4, x=760).to(1.6, .4, x=830)
    shut.to(2.4, .4, x=800)
    for i, (kind, x, y) in enumerate(ring):
        far = x + (220 if x > 800 else -220)
        t = .6 + i * (a - 2) / len(ring)
        s.add(Node(carved(kind, *IVORY), far, y, sx=1 if x < 800 else -1, size=1.2).to(t, .6, x=x))
        one.front.hold(t, 130 if i % 2 else 110, -80 if i % 2 else -110, .3)
    shut.swing("x", 7, .3, 0, a - 1.4, a)
    s.add(Node(None, 800, 730, glow=[210, "#fff0b055"], o=0).to(a - .4, .6, o=1).swing("s", .07, 1.2))
    shut.to(a, .8, r=0)
    one.talk((.4, a - .4))
    mum.head.to(.8, .6, r=8).to(a - .8, .6, r=15)
    mum.front.hold(a - .8, 24, -150, .5)
    mum.back.hold(a - .8, 6, -146, .5)
    old.nod(a, 10, .5)
    s.cam((0, 0, 70, 1.2), (a, 0, 90, 1.3), (s.D, 0, 90, 1.34))

    # her only comfort
    s = f.shot(4, 3)
    s.add(*hall(560, arch=(800, 380, 440), **room))
    dark = Node(rect(L, T, WIDE, HIGH, "#0d1a47"), o=0, size=.3)
    s.add(dark.to(1, 1.6, o=.6).to(3.4, 1.4, o=0).to(5.2, 1.8, o=.62))
    s.add(rug(800, 680, 900, 180, "#7c1f2c", "#1a3277"), candle(1130, 710, 1.1))
    mum = s.add(mother(540, 816, seated=True, s=1.26, front=(18, -146), back=(-40, -60)))
    mum.head.at["r"] = 12
    mum.hold.swing("r", 2, 2.2)
    s.add(board(830, 800, 1.5, True))
    mum.front.hold(1.6, 116, -80, .8).hold(3, 18, -146, .8).hold(4.6, 116, -84, .8).hold(6, 20, -148, .8)
    for i in range(3):
        s.add(Node(P("M0 -8Q6 2 0 6Q-6 2 0 -8Z", "#bfe0f3", "#4b5f74", 1), 566, 632, o=0, size=2).to(1 + i * 2, .1, o=1).to(1 + i * 2, 1.2, IN, y=720).to(2.1 + i * 2, .2, o=0))
    mum.head.shut(s.D - 2.6)
    mum.lean(s.D - 2.8, 12, 1.2)
    s.cam((0, -30, 60, 1.2), (s.D, -20, 90, 1.6))
    return f
