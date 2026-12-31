"""How Borzuy brought Kalila and Demna from India."""
from cast import *
from chess import envoy, raja, shah, wise
from sets import *
from stage import Film


def borzuy(x, y, **k):
    return Person(x, y, "#fbf6ea", "#2b4fa0", "turban", "#8d8478", **{"motif": GOLD, "s": 1.12, **k})


def hermit(x, y, **k):
    """The old wise man of India."""
    return Person(x, y, "#d9762b", "#7a559c", "turban", "#f7f3ea", **{"skin": "#c98f62", "s": 1.14, **k})


def plant(s=1, kind=0):
    """0: fresh and shining, 1: dry, 2: in flower."""
    c = ("#d9e88a", "#b08a4a", "#7fb04a")[kind]
    o = P(rib([(0, 0), (4, -40), (0, -84)], [6, 5, 2]), "#5f8a3a" if kind != 1 else "#8a6a3a", INK, 1.2)
    o += "".join(P(f"M{x} {y}q{d * 20} -18 {d * 38} -4q{-d * 12} 14 {-d * 38} 4Z", c, INK, 1.1) for x, y, d in ((0, -14, -1), (2, -30, 1), (3, -46, -1), (2, -60, 1), (1, -72, -1)))
    o += flower(0, -92, 15, ("#f0d078", "#c9a06f", "#f3a9c0")[kind], "#fff6c0", 6)
    return Node(o, s=s, size=1.6 * s, kids=[Node(None, 0, -56, glow=[90, "#fff6b0aa"]).swing("s", .12, 1.4)] if kind == 0 else [])


def jackal(x, y, c="#d9833f", s=1, flip=1, **k):
    o = union([rib([(-30, -20), (-60, -10), (-84, -26)], [10, 12, 0]), cr([(-34, -16), (-20, -44), (20, -46), (30, -14), (0, 0)], True), cr([(14, -40), (24, -66), (48, -62), (66, -48), (44, -38)], True), cr([(22, -62), (24, -84), (36, -64)], True)], c, 1.3) + "".join(P(rib([(X, -14), (X + 2, 4), (X + 1, 16)], [9, 6, 6], 6), c, INK, 1.2) for X in (-24, -12, 12, 24)) + C(42, -56, 2.6, "#111") + C(66, -49, 3, "#111")
    return Beast(o, x, y, s, flip, size=1.4 * s, **k)


def quill(**k):
    return extra(P("M0 8L-7 -56L4 -62L6 6Z", "#d9762b", INK, 1.2), 0, 0, 1, r=30, **k)


def desk(x, y, s=1.2):
    return Node(rect(-90, -46, 180, 14, "#7a3b22", INK, 1.6) + P("M-76 -32V6M76 -32V6", "none", INK, 10), x, y, s=s, size=1.4)


def mountain():
    return "".join(lump(x, y, 84, h, ROCK[i % 5]) for i, (x, y, h) in enumerate(((0, 60, 110), (-62, 70, 84), (64, 70, 90), (-110, 90, 60), (112, 90, 56), (-30, 100, 80), (36, 104, 76))))


def hoard(c="#7a3b22", w=150, h=74, coins=GOLD):
    """An open chest, heaped with coins."""
    o = "".join(C(-w / 2 + 14 + (i * 29) % (w - 28), -h - 2 - (i % 4) * 9 * (1 - abs((i * 29) % (w - 28) / (w - 28) - .5)), 9, coins if i % 5 else "#fbf6ea", INK, 1) for i in range(int(w / 5)))
    return o + rect(-w / 2, -h, w, h, c, INK, 1.8) + rect(-w / 2 + 7, 7 - h, w - 14, h - 14, "none", GOLD, 2.4) + vine(14 - w / 2, 6 - h / 2, w / 2 - 14, 6 - h / 2, h * .2, GOLD, 40, "#e6c36a")


