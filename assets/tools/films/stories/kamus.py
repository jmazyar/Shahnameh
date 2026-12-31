"""Rostam, Kamus and the Khaqan of China."""
import random
import episodes
from cast import *
from sets import *
from stage import Film
from ashkabus import armies, chief
from bizhan import khosrow
from kaveh import ox_mace
from manuchehr import aim, later
from siavash_fire import siavash
from siavash_turan import garsivaz
from twelve import piran

MAIL, PLUM, ORANGE, PURPLE = "#8793a3", "#5b2a4a", "#d9762b", "#7a559c"
ROPE = "#e6bf73"


def armour(top, low):
    """The shirt of mail of Kamus, with its golden belt."""
    shape = cr([(-46, top + 12), (0, top), (44, top + 16), (48, low - 52), (40, low), (-32, low), (-46, low - 52)], True)
    return cloth(shape, MAIL, "#dfe7ee", 9, 1.5, "mail") + P(f"M-36 {low - 14}C-10 {low - 4} 20 {low - 4} 42 {low - 12}L41 {low}C20 {low + 8} -10 {low + 8} -34 {low - 2}Z", GOLD, INK, 1.4)


def kamus_rides(x, y, rider=True, **k):
    k = {"s": .86, "flip": -1, **k}
    if rider:
        k = {"robe": MAIL, "trousers": ORANGE, "hat": "helmet", "beard": "#1b1420", "motif": "#dfe7ee", **k}
    h = Horse(x, y, col="#d8b06a", cloth=PURPLE, mane="#5a3620", **k)
    if rider:
        h.rider.kids[1].art = G(scenes.rider(PLUM, ORANGE) + armour(-202, -78) + P(rib([(2, -196), (3, -216)], [10, 9], 4), "#f6d9bd", INK, 1.1), "translate(0 60)")
    return h


def kamus_down(x, y, **k):
    """Kamus on the ground, with the rope round him."""
    p = Person(x, y, MAIL, None, "helmet", "#1b1420", **{"s": 1.16, "flip": -1, "seated": True, "front": (22, -70), "back": (-14, -66), **k})
    p.body.art = lib.body(PLUM, None, True) + G(armour(-142, -56), "scale(.86 1)") + P(rib([(1, -138), (2, -156)], [9, 8], 4), "#f6d9bd", INK, 1.1)
    p.hold.add(noose(-104, .82))
    return p


def alvay(x, y, **k):
    return Person(x, y, "#2b4fa0", None, "helmet", "#4a3626", **{"s": 1.06, "motif": "#f0d078", **k})


def alvay_rides(x, y, rider=True, **k):
    k = {"s": .8, **k}
    if rider:
        k = {"robe": "#2b4fa0", "trousers": "#fbf0dc", "hat": "helmet", "beard": "#4a3626", "motif": "#f0d078", **k}
    return Horse(x, y, col="#e9e2d6", cloth="#c4382f", mane="#b9ada0", **k)


def white_elephant(x, y, s=1, flip=-1, ruler=True, **k):
    """The Khaqan on his throne; .lord is the ruler."""
    e = elephant(x, y, s, flip, "#2b4fa0", white=True, **k)
    e.hold.add(Node(more.throne(120, 110, "#c4382f"), -20, -196, size=1.2 * s))
    if ruler:
        e.lord = chief(-20, -214, s=.92, flip=1, seated=True, front=(56, -80), back=(-54, -70))
        e.hold.add(e.lord)
    return e


def double(d, w=8):
    return P(d, "none", INK, w) + P(d, "none", ROPE, w - 3)


def coil():
    """The lasso, rolled up; it hangs from a hand."""
    return Node("".join(double(f"M{k} 0C{-40 + k} 24 {-32 + k} 92 {4 + k} 92C{38 + k} 92 {40 + k} 24 {k} 0Z", 6) for k in (-7, 0, 7)), size=1.5)


def whirl():
    """The open lasso, turning over the head."""
    loop = Node(double(cr([(-80, 0), (-56, -20), (0, -28), (56, -20), (80, 0), (56, 20), (0, 28), (-56, 20)], True)), 0, -64, size=1.3).swing("sx", .3, .5).swing("r", 9, .5, .25)
    return Node(double("M0 0Q-8 -20 4 -38"), size=1.3, kids=[loop])


def noose(y=-150, w=1, **k):
    return Node("".join(double(cr([(-49 * w, y + q), (0, y + q + 12), (50 * w, y + q - 2)])) for q in (-10, 2, 14)), size=1.3, **k)


def line(*ways):
    """A rope that is stretched between two moving places. ways: (time, x0, y0, x1, y1)."""
    n = Node(double("M0 0H400"), o=0, size=1.1)
    for i, (t, x0, y0, x1, y1) in enumerate(ways):
        goal = dict(x=x0, y=y0, sx=math.hypot(x1 - x0, y1 - y0) / 400, r=math.degrees(math.atan2(y1 - y0, x1 - x0)))
        if i:
            n.to(last, t - last, LINEAR, **goal)
        else:
            n.at.update(goal)
        last = t
    return n


def hand(h, x, y):
    """Where the hand of a rider is on the stage."""
    a = h.at
    return h.now("x") + a["s"] * h.now("sx") * x, a["y"] + a["s"] * (y - 266)


def sword(p, t, r=165, s=1.05):
    tool = blade(r, s)
    p.front.hand.add(later(tool, t))
    return tool


