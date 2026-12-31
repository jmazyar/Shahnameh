"""Ferdowsi mourns his son."""
from cast import *
from sets import *
from stage import Film


def poet(x, y, **k):
    """Ferdowsi, sixty-five years old."""
    return Person(x, y, "#fbf6ea", "#2b4fa0", "turban", "#f7f3ea", **{"hatc": "#d9a93a", "motif": GOLD, "s": 1.14, **k})


def son(x, y, **k):
    return Person(x, y, "#1f6f78", "#e6bf73", "turban", "#241914", **{"hatc": "#1f6f78", "motif": "#f0d078", "s": 1.16, **k})


def pen(**k):
    return extra(P("M0 8L-7 -56L4 -62L6 6Z", "#7a4a2a", INK, 1.2), 0, 0, 1, r=30, **k)


def desk(x, y=836, s=1.25):
    """His low desk with the great book on it."""
    return Node(P("M-100 -50H100L118 10H-118Z", "#a8562a", INK, 1.8) + vine(-100, -20, 100, -20, 12, GOLD, 46), x, y, s=s, size=1.4, kids=[Node(more.book(0, 0), 0, -72, size=1.5)])


def doorway(top, low):
    """An open door, with the sky behind it."""
    d = archp(1160, 566, 210, 390)
    return Node(P(d, lg(top, low), GOLD, 9) + clip(d, field(1150, 500, 1380, 562, 44, .8)), size=1)


def cushion(x, y, turban_=True):
    """The son's red cushion, with his turban on it."""
    o = P(cr([(-80, -30), (0, -46), (80, -30), (72, 26), (-70, 26)], True), "#c4382f", INK, 1.7) + vine(-60, -6, 60, -6, 12, GOLD, 40)
    if turban_:
        o += G(P(cr([(-24, 8), (-27, -12), (0, -28), (26, -12), (22, 8), (0, 14)], True), "#fbf6ea", INK, 1.4) + P("M-16 4Q-8 -14 8 -22M-2 8Q4 -8 18 -14", "none", "#9c8a78", 1.2) + P("M-3 -26L3 -46L8 -26Z", "#1f6f78", INK, 1), "translate(0 -46) scale(1.3)")
    return Node(o, x, y, size=1.5)


def grave(x, y):
    """A low mound with a carved stone, and tulips."""
    o = P(cr([(-170, 20), (-130, -24), (0, -42), (130, -24), (170, 20)], True), lg("#c9b48a", "#9a8258"), INK, 1.8)
    o += rect(-196, -96, 40, 118, "#dfe3ea", INK, 1.8) + P(archp(-196, -92, 40, 34), "#dfe3ea", INK, 1.6) + shamseh(-176, -66, 13, 10)
    o += "".join(P(f"M{X} {Y}v-22", "none", "#3f7a4a", 2.4) + P(f"M{X - 7} {Y - 36}q7 -8 14 0q0 14 -7 16q-7 -2 -7 -16Z", "#c4382f", INK, 1) for X, Y in ((-90, -14), (-40, -24), (16, -26), (70, -20), (116, -8)))
    return Node(o, x, y, size=1.3)


def tears(s, x, y, *times):
    for t in times:
        s.add(Node(P("M0 -8Q6 2 0 6Q-6 2 0 -8Z", "#bfe0f3", "#4b5f74", 1), x, y, o=0, size=2).to(t, .1, o=1).to(t, 1.2, IN, y=y + 90).to(t + 1.1, .2, o=0))


