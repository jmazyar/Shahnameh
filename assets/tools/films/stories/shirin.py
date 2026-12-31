"""Khosrow and Shirin."""
from cast import *
from sets import *
from stage import Film

MEN = 1, 2, 5, 0  # the nobles


def khosrow(x, y, age="king", **k):
    """Khosrow Parviz: a prince without a beard, a king, or old."""
    hat, beard = {"prince": ("diadem", None), "king": ("crown", "#4a3626"), "old": ("crown", "#b9ada0")}[age]
    return Person(x, y, "#2b4fa0", "#c98f28", hat, beard, **{"s": 1.14, "motif": "#f0d078", **k})


def khosrow_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#1b1822", "cloth": "#d9762b", "robe": "#c98f28", "trousers": "#2b4fa0", "beard": "#4a3626", "motif": "#f0d078", **k})


def shirin(x, y, dress="rose", **k):
    """Shirin in rose, as a queen in red and gold, or in dark blue and black, with a veil or without."""
    robe, coat, hat, veil = {"rose": ("#a8396b", None, "none", None), "queen": ("#c4382f", "#f0c25a", "diadem", None), "dark": ("#1d2b5a", "#241f30", "veil", "#1d2136"), "unveiled": ("#1d2b5a", "#241f30", "none", None)}[dress]
    return Person(x, y, robe, coat, hat, None, True, **{"s": 1.08, "motif": "#fbf0dc" if dress in ("rose", "queen") else "#6f86b8", "step": 14, "hair": "#1b1118", "hatc": veil, "front": (30, -110), "back": (-26, -106), **k})


def maryam(x, y, **k):
    """Caesar's daughter."""
    return Person(x, y, "#2f7a86", "#e9e2f0", "diadem", None, True, **{"s": 1.06, "motif": "#fbf0dc", "step": 14, "hair": "#7a4a24", "front": (30, -110), "back": (-26, -106), **k})


def tears(who, t0, t1):
    """Tears run down a face."""
    for x in (-1, 12):
        who.head.add(Node(None, x, -27, o=0, size=1, dust=dict(n=2, box=[-1, 0, 1, 1], vy=27, life=1.1, size=[1.8, 2.7], colors=["#5f9fdc", "#a9d2f2"])).to(t0, .2, o=1).to(t1, .3, o=0))
    return who


def priest(x, y, **k):
    return Person(x, y, "#fbf6ea", None, "turban", "#f7f3ea", **{"s": 1.08, "motif": "#d9c08a", "hatc": "#c98f28", "front": (34, -112), "back": (-26, -106), **k})


def panther(x, y, s=1, **k):
    """A hunting leopard with a golden collar."""
    c = "#e6b45a"
    o = P(rib([(-84, -66), (-122, -58), (-138, -92), (-124, -112)], [6, 5, 5, 6]), c, INK, 1.3)
    o += union([rib([(X, -52), (X + d, -26), (X + 2, 0)], [14, 9, 7]) for X, d in ((-68, 8), (-48, 8), (44, 5), (62, 5))] + [cr([(-88, -56), (-76, -80), (-20, -74), (40, -80), (70, -66), (54, -42), (0, -38), (-66, -40)], True), rib([(54, -66), (78, -84), (92, -94)], [24, 20, 17]), cr([(78, -108), (96, -118), (114, -108), (126, -92), (116, -82), (90, -80)], True), cr([(82, -108), (82, -122), (94, -114)], True)], c, 1.5)
    o += "".join(C(X, Y, r, "#5a3620") for X, Y, r in ((-70, -66, 3.6), (-56, -56, 3), (-42, -66, 3.8), (-26, -54, 3), (-12, -65, 3.6), (4, -54, 3), (18, -66, 3.8), (34, -56, 3), (46, -68, 3.2), (-62, -40, 2.4), (50, -42, 2.4), (90, -106, 2)))
    o += P(rib([(62, -82), (78, -66)], [6, 6]), GOLD, INK, 1.1) + C(106, -101, 2.6, "#111") + P("M112 -86l10 -2", "none", INK, 1.2)
    return Beast(o, x, y, s, **k)


