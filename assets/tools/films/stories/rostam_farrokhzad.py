"""Rostam, the son of Farrokhzad, and the last great battle."""
from cast import *
from sets import *
from stage import Film
from shirin import carry, tears

SAND_ROBES = [("#efe6d2", "#8a6a4a"), ("#c9b48c", None), ("#dfe4d0", "#5b6b3a"), ("#d9c3a0", None), ("#f3ead8", "#7d8a9a")]


def yazdegerd(x, y, young=False, **k):
    """The last of the kings."""
    return Person(x, y, "#7a559c", "#c98f28", "crown", None if young else "#4a3626", **{"s": 1.14, "motif": "#f0d078", **k})


def general(x, y, **k):
    """Rostam, the son of Farrokhzad."""
    return Person(x, y, "#c9a24a", "#c4382f", "helmet", "#4a3626", **{"s": 1.18, "motif": "#7c1f2c", **k})


def general_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#e9e2d6", "cloth": "#7a559c", "mane": "#b9ada0", "robe": "#c4382f", "trousers": "#c9a24a", "hat": "helmet", "beard": "#4a3626", "motif": "#f0d078", **k})


def saad(x, y, **k):
    return Person(x, y, "#fbf0dc", "#5b6b3a", "turban", "#241914", **{"s": 1.18, "motif": "#c9b48c", "hatc": "#5b6b3a", "front": (30, -110), "back": (-26, -106), **k})


def saad_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#8a4a2a", "cloth": "#5b6b3a", "mane": "#3b2016", "robe": "#5b6b3a", "trousers": "#fbf0dc", "hat": "turban", "beard": "#241914", "motif": "#c9b48c", **k})


def arab(x, y, n=0, **k):
    robe, coat = SAND_ROBES[n % 5]
    return Person(x, y, robe, coat, "turban", ("#241914", "#4a3626", None)[n % 3], **{"s": 1.04, "motif": "#b99762", "hatc": "#8a6a4a", "front": (30, -110), "back": (-26, -106), **k})


def arab_rides(x, y, n=0, **k):
    robe, trousers = SAND_ROBES[n % 5]
    col = ("#8a5a3c", "#c9a27a", "#5a3a28", "#e9e2d6")[n % 4]
    return Horse(x, y, **{"s": .5, "col": col, "cloth": ("#5b6b3a", "#8a6a4a", "#7d8a9a")[n % 3], "mane": mix(col, "#000000", .45), "robe": robe, "trousers": trousers or "#8a6a4a", "hat": "turban", "beard": "#241914" if n % 2 else None, "motif": "#b99762", **k})


def persian_envoy(x, y, **k):
    return Person(x, y, "#2b4fa0", "#f0c25a", "turban", "#4a3626", **{"s": 1.1, "hatc": "#c4382f", "front": (30, -110), "back": (-26, -106), **k})


def arab_envoy(x, y, **k):
    """The wise man."""
    return Person(x, y, "#f7f3ea", "#7d8a9a", "turban", "#e9e4dc", **{"s": 1.12, "motif": "#b99762", "hatc": "#5b6b3a", "front": (30, -110), "back": (-26, -106), **k})


def armed(rider, l=210, x=84, y=-150, way=10):
    """Gives a rider or a man a spear."""
    lance = rider.front.hand.add(spear(l)).kids[0]
    carry(rider, lance, 0, x, y, .01, way)
    return lance


def silk(s=.8):
    return extra(more.scroll(0, 0), 0, 16, s)


def desk(x, y):
    return Node(rect(-110, -50, 220, 14, "#7a3b22", INK, 1.6) + P("M-96 -36V8M96 -36V8", "none", INK, 10) + P("M-92 -56L-20 -60L70 -56L60 -50H-86Z", "#fffaf0", INK, 1.4), x, y, size=1.3)


def reed():
    return extra(P("M0 8L-7 -56L4 -62L6 6Z", "#d9762b", INK, 1.2), 0, 0, 1, r=30)


def pulpit():
    """The steps of a mosque's pulpit."""
    o = P("M-110 90V60H-80V30H-50V0H-20V-30H10V-60H100V90Z", "#8a5a3c", INK, 2) + P("M-110 60H-80V30H-50V0H-20V-30H10V-60", "none", GOLD, 4) + vine(-60, 66, 90, 66, 12, GOLD, 50) + "".join(P(f"M{x} -60V-140", "none", INK, 7) + P(f"M{x} -60V-140", "none", GOLD, 4) for x in (16, 94))
    return Node(o + P("M4 -140Q14 -186 55 -206Q96 -186 106 -140Z", "#2f7a56", INK, 2) + P("M55 -206V-222", "none", GOLD, 4), size=1.2)