def reeds(x0, x1, n, seed):
    """Many lances behind one another."""
    r = random.Random(seed)
    return Node("".join(more.spear(x0 + (x1 - x0) * i / (n - 1), 740, r.uniform(250, 330), r.uniform(-7, 7)) for i in range(n)), size=1, depth=.92)


def pile():
    """Crowns, silk and ivory, as high as a hill."""
    r = random.Random(4)
    o = P(cr([(-520, 10), (-430, -70), (-300, -170), (-170, -290), (0, -370), (170, -300), (310, -180), (440, -70), (520, 10)], True), "#c98f28", INK, 2)
    silk = ("#a8396b", "#2b4fa0", "#2f7a56", PURPLE, "#c4382f", "#1f6f78", ORANGE)
    n = 0
    for row in range(8):
        y, half = -312 + row * 44, 60 + row * 58
        for i in range(row + 2):
            x = -half + 2 * half * i / (row + 1) + r.uniform(-14, 14)
            kind, n = n % 5, n + 1
            if kind == 0:
                o += G(cloth(cr([(-74, 6), (-66, -34), (0, -46), (66, -34), (74, 6), (0, 16)], True), silk[n % 7], GOLD, 17) + P("M-70 -10Q0 -22 70 -10", "none", GOLD, 3), f"translate({x:.0f} {y + 30})")
            elif kind == 1:
                o += G(crown(0, 0, 2), f"translate({x:.0f} {y + 28}) rotate({r.uniform(-16, 16):.0f})")
            elif kind == 2:
                o += G(P(rib([(-60, 14), (-10, 20), (40, -4), (66, -50)], [13, 12, 8, 1], 20), "#fffaf0", INK, 1.6) + P(rib([(-60, 14), (-48, 16)], [14, 14], 4), GOLD, INK, 1.2), f"translate({x:.0f} {y + 20}) scale({1 if n % 2 else -1} 1)")
            elif kind == 3:
                o += more.box(x, y + 44, 104, 62, ("#7a3b22", "#1f6f78")[n % 2])
            else:
                o += G(C(0, 0, 36, silk[(n + 3) % 7], INK, 2) + C(0, 0, 28, "none", GOLD, 3) + shamseh(0, 0, 13, 10), f"translate({x:.0f} {y + 20})")
    for i in range(90):
        x = r.uniform(-500, 500)
        o += C(x, 8 - r.uniform(0, 1) ** 2 * (520 - abs(x)) * .3, 7, r.choice((GOLD, "#f0d078")), INK, .9)
    return o


