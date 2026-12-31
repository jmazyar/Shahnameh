"""Rostam's seven labours."""
from cast import *
from sets import *
from stage import Film
from hushang import smoke
from kamus import line, noose, whirl
from manuchehr import aim, later
from shirin import tears

RED = "#c4382f"
DARK = [("#8d86a8", "#5d5580", "#3a3358"), ("#7f95b5", "#4d5f80", "#2e3d5a"), ("#a98aa8", "#6a4a6a", "#432c46")]


def lute(x=0, y=0, r=-60, s=.8):
    return extra(more.lute(0, 0, 0, 1), x, y, s, r=r)


def chalice(s=1, **k):
    return extra(P("M-16 -22H16Q14 2 3 6V18H12V22H-12V18H-3V6Q-14 2 -16 -22Z", GOLD, INK, 1.4), 0, 0, s, **k)


def olad(x, y, **k):
    return Person(x, y, "#b08a5a", None, "cap", None, **{"s": 1.06, "motif": None, "sash": "#7a559c", "hatc": RED, **k})


def olad_rides(x, y, **k):
    return Horse(x, y, **{"s": .74, "col": "#e9e2d6", "cloth": "#7a559c", "mane": "#b9ada0", "robe": "#b08a5a", "trousers": "#7a559c", "motif": None, "hat": "cap", "hatc": RED, **k})


