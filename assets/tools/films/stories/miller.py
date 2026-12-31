"""The miller and his four daughters."""
from cast import *
from sets import *
from stage import Film
from lonbak import front, room, white_horse
from ruzbeh import ox

GIRLS = [("#a8396b", "#f0c25a", "#fbf0dc"), ("#2f7a56", "#e39f8f", "#c4382f"), ("#d9762b", "#1f6f78", "#f0c25a"), ("#2b4fa0", "#f0c25a", "#e39f8f")]

STAFF = P("M0 -44V110", "none", INK, 8) + P("M0 -44V110", "none", "#c98f28", 5) + C(0, -50, 9, GOLD, INK, 1.5)


def girl(i, x, y, **k):
    """Moshk, Sisanak, Nar and Susanak, with flowers in their hair."""
    robe, coat, veil = GIRLS[i]
    p = Person(x, y, robe, coat, "veil", None, True, **{"hatc": veil, "motif": "#fbf0dc", "step": 14, "s": (1.06, 1.03, 1, .97)[i], "front": (30, -108), "back": (-26, -104), **k})
    p.head.add(Node("".join(flower(X, Y, 8, c, "#f9d35c", 6) for X, Y, c in ((-17, -52, "#f3b6c2"), (-8, -63, "#fff3f0"), (4, -67, "#c4382f"), (15, -61, "#fff3f0"), (23, -50, "#f3b6c2"))), size=1.8))
    return p


def miller(x, y, **k):
    return Person(x, y, "#a69a8d", "#d9762b", "cap", "#fffdf6", **{"s": 1.04, "front": (40, -104), **k})


def wife(x, y, **k):
    return Person(x, y, "#7a8a5a", None, "veil", None, True, **{"hatc": "#f7f3ea", "hair": "#cfc6ba", "motif": "#fbf0dc", "s": 1.0, "front": (28, -108), "back": (-24, -104), **k})


def stranger(x, y, **k):
    """Bahram as the miller sees him, without his crown."""
    return white_horse(x, y, rider=True, **{"hat": "turban", **k})


def chief(x, y, **k):
    return Person(x, y, "#1f6f78", "#e6bf73", "turban", "#4a3626", **{"hatc": "#a8396b", "s": 1.08, **k})


