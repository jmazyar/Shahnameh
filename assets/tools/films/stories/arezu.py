"""Arezu, the jeweller's daughter."""
from bahram_dragon import bahram, bahram_rides, hidden, messenger
from cast import *
from sets import *
from stage import Film


def mahyar(x, y, **k):
    return Person(x, y, "#c98f28", "#2f7a56", "turban", "#f7f3ea", **{"s": 1.12, **k})


def arezu(x, y, harp=False, **k):
    if harp:
        k = {"seated": True, "front": (92, -66), "back": (60, -54), **k}
    p = lady(x, y, 0, **{"s": 1.14, **k})
    if harp:
        p.harp = Node(more.harp(0, 0, .93), 82, -62, size=1.5)
        p.hold.kids.insert(3, p.harp)
    return p


def play(p, t0, t1):
    p.front.shake(t0, t1, 13, .5)
    p.back.shake(t0, t1, 10, .66)
    p.hold.swing("r", 1.6, 2, 0, t0, t1)
    return p


def shepherd(x, y, **k):
    return Person(x, y, "#8a7a5a", None, "cap", "#8d8478", **{"hatc": "#d9b27a", "motif": None, "s": 1.08, **k})


def doorkeeper(x, y, **k):
    return Person(x, y, "#5d5580", None, "cap", "#4a3626", **{"hatc": "#c98f28", "s": 1.06, **k})


def bride_light(x, y, **k):
    return Node(None, x, y, glow=[420, "#fff0b066"], **k)


def whip():
    """The king's whip, on its nail."""
    lash = cr([(0, 40), (16, 80), (-14, 120), (12, 160), (-4, 196), (8, 220)])
    return Node(P(lash, "none", INK, 7) + P(lash, "none", "#8a2433", 4.4) + P("M-7 -40H7L5 44H-5Z", GOLD, INK, 1.6) + "".join(P(f"M-6 {y}h12", "none", "#c4382f", 3) for y in (-26, -10, 6, 22)) + C(0, -46, 8, "#c4382f", GOLD, 2), size=1.6)


def house(night=True):
    """The front of the jeweller's house: a door at x 1000 and a window at x 640."""
    o = rect(250, 262, 1100, 440, "#e8cfa0" if not night else "#a9977f", INK, 2)
    o += tiles(262, 330, 1076, 60, "#1f6f78", "#a8396b", "#f3e2c2", 24) + merlons(250, 262, 1100, "#a8396b", 40) + rect(240, 262, 1120, 20, GOLD, INK, 1.4)
    r = random.Random(4)
    o += "".join(P(f"M{r.uniform(260, 1310):.0f} {r.uniform(410, 690):.0f}h30v12", "none", "#b98f5a" if not night else "#7d6d58", 1.2) for _ in range(90))
    o += P(archp(878, 704, 244, 350), GOLD, INK, 2) + P(archp(892, 704, 216, 330), lg("#f9d98a", "#c98f28") if night else "#5a3620", INK, 1.4)
    o += P(archp(530, 640, 220, 260), GOLD, INK, 2) + P(archp(542, 632, 196, 240), lg("#f6dc98", "#d9a24a") if night else lg("#8a5a3c", "#5a3620"), INK, 1.4)
    return Node(o, size=.95)


def sill():
    return Node(rect(520, 628, 240, 22, GOLD, INK, 1.8), size=1)


def door(open_at=None):
    """The two leaves; they open at a time of the shot."""
    out = []
    for q in (-1, 1):
        d = clip(f"M0 0H{108 * q}V-340H0Z", P(archp(-108, 0, 216, 330), "#7a3b22", INK, 2))
        d = G(d, f"translate({-108 * q} 0)") + "".join(C(-(30 + 48 * i) * q, -60 - 70 * j, 5, GOLD, INK, 1) for i in range(2) for j in range(3)) + C(-94 * q, -130, 9, GOLD, INK, 1.4)
        leaf = Node(d, 1000 + 108 * q, 704, size=1.1)
        if open_at is not None:
            leaf.to(open_at, .7, sx=.12)
        out.append(leaf)
    return out


