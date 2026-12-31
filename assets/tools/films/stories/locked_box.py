"""Bozorgmehr and the locked box."""
from cast import *
from chess import shah, wise
from sets import *
from stage import Film


def bozorgmehr(x, y, blind=False, **k):
    p = wise(x, y, **k)
    if blind:
        p.head.shut(0)
    return p


def rides(x, y, **k):
    h = Horse(x, y, .78, 1, "#e9e2d6", "#1f6f78", "#b9ada0", robe="#2f7a56", trousers="#f3efe2", hat="turban", beard="#f7f3ea", motif="#c98f28", front=(90, -96), **k)
    h.head.shut(0)
    return h


def roman(x, y, **k):
    """Caesar's messenger."""
    return Person(x, y, "#7a559c", "#dfe7ee", "cap", "#4a3626", **{"hatc": "#c4382f", "s": 1.12, **k})


def pearl(x=0, y=0, r=9, kind=0, **k):
    """0: whole, 1: half pierced, 2: pierced."""
    o = C(0, 0, r, "#fdf8ee", INK, r * .12) + C(-r * .3, -r * .35, r * .3, "#ffffff") + P(f"M{-r * .5} {r * .62}Q0 {r * .95} {r * .62} {r * .4}", "none", "#d9c3d0", r * .14)
    if kind:
        o += P(f"M{-r - 4} 0H{0 if kind == 1 else r + 4}", "none", INK, r * .24) + C(-r * .86, 0, r * .2, INK) + (C(r * .86, 0, r * .2, INK) if kind == 2 else "")
    return Node(o, x, y, size=max(1.6, 40 / r), **k)


def raven(x, y, s=1, **k):
    """The black bird; it flies as long as its wings are not folded."""
    c = "#2b2836"
    wing = feather([(0, 0), (-20, -52), (-66, -92)], [20, 32, 4], c, "#4a4660", 9, "#6d6590")
    b = Node(None, x, y, s=s, **k)
    far, near = Node(wing, 6, -30, size=1.6, sx=-1), Node(wing, 0, -28, size=1.6)
    body_ = P("M-8 6L-10 22M8 6L8 22M-16 22H-4M2 22H14", "none", "#8a5a2a", 3) + P(cr([(-78, 8), (-40, -18), (0, -34), (34, -40), (52, -56), (72, -52), (76, -36), (52, -14), (20, 6), (-26, 8), (-74, 20)], True), c, INK, 1.4) + P("M72 -50L100 -40L74 -36Z", "#d9a93a", INK, 1.1) + C(64, -46, 3.6, "#f9d35c", INK, .8)
    b.hold = Node(None, kids=[far, Node(body_, size=1.6), near])
    b.wings = (near, far)
    b.add(b.hold)
    return b


def beats(bird, t0, t1, period=.42):
    near, far = bird.wings
    near.swing("sy", .75, period, 0, t0, t1).swing("r", 16, period, 0, t0, t1)
    far.swing("sy", .75, period, 0, t0, t1).swing("r", -16, period, 0, t0, t1)
    for w in bird.wings:
        w.to(t0, .15, sy=1).to(t1 - .1, .25, sy=.45)


def table(x):
    return Node(rect(-100, -46, 200, 16, "#7a3b22", INK, 1.6) + P("M-86 -30V14M86 -30V14", "none", INK, 11), x, 836, size=1.2)


def small(x, y, s=1, **k):
    """The locked box."""
    return Node(more.box(0, 0, 130, 70, "#7a3b22"), x, y, s=s, size=1.5, **k)