def film():
    f = Film("kalila", "#2f5a3a")
    room = dict(a="#2b4fa0", b="#d9762b", bg="#f6e7cc")
    india = dict(a="#a8396b", b="#1f6f78", bg="#f6e7cc")
    hills = [ROCK[4], ROCK[0], ROCK[2]]

    # an old doctor who loved to learn
    s = f.shot(0, 0, 2)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#14504f", "#7c1f2c"), seat(1060, 742, "#2b4fa0", s=1.15))
    a = s.at(1)
    ruler = s.add(shah(1060, 698, flip=-1, seated=True))
    for x, n in ((1330, 0), (1440, 3)):
        s.add(noble(x, 806, n, flip=-1))
    hero = s.add(borzuy(180, 830, front=(60, -110), back=(48, -104)))
    book_ = Node(more.book(0, 0), 64, -116, s=.62, size=1.4)
    hero.hold.kids.insert(3, book_)
    hero.head.at["r"] = 10
    hero.walk(.3, a - 1.2, x=620, pace=.7)
    hero.head.to(a - .8, .5, r=-3)
    hero.talk((a, s.D - .3))
    hero.front.hold(a + 1, 92, -180, .6)
    ruler.head.to(a + .5, .6, r=8)
    mount = Node(mountain(), size=1.1)
    herb = plant(.7)
    herb.at.update(x=0, y=-34)
    s.add(thought(620, 310, mount, herb, t=a + 2.2, s=.95))
    s.cam((0, -120, 60, 1.24), (a, -20, 50, 1.2), (s.D, -40, 20, 1.2))

    # it makes the dead speak again
    s = f.shot(0, 2)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#14504f", "#7c1f2c"), seat(1120, 742, "#2b4fa0", s=1.2))
    a = s.at(1)
    ruler = s.add(shah(1120, 697, flip=-1, seated=True, s=1.18))
    hero = s.add(borzuy(560, 836, s=1.18))
    hero.talk((0, s.D - 1))
    hero.front.hold(.3, 90, -170, .5).hold(a, 70, -120, .6)
    sick = Person(0, 0, "#f7f3ea", None, "none", "#4a3626", s=.62)
    sick.head.shut(0, 2.6)
    bed_ = lying(sick, 60, 70, -88)
    bed_.to(2.6, 1, r=-20)
    sick.talk((3.4, a + .6))
    sick.front.hold(3, 60, -170, .7)
    herb = plant(.7)
    herb.at.update(x=110, y=20)
    herb.to(.8, 1, x=40, y=30).to(2.4, .5, o=0)
    s.add(thought(780, 320, bed_, herb, t=.3, s=1.05).to(a, .8, o=0))
    hero.lean(a, 16, .7)
    ruler.head.swing("r", 6, 1.4, 0, 1, a)
    ruler.front.hold(a + 1, 96, -130, .7)
    ruler.head.to(a + 1, .4, r=10).to(a + 1.6, .4, r=0)
    s.cam((0, 0, 30, 1.2), (s.D, 20, 50, 1.34))

    # with rich gifts for the Raja
    s = f.shot(1, 0, 1)
    s.add(sky("dawn"), sun(300, 180), drift(170, 1, 700, 12), far_hills([ROCK[1], ROCK[3]], 440, .3, 5))
    s.add(Node(more.castle(1060, 690, 420, 390, more.PR, more.TE), depth=.85, size=.9), meadow(660, *SAND, step=96))
    host = s.add(raja(1330, 830, flip=-1))
    lead = camel(-60, 836, 1.05, 1, "#c98f28", load=False)
    lead.hold.add(borzuy(-10, -200, s=.86, seated=True, front=(44, -90)))
    train = [lead, camel(-420, 826, 1, 1, "#c4382f"), camel(-760, 836, 1, 1, "#2f7a56")]
    s.add(*train)
    for i, c in enumerate(train):
        c.walk(0, s.D - .6, x=960 - i * 340)
    host.front.hold(s.D * .6, 90, -150, .6)
    s.cam((0, -60, 50, 1.14), (s.D, 110, 50, 1.2))

    # over all the mountains
    s = f.shot(1, 1, 2)
    s.add(sky("day"), drift(170, 1, 300, 12), drift(300, .8, 1000, 10, -1), ridge([(-240, 420), (200, 330), (560, 220), (900, 320), (1300, 180), (1860, 300)], .4, 560, 118, hills, 6))
    s.add(ridge([(-240, 800), (200, 760), (560, 660), (900, 560), (1250, 440), (1860, 330)], .85, 500, 120, None, 6))
    for i, (kind, x, y) in enumerate(((0, 520, 712), (2, 860, 590), (1, 1180, 500))):
        herb = plant(.9, kind)
        herb.at.update(x=x, y=y)
        s.add(herb.to(s.D * (.3 + i * .26), .4, s=0))
    crew = [borzuy(150, 800, s=.92)] + [envoy(30 - i * 110, 830 + i * 10, i, s=.88) for i in range(2)]
    for i, p in enumerate(crew):
        s.add(p)
        p.walk(0, s.D * .5, x=(760, 620, 470)[i], y=(650, 700, 745)[i], pace=.5)
        p.walk(s.D * .5, s.D * .5, x=(1230, 1090, 950)[i], y=(470, 520, 565)[i], pace=.5)
        p.lean(.2, 9, .5)
    for i in range(3):
        crew[0].front.hold(s.D * (.22 + i * .26), 70, -50, .3).hold(s.D * (.36 + i * .26), 40, -120, .4)
    s.cam((0, -240, 130, 1.35), (s.D, 190, -100, 1.35))

    # not one came back to life
    s = f.shot(1, 2, 4)
    s.add(sky("dusk"), far_hills(hills, 420, .35, 15), meadow(620, "#c9cf9c", "#8fa870"), trees(("cypress", 120, 740, 380), ("cypress", 1480, 740, 380)))
    a = s.at(1)
    dead = []
    for i, (x, y) in enumerate(((560, 680), (900, 696), (720, 766), (1110, 780))):
        p = Person(0, 0, ("#8a7a5a", "#7a559c", "#d9c3b0", "#5d8a78")[i], None, ("none", "veil", "cap", "turban")[i], (None, None, "#f7f3ea", "#4a3626")[i], female=i == 1, s=.86, skin="#c9a183", front=(20, -112), back=(-20, -106))
        p.head.shut(0)
        q = Node(None, x + 120, y, kids=[Node(P(cr([(-250, 14), (-240, -34), (0, -42), (30, -34), (34, 14)], True), "#f3e2c2", INK, 1.6), size=1), lying(p, 0, 0, -89)])
        dead.append(s.add(q))
    hero = s.add(borzuy(1360, 820, seated=True, flip=-1, front=(80, -60)))
    for i, kind in enumerate((0, 1, 2)):
        herb = plant(.6, kind)
        herb.at.update(o=0, r=150)
        t = .4 + i * a / 3
        hero.front.hand.add(herb.to(t, .2, o=1).to(t + a / 3 - .35, .2, o=0))
        hero.front.hold(t, 60, -110, .3).hold(t + .5, 100, -40, .4).shake(t + .9, t + a / 3 - .3, 14, .5)
    hero.lean(.3, 10, .5)
    hero.lean(a, 0, .5)
    hero.head.to(a, .5, r=4).swing("r", 9, .9, 0, a + .3, s.D)
    hero.front.hold(a, 70, -80, .5)
    hero.back.hold(a, -60, -80, .5)
    s.cam((0, 180, 60, 1.3), (s.D, 90, 50, 1.2))

    # tired and ashamed
    s = f.shot(1, 4)
    s.add(sky("night"), twinkle(30), moonlight(300, 190), ridge([(-240, 500), (200, 420), (560, 480), (900, 360), (1300, 300), (1860, 380)], .5, 500, 118, more.NIGHT, 6), meadow(660, "#7fa58c", "#4f7d6c"))
    a = s.at(1)
    s.add(Node(lump(0, 0, 210, 74, ROCK[4]), 700, 830, size=1.2))
    hero = s.add(borzuy(700, 800, seated=True, s=1.2, front=(40, -60), back=(-40, -60)))
    for i in range(3):
        herb = plant(.7, 1)
        herb.at.update(x=850 + i * 50, y=838, r=70 + i * 24)
        s.add(herb)
    hero.head.to(.3, .8, r=14)
    hero.front.hold(1, 18, -146, .8)
    hero.head.swing("r", 5, 1.4, 0, 1.6, a)
    s.add(thought(1080, 280, portrait("crown", "#8d8478", s=1.1), t=a, s=.95))
    hero.head.to(a + .6, .6, r=2)
    s.cam((0, 0, 60, 1.2), (s.D, 80, 40, 1.34))

    # is there anyone wiser?
    s = f.shot(2, 0, 3)
    s.add(*hall(560, **india))
    s.add(rug(800, 650, 1100, 200, "#8a2433", "#1f6f78"))
    a, b = s.at(1), s.at(2)
    hero = s.add(borzuy(440, 830))
    docs = [s.add(envoy(x, y, n, flip=-1, front=(24, -110))) for x, y, n in ((800, 830, 0), (950, 806, 2), (1100, 830, 3))]
    hero.talk((.2, b - .3))
    hero.front.hold(.3, 92, -160, .5).hold(b, 40, -106, .5)
    for i, p in enumerate(docs):
        p.head.swing("r", 7, .8, i * .3, 1, b)
    docs[1].talk((b, s.D - .3))
    docs[0].front.hold(b + .1, -70, -170, .5)
    docs[1].front.hold(b, 60, -150, .4)
    s.add(thought(1240, 270, portrait("turban", "#f7f3ea", s=1.1), t=b + .2, s=.9))
    s.cam((0, -60, 50, 1.24), (s.D, 50, 40, 1.2))

    # the plant is wisdom
    s = f.shot(2, 3)
    s.add(sky("gold"), sun(300, 170), drift(170, 1, 700, 10), far_hills(hills, 440, .35, 25), meadow(640))
    s.add(trees(("blossom", 1340, 780, 500), ("cypress", 130, 750, 340)), rug(800, 740, 900, 120, "#7c1f2c", "#2f5a3a"))
    b = [s.at(i) for i in range(7)]
    hero = s.add(borzuy(500, 830, seated=True, s=1.22))
    old = s.add(hermit(1090, 830, seated=True, s=1.22, flip=-1, front=(20, -70), back=(-30, -60)))
    hero.talk((.2, b[1]))
    hero.front.hold(.2, 80, -140, .5).hold(b[1], 50, -76, .6)
    hero.back.hold(.4, -60, -120, .5).hold(b[1], -40, -66, .6)
    old.nod(1, 9, .4)
    old.head.to(b[1], .5, r=-7).to(b[2], .5, r=0)
    old.talk((b[2], s.D - .4))
    old.front.hold(b[2], 80, -130, .6)
    herbs = plant(1.15)
    herbs.at.update(x=84, y=60)
    hill = Node(mountain(), size=1.1, kids=[Node(more.book(0, 0), 0, -70, s=.6, size=1.2)])
    blind = Node(None, kids=[portrait("none", "#4a3626", s=.9, x=-96), portrait("cap", None, s=.9), portrait("turban", "#8d8478", s=.9, x=96)])
    for k, (cap, beard, x) in enumerate((("none", "#4a3626", -96), ("cap", None, 0), ("turban", "#8d8478", 96))):
        blind.add(Node(P("M-10 0Q-4 4 2 0M8 0Q13 4 18 0", "none", INK, 2.4), x, 28, s=.9, size=2))
    key = Node(more.box(0, 60, 170, 90, "#7a3b22"), size=1.4, kids=[Node(more.book(0, 0), 0, -66, s=1.1, size=1.4), Node(None, 0, -66, glow=[150, "#fff0b0aa"])])
    talker = Node(None, kids=[portrait("turban", "#8d8478", s=1.1, x=-60), herbs])
    for i, picture in enumerate((talker, hill, blind, key)):
        t = b[3 + i]
        old.front.hold(t, (96, 70, 96, 80)[i], (-150, -190, -130, -170)[i], .5)
        out = b[4 + i] - .1 if i < 3 else s.D + 5
        s.add(thought(800, 300, picture, t=t, s=1.05).to(out, .5, o=0) if i < 3 else thought(800, 300, picture, t=t, s=1.15))
    hero.head.to(b[3], .6, r=-8)
    hero.back.hold(b[6] + .6, 44, -120, .5)
    hero.front.hold(b[6] + .6, 60, -124, .5)
    s.cam((0, 0, 50, 1.12), (b[3], 0, 30, 1.14), (s.D, 0, 30, 1.26))

    # Raja, give me the book
    s = f.shot(3, 0, 4)
    s.add(*hall(560, **india))
    s.add(rug(800, 620, 1000, 230, "#8a2433", "#1f6f78"), seat(1040, 742, "#1f6f78", s=1.18))
    a, b, c = (s.at(i) for i in range(1, 4))
    host = s.add(raja(1040, 698, seated=True, flip=-1, s=1.18))
    guard = [s.add(envoy(x, 806, n, flip=-1, s=1.06)) for x, n in ((1320, 1), (1440, 2))]
    hero = s.add(borzuy(-60, 830))
    hero.walk(0, 1.5, x=640, pace=.3)
    hero.lean(1.6, 14, .4).lean(2.6, 0, .5)
    hero.talk((1.6, a - .2))
    hero.front.hold(1.6, 84, -140, .4).hold(a, 40, -106, .6)
    host.head.swing("r", 8, .8, 0, a, b)
    host.back.hold(a, 18, -146, .5).hold(c - .3, -54, -70, .5)
    host.talk((b, s.D - .3))
    host.front.hold(b, 80, -170, .5).hold(c, 90, -110, .5)
    for i, p in enumerate(guard):
        p.head.to(a + .4 + i * .2, .5, r=8)
    chest = extra(more.box(0, 0, 150, 84, "#7a3b22"), 830, 836, 1)
    s.add(chest, Node(more.book(0, 0), 830, 730, s=.4, o=0, size=1.4).to(c, .2, o=1).to(c, .8, s=.9, y=700).to(c + 1, .8, x=720, y=726))
    hero.front.hold(c + 1.2, 74, -116, .5)
    s.cam((0, -60, 50, 1.18), (a, 20, 50, 1.26), (s.D, 40, 50, 1.36))

    # by day he reads, at night he writes
    s = f.shot(3, 4, 5)
    s.add(*hall(560, **india))
    s.add(rug(800, 620, 1200, 230, "#8a2433", "#1f6f78"), seat(330, 742, "#1f6f78", s=1.1))
    s.add(raja(330, 700, seated=True, s=1.1, front=(20, -140)))
    reader = s.add(borzuy(600, 830, seated=True, flip=-1, s=1.18, front=(64, -70), back=(44, -56)))
    reader.hold.kids.insert(3, Node(more.book(0, 0), 56, -76, s=.8, size=1.5))
    reader.head.at["r"] = 10
    n = s.D / 2
    dark = Node(rect(L, T, WIDE, HIGH, "#0d1a47"), o=0, size=.3)
    s.add(dark)
    s.add(desk(1230, 832), candle(1330, 780, .7))
    writer = s.add(borzuy(1080, 830, seated=True, s=1.18, front=(100, -84), o=0))
    writer.head.at["r"] = 10
    writer.front.hand.add(quill())
    writer.front.shake(0, s.D, 8, .4)
    for k in range(2):
        t = k * n
        reader.show(t + .01, .3) if k else None
        writer.hide(t, .3) if k else None
        reader.talk((t + .3, t + n * .45))
        reader.hide(t + n * .5, .3)
        writer.show(t + n * .5, .3)
        dark.to(t, .4, o=0).to(t + n * .45, .5, o=.6)
        s.add(Node(more.scroll(0, 0), 1230, 740, s=.5, o=0, size=1).to(t + n * .72, .2, o=1).to(t + n * .72, n * .28, IN, x=1560, y=330, r=30))
    s.cam((0, -140, 60, 1.16), (n * .5, 100, 60, 1.16), (n, -60, 60, 1.16), (n * 1.5, 130, 60, 1.2), (s.D, 140, 60, 1.24))

    # the sea of knowledge
    s = f.shot(3, 5)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#14504f", "#7c1f2c"), seat(800, 742, "#2b4fa0", s=1.2))
    ruler = s.add(shah(800, 697, seated=True, s=1.18))
    pile = [s.add(Node(more.scroll(0, 0), -80, 300 + i * 40, r=-20, s=.72, size=1).to(.2 + i * .45, .9, OUT, x=560 + (i % 3) * 46, y=800 - (i // 3) * 44, r=80 + i * 7)) for i in range(6)]
    ruler.front.hand.add(extra(more.scroll(0, 0), 4, 16, .8))
    ruler.front.hold(.3, 74, -140, .5)
    ruler.talk((s.D * .45, s.D - .3))
    ruler.back.hold(s.D * .45, -84, -150, .6)
    man = s.add(wise(1130, 830, flip=-1))
    man.front.hold(1, 50, -140, .6)
    waves = Node(None, kids=[Node(P(cr([(-150 + i * 30, 14 * (i % 2)) for i in range(11)] + [(150, 100), (-150, 100)], True), c_, "#eef5fb", 2.4), 0, y, size=1.1).swing("x", 10, 2.4 + k * .5, k * .3) for k, (y, c_) in enumerate(((0, "#6f9cc4"), (34, "#33608f")))] + [Node(more.book(0, 0), 0, -22, s=.8, size=1.3).swing("y", 7, 2.1).swing("r", 5, 2.7)])
    s.add(thought(800, 250, waves, t=s.D * .45, s=1))
    s.cam((0, -60, 50, 1.16), (s.D, 0, 30, 1.22))

    # only one robe
    s = f.shot(4, 0, 2)
    s.add(*hall(560, arch=None, a="#2b4fa0", b="#d9762b", bg="#f6e7cc"))
    a = s.at(1)
    for x, y, c in ((720, 690, "#7a3b22"), (900, 680, "#1f6f78"), (1080, 690, "#c4382f"), (1260, 680, "#7a3b22")):
        s.add(Node(hoard(c), x, y + 70, size=1.1))
    s.add(Node(crown(0, 0, 1.7), 900, 640, size=1.6), extra(scenes.ewer(0, 0, c="#d9a93a"), 1170, 760, 1.3), extra(scenes.ewer(0, 0, c="#d9a93a"), 640, 770, 1.3))
    s.add(Node(None, 960, 650, dust=dict(n=24, box=[-380, -90, 380, 90], life=1.6, size=[1.5, 3.5], colors=["#fff6c0", "#ffffff"])))
    ruler = s.add(shah(420, 826, s=1.16, front=(40, -104)))
    ruler.talk((.4, a - .3))
    ruler.front.hold(.4, 96, -160, .5)
    robe_ = Node(cloth(cr([(-30, -80), (30, -80), (66, -40), (54, -14), (34, -30), (44, 90), (-44, 90), (-34, -30), (-54, -14), (-66, -40)], True), "#a8396b", GOLD, 16) + P("M0 -78V88", "none", GOLD, 5), 1360, 700, size=1.4)
    s.add(Node(P("M0 0V-250M-70 -210H70", "none", INK, 7) + P("M0 0V-250M-70 -210H70", "none", "#7a4a2a", 4), 1360, 826, size=1))
    hero = s.add(borzuy(560, 836))
    hero.walk(.8, a - .8, x=1200)
    hero.head.swing("r", 6, 1.3, 0, 1, a - .2)
    s.add(robe_)
    robe_.to(a + .5, .8, x=1262, y=730)
    hero.front.hold(a + .1, 90, -130, .4).hold(a + .6, 50, -120, .7)
    hero.turn(a + 1.5, -1)
    robe_.to(a + 1.5, .3, x=1140)
    s.cam((0, -90, 50, 1.16), (s.D, 160, 60, 1.26))

    # a chapter about Borzuy
    s = f.shot(4, 2, 5)
    s.add(*hall(560, arch=(800, 380, 440), night=True, **room))
    s.add(rug(800, 640, 1000, 220, "#14504f", "#7c1f2c"), candle(960, 700, 1))
    a, b = s.at(1), s.at(2)
    ruler = s.add(shah(480, 806, seated=True, s=1.14))
    hero = s.add(borzuy(700, 826, s=1.14))
    hero.talk((0, b - .3))
    hero.front.hold(a, 92, -170, .5)
    hero.turn(.5, -1)
    hero.turn(a - .1, 1)
    man = s.add(wise(1080, 836, seated=True, s=1.2, flip=-1, front=(90, -84)))
    s.add(desk(950, 838))
    s.add(Node(more.book(0, 0), 940, 772, s=.8, size=1.5))
    man.front.hand.add(quill())
    man.nod(a + 1, 10, .4)
    man.front.shake(b - 1, s.D, 9, .4)
    man.head.to(b - 1, .5, r=9)
    s.add(thought(990, 250, portrait("turban", "#8d8478", s=1.1), t=b - 1.6, s=.9))
    s.cam((0, -40, 50, 1.2), (s.D, 70, 60, 1.36))

    # full of tales about animals
    s = f.shot(4, 5)
    s.add(sky("day"), sun(1240, 180), drift(170, 1, 300, 10), far_hills(hills, 440, .35, 45), meadow(640))
    s.add(trees(("blossom", 230, 770, 440), ("cypress", 1450, 750, 340)))
    s.add(Node(None, 800, 700, glow=[460, "#fff0b0aa"]), Node(more.book(0, 0), 800, 800, s=.6, size=4).to(0, .9, OUT, s=3.1))
    zoo = [(jackal(800, 740, s=1.3, flip=-1, o=0), 560, 690), (jackal(800, 740, "#c9a27a", s=1.3, o=0), 1010, 690), (lion(800, 740, .8, 1, o=0), 270, 830), (elephant(800, 740, .66, -1, o=0), 1330, 836)]
    for i, (p, x, y) in enumerate(zoo):
        s.add(p)
        p.to(.7 + i * .5, .15, o=1).to(.7 + i * .5, 1, OUT, x=x, y=y)
        if i != 2:
            p.hold.swing("r", 4, .9, i * .2)
    birds = [Eagle(800, 700, .4, (-1) ** i, .6, i, o=0) for i in range(2)]
    for i, p in enumerate(birds):
        s.add(p.to(1.4 + i * .4, .15, o=1).to(1.4 + i * .4, 2, OUT, x=(480, 1120)[i], y=330 + i * 40))
    s.cam((0, 0, 60, 1.24), (s.D, 0, 40, 1.12))
    return f
