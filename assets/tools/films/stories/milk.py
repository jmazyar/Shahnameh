"""Bahram Gur and the milk that dried up."""
import episodes
from arezu import whip
from cast import *
from lonbak import bahram, front, guest, room, white_horse
from sets import *
from shapur_birth import hen
from stage import Film


def woman(x, y, **k):
    return lady(x, y, 0, **{"s": 1.06, **k})


def gardener(x, y, **k):
    """Her husband."""
    return Person(x, y, "#c98f28", "#8a5a3c", "cap", "#8d8478", **{"hatc": "#2b2440", "s": 1.06, **k})


def guest_rides(x, y, **k):
    """Bahram in the plain clothes on his white horse: the red coat is what one sees."""
    return white_horse(x, y, rider="guest", **{"robe": "#c4382f", "trousers": "#2f7a56", **k})


def officer(x, y, n=0, **k):
    return Person(x, y, "#3b2a4a", ("#7c1f2c", "#1f5a6a")[n], "turban", ("#1b1118", "#5a3620")[n], **{"hatc": "#d9a93a", "s": 1.12, **k})


def cow(x, y, s=1.12, **k):
    return Beast(episodes.cow(), x, y, s, **k)


def lamb(x, y, s=1.1, flip=1):
    c, dark = "#fbf6ea", "#5a4a40"
    o = "".join(P(rib([(X, -34), (X + 1, -16), (X, 0)], [8, 6, 6]), dark, INK, 1.2) for X in (-32, -18, 18, 32))
    o += union([cr([(math.cos(a / 14 * math.tau) * (50 + 6 * (a % 2)), -54 + math.sin(a / 14 * math.tau) * (27 + 5 * (a % 2))) for a in range(14)], True)], c, 1.6)
    o += "".join(P(f"M{X} {Y}q6 -9 11 0q-3 7 -8 3", "none", "#c9b99a", 1.5) for X, Y in ((-34, -58), (-12, -66), (10, -56), (-22, -42), (4, -38), (24, -68)))
    o += P(cr([(38, -82), (56, -92), (76, -76), (82, -60), (70, -54), (48, -62)], True), dark, INK, 1.4) + P(cr([(44, -84), (26, -80), (36, -70)], True), dark, INK, 1.2) + C(62, -76, 3, "#fff") + C(63, -76, 1.6, "#111")
    return Beast(o, x, y, s, flip)


def jug(x=0, y=0, **k):
    o = P(cr([(-14, 0), (-29, -26), (-22, -50), (-9, -62), (-11, -78), (11, -78), (9, -62), (22, -50), (29, -26), (14, 0)], True), "#c47a35", INK, 1.6) + P("M10 -70Q36 -66 25 -42", "none", INK, 6) + P("M10 -70Q36 -66 25 -42", "none", "#c47a35", 3)
    return Node(o + P("M-25 -38Q0 -28 25 -38M-28 -28Q0 -18 28 -28", "none", "#7a3b22", 2), x, y, size=1.3, **k)


def dish(x=0, y=0, what="#fffdf6", s=1, **k):
    """The blue bowl; what: the colour of what is in it."""
    o = P("M-52 -40H52Q44 0 18 4H-18Q-44 0 -52 -40Z", "#1f6f78", INK, 1.8) + P("M-52 -40A52 11 0 1 0 52 -40A52 11 0 1 0 -52 -40Z", what or "#14504f", INK, 1.6) + vine(-36, -18, 36, -18, 8, GOLD, 24)
    return Node(o, x, y, s=s, size=1.3, **k)


def bread(x, y, **k):
    return Node("".join(P(cr([(X - 34, Y), (X - 18, Y - 13), (X + 18, Y - 13), (X + 34, Y), (X, Y + 8)], True), "#e8b565", INK, 1.3) + P(f"M{X - 14} {Y - 7}l8 7M{X} {Y - 9}l8 9", "none", "#b0762f", 1.4) for X, Y in ((0, 0), (8, -9))), x, y, size=1.3, **k)


def broom():
    return Node(P("M0 -70V74", "none", INK, 7) + P("M0 -70V74", "none", "#a8743f", 4) + P("M-7 66H7L26 122H-26Z", "#e6bf73", INK, 1.5) + "".join(P(f"M{k * .3} 72L{k} 120", "none", "#a8743f", 1.2) for k in (-18, -9, 0, 9, 18)) + P("M-9 74H9", "none", "#c4382f", 5), size=1.2)


def steam(x, y, **k):
    return Node(None, x, y, dust=dict(n=16, box=[-32, -8, 32, 0], vy=-44, sway=13, life=2, size=[7, 18], colors=["#ffffff55"]), **k)


def hearth(x, y, burns=None, porridge="#f3e2c2"):
    """The pot over the fire of the painting; burns: when the fire is lit."""
    o = 0 if burns else 1
    logs = Node("".join(P(rib([(-44, 6 - k * 8), (0, -2 - k * 6), (44, 8 - k * 9)], [8, 8, 6]), "#7a4a2a", INK, 1.3) for k in range(2)) + P("M-70 10L-36 -128M70 10L36 -128", "none", INK, 7), size=1.2)
    flames, mist = Node(None, 0, -10, glow=[210, "#f9a84c55"], o=o), steam(0, -140, o=o)
    lit = fire(0, 0, 80, 66, 7, 4, 26, o=o)
    if burns:
        for q in (flames, lit, mist):
            q.to(burns, .8, o=1)
    pot = P(cr([(-52, -128), (-58, -94), (-32, -62), (32, -62), (58, -94), (52, -128)], True), "#4b5160", INK, 2) + P("M-56 -128A56 11 0 1 0 56 -128A56 11 0 1 0 -56 -128Z", porridge, INK, 1.8)
    return Node(None, x, y, kids=[flames, logs, lit, Node(pot, size=1.2), mist])