def film():
    f = Film("locked-box", "#7c1f2c")
    room = dict(a="#2b4fa0", b="#d9762b", bg="#f6e7cc")

    def glade():
        return [sky("day"), sun(300, 170), drift(170, 1, 700, 10), far_hills(None, 440, .35, 5), meadow(630), trees(("blossom", 1080, 770, 560), ("cypress", 130, 750, 380), ("cypress", 1500, 740, 300)), rug(740, 742, 700, 100, "#7c1f2c", "#1a3277")]

    def asleep():
        p = shah(0, 0, s=1.1, front=(30, -112), back=(-20, -106))
        p.head.shut(0)
        return lying(p, 960, 788, -88).swing("sy", .014, 3.2)

    # asleep on the grass
    s = f.shot(0, 0, 2)
    s.add(*glade())
    a = s.at(1)
    s.add(Horse(1290, 800, .72, -1, "#8a5a3c", "#c4382f", "#3b2016"))
    s.add(asleep())
    friend = s.add(bozorgmehr(420, 830, seated=True, front=(60, -80)))
    friend.head.to(1, .6, r=8)
    friend.head.swing("r", 4, 2.6)
    s.add(Node(None, 856, 732, glow=[90, "#fff6c0aa"], o=0).to(a, .8, o=1).swing("s", .1, 1.4))
    s.add(Node(P("M812 732Q850 722 900 734", "none", GOLD, 5), size=2), *[pearl(822 + i * 13, 730 + (i % 2) * 3, 8) for i in range(6)])
    s.cam((0, -20, 50, 1.14), (a, 30, 80, 1.3), (s.D, 0, 100, 1.45))

    # the black bird
    s = f.shot(0, 2)
    s.add(*glade(), asleep())
    a = s.at(1)
    friend = s.add(bozorgmehr(420, 830, seated=True, front=(60, -80)))
    s.add(Node(P("M812 732Q850 722 900 734", "none", GOLD, 5), size=2).to(1.75, .2, o=0))
    row = [s.add(pearl(822 + i * 13, 730 + (i % 2) * 3, 8).to(1.7 + i * .05, .5, IN, x=700 + i * 46, y=818 - (i % 2) * 8)) for i in range(6)]
    bird = raven(1500, 150, 1.15)
    bird.at["sx"] = -1
    s.add(bird)
    beats(bird, 0, 1.4)
    bird.to(0, 1.3, OUT, x=990, y=716).to(1.85, .5, x=1030, y=796)  # it tears the thread of the band
    bird.hold.to(1.3, .2, r=24).to(1.55, .25, r=-8).to(1.85, .3, r=0)
    step = (a - 3.5) / 6
    for i, p in enumerate(reversed(row)):
        t = 2.4 + i * step
        x = p.at["x"] + 92
        bird.to(t, step * .4, x=x)
        bird.hold.to(t + step * .3, step * .25, r=24).to(t + step * .62, step * .25, r=0)
        p.to(t + step * .5, .12, o=0)
    beats(bird, a - 1, s.D + 1)
    bird.to(a - 1, 1.9, IN, x=430, y=60)
    friend.head.to(.8, .5, r=10).to(a - .5, .6, r=-9).to(a + 1, .6, r=12)
    friend.front.hold(1.2, 80, -130, .5).hold(a, 20, -146, .5)
    friend.back.hold(a + .6, 2, -140, .6)
    s.cam((0, 40, 80, 1.3), (a - .6, 0, 90, 1.34), (s.D, -120, 60, 1.4))

    # you have eaten them!
    s = f.shot(1, 0, 4)
    s.add(sky("gold"), sun(300, 170), drift(170, 1, 700, 10), far_hills(None, 440, .35, 5), meadow(630))
    s.add(trees(("blossom", 1180, 770, 560), ("cypress", 130, 750, 380), ("cypress", 1500, 740, 300)))
    a, b, c = (s.at(i) for i in range(1, 4))
    friend = s.add(bozorgmehr(520, 830))
    ruler = s.add(shah(1000, 830, flip=-1, s=1.2, front=(30, -120), back=(-40, -104)))
    s.add(Horse(1390, 806, .72, -1, "#8a5a3c", "#c4382f", "#3b2016"))
    ruler.back.hold(.4, 34, -160, .5).hold(a, -40, -104, .5)
    ruler.head.to(.4, .5, r=13).to(a, .4, r=0)
    ruler.turn(a, 1)
    ruler.turn(b - .5, -1)
    ruler.walk(b - .2, .7, x=910, pace=.3)
    ruler.talk((b, c - .1))
    ruler.front.hold(b, 100, -180, .3).shake(b + .3, c, 16, .3)
    ruler.lean(b, 9, .3)
    friend.front.hold(b, 14, -112, .5)
    friend.back.hold(b, 2, -106, .5)
    friend.head.to(c - .3, .6, r=13)
    s.wash("#5a1a24", (0, 0), (b, 0), (b + .5, .18), (s.D, .1))
    s.cam((0, 60, 50, 1.2), (b, -40, 40, 1.24), (s.D, -90, 40, 1.46))

    # his house, a pit, an iron chest
    s = f.shot(1, 4, 5)
    s.add(Node(rect(L, T, WIDE, HIGH, lg("#1b1a30", "#0d0b1a")), depth=.9, size=.4))
    d = [archp(x - 190, 840, 380, 600) for x in (330, 800, 1270)]
    house_ = rect(130, 200, 400, 480, "#e2bf8c") + "".join(P(f"M{130 + (r % 2) * 20 + c * 40} {210 + r * 24}h40v24", "none", "#b98f5a", 1.2) for r in range(20) for c in range(10)) + rect(130, 680, 400, 200, "#b99762", INK, 1.6) + P(archp(284, 460, 92, 130), lg("#6d9bd6", "#cfe2ee"), INK, 3) + "".join(P(f"M{300 + i * 20} 330V460", "none", INK, 5) for i in range(4))
    stones = rect(600, 200, 400, 680, "#3a3358") + "".join(lump(600 + (r % 2) * 40 + c * 78, 260 + r * 62, 84, 56, [("#5d5580", "#3a3358", "#1b1730"), ("#4d5f80", "#2e3d5a", "#141d30")][(r + c) % 2]) for r in range(9) for c in range(6)) + rect(600, 790, 400, 90, "#1b1730") + P("M690 180H910L880 240H720Z", lg("#8fb3e6", "#4a76b4"), INK, 3)
    iron = rect(1070, 200, 400, 680, "#1b1730") + rect(1130, 420, 280, 420, "#5f6b7a", INK, 3) + rect(1154, 444, 232, 372, "#221d30", INK, 2) + "".join(C(X, Y, 5, "#c9d3dc", INK, 1) for X in (1142, 1398) for Y in range(440, 840, 44)) + "".join(P(f"M{X} {Y}l{q * 34} 7l{-q * 34} 7Z", "#c9d3dc", INK, 1) for q, X in ((1, 1154), (-1, 1386)) for Y in range(466, 800, 48)) + "".join(P(f"M{X} 444l7 34l7 -34Z", "#c9d3dc", INK, 1) for X in range(1176, 1366, 36))
    for shape, art in zip(d, (house_, stones, iron)):
        s.add(Node(P(shape, "none", GOLD, 10) + clip(shape, art) + P(shape, "none", INK, 2), size=1))
    n = s.D / 3
    for i, x in enumerate((330, 800, 1270)):
        p = bozorgmehr(x, (800, 806, 806)[i], seated=True, s=(1.16, 1.1, .98)[i], front=(20, -84), back=(-10, -78), o=1 if i == 0 else 0)
        s.add(p)
        if i:
            p.show(i * n, .5)
        if i < 2:
            p.hide((i + 1) * n - .3, .5)
        p.head.to(i * n + .6, .8, r=8)
        s.add(Node(P(d[i], "#0d0b1a", "none", 0), o=.8 if i else 0, size=.5).to(max(.01, i * n - .2), .6, o=(0, .16, .12)[i]).to((i + 1) * n - .3 if i < 2 else s.D, .5, o=.78 if i < 2 else .12))
    s.cam((0, -290, 90, 1.5), (n - .4, -290, 90, 1.5), (n + .4, 0, 90, 1.5), (2 * n - .4, 0, 90, 1.5), (2 * n + .4, 290, 90, 1.5), (s.D, 300, 90, 1.6))

    # better than the king
    s = f.shot(1, 5, 7)
    s.add(*cave())
    a = s.at(1)
    chest = rect(-150, -290, 300, 290, "#5f6b7a", INK, 3) + rect(-126, -266, 252, 242, "#221d30", INK, 2) + "".join(C(X, Y, 5, "#c9d3dc", INK, 1) for X in (-138, 138) for Y in range(-270, 0, 42)) + "".join(P(f"M{X} {Y}l{q * 32} 7l{-q * 32} 7Z", "#c9d3dc", INK, 1) for q, X in ((1, -126), (-1, 126)) for Y in range(-250, -30, 44))
    s.add(Node(chest, 970, 834, size=1.4))
    hero = s.add(bozorgmehr(970, 806, seated=True, s=.96, flip=-1, front=(20, -84), back=(-10, -78)))
    asks = s.add(noble(-60, 830, 0, s=1.1))
    asks.walk(0, 1.4, x=590, pace=.36)
    asks.hold.add(candle(86, -146, .55))
    asks.front.hold(.2, 84, -150, .4)
    asks.talk((1.5, 3.4))
    asks.head.to(1.6, .4, r=8).to(4.4, .4, r=0)
    hero.talk((3.6, s.D - .4))
    hero.front.hold(3.6, 70, -130, .6)
    hero.head.to(3.4, .5, r=-6)
    asks.back.hold(5, 18, -146, .6)
    orb = [Node(None, 1290, 260, o=0, kids=k) for k in ([Node(more.moon(0, 0), size=1.4), Node(None, glow=[200, "#c9d8ff66"])], [Node(sunny(0, 0, 46), size=1.3), Node(None, glow=[230, "#fbe08a77"])])]
    s.add(orb[0].to(a - .4, .5, o=1).to(a + 1.4, .6, o=0), orb[1].to(a + 1.6, .6, o=1))
    s.cam((0, -30, 60, 1.16), (3.6, 40, 60, 1.22), (s.D, 130, 40, 1.3))

    # free, but without his sight
    s = f.shot(1, 7)
    s.add(sky("dawn"), sun(1230, 180, 1.1), drift(170, 1, 500, 12), far_hills([ROCK[1], ROCK[3]], 440, .35, 15), meadow(650))
    s.add(Node(more.castle(-60, 700, 460, 420, "#8d86a8", "#5d5580", top="#3a3358"), depth=.9, size=.9), trees(("blossom", 1420, 770, 420)))
    hero = s.add(bozorgmehr(300, 830, True))
    guide = s.add(noble(440, 836, 2, front=(-60, -110)))
    hero.front.hold(.1, 90, -112, .1)
    hero.walk(.3, 2.2, x=700, pace=.6)
    guide.walk(.3, 2.2, x=860, pace=.6)
    hero.front.hold(2.6, 40, -190, .6).hold(3.8, 24, -150, .7)
    hero.back.hold(2.6, 60, -120, .6)
    hero.head.to(2.6, .6, r=-8).to(3.9, .6, r=10)
    guide.turn(2.8, -1)
    guide.front.hold(2.9, 70, -130, .5)
    guide.head.to(3.6, .6, r=13)
    s.wash("#0d0b1a", (0, .7), (1.2, 0), (s.D, 0))
    s.cam((0, -140, 50, 1.2), (s.D, 0, 40, 1.4))

    # the box from Caesar
    s = f.shot(2, 0, 2)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#1a3277", "#7c1f2c"), seat(1090, 742, "#2b4fa0", s=1.15))
    a = s.at(1)
    ruler = s.add(shah(1090, 698, flip=-1, seated=True))
    for x, n in ((1360, 0), (1470, 3)):
        s.add(noble(x, 806, n, flip=-1))
    guest = s.add(roman(-60, 826, front=(66, -112), back=(48, -104)))
    carried = small(66, -96, .72)
    guest.hold.kids.insert(3, carried)
    guest.walk(0, 1.8, x=560, pace=.45)
    guest.lean(1.9, 12, .4).lean(2.7, 0, .4)
    s.add(table(770))
    s.add(small(770, 780, o=0).to(a - .7, .2, o=1))
    carried.to(a - .7, .2, o=0)
    guest.front.hold(a - .9, 110, -96, .4).hold(a, 84, -160, .5).hold(a + 2.6, 96, -110, .6)
    guest.back.hold(a - .5, -34, -104, .5)
    guest.talk((a, s.D - .3))
    ruler.head.to(a + 1, .5, r=9)
    ruler.front.hold(a + 2, 18, -140, .7)
    s.cam((0, -60, 50, 1.2), (a, 0, 60, 1.26), (s.D, -10, 70, 1.4))

    # no one could
    s = f.shot(2, 2)
    s.add(*hall(560, night=True, **room))
    s.add(rug(800, 620, 1000, 230, "#1a3277", "#7c1f2c"), candle(380, 650, 1), candle(1240, 650, 1))
    a = s.at(1)
    s.add(table(620), small(620, 780, 1.1))
    crew = [s.add(noble(x, y, n, flip=fl, s=1.04, front=(18, -142))) for x, y, n, fl in ((420, 826, 2, 1), (300, 800, 0, 1), (820, 826, 3, -1))]
    for i, p in enumerate(crew):
        p.lean(.2 + i * .2, 11, .5).lean(a, 0, .5)
        p.head.swing("r", 9, .8, i * .3, .6, s.D)
        p.front.hold(a - .4 + i * .1, 66, -90, .5)
    ruler = s.add(shah(1090, 830, flip=-1, s=1.18, front=(40, -104)))
    ruler.head.to(.6, .7, r=14)
    ruler.front.hold(a, 18, -148, .6)
    ruler.turn(a + .8, 1)
    ruler.walk(a + 1.1, 1, x=1150, pace=.5)
    s.add(thought(1240, 270, portrait("turban", "#f7f3ea", hatc="#d9a93a", s=1.1), t=a + 1, s=.95))
    ruler.front.hold(a + 2.4, 80, -170, .6)
    ruler.talk((a + 2.4, s.D - .2))
    s.cam((0, -120, 60, 1.24), (a, 60, 60, 1.24), (s.D, 170, 40, 1.34))

    # he washes
    s = f.shot(3, 0, .5)
    s.add(sky("dawn"), drift(170, 1, 300, 12), far_hills(None, 440, .35, 25), meadow(640))
    s.add(trees(("cypress", 1330, 760, 380), ("blossom", 230, 770, 420)))
    basin = P(cr([(-120, -40), (120, -40), (86, 16), (30, 28), (30, 50), (-30, 50), (-30, 28), (-86, 16)], True), "#8fb0cf", INK, 2) + P(cr([(-112, -40), (0, -54), (112, -40), (0, -26)], True), "#d5ebf5", "#4b5f74", 1.6)
    hero = s.add(bozorgmehr(600, 830, True, s=1.2, front=(80, -90), back=(66, -84)))
    s.add(Node(basin, 730, 790, size=1.4))
    helper = s.add(noble(930, 830, 2, s=1.08, flip=-1))
    helper.front.hand.add(extra(scenes.ewer(0, 0), 0, 34, 1, flip=-1, r=0))
    helper.front.hold(.1, 76, -190, .3)
    s.add(Node(None, 812, 640, dust=dict(n=40, box=[-20, 0, -4, 10], vy=130, vx=-20, life=.9, size=[2, 5], colors=["#bfe0f3", "#eef5fb"])))
    hero.lean(.2, 10, .4)
    hero.front.shake(.3, 1.6, 13, .4)
    hero.front.hold(1.7, 34, -190, .5).shake(2.1, s.D, 8, .3)
    s.cam((0, -20, 60, 1.34), (s.D, -10, 40, 1.5))

    # who is on the road?
    s = f.shot(3, .5, 3)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 600, 12), far_hills([ROCK[0], ROCK[3]], 440, .3, 35), meadow(640))
    s.add(trees(("cypress", 420, 740, 330), ("blossom", 1200, 750, 420)))
    a = s.at(1)
    mate = s.add(Horse(-140, 806, .74, 1, "#8a5a3c", "#c4382f", "#3b2016", robe="#2b4fa0", trousers="#c98f28", hat="turban", beard="#8d8478"))
    hero = s.add(rides(-420, 846))
    mate.step(0, s.D, x=1090)
    hero.step(0, s.D, x=790)
    hero.head.talk((a, s.D - .5))
    hero.front.hold(a, 130, -170, .5).hold(s.at(2), 100, -110, .5).hold(s.at(2) + 1, 126, -150, .5)
    mate.head.to(a, .5, r=-5).to(s.at(2) + 1, .4, r=8).to(s.at(2) + 1.6, .4, r=0)
    s.cam((0, -140, 50, 1.16), (s.D, 90, 40, 1.24))

    # three women
    s = f.shot(3, 3)
    s.add(sky("day"), sun(1300, 170), drift(170, 1, 400, 12), far_hills([ROCK[1], ROCK[4]], 440, .3, 45))
    s.add(Node(more.castle(1330, 690, 300, 300, more.BL, more.OR), depth=.7, size=.9), meadow(640), trees(("blossom", 140, 760, 420), ("cypress", 1230, 750, 330)))
    b = [s.at(i) for i in range(6)]
    mate = s.add(Horse(-20, 806, .7, 1, "#8a5a3c", "#c4382f", "#3b2016", robe="#2b4fa0", trousers="#c98f28", hat="turban", beard="#8d8478"))
    hero = s.add(rides(-320, 816))
    first = s.add(lady(560, 830, 0, s=1.06, flip=-1))
    kid = s.add(Person(650, 838, "#c98f28", None, "none", None, s=.62, flip=-1, front=(30, -108), back=(-24, -104)))
    second = s.add(lady(930, 830, 1, s=1.06, flip=-1))
    third = s.add(Person(1270, 830, "#2f7a56", "#f3a9c0", "veil", female=True, hatc="#fbf0dc", s=1.02, flip=-1, motif="#fbf0dc", step=14))
    third.front.hand.add(extra(flower(0, -20, 14, "#c4382f") + P("M0 -8V16", "none", "#2f6239", 3), 0, 0, 1, r=150))
    for t, dur, x in ((0, b[1] - .1, 330), (b[3] - .4, 1.3, 690), (b[4] - .4, 1.3, 1030), (b[5], s.D - b[5], 1330)):
        mate.step(t, dur, x=x)
        hero.step(t, dur, x=x - 310)
    hero.head.talk((b[1], b[2] - .1))
    hero.front.hold(b[1], 130, -150, .4).hold(b[2], 90, -96, .5)
    first.talk((b[2], b[3] - .1))
    first.front.hold(b[2], 40, -140, .4)
    first.back.hold(b[2] + .3, -56, -110, .4)
    kid.front.hold(b[2] + .3, 50, -200, .3).shake(b[2] + .6, b[3], 16, .4)
    second.talk((b[3], b[4] - .1))
    second.front.hold(b[3], 70, -150, .4)
    s.add(thought(980, 270, portrait("turban", "#241914", s=1), t=b[3] + .2, s=.85).to(b[4], .5, o=0))
    third.talk((b[4], b[5] - .1))
    third.back.hold(b[4], 22, -168, .5)
    third.head.swing("r", 7, .9, 0, b[4], b[5])
    hero.front.hold(b[5], 34, -196, .7)
    hero.head.to(b[5], .6, r=10)
    s.cam((0, -250, 50, 1.3), (b[2], -220, 50, 1.3), (b[3] + .6, 40, 50, 1.26), (b[4] + .8, 200, 50, 1.26), (s.D, 170, 50, 1.2))

    # three pearls under a cloth
    s = f.shot(4, 0, 2)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#1a3277", "#7c1f2c"), seat(1140, 742, "#2b4fa0", s=1.15))
    a = s.at(1)
    ruler = s.add(shah(1140, 698, flip=-1, seated=True))
    guest = s.add(roman(400, 826))
    s.add(table(860), small(860, 780, 1.1))
    hero = s.add(bozorgmehr(620, 836, True, s=1.2))
    hero.talk((0, s.D - .3))
    hero.front.hold(.3, 84, -130, .6).hold(a, 90, -160, .5)
    three = [pearl((i - 1) * 104, 0, 38, 2 - i) for i in range(3)]
    veil = Node(cloth(cr([(-170, -56), (0, -66), (170, -56), (182, 40), (90, 52), (0, 44), (-90, 54), (-182, 40)], True), "#a8396b", GOLD, 20), 0, 8, size=1.1)
    s.add(thought(720, 290, *three, veil, t=1, s=.95))
    veil.to(a - 1, .9, y=-70, o=0)
    step = (s.D - a) / 3
    for i, p in enumerate(three):
        p.to(a + i * step, .3, s=1.25).to(a + i * step + step * .7, .3, s=1)
    guest.head.to(a + 1, .5, r=-6)
    guest.front.hold(a + 1.4, 20, -140, .5)
    ruler.front.hold(a, 92, -110, .7)
    s.cam((0, 0, 40, 1.16), (s.D, -20, 30, 1.26))

    # and it was so
    s = f.shot(4, 2, 4)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#1a3277", "#7c1f2c"))
    a = s.at(1)
    guest = s.add(roman(330, 826, s=1.14))
    hero = s.add(bozorgmehr(560, 836, True, s=1.2))
    ruler = s.add(shah(1220, 836, flip=-1, s=1.2, front=(40, -104), back=(-34, -100)))
    chest = Node(rect(-72, -62, 144, 62, "#7a3b22", INK, 2) + rect(-64, -54, 128, 46, "none", GOLD, 2.6), 960, 780, size=1.5)
    lid = Node(P("M-78 0L-58 -26H58L78 0Z", "#7a3b22", INK, 2) + rect(-10, -8, 20, 18, GOLD, INK, 1.3), 960, 718, size=1.5)
    s.add(table(960), lid.to(.4, .8, x=1040, y=690, r=70), Node(None, 960, 690, glow=[240, "#fff6c0cc"], o=0).to(.7, .6, o=1))
    for i in range(3):
        s.add(pearl(920 + i * 40, 740, 17, 2 - i, o=0).to(.8, .2, o=1).to(.8 + i * .15, .7, OUT, y=672))
    s.add(chest)
    guest.front.hold(1, 60, -170, .4)
    guest.back.hold(1, -56, -160, .4)
    guest.lean(1.8, 15, .6).lean(3.4, 0, .6)
    ruler.walk(a - .5, .9, x=740, pace=.3)
    ruler.front.hold(a + .2, 78, -168, .6)
    for i in range(7):
        s.add(pearl(652, 640, 7, o=0).to(a + .8 + i * .16, .1, o=1).to(a + .8 + i * .16, .4, x=574, y=622).to(a + 1.2 + i * .16, .08, o=0))
    hero.front.hold(a, 60, -90, .5)
    ruler.front.hold(a + 2.4, 60, -110, .5).hold(a + 3, 20, -140, .6)
    ruler.head.to(a + 2.6, .6, r=13)
    ruler.lean(a + 2.8, 12, .7)
    s.cam((0, 0, 60, 1.24), (a, -40, 60, 1.24), (s.D, -150, 40, 1.45))

    # he tells about the bird
    s = f.shot(4, 4)
    s.add(sky("dusk"), drift(170, 1, 700, 10), far_hills(None, 440, .35, 5), meadow(630))
    s.add(trees(("blossom", 1180, 770, 560), ("cypress", 130, 750, 380)), rug(780, 742, 800, 100, "#7c1f2c", "#1a3277"))
    hero = s.add(bozorgmehr(580, 830, True, seated=True, s=1.2))
    ruler = s.add(shah(960, 830, flip=-1, seated=True, s=1.2))
    hero.talk((.3, s.D - 1.6))
    hero.front.hold(.4, 84, -170, .5)
    bird = raven(1500, 400, 1.05, o=0)
    bird.at["sx"] = -1
    beats(bird, 0, s.D + 1)
    s.add(bird.to(.5, .4, o=1).to(.5, s.D, LINEAR, x=300, y=310))
    bird.hold.add(pearl(108, -36, 8))
    ruler.head.to(1.4, .6, r=-10).to(2.8, .5, r=12)
    ruler.front.hold(2.7, 18, -150, .5)
    ruler.back.hold(2.9, 0, -146, .5)
    s.cam((0, 0, 40, 1.18), (s.D, -10, 40, 1.36))
    return f