def film():
    f = Film("ferdowsi-son", "#3a4a7a")
    study = dict(a="#1f6f78", b="#2b4fa0", bg="#f3e2c2")
    carpet_ = lambda: rug(800, 660, 1100, 210, "#1a3277", "#5a2a52")

    # he stops telling of kings
    s = f.shot(0)
    s.add(*hall(560, night=True, **study))
    s.add(carpet_(), candle(1130, 720, 1.1))
    man = s.add(poet(640, 830, s=1.28, seated=True, front=(104, -80), back=(-40, -60)))
    man.head.at["r"] = 9
    man.front.hand.add(pen())
    man.front.shake(0, 2.4, 8, .4)
    s.add(desk(840))
    for i, (x, hat, beard) in enumerate(((610, "crown", "#8d8478"), (800, "leopard", "#7a3a1c"), (990, "crown", "#241914"))):
        s.add(thought(x, 290 - (i == 1) * 30, portrait(hat, beard, s=.95), s=.72).to(1.8 + i * .4, 1.2, o=0))
    man.front.hold(2.6, 70, -66, .7)
    man.head.to(3, .8, r=14)
    s.cam((0, 0, 40, 1.14), (s.D, -40, 80, 1.42))

    # many years, one book
    s = f.shot(1, 0, 2)
    s.add(*hall(560, **study))
    s.add(Node(rect(L, T, WIDE, HIGH, "#0d1a47"), o=0, size=.3).swing("o", .45, s.D / 2, .75))
    s.add(carpet_(), candle(1180, 720, 1.1))
    man = s.add(poet(560, 830, s=1.24, seated=True, front=(104, -80), back=(-40, -60)))
    man.head.at["r"] = 9
    man.front.hand.add(pen())
    man.front.shake(0, s.D, 8, .4)
    s.add(desk(760))
    for i in range(12):
        s.add(Node(more.scroll(0, 0), 790, 730, s=.4, o=0, size=1).to(.4 + i * s.D / 14, .15, o=1).to(.4 + i * s.D / 14, .8, OUT, x=970 + (i % 2) * 74, y=826 - (i // 2) * 24, s=.72, r=84 + (i * 7) % 13))
    man.back.hold(s.D * .6, 18, -148, .7)
    s.cam((0, -60, 60, 1.24), (s.D, 20, 60, 1.24))

    # the grave
    s = f.shot(1, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 8), far_hills([ROCK[4], ROCK[2]], 440, .35, 5), meadow(640, "#b9c48c", "#8a9c68"))
    s.add(trees(("cypress", 1130, 770, 520), ("cypress", 1290, 760, 400), ("cypress", 150, 750, 360)), grave(930, 800))
    man = s.add(poet(180, 830, front=(20, -120)))
    man.hold.at["r"] = 7
    man.walk(0, 2.6, x=560, pace=.95)
    man.head.to(1.6, .8, r=14)
    man.hide(3, .3)
    down = s.add(poet(610, 830, seated=True, o=0, front=(60, -80), back=(-30, -60)))
    down.show(3, .3)
    down.head.at["r"] = 12
    down.lean(3.3, 12, .8)
    down.front.hold(3.6, 100, -40, .8)
    s.cam((0, -120, 50, 1.2), (s.D, 0, 70, 1.4))

    # it was my turn to go
    s = f.shot(2, 0, 2)
    s.add(sky("night"), twinkle(36), moonlight(1240, 180), far_hills(more.NIGHT, 440, .35, 5), meadow(640, "#7fa58c", "#4f7d6c"))
    s.add(trees(("cypress", 1230, 770, 480), ("cypress", 150, 750, 360)), grave(960, 800))
    a = s.at(1)
    man = s.add(poet(620, 830, s=1.22, seated=True, front=(84, -70), back=(-30, -60)))
    man.talk((.3, s.D - .5))
    man.front.hold(.4, 34, -110, .6).hold(1.8, 100, -90, .6).hold(a, 26, -112, .7)
    man.head.to(a, .7, r=12)
    soul = s.add(poet(620, 830, s=1.22, seated=True, o=0, front=(34, -110), back=(-20, -100)))
    soul.to(a + .2, .8, o=.42).to(a + .4, s.D - a, y=560)
    soul.to(s.D - .9, .8, o=0)
    tears(s, 646, 640, 1.2, a + .6)
    s.cam((0, 0, 60, 1.24), (s.D, -40, 50, 1.4))

    # he hurries after him
    s = f.shot(2, 2, 4)
    s.add(sky("dawn"), sun(1260, 230, 1.4), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[0]], 440, .35, 15), meadow(620))
    road = P(cr([(L, 860), (300, 780), (760, 740), (1100, 690), (1300, 636), (1330, 640), (1190, 716), (900, 800), (560, 880), (300, 1010), (L, 1030)], True), lg("#f6e6c4", "#e2c795"), "#b99762", 1.6)
    s.add(Node(road, depth=.9, size=.8), Node(None, 1290, 560, glow=[300, "#fff6c0aa"]))
    a = s.at(1)
    young = s.add(son(760, 770, s=.9))
    young.walk(0, s.D, x=1290, y=650, s=.42)
    man = s.add(poet(150, 834, s=1.14, front=(70, -130)))
    man.hold.at["r"] = 8
    man.walk(0, a, x=430, pace=.44)
    man.front.hold(.4, 92, -170, .6)
    man.walk(a, s.D - a, x=690, y=806, pace=.5)
    man.talk((a, s.D - .4))
    man.back.hold(a, 74, -150, .6)
    s.cam((0, -190, 60, 1.3), (s.D, 90, 40, 1.3))

    # you always held my hand
    s = f.shot(2, 4, 6)
    s.add(sky("gold"), sun(300, 170), drift(170, 1, 600, 10), far_hills(None, 440, .35, 25), meadow(640))
    s.add(trees(("blossom", 1080, 760, 480), ("cypress", 250, 740, 340), ("cypress", 1440, 740, 360)))
    a = s.at(1)
    man = s.add(poet(240, 830, front=(66, -112)))
    young = s.add(son(400, 836, back=(-66, -108), front=(40, -104)))
    for i in range(3):
        s.add(Node(lump(0, 0, 54, 24, ROCK[4]), 640 + i * 90, 846 - i % 2 * 8, size=1.2))
    man.walk(.2, a - .4, x=650, pace=.8)
    young.walk(.2, a - .4, x=810, pace=.8)
    young.turn(a * .4, -1)
    young.back.hold(a * .4, 66, -108, .3)
    young.turn(a * .75, 1)
    young.back.hold(a * .75, -66, -108, .3)
    young.back.hold(a - .1, -30, -100, .4)
    young.walk(a, s.D - a, x=1560, pace=.5)
    young.to(s.D - 1.2, .9, o=0)
    man.front.hold(a, 96, -160, .5)
    man.talk((a, s.D - .3))
    man.lean(a + .4, 9, .6)
    s.cam((0, -160, 50, 1.24), (a, 0, 50, 1.24), (s.D, 90, 50, 1.2))

    # young friends
    s = f.shot(2, 6)
    s.add(sky("dawn"), sun(800, 210, 1.4), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[0]], 430, .35, 35), meadow(620))
    s.add(trees(("blossom", 300, 760, 460), ("blossom", 1320, 760, 440)))
    pals = [s.add(Person(x, 800, robe, coat, "turban", None, s=1.04, flip=fl, hatc=h)) for x, robe, coat, h, fl in ((640, "#a8396b", "#2f7a56", "#d9762b", 1), (960, "#d9762b", "#7a559c", "#c4382f", -1))]
    young = s.add(son(800, 830, s=1.1))
    for i, p in enumerate(pals):
        p.front.hold(.4, 72, -150, .5)
        p.talk((.5 + i, 1.6 + i))
        p.turn(2, 1)
    young.turn(.4, -1)
    young.turn(1.4, 1)
    for i, p in enumerate((pals[0], young, pals[1])):
        p.walk(2.3, s.D - 2.3, x=(740, 800, 860)[i], y=640, s=.4, pace=.4)
    s.add(Node(None, 800, 560, glow=[360, "#fff6c0bb"], o=.3).to(2, s.D - 2, o=1))
    s.cam((0, 0, 50, 1.3), (s.D, 0, 10, 1.4))

    # he grew angry, and turned his back
    s = f.shot(3, 0, 3)
    s.add(*hall(560, **study))
    s.add(doorway("#f0c9b0", "#f9ecc4"), rug(700, 680, 900, 180, "#1a3277", "#5a2a52"))
    a, b = s.at(1), s.at(2)
    man = s.add(poet(470, 830, s=1.18))
    young = s.add(son(760, 830, flip=-1, s=1.18))
    man.front.hold(.4, 74, -130, .6)
    man.talk((.4, a - .3))
    young.head.to(.5, .5, r=9)
    young.talk((a, b))
    young.front.hold(a, 94, -160, .3).shake(a + .3, b, 18, .33).hold(b, 40, -104, .3)
    young.lean(a, 8, .3).lean(b - .1, 0, .3)
    man.front.hold(a, 30, -112, .5)
    young.turn(b, 1)
    young.walk(b + .7, 1.7, x=1262, y=616, s=.84, pace=.4)
    young.to(b + 2.4, .6, o=0)
    man.front.hold(b + .8, 92, -166, .5).hold(b + 2.6, 30, -106, .8)
    man.head.to(b + 2.6, .6, r=12)
    s.cam((0, -140, 60, 1.34), (b, -60, 50, 1.3), (s.D, 60, 40, 1.2))

    # his sorrow stayed
    s = f.shot(3, 3, 4)
    s.add(*hall(560, night=True, **study))
    s.add(doorway("#1f3f8c", "#4a76b4"), rug(700, 680, 900, 180, "#1a3277", "#5a2a52"))
    s.add(cushion(850, 806), candle(1010, 720, 1))
    man = s.add(poet(600, 830, s=1.24, seated=True, front=(18, -148), back=(-10, -100)))
    man.head.at["r"] = 13
    man.hold.swing("r", 2.4, 1.6)
    man.front.hold(s.D * .5, 100, -70, .8)
    tears(s, 628, 640, .6, 2.2, 3.8)
    s.cam((0, 0, 60, 1.3), (s.D, -40, 90, 1.6))

    # he has reached the light
    s = f.shot(3, 4)
    s.add(sky("gold"), Node(None, 1000, 300, glow=[700, "#fff8d8cc"]), sun(1000, 220, 1.6))
    s.add(Node(cloud(0, 0, 2.6), 300, 700, size=2.6, depth=.8).swing("x", 14, 7), Node(cloud(0, 0, 2.4, -1), 1330, 700, size=2.4, depth=.8).swing("x", -14, 6))
    s.add(ridge([(560, 700), (700, 620), (900, 584), (1150, 584), (1400, 620), (1840, 700)], .85, 420, 110, [ROCK[4], ROCK[0]], 4), Node(P(cr([(560, 760), (760, 680), (1060, 650), (1400, 670), (1900, 700), (1900, 1100), (560, 1100)], True), lg("#d9efb4", "#9dc97f"), INK, 1.6) + field(700, 720, 1860, 900, 60, .95), depth=.95, size=.8))
    s.add(Node(blossom(1330, 760, 440, seed=6), size=1))
    a, b = s.at(1), s.at(2)
    s.add(rug(1130, 742, 420, 84, "#c4382f", "#c98f28"), cushion(1210, 796, False))
    young = s.add(son(960, 816, flip=-1))
    spot = cushion(1080, 806, False)
    young.turn(.4, 1)
    young.front.hold(.8, 90, -80, .5).hold(2, 40, -104, .5)
    young.lean(.8, 14, .5).lean(2, 0, .5)
    s.add(spot.to(.9, .9, OUT, x=1080, y=800))
    young.turn(a - .3, -1)
    young.walk(a, .9, x=880, pace=.45)
    young.front.hold(a + 1, 44, -196, .6).hold(b, 30, -106, .5)
    young.head.swing("r", 5, 2, 0, a, b)
    young.back.hold(b + .3, 34, -108, .5)
    young.head.to(b + .3, .5, r=7)
    man = s.add(poet(180, 842, s=.62, front=(60, -120)))
    man.hold.at["r"] = 8
    man.walk(0, s.D, x=430, y=828, pace=1)
    s.add(petals(1000, 300, 1300, 40))
    s.cam((0, 230, 30, 1.3), (a, 100, 30, 1.2), (s.D, 0, 30, 1.12))

    # he went alone
    s = f.shot(4)
    s.add(*hall(560, night=True, **study))
    s.add(carpet_(), candle(370, 720, 1.1))
    a, b = s.at(1), s.at(2)
    man = s.add(poet(570, 830, s=1.24, seated=True, front=(60, -76), back=(-40, -60)))
    s.add(cushion(900, 800))
    shade = s.add(son(900, 830, seated=True, s=1.2, flip=-1, o=.5))
    shade.to(a, b - a + .8, o=0)
    man.talk((.2, b + 1))
    man.front.hold(.3, 92, -120, .6).hold(a + .6, 70, -70, .7)
    man.head.to(b, .6, r=13)
    s.cam((0, 0, 60, 1.26), (s.D, 0, 70, 1.42))

    # the prayer
    s = f.shot(5)
    s.add(sky("night"), twinkle(40), far_hills(more.NIGHT, 440, .35, 5), meadow(640, "#6f9a88", "#4a7468"))
    s.add(trees(("cypress", 1230, 770, 480), ("cypress", 150, 750, 360)))
    for k in range(5):  # soft edges: narrow beams within wide ones
        s.add(Node(P(f"M{920 - k * 26} -120H{1000 + k * 26}L{1080 + k * 38} 830H{840 - k * 38}Z", "#fff3c4", "none", 0), o=0, size=.4).to(1.2 + k * .2, 2, o=.09))
    s.add(grave(960, 800))
    s.add(Node(None, 960, 760, glow=[330, "#fff0b099"], o=0).to(1.2, 2, o=1))
    s.add(Node(None, 620, 690, glow=[250, "#fff0b088"], o=0).to(s.D * .5, 1.6, o=1))  # and on his own dark place
    man = s.add(poet(620, 830, s=1.22, seated=True, front=(30, -120), back=(6, -112)))
    man.front.hold(.4, 58, -180, .8)
    man.back.hold(.4, 42, -176, .8)
    man.head.to(.4, .8, r=-8)
    man.head.shut(.8)
    man.talk((1.2, s.D - .8))
    s.cam((0, 0, 40, 1.2), (s.D, 0, 50, 1.34))

    # he takes up his pen again
    s = f.shot(6, 0, 2)
    s.add(*hall(560, night=True, **study))
    s.add(carpet_(), candle(1130, 720, 1.1), cushion(330, 790))
    a = s.at(1)
    man = s.add(poet(600, 830, s=1.26, seated=True, front=(60, -70), back=(-40, -60)))
    s.add(desk(800))
    man.head.at["r"] = 13
    man.head.to(a - .4, .6, r=3).to(a + 1.4, .6, r=9)
    man.front.hand.add(pen(o=0).to(a + .3, .2, o=1))
    man.front.hold(a - .2, 110, -70, .5).hold(a + .4, 90, -120, .4).hold(a + 1, 104, -80, .4).shake(a + 1.4, s.D, 8, .4)
    s.add(thought(850, 270, portrait("crown", "#241914", s=1.05), t=a + 1.6, s=.95))
    s.cam((0, -60, 60, 1.24), (s.D, 0, 50, 1.26))

    # the book is finished
    s = f.shot(6, 2)
    s.add(*hall(560, arch=(800, 460, 460), windows=(), **study))
    s.add(Node(None, 800, 300, glow=[420, "#fff6c099"]), carpet_())
    man = s.add(poet(540, 830, s=1.24, seated=True, front=(100, -80), back=(-40, -60)))
    man.front.hand.add(pen().to(1.4, .3, o=0))
    man.front.shake(0, 1.1, 8, .4)
    s.add(desk(760), Node(None, 760, 740, glow=[260, "#fff0b0aa"], o=0).to(1.4, 1, o=1))
    for i in range(14):
        s.add(Node(more.scroll(0, 0), 1000 + (i % 2) * 78, 830 - (i // 2) * 22, s=.72, r=84 + (i * 7) % 13, size=1))
    man.front.hold(1.5, 104, -66, .6).hold(2.6, 34, -110, .8)
    man.head.to(1.6, .6, r=6).to(2.8, .8, r=-5)
    s.add(petals(800, 260, 1100, 34))
    s.cam((0, -40, 70, 1.36), (s.D, 0, 40, 1.14))
    return f