def falcon():
    return P(cr([(-22, 10), (-12, -18), (0, -30), (12, -20), (10, 2), (0, 12)], True), "#8a6a4a", INK, 1.3) + P(cr([(-20, 14), (-10, -10), (2, -14), (0, 6)], True), "#5a3f2a", INK, 1.1) + C(4, -30, 8, "#8a6a4a", INK, 1.2) + P("M11 -32l8 4l-8 3Z", "#f0c25a", INK, .8) + C(6, -31, 1.7, "#111") + P("M-2 12v6M5 11v7", "none", "#d9a93a", 2.4)


def lute_for(p):
    p.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, p.top + (70 if p.seated else 84), .95, r=48))
    p.front.hold(0, 20, p.top + 72, .01)
    p.back.hold(0, 48, p.top + 34, .01)
    return p


def smoke(x, y, **k):
    return Node(None, x, y, dust=dict(n=12, box=[-4, -4, 4, 4], vx=-14, vy=-44, sway=12, life=2, size=[4, 11], colors=["#f7f3ea66", "#c9c3e655"]), **k)


def bowl(what=None):
    """A golden bowl, empty or with something in it."""
    o = P("M-60 -40C-54 0 -30 10 -18 12L-22 26H22L18 12C30 10 54 0 60 -40Z", GOLD, INK, 1.8) + vine(-46, -18, 46, -18, 8, "#7d1f14", 34)
    return o + f'<ellipse cx="0" cy="-40" rx="60" ry="15" fill="#e6bd5a" stroke="{INK}" stroke-width="1.8"/><ellipse cx="0" cy="-39" rx="52" ry="11" fill="{what or "#f6e2a4"}" stroke="{INK}" stroke-width="1"/>'


def table(x, y, s=1, **k):
    return Node(P("M-80 0L-70 -46H70L80 0H64L56 -30H-56L-64 0Z", "#7a3b22", INK, 1.8) + rect(-84, -58, 168, 14, "#8a5a3c", INK, 1.6) + vine(-74, -51, 74, -51, 4, GOLD, 24), x, y, s=s, size=1.2 * s, **k)


def cup(x=0, y=0, s=1, **k):
    return Node(P("M-14 -24C-13 -6 -6 -2 -3 0V10H-10V14H10V10H3V0C6 -2 13 -6 14 -24Z", GOLD, INK, 1.3) + P("M-13 -23H13", "none", "#8a2433", 3), x, y, s=s, size=1.5, **k)


def carry(who, thing, t, x, y, dur=.6, way=0):
    """Moves the front hand; the thing in it stays upright, or turned by `way` degrees."""
    who.front.hold(t, x, y, dur)
    thing.to(t, dur, r=way - (who.front.now("r") + who.front.lower.now("r")))
    return thing


