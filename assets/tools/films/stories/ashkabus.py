"""Rostam and Ashkabus."""
import re
from cast import *
from sets import *
from stage import Film
from manuchehr import aim, later

GIANT = {"robe": "#7a559c", "trousers": "#5b6b3a", "hat": "helmet", "beard": "#1b1118", "motif": "#f0d078"}


def giant(x, y, **k):
    """Ashkabus on his fine horse."""
    return Horse(x, y, **{"s": 1.02, "col": "#1d1a24", "cloth": "#c4382f", "flip": -1, **GIANT, **k})


def giant_on_foot(x, y, **k):
    return Person(x, y, "#7a559c", None, "helmet", "#1b1118", **{"s": 1.4, "flip": -1, "motif": "#f0d078", "sash": "#5b6b3a", "front": (34, -108), **k})


def rohham(x, y, **k):
    return Horse(x, y, **{"s": .78, "col": "#5c6a80", "cloth": "#d9a93a", "mane": "#2b3344", "robe": "#2b4fa0", "trousers": "#8793a3", "hat": "helmet", "beard": "#4a3626", "motif": "#dfe7ee", **k})


def chief(x, y, **k):
    """The commander of the other side."""
    return Person(x, y, "#5a1f2b", "#d9a93a", "crown", "#8d8478", **{"s": 1.14, "flip": -1, "front": (34, -108), "back": (-28, -102), **k})


def mace():
    o = P("M0 40V-130", "none", INK, 12) + P("M0 40V-130", "none", "#8a5a3c", 8) + C(0, -160, 38, "#8793a3", INK, 2) + "".join(P(f"M{34 * math.cos(q):.0f} {-160 + 34 * math.sin(q):.0f}L{58 * math.cos(q):.0f} {-160 + 58 * math.sin(q):.0f}L{34 * math.cos(q + .3):.0f} {-160 + 34 * math.sin(q + .3):.0f}Z", "#dfe7ee", INK, 1.2) for q in (i * math.pi / 4 for i in range(8))) + C(-10, -170, 9, "#dfe7ee")
    return extra(o, size=1.4)


def eagle_arrow(s=1, **k):
    """The arrow of Rostam: a shining point and four eagle feathers. It points to the right; the hand is at 0."""
    o = P("M-150 0H150", "none", INK, 9) + P("M-150 0H150", "none", "#c98f4a", 6) + P("M146 -13L204 0L146 13L156 0Z", "#f4f8fb", INK, 1.6) + P("M154 0H194", "none", "#8fa3b5", 1.6)
    for x in (-150, -104):
        for d in (-1, 1):
            o += P(f"M{x + 40} 0L{x + 22} {d * 20}L{x - 22} {d * 22}L{x - 6} 0Z", "#8a5a3c", INK, 1.3) + "".join(P(f"M{x + 28 - q * 12} {d * 2}L{x + 14 - q * 12} {d * 17}", "none", "#f3e2c2", 1.6) for q in range(3))
    return Node(o, s=s, size=max(1.2, 1.3 * s), kids=[Node(None, 176, 0, glow=[56, "#ffffffcc"]).swing("s", .25, 1.2)], **k)


def archer(x, y, pull=(40, 70, 104), **k):
    """Rostam with his bow; .bows are the bow at rest, half drawn and drawn."""
    p = rostam(x, y, **{"front": (30, -104), "back": (-28, -100), **k})
    p.bows = [Node(scenes.bow(0, 0, 1, 0, q, 92 - i * 5), s=1.05, size=max(1.3, 1.2 * p.at["s"]), o=0 if i else 1) for i, q in enumerate(pull)]
    p.bows.insert(0, Node(re.sub(r'<path d="M-?\d+ 0H58.*', "", scenes.bow(0, 0, 1, 0, 24, 92)) + "</g>", s=1.05, size=max(1.3, 1.2 * p.at["s"])))
    p.bows[1].at["o"] = 0
    p.front.hand.add(*p.bows)
    belt = "".join(G(P("M0 0V-44", "none", "#a8743f", 3.4) + P("M0 -30l-7 -8v-18l7 7l7 -7v18Z", "#f7f3ea", INK, .9), f"translate({-6 + i * 7} -92) rotate({18 + i * 8})") for i in range(3))
    p.arrows = Node(belt, 14, 0, size=max(1.3, 1.1 * p.at["s"]))
    p.hold.kids.insert(2, p.arrows)
    return p


