"""Kaveh the blacksmith and Fereydun."""
from cast import *
from sets import *
from stage import Film


def smith(x, y, **k):
    k = {"beard": "#241914", "hatc": "#8a5a3c", "sash": "#5a3620", "motif": None, **k}
    p = Person(x, y, "#c98f28", None, "cap", **k)
    apron = P(cr([(-26, -150), (26, -150), (34, -60), (30, -26), (-30, -26), (-34, -60)], True), "#8a5a3c", INK, 1.8) + P("M-20 -140H20M-26 -70H26", "none", "#5a3620", 2) + "".join(C(x_, y_, 3, "#5a3620") for x_, y_ in ((-14, -110), (12, -96), (-6, -50), (16, -40)))
    p.apron = Node(apron, size=1.2)
    p.hold.kids.insert(2, p.apron)
    return p


def fereydun(x, y, **k):
    k = {"hat": "crown", "motif": "#f0d078", **k}
    return Person(x, y, "#2f7a56", "#c98f28", **k)


def rides(x, y, **k):
    """Fereydun on his horse Golrang; he has no crown before he sits on the throne."""
    return Horse(x, y, **{"s": .82, "col": "#e9e2d6", "cloth": "#1f6f78", "mane": "#b9ada0", "robe": "#2f7a56", "trousers": "#c98f28", "hat": "diadem", "motif": "#f0d078", **k})


BROTHERS = [("#c4382f", "#2b4fa0", "#4a3626"), ("#2b4fa0", "#d9762b", "#241914")]


def brother(i, x, y, **k):
    """Kianush and Pormayeh, the older brothers of Fereydun."""
    robe, coat, beard = BROTHERS[i]
    return Person(x, y, robe, coat, "helmet", beard, **{"s": 1.12, "front": (34, -108), "back": (-28, -102), **k})


def brother_rides(i, x, y, **k):
    robe, coat, beard = BROTHERS[i]
    return Horse(x, y, **{"s": .74, "col": ("#8a5a3c", "#5c6a80")[i], "cloth": coat, "mane": ("#3b2016", "#2b3344")[i], "robe": coat, "trousers": robe, "hat": "helmet", "beard": beard, **k})


def arnavaz(x, y, **k):
    """A daughter of Jamshid."""
    return Person(x, y, "#2f7a56", "#f3a9c0", "veil", female=True, **{"hatc": "#fbf0dc", "motif": "#fbf0dc", "step": 14, "s": 1.1, "front": (28, -108), "back": (-24, -104), **k})


def shahrnaz(x, y, **k):
    return Person(x, y, "#d9762b", "#9cc7d6", "veil", female=True, **{"hatc": "#f0d9a0", "motif": "#fbf0dc", "step": 14, "s": 1.1, "front": (28, -108), "back": (-24, -104), **k})


def faranak(x, y, **k):
    return lady(x, y, 1, **{"s": 1.1, **k})


def steward(x, y, **k):
    return Person(x, y, "#5d5580", "#d9b27a", "turban", "#8d8478", **{"hatc": "#8a2433", "s": 1.08, "front": (30, -108), "back": (-26, -104), **k})


def ox_mace(s=.9, r=160):
    o = P("M0 40V-120", "none", INK, 11) + P("M0 40V-120", "none", "#c98f28", 7) + P(cr([(-34, -120), (-30, -160), (0, -172), (30, -160), (34, -120), (16, -92), (-16, -92)], True), "#c98f28", INK, 2)
    for a in (-1, 1):
        o += P(f"M{a * 30} -156C{a * 62} -170 {a * 66} -196 {a * 52} -214", "none", INK, 11) + P(f"M{a * 30} -156C{a * 62} -170 {a * 66} -196 {a * 52} -214", "none", "#f3efe2", 7) + C(a * 12, -138, 4, INK)
    return extra(o, 0, 0, s, r=r)


LEATHER = cr([(4, 0), (90, -10), (170, 4), (164, 60), (176, 116), (90, 104), (4, 112)], True)
PLAIN = P(LEATHER, "#8a5a3c", INK, 2) + P(cr([(16, 14), (90, 4), (156, 16), (152, 60), (160, 102), (90, 92), (16, 98)], True), "none", "#5a3620", 2)


def apron_flag(x=0, y=0, cloth_=0, jewels=None, high=330, **k):
    """The apron on a spear. cloth_: when the leather goes up; jewels: when silk and jewels come (0: they are there)."""
    rich = P(LEATHER, "none", GOLD, 6) + shamseh(88, 52, 34, 12) + "".join(C(x_, y_, 8, c, GOLD, 2) for x_, y_, c in ((26, 20, "#c4382f"), (150, 24, "#2b4fa0"), (26, 92, "#2b4fa0"), (150, 96, "#2f7a56"), (88, 6, "#2f7a56"), (90, 98, "#c4382f")))
    bands = "".join(P(rib([(168, 20 + i * 34), (212, 10 + i * 36), (258, 26 + i * 34)], [9, 9, 2]), c, INK, 1) for i, c in enumerate(("#c4382f", "#f0c25a", "#7a559c")))
    wave = [14, .9, 1.7, 0, 0, 0]
    pole = Node(more.spear(0, 0, high, 0), x, y, size=1.4, **k)
    one = Node(PLAIN, 0, -high, wave=wave, size=1.4)
    pole.add(one)
    if cloth_:
        one.at["o"] = 0
        one.to(cloth_, .4, o=1)
    if jewels is not None:
        two = [Node(bands, 0, -high, wave=wave, size=1.4), Node(rich, 0, -high, wave=wave, size=1.4)]
        pole.add(*two, Node(C(0, -high - 34, 13, "#f6e7b0", GOLD, 2.4), size=1.4))
        if jewels:
            for i, q in enumerate(pole.kids[1:]):
                q.at["o"] = 0
                q.to(jewels + i * .5, .7, o=1)
    return pole


def later(node, t, dur=.2):
    """Something that appears only at t."""
    node.at["o"] = 0
    return node.show(t, dur)


def tears(who, t0, t1):
    for x in (-1, 12):
        who.head.add(Node(None, x, -27, o=0, size=1, dust=dict(n=2, box=[-1, 0, 1, 1], vy=27, life=1.1, size=[1.8, 2.7], colors=["#5f9fdc", "#a9d2f2"])).to(t0, .2, o=1).to(t1, .3, o=0))
    return who


def palm(x, y, h):
    o = P(rib([(0, 0), (10, -h * .5), (0, -h)], [18, 13, 10]), "#a8743f", INK, 1.6) + "".join(P(f"M{-12 + 6 * math.sin(i)} {-i * h / 12}q14 7 26 0", "none", "#5a3620", 1.6) for i in range(1, 12))
    for a in (-170, -140, -112, -68, -40, -10, 14, -194):
        q = math.radians(a)
        o += P(rib([(0, -h), (math.cos(q) * 60, -h + math.sin(q) * 60), (math.cos(q) * 118, -h + math.sin(q) * 74 + 34)], [6, 24, 1], 16), "#4f8f4a", "#24502f", 1.4)
    return G(o, f"translate({x} {y})")