def kavus_rides(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#e9e2d6", "cloth": RED, "mane": "#b9ada0", "robe": "#8a2433", "trousers": "#c98f28", "hat": "crown", "beard": "#8d8478", **k})


def small_div(x, y, n=0, **k):
    skin, dark, mane, face_, skirt = [("#8a6a5a", "#4a3020", "#3b2016", "#2a1a12", "#2f7a56"), ("#6f8a7a", "#2f4a40", "#23302b", "#1a2420", "#8a2433"), ("#8d86a8", "#4a3a6a", "#2a2140", "#1d1830", "#c98f28")][n % 3]
    return Div(x, y, **{"s": .55, "skin": skin, "dark": dark, "mane": mane, "face_": face_, "skirt": skirt, **k})


def asleep(div, t, face_):
    """A demon closes his eyes."""
    div.head.add(later(Node("".join(C(X, -10, 16, face_) + P(f"M{X - 13} -6q13 11 26 0", "none", "#c9b98a", 3) for X in (-22, 26)), size=1), t))


def chain(n=14, s=1, **k):
    return Node("".join(P(f"M{i * 16} {12 * math.sin(i * .7):.0f}m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", "#8793a3", 4) for i in range(n)), s=s, size=1.2, **k)


def spark(s, t, x, y):
    s.add(Node(None, x, y, o=0, dust=dict(n=16, box=[-6, -6, 6, 6], vy=-30, sway=50, life=.5, size=[2, 4], colors=["#fff6c0", "#f9d35c"])).to(t, .05, o=1).to(t + .22, .2, o=0))


def calls(s, x, y, t0, t1, flip=1, r=0):
    """Rings of sound from a mouth."""
    for i in range(3):
        n = Node(P(f"M{34 + i * 26} {-20 - i * 13}Q{52 + i * 32} 0 {34 + i * 26} {20 + i * 13}", "none", "#fff6da", 5), x, y, sx=flip, r=r * flip, o=0, size=1)
        t = t0
        while t < t1 - .2:
            n.to(t + i * .13, .12, o=.95).to(t + .5 + i * .06, .2, o=0)
            t += .85
        s.add(n)


def views(s, *v):
    """The camera, with the ground at the lower edge: (time, x, zoom, how much lower)."""
    s.cam(*[(t, x, 402 - 404 / z + (d[0] if d else 0), z) for t, x, z, *d in v])


def film():
    f = Film("seven-labours", "#1f3f3a")
    court = [*hall(560, a="#1f6f78", b="#d9762b"), rug()]
    night = [sky("night"), twinkle(), moonlight(1200, 180), far_hills(more.NIGHT, 440, .35, 28), meadow(640, "#6f9a88", "#4a7468")]
    green = [far_hills([ROCK[4], ROCK[2]], 420, .35, 8), meadow(655, "#cfe6a8", "#8fb87a")]
    bright = [far_hills(None, 430, .35, 68), meadow(650)]
    inside = cave()

    # the proud king
    s = f.shot(0, 0, 2)
    s.add(*court, seat(980, 742, "#1f6f78", s=1.1))
    a = s.at(1)
    men = [s.add(noble(x, 812 + d, n, s=1.02)) for x, d, n in ((360, 0, 0), (500, 20, 3))]
    kavus = s.add(king(980, 700, seated=True, s=1.12, flip=-1, front=(56, -90), back=(-54, -70)))
    kavus.front.hand.add(chalice(1.1))
    kavus.head.talk((.8, a + .2))
    kavus.back.hold(.8, -90, -150, .5).hold(a + .4, -54, -70, .7)
    kavus.front.hold(.9, 88, -150, .6).hold(a + .5, 34, -152, .6).hold(a + 1.8, 60, -90, .6)
    kavus.head.to(.8, .5, r=-7).to(a + 1.6, .5, r=0)
    old = s.add(noble(1290, 806, 2, s=1.04, flip=-1))
    for i, m in enumerate(men):
        m.lean(1.2 + i * .5, 12).lean(2.8 + i * .5, 0)
    men[1].turn(a + .8, -1)
    men[0].talk((a + 1, a + 2.4))
    old.nod(a + .6)
    views(s, (0, 40, 1.24), (s.D, 150, 1.46))

    # the singer who is a demon
    s = f.shot(0, 2, 3)
    s.add(*court, seat(1080, 742, "#1f6f78", s=1.1))
    a = 4.4
    shade = P(cr([(-70, 0), (-84, -120), (-60, -210), (-34, -250), (34, -250), (62, -210), (86, -120), (72, 0)], True) + "M-40 -290a40 40 0 1 0 80 0a40 40 0 1 0 -80 0Z", "#1d1430", "none", 0) + "".join(P(rib([(X * 26, -314), (X * 58, -348), (X * 50, -396)], [14, 10, 0], 12), "#1d1430", "none", 0) for X in (-1, 1))
    s.add(Node(shade, 430, 780, s=1.2, sx=1, o=0, size=.8).to(2.4, 1.6, o=.34).swing("x", 8, 1.7).swing("sy", .03, 2.3))
    kavus = s.add(king(1080, 700, seated=True, s=1.12, flip=-1, front=(56, -70), back=(-54, -70)))
    singer = s.add(Person(-60, 832, "#d9762b", "#7a559c", "turban", None, s=1.1, front=(20, -118), back=(48, -156), hatc="#1f6f78", skin="#d9cdb8"))
    singer.hold.kids.insert(3, lute(16, -120, 48, .95))
    singer.walk(0, 1.7, x=520, pace=.5)
    singer.front.shake(1.6, s.D, 13, .42)
    singer.head.talk((1.9, s.D - .4))
    singer.hold.swing("r", 2.4, 1.7)
    vision = Node(None, 790, 320, o=0, kids=[Node(None, glow=[300, "#bfe6b066"]), Node(cypress(-70, 90, 170) + blossom(20, 96, 190, seed=9) + cypress(100, 90, 130) + field(-150, 84, 170, 130, 46, .8), size=1.1), Node(cloud(-60, 110, 1.2)), Node(cloud(90, 120, .9, -1))])
    s.add(vision.to(3, 1.2, o=1).swing("y", 6, 4))
    kavus.head.to(3.4, .7, r=-7)
    kavus.lean(a - .4, 9)
    kavus.front.hold(a - .2, 108, -150, .6).hold(a + 1.1, 40, -120, .5)
    kavus.head.talk((a, s.D - .3))
    s.add(petals(780, 420, 420, 16, o=0).to(3.4, .8, o=1))
    views(s, (0, -120, 1.16), (3, 0, 1.18), (s.D, 90, 1.34))

    # Zal warns him; the army marches
    s = f.shot(0, 3)
    s.add(sky("day"), drift(160, 1, 300, 12), *green, trees(("cypress", 60, 750, 340), ("cypress", 1540, 750, 330)))
    a = s.at(0, .4)
    old = s.add(zal(1010, 806, flip=-1, s=1.1, front=(60, -130)))
    old.front.hold(.3, 92, -190, .4).shake(.8, a, 10, .6)
    old.talk((.5, a - .1))
    men = [s.add(soldier(-40 - i * 105, 768 + (i % 2) * 20, i, s=.94)) for i in range(7)]
    lead = s.add(kavus_rides(160, 850))
    flags = [s.add(flag(-120 - i * 330, 850, 290, c, seed=i)) for i, c in enumerate((RED, "#2b4fa0"))]
    lead.step(0, 1.1, x=520)
    lead.front.hold(1.1, 110, -200, .4).hold(a - .1, 128, -170, .3)
    lead.head.to(1.1, .4, r=-8).to(a, .4, r=0)
    lead.step(a - .3, s.D - a + .3, x=1080)
    for m in men:
        m.front.hand.add(spear(200))
        m.walk(0, 1.1, x=m.at["x"] + 360).walk(a - .2, s.D - a + .2, x=m.at["x"] + 880)
    for g in flags:
        g.to(0, 1.1, LINEAR, x=g.at["x"] + 360).to(a - .2, s.D - a + .2, LINEAR, x=g.at["x"] + 880)
    old.walk(a - .3, 1, x=1370, y=778, pace=.4)
    old.front.hold(a + .5, 20, -136, .6)
    old.head.to(a + .5, .6, r=14)
    views(s, (0, 40, 1.14), (a, 60, 1.2), (s.D, 100, 1.12))

    # the White Div comes like a black cloud
    s = f.shot(1, 0, 1)
    s.add(*night)
    div = s.add(Div(880, 800, 1.5, 1, o=0, depth=.6))
    div.pose(1.4, (-120, 30), (120, 30), .9).pose(3.2, (-160, -20), (165, 20), .9)
    div.to(1.2, 1.8, o=1, y=720)
    for i, (x, y, z) in enumerate(((560, 330, 2.6), (1180, 300, 2.8), (880, 500, 3), (250, 120, 2.4), (1480, 110, 2.6))):
        s.add(Node(cloud(0, 0, 1, 1, "#4a4560", "#2a2140"), x + 700 * (1 if i % 2 else -1), y, s=z, o=0, size=1.2, depth=.62).to(.3 + i * .15, 2.8, x=x, o=1).swing("x", 12, 3, i * .2))
    s.add(Node(more.tent(330, 760, 1, RED, "#f0c25a") + more.tent(1330, 756, .9, "#2f7a56", "#e6bf73"), size=.9))
    blaze = s.add(fire(800, 846, 90, 90, 6, 3, 30), Node(None, 800, 810, glow=[260, "#f9a03c66"]))
    for q in blaze:
        q.to(3.8, .9, sy=.05, o=0)
    kavus = s.add(king(560, 838, s=1.08))
    kavus.head.to(1.5, .5, r=-12)
    kavus.front.hold(2.2, 74, -220, .4)
    kavus.walk(2.8, .8, x=490, pace=.4)
    for i, (x, fl) in enumerate(((680, 1), (930, -1), (1080, -1))):
        m = s.add(soldier(x, 832 + i % 2 * 12, i, s=.96, flip=fl))
        m.head.to(1.5 + i * .2, .4, r=-12)
        m.front.hold(2.4 + i * .3, 60, -224, .4)
        m.lean(3 + i * .2, -8)
    s.wash("#0b0a16", (0, .05), (2.6, .15), (s.D, .72))
    views(s, (0, 0, 1.08), (2, 0, 1.06, -40), (s.D, 0, 1.2, -30))

    # nobody can see
    s = f.shot(1, 1)
    s.add(sky("storm"), *bright)
    s.add(Node(more.tent(140, 750, .9, RED, "#f0c25a"), depth=.9, size=.9))
    a, b = 2.2, 3.4
    div = s.add(Div(1290, 800, 1.32, -1))
    div.pose(.2, (-160, 30), (60, -90), .5).pose(b, (-100, 10), (30, -30), .6)
    div.hold.swing("y", 7, .5, 0, .4, b).swing("r", 2.5, .5, 0, .4, b)
    calls(s, 1220, 350, .5, b, -1)
    s.add(Node(cloud(0, 0, 1, 1, "#4a4560", "#2a2140"), 500, 110, s=2.6, depth=.5, size=1.2).swing("x", 40, 9), Node(cloud(0, 0, 1, 1, "#4a4560", "#2a2140"), 1180, 90, s=2.4, sx=-1, depth=.5, size=1.2).swing("x", 40, 8))
    guards = [s.add(small_div(1850 + i * 180, 800, i + 1, flip=-1, club=i == 0)) for i in range(2)]
    men = []
    for i, x in enumerate((250, 400, 720, 870)):
        m = s.add(soldier(x, 806 + (i % 2) * 24, i, s=.98, flip=(1, -1, 1, -1)[i]))
        m.head.shut(0)
        m.front.hold(.2 + i * .2, (14, 86)[i % 2], (-162, -150)[i % 2], .5)
        m.back.hold(.4 + i * .2, (4, 30)[i % 2], (-160, -110)[i % 2], .5)
        m.hold.swing("r", 4, 1.7, i * .27, 0, b)
        m.walk(.6 + i * .3, 1.5, x=x + (60, 70, -50, 60)[i], pace=.7)
        men.append(m)
    kavus = s.add(king(560, 838, s=1.12, front=(16, -160)))
    kavus.head.shut(0)
    kavus.front.hold(.6, 96, -150, .5)
    kavus.back.hold(1.2, -70, -150, .6)
    kavus.walk(.9, 1.4, x=640, pace=.8)
    kavus.head.to(a, .4, r=-9).to(b, .6, r=14)
    for m in (*men, kavus):
        m.front.hold(b + .5, 20, -112, .5)
        m.back.hold(b + .5, 30, -108, .5)
    s.add(chain(47, o=0, x=250, y=722).show(b + 1, .3))
    for i, g in enumerate(guards):
        g.stamp(b - .8, b + 1.4, .7).to(b - .8, 2.2, LINEAR, x=1010 + i * 160)
    s.wash("#0b0a16", (0, .62), (1.2, .34), (s.D, .3))
    views(s, (0, -180, 1.3), (a, 0, 1.06), (s.D, 20, 1.14))

    # the short road
    s = f.shot(2, 0, 2)
    s.add(sky("dawn"), sun(300, 200), drift(170, 1, 700, 10), *bright, trees(("blossom", 170, 770, 420), ("cypress", 1500, 750, 330)))
    a = s.at(1)
    horse = s.add(rakhsh(1090, 846, s=.8))
    horse.body.swing("r", 1.2, 2.4)
    hero = s.add(rostam(800, 836, s=1.14, flip=-1))
    old = s.add(zal(500, 834, s=1.12, front=(60, -130)))
    old.talk((.6, s.D - .8))
    old.front.hold(.8, 92, -170, .5).hold(a - .2, 96, -226, .5).hold(s.D - 1.4, 98, -160, .5)
    danger = thought(650, 350, lion(-78, 86, .52), Node(lib.dragon_head("#2f7f86"), 72, 34, s=.62, size=1), t=a, s=1.02)
    s.add(danger)
    hero.nod(1.6)
    hero.head.to(a + .5, .5, r=-9)
    hero.front.hold(s.D - 1.8, 14, -138, .5)
    hero.nod(s.D - 1.3, 12, .4, False)
    views(s, (0, -110, 1.2), (a, -40, 1.22), (s.D, -10, 1.24))

    # his mother weeps
    s = f.shot(2, 2, 3)
    s.add(sky("gold"), sun(1240, 190), drift(280, .8, 700, 10))
    s.add(ridge([(-240, 560), (200, 500), (520, 620), (900, 560), (1300, 480), (1860, 540)], .5, 400, 120, [ROCK[1], ROCK[3], ROCK[0]], 5), meadow(690, *SAND, step=92))
    father = s.add(zal(230, 822, s=1.06, front=(66, -150)))
    mother = s.add(tears(lady(350, 834, 0, s=1.08, front=(18, -160)), .2, s.D))
    mother.head.to(.2, .6, r=10)
    mother.front.hold(s.D * .45, 70, -220, .5).shake(s.D * .45 + .5, s.D, 12, .5)
    ride = s.add(rakhsh(560, 850, True, s=.86))
    ride.head.to(.1, .3, r=-10).to(1, .3, r=0)
    ride.front.hold(.1, 20, -260, .4).hold(1.4, 98, -150, .4)
    ride.gallop(.9, s.D - .9, x=1660)
    s.add(dustcloud(440, 850, 160, o=0).to(1, .2, o=1).to(1.2, s.D - 1.2, LINEAR, x=1540))
    views(s, (0, -230, 1.3), (s.D, 60, 1.12))

    # 1 the lion
    s = f.shot(2, 3)
    s.add(*night)
    reeds = "".join(P(cr([(x, 0), (x + 6, -60), (x + d, -150 - (x * 7) % 60)]), "none", c, 5) for x, d, c in [(i * 17, (i * 13) % 30 - 12, ("#4f7a4a", "#6f9a5a", "#35603f")[i % 3]) for i in range(24)])
    s.add(Node(reeds, 40, 780, wave=[8, .4, 3.2, .5, 1, 1]), Node(reeds, 1180, 800, wave=[8, .4, 3, 0, 1, 1]), Node(reeds, 1380, 830, sx=-1, wave=[9, .4, 3.4, .3, 1, 1]))
    a, b = s.at(1), s.D - .8
    hero = rostam(0, 0, s=1.02, front=(20, -112), back=(-20, -106))
    hero.head.shut(0, b - .2)
    bed = s.add(lying(hero, 450, 838, -88).swing("sy", .012, 3))
    beast = s.add(lion(1460, 830, 1.05, -1))
    roar = s.add(lion(1050, 830, 1.05, -1, True, o=0))
    horse = s.add(rakhsh(700, 836, s=.84))
    beast.to(.3, a - 1.2, x=1130).swing("y", -5, .5, 0, .3, a - .9).to(a - .7, .4, IN, x=1050, y=760).hide(a - .5, .1)
    roar.to(a - .5, .1, o=1, y=770).to(a - .3, .3, y=830)
    roar.swing("x", 14, .3, 0, a - .2, a + 1.8).swing("r", 5, .4, 0, a - .2, a + 1.8)
    horse.rear(a - .4, -30, .4, .5)
    horse.rear(a + 1.2, -26, .35, .3)
    horse.hold.to(a + 2, .3, r=7).to(a + 2.5, .4, r=0)
    spark(s, a + 1.6, 1010, 660)
    roar.hide(a + 1.9, .2)
    s.add(later(lion(1060, 836, 1.05, -1), a + 1.85).to(a + 2, .5, IN, sy=.5, r=-4))
    bed.to(b - .3, .5, r=-30)
    views(s, (0, -60, 1.12), (a, -50, 1.16), (s.D, -60, 1.14))

    # 2 thirst
    s = f.shot(3, 0, 1)
    glare = Node(None, 800, 170, depth=.2, kids=[Node(None, glow=[420, "#fff3b070"]).swing("s", .08, 2), Node(sunny(0, 0, 70)).to(0, 60, LINEAR, r=60)])
    desert = [sky("gold"), glare, meadow(520, "#f6deb0", "#e0b070", flowers=False, depth=.6, wavy=40), meadow(660, "#f0d09a", "#d9a566", flowers=False, wavy=26)]
    s.add(*desert)
    a = 1.6
    c = s.D - 1.7
    horse = s.add(rakhsh(-120, 846, s=.8))
    horse.step(0, c - .4, x=400, period=1.7)
    horse.hold.to(0, .1, r=4)
    hero = s.add(rostam(180, 836, s=1.12, front=(60, -120)))
    pike = spear(250)
    hero.front.hand.add(pike)
    hero.front.hold(.1, 64, -124, .1)
    aim(hero.front, pike, .1, 6, .1)
    hero.walk(0, c, x=720, pace=1.05)
    hero.lean(.3, 9, 1).lean(a, 17, 1.2)
    hero.head.to(.5, 1, r=12)
    hero.back.hold(a + .3, 12, -190, .5).hold(a + 1.6, -30, -100, .5)
    pike.to(c, .6, IN, r=pike.now("r") + 70).to(c + .5, .3, o=0)
    s.add(later(Node(more.spear(0, 0, 250, 0), 1030, 838, r=88, size=1.1), c + .55, .2))
    hero.to(c, .75, IN, r=82, y=806)
    hero.front.hold(c, 80, -180, .5)
    hero.back.hold(c, 60, -190, .5)
    s.add(dustcloud(850, 846, 260, o=0).to(c + .6, .2, o=1).to(s.D - .3, .3, o=0))
    views(s, (0, -200, 1.2), (a, -60, 1.12), (s.D, 90, 1.26, 14))

    # the prayer and the ewe
    s = f.shot(3, 1)
    s.add(*desert)
    s.add(Node(P(cr([(1120, 760), (1300, 720), (1560, 706), (1840, 716), (1840, 860), (1500, 872), (1240, 850)], True), lg("#cfe2b4", "#9dc08c"), "none", 0) + field(1180, 744, 1840, 780, 60, .9), size=.8))
    s.add(trees(("blossom", 1560, 760, 380), ("cypress", 1420, 756, 260), depth=1))
    s.add(Node(P(cr([(1230, 812), (1330, 788), (1500, 784), (1650, 812), (1550, 844), (1330, 846)], True), "#8fb0cf", "#4b5f74", 2) + "".join(P(f"M{1310 + i * 50} {804 + (i % 2) * 16}q14 -7 30 0", "none", "#eef5fb", 2) for i in range(5)), size=1), Node(None, 1430, 800, glow=[220, "#dff3ff77"]).swing("s", .08, 2))
    a = s.at(1)
    horse = s.add(rakhsh(200, 846, s=.8))
    pray = s.add(rostam(560, 836, s=1.12, seated=True, front=(70, -80), back=(-40, -80)))
    pray.front.hold(.3, 62, -196, .7).hold(a, 80, -120, .4)
    pray.back.hold(.3, -44, -196, .7).hold(a, -40, -70, .4)
    pray.head.to(.3, .6, r=-12).to(a, .3, r=0)
    pray.head.talk((.6, a - .6))
    ewe = s.add(extra(more.goat(0, 0, 1, 1, "#c9a06f"), 60, 838, 1.2))
    ewe.to(a - 1.6, 3.8, LINEAR, x=1190).swing("y", -9, .4, 0, a - 1.6, a + 2.2).to(a + 2.5, .4, r=9)
    pray.hide(a + .7, .15)
    hero = s.add(later(rostam(560, 836, s=1.12), a + .7, .15))
    hero.front.hold(a + .8, 90, -160, .4).hold(a + 2.6, 30, -108, .4)
    hero.walk(a + 1.1, s.D - a - 2, x=1040, pace=.5)
    horse.step(a + 1.2, s.D - a - 2, x=700, period=.9)
    hero.front.hold(s.D - 1.2, 62, -226, .5)
    hero.back.hold(s.D - 1.2, -30, -228, .5)
    views(s, (0, -200, 1.36), (a, -160, 1.24), (s.D, 270, 1.24))

    # 3 the dragon
    s = f.shot(4, 0, 2)
    s.add(*night)
    veil = s.wash("#0b1433", (0, .12), (s.D, .12))
    a = s.at(1)
    hero = rostam(0, 0, s=1.02, front=(20, -112), back=(-20, -106))
    hero.head.shut(0, a + .9).shut(a + 2.3, a + 4.4)
    bed = s.add(lying(hero, 380, 838, -88))
    dragon = lambda x, y=640, **k: Dragon(x, y, .9, -1, "#2f7f86", "#e6d79a", **k)
    beast = s.add(dragon(1900))
    horse = s.add(rakhsh(640, 846, s=.8))
    beast.to(.5, 2, x=1240).to(a + .8, .6, IN, x=1950).to(a + 2.6, .9, x=1240).to(a + 4.1, .5, IN, x=1950)
    horse.rear(a - .3, -22, .3, .3)
    horse.rear(a + 3.2, -22, .3, .3)
    calls(s, 830, 520, a - .3, a + .6, 1, -20)
    calls(s, 830, 520, a + 3.2, a + 4.1, 1, -20)
    bed.to(a + .8, .5, r=-40).to(a + 2, .5, r=-86).to(a + 4.3, .5, r=-34)
    hero.head.to(a + 1.3, .2, r=-8).to(a + 1.6, .2, r=8).to(a + 2, .2, r=0)
    views(s, (0, -120, 1.1), (a, -100, 1.08), (s.D, -150, 1.16))

    # the threat
    s = f.shot(4, 2, 4)
    s.add(*night)
    s.nodes.append(veil)
    horse = s.add(rakhsh(1010, 846, s=.86, flip=-1))
    hero = s.add(rostam(560, 836, s=1.2))
    hero.head.talk((.3, s.D - .5))
    hero.front.hold(.2, 98, -190, .3).shake(.6, s.D - .8, 14, .4)
    hero.back.hold(.3, -60, -150, .4)
    horse.hold.to(.6, .6, r=7).to(s.D - 1, .5, r=3)
    horse.step(1.2, .8, x=1050)
    views(s, (0, -40, 1.36), (s.D, -10, 1.52))

    # the fight with the dragon
    s = f.shot(4, 4)
    s.add(*night)
    s.nodes.append(veil)
    a = s.at(1)
    hero = rostam(0, 0, s=1.02, front=(20, -112), back=(-20, -106))
    hero.head.shut(0, .7)
    bed = s.add(lying(hero, 390, 838, -88))
    beast = s.add(dragon(1290, 640, o=0))
    horse = s.add(rakhsh(700, 846, s=.8, flip=-1))
    horse.rear(.1, -24, .3, .3)
    calls(s, 530, 500, .1, .9, -1, -20)
    bed.to(.6, .4, r=-30).hide(1, .15)
    stand = s.add(later(rostam(420, 834, s=1.12), .95, .15))
    stand.front.hand.add(later(blade(160, 1.15), 1.5))
    stand.front.hold(1.05, 40, -240, .4)
    beast.to(1.2, .6, o=1).to(1.9, .8, x=1170, y=570)
    s.add(Node(None, 1240, 600, glow=[460, "#bfe6ff55"], o=0).to(1.2, .6, o=1))
    beast.blow(2.1, a - .3)
    horse.to(1.5, .3, sx=1)
    stand.walk(2, .8, x=520, pace=.35)
    stand.lean(2.2, -8, .4).lean(a, 5, .4)
    horse.gallop(a - .5, .8, x=890)
    beast.swing("r", 5, .5, 0, a + .4, a + 1.8)
    horse.hold.to(a + .4, .3, r=8).swing("x", 8, .3, 0, a + .4, a + 1.5).to(a + 1.7, .4, r=0)
    stand.walk(a + .5, .9, x=800, pace=.3)
    c = a + 1.7
    stand.front.hold(c, 116, -120, .18, IN)
    s.add(flash(c + .1, .8))
    beast.head.to(c + .15, .7, IN, y=80, r=50)
    beast.to(c + .2, .8, y=700)
    stand.front.hold(c + 1, 50, -236, .5)
    views(s, (0, -100, 1.2), (1.2, 0, 1.1), (a, 20, 1.14), (c, 90, 1.32), (s.D, 60, 1.24))

    # 4 the song by the stream, the lovely woman
    s = f.shot(5, 0, 1)
    meal = [sky("day"), sun(300, 180), drift(160, 1, 600, 10), *bright, water(664, 62, depth=.88, speed=20), trees(("blossom", 170, 780, 460), ("cypress", 1440, 760, 340), ("blossom", 1290, 764, 300), depth=.92), rug(800, 746, 900, 140, "#7c1f2c", "#1a3277")]
    food = [extra(scenes.fruit(0, 0), 740, 844, 1.2), extra(scenes.ewer(0, 0), 860, 850, 1.1), extra(scenes.fruit(0, 0), 960, 850, 1.1)]
    s.add(*meal)
    s.add(rakhsh(240, 800, s=.7))
    hero = s.add(rostam(530, 826, s=1.14, seated=True, front=(20, -70), back=(48, -108)))
    hero.hold.kids.insert(3, lute(16, -72, 48, .95))
    hero.front.shake(0, s.D, 12, .4)
    hero.head.talk((.3, s.D - .5))
    hero.hold.swing("r", 2.4, 1.6, 0, 0, s.D)
    maid = s.add(lady(1560, 832, 0, s=1.12, flip=-1))
    maid.walk(1.4, 2.2, x=960, pace=.45)
    maid.hide(3.9, .15)
    fair = s.add(later(lady(950, 826, 0, s=1.12, flip=-1, seated=True, front=(60, -80), back=(-40, -70)), 3.85, .15))
    fair.head.to(4.3, .5, r=8)
    s.add(*food)
    views(s, (0, -140, 1.3), (1.5, -100, 1.26), (4, 0, 1.18), (s.D, 0, 1.26))

    # she turns black
    s = f.shot(5, 1)
    s.add(*meal)
    a, b, c = .1, s.at(0, .7), s.at(1, .02)
    s.add(rakhsh(240, 800, s=.7))
    hero = s.add(rostam(540, 826, s=1.14, seated=True, front=(50, -90), back=(-40, -70)))
    fair = s.add(lady(950, 826, 0, s=1.12, flip=-1, seated=True, front=(60, -80), back=(-40, -70)))
    s.add(*food)
    cup = chalice(1.1)
    hero.front.hand.add(cup)
    hero.front.hold(a + .1, 60, -206, .5)
    hero.back.hold(a + .1, -50, -200, .5)
    hero.head.to(a, .4, r=-10).to(a + 1.6, .3, r=0)
    hero.head.talk((a, a + 1.6))
    t = a + 1.7
    s.add(Node(None, 950, 740, o=0, dust=dict(n=34, box=[-90, -140, 90, 90], vy=-70, sway=26, life=1.4, size=[8, 24], colors=["#2a223399", "#4a3a5a88"])).to(t - .3, .3, o=1).to(c, 1, o=0))
    fair.hide(t, .25)
    hag = s.add(later(Person(960, 832, "#2a2233", "#4a3a5a", "veil", female=True, skin="#3a3040", hair="#e9e4ea", hatc="#1b1730", motif="#7a559c", s=1.18, flip=-1, front=(70, -200), back=(-60, -200)), t, .25))
    hag.hold.swing("x", 7, .22, 0, t + .1, c + 1.6)
    hag.head.talk((t + .1, c + .8))
    hero.hide(b, .15)
    cup.hide(b, .1)
    up = s.add(later(rostam(500, 836, s=1.16, front=(60, -210)), b - .05, .15))
    loop = whirl()
    up.front.hand.add(loop.to(b + .9, .1, o=0))
    up.front.hold(b + .1, 40, -240, .4).hold(b + .9, 110, -150, .25, IN)
    s.add(line((b + .9, 628, 664, 640, 660), (b + 1.3, 628, 664, 960, 676), (c + 1.7, 628, 664, 960, 676)).show(b + 1, .05).hide(c + 1.6, .1))
    hag.hold.add(later(noose(-140), b + 1.25, .1))
    steel = blade(160, 1.15)
    up.back.hand.add(later(steel, c + .4))
    up.walk(c + .3, .9, x=770, pace=.3)
    up.back.hold(c + .4, 30, -244, .4).hold(c + 1.5, 120, -120, .18, IN)
    s.add(flash(c + 1.65, .85))
    hag.hide(c + 1.65, .5)
    s.add(Node(None, 960, 740, o=0, dust=dict(n=50, box=[-80, -140, 80, 90], vy=-90, sway=40, life=1.6, size=[10, 30], colors=["#2a2233aa", "#4a3a5a99"])).to(c + 1.7, .1, o=1).to(s.D - .7, .6, o=0))
    views(s, (0, -40, 1.3), (b, 0, 1.26), (s.D, 40, 1.4))

    # 5 Olad and his riders
    s = f.shot(6)
    s.add(sky("day"), drift(180, 1, 300, 14), *green)
    a = s.at(1)
    band = [s.add(knight(1750 + i * 170, 790 + i * 20, i + 1, flip=-1, s=.66)) for i in range(2)]
    for i, k in enumerate(band):
        k.gallop(0, 1.8, x=1010 + i * 170, ease=OUT)
        k.rear(2.3 + i * .2, -22, .3, .1)
        k.to(3 + i * .2, .25, sx=1)
        k.gallop(3.2 + i * .2, 1.6, x=1950 + i * 150, ease=IN)
    lord = s.add(olad_rides(1650, 846, flip=-1))
    lord.gallop(0, 1.6, x=1090, ease=OUT)
    lord.to(2.5, .25, sx=1)
    lord.gallop(2.6, 1.4, x=1290)
    hero = s.add(rakhsh(-150, 850, True, s=.86))
    hero.gallop(1.4, 2, x=480, ease=OUT)
    loop = whirl()
    hero.front.hand.add(loop.to(3.8, .1, o=0))
    hero.front.hold(0, 60, -262, .1).hold(3.7, 98, -150, .25, IN)
    g = max(a - .3, 5.2)
    s.add(line((3.85, 566, 474, 600, 470), (4.15, 566, 474, 1290, 590), (4.65, 566, 474, 1236, 694), (g, 566, 474, 1236, 694), (g + 1.2, 646, 474, 1236, 694), (s.D, 646, 474, 1236, 694)).show(3.85, .05))
    lord.rider.to(4.4, .2, o=0)
    lord.gallop(4.4, 1.4, x=2000, ease=IN)
    man = s.add(later(olad(1240, 836, flip=-1, front=(20, -106), back=(10, -100)), 4.35, .2))
    man.hold.add(noose(-134))
    man.lean(4.5, 16, .3).lean(5.1, 0, .5)
    hero.head.talk((a, s.D - 1.4))
    hero.step(g, 1.2, x=560)
    man.head.to(a, .4, r=-8)
    man.nod(s.D - 1.5, 14, .4)
    s.add(dustcloud(1300, 846, 420, n=26))
    views(s, (0, 60, 1.06), (4.2, 60, 1.14), (s.D, 110, 1.3))

    # 6 Arzhang
    s = f.shot(7, 0, .75)
    s.add(sky("red"), Node(cloud(0, 0, 1, 1, "#6a3a4a", "#3a1a2a"), 300, 150, s=1.8, depth=.4, size=1).swing("x", 30, 8), far_hills(DARK, 420, .35, 58), meadow(650, "#8a7a8a", "#5a4a60", flowers=False))
    camp = s.add(Node(more.tent(0, 0, 1.4, "#3b2a4a", "#8a2433"), 1180, 770, size=1.1), Node(more.tent(0, 0, .8, "#2f4a40", "#c98f28"), 760, 716, depth=.9, size=1), flag(1430, 780, 300, "#2a2233", -1))
    for n in camp[:2]:
        n.swing("r", 1.6, .16, 0, .1, 1.3).swing("sx", .02, .2, 0, .1, 1.3)
    mob = [s.add(small_div(1380 + i * 150, 790 + i * 20, i + 1, flip=-1, s=.5, club=False)) for i in range(2)]
    for i, m in enumerate(mob):
        m.to(2.4 + i * .2, .2, sx=1).stamp(2.6, s.D, .5).to(2.6 + i * .2, 1.8, IN, x=2000 + i * 120)
    chief = s.add(small_div(1180, 800, 0, s=.95, flip=-1, o=0))
    chief.to(.7, .3, o=1).stamp(.8, 2, .5).to(.8, 1.2, LINEAR, x=960, y=838)
    chief.pose(.8, (-150, 20), (34, -50), .5)
    hero = s.add(rostam(330, 836, s=1.18))
    hero.front.hold(0, 44, -190, .3).hold(1, 40, -240, .4)
    hero.back.hold(0, 10, -192, .3).hold(1, -30, -110, .4)
    hero.lean(.4, 7, .3).lean(1.1, 0, .3)
    hero.head.talk((.1, 1))
    calls(s, 380, 610, .1, 1, 1, -6)
    hero.front.hand.add(later(blade(160, 1.15), 1.1))
    hero.walk(1.4, .8, x=640, pace=.3)
    c = 2.3
    hero.front.hold(c, 120, -140, .18, IN).hold(c + 1.2, 40, -110, .5)
    s.add(flash(c + .1, .7))
    chief.to(c + .2, .7, IN, r=74, y=866).hide(c + 1.3, .5)
    views(s, (0, -120, 1.24), (1, 0, 1.12), (s.D, 40, 1.2))

    # the voice of Rakhsh
    s = f.shot(7, .75, 3)
    s.add(*cave(True))
    a = s.at(1)
    s.add(Node(None, 150, 480, glow=[480, "#f0d07844"]))
    horse = s.add(rakhsh(-120, 716, s=.5, depth=.72))
    horse.gallop(0, .7, x=170)
    horse.rear(.8, -22, .3, .5)
    calls(s, 330, 470, .8, a + .3, 1)
    s.add(candle(620, 760, .9), candle(1420, 740, .9))
    men = [s.add(soldier(x, 826 + d, i, s=1, seated=True, flip=fl, front=(40, -60), back=(-30, -60))) for i, (x, d, fl) in enumerate(((760, 0, 1), (1230, 10, -1), (1370, -14, -1)))]
    for m in men:
        m.head.shut(0)
        m.head.at["r"] = 12
        m.head.to(1.4 + m.seed % 3 * .2, .4, r=0)
    for i, m in enumerate(men[:2]):
        for q in range(3):
            m.head.to(a + 1.8 + i * .2 + q * .5, .22, r=8).to(a + 2.04 + i * .2 + q * .5, .22, r=-6)
    kavus = s.add(king(1000, 832, seated=True, s=1.14, flip=-1, front=(30, -70), back=(-40, -66)))
    kavus.head.shut(0)
    kavus.head.at["r"] = 14
    kavus.head.to(1, .4, r=-9)
    kavus.front.hold(1.3, 24, -170, .4).hold(a + .2, 100, -170, .5)
    kavus.back.hold(a + .3, -70, -150, .5)
    kavus.head.talk((a, s.D - .4))
    s.add(chain(30, x=780, y=838))
    views(s, (0, -290, 1.16), (1.2, -200, 1.16), (s.D, 170, 1.4))

    # the king and his hero
    s = f.shot(7, 3)
    s.add(*inside, candle(420, 750, .9), candle(1420, 740, .9))
    a = 2.3
    for i, (x, d) in enumerate(((1280, 0), (1400, 16))):
        m = s.add(soldier(x, 820 + d, i, s=1, flip=-1, front=(20, -112), back=(14, -106)))
        m.head.shut(0)
        m.front.hold(1.8 + i * .2, 60, -224, .5).shake(2.2, a + .1, 10, .5)
        m.front.hold(a + .2, 20, -112, .5)
    kavus = s.add(king(1010, 834, s=1.14, flip=-1, front=(80, -140), back=(-40, -110)))
    kavus.head.shut(0)
    hero = s.add(rostam(150, 836, s=1.18))
    hero.walk(0, 1.5, x=820, pace=.36)
    kavus.walk(.8, .8, x=940, pace=.4)
    hero.front.hold(1.3, 96, -160, .5).hold(a, 60, -120, .6)
    hero.back.hold(1.4, 88, -120, .5).hold(a, -30, -104, .6)
    kavus.front.hold(1.3, 94, -170, .5)
    kavus.back.hold(1.4, 84, -130, .5)
    kavus.lean(1.6, 6).lean(a - .2, 0)
    hero.walk(a - .1, .7, x=740, pace=.35)
    kavus.head.talk((a + .1, s.D - .4))
    kavus.back.hold(a, -36, -108, .5)
    kavus.front.hold(a, 90, -180, .5).hold(a + 1.8, 20, -168, .6).hold(s.D - 1.4, 96, -150, .5)
    hero.nod(s.D - 1.6, 10, .4)
    views(s, (0, -100, 1.2), (1.8, 60, 1.36), (s.D, 70, 1.56))

    # 7 a mountain in the dark
    s = f.shot(8, 0, 1)
    dim = cave(True)
    s.add(*dim, Node(None, 150, 480, glow=[520, "#f0d07833"]))
    div = s.add(Div(1090, 860, 1.4, -1))
    div.pose(.1, (-20, -10), (30, -20), .1).pose(3.4, (-150, 30), (36, -60), .8)
    div.hold.at["y"] = 120
    div.hold.to(2.8, 1.2, OUT, y=0)
    dusk = s.add(Node(wash="#07060f", o=.74).to(2.6, 1.6, o=.12))
    eyes = Node("".join(C(X, 0, 21, "#f9d35c", INK, 1.4) + C(X + 4, 2, 9, RED) + C(X + 4, 2, 4, "#111") for X in (-33, 37)), 1090, 500, sx=-1, o=0, size=1.2).to(1.1, .5, o=1).to(2.7, .3, o=0)
    s.add(eyes, Node(None, 1090, 500, glow=[220, "#f9d35c44"], o=0).to(1.1, .5, o=1).to(3, .5, o=0))
    hero = s.add(rostam(180, 846, s=1.08))
    hero.front.hand.add(blade(165, 1.1))
    hero.walk(0, 1.2, x=400, pace=.5)
    hero.back.hold(1, 18, -176, .3).shake(1.3, 2.2, 10, .3)
    hero.back.hold(2.4, -30, -106, .4)
    hero.head.to(2.5, .5, r=-12)
    hero.front.hold(3.3, 50, -236, .5)
    hero.walk(3, .5, x=350, pace=.4)
    s.wash("#07060f", (0, .25), (3, .05), (s.D, 0))
    views(s, (0, -170, 1.24), (2.4, 40, 1.1), (s.D, 40, 1.03))

    # the fight
    s = f.shot(8, 1, 1.85)
    s.add(*dim, Node(None, 150, 480, glow=[520, "#f0d07833"]))
    a = s.D + .4
    div = s.add(Div(1090, 850, 1.36, -1))
    hero = s.add(rostam(500, 846, s=1.12, front=(44, -236)))
    hero.front.hand.add(blade(160, 1.15))
    div.stamp(0, s.D, .8)
    t = .3
    while t < s.D - .4:
        hero.walk(t, .35, x=660, pace=.3).walk(t + .55, .35, x=520, pace=.3)
        hero.front.hold(t + .1, 126, -150, .2, IN).hold(t + .55, 44, -236, .3)
        div.pose(t + .3, (-60, 10), (20, -30), .25, IN).pose(t + .75, (-160, 30), (40, -64), .4)
        spark(s, t + .3, 790, 580)
        t += 1.3
    s.add(Node(None, 740, 850, dust=dict(n=44, box=[-400, -10, 560, 10], vy=-34, sway=30, life=1.8, size=[7, 22], colors=["#8d86a844", "#5d558055"])))
    s.add(Node(P(cr([(-420, 6), (-300, -12), (-60, -8), (200, -14), (430, 4), (300, 22), (-100, 20), (-320, 22)], True), "#4a3a48", "#1b1730", 2), 800, 856, o=0, size=.9).to(.4, 2.6, o=.9))
    views(s, (0, 20, 1.08), (s.D, 0, 1.24))

    # the giant falls
    s = f.shot(8, 1.85)
    s.add(*dim, Node(None, 150, 480, glow=[520, "#f0d07833"]))
    div = s.add(Div(1090, 850, 1.36, -1))
    div.pose(.2, (-60, 60), (100, 40), .6)
    hero = s.add(rostam(640, 846, s=1.12))
    hero.walk(0, .5, x=780, pace=.3)
    hero.front.hold(.3, 60, -240, .4)
    hero.back.hold(.3, 30, -236, .4)
    hero.lean(.5, -6, .5)
    div.to(.6, .9, OUT, y=560, r=-24, x=960).swing("r", 3, .3, 0, .9, 1.8).to(1.9, .5, IN, y=880, r=86, x=1180)
    s.add(Node(None, 1420, 850, o=0, dust=dict(n=60, box=[-420, -20, 260, 10], vy=-80, sway=40, life=1.3, size=[8, 30], colors=["#8d86a866", "#5d558077"])).to(2.35, .1, o=1).to(3.4, .7, o=0))
    s.add(Node(wash="#f0d078", o=0).to(2.36, .05, o=.5).to(2.45, .5, o=0))
    hero.lean(1.9, 10, .3).lean(2.8, 0, .4)
    e = min(4, s.D - 1)
    hero.walk(e - 1.1, 1.1, x=1350, y=866, pace=.3)
    hero.front.hand.add(later(blade(170, 1), e - .3))
    hero.front.hold(e, 60, -230, .3).hold(e + .45, 116, -70, .16, IN)
    hero.back.hold(e, -30, -110, .3)
    hero.lean(e + .35, 14, .3)
    s.add(flash(e + .58, .5))
    s.cam((0, 0, 0, 1.03), (1.8, -10, 0, 1.03), (2.4, 60, 30, 1.1), (e, 330, 60, 1.16), (s.D, 380, 70, 1.26))

    # light again
    s = f.shot(9, 0, 1)
    s.add(sky("dawn"), sun(800, 190, 1.3), drift(280, .8, 1000, 12, -1), *bright, trees(("cypress", 120, 750, 330), ("blossom", 1460, 760, 370)))
    a = s.at(0, .75)
    men = [s.add(soldier(x, 800 + (i % 2) * 20, i, s=.98, flip=1 if x < 800 else -1, front=(16, -160))) for i, x in enumerate((230, 360, 1200, 1330))]
    kavus = s.add(king(860, 834, seated=True, s=1.18, flip=-1, front=(50, -70), back=(-40, -66)))
    hero = s.add(rostam(650, 836, s=1.16, front=(60, -150)))
    hero.back.hand.add(Node(P("M-30 -14H30Q26 14 0 16Q-26 14 -30 -14Z", GOLD, INK, 1.6) + P("M-26 -12Q0 -4 26 -12Q0 -20 -26 -12Z", "#8a2433", INK, 1), 8, -4, r=0, size=1.5))
    hero.back.hold(.2, 58, -130, .1)
    hero.front.hold(.4, 92, -196, .6)
    c = a - 2.2
    kavus.head.to(.2, .5, r=-14)
    kavus.head.shut(0, c)
    for i in range(3):
        t = .9 + i * .75
        s.add(Node(P("M0 -7Q6 2 0 7Q-6 2 0 -7Z", RED, "#7d1f14", 1), 780 + i % 2 * 10, 616, o=0, size=2).to(t, .1, o=1).to(t + .1, .35, IN, y=652).to(t + .45, .1, o=0))
    s.add(Node(None, 790, 650, glow=[190, "#fff0b0cc"], o=0).to(c - .3, .5, o=1).to(c + 1.6, 1, o=.25))
    hero.front.hold(c, 50, -120, .5)
    s.wash("#0d0b1a", (0, .55), (c - .2, .38), (c + .9, 0), (s.D, 0))
    kavus.head.to(c + .5, .5, r=-5)
    kavus.front.hold(c + .4, 70, -196, .6)
    kavus.back.hold(c + .5, -60, -190, .6)
    kavus.head.talk((c + 1, a))
    for i, m in enumerate(men):
        m.head.shut(0, a - .3 + i * .15)
        m.front.hold(a - .1 + i * .15, 56, -226, .4).shake(a + .5, s.D, 10, .5)
        m.swing("y", -12, .5, i * .23, a + .4, s.D)
    views(s, (0, -40, 1.5), (c, -30, 1.54), (s.D, 0, 1.12))

    # the green land has a new king
    s = f.shot(9, 1)
    s.add(sky("day"), sun(1240, 170), drift(170, 1, 200, 12), *green, water(690, 60, depth=.9), trees(("blossom", 180, 790, 460), ("cypress", 420, 770, 300), ("blossom", 1440, 790, 460), ("cypress", 1210, 770, 300), depth=.95))
    s.add(rug(860, 776, 640, 90, "#7c1f2c", "#1a3277"), seat(960, 800, "#2f7a56", s=1.05))
    lord = s.add(olad(960, 760, seated=True, flip=-1, s=1.1, front=(50, -70), back=(-50, -70)))
    kavus = s.add(king(1230, 834, s=1.12, flip=-1))
    folk = [s.add(noble(x, 836, n, s=1.02, flip=fl)) for x, n, fl in ((300, 3, 1), (430, 5, 1), (1370, 4, -1))]
    hero = s.add(rostam(470, 842, s=1.18, front=(56, -150), back=(40, -140)))
    ring = Node(crown(0, 0, 1.05), 4, -8, size=1.6)
    hero.front.hand.add(ring)
    hero.walk(0, 1.6, x=800, pace=.42)
    hero.front.hold(1.5, 98, -236, .7)
    hero.back.hold(1.5, 80, -200, .7)
    aim(hero.front, ring, 1.5, 0, .7)
    ring.to(2.7, .15, o=0)
    lord.head.to(1.6, .5, r=10).to(3, .5, r=0)
    lord.head.add(later(Node(crown(1, -44, .95), size=1.4), 2.65, .15))
    hero.front.hold(3, 40, -110, .6)
    hero.back.hold(3, -30, -104, .6)
    hero.walk(3.2, .6, x=710, pace=.35)
    lord.front.hold(3.4, 80, -170, .6)
    lord.head.talk((3.8, 5.6))
    kavus.front.hold(3.4, 50, -200, .5)
    for i, p in enumerate(folk):
        p.front.hold(3 + i * .2, 54, -226, .4).shake(3.6, s.D, 10, .5)
        p.swing("y", -10, .55, i * .3, 3.4, s.D)
    s.add(petals(800, 200, 1500, 44))
    views(s, (0, -80, 1.16), (2.8, 40, 1.36), (s.D, 10, 1.1))
    return f
