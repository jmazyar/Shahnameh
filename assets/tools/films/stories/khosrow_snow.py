"""The last journey of Kay Khosrow."""
from cast import *
from sets import *
from stage import Film


def khosrow(x, y, **k):
    return Person(x, y, "#f0c25a", "#2b4fa0", "crown", "#8d8478", **{"s": 1.16, **k})


def plain(x, y, **k):
    """Kay Khosrow without his crown, in white."""
    return Person(x, y, "#fbf6ea", None, "turban", "#8d8478", **{"s": 1.16, "hatc": "#d9a93a", "motif": "#d9c08a", **k})


FIVE = [("#7a559c", "#f0c25a", "#4a3626"), ("#c4382f", None, "#241914"), ("#2b4fa0", "#d9b27a", None), ("#d9762b", "#2b4fa0", None), ("#2f7a56", None, "#5a3620")]


def hero(i, x, y, **k):
    robe, coat, beard = FIVE[i]
    return Person(x, y, robe, coat, "helmet", beard, **{"s": 1.04, "front": (34, -108), **k})


def angel(x, y, **k):
    a = Node(None, x, y, **k)
    a.add(Node(None, 0, -90, glow=[300, "#fff3b088"]).swing("s", .06, 2))
    wing = P(cr([(0, 0), (60, -90), (150, -130), (130, -70), (150, -40), (110, -20), (116, 10), (60, 20)], True), "#7fb0cf", INK, 1.5) + P(cr([(10, -4), (64, -62), (126, -94)]), "none", GOLD, 3) + P(cr([(14, 4), (70, -34), (120, -46)]), "none", "#c4382f", 3)
    fig = Person(0, 0, "#c4382f", "#f0c25a", "diadem", s=.8, front=(70, -150))
    for q in (-1, 1):
        fig.hold.kids.insert(0, Node(wing, 10 * q, -150, sx=q, size=1.2).swing("r", 11, 1.3))
    a.add(fig)
    a.figure = fig
    return a


def spring(x, y, s=1, **k):
    o = P(cr([(-190, 0), (-100, -30), (60, -34), (190, -8), (120, 30), (-100, 34)], True), "#8fb0cf", "#4b5f74", 2) + "".join(P(f"M{-120 + i * 46} {-6 + (i % 2) * 14}q14 -7 30 0", "none", "#eef5fb", 2) for i in range(6)) + "".join(lump(X, Y, 44, 26, R.choice(ROCK)) for X, Y in ((-200, 14), (-150, -22), (200, 6), (150, -22), (170, 28), (-150, 38)))
    return Node(o, x, y, s=s, size=1.2, **k)