def grass(x, y, **k):
    r = random.Random(4)
    o = "".join(P(rib([(a * .5, 0), (a * .8, -h * .6), (a, -h)], [3.4, 4.4, 0], 8), ("#7fae5a", "#5f9a5a", "#a3c56a")[i % 3], "#2f6239", .8) for i in range(34) for a, h in [(r.uniform(-72, 72), r.uniform(50, 104))])
    return Node(o, x, y, size=1.2, **k)


def yard(kind="day", hills=61, c1="#cfe2b4", c2="#9dc08c"):
    """The farmyard of the painting: layers, and the house whose door can open."""
    house = front(330, 710, 440, 340)
    return [sky(kind), drift(160, 1, 700, 9), far_hills(None, 420, .35, hills), meadow(640, c1, c2, step=78), house, trees(("blossom", 1190, 700, 330), ("cypress", 1540, 720, 380), depth=.9)], house


def hens(s, *places):
    out = []
    for i, (x, y, flip) in enumerate(places):
        h = s.add(hen(x, y, ("#fbf6ea", "#a8562a", "#c98f28")[i % 3], flip, 1.05))
        h.body.swing("r", 9, 1.3 + i * .25, i * .3)
        out.append(h)
    return out


def swap(t, a, b):
    """The same person in another position."""
    a.hide(t, .25)
    b.at["o"] = 0
    b.show(t, .25)


def carry(p, what, t=0, x=56, y=-96):
    """Holds something with both hands."""
    p.front.hold(t, x + 18, y - 4, .3)
    p.back.hold(t, x - 24, y, .3)
    return p.hold.kids.insert(len(p.hold.kids) - 1, what) or what


def village(kind="day"):
    houses = Node(more.house(-180, 662, 280, 210) + more.house(170, 650, 230, 170) + more.house(1010, 648, 240, 180) + more.house(1330, 660, 300, 220), depth=.7, size=.9)
    return [sky(kind), drift(160, 1, 300, 9), far_hills(None, 400, .35, 66), houses, meadow(640, "#e2ddae", "#bdb583", step=100)]


