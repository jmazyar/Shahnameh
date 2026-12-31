"""Haftvad's worm."""
from cast import *
from sets import *
from stage import Film


def girl(x, y, **k):
    return Person(x, y, "#c4382f", "#f0c25a", "veil", female=True, **{"hatc": "#fbf0dc", "motif": "#fbf0dc", "step": 14, "front": (60, -90), "back": (44, -56), **k})


def haftvad(x, y, rich=False, **k):
    if rich:
        return Person(x, y, "#7a559c", "#f0c25a", "turban", "#4a3626", **{"hatc": "#c4382f", **k})
    return Person(x, y, "#8a5a3c", None, "cap", "#4a3626", **{"hatc": "#8d8478", "motif": "#a88a5a", **k})


def ardashir(x, y, **k):
    return Person(x, y, "#1f6f78", "#8a2433", "crown", "#241914", **{"motif": "#f0d078", "s": 1.14, **k})


def spindle():
    return Node(P("M0 -34V52", "none", INK, 5) + P("M0 -34V52", "none", "#7a4a2a", 3) + P("M-11 0Q0 -26 11 0Q0 28 -11 0Z", "#fbf6ea", INK, 1.2) + C(0, 40, 7, GOLD, INK, 1.1), size=1.5)


def small_worm(s=1):
    return Node(P(rib([(-46, 0), (-22, -14), (0, 2), (22, -12), (46, -4)], [6, 8, 9, 9, 7], 30), "#a9c94a", INK, 1.4) + C(50, -6, 10, "#c9dd6a", INK, 1.4) + C(53, -9, 2, "#111") + "".join(P(f"M{X} -14q4 8 0 16", "none", "#4f7d2a", 1.3) for X in (-24, -8, 8, 24)), s=s, wave=[7, 1, 1.3, 0, 0, 1], size=2)