def mill(kind="night", seed=0):
    """The mill by the stream; its wheel turns."""
    night = kind == "night"
    wheel = C(0, 0, 104, "none", INK, 17) + C(0, 0, 104, "none", "#a8743f", 10) + "".join(P(f"M0 0L{math.cos(a) * 122:.0f} {math.sin(a) * 122:.0f}", "none", INK, 11) + P(f"M0 0L{math.cos(a) * 122:.0f} {math.sin(a) * 122:.0f}", "none", "#a8743f", 6) + G(rect(-17, -128, 34, 15, "#7a4a2a", INK, 1.4), f"rotate({math.degrees(a):.0f})") for a in [k * math.pi / 4 for k in range(8)]) + C(0, 0, 14, "#7a4a2a", INK, 2)
    house = front(250, 712, 440, 330)
    return [sky(kind), *([twinkle(26), moonlight(1300, 170)] if night else [sun(1300, 180), drift(170, 1, 500, 9)]), far_hills(more.NIGHT if night else None, 410, .35, 90 + seed), meadow(640, *(("#8fb59a", "#5f8f78") if night else ("#cfe2b4", "#9dc08c"))), water(652, 46, depth=1), Node("".join(lump(X, 702 + (X * 7) % 12, 40, 20, ROCK[(X // 90) % 5]) for X in range(-200, 1820, 96)), size=.9), trees(("cypress", 1530, 740, 380), ("blossom", 1400, 740, 330)), Node(wheel, 570, 604, size=1).to(0, 60, LINEAR, r=720), house]


def bonfire(x, y, s=1):
    logs = "".join(P(rib([(q, 0), (-q, -14)], [9, 8], 5), "#7a4a2a", INK, 1.4) for q in (-80, 80, -52, 52))
    return [Node(None, x, y - 90, glow=[430, "#f9a84c55"]).swing("s", .06, .9), Node(logs, x, y, s=s, size=1.2), fire(x, y - 6, 130 * s, 210 * s, 9, 5, 30), sparks(x, y - 100, 90, 330, 26)]


def lantern(x=0, y=0):
    return Node(P("M0 -10V6", "none", INK, 3) + P("M-14 6H14L18 14V44L12 52H-12L-18 44V14Z", "#fff0b0", INK, 1.5) + P("M-14 6H14L18 14H-18ZM-18 44H18L12 52H-12Z", GOLD, INK, 1.3) + P("M0 14V44", "none", GOLD, 2), x, y, size=1.6, kids=[Node(None, 0, 30, glow=[110, "#f9d35c66"])])


def film():
    f = Film("miller", "#1c2350")

    # a fire far away
    s = f.shot(0, 0, 1)
    s.add(sky("dusk"), twinkle(12), far_hills([ROCK[4], ROCK[2]], 420, .35, 91))
    s.add(Node(more.house(1290, 560, 90, 70), depth=.5, size=1.2), meadow(560, "#a9b98a", "#8aa078", flowers=False, depth=.6))
    s.add(Node(None, 1190, 590, glow=[190, "#f9a84c88"], depth=.6).swing("s", .09, .8), fire(1190, 596, 130, 230, 7, 3, 30, s=.36, depth=.6))
    s.add(meadow(690, "#8fa87c", "#6f8f68"))
    for i, (x, y) in enumerate(((-420, 800), (-560, 830))):
        k = s.add(knight(x, y, i, s=.6, hat="turban"))
        k.step(0, s.D, x=x + 640, period=1)
        k.hold.kids.insert(5, Node(more.goat(0, 0, 1, 1, "#c9a06f"), -70, 60, r=0, s=1.05, size=1))
    hero = s.add(white_horse(-160, 852, rider=True, hat="crown"))
    hero.step(0, 3, x=560, period=1)
    hero.front.hold(3, 110, -240, .5)
    hero.head.talk((3.2, s.D - .4))
    s.cam((0, -120, 60, 1.16), (s.D, 60, 90, 1.28))

    # the dance
    s = f.shot(0, 1, 3)
    s.add(*mill())
    a = s.at(1)
    folk = [s.add((noble, lady)[i % 2](x, 772 + i % 2 * 8, i, s=.84, flip=1 if x < 900 else -1)) for i, x in enumerate((420, 510, 1340, 1430))]
    for i, p in enumerate(folk):
        p.front.hold(.2, 40, -150, .3).shake(.4, s.D, 22, .45)
        p.back.hold(.2, 24, -140, .3)
    s.add(*bonfire(930, 810, .95))
    spots = ((690, 800, 1), (800, 768, 1), (1070, 768, -1), (1190, 800, -1))
    for i, (x, y, q) in enumerate(spots):
        g = s.add(girl(i, x, y, flip=q))
        g.front.hold(.1, 60, -196, .2).shake(.2, s.D, 16, 1)
        g.back.hold(.1, -54, -190, .2)
        g.hold.swing("r", 6, 1.2, i * .25)
        g.swing("y", -8, .6, i * .25)
        g.head.talk((.4 + i * .3, s.D))
        t, away = 1.6, True
        while t < s.D - 1.4:
            g.turn(t, -q if away else q)
            g.walk(t + .2, 1, x=x - 60 * q if away else x, pace=.4)
            g.turn(t + 1.2, q)
            t, away = t + 1.7, not away
    s.cam((0, -240, 70, 1.2), (a, 60, 60, 1.16), (s.D, 110, 125, 1.42))

    # their song
    s = f.shot(0, 3)
    s.add(*mill(seed=1))
    s.add(*bonfire(800, 826))
    for i, (x, q) in enumerate(((440, 1), (600, 1), (1010, -1), (1170, -1))):
        g = s.add(girl(i, x, 826, flip=q))
        g.head.talk((.2 + i * .2, s.D - .2))
        g.head.to(.3, .5, r=-6)
        g.front.hold(.2 + i * .3, 60, -196, .5).shake(1, s.D, 11, .8)
        g.hold.swing("r", 4, 1.4, i * .2)
    song = stranger(-60, 100, s=.36, hat="crown")
    song.front.hand.add(bow(0, 0, 0, 1))
    song.front.hold(0, 104, -190, .01)
    song.back.hold(0, 20, -184, .01)
    s.add(thought(640, 330, song, t=.6, s=1), thought(1010, 330, Node(more.lion(0, 0, 1, -1), 10, 90, size=1.2), t=s.D * .5, s=.9))
    s.cam((0, 0, 65, 1.18), (s.D, 0, 80, 1.24))

    # four girls greet a rider
    s = f.shot(1, 0, 3)
    s.add(*mill(seed=2))
    a, b = s.at(1), s.at(2)
    s.add(*bonfire(1280, 800, .85))
    four = [s.add(girl(i, 1130 + i * 110, 806 + i % 2 * 24, flip=-1)) for i in range(4)]
    for i, g in enumerate(four):
        g.walk(a - .6 + i * .12, 1.3, x=820 + i * 122, pace=.45)
        posy = Node(P("M0 0V-26M0 0L-10 -22M0 0L10 -22", "none", "#3f7a4a", 3) + flower(0, -32, 9, "#c4382f", "#f0d078", 6) + flower(-12, -26, 8, "#fff3f0", "#f0d078", 6) + flower(12, -26, 8, "#e58aa0", "#f0d078", 6), 0, 4, r=150, size=1.7)
        g.front.hand.add(posy)
        g.front.hold(a + .8 + i * .12, 70, -140, .5)
        g.lean(a + 1.2 + i * .12, 14, .5).lean(a + 2.3 + i * .12, 0, .5)
    hero = s.add(stranger(-220, 852))
    hero.step(0, a - .2, x=440, period=.9)
    hero.front.hold(a + 1.4, 70, -160, .5).hold(b, 120, -140, .5).hold(b + 2, 130, -200, .5)
    hero.head.to(a + 1.4, .4, r=8).to(b, .4, r=3)
    hero.head.talk((b, s.D - .3))
    s.cam((0, -120, 65, 1.18), (a, 0, 60, 1.16), (s.D, 0, 90, 1.28))

    # their names
    s = f.shot(1, 3)
    s.add(*mill(seed=2))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(*bonfire(1290, 790, .8))
    four = [s.add(girl(i, 780 + i * 132, 806, flip=-1)) for i in range(4)]
    hero = s.add(stranger(400, 852))
    four[0].talk((.2, b + .8))
    four[0].front.hold(.2, 60, -130, .5).hold(a, 96, -190, .5).hold(b, 40, -120, .5)
    four[0].back.hold(b, -90, -130, .5)
    ridge_ = Node(rocks([(-150, 20), (-90, -40), (-20, -90), (60, -50), (150, 10)], 100, 70, [ROCK[4], ROCK[2]], 3), size=1)
    dad = miller(-40, 96, s=.62, front=(80, -150))
    dad.front.hand.add(bow(0, 0, 0, .9))
    s.add(thought(700, 340, ridge_, dad, t=a, s=.72).to(b, .6, o=0))
    step = (s.D - c - .4) / 4
    for i, g in enumerate(four):
        t = c + .2 + i * step
        g.walk(t, .4, y=836, pace=.4)
        g.lean(t + .3, 14, .35).lean(t + .9, 0, .35)
        g.front.hold(t, 24, -140, .3)
        g.back.hold(t, -58, -96, .3)
    hero.head.to(c, .4, r=6)
    s.cam((0, 0, 65, 1.18), (c, 40, 80, 1.24), (s.D, 120, 130, 1.44))

    # the father comes home
    s = f.shot(2, 0, 3)
    s.add(*mill(seed=3))
    a, b = s.at(1), s.at(2)
    s.add(*bonfire(1240, 790, .8))
    four = [s.add(girl(i, 1060 + i * 110, 800 + i % 2 * 16, flip=-1)) for i in range(4)]
    hero = s.add(stranger(380, 852))
    dad = s.add(miller(1760, 836, flip=-1, s=1.08))
    game = Node(more.goat(0, 0, 1, 1, "#c9a06f"), 6, -146, s=.95, size=1.2)
    dad.hold.kids.insert(0, game)
    dad.walk(0, a - 1.6, x=830, pace=.4)
    dad.lean(a - 1.5, 24, .5).lean(a - .3, 0, .5)
    dad.front.hold(a - 1.5, 26, -140, .4)
    hero.head.talk((a, b - .2))
    hero.front.hold(a, 130, -170, .5).hold(b, 90, -110, .5)
    dad.talk((b, s.D - .3))
    dad.front.hold(b, 80, -120, .4).hold(b + 2.4, 70, -90, .5)
    dad.back.hold(b, -70, -130, .4).hold(b + 2.4, -64, -90, .5)
    dad.head.swing("r", 7, 1, 0, b + 2, s.D - 1)
    cross = P("M-44 -40L44 40M44 -40L-44 40", "none", "#fff3d6", 15) + P("M-44 -40L44 40M44 -40L-44 40", "none", "#c4382f", 9)
    missing = [Node("".join(C(q * 20, 50 - abs(q) * 8, 12, GOLD, INK, 1.6) for q in (-1, 0, 1)), -170, 0, size=1.6), Node(more.house(-55, 76, 110, 84), -62, 0, size=1.4), ox(38, 72, .38, size=1), Node(more.donkey(0, 0, .25), 192, 40, size=1.6)]
    for i, m in enumerate(missing[:]):
        t = b + 1.7 + i * .9
        m.at["o"] = 0
        m.to(t, .3, o=1)
        missing.append(Node(cross, m.at["x"], 40, size=1.4, o=0).to(t + .35, .2, o=1))
    s.add(thought(830, 330, *missing, t=b + 1.2, s=.9))
    s.cam((0, 120, 50, 1.14), (a, 0, 65, 1.18), (s.D, 0, 75, 1.22))

    # all four of them
    s = f.shot(2, 3, 6)
    s.add(*mill(seed=3))
    a, b = s.at(1), s.at(2)
    s.add(*bonfire(1330, 780, .75))
    four = [s.add(girl(i, 940 + i * 118, 804 + i % 2 * 16, flip=-1)) for i in range(4)]
    hero = s.add(stranger(360, 852, s=.8))
    dad = s.add(miller(720, 836, flip=-1, s=1.1))
    hero.head.talk((.1, b - .2))
    hero.front.hold(.1, 134, -190, .4).hold(a, 50, -130, .5)
    dad.lean(.6, -9, .3).lean(1.8, 0, .5)
    dad.turn(b, 1)
    dad.front.hold(b, 40, -190, .5).hold(b + 2.2, 80, -140, .5)
    dad.head.to(b, .4, r=8).to(b + 1.6, .4, r=0)
    dad.turn(b + 3, -1)
    dad.nod(b + 3.2, 16)
    for i, g in enumerate(four):
        g.turn(.8 + i * .2, 1 if i % 2 == 0 else -1)
        g.front.hold(.8 + i * .2, 40, -140, .4)
        g.turn(b + i * .1, -1)
        g.nod(b + 3.4 + i * .1, 12)
    s.cam((0, -60, 80, 1.24), (a, -60, 105, 1.34), (s.D, 0, 80, 1.24))

    # to the palace
    s = f.shot(2, 6)
    s.add(sky("night"), twinkle(30), moonlight(300, 170), far_hills(more.NIGHT, 420, .35, 97), meadow(640, "#8fb59a", "#5f8f78"))
    s.add(Node(more.castle(1090, 700, 420, 400, more.BL, more.OR, win=((1150, 560, 80, 120, ""), (1370, 560, 80, 120, ""))), depth=.9, size=.9), trees(("cypress", 980, 730, 330)))
    s.add(Node(None, 1300, 660, glow=[200, "#f9d35c55"], depth=.9))
    hosts = [s.add(noble(x, 826, i + 3, s=1.04, beard=None)) for i, x in enumerate((470, -230))]
    four = [s.add(girl(i, 330 - i * 130, 820 + i % 2 * 18)) for i in range(4)]
    for i, p in enumerate((*hosts, *four)):
        p.walk(0, s.D, x=p.at["x"] + 560, pace=.52)
    for p in hosts:
        p.front.hand.add(lantern())
        p.front.hold(.1, 80, -150, .1)
    hosts[0].turn(.1, -1)
    hosts[0].turn(2.4, 1)
    hosts[0].talk((.3, 2.3))
    four[0].back.hold(1.6, -80, -180, .5).shake(2, s.D - 1, 14, .5)
    s.cam((0, -120, 65, 1.18), (s.D, 100, 80, 1.24))

    # all night they talked
    s = f.shot(3)
    s.add(*room(570, True))
    s.add(rug(800, 690, 900, 150, "#8a5a3c", "#5a3620"), candle(800, 780, 1.1))
    a, b, c, d = s.at(1), s.at(3), s.at(4), s.at(5)
    dad = s.add(miller(580, 830, seated=True, s=1.18, front=(40, -70)))
    mum = s.add(wife(1020, 830, seated=True, s=1.14, flip=-1, front=(40, -70)))
    dad.head.to(.3, .5, r=11)
    dad.talk((a, b - .2))
    dad.front.hold(a, 74, -120, .4).hold(s.at(2), 60, -160, .4)
    dad.back.hold(s.at(2), -60, -150, .4)
    dad.head.to(a, .4, r=0)
    mum.talk((b, s.D - .4))
    mum.front.hold(b, 80, -130, .5).shake(b + .5, c, 9, .5).hold(c, 50, -120, .5)
    s.add(thought(800, 320, portrait("turban", s=1.1), t=s.at(2) - .3, s=.9).to(c - .2, .5, o=0))
    faces = [Node(None, (-105 + i * 70), 10, kids=[portrait("veil", None, True, g[2], s=.72)]) for i, g in enumerate(GIRLS)]
    s.add(thought(800, 320, *faces, t=c, s=.95).to(d, .5, o=0))
    for p in (mum, dad):
        p.front.hold(d, 50, -132, .6)
        p.back.hold(d, 34, -128, .6)
        p.head.to(d, .6, r=-7)
    s.cam((0, 0, 80, 1.24), (s.D, 0, 105, 1.34))

    # good luck at the door
    s = f.shot(4, 0, 4)
    s.add(*mill("dawn", 4))
    house = s.nodes[-1]
    a, b, c = s.at(1), s.at(2), s.at(3)
    boss = s.add(chief(1500, 830, flip=-1))
    boss.walk(0, a - .5, x=500, pace=.3)
    boss.front.hand.add(Node(STAFF, size=1.2))
    boss.back.hold(a - .5, 84, -180, .3).shake(a - .1, a + 1, 18, .3).hold(a + 1.1, 70, -210, .4).shake(a + 1.6, s.D, 14, .5)
    house.open(a + .3)
    dad = s.add(miller(240, 732, s=.94, o=0).to(a + .5, .3, o=1))
    mum = s.add(wife(270, 728, s=.9, o=0).to(a + .9, .3, o=1))
    dad.walk(a + .8, .9, x=330, y=822, s=1.06)
    mum.walk(a + 1.3, .9, x=200, y=816, s=1.02)
    boss.talk((a, s.D - .2))
    boss.walk(a + .5, .6, x=590, pace=.3)
    s.add(thought(590, 330, portrait("crown", s=1.1), t=c - .2, s=1))
    for i, p in enumerate((dad, mum)):
        p.lean(c + .8 + i * .2, -9, .3)
        p.front.hold(c + .8 + i * .2, 40, -180, .3)
        p.back.hold(c + .8 + i * .2, -44, -176, .3)
    s.cam((0, 60, 65, 1.18), (a, -200, 80, 1.24), (s.D, -240, 120, 1.4))

    # the village is yours
    s = f.shot(4, 4)
    s.add(*mill("day", 5))
    s.nodes[-1].door.at["sx"] = .14
    a, b = s.at(1), s.at(2)
    dad = s.add(miller(520, 830, s=1.12))
    mum = s.add(wife(370, 822, s=1.06))
    boss = s.add(chief(800, 832, flip=-1))
    folk = [s.add((noble, lady)[i % 2](x + 700, 800 + i % 2 * 24, i, s=1, flip=-1)) for i, x in enumerate((960, 1080, 1200, 1320))]
    for i, p in enumerate(folk):
        p.walk(0, 1.8, x=p.at["x"] - 700, pace=.45)
        p.lean(b + 1 + i * .1, 22, .6)
        p.front.hold(b + 1 + i * .1, 24, -140, .5)
    boss.talk((.1, s.D - 1.4))
    boss.back.hold(.1, -70, -200, .4).hold(a, -96, -160, .5).shake(a + .5, b, 12, .8).hold(b, 40, -120, .4)
    boss.front.hand.add(Node(STAFF, size=1.2).to(b + .8, .1, o=0))
    boss.front.hold(b, 96, -130, .5).hold(b + 1.1, 24, -140, .5)
    dad.front.hand.add(Node(STAFF, size=1.2, o=0).to(b + .8, .1, o=1))
    dad.front.hold(.1, 30, -120, .1).hold(b + .3, 96, -130, .5).hold(b + 1.4, 60, -116, .5)
    dad.lean(.4, -6, .3).lean(1.6, 0, .4)
    mum.front.hold(.3, 24, -150, .4)
    boss.lean(b + 1.3, 20, .6)
    s.cam((0, -120, 80, 1.24), (a, 60, 50, 1.14), (s.D, -40, 80, 1.24))

    # thanks
    s = f.shot(5)
    s.add(*mill("day", 5))
    s.nodes[-1].door.at["sx"] = .14
    dad = s.add(miller(880, 832, s=1.2, front=(60, -116)))
    dad.front.hand.add(Node(STAFF, size=1.3))
    mum = s.add(wife(1060, 832, s=1.14, flip=-1))
    dad.lean(.1, -5, .3).lean(1.4, 0, .4)
    mum.lean(.2, -5, .3).lean(1.5, 0, .4)
    dad.head.to(1.6, .6, r=-9)
    mum.head.to(1.6, .6, r=-9)
    dad.back.hold(1.6, 40, -196, .7)
    mum.front.hold(1.6, 58, -190, .7)
    mum.back.hold(1.6, 40, -186, .7)
    s.add(Node(None, 970, 620, glow=[420, "#fff0b055"], o=0).to(1.6, 1, o=1), petals(900, 200, 1400, 40))
    s.cam((0, 100, 120, 1.4), (s.D, 100, 80, 1.24))
    return f
