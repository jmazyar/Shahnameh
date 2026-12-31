"""Bizhan and Manizheh."""
from cast import *
from sets import *
from stage import Film


DIM = [("#8d86a8", "#5d5580", "#3a3358"), ("#7f95b5", "#4d5f80", "#2e3d5a")]


def bizhan(x, y, **k):
    return Person(x, y, "#d9762b", "#2b4fa0", "diadem", None, **{"s": 1.12, "motif": "#f0d078", **k})


def manizheh(x, y, poor=False, **k):
    if poor:
        return Person(x, y, "#c4b294", None, "veil", female=True, **{"hatc": "#c8b79f", "motif": None, "sash": "#8a6f52", "s": 1.06, "step": 14, **k})
    return Person(x, y, "#a8396b", "#f0c25a", "veil", female=True, **{"hatc": "#d8762a", "motif": "#fbf0dc", "s": 1.08, "step": 14, **k})


def gorgin(x, y, **k):
    return Person(x, y, "#5d5580", None, "cap", "#4a3626", **{"hatc": "#2f7a56", "s": 1.1, **k})


def afrasiab(x, y, **k):
    return Person(x, y, "#1b3a3a", "#7c1f2c", "crown", "#1b1118", **{"s": 1.16, "front": (56, -80), "back": (-54, -70), **k})


def khosrow(x, y, **k):
    return Person(x, y, "#f0c25a", "#2b4fa0", "crown", "#241914", **{"s": 1.16, "front": (56, -80), "back": (-54, -70), **k})


def boar(x, y, s=1, flip=1, **k):
    c = "#5a4238"
    o = union([rib([(X, -50), (X + 2, -26), (X, 0)], [13, 9, 7]) for X in (-62, -40, 34, 56)] + [cr([(-88, -70), (-70, -112), (-10, -124), (50, -112), (84, -84), (60, -46), (-60, -40)], True), cr([(60, -108), (100, -96), (136, -66), (132, -52), (92, -50), (62, -62)], True)], c, 1.6)
    o += "".join(P(f"M{-66 + i * 14} {-108 - 10 * math.sin(i * .35):.0f}l-6 -18", "none", INK, 2.6) for i in range(10)) + C(98, -78, 3.6, "#f9d35c", INK, .8) + P("M118 -56C128 -62 130 -76 122 -86", "none", INK, 7) + P("M118 -56C128 -62 130 -76 122 -86", "none", "#fffaf0", 4) + P("M70 -106L66 -126L82 -108Z", c, INK, 1.4)
    return Beast(o, x, y, s, flip, **k)


def pit(x=800, top=560):
    """A cut through the ground: the pit from its side. Returns the ground with the hole."""
    d = cr([(x - 170, top - 10), (x + 170, top - 10), (x + 190, top + 140), (x + 240, top + 330), (x + 150, top + 400), (x - 150, top + 400), (x - 240, top + 330), (x - 190, top + 140)], True)
    o = rect(L, top, WIDE, 700, lg("#7fa58c", "#4a3626"), INK, 2) + "".join(lump(R.uniform(L, L + WIDE), R.uniform(top + 90, top + 420), 60, 30, R.choice(ROCK[:4])) for _ in range(60)) + P(d, lg("#33233f", "#130d1c"), INK, 3) + field(L, top + 12, x - 190, top + 60, 48, .8) + field(x + 190, top + 12, L + WIDE, top + 60, 48, .8)
    return Node(o, size=.9)


def boulder(s=1):
    return Node(P(cr([(-190, 30), (-170, -60), (-80, -110), (40, -116), (150, -80), (196, 0), (160, 50), (-130, 54)], True), lg("#b7a8d0", "#5d5580"), INK, 2.4) + "".join(P(cr([(X, Y), (X + 40, Y - 14), (X + 74, Y + 6)]), "none", "#3a3358", 2) for X, Y in ((-140, -30), (-60, -76), (20, -40), (70, -70), (-90, 12), (60, 16))), s=s, size=1.1)


def rides(x, y, **k):
    """Bizhan on horseback."""
    return Horse(x, y, **{"s": .8, "col": "#8a5a3c", "cloth": "#2b4fa0", "mane": "#3b2016", "robe": "#d9762b", "trousers": "#2b4fa0", "hat": "diadem", "motif": "#f0d078", **k})


def gorgin_rides(x, y, **k):
    return Horse(x, y, **{"s": .74, "col": "#2b2630", "cloth": "#5d5580", "mane": "#0f0c14", "robe": "#5d5580", "trousers": "#2f7a56", "hat": "cap", "beard": "#4a3626", "hatc": "#2f7a56", **k})


def armenian(x, y, n=0, **k):
    """One of the farmers who ask for help."""
    robe, hat, beard = [("#8a6a4a", "#b99762", "#8d8478"), ("#6b7a4a", "#7a3b22", "#5a3620"), ("#7a5a6a", "#4a3626", None)][n % 3]
    return Person(x, y, robe, None, "cap", beard, **{"hatc": hat, "motif": None, "sash": "#4a3626", "s": 1.02, **k})


def merchant(x, y, n=0, **k):
    """One of the seven heroes, dressed as merchants."""
    robe, coat, hat, beard = [("#2f7a56", "#d9b27a", "#1f6f78", "#241914"), ("#7a559c", "#c98f28", "#a8396b", "#4a3626"), ("#2b4fa0", "#b99762", "#d9762b", "#8d8478"), ("#8a2433", "#9dbc9a", "#2b4fa0", "#241914")][n % 4]
    return Person(x, y, robe, coat, "turban", beard, **{"hatc": hat, "s": 1.02, **k})


def trader(x, y, **k):
    """Rostam as a merchant."""
    return Person(x, y, "#7a3b22", "#d9b27a", "turban", "#7a3a1c", **{"s": 1.2, "hatc": "#c4382f", "skin": more.SK2, **k})


def captive(x, y, **k):
    """Bizhan in the pit."""
    return Person(x, y, "#b9a68a", None, "none", "#241914", **{"s": 1.08, "motif": None, "sash": "#7d6a52", **k})


def chalice(s=1.1, **k):
    return extra(P("M-16 -22H16Q14 2 3 6V18H12V22H-12V18H-3V6Q-14 2 -16 -22Z", GOLD, INK, 1.4), 0, 0, s, **k)


def ring_(s=2, **k):
    return Node(C(0, 0, 9, "none", GOLD, 5) + P("M0 -18l7 7l-7 7l-7 -7Z", "#35b0b8", INK, 1), s=s, size=2, **k)


def links(n=7):
    return "".join(P(f"M{i * 15} 0m-8 0a8 5 0 1 0 16 0a8 5 0 1 0 -16 0", "none", "#9fb0c2", 3.4) for i in range(n))