def tray():
    """Golden rice on its dish."""
    o = P("M-74 -8H74Q60 14 0 16Q-60 14 -74 -8Z", GOLD, INK, 1.6)
    o += P(cr([(-58, -8), (-36, -34), (0, -54), (36, -34), (58, -8)], True), "#f7efd8", INK, 1.8) + "".join(C((i * 37) % 80 - 40, -14 - (i * 17) % 22, 3.4, ("#e8a33b", "#c4382f", "#f0c25a")[i % 3]) for i in range(16)) + C(0, -46, 7, "#e8a33b", INK, 1)
    return Node(o + "".join(C(x, -6, 7, c, INK, 1) for x, c in ((-60, "#a9bd44"), (-44, "#e8a33b"), (52, "#a9bd44"), (36, "#c4382f"))), size=1.4)


def film():
    f = Film("arezu", "#5a2a52")
    room = hall(560, a="#a8396b", b="#2b4fa0", night=True)
    evening = lambda x=800: [*room, rug(x, 640, 1060, 220)]

    # the hunt
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), sun(1240, 180), drift(170, 1, 300, 14), far_hills([ROCK[1], ROCK[3], ROCK[4]], 430, .35, 6), meadow(650, "#e0dca0", "#b3b36c"))
    m = s.D * .55
    for i in range(3):
        g = s.add(extra(more.goat(0, 0, 1, 1, "#d9a24a"), 560 + i * 170, 780 + i % 2 * 40, 1.15))
        g.swing("y", -26, .5, i * .3, 0, m + 1).to(0, m + 1, LINEAR, x=1760 + i * 170)
    ride = s.add(bahram_rides(-140, 846))
    ride.gallop(0, m, x=520, ease=OUT)
    ride.front.hand.add(bow(0, 0, 90).hide(m - .3, .2))
    ride.front.hold(.1, 120, -186, .3).hold(m, 100, -110, .5)
    ride.back.hold(.1, 60, -182, .3).hold(m, 30, -110, .5)
    man = s.add(shepherd(1560, 826, flip=-1))
    man.walk(m - .8, 2.2, x=960, pace=.45)
    man.lean(m + 1.5, 16, .4).lean(m + 2.1, 0, .4)
    man.talk((m + 1.6, s.D))
    for i in range(3):
        s.add(extra(more.goat(0, 0, 1, -1), 1800 + i * 110, 800 + i % 2 * 44, 1.05)).swing("y", -5, .5, i * .3, m - .5, s.D).to(m - .5, 2.4, LINEAR, x=1160 + i * 120)
    s.cam((0, -100, 50, 1.14), (s.D, 20, 50, 1.22))

    # what the shepherd tells
    s = f.shot(0, 1)
    s.add(sky("gold"), sun(300, 180), far_hills([ROCK[1], ROCK[3], ROCK[4]], 440, .35, 16), meadow(650, "#e0dca0", "#b3b36c"), trees(("blossom", 1500, 760, 380)))
    a = s.at(1)
    ride = s.add(bahram_rides(400, 846, s=.84))
    man = s.add(shepherd(900, 826, s=1.16, flip=-1))
    man.front.hand.add(extra(P("M0 90V-150Q0 -186 30 -180", "none", INK, 8) + P("M0 90V-150Q0 -186 30 -180", "none", "#a8743f", 5)))
    man.back.hold(.3, 60, -150, .5).hold(a, 40, -190, .5)
    man.talk((.2, s.D - .4))
    s.add(extra(more.goat(0, 0, 1, -1), 1120, 820, 1.1).swing("y", -3, 1.3), extra(more.goat(0, 0, 1, -1, "#c9a06f"), 1260, 800, 1).swing("y", -3, 1.5))
    first = Node(None, kids=[camel(-90, 84, .5), camel(60, 90, .5, cl="#1f6f78"), extra(more.box(0, 0, 90, 50), 170, 86, .8)]).to(a - .7, .6, o=0)
    girl = arezu(-10, 76, True, s=.7)
    s.add(thought(1060, 250, first, Node(None, o=0, kids=[play(girl, a, s.D)]).to(a - .3, .6, o=1), t=.4, s=1.1))
    ride.head.to(a, .5, r=-8)
    ride.front.hold(a + 1.5, 60, -140, .6)
    s.cam((0, 0, 40, 1.14), (s.D, 0, 30, 1.26))

    # alone, at night
    s = f.shot(1, 0, 1)
    dark = [sky("night"), twinkle(40), moonlight(170, 170), far_hills(more.NIGHT, 440, .35, 8), meadow(660, "#7f9f94", "#55786f")]
    front_ = [house(), trees(("cypress", 1450, 740, 420), depth=1)]
    s.add(*dark, *front_, Node(None, 640, 540, glow=[230, "#ffe09a77"]))
    s.add(play(arezu(600, 634, True, s=.86), 0, s.D), sill(), *door())
    horse = s.add(bahram_rides(-240, 846, "turban", s=.76))
    horse.step(0, s.D - .8, x=300, period=1.4)
    s.wash("#0d1a47", (0, .12), (s.D, .12))
    s.cam((0, -120, 40, 1.12), (s.D, -30, 50, 1.22))

    # at the door
    s = f.shot(1, 1)
    s.add(*dark, *front_, Node(None, 640, 540, glow=[230, "#ffe09a77"]))
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    s.add(play(arezu(600, 634, True, s=.86), 0, s.D), sill())
    host = s.add(mahyar(1000, 712, s=1.02, flip=-1, o=0))
    s.add(*door(.7))
    host.show(.6, .3)
    host.walk(1.3, .7, x=1040, y=780, s=1.1)
    horse = s.add(Horse(390, 846, .74, 1, "#e9e2d6", "#2b4fa0", "#b9ada0"))
    leg_, low, _ = horse.legs[2]
    leg_.at["r"], low.at["r"] = -26, 52
    leg_.swing("r", 5, 1.4)
    horse.hold.swing("y", 3, 1.4)
    man = s.add(messenger(826, 832, s=1.16))
    man.front.hold(.05, 74, -200, .2).shake(.2, .8, 16, .25)
    man.front.hold(1, 60, -130, .5)
    man.back.hold(1.1, -80, -140, .6)
    man.talk((1, b))
    man.lean(b - .6, 10, .4).lean(b + .2, 0, .4)
    man.back.hold(b, -34, -100, .5)
    host.front.hand.add(candle(0, 6, .62))
    host.front.hold(1.4, 66, -112, .5)
    host.talk((c - .7, d - .1))
    host.head.to(c - .4, .3, r=8)
    man.talk((d, s.D - .3))
    man.front.hold(d, 20, -140, .5).hold(e, 40, -190, .6)
    man.back.hold(e, -70, -190, .6)
    s.add(Node(None, 640, 400, o=0, dust=dict(n=18, box=[-60, 0, 60, 60], vx=16, vy=-46, sway=26, life=2.6, size=[3, 6], colors=["#ffe9a0", "#f3a9c0"], shape="petal")).to(e - .4, .6, o=1))
    host.back.hold(s.D - 1.4, -90, -140, .5)
    s.cam((0, -60, 50, 1.2), (d, 30, 60, 1.3), (s.D, -20, 40, 1.24))

    # the guest at the table
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(*evening(), candle(330, 660, 1.1), candle(1270, 660, 1.1))
    host = s.add(mahyar(610, 806, s=1.14))
    man = s.add(messenger(-120, 826, s=1.16))
    man.walk(0, 1.4, x=480, pace=.4)
    host.at["sx"] = -1
    host.front.hold(.4, 90, -150, .5).hold(1.5, 60, -140, .4)
    man.front.hold(1.3, 74, -140, .4)
    host.lean(1.5, 9, .4).lean(a - .4, 0, .3)
    man.lean(1.5, 9, .4).lean(a - .4, 0, .3)
    host.hide(a - .1, .25)
    man.hide(a - .1, .25)
    down = s.add(messenger(520, 816, s=1.16, seated=True, o=0, front=(56, -70), back=(-40, -60)))
    old = s.add(mahyar(1150, 806, s=1.14, seated=True, flip=-1, o=0, front=(56, -70), back=(-40, -60)))
    down.show(a - .15, .25)
    old.show(a - .15, .25)
    s.add(extra(scenes.fruit(0, 0), 960, 812, 1.1))
    cook = s.add(doorkeeper(1720, 780, flip=-1, front=(80, -110), back=(70, -106)))
    dish = tray()
    dish.at.update(x=82, y=-104)
    cook.hold.kids.insert(3, dish.hide(a + 1.5, .1))
    cook.walk(a - .9, 2, x=890, pace=.4)
    served = hidden(tray()).show(a + 1.5, .1)
    served.at.update(x=770, y=804)
    s.add(served)
    s.add(Node(None, 770, 760, o=0, dust=dict(n=12, box=[-40, -6, 40, 4], vy=-46, sway=16, life=1.6, size=[6, 16], colors=["#ffffff44"])).to(a + 1.6, .4, o=1))
    girl = s.add(arezu(260, 800, s=1.1))
    girl.walk(a + .2, 1.2, x=370, pace=.4)
    jug = extra(scenes.ewer(0, 0), 0, 26, 1, r=0)
    girl.front.hand.add(jug)
    girl.front.hold(a - .5, 70, -120, .5).hold(a + 1.6, 84, -150, .4)
    jug.to(a + 1.7, .4, r=48)
    down.front.hand.add(Node(P("M-13 -22H13L8 4H-8Z", GOLD, INK, 1.4), 0, 8, size=1.5))
    down.front.hold(a + 1, 16, -76, .4).hold(a + 2.4, 24, -128, .5)
    old.talk((a + 1.6, s.D - .3))
    old.front.hold(a + 1.6, 80, -120, .5)
    s.cam((0, -140, 50, 1.24), (a, -10, 60, 1.2), (s.D, -40, 70, 1.4))

    # her song for her father
    s = f.shot(2, 2, 4)
    s.add(*evening())
    s.wash("#140d3a", (0, .3), (s.D, .3))
    s.add(candle(240, 660, 1.1), candle(1360, 660, 1.1))
    a = s.at(1)
    old = s.add(mahyar(840, 730, s=1.1, seated=True, flip=-1, front=(30, -70), back=(-40, -60)))
    man = s.add(messenger(1090, 806, s=1.16, seated=True, flip=-1, front=(40, -60), back=(-40, -60)))
    girl = s.add(arezu(540, 830, True, s=1.3))
    play(girl, .4, s.D)
    girl.talk((a, s.D - .4))
    old.head.swing("r", 4, 2.2, 0, a, s.D)
    old.front.hold(a + 1.2, 20, -110, .7)
    s.add(extra(scenes.fruit(0, 0), 965, 796, 1.1), extra(scenes.ewer(0, 0), 890, 806, 1))
    dove = Node(None, kids=[portrait("turban", "#f7f3ea", s=1), *[Node(flower(0, 0, 16, "#fffaf0", "#f9d35c", 8), 90 * math.cos(q), 10 + 70 * math.sin(q), size=1.3) for q in (-2.8, -2.2, -.9, -.3)]])
    s.add(thought(760, 250, dove, t=a + .3, s=1))
    s.cam((0, -160, 70, 1.5), (a, -120, 40, 1.24), (s.D, -110, 50, 1.36))

    # her song for the guest
    s = f.shot(2, 4)
    s.add(*evening())
    s.wash("#140d3a", (0, .3), (s.D, .3))
    s.add(candle(240, 660, 1.1), candle(1360, 660, 1.1))
    a = s.at(1)
    old = s.add(mahyar(790, 730, s=1.1, seated=True, front=(30, -70), back=(-40, -60)))
    man = s.add(messenger(1050, 810, s=1.22, seated=True, flip=-1, front=(40, -60), back=(-40, -60)))
    girl = s.add(arezu(520, 830, True, s=1.3))
    play(girl, 0, s.D)
    girl.talk((.2, s.D - .5))
    s.add(extra(scenes.fruit(0, 0), 915, 796, 1.1), extra(scenes.ewer(0, 0), 850, 806, 1))
    rose = Node(cypress(-80, 84, 170) + G(flower(0, 0, 40, "#e58aa0", "#c4382f", 9) + flower(0, 0, 22, "#c4382f", "#f9d35c", 7), "translate(70 0)") + P("M70 40Q74 66 66 90M70 64q22 -14 34 2q-20 10 -34 -2Z", "#5f9a5a", INK, 1.6), size=1.2)
    s.add(thought(780, 256, rose.to(a - .3, .6, o=0), Node(None, o=0, kids=[portrait("diadem", s=1.15)]).to(a + .2, .6, o=1), t=.3, s=1.05))
    man.head.to(1, .6, r=5)
    man.front.hold(a - .6, 18, -110, .6)
    man.head.to(a + .4, .3, r=-9).to(a + 1.6, .6, r=0)
    man.lean(a + 1, 6, .8)
    s.cam((0, 40, 50, 1.16), (a, 40, 50, 1.26), (s.D, 80, 60, 1.44))

    # look at him well
    s = f.shot(3, 0, 5)
    s.add(*evening(), candle(330, 650, 1.1), candle(1270, 650, 1.1))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    man = s.add(messenger(1010, 830, s=1.22, flip=-1, front=(20, -136)))
    old = s.add(mahyar(730, 818, s=1.16))
    girl = s.add(arezu(480, 830, s=1.22))
    man.talk((a, b - .2))
    man.front.hold(a, 84, -146, .5).hold(b + .5, 30, -110, .6)
    old.head.to(a + .6, .4, r=-7).to(b - .3, .3, r=0)
    old.turn(b - .1, -1)
    old.talk((b, c - .3))
    old.back.hold(b, -90, -150, .6).hold(c, -34, -100, .5)
    old.front.hold(b + 1.5, 70, -140, .5)
    old.walk(c - .5, 1, x=700, y=780, pace=.5)
    girl.walk(c, .8, x=760, y=836, pace=.4)
    girl.head.to(c + .7, .4, r=-9).to(d - .2, .4, r=6)
    girl.talk((d, d + 1.7))
    girl.front.hold(d, 78, -130, .5)
    man.front.hold(d + .8, 76, -120, .6)
    s.add(bride_light(885, 600, o=0).to(d, 1, o=1))
    s.cam((0, 60, 50, 1.26), (b, -80, 50, 1.26), (c, 0, 50, 1.26), (s.D, 80, 60, 1.5))

    # married that night
    s = f.shot(3, 5)
    s.add(*evening(), candle(250, 650, 1.1), candle(1350, 650, 1.1))
    a, b = s.at(1), s.at(2)
    old = s.add(mahyar(620, 818, s=1.16))
    man = s.add(messenger(900, 830, s=1.22, flip=-1))
    girl = s.add(arezu(1290, 826, s=1.2, flip=-1))
    old.talk((.2, b - .4))
    old.front.hold(.2, 90, -140, .5).shake(.8, a, 9, .8).hold(a, 50, -200, .5)
    man.head.swing("r", 6, .9, 0, a + .8, b)
    man.front.hold(b - .3, 80, -150, .5)
    w = b + .9
    old.hide(w, .4)
    bless = s.add(mahyar(800, 740, s=1.12, o=0, front=(72, -170), back=(-70, -170)))
    bless.show(w, .4)
    bless.talk((w + .8, s.D - 1))
    man.turn(w - .2, -1)
    man.walk(w, .8, x=640, pace=.3)
    man.turn(w + .9, 1)
    girl.walk(w - .9, 1.8, x=960, pace=.35)
    man.front.hold(w + 1.2, 88, -118, .5)
    girl.front.hold(w + 1.2, 88, -118, .5)
    s.add(bride_light(800, 620, o=0).to(w + 1, 1, o=1), petals(800, 200, 1300, 46, o=0).to(w + .8, .6, o=1))
    s.cam((0, -40, 50, 1.24), (w, 0, 50, 1.14), (s.D, 0, 60, 1.34))

    # the whip at the door
    s = f.shot(4, 0, 2)
    s.add(sky("dawn"), sun(170, 200), drift(160, 1, 700, 12), far_hills(None, 440, .35, 8), meadow(660), house(False), trees(("cypress", 1450, 740, 420), depth=1), sill(), *door())
    a = s.at(1)
    lash = whip()
    lash.at.update(x=816, y=500, s=1.1)
    s.add(lash.swing("r", 5, 2.3))
    s.add(Node(None, 816, 540, glow=[130, "#ffe9a088"]).swing("s", .1, 2))
    keeper = s.add(doorkeeper(1190, 800, flip=-1))
    keeper.head.to(a, .4, r=-6).to(a + 1.5, .3, r=5)
    for i, x in enumerate((590, 470, 340, 210)):
        p = s.add(soldier(x - 700, 812 + i % 2 * 24, i, s=1.08))
        p.walk(1 + i * .15, a - .8, x=x, pace=.42)
        t = a + .9 + i * .2
        p.lean(t, 32, .7).lean(t + 1.7, 0, .6)
        p.front.hold(t - .2, 20, -130, .5)
        p.head.to(t, .5, r=10).to(t + 1.6, .5, r=0)
    s.cam((0, 30, 0, 1.4), (1.4, 10, 20, 1.36), (a + .4, -40, 50, 1.18), (s.D, -60, 50, 1.22))

    # the king is in your house
    s = f.shot(4, 2)
    s.add(*hall(560, a="#a8396b", b="#2b4fa0"), rug(860, 640, 900, 200))
    a, b, c = s.at(1), s.at(2), s.at(3)
    bed = extra(rect(-170, -46, 340, 46, "#8a5a3c", INK, 2) + vine(-160, -23, 160, -23, 12, GOLD, 50) + rect(-176, -72, 352, 28, "#1f6f78", INK, 1.8) + rect(172, -130, 18, 140, "#8a5a3c", INK, 1.8), 940, 826, 1.15)
    s.add(bed)
    asleep = mahyar(0, 0, s=1, front=(20, -112), back=(-20, -106))
    asleep.head.shut(0, a + .5)
    laid = s.add(lying(asleep, 790, 704, 84))
    quilt = s.add(Node(cloth(cr([(-170, -30), (-60, -54), (60, -46), (70, 26), (-176, 26)], True), "#d9762b", GOLD, 18), 900, 722, size=1.2))
    keeper = s.add(doorkeeper(-100, 826, s=1.14))
    keeper.walk(0, a, x=520, pace=.3)
    keeper.talk((a - .2, c - .2))
    keeper.front.hold(a - .3, 80, -190, .3).shake(a, b, 20, .3).hold(b, -60, -190, .4)
    laid.to(a + .8, .5, r=40).hide(a + 1.2, .15)
    quilt.to(a + 1, .4, y=750)
    old = s.add(mahyar(860, 800, s=1.16, flip=-1, o=0))
    old.show(a + 1.2, .15)
    old.walk(a + 1.5, .6, x=790, y=830, pace=.3)
    old.head.to(b + .3, .3, r=-8)
    old.hold.swing("x", 4, .16, 0, c - .3, s.D)
    old.front.hold(b + .6, 14, -150, .4)
    old.back.hold(b + .6, 6, -146, .4)
    memory = Node(None, kids=[mahyar(-50, 96, s=.62, seated=True, front=(20, -120)), messenger(70, 96, s=.62, seated=True, flip=-1), extra(scenes.ewer(0, 0), 12, 96, .6)])
    s.add(thought(850, 256, memory, t=c + .3, s=1.05))
    s.cam((0, -60, 50, 1.2), (b, -20, 50, 1.3), (s.D, 20, 40, 1.32))

    # the same song again
    s = f.shot(5, 0, 1)
    s.add(*hall(560, a="#a8396b", b="#2b4fa0"), rug(800, 640, 1060, 220))
    ruler = s.add(bahram(930, 820, s=1.24, seated=True, flip=-1, front=(56, -70), back=(-40, -60)))
    ruler.hold.swing("y", 3, .34, 0, .2, 1.8)
    ruler.talk((.2, 2))
    ruler.front.hold(1, 84, -130, .5)
    old = s.add(mahyar(1190, 826, s=1.1, flip=-1, front=(20, -136)))
    old.lean(.6, 24, .6).lean(2.6, 0, .6)
    girl = s.add(arezu(560, 830, True, s=1.3))
    play(girl, 1.8, s.D)
    girl.talk((2.2, s.D))
    s.cam((0, 40, 50, 1.24), (s.D, -40, 60, 1.34))

    # home as a queen
    s = f.shot(5, 1)
    s.add(sky("day"), sun(1240, 170), drift(160, 1, 300, 14), far_hills(None, 430, .35, 8), Node(more.castle(1180, 700, 480, 360, more.TE, more.RD, win=((1240, 590, 90, 140, ""), (1500, 590, 90, 140, ""))), depth=.8, size=.8), meadow(650), trees(("blossom", 260, 760, 420), ("cypress", 1090, 740, 340)))
    two = s.add(Horse(100, 816, .76, 1, "#8a5a3c", "#f0c25a", "#3b2016", robe="#a8396b", trousers="#f0c25a", hat="veil", female=True, hatc="#f7f3ea", motif="#fbf0dc"))
    one = s.add(bahram_rides(390, 850, s=.8))
    one.step(0, s.D, x=860, period=1)
    two.step(0, s.D, x=540, period=1)
    two.head.add(hidden(Node(crown(2, -36, .85), size=1.4)).show(.8, .5))
    one.front.hold(1, 70, -190, .6)
    s.add(petals(800, 200, 1500, 50))
    s.cam((0, -120, 40, 1.14), (s.D, 0, 40, 1.24))
    return f