def inside_tent():
    """Within the tent of the general, at night."""
    door = cr([(1000, 640), (1040, 380), (1130, 230), (1230, 380), (1270, 640)], True)
    o = rect(L, T, WIDE, HIGH, "#c98a6a") + "".join(P(f"M{x} {T}L{x + (x - 800) * .22:.0f} 640", "none", ("#8a2433", "#d9a93a")[i % 2], 26) for i, x in enumerate(range(-200, 1900, 130))) + rect(L, 560, WIDE, 40, "#8a2433", GOLD, 3)
    o += P(door, lg("#0d1a47", "#3a68b5"), GOLD, 8) + clip(door, "".join(flower(x, y, 4, "#f0d078", "#fff", 5) for x, y in ((1110, 330), (1160, 290), (1180, 380), (1100, 420), (1210, 440), (1140, 470))) + rect(1000, 580, 280, 70, "#4f7d6c"))
    return [Node(o, depth=.8, size=.6), Node(rect(L, 600, WIDE, 500, "#a87a52", INK, 2), depth=.95, size=.5), rug(780, 660, 1000, 200, "#7c1f2c", "#1a3277")]


def star(x, y, r=20, **k):
    points = "L".join(f"{math.cos(i * math.pi / 8) * q:.1f} {math.sin(i * math.pi / 8) * q:.1f}" for i in range(16) for q in [r * (.34 if i % 2 else 1.5 if i % 4 == 0 else .85)])
    return Node(P(f"M{points}Z", "#fbe9a0", "#c98f28", 1.4), x, y, size=1.3, kids=[Node(None, glow=[r * 4, "#ffe9a055"]).swing("s", .1, 2.1, x * .01 % 1)], **k)


def army_dust(o=0):
    """The dust that two armies raise: clouds from below, and grains in the air."""
    return Node(None, o=o, kids=[Node(None, dust=dict(n=330, box=[-300, 460, 1900, 940], vx=30, vy=-110, sway=40, life=2.8, size=[6, 26], colors=["#a8743f44", "#8a5f3a3d", "#c99a5a55"])),
                                 Node(None, dust=dict(n=170, box=[-300, 200, 1900, 940], vx=40, vy=-60, sway=40, life=2, size=[2, 7], colors=["#a8743f99", "#c99a5aaa", "#f3dcb8bb"]))])