def use(p, t, which, dur=.12):
    """Shows one of the bows of an archer."""
    for i, b in enumerate(p.bows):
        b.to(t, dur, o=1 if i == which else 0)


def point(p, t, angle=0, dur=.3):
    """Points all the bows of an archer: 0 forward, negative up."""
    for b in p.bows:
        aim(p.front, b, t, angle, dur)


def draw(p, t, full=True, y=-150):
    """Lifts the bow and draws it."""
    p.front.hold(t, 100, y, .4)
    p.back.hold(t, 34, y, .4)
    point(p, t, 0, .4)
    use(p, t + .1, 1)
    p.back.hold(t + .5, 4, y, .4)
    use(p, t + .7, 2)
    if full:
        p.back.hold(t + .95, -22, y + 2, .4)
        use(p, t + 1.15, 3)


def armies(s, depth=.8):
    """Iran on the left and Turan on the right, small and far."""
    for i, (x, c) in enumerate(((60, "#2f7a56"), (230, "#f0c25a"), (1390, "#7a559c"), (1550, "#2b2630"))):
        s.add(flag(x, 700, 210, c, seed=i, flip=1 if x < 800 else -1, w=84, depth=depth))
    for i in range(4):
        s.add(soldier(-10 + i * 96, 716 + i % 2 * 12, i, s=.62, front=(24, -108), depth=depth), soldier(1330 + i * 96, 716 + i % 2 * 12, i + 2, s=.62, flip=-1, front=(24, -108), depth=depth))


