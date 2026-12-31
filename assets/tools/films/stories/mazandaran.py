"""Kavus and the song of Mazandaran: how the king was tempted, and how his army went blind."""
import episodes
from bahram_dragon import hidden
from bozorgmehr import cup
from cast import *
from hushang import smoke
from puladvand import kettle
from seven_labours import lute
from sets import *
from siavash_turan import city
from stage import Film

GREEN = [("#cfe6c0", "#7fb07a", "#3f7a4a"), ("#e2e6b0", "#a9bd6a", "#6f8a3a"), ("#c0e0d0", "#6fae98", "#2f6f60")]
DARK = [("#8d86a8", "#5d5580", "#3a3358"), ("#7f95b5", "#4d5f80", "#2e3d5a"), ("#a98aa8", "#6a4a6a", "#432c46")]
CROWD = [("#8a6a5a", "#4a3020", "#3b2016", "#2a1a12", "#2f7a56"), ("#7f93a8", "#3f5066", "#26303f", "#1b2230", "#a8396b"), ("#9a8f5f", "#5a5230", "#3b3518", "#2a2612", "#7a559c"), ("#a87a6a", "#6a3a30", "#4a1f1a", "#2f1512", "#1f6f78")]


def demon(x, y, n=0, s=.7, flip=1, **k):
    """One of the demons of Mazandaran, smaller and darker than the White Div."""
    return Div(x, y, s, flip, *CROWD[n % 4], **k)


def lord(x, y, hat="crown", **k):
    """The King of Mazandaran."""
    return Person(x, y, "#3b2a4a", "#2f7a56", hat, "#1b1420", **{"motif": "#f0c25a", "skin": "#d9ab84", "s": 1.1, **k})


def minstrel(x, y, **k):
    p = Person(x, y, "#d9762b", "#7a559c", "turban", None, **{"s": 1.08, "hatc": "#1f6f78", **k})
    return p


def turned(arm, deg):
    """How far a thing in this hand must turn to point deg from upright, once the arm has come to rest."""
    return deg - arm.now("r") - arm.lower.now("r")


def hold_spear(arm, deg=4, l=190):
    """Puts a spear into a hand, upright."""
    arm.hand.add(extra(more.spear(0, 90, l + 90, 0), r=turned(arm, deg)))


def crystal_seat(x, y, s=1.15):
    """The golden throne of Kavus, on blocks of crystal."""
    feet = "".join(P(f"M{a - 15} 0H{a + 15}L{a + 21} 30H{a - 21}Z", lg("#ffffff", "#c6e8f1", "#7fb4cc"), INK, 1.5) + P(f"M{a - 15} 0l7 14l-13 16M{a + 15} 0l-7 14l13 16M{a - 8} 14h16", "none", "#3f7f9a", 1.2) for a in (-108, -36, 36, 108))
    shine = [Node(P("M0 -13L3 -3L13 0L3 3L0 13L-3 3L-13 0L-3 -3Z", "#ffffff", "none", 0), a, 10, size=1.4).swing("s", .7, 1.9 + i * .3, i * .3) for i, a in enumerate((-100, 40, 112))]
    return Node(more.throne(200, 214, "#8a2433"), x, y, s=s, size=1.4, kids=[Node(feet, size=1.6), *shine])


def roses(x, y, h=120, seed=1, **k):
    """A bush of roses."""
    r, o = random.Random(seed), ""
    for i in range(46):
        a, d = r.uniform(3.2, 6.2), r.uniform(.2, 1)
        X, Y = math.cos(a) * h * .62 * d, math.sin(a) * h * d
        o += P(f"M0 0Q{X * .3:.0f} {Y * .7:.0f} {X:.0f} {Y:.0f}", "none", "#3f6a45", 1.6) if i < 12 else P(f"M{X:.0f} {Y:.0f}q-11 -7 -6 -20q15 4 6 20Z", r.choice(["#5f9a5a", "#4f8a5a", "#7fae5a"]), INK, .8)
    for i in range(15):
        a, d = r.uniform(3.3, 6.1), r.uniform(.45, .98)
        o += flower(math.cos(a) * h * .6 * d, math.sin(a) * h * d - 6, h * .085, r.choice(["#c8374a", "#e58a97", "#fff3f0"]), "#f0c25a", 7)
    return Node(o, x, y, size=1.2, **k)


def tents(y=700, d=.8):
    """The camp of Kavus."""
    row = ((-60, .74, "#2b4fa0", "#f0c25a"), (330, .66, "#2f7a56", "#d9762b"), (640, .7, "#7a559c", "#f0c25a"), (960, .66, "#d9762b", "#1f6f78"), (1290, .76, "#2b4fa0", "#c4382f"), (1620, .7, "#2f7a56", "#f0c25a"))
    return Node("".join(more.tent(x, y + (i % 2) * 24, z, a, b) for i, (x, z, a, b) in enumerate(row)), depth=d, size=.95)


def kings_tent(x, y=770, s=1.5):
    return extra(more.tent(0, 0, 1, "#8a2433", "#c98f28"), x, y, s, size=1.6)


def paradise(d=.85):
    """The town of Mazandaran, white and turquoise among gardens."""
    o = cypress(-560, 0, 250) + blossom(-430, 10, 230, seed=4) + cypress(450, 6, 260) + blossom(570, 6, 240, seed=8)
    return Node(o, 820, 690, depth=d, size=.95, kids=[city(0, 0, 1.05)])