def film():
    f = Film("rostam-farrokhzad", "#5a2a52")
    court = hall(560, a="#7a559c", b="#c98f28")
    hills, sand = far_hills([ROCK[1], ROCK[3], ROCK[0]], 440, .35, 19), meadow(660, *SAND, step=110)
    night = [sky("night"), twinkle(40), far_hills(more.NIGHT, 470, .35, 28), meadow(660, "#8fae8c", "#5f8a70")]
    tent_ = inside_tent()

    # an army at the border
    s = f.shot(0, 0, 1)
    s.add(sky("dawn"), sun(1260, 190), drift(170, 1, 300, 10), hills, sand)
    for i in range(7):
        k = s.add(arab_rides(-60 - i * 150, 756 + (i % 3) * 18, i, s=.48))
        armed(k, 190)
        k.step(0, s.D, x=k.at["x"] + 900)
    lead = s.add(saad_rides(120, 850, s=.76))
    lead.step(0, s.D, x=980)
    lead.front.hold(2, 104, -160, .6)
    s.add(flag(1390, 790, 330, "#7a559c", -1), Node(more.castle(1500, 700, 260, 260, more.PU, more.YE, door=False), size=.9))
    s.cam((0, -120, 40, 1.16), (s.D, 90, 40, 1.14))

    # the king sends his best general
    s = f.shot(0, 1, 2)
    s.add(*court)
    s.add(rug(), seat(1010, 742, "#5a2a52", s=1.18))
    boy = s.add(yazdegerd(1010, 698, True, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(general(-60, 830))
    man.walk(0, 1.5, x=640, pace=.45)
    man.lean(1.6, 20, .5).lean(2.9, 0, .5)
    man.front.hold(1.6, 24, -124, .5)
    boy.talk((.4, 1.6), (2.2, s.D - .4))
    boy.front.hold(2.2, 104, -120, .5)
    for i, (x, n) in enumerate(((330, 1), (450, 2), (1290, 5), (1400, 1))):
        s.add(noble(x, 800 + (i % 2) * 20, n, flip=1 if x < 800 else -1)).lean(1.8 + i * .1, 8, .5)
    s.cam((0, -40, 50, 1.18), (s.D, 20, 60, 1.38))

    # he reads the stars
    s = f.shot(0, 2, 3)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#3a5fa0")), depth=.15, size=.3, o=0).to(.3, 2, o=1), hills, sand)
    s.add(*[star(x, y, r, o=0).show(.8 + i * .3, .6) for i, (x, y, r) in enumerate(((560, 230, 17), (800, 170, 24), (1010, 250, 16), (1180, 170, 20)))])
    man = s.add(general(640, 830))
    disc = Node(P("M0 -30V-12", "none", GOLD, 4) + C(0, 22, 34, GOLD, INK, 1.8) + C(0, 22, 25, "#f6e2a4", INK, 1.2) + P("M-20 12L20 32M-6 44L6 0", "none", "#7d1f14", 3) + C(0, 22, 4, "#7d1f14"), size=1.8)
    man.front.hand.add(disc)
    carry(man, disc, 0, 60, -120, .01)
    carry(man, disc, .5, 74, -206, .8)
    man.head.to(.6, .7, r=-11)
    s.add(Node(more.tent(330, 770, 1.05, "#c4382f", "#f0c25a"), size=.9))
    s.cam((0, 0, 40, 1.14), (s.D, 0, 0, 1.28))

    # thirty months
    s = f.shot(0, 3)
    s.add(sky("red"), hills, sand)
    for i in range(5):
        a, b = s.add(knight(-60 - i * 140, 760 + (i % 3) * 26, i, s=.5)), s.add(arab_rides(1660 + i * 140, 760 + (i % 3) * 26, i, flip=-1))
        for k, way in ((a, 1), (b, -1)):
            armed(k, 200, 96, -150, 60)
            k.gallop(0, 1.7, x=k.at["x"] + way * 760)
            k.front.shake(1.6, s.D, 14, .5)
            k.hold.swing("r", 5, .8, i * .2, 1.7, s.D)
    s.add(Node(None, 800, 840, dust=dict(n=60, box=[-700, -60, 700, 10], vx=20, vy=-34, life=1.8, size=[10, 30], colors=["#e8cfae66"])))
    s.add(flash(1.8, .35), flash(2.7, .3))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 50, 1.3))

    # his head in his hands
    s = f.shot(1, 0, 1)
    s.add(*night)
    for i, (x, y, r) in enumerate(((480, 220, 19), (800, 180, 28), (1080, 240, 20))):
        s.add(star(x, y, r).to(1.4 + i * .3, 1.6, y=y + 130, o=.15))
    s.add(Node(more.tent(1250, 770, 1.1, "#c4382f", "#f0c25a"), size=1))
    man = s.add(general(760, 830, s=1.24))
    man.head.to(.3, .6, r=-11).to(2.6, .8, r=16)
    man.front.hold(.4, 60, -150, .6).hold(2.6, 26, -186, .8)
    man.back.hold(2.6, 2, -182, .8)
    man.lean(2.7, 8, .8)
    s.cam((0, 0, 0, 1.12), (s.D, -30, 50, 1.46))

    # the letter to his brother
    s = f.shot(1, 1, 5)
    s.add(*tent_)
    s.add(candle(990, 730, 1.05))
    a, b, c = s.at(1), s.at(2), s.at(3)
    man = s.add(general(660, 836, s=1.24, seated=True, front=(60, -84)))
    man.head.at["r"] = 7
    s.add(desk(840, 830))
    man.front.hand.add(reed())
    man.front.hold(.1, 94, -76, .5).shake(.8, s.D, 7, .4)
    man.talk((a + .3, b - .3), (b + 1, c - .4), (c + .3, s.D - .4))
    man.head.to(a, .5, r=-6).to(b, .5, r=7)
    dark = Node(cloud(0, 20, 1.2, 1, "#4a4560", "#2a2140"), size=1.2)
    s.add(thought(480, 270, star(0, -10, 40), dark, t=a, s=.8).to(b - .4, .5, o=0))
    steps = pulpit()
    steps.at.update(x=110, y=130)
    two = Node(None, kids=[Node(more.throne(150, 150, "#8a2433"), -110, 90, s=.96, size=1.2), steps.to(b + 1.2, 1.8, y=0)])
    s.add(thought(500, 310, two, t=b, s=.78).to(c - .4, .5, o=0))
    town = Node(None, kids=[Node(more.castle(-140, 90, 280, 130, more.TE, more.OR), size=1), Node(crown(0, 0, 2), 0, -84, size=1.6)])
    s.add(thought(500, 310, town, t=c, s=.8).to(c + 1.6, 1.2, o=0))
    s.cam((0, -60, 50, 1.2), (s.D, -40, 40, 1.24))

    # what will become of people
    s = f.shot(1, 5, 7)
    s.add(sky("dusk"), drift(170, 1, 300, 10), hills, sand)
    s.add(Node(more.house(170, 690, 190, 180) + more.house(1200, 690, 210, 200), depth=.85, size=.9))
    a = s.at(1)
    good = s.add(Person(330, 826, "#a88a5a", None, "turban", "#f7f3ea", s=1.08, hatc="#8a7a5a", motif="#8a7a5a", front=(60, -110)))
    good.front.hand.add(extra(P("M0 -40V130", "none", INK, 9) + P("M0 -40V130", "none", "#8a5a3c", 6), 0, 0))
    good.front.hand.kids[0].at["r"] = -(good.front.now("r") + good.front.lower.now("r"))
    good.head.at["r"] = 10
    good.walk(0, s.D, x=620, pace=.9)
    bad = s.add(Horse(1700, 850, .72, -1, "#2b2630", "#f0c25a", robe="#5a5a2a", trousers="#8a2433", hat="turban", beard="#241914"))
    bad.step(0, a + 1, x=930)
    bad.front.hold(1, 96, -190, .5).shake(1.6, a, 12, .5)
    one, other = s.add(noble(1120, 806, 1)), s.add(noble(1300, 806, 5, flip=-1))
    one.front.hold(.2, 88, -112, .5).hold(a + 1, 24, -106, .4)
    other.front.hold(.2, 88, -112, .5).hold(a + 1, 24, -106, .4)
    one.turn(a + 1.2, -1)
    other.turn(a + 1.3, 1)
    other.walk(a + 1.6, 2.5, x=1700)
    s.cam((0, 0, 50, 1.14), (s.D, 100, 50, 1.24))

    # his mother and his brother
    s = f.shot(1, 7, 10)
    s.add(*hall(560, a="#c4382f", b="#1f6f78", arch=(620, 330, 420), windows=(60, 1180)))
    s.add(rug(800, 660, 900, 190, "#1f3f4a", "#c98f28"))
    a, b = s.at(1), s.at(2)
    mother = s.add(lady(980, 816, 1, flip=-1, seated=True, s=1.12, hair="#d9d3cc", front=(50, -76)))
    bro = s.add(Person(560, 828, "#1f6f78", "#c9a24a", "turban", "#4a3626", s=1.14, hatc="#c4382f", motif="#7c1f2c"))
    note = silk(.72)
    bro.front.hand.add(note)
    carry(bro, note, 0, 72, -130, .01)
    bro.head.at["r"] = 6
    bro.talk((.2, a - .2), (a + .2, a + 2.6))
    tears(mother, .8, s.D)
    mother.head.to(.6, .6, r=10)
    mother.front.hold(1, 22, -122, .6)
    note.to(a + 2.6, .3, o=0)
    bro.front.hold(a + 2.7, 100, -100, .6)
    bro.walk(a + 2, 1, x=720, pace=.4)
    mother.front.hold(a + 3, 84, -120, .6)
    s.add(thought(790, 296, portrait("crown", None, s=1.4), t=a + .3, s=.75).to(s.D - .7, .6, o=0))
    bro.lean(a + 3.2, 10, .6).lean(b, 0, .6)
    bro.front.hold(b, 24, -124, .5)
    bro.head.to(b, .5, r=-6)
    s.cam((0, -60, 50, 1.18), (s.D, 20, 60, 1.44))

    # my heart weeps for Iran
    s = f.shot(1, 10)
    s.add(*night)
    s.add(star(620, 190, 18), star(1060, 220, 20))
    for i, x in enumerate((90, 340, 560, 1160, 1420)):
        s.add(Node(more.tent(0, 0, .5, ("#c4382f", "#2b4fa0", "#d9762b")[i % 3], "#f0c25a"), x, 700 + (i % 2) * 16, size=.7), Node(None, x + 90, 706, glow=[60, "#f08a2c88"]).swing("s", .12, .8, i * .3))
    a = s.at(1)
    man = s.add(tears(general(800, 834, s=1.32), a - .4, s.D))
    man.talk((.1, a - .2), (a + .1, s.D - .3))
    man.front.hold(.2, 80, -130, .5).hold(a - .1, 22, -128, .5)
    man.head.to(a, .6, r=9)
    s.cam((0, 0, 30, 1.2), (s.D, 0, 50, 1.6))

    # on white silk
    s = f.shot(2, 0, 2)
    s.add(sky("dawn"), drift(170, 1, 500, 10), hills, sand)
    s.add(Node(more.tent(480, 780, 1.5, "#c4382f", "#f0c25a"), size=.95), flag(800, 790, 320, "#7a559c"))
    a = s.at(1)
    man = s.add(general(660, 830))
    post = s.add(persian_envoy(1010, 830, flip=-1))
    s.add(Horse(1430, 846, .74, 1, "#5a3a28", "#2b4fa0", "#2b1a10"))
    for q in (180, 300):
        g = s.add(soldier(q, 806, q // 100, s=1.02))
        armed(g, 220, 44, -118, 0)
    first, his = silk(), silk()
    man.front.hand.add(first)
    carry(man, first, 0, 60, -116, .01)
    carry(man, first, .8, 102, -122, .6)
    post.lean(.6, 14, .4).lean(2, 0, .4)
    post.front.hand.add(his)
    his.at["o"] = 0
    carry(post, his, .9, 90, -122, .5)
    first.to(1.6, .05, o=0)
    his.to(1.6, .05, o=1)
    carry(post, his, 2.2, 34, -112, .5)
    man.talk((a, s.D - .3))
    man.front.hold(a, 100, -150, .5).shake(a + .6, s.D - .6, 10, .6)
    post.turn(s.D - 1.4, 1)
    post.walk(s.D - 1.1, 1.1, x=1170, pace=.4)
    s.cam((0, -20, 50, 1.2), (s.D, 90, 50, 1.26))

    # one loaf of bread
    s = f.shot(2, 2, 5)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 800, 10, -1), hills, sand)
    s.add(Node(more.tent(1300, 740, .95, "#8a6a4a", "#efe6d2") + more.tent(1000, 720, .7, "#efe6d2", "#8a6a4a"), size=.9))
    a, b = s.at(1), s.at(2)
    men = [s.add(arab(x, 822 + d, n, seated=True, flip=g, front=(56, -80), s=1.08)) for x, d, n, g in ((560, -20, 0, 1), (690, -46, 3, 1), (950, -46, 1, -1), (1080, -20, 4, -1))]
    s.add(Node(P("M-90 0Q0 -22 90 0Q0 22 -90 0Z", "#c9b48c", INK, 1.6), 820, 800, size=1.2))
    loaf = Node(P(cr([(-44, 0), (-36, -20), (0, -28), (36, -20), (44, 0), (0, 10)], True), "#d9a05a", INK, 1.8) + P("M-20 -18l10 14M-2 -22l10 16M16 -20l8 12", "none", "#8a5a2a", 2.4), 820, 792, size=1.5)
    s.add(loaf.to(a + .8, .3, o=0))
    for i, m in enumerate(men):
        half = Node(P(cr([(-16, 4), (-12, -12), (8, -14), (16, 2), (0, 8)], True), "#d9a05a", INK, 1.5), size=1.6, o=0)
        m.front.hand.add(half.to(a + .7 + i * .25, .1, o=1))
        m.front.hold(a + .3 + i * .2, 92, -50, .4).hold(a + 1 + i * .25, 44, -104, .5)
        m.talk((.4 + i * .9, 1.2 + i * .9))
        m.lean(a + .3 + i * .2, 9, .4).lean(a + 1.1 + i * .2, 0, .4)
        m.head.to(b + 1 + i * .1, .5, r=-6)
    s.add(arab(410, 790, 3)).front.hold(1, 94, -130, .5)
    post = s.add(Horse(-300, 850, .74, 1, "#5a3a28", "#2b4fa0", "#2b1a10", robe="#f0c25a", trousers="#2b4fa0", hat="turban", beard="#4a3626"))
    post.step(b, s.D - b, x=110)
    s.cam((0, 30, 60, 1.36), (b, 20, 60, 1.3), (s.D, -100, 50, 1.14))

    # on his cloak
    s = f.shot(2, 5, 7)
    s.add(sky("day"), drift(170, 1, 300, 10), hills, sand)
    s.add(Node(more.tent(1290, 760, 1.2, "#efe6d2", "#8a6a4a"), size=.95))
    a = s.at(1)
    cloak = Node(cloth(cr([(-250, 20), (-190, -26), (0, -34), (190, -26), (250, 20), (120, 40), (-130, 40)], True), "#8a6a4a", "#c9b48c", 26), 790, 808, size=1.1, s=.05, o=0)
    s.add(cloak.to(.5, .1, o=1).to(.5, .8, OUT, s=1))
    man = s.add(saad(1060, 826, flip=-1))
    post = s.add(persian_envoy(180, 828))
    post.walk(0, 1.6, x=520)
    man.front.hold(.4, 96, -70, .5).hold(1.4, 100, -112, .5)
    man.lean(.4, 14, .4).lean(1.3, 0, .4)
    man.talk((1.5, a - .2))
    man.walk(a - .6, .8, x=930, pace=.4)
    post.walk(a - .6, .8, x=640, pace=.4)
    guest = s.add(persian_envoy(650, 826, seated=True, front=(56, -80), back=(-40, -60), o=0))
    host = s.add(saad(930, 826, flip=-1, seated=True, front=(56, -80), back=(-40, -60), o=0))
    for up, down in ((post, guest), (man, host)):
        up.hide(a + .3, .25)
        down.show(a + .25, .25)
    note = silk(.72)
    guest.front.hand.add(note)
    carry(guest, note, a + .5, 72, -110, .5)
    guest.talk((a + 1.2, s.D - .8))
    host.nod(a + 2, 8, .5)
    for i, x in enumerate((1160, 1290)):
        s.add(arab(x, 806 + i * 12, i + 3, flip=-1)).head.to(a + 1 + i * .3, .5, r=6)
    s.cam((0, -20, 50, 1.18), (s.D, 0, 60, 1.44))

    # the answer
    s = f.shot(2, 7)
    s.add(sky("gold"), sun(1260, 180), drift(170, 1, 300, 10), hills, sand)
    s.add(Node(more.tent(1240, 780, 1.5, "#c4382f", "#f0c25a"), size=.95), flag(300, 790, 320, "#5b6b3a"), rug(1060, 730, 560, 110))
    a = s.at(1)
    man = s.add(general(1060, 826, flip=-1))
    sage = s.add(arab_envoy(160, 830))
    sage.walk(0, 1.6, x=640)
    guards = [s.add(soldier(x, 806, n, s=1.02, flip=-1)) for x, n in ((1230, 2), (1350, 1))]
    mates = [s.add(arab(x, 806, n)) for x, n in ((330, 1), (440, 0))]
    man.front.hold(.8, 90, -120, .6)
    sage.talk((1.8, a - .2), (a, s.D - .5))
    sage.front.hold(1.7, 24, -126, .5).hold(3.4, 78, -206, .7).hold(5, 90, -126, .6).hold(a, 100, -150, .4)
    man.head.to(2.4, .6, r=5)
    man.front.hold(2.4, 28, -112, .6)
    man.turn(s.D - .9, 1)
    for i, m in enumerate(guards + mates):
        m.head.to(2.6 + i * .2, .5, r=4)
    s.cam((0, -60, 50, 1.18), (s.D, 20, 50, 1.44))

    # the trumpets
    s = f.shot(3, 0, 2)
    s.add(sky("red"), hills, sand)
    a = s.at(1)
    pipe = P("M0 0L150 -26", "none", INK, 13) + P("M0 0L150 -26", "none", "#e6bd5a", 8) + P(cr([(144, -34), (190, -64), (204, -34), (196, -2), (148, -16)], True), "#e6bd5a", INK, 1.8)
    for i in range(3):
        m = s.add(Person(330 + i * 130, 826 + (i % 2) * 8, ("#c4382f", "#2b4fa0", "#7a559c")[i], None, "helmet", None, s=1.06, front=(66, -196), back=(40, -190)))
        m.hold.add(Node(pipe, 22, -208, r=-12, size=1.3).swing("r", 2, .4, i * .3))
        m.hold.kids.append(m.hold.kids.pop(3))
        m.hide(a - .1, .3)
        s.add(Node(None, 560 + i * 130, 545, o=1, dust=dict(n=10, box=[-6, -14, 6, 14], vx=90, vy=-24, sway=20, life=1.1, size=[4, 9], colors=["#ffe9a0aa", "#f0c25a88"])).hide(a - .3, .2))
    man = s.add(general_rides(1060, 850))
    man.front.hand.add(blade(165, 1.2))
    man.front.hold(.4, 60, -240, .5).hold(a - .3, 126, -170, .3)
    man.head.talk((.6, a - .3))
    for i in range(6):
        k = s.add(knight(-100 - i * 140, 776 + (i % 3) * 24, i, s=.52))
        armed(k, 210, 96, -150, 60)
        k.gallop(a - .3, s.D - a + .3, x=k.at["x"] + 1500)
        k = s.add(arab_rides(1900 + i * 140, 776 + (i % 3) * 24, i, flip=-1, s=.52))
        armed(k, 210, 96, -150, 60)
        k.gallop(a - .3, s.D - a + .3, x=k.at["x"] - 700)
    man.gallop(a - .3, s.D - a + .3, x=1300)
    s.cam((0, 0, 50, 1.2), (a, 0, 40, 1.12), (s.D, 80, 40, 1.14))

    # no water
    s = f.shot(3, 2, 4)
    a = s.at(1)
    s.add(sky("gold"), Node(None, 1000, 180, depth=.2, kids=[Node(None, glow=[420, "#fff3b080"]).swing("s", .08, 2), Node(sunny(0, 0, 66)).to(0, 60, LINEAR, r=60)]).to(a, 1.4, o=.3))
    s.add(meadow(560, "#f6deb0", "#e0b070", flowers=False, depth=.6, wavy=40), meadow(670, "#f0d09a", "#d9a566", flowers=False, wavy=26))
    for i in range(4):  # the armies raise the dust
        s.add(knight(-260 - i * 170, 716 + (i % 2) * 16, i, s=.42)).gallop(a - .8, s.D - a + .8, x=760 - i * 170)
        s.add(arab_rides(1860 + i * 170, 716 + (i % 2) * 16, i, flip=-1, s=.42)).gallop(a - .8, s.D - a + .8, x=840 + i * 170)
    skin = P(cr([(-14, 0), (-28, 26), (-22, 60), (4, 66), (24, 50), (20, 18), (12, 0)], True), "#8a5a3c", INK, 1.6) + rect(-12, -12, 22, 14, "#5a3620", INK, 1.2)
    men = []
    for i, x in enumerate((420, 600, 1010, 1190)):
        m = s.add(soldier(x, 826, i, s=1.1, seated=i % 3 > 0, front=(50, -90)))
        m.head.at["r"] = 9
        m.hold.swing("r", 2.4, 2.6, i * .2, 0, a)
        men.append(m)
    empty = Node(skin, 0, 0, size=1.5)
    men[0].front.hand.add(empty)
    carry(men[0], empty, 0, 60, -120, .01)
    carry(men[0], empty, .5, 70, -208, .6, 150)
    men[0].head.to(.5, .5, r=-9).to(2.4, .5, r=11)
    carry(men[0], empty, 2.4, 50, -96, .6)
    men[1].front.hold(1, 88, -110, .5)
    men[2].front.hold(1.4, 20, -122, .5)
    man = s.add(general(800, 834))
    man.front.hold(.8, 60, -130, .6)
    man.head.to(.8, .5, r=6)
    for i, m in enumerate([*men, man]):
        m.lean(a + .3 + i * .1, -13 if m.at["sx"] > 0 else 13, .5)
        m.front.hold(a + .3 + i * .1, 34, -186 if not m.seated else -150, .5)
        m.hold.swing("x", 3, .5, i * .2, a + .8, s.D)
    s.add(army_dust().to(a - .2, 1.6, o=1))
    s.wash("#c99a5a", (0, 0), (a, 0), (s.D, .38))
    s.cam((0, 0, 50, 1.2), (s.D, 0, 50, 1.34))

    # the two leaders
    s = f.shot(3, 4)
    a, b = s.at(1), s.at(2)
    s.add(sky("dusk"), hills, sand)
    air = army_dust(.3)
    man = s.add(general_rides(-160, 850))
    foe = s.add(saad_rides(1760, 850, flip=-1))
    for k in (man, foe):
        k.sword = blade(165, 1.2)
        k.front.hand.add(k.sword)
        k.front.hold(0, 60, -240, .01)
    man.gallop(0, a - .2, x=560)
    foe.gallop(0, a - .2, x=1060)
    man.front.hold(a - .2, 126, -120, .25, IN)
    s.add(flash(a, .7))
    man.front.hold(a + .7, 60, -240, .4)
    foe.sword.to(a + .1, .1, o=0)
    foe.hold.to(a + .1, .7, IN, r=16, y=-120)
    for leg, low, hind in foe.legs:
        leg.to(a + .1, .6, r=-70 if not hind else 40)
        low.to(a + .1, .6, r=110)
    foe.rider.to(a + .2, .7, IN, x=150, y=60, r=40).to(a + .9, .2, o=0)
    foe.to(a + 2.4, .6, o=0)
    down = s.add(saad(930, 834, flip=-1, seated=True, front=(60, -60), back=(-40, -40), o=0))
    down.show(a + .85, .25)
    down.lean(a + .9, -14, .3)
    walker = s.add(general(640, 834, o=0))
    man.rider.to(a + 1.5, .3, o=0)
    walker.show(a + 1.5, .3)
    man.step(a + 2, 2, x=280)
    walker.front.hand.add(blade(165, 1.05))
    walker.front.hold(a + 1.6, 40, -240, .4)
    walker.walk(a + 2, b - a - 1.6, x=770, pace=.5)
    air.to(b, 1, o=1)
    walker.lean(b + .2, 14, .7).lean(b + 1.8, -6, .5)
    walker.back.hold(b + 1.7, 26, -188, .5)
    walker.front.hold(b + 1.8, 56, -96, .6)
    down.lean(b + 1.5, 0, .6)
    rise = s.add(saad(960, 830, flip=-1, o=0, front=(40, -120)))
    down.hide(b + 2.6, .2)
    rise.show(b + 2.55, .2)
    rise.front.hand.add(blade(165, 1.05))
    rise.front.hold(b + 2.8, 40, -240, .5).hold(b + 4, 118, -130, .2, IN)
    s.add(air)
    s.wash("#c99a5a", (0, 0), (b, 0), (b + 2, .4), (s.D, .4))
    s.add(flash(b + 4.2, .9, "#fff3d0", .7))
    s.add(Node(wash="#1a1024", o=0).to(b + 4.4, 1.6, o=.9))
    fallen = Node(helmet(0, 0, 1.3), 780, 590, size=1.5, o=0)
    s.add(fallen.to(b + 4.4, .05, o=1).to(b + 4.4, .7, IN, x=700, y=768, r=-80))
    s.cam((0, 0, 40, 1.12), (a, 0, 40, 1.14), (a + 3, 10, 50, 1.3), (s.D, 20, 60, 1.46))

    # the road lies open
    s = f.shot(4)
    s.add(sky("dusk"), sun(500, 270, 1.1).to(0, s.D, LINEAR, y=420), hills)
    s.add(Node(more.castle(960, 640, 240, 170, more.PU, more.YE), depth=.6, size=.9), sand)
    road = P(cr([(300, 1000), (620, 800), (1000, 720), (1060, 655), (1100, 655), (1130, 730), (860, 830), (780, 1000)], True), "#f3e2c2", "#b99762", 2)
    s.add(Node(road, depth=.9, size=.8))
    a = s.at(1)
    s.add(extra(more.banner(0, 0, 250, "#7a559c"), 300, 780, 1, r=62), Node(helmet(0, 0, 1.5), 700, 772, r=-24, size=1.5), Node(None, 700, 755, glow=[120, "#ffe9a077"]))
    s.add(Node(G(blade(0, 1.1).art), 770, 786, r=100, size=1.3))
    for i in range(5):
        m = s.add(soldier(880 + i * 105, 800 + (i % 2) * 24, i, s=.96))
        m.head.at["r"] = 14
        m.walk(.3 + i * .1, s.D, x=m.at["x"] + 640, pace=.95)
    s.wash("#241a3a", (0, 0), (a, .1), (s.D, .42))
    s.cam((0, -120, 60, 1.34), (s.D, 60, 0, 1.12))
    return f