def film():
    f = Film("khosrow-snow", "#2a3f6a")
    WHITE = [("#f7fafd", "#cfe0ee", "#9db8d0"), ("#eef2fa", "#c3cfe6", "#8f9fc4")]

    # sixty years
    s = f.shot(0, 0, 2)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"))
    s.add(rug(), seat(800, 742, "#1f6f78", s=1.24))
    a = s.at(1)
    ruler = s.add(khosrow(800, 695, s=1.2, seated=True, front=(56, -80), back=(-54, -70)))
    for i, x in enumerate((230, 360, 490, 1110, 1240, 1370)):
        p = s.add(noble(x, 806 + (i % 2) * 20, i, s=1.02, flip=1 if x < 800 else -1))
        p.lean(1 + i * .1, 14, .6).lean(2.4 + i * .1, 0, .6)
    s.add(thought(520, 240, portrait("helmet", None, s=1.1), t=a, s=.9))
    ruler.head.to(a, .6, r=-7)
    s.cam((0, 0, 50, 1.12), (s.D, 0, 50, 1.26))

    # one fear
    s = f.shot(0, 2)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28", night=True))
    s.add(rug(800, 640, 900, 200), candle(470, 680, 1.1))
    a, b, c = s.at(1), s.at(2), s.at(3)
    ruler = s.add(khosrow(800, 826, front=(18, -142)))
    ruler.head.to(.4, .7, r=9)
    ghosts = Node(None, kids=[portrait("crown", "#4a3626", s=1.1, x=-90), portrait("crown", "#f7f3ea", s=1.1, x=90)])
    s.add(thought(800, 250, ghosts, t=a, s=1).to(b - .6, 1.4, o=.15))
    ruler.walk(b, 1.2, x=640, pace=.5)
    ruler.turn(b - .3, -1)
    ruler.turn(c - .2, 1)
    ruler.head.to(c, .8, r=-10)
    ruler.front.hold(c, 60, -190, .8)
    ruler.back.hold(c, 44, -186, .8)
    s.add(Node(None, 640, 640, glow=[380, "#fff0b066"], o=0).to(c, 1.4, o=1))
    s.cam((0, 0, 60, 1.24), (b, 0, 40, 1.2), (s.D, -70, 50, 1.46))

    # closed doors
    s = f.shot(1, 0, 4)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28", arch=None, windows=(180, 1420)))
    gate = P(archp(-150, 0, 300, 400), "#7a3b22", GOLD, 9) + P("M0 -396V0", "none", GOLD, 4) + "".join(C(q * 90, -60 - i * 60, 7, GOLD, INK, 1) for q in (-1, 1) for i in range(4)) + C(-18, -150, 9, GOLD, INK, 1) + C(18, -150, 9, GOLD, INK, 1)
    s.add(Node(gate, 1040, 640, size=1.1), rug(700, 680, 800, 170))
    a, b, c = s.at(1), s.at(2), s.at(3)
    crew = [s.add(hero(i, 330 + i * 120, 800 + (i % 2) * 20)) for i in range(4)]
    for i, p in enumerate(crew):
        p.front.hold(.4 + i * .3, 18, -142, .6)
        p.head.swing("r", 6, 1.4, i * .25, .8, a)
        p.walk(a + .2, 1.2, x=p.at["x"] - 170, pace=.4)
    old = s.add(zal(-160, 826, s=1.14))
    big = s.add(rostam(-320, 836, s=1.18, beard="#b9ada0"))
    old.walk(a, 2, x=850)
    big.walk(a, 2, x=640)
    old.talk((b, s.D - .2))
    old.front.hold(b, 90, -170, .4).shake(b + .5, c, 14, .5).hold(c, 110, -190, .4)
    old.lean(b, 10, .5)
    big.head.to(b, .5, r=6)
    s.cam((0, -120, 50, 1.18), (a, 0, 50, 1.12), (s.D, 60, 40, 1.34))

    # the dream
    s = f.shot(1, 4)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"))
    s.add(rug(), seat(980, 742, "#1f6f78", s=1.18))
    a, b = s.at(1), s.at(2)
    ruler = s.add(khosrow(980, 698, s=1.16, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    old = s.add(zal(520, 826, s=1.14))
    big = s.add(rostam(340, 836, s=1.18, beard="#b9ada0"))
    ruler.talk((.3, a + 1))
    ruler.front.hold(.4, 80, -140, .7)
    vision = angel(730, 425, o=0, s=.95)
    s.add(vision.to(1, 1, o=1).to(b - .2, 1, o=0).swing("y", 8, 3))
    vision.figure.talk((1.8, b - .4))
    old.head.to(1.2, .6, r=-9)
    old.head.to(b, .5, r=12)
    old.front.hold(b, 60, -140, .5)
    old.back.hold(b, 44, -134, .5)
    kneel = zal(520, 832, s=1.14, seated=True, front=(60, -100), back=(48, -96), o=0)
    s.add(kneel.show(b + .8, .3))
    old.hide(b + .85, .25)
    kneel.lean(b + 1.1, 24, .7)
    s.cam((0, -20, 40, 1.14), (s.D, -40, 60, 1.34))

    # gifts, and the crown
    s = f.shot(2, 0, 2)
    s.add(sky("day"), sun(1280, 170), drift(170, 1, 300, 12), Node(more.castle(920, 680, 560, 400, more.BL, more.OR, win=((1000, 560, 110, 160, ""), (1290, 560, 110, 160, ""))), depth=.8, size=.9), meadow(650))
    a = s.at(1)
    ruler = s.add(khosrow(960, 826, flip=-1, front=(60, -120)))
    chests = [s.add(extra(more.box(0, 0, 130, 76, c), x, 846, 1.1)) for x, c in ((1090, "#7a3b22"), (1230, "#1f6f78"))]
    poor = [s.add(Person(x, 826 + d, c, None, h, b, s=z, female=h == "veil", hatc="#d9c3b0", motif="#b99762")) for x, d, c, h, b, z in ((760, 10, "#a88a5a", "veil", None, 1.02), (640, 0, "#8a7a5a", "cap", "#f7f3ea", 1.02), (690, 22, "#c9a06f", "none", None, .66), (520, 12, "#7a6a55", "veil", None, 1), (400, 0, "#9a8a6a", "cap", "#4a3626", 1.04))]
    for i, p in enumerate(poor):
        p.front.hold(.4 + i * .35, 70, -120, .5)
        p.lean(.9 + i * .35, 10, .5)
        t = .6 + i * .5
        s.add(Node(C(0, 0, 9, GOLD, INK, 1.4) + C(-14, 6, 9, GOLD, INK, 1.4) + C(12, 8, 9, "#c4382f", INK, 1.4), 890, 690, o=0, size=1.6).to(t, .1, o=1).to(t, .7, x=p.at["x"] + 60, y=700).to(t + .9, .3, o=0))
        ruler.front.hold(t, 96, -140, .2).hold(t + .24, 70, -120, .2)
    new = s.add(Person(1480, 826, "#8a5a3c", None, "none", "#4a3626", s=1.12, flip=-1))
    new.walk(a - .6, 1.2, x=1220, pace=.4)
    ruler.turn(a - .3, 1)
    crown_ = Node(crown(0, 0, 1.3), 960, 826 - 245 * 1.16, size=1.6, o=0)
    s.add(crown_.to(a + .8, .05, o=1).to(a + .9, 1.3, x=1220, y=826 - 246 * 1.12))
    bare_ = plain(960, 826, o=0)
    s.add(bare_.show(a + .6, .3))
    s.nodes.remove(crown_)
    s.add(crown_)
    ruler.hide(a + .7, .3)
    bare_.front.hold(a + .9, 96, -220, .6)
    new.lean(a + 1.6, 10, .6)
    s.cam((0, -120, 50, 1.2), (a, 60, 50, 1.2), (s.D, 160, 40, 1.4))

    # farewell
    s = f.shot(2, 2)
    s.add(sky("gold"), sun(300, 170), drift(170, 1, 700, 10))
    s.add(ridge([(-240, 640), (200, 620), (560, 540), (900, 420), (1300, 260), (1860, 180)], .55, 560, 122, WHITE + [ROCK[4]], 6), meadow(670, "#dfe8d0", "#a9c0a0"))
    a, b, c, d = s.at(1), s.at(2), s.at(3), s.at(4)
    ruler = s.add(plain(330, 826))
    crowd_ = [s.add((lady if i % 2 else noble)(140 - i * 95, 812 + (i % 3) * 16, i, s=.98)) for i in range(6)]
    old = s.add(zal(230, 836, s=1.1))
    big = s.add(rostam(90, 846, s=1.14, beard="#b9ada0"))
    crew = [s.add(hero(i, 480 - i * 95 - 560, 846, s=1.02)) for i in range(5)]
    ruler.walk(0, c - .3, x=930)
    for i, p in enumerate(crowd_):
        p.walk(.3 + i * .06, a - .3, x=p.at["x"] + 420)
        p.front.hold(a + i * .2, 16, -146, .5)
        p.turn(b + i * .35, -1)
        p.walk(b + .3 + i * .35, 3, x=-300)
    old.walk(.2, c - .6, x=720)
    big.walk(.2, c - .6, x=570)
    ruler.turn(c - .1, -1)
    ruler.front.hold(c, 80, -190, .6)
    for i, p in enumerate((old, big)):
        p.lean(c + .3, 12, .5).lean(c + 1.1, 0, .4)
        p.turn(c + 1.6 + i * .2, -1)
        p.walk(c + 1.9 + i * .2, 3, x=-200, pace=.42)
    ruler.turn(d, 1)
    ruler.walk(d + .3, s.D - d, x=1300, y=790, s=1)
    for i, p in enumerate(crew):
        p.walk(c + 1 + i * .1, s.D - c - 1, x=1090 - i * 110, pace=.45)
    s.cam((0, -140, 50, 1.2), (c, 0, 40, 1.1), (s.D, 110, 40, 1.2))

    # the last night
    s = f.shot(3)
    s.add(sky("night"), twinkle(40), moonlight(1200, 160))
    s.add(ridge([(-240, 420), (200, 340), (560, 420), (900, 300), (1300, 240), (1860, 320)], .55, 520, 122, WHITE + [more.NIGHT[0]], 6), meadow(660, "#a9bccf", "#7f97b0"))
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    s.add(spring(1130, 790, 1.05))
    ruler = s.add(plain(860, 826, flip=-1))
    crew = [s.add(hero(i, 180 + i * 112, 806 + (i % 2) * 26, s=1.0)) for i in range(5)]
    ruler.talk((a, e - .3))
    ruler.front.hold(a, 80, -150, .6).hold(b, 60, -220, .6).hold(c, 84, -170, .6).hold(d, 50, -230, .5).shake(d + .5, e - .2, 12, .6)
    for i, p in enumerate(crew):
        p.head.to(a + .5 + i * .15, .6, r=9)
        p.front.hold(b + i * .3, 18, -142, .6)
    ruler.turn(e - .2, 1)
    kneel = plain(930, 832, seated=True, front=(84, -50), back=(60, -50), o=0)
    ruler.hide(e, .3)
    s.add(kneel.show(e, .3))
    kneel.lean(e + .2, 16, .5).lean(e + 1.4, 0, .6)
    kneel.front.hold(e + 1.4, 56, -176, .7)
    kneel.back.hold(e + 1.4, 42, -172, .7)
    s.add(Node(None, 930, 720, glow=[360, "#fff0b077"], o=0).to(e + 1.4, .8, o=1))
    s.cam((0, -40, 50, 1.14), (d, -40, 50, 1.24), (s.D, 80, 50, 1.46))

    # gone
    s = f.shot(4, 0, 4)
    s.add(sky("dawn"), Node(rect(L, T, WIDE, HIGH, lg("#8f9fb8", "#e6edf5")), depth=.15, size=.3, o=0).to(s.at(2), 1.6, o=1))
    s.add(sun(800, 230, 1.2).to(s.at(2), 1.2, o=0))
    s.add(ridge([(-240, 420), (200, 340), (560, 420), (900, 300), (1300, 240), (1860, 320)], .55, 520, 122, WHITE + [ROCK[4]], 6), meadow(660, "#dfe8ee", "#b9cbd9"))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(spring(1130, 790, 1.05), Node(None, 930, 700, glow=[260, "#ffe9a0aa"]).to(.6, 1.6, o=0))
    s.add(Node(None, 930, 700, dust=dict(n=40, box=[-60, -100, 60, 100], vy=-90, sway=20, life=1.8, size=[2, 5], colors=["#ffe9a0", "#ffffff"])).to(1, 1.6, o=0))
    crew = [s.add(hero(i, 180 + i * 112, 806 + (i % 2) * 26, s=1.0)) for i in range(5)]
    sat = []
    for i, p in enumerate(crew):
        way = (-1) ** i
        p.turn(.4 + i * .2, way)
        p.front.hold(.6 + i * .2, 44, -196, .5)
        p.walk(1 + i * .1, 1.4, x=p.at["x"] + way * 90, pace=.4)
        p.turn(2.6 + i * .1, 1)
        x = (520, 640, 760, 1330, 1450)[i]
        p.walk(2.8, a - 2.4 if a > 3.8 else 1.2, x=x, pace=.35)
        robe, coat, beard = FIVE[i]
        q = Person(x, 830 + (i % 2) * 14, robe, coat, "helmet", beard, s=1.0, seated=True, flip=1 if x < 1100 else -1, o=0, front=(40, -70))
        s.add(q.show(a + .4 + i * .08, .3))
        p.hide(a + .45 + i * .08, .25)
        q.front.hold(b + i * .1, 20, -150, .5)
        q.back.hold(b + i * .1, -4, -140, .5)
        q.lean(b + .4 + i * .1, 12, .8)
        q.head.shut(c + .6 + i * .2)
        sat.append(q)
    s.add(snow(260, o=0).to(b, 1.2, o=1))
    s.add(Node(None, dust=dict(n=200, box=[-400, -300, 1700, 700], vx=-420, vy=300, life=2.2, size=[2, 6], colors=["#ffffff", "#eef4fb"]), o=0).to(b + .5, 1, o=1))
    for k in range(3):
        drift_ = P(cr([(L, 40), (0, 10 + k * 8), (300, -24), (600, 6), (900, -36), (1200, -4), (1500, -30), (L + WIDE, 20), (L + WIDE, 500), (L, 500)], True), lg("#ffffff", "#d5e2ef"), "#9db8d0", 2)
        s.add(Node(drift_, (k - 1) * 90, 960 + k * 60, size=.8).to(c - .4 + k * .4, max(1.5, s.D - c - .6 - k * .4), y=650 + k * 66))
    s.wash("#eef4fb", (0, 0), (b, 0), (s.D, .5))
    s.cam((0, -40, 50, 1.14), (b, 60, 50, 1.2), (s.D, 60, 40, 1.26))

    # nobody comes
    s = f.shot(4, 4)
    s.add(sky("day"), sun(1240, 170, 1.1), drift(170, 1, 300, 10))
    s.add(ridge([(-240, 420), (200, 340), (560, 420), (900, 300), (1300, 240), (1860, 320)], .55, 520, 122, WHITE, 6), meadow(640, "#ffffff", "#d5e2ef", flowers=False))
    a = s.at(1)
    big = s.add(rostam(560, 836, s=1.18, beard="#b9ada0"))
    old = s.add(zal(400, 830, s=1.12))
    grey = s.add(noble(740, 840, 2, s=1.08))
    big.front.hold(.5, 46, -226, .7).hold(a - .6, 30, -108, .6)
    old.front.hold(1, 40, -150, .7)
    grey.head.to(.8, .6, r=-7).to(a, .6, r=16)
    grey.front.hold(a, 24, -232, .5)
    grey.back.hold(a, -14, -232, .5)
    for i, p in enumerate((old, big, grey)):
        if p is not grey:
            p.head.to(a + .2, .6, r=15)
            p.front.hold(a + .3, 20, -196, .5)
        p.turn(a + 1.7 + i * .15, -1)
        p.walk(a + 2 + i * .15, max(2, s.D - a - 2), x=p.at["x"] - 420)
    s.add(snow(90))
    dusk = [(0, 0)]
    for k in range(2):
        t = .9 + k * 1.5
        dusk += [(t, 0), (t + .5, .5), (t + .8, .5), (t + 1.3, 0)]
    s.wash("#0d1a47", *dusk, (s.D, 0))
    s.cam((0, -60, 50, 1.2), (a, -60, 50, 1.3), (s.D, -120, 40, 1.12))
    return f