def film():
    f = Film("kamus", "#5a2a52")
    sand = [far_hills([ROCK[1], ROCK[3], ROCK[0]], 420, .3, 5), meadow(630, *SAND, step=92)]
    green = [far_hills(None, 420, .3, 25), meadow(630)]
    tent_ = extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 200, 780, 1.2)
    camp = [extra(more.tent(0, 0, 1, "#5a1f2b", "#d9a93a"), 1290, 780, 1.35), extra(more.tent(0, 0, 1, PURPLE, "#2b2630"), 330, 730, .8, depth=.92)]

    # an army from the east
    s = f.shot(0, 0, 1)
    s.add(sky("dawn"), sun(1180, 220, 1.3), *sand)
    for row in range(3):
        for i in range(6):
            x, y, z = 620 + i * 190 + row * 70, 690 + row * 72, .42 + row * .1
            if i == 3 and row < 2:
                s.add(elephant(x + 60, y, z + .1, -1, ("#a8396b", "#1f6f78")[row]).walk(0, s.D, x=x - 400))
                continue
            h = s.add(knight(x, y, i + row, s=z, flip=-1))
            tool = spear(200)
            h.front.hand.add(tool)
            h.front.hold(0, 90, -108, .1)
            aim(h.front, tool, 0, 5, .1)
            h.step(0, s.D, x=x - 460, period=.95)
        s.add(flag(760 + row * 330, 700 + row * 60, 270, (PURPLE, "#c4382f", "#2b2630")[row], seed=row).to(0, s.D, LINEAR, x=300 + row * 330))
    s.add(dustcloud(900, 850, 1300, n=30))
    s.cam((0, 120, 40, 1.24), (s.D, 0, 40, 1.1))

    # the Khaqan and Kamus
    s = f.shot(0, 1, 2)
    s.add(sky("day"), drift(150, 1, 200, 12), *green)
    for i, x in enumerate((60, 180, 1190, 1330, 1470)):
        s.add(soldier(x + 180, 704 + i % 2 * 12, i, s=.72, flip=-1).walk(0, s.D * .7, x=x))
    s.add(flag(1000, 720, 300, PURPLE, seed=1), flag(1420, 720, 300, "#c4382f", seed=2))
    a = s.D * .52
    big = s.add(white_elephant(1500, 800, 1.32))
    big.walk(0, a, x=880)
    big.lord.front.hold(a + .2, 74, -130, .6).hold(s.D - 1, 56, -84, .6)
    big.lord.talk((a + .2, s.D - 1))
    man = s.add(kamus_rides(1160, 850, s=.8))
    man.step(0, a + .3, x=470)
    club = ox_mace(.92)
    man.front.hand.add(club)
    man.front.hold(0, 84, -96, .1)
    aim(man.front, club, 0, 14, .1)
    man.front.hold(a + 1, 60, -220, .6).hold(a + 2.3, 84, -96, .6)
    aim(man.front, club, a + 1, 0, .6)
    aim(man.front, club, a + 2.3, 14, .6)
    man.head.to(a + .3, .5, r=-9).to(a + 1.2, .5, r=0)
    s.cam((0, 200, -10, 1.3), (a, -60, -20, 1.14), (s.D, -120, 20, 1.26))

    # where are your heroes?
    s = f.shot(0, 2)
    s.add(sky("gold"), drift(170, 1, 300, 12), *sand)
    armies(s)
    a = 1.9
    man = s.add(kamus_rides(1900, 846, s=1))
    club = ox_mace(.92)
    man.front.hand.add(club)
    man.front.hold(0, 80, -120, .1)
    aim(man.front, club, 0, 20, .1)
    man.gallop(0, a, x=900, ease=OUT)
    man.rear(a, -18, .4, .2)
    man.front.hold(a, 50, -224, .3)
    for i, r in enumerate((50, -40, 50, -40, 0)):
        aim(man.front, club, a + .1 + i * .4, r, .38)
    man.head.talk((a + .4, s.D - .3))
    man.back.hold(a + 1.6, 100, -150, .5)
    for i in range(3):
        t = a + 1 + i * .4
        s.add(Node(P("M0 -70A70 70 0 0 0 0 70", "none", "#8a2433", 7), 790, 490, o=0, s=.4, size=1.2).to(t, .1, o=.8).to(t, 1.4, OUT, s=2.4, x=620).to(t + 1.4, .2, o=0))
    s.cam((0, 100, 50, 1.12), (a, 40, 20, 1.12), (s.D, 40, -10, 1.2))

    # Alvay draws his sword
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), drift(170, 1, 900, 10), *green, tent_, flag(420, 740, 270, "#2f7a56"))
    a = s.at(1)
    horse = s.add(alvay_rides(1290, 846, rider=False))
    horse.hold.swing("sy", .012, 1.4)
    man = s.add(alvay(890, 834, front=(56, -128)))
    pike = spear(270)
    man.back.hand.add(pike)
    man.back.hold(0, -44, -112, .1)
    aim(man.back, pike, 0, 0, .1)
    hero = s.add(rostam(560, 836, s=1.18, front=(34, -106)))
    man.front.hold(.4, -8, -92, .5)
    tool = sword(man, .9)
    man.front.hold(.95, 70, -200, .5)
    s.add(Node(None, 985, 480, glow=[90, "#ffffffcc"], o=0).to(1.4, .2, o=1).to(1.8, .4, o=0))
    man.turn(a - .1, -1)
    man.front.hold(a, 50, -80, .5)
    aim(man.front, tool, a, 130, .5)
    hero.talk((a, s.D - .3))
    hero.front.hold(a - .1, 90, -150, .5).shake(a + .5, s.D - .4, 9, .8)
    hero.head.to(a, .4, r=5)
    drown = Node(None, kids=[alvay(0, 66, s=.6, front=(50, -200), back=(-50, -200)).swing("y", 9, 1.3)] + [Node(P(cr([(-170, y), (-110, y - 16), (-50, y), (10, y - 16), (70, y), (130, y - 16), (170, y), (150, 110), (-150, 110)], True), c, INK, 1.5), size=1).swing("x", 12, 1.8, q) for y, c, q in ((20, "#5d8bc4", 0), (54, "#2b4fa0", .4))])
    s.add(thought(725, 262, drown, t=a + .3, s=.82))
    s.cam((0, 60, 30, 1.24), (a, -30, 30, 1.18), (s.D, -40, 0, 1.24))

    # Kamus strikes him down
    s = f.shot(1, 2, 3)
    s.add(sky("storm"), drift(170, 1.1, 300, 14, c="#dfe3ec", c2="#59657f"), *sand)
    armies(s)
    m = s.D * .42
    man = s.add(alvay_rides(-80, 850, s=.84))
    sword(man, 0, 165, 1.15)
    man.front.hold(0, 70, -215, .1)
    man.gallop(0, m, x=570)
    foe = s.add(kamus_rides(1660, 846, s=.98))
    club = ox_mace(.92)
    foe.front.hand.add(club)
    foe.front.hold(0, 60, -220, .1)
    aim(foe.front, club, 0, -20, .1)
    foe.gallop(0, m, x=1040)
    foe.front.hold(m - .15, 110, -150, .25, IN)
    aim(foe.front, club, m - .15, 80, .25)
    s.add(flash(m + .05, .6, "#fff3c4", .4))
    man.gallop(m, s.D - m, x=1750, period=.5)
    man.rider.to(m + .08, .6, IN, r=-70, x=-190, y=120).to(m + .5, .25, o=0)
    s.add(later(dustcloud(500, 836, 320, n=30), m + .35, .2))
    s.add(Node(helmet(0, 0, 1.3), 570, 480, o=0, size=1.6).to(m + .1, .05, o=1).to(m + .1, .7, IN, y=790, x=560, r=-100))
    foe.front.hold(m + .6, 60, -222, .5)
    aim(foe.front, club, m + .6, 0, .5)
    foe.rear(m + .7, -14, .4, .2)
    s.cam((0, 0, 40, 1.12), (m, 20, 50, 1.22), (s.D, 20, 40, 1.26))

    # a string
    s = f.shot(1, 3, 6)
    s.add(sky("day"), drift(170, 1, 900, 10), *green)
    armies(s)
    a, b = s.at(1), s.at(2)
    hero = s.add(rakhsh(-260, 846, rider=True, s=.9))
    ring = coil()
    hero.front.hand.add(ring)
    hero.front.hold(0, 100, -140, .1)
    aim(hero.front, ring, 0, 0, .1)
    hero.step(0, a - .5, x=440, period=.9)
    foe = s.add(kamus_rides(1330, 846, s=.92))
    club = ox_mace(.92)
    foe.back.hand.add(club)
    foe.back.hold(0, -10, -110, .1)
    aim(foe.back, club, 0, -24, .1)
    foe.step(.6, a - 1.2, x=1110)
    hero.front.hold(a - .5, 108, -176, .5)
    aim(hero.front, ring, a - .5, 0, .5)
    foe.head.talk((a, s.D - .2))
    foe.front.hold(a - .1, 116, -150, .4).hold(b, 30, -96, .4)
    foe.rider.swing("y", 6, .32, 0, b - .1, s.D)
    foe.head.to(b - .1, .3, r=-12)
    s.cam((0, -80, 40, 1.14), (a - .3, -20, 20, 1.16), (a + .4, -10, 10, 1.2), (s.D, -10, 0, 1.26))

    # the lasso flies
    s = f.shot(1, 6, 8)
    s.add(sky("day"), drift(170, 1, 900, 10), *green)
    armies(s)
    a = s.at(1)
    foe = s.add(kamus_rides(1130, 846, s=.88))
    foe.back.hold(0, 24, -110, .1)
    hero = s.add(rakhsh(440, 846, rider=True, s=.9))
    ring = whirl()
    hero.front.hand.add(ring)
    hero.front.hold(0, 44, -214, .1)
    aim(hero.front, ring, 0, 0, .1)
    hero.gallop(0, 1.1, x=520)
    t = 1.15
    hero.front.hold(t - .2, 118, -150, .22, IN)
    ring.to(t, .05, o=0)
    x0, y0 = hand(hero, 122, -145)
    x1, y1 = hand(foe, 0, -146)
    s.add(Node(double(cr([(-70, 0), (0, -32), (70, 0), (0, 32)], True)), x0, y0, o=0, s=.5, size=1.3).to(t, .03, o=1).to(t + .03, .45, LINEAR, x=x1, y=y1 - 20, s=1, r=20).to(t + .5, .06, o=0))
    foe.rider.add(noose(-90, o=0).to(t + .46, .06, o=1))
    foe.rider.to(t + .5, .3, r=9).to(a, .3, r=16)
    foe.front.hold(t + .5, 50, -140, .3)
    foe.back.hold(t + .5, 50, -110, .3)
    foe.head.to(t + .6, .3, r=-8)
    foe.rear(t + .55, -12, .3, .1)
    hero.to(a - .75, .3, sx=-1)
    hero.back.hold(a - .75, -56, -140, .4)
    hero.front.hold(a - .75, 90, -110, .4)
    hx = 520 + .9 * 56
    hero.gallop(a - .4, s.D - a + .4, x=60, period=.46)
    hero.to(a - .1, .55, OUT, y=770).to(a + .45, .5, IN, y=846)
    foe.step(a, s.D - a, x=1000, period=.6)
    y2, end = 846 - .9 * 400, s.D
    s.add(line((t, x0, y0, x0 + 30, y0), (t + .48, x0, y0, x1, y1), (a - .75, x0, y0, x1, y1), (a - .4, hx, y2, x1, y1), (a - .1, hx - 60, y2, x1, y1), (a + .45, hx - 210, y2 - 76, x1 - 30, y1), (end, 60 + .9 * 56, y2, 1000, y1)).to(t, .03, o=1))
    s.add(Eagle(980, 290, .62, -1, .5, r=-38, o=0).show(a - .5, .3).to(a - .5, s.D - a + .5, LINEAR, x=300, y=240))
    s.add(later(dustcloud(420, 850, 700, n=26), a, .2))
    s.cam((0, -40, 30, 1.12), (a - .6, 0, 30, 1.14), (s.D, -210, 10, 1.1))

    # the rope holds
    s = f.shot(1, 8)
    s.add(sky("gold"), *sand)
    armies(s)
    m, n = s.D * .3, s.D * .56
    foe = s.add(kamus_rides(1110, 846, s=1))
    foe.back.hold(0, 66, -104, .1)
    foe.front.hold(0, 84, -122, .1)
    foe.rider.add(noose(-90))
    hero = s.add(rakhsh(330, 850, rider=True, s=.96, flip=-1))
    hero.back.hold(0, -60, -140, .1)
    hero.front.hold(0, 84, -108, .1)
    hero.step(0, n, x=300, period=.5)
    hero.rider.to(0, .5, r=8)
    for i in range(4):
        foe.rider.to(.1 + i * n / 4, .4, r=-13 - i).to(.1 + (i + .55) * n / 4, .4, r=1)
    foe.head.to(.3, .5, r=-10)
    foe.step(0, n, x=1080, period=.45)
    x0, y0 = 330 + .96 * 58, 850 - .96 * 404
    s.add(line((0, x0, y0, 1100, 446), (n, x0 - 30, y0, 1070, 446), (n + .6, x0 - 80, y0, 830, 660), (n + .8, x0 - 80, y0, 800, 712), (s.D, x0 - 80, y0, 800, 712)).show(0, .01).swing("y", 3, .13, 0, 0, n))
    hero.gallop(n, .6, x=250)
    foe.rider.to(n, .6, IN, r=62, x=270, y=250).to(n + .55, .15, o=0)
    foe.to(n + .8, .3, sx=1)
    foe.gallop(n + 1, 2.4, x=2100)
    s.add(later(dustcloud(810, 836, 360, n=30), n + .5, .15).to(n + 1.6, .5, o=0))
    down = s.add(kamus_down(805, 836, o=0).show(n + .55, .15))
    down.head.to(n + .8, .7, r=14)
    down.hold.swing("r", 2, .5, 0, n + .6, n + 1.6)
    hero.to(n + .9, .3, sx=1)
    hero.back.hold(n + .9, 60, -140, .3)
    s.cam((0, -90, 30, 1.12), (m, -90, 10, 1.16), (n, -110, 30, 1.18), (s.D, -190, 50, 1.26))

    # fear in the camp
    s = f.shot(2, 0, 1)
    s.add(sky("night"), twinkle(), moonlight(560, 170), far_hills(more.NIGHT, 420, .3, 35), meadow(640, "#7f9a88", "#4f7468"), *camp)
    s.add(candle(1010, 800, 1))
    lord = s.add(chief(880, 830, front=(16, -124)))
    lord.hold.swing("x", 1.8, .18, 0, .6, s.D)
    lord.lean(.8, -7, .5)
    for i, x in enumerate((1090, 1220)):
        g = s.add(noble(x, 826, 1 + i * 2, flip=-1, front=(12, -130)))
        g.hold.swing("x", 1.6, .16, i * .3, 0, s.D)
        g.head.to(.4 + i * .3, .4, r=10)
    lad = s.add(soldier(330, 830, 1, s=1.02, front=(56, -112), back=(44, -100)))
    lost = Node(helmet(0, 0, 1.15), size=1.4)
    lad.front.hand.add(lost)
    aim(lad.front, lost, 0, 0, .1)
    lad.walk(0, 1.5, x=640, pace=.4)
    lad.lean(1.6, 12, .5)
    lad.talk((1.5, s.D - .2))
    s.cam((0, 0, 40, 1.16), (s.D, 30, 40, 1.34))

    # Piran comes to Rostam
    s = f.shot(2, 1, 3)
    s.add(sky("dusk"), drift(170, 1, 900, 10), *green, tent_, flag(400, 740, 270, "#2f7a56"))
    a = s.at(1)
    horse = s.add(rakhsh(300, 800, s=.74))
    horse.hold.swing("sy", .012, 1.4)
    hero = s.add(rostam(590, 836, s=1.18, front=(34, -106)))
    old = s.add(piran(1480, 836, flip=-1))
    old.head.at["r"] = 9
    old.walk(0, a - 1.2, x=930)
    old.front.hold(a - 1.3, 14, -126, .5)
    old.lean(a - 1.1, 15, .5).lean(a - .2, 0, .5)
    hero.front.hold(a - 1.2, 20, -126, .5)
    hero.talk((a, s.D - .3))
    hero.front.hold(a, 84, -156, .5).hold(a + (s.D - a) * .62, 94, -122, .5)
    hero.back.hold(a + (s.D - a) * .62, 70, -112, .5)
    s.add(thought(765, 262, siavash(0, 96, s=.72), t=a + .3, s=.9))
    s.cam((0, 90, 40, 1.14), (a, -30, 30, 1.2), (s.D, -30, 10, 1.32))

    # his own family
    s = f.shot(2, 3)
    s.add(sky("red"), *sand)
    hero = s.add(rostam(500, 836, s=1.3, front=(34, -106)))
    old = s.add(piran(940, 836, s=1.36, flip=-1))
    old.head.to(.1, .9, r=17)
    old.head.shut(1.1, 2.2)
    old.lean(.2, 5, .8)
    old.front.hold(.4, 10, -122, .8)
    guilty = [garsivaz(-70, 100, s=.64), Person(66, 100, "#2b4fa0", "#5a1f2b", "helmet", "#241914", s=.64, flip=-1, front=(30, -108))]
    s.add(thought(1210, 270, *guilty, t=1, s=.95))
    hero.head.to(1.4, .5, r=7)
    old.turn(s.D - 2, 1)
    old.walk(s.D - 1.7, 1.8, x=1130, pace=.8)
    s.cam((0, 20, 20, 1.14), (s.D - 1.6, 100, 0, 1.24), (s.D, 90, 10, 1.2))

    # arrows like rain
    s = f.shot(3, 0, 1)
    s.add(sky("storm"), drift(150, 1.2, 200, 16, c="#dfe3ec", c2="#59657f"), *sand)
    for side in (1, -1):
        for i in range(5):
            h = s.add(knight(800 - side * (1010 - i % 3 * 170), 740 + i * 28, i + (side < 0), s=.6, flip=side))
            pike = spear(210)
            h.front.hand.add(pike)
            h.front.hold(0, 96, -130, .1)
            aim(h.front, pike, 0, 72, .1)
            h.gallop(0, s.D, x=h.at["x"] + side * 520)
    t, n = 0, 0
    while t < s.D - .4:
        side = 1 if n % 2 else -1
        x = 800 + side * (n * 173 % 700)
        s.add(arrow(t, x - side * 520, 90, x, 770 + n % 4 * 22, .85, drop=14, s=1.15).to(t + 1.8, .4, o=0))
        t, n = t + .05, n + 1
    s.add(dustcloud(800, 850, 1500, n=34))
    s.cam((0, 0, 20, 1.1), (s.D, 0, 40, 1.24))

    # a forest of lances
    s = f.shot(3, 1, 2)
    s.add(sky("red"), *sand, reeds(-160, 340, 18, 1), reeds(1260, 1760, 18, 2))
    hero = s.add(rakhsh(800, 850, rider=True, s=.96))
    sword(hero, 0, 165, 1.35)
    hero.front.hold(0, 60, -220, .1)
    hits = (s.D * .36, s.D * .66)
    top = G(more.spear(0, 0, 84, 0), "scale(1.35)").replace("#a8743f", "#c98f4a")
    for k, side in enumerate((1, -1)):
        for i in range(10):
            x, y = 800 + side * (640 - i * 34), 820 - i % 3 * 24
            if i % 2 == 0:
                m = s.add(soldier(x + side * 44, y + 10, i // 2 + k, s=.96, flip=-side, front=(46, -110)))
                m.walk(0, .9, x=x + side * 14, pace=.4)
                m.lean(hits[k] + .1, -13, .3)
            r = -side * (26 + i * 2.4)
            head = Node(top, 0, -230, size=1.6).to(hits[k] + i * .03, .25, OUT, x=side * (30 + i * 6), y=-330 - i % 3 * 30).to(hits[k] + i * .03 + .25, .6, IN, x=side * (60 + i * 12), y=20).to(hits[k] + i * .03, .85, LINEAR, r=side * (90 + i * 23)).to(hits[k] + 1.3, .4, o=0)
            s.add(Node(P("M0 0V-230", "none", INK, 8) + P("M0 0V-230", "none", "#c98f4a", 5), x + side * 60, y - 60, r=r, size=1.2, kids=[head]).to(0, .9, x=x - side * 6))
    for k, side in enumerate((1, -1)):
        t = hits[k]
        hero.to(t - .7, .3, sx=side)
        hero.front.hold(t - .5, 30, -224, .3).hold(t - .08, 126, -130, .22, IN).hold(t + .5, 60, -220, .4)
        hero.rear(t - .4, -13, .3, .1)
        s.add(Node(P(cr([(0, -190), (150, -120), (210, 30), (120, -70), (0, -150)], True), "#ffffff", "none", 0, .75), 800 + side * 90, 500, sx=side, o=0, size=1).to(t, .05, o=1).to(t + .08, .3, o=0))
    hero.head.talk((hits[1] + .6, s.D - .2))
    s.add(dustcloud(800, 850, 900, n=24))
    s.cam((0, 0, 10, 1.1), (hits[0], 40, 0, 1.2), (hits[1], -40, 0, 1.2), (s.D, 0, 10, 1.26))

    # the deer
    s = f.shot(3, 2)
    s.add(sky("day"), drift(150, 1, 300, 12), *green)
    s.add(flag(1010, 700, 260, PURPLE, seed=2), flag(1480, 700, 260, "#c4382f", seed=3))
    for i in range(4):
        s.add(soldier(960 + i * 170, 720 + i % 2 * 12, i, s=.74, flip=-1))
    a = s.at(2)
    big = s.add(white_elephant(1270, 806, 1.16))
    hero = s.add(rakhsh(250, 850, rider=True, s=.92))
    hero.hold.swing("sy", .01, 1.3)
    ring = coil()
    hero.back.hand.add(ring)
    hero.back.hold(0, -34, -110, .1)
    aim(hero.back, ring, 0, 0, .1)
    hero.head.talk((.1, a - .8))
    hero.front.hold(.1, 116, -166, .4).shake(.6, a - 1, 9, .7).hold(a - .3, 84, -100, .6)
    big.lord.front.hold(a - 1.5, 80, -124, .5).hold(a, 56, -84, .5)
    big.lord.head.to(a - 1.6, .4, r=6)
    sent = s.add(noble(1010, 832, 3, s=1.08, flip=-1))
    sent.walk(a - 1.2, 1.4, x=720, pace=.36)
    sent.talk((a + .2, s.D - .3))
    sent.front.hold(a + .3, 76, -146, .5).shake(a + .8, s.D - .5, 10, .8)
    deer = Node(None, kids=[Node(episodes.gazelle(), 0, 96, size=1.1).swing("y", 13, .6).swing("r", 6, .6, .25)])
    s.add(thought(610, 262, deer, t=a + .5, s=.85))
    s.cam((0, -110, 30, 1.2), (a - 1.4, 70, 20, 1.12), (a, 0, 10, 1.14), (s.D, -30, 10, 1.18))

    # from the ivory throne
    s = f.shot(4, 0, 2)
    s.add(sky("storm"), drift(150, 1.2, 300, 16, c="#dfe3ec", c2="#59657f"), *green)
    a = s.at(1)
    for i in range(5):
        g = s.add(soldier(860 + i * 150, 716 + i % 2 * 12, i, s=.72, flip=-1))
        g.turn(a - .6 + i * .1, 1)
        g.walk(a - .2 + i * .1, 3, x=g.at["x"] + 500, pace=.3)
    big = s.add(white_elephant(1180, 810, 1.26))
    big.hold.swing("y", 3, 1.4)
    hero = s.add(rakhsh(-240, 850, rider=True, s=.94))
    ring = whirl()
    hero.front.hand.add(ring)
    hero.front.hold(0, 44, -214, .1)
    aim(hero.front, ring, 0, 0, .1)
    hero.gallop(0, a - .1, x=460, ease=OUT)
    big.lord.front.hold(a - 1.4, 40, -150, .5)
    big.lord.back.hold(a - 1.4, -40, -150, .5)
    t = a + .5
    hero.front.hold(t - .2, 118, -170, .22, IN)
    ring.to(t, .05, o=0)
    x0, y0 = hand(hero, 122, -168)
    x1, y1 = 1180 + 1.26 * 20, 810 - 1.26 * (214 + .92 * 104)
    s.add(Node(double(cr([(-70, 0), (0, -32), (70, 0), (0, 32)], True)), x0, y0, o=0, s=.5, size=1.3).to(t, .03, o=1).to(t + .03, .45, LINEAR, x=x1, y=y1, r=-20).to(t + .5, .06, o=0))
    big.lord.hold.add(noose(-104, .7, o=0).to(t + .46, .06, o=1))
    p = t + 1.3
    big.lord.lean(t + .55, 10, .3)
    big.lord.to(p, .1, o=0)
    fall = s.add(chief(x1, 810 - 1.26 * 214, seated=True, s=1.16, o=0, front=(40, -96), back=(-30, -80)))
    fall.hold.add(noose(-104, .7))
    fall.to(p - .02, .06, o=1).to(p + .02, .4, OUT, x=1010, y=560, r=-16).to(p + .42, .45, IN, x=860, y=838, r=0)
    fall.head.to(p + 1, .6, r=14)
    x2, y2 = x0 - 90, y0
    s.add(line((t, x0, y0, x0 + 30, y0), (t + .48, x0, y0, x1, y1), (p, x0, y0, x1 - 10, y1), (p + .42, x2 + 40, y2, 990, 440), (p + .87, x2, y2, 850, 718), (s.D, x2, y2, 850, 718)).to(t, .03, o=1))
    hero.step(p, .9, x=370, period=.4)
    s.add(later(dustcloud(870, 838, 320, n=26), p + .8, .15))
    s.add(Node(crown(0, 0, 1.35), x1, 330, o=0, size=1.6).to(p + .1, .05, o=1).to(p + .1, .9, IN, x=1010, y=806, r=-200))
    fall.head.art = G(looks(-142, "none", "#8d8478", hair="#6f675e"), "translate(-1 148)")
    s.cam((0, -60, 20, 1.12), (a, 30, 0, 1.14), (p, 60, -20, 1.24), (s.D, -20, 30, 1.2))

    # a black wind
    s = f.shot(4, 2)
    s.add(sky("storm"), *sand)
    for i in range(4):
        s.add(Node(cloud(0, 0, 1.7, 1, "#2b2a3a", "#6b668f"), -500 + i * 330, 110 + i % 2 * 90, size=1, depth=.5).to(0, s.D, LINEAR, x=100 + i * 480))
    s.add(flag(1290, 730, 280, PURPLE).to(.6, .9, IN, r=74), flag(420, 720, 260, "#2b2630").to(1, .9, IN, r=78))
    s.add(white_elephant(120, 760, .82, flip=1, ruler=False).walk(0, s.D, x=640, pace=.6))
    for i in range(7):
        g = s.add(knight(-220 + i * 210, 770 + i * 37 % 80, i, s=.62))
        g.gallop(.1 * (i % 3), s.D, x=g.at["x"] + 900)
        g.rider.at["r"] = 10
    for i in range(5):
        g = s.add(soldier(120 + i * 270, 846 - i % 2 * 16, i, s=.88, front=(60, -140)))
        g.lean(0, 13, .2)
        g.walk(0, s.D, x=g.at["x"] + 520, pace=.28)
    s.add(Node(None, dust=dict(n=130, box=[-500, 120, 1300, 880], vx=560, vy=-12, sway=26, life=1.5, size=[4, 17], colors=["#1b182666", "#3b345066", "#5a4a4a55"])))
    s.wash("#120e1c", (0, .05), (s.D * .6, .36), (s.D, .42))
    s.cam((0, -40, 30, 1.1), (s.D, 90, 30, 1.2))

    # they wash and give thanks
    s = f.shot(5, 0, 1)
    s.add(sky("dusk"), sun(1180, 200, .9), *green)
    m = s.D * .48
    men = [soldier(330, 756, 0, s=1.02, seated=True), soldier(560, 760, 1, s=1.02, seated=True), rostam(830, 762, s=1.2, seated=True), soldier(1090, 760, 2, s=1.02, seated=True, flip=-1), soldier(1300, 756, 4, s=1.02, seated=True, flip=-1)]
    for i, p in enumerate(men):
        s.add(p)
        q = i * .12
        p.front.hold(0, 64, -34, .05)
        p.back.hold(0, 44, -34, .05)
        p.lean(0, 12, .05)
        p.front.hold(.3 + q, 34, -128, .5).hold(1.1 + q, 58, -44, .4)
        p.back.hold(.3 + q, 18, -124, .5).hold(1.1 + q, 40, -44, .4)
        p.lean(m + q, 0, .5)
        p.front.hold(m + q, 62, -172, .7)
        p.back.hold(m + q, -56, -172, .7)
        p.head.to(m + q, .6, r=-9)
    s.add(water(752, 260))
    s.add(Node(None, 830, 520, o=0, glow=[420, "#fff0b055"]).to(m, 1, o=1))
    s.cam((0, 0, 60, 1.14), (s.D, 10, 30, 1.24))

    # a hill of treasure
    heap = pile()
    s = f.shot(5, 1, 3)
    s.add(sky("dawn"), drift(150, 1, 200, 10), *green)
    a = s.at(1)
    s.add(Node(heap, 1010, 800, size=1.1))
    s.add(*[Node(None, x, y, glow=[60, "#ffffffbb"]).swing("s", .6, 1.3 + i * .3, i * .3) for i, (x, y) in enumerate(((930, 520), (1190, 640), (800, 690), (1060, 470), (1330, 740)))])
    carry = s.add(soldier(1720, 834, 2, s=1.02, flip=-1, front=(58, -110), back=(46, -104)))
    carry.front.hand.add(Node(more.box(0, 0, 84, 50), 10, 0, r=70, size=1.3))
    carry.walk(0, a, x=1390, pace=.5)
    lad = s.add(soldier(560, 834, 1, s=1.02, front=(58, -110), back=(46, -104)))
    lad.front.hand.add(Node(crown(0, 0, 1.7), 8, 0, r=70, size=1.4))
    lad.walk(0, a * .6, x=700, pace=.45)
    lad.lean(a * .65, 16, .5)
    hero = s.add(rostam(-60, 838, s=1.24, front=(34, -106)))
    hero.walk(a * .45, a * .75, x=400, pace=.55)
    hero.head.to(a + .5, .8, r=-10).to(a + 1.8, .8, r=5)
    hero.front.hold(a + 1.3, 26, -128, .7)
    s.cam((0, 200, -90, 1.5), (a, 20, 20, 1.14), (s.D, -40, 10, 1.22))

    # from one hand to another
    s = f.shot(5, 3, 5)
    s.add(sky("gold"), *green)
    a = s.at(1)
    s.add(Node(heap, 180, 790, s=.86, size=.95))
    hero = s.add(rostam(560, 838, s=1.36, front=(34, -106)))
    hero.talk((.1, s.D - .4))
    hero.front.hold(.1, 88, -150, .5).hold(a, 74, -118, .5).hold(a + 1.6, 92, -156, .5)
    row = [Person(-190, 96, "#8a2433", "#c98f28", "turban", "#f7f3ea", s=.72, front=(60, -118)), Person(0, 96, "#2b4fa0", None, "turban", "#4a3626", s=.72, front=(60, -118), back=(-60, -118)), Person(190, 96, "#2f7a56", "#f0c25a", "turban", None, s=.72, flip=-1, front=(60, -118))]
    gem = Node(crown(0, 0, 1.5), -140, 2, size=1.6)
    gem.to(.8, .5, x=-54).to(1.7, .7, x=50, y=2).to(2.7, .5, x=140)
    s.add(thought(1070, 330, *row, gem, t=.1, s=1.15).to(a - .3, .4, o=0))
    miser, heir = Person(-90, 96, "#8a2433", "#c98f28", "turban", "#f7f3ea", s=.8, front=(66, -70)), Person(110, 96, "#2f7a56", "#f0c25a", "turban", None, s=.8, flip=-1, o=0)
    coins = Node(more.box(0, 0, 96, 50) + "".join(C(-36 + i % 5 * 18 + i // 5 * 9, -34 - i // 5 * 15, 9, GOLD, INK, 1) for i in range(12)), 10, 96, size=1.4)
    miser.front.hold(a + .4, 66, -60, .4).hold(a + 1, 40, -110, .4).hold(a + 1.5, 66, -60, .4)
    h = a + (s.D - a) * .5
    miser.to(h - .4, .6, o=0)
    heir.to(h, .5, o=1)
    heir.front.hold(h + .4, 74, -150, .5)
    heir.back.hold(h + .4, -60, -150, .5)
    s.add(thought(1070, 330, miser, coins, heir, t=a, s=1.15))
    s.cam((0, 30, 20, 1.14), (s.D, 60, -10, 1.24))

    # all of it for the king
    s = f.shot(5, 5)
    s.add(sky("dawn"), sun(330, 240, 1.2), *green)
    for i, (beast, x) in enumerate(((white_elephant(780, 800, .98, ruler=False), 780), (camel(1130, 806, 1, -1, "#1f6f78"), 1130), (camel(1420, 806, 1, -1, "#a8396b"), 1420), (elephant(1790, 800, .9, -1, "#c98f28", more.box(-10, -196, 120, 64)), 1790))):
        s.add(beast.walk(0, s.D, x=x - 620))
        s.add(soldier(x - 190, 836, i + 1, s=.96, flip=-1).walk(0, s.D, x=x - 810, pace=.6))
    hero = s.add(rostam(1130, 842, s=1.36, flip=-1, front=(34, -106)))
    hero.front.hold(.5, 60, -216, .6).shake(1.1, s.D - 1.4, 13, .8)
    hero.head.to(s.D - 1.2, .6, r=6)
    ruler = Node(None, kids=[seat(0, 110, "#1f6f78", s=.62), khosrow(0, 86, s=.62, seated=True)])
    s.add(thought(600, 262, ruler, t=.9, s=.95))
    s.cam((0, 60, 30, 1.14), (s.D, -40, 10, 1.24))
    return f
