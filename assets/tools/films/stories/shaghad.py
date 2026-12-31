"""Shaghad's trap, and Rostam's last arrow."""
from cast import *
from sets import *
from stage import Film

OLD = {"beard": "#b9ada0"}


def shaghad(x, y, **k):
    return Person(x, y, "#5a1f2b", "#8fa35a", "turban", "#241914", **{"hatc": "#d9762b", "s": 1.12, **k})


def kabul(x, y, **k):
    """The King of Kabul."""
    return Person(x, y, "#7a559c", "#2f7a56", "crown", "#4a3626", **{"s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def earth(x, top, blades=True):
    """The ground cut open, with a pit full of blades."""
    d = cr([(x - 250, top - 8), (x + 250, top - 8), (x + 262, top + 160), (x + 240, top + 330), (x - 240, top + 330), (x - 262, top + 160)], True)
    o = rect(L, top, WIDE, 700, lg("#a9b87a", "#6a4a2a"), INK, 2) + "".join(lump(R.uniform(L, L + WIDE), R.uniform(top + 110, top + 420), 56, 28, R.choice([ROCK[1], ROCK[3]])) for _ in range(46)) + P(d, lg("#4a3626", "#1b120c"), INK, 3) + field(L, top + 14, x - 262, top + 70, 48, .8) + field(x + 262, top + 14, L + WIDE, top + 70, 48, .8)
    if blades:
        for i in range(9):
            o += G(P("M-7 0L-5 -120L0 -150L5 -120L7 0Z", "#dfe7ee", INK, 1.5) + P("M0 -4V-130", "none", "#8fa3b5", 1.2), f"translate({x - 212 + i * 53} {top + 334}) rotate({(-1) ** i * 7})")
    return Node(o, size=.9)


def cover(x, y, w=520):
    o = "".join(P(f"M{-w / 2 + i * w / 13:.0f} {(-1) ** i * 6}l{w / 6:.0f} {(-1) ** (i + 1) * 12}", "none", "#7a5a34", 5) for i in range(12))
    o += "".join(P(cr([(X, 6), (X + 5, -14), (X + (i * 7) % 16 - 8, -34)]), "none", ("#7fa04a", "#8fb05a", "#5f8a3a")[i % 3], 4) for i, X in ((i, -w / 2 + 6 + i * w / 40) for i in range(40)))
    return Node(o, x, y, size=1.1)


def film():
    f = Film("shaghad", "#3a2a1c")

    # the child
    s = f.shot(0, 0, 2)
    s.add(*hall(560, a="#1f6f78", b="#c98f28", night=True))
    s.add(rug(800, 620, 1000, 230), candle(400, 660, 1), candle(1200, 660, 1))
    a = s.at(1)
    dad = s.add(zal(980, 820, s=1.14, seated=True, flip=-1))
    maid = s.add(lady(560, 820, 3, s=1.08, seated=True, front=(20, -70), back=(48, -108)))
    maid.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
    maid.front.shake(.2, a - .4, 12, .42)
    maid.head.talk((.5, a - .4))
    cradle = Node(P("M-70 -30Q0 30 70 -30L60 6Q0 40 -60 6Z", "#8a5a3c", INK, 2), 770, 836, size=1.4, kids=[Node(more.baby(0, 0), 0, -30, s=.7, size=1.5, behind=True)])
    s.add(cradle.swing("r", 7, 2.2))
    sage = s.add(Person(1700, 816, "#2b4fa0", "#5d5580", "turban", "#f7f3ea", s=1.12, flip=-1, hatc="#c98f28"))
    sage.walk(a - 1, 1.5, x=1190)
    sage.talk((a + .4, s.D - .3))
    sage.front.hold(a + .4, 60, -230, .6)
    s.add(thought(800, 250, Node(flame([(0, 0), (30, -60), (-20, -120), (20, -170)], 44), -10, 90, wave=[12, .9, 1, 0, 1, 1], size=1.3), t=a + .8, s=.9, light="#c4382f88"))
    dad.head.to(a + 1, .6, r=13)
    s.cam((0, -60, 60, 1.2), (s.D, 20, 50, 1.26))

    # Kabul
    s = f.shot(0, 2)
    s.add(sky("gold"), sun(1280, 170), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 5))
    s.add(Node(more.castle(880, 680, 460, 380, more.PU, more.GR, win=((950, 550, 100, 150, ""), (1170, 550, 100, 150, ""))), depth=.85, size=.9), meadow(660, *SAND, step=96))
    boy = s.add(Person(-60, 830, "#5a1f2b", None, "none", None, s=.72))
    man = s.add(shaghad(560, 830, o=0))
    boy.walk(0, 2, x=560)
    boy.hide(2, .7)
    man.show(2, .7)
    host = s.add(kabul(1130, 826, flip=-1))
    bride = s.add(lady(1290, 830, 2, s=1.04, flip=-1))
    bride.walk(3, 1.2, x=790)
    bride.front.hold(4.2, 50, -120, .6)
    man.front.hold(4.2, 50, -120, .6)
    host.front.hold(2.8, 90, -150, .6)
    s.add(petals(800, 200, 1500, 36))
    s.cam((0, -120, 50, 1.2), (s.D, -20, 50, 1.34))

    # not my brother
    s = f.shot(1)
    s.add(*hall(560, a="#7a559c", b="#2f7a56", bg="#ecdcc0"))
    s.add(rug(800, 620, 1000, 230, "#3a2a4a", "#2f7a56"), seat(1080, 742, "#7a559c", s=1.16))
    a, b, c, d = s.at(1), s.at(2), s.at(3), s.at(4)
    host = s.add(kabul(1080, 698, flip=-1, seated=True))
    man = s.add(shaghad(700, 826))
    for i in range(2):
        p = s.add(noble(-100 - i * 150, 806, i + 1, s=1, front=(60, -130), back=(50, -120)))
        p.hold.add(extra(more.box(0, 0, 80, 50), 58, -120))
        p.walk(0, 2 + i * .4, x=300 + i * 130)
        p.turn(a + 1.4 + i * .2, -1)
        p.walk(a + 1.8 + i * .2, 2.4, x=-300)
    man.head.to(a, .6, r=-6)
    man.hold.swing("x", 1.8, .2, 0, b, c)
    man.front.hold(b, 70, -190, .4)
    man.back.hold(b, -60, -190, .4)
    man.walk(c - .5, .6, x=850, pace=.3)
    man.talk((c, s.D - .3))
    man.front.hold(c, 84, -140, .5).hold(d, 96, -180, .5)
    man.lean(d, 10, .6)
    man.back.hold(c, -30, -104, .5)
    host.head.to(d, .6, r=9)
    host.front.hold(d + .8, 16, -140, .6)
    s.wash("#1a1030", (0, 0), (c, 0), (s.D, .22))
    s.cam((0, -40, 50, 1.14), (c, 60, 60, 1.3), (s.D, 110, 60, 1.6))

    # the plan
    s = f.shot(2, 0, 2)
    s.add(*hall(560, a="#7a559c", b="#2f7a56", bg="#ecdcc0", night=True))
    s.add(rug(800, 660, 1000, 200, "#3a2a4a", "#2f7a56"), candle(800, 700, 1.1))
    a = s.at(1)
    host = s.add(kabul(1060, 820, seated=True, flip=-1, front=(40, -60)))
    man = s.add(shaghad(600, 820, seated=True, front=(40, -60)))
    guests = [s.add(noble(x, 790, n, s=1, seated=True, flip=fl)) for x, n, fl in ((380, 0, 1), (1280, 2, -1))]
    s.add(extra(scenes.fruit(0, 0), 780, 836, 1.2), extra(scenes.ewer(0, 0, 1, "#7a559c"), 880, 836, 1.1))
    host.front.hold(a - .2, 104, -110, .3)
    host.talk((a - .1, a + 1.8))
    host.lean(a - .2, 10, .3)
    stand = shaghad(600, 830, o=0)
    s.add(stand.show(a + 1, .3))
    man.hide(a + 1.1, .2)
    stand.front.hold(a + 1.2, 60, -220, .4)
    stand.talk((a + 1.2, a + 2.4))
    stand.turn(a + 2.5, -1)
    stand.walk(a + 2.9, 1.8, x=-120, pace=.38)
    for i, g in enumerate(guests):
        g.front.hold(a + .3 + i * .2, 20, -146, .4)
    s.cam((0, 0, 60, 1.18), (a, 0, 60, 1.28), (s.D, -90, 50, 1.2))

    # the pits
    s = f.shot(2, 2, 3)
    s.add(sky("night"), twinkle(), moonlight(300, 150), far_hills(more.NIGHT, 400, .35, 15))
    s.add(earth(800, 520))
    d1 = [s.add(Person(x, 512, c, None, "cap", b, s=.92, flip=fl, front=(80, -90), back=(60, -80), hatc="#8a5a3c")) for x, c, b, fl in ((440, "#8a5a3c", "#241914", 1), (1160, "#5d5580", None, -1))]
    for p in d1:
        p.front.hand.add(extra(P("M0 -70V60", "none", INK, 8) + P("M0 -70V60", "none", "#8a5a3c", 5) + P("M-14 60H14L10 96Q0 106 -10 96Z", "#8793a3", INK, 1.4), 0, 6, r=-30))
        p.hold.swing("r", 8, .9, p.seed * .3, 0, s.D * .5)
        p.front.swing("r", 18, .9, p.seed * .3 + .1, 0, s.D * .5)
    host = s.add(kabul(1370, 512, s=.98, flip=-1, front=(70, -170), back=(-28, -102)))
    top = cover(800, 520)
    s.add(top)
    top.at["sx"] = .02
    top.to(s.D * .55, 1.6, sx=1)
    s.cam((0, 20, 30, 1.1), (s.D, 0, -10, 1.2))

    # he begs for pardon
    s = f.shot(2, 3)
    s.add(sky("gold"), sun(300, 170), drift(170, 1, 700, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 5), meadow(650))
    s.add(Node(more.castle(1240, 680, 420, 340, more.PU, more.GR), depth=.7, size=.9))
    s.nodes[-1], s.nodes[-2] = s.nodes[-2], s.nodes[-1]
    a, b = s.at(1), s.at(2)
    hero = s.add(rakhsh(-260, 846, True, s=.86, **OLD))
    mates = [s.add(knight(-560 - i * 200, 820 + i * 10, i + 1, s=.7)) for i in range(2)]
    hero.gallop(0, a, x=500)
    for i, k in enumerate(mates):
        k.gallop(0, a, x=270 - i * 190)
    host = s.add(kabul(1700, 830, flip=-1, s=1.1))
    host.walk(a - 1, 1.6, x=900)
    kneel = kabul(900, 836, flip=-1, s=1.1, seated=True, front=(70, -90), back=(60, -80), o=0)
    s.add(kneel.show(a + .7, .25))
    host.hide(a + .75, .2)
    kneel.lean(a + .9, 34, .7)
    kneel.talk((a + 1.2, b - .2))
    hero.front.hold(b, 100, -110, .6)
    hero.head.to(a + 1, .5, r=9)
    kneel.lean(b + .6, 0, .7)
    kneel.front.hold(b + 1.4, 40, -190, .6)
    bad = s.add(shaghad(1160, 806, flip=-1, front=(20, -140)))
    s.cam((0, -60, 50, 1.14), (s.D, 40, 50, 1.34))

    # Rakhsh smells the earth
    s = f.shot(3, 0, 3)
    s.add(sky("day"), sun(1300, 160), drift(170, 1, 300, 12), far_hills(None, 420, .35, 25))
    s.add(trees(("cypress", 60, 540, 330), ("blossom", 1520, 540, 380), ("cypress", 1380, 530, 240)))
    ground_ = earth(1130, 560)
    s.add(ground_, Node(rect(L, 560, WIDE, 700, lg("#a9b87a", "#6a4a2a"), INK, 2) + field(L, 574, L + WIDE, 640, 48, .8), size=.8), cover(1130, 560))
    a, b = s.at(1), s.at(2)
    hero = s.add(rakhsh(-200, 566, True, s=.8, **OLD))
    hero.step(0, a - .2, x=560, period=1)
    hero.hold.to(a, .5, r=5)
    hero.hold.swing("x", 4, .16, 0, a + .3, b)
    hero.to(a + .8, .8, x=510)
    whip = Node(P(cr([(0, 0), (-30, -40), (-90, -50), (-140, -10)]), "none", INK, 5) + P(cr([(0, 0), (-30, -40), (-90, -50), (-140, -10)]), "none", "#7a3b22", 3), 0, 0, o=0, size=1.4)
    hero.front.hand.add(whip.to(b, .2, o=1))
    hero.front.hold(b, 40, -250, .4).hold(b + .8, 60, -110, .16, IN)
    hero.head.to(b, .5, r=8)
    hero.hold.to(b + .9, .3, r=-3)
    s.cam((0, -140, -60, 1.3), (a, -120, -60, 1.5), (s.D, -80, -60, 1.4))

    # the fall
    s = f.shot(3, 3)
    s.add(sky("day"), drift(170, 1, 300, 12), far_hills(None, 420, .35, 25))
    s.add(trees(("cypress", 60, 540, 330), ("blossom", 1520, 540, 380)))
    s.add(earth(800, 520))
    a, b = s.at(1), s.at(2)
    top = cover(800, 520)
    hero = s.add(rakhsh(250, 526, True, s=.74, **OLD))
    s.add(top.to(.75, .4, o=0))
    for i in range(12):
        s.add(Node(P(f"M-40 0L40 {(-1) ** i * 10}", "none", "#7a5a34", 5), 580 + i * 40, 520, o=0).to(.72, .03, o=1).to(.75, .9, IN, y=800 + (i % 3) * 20, r=(-1) ** i * 120))
    hero.gallop(0, .7, x=790)
    hero.to(.7, .6, IN, y=850)
    hero.hold.to(.75, .5, r=14)
    s.add(flash(1.25, .8, "#c4382f", .8))
    s.add(Node(None, 800, 540, o=0, dust=dict(n=60, box=[-240, -10, 240, 200], vy=-80, sway=36, life=1.5, size=[6, 22], colors=["#c9a27a88", "#8a6a4a88"])).to(1.2, .1, o=1).to(3, 1, o=0))
    hero.rider.to(1.6, 1, r=16)
    hero.rider.to(a - .4, .5, o=0)
    out = s.add(rostam(640, 800, s=1.06, o=0, **OLD))
    s.nodes.remove(out)
    s.nodes.insert(-1, out)
    out.show(a - .4, .5)
    out.front.hold(a - .2, -70, -240, .5)
    out.back.hold(a - .2, -90, -226, .5)
    out.to(a + .4, 1.6, x=520, y=650)
    out.hold.swing("r", 2.5, .6, 0, a + .4, a + 2)
    out.head.at["r"] = 10
    hero.hold.swing("r", 1, 2, 0, 3, s.D)
    bad = s.add(shaghad(1240, 514, flip=-1, s=1))
    bad.walk(b - .4, .8, x=1130, pace=.4)
    bad.front.hold(b + .2, 40, -110, .5)
    out.head.to(b, .6, r=-8)
    out.turn(b - .2, 1)
    s.wash("#7d1f14", (0, 0), (1.2, 0), (1.6, .16), (s.D, .1))
    s.cam((0, 0, 0, 1.1), (a, -40, 60, 1.2), (s.D, 20, 0, 1.4))

    # the bow
    s = f.shot(4, 0, 3)
    s.add(sky("dusk"), drift(170, 1, 300, 8), far_hills(None, 430, .35, 25), meadow(640, "#c9c68c", "#94955f"))
    a, b = s.at(1), s.at(2)
    hero = s.add(rostam(480, 826, s=1.2, seated=True, front=(40, -60), back=(-44, -50), **OLD))
    hero.lean(0, 10, .1)
    hero.talk((.2, b - .3))
    hero.front.hold(a, 90, -110, .8)
    bad = s.add(shaghad(980, 826, flip=-1))
    bad.head.to(.4, .5, r=-6)
    weapon = Node(None, 900, 700, kids=[bow(0, 0, 90, 1)], o=0)
    s.add(weapon.to(b, .3, o=1).to(b + .8, 1, x=590, y=716))
    bad.front.hold(b, 74, -120, .5).hold(b + 1.4, 30, -150, .5)
    bad.walk(b - .4, .7, x=940, pace=.3)
    bad.head.talk((b + 1.2, s.D - .1))
    bad.hold.swing("y", 5, .3, 0, b + 1.2, s.D)
    hero.front.hold(b + 1.2, 96, -100, .6)
    s.cam((0, -140, 70, 1.36), (b, -60, 60, 1.28), (s.D, -40, 60, 1.34))

    # the tree
    s = f.shot(4, 3)
    s.add(sky("dusk"), sun(260, 240), drift(170, 1, 300, 8), far_hills(None, 430, .35, 25), meadow(640, "#c9c68c", "#94955f"))
    a, b = s.at(1), s.at(2)
    bad = s.add(shaghad(960, 806))
    tree = P(rib([(0, 10), (-10, -170), (10, -330), (0, -430)], [74, 60, 52, 30], 20), "#6a4a2e", INK, 2.4) + P(cr([(-26, -110), (-20, -200), (10, -220), (30, -160), (24, -90), (0, -70)], True), "#24160e", INK, 1.8)
    for x, y, x2, y2 in ((-30, -330, -210, -470), (30, -340, 200, -480), (0, -400, -60, -580), (6, -390, 110, -570)):
        tree += P(rib([(x, y), ((x + x2) / 2 + 10, (y + y2) / 2 - 20), (x2, y2)], [30, 19, 6], 14), "#6a4a2e", INK, 2) + "".join(P(rib([(x2 * u + x * (1 - u), y2 * u + y * (1 - u)), (x2 * u + x * (1 - u) + dx, y2 * u + y * (1 - u) - 60)], [8, 2], 6), "#6a4a2e", INK, 1.2) for u, dx in ((.6, 30), (.8, -36), (1, 20)))
    s.add(Node(tree, 1130, 830, size=1.1))
    bad.head.to(0, .4, r=-6)
    bad.walk(.6, 1.3, x=1150, pace=.3)
    bad.turn(1.9, -1)
    bad.head.to(2, .4, r=8)
    hero = s.add(rostam(420, 826, s=1.2, seated=True, front=(40, -60), back=(-44, -50), **OLD))
    hero.lean(0, 8, .1)
    hero.front.hand.add(bow(0, 0, 90, 1).to(a + .5, .04, o=1))
    hero.front.hold(a - 1.2, 100, -130, .9)
    hero.back.hold(a - 1.2, 44, -128, .9)
    hero.lean(a - 1.2, -4, .9)
    s.add(arrow(a + .5, 560, 668, 1120, 640, .3, s=1.3), flash(a + .82, .5))
    bad.to(a + .85, .9, IN, r=-78, x=1260, y=836)
    hero.back.hold(a + 1, 30, -90, .5)
    hero.front.hold(b, 50, -190, .8)
    hero.head.to(b, .7, r=-11)
    hero.talk((b + .3, s.D - 1.2))
    s.cam((0, 60, 40, 1.18), (a, 0, 40, 1.12), (b, 0, 50, 1.16), (s.D, -170, 60, 1.5))

    # farewell
    s = f.shot(5)
    s.add(sky("night"), twinkle(40), moonlight(800, 170), far_hills(more.NIGHT, 440, .35, 35), meadow(640, "#6f8f88", "#46675f"))
    s.add(trees(("cypress", 100, 750, 400), ("cypress", 260, 740, 320), ("cypress", 1340, 740, 320), ("cypress", 1500, 750, 400)))
    a, b = s.at(1), s.at(2)
    for i, (x, w) in enumerate(((620, 230), (980, 330))):
        s.add(Node(rect(-w / 2, -70, w, 80, "#e9dcc2", INK, 2) + tiles(-w / 2 + 12, -58, w - 24, 56, more.TE, more.OR, "#f3e2c2", 20) + rect(-w / 2 - 12, -88, w + 24, 20, "#d9b27a", INK, 1.8), x, 780, size=1.2, kids=[Node(leopard(0, 0, 1.3) if i == 0 else P(cr([(-60, 0), (0, -40), (60, 0)]), "none", "#1f6f78", 14) + P(cr([(-60, 0), (0, -40), (60, 0)]), "none", GOLD, 4), 0, -92, size=1.4)]))
    boy = s.add(Person(-100, 830, "#2f7a56", "#d9762b", "helmet", "#4a3626", s=1.12))
    boy.walk(a, 2.4, x=390)
    boy.front.hold(b, 16, -146, .7)
    boy.head.to(b, .7, r=15)
    folk = [s.add(noble(x, 830 + (i % 2) * 12, i, s=1, flip=-1)) for i, x in enumerate((1230, 1340, 1450))]
    for i, p in enumerate(folk):
        p.nod(1.5 + i * .3, 14, .8, back=False)
    s.add(candle(510, 830, .7), candle(790, 830, .7), candle(1180, 830, .7))
    s.add(petals(800, 260, 1500, 24))
    s.cam((0, 0, 20, 1.1), (s.D, 0, 60, 1.34))
    return f