def film():
    f = Film("mazandaran", "#2f5a3a")
    court = dict(a="#1f6f78", b="#d9762b")
    # places that are seen again
    green, dark, dim = far_hills(GREEN, 420, .35, 3), far_hills(DARK, 435, .35, 35), far_hills(more.NIGHT, 440, .35, 31)
    blue, rose = far_hills([ROCK[4], ROCK[2]], 430, .35, 33), far_hills([ROCK[0], ROCK[3]], 430, .33, 15)
    palace, camp_, carpet = hall(560, **court), tents(700), rug(800, 700, 1100, 190)
    house = [*hall(560, a="#2b4fa0", b="#c98f28", bg="#f6e7cc", arch=(1080, 330, 420), windows=(320,)), rug(760, 710, 1000, 180, "#1a3277", "#7c1f2c")]

    # the throne with the crystal feet
    s = f.shot(0, 0, 3)
    s.add(*palace, carpet, crystal_seat(800, 742, 1.2))
    a = s.at(1)
    kavus = s.add(king(800, 697, seated=True, s=1.2, front=(60, -96), back=(-54, -70)))
    kavus.front.hand.add(cup())
    kavus.front.hold(1.2, 30, -168, .8).hold(2.6, 66, -100, .7)
    kavus.head.to(1.4, .6, r=-8).to(2.5, .5, r=0)
    kavus.talk((a, s.D - .5))
    kavus.back.hold(a, -84, -150, .6).hold(s.D - 1.2, -54, -80, .6)
    kavus.head.to(a, .5, r=-7).to(a + 1.6, .6, r=5)
    for i, (x, fl) in enumerate(((250, 1), (440, 1), (1240, -1), (1430, -1))):
        n = s.add(noble(x, 806 + (i % 2) * 22, (0, 3, 5, 1)[i], seated=True, s=1.05, flip=fl, front=(54, -84), back=(-34, -70)))
        n.front.hand.add(cup())
        n.front.hold(2 + i * .5, 84, -150, .6).hold(3.6 + i * .4, 40, -150, .6).hold(5 + i * .3, 56, -84, .6)
        n.nod(a + 2 + i * .2, 10, .4)
    maid = s.add(lady(1660, 846, 4, s=1.1, flip=-1))
    maid.back.hand.add(extra(scenes.ewer(0, 0, 1, "#c98f28"), 0, 34, .9))
    maid.walk(.4, 3.4, x=1050)
    maid.front.hold(4, 60, -120, .6)
    s.cam((0, 0, 200, 1.75), (3.6, 0, 70, 1.3), (s.D, 0, 40, 1.12))

    # a stranger at the door; his shadow has horns
    s = f.shot(0, 3)
    s.add(*hall(560, arch=(980, 360, 440), windows=None, **court))
    s.add(curtain(700, 1, 460, "#8a2433"), curtain(1260, -1, 460, "#8a2433"))
    a = s.at(1)
    shade = Node(P(cr([(-110, 330), (-150, 60), (-100, -40), (-46, -70), (-60, -120), (-40, -170), (0, -184), (40, -170), (60, -120), (46, -70), (100, -40), (150, 60), (110, 330)], True), "#1b1730", "none", 0) + "".join(P(rib([(q * 30, -160), (q * 82, -200), (q * 80, -260), (q * 50, -290)], [17, 14, 9, 0], 16), "#1b1730", "none", 0) for q in (-1, 1)) + C(-20, -124, 7, "#f9d35c") + C(22, -124, 7, "#f9d35c"), 390, 450, s=.7, o=0, size=1)
    s.add(shade.to(a, 1.2, o=.62).swing("r", 3, 3).swing("sx", .05, 2.4))
    guard = s.add(soldier(1330, 806, 1, s=1.1, flip=-1))
    hold_spear(guard.back)
    man = s.add(minstrel(1010, 700, s=.92, flip=-1, front=(26, -112), back=(44, -130)))
    man.hold.kids.insert(3, lute(18, -112, 46, .95))
    man.walk(.1, 2.6, x=800, y=812, s=1.12, pace=.5)
    guard.front.hold(1, 96, -150, .5)
    man.lean(3, 16, .6).lean(a - .3, 0, .6)
    man.head.to(a + .2, .7, r=-6)
    man.front.shake(a, s.D, 8, .5)
    s.cam((0, 120, 40, 1.2), (a - .4, 20, 60, 1.24), (s.D, -140, 60, 1.36))

    # what he sings of
    s = f.shot(1, 0, 2)
    s.add(sky("day"), sun(1180, 170), drift(160, 1, 250, 12), drift(250, .7, 900, 9))
    s.add(green)
    s.add(Node(P(cr([(760, 520), (800, 560), (700, 610), (860, 670), (640, 740), (520, 1040), (980, 1040), (960, 780), (1080, 680), (960, 610), (900, 560), (860, 520)], True), lg("#d9ecf6", "#8fb9da"), "#4b5f74", 2), depth=.9, size=.8))
    s.nodes.insert(5, meadow(560, "#bfe3a0", "#7fba74", depth=.9))
    a = s.at(1)
    b = s.D - 1.5
    for i in range(3):
        s.add(Node("".join(P(f"M{-60 + k * 44} {(k % 2) * 16}q16 -8 32 0", "none", "#f4fbff", 2.4) for k in range(4)), 770 + i * 14, 660 + i * 80, depth=.9, size=1).swing("x", 22, 3 + i * .6, i * .3))
    s.add(trees(("cypress", 380, 690, 330), ("blossom", 180, 700, 380), ("cypress", 1240, 690, 340), ("blossom", 1430, 700, 390), depth=.9))
    s.add(roses(470, 730, 150, 2), roses(1090, 750, 140, 5), roses(1340, 820, 170, 7))
    deer = s.add(Node(None, 1150, 700, sx=-1, kids=[Node(episodes.gazelle(), 0, 0, size=1.1)], s=.9))
    deer.to(a, 3, LINEAR, x=1000).swing("y", 9, .6, 0, a, a + 3)
    singer = s.add(minstrel(420, 850, seated=True, s=1.12, front=(20, -70), back=(48, -108)))
    singer.hold.kids.insert(3, lute(16, -72, 48, .95))
    singer.front.shake(.2, s.D, 13, .42)
    singer.talk((.4, s.D - .4))
    singer.hold.swing("r", 2, 1.7)
    girls = [s.add(lady(1660 + i * 130, 830 - i * 24, (0, 2)[i], flip=-1, s=1.04)) for i in range(2)]
    for i, g in enumerate(girls):
        g.walk(a - .6, 3.4, x=970 + i * 200, pace=.5)
        g.front.hold(a + 3.2 + i * .3, 60, -190, .7).shake(a + 4, s.D, 10, .9)
        g.back.hold(a + 3.2 + i * .3, -60, -170, .7)
        g.hold.swing("r", 5, 1.7, i * .4, a + 3, s.D)
    s.add(petals(800, 180, 1600, 40))
    s.cam((0, -200, 60, 1.35), (a, -60, 30, 1.14), (b, 70, 30, 1.16), (s.D, 120, 70, 1.3))

    # "We will march!"
    s = f.shot(1, 2, 4)
    s.add(*palace, carpet, crystal_seat(760, 742, 1.2))
    a = 1.2
    kavus = s.add(king(800, 800, s=1.22, front=(40, -110)))
    kavus.talk((.3, a - .2), (a, s.D - .4))
    kavus.front.hold(.2, 80, -170, .4).hold(a, 70, -240, .4).shake(a + .5, s.D, 8, .5)
    kavus.back.hold(a, -40, -120, .5)
    kavus.walk(a - .5, .7, x=870, y=816, pace=.35)
    singer = s.add(minstrel(330, 826, seated=True, s=1.08, front=(20, -70), back=(48, -108)))
    singer.hold.kids.insert(3, lute(16, -72, 48, .95))
    singer.head.to(a, .6, r=-8)
    for i, x in enumerate((1230, 1410)):
        n = s.add(noble(x, 822 + i * 14, (5, 1)[i], s=1.08, flip=-1))
        n.head.to(a + .6 + i * .2, .4, r=10)
    s.add(Node(cup().art, 960, 842, r=78, s=1.1, size=1.6))
    s.cam((0, 0, 50, 1.3), (s.D, 50, 90, 1.62))

    # they turn pale
    s = f.shot(1, 4)
    s.add(*hall(560, arch=None, windows=(500, 1100), **court))
    a = 2.4
    men = [s.add(noble(x, 816 + (i % 2) * 20, n, s=1.16, flip=fl)) for i, (x, n, fl) in enumerate(((330, 0, 1), (580, 2, 1), (1020, 3, -1), (1260, 5, -1)))]
    # what they think of
    s.add(thought(800, 330, Node(None, kids=[Div(0, 100, .46, -1)]), t=.6, s=.86, light="#5d558077"))
    for i, m in enumerate(men):
        m.head.to(.5 + i * .25, .4, r=8)
        m.front.hold(.8 + i * .3, 22, -158, .6)
        m.hold.swing("x", 1.6, .2, i * .2, 1, a)
        m.head.to(a + i * .1, .4, r=-5).to(a + .7 + i * .1, .4, r=8)
    men[1].turn(a, -1)
    men[2].turn(a + .3, 1)
    s.cam((0, 0, 40, 1.12), (s.D, 0, 70, 1.3))

    # a fast camel
    s = f.shot(2, 0, 1)
    s.add(sky("dusk"), drift(170, 1, 900, 12), rose, ridge([(-240, 600), (200, 560), (560, 620), (1000, 580), (1400, 620), (1860, 570)], .6, 320, 90, [ROCK[1], ROCK[0]], 3), meadow(700, *SAND, step=92))
    beast = camel(-200, 830, 1.2, cl="#1f6f78", load=False)
    rider = Person(-6, -172, "#d9762b", "#2f7a56", "turban", "#241914", seated=True, s=.86, front=(60, -96), back=(40, -90))
    beast.hold.add(rider)
    s.add(beast)
    beast.walk(0, s.D + .4, x=1500, pace=.52)
    s.add(dustcloud(-260, 836, 240).to(0, s.D + .4, LINEAR, x=1440))
    s.cam((0, -200, 30, 1.15), (s.D, 170, 30, 1.15))

    # old Zal hears it
    s = f.shot(2, 1)
    s.add(*house, seat(560, 742, "#2b4fa0", s=1.12))
    a, b = s.at(1), s.at(2)
    old = s.add(zal(560, 700, seated=True, s=1.14, front=(54, -76), back=(-50, -70)))
    s.add(Node(P(cr([(-70, -40), (70, -40), (52, 0), (0, 12), (-52, 0)], True), GOLD, INK, 1.8) + P("M-66 -39Q0 -24 66 -39Q0 -54 -66 -39Z", "#a9cfe6", INK, 1.2), 330, 836, size=1.4))
    rider = s.add(Person(1500, 830, "#d9762b", "#2f7a56", "turban", "#241914", s=1.1, flip=-1))
    rider.walk(0, 1.5, x=900, pace=.36)
    rider.lean(1.4, 14, .5)
    rider.talk((1.2, a - .1), (a, b - .3))
    rider.front.hold(a, 96, -150, .4).shake(a + .4, b, 12, .4)
    old.head.to(1.5, .5, r=6)
    old.front.hold(a, 40, -120, .4)
    for part in (old.front, old.back):
        part.shake(b, s.D, 7, .19)
    old.hold.swing("x", 2.6, .16, 0, b, s.D).swing("r", 1.4, .3, 0, b, s.D)
    old.front.hold(b, 18, -128, .5)
    old.head.to(b, .5, r=12)
    s.cam((0, 60, 40, 1.14), (a, 0, 60, 1.24), (s.D, -170, 80, 1.56))

    # Zal's warning
    s = f.shot(3, 0, 2)
    s.add(*palace, carpet, crystal_seat(1090, 742, 1.2))
    a, b = 2.4, s.at(1)
    kavus = s.add(king(1090, 697, seated=True, s=1.2, flip=-1, front=(56, -76), back=(-54, -70)))
    old = s.add(zal(360, 830, s=1.18))
    old.walk(0, 1.2, x=610, pace=.4)
    old.talk((.5, a - .2), (a, b - .2), (b, s.D - .3))
    old.front.hold(1.2, 80, -150, .6).hold(a, 92, -190, .5).shake(a + .6, b - .3, 9, .5).hold(b, 60, -220, .5).shake(b + .6, s.D - .3, 8, .6)
    old.back.hold(b, -50, -140, .6)
    kavus.head.to(1.5, .5, r=6).to(a + .8, .5, r=-6).to(b + .5, .5, r=4)
    kavus.back.hold(a, -40, -80, .5)
    for i, x in enumerate((130, 1420)):
        n = s.add(noble(x, 800, i * 3, s=1.06, flip=1 if i == 0 else -1))
        n.nod(a + .8, 12, .5).nod(b + 1, 12, .5)
    # the house of the demons, as he sees it
    den = Node(None, 0, 0, kids=[Node(P(cr([(-190, 90), (-170, -20), (-110, -110), (-20, -170), (60, -130), (150, -60), (190, 90)], True), lg("#5d5580", "#1b1730"), INK, 2) + P(cr([(-50, 90), (-54, 20), (0, -34), (54, 20), (50, 90)], True), "#0d0b1a", INK, 1.6) + C(-16, 26, 5, "#f9d35c") + C(14, 26, 5, "#f9d35c"), size=1.2)])
    tree = Node(G(P(rib([(0, 90), (6, 10), (-4, -60)], [15, 11, 6]), "#4a3036", INK, 1.6) + "".join(P(rib([(0, -10 - i * 14), (q * 50, -50 - i * 20), (q * (92 - i * 14), -80 - i * 26)], [8, 6, 1]), "#4a3036", INK, 1.2) for i, q in enumerate((1, -1, 1, -1))) + "".join(C(X, Y, 13, "#5a1f2b", INK, 1.4) + C(X - 4, Y - 1, 2, "#f9d35c") + C(X + 4, Y - 1, 2, "#f9d35c") for X, Y in ((86, -60), (-82, -84), (52, -118), (-48, -132), (40, -30), (-30, -50))), ""), o=0, size=1.4)
    den.to(b - .3, .4, o=0)
    tree.to(b - .1, .5, o=1)
    s.add(thought(850, 350, den, tree, t=a, s=.82, light="#8d86a877"))
    s.cam((0, -60, 50, 1.16), (a, 0, 40, 1.16), (b, -60, 50, 1.24), (s.D, -90, 60, 1.34))

    # the demons are his game
    s = f.shot(3, 2, 3)
    s.add(*hall(560, arch=(420, 330, 420), windows=(1420,), **court), carpet, crystal_seat(860, 762, 1.5))
    a = .7
    kavus = s.add(king(860, 706, seated=True, s=1.5, flip=-1, front=(56, -76), back=(-54, -70)))
    n = s.add(noble(1270, 836, 3, s=1.12, flip=-1))
    n.head.to(1, .5, r=11)
    n.nod(a + 1.4, 12, .5)
    kavus.talk((.2, s.D - .4))
    kavus.front.hold(.1, 20, -120, .4).hold(a, 104, -150, .5)
    kavus.head.to(.1, .4, r=-8).to(a, .4, r=4).to(a + 1.2, .5, r=-6)
    chase = Node(None, kids=[demon(-86, 92, 1, .4, -1, club=False).swing("y", 9, .5).swing("r", 6, .5), Horse(78, 92, .36, -1, "#e9e2d6", "#c4382f", "#b9ada0", robe="#8a2433", trousers="#c98f28", hat="crown", beard="#8d8478").gallop(0, 30)])
    s.add(thought(420, 330, chase, t=a - .2, s=1.05))
    s.cam((0, 60, 60, 1.12), (a, 30, 40, 1.12), (s.D, -30, 40, 1.2))

    # he goes with a heavy heart
    s = f.shot(3, 3)
    s.add(sky("dusk"), drift(180, 1, 800, 9), rose, Node(more.castle(-140, 700, 640, 440, "#1f6f78", "#d9762b", win=((-70, 520, 100, 150, ""), (330, 520, 100, 150, ""))), depth=.92, size=.95), meadow(670, "#d3cf9a", "#a3a878"), trees(("cypress", 700, 740, 300), ("blossom", 1450, 750, 380)))
    a = 1.2
    kavus = s.add(king(330, 810, s=1.12))
    old = s.add(zal(560, 830, s=1.16, flip=-1))
    white = s.add(Horse(1190, 850, .8, col="#e9e2d6", cloth="#2b4fa0", mane="#b9ada0"))
    old.lean(.1, 16, .7).lean(a - .3, 0, .6)
    old.head.to(.2, .6, r=12).to(a, .5, r=0)
    old.talk((a, a + 2.6))
    old.front.hold(a, 80, -140, .6).hold(a + 2.3, 34, -106, .6)
    kavus.head.to(a + 1, .5, r=-8)
    kavus.front.hold(a + 1.6, 70, -170, .5)
    old.turn(a + 2.7, 1)
    old.walk(a + 2.9, max(1.6, s.D - a - 3.2), x=1010, pace=.7)
    old.head.to(a + 3, .6, r=13)
    s.cam((0, -160, 50, 1.24), (a + 2.4, -120, 60, 1.3), (s.D, 80, 50, 1.2))

    # the drums, the march
    s = f.shot(4, 0, 1)
    s.add(sky("gold"), sun(300, 180), drift(170, 1, 700, 12), rose, meadow(660, "#d9dfa0", "#b0bf78"))
    kavus = s.add(Horse(280, 806, .78, col="#e9e2d6", cloth="#c4382f", mane="#b9ada0", robe="#8a2433", trousers="#c98f28", hat="crown", beard="#8d8478"))
    kavus.step(0, s.D + .3, x=780, period=1)
    for i in range(3):
        k = s.add(knight(20 - i * 250, 790 + (i % 2) * 22, i, s=.68))
        k.front.hand.add(flag(0, 60, 260, ("#c4382f", "#2b4fa0", "#7a559c")[i], -1))
        k.step(0, s.D + .3, x=520 - i * 250, period=1)
    for i, x in enumerate((1160, 1360)):
        s.add(kettle(x, 850, .9))
        m = s.add(soldier(x + 20, 800, i + 2, s=1.04, flip=-1))
        for q, arm in enumerate((m.front, m.back)):
            arm.hold(0, 50 if q == 0 else -12, -120, .1)
            arm.shake(0, s.D, 24, .42 + .02 * i)
    s.cam((0, 120, 60, 1.22), (s.D, -20, 50, 1.16))

    # the lovely town
    s = f.shot(4, 1, 2)
    s.add(sky("day"), drift(160, 1, 300, 12), green, paradise(), meadow(690, "#bfe3a0", "#8fbf7a"))
    s.add(smoke(600, 430, 50, 26, 34, o=0).to(.4, 1.4, o=.8), smoke(1000, 400, 50, 30, 34, o=0).to(1, 1.4, o=.8))
    for i, (x, w, h) in enumerate(((610, 90, 110), (1010, 110, 130))):
        s.add(fire(x, 460, w, h, 7, i + 2, o=0).to(.3 + i * .5, .7, o=1))
    for i in range(3):
        m = s.add(soldier(800 - i * 90, 800 + i * 16, i, s=1.04, flip=-1, front=(46, -110), back=(30, -106)))
        m.front.hand.add(Node(more.box(0, 0, 84, 50, ("#7a3b22", "#1f6f78", "#5a2a52")[i]) + "".join(C(-26 + k * 13, -80 - (k % 2) * 8, 8, (GOLD, "#c4382f", "#2b9aa8")[k % 3], INK, 1) for k in range(5)), 0, 26, size=1.3))
        m.walk(0, s.D + .2, x=430 - i * 90, pace=.6)
    beast = s.add(camel(1520, 826, 1.1, -1, "#c4382f"))
    beast.walk(0, s.D + .2, x=1160)
    folk = [s.add(Person(1230 + i * 130, 836 - i * 14, r, c, h, b, female=w, s=1.02, flip=-1, motif=None, hatc=hc)) for i, (r, c, h, b, w, hc) in enumerate((("#5f7f6a", None, "turban", "#8d8478", False, "#d9d0bc"), ("#8a6a7a", None, "veil", None, True, "#e6d9c0")))]
    for i, p in enumerate(folk):
        p.front.hold(1 + i * .3, 24, -160, .6)
        p.head.to(1.2 + i * .3, .6, r=12)
    s.cam((0, 60, 20, 1.06), (s.D, 0, 50, 1.24))

    # the king of that land sends for help
    s = f.shot(4, 2, 3)
    s.add(*hall(560, a="#3b2a4a", b="#2f7a56", bg="#cdbfa8", arch=(420, 300, 400), night=True, windows=(1440,)), rug(800, 700, 1000, 190, "#2f4a3a", "#3b2a4a"), seat(1010, 742, "#3b2a4a", s=1.2))
    boss = s.add(lord(1010, 697, seated=True, s=1.18, flip=-1, front=(56, -76), back=(-54, -70)))
    boss.talk((.3, s.D - .8))
    boss.front.hold(.4, 100, -170, .5).shake(1, s.D - 1.4, 10, .4)
    page = demon(640, 826, 1, .72, 1, club=False)
    s.add(page)
    page.pose(.8, (-30, -60), (40, -40), .5)
    page.hold.to(.8, .5, r=10).to(2.2, .4, r=0)
    page.at["sx"] = 1
    page.to(2.6, .25, sx=-1).to(2.8, 2.4, LINEAR, x=60)
    page.stamp(2.7, s.D, .5)
    for i, x in enumerate((1290, 1460)):
        g = s.add(demon(x, 800 + i * 26, i + 2, .66, -1))
        g.pose(0, (-150, 20), (30, -30))
    s.cam((0, 60, 50, 1.24), (s.D, -60, 40, 1.14))

    # the White Div on his mountain
    s = f.shot(4, 3)
    s.add(sky("storm"), drift(130, 1.2, 200, 22, c="#8d93ad", c2="#3b4568"), drift(230, 1, 1000, 18, -1, c="#8d93ad", c2="#3b4568"))
    s.add(ridge([(-240, 640), (100, 520), (420, 380), (700, 300), (980, 300), (1240, 420), (1560, 560), (1860, 640)], .8, 700, 124, DARK, 8))
    s.add(Node(P(cr([(540, 1060), (560, 740), (680, 700), (980, 690), (1180, 740), (1260, 1060)], True), lg("#7f7a9c", "#3a3358"), INK, 2) + "".join(P(f"M{600 + i * 90} {760 + (i * 37) % 60}q22 -10 50 0", "none", "#2a2140", 1.6) for i in range(7)), depth=.95, size=.8))
    a = s.at(1)
    page = s.add(demon(420, 850, 1, .62, 1, club=False))
    div = s.add(Div(900, 790, 1.12, -1))
    div.pose(.4, (-120, 20), (40, -80), .6)
    div.pose(a - .2, (-165, 14), (70, -20), .5)
    div.stamp(a, s.D, .7)
    div.head.to(.2, .5, r=8).to(a, .4, r=-8)
    page.pose(.5, (-130, -20), (-110, 20), .5)
    page.hold.swing("y", 5, .4, 0, a, s.D)
    s.add(flash(a + .1, .6, "#dfe6ff"), flash(a + .5, .4, "#dfe6ff"))
    s.cam((0, -40, 0, 1.06), (s.D, 10, 0, 1.2))

    # the cloud over the camp
    s = f.shot(5, 0, 1)
    s.add(sky("night"), twinkle(), dim, meadow(640, "#6f9a88", "#3f6a64"), camp_, kings_tent(860, 780, 1.5))
    a = 3
    for i, x in enumerate((420, 1230)):
        g = s.add(soldier(x, 836, i, s=1.06, flip=1 if i == 0 else -1))
        hold_spear(g.back)
        g.head.to(.9 + i * .3, .6, r=-14)
        g.front.hold(1.2 + i * .3, 40, -230, .6)
        g.head.shut(a + 2)
    s.add(fire(640, 846, 90, 100, 7), sparks(640, 800, 60, 200, 14))
    for i, (x, y, z) in enumerate(((300, 120, 2.4), (1300, 90, 2.6), (800, 40, 3), (120, 300, 2.2), (1500, 280, 2.3), (780, 250, 2.6))):
        s.add(Node(cloud(0, 0, 1, 1, "#4a4560", "#2a2140"), x + 1100 * (1 if x > 790 else -1), y, s=z, o=.96, size=1.3, depth=.8).to(.1 + i * .3, 2.8, x=x).swing("x", 14, 5, i * .2))
    s.wash("#0d0b1a", (0, 0), (1.5, 0), (a, .5), (s.D, .88))
    s.add(Node(None, dust=dict(n=60, box=[-100, 100, 1700, 800], vx=40, vy=-14, sway=50, life=3, size=[30, 90], colors=["#0d0b1a55", "#1b173055"]), o=0).to(a - 1, 2, o=1))
    s.cam((0, 0, 30, 1.08), (s.D, 0, 90, 1.34))

    # morning, and still dark
    s = f.shot(5, 1, 3)
    s.add(sky("dawn"), sun(1230, 210), blue, meadow(640, "#c3cfa0", "#8fa27c"), camp_, kings_tent(420, 780, 1.6))
    a = s.at(1)
    kavus = s.add(king(560, 826, s=1.2))
    kavus.head.shut(0, 1.1)
    kavus.head.to(1.1, .5, r=-8).to(3, .5, r=6)
    kavus.front.hold(1.5, 90, -170, .7).hold(3.2, 14, -206, .6).hold(a, 96, -150, .6)
    kavus.back.hold(2, 76, -120, .7).hold(a + .4, 60, -150, .6)
    kavus.head.shut(3.4)
    kavus.walk(a, 2.2, x=720, pace=.7)
    for i, x in enumerate((930, 1200, 1400, 130)):
        m = s.add(soldier(x, 806 + (i % 2) * 34, i, s=1.06, flip=(1, -1, 1, 1)[i]))
        m.head.shut(0)
        m.front.hold(1 + i * .3, 88, -160, .7)
        m.back.hold(1.3 + i * .3, 66, -130, .7)
        m.walk(1.6 + i * .3, s.D - 2 - i * .3, x=x + (70, -80, 60, 60)[i], pace=.8)
        m.hold.swing("r", 4, 1.6, i * .3, 1, s.D)
    s.wash("#0d0b1a", (0, .88), (1, .8), (3, .3), (s.D, .26))
    s.cam((0, -200, 60, 1.4), (a, -120, 50, 1.24), (s.D, 0, 40, 1.12))

    # "You wanted the meadows of Mazandaran"
    s = f.shot(5, 3, 5)
    s.add(sky("storm"), drift(140, 1.3, 200, 16, c="#8d93ad", c2="#3b4568"), dark, meadow(660, "#8f9a80", "#5f6f60"), camp_)
    a = s.at(1)
    div = s.add(Div(1010, 836, 1.3, -1))
    div.pose(.2, (-155, 20), (36, -70), .5).pose(a, (-165, 14), (76, -10), .5)
    div.stamp(.2, 1.6, .7)
    div.head.swing("y", 4, .3, 0, .3, s.D - .8)
    div.head.to(a, .4, r=10)
    kavus = s.add(king(420, 846, seated=True, s=1.1, front=(30, -80), back=(-20, -80)))
    kavus.head.shut(0)
    kavus.front.hold(.4, 20, -140, .5)
    kavus.back.hold(.6, 10, -136, .5)
    kavus.head.to(.4, .5, r=10)
    s.cam((0, 60, 20, 1.06), (s.D, -40, 30, 1.18))

    # the prisoners and their guards
    s = f.shot(5, 5)
    s.add(sky("dusk"), dark, meadow(650, "#a39a80", "#6f6a60", flowers=False))
    for i in range(6):
        d = s.add(demon(130 + i * 270, 730 + (i % 2) * 14, i, .56, 1 if i < 3 else -1))
        d.pose(0, (-150, 20), (30, -30))
        d.stamp(0, s.D, 1 + i * .1)
    for i, x in enumerate((360, 560, 1010, 1210)):
        m = s.add(soldier(x, 846, i, seated=True, s=1, flip=1 if x < 800 else -1, front=(20, -80), back=(-10, -74)))
        m.head.shut(0)
        m.head.to(.6 + i * .3, .6, r=12)
        m.hold.swing("r", 2, 2.6, i * .3)
    kavus = s.add(king(790, 850, seated=True, s=1.1, front=(20, -110), back=(-54, -70)))
    kavus.head.shut(0)
    kavus.head.to(.8, .8, r=12)
    s.cam((0, 0, 60, 1.32), (s.D, 0, 20, 1.08))

    # the king sends a man
    s = f.shot(6, 0, 1)
    s.add(*cave(True), candle(1180, 742, 1))
    a = 1.1
    s.add(Node(None, 150, 480, glow=[420, "#f0d07833"]))
    kavus = s.add(king(860, 846, seated=True, s=1.22, flip=-1, front=(30, -84), back=(-46, -70)))
    kavus.head.shut(0)
    kavus.talk((.2, 2.2))
    kavus.front.hold(.1, 30, -160, .6).hold(a, 104, -130, .6)
    kavus.head.to(.4, .7, r=10).to(a, .5, r=-2)
    man = s.add(Person(620, 840, "#7a559c", None, "cap", "#241914", s=1.04, flip=1, hatc="#8a5a3c", motif=None))
    man.lean(.2, 14, .3)
    man.nod(a, 10, .4)
    man.turn(a + 1.1, -1)
    man.walk(a + 1.3, s.D - a - 1.2, x=100, y=780, s=.8, pace=.32)
    s.cam((0, 0, 70, 1.4), (a, -60, 70, 1.3), (s.D, -220, 40, 1.14))

    # the message
    s = f.shot(6, 1)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28", bg="#f6e7cc", arch=(800, 330, 420), night=True), rug(800, 720, 960, 170, "#1a3277", "#7c1f2c"), candle(150, 730, 1.1), candle(1460, 730, 1.1))
    a = s.at(1)
    old = s.add(zal(1060, 830, s=1.18, flip=-1))
    man = s.add(Person(520, 838, "#7a559c", None, "cap", "#241914", s=1.08, hatc="#8a5a3c", motif=None))
    man.lean(.1, 14, .3)
    man.talk((.2, a - .3), (a, s.D - .4))
    man.front.hold(.4, 86, -140, .5).hold(a, 30, -140, .5)
    old.head.to(.8, .6, r=10)
    old.front.hold(1.4, 16, -160, .8).hold(a + 1, 60, -120, .8)
    s.add(thought(790, 330, Node(P(cr([(-130, 66), (-40, 50), (70, 54), (140, 70), (40, 88), (-60, 86)], True), "#c9b58c", "#8a7448", 1.4), size=1.2), Node(crown(0, 40, 2.3), 0, 10, r=-22, size=1.6), Node(None, dust=dict(n=14, box=[-110, 40, 110, 80], vx=10, vy=-16, sway=12, life=2, size=[3, 9], colors=["#c9b58c88"])), t=.9, s=.95))
    s.cam((0, -60, 50, 1.2), (s.D, 60, 60, 1.36))

    # Zal calls Rostam
    s = f.shot(7, 0, 2)
    s.add(*house)
    a = s.at(1)
    b = a + .3
    old = s.add(zal(620, 830, s=1.18))
    hero = s.add(rostam(1660, 836, s=1.2, flip=-1))
    hero.walk(0, 2, x=990, pace=.45)
    old.front.hold(.1, 90, -190, .5).hold(1.8, 60, -120, .6)
    old.talk((.2, 1.4), (a, s.D - .4))
    hero.head.to(a - .4, .5, r=9).to(b + 1.2, .5, r=0)
    old.front.hold(b, 100, -170, .6)
    old.walk(b, 1, x=740, pace=.5)
    hero.walk(b, .8, x=950, pace=.4)
    s.cam((0, 0, 40, 1.12), (a, 0, 60, 1.24), (s.D, 30, 80, 1.42))

    # two roads
    s = f.shot(7, 2, 4)
    s.add(sky("dusk"), drift(150, 1, 200, 9), blue)
    s.add(ridge([(860, 560), (1000, 440), (1200, 380), (1420, 420), (1640, 380), (1860, 420)], .7, 520, 116, DARK, 6), meadow(640, "#dfd9a4", "#b3b67e", depth=.85))
    s.add(Node(P(cr([(700, 1060), (640, 860), (420, 780), (250, 720), (330, 670), (180, 640), (120, 620), (150, 618), (380, 662), (320, 716), (500, 760), (760, 830), (860, 1060)], True), lg("#f6e6c0", "#e0c793"), "#b0925a", 1.8) + P(cr([(760, 1060), (840, 840), (1010, 770), (1180, 690), (1200, 640), (1226, 640), (1230, 700), (1070, 790), (930, 860), (900, 1060)], True), lg("#c9b7a4", "#9a8a8a"), "#6f5f6a", 1.8), depth=.86, size=.8))
    a = s.at(1)
    div = s.add(demon(1290, 610, 0, .5, -1))
    div.at.update(o=0)
    div.depth = .75
    div.show(2, .6).pose(2.4, (-170, 10), (-30, -40), .5)
    beast = s.add(lion(1080, 720, .62, -1, True, o=0, depth=.86))
    beast.show(1.4, .5).swing("r", 4, .5, 0, 1.8, 3.4)
    for i, (x, y) in enumerate(((1180, 330), (1480, 300))):
        s.add(Node(cloud(0, 0, 1, 1, "#4a4560", "#2a2140"), x + 260, y, s=1.4, o=0, depth=.72).to(2.2 + i * .4, 1.6, x=x, o=.95))
    old = s.add(zal(560, 850, s=1.2))
    hero = s.add(rostam(350, 846, s=1.22))
    old.front.hold(.4, -70, -170, .7).hold(1.6, 96, -180, .8).hold(a, 104, -150, .5).shake(a + .5, s.D, 7, .5)
    old.talk((a, s.D - .4))
    hero.head.to(1.8, .5, r=-6)
    hero.nod(a + 1, 10, .4)
    s.cam((0, -120, 40, 1.12), (a, 100, 10, 1.12), (s.D, -100, 60, 1.28))

    # his promise
    s = f.shot(7, 4, 5)
    court_ = [sky("night"), twinkle(), moonlight(1240, 170), dim, Node(more.castle(-60, 700, 560, 420, "#2b4fa0", "#c98f28", win=((0, 530, 96, 140, ""), (350, 530, 96, 140, ""))), depth=.92, size=.95), meadow(670, "#7f9a8a", "#4a7468")]
    s.add(*court_)
    a = .7
    horse = s.add(rakhsh(1130, 846, s=.84))
    mother = s.add(lady(330, 806, 0, s=1.06))
    old = s.add(zal(560, 830, s=1.16))
    hero = s.add(rostam(800, 836, s=1.2, flip=-1))
    old.front.hold(.2, 40, -230, .6).hold(a, 50, -120, .6)
    old.back.hold(.2, 10, -226, .6).hold(a, -20, -110, .6)
    hero.talk((.4, s.D - .4))
    hero.front.hold(a, 14, -140, .5).hold(a + 1.4, 80, -190, .6)
    hero.back.hold(a, -40, -120, .5)
    mother.back.hold(a, 10, -150, .6)
    horse.hold.swing("r", 1.4, 2)
    s.cam((0, -140, 60, 1.28), (s.D, -60, 80, 1.46))

    # alone
    s = f.shot(7, 5)
    s.add(sky("dawn"), sun(1290, 230, 1.2), drift(170, 1, 300, 12), rose, ridge([(-240, 600), (200, 560), (560, 640), (1000, 590), (1400, 540), (1860, 600)], .6, 360, 100, None, 4), meadow(690, "#e6dca8", "#bfc086"))
    ride = s.add(rakhsh(330, 850, True, s=.9))
    ride.front.hold(.3, 60, -250, .5).hold(1.8, 108, -104, .5)
    ride.rear(.2, -16, .4, .3)
    ride.gallop(1.4, s.D - 1.4, x=1330, y=730, s=.42)
    s.add(dustcloud(300, 840, 200, o=0).to(1.4, .3, o=1).to(1.7, s.D - 1.8, LINEAR, x=1290, y=730, s=.5))
    s.cam((0, -140, 60, 1.3), (s.D, 120, 20, 1.12))
    return f