def film():
    f = Film("milk", "#7c1f2c")

    # two arrows for the dragon
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3], ROCK[0]], 420, .35, 12), meadow(640, "#dfd9a4", "#b3b277", step=84))
    drake = s.add(Dragon(1110, 590, .85, -1, "#b9772a", "#f0d58a", points=((-820, 220), (-700, 90), (-560, 210), (-420, 100), (-290, 200), (-140, 90), (0, 0))))
    king = s.add(white_horse(-220, 846, rider=True))
    king.front.hand.add(bow(0, 0, 90, 1.05))
    king.front.hold(0, 132, -124, .1)
    king.back.hold(0, 62, -122, .1)
    king.gallop(0, 1.5, x=430)
    drake.blow(.3, 1.6)
    for t, x, y in ((1.9, -90, 62), (3, 20, -14)):
        king.back.hold(t - .35, 14, -122, .3).hold(t, 62, -122, .12)
        s.add(arrow(t, 560, 545, 1110 - x * .85 - 30, 590 + y * .85, .28, stay=False))
        shaft = Node(P("M-52 0H20", "none", INK, 5) + P("M-52 0H20", "none", "#a8743f", 3) + P("M-52 0l-12 -8h18l8 8l-8 8h-18Z", "#f7f3ea", INK, .9), x + 24, y, r=180, o=0, size=1.2).to(t + .28, .03, o=1)
        drake.add(shaft)
        drake.head.to(t + .28, .12, r=-18).to(t + .42, .3, r=0)
    drake.head.to(3.8, .9, IN, r=34)
    drake.to(3.7, 1, IN, y=742, sy=.55)
    s.add(dustcloud(1160, 790, 400, o=0).to(4.5, .2, o=1).to(5.3, .8, o=0))
    s.add(Node(None, 960, 700, o=0, dust=dict(n=60, box=[-60, -60, 120, 60], vx=-250, vy=-62, sway=26, life=2.8, size=[12, 40], colors=["#7fb05a55", "#a9c94a44", "#5f8f3a44"])).to(3.9, .7, o=1))
    king.front.hold(4.9, 40, -150, .6)
    king.back.hold(4.9, 40, -100, .5)
    king.rider.to(5.2, 1, r=13)
    king.head.to(5.2, .8, r=15)
    king.head.shut(5.6)
    s.cam((0, -60, 60, 1.16), (1.8, 0, 60, 1.16), (4.4, 0, 90, 1.24), (s.D, -170, 90, 1.45))

    # alone through the land
    s = f.shot(0, 1, 3)
    s.add(sky("day"), sun(1130, 170, 1.15), *village()[1:])
    a = s.at(1)
    folk = [s.add((noble, lady, noble)[i](x, 744 + i * 6, i + 1, s=.78, flip=d)) for i, (x, d) in enumerate(((360, 1), (470, -1), (1330, -1)))]
    folk[0].talk((.5, 3))
    folk[1].talk((3, 5))
    ride = s.add(guest_rides(-180, 848))
    ride.step(0, a, x=600, period=1)
    ride.step(a, s.D - a, x=930, period=1.5)
    s.add(thought(330, 250, portrait("crown", s=1.05), t=1.6, s=.85).to(1.6, a - 1.8, LINEAR, x=640).to(a - .3, .5, o=0))
    ride.head.to(1.2, .6, r=-6).to(2.8, .6, r=6).to(a, .7, r=13)
    ride.front.hold(a + .2, 34, -206, .6).hold(a + 1.6, 90, -120, .6)
    ride.rider.to(a + .4, .9, r=8)
    s.add(thought(800, 300, jug(-20, 62, s=1.7, kids=[Node(None, 0, -40, glow=[90, "#bfe0f088"])]), t=a + 1, s=.85, light="#cfe8f8aa").to(a + 1.1, s.D - a - 1.1, LINEAR, x=950))
    s.wash("#f9c04c", (0, 0), (a - .5, 0), (s.D, .16))
    s.cam((0, -140, 60, 1.16), (a, -40, 50, 1.16), (s.D, 90, 60, 1.3))

    # treat this house as your own
    s = f.shot(0, 3, 5)
    a = s.at(1)
    layers, house = yard()
    s.add(*layers)
    hens(s, (180, 790, 1), (1010, 752, -1), (1120, 770, 1))
    horse = s.add(guest_rides(1800, 846, flip=-1))
    horse.step(0, 2.4, x=1160, period=.95)
    horse.rider.to(2.9, .25, o=0)
    she = s.add(woman(660, 828, front=(28, -100)))
    she.back.hold(0, -58, -176, .1)
    she.hold.kids.insert(1, jug(-50, -152))
    her = s.add(guest(960, 830, flip=-1))
    her.at["o"] = 0
    her.show(2.9, .25)
    her.walk(3.1, .5, x=890, pace=.3)
    her.front.hold(3.3, 24, -92, .4)
    her.lean(3.4, 7, .5)
    her.talk((3.3, a - .1))
    she.head.to(1, .4, r=-5).to(2, .4, r=0)
    she.talk((a, s.D - .3))
    she.front.hold(a - .1, 80, -138, .6)
    house.open(a + .8)
    she.turn(a + 1.5, -1)
    she.front.hold(a + 1.6, 96, -146, .6)
    man = s.add(gardener(330, 716, s=.96, o=0).to(a + 1, .3, o=1))
    man.walk(a + 1.4, 1, x=400, y=800, s=1.02)
    man.front.hold(a + 2.4, 60, -150, .5)
    her.lean(a + .8, 0, .5)
    s.cam((0, 60, 50, 1.14), (a, 0, 70, 1.24), (s.D, -120, 80, 1.32))

    # bread and yogurt
    s = f.shot(1, 0, 2)
    s.add(*room())
    a = s.at(1)
    s.add(Node(None, 560, 822, dust=dict(n=24, box=[-90, -8, 90, 6], vx=26, vy=-22, sway=12, life=1.3, size=[5, 14], colors=["#e8cfae88"])).to(1.6, .3, o=0))
    s.add(rug(960, 716, 700, 110, "#8a5a3c", "#5a3620", o=0, sx=.06).to(1.9, .1, o=1).to(2, .7, OUT, sx=1))
    she = s.add(woman(420, 826))
    stick_ = broom()
    she.front.hand.add(stick_.to(1.75, .15, o=0))
    she.front.hold(0, 62, -100, .1)
    she.back.hold(0, 44, -120, .1)
    she.lean(0, 7, .1).lean(1.7, 0, .3)
    stick_.at["r"] = -43
    stick_.swing("r", 17, .7, 0, 0, 1.7)
    she.walk(0, 1.6, x=640)
    she.front.hold(1.8, 92, -66, .3).hold(2.5, 60, -100, .3)
    he = s.add(guest(1720, 818, flip=-1))
    he.walk(1.6, 1.3, x=1110)
    sits = s.add(guest(1110, 806, flip=-1, seated=True, s=1.14, front=(52, -66)))
    swap(2.9, he, sits)
    food = Node(None, 0, 0, o=0, kids=[dish(0, 0, s=.8), bread(66, -4)])
    carry(she, food, 2.5, 52, -92)
    food.to(2.7, .25, o=1).to(4, .2, o=0)
    she.walk(3.1, .7, x=760, pace=.35)
    she.lean(3.7, 14, .4).lean(4.4, 0, .4)
    s.add(Node(None, 0, 0, o=0, kids=[dish(900, 806, s=.9), bread(990, 806)]).to(4, .2, o=1))
    sits.front.hold(4.4, 92, -40, .4).hold(5.1, 20, -98, .5).hold(6.1, 60, -66, .5)
    she.front.hold(a, 60, -140, .5)
    she.talk((a, s.D - .4))
    she.head.to(a, .4, r=-7).to(a + 1.2, .4, r=5)
    s.add(thought(1110, 262, portrait("crown", s=1.05), t=a - .2, s=.85))
    s.cam((0, -160, 60, 1.22), (2.2, 0, 60, 1.18), (s.D, 110, 60, 1.28))

    # a lamb for the guest
    s = f.shot(1, 2, 4)
    a = s.at(1)
    layers, house = yard(hills=61)
    s.add(layers[0], Node(rect(L, T, WIDE, HIGH, lg(*SKIES["dusk"])), depth=.15, size=.3, o=0).to(a + 1, 1.8, o=1), *layers[1:])
    hens(s, (170, 790, 1), (1040, 750, 1))
    s.add(hearth(1290, 780, a + 2))
    sheep = s.add(lamb(560, 826))
    sheep.hold.swing("r", 2.5, 1.1)
    man = s.add(gardener(760, 830, front=(36, -100)))
    she = s.add(woman(1010, 828, flip=-1))
    she.talk((0, a - .4))
    she.front.hold(.3, 96, -120, .5).shake(1, a - .8, 9, .6).hold(a, 40, -100, .5)
    man.head.to(1.4, .4, r=8)
    man.talk((a - .8, a + 1.2))
    man.front.hold(a - 1, 78, -176, .3).shake(a - .7, a + .9, 20, .35)
    man.back.hold(a - 1, -70, -160, .3).shake(a - .7, a + .9, 20, .4)
    man.turn(a + 1.1, -1)
    man.front.hold(a + 1.1, 70, -70, .4)
    man.back.hold(a + 1.1, -36, -100, .4)
    sheep.to(a + 1.1, .3, sx=-1)
    man.walk(a + 1.4, s.D - a - 1.4, x=20, pace=.6)
    sheep.walk(a + 1.4, s.D - a - 1.4, x=-180, pace=.5)
    she.turn(a + 1, 1)
    she.walk(a + 1.1, .8, x=1170, pace=.35)
    ladle = Node(P("M0 -60V60", "none", INK, 7) + P("M0 -60V60", "none", "#a8743f", 4), o=0, r=40, size=1.2)
    she.front.hand.add(ladle.to(a + 1.9, .2, o=1))
    she.front.hold(a + 1.9, 88, -150, .4).shake(a + 2.3, s.D, 14, .8)
    s.cam((0, -20, 80, 1.26), (a + .9, 0, 80, 1.26), (s.D, 190, 70, 1.3))

    # tell me about King Bahram
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(*room(570, True), rug(620, 716, 860, 120, "#8a5a3c", "#5a3620"), candle(1240, 720, 1.05))
    s.add(extra(scenes.fruit(0, 0, 1), 800, 812, 1.05), jug(890, 812))
    bed = s.add(lying(guest(0, 0, front=(24, -92), back=(-30, -80)), 760, 800, -90))
    bed.kids[0].hold.swing("r", 2.5, 1.7)
    bed.kids[0].head.swing("r", 9, 2.1)
    sits = s.add(guest(560, 822, seated=True, s=1.16, front=(56, -66)))
    swap(a - 1.1, bed, sits)
    she = s.add(woman(1080, 822, seated=True, s=1.1, flip=-1, front=(46, -64)))
    sits.front.hold(a - .1, 84, -100, .5).hold(a + 1.7, 50, -70, .5)
    sits.talk((a, s.D - .4))
    she.head.to(a - .8, .4, r=-5).to(a + 1.6, .4, r=8)
    she.front.hold(a + 1.8, 30, -104, .5)
    s.wash("#0d1a47", (0, .3), (s.D, .2))
    s.cam((0, -120, 80, 1.24), (s.D, 10, 110, 1.36))

    # the officers
    s = f.shot(2, 2, 4)
    a = s.at(1)
    b = a + (s.D - a) * .5
    s.add(*village("dusk"))
    for i in range(2):
        s.add(Horse(-300 - i * 230, 768 + i * 14, .62, col=("#2b2630", "#8a5a3c")[i], cloth="#7c1f2c", robe="#3b2a4a", trousers="#7c1f2c", hat="turban", beard="#1b1118")).step(0, 2.8, x=340 - i * 210, period=.7)
    poor = s.add(Person(850, 826, "#9cae8a", None, "cap", "#5a3620", flip=-1, s=1.04, hatc="#2f7a56"))
    wife = s.add(lady(1290, 822, 1, s=1.02, flip=-1))
    one, two = s.add(officer(-60, 830)), s.add(officer(60, 800, 1))
    one.walk(.4, 2.4, x=640, pace=.45)
    two.walk(.2, 3, x=1080, pace=.45)
    for p in (poor, wife):
        p.front.hold(1.6, 30, -110, .5)
        p.lean(2, -5, .5)
    one.talk((2.8, b - .6))
    one.front.hold(2.9, 104, -148, .3).shake(3.2, a + 1, 12, .4)
    poor.front.hold(a, 70, -160, .3).hold(a + 1.6, 60, -110, .3)
    poor.back.hold(a, -60, -160, .3).hold(a + 2.4, -46, -84, .4)
    poor.talk((a, a + 1.2))
    purse = lambda: Node(P(cr([(-6, 0), (-20, 22), (-12, 42), (14, 42), (22, 22), (6, 0)], True), "#c4382f", INK, 1.5) + P("M-9 2H9", "none", GOLD, 5), size=1.5, o=0)
    poor.front.hand.add(purse().to(a + 1.4, .2, o=1).to(a + 2.2, .15, o=0))
    one.front.hold(a + 1.7, 96, -112, .4).hold(a + 2.4, 34, -100, .4)
    one.front.hand.add(purse().to(a + 2.2, .15, o=1))
    poor.head.to(a + 2.5, .4, r=16)
    two.talk((b, s.D - .3))
    two.front.hold(b - .3, 106, -146, .3).shake(b, s.D, 9, .4)
    wife.front.hold(b + .5, 14, -172, .4)
    wife.back.hold(b + .5, 2, -160, .4)
    wife.head.to(b + .5, .5, r=14)
    wife.lean(b + .4, 7, .5)
    s.cam((0, -120, 50, 1.14), (a, -60, 80, 1.26), (b, -20, 85, 1.3), (s.D, 250, 100, 1.46))

    # a dark thought
    s = f.shot(2, 4, 8)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(*room(570, True), rug(620, 716, 860, 120, "#8a5a3c", "#5a3620"))
    s.add(candle(350, 740, 1.05).to(c - .5, .5, o=0))
    sits = s.add(guest(600, 822, seated=True, s=1.18, front=(56, -66)))
    sits.head.to(.1, .6, r=14).to(a, .5, r=-4).to(b, .4, r=4)
    sits.front.hold(.1, 18, -92, .6).hold(a + .2, 84, -96, .5).hold(b, 84, -84, .3).shake(b + .3, c - .3, 14, .5)
    sits.back.hold(a + .2, -66, -92, .5)
    giver = Node(None, kids=[bahram(-60, 96, s=.66, front=(84, -112)), lady(60, 96, 3, s=.6), noble(120, 96, 1, s=.6)])
    for p in giver.kids[1:]:
        p.walk(a + 1.5, 2, x=p.at["x"] + 26, pace=.4)
    s.add(thought(1010, 262, giver, t=a, s=.95).to(b - .4, .4, o=0))
    hard = bahram(-30, 96, s=.68, front=(70, -206))
    hard.front.hand.add(blade(170, 1.1))
    hard.hold.swing("r", 3, .7)
    low = lady(82, 96, 3, s=.58, seated=True, flip=-1)
    s.add(thought(1010, 262, Node(None, kids=[hard, low]), t=b, s=.95, light="#7d1f1499").to(c + .8, .8, o=0))
    bed = s.add(lying(guest(0, 0, front=(24, -92), back=(-30, -80)), 800, 800, -90))
    swap(c - .1, sits, bed)
    bed.kids[0].hold.swing("r", 2, 1.9)
    bed.kids[0].head.swing("r", 7, 2.3)
    s.wash("#0a1238", (0, .2), (b, .3), (c, .5), (s.D, .56))
    s.cam((0, -110, 80, 1.3), (a, 0, 30, 1.2), (c, -20, 62, 1.2), (s.D, -170, 120, 1.5))

    # not a drop
    s = f.shot(3, 0, 2)
    a = s.at(1)
    layers, house = yard("dawn", 61, "#c9dcae", "#97ba8a")
    s.add(*layers)
    hens(s, (180, 780, 1), (560, 752, -1))
    s.add(hearth(1370, 760))
    man = s.add(gardener(1490, 786, flip=-1, s=.98))
    man.front.hold(0, 70, -140, .1).shake(0, s.D, 10, .9)
    calf = s.add(cow(820, 800))
    calf.hold.swing("r", .7, 2.3)
    she = s.add(woman(1620, 832, flip=-1))
    hay = grass(0, 24, s=.72)
    carry(she, hay, 0, 54, -100)
    she.walk(0, 2, x=1210, pace=.5)
    she.lean(2, 16, .4).lean(2.7, 0, .3)
    hay.to(2.3, .2, o=0)
    s.add(grass(1130, 822, o=0).to(2.3, .25, o=1))
    she.walk(2.7, a + .4 - 2.7, x=644, pace=.4)
    sits = s.add(woman(644, 834, seated=True, s=1.12, front=(60, -64)))
    swap(a + .4, she, sits)
    s.add(dish(758, 836, None, .86, o=0).to(a + .3, .2, o=1).to(a + 3, .2, o=0))
    sits.front.hold(a + .7, 101, -58, .3)
    sits.front.shake(a + 1, a + 2.4, 7, .45)
    sits.front.hold(a + 2.6, 72, -74, .3).hold(a + 3.1, 70, -118, .4)
    sits.hold.add(dish(76, -92, None, .8, o=0, r=0).to(a + 3, .2, o=1).to(a + 3.2, .4, r=-58, y=-104))
    sits.back.hold(a + 3, -66, -110, .4)
    sits.head.to(a + 1, .4, r=10).to(a + 3, .4, r=-4)
    s.cam((0, 200, 60, 1.2), (2.4, 170, 70, 1.24), (a + .6, -20, 90, 1.34), (s.D, -90, 110, 1.56))

    # the king's heart has turned
    s = f.shot(3, 2, 6)
    a, b = s.at(2), s.at(3)
    layers, house = yard("dawn", 61, "#c9dcae", "#97ba8a")
    s.add(*layers)
    house.open(a - .2)
    hens(s, (170, 780, 1), (560, 752, -1))
    listens = s.add(guest(330, 716, s=.98, o=0).to(a, .3, o=1))
    listens.walk(a + .3, .9, x=410, y=770, pace=.45)
    listens.front.hold(a + 1.6, 18, -150, .5)
    listens.head.to(b + 1, .5, r=12)
    s.add(hearth(1390, 760))
    calf = s.add(cow(690, 800))
    calf.hold.swing("r", .7, 2.3)
    s.add(grass(990, 812))
    man = s.add(gardener(1500, 800, flip=-1, s=1.04))
    man.walk(.8, 1.4, x=1345, y=832, pace=.45)
    she = s.add(woman(640, 836, s=1.1))
    she.walk(0, 2, x=1150, pace=.4)
    she.talk((0, a - .2), (a, b - .2), (b, s.D - .3))
    she.front.hold(0, 84, -190, .3).hold(a, 80, -130, .5).shake(a + .4, b, 10, .5).hold(b, 70, -150, .5).shake(b + .4, s.D, 9, .7)
    she.back.hold(0, -70, -180, .3).hold(a, -40, -100, .5)
    man.front.hold(a, 24, -146, .5)
    man.back.hold(a + 1, -56, -130, .5)
    man.head.swing("r", 5, 1.1, 0, b, s.D)
    s.add(thought(850, 262, portrait("crown", s=1.1), t=a, s=.95, light="#7d1f1499").to(b - .3, .4, o=0))
    third = (s.D - b) / 3
    moon = [Node(C(0, 0, 62, "#6f7690", INK, 2) + P(cr([(-30, -20), (-6, -34), (14, -18), (-8, -4)], True), "#5a607a", "none", 0) + C(22, 20, 12, "#5a607a") + C(-18, 26, 8, "#5a607a"), 0, -14, size=1.2), Node(cloud(0, 0, .9, 1, "#8d93a8", "#4a5068"), 40, 30, size=1)]
    nest = [hen(-46, 66, "#fbf6ea", 1, 1.9), Node(P(cr([(-56, 0), (-44, 22), (44, 22), (56, 0), (0, 10)], True), "#c98f28", INK, 1.6) + "".join(P("M0 -20C13 -20 17 2 13 9C8 16 -8 16 -13 9C-17 2 -13 -20 0 -20Z", c, INK, 1.4).replace("<path", f'<path transform="translate({x} 0)"') + P(f"M{x - 8} -8l6 6l-3 5l8 4", "none", INK, 1.6) for x, c in ((-26, "#7d7a5a"), (2, "#5f6a4a"), (30, "#7d7a5a"))), 62, 66, size=1.6)]
    for i, kids in enumerate(([dish(0, 40, None, 1.5)], moon, nest)):
        t = b + i * third
        cloud_ = s.add(thought(850, 262, *kids, t=t, s=.95, light="#6f7c9c99"))
        if i < 2:
            cloud_.to(t + third - .3, .3, o=0)
    s.cam((0, 40, 60, 1.14), (a, 60, 30, 1.13), (b, 60, 10, 1.13), (s.D, 80, 0, 1.13))

    # his prayer
    s = f.shot(4, 0, 2)
    a = s.at(1)
    s.add(*room(), rug(800, 716, 800, 120, "#8a5a3c", "#5a3620"))
    s.add(Node(P("M716 210L884 210L1130 830L620 830Z", "#fff0b0", "none", 0), o=0, size=.6).to(a - .5, 2, o=.3))
    he = s.add(guest(420, 820, s=1.16))
    he.head.to(0, .5, r=15)
    he.front.hold(0, 16, -158, .4)
    he.walk(.5, a - .8, x=720, pace=.6)
    kneels = s.add(guest(740, 816, seated=True, s=1.22, front=(50, -80), back=(-30, -80)))
    swap(a - .2, he, kneels)
    kneels.front.hold(a + .2, 74, -170, .8)
    kneels.back.hold(a + .2, -68, -164, .8)
    kneels.head.to(a + .2, .7, r=-10)
    kneels.talk((a + .2, s.D - 1.2))
    c = a + (s.D - a) * .45
    throne_ = Node(None, 0, 0, kids=[Node(more.throne(110, 130, "#1f6f78"), 0, 92, size=1.2), Node(crown(0, 0, 1.2), 0, 24, size=1.5).to(c + 1.2, 1.8, y=-90).to(c + 2.6, .6, o=0)])
    s.add(thought(1090, 290, throne_, t=c - .3, s=.95))
    kneels.lean(s.D - 1.4, 12, .8)
    kneels.front.hold(s.D - 1.4, 24, -92, .8)
    s.cam((0, -140, 60, 1.24), (a, -20, 60, 1.22), (s.D, 60, 20, 1.2))

    # milk like rain
    s = f.shot(4, 2, 6)
    a, b = s.at(1), s.at(3)
    layers, house = yard("day")
    s.add(layers[0], sun(1330, 190), *layers[1:])
    flock = hens(s, (180, 780, 1), (540, 752, -1), (1080, 756, -1))
    for i, h in enumerate(flock):
        h.swing("y", -14, .5, i * .3, a, s.D)
    s.add(hearth(1370, 760))
    calf = s.add(cow(820, 800))
    calf.hold.swing("r", .7, 2.3)
    s.add(grass(1130, 822))
    m = 1.5
    for i, x in enumerate((742, 760, 777)):
        s.add(Node(P("M0 0Q1.5 20 -1 42", "none", "#9fb7c9", 5.4) + P("M0 0Q1.5 20 -1 42", "none", "#ffffff", 3.8), x, 782, sy=0, size=2).to(m + i * .1, .2, sy=1).swing("sy", .16, .34, i * .33, m, s.D))
    s.add(dish(760, 838, None, .92))
    s.add(dish(760, 838, s=.92, o=0).to(m + .6, 1, o=1))
    s.add(Node(None, 760, 800, o=0, dust=dict(n=14, box=[-24, -4, 24, 4], vy=-50, sway=14, life=.6, size=[2, 5], colors=["#ffffff"])).to(m + .2, .2, o=1))
    she = s.add(woman(644, 834, seated=True, s=1.12, front=(60, -64)))
    she.front.hold(.1, 101, -58, .4).shake(.7, s.D, 6, .5)
    she.head.to(.1, .4, r=9).to(m + .5, .4, r=-5)
    she.back.hold(m + .5, -66, -200, .5).shake(m + 1.2, s.D, 12, .6)
    she.talk((.1, 1.4), (a, s.D - .4))
    man = s.add(gardener(1490, 786, flip=-1, s=.98))
    man.front.hold(0, 70, -140, .1)
    man.walk(a - 1.2, 1.4, x=1240, y=834, s=1.06, pace=.35)
    man.front.hold(a + .3, 66, -230, .4).shake(a + .8, s.D, 18, .5)
    man.back.hold(a + .3, -66, -230, .4).shake(a + .8, s.D, 18, .5)
    man.hold.swing("y", -13, .5, 0, a + .6, s.D).swing("r", 5, 1, 0, a + .6, s.D)
    man.talk((b, s.D - .3))
    s.cam((0, -80, 120, 1.6), (m + .8, -70, 120, 1.56), (a + .2, 80, 60, 1.18), (s.D, 100, 55, 1.18))

    # porridge, and a whip
    s = f.shot(5, 0, 2)
    a = s.at(1)
    layers, house = yard("day")
    s.add(*layers)
    hens(s, (180, 780, 1), (420, 760, -1))
    s.add(rug(1050, 740, 560, 100, "#8a5a3c", "#5a3620"))
    king = s.add(guest(1110, 824, seated=True, s=1.2, flip=-1, front=(54, -70)))
    she, man = s.add(woman(420, 828)), s.add(gardener(240, 832))
    pot = Node(None, 0, 0, kids=[dish(0, 0, "#f3e2c2", .85), steam(0, -40, s=.6)])
    carry(she, pot, 0, 54, -96)
    she.walk(0, 1.5, x=850)
    man.walk(0, 1.7, x=690)
    she.lean(1.5, 10, .4).lean(2.3, 0, .4)
    pot.to(2, .2, o=0)
    s.add(Node(None, 960, 818, o=0, kids=[dish(0, 0, "#f3e2c2", .9), steam(0, -40, s=.6)]).to(2, .2, o=1))
    she.talk((1.6, 2.6))
    she.front.hold(2.2, 40, -104, .4)
    she.back.hold(2.2, -24, -104, .4)
    king.front.hold(2.2, 100, -40, .4).hold(2.8, 18, -100, .4)
    she.walk(a - .2, .7, x=690, y=800, pace=.35)
    man.walk(a + .1, .8, x=880, pace=.4)
    king.talk((a, s.D - 1))
    lash = lambda: Node(None, s=.7, o=0, kids=[whip()])
    his, given = lash(), lash()
    king.front.hand.add(his.to(a - .2, .25, o=1).to(a + 2.1, .15, o=0))
    king.front.hold(a - .2, 96, -132, .5)
    man.front.hold(a + 1.2, 92, -128, .5).hold(a + 2.4, 62, -150, .5)
    man.front.hand.add(given.to(a + 2.1, .15, o=1))
    for q in (his, given):
        q.at["r"] = 85
    man.turn(a + 2.7, -1)
    man.walk(a + 2.8, s.D - a - 2.8, x=500, pace=.4)
    s.cam((0, -60, 60, 1.16), (2, 60, 90, 1.3), (s.D, 90, 100, 1.38))

    # every rider bows
    s = f.shot(5, 2, 4)
    a = s.at(1)
    s.add(sky("day"), drift(160, 1, 300, 9), far_hills([ROCK[4], ROCK[2], ROCK[3]], 400, .35, 67), meadow(640, step=84))
    road = P(cr([(-260, 730), (300, 716), (900, 726), (1500, 712), (1880, 722), (1880, 1060), (-260, 1060)], True), "#ecdcb4", "#b99762", 2)
    s.add(Node(road, depth=.95, size=.75))
    for i in range(7):
        s.add(knight(1750 + i * 120, 744 + i % 2 * 8, i, s=.42, flip=-1, depth=.9)).step(0, 3, x=960 + i * 105, period=.75)
    s.add(Node(P(rib([(596, 540), (690, 452), (800, 420), (862, 424)], [15, 12, 8, 4], 20), "#7a4a2a", INK, 1.6) + blossom(590, 760, 470, seed=9) + "".join(flower(x, y, 9, "#f3b6c2", GOLD, 5) for x, y in ((700, 436), (742, 446), (846, 412), (868, 432), (772, 412))), size=1.2))
    s.add(Node(None, 806, 560, glow=[150, "#ffe9a088"]).swing("s", .1, 1.4), Node(None, 806, 436, s=.95, kids=[whip()]).swing("r", 4, 2.2))
    pair = [s.add(gardener(300, 832)), s.add(woman(440, 836))]
    for i in (3, 2, 1, 0):
        t = 1.7 + i * .22
        k = s.add(knight(1990 + i * 170, 806 - (i % 2) * 22, i, s=.68, flip=-1))
        k.step(0, t, x=1150 + i * 170, period=.6)
        k.rider.to(t + .25, .2, o=0)
    for i in (3, 1, 2, 0):
        t = 2 + i * .22
        on_foot = s.add(Person(975 + i * 135, 838 - (i % 2) * 18, COATS[i][0], None, "helmet", "#241914" if i % 2 else None, flip=-1, seated=True, front=(40, -76), back=(20, -70), o=0))
        on_foot.show(t, .25)
        on_foot.lean(t + .6, 22, .7)
        on_foot.head.to(t + .6, .6, r=14)
    for i, p in enumerate(pair):
        p.head.to(.8, .4, r=-5)
        p.front.hold(2.6 + i * .3, 18, -152, .4)
        p.talk((a + .2 + i * 1.2, a + 1.2 + i * 1.2))
    s.add(thought(370, 250, portrait("crown", s=1.1), t=a, s=.9))
    pair[1].turn(a, -1)
    pair[1].front.hold(a + .1, 76, -140, .4)
    pair[0].front.hold(a + .4, 70, -196, .4)
    pair[0].back.hold(a + .4, -70, -196, .4)
    s.cam((0, 120, 40, 1.14), (a - .6, 90, 60, 1.2), (s.D, -60, 40, 1.2))

    # full of shame
    s = f.shot(5, 4, 6)
    a = s.at(1)
    layers, house = yard("day")
    s.add(*layers)
    hens(s, (180, 780, 1), (980, 752, -1))
    s.add(white_horse(1300, 800, s=.72, flip=-1))
    king = s.add(guest(960, 828, s=1.18, flip=-1))
    for i, (p, q, x) in enumerate(((woman(20, 832), woman(720, 832, seated=True, s=1.12), 720), (gardener(-140, 836), gardener(540, 836, seated=True, s=1.1), 540))):
        s.add(p, q)
        p.walk(0, 1.5, x=x, pace=.3)
        p.front.hold(0, 60, -150, .2)
        swap(1.5, p, q)
        q.front.hold(1.7, 60, -118, .3)
        q.back.hold(1.7, 44, -112, .3)
        q.lean(1.8, 16, .5).lean(a + .8, 0, .7)
        q.head.to(1.8, .4, r=14).to(a + .8, .5, r=-10)
        q.talk((1.8 + i * .3, a - .2))
    king.talk((a, s.D - .1))
    king.hold.swing("r", 3, .5, 0, a, s.D)
    king.head.to(a, .3, r=-9)
    king.front.hold(1.6, 40, -100, .4).hold(a, 74, -120, .4)
    king.back.hold(a, -46, -92, .4)
    s.cam((0, -60, 70, 1.2), (s.D, 0, 95, 1.38))

    # this village is yours
    s = f.shot(5, 6)
    a, b = s.at(1), s.at(2)
    layers = village()
    s.add(layers[0], sun(1240, 180), *layers[1:], trees(("blossom", 610, 700, 270), ("cypress", 960, 690, 250), ("blossom", 1530, 740, 340)))
    man, she = s.add(gardener(330, 832)), s.add(woman(490, 836))
    ride = s.add(guest_rides(900, 850, flip=-1, s=.8))
    ride.head.talk((.2, a - .2), (a, b - .3))
    ride.front.hold(.2, 104, -190, .6).hold(1.6, 120, -140, .6).hold(a, 40, -120, .6)
    ride.head.to(a + .6, .5, r=8).to(b - .5, .4, r=0)
    for i, p in enumerate((man, she)):
        p.front.hold(.8 + i * .3, 70, -190, .4).hold(a, 24, -110, .5)
        p.back.hold(.8 + i * .3, -70, -190, .4).hold(a, 10, -108, .5)
        p.lean(a + .8 + i * .2, 12, .5).lean(b - .3, 0, .4)
        p.front.hold(b + .2 + i * .3, 60, -236, .4).shake(b + .7, s.D, 16, .5)
    ride.to(b - .2, .3, sx=1)
    ride.gallop(b + .1, 2.8, x=2000)
    ride.back.hold(b + .3, 10, -230, .4).shake(b + .7, b + 3, 14, .5)
    s.add(dustcloud(1000, 846, 300, o=0).to(b + .3, .2, o=1).to(b + 2, .8, o=0))
    s.cam((0, -120, 80, 1.3), (a, -90, 70, 1.24), (b, 0, 40, 1.14), (s.D, 0, 30, 1.12))
    return f
