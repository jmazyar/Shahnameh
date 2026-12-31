"""Rostam finds Rakhsh."""
from cast import *
from sets import *
from stage import Film


def youth(x, y, **k):
    """Rostam before he has a beard, in his first tiger coat."""
    return rostam(x, y, **{"s": 1.16, "beard": "#7a3a1c", **k})


def herdsman(x, y, **k):
    return Person(x, y, "#8a5a3c", None, "cap", "#f7f3ea", **{"hatc": "#c98f28", "s": 1.08, "motif": "#b98f5a", **k})


def qobad(x, y, **k):
    return Person(x, y, "#c4382f", "#f0c25a", "diadem", None, **{"s": 1.14, "motif": "#7d1f14", **k})


def bare(x, y, col, mane, **k):
    return Horse(x, y, **{"s": .74, "col": col, "cloth": col, "mane": mane, **k})


def mace(s=1):
    return extra(P("M0 40V-110", "none", INK, 12) + P("M0 40V-110", "none", "#8a5a3c", 8) + C(0, -130, 34, "#8793a3", INK, 2) + "".join(C(24 * math.cos(q), -130 + 24 * math.sin(q), 5, GOLD, INK, 1) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.25)), 0, 0, s, r=165)


HERD = [("#8a5a3c", "#3b2016"), ("#e9e2d6", "#b9ada0"), ("#2b2630", "#0f0c14"), ("#a8794a", "#5a3620"), ("#8793a3", "#4a4560")]