def film():
    f = Film("shirin", "#7a2a4a")
    court, rooms = hall(560, a="#1f6f78", b="#c4382f"), hall(560, a="#2f7a86", b="#c98f28")  # drawn once, seen in several shots
    chamber, chamber_night = hall(560, a="#a8396b", b="#2b4fa0"), hall(560, a="#a8396b", b="#2b4fa0", night=True)
    hills, green = far_hills(None, 430, .35, 14), meadow(650)
    home = Node(more.castle(1080, 690, 440, 400, more.TE, more.OR, win=((1130, 560, 90, 140, ""), (1380, 560, 90, 140, ""))), depth=.85, size=.95)

    # young love
    s = f.shot(0, 0, 1)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 500, 12), hills, green)
    s.add(trees(("cypress", 160, 740, 340), ("blossom", 800, 770, 520), ("cypress", 1430, 740, 340)))
    boy = s.add(khosrow(560, 826, "prince"))
    girl = s.add(shirin(1060, 822, flip=-1))
    rose = extra(flower(0, -20, 15, "#c4382f", "#f9d35c", 6) + P("M0 -8q4 14 0 30", "none", "#2f6239", 3), 0, 0, 1)
    boy.front.hand.add(rose)
    boy.walk(0, 1.4, x=700)
    girl.walk(.1, 1.3, x=930)
    boy.front.hold(1.3, 96, -140, .6)
    girl.front.hold(1.8, 70, -136, .6)
    girl.head.to(2, .6, r=7)
    boy.talk((1.4, 3))
    s.add(petals(800, 260, 1300, 34))
    s.cam((0, 0, 40, 1.16), (s.D, 10, 60, 1.4))

    # war
    s = f.shot(0, 1, 2.45)
    s.add(sky("red"), far_hills([ROCK[4], ROCK[2]], 440, .35, 6), meadow(650, *SAND, step=96))
    s.add(Node(None, 800, 840, dust=dict(n=40, box=[-800, -40, 800, 10], vx=-50, vy=-26, life=1.6, size=[8, 24], colors=["#e8cfae66"])))
    for i in range(4):
        k = s.add(knight(-420 - i * 170, 770 + (i % 2) * 30, i, s=.52))
        k.gallop(0, s.D, x=k.at["x"] + 1150)
        k.front.hand.add(spear(210))
    for i in range(3):
        k = s.add(knight(1500 + i * 190, 770 + (i % 2) * 30, i + 1, s=.52, flip=-1))
        k.gallop(0, s.D, x=k.at["x"] - 700)
        k.front.hand.add(spear(210))
    ride = s.add(khosrow_rides(-60, 850))
    ride.front.hand.add(blade(165, 1.2))
    ride.front.hold(.1, 60, -240, .3)
    ride.gallop(0, s.D, x=760)
    a = s.at(1)
    lost = Node(crown(0, 0, 3.4), 0, 40, size=1.6).to(a + .5, .7, IN, y=230, r=80, o=0).to(a + 1.4, .05, y=-60, r=0).to(a + 1.5, .6, OUT, y=40, o=1)
    s.add(thought(1050, 250, lost, t=a - .2, s=.9))
    s.cam((0, -60, 40, 1.16), (s.D, 40, 30, 1.2))

    # the daughter of Caesar
    s = f.shot(0, 2.45, 3)
    s.add(*rooms)
    s.add(rug(), curtain(-20, 1, 640), curtain(1620, -1, 640))
    man = s.add(khosrow(690, 826))
    bride = s.add(maryam(920, 822, flip=-1))
    man.front.hold(.2, 104, -112, .5)
    bride.front.hold(.2, 104, -112, .5)
    for i, x in enumerate((360, 490, 1130, 1260)):
        (s.add(noble(x, 800 + (i % 2) * 20, MEN[i], flip=1 if x < 800 else -1)).front.hold(.3 + i * .2, 96, -156, .5).shake(.8, s.D, 10, .5))
    s.add(petals(800, 200, 1200, 40))
    s.cam((0, 0, 50, 1.24), (s.D, 0, 60, 1.34))

    # she waits
    s = f.shot(0, 3)
    s.add(*chamber_night)
    s.add(rug(800, 660, 900, 190, "#1a3277", "#7a2a4a"), candle(1040, 690, 1.05))
    girl = s.add(tears(shirin(780, 826, s=1.2, seated=True, front=(18, -140)), 1, s.D))
    girl.head.at["r"] = 10
    girl.hold.swing("r", 1.6, 2.4)
    s.add(thought(560, 300, portrait("diadem", None, s=1.1), t=.4, s=.8).to(s.D - 1.6, 1.4, o=.12))
    s.cam((0, -30, 40, 1.16), (s.D, -40, 40, 1.4))

    # the hunt
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), sun(1260, 180), drift(170, 1, 300, 12), hills, green)
    s.add(trees(("cypress", 60, 720, 320), ("blossom", 420, 730, 330), ("cypress", 1500, 720, 340)))
    go = 1780
    for i in range(6):
        k = s.add(knight(-900 + i * 230, 740 + (i % 2) * 16, i, s=.46, hat="turban"))
        k.step(0, s.D, x=k.at["x"] + 1500)
    def marcher(x, y, who, *things):
        g = Node(None, x, y, kids=[*things, who])
        who.walk(0, s.D)
        return s.add(g.to(0, s.D, LINEAR, x=x + go))
    a = s.at(1)
    king_ = s.add(khosrow_rides(-60, 846, s=.74))
    king_.step(0, s.D, x=-60 + go)
    king_.front.hold(1, 120, -150, .5)
    king_.head.talk((1, 2.6))
    for i in range(2):  # falcons on the fist
        who = Person(0, 0, ("#7a559c", "#2f7a56")[i], None, "cap", None, s=1, front=(74, -140), hatc="#c4382f")
        who.front.hand.add(extra(falcon(), 0, -8, 1.1).swing("r", 5, 1.1, i * .4))
        marcher(-330 - i * 130, 832, who)
    for i in range(2):  # leopards on chains
        cat = panther(150, 6, .98)
        cat.walk(0, s.D)
        chain = Node(P(cr([(0, 0), (60, 34), (150, 16)]), "none", INK, 5) + P(cr([(0, 0), (60, 34), (150, 16)]), "none", GOLD, 3), 72, -104, size=1.1)
        marcher(-760 - i * 300, 836, Person(0, 0, ("#d9762b", "#1f6f78")[i], None, "turban", "#241914", s=1, front=(72, -106), hatc="#2b4fa0"), cat, chain)
    who = Person(0, 0, "#fbf0dc", "#2f7a56", "turban", None, s=1, front=(70, -120))
    who.front.hand.add(Node(P("M0 0V24", "none", GOLD, 3) + P("M-16 28C-16 48 16 48 16 28Z", GOLD, INK, 1.3) + P("M-12 28C-8 14 8 14 12 28Z", GOLD, INK, 1.2), size=1.4), smoke(0, 10))
    marcher(-1230, 836, who)
    for i in range(3):  # singers with crowns
        g = lute_for(Person(0, 0, ("#c4382f", "#7a559c", "#2b4fa0")[i], "#f0c25a", "diadem", None, i == 1, s=1, motif="#fbf0dc"))
        g.front.shake(.2, s.D, 12, .42)
        g.head.talk((a, s.D))
        marcher(-1370 - i * 125, 828 + (i % 2) * 8, g)
    s.cam((0, -40, 50, 1.2), (a, 40, 50, 1.16), (s.D, -30, 40, 1.14))

    # red and gold
    s = f.shot(1, 2, 3.7)
    s.add(*chamber)
    s.add(rug(800, 660, 900, 190, "#1a3277", "#7a2a4a"))
    a = s.at(1)
    glass = P(archp(-70, 0, 140, 270), GOLD, INK, 2) + P(archp(-57, -12, 114, 244), lg("#dfeef8", "#8fb3d6"), INK, 1.4) + P("M-34 -60L20 -190M-14 -40L34 -150", "none", "#ffffff", 4)
    s.add(Node(glass, 1090, 790, size=1.1))
    maid = s.add(lady(-60, 812, 4))
    maid.walk(0, 1.3, x=560)
    maid.talk((1.2, a))
    maid.front.hold(1.2, 80, -150, .4)
    girl = s.add(shirin(840, 826))
    girl.turn(.9, -1)
    girl.front.hold(a - .9, 20, -140, .5)
    girl.turn(a, 1)
    fine = s.add(shirin(840, 826, "queen", o=0))
    girl.hide(a + 1.1, .4)
    fine.show(a + .8, .5)
    s.add(Node(None, 840, 690, glow=[300, "#ffe9a0aa"], o=0).to(a + .5, .5, o=1).to(a + 1.5, 1, o=0))
    s.add(Node(None, 840, 690, dust=dict(n=34, box=[-90, -170, 90, 120], vy=-50, sway=20, life=1.4, size=[2, 5], colors=["#ffe9a0", "#f0d078"]), o=0).to(a + .5, .4, o=1).to(a + 2, .7, o=0))
    fine.front.hold(a + 1.6, 60, -214, .6).hold(a + 2.8, 30, -110, .6)
    fine.head.to(a + 1.8, .5, r=-5)
    s.cam((0, 0, 50, 1.2), (s.D, 60, 70, 1.4))

    # on the roof
    s = f.shot(1, 3.7, 6)
    s.add(sky("day"), sun(260, 170), drift(160, 1, 480, 12), drift(250, .7, 900, 9, -1), hills, green)
    s.add(trees(("cypress", 1510, 760, 420), ("blossom", 800, 740, 300)))
    a, b = s.at(1), s.at(2)
    girl = s.add(shirin(1120, 470, "queen", s=.94, flip=-1))
    s.add(Node(more.castle(960, 780, 420, 330, more.PR, more.BL, win=((1000, 700, 80, 130, ""), (1260, 700, 80, 130, ""))), size=1.1))
    maid = s.add(lady(850, 816, 4, flip=-1))
    for i in range(2):
        k = s.add(knight(-420 - i * 180, 790 + i * 14, i, s=.52, hat="turban"))
        k.step(0, a + .6, x=250 - i * 180)
    ride = s.add(khosrow_rides(-120, 850, s=.76))
    ride.step(0, a, x=470)
    girl.walk(0, .8, x=1080)
    girl.front.hold(a - .2, 60, -220, .4).shake(a + .3, a + 1.8, 14, .5).hold(b, 80, -160, .5)
    girl.talk((a, s.D - .1))
    ride.head.to(a + .5, .5, r=-14)
    ride.front.hold(a + 1, 60, -150, .5)
    maid.turn(a, 1)
    maid.head.to(a + .2, .4, r=-10)
    s.cam((0, -60, 40, 1.12), (a, 0, 20, 1.14), (s.D, 90, -30, 1.4))

    # the nights when we wept
    s = f.shot(1, 6)
    s.add(sky("day"), drift(150, 1.1, 900, 12), far_hills(None, 560, .3, 9))
    s.add(Node(cypress(1420, 860, 460) + cypress(160, 860, 420), depth=.7, size=1))
    a, b = s.at(1), s.at(2)
    young = Node(None, 0, 60, s=.56, kids=[Node(blossom(0, 60, 420, seed=8), size=.7), khosrow(-74, 60, "prince"), shirin(74, 60, flip=-1)])
    s.add(thought(450, 296, young, t=.2, s=1).to(b, 1.2, o=.25))
    girl = s.add(tears(shirin(900, 846, "queen", s=1.7, flip=-1), a, s.D))
    girl.talk((.1, b - .2))
    girl.front.hold(.2, 80, -140, .6).hold(a, 96, -120, .4).hold(b + .1, 18, -140, .6)
    girl.back.hold(a, -70, -130, .5).hold(b + .1, -26, -106, .6)
    girl.head.to(b, .6, r=9)
    wall = tiles(L, 700, WIDE, 400, more.PR, more.BL, "#f3e2c2", 32) + rect(L, 716, WIDE, 46, "#1a3277", GOLD, 2.4) + vine(L, 739, L + WIDE, 739, 16, GOLD, 70, "#e6c36a") + merlons(L, 700, WIDE, more.BL, 52)
    s.add(Node(wall, size=.9))
    s.cam((0, -60, 10, 1.06), (s.D, 40, 60, 1.34))

    # he turns pale
    s = f.shot(2, 0, 1)
    s.add(sky("day"), drift(170, 1, 300, 12), hills, green, trees(("blossom", 330, 760, 420), ("cypress", 1380, 760, 400)))
    ride = s.add(khosrow_rides(740, 990, s=1.12))
    pale = khosrow_rides(740, 990, s=1.12, skin="#f7ece2", o=0)
    tears(ride, .5, 2)
    ride.head.to(.3, .6, r=-12).to(1.4, .8, r=8)
    ride.front.hold(1.4, 46, -128, .8)
    pale.head.at["r"], pale.front.at["r"], pale.front.lower.at["r"] = 8, ride.front.now("r"), ride.front.lower.now("r")
    s.add(tears(pale, 1.6, s.D).show(1.7, .8))
    s.cam((0, 0, 0, 1.08), (s.D, 0, -20, 1.3))

    # to the palace
    s = f.shot(2, 1, 2)
    s.add(sky("gold"), sun(300, 180), drift(170, 1, 500, 10), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 19))
    s.add(home, green, trees(("cypress", 1000, 740, 330)))
    girl = s.add(Horse(400, 836, .74, 1, "#f1eee8", "#c4382f", "#d9c8a0", robe="#f0c25a", trousers="#c4382f", hat="diadem", female=True, motif="#fbf0dc"))
    girl.step(0, s.D, x=900, y=800, s=.64)
    for i in range(2):
        m = s.add(lady(790 - i * 115, 830 - i * 14, i + 2))
        m.walk(0, s.D, x=m.at["x"] + 480)
    ride = s.add(khosrow_rides(80, 856, s=.78))
    ride.to(s.D * .25, .25, sx=-1)  # he rides on to the hunt
    ride.gallop(s.D * .25 + .3, s.D * .5, x=-900)
    s.add(dustcloud(80, 850, o=0).to(s.D * .25 + .3, .2, o=1).to(s.D * .25 + .5, s.D * .5, LINEAR, x=-880))
    s.cam((0, -120, 50, 1.2), (s.D, 80, 40, 1.24))

    # the wedding
    s = f.shot(2, 2)
    s.add(*court)
    s.add(rug(), curtain(-20, 1, 640), curtain(1620, -1, 640))
    a = s.D * .45
    man = s.add(khosrow(740, 826))
    girl = s.add(shirin(1000, 824, "queen", flip=-1))
    girl.lean(.2, 18, .5)
    down = shirin(960, 830, "queen", flip=-1, seated=True, front=(76, -30), back=(56, -30), o=0)
    girl.hide(.6, .2)
    s.add(down.show(.55, .2))
    down.lean(.7, 34, .6).lean(a - .6, 0, .5)
    man.front.hold(.9, 80, -96, .6)
    man.lean(1, 8, .6).lean(a, 0, .5)
    up = s.add(shirin(970, 824, "queen", flip=-1, o=0))
    down.hide(a, .2)
    up.show(a - .05, .2)
    man.front.hold(a + .3, 96, -112, .5)
    up.front.hold(a + .3, 110, -112, .5)
    old = [s.add(priest(x, 800, flip=g)) for x, g in ((-120, 1), (1720, -1))]
    for p, x in zip(old, (430, 1190)):
        p.walk(a - 1.2, 1.6, x=x)
        p.front.hold(a + .6, 98, -160, .5)
        p.talk((a + .5, s.D - .3))
    s.add(petals(800, 180, 900, 40, o=0).to(a + .5, .5, o=1))
    s.cam((0, 0, 60, 1.3), (s.D, 0, 50, 1.2))

    # three days
    s = f.shot(3, 0, 2)
    s.add(sky("day"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#3a5fa0")), depth=.15, size=.3, o=0))
    dark, a = s.nodes[-1], s.at(1)
    disc = sun(-200, 300)
    s.add(disc, hills)
    s.add(home, green, trees(("cypress", 880, 740, 330)))
    men = [s.add(noble(x, 800 + (i % 2) * 24, MEN[i], s=1.06, flip=g)) for i, (x, g) in enumerate(((330, 1), (470, -1), (620, 1), (750, -1)))]
    for i, m in enumerate(men):
        m.talk((.3 + i * .5, 1.2 + i * .5))
        m.front.hold(.4 + i * .3, 80, -150, .4).shake(.9 + i * .3, a, 12, .5).hold(a, 14, -112, .5)
        m.back.hold(a, 20, -96, .5)
        m.head.to(a, .3, r=7).to(a + .4, .3, r=-7).to(a + .8, .3, r=0)
        m.turn(a + .1, -1)
        m.walk(a + .5 + i * .15, s.D - a - .5, x=m.at["x"] - 700)
    day = (s.D - .3) / 3
    for i in range(3):
        t = .1 + i * day
        disc.to(t, day * .7, LINEAR, x=1700, y=300)
        disc.to(t + day * .72, .02, x=-200)
        dark.to(t + day * .55, day * .2, o=.75).to(t + day * .85, day * .15, o=0)
    s.cam((0, -120, 50, 1.2), (s.D, -40, 40, 1.12))

    # her name is not good
    s = f.shot(3, 2, 5)
    s.add(*court)
    s.add(rug(), seat(1010, 742, "#1f6f78", s=1.18))
    a, b = s.at(1), s.at(2)
    man = s.add(khosrow(1010, 698, s=1.14, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    men = [s.add(noble(-330 + i * 140, 806 + (i % 2) * 20, MEN[i], s=1.06)) for i in range(4)]
    for i, m in enumerate(men):
        m.walk(0, 1.3, x=300 + i * 135)
        m.lean(1.3, 14, .3).lean(1.8, 0, .4)
        m.lean(b + .4 + i * .1, 0, .1)
    men[3].talk((1.6, a), (a + .2, b - .2))
    men[3].front.hold(1.9, 84, -150, .5).shake(2.5, b - .2, 12, .6)
    men[2].front.hold(a, 94, -160, .5).shake(a + .6, b, 10, .5)
    s.add(thought(690, 262, portrait("diadem", female=True, s=1.45), t=1.9, s=.8).to(b, .8, o=0))
    man.head.to(b, .6, r=10)
    man.front.hold(b, 20, -106, .7)
    man.head.shut(b + .5, s.D - .5)
    s.cam((0, -60, 50, 1.2), (b, 20, 60, 1.24), (s.D, 130, 60, 1.5))

    # the bowl
    s = f.shot(3, 5, 8)
    s.add(*court)
    s.add(rug(), seat(800, 700, "#1f6f78", s=1.1))
    a, b = s.at(1), s.at(2)
    man = s.add(khosrow(800, 658, s=1.08, seated=True, front=(56, -80), back=(-54, -70)))
    men = [s.add(noble(x, 800 + (i % 2) * 20, MEN[i], s=1.06, flip=1 if x < 800 else -1)) for i, x in enumerate((330, 480, 1120, 1270))]
    s.add(table(800, 836, 1.1))
    boy = s.add(Person(-160, 826, "#d9762b", "#fbf0dc", "cap", None, hatc="#2f7a56", front=(64, -110), back=(48, -106)))
    here = 836 - 58 * 1.1 - 26 * 1.05
    dish = [Node(bowl(c), -92, 720, s=1.05, size=1.5, o=float(i == 0)) for i, c in enumerate(("#4a1a14", None, "#b3263a"))]
    boy.walk(0, 1.7, x=652)
    dish[0].to(0, 1.7, LINEAR, x=722).to(1.7, .4, x=800, y=here)
    dish[0].to(b + 1.6, .5, o=0)
    dish[1].to(0, .01, x=800, y=here).to(b + 1.2, .4, o=1).to(b + 2.6, .5, o=0)
    dish[2].to(0, .01, x=800, y=here).to(b + 2.4, .4, o=1)
    boy.front.hold(2, 34, -108, .5)
    boy.back.hold(2, -26, -104, .5)
    man.back.hold(1.7, -30, -90, .4)
    man.front.hold(1.7, 50, -60, .4)
    for i, m in enumerate(men):
        way = m.at["sx"]
        m.turn(a + i * .1, -way)
        m.front.hold(a + i * .1, 34, -186, .4)
        m.lean(a + i * .1, 9, .4).lean(b + 1.6 + i * .2, 0, .5)
        m.turn(b + 1.6 + i * .2, way)
        m.front.hold(b + 1.8 + i * .2, 30, -108, .5)
    jug = extra(scenes.ewer(0, 0, 1, "#2b4fa0"), 0, 6, 1, o=0)
    boy.front.hand.add(jug.to(b + .3, .3, o=1))
    boy.front.hold(b + .3, 96, -176, .5)
    jug.to(b + .8, .3, r=52).to(b + 2.8, .4, r=0).to(b + 3.2, .3, o=0)
    boy.front.hold(b + 3, 34, -108, .6)
    s.add(*dish)
    pour = dict(n=16, box=[-3, -4, 3, 0], vy=120, life=.5, size=[2.4, 4.6])
    s.add(Node(None, 790, 668, o=0, dust=dict(pour, colors=["#8fc0e6", "#cfe6f6"])).to(b + 1.1, .1, o=1).to(b + 1.8, .1, o=0), Node(None, 790, 668, o=0, dust=dict(pour, colors=["#b3263a", "#d8566a"])).to(b + 2, .1, o=1).to(b + 2.8, .1, o=0))
    s.add(Node(None, 800, here - 40, glow=[150, "#ffe9a099"], o=0).to(b + 2.6, .6, o=1), smoke(800, here - 44, o=0).to(b + 2.8, .4, o=1))
    s.cam((0, 0, 50, 1.16), (a, 0, 60, 1.26), (b, 0, 80, 1.3), (s.D, 0, 90, 1.5))

    # is this the same bowl?
    s = f.shot(3, 8)
    s.add(*court)
    s.add(rug(), seat(1180, 742, "#1f6f78", s=1.18))
    a, b, c = s.at(2), s.at(3), s.at(4)
    girl = s.add(shirin(1560, 800, "queen", flip=-1))
    man = s.add(khosrow(1000, 826, flip=-1, front=(70, -140)))
    s.add(table(790, 820, 1.05), Node(bowl("#b3263a"), 790, 731, s=1.05, size=1.5), Node(None, 790, 690, glow=[130, "#ffe9a077"]), smoke(790, 690))
    men = [s.add(noble(250 + i * 130, 806 + (i % 2) * 20, MEN[i], s=1.06)) for i in range(4)]
    man.talk((.1, a - .3), (a, c - .2))
    man.front.hold(.1, 104, -104, .5).hold(a, 80, -170, .6)
    s.add(thought(620, 250, Node(bowl("#4a1a14"), 0, 60, s=1.3, size=1.5), t=a + .3, s=.8).to(b, .8, o=0))
    girl.walk(b - 1, 1.4, x=1140)
    man.back.hold(b, -90, -120, .6)
    man.front.hold(b, 60, -110, .6)
    man.turn(b + .5, 1)
    man.front.hold(b + .6, 74, -112, .5)
    girl.front.hold(b + .4, 70, -112, .5)
    man.back.hold(b + .6, -34, -100, .5)
    man.turn(c - .3, -1)
    for i, m in enumerate(men):
        m.head.to(a + .6 + i * .2, .5, r=8)
        m.lean(c + i * .1, 22, .6)
        m.front.hold(c + i * .1, 20, -128, .5)
    s.cam((0, -20, 50, 1.24), (b, 40, 50, 1.2), (s.D, 0, 50, 1.16))

    # jealous
    s = f.shot(4, 0, 1)
    s.add(*rooms)
    s.add(rug(560, 660, 900, 180, "#1f3f4a", "#c98f28"))
    man = s.add(khosrow(470, 806, seated=True, front=(70, -90)))
    wife = s.add(maryam(720, 806, flip=-1, seated=True, front=(60, -90)))
    s.add(extra(scenes.fruit(0, 0), 600, 826, 1.2))
    man.talk((.3, s.D * .4))
    wife.talk((s.D * .45, s.D * .8))
    man.front.hold(.4, 96, -120, .6).shake(1, s.D * .4, 9, .7)
    wife.front.hold(s.D * .5, 70, -124, .5)
    s.add(Node(rect(1110, T, 70, HIGH, "#c98f28", INK, 2) + vine(1145, T, 1145, T + HIGH, 20, "#7d1f14", 80), size=.9))
    girl = s.add(shirin(1500, 832, "queen", flip=-1))
    girl.walk(0, 1.2, x=1270)
    girl.front.hold(1.6, 16, -138, .5)
    girl.head.to(1.8, .5, r=9)
    girl.turn(s.D - 1.3, 1)
    s.cam((0, -60, 50, 1.12), (s.D, 200, 60, 1.36))

    # the cup
    s = f.shot(4, 1, 2)
    s.add(*chamber_night)
    s.add(rug(800, 660, 900, 180, "#1a2350", "#3a1a3a"))
    s.add(candle(1010, 690, 1))
    wife = s.add(maryam(1130, 826, seated=True, front=(70, -56)))
    wife.head.to(.3, .6, r=8)
    s.add(table(930, 836, .8))
    girl = s.add(shirin(330, 832, "queen"))
    glass = cup(0, 0, 1)
    girl.front.hand.add(glass)
    girl.walk(0, s.D * .42, x=800, pace=.8)
    carry(girl, glass, 0, 56, -120, .01)
    carry(girl, glass, s.D * .4, 102, -76)
    glass.to(s.D * .55, .1, o=0)
    girl.front.hold(s.D * .62, 26, -110, .5)
    s.add(cup(914, 780, 1.1, o=0).to(s.D * .54, .1, o=1))
    girl.turn(s.D * .66, -1)
    girl.walk(s.D * .7, s.D * .3, x=560, pace=.7)
    s.wash("#0b0f2a", (0, .25), (s.D * .6, .3), (s.D, .92))
    s.cam((0, 0, 50, 1.22), (s.D, 120, 70, 1.5))

    # the golden rooms
    s = f.shot(4, 2)
    s.add(*hall(560, a="#c98f28", b="#a8396b", bg="#f0d078"))
    s.add(rug(800, 650, 1000, 200, "#c98f28", "#7a2a4a"), seat(800, 742, "#8a2433", s=1.24))
    girl = s.add(shirin(800, 695, "queen", s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    for i, x in enumerate((330, 470, 1130, 1270)):
        m = s.add(lady(x, 806 + (i % 2) * 16, (2, 4, 4, 2)[i], flip=1 if x < 800 else -1))
        m.lean(.6 + i * .2, 14, .6).lean(1.8 + i * .2, 0, .6)
    girl.head.to(1.6, .8, r=9)
    girl.front.hold(1.6, 36, -66, .8)
    s.add(candle(610, 790, .9), candle(990, 790, .9))
    s.cam((0, 0, 40, 1.08), (s.D, 0, 60, 1.5))
    return f
