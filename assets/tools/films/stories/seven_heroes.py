"""Rostam and the seven heroes in the hunting ground of Afrasiab."""
from cast import *
from sets import *
from stage import Film
from episodes import sh_deer, sh_falcon
from ferdowsi_son import desk, pen, poet
from manuchehr import aim, later
from nowzar import lance
from rakhsh import mace

BLUE, NIGHTLY = "#2f62c8", ("#5f8a80", "#3f6a64")
# name: robe, coat, hat, beard, colour of the hat, horse, its cloth
WHO = {
    "giv": ("#8a5a3c", "#2f7a56", "helmet", "#4a3626", "#c4382f", "#c76a3a", "#d9762b"),
    "tus": ("#c98f28", "#7c1f2c", "helmet", "#4a3626", "#c4382f", "#e9e2d6", "#2b4fa0"),
    "zavareh": ("#c4382f", "#2b4fa0", "turban", "#241914", "#1f6f78", "#8a5a3c", "#7a559c"),
    "gudarz": ("#7a559c", "#f0c25a", "turban", "#ffffff", "#c4382f", "#5c6a80", "#8a2433"),
    "gorazeh": ("#2b4fa0", "#d9762b", "cap", None, "#c4382f", "#a8794a", "#2f7a56"),
    "gostaham": ("#1f6f78", "#a8396b", "helmet", "#1b1420", "#c4382f", "#3b2a2a", "#c98f28"),
}


def hero(name, x, y, **k):
    robe, coat, hat, beard, hatc, *_ = WHO[name]
    return Person(x, y, robe, coat, hat, beard, **{"hatc": hatc, "s": 1.04, "front": (34, -108), "back": (-28, -102), **k})


def rides(name, x, y, **k):
    robe, coat, hat, beard, hatc, col, cloth_ = WHO[name]
    return Horse(x, y, **{"s": .68, "col": col, "cloth": cloth_, "mane": mix(col, "#000000", .45), "robe": coat, "trousers": robe, "hat": hat, "beard": beard, "hatc": hatc, **k})


def afrasiab_rides(x, y, **k):
    return Horse(x, y, **{"s": .78, "col": "#6a3a2a", "cloth": "#1b3a3a", "mane": "#1b1118", "robe": "#7c1f2c", "trousers": "#1b3a3a", "hat": "crown", "beard": "#1b1118", **k})


def alkus(x, y, **k):
    return Person(x, y, "#3f5a5a", "#33304a", "helmet", "#1b1118", **{"s": 1.2, "motif": "#dfe7ee", "front": (34, -108), "back": (-28, -102), **k})


def alkus_rides(x, y, **k):
    return Horse(x, y, **{"s": .78, "col": "#8f8a96", "cloth": "#3f5a5a", "mane": "#4a4560", "robe": "#33304a", "trousers": "#3f5a5a", "hat": "helmet", "beard": "#1b1118", "motif": "#dfe7ee", **k})


def turanian(x, y, i=0, **k):
    robe, trousers, col = [("#2a2233", "#5b6b3a", "#2b2630"), ("#5a2a52", "#2a2233", "#5a4238"), ("#3f5a5a", "#5a2a52", "#8f8a96")][i % 3]
    return Horse(x, y, **{"s": .5, "col": col, "cloth": "#33304a", "mane": mix(col, "#000000", .45), "robe": robe, "trousers": trousers, "hat": "helmet", "beard": "#1b1118", "front": (98, -160), **k})


def plain(x, y, **k):
    """Rostam before he puts on his tiger skin."""
    return Person(x, y, "#2f7a56", None, "leopard", "#7a3a1c", **{"skin": more.SK2, "s": 1.18, "front": (34, -108), "back": (-30, -102), **k})


def cup(s=1):
    return Node(P("M-13 -12H13Q12 6 3 8V16H9V20H-9V16H-3V8Q-12 6 -13 -12Z", GOLD, INK, 1.3) + P("M-11 -11H11L9 -6H-9Z", "#8a2433", INK, .6), 2, -4, s=s, size=1.8)


def level(p, thing, *times):
    """Keeps a cup upright while the hand moves: (t, seconds), after the movements of the hand."""
    for t, dur in times:
        aim(p.front, thing, t, 0, dur)


def drinker(p, x=56, y=-118):
    """Gives someone a cup. p.cup is the cup."""
    p.cup = cup()
    p.front.hand.add(p.cup)
    p.front.hold(0, x, y, .01)
    level(p, p.cup, (0, .01))
    return p


def sip(p, t, stay=.8, x=60, y=-126):
    """Lifts the cup to the mouth and lowers it again."""
    p.front.hold(t, 34, -138, .5)
    aim(p.front, p.cup, t, -28, .5)
    p.head.to(t + .1, .5, r=-8).to(t + .5 + stay, .4, r=0)
    p.front.hold(t + .5 + stay, x, y, .5)
    aim(p.front, p.cup, t + .5 + stay, 0, .5)
    return p


def falcon(s=.62, r=0):
    return Node(sh_falcon(0, -18, 1, 1), 2, 0, s=s, r=r, size=1.2)


def deer(x, y, s=1, flip=1, **k):
    """A deer that lies on the ground."""
    return extra(sh_deer(0, 0), x, y, s, flip, **k)