def film():
    f = Film("rakhsh", "#7a3f1c")

    # the empty throne
    s = f.shot(0, 0, 2)
    s.add(*hall(560, a="#c98f28", b="#1f6f78"))
    s.add(rug(800, 620, 1000, 230), seat(860, 742, "#8a2433", s=1.2))
    s.add(Node(crown(0, 0, 1.6), 860, 690, size=1.6, kids=[Node(None, glow=[120, "#ffe9a077"]).swing("s", .1, 2)]))
    a = s.at(1)
    old = s.add(zal(560, 826, s=1.14))
    hero = s.add(youth(-120, 836))
    war = Node(None, kids=[knight(-120 + i * 80, 86, i, s=.24) for i in range(4)])
    for i, k in enumerate(war.kids):
        k.gallop(0, a, x=k.at["x"] + 50)
    s.add(thought(1200, 250, war, t=.3, s=1).to(a, .7, o=0))
    old.head.to(.8, .6, r=8)
    hero.walk(a - .8, 1.6, x=300)
    old.turn(a + .5, -1)
    old.front.hold(a + .9, 80, -140, .6)
    s.cam((0, 60, 50, 1.16), (s.D, -90, 50, 1.3))

    # a mace like a mountain
    s = f.shot(0, 2)
    s.add(*hall(560, a="#c98f28", b="#1f6f78"))
    s.add(rug(800, 620, 1000, 230))
    a, b = s.at(1), s.at(2)
    old = s.add(zal(980, 826, s=1.14, flip=-1))
    hero = s.add(youth(600, 836))
    old.talk((.2, a - .3))
    old.front.hold(.3, 84, -150, .6)
    hero.talk((a, s.D - 1.4))
    hero.front.hold(a, 90, -120, .5)
    club = mace(1.15)
    hero.front.hand.add(club.to(0, .01, o=0).to(b + .2, .4, o=1))
    hero.front.hold(b, 60, -230, .7)
    horse_ = Node(None, kids=[bare(0, 84, "#c76a3a", "#5a2416", s=.3)])
    s.add(thought(860, 262, horse_, t=b + 1.6, s=1))
    hero.head.to(b, .5, r=-6)
    s.cam((0, 0, 50, 1.2), (s.D, -40, 50, 1.4))

    # the herds
    s = f.shot(1, 0, 2)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 600, 12), far_hills(None, 440, .35, 5), meadow(650))
    a = s.at(1)
    far = [s.add(bare(-300 - i * 230, 770 + (i % 3) * 20, *HERD[i % 5], s=.5)) for i in range(6)]
    for i, h in enumerate(far):
        h.gallop(0, a + 2, x=h.at["x"] + 2300, period=.5 + i * .02)
    hero = s.add(youth(760, 840, s=1.2))
    n = 3
    each = (s.D - a) / n
    for i in range(n):
        h = s.add(bare(1800, 836, *HERD[(i * 2 + 1) % 5], s=.78, flip=-1))
        s.nodes.remove(h)
        s.nodes.insert(-1, h)
        t = a + i * each
        h.step(t - .9, .9, x=960, period=.7)
        hero.front.hold(t, 104, -160, .3).hold(t + .35, 108, -110, .3)
        h.hold.to(t + .35, .35, y=-206 + 46, sy=1).to(t + 1, .3, y=-206)
        h.body.to(t + .35, .35, sy=.86).to(t + 1, .3, sy=1)
        for leg, low, hind in h.legs:
            leg.to(t + .35, .35, r=34 if hind else -34).to(t + 1, .3, r=0)
            low.to(t + .35, .35, r=-66 if hind else 66).to(t + 1, .3, r=0)
        if t + 1.5 < s.D:
            h.gallop(t + 1.2, max(.9, each - .6), x=-400)
        hero.head.to(t + .9, .2, r=8).to(t + 1.15, .2, r=-6).to(t + 1.35, .2, r=0)
    s.cam((0, 0, 40, 1.1), (s.D, 60, 60, 1.26))

    # the mare and the young stallion
    s = f.shot(1, 2)
    s.add(sky("gold"), sun(1280, 170), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 15), meadow(650, *SAND, step=92))
    a = s.at(1)
    mare = s.add(bare(-240, 826, "#e9e2d6", "#b9ada0", s=.86))
    colt = s.add(rakhsh(-620, 846, s=.84))
    rose = "".join(flower(x, y, 11, "#f3b6c2", "#f9d35c", 5) for x, y in ((-120, -40), (-90, 10), (-140, 14), (70, -40), (100, 0), (60, 20), (120, -60)))
    colt.body.add(Node(rose, size=1))
    mare.gallop(0, 2.4, x=1080, ease=OUT)
    colt.gallop(0, 2.7, x=600, ease=OUT)
    colt.rear(3.2, -20, .5, .5)
    glint = Node(None, 600 + 268 * .84 - 28, 846 - 206 * .84 - 118, glow=[70, "#fff6c0ee"], o=0)
    s.add(glint.to(a, .5, o=1).swing("s", .3, .9))
    s.add(Node(P("M0 0q6 -6 12 0M-5 -5l-4 -5M17 -5l4 -5", "none", INK, 3), 1000, 858, size=2, o=0).to(a + .8, .4, o=1), Node(None, 1006, 856, glow=[70, "#ffe9a0cc"], o=0).to(a + .8, .4, o=1))
    s.add(dustcloud(400, 850, 800, "#e8cfae88", 30).to(3, 1.4, o=0))
    s.cam((0, -60, 50, 1.14), (a, 20, 40, 1.2), (s.D, 80, 40, 1.46))

    # he catches him
    s = f.shot(2, 0, 4)
    s.add(sky("day"), drift(170, 1, 600, 12), far_hills(None, 440, .35, 5), meadow(650), trees(("blossom", 1500, 760, 380)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    man = s.add(herdsman(300, 826))
    hero = s.add(youth(560, 840, s=1.2))
    man.talk((.2, c - .3))
    man.front.hold(.3, 90, -150, .6).hold(a, 60, -200, .5).hold(b, 100, -160, .6)
    colt = s.add(rakhsh(1130, 846, s=.84, flip=-1))
    colt.body.add(Node(rose, size=1))
    mare = s.add(bare(1420, 816, "#e9e2d6", "#b9ada0", s=.8, flip=-1))
    colt.hold.swing("r", 2, 2.2)
    hero.head.to(1, .5, r=-5)
    hero.front.hold(c - .3, 60, -240, .5).hold(c + .5, 110, -180, .3, IN)
    rope = P(cr([(0, 0), (110, -80), (230, -80), (300, -30)]), "none", "#5a3620", 5) + P(cr([(296, -40), (350, -46), (380, -6), (340, 30), (298, 10)], True), "none", "#5a3620", 5)
    s.add(Node(rope, 680, 660, sx=.05, o=0, size=1.1).to(c + .6, .05, o=1).to(c + .65, .4, OUT, sx=1))
    colt.rear(c + 1.1, -24, .3, .2)
    s.cam((0, -120, 50, 1.2), (c, 0, 50, 1.12), (s.D, 20, 50, 1.2))

    # the mare turns, the back does not bend
    s = f.shot(2, 4)
    s.add(sky("day"), drift(170, 1, 600, 12), far_hills(None, 440, .35, 5), meadow(650), trees(("blossom", 160, 760, 380)))
    b = s.at(1)
    colt = rakhsh(800, 836, s=.86, flip=-1)
    colt.body.add(Node(rose, size=1))
    hero = s.add(youth(640, 840, s=1.22))
    s.add(colt)
    s.nodes.remove(hero)
    s.add(hero)
    mare = s.add(bare(1900, 850, "#e9e2d6", "#b9ada0", s=.86, flip=-1))
    mare.gallop(0, 1.2, x=1180)
    mare.rear(1.2, -26, .3, .3)
    hero.head.talk((1, 2.2))
    hero.lean(1, 12, .3)
    hero.front.hold(1, 80, -210, .3)
    hero.back.hold(1, -76, -200, .3)
    mare.to(2.2, .25, sx=1)
    mare.gallop(2.5, 1.6, x=2100)
    hero.lean(b - .4, 6, .4)
    hero.front.hold(b - .3, 100, -170, .5).hold(b + .4, 108, -128, .5)
    hero.back.hold(b - .3, 70, -170, .5).hold(b + .4, 90, -120, .5)
    hero.hold.swing("x", 2, .14, 0, b + .6, b + 3)
    colt.head = None
    colt.tail.swing("r", 12, 1.1, 0, b, s.D)
    s.add(Node(None, 800, 700, glow=[300, "#ffe9a088"], o=0).to(b + 2.6, .7, o=1))
    s.cam((0, 60, 40, 1.12), (b, 0, 50, 1.2), (s.D, 0, 60, 1.44))

    # the price
    s = f.shot(3)
    s.add(sky("dawn"), sun(1240, 180, 1.2), drift(170, 1, 300, 10), far_hills(None, 440, .35, 25), meadow(650))
    a, b = s.at(2), s.at(3)
    man = s.add(herdsman(1060, 830, flip=-1))
    hero = s.add(youth(700, 836))
    colt = s.add(rakhsh(430, 846, s=.84))
    hero.talk((.1, 1.6))
    hero.front.hold(.1, 80, -140, .5)
    man.talk((a, s.D - 1.6))
    man.front.hold(a, 90, -160, .5).hold(b, 70, -240, .7)
    man.back.hold(b, -70, -240, .7)
    ride = s.add(rakhsh(430, 846, True, s=.84, o=0))
    hero.walk(b - .6, .6, x=520, pace=.25)
    hero.hide(b, .3)
    colt.hide(b + .1, .3)
    ride.show(b, .3)
    ride.rear(b + .9, -26, .5, .6)
    ride.front.hold(b + .9, 60, -250, .5)
    s.cam((0, -40, 50, 1.18), (s.D, -120, 30, 1.26))

    # Kay Qobad
    s = f.shot(4, 0, 3)
    s.add(sky("day"), sun(1250, 160), drift(170, 1, 300, 12))
    s.add(ridge([(-240, 420), (200, 340), (560, 300), (900, 360), (1300, 260), (1860, 300)], .5, 640, 122, None, 7), meadow(660))
    a, b = s.at(1), s.at(2)
    s.add(trees(("blossom", 720, 760, 430), ("blossom", 1420, 770, 420), ("cypress", 1150, 740, 300)))
    s.add(rug(1080, 740, 640, 110))
    young = s.add(qobad(1080, 806, seated=True, flip=-1, front=(56, -90)))
    mates = [s.add(noble(x, 816, n, s=.98, seated=True, flip=fl)) for x, n, fl in ((880, 1, 1), (1290, 4, -1))]
    s.add(extra(scenes.fruit(0, 0), 980, 836, 1.1), extra(scenes.ewer(0, 0), 1190, 836, 1.1))
    hero = s.add(rakhsh(-260, 846, True, s=.84))
    hero.step(0, a, x=380, period=1)
    hero.hold.to(a + .4, .01, r=0)
    hero.head.to(a + .6, .5, r=8)
    young.front.hold(a + 1, 90, -130, .6)
    falcons = Node(None, kids=[Node(None, kids=[Eagle(q * 80, 10, .46, -q, .6, q + 1)]) for q in (-1, 1)] + [Node(crown(0, 0, 2.2), 0, 60, size=1.4)])
    s.add(thought(1080, 260, falcons, t=b, s=.95))
    young.talk((b, s.D - .4))
    young.head.to(b, .5, r=-8)
    s.cam((0, -60, 50, 1.12), (b, 40, 40, 1.2), (s.D, 110, 10, 1.3))

    # by the belt
    s = f.shot(4, 3)
    s.add(sky("storm"), drift(170, 1, 300, 14), far_hills([ROCK[4], ROCK[2]], 440, .35, 35), meadow(650, "#d9d3a0", "#a9a56c"))
    a, b = s.at(1), s.at(2)
    side = [s.add(knight(140 - i * 150, 780, i, s=.52)) for i in range(3)] + [s.add(knight(1450 + i * 150, 780, i + 2, s=.52, flip=-1)) for i in range(3)]
    new = s.add(Node(None, 330, 470, o=1, kids=[Node(more.banner(0, 0, 240, "#c98f28"), size=1).swing("r", 2, 1.6)]))
    hero = s.add(rakhsh(-260, 850, True, s=.88))
    foe = s.add(Horse(1860, 846, .84, -1, "#2b2630", "#7c1f2c", "#0f0c14", robe="#7c1f2c", trousers="#1b3a3a", hat="crown", beard="#1b1118"))
    hero.gallop(a - .8, 1.6, x=640)
    foe.gallop(a - .8, 1.6, x=1080)
    foe.front.hand.add(blade(165, 1.1).to(a + 1, .2, o=0))
    foe.front.hold(a, 60, -250, .4)
    hero.front.hold(a + .8, 150, -120, .3).hold(a + 1.3, 100, -250, .7)
    foe.rider.to(a + 1.3, .7, y=-230, x=120, r=14)
    foe.front.hold(a + 1.3, 60, -200, .3).shake(a + 1.5, b, 20, .4)
    foe.gallop(a + 1.6, 1.4, x=1900)
    foe.rider.to(a + 1.6, .02, o=0)
    man = Person(0, 0, "#7c1f2c", None, "crown", "#1b1118", s=1, flip=-1, front=(60, -200), back=(-60, -180))
    hang = Node(None, 790, 640, r=0, o=0, kids=[Node(None, 0, 90, kids=[man])])
    s.add(hang.to(a + 1.6, .02, o=1).swing("r", 8, .9, 0, a + 1.6, b))
    snap = P("M-40 0Q0 14 40 0", "none", GOLD, 9)
    s.add(flash(b + .1, .5), Node(snap, 790, 560, o=0, size=1.4).to(b + .1, .02, o=1))
    hang.to(b + .1, .45, IN, y=850, x=860)
    man.to(b + .55, .2, y=0)
    hang.to(b + 1, .2, sx=-1).to(b + 1.1, s.D - b - 1.1, IN, x=1750)
    man.shoes[0].swing("x", 15, .5, 0, b + 1, s.D).swing("y", -8, .5, .25, b + 1, s.D)
    man.shoes[1].swing("x", 15, .5, .5, b + 1, s.D).swing("y", -8, .5, .75, b + 1, s.D)
    hero.head.to(b + .8, .5, r=6)
    s.cam((0, 0, 30, 1.06), (a, 0, 40, 1.14), (b, 0, 30, 1.24), (s.D, 60, 40, 1.12))
    return f