BREAD = P("M-20 0Q0 -18 20 0Q0 12 -20 0Z", "#d9a34a", INK, 1.4) + P("M-8 -5l4 6M2 -7l4 6", "none", "#8a5a3c", 1.4)
BIRD = P("M-40 0Q-44 -34 -6 -40Q34 -40 42 -10Q30 18 -20 16Z", "#c47a35", INK, 1.8) + P("M34 -8l26 -16M30 2l28 -4", "none", "#c47a35", 9) + P("M-20 -26q16 -10 34 -4", "none", "#f0c25a", 3)


def views(s, *v):
    """The camera, with the ground at the lower edge: (time, x, zoom, how much lower)."""
    s.cam(*[(t, x, 402 - 404 / z + (d[0] if d else 0), z) for t, x, z, *d in v])


def film():
    from khosrow_child import giv, giv_rides
    from twelve import piran
    from manuchehr import aim, later
    from kamus import line
    from shirin import tears
    from sudabeh import litter
    from seven_labours import calls
    f = Film("bizhan", "#1c2350")
    court = [*hall(560, a="#1f6f78", b="#d9762b"), rug(800, 620, 1000, 230)]
    turan = [*hall(560, a="#7c1f2c", b="#1b3a3a", bg="#e2cba0"), rug(800, 620, 1000, 230, "#1b3a3a", "#7c1f2c")]
    spring = [sky("day"), sun(1300, 170), drift(170, 1, 400, 12), far_hills(None, 430, .35, 15), meadow(640)]
    dark = [sky("night"), twinkle(), moonlight(300, 150), far_hills(more.NIGHT, 400, .35, 25)]
    hole = pit(800, 500)
    gate = Node(more.castle(1060, 700, 470, 430, "#7c1f2c", "#1b3a3a"), depth=.95, size=.95)

    # the farmers ask for help
    s = f.shot(0, 0, 1)
    s.add(*court, seat(1080, 742, "#1f6f78", s=1.18))
    ruler = s.add(khosrow(1080, 698, flip=-1, seated=True))
    folk = [s.add(armenian(x, 836 + d, n, seated=n < 2, front=(60, -110) if n < 2 else (30, -140), back=(50, -100))) for x, d, n in ((640, 0, 0), (470, 14, 1), (330, -10, 2))]
    folk[0].talk((.6, s.D - 1.2))
    folk[0].front.hold(.5, 84, -170, .5).shake(1.2, s.D - 1, 12, .7)
    folk[1].head.to(.5, .6, r=12)
    folk[2].front.hold(1, 18, -160, .6)
    tears(folk[2], 1, s.D)
    herd = Node(None, 700, 352, kids=[Node(None, glow=[300, "#f0d07866"]), boar(-70, 60, .8, -1), boar(70, 74, .8, -1), Node("".join(P(f"M{i * 13} 0q6 -30 2 -60l-6 -14l10 -4Z", "#f0c25a", "#c98f28", 1) for i in range(8)), -190, 80, wave=[7, .4, 1.1, 0, 1, 1], size=1), Node(cloud(-60, 110, 1.3)), Node(cloud(90, 118, 1, -1))])
    for i, p in enumerate(herd.kids[1:3]):
        p.hold.swing("r", 5, .5, i * .3)
    herd.at["o"] = 0
    s.add(herd.to(1.2, .9, o=1).swing("y", 6, 4))
    ruler.front.hold(2, 34, -146, .8).hold(s.D - 1.6, 100, -150, .6)
    ruler.head.to(2, .6, r=9).to(s.D - 1.6, .5, r=0)
    views(s, (0, -90, 1.2), (s.D, 40, 1.34))

    # young in years, old in mind
    s = f.shot(0, 1)
    s.add(*court, seat(1160, 742, "#1f6f78", s=1.18))
    a, b = s.at(1), s.at(2)
    ruler = s.add(khosrow(1160, 698, flip=-1, seated=True))
    s.add(extra(more.box(0, 0, 150, 70, "#7a3b22"), 960, 838, 1), extra(scenes.fruit(0, 0).replace("#d9762b", "#2b4fa0"), 960, 756, 1), Node(None, 960, 740, glow=[150, "#ffe9a0aa"]).swing("s", .1, 1.7))
    sit = [s.add(noble(x, 818, n, seated=True, s=1.02)) for x, n in ((250, 2), (400, 0))]
    dad = s.add(giv(560, 806, s=1.06))
    low = s.add(bizhan(730, 830, seated=True))
    hero = s.add(later(bizhan(730, 836, s=1.14), .55, .15))
    low.hide(.6, .1)
    hero.walk(.9, .9, x=800, pace=.4)
    hero.talk((a, b - .3))
    hero.front.hold(a - .2, 14, -140, .5).hold(a + 1.8, 96, -170, .5).hold(b, 40, -106, .6)
    hero.back.hold(a + 1.8, -60, -140, .5).hold(b, -30, -104, .6)
    dad.head.to(.8, .4, r=-6).to(a + 1, .5, r=9)
    dad.front.hold(1, 60, -190, .4).hold(a + 1, 24, -140, .7)
    for m in sit:
        m.head.to(.9 + m.seed % 3 * .2, .4, r=-9)
    ruler.nod(b - 1.4, 10)
    ruler.front.hold(b - .3, 100, -170, .5)
    ruler.talk((b, b + 1.4))
    bad = s.add(gorgin(-80, 840))
    bad.walk(b - .5, 2, x=580, pace=.45)
    bad.front.hold(b + 1.6, 90, -170, .4)
    hero.turn(b + 1.7, -1)
    views(s, (0, 40, 1.2), (a, 60, 1.4), (b, 40, 1.4), (s.D, 0, 1.24))

    # the wild boars
    s = f.shot(1, 0, 1)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 800, 12), far_hills([ROCK[4], ROCK[2]], 430, .35, 5), meadow(640, "#e8dfa0", "#c9b86c"))
    wheat = "".join(P(cr([(x, 0), (x + 4, -50), (x + d, -110)]), "none", "#c98f28", 3) + P(f"M{x + d} -110l-6 -22l8 -10l8 12Z", "#f0c25a", INK, .8) for x, d in ((i * 15, (i * 11) % 20 - 8) for i in range(22)))
    for i, x in enumerate((760, 1090, 1390)):
        s.add(Node(wheat, x, 760 - (i % 2) * 20, wave=[7, .4, 2.6, i * .3, 1, 1], size=1))
    b = 3.4
    s.add(trees(("cypress", 60, 770, 330), ("blossom", 200, 780, 340), depth=1))
    mate = s.add(gorgin_rides(250, 836))
    hero = s.add(rides(360, 850))
    pigs = [boar(900 + i * 200, 800 + (i % 2) * 40, 1.05, -1) for i in range(3)]
    s.add(*pigs)
    hero.front.hand.add(blade(165, 1.1))
    hero.front.hold(0, 60, -250, .1)
    for i, p in enumerate(pigs):
        t = .7 + i * 1.05
        p.hold.swing("r", 5, .45, i * .3, 0, t)
        p.to(0, t, LINEAR, x=p.at["x"] - 60)
        hero.gallop(t - .5 if i else .1, .6, x=500 + i * 190)
        hero.front.hold(t - .25, 60, -250, .2).hold(t + .08, 126, -130, .15, IN)
        s.add(flash(t + .2, .25))
        p.to(t + .22, .5, IN, r=-172, y=770).to(t + .9, .4, o=0)
    hero.front.hold(3.4, 60, -250, .4)
    mate.head.to(1, .5, r=-5).to(b, .5, r=13)
    mate.front.hold(b + .3, 40, -196, .6)
    hero.to(b + .6, .3, sx=-1)
    hero.front.hold(b + .8, 70, -262, .4).shake(b + 1.2, s.D, 10, .5)
    views(s, (0, 60, 1.12), (b, 20, 1.12), (b + 1.2, -200, 1.3), (s.D, -330, 1.6))

    # Gorgin sets a trap
    s = f.shot(1, 1)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills(None, 440, .35, 5), spring[4])
    s.add(trees(("cypress", 130, 750, 330), ("blossom", 1480, 760, 400)))
    hero = s.add(bizhan(560, 836))
    bad = s.add(gorgin(1000, 836, flip=-1, front=(18, -140)))
    hero.front.hold(.1, 20, -138, .3)
    hero.nod(.4, 10)
    bad.walk(.3, .9, x=850, pace=.4)
    bad.front.hold(.9, 74, -196, .5).hold(2.2, -70, -190, .5).hold(s.D - 1.5, 80, -150, .5)
    bad.talk((.6, s.D - .4))
    feast = Node(None, kids=[Node(cypress(-130, 84, 150) + blossom(110, 86, 170, seed=5), size=1.1), Node(clip("M-150 -300H150V96H-150Z", portrait("veil", None, True, "#d9762b").art), size=1.3, s=1.05)])
    s.add(thought(740, 345, feast, t=2, s=1.05))
    hero.head.to(2.6, .6, r=-9)
    hero.front.hold(s.D - 1.6, 20, -136, .6)
    views(s, (0, 0, 1.18), (s.D, -20, 1.36, -10))

    # the feast in the meadow
    s = f.shot(2, 0, 1)
    s.add(*spring)
    tent = Node(more.tent(1130, 760, 1.15, "#a8396b", "#f0c25a"), size=1)
    grove = trees(("blossom", 380, 780, 520), ("cypress", 1500, 750, 330))
    s.add(tent, grove, rug(1110, 776, 520, 84))
    a = s.D * .42
    maids = [s.add(lady(x, 836 + d, n, s=.98, flip=fl)) for x, d, n, fl in ((930, 14, 1, 1), (1350, 6, 2, -1), (1450, 20, 3, -1))]
    maids[1].front.hand.add(Node(more.lute(0, 0, 40, .8), 0, 0, size=1.2))
    for i, m in enumerate(maids):
        m.hold.swing("r", 3, 1.8, i * .3)
        m.swing("y", -7, .6, i * .3)
    princess = s.add(manizheh(1120, 822, flip=1))
    princess.front.hold(.2, 60, -200, .6).hold(a - .2, 30, -108, .4)
    princess.turn(a, -1)
    princess.front.hold(a + .8, 20, -146, .6)
    ride = s.add(rides(-260, 850))
    ride.step(0, 1.9, x=170, period=.7)
    ride.rider.to(2, .2, o=0)
    hero = s.add(later(bizhan(240, 836), 1.95))
    hero.walk(2.2, 1.6, x=470, pace=.5)
    hero.front.hold(a + 1.2, 80, -190, .5)
    for k in range(5):
        s.add(Node(flower(0, 0, 13, "#f3a9c0", "#c4382f", 5), 1040 - k * 10, 640, o=0, size=1.4).to(a + 1 + k * .3, .2, o=1).to(a + 1.2 + k * .3, 1.8, OUT, y=440 - k * 16, x=960 - k * 80, r=160).to(a + 2.9 + k * .3, .4, o=0))
    s.add(petals(600, 260, 1300, 40))
    views(s, (0, -120, 1.14), (a, 30, 1.2), (s.D, 0, 1.16))

    # three happy days
    s = f.shot(2, 1, 2.2)
    day = Node(None, 800, 250, depth=.2, kids=[Node(sunny(0, 0, 46), -520, 0, size=1), Node(None, -520, 0, glow=[190, "#fbe08a4d"]), Node(C(0, 0, 36, "#f6e7b0", GOLD, 2), 520, 0, size=1)])
    s.add(spring[0], day, *spring[3:], tent, grove, rug(800, 740, 820, 120))
    a = 1.6
    c = a + .1
    hero = s.add(bizhan(330, 836))
    princess = s.add(manizheh(1060, 836, flip=-1))
    hero.walk(0, .9, x=520, pace=.4)
    princess.walk(0, 1.3, x=780, pace=.42)
    princess.talk((.5, a - .1))
    princess.front.hold(.4, 86, -150, .5).hold(c + .3, 60, -90, .5)
    hero.front.hold(1.2, 14, -140, .5)
    hero.hide(c, .2)
    princess.hide(c, .2)
    two = [s.add(later(bizhan(560, 828, seated=True, front=(76, -90)), c)), s.add(later(manizheh(750, 830, seated=True, flip=-1, front=(76, -90)), c))]
    for i, p in enumerate(two):
        p.hold.swing("r", 3, 1.6, i * .5, c, s.D)
        p.head.to(c + 1, .5, r=(-6, 8)[i])
    s.add(later(extra(scenes.fruit(0, 0), 655, 850, 1), c))
    maids = [s.add(lady(x, 836 + d, n, s=1, flip=fl)) for x, d, n, fl in ((1010, 0, 1, -1), (1180, 10, 2, 1), (330, 0, 3, 1))]
    for i, m in enumerate(maids[:2]):
        m.back.hold(.1, -60, -214, .2)
        m.front.hold(.1, 66, -220, .2)
        m.swing("x", 26, 1.8, i * .5).swing("y", -8, .45, i * .2)
    maids[2].hide(0, .01)
    maids[2].front.hand.add(Node(more.lute(0, 0, 40, .8), size=1.2))
    maids[2].front.hold(.1, 30, -120, .1).shake(c, s.D, 12, .4)
    maids[2].to(c, .3, o=1)
    day.to(1, s.D - 1, LINEAR, r=900)
    n = s.D - c
    s.wash("#101f52", (0, 0), (c, 0), (c + n * .17, .35), (c + n * .34, 0), (c + n * .5, .35), (c + n * .67, 0), (s.D, .4))
    s.add(petals(700, 260, 1300, 36))
    views(s, (0, -110, 1.3), (c, -100, 1.24), (s.D, -40, 1.1))

    # the sleeping drug, and the way to Turan
    s = f.shot(2, 2.2, 3)
    s.add(*dark, meadow(640, "#7fa58c", "#4f7d6c"))
    s.add(rug(560, 740, 700, 110))
    a = .9
    chair = s.add(litter(1900, 800, .98, -1))
    hero = s.add(bizhan(420, 824, seated=True, front=(60, -100)))
    princess = s.add(manizheh(760, 826, seated=True, flip=-1, front=(70, -110)))
    cup, cup2 = chalice(), chalice(o=0)
    princess.front.hand.add(cup.to(a, .1, o=0))
    hero.front.hand.add(cup2.to(a, .1, o=1).to(a + 1.7, .2, o=0))
    princess.back.hold(.1, 76, -130, .3).hold(.8, -30, -80, .5)
    princess.front.hold(a - .7, 124, -110, .6).hold(a + .3, 50, -70, .6)
    hero.front.hold(a - .5, 112, -110, .5).hold(a + .4, 26, -146, .5).hold(a + 1.4, 60, -50, .5)
    hero.head.shut(a + 1.4)
    hero.lean(a + 1.4, -26, .9)
    hero.head.to(a + 1.4, .8, r=-14)
    c = a + 2.2
    chair.walk(.1, c - .4, x=560, pace=.5)
    hero.hide(c, .3)
    princess.hide(c + .1, .2)
    up = s.add(later(manizheh(770, 836, front=(90, -170)), c + .1))
    guide = s.add(later(noble(1000, 840, 0, s=1), c - .3))
    chair.to(c + .1, .4, sx=1)
    chair.walk(c + .6, s.D - c - .5, x=1350, pace=.6)
    up.walk(c + .7, s.D - c - .6, x=1160, pace=.45)
    guide.walk(c + .5, s.D - c - .4, x=1650, pace=.45)
    guide.front.hand.add(Node(P("M0 20V-60", "none", "#7a4a2a", 7), kids=[Node(flame([(0, 0), (3, -14), (-2, -30), (2, -46)], 10), 0, -58, wave=[4, .6, .7, 0, 1, 1], size=2), Node(None, 0, -80, glow=[150, "#f9b84c66"])], size=1.2))
    guide.front.hold(c - .2, 84, -150, .3)
    aim(guide.front, guide.front.hand.kids[0], c - .15, 0, .3)
    views(s, (0, -170, 1.36), (a + 1.6, -160, 1.3), (s.D, 150, 1.12))

    # he wakes
    s = f.shot(2, 3)
    s.add(*hall(560, a="#7c1f2c", b="#1b3a3a", bg="#e2cba0", night=True), turan[-1])
    s.add(candle(420, 680, 1.1), candle(1180, 680, 1.1))
    hero = bizhan(0, 0, s=1.1, front=(20, -112), back=(-20, -106))
    hero.head.shut(0, .8)
    s.add(lying(hero, 940, 812, -86).to(1, .5, BACK, r=-10, y=830))
    hero.head.to(1.6, .3, r=-10).to(2.1, .3, r=10)
    hero.front.hold(1.5, 60, -200, .4)
    hero.back.hold(1.5, -60, -190, .4)
    princess = s.add(manizheh(560, 830, front=(60, -140)))
    princess.front.hold(1.5, 80, -120, .6)
    views(s, (0, 0, 1.24), (s.D, 20, 1.46))

    # Afrasiab hears of it
    s = f.shot(3, 0, 1)
    s.add(*turan, seat(1040, 742, "#7c1f2c", s=1.18))
    ruler = s.add(afrasiab(1040, 698, flip=-1, seated=True))
    man = s.add(soldier(180, 836, 3, s=1.04))
    man.walk(0, 1.2, x=640, pace=.3)
    man.lean(1.3, 12, .4)
    man.front.hold(1.1, 90, -170, .4)
    man.talk((.9, 2.4))
    ruler.hold.swing("x", 2.4, .18, 0, 2, s.D)
    ruler.hold.swing("r", 1.6, .23, 0, 2, s.D)
    ruler.front.hold(1.9, 60, -216, .4)
    ruler.back.hold(2, -66, -200, .4)
    ruler.talk((2.4, s.D - .2))
    views(s, (0, -30, 1.2), (2, 60, 1.34), (s.D, 170, 1.7))

    # the door breaks
    s = f.shot(3, 1, 4)
    a = s.at(1)
    s.add(*hall(560, a="#7c1f2c", b="#1b3a3a", bg="#e2cba0", arch=None, windows=(1180,)), turan[-1])
    s.add(Node(P(archp(170, 720, 300, 470), GOLD, INK, 2.4) + P(archp(190, 720, 260, 446), "#17132a", INK, 1.6), size=1))
    band = [s.add(soldier(320 + i * 20, 760, i * 2, s=1, o=0)) for i in range(3)]
    door = Node(P(archp(-130, 0, 260, 446), "#8a5a3c", INK, 2) + "".join(P(f"M{x} -4V-330", "none", "#5a3620", 3) for x in (-78, -26, 26, 78)) + "".join(rect(-126, y, 252, 16, GOLD, INK, 1.2) for y in (-90, -250)), 320, 720, size=1)
    s.add(door)
    for t in (.4, 1.1):
        door.to(t, .08, x=332, r=2).to(t + .1, .25, x=320, r=0)
        s.add(Node(None, 330, 640, o=0, dust=dict(n=18, box=[-100, -200, 100, 60], vy=40, sway=40, life=.8, size=[3, 8], colors=["#c9a878aa"])).to(t, .05, o=1).to(t + .4, .3, o=0))
    t = 1.8
    door.to(t, .6, IN, r=62, y=760, x=300).to(t + 1, .5, o=0)
    for i, m in enumerate(band):
        m.to(t + .1, .1, o=1)
        m.front.hand.add(spear(200))
        m.walk(t + .3 + i * .15, 1.1, x=(700, 540, 390)[i], y=(826, 836, 822)[i], pace=.35)
        aim(m.front, m.front.hand.kids[0], t + .4 + i * .15, 60, .5)
    princess = s.add(manizheh(1250, 824, flip=-1, front=(18, -140)))
    princess.head.to(.5, .4, r=8)
    princess.walk(t, .6, x=1330, pace=.35)
    hero = s.add(bizhan(1060, 836, flip=-1, s=1.16))
    hero.walk(.5, .7, x=1010, pace=.35)
    hero.front.hold(t, 34, -30, .3).hold(a - .3, 92, -190, .35)
    hero.lean(t, 14, .3).lean(a - .4, 0, .3)
    hero.front.hand.add(later(blade(170, .6), a - .4))
    hero.back.hold(a - .2, -50, -150, .4)
    hero.talk((a, s.D - .4))
    hero.walk(a + .5, .5, x=930, pace=.3)
    views(s, (0, -190, 1.24), (t, -140, 1.16), (a, 40, 1.24), (s.D, 100, 1.36))

    # the pit
    s = f.shot(3, 4, 5)
    s.add(*dark, hole)
    c = s.D * .42
    prisoner = captive(800, 560, front=(10, -210), back=(-8, -206), o=0)
    s.add(prisoner)
    s.add(*[line((.2, x, 366, 800, 368), (c - .6, x, 366, 800, 650)).show(0, .02).hide(c - .4, .2) for x in (630, 970)])
    prisoner.at.update(y=560, o=1)
    prisoner.to(.2, c - .8, LINEAR, y=866).swing("r", 3, 1.9, 0, 0, c - .6)
    for x, fl in ((560, 1), (1040, -1)):
        g = s.add(soldier(x, 508, 0, s=.84, flip=fl, front=(70, -170), back=(56, -140)))
        g.front.shake(.2, c - .8, 10, .5)
        g.walk(c + .6, .7, x=x - fl * 130, pace=.3)
    prisoner.hide(c - .3, .15)
    low = s.add(later(captive(800, 868, seated=True, front=(60, -130), back=(-60, -130)), c - .35, .15))
    s.add(later(Node(links(), 866, 728, r=-24, size=1.3), c - .2), later(Node(links(), 734, 728, r=204, size=1.3), c - .2))
    low.head.to(c + .4, .7, r=-14).to(c + 2.4, .8, r=12)
    rock = boulder()
    rock.at.update(x=800, y=-330)
    t = c + 1.1
    s.add(Node(P("M0 0L-150 380L150 380L0 0Z", "#c9d8ff22", "none", 0), 800, 490, size=.6).to(t + .5, .3, o=0))
    s.add(rock.to(t, .9, IN, y=470))
    s.add(Node(None, 800, 510, o=0, dust=dict(n=50, box=[-240, -20, 240, 10], vy=-70, sway=36, life=1.4, size=[6, 20], colors=["#c9c3e677", "#8a6a4a88"])).to(t + .8, .1, o=1).to(t + 2, .8, o=0))
    s.cam((0, 0, -20, 1.08), (c, 0, 30, 1.2), (t, 0, -10, 1.06), (t + .9, 0, 0, 1.06), (t + 1.05, 0, 14, 1.06), (t + 1.2, 0, 0, 1.07), (s.D, 0, 60, 1.34))

    # Manizheh is driven out
    s = f.shot(3, 5, 6)
    s.add(sky("dusk"), far_hills(DIM, 420, .35, 31), meadow(650, "#cfc9a0", "#a39a70"), gate)
    ruler = s.add(afrasiab(1290, 806, flip=-1, s=1.12))
    ruler.front.hold(.2, 104, -190, .4).shake(.7, s.D, 9, .5)
    ruler.talk((.3, 2.4))
    g = s.add(soldier(1130, 822, 0, s=1.06, flip=-1))
    g.front.hold(.2, 90, -140, .4).hold(1, 40, -110, .5)
    maid = s.add(tears(manizheh(980, 836, True, flip=-1), .8, s.D))
    maid.lean(.2, 14, .3).lean(1.4, 5, .6)
    maid.walk(.2, .9, x=850, pace=.3).walk(1.4, s.D - 1.4, x=470, pace=.7)
    maid.front.hold(1, 18, -148, .5)
    maid.head.to(1, .6, r=13)
    views(s, (0, 170, 1.2), (s.D, -130, 1.3))

    # she begs for bread
    s = f.shot(3, 6)
    s.add(sky("dawn"), sun(300, 170), drift(170, 1, 900, 10), far_hills(None, 400, .35, 25))
    s.add(hole)
    s.add(Node(more.house(-220, 520, 250, 230) + more.house(130, 514, 220, 200), size=.95))
    givers = [s.add(noble(80, 528, 5, s=.84)), s.add(armenian(390, 526, 1, s=.84))]
    c = s.D * .56
    low = s.add(captive(800, 868, seated=True, front=(40, -120), back=(-50, -100)))
    maid = s.add(manizheh(250, 534, True, flip=-1, s=.92))
    rock = boulder()
    rock.at.update(x=800, y=470)
    s.add(rock)
    maid.front.hold(.1, 84, -130, .3).hold(1.1, 30, -120, .4)
    givers[0].front.hold(.5, 90, -130, .4).hold(1.3, 30, -108, .5)
    loaf = lambda t, x, y: s.add(Node(BREAD, x - 40, y, o=0, size=1.6).to(t, .15, o=1).to(t + .2, .4, x=x).to(t + .7, .2, o=0))
    loaf(.7, 200, 416)
    maid.walk(1.5, .8, x=530, pace=.4)
    maid.front.hold(2, 84, -130, .3).hold(2.9, 24, -124, .4)
    givers[1].front.hold(2.1, 90, -130, .4).hold(3, 30, -108, .5)
    loaf(2.4, 480, 416)
    maid.turn(3, 1)
    maid.to(3.2, .1, y=528)
    maid.walk(3.2, c + 1 - 3.2, x=1100, pace=.4, y=512)
    maid.turn(c + 1.1, -1)
    maid.lean(c + 1.3, 26, .5)
    maid.front.hold(c + 1.3, 100, -50, .5)
    s.add(Node(P("M0 0L-120 300L60 330L40 0Z", "#fff0b033", "none", 0), 940, 505, size=.6))
    s.add(Node(BREAD, 985, 486, o=0, size=1.6).to(c + 1.7, .15, o=1).to(c + 1.9, .9, IN, x=866, y=724, r=180).to(s.D - .9, .5, x=836, y=752))
    low.front.hold(c + 1.8, 62, -172, .6).hold(s.D - .9, 34, -110, .5)
    low.head.to(c + 1.4, .5, r=-14).to(s.D - .7, .5, r=6)
    s.cam((0, -330, -50, 1.4), (2.6, -200, -30, 1.36), (c + 1, 120, 10, 1.2), (s.D, 90, 60, 1.36))

    # the cup
    s = f.shot(4, 0)
    s.add(*court, seat(1080, 742, "#1f6f78", s=1.18))
    a = s.at(1)
    ruler = s.add(khosrow(1080, 698, flip=-1, seated=True))
    dad = s.add(giv(420, 832))
    dad.front.hold(.2, 22, -140, .4)
    bad = s.add(gorgin(200, 826, front=(16, -108), back=(10, -100)))
    bad.head.to(.3, .6, r=14)
    bad.hold.swing("x", 1.5, .2, 0, 0, s.D)
    grail = Node(P("M-70 -60H70Q62 20 14 34V66H46V80H-46V66H-14V34Q-62 20 -70 -60Z", GOLD, INK, 2.4) + vine(-60, -30, 60, -30, 12, "#c4382f", 40) + P("M-70 -60Q0 -36 70 -60Q0 -84 -70 -60Z", "#8fc3ea", INK, 1.8), 820, 752, size=1.5)
    s.add(grail)
    s.add(Node(None, 820, 650, glow=[330, "#bfe6ff99"], o=0).swing("s", .06, 1.6).to(1, .8, o=1))
    ball = [Node(C(0, 0, 118, lg("#33233f", "#130d1c"), GOLD, 6), size=1.2)]
    lands = [Node(clip("M-112 0a112 112 0 1 0 224 0a112 112 0 1 0 -224 0Z", art), size=1.2, o=0) for art in (rect(-120, -120, 240, 240, "#6d9bd6") + "".join(lump(-100 + i * 50, 60, 60, 90, ROCK[i % 5]) for i in range(5)) + rect(-120, 70, 240, 60, "#9dc08c"), rect(-120, -120, 240, 240, "#cfe2ee") + rect(-120, 10, 240, 120, "#5d7da3") + "".join(P(f"M{-100 + i * 44} {30 + i % 3 * 24}q16 -9 36 0", "none", "#eef5fb", 3) for i in range(5)))]
    lost = captive(0, 104, s=.72, seated=True, front=(50, -120), back=(-50, -120), o=0)
    c = min(4.6, a - 2.4)
    lands[0].to(1.6, .3, o=1).to(c - 1.4, .4, o=0)
    lands[1].to(c - 1.5, .4, o=1).to(c, .4, o=0)
    lost.to(c + .1, .5, o=1)
    small = Node(None, kids=[*ball, *lands, lost], x=820, y=360, s=.2, o=0)
    s.add(small.to(1.1, .3, o=1).to(1.1, 1, OUT, s=1.25).swing("y", 5, 3))
    ruler.front.hold(.7, 90, -120, .6).hold(a, 80, -200, .5)
    ruler.head.to(1.6, .5, r=-6)
    ruler.lean(c, 8, .5)
    dad.walk(c + .2, .8, x=560, pace=.4)
    dad.front.hold(c + .6, 80, -200, .5).hold(a + 1, 20, -150, .5)
    dad.back.hold(c + .7, -50, -190, .5).hold(a + 1, 30, -140, .5)
    ruler.talk((a, s.D - .4))
    dad.lean(s.D - 1.6, 12, .6)
    views(s, (0, 0, 1.12), (2, 40, 1.2, -20), (c, 40, 1.4, -60), (a, 40, 1.24), (s.D, 0, 1.36))

    # Manizheh asks the merchant
    s = f.shot(5, 0, 2)
    bazaar = [sky("gold"), sun(260, 170), drift(170, 1, 500, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 35), meadow(650, *SAND, step=96), Node(more.tent(1240, 760, 1.2, "#1f6f78", "#f0c25a"), size=1)]
    s.add(*bazaar)
    b = s.at(1) - .3
    a = b + 2.4
    s.add(camel(210, 820, 1, 1, "#c4382f"))
    s.add(rug(980, 786, 330, 60), extra(more.box(0, 0, 110, 60), 1050, 838, 1), extra(scenes.ewer(0, 0), 930, 844, 1))
    helper = s.add(merchant(1420, 836, 1, flip=-1))
    helper.nod(1.2)
    man.turn(.05, 1)
    man.turn(b + .5, -1)
    man.talk((.4, 2.2))
    man = s.add(trader(800, 836, flip=-1))
    maid = s.add(manizheh(-200, 836, True))
    maid.walk(b, 1.7, x=560, pace=.3)
    tears(maid, b + 1.4, s.D)
    maid.front.hold(b + 1.5, 80, -140, .5).hold(a, 70, -30, .5).hold(a + 1.6, 60, -224, .6)
    maid.back.hold(b + 1.6, 60, -120, .5).hold(a, -30, -100, .5)
    maid.talk((b + 1.5, s.D - .3))
    man.front.hold(.3, 80, -190, .5).hold(1.5, 90, -110, .5).hold(b + .8, 40, -150, .5).hold(a + .6, 20, -140, .7)
    man.head.to(b + .5, .4, r=-6).to(a + .8, .7, r=11)
    down = Node(None, 640, 392, s=.92, o=0, kids=[Node(None, glow=[270, "#c9d8ff66"]), Node(C(0, 0, 112, lg("#33233f", "#130d1c"), GOLD, 5), size=1.2), captive(0, 92, s=.62, seated=True, front=(50, -120), back=(-50, -120)), Node(P(cr([(-100, -50), (-84, -96), (-20, -120), (60, -110), (100, -60), (60, -44), (-50, -40)], True), lg("#b7a8d0", "#5d5580"), INK, 2), size=1.1)])
    s.add(down.to(b + 1.6, .6, o=1).swing("y", 5, 3))
    views(s, (0, -120, 1.16), (a, -110, 1.34), (s.D, -110, 1.42, -30))

    # the ring in the roast bird
    s = f.shot(5, 2, 3)
    s.add(*bazaar)
    s.add(camel(150, 820, 1, 1, "#c4382f"))
    man = s.add(trader(800, 836, flip=-1))
    maid = s.add(manizheh(470, 836, True, front=(20, -146)))
    c = 1.2
    s.add(extra(more.box(0, 0, 150, 90), 652, 842, 1))
    bird = Node(BIRD + P(cr([(-56, 8), (-20, 26), (40, 24), (60, 4), (40, 34), (-10, 40), (-50, 30)], True), "#f0dcb0", INK, 1.4), 652, 730, size=1.8)
    s.add(bird, Node(None, 652, 690, dust=dict(n=10, box=[-30, -10, 30, 0], vy=-34, sway=10, life=1.6, size=[4, 9], colors=["#ffffff66"])))
    gem = ring_(1.5, x=690, y=600)
    s.add(gem.to(c + .3, .8, IN, y=700, x=660).to(c + 1.1, .1, o=0))
    s.add(Node(None, 690, 600, glow=[90, "#bff4f8cc"]).swing("s", .15, .9).to(c + .3, .8, IN, y=700, x=660).to(c + 1.2, .4, o=0))
    man.front.hold(.05, 92, -196, .1).hold(c + .3, 112, -124, .8).hold(c + 1.8, 96, -120, .4)
    man.head.to(.5, .5, r=9)
    man.back.hold(c + 1, 20, -170, .5).hold(c + 1.9, 86, -104, .4)
    t = c + 2.2
    bird.to(t, .7, x=560, y=700).to(t + .9, .5, x=530, y=716)
    maid.front.hold(t - .4, 84, -110, .5).hold(t + .9, 56, -100, .5)
    maid.back.hold(t - .4, 70, -100, .5).hold(t + .9, 44, -96, .5)
    maid.nod(t + 1, 12, .4)
    man.front.hold(t + .8, 60, -170, .4)
    views(s, (0, -130, 1.6), (c + 1, -140, 1.84, -40), (t, -160, 1.6), (s.D, -190, 1.44))

    # he laughs in the pit
    s = f.shot(5, 3)
    s.add(*dark, hole)
    a, b = s.at(1) - 1.5, s.at(1)
    low = s.add(captive(800, 868, seated=True, front=(36, -120), back=(-40, -90)))
    bird = Node(BIRD, 866, 846, size=1.5)
    s.add(bird)
    gem = ring_(.95)
    gem.at["y"] = 6
    low.front.hand.add(Node(None, 0, 6, glow=[110, "#c8fbffbb"]).swing("s", .15, 1), gem)
    low.front.hold(.4, 50, -150, .6).hold(b, 70, -190, .5)
    low.head.to(.5, .4, r=8).to(1.1, .4, r=-12)
    low.head.talk((1.2, a + .2), (b, s.D - .3))
    low.hold.swing("y", 5, .32, 0, 1.2, a + .4)
    low.back.hold(1.2, -50, -150, .4).hold(b, -40, -100, .5)
    calls(s, 830, 700, 1.3, a, 1, -50)
    rock = boulder()
    rock.at.update(x=800, y=470)
    s.add(rock)
    s.add(Node(P("M0 0L-120 300L60 330L40 0Z", "#c9d8ff33", "none", 0), 940, 505, size=.6))
    maid = s.add(manizheh(1130, 510, True, flip=-1, s=.92))
    maid.head.to(1.3, .3, r=8)
    maid.front.hold(1.4, 60, -200, .4).hold(a, 80, -150, .4).hold(b + .5, 20, -146, .5)
    maid.lean(a - .2, 12, .4)
    maid.walk(a - .4, .5, x=1070, pace=.3)
    s.cam((0, 0, 170, 1.9), (1.2, 10, 160, 1.8), (a, 100, 60, 1.36), (s.D, 80, 70, 1.42))

    # wood and fire
    s = f.shot(6, 0, 1)
    c = s.D * .42
    s.add(*dark, hole)
    s.add(trees(("cypress", 1500, 520, 300), ("blossom", 1660, 530, 280), ("cypress", 200, 520, 280), depth=1))
    rock = boulder()
    rock.at.update(x=800, y=470)
    s.add(rock)
    logs = P("M-90 0L70 -30M-70 -30L90 0M-60 -46L60 -46M-20 -64L40 0", "none", INK, 18) + P("M-90 0L70 -30M-70 -30L90 0M-60 -46L60 -46M-20 -64L40 0", "none", "#8a5a3c", 13)
    s.add(Node(logs, 1230, 530, size=1))
    s.add(fire(1230, 520, 220, 230, 11, 6, 36, o=0).to(c, 1, o=1), Node(None, 1230, 430, glow=[480, "#f9a03c66"], o=0).to(c, 1, o=1).swing("s", .05, .7), sparks(1230, 420, 160, 340, 40, o=0).to(c + .5, .5, o=1))
    maid = s.add(manizheh(1560, 528, True, flip=-1, s=.96, front=(56, -110), back=(46, -100)))
    bundle = Node(P("M-50 0L50 -10M-46 -14L52 6M-40 10L46 -20", "none", INK, 11) + P("M-50 0L50 -10M-46 -14L52 6M-40 10L46 -20", "none", "#8a5a3c", 7), size=1.2)
    maid.front.hand.add(bundle.to(c - .6, .2, o=0))
    maid.walk(0, c - .8, x=1400, pace=.45)
    maid.lean(c - .8, 14, .3).lean(c + .5, 0, .5)
    maid.front.hold(c - .6, 96, -60, .3).hold(c + .7, 60, -224, .5)
    maid.back.hold(c + .7, -40, -200, .5)
    s.cam((0, 430, 0, 1.4), (c, 390, 10, 1.4), (s.D, 170, -10, 1.14))

    # the stone
    s = f.shot(6, 1, 3)
    s.add(*dark, hole)
    blaze = [fire(1330, 516, 200, 220, 10, 6, 36), Node(None, 1330, 430, glow=[460, "#f9a03c66"]).swing("s", .05, .7), sparks(1330, 420, 160, 340, 40)]
    s.add(*blaze)
    a = s.at(1)
    team = [s.add(merchant(x, 514 + d, i, s=.86, flip=fl, front=(84, -90), back=(76, -70))) for i, (x, d, fl) in enumerate(((560, 0, 1), (490, 8, 1), (420, 0, 1), (350, 10, 1), (1040, 0, -1), (1110, 8, -1), (1180, 0, -1)))]
    rock = boulder()
    rock.at.update(x=800, y=470)
    s.add(rock)
    for i, m in enumerate(team):
        m.lean(.3, -12, .4).lean(a - .5, 8, .5)
        m.hold.swing("x", 6, .5, i * .13, .5, a - .5)
        m.front.hold(a - .4, 30, -60, .4)
        m.walk(a - .2, .8, x=m.at["x"] - (70 if m.at["sx"] > 0 else -60), pace=.35)
    rock.swing("x", 2.5, .25, 0, .6, a - .5)
    hero = s.add(rostam(120, 518, s=1.04))
    hero.walk(a - .9, 1.2, x=560, pace=.36)
    hero.front.hold(a + .2, 60, -226, .4).hold(a + 1.2, 96, -70, .4)
    hero.back.hold(a + .2, -20, -226, .4).hold(a + 1.2, 60, -60, .4)
    hero.head.to(a + .2, .4, r=-10).to(a + 1.2, .3, r=0)
    hero.lean(a + 1.2, 20, .4).lean(a + 1.8, 0, .8)
    t = a + 1.8
    hero.front.hold(t, 90, -210, .8)
    hero.back.hold(t, 50, -220, .8)
    hero.hold.swing("x", 2, .15, 0, t, t + 1)
    rock.to(t, .9, y=280, r=-8).to(t + 1.2, .75, IN, x=1950, y=330, r=200)
    hero.front.hold(t + 1.2, 116, -150, .3)
    for i, m in enumerate(team):
        m.front.hold(t + 1.1 + i * .06, 60, -224, .4)
    s.cam((0, 0, 0, 1.1), (a, -60, -10, 1.14), (t, -40, -20, 1.16), (t + 1.2, 0, -40, 1.1), (min(t + 2, s.D - .1), 60, -30, 1.1), (s.D, 60, -30, 1.12))

    # out of the pit
    s = f.shot(6, 3)
    s.add(*dark, hole, *blaze)
    c = s.D * .38
    maid = s.add(manizheh(230, 512, True, s=.96))
    hero = s.add(rostam(586, 510, s=1.02, front=(108, -116), back=(86, -100)))
    rope = Node(P("M0 0V300", "none", "#3b2016", 8) + P("M0 0V300", "none", "#e6bf73", 5), 700, 392, size=1.1)
    s.add(rope.to(.1, c - .4, sy=.1).hide(c - .25, .1))
    hero.front.shake(.1, c - .3, 9, .5)
    hero.lean(.1, -6, .4).lean(c, 0, .3)
    low = s.add(captive(704, 860, front=(8, -200), back=(-6, -196)))
    low.to(.1, c - .4, y=600).to(c - .3, .45, x=620, y=512).hide(c + .15, .12)
    hero.walk(c - .3, .5, x=470, pace=.3)
    out = s.add(later(captive(612, 512, flip=-1, front=(60, -120), back=(40, -110)), c + .1, .12))
    s.add(Node(links(5), 520, 392, size=1.3, o=0).show(c + .15, .15).to(c + .75, .6, IN, y=540, r=50).hide(c + 1.2, .2))
    hero.front.hold(c + .25, 106, -120, .25).hold(c + .7, 80, -210, .25)
    hero.back.hold(c + .25, 90, -104, .25).hold(c + .7, -30, -170, .25)
    s.add(flash(c + .7, .35, "#ffe9a0"))
    out.front.hold(c + .8, 60, -224, .4)
    out.back.hold(c + .8, -50, -214, .4)
    hero.walk(c + 1.1, .7, x=330, pace=.3)
    maid.walk(c + .9, .9, x=480, pace=.3)
    maid.front.hold(c + 1.2, 80, -150, .4)
    s.cam((0, -60, 20, 1.3), (c, -160, 0, 1.3), (s.D, -230, -40, 1.44))

    # the night in the palace
    s = f.shot(7, 0, 3)
    s.add(*hall(560, a="#7c1f2c", b="#1b3a3a", bg="#e2cba0", night=True), turan[-1], seat(1200, 742, "#7c1f2c", s=1.18))
    a, b = s.at(1), s.at(2)
    s.wash("#0b1433", (0, .4), (a, .28), (s.D, .28))
    s.add(candle(980, 680, 1.1))
    for i, (x, fl) in enumerate(((620, -1), (800, -1))):
        g = s.add(soldier(x, 816, 0, s=1, flip=fl))
        g.front.hold(.3, 60, -200, .3)
        g.turn(1 + i * .2, 1)
        g.walk(1.2 + i * .2, 1.5, x=1950, pace=.24)
    ruler = s.add(afrasiab(1200, 698, flip=-1, seated=True))
    ruler.front.hold(1, 70, -190, .3)
    ruler.back.hold(1, -60, -180, .3)
    ruler.hide(b - .5, .12)
    run = s.add(later(afrasiab(1210, 830, flip=1, front=(70, -180), back=(-60, -180)), b - .5, .12))
    run.walk(b - .3, 1.3, x=1950, pace=.24)
    boys = [s.add(merchant(-300 - i * 120, 826, i, s=1)) for i in range(2)]
    young = s.add(captive(-160, 836, s=1.1))
    hero = s.add(rostam(-60, 838, s=1.2))
    torch = Node(P("M0 20V-60", "none", "#7a4a2a", 8), kids=[Node(flame([(0, 0), (3, -14), (-2, -30), (2, -46)], 11), 0, -58, wave=[4, .6, .7, 0, 1, 1], size=2), Node(None, 0, -80, glow=[280, "#f9b84c55"])], size=1.2)
    hero.back.hand.add(torch)
    hero.front.hand.add(blade(165, 1.15))
    for i, p in enumerate((hero, young, *boys)):
        p.walk(.2 + i * .1, 1.5, x=(620, 440, 280, 150)[i], pace=.3)
        if i:
            p.front.hand.add(blade(165, 1))
            p.front.hold(.3, 46, -230, .3)
    hero.front.hold(.3, 50, -240, .3)
    hero.back.hold(.3, -60, -200, .3)
    aim(hero.back, torch, .3, -8)
    hero.head.talk((a, b + .4))
    hero.lean(a, -6, .3)
    hero.walk(b + .3, 1, x=900, pace=.32)
    views(s, (0, -60, 1.12), (a, 0, 1.2), (s.D, 110, 1.16))

    # rich gifts
    s = f.shot(7, 3)
    s.add(*court, seat(1130, 742, "#1f6f78", s=1.18))
    b = s.at(1)
    ruler = s.add(khosrow(1130, 698, flip=-1, seated=True))
    dad = s.add(giv(1380, 826, flip=-1))
    dad.front.hold(1, 20, -140, .6)
    champ = s.add(rostam(290, 830, s=1.18))
    for i, (x, c1) in enumerate(((860, "#7a3b22"), (950, "#1f6f78"))):
        box_ = extra(more.box(0, 0, 130 - i * 20, 76, c1), x, 846 - i * 16, 1)
        s.add(box_)
    s.add(Node(None, 890, 760, glow=[190, "#ffe9a099"]).swing("s", .08, 1.8))
    hero = s.add(bizhan(680, 836, s=1.14))
    princess = s.add(manizheh(500, 836, True))
    ruler.front.hold(.6, 104, -120, .6).hold(3.4, 84, -196, .5).shake(4, 6, 8, .5).hold(b, 100, -150, .6)
    ruler.talk((.8, s.D - 1.6))
    hero.front.hold(.8, 80, -120, .5).hold(b - 1, 16, -140, .5)
    hero.nod(b - .8, 12)
    robe = Node(cloth("M-44 -10L-20 -26H20L44 -10L36 34H-36Z", "#c4382f", GOLD, 16), 860, 700, o=0, size=1.4)
    s.add(robe.to(1.4, .4, o=1).to(2, 1, x=770, y=690))
    robe.to(3.4, .9, x=610, y=700).to(4.6, .4, o=0)
    hero.turn(3.2, -1)
    princess.front.hold(3.8, 80, -120, .5)
    fine = s.add(later(Person(500, 836, "#c4382f", "#f0c25a", "veil", female=True, hatc="#294ea0", motif="#fbf0dc", s=1.08, step=14), 4.6, .4))
    princess.hide(4.8, .3)
    tiara = Node(crown(1, -46, .8), size=1.4)
    fine.head.add(later(tiara, 5, .3))
    fine.walk(b, .7, x=560, pace=.4)
    fine.front.hold(b + .5, 50, -124, .5)
    hero.front.hold(b + .5, 50, -124, .5)
    champ.front.hold(b, 20, -140, .6)
    s.add(petals(800, 200, 1500, 40))
    views(s, (0, 90, 1.16), (3.4, -40, 1.26), (b, -60, 1.3), (s.D, -100, 1.4))
    return f