def running_deer(x, y, s=1, **k):
    """A deer that leaps."""
    leg = lambda X, Y: Node(P(rib([(0, 0), (6, 26), (0, 56)], [10, 6, 4]), "#d9a066", INK, 1.3), X, Y, size=1.1)
    o = P(cr([(-62, -84), (-48, -104), (0, -108), (44, -106), (60, -84), (40, -66), (-46, -64)], True), "#d9a066", INK, 1.5) + P(rib([(46, -92), (70, -124), (80, -142)], [20, 13, 11]), "#d9a066", INK, 1.5) + P(cr([(70, -152), (90, -156), (118, -140), (112, -132), (84, -132)], True), "#d9a066", INK, 1.4) + C(92, -147, 2.6, "#111") + P(rib([(-58, -92), (-74, -104), (-82, -92)], [6, 6, 0]), "#fff6e6", INK, 1)
    for way in ([(78, -152), (66, -180), (76, -206)], [(84, -154), (88, -182), (106, -200)]):
        o += P(rib(way, [4, 3.4, 0]), "#5a3620", INK, 1)
    a = Node(None, x, y, s=s, **k)
    for i, X in enumerate((-46, 38, -36, 46)):
        a.add(leg(X, -72).swing("r", 34, .5, .5 * (i % 2)))
    return a.add(Node(o + "".join(C(X, Y, 3, "#fff6e6") for X, Y in ((-34, -92), (-14, -96), (8, -94), (28, -92), (-24, -78), (16, -78))), size=1.1)).swing("y", -16, .5)


def club(p):
    """Rostam's mace for a hand."""
    m = mace(.8)
    m.at["r"] = 0
    p.front.hand.add(m)
    return m


def wing():
    """A wing of light for Rakhsh."""
    o = "".join(P(rib([(0, 0), (-90 - k * 20, -120 + k * 40), (-250 - k * 12, -250 + k * 64)], [22, 34, 0], 18), c, INK, 1.3) for k, c in enumerate(("#f0c25a", "#e39f8f", "#8fb0cf", "#f0c25a")))
    return Node(o, 30, -60, size=1)


def loop_rope(w, h=70):
    """A lasso: it starts at 0, 0 and ends in a loop at w."""
    d, e = cr([(0, 0), (w * .3, -h), (w * .7, -h * .7), (w - 40, -6)]), cr([(w - 40, -6), (w, -20), (w + 40, -4), (w, 14)], True)
    return Node("".join(P(k, "none", c, z) for k in (d, e) for c, z in ((INK, 7.5), ("#e6bf73", 4.8))), size=1.1)


def lying_man(name, x, y, r=-86, **k):
    p = hero(name, 0, 0, front=(18, -112), back=(-20, -106))
    return lying(p, x, y, r, **k)