def film():
    f = Film("haftvad", "#2f5a3a")
    shore = lambda: [sky("day"), sun(1250, 180), drift(160, 1, 300, 12)]

    # the girls go spinning
    s = f.shot(0, 0, 3)
    s.add(*shore(), Node(rect(L, 430, WIDE, 300, lg("#6f9cc4", "#a9cde0")) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(450, 600):.0f}q20 -9 40 0", "none", "#eef5fb", 2) for _ in range(70)), depth=.4, size=.6))
    s.add(Boat(1180, 520, .42, depth=.5).to(0, 40, LINEAR, x=1500))
    s.add(meadow(610, "#e8dfae", "#c9c68c"), Node(more.house(-60, 740, 260, 190) + more.house(260, 720, 220, 160), depth=.9, size=1))
    a, b = s.at(1), s.at(2)
    man = s.add(haftvad(330, 836, s=1.12))
    boys = [s.add(Person(420 + i * 62, 826 + (i % 2) * 24, COATS[i % 4][0], None, "cap" if i % 2 else "none", None, s=.98 - i * .06, hatc=COATS[(i + 1) % 4][1])) for i in range(7)]
    man.front.hold(.8, 90, -170, .6)
    man.talk((.8, a))
    for i, p in enumerate(boys):
        p.nod(1 + i * .25, 10, .3)
        p.walk(b - .4, 1.6, x=p.at["x"] - 900, pace=.4)
        p.turn(b - .75, -1)
    lass = s.add(girl(1700, 846, s=1.1, flip=-1, front=(30, -108), back=(-24, -104)))
    lass.walk(a - .6, 1.4, x=1040, pace=.4)
    lass.turn(b, 1)
    mates = [s.add(lady(150 + i * 120 - 700, 830 + (i % 2) * 14, i + 1, s=1.04)) for i in range(3)]
    for i, m in enumerate(mates):
        m.walk(b, s.D - b + .2, x=560 + i * 130, pace=.5)
    lass.walk(b + 1.5, s.D - b - 1.4, x=1240, pace=.5)
    s.cam((0, -80, 50, 1.16), (s.D, 60, 40, 1.16))

    # the apple
    s = f.shot(0, 3)
    tree = Node(blossom(300, 790, 560, seed=14, lean=.1) + "".join(C(x, y, 11, "#c4382f", INK, 1.2) for x, y in ((180, 330), (300, 280), (410, 350), (240, 420), (480, 430), (350, 440))), size=1)
    s.add(*shore(), far_hills(None, 430, .35, 7), meadow(650), tree)
    a, b = s.at(1), s.at(2)
    others = [s.add(lady(x, 830, n, s=1, seated=True, flip=fl, front=(60, -92), back=(44, -50))) for x, n, fl in ((1010, 1, -1), (1180, 2, -1), (1350, 4, -1))]
    for o in others:
        o.front.hand.add(spindle().swing("sx", .4, .5))
        o.back.shake(0, s.D, 9, .8)
    lass = s.add(girl(640, 840, s=1.3, seated=True, front=(60, -40)))
    apple = Node(C(0, 0, 24, "#c4382f", INK, 1.8) + P("M0 -24q4 -12 12 -14", "none", "#5a3620", 3) + P("M6 -34q16 -8 24 4q-16 8 -24 -4Z", "#5f9a5a", INK, 1), 470, 440, size=1.7)
    s.add(apple.to(.3, .7, IN, x=520, y=838).to(1.02, .3, y=838))
    lass.front.hold(1, 84, -30, .6)
    apple.to(1.6, .9, x=718, y=700)
    lass.front.hold(1.6, 52, -106, .9)
    bite_ = a + .7
    apple.to(bite_ - .5, .4, x=676, y=668)
    lass.front.hold(bite_ - .5, 26, -136, .4).hold(bite_ + .4, 78, -110, .6)
    apple.to(bite_ + .4, .6, x=745, y=692)
    apple.add(Node(C(14, -4, 11, "#fbf0dc", INK, 1.2), o=0, size=1.7).to(bite_, .1, o=1))
    crawler = small_worm(.6)
    s.add(Node(None, 770, 676, o=0, kids=[crawler]).to(bite_ + 1, .5, o=1).to(b + .8, 1, x=890, y=812))
    lass.head.to(bite_ + 1.1, .5, r=12)
    s.add(extra(more.box(0, 0, 130, 60), 890, 880, 1.1))
    lass.talk((b + .3, s.D - .8))
    lass.front.hold(b + .8, 110, -20, 1).hold(b + 2.2, 60, -150, .6)
    s.cam((0, -160, 60, 1.3), (a, -90, 60, 1.5), (s.D, -30, 80, 1.6))

    # more and more
    s = f.shot(1, 0, 4)
    s.add(*hall(560, a="#d9762b", b="#2f7a56", bg="#ecd8b0", arch=None, windows=(330, 1270)))
    s.add(rug(800, 660, 900, 180, "#8a5a3c", "#2f5a3a"))
    b, c = s.at(2), s.at(3)
    heap = Node(None, 420, 850, sy=.1, kids=[Node("".join(C(-90 + (i % 6) * 36 + (i // 6) * 18, -14 - (i // 6) * 28, 20, "#fbf6ea", INK, 1.2) + P(f"M{-104 + (i % 6) * 36 + (i // 6) * 18} {-14 - (i // 6) * 28}q14 -12 28 0", "none", "#b8a88c", 1.4) for i in range(18) if i % 6 < 6 - i // 6), size=1.2)])
    s.add(heap.to(0, b, OUT, sy=1.15))
    lass = s.add(girl(640, 836, s=1.2, seated=True))
    lass.front.hand.add(spindle().swing("sx", .5, .35).to(b, .3, o=0))
    lass.back.shake(0, b, 12, .4)
    s.add(extra(more.box(0, 0, 150, 60), 830, 850, 1.2))
    pet = Node(None, 830, 776, s=.8, kids=[small_worm()])
    s.add(pet.to(b, s.D - b, s=1.3))
    slice_ = extra(P("M-22 0Q0 24 22 0Q0 -8 -22 0Z", "#fbe9d0", "#c4382f", 3), 6, 0)
    lass.front.hand.add(Node(None, kids=[slice_], o=0).to(b, .2, o=1).to(b + 2, .2, o=0))
    lass.front.hold(b, 100, -84, .8).hold(b + 2.2, 80, -150, .7)
    lass.back.hold(b + .2, -30, -70, .5)
    folk = [s.add(haftvad(1170, 830, s=1.12, flip=-1)), s.add(lady(1300, 830, 2, s=1.06, flip=-1))]
    for i, p in enumerate(folk):
        p.head.to(c - 1 + i * .3, .5, r=9)
        p.front.hold(c - 1 + i * .3, 34, -134, .6)
        p.lean(c + 1, 10, .7)
    lass.turn(c - .2, 1)
    lass.talk((c, s.D - .4))
    s.cam((0, -80, 60, 1.24), (s.D, 60, 70, 1.32))

    # rich, and the fortress
    s = f.shot(1, 4)
    s.add(*shore(), ridge([(-240, 640), (300, 620), (620, 480), (860, 380), (1200, 370), (1460, 480), (1860, 600)], .7, 560, 118, None, 6))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(Node(more.house(-130, 0, 260, 170), 1010, 520, o=0, depth=.7, size=1.2).to(b, .6, o=1).to(b + (c - b) * .5, .5, o=0))
    s.add(Node(more.castle(-230, 0, 460, 290, more.TE, more.RD, win=((-170, -110, 90, 120, ""), (80, -110, 90, 120, ""))), 1010, 540, sy=.02, o=0, depth=.7, size=1).to(b + (c - b) * .5, .1, o=1).to(b + (c - b) * .5 + .1, 1.6, OUT, sy=1))
    s.add(meadow(690, "#d5e6a8", "#9dbb74"))
    man = s.add(haftvad(330, 836, s=1.14))
    lord = s.add(haftvad(330, 836, rich=True, s=1.14, o=0))
    man.hide(a, .5)
    lord.show(a, .5)
    lord.front.hold(a + .8, 70, -170, .6)
    guards = [s.add(soldier(x, 820 + (i % 2) * 20, i, s=1.02, o=0)) for i, x in enumerate((60, 170, 480))]
    for i, g in enumerate(guards):
        g.front.hand.add(spear(220))
        g.show(a + 1 + i * .4, .5)
    big = Worm(1050, 960, .1, -1, o=0)
    s.add(big.to(a, .4, o=1).to(a + .2, s.D - a - .6, SOFT, s=1.15, y=850))
    for i in range(3):
        t = c + .5 + i * .9
        if t + .6 < s.D:
            big.bite(t, t + .45)
    s.add(Node(None, 0, 0, o=0, kids=[extra(P("M-60 0H60Q46 40 0 42Q-46 40 -60 0Z", GOLD, INK, 2) + P(cr([(-48, 0), (-24, -24), (10, -30), (48, 0)], True), "#fffdf6", INK, 1.4), 720, 830, 1.2)]).to(c, .4, o=1))
    lord.head.to(c, .5, r=-5)
    s.cam((0, -60, 40, 1.14), (c, 40, 30, 1.08), (s.D, 100, 60, 1.24))

    # beaten
    s = f.shot(2, 0, 3)
    s.add(sky("storm"), drift(170, 1, 300, 12), ridge([(-240, 560), (300, 540), (620, 520), (860, 380), (1200, 330), (1860, 380)], .6, 560, 118, [ROCK[4], ROCK[2], ROCK[0]], 6))
    s.add(Node(more.castle(1060, 430, 420, 240, more.TE, more.RD), depth=.6, size=1), meadow(680, "#c9c68c", "#94955f"))
    a, b = s.at(1), s.at(2)
    lead = s.add(Horse(-160, 850, .8, 1, "#e9e2d6", "#8a2433", "#b9ada0", robe="#1f6f78", trousers="#c98f28", hat="crown", beard="#241914", motif="#f0d078"))
    men = [s.add(knight(-420 - i * 210, 830 + (i % 2) * 26, i)) for i in range(4)]
    lead.gallop(0, a - .2, x=560)
    for i, k in enumerate(men):
        k.front.hand.add(spear(200))
        k.gallop(0, a - .2, x=420 - i * 170 + 40, period=.5 + i * .03)
    for i in range(12):
        t = a - .5 + i * .28
        if t + .6 < s.D - 1:
            s.add(arrow(t, 1150 + (i * 47) % 200, 420, 330 + (i * 131) % 460, 800 + (i * 29) % 60, .55, drop=16))
    lead.rear(a + .5, -22, .4, .3)
    lead.to(b - .3, .25, sx=-1)
    lead.gallop(b, s.D - b, x=-300)
    for i, k in enumerate(men):
        k.to(b - .5 + i * .1, .25, sx=-1)
        k.gallop(b - .2 + i * .1, s.D - b, x=-900)
    s.cam((0, 0, 30, 1.1), (s.D, -60, 40, 1.2))

    # shelter
    s = f.shot(2, 3)
    s.add(*hall(560, a="#8a5a3c", b="#2f5a3a", bg="#ecd8b0", arch=None, windows=(300, 1300), night=True))
    s.add(rug(800, 680, 700, 150, "#8a5a3c", "#2f5a3a"), candle(800, 720, 1.2))
    a, b = s.at(1), s.at(2)
    ruler = s.add(ardashir(560, 840, seated=True, s=1.2, front=(40, -80)))
    lads = [s.add(Person(x, 836, c, None, "none", None, seated=True, s=1.14, flip=-1, front=(50, -100), hair=h)) for x, c, h in ((1010, "#d9762b", "#241914"), (1190, "#2b4fa0", "#7a3a1c"))]
    lads[0].talk((a, b - .3))
    lads[0].front.hold(a, 90, -140, .6)
    s.add(thought(800, 280, Node(None, kids=[Worm(0, 90, .46, 1)]), t=a, s=.95))
    lads[1].talk((b, s.D - .5))
    lads[1].front.hold(b, 60, -160, .5)
    ruler.head.to(b, .5, r=-7)
    ruler.front.hold(b + .6, 18, -142, .6)
    s.cam((0, 0, 60, 1.18), (s.D, -10, 70, 1.36))

    # the merchant
    s = f.shot(3, 0, 2)
    s.add(sky("gold"), sun(260, 180), drift(170, 1, 400, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 17))
    s.add(Node(more.castle(980, 700, 460, 420, more.TE, more.RD), depth=.95, size=1), meadow(690, *SAND, step=96, depth=.95))
    a = s.at(1)
    trader = s.add(Person(-60, 836, "#7a3b22", "#d9b27a", "turban", "#241914", s=1.14, hatc="#2f7a56"))
    beasts = [s.add(donkey(-330, 842)), s.add(donkey(-640, 836, load="#1f6f78"))]
    trader.walk(0, a - .2, x=880)
    for i, d in enumerate(beasts):
        d.step(0, a - .2, x=640 - i * 290)
    guard = s.add(soldier(1130, 826, 0, s=1.08, flip=-1))
    guard.front.hand.add(spear(230))
    trader.lean(a, 14, .4).lean(a + .8, 0, .4)
    trader.talk((a + .3, s.D - 1))
    trader.front.hold(a + .8, 90, -150, .6)
    guard.nod(s.D - 1.5, 12, .5)
    s.cam((0, -60, 50, 1.12), (s.D, 130, 60, 1.36))

    # wine, and the metal
    s = f.shot(3, 2, 4)
    s.add(*hall(560, a="#1f6f78", b="#c4382f", bg="#d9c3a0", night=True))
    a = s.at(1)
    s.add(candle(360, 660, 1), rug(520, 700, 620, 140))
    men = [Person(0, 0, c, None, "helmet", b_, s=1.04, seated=True) for c, b_ in (("#c4382f", None), ("#2b4fa0", "#241914"), ("#2f7a56", None))]
    for i, m in enumerate(men):
        m.at.update(x=260 + i * 170, y=820 + (i % 2) * 26)
        s.add(m)
        m.front.hand.add(extra(P("M-16 -22H16Q14 2 3 6V18H12V22H-12V18H-3V6Q-14 2 -16 -22Z", GOLD, INK, 1.4), 0, 0))
        m.front.hold(.3 + i * .3, 24, -132, .4).hold(1.4 + i * .3, 44, -40, .8)
        m.head.to(1.6 + i * .3, .9, r=12)
        m.lean(1.9 + i * .3, 9 * (-1) ** i, .8)
        m.hold.swing("r", 7, 1.3, i * .3, 2.4, s.D)
        m.talk((2.2 + i * .4, s.D - .3))
    trader = s.add(Person(900, 836, "#7a3b22", "#d9b27a", "turban", "#241914", s=1.14, flip=-1, hatc="#2f7a56", front=(50, -130)))
    trader.front.hand.add(extra(scenes.ewer(0, 0, 1, "#c4382f"), 6, 20).to(a - .3, .2, o=0))
    trader.turn(a - .3, 1)
    pot = P(cr([(-90, -100), (-104, -40), (-70, 0), (70, 0), (104, -40), (90, -100)], True), "#4a4560", INK, 2)
    s.add(fire(1160, 852, 200, 100, 7, 3, 26, o=0).to(a, .6, o=1), Node(P("M-88 -100Q0 -70 88 -100Q0 -128 -88 -100Z", "#f9a03c", "#f9d35c", 3), 1160, 800, o=0, size=1.2).to(a + 1, 1, o=1), Node(pot, 1160, 806, size=1.2), Node(None, 1160, 720, glow=[280, "#f9a03c77"], o=0).to(a + .5, 1, o=1))
    trader.walk(a, .6, x=1000, pace=.3)
    trader.front.hold(a + .4, 104, -110, .5).shake(a + 1, s.D, 14, .9)
    trader.lean(a + .4, 9, .5)
    s.add(sparks(1160, 700, 120, 260, 34, o=0).to(a + 1, .5, o=1))
    s.cam((0, -150, 60, 1.3), (a, 60, 60, 1.3), (s.D, 200, 60, 1.45))

    # the worm eats
    s = f.shot(3, 4)
    s.add(*hall(560, a="#1f6f78", b="#c4382f", bg="#d9c3a0", night=True, arch=None, windows=None))
    s.add(Node(P("M-430 0H430L380 110H-380Z", "#b98f5a", INK, 2.4) + rect(-430, -16, 860, 22, "#d9b27a", INK, 2), 1060, 800, size=1), candle(300, 690, 1.1))
    a = s.at(1)
    big = Worm(1060, 830, 1.35, -1)
    s.nodes.insert(-2, big)
    trader = s.add(Person(370, 836, "#7a3b22", "#d9b27a", "turban", "#241914", s=1.18, hatc="#2f7a56", front=(70, -150), back=(56, -140)))
    ladle = Node(P("M0 0H150", "none", INK, 9) + P("M0 0H150", "none", "#8a5a3c", 5) + P("M130 -20H206Q196 24 168 24Q140 24 130 -20Z", "#4a4560", INK, 2) + P("M134 -18Q168 -34 202 -18Q168 -6 134 -18Z", "#f9a03c", "#f9d35c", 2), 0, 0, r=0, size=1.3)
    holder = Node(None, 70, -150, kids=[ladle])
    trader.hold.kids.insert(-1, holder)
    big.bite(.3, a + .4)
    trader.walk(.6, 1, x=560, pace=.3)
    ladle.to(1.8, .8, r=24)
    pour = P(cr([(0, 0), (30, 10), (44, 60), (40, 110)]), "none", "#f08a2c", 16) + P(cr([(0, 0), (30, 10), (44, 60), (40, 110)]), "none", "#f9d35c", 7)
    s.add(Node(pour, 820, 640, o=0, sy=.6, size=1.2).to(2.4, .2, o=1).to(a - .5, .2, o=0))
    big.swing("x", 12, .16, 0, a - .5, a + .7)
    s.add(Node(None, 1000, 720, glow=[520, "#f08a2caa"], o=0).to(a - .6, 1, o=1).to(a + 1.2, .8, o=0))
    trader.walk(a - .4, .7, x=420, pace=.25)
    s.add(flash(a + .6, 1, "#fff3c0", 1))
    big.to(a + 1.9, .9, sy=.45)
    crack = "".join(P(cr([(0, 0), (math.cos(q) * 60 - 8, math.sin(q) * 60 + 8), (math.cos(q) * 130, math.sin(q) * 130)]), "none", "#fff3c0", 9) for q in (2.5, 3, 3.5, 4, 4.5))
    s.add(Node(crack, 880, 660, s=.3, o=0, size=1.4).to(a + .55, .05, o=1).to(a + .6, .5, OUT, s=1.5).to(a + 1.1, .4, o=0))
    s.add(Node(None, 1020, 760, o=0, dust=dict(n=90, box=[-240, -160, 260, 60], vy=-140, sway=70, life=1.4, size=[6, 26], colors=["#ffffff66", "#8d8478aa", "#b9ada088"])).to(a + .6, .1, o=1).to(a + 2, 1, o=0))
    s.camera = Node(x=40, y=50, s=1.12).swing("x", 14, .13, 0, a + .6, a + 1.9).swing("y", 11, .17, 0, a + .6, a + 1.9)

    # over
    s = f.shot(4)
    s.add(sky("dawn"), sun(1240, 180, 1.2), drift(170, 1, 300, 12), ridge([(-240, 560), (300, 540), (620, 520), (860, 380), (1200, 330), (1860, 380)], .6, 560, 118, None, 6))
    s.add(Node(more.castle(1060, 430, 420, 240, more.TE, more.RD), depth=.6, size=1), meadow(680))
    s.add(Node(None, 1270, 260, depth=.6, dust=dict(n=30, box=[-60, 0, 60, 20], vy=-60, sway=20, life=2.4, size=[10, 30], colors=["#5d558088"])))
    lead = s.add(ardashir(1000, 836, flip=-1, o=1))
    lead.front.hand.add(blade(165, 1.1))
    lead.front.hold(.3, 50, -240, .5)
    men = [s.add(knight(-300 - i * 230, 830 + (i % 2) * 26, i)) for i in range(4)]
    for i, k in enumerate(men):
        k.front.hand.add(more_ := extra(more.banner(0, 0, 230, COATS[i][0]), 0, 60, 1, r=0))
        k.gallop(0, 2.6 + i * .2, x=720 - i * 210, ease=OUT)
    lead.talk((.8, 3))
    s.add(petals(800, 200, 1500, 40))
    s.cam((0, -40, 40, 1.1), (s.D, 60, 50, 1.26))
    return f