def film():
    from hushang import blaze
    from khosrow_snow import angel
    from tahmuras import black_demon, demon, puff
    f = Film("kaveh", "#5a2414")
    # drawn once, seen in several shots
    dark, court = hall(560, a="#7a3f3f", b="#3b2a4a", bg="#d9c3b0", night=True), hall(560, a="#7a3f3f", b="#3b2a4a", bg="#d9c3b0")
    black_rug = rug(800, 610, 1000, 230, "#3a1f3f", "#7c1f2c")
    grass, hills, blooms = meadow(640), far_hills(None, 420, .35, 3), trees(("blossom", 180, 750, 430), ("cypress", 1430, 740, 340), ("blossom", 1290, 760, 330))
    sands, warm = meadow(660, *SAND, step=100), far_hills([ROCK[1], ROCK[3]], 420, .3, 12)
    town = Node(more.house(-120, 700, 300, 230) + more.house(330, 690, 240, 190) + more.house(1000, 690, 260, 200) + more.house(1350, 700, 300, 240), depth=.7, size=.9)
    alborz = ridge([(-240, 520), (200, 420), (560, 300), (900, 160), (1200, 120), (1500, 260), (1860, 400)], .55, 760, 122, None, 8)
    slope = meadow(680, "#d5e6a8", "#9dbb74")

    # the king searches for the child
    s = f.shot(0, 0, 1)
    s.add(*dark)
    s.add(black_rug, seat(1000, 742, "#1f6f78", s=1.18), candle(770, 650, 1), candle(1240, 650, 1))
    d = s.D
    ruler = zahhak(1000, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    s.add(thought(690, 250, Node(more.baby(0, 0), s=.9, size=1.4).swing("r", 5, 2.2), t=.8))
    ruler.front.hold(.5, 100, -150, .6).hold(4, 104, -120, .4)
    ruler.talk((.6, 4.6))
    for i, x in enumerate((300, 420, 560)):
        m = s.add(soldier(x, 816 + (i % 2) * 16, 0, s=1.08))
        m.front.hand.add(spear(220))
        m.lean(1.6 + i * .1, 12, .4)
        m.lean(2.8 + i * .1, 0, .4)
        m.turn(4.4 + i * .1, -1)
        m.walk(4.8 + i * .15, 2.6, x=-280 + i * 60, pace=.4)
    s.cam((0, 40, 50, 1.16), (4, 0, 50, 1.22), (d, 60, 40, 1.4))

    # the cow in the meadow
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(1260, 180), drift(170, 1, 300, 12), hills, grass, blooms)
    a, d = 4.2, s.D
    beast = s.add(cow(1110, 826, 1.35, -1))
    beast.hold.swing("r", 1.4, 3)
    mother = s.add(faranak(-80, 830, front=(44, -128), back=(40, -118)))
    child = Node(more.baby(0, 0), 40, -126, s=.62, r=-12, size=1.3)
    mother.hold.add(child)
    mother.walk(0, 3.6, x=640, pace=.4)
    mother.lean(3.7, 10, .6)
    tears(mother, .2, 3.6)
    child.to(4, 1, x=66, y=-110, r=2)
    mother.head.to(3.8, .6, r=6)
    s.add(Node(None, 1110, 700, glow=[330, "#fff6c077"], o=0).to(a - .6, .9, o=1).swing("s", .07, 1.8))
    s.add(Node(None, 1110, 650, o=0, dust=dict(n=26, box=[-200, -90, 200, 90], vy=-30, sway=26, life=2, size=[3, 7], colors=["#2b4fa0", "#c4382f", "#f0c25a", "#1f6f78", "#7a559c"], shape="petal")).to(a - .4, .6, o=1))
    s.add(petals(800, 260, 1500, 24))
    s.cam((0, -200, 50, 1.16), (3.6, 40, 70, 1.2), (a, 120, 90, 1.3), (d, 190, 110, 1.5))

    def keeper(x, y, **k):
        return Person(x, y, "#8a5a3c", "#d9d0a0", "cap", "#8d8478", **{"hatc": "#2f7a56", "motif": None, "s": 1.12, "front": (30, -106), "back": (-26, -100), **k})

    # up the mountain
    s = f.shot(0, 2)
    s.add(sky("dusk"), drift(150, 1, 200, 10), drift(260, .8, 1100, 12, -1), alborz)
    s.add(slope, trees(("cypress", 1420, 760, 380), ("cypress", 1300, 750, 260)))
    mother = s.add(faranak(330, 846))
    boy = s.add(Person(410, 846, "#2f7a56", None, "none", None, motif=None, s=.6, front=(24, -106)))
    mother.walk(0, 2.6, x=800, y=816)
    boy.walk(0, 2.6, x=890, y=816, pace=.4)
    sage = s.add(Person(1080, 806, "#f7f3ea", None, "turban", "#f7f3ea", s=1.1, flip=-1, front=(24, -130), hatc="#c98f28"))
    sage.front.hold(2.2, 90, -110, .7)
    boy.walk(3, .7, x=950, pace=.3)
    mother.lean(2.9, 13, .5)
    mother.front.hold(2.9, 70, -100, .5)
    sage.head.to(2.6, .5, r=12)
    s.cam((0, -110, 40, 1.16), (s.D, 140, 70, 1.36))

    # who was my father?
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), sun(420, 180), drift(150, 1, 700, 10), alborz, slope)
    s.add(trees(("blossom", 1400, 760, 400), ("cypress", 160, 750, 330)))
    a, d = s.at(1), s.D
    b = d - .3
    mother = s.add(faranak(560, 830, s=1.14))
    young = s.add(fereydun(1300, 740, s=.86, flip=-1, hat="diadem", front=(30, -106), back=(-26, -100)))
    young.walk(0, 3, x=860, y=830, s=1.2, pace=.5)
    mother.front.hold(2, 84, -150, .7)
    young.talk((a, b - .3))
    young.front.hold(a, 84, -140, .6)
    mother.head.to(a + 1, .6, r=10)
    mother.front.hold(b - .3, 30, -130, .6).hold(b + .5, 70, -170, .5)
    mother.talk((b, d - .6))
    young.front.hold(b + .6, 30, -108, .6)
    s.cam((0, 60, 30, 1.12), (a, -60, 50, 1.22), (d, -90, 40, 1.4))

    # his father is taken
    s = f.shot(1, 2, 2.5)
    d = s.D
    s.add(sky("dusk"), warm, meadow(650, "#b9ae84", "#857a5c"), trees(("cypress", 1100, 740, 400), ("cypress", 1300, 760, 460), ("cypress", 60, 740, 330)))
    father = Person(700, 820, "#c98f28", "#1f6f78", "turban", "#4a3626", s=1.12, flip=-1, hatc="#f0d078", motif=None, front=(24, -100), back=(6, -96))
    father.hold.add(Node("".join(P(cr([(-37, y), (0, y + 9), (38, y)]), "none", c, w) for y in (-150, -138, -126) for c, w in ((INK, 6), ("#e6bf73", 3.6))), size=1.3))
    for i, x in enumerate((830, 560)):
        g = s.add(soldier(x, 812, 0, s=1.1, flip=-1))
        g.front.hand.add(spear(220))
        g.walk(0, d, x=x - 260, pace=.6)
        if not i:
            s.add(father)
    father.walk(0, d, x=440, pace=.7)
    father.turn(.5, 1)
    father.turn(1.7, -1)
    mother = s.add(faranak(1210, 836, flip=-1, front=(44, -128), back=(40, -118)))
    mother.hold.add(Node(more.baby(0, 0), 40, -126, s=.62, r=-12, size=1.3))
    mother.lean(.4, -5, .5)
    tears(mother, .2, d)
    s.add(Node(cypress(1330, 880, 330) + blossom(1110, 900, 150, seed=5), size=1.1))
    s.cam((0, 20, 50, 1.2), (d, 100, 50, 1.3))

    # the sword
    s = f.shot(1, 2.5)
    a, d = 1.7, s.D
    s.add(sky("dusk"), drift(150, 1, 300, 10), alborz, slope, trees(("blossom", 1400, 760, 400), ("cypress", 160, 750, 330)))
    young = fereydun(900, 846, s=1.42, flip=1, hat="diadem", front=(30, -108), back=(-26, -100))
    mother = s.add(faranak(560, 846, s=1.32))
    s.add(young)
    iron = blade(178, 1)
    young.front.hand.add(later(iron, .3, .15))
    young.front.hold(.01, 10, -86, .25).hold(.35, 52, -236, .4)
    young.talk((.4, d - .6))
    young.walk(1.4, 1, x=1000, pace=.4)
    mother.walk(a - .5, .8, x=740, pace=.32)
    mother.front.hold(a - .2, 92, -164, .5).hold(a + 2.2, 100, -186, .5)
    s.cam((0, 60, 10, 1.14), (a, 60, 10, 1.2), (d, 20, -20, 1.4))

    # the paper
    s = f.shot(2, 0, 1)
    s.add(*court)
    s.add(black_rug, seat(1080, 742, "#1f6f78", s=1.18))
    a, d = 1.6, s.D
    ruler = zahhak(1080, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    ruler.head.to(.3, .5, r=-10).to(1.2, .5, r=6)
    ruler.front.hold(.4, 20, -150, .6).hold(a, 100, -150, .6).hold(a + 4, 92, -110, .6)
    ruler.talk((a, a + 3.6))
    men = [s.add(noble(x - 620, 806 + (i % 2) * 22, i, s=1.04)) for i, x in enumerate((180, 300, 430, 700))]
    for i, (m, x) in enumerate(zip(men, (180, 300, 430, 700))):
        m.walk(.1, 1.7, x=x, pace=.45)
    men[3].front.hand.add(Node(more.scroll(0, 0), 6, 20, s=1.2, size=1.6))
    men[3].front.hold(a - .3, 74, -150, .5)
    men[3].back.hold(a + 1.8, 66, -146, .5).shake(a + 2.3, a + 4.4, 10, .35)
    men[3].turn(a + 4.6, -1)
    men[3].back.hold(a + 4.6, 10, -106, .4)
    men[2].walk(a + 4.4, .6, x=520, pace=.3)
    men[2].front.hold(a + 5, 72, -140, .4).shake(a + 5.4, d, 10, .35)
    for i, m in enumerate(men[:3]):
        m.nod(a + 1.4 + i * .5, 12, .4)
        m.hold.swing("x", 1.4, .2, i * .3, a, d)
    s.cam((0, 100, 50, 1.2), (a, 0, 50, 1.12), (d, -80, 60, 1.34))

    # a man at the door
    s = f.shot(2, 1, 2)
    a, d = 2.4, s.D
    s.add(sky("day"), drift(150, 1, 200, 10))
    gate = tiles(620, 60, 1300, 640, "#7a3f3f", "#3b2a4a", "#ecd2a6", 30) + merlons(620, 60, 1300, "#5a1f2b", 34) + rect(620, 96, 1300, 44, "#1a3277", GOLD, 2.4) + vine(630, 118, 1900, 118, 15, GOLD, 70, "#e6c36a") + P(archp(960, 700, 330, 500), GOLD, INK, 2) + P(archp(980, 700, 290, 470), "#5a1f2b", INK, 1.6) + P("M1125 236V700", "none", GOLD, 5) + "".join(C(x, y, 7, GOLD, INK, 1) for x in (1010, 1060, 1190, 1240) for y in (400, 480, 560, 640))
    s.add(warm, Node(gate, depth=.95, size=.8), sands)
    hero = smith(330, 836, s=1.26)
    hero.walk(0, 1.4, x=720, pace=.3)
    hero.talk((.3, d - .4))
    hero.front.hold(.2, 56, -240, .3).hold(1.6, 104, -190, .3).hold(2.1, 70, -230, .3).hold(2.5, 108, -186, .25)
    hero.back.hold(.2, -60, -210, .4)
    posts = []
    for x, fl in ((930, -1), (1330, -1)):
        g = s.add(soldier(x, 806, 0, s=1.12, flip=fl, front=(60, -120)))
        posts.append(g)
    pike = [Node(more.spear(0, 0, 330, 0), x, 812, r=r0, size=1.2).to(.7, .3, r=r1).to(a + 1, .4, r=r2) for x, r0, r1, r2 in ((965, 0, 38, -6), (1290, 0, -38, 6))]
    s.add(*pike)
    s.add(hero)
    posts[0].front.hold(.7, 70, -150, .3)
    posts[1].front.hold(.7, 70, -150, .3)
    posts[0].walk(a + .7, .6, x=905, pace=.3)
    s.cam((0, -130, 40, 1.16), (a, 60, 40, 1.2), (d, 0, 10, 1.44))

    # eighteen sons
    s = f.shot(2, 2, 4)
    s.add(*court)
    s.add(black_rug, seat(1180, 742, "#1f6f78", s=1.18))
    a, d = s.at(1), s.D
    ruler = zahhak(1180, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    for i, x in enumerate((880, 980)):
        g = s.add(soldier(x, 800, 0, s=1.02, flip=-1))
        g.front.hand.add(spear(220))
        g.walk(.4 + i * .1, .8, x=x + 50, pace=.3)
    hero = s.add(smith(240, 826, s=1.22))
    hero.walk(0, 1.1, x=570, pace=.34)
    hero.talk((.3, d - .2))
    hero.front.hold(.6, 100, -180, .5).hold(3, 96, -226, .4).hold(a, 30, -150, .4)
    hero.back.hold(2.6, -70, -190, .4).hold(a, 18, -146, .4)
    hero.head.to(a, .4, r=12).to(a + 1.4, .4, r=-5)
    head_ = G(looks(-190, "none"), "translate(0 235)")
    boys = Node(None, kids=[Node(head_, (i % 6 - 2.5) * 84, -104 + (i // 6) * 84, s=.72, size=1) for i in range(18)])
    for i, b in enumerate(boys.kids[:-1]):
        b.to(3 + (i * 7 % 17) * .14, .4, o=.1)
    s.add(thought(740, 300, boys, t=.3, s=1, light="#2f8f8fee"))
    ruler.head.to(.4, .4, r=-9)
    ruler.front.hold(a, 60, -190, .5)
    s.cam((0, 0, 40, 1.14), (a, -60, 40, 1.24), (d, -90, 50, 1.4))

    # why must all the pain be ours?
    s = f.shot(2, 4)
    d = s.D
    s.add(*court)
    for i, (x, n) in enumerate(((1090, 2), (1250, 0), (1400, 3))):
        p = s.add(noble(x, 850 + (i % 2) * 16, n, s=1.3, flip=-1))
        p.head.to(1 + i * .3, .6, r=16)
        p.lean(1.2 + i * .3, 6, .6)
    hero = s.add(smith(600, 930, s=1.8, front=(70, -170), back=(-60, -140)))
    hero.talk((0, d - .3))
    hero.front.hold(.2, 104, -190, .4).hold(1.8, 92, -230, .4).hold(2.9, 40, -150, .4)
    hero.back.hold(.2, -70, -190, .4).hold(2.9, 8, -146, .4)
    hero.lean(.1, 5, .5)
    hero.head.to(2.9, .5, r=8)
    s.wash("#c4382f", (0, 0), (d, .13))
    s.cam((0, -40, 0, 1.1), (d, -70, -40, 1.34))

    def son(x, y, **k):
        return Person(x, y, "#d9762b", None, "none", None, **{"motif": None, "s": .94, "front": (30, -106), "back": (-24, -100), **k})

    # his last son
    s = f.shot(3, 0, 1)
    s.add(*court)
    s.add(black_rug, seat(1180, 742, "#1f6f78", s=1.18))
    a, d = 3.2, s.D
    ruler = zahhak(1180, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    ruler.head.to(.2, .5, r=8).to(1.6, .4, r=-3)
    ruler.front.hold(1.6, 100, -150, .5).shake(2, 2.8, 10, .4)
    ruler.talk((1.8, 3), (a + 1, d))
    hero = smith(520, 830, s=1.22)
    lad_ = s.add(son(960, 822, flip=-1, front=(20, -96), back=(10, -92)))
    ties = Node("".join(P(cr([(-37, y), (0, y + 9), (38, y)]), "none", c, w) for y in (-150, -138) for c, w in ((INK, 6), ("#e6bf73", 3.6))), size=1.3)
    lad_.hold.add(ties.to(2.3, .4, y=40, o=0))
    lad_.walk(2.8, .9, x=665, pace=.26)
    lad_.front.hold(3.2, 70, -160, .4)
    lad_.back.hold(3.2, 60, -140, .4)
    s.add(hero)
    hero.front.hold(2.4, 100, -130, .5).hold(3.6, 78, -110, .4)
    hero.back.hold(3.5, 50, -120, .5)
    hero.lean(3.6, 12, .4)
    hero.lean(a + 1.7, 0, .5)
    clerk = s.add(noble(1420, 806, 2, s=1.06, flip=-1, front=(74, -146)))
    clerk.front.hand.add(Node(more.scroll(0, 0), 6, 20, s=1.1, size=1.6))
    clerk.walk(a + .6, 1.7, x=870, pace=.38)
    hero.head.to(a + 2, .5, r=-4)
    s.cam((0, 100, 50, 1.2), (a, -50, 60, 1.24), (d, -40, 60, 1.36))

    # you have sold yourselves
    s = f.shot(3, 1, 4)
    s.add(*court)
    s.add(black_rug, seat(1290, 742, "#1f6f78", s=1.18))
    a, d = 1, s.D
    ruler = zahhak(1290, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    men = [s.add(noble(x, 800 + (i % 2) * 20, n, s=1.06)) for i, (x, n) in enumerate(((230, 0), (350, 3), (470, 1)))]
    lad_ = s.add(son(990, 822, flip=-1))
    hero = s.add(smith(790, 840, s=1.36, flip=1, front=(66, -160), back=(50, -150)))
    sheet = Node(more.scroll(0, 0), 10, 16, s=1.05, size=1.6)
    hero.front.hand.add(sheet)
    hero.head.to(.1, .4, r=9)
    for q in range(1):
        hero.head.to(.5 + q * .5, .25, r=5).to(.75 + q * .5, .25, r=10)
    hero.turn(a - .15, -1)
    hero.head.to(a, .3, r=-5)
    hero.talk((a, d - .3))
    hero.back.hold(a, 104, -186, .35).shake(a + .5, d - .6, 16, .5)
    hero.front.hold(a, -10, -120, .4)
    hero.lean(a + .2, 8, .4)
    for i, m in enumerate(men):
        m.lean(a + .5 + i * .1, -9, .4)
        m.head.to(a + 1.6 + i * .2, .5, r=16)
        m.front.hold(a + .7 + i * .1, 30, -150, .5)
    s.cam((0, 30, 20, 1.44), (a - .2, 20, 30, 1.36), (d, -110, 40, 1.3))

    # torn
    s = f.shot(3, 4)
    s.add(*court)
    s.add(black_rug, seat(1180, 742, "#1f6f78", s=1.18))
    a, d = .6, s.D
    ruler = zahhak(1180, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    lad_ = s.add(son(380, 822))
    hero = s.add(smith(620, 830, s=1.24, front=(92, -160), back=(76, -150)))
    X, Y = 728, 632
    s.add(Node(more.scroll(0, 0), X, Y, s=1.5, size=1.7).to(a, .05, o=0))
    for side in (-1, 1):
        half = Node(clip(f"M{0 if side > 0 else -60} -60H{60 if side > 0 else 0}V60H{0 if side > 0 else -60}Z", more.scroll(0, 0)), X, Y, s=1.5, size=1.7, o=0)
        s.add(half.to(a, .03, o=1).to(a + .1, 1.1, IN, x=X + side * 130, y=850, r=side * 110))
    hero.front.hold(a - .05, 120, -210, .25)
    hero.back.hold(a - .05, 10, -210, .25)
    ruler.lean(a + .3, -7, .4)
    ruler.front.hold(a + .4, 40, -190, .4)
    hero.turn(a + .9, -1)
    hero.walk(a + 1.1, 2.1, x=70, pace=.36)
    lad_.turn(a + .9, -1)
    lad_.walk(a + 1, 2, x=-120, pace=.32)
    s.cam((0, -60, 50, 1.34), (a, -50, 50, 1.4), (d, -110, 50, 1.16))

    # the apron on the spear
    def market(s):
        s.add(sky("day"), drift(160, 1, 200, 12), warm, town, sands)
        for x, c, k_ in ((230, "#c4382f", 1), (1210, "#2b4fa0", -1)):
            s.add(Node(P("M-90 0V-190M90 0V-190", "none", INK, 9) + P("M-90 0V-190M90 0V-190", "none", "#8a5a3c", 6) + rect(-104, -70, 208, 66, "#a8743f", INK, 1.6) + G(scenes.fruit(0, 0), "translate(-46 -74)") + G(scenes.fruit(0, 0), "translate(48 -74)") + cloth("M-120 -180L-96 -250H96L120 -180Z", c, "#f0c25a", 22), x, 760, size=1.2))
    s = f.shot(4, 0, 1)
    d = s.D
    market(s)
    hero = s.add(smith(720, 836, s=1.36, front=(50, -110)))
    hero.apron.to(1, .35, o=0)
    piece = Node(P(cr([(-26, -52), (26, -52), (34, 38), (30, 72), (-30, 72), (-34, 38)], True), "#8a5a3c", INK, 1.8), size=1.4, o=0)
    hero.hold.add(Node(None, 20, -110, kids=[piece.to(1, .3, o=1).to(1.4, .9, x=60, y=-190, r=60).to(2.4, .2, o=0)]))
    hero.back.hold(.4, 6, -140, .5).hold(1.4, 60, -220, .8).hold(2.6, -40, -108, .6)
    pole = apron_flag(0, 30, 2.3)
    stand = Node(None, 74, -170, kids=[pole])
    hero.hold.kids.insert(-1, stand)
    hero.front.hold(.01, 76, -176, .01)
    stand.to(2.7, .8, y=-200)
    hero.front.hold(2.7, 78, -206, .8)
    stand.swing("r", 3, 1.6, 0, 2.8, d)
    lad_ = s.add(son(560, 842, s=1))
    lad_.front.hold(3, 50, -226, .4)
    for i, x in enumerate((60, 1330, 1480, 1040)):
        p = s.add(noble(x, 800 + (i % 2) * 18, i, motif=None, s=1.02, flip=1 if x < 700 else -1, hat=("turban", "cap", "none")[i % 3]))
        p.walk(1.4 + i * .2, 1.4, x=x + (230 if x < 700 else -170 if i else 0), pace=.42)
        p.head.to(2.8, .5, r=-9)
    s.cam((0, -20, 40, 1.4), (d, 0, -30, 1.12))

    # come with me!
    s = f.shot(4, 1, 3)
    a, d = s.at(1), s.D
    s.add(sky("day"), sun(1290, 170), drift(160, 1, 500, 12), warm, Node(town.art, 300, 30, depth=.7, size=.9), sands)
    crowd_ = []
    for i in range(10):
        x, y = 470 - i * 88, 770 + (i * 37) % 80
        crowd_.append((y, i, x))
    for y, i, x in sorted(crowd_):
        p = (lady if i % 4 == 3 else noble)(x, y, i, motif=None, s=.94 + (y - 770) / 400, **({} if i % 4 == 3 else {"hat": ("turban", "cap", "none")[i % 3]}))
        s.add(p)
        p.walk(1 + (i % 3) * .15, d - 1.3, x=x + 560, pace=.5)
        p.front.hold(.5 + (i % 4) * .2, 54, -230, .4).shake(1, d, 11, .45 + i * .02)
        p.talk((2 + (i % 3) * .3, d))
    hero = s.add(smith(560, 846, s=1.22, front=(78, -200)))
    hero.apron.at["o"] = 0
    stand = Node(None, 76, -190, kids=[apron_flag(0, 30)])
    hero.hold.kids.insert(-1, stand)
    hero.walk(1, d - 1.1, x=1090, pace=.5)
    hero.talk((.1, a))
    hero.back.hold(.2, -78, -206, .4).hold(1.8, -30, -120, .6)
    s.cam((0, -160, 20, 1.2), (d, 160, 0, 1.12))

    # silk, gold and jewels
    s = f.shot(4, 3)
    d = s.D
    s.add(sky("gold"), drift(160, 1, 300, 10), alborz, slope, Node(more.tent(260, 730, .8, "#2f7a56", "#f0c25a") + more.tent(1400, 730, .8, "#c4382f", "#f0c25a"), depth=.85, size=.9))
    s.add(apron_flag(800, 836, 0, .9, 400))
    young = s.add(fereydun(620, 836, s=1.24, hat="diadem", front=(40, -120)))
    young.front.hold(.2, 104, -200, .5).hold(1.6, 90, -236, .5).hold(2.8, 104, -190, .5)
    young.head.to(.4, .5, r=-9)
    hero = s.add(smith(1050, 836, s=1.2, flip=-1))
    hero.apron.at["o"] = 0
    hero.front.hold(1, 40, -140, .6)
    hero.head.to(1, .6, r=-9)
    box_ = s.add(Node(more.box(0, 0, 130, 60, "#8a2433") + "".join(C(-46 + i * 23, -66, 9, c, INK, 1.2) for i, c in enumerate(("#c4382f", "#f0c25a", "#2b4fa0", "#f7f3ea", "#2f7a56"))), 800, 850, size=1.4))
    s.add(Node(None, 890, 500, o=0, glow=[210, "#fff0b0aa"]).to(1.2, .8, o=1).swing("s", .08, 1.2), sparks(880, 560, 200, 200, 26, o=0).to(1, .4, o=1))
    s.cam((0, 0, 30, 1.24), (d, 20, -30, 1.4))

    # the mace with the head of an ox
    s = f.shot(5, 0, 1)
    d = s.D
    s.add(sky("dusk"), drift(150, 1, 900, 10), alborz, meadow(660, "#d9c08e", "#b8935e", step=110))
    young = s.add(fereydun(660, 830, s=1.18, hat="diadem", front=(34, -108)))
    young.front.hold(d - 1.6, 78, -210, .6)
    young.head.to(d - 1.4, .5, r=-9)
    anvil = P("M-44 -52H52Q40 -36 18 -32V-14H34V0H-34V-14H-18V-32H-44Z", "#5d6880", INK, 2)
    s.add(blaze(1330, 800, 120, 130, 7, 4, 28, 330), Node(anvil, 1080, 836, s=1.3, size=1.6))
    hot = Node(ox_mace(1, 0).art, 1050, 762, r=90, s=.62, size=1.4)
    s.add(Node(None, 1130, 756, glow=[110, "#f9a03caa"]).to(d - 2, .6, o=.3), hot.to(d - 1.7, .8, OUT, y=590, r=0).swing("r", 3, 1.4, 0, d - .8, d))
    hammer = lambda: Node(P("M0 20V-84", "none", INK, 9) + P("M0 20V-84", "none", "#a8743f", 6) + rect(-26, -108, 52, 30, "#6f7f97", INK, 1.8), s=.9, r=100, size=1.3)
    for i, (x, fl) in enumerate(((930, 1), (1235, -1))):
        w = s.add(smith(x, 838, s=1.16, flip=fl, beard=("#241914", "#8d8478")[i]))
        w.front.hand.add(hammer())
        t = .1 + i * .45
        while t < d - 2.4:
            w.front.hold(t, 44, -216, .34).hold(t + .44, 86, -124, .14, IN)
            s.add(Node(None, 1090, 752, o=0, dust=dict(n=14, box=[-10, -4, 10, 4], vy=-120, sway=70, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t + .56, .04, o=1).to(t + .72, .2, o=0))
            t += .9
        w.front.hold(d - 2, 50, -110, .5)
        w.head.to(d - 1.4, .5, r=-9)
    s.cam((0, 190, 80, 1.36), (d, 150, 30, 1.24))

    def river(s, light="gold"):
        s.add(sky(light), sun(300, 180), drift(170, 1, 900, 10))
        s.add(Node(more.castle(1080, 600, 380, 280, "#5a1f2b", "#3b2a4a", top="#2a2233"), depth=.45, size=.9), Node(warm.art, 0, 50, depth=.4, size=warm.size), meadow(620, *SAND, step=96))

    # into the deep water
    s = f.shot(5, 1, 2)
    d = s.D
    river(s)
    bed = water(720, 380, depth=1)
    front_water = Node(None, kids=[Node(P(cr([*[(L - 40 + i * 110, 826 + 7 * math.sin(i * 1.7)) for i in range(21)], (L + WIDE, 1100), (L - 40, 1100)], True), "#86a9ca", "#eef5fb", 3), size=.8).swing("x", 20, 3.4), Node("".join(P(f"M{L + i * 97} {860 + (i * 53) % 90}q24 -9 48 0t48 0", "none", "#eef5fb", 2.4) for i in range(22)), size=.9).swing("x", -26, 4.2)])
    s.add(bed)
    team = [brother_rides(0, -330, 800), brother_rides(1, -560, 830), rides(-60, 850, s=.88)]
    team[2].front.hand.add(ox_mace(r=170))
    for i, h in enumerate(team):
        s.add(h)
        x0 = h.at["x"]
        h.gallop(0, d, x=x0 + 1260, y=(858, 886, 912)[i], period=.6)
        h.front.hold(.2 + i * .2, 60, -250, .5)
        s.add(Node(None, x0 + 60, 832, dust=dict(n=40, box=[-150, -10, 200, 20], vx=-40, vy=-100, sway=20, life=.8, size=[3, 9], colors=["#ffffffcc", "#dcebf5cc"])).to(0, d, LINEAR, x=x0 + 1320))
    s.add(front_water)
    s.cam((0, -170, 40, 1.2), (d, 180, 40, 1.14))

    # the demons of the palace
    s = f.shot(5, 2, 3)
    d = s.D
    s.add(*court)
    s.add(black_rug, seat(1290, 742, "#1f6f78", s=1.18))
    two = s.add(demon(1150, 806, 0, .66, -1))
    two.pose(0, (-60, -40), (-40, -40), .01).stamp(0, 1.4, .7)
    one = s.add(black_demon(860, 840, .78, -1))
    one.pose(0, (-150, 40), (20, -30), .01).stamp(0, .8, .8)
    hero = s.add(rides(-260, 852, s=.86))
    hero.front.hand.add(ox_mace(r=165))
    hero.front.hold(.01, 50, -262, .01)
    hero.gallop(0, 1, x=450, ease=OUT)
    hero.front.hold(.8, 130, -170, .18, IN)
    s.add(flash(.95, .5))
    one.to(1, .7, IN, r=74, x=900, y=850)
    hero.front.hold(1.2, 50, -262, .4)
    hero.gallop(1.3, .6, x=720)
    hero.front.hold(1.8, 130, -190, .18, IN)
    s.add(flash(1.95, .5), puff(1150, 640, 2.1, ("#2a2233aa", "#8a6fa866"), 100))
    two.to(2, .7, IN, r=78, x=1230, y=846)
    hero.rear(2.3, -20, .4, .5)
    hero.front.hold(2.3, 60, -256, .4)
    one.hide(2, .7)
    two.hide(2.7, .7)
    s.cam((0, -60, 30, 1.12), (d, 60, 30, 1.24))

    # the daughters of Jamshid
    s = f.shot(5, 3)
    d = s.D
    s.add(*court)
    s.add(black_rug, seat(800, 742, "#1f6f78", s=1.24))
    young = s.add(fereydun(800, 696, s=1.22, seated=True, front=(56, -80), back=(-54, -70)))
    mace_ = s.add(Node(ox_mace(1, 0).art, 975, 800, s=.9, r=6, size=1.3))
    girls = [s.add(shahrnaz(330, 826, s=1.16)), s.add(arnavaz(1290, 826, s=1.16, flip=-1))]
    for i, (g, x) in enumerate(zip(girls, (590, 1090))):
        g.walk(0, 1.2, x=x, pace=.35)
        g.front.hold(1 + i * .2, 46, -146, .5).hold(2.4, 78, -130, .5)
        g.back.hold(1 + i * .2, 30, -140, .5)
        g.lean(1.3, 9, .5)
        tears(g, .2, d)
    young.head.to(1.4, .5, r=8)
    young.front.hold(1.3, 74, -130, .6)
    s.add(Node(None, 800, 420, glow=[420, "#fff0b066"]).swing("s", .05, 2), petals(800, 180, 1200, 18))
    s.cam((0, 0, 40, 1.16), (d, 0, 50, 1.36))

    # we do not want Zahhak
    s = f.shot(6, 0)
    a, d = s.at(1), s.D
    s.add(sky("storm"), drift(150, 1, 200, 16, c="#8a8494", c2="#3a3a55"), Node(warm.art, depth=.3, size=warm.size))
    walls = [Node(more.house(-160, 760, 480, 330) + more.house(1240, 760, 500, 340), depth=1, size=.9)]
    roof = Node(None)
    s.add(Node(more.castle(560, 640, 480, 330, "#5a1f2b", "#3b2a4a", top="#2a2233"), depth=.7, size=.9), roof, meadow(700, "#c9b08a", "#98805c", step=110), *walls)
    folk = []
    for i, (x, y) in enumerate(((80, 330), (190, 344), (290, 392), (1290, 392), (1390, 346), (1500, 330))):
        p = (lady if i % 3 == 1 else noble)(x, y + 88, i, motif=None, s=.92, flip=1 if x < 800 else -1, front=(30, -200))
        roof.add(p)
        folk.append(p)
        p.talk((a, d - .2))
        t = 2.6 + i * .22
        while t < d - .7:
            p.front.hold(t, 10, -238, .4).hold(t + .5, 96, -150, .16, IN)
            t += 1.35
    # the roofs hide the feet of those who stand behind their edge
    host = [s.add(knight(x, y, i, s=.68, flip=-1)) for i, (x, y) in enumerate(((1900, 800), (2060, 830), (1740, 790)))]
    for i, k_ in enumerate(host):
        k_.gallop(.1, 2.1, x=(1010, 1200, 1390)[i], ease=OUT)
        k_.front.hold(3 + i * .2, 30, -270, .4)
        k_.back.hold(3 + i * .2, -20, -260, .4)
        k_.to(6.6 + i * .15, .3, sx=1)
        k_.gallop(6.9 + i * .15, d - 7.05 - i * .15, x=(1420, 1640, 1850)[i])
    lord = Horse(2000, 856, .86, -1, "#1b1822", "#7c1f2c", "#0f0c14", robe="#7c1f2c", trousers="#3b2a4a", beard="#241914", motif="#d9a93a")
    for X, fl, n in ((-30, -1, 1), (30, 1, 2)):
        lord.rider.kids.insert(0, Snake(X, -112, .8, fl, n))
    s.add(lord)
    lord.gallop(.2, 2.2, x=700, ease=OUT)
    lord.front.hold(.4, 90, -200, .4).hold(3.4, 40, -262, .3)
    lord.rear(3.6, -24, .45, .7)
    lord.head.talk((2, 3.4), (5, 6))
    lord.step(5.6, d - 5.6, x=800)
    bits = [rect(-17, -10, 34, 20, "#d9915a", INK, 1.6), P(cr([(-14, -8), (4, -14), (16, -2), (8, 12), (-12, 10)], True), "#9aa0a8", INK, 1.6)]
    for i in range(34):
        left = i % 2
        t = 2.9 + i * (d - 3.7) / 34
        x0, y0 = ((40 + (i * 53) % 220, 190) if left else (1340 + (i * 47) % 220, 190))
        x1, y1 = 560 + (i * 137) % 480, 846 - (i * 29) % 60
        s.add(Node(bits[i % 3 == 1], x0, y0, o=0, size=1.2).to(t, .02, o=1).to(t + .02, .8, LINEAR, x=x1, r=300 if left else -300).to(t + .02, .8, IN, y=y1).to(t + 1.3, .3, o=0))
    s.cam((0, 100, 20, 1.08), (3, 0, 0, 1.08), (d, 0, -10, 1.14))

    # down from the roof
    s = f.shot(7, 0, 2)
    a, d = s.at(1), s.D
    s.add(*dark)
    s.add(black_rug, candle(420, 640, 1), candle(1240, 640, 1))
    line_ = Node(P("M0 0V900", "none", INK, 8) + P("M0 0V900", "none", "#e6bf73", 5), 1130, -160, size=1).swing("r", 1.2, 1.6)
    s.add(line_)
    hanging = zahhak(1104, 200, s=1.14, flip=-1, front=(-12, -236), back=(-30, -190))
    with_snakes(hanging)
    ruler = zahhak(1104, 820, s=1.14, flip=-1, front=(40, -130))
    with_snakes(ruler)
    s.add(hanging)
    hanging.to(.1, 2.2, LINEAR, y=820)
    hanging.hold.swing("r", 5, 1.1, 0, 0, 2.2)
    hanging.back.swing("r", 14, .7, 0, 0, 2.2)
    hanging.hide(2.35, .1)
    s.add(later(ruler, 2.3, .1))
    ruler.front.hand.add(blade(165, .6))
    ruler.front.hold(2.5, 60, -190, .4)
    ruler.walk(2.7, a - 1.9, x=920, pace=.44)
    hero = s.add(fereydun(-140, 826, s=1.2))
    hero.front.hand.add(ox_mace(.8, 165))
    hero.front.hold(.01, 36, -240, .01)
    hit = a + 1.7
    hero.walk(a, 1.4, x=690, pace=.24)
    hero.hold.to(a, .3, r=9).to(a + 1.5, .3, r=0)
    hero.front.hold(hit - .16, 126, -170, .17, IN)
    s.add(flash(hit), Node(None, 860, 600, o=0, dust=dict(n=20, box=[-10, -10, 10, 10], vy=-60, sway=80, life=.5, size=[2, 6], colors=["#fff6c0", "#f9d35c"])).to(hit, .04, o=1).to(hit + .3, .2, o=0))
    ruler.to(hit + .05, .6, IN, r=78, y=808, x=1000)
    hero.front.hold(hit + .6, 40, -236, .5)
    s.cam((0, 170, -30, 1.24), (2.4, 130, 50, 1.24), (a, 60, 50, 1.16), (d, 20, 50, 1.3))
    s.camera.swing("y", 6, .16, 0, hit, hit + .5)

    # the angel
    s = f.shot(7, 2, 5)
    a, d = s.at(1), s.D
    s.add(*dark)
    s.add(black_rug, candle(420, 640, 1), candle(1320, 640, 1))
    s.add(Node(P("M640 -140L1180 -140L1040 860H480Z", lg("#fff6cc", "#fff6cc"), "none", 0), o=0, size=.4).to(.2, .8, o=.22))
    fallen = zahhak(1010, 808, s=1.16, flip=-1, r=78, front=(50, -200), back=(20, -190))
    with_snakes(fallen)
    s.add(fallen)
    hero = s.add(fereydun(700, 826, s=1.2))
    hero.front.hand.add(ox_mace(.8, 165))
    hero.front.hold(.01, 40, -240, .01)
    winged = s.add(angel(1080, 120, sx=-1, s=1.16, o=0))
    winged.to(.05, .5, o=1).to(.05, 1.1, OUT, y=440).swing("y", 9, 2.6)
    winged.figure.talk((.2, d - .4))
    winged.figure.front.hold(.4, 92, -186, .5).hold(a + 1.4, 100, -130, .6)
    hero.head.to(.5, .5, r=-12).to(d - 1.2, .5, r=5)
    hero.front.hold(a + .6, 60, -110, .9)
    s.cam((0, 0, 40, 1.24), (a, 90, 10, 1.14), (d, 110, 0, 1.28))

    # bound in the mountain
    s = f.shot(7, 5, 6)
    s.add(*cave(True))
    d = s.D
    s.add(Node(None, 150, 480, glow=[520, "#f0d07833"]))
    prisoner = zahhak(1040, 780, s=1.2, flip=-1, seated=True, front=(70, -190), back=(-70, -190))
    with_snakes(prisoner)
    chain = "".join(P(f"M{i * 17} 0m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", "#9fb0c2", 4) for i in range(16))
    for X, Y, r in ((960, 556, -152), (1122, 556, -28)):
        s.add(Node(chain, X, Y, r=r, size=1.3))
    s.add(Node(None, 1040, 640, glow=[330, "#b9a0e066"]), prisoner)
    s.add(Node(chain, 910, 742, size=1.3))
    prisoner.head.to(1, .8, r=14)
    prisoner.hold.swing("r", 3, .5, 0, .2, 1.4)
    hero = s.add(fereydun(620, 836, s=1.14))
    hero.turn(1.6, -1)
    hero.walk(1.9, d - 2, x=230, pace=.5, s=1.0, y=800)
    s.wash("#0d0b1a", (0, 0), (d - 1.5, .1), (d, .4))
    s.cam((0, 120, 50, 1.26), (d, 0, 20, 1.04))

    # open hands
    s = f.shot(7, 6, 8)
    a, d = s.at(1), s.D
    s.add(sky("day"), sun(1290, 170), drift(160, 1, 200, 12), warm, town, sands)
    s.add(Node(more.spear(-60, 0, 210, 20) + more.spear(-10, 0, 220, 4) + more.spear(50, 0, 210, -16) + G(helmet(0, 0, 1.2), "translate(-90 6) rotate(-30)") + G(helmet(0, 0, 1.2), "translate(70 8) rotate(24)"), 250, 800, size=1.2))
    for i, x in enumerate((130, 390)):
        p = s.add(soldier(x, 796, i + 1, s=1.02, flip=1 if i == 0 else -1))
        p.lean(.4 + i * .3, 14, .5).lean(1.6 + i * .3, 0, .5)
    giver = s.add(fereydun(720, 836, s=1.22))
    chest = Node(more.box(0, 0, 150, 70, "#8a2433") + "".join(C(-58 + i * 19.5, -74 - (i % 2) * 7, 10, "#f4c21f", INK, 1.2) for i in range(7)), 610, 850, size=1.4)
    s.add(chest)
    gifts = [Node(P(cr([(-20, 0), (-28, 30), (0, 46), (28, 30), (20, 0), (8, -12), (-8, -12)], True), "#c4382f", INK, 1.6) + P("M-18 0H18", "none", GOLD, 5), 0, 6, size=1.6, o=0) for _ in range(2)]
    giver.front.hand.add(gifts[0].to(.3, .1, o=1).to(1.7, .1, o=0).to(a + .1, .1, o=1).to(a + 1.5, .1, o=0))
    giver.front.hold(.2, 10, -84, .3).hold(.8, 96, -132, .6).hold(a - .2, 10, -84, .4).hold(a + .7, 96, -132, .6)
    giver.talk((.6, 2.2), (a + .4, d - .5))
    giver.head.to(.8, .5, r=6)
    old = s.add(noble(1120, 836, 2, motif=None, s=1.1, flip=-1, beard="#f7f3ea", hat="cap"))
    old.walk(0, .8, x=955, pace=.3)
    old.front.hold(1, 74, -128, .5).hold(1.9, 30, -130, .5)
    old.front.hand.add(gifts[1].to(1.7, .1, o=1))
    old.lean(2, 13, .4)
    old.turn(a - .2, 1)
    old.lean(a - .3, 0, .3)
    old.walk(a, 1.6, x=1240, pace=.4)
    mum = s.add(lady(1330, 842, 4, motif=None, s=1.06, flip=-1))
    kid = s.add(Person(1420, 850, "#f0c25a", None, "none", None, motif=None, s=.66, flip=-1, front=(40, -130)))
    mum.walk(a - .4, 1.1, x=1010, pace=.3)
    kid.walk(a - .4, 1, x=915, pace=.22)
    kid.front.hold(a + .8, 70, -190, .4)
    kid.swing("y", -8, .5, 0, a + 1.4, d)
    s.cam((0, -30, 40, 1.2), (d, 60, 50, 1.4))

    # you are Fereydun
    s = f.shot(7, 8)
    d = s.D
    s.add(sky("dawn"), Node(None, 800, 420, glow=[620, "#ffe9a0aa"], depth=.3), sun(800, 270, 1.3), drift(170, 1, 250, 12), drift(230, .9, 1250, 10, -1), Node(alborz.art, 0, 120, depth=.55, size=alborz.size), grass)
    s.add(apron_flag(1000, 800, 0, 0, 500), seat(800, 742, "#1f6f78", s=1.24))
    s.add(fereydun(800, 696, s=1.22, seated=True, front=(66, -120), back=(-60, -110))).nod(2.2, 7)
    crowd_ = [faranak(1000, 820, flip=-1, s=1.12), smith(560, 830, s=1.14), shahrnaz(1130, 806, flip=-1, s=1.04), arnavaz(1250, 826, flip=-1, s=1.06), son(450, 836, s=1), brother(0, 330, 806, s=1.08), brother(1, 210, 830, s=1.08), noble(1380, 806, 5, motif=None, flip=-1), noble(1500, 830, 1, motif=None, flip=-1), noble(80, 810, 0, motif=None)]
    for i, p in enumerate(sorted(crowd_, key=lambda p: p.at["y"])):
        s.add(p)
        p.front.hold(.3 + i * .12, 54, -226, .4).shake(.8 + i * .1, d - 1.4, 10, .5 + i * .02)
        p.swing("y", -6, .6, i * .21, .8, d - 1.4)
    for i, (x, fl) in enumerate(((690, 1), (930, -1))):
        k_ = s.add(Person(x - 260 * fl, 862, ("#c4382f", "#f0c25a")[i], None, "none", None, bool(i), motif=None, s=.68, flip=fl, front=(54, -140)))
        k_.front.hand.add(extra("".join(P(f"M{x_} {y_}L0 30", "none", "#3f7a4a", 2.4) + flower(x_, y_, 12, c_, "#f0d078", 6) for x_, y_, c_ in ((-18, -16, "#c4382f"), (0, -30, "#e58aa0"), (20, -16, "#7a559c"))), 4, 0))
        k_.walk(.2, 1.6, x=x, pace=.3)
    s.add(petals(800, 120, 1500, 44))
    s.cam((0, 0, 50, 1.34), (d, 0, 10, 1.1))
    return f