def film():
    f = Film("seven-heroes", "#5b4a1f")
    hills, green = far_hills(None, 430, .35, 8), meadow(640)
    dawn_hills, sand = far_hills([ROCK[1], ROCK[3]], 430, .35, 18), meadow(650, *SAND, step=92)
    dark_hills, dark = far_hills(more.NIGHT, 440, .35, 28), meadow(650, *NIGHTLY)
    table = lambda x, y: [extra(scenes.fruit(0, 0), x, y, 1.3), extra(scenes.ewer(0, 0), x - 90, y + 6, 1.1), extra(scenes.ewer(0, 0, 1, "#c4382f"), x + 90, y + 6, 1.1)]
    stream = Node(None, 0, 0, kids=[water(676, 74)])

    # the feast
    s = f.shot(0, 0, 1)
    s.add(*hall(560, a="#1f6f78", b="#c98f28"), rug(800, 610, 1240, 250, "#7c1f2c", "#14504f"))
    men = [("tus", 540, 730, 1), ("zavareh", 1060, 730, -1), ("giv", 370, 806, 1), ("gudarz", 1230, 806, -1)]
    big = s.add(drinker(rostam(800, 740, s=1.22, seated=True, back=(-50, -60)), 66, -120))
    ps = [s.add(drinker(hero(n, x, y, s=1.08, flip=fl, seated=True, back=(-50, -60)))) for n, x, y, fl in men]
    s.add(*table(800, 800))
    for i, p in enumerate((*ps, big)):
        sip(p, .8 + i * .55)
        p.talk((2.6 + i * .3, s.D - .4 - i * .2) if s.D > 4.6 + i * .5 else (.1, .6))
    s.cam((0, 0, 60, 1.3), (s.D, 0, 50, 1.14))

    # polo and hunting
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(1260, 180), drift(170, 1, 300, 14), hills, green)
    stag = s.add(running_deer(900, 720, .8))
    stag.to(0, s.D, LINEAR, x=2100)
    hunter = s.add(rides("gorazeh", 260, 752, s=.5))
    hunter.front.hand.add(bow(s=.8))
    hunter.front.hold(0, 110, -160, .01)
    hunter.gallop(0, s.D, x=1300)
    stick = lambda: Node(P("M0 -10V110Q2 126 26 122", "none", INK, 9) + P("M0 -10V110Q2 126 26 122", "none", "#d9a45f", 5.5), size=1.3)
    players = [s.add(rakhsh(330, 846, True, s=.76)), s.add(rides("tus", 1330, 838, s=.7, flip=-1))]
    for i, h in enumerate(players):
        k = stick()
        h.front.hand.add(k)
        h.front.hold(0, 40, -240, .01)
        aim(h.front, k, 0, 150, .01)
        m = 1.2 + i * 1.3
        h.front.hold(m - .3, 96, -120, .35, IN).hold(m + .3, 40, -240, .5)
        aim(h.front, k, m - .3, 0, .35)
        aim(h.front, k, m + .3, 150, .5)
    players[0].gallop(0, s.D, x=1000)
    players[1].gallop(0, s.D, x=640)
    s.add(Node(C(0, 0, 13, "#fbf6ea", INK, 1.8) + P("M-9 -8Q0 0 -9 9M9 -8Q0 0 9 9", "none", "#c4382f", 2), 660, 836, size=1.5).to(1.2, 1.2, OUT, x=1010, r=500).to(2.5, 1.4, OUT, x=520, r=-300))
    s.cam((0, -40, 60, 1.18), (s.D, 40, 60, 1.18))

    # Giv has an idea
    s = f.shot(0, 2, 3)
    s.add(sky("dusk"), drift(180, 1, 300, 10), dawn_hills, green, trees(("cypress", 150, 750, 330), ("blossom", 1440, 760, 360)))
    s.add(rug(800, 670, 1080, 170, "#7c1f2c", "#14504f"))
    big = s.add(drinker(rostam(660, 806, s=1.2, seated=True, back=(-50, -60)), 62, -112))
    sits = [s.add(drinker(hero(n, x, y, s=1.04, flip=fl, seated=True, back=(-50, -60)))) for n, x, y, fl in (("gudarz", 370, 800, 1), ("zavareh", 1240, 800, -1))]
    down = s.add(hero("giv", 960, 818, s=1.08, flip=-1, seated=True, front=(50, -80), back=(-50, -60)).hide(.6, .25))
    man = s.add(later(drinker(hero("giv", 960, 830, s=1.12, flip=-1), 60, -130), .5, .25))
    man.front.hold(.9, 70, -210, .5)
    aim(man.front, man.cup, .9, 0, .5)
    man.back.hold(1.2, -84, -170, .5)
    man.talk((.8, s.D - .6))
    plain_ = Node(None, 0, 66, kids=[running_deer(-90, 0, .5), running_deer(30, 14, .5), Node(more.banner(110, 20, 150, BLUE), size=1)])
    s.add(thought(800, 262, plain_, t=1.4, s=1))
    m = s.D * .6
    for i, p in enumerate((big, *sits)):
        p.hold.swing("y", 3, .34, i * .2, m, s.D)
        p.front.hold(m + i * .2, 60, -196, .5)
        aim(p.front, p.cup, m + i * .2, 0, .5)
    big.talk((m, s.D - .2))
    s.cam((0, 40, 60, 1.22), (s.D, 0, 50, 1.26))

    # into Turan
    s = f.shot(0, 3, 4)
    s.add(sky("dawn"), sun(1180, 210, 1.2), drift(170, 1, 200, 14), dawn_hills, sand)
    row = [("gostaham", 180, 770, .54), ("tus", 420, 762, .54), ("gudarz", 660, 770, .54), ("zavareh", 0, 836, .66), ("gorazeh", 270, 842, .66), ("giv", 540, 846, .68)]
    rr = [s.add(rides(n, x - 330, y, s=z)) for n, x, y, z in row]
    big = s.add(rakhsh(520, 850, True, s=.8))
    for i, h in enumerate((*rr, big)):
        h.step(0, s.D, x=h.at["x"] + 560, period=.85 + i * .02)
        h.head.talk((.4 + i * .4, s.D - .3))
        if h.rider and i in (1, 3, 5):
            b = falcon(1)
            h.front.hand.add(b)
            h.front.hold(0, 96, -150, .01)
            aim(h.front, b, 0, 0, .01)
    big.front.hold(.4, 100, -190, .5)
    for i in range(2):
        s.add(Eagle(300 + i * 260, 300 - i * 50, .34, seed=i)).to(0, s.D, LINEAR, x=1000 + i * 300)
    s.cam((0, -100, 50, 1.16), (s.D, 90, 50, 1.16))

    # tents by the river
    s = f.shot(0, 4)
    s.add(sky("gold"), drift(170, 1, 900, 10), hills, green, stream)
    for x, y, z, c, d in ((130, 660, .5, "#2f7a56", "#f0c25a"), (360, 664, .56, "#8a2433", "#e6bf73"), (1250, 664, .56, "#2b4fa0", "#e39f8f"), (1470, 660, .5, "#7a559c", "#f0c25a")):
        s.add(extra(more.tent(0, 0, 1, c, d), x, y, z))
    for x, y, z, fl in ((210, 818, 1, 1), (330, 838, 1, -1), (262, 786, 1, 1), (1330, 818, 1, -1), (1230, 838, 1, 1), (1300, 786, 1, -1)):
        s.add(deer(x, y, z, fl))
    big = s.add(rostam(760, 836, s=1.18))
    big.front.hold(.4, 90, -170, .5)
    big.talk((.4, s.D * .7))
    for i, (n, x, to, load) in enumerate((("gostaham", 480, 545, 0), ("giv", 1900, 1010, 1))):
        p = s.add(hero(n, x, 832, s=1.08, flip=1 if i == 0 else -1))
        if load:
            p.hold.add(deer(6, -168, .7))
            p.front.hold(0, 36, -176, .01)
            p.back.hold(0, -40, -176, .01)
            p.walk(0, s.D * .7, x=to, pace=.5)
        else:
            p.walk(.3, 1, x=to, pace=.5)
            p.front.hold(1.4, 70, -200, .5)
    s.cam((0, -60, 50, 1.2), (s.D, 60, 40, 1.12))

    # a guard on the road
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), drift(170, 1, 500, 10, -1), hills, green, extra(more.tent(0, 0, 1, "#8a2433", "#e6bf73"), 240, 780, 1.25), trees(("cypress", 1450, 750, 330)))
    a = s.at(1)
    big = s.add(rostam(560, 834, s=1.18))
    ps = [s.add(hero(n, x, y, s=1.06, flip=fl)) for n, x, y, fl in (("gudarz", 390, 826, 1), ("zavareh", 950, 822, -1), ("tus", 1065, 836, -1))]
    boy = s.add(hero("gorazeh", 780, 836, s=1.06, flip=-1))
    big.talk((.2, a - .3))
    big.front.hold(.3, 88, -168, .5).hold(a - .2, 70, -130, .5)
    ps[1].head.to(1.2, .5, r=8)
    ps[0].front.hold(1.6, 18, -146, .5)
    boy.nod(a - .8, 14, .35)
    boy.turn(a, 1)
    horse = rides("gorazeh", 1320, 846, robe=None, s=.7)
    s.add(horse)
    boy.walk(a + .1, 1.1, x=1270, pace=.32)
    boy.hide(a + 1.2, .2)
    ride = s.add(later(rides("gorazeh", 1320, 846, s=.7), a + 1.2, .2))
    horse.hide(a + 1.3, .1)
    ride.front.hand.add(bow(s=.9))
    ride.gallop(a + 1.6, 2.4, x=2300)
    ps[1].turn(a + 1, 1)
    ps[2].turn(a + 1.1, 1)
    ps[2].front.hold(a + 1.5, 60, -214, .4).shake(a + 2, s.D, 10, .5)
    s.cam((0, -80, 50, 1.24), (a, 60, 50, 1.2), (s.D, 160, 50, 1.2))

    # thirty thousand riders in the night
    s = f.shot(1, 2)
    s.add(sky("night"), twinkle(), moonlight(300, 180), dark_hills, dark)
    a = s.at(1)
    s.add(extra(more.tent(0, 0, 1, "#1b3a3a", "#7c1f2c"), 1330, 770, 1.25))
    for k, (y, z, n, dx) in enumerate(((690, .28, 12, 140), (744, .4, 9, 190))):
        for i in range(n):
            h = s.add(turanian(-900 + i * dx, y + i % 2 * 8, i + k, s=z))
            h.front.hand.add(spear(220))
            h.step(0, s.D, x=h.at["x"] + 520, period=.9)
    s.add(flag(560, 770, 330, BLUE, w=130))
    man = s.add(afrasiab_rides(1500, 850, flip=-1))
    man.step(0, 1.6, x=930)
    man.front.hold(.8, 110, -190, .5).hold(a, 60, -250, .4).shake(a + .5, s.D - .8, 12, .5).hold(s.D - .7, 100, -170, .3)
    man.head.talk((a, s.D - .3))
    faces = Node(None, 0, 70, s=.62, kids=[Node(G(looks(-190, WHO[n][2], WHO[n][3], hatc=WHO[n][4]), f"translate({x} {190 + y})"), size=1) for n, x, y in (("tus", -190, -10), ("gudarz", -126, 10), ("giv", -64, -10), ("zavareh", 64, -10), ("gorazeh", 126, 10), ("gostaham", 190, -10))] + [Node(G(looks(-190, "leopard", "#7a3a1c", skin=more.SK2, fs=1.3), "translate(0 210)"), size=1)])
    s.add(thought(620, 262, faces, t=a + .2, s=1.05))
    s.cam((0, 0, 40, 1.12), (a, 20, 50, 1.18), (s.D, 10, 50, 1.26))

    # the blue banner
    s = f.shot(2, 0, 1)
    s.add(sky("storm"), drift(170, 1.1, 300, 22, c="#c9cfda", c2="#5d6a88"), dawn_hills, sand)
    s.add(dustcloud(1130, 690, 760, "#e8cfaeaa", n=60))
    for i in range(7):
        s.add(turanian(1480 + i * 90, 690 + i % 2 * 10, i, s=.26, flip=-1)).gallop(0, s.D, x=960 + i * 90)
    s.add(flag(1520, 700, 230, BLUE, -1, w=120)).to(0, s.D, LINEAR, x=1090)
    s.add(dustcloud(1130, 720, 760, "#e8cfaeaa", n=60))
    boy = s.add(rides("gorazeh", 640, 846, s=.76))
    m = s.D * .42
    boy.front.hold(.2, 34, -236, .5)
    boy.head.to(.3, .5, r=-4)
    boy.rear(m - .5, -16, .3, .2)
    boy.to(m + .4, .25, sx=-1)
    boy.gallop(m + .7, s.D - m, x=-90)
    boy.front.hold(m + .6, 90, -140, .4)
    s.cam((0, 40, 50, 1.2), (m, 40, 50, 1.24), (s.D, -90, 50, 1.16))

    # fill it to the brim
    s = f.shot(2, 1, 8)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 800, 12), hills, green, trees(("cypress", 110, 740, 330), ("blossom", 1500, 760, 360)))
    a, b, c = s.at(3), s.at(4), s.at(6)
    s.add(rug(780, 660, 1080, 180, "#7c1f2c", "#14504f"))
    tus_ = s.add(drinker(hero("tus", 390, 780, s=1.06, seated=True, back=(-50, -60))))
    page = s.add(Person(1760, 748, "#d9762b", "#1f6f78", "turban", None, s=.92, flip=-1, front=(60, -124), back=(-20, -104)))
    jug = extra(scenes.ewer(0, 0), 4, 20, .8)
    page.front.hand.add(jug)
    aim(page.front, jug, 0, 0, .01)
    page.walk(a, b - a + .6, x=812, pace=.4)
    page.front.hold(b + .7, 84, -150, .4).hold(b + 1.9, 50, -120, .4)
    aim(page.front, jug, b + .7, 62, .4)
    aim(page.front, jug, b + 1.9, 0, .4)
    big = s.add(drinker(plain(640, 806, s=1.24, seated=True, back=(-50, -60)), 64, -112))
    bro = s.add(drinker(hero("zavareh", 960, 806, s=1.12, flip=-1, seated=True, back=(-50, -60)), 58, -104))
    s.add(extra(scenes.fruit(0, 0), 800, 812, 1.2))
    boy = s.add(hero("gorazeh", 1700, 830, flip=-1, s=1.08))
    boy.walk(0, 1.1, x=1180, pace=.26)
    boy.talk((.3, a))
    boy.front.hold(.8, 80, -190, .3).shake(1.1, a, 16, .35).hold(b, 30, -120, .6)
    boy.back.hold(.8, -80, -180, .3).hold(b, -28, -102, .6)
    big.talk((a + .3, b + 1.8))
    big.hold.swing("y", 4, .32, 0, a + .3, b)
    big.head.to(a, .4, r=-6).to(b, .4, r=0)
    big.front.hold(b, 84, -130, .5)
    aim(big.front, big.cup, b, 0, .5)
    sip(big, c, .9, 74, -130)
    big.front.hold(c + 1.9, 92, -150, .4)
    aim(big.front, big.cup, c + 1.9, 0, .4)
    bro.front.hold(c + 1.9, 80, -140, .4)
    aim(bro.front, bro.cup, c + 1.9, 0, .4)
    sip(bro, min(c + 2.4, s.D - 1.2), .6)
    s.cam((0, 60, 50, 1.16), (a, 20, 60, 1.24), (b, -30, 70, 1.36), (s.D, 0, 70, 1.36))

    # the tiger skin
    s = f.shot(2, 8)
    s.add(sky("day"), drift(170, 1, 300, 12), hills, green, extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 330, 780, 1.3))
    horse = s.add(rakhsh(990, 848, s=.84))
    big = s.add(plain(600, 834))
    skin = Node(lib.tiger(cr([(-36, -60), (-12, -68), (12, -68), (36, -60), (32, 0), (44, 56), (-42, 56), (-32, 0)], True)), 640, 720, size=1.4)
    big.front.hold(0, 66, -150, .01)
    big.back.hold(0, 40, -150, .01)
    s.add(skin)
    skin.to(.4, .7, x=600, y=690)
    big.front.hold(.4, 36, -120, .7)
    big.back.hold(.4, -30, -120, .7)
    full = s.add(later(rostam(600, 834, s=1.18), 1, .2))
    big.hide(1.15, .1)
    skin.hide(1.15, .1)
    m = s.D * .55
    full.walk(1.4, m - 1.4, x=900, pace=.34)
    full.hide(m, .2)
    ride = s.add(later(rakhsh(990, 848, True, s=.84), m, .2))
    horse.hide(m + .15, .1)
    k = club(ride)
    ride.front.hold(m + .2, 60, -250, .4)
    aim(ride.front, k, m + .2, 0, .4)
    ride.rear(m + .5, -24, .35, .3)
    ride.gallop(m + 1.6, 2, x=1900)
    s.cam((0, -100, 60, 1.3), (m, 60, 50, 1.2), (s.D, 100, 50, 1.2))

    # like the rising sea
    s = f.shot(3, 0, 1)
    s.add(sky("storm"), drift(170, 1.2, 200, 26, c="#c9cfda", c2="#5d6a88"), dawn_hills, sand)
    for k in range(3):
        crest = P(cr([(-1500 + i * 60, 24 * (i % 2)) for i in range(26)] + [(60, 120), (0, 400), (-1500, 400)], True), ("#6f9cc4", "#4d7ba8", "#33608f")[k], "#eef5fb", 3)
        s.add(Node(crest, 100 - k * 60, 640 + k * 40, size=.7, o=.75).to(0, s.D, LINEAR, x=820 - k * 60).swing("y", 10, 2 + k * .3, k * .3))
    for i in range(9):
        h = s.add(turanian(1000 + i % 5 * 150, 742 + i // 5 * 46, i, s=.46, flip=-1))
        h.front.hand.add(spear(200))
        h.step(0, 1, x=h.at["x"] - 60)
        t = 1.1 + i % 5 * .3
        h.to(t, .3, sx=1)
        h.gallop(t + .2, s.D - t, x=h.at["x"] + 900)
    big = s.add(rakhsh(-60, 850, True, s=.86))
    k = club(big)
    big.front.hold(0, 40, -240, .01)
    aim(big.front, k, 0, 0, .01)
    big.gallop(0, s.D, x=900)
    for j in range(3):
        t = 1 + j * .9
        if t + .8 < s.D:
            big.front.hold(t, 110, -170, .2, IN).hold(t + .35, 40, -240, .4)
            aim(big.front, k, t, 80, .2)
            aim(big.front, k, t + .35, 0, .4)
    s.add(dustcloud(800, 850, 1500, n=26))
    s.cam((0, -120, 50, 1.16), (s.D, 80, 50, 1.2))

    # Alkus and Zavareh
    s = f.shot(3, 1, 3)
    s.add(sky("day"), drift(170, 1, 300, 12), dawn_hills, sand, *[flag(x, 700, 230, c, fl, seed=i) for i, (x, c, fl) in enumerate(((1360, BLUE, -1), (1480, "#33304a", -1), (150, "#c98f28", 1)))])
    a = s.at(1)
    bro = s.add(rides("zavareh", 330, 846, s=.76))
    foe = s.add(alkus_rides(1700, 846, flip=-1))
    k = club(foe)
    foe.front.hold(0, 60, -230, .01)
    aim(foe.front, k, 0, 0, .01)
    foe.gallop(0, a - .3, x=900, ease=OUT)
    bro.step(.4, a - 1, x=560)
    foe.front.hold(.8, 110, -190, .3).hold(a - 1, 40, -250, .4)
    aim(foe.front, k, .8, 70, .3)
    aim(foe.front, k, a - 1, 0, .4)
    foe.gallop(a - .3, .4, x=800)
    foe.front.hold(a, 116, -200, .18, IN)
    aim(foe.front, k, a, 86, .18)
    s.add(flash(a + .16, .5))
    bro.rider.hide(a + .18, .05)
    fall = s.add(Node(None, 560, 700, r=-10, o=0, kids=[hero("zavareh", 0, 110, s=1.04, front=(18, -112), back=(-20, -106))]))
    fall.kids[0].head.shut(0)
    fall.show(a + .16, .05).to(a + .2, .55, IN, x=500, y=812, r=-86)
    bro.rear(a + .1, -20, .3, .2)
    bro.to(a + 1, .2, sx=-1)
    bro.gallop(a + 1.2, 2, x=-500)
    foe.front.hold(a + .5, 80, -120, .4)
    aim(foe.front, k, a + .5, 150, .4)
    m = a + 1.4
    walker = s.add(later(alkus(800, 834, flip=-1), m, .2))
    foe.rider.hide(m, .2)
    walker.walk(m + .3, 1, x=590, pace=.34)
    foe.to(m + .2, .8, x=930)
    walker.front.hand.add(later(blade(160, 1.15), m + .5))
    walker.front.hold(m + .5, 30, -240, .5)
    walker.lean(m + 1.4, 6, .5)
    s.nodes.remove(fall)
    s.add(fall)
    s.cam((0, 40, 50, 1.12), (a, -80, 60, 1.28), (s.D, -120, 80, 1.44))

    # Rostam's shout
    s = f.shot(3, 3)
    s.add(sky("gold"), drift(170, 1, 300, 12), dawn_hills, sand, flag(1480, 700, 230, BLUE, -1))
    a, b = s.at(1), s.at(1, .62)
    foe = s.add(alkus_rides(1010, 776))
    foe.rider.at["o"] = 0
    walker = s.add(alkus(650, 834, flip=-1, front=(30, -240)))
    sword_ = blade(160, 1.15)
    walker.front.hand.add(sword_)
    big = s.add(rakhsh(-360, 776, True, s=.82))
    big.gallop(0, 1.1, x=140, ease=OUT)
    big.head.talk((.2, a - .2))
    big.front.hold(.1, 100, -240, .3).shake(.4, a, 10, .3)
    for i in range(3):
        s.add(Node(P(f"M0 -{50 + i * 34}A{60 + i * 34} {60 + i * 34} 0 0 1 0 {50 + i * 34}", "none", "#c4382f", 5 - i), 330 + i * 26, 520, size=1, o=0).to(.5 + i * .15, .15, o=.8).to(a - .3 + i * .1, .4, o=0))
    walker.head.to(.8, .2, r=-10)
    walker.front.hold(.9, 40, -100, .6)
    sword_.to(1.2, .2, o=0)
    s.add(later(Node(scenes.sword(0, 0, 0, 1), 604, 710, r=170, size=1.3), 1.2, .1).to(1.3, .5, IN, y=828, r=275))
    walker.turn(a - .2, 1)
    walker.walk(a, .9, x=930, y=780, pace=.26)
    walker.hide(a + .9, .15)
    foe.rider.show(a + .9, .15)
    foe.to(a + 1.1, .25, sx=-1)
    foe.gallop(a + 1.3, .8, x=950)
    pike = lance(300)
    big.front.hand.add(later(pike, a + .3))
    big.front.hold(a + .3, 100, -150, .4)
    aim(big.front, pike, a + .3, 84, .4)
    big.gallop(a + .9, b - a - 1, x=560)
    foe.rider.hide(b, .06)
    # lifted from the saddle, and down like a piece of a mountain
    big.front.hold(b, 70, -236, .7)
    aim(big.front, pike, b, 34, .7)
    up = s.add(Node(None, 860, 640, r=0, o=0, kids=[alkus(0, 100, s=1.1, flip=-1, front=(80, -170), back=(-70, -170))]))
    up.show(b, .06).to(b, .75, x=775, y=320, r=-24)
    up.kids[0].front.shake(b, s.D - 1, 24, .4)
    e = min(b + 1.9, s.D - 1.4)
    big.front.hold(e, 110, -170, .35, IN)
    aim(big.front, pike, e, 80, .35)
    up.to(e, .5, IN, x=1240, y=800, r=88)
    foe.to(b + .5, .2, sx=1)
    foe.gallop(b + .7, 2, x=2100)
    down = s.add(lying_man("zavareh", 560, 826))
    down.kids[0].head.shut(0, b)
    s.add(dustcloud(1240, 830, 330, "#c9a87acc", n=50, o=0).to(e + .45, .1, o=1), flash(e + .48, .35))
    s.cam((0, -120, 60, 1.2), (a, 0, 60, 1.2), (b, 0, 40, 1.16), (e, 20, 20, 1.08), (e + .5, 40, 34, 1.12), (s.D, 80, 60, 1.24))

    # the seven charge together
    s = f.shot(4, 0, 2)
    s.add(sky("dawn"), sun(330, 190), drift(170, 1, 700, 16), hills, green)
    a = s.at(1)
    for i in range(7):
        s.add(turanian(1010 + i % 4 * 170, 730 + i // 4 * 40, i, s=.44)).gallop(0, s.D, x=1900 + i % 4 * 170)
    man = s.add(afrasiab_rides(980, 800, s=.62))
    man.gallop(0, s.D, x=1330)
    man.head.to(.6, .4, r=-8)
    man.front.hold(.4, 110, -120, .4)
    band = [("gostaham", 30, 752, .52), ("tus", 250, 748, .52), ("gudarz", 470, 752, .52), ("giv", -60, 828, .62), ("gorazeh", 170, 836, .62), ("zavareh", 400, 838, .62)]
    for i, (n, x, y, z) in enumerate(band):
        h = s.add(rides(n, x - 380, y, s=z))
        h.front.hand.add(lance(220) if i % 2 else blade(165, 1.1))
        if i % 2:
            h.front.hold(0, 100, -140, .01)
            aim(h.front, h.front.hand.kids[-1], 0, 80, .01)
        else:
            h.front.hold(0, 60, -250, .01).shake(0, s.D, 8, .5)
        h.gallop(0, a, x=x + 160).gallop(a, s.D - a, x=x + 20)
    big = s.add(rakhsh(100, 850, True, s=.82))
    big.front.hold(0, 100, -200, .01)
    big.gallop(0, a, x=640).gallop(a, s.D - a, x=930)
    for side, o in ((1, 1), (-1, .85)):
        w = wing()
        w.at.update(sx=.9, sy=.1, o=0, y=-70 + (side < 0) * -14, x=-50 + (side < 0) * 40)
        w.to(a, .5, o=o).to(a, .7, BACK, sy=1.1).swing("r", 14, .6, 0 if side > 0 else .1)
        big.hold.kids.insert(0 if side < 0 else len(big.hold.kids) - 1, w)
    s.add(dustcloud(800, 850, 1600, n=36))
    s.cam((0, -100, 50, 1.12), (a, 0, 50, 1.16), (s.D, 120, 50, 1.24))

    # the lasso
    s = f.shot(4, 2, 4)
    s.add(sky("dusk"), drift(180, 1, 300, 12), dawn_hills, sand, water(690, 330, depth=1))
    s.nodes[-1].at.update(x=1010, r=0)
    bank = P(cr([(L, 640), (500, 650), (900, 656), (980, 700), (930, 780), (1000, 880), (960, 1100), (L, 1100)], True), lg(*SAND), INK, 1.8) + field(L + 10, 700, 880, 1000, 92, .95)
    s.add(Node(bank, size=.75))
    a, b = s.at(1), s.at(1, .5)
    man = s.add(afrasiab_rides(620, 836, s=.74))
    man.gallop(0, a - .4, x=880)
    big = s.add(rakhsh(-120, 846, True, s=.82))
    big.gallop(0, a - .4, x=330)
    big.front.hold(.1, 50, -250, .4).shake(.4, 1.3, 26, .35).hold(1.4, 116, -210, .25, IN)
    spin = s.add(Node("".join(P("M-70 0A70 20 0 1 0 70 0A70 20 0 1 0 -70 0", "none", c, w) for c, w in ((INK, 7), ("#e6bf73", 4.5))), -40, 455, size=1.2).to(0, 1.45, LINEAR, x=190).swing("sx", .25, .35))
    spin.hide(1.4, .1)
    X0, X1 = 330 + 116 * .82, 880
    rope = s.add(Node(None, X0, 510, sx=.1, o=0, kids=[loop_rope(X1 - X0 + 4)]))
    rope.to(1.5, .05, o=1).to(1.5, .5, OUT, sx=.93).to(2, a - 2.4, LINEAR, sx=1)
    big.to(a - .4, .3, x=310)
    big.hold.to(a - .3, .4, r=-5)
    man.head.to(a - .5, .2, r=-14)
    man.rider.to(a - .4, .3, r=-10)
    man.rear(a - .4, -16, .3, .2)
    man.head.to(a + .5, .25, r=22).to(b, .4, r=0)  # out of the loop
    man.rider.to(a + .5, .3, r=9).to(b, .4, r=0)
    rope.to(a + .75, .5, IN, r=34, sx=.72).to(a + 1.5, .5, o=0)
    man.gallop(a + .7, s.D - a, x=1700, y=850)
    ripples = "".join(P(cr([(x, y), (x + 34, y - 8), (x + 70, y), (x + 104, y - 8), (x + 138, y)]), "none", "#eef5fb", 2.4) for x, y in ((-160, 0), (0, 14), (120, -4), (-60, 30), (90, 38)))
    veil = Node(P(cr([(985, 772), (1200, 764), (1500, 772), (1900, 764), (1900, 1100), (1000, 1100), (1012, 880), (960, 800)], True), "#86a9c9", o=.8) + G(ripples, "translate(1150 810)") + G(ripples, "translate(1420 850)"), size=.9)
    s.add(veil, sparks(1180, 780, 300, 240, 40, o=0))
    s.nodes[-1].dust["colors"] = ["#ffffff", "#dbe9f5"]
    s.nodes[-1].to(b - .2, .3, o=1).to(b - .2, s.D - b, LINEAR, x=1600)
    s.cam((0, -140, 50, 1.2), (a, -40, 60, 1.24), (b, 60, 60, 1.2), (s.D, 220, 50, 1.2))

    # honey and poison
    s = f.shot(4, 4)
    s.add(sky("red"), drift(170, 1, 900, 10, c="#e8b09a", c2="#7d1f14"), dark_hills, dark)
    man = s.add(Person(980, 834, "#1b3a3a", "#7c1f2c", "crown", "#1b1118", s=1.18, flip=-1, front=(34, -108), back=(-28, -102)))
    horse = s.add(afrasiab_rides(1340, 848, robe=None, s=.76, flip=-1))
    horse.hold.to(.3, .5, r=7)
    man.head.to(.5, .7, r=13)
    man.front.hold(.3, 26, -150, .6)
    man.hold.swing("y", 2.6, .9)
    pot = P(cr([(-44, 70), (-62, 20), (-46, -26), (-30, -44), (30, -44), (46, -26), (62, 20), (44, 70)], True), "#c98f28", INK, 2) + vine(-50, 20, 50, 20, 10, "#7d1f14", 40) + P(cr([(-34, -44), (-20, -30), (-8, -12), (4, -34), (20, -4), (34, -44)], True), "#f9d35c", INK, 1.2)
    m = s.D * .45
    jar = Node(pot, size=1.4, kids=[Node(None, glow=[140, "#ffe9a088"]).to(m, .4, o=0)])
    snake = Snake(0, -30, .9, 1, 3, o=0)
    snake.at["sy"] = .05
    snake.to(m, .1, o=1).to(m, 1, BACK, sy=1)
    s.add(thought(620, 330, Node(None, 0, 34, s=.78, kids=[snake, jar]), t=.2, s=1))
    man.front.hold(m + .2, 40, -196, .4)
    man.lean(m + .2, -6, .4)
    s.cam((0, 40, 40, 1.2), (s.D, 0, 40, 1.32))

    # the letter to the king
    s = f.shot(5, 0, 3)
    s.add(sky("gold"), sun(1230, 190), drift(170, 1, 300, 10), hills, green, stream)
    a, b = s.at(1), s.at(2)
    s.add(extra(more.tent(0, 0, 1, "#8a2433", "#e6bf73"), 1290, 780, 1.35))
    for i, (o, x, y, r) in enumerate(((helmet(0, 0, 1.2), 200, 800, -20), (scenes.sword(0, 0, 0, 1), 330, 812, 78), (more.spear(0, 0, 250, 0), 100, 826, 80), (helmet(0, 0, 1.2), 440, 780, 14), (helmet(0, 0, 1.2), 90, 770, 6))):
        s.add(Node(o, x, y, r=r, size=1.3))
    crew = [s.add(hero(n, x, y, s=1.04)) for n, x, y in (("tus", -60, 800), ("gostaham", 60, 826), ("giv", 200, 812))]
    for i, p in enumerate(crew):
        p.walk(0, a, x=p.at["x"] + 560, pace=.5)
        p.head.to(.8, .5, r=9).to(a, .4, r=0)
    big = s.add(rostam(1040, 836, s=1.2, flip=-1, seated=True, front=(70, -76), back=(-46, -60)))
    big.front.hand.add(extra(P("M0 8L-7 -56L4 -62L6 6Z", "#7a4a2a", INK, 1.2), 0, 0, 1, r=30))
    big.front.shake(a, b + .6, 7, .4)
    s.add(extra(more.scroll(0, 0), 950, 790, .85, o=1))
    big.talk((a, b), (b, s.D - .3))
    bro = s.add(hero("zavareh", 1300, 832, s=1.08, flip=-1))
    bro.walk(b - .8, .7, x=1220, pace=.35)
    bro.back.hold(b, -36, -84, .4).shake(b + .4, s.D, 14, .4)
    bro.lean(b, 9, .4)
    bro.front.hold(b + .4, 30, -196, .5)
    bro.head.to(b + .4, .4, r=10)
    for i, p in enumerate(crew):
        p.hold.swing("y", 3, .34, i * .2, b + .6, s.D)
        p.talk((b + .7 + i * .2, s.D - .2))
    s.cam((0, -160, 60, 1.22), (a, 60, 60, 1.24), (b, 140, 70, 1.34), (s.D, 100, 60, 1.26))

    # one day passes, and so does another
    s = f.shot(5, 3)
    s.add(sky("day"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["night"])), depth=.15, o=0, size=.3).to(2.2, 1.3, o=1).to(s.D - 2.4, 1.4, o=0))
    s.add(Node(None, 800, 900, depth=.2, kids=[Node(None, 0, -690, kids=[Node(None, glow=[210, "#fbe08a4d"]), Node(sunny(0, 0, 48), size=1.2)]), Node(None, 0, 690, kids=[Node(None, glow=[210, "#c9d8ff55"]), Node(C(0, 0, 40, "#f6e7b0", GOLD, 2), size=1.2)])], r=-24).to(0, s.D, LINEAR, r=348))
    s.add(hills, green)
    for i, (n, x) in enumerate((("gostaham", 0), ("tus", 150), ("gudarz", 300), ("zavareh", 450), ("gorazeh", 600), ("giv", 750))):
        s.add(rides(n, x - 320, 724, s=.36)).step(0, s.D, x=x + 480, period=.9)
    s.add(rakhsh(610, 730, True, s=.42)).step(0, s.D, x=1410, period=.9)
    s.add(trees(("blossom", 1440, 790, 420), depth=.95))
    s.add(desk(730, 838))
    man = s.add(poet(560, 834, seated=True, s=1.26, front=(90, -84), back=(-40, -60)))
    man.front.hand.add(pen())
    man.front.shake(.3, 2, 6, .45).hold(s.at(1), 84, -160, .7)
    man.talk((.4, s.D - 1.4))
    man.head.to(s.at(1), .7, r=-7)
    s.add(petals(900, 240, 1500, 30))
    s.cam((0, -60, 50, 1.2), (s.D, -60, 40, 1.28))
    return f