def film():
    f = Film("ashkabus", "#6b1f2c")
    land = [far_hills([ROCK[1], ROCK[3], ROCK[0]], 420, .3, 5), meadow(630, *SAND, step=92)]
    green = [far_hills(None, 420, .3, 25), meadow(630)]

    # two armies
    s = f.shot(0, 0, 1)
    s.add(sky("dawn"), sun(800, 200, 1.2), *land)
    for side, x0 in ((1, -60), (-1, 1660)):
        for i in range(2):
            s.add(flag(x0 + side * (120 + i * 200), 730, 270, (("#2f7a56", "#f0c25a"), ("#7a559c", "#2b2630"))[side < 0][i], flip=side, seed=i + (side < 0)))
        for i in range(8):
            h = s.add(knight(x0 + side * (i % 4 * 140 - 300 + i // 4 * 60), 750 + i // 4 * 84, i + (side < 0), s=.54, flip=side))
            pike = spear(210)
            h.front.hand.add(pike)
            h.front.hold(0, 90, -108, .1)
            aim(h.front, pike, 0, 5, .1)
            h.step(0, s.D * .7, x=h.at["x"] + side * 210, period=.95)
    s.cam((0, 0, 60, 1.26), (s.D, 0, 40, 1.08))

    # a voice like a drum
    s = f.shot(0, 1, 4)
    s.add(sky("gold"), drift(170, 1, 300, 12), *land)
    armies(s)
    a = s.at(1)
    big = s.add(giant(1850, 846))
    club = mace()
    big.front.hand.add(club)
    big.front.hold(0, 80, -100, .1)
    aim(big.front, club, 0, 10, .1)
    big.step(0, a - .3, x=980, period=1.05)
    big.rear(a - .2, -16, .4, .2)
    big.front.hold(a - .2, 60, -220, .4)
    aim(big.front, club, a - .2, 10, .4)
    big.head.talk((a, s.D - .3))
    waves = [Node(P(f"M0 {-r}A{r} {r} 0 0 0 0 {r}", "none", "#8a2433", 7), 880, 480, o=0, s=.4, size=1.2) for r in (70, 70, 70)]
    for i, w in enumerate(waves):
        t = a + .1 + i * .35
        s.add(w.to(t, .1, o=.8).to(t, 1.4, OUT, s=2.6, x=700).to(t + 1.4, .2, o=0))
    s.cam((0, 120, 50, 1.12), (a, 40, 40, 1.14), (s.D, 80, -20, 1.24))

    # Rohham
    s = f.shot(0, 4)
    s.add(sky("day"), drift(170, 1, 300, 12), *land)
    armies(s)
    a = s.at(1)
    man = s.add(rohham(-200, 850))
    man.gallop(0, 1.3, x=360, ease=OUT)
    arms = later(bow(0, 0, 0, 1), .8)
    man.front.hand.add(arms)
    man.front.hold(.8, 106, -130, .4)
    aim(man.front, arms, .8, 0, .4)
    man.back.hold(.8, 16, -128, .4)
    big = s.add(giant(1130, 846))
    club = mace()
    big.front.hand.add(club)
    big.front.hold(0, 80, -100, .1)
    aim(big.front, club, 0, 10, .1)
    t, n = 1.5, 0
    while t < a - .5:
        x, y = 1066 + n % 2 * 14, 520 + n % 3 * 26
        s.add(arrow(t, 480, 610, x, y, .3).to(t + .34, .5, OUT, x=x - 100, y=y - 90, r=-150).to(t + .8, .6, IN, y=800, x=x - 170).to(t + 1.5, .4, o=0))
        s.add(Node(None, x, y, o=0, dust=dict(n=8, box=[-4, -4, 4, 4], vy=-20, sway=40, life=.4, size=[1.5, 3], colors=["#fff6c0", "#f9d35c"])).to(t + .32, .04, o=1).to(t + .5, .2, o=0))
        man.back.hold(t, -14, -126, .12).hold(t + .3, 16, -128, .3)
        t, n = t + .75, n + 1
    big.head.talk((2, a - .6))
    big.front.hold(a - .2, 50, -224, .4)
    aim(big.front, club, a - .2, 0, .4)
    big.gallop(a, 1.6, x=800)
    big.front.hold(a + 1.3, 116, -170, .3)
    aim(big.front, club, a + 1.3, 40, .3)
    arms.to(a, .3, o=0)
    man.front.hold(a, 60, -90, .4)
    man.rear(a + .1, -18, .3, .1)
    man.to(a + .9, .3, sx=-1)
    man.gallop(a + 1.1, 2.6, x=-700)
    s.cam((0, -60, 50, 1.14), (a, 0, 40, 1.14), (s.D, -40, 40, 1.2))

    # on foot
    s = f.shot(1)
    s.add(sky("dusk"), drift(170, 1, 900, 10), *green)
    s.add(extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 1240, 780, 1.2), flag(1010, 740, 260, "#2f7a56"))
    a = s.at(1)
    horse = s.add(rakhsh(340, 846, s=.86))
    horse.hold.to(0, .01, r=5)
    horse.hold.swing("sy", .012, 1.4)
    hero = s.add(archer(760, 834, s=1.2))
    hero.arrows.at["o"] = 0
    for b in hero.bows:
        b.at["o"] = 0
    page = s.add(soldier(1010, 826, 2, s=1.02, flip=-1, front=(70, -130)))
    held = Node(hero.bows[0].art, s=1, size=1.3)
    page.front.hand.add(held)
    aim(page.front, held, 0, 0, .1)
    hero.talk((.2, 1.8))
    hero.front.hold(.2, 80, -210, .3).hold(.7, 90, -120, .2, IN)
    hero.turn(a - .2, -1)
    hero.walk(a - .1, .8, x=640, pace=.4)
    hero.front.hold(a + .4, 74, -150, .5)
    hero.head.to(a + .6, .5, r=8)
    m = a + (s.D - a) * .4
    hero.turn(m, 1)
    hero.walk(m + .1, .6, x=800, pace=.35)
    hero.front.hold(m + .4, 90, -130, .4)
    held.to(m + .8, .2, o=0)
    use(hero, m + .8, 0, .2)
    point(hero, m + .8, 0, .2)
    hero.front.hold(m + 1.1, 60, -110, .4)
    point(hero, m + 1.1, 24, .4)
    hero.back.hold(m + 1.2, 16, -96, .4)
    page.turn(m + 1.6, -1)
    page.walk(m + 1.9, 1.5, x=600, pace=.4)
    hero.arrows.to(m + 1.5, .3, o=1)
    hero.back.hold(m + 1.9, -28, -100, .4)
    hero.walk(m + 2, s.D - m - 1.6, x=1160, pace=.6)
    s.cam((0, -60, 50, 1.2), (a, -100, 50, 1.26), (m, 0, 60, 1.24), (s.D, 160, 50, 1.2))

    # man of war
    s = f.shot(2, 0, 5)
    s.add(sky("day"), drift(170, 1, 300, 12), *land)
    armies(s)
    a, b, c = s.at(1), s.at(2), s.at(3)
    hero = s.add(archer(-160, 836, s=1.16))
    point(hero, 0, 24, .1)
    hero.walk(0, 1.8, x=470)
    big = s.add(giant(1100, 846))
    big.to(0, .1, sx=1)
    big.step(0, 1.2, x=1250, period=1)
    big.to(a + .2, .3, sx=-1)
    hero.talk((.3, b - .2))
    hero.back.hold(1, 60, -190, .5).hold(b, -28, -100, .6)
    big.rear(b, -14, .4, .1)
    big.head.talk((b, b + 1.4), (c, s.D - .3))
    big.rider.swing("y", 5, .34, 0, b, c)
    big.step(b + 1.2, 1.4, x=990, period=1)
    big.front.hold(c, 110, -140, .5).shake(c + .5, s.D - .4, 13, .6)
    s.cam((0, -60, 50, 1.14), (b, 60, 40, 1.16), (s.D, 80, 10, 1.4))

    # his answers
    s = f.shot(2, 5)
    s.add(sky("dawn"), drift(170, 1, 600, 12), *green)
    armies(s)
    a, b, c, d = s.at(1), s.at(2), s.at(3), s.at(4)
    hero = s.add(archer(530, 836, s=1.2))
    point(hero, 0, 24, .1)
    big = s.add(giant(1040, 846))
    hero.talk((.1, a - .2), (b, c + .8), (d, s.D - .5))
    hero.back.hold(.1, 30, -150, .4).hold(a, -28, -100, .5).hold(b, 64, -180, .5).hold(d, 88, -150, .5)
    big.head.talk((a, b - .2))
    big.front.hold(a, 110, -140, .4).shake(a + .4, b - .3, 14, .5).hold(b, 90, -90, .6)
    s.add(thought(780, 300, Node(None, kids=[rakhsh(0, 84, s=.36)]), t=a + .1, s=.8).to(b - .1, .4, o=0))
    lift = Node(None, kids=[rostam(-60, 92, s=.66, front=(60, -190)), Person(90, 96, "#7a559c", None, "helmet", "#1b1118", s=.62, seated=True, flip=-1, motif="#f0d078", sash="#5b6b3a")])
    s.add(thought(790, 300, lift, t=b + .3, s=.9).to(d - .1, .4, o=0))
    big.hold.swing("r", 2, 1.2, 0, d, s.D)
    hero.lean(d + .3, 6, .5)
    s.add(thought(790, 310, Node(None, kids=[Horse(0, 84, .42, 1, "#1d1a24", "#c4382f", "#0f0c14")]), t=d + .1, s=.9))
    s.cam((0, -160, 40, 1.4), (a, 20, 20, 1.22), (b, -40, 30, 1.24), (d, -40, 30, 1.2), (s.D, -30, 30, 1.3))

    # the horse falls
    s = f.shot(3, 0, 4)
    s.add(sky("gold"), drift(170, 1, 300, 12), *land)
    armies(s)
    a, b, c = s.at(1), s.at(2), s.at(3)
    hero = s.add(archer(400, 836, s=1.16))
    big = s.add(giant(1080, 846))
    big.front.hold(.2, 104, -70, .5).shake(.8, a - 1.6, 9, .7)
    draw(hero, a - 2.1)
    s.add(arrow(a - .55, 560, 654, 930, 690, .2, stay=False))
    use(hero, a - .55, 0, .05)
    hero.back.hold(a - .55, -44, -150, .12)
    big.rear(a - .3, -20, .3, 0)
    big.rider.to(a + .2, .6, IN, y=60, x=60).to(a + .5, .3, o=0)
    big.hold.to(a + .35, .7, IN, r=6, y=-96)
    for leg, low, hind in big.legs:
        leg.to(a + .35, .6, r=74 if hind else -78)
        low.to(a + .35, .6, r=-90 if hind else 100)
    s.add(later(dustcloud(1080, 836, 420, n=36), a + .6, .2).to(a + 2, .6, o=0))
    down = s.add(giant_on_foot(1270, 836, seated=True, front=(40, -90), back=(-30, -60), o=0).show(a + .8, .3))
    down.front.hold(c + .3, 70, -60, .8)
    down.head.to(c + .5, .6, r=12)
    hero.front.hold(b - .2, 60, -110, .4)
    point(hero, b - .2, 24, .4)
    hero.back.hold(b - .2, -28, -100, .4)
    hero.talk((b, s.D - .3))
    hero.hold.swing("y", 5, .34, 0, b, c)
    hero.head.to(b, .3, r=-9).to(c, .4, r=0)
    hero.back.hold(c, 84, -140, .5)
    s.cam((0, 0, 40, 1.14), (a, 60, 40, 1.2), (s.D, 20, 50, 1.24))

    # a rain of arrows
    s = f.shot(3, 4)
    s.add(sky("storm"), drift(170, 1.2, 300, 16, c="#dfe3ec", c2="#59657f"), *land)
    armies(s)
    a = s.at(1)
    hero = s.add(archer(440, 836, s=1.16))
    point(hero, 0, 24, .1)
    s.add(dustcloud(1200, 836, 300))
    foe = s.add(giant_on_foot(1130, 836))
    arms = extra(scenes.bow(0, 0, 1, 0), 0, 0, .95)
    foe.front.hand.add(arms)
    foe.front.hold(0, 94, -150, .1)
    aim(foe.front, arms, 0, 0, .1)
    foe.back.hold(0, 10, -150, .1)
    t, n = .3, 0
    while t < s.D - .5:
        s.add(arrow(t, 990, 620, 170 + n * 137 % 560, 800 - n % 3 * 24, .62, drop=-16).to(t + 1.6, .5, o=0))
        if n % 2 == 0:
            foe.back.hold(t, -24, -150, .1).hold(t + .22, 10, -150, .2)
        t, n = t + .24, n + 1
    foe.head.talk((.2, 1.8))
    hero.lean(.5, -8, .3).lean(1.1, 7, .3).lean(1.7, -5, .3).lean(2.3, 0, .3)
    hero.talk((a, s.D - .2))
    hero.back.hold(a, 74, -160, .5)
    hero.head.to(a, .4, r=-6)
    foe.head.to(a + .4, .5, r=9)
    s.cam((0, 40, 40, 1.14), (s.D, -40, 50, 1.26))

    # one arrow
    s = f.shot(4, 0, 2)
    s.add(sky("gold"), *green)
    a = s.at(1)
    hero = s.add(archer(620, 1000, s=2.7, pull=(40, 76, 112)))
    point(hero, 0, 40, .1)
    hero.hold.kids.remove(hero.back)
    hero.hold.kids.append(hero.back)
    pick = eagle_arrow(.42)
    pick.at["o"] = 0
    hero.back.hold(.1, 26, -100, .5)
    hero.back.hand.add(pick.show(.6, .2))
    aim(hero.back, pick, .1, -70, .1)
    hero.back.hold(.8, 66, -150, .7)
    aim(hero.back, pick, .8, -52, .7)
    hero.head.to(1, .5, r=5)
    s.add(Node(None, 900, 420, glow=[320, "#ffffff77"], o=0).to(1.2, .6, o=1).to(a - .3, .4, o=0))
    pick.to(a - .1, .15, o=0)
    draw(hero, a - .3, y=-152)
    hero.head.to(a, .4, r=0)
    hero.hold.swing("x", 1.1, .16, 0, a + .9, s.D)
    for b in hero.bows:
        b.swing("r", .8, .2, 0, a + .9, s.D)
    cry = "M0 -20V-62M30 -12L60 -44M-30 -12L-60 -44"
    for y, way in ((330, 1), (900, -1)):
        s.add(Node(P(cry, "none", "#8a2433", 6), 985, y, sy=way, o=0, size=1.4).to(a + 1.2, .15, o=.9).swing("s", .18, .3))
    s.cam((0, 0, 0, 1.04), (a, 40, 10, 1.1), (s.D, 60, 20, 1.18))

    # the sky kissed his hand
    s = f.shot(4, 2)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(s.at(1) - .4, 1.4, o=1), twinkle(60, o=0).to(s.at(1), 1, o=1), *land)
    a = s.at(1)
    hero = s.add(archer(440, 836, s=1.18, front=(100, -150), back=(-22, -148)))
    hero.bows[0].at["o"] = 0
    hero.bows[3].at["o"] = 1
    point(hero, 0, 0, .01)
    foe = s.add(giant_on_foot(1220, 836, front=(70, -150)))
    use(hero, .7, 0, .05)
    hero.back.hold(.7, -46, -150, .12)
    fly = eagle_arrow(.62, o=0)
    fly.at.update(x=640, y=656)
    s.add(fly.to(.7, .03, o=1).to(.73, .42, LINEAR, x=1130).to(1.14, .04, o=0))
    s.add(flash(1.14, .85, "#fff3c4", .8))
    foe.back.hold(1.2, 10, -130, .3)
    foe.front.hold(1.2, 14, -120, .3)
    foe.to(1.6, .9, IN, r=74, x=1290, y=846)
    foe.head.shut(1.9)
    foe.to(2.3, .7, o=.0)
    s.add(Node(helmet(0, 0, 1.3), 1180, 640, o=0, size=1.7).to(1.7, .05, o=1).to(1.7, .7, IN, y=806, x=1110, r=-96))
    s.add(later(dustcloud(1260, 836, 360, n=30), 2.2, .2))
    hero.front.hold(a - .3, 70, -110, .5)
    point(hero, a - .3, 24, .5)
    hero.back.hold(a - .2, 50, -224, .8)
    hero.head.to(a, .7, r=-10)
    ray = Node(P("M-26 -640H26L120 0H-120Z", lg("#fff3c4", "#f0d078"), "none", 0, .36), 500, 570, o=0, size=.6)
    s.add(ray.to(a, .9, o=1), Node(None, 500, 570, o=0, glow=[200, "#fff6d066"]).to(a, .9, o=1).swing("s", .08, 1.8))
    s.add(Node(None, 500, 560, o=0, dust=dict(n=26, box=[-70, -300, 70, 0], vy=60, sway=20, life=2.2, size=[2, 5], colors=["#fff6da", "#f9d35c"])).to(a, .8, o=1))
    s.cam((0, 20, 40, 1.14), (a - .3, 0, 40, 1.14), (s.D, -240, 10, 1.5))

    # who is this man?
    s = f.shot(5)
    s.add(sky("red"), drift(170, 1, 300, 12, c="#f0c9b0", c2="#8a2433"), *land)
    s.add(extra(more.tent(0, 0, 1, "#5a1f2b", "#d9a93a"), 1330, 780, 1.25), flag(1080, 730, 250, "#2b2630"), flag(200, 720, 240, "#7a559c", flip=-1))
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    s.add(Node(cloth(cr([(-190, 40), (-180, -30), (-90, -66), (0, -48), (130, -52), (190, -10), (190, 40)], True), "#7a559c", GOLD, 22), 330, 800, size=1.2), Node(helmet(0, 0, 1.3), 210, 806, r=-30, size=1.6))
    lord = s.add(chief(1060, 830))
    guards = [s.add(soldier(x, 806, i + 2, s=1, flip=-1)) for i, x in enumerate((1220, 1360))]
    man = s.add(noble(930, 836, 1, s=1.06, flip=-1))
    lord.front.hold(a, 92, -160, .4).hold(a + 1.2, 34, -108, .5)
    lord.talk((a, a + 1), (c, e - .2))
    man.lean(a + .2, 12, .3).lean(a + .7, 0, .3)
    shaft = Node(None, 420, 744, r=-122, kids=[eagle_arrow(.8)])
    s.add(shaft.to(b - .5, .15, o=0))
    far = (b - a - 1.2) / 2
    man.walk(a + .8, far, x=560, pace=.36)
    man.turn(a + .9 + far, 1)
    man.walk(a + 1.2 + far, far + .2, x=850, pace=.36)
    long = Node(eagle_arrow(.8).art, s=.8, size=1.2, o=0)
    man.front.hand.add(long.show(b - .5, .15))
    man.front.hold(b - .5, 60, -110, .3)
    aim(man.front, long, b - .5, -90, .3)
    s.add(Node(None, 900, 640, glow=[200, "#fff0b033"], o=0).to(b, .5, o=1))
    pike = spear(250)
    guards[0].front.hand.add(pike)
    guards[0].front.hold(0, 50, -110, .1)
    aim(guards[0].front, pike, 0, 0, .1)
    lord.front.hold(b + .6, 70, -170, .5).hold(c, 84, -140, .4)
    lord.head.to(b + .5, .5, r=-7)
    man.head.to(d, .3, r=8).to(d + .35, .3, r=-7).to(d + .7, .3, r=6).to(d + 1.05, .3, r=0)
    for i, g in enumerate(guards):
        g.head.to(d + .3 + i * .2, .3, r=8).to(d + .7 + i * .2, .3, r=-7).to(d + 1.1 + i * .2, .3, r=0)
    shade = Node(G(looks(-190, "leopard", "#7a3a1c", False, more.SK2, "#c4382f", 1.12), "translate(0 255)"), s=1.2, size=1.4)
    s.add(thought(1000, 310, shade, t=e, s=.95))
    lord.front.hold(e, 16, -124, .6)
    lord.lean(e + .3, -7, .8)
    lord.hold.swing("x", 1.8, .18, 0, e + .5, s.D)
    s.wash("#1a1030", (0, 0), (e, .02), (s.D, .4))
    s.cam((0, -120, 50, 1.16), (a, 0, 50, 1.14), (b, 120, 50, 1.3), (s.D, 170, 50, 1.5))
    return f
