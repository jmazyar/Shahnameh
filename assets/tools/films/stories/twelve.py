"""The battle of the twelve champions."""
from cast import *
from sets import *
from stage import Film
from bizhan import khosrow
from gordafarid import shield

RED, PURPLE = "#c4382f", "#7a559c"
IRAN = [("#c4382f", "#2b4fa0", "#8a5a3c"), ("#d9762b", "#2f7a56", "#e9e2d6"), ("#a8396b", "#1f6f78", "#c76a3a"), ("#c98f28", "#8a2433", "#8a5a3c")]
TURAN = [("#7a559c", "#2a2233", "#2b2630"), ("#3f5a8a", "#5a2a52", "#8f8a96"), ("#5a2a52", "#2b4fa0", "#5a4238"), ("#2f5a5a", "#4a3a5a", "#2b2630")]


def gudarz(x, y, **k):
    return Person(x, y, "#8a2433", "#c98f28", "helmet", "#f7f3ea", **{"s": 1.16, "motif": "#f0d078", "front": (34, -106), **k})


def piran(x, y, **k):
    return Person(x, y, "#2b4fa0", "#7a559c", "helmet", "#a8a096", **{"s": 1.16, "motif": "#dfe7ee", "front": (34, -106), **k})


def gudarz_rides(x, y, **k):
    return Horse(x, y, **{"s": .82, "col": "#e9e2d6", "cloth": "#8a2433", "mane": "#b9ada0", "robe": "#c98f28", "trousers": "#8a2433", "hat": "helmet", "beard": "#f7f3ea", **k})


def piran_rides(x, y, **k):
    return Horse(x, y, **{"s": .82, "flip": -1, "col": "#2b2630", "cloth": "#7a559c", "robe": "#7a559c", "trousers": "#2b4fa0", "hat": "helmet", "beard": "#a8a096", "motif": "#dfe7ee", **k})


def champion(side, i, x, y, **k):
    robe, trousers, col = (IRAN if side > 0 else TURAN)[i % 4]
    return Horse(x, y, **{"s": .7, "flip": side, "col": col, "cloth": RED if side > 0 else PURPLE, "mane": mix(col, "#000000", .45), "robe": robe, "trousers": trousers, "hat": "helmet", "beard": "#241914" if i % 2 else None, "front": (98, -160), **k})


def foot(side, i, x, y, **k):
    robe = (IRAN if side > 0 else TURAN)[i % 4][0]
    return Person(x, y, robe, None, "helmet", "#241914" if i % 2 else None, **{"s": 1, "flip": side, "front": (40, -120), **k})


def buckle(h, t, dur=.6):
    """A horse goes down on its knees."""
    h.hold.to(t, dur, IN, y=-h.FLOOR + 84, r=13)
    for a, b, hind in h.legs:
        a.to(t, dur, r=30 if hind else -64)
        b.to(t, dur, r=-96 if hind else 118)
    return h


def flying_spear(t, x0, y0, x1, y1, dur=.5):
    way = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return Node(more.spear(0, 110, 230, 0), x0, y0, r=way + 82, o=0, size=1.3).to(t, .03, o=1).to(t + .03, dur, LINEAR, x=x1, y=y1, r=way + 98).to(t + dur + .04, .08, o=0)


def film():
    f = Film("twelve", "#1a3277")
    slope = lambda: ridge([(-240, 760), (300, 740), (620, 690), (820, 590), (1000, 480), (1200, 420), (1420, 300), (1860, 200)], .95, 560, 116, [ROCK[4], ROCK[2], ROCK[0]], 7)

    # two tired armies
    s = f.shot(0, 0, 1)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 4), meadow(640, "#c9bf8c", "#9a9464"))
    s.add(flag(210, 740, 300, RED), flag(1390, 740, 300, PURPLE, -1))
    for side in (1, -1):
        for row in range(2):
            for i in range(4):
                p = s.add(foot(side, i + row, 800 - side * (690 - i * 118 - row * 50), 752 + row * 74, s=.92 + row * .1))
                p.front.hand.add(spear(220))
                p.front.hold(0, 40, -124, .01)
                p.head.to(.6 + i * .3, .8, r=13)
                p.lean(1 + i * .3, 8, 1)
                p.hold.swing("x", 2, 3.2, i * .2)
    s.add(dustcloud(800, 800, 900, n=14))
    s.cam((0, 0, 30, 1.06), (s.D, 0, 40, 1.18))

    # the two commanders
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(800, 160), drift(170, 1, 200, 12), far_hills([ROCK[4], ROCK[2]], 440, .35, 14), meadow(640))
    for side, c in ((1, RED), (-1, PURPLE)):
        for i in range(5):
            s.add(champion(side, i, 800 - side * (760 - i * 104), 720 + (i % 2) * 12, s=.42)).front.hand.add(spear(200))
        s.add(flag(800 - side * 420, 716, 230, c, side))
    m = s.D * .33
    one, two = s.add(gudarz(120, 836)), s.add(piran(1480, 836, flip=-1))
    one.walk(0, m - .6, x=640, pace=.5)
    two.walk(0, m - .6, x=960, pace=.5)
    for p in (one, two):
        p.lean(m - .4, 14, .5).lean(m + .6, 0, .5)
    helmets = Node(None, kids=[Node(helmet((i % 5 - 2) * 58 + (i // 5) * 14, 64 - (i // 5) * 58, .82), size=1.3) for i in range(10)])
    s.add(thought(470, 290, helmets, t=m + .5, s=.9).to(m + 4.4, .7, o=0))
    one.head.to(m + .7, .6, r=13).to(m + 4.6, .5, r=0)
    one.front.hold(m + .8, 14, -132, .6).hold(m + 4.6, 34, -106, .6)
    s.add(thought(1120, 290, Node(more.book(0, 20, 1.05), size=1.3), t=m + 4.8, s=.85))
    two.front.hold(m + 4.8, 60, -150, .6)
    two.head.to(m + 4.8, .6, r=9)
    s.cam((0, 0, 30, 1.08), (m, 0, 50, 1.16), (s.D, 20, 50, 1.26))

    # let the best men fight
    s = f.shot(0, 2)
    s.add(sky("gold"), drift(170, 1, 900, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 24), meadow(640, "#dcd59a", "#b3ab6c"))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(flag(100, 760, 300, RED), flag(1500, 760, 300, PURPLE, -1))
    lines = {side: [s.add(foot(side, i, 800 - side * (650 - i * 118), 770, s=.96)) for i in range(4)] for side in (1, -1)}
    one, two = s.add(gudarz(690, 836, s=1.2)), s.add(piran(910, 836, s=1.2, flip=-1))
    two.talk((.1, a), (b, c))
    two.front.hold(.1, 74, -146, .5).hold(b, 90, -168, .5)
    one.nod(a, 9, .3)
    one.talk((a, b), (c, s.D - 1.4))
    one.front.hold(a, 80, -130, .5)
    two.turn(b + .2, 1)
    one.turn(b + .4, -1)
    one.front.hold(b + .5, 96, -170, .5).hold(c, 40, -110, .5)
    for side in (1, -1):
        for i in (1, 3):
            p = lines[side][i]
            p.walk(b + .8 + i * .2, .8, y=812, x=p.at["x"] - side * 30, pace=.3)
            p.front.hold(b + 1.4 + i * .2, 54, -230, .4)
    one.turn(c, 1)
    two.turn(c, -1)
    for p in (one, two):
        p.front.hold(c + 1, 92, -124, .6)
        p.nod(c + 2, 8, .4)
    s.cam((0, 0, 50, 1.24), (b, 0, 40, 1.12), (s.D, 0, 50, 1.28))

    hill = lambda x, w=430, top=430: ridge([(x - w, 720), (x - w * .55, top + 120), (x - 90, top + 8), (x + 90, top + 8), (x + w * .55, top + 120), (x + w, 720)], .85, 300, 112, [ROCK[4], ROCK[0], ROCK[2]], 5)
    # ten pairs ride out
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), sun(800, 190, 1.1), drift(170, 1, 900, 12), far_hills(None, 520, .3, 34), hill(250), hill(1350), meadow(660))
    a = s.at(1)
    for x, c, side in ((250, RED, 1), (1350, PURPLE, -1)):
        for i in range(2):
            p = s.add(foot(side, i, x - 60 + i * 120, 452, s=.52, depth=.85))
            p.front.hold(a + .4, 40, -230, .5)
        s.add(Node(P("M0 0V-170", "none", INK, 7) + P("M0 0V-170", "none", "#7a4a2a", 4.5) + C(0, -174, 7, GOLD, INK, 1.2), x, 452, depth=.85, size=1).to(a, .5, y=440).to(a + .5, .4, y=452))
    for side in (1, -1):
        for i in range(5):
            h = s.add(champion(side, i, 800 - side * (1010 + (i % 3) * 120), 690 + i * 38, s=.5 + i * .05))
            h.front.hand.add(spear(210) if i % 2 else blade(160, 1))
            h.gallop(0, 2.6 + i * .1, x=800 - side * (640 - (i % 3) * 195), ease=OUT)
            h.front.hold(a + i * .15, 60, -246, .4)
    s.cam((0, 0, 20, 1.04), (a, 0, 20, 1.08), (s.D, 0, 0, 1.16))

    # Giv takes Goruy alive
    s = f.shot(1, 2, 3)
    s.add(sky("red"), far_hills([ROCK[1], ROCK[3]], 420, .35, 44), meadow(640, *SAND, step=92))
    giv = s.add(champion(1, 0, 60, 850, s=.84))
    foe = s.add(champion(-1, 2, 1150, 844, s=.8, beard="#1b1118"))
    foe.to(.1, .3, sx=1)
    giv.gallop(0, 2.4, x=420)
    foe.gallop(.4, 1.8, x=1130)
    giv.front.hold(.3, 60, -250, .4).hold(1.9, 130, -190, .25, IN).hold(3.2, 90, -130, .5)
    rope = P(cr([(0, 0), (160, -60), (360, -40), (560, 20)]), "none", "#5a3620", 5) + P(cr([(550, 0), (610, -16), (660, 14), (624, 52), (560, 46)], True), "none", "#5a3620", 5)
    s.add(Node(rope, 520, 566, sx=.05, o=0, size=1.2).to(1.95, .1, o=1).to(2, .4, OUT, sx=.98))
    foe.front.hold(2.5, 30, -130, .3)
    foe.back.hold(2.5, 16, -126, .3)
    foe.head.to(2.6, .5, r=13)
    foe.rear(2.45, -14, .3, .1)
    giv.head.talk((3.2, s.D - .5))
    giv.step(3.6, s.D - 3.4, x=350, period=1.2)
    s.cam((0, -40, 40, 1.12), (s.D, 20, 50, 1.24))

    # Bizhan and Ruyin
    s = f.shot(1, 3, 4)
    s.add(sky("storm"), drift(160, 1.2, 200, 12, c="#dfe7ee", c2="#5d7da3"), far_hills(more.NIGHT, 430, .35, 54), meadow(640, "#a9c0a0", "#7f9f80"))
    hero = s.add(Person(420, 836, "#d9762b", "#2b4fa0", "helmet", None, s=1.18, motif="#f0d078"))
    foe = s.add(foot(-1, 0, 1180, 836, s=1.16))
    for p, x in ((hero, 650), (foe, 950)):
        p.front.hand.add(blade(165, 1.15))
        p.back.hand.add(shield(.7))
        p.back.hold(0, 20, -112, .01)
        p.front.hold(0, 44, -240, .01)
        p.walk(0, .9, x=x, pace=.25)
    for q, t in enumerate((1, 1.8, 2.7)):
        for p in (hero, foe) if q < 2 else (hero,):
            p.front.hold(t, 80, -228, .16, IN).hold(t + .3, 44, -240, .3)
        s.add(Node(None, 800, 580, o=0, dust=dict(n=14, box=[-6, -6, 6, 6], vy=-30, sway=50, life=.5, size=[2, 4], colors=["#fff6c0", "#f9d35c"])).to(t + .14, .05, o=1).to(t + .35, .2, o=0))
    s.add(flash(2.84, .7))
    foe.lean(2.9, -24, .5)
    foe.to(2.9, .8, IN, y=960, x=1010).to(3.4, .4, o=0)
    s.add(Node(helmet(0, 0, 1.25), 1010, 640, r=-20, o=0, size=1.6).to(3.3, .1, o=1).to(3.35, .5, IN, y=826, r=-100))
    s.cam((0, 0, 50, 1.16), (s.D, 0, 50, 1.3))

    # ten flags
    s = f.shot(1, 4)
    s.add(sky("day"), sun(1250, 170), drift(170, 1, 500, 12), far_hills(None, 500, .3, 34), ridge([(-240, 700), (100, 560), (320, 440), (560, 400), (900, 392), (1240, 410), (1460, 480), (1860, 640)], .85, 320, 112, [ROCK[4], ROCK[0], ROCK[2]], 5))
    a = s.at(1)
    poles = [s.add(flag(360 + i * 96, 430 - 20 * math.sin(i * .35), 180, RED, 1, 58, i, depth=.85, s=.86)) for i in range(10)]
    s.add(meadow(660))
    for i, p in enumerate(poles):
        p.at.update(sy=.02, o=0)
        t = .5 + i * (a - .8) / 10
        p.to(t, .05, o=1).to(t, .5, OUT, sy=1)
    for i in range(4):
        t = i * (a - .2) / 4
        y = 850 if i % 2 else 830
        h, g = champion(1, i + 1, -160, y, s=.72), champion(-1, i, 1760, y, s=.72)
        s.add(h, g)
        h.front.hand.add(blade(165, 1.1) if i % 2 else spear(220))
        g.front.hand.add(spear(200) if i % 2 else blade(165, 1.1))
        h.front.hold(0, 60, -250, .01).hold(t + .85, 134, -140, .16, IN)
        h.gallop(t, 1, x=640)
        g.gallop(t, 1, x=930)
        s.add(flash(t + 1, .4, fade=.25))
        g.to(t + 1.1, .2, sx=1)
        g.gallop(t + 1.3, 1.4, x=1900)
        if i < 3:
            h.to(t + 1.2, .2, sx=-1)
            h.gallop(t + 1.4, 1.4, x=-300)
        else:
            h.front.hold(t + 1.4, 60, -250, .4)
            h.rear(t + 1.5, -18, .4, .3)
    s.cam((0, 0, 20, 1.06), (a, 0, 20, 1.08), (s.D, 0, -10, 1.16))

    # the two old men
    s = f.shot(2, 0, 2)
    s.add(sky("gold"), drift(160, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 420, .35, 64), meadow(640, *SAND, step=92))
    a = s.at(1)
    one, two = s.add(gudarz_rides(180, 850)), s.add(piran_rides(1420, 850))
    one.step(0, 1.6, x=360)
    two.step(0, 1.6, x=1240)
    third = (s.D - a) / 3
    for h, side in ((one, 1), (two, -1)):
        w1, w2, w3 = blade(165, 1.15), spear(230), bow(0, 0, 0, 1)
        w2.at["r"] = 180
        w2.at["o"] = w3.at["o"] = 0
        w1.to(a + third, .1, o=0)
        w2.to(a + third, .1, o=1).to(a + 2 * third, .1, o=0)
        w3.to(a + 2 * third, .1, o=1)
        h.front.hand.add(w1, w2, w3)
        h.front.hold(1, 60, -250, .5).hold(a + .8, 132, -150, .16, IN).hold(a + third, 100, -170, .2).hold(a + third + .5, 136, -150, .16, IN).hold(a + 2 * third, 132, -168, .3)
        h.back.hold(a + 2 * third + .1, 36, -160, .3)
        h.gallop(a - .3, 1.2, x=800 - side * 265)
        h.gallop(a + 2 * third - .2, .9, x=800 - side * 385)
    for t in (a + .94, a + third + .64):
        s.add(Node(None, 800, 600, o=0, dust=dict(n=18, box=[-10, -10, 10, 10], vy=-30, sway=60, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t, .05, o=1).to(t + .25, .2, o=0))
    s.add(arrow(a + 2 * third + .7, 660, 590, 1000, 560, .3, False), arrow(a + 2 * third + .8, 940, 600, 560, 570, .3, False))
    s.cam((0, 0, 40, 1.08), (a, 0, 50, 1.18), (s.D, 0, 50, 1.24))

    # the horse falls
    s = f.shot(2, 2)
    s.add(sky("dusk"), drift(170, 1, 200, 10), far_hills([ROCK[1], ROCK[3]], 400, .35, 64), slope(), meadow(740, "#d5c69a", "#b09a68", depth=1))
    a = s.at(1)
    one = s.add(gudarz_rides(150, 850))
    one.front.hand.add(bow(0, 0, 0, 1))
    one.front.hold(0, 132, -168, .01)
    one.back.hold(0, 36, -160, .01)
    two = s.add(piran_rides(760, 850))
    s.add(arrow(.7, 260, 590, 670, 680, .35, False))
    buckle(two, 1.1)
    s.add(flash(1.06, .4))
    two.rider.to(1.3, .5, r=34, y=-20).to(1.75, .1, o=0)
    s.add(dustcloud(740, 836, 340, o=0).to(1.4, .2, o=1).to(3, .8, o=0))
    down = s.add(piran(985, 836, seated=True, flip=-1, o=0, front=(30, -80), back=(-10, -56)))
    down.show(1.72, .12)
    down.lean(1.8, 20, .3).lean(2.8, 4, .6)
    down.front.hold(2.2, 2, -96, .5)
    up = s.add(piran(985, 836, o=0, front=(-4, -112), back=(-22, -84)))
    down.hide(a - .7, .2)
    up.show(a - .75, .2)
    up.walk(a - .4, 1.6, x=1060, y=700, pace=.3)
    up.walk(a + 1.2, s.D - a - 1.2, x=1190, y=560, pace=.34, s=1.02)
    one.front.hold(a - .4, 100, -110, .6)
    one.step(a, s.D - a, x=330)
    s.cam((0, -60, 40, 1.12), (a - .4, 40, 40, 1.14), (s.D, 120, 0, 1.18))

    # ask for your life
    ledge = lambda: Node(rocks([(980, 600), (1110, 548), (1290, 540), (1430, 590)], 130, 90, [ROCK[4], ROCK[0]], 2), depth=.95, size=.9)
    s = f.shot(3, 0, 4)
    s.add(sky("dusk"), drift(150, 1, 100, 10), far_hills([ROCK[1], ROCK[3]], 400, .35, 64), slope())
    a, b, c = s.at(1), s.at(2), s.at(3)
    old = s.add(piran(1190, 580, s=1.02, flip=-1, front=(-4, -112), back=(-22, -84)))
    s.add(ledge(), meadow(740, "#d5c69a", "#b09a68", depth=1))
    s.add(gudarz_rides(130, 846, robe=None))
    one = s.add(gudarz(500, 836, s=1.2))
    one.head.to(.2, .5, r=-9)
    one.front.hold(.4, 22, -146, .5).hold(a, 96, -170, .5).hold(b, 90, -130, .6).hold(c, 14, -132, .5)
    tear = Node(P("M0 -6Q5 2 0 6Q-5 2 0 -6Z", "#bfe0f0", "#4b7fa0", .8), 8, -20, o=0, size=2)
    one.head.add(tear.to(.8, .3, o=1).to(1.1, 1.4, IN, y=6).to(2.4, .3, o=0))
    one.talk((a, b - .2), (b, c - .2), (c, s.D - .2))
    old.head.to(a + .5, .5, r=8)
    old.hold.swing("r", 1.4, 1.3)
    s.add(thought(800, 270, portrait("crown", "#241914", s=1.1), t=b + 1.2, s=.85).to(c - .2, .5, o=0))
    s.cam((0, -110, 40, 1.24), (a, 0, 20, 1.08), (s.D, 0, 30, 1.14))

    # born to die
    s = f.shot(3, 4, 6)
    s.add(sky("dusk"), ridge([(-240, 560), (200, 520), (560, 420), (900, 350), (1300, 250), (1860, 200)], .7, 560, 120, [ROCK[4], ROCK[2], ROCK[0]], 7), ridge([(-240, 830), (300, 800), (700, 770), (1100, 780), (1860, 720)], 1, 300, 120, [ROCK[0], ROCK[4]], 3))
    a = s.at(1)
    old = s.add(piran(820, 822, s=1.36, flip=-1, front=(-4, -112), back=(-22, -84)))
    old.talk((.2, a - .3), (a, s.D - .3))
    old.head.to(.2, .6, r=-4)
    old.front.hold(.5, 60, -140, .6).hold(a, 8, -136, .5)
    old.lean(a, -4, .5)
    s.add(Node(None, dust=dict(n=24, box=[-100, 200, 1500, 800], vx=140, vy=16, sway=34, life=4, size=[4, 7], colors=["#c98f28", "#d9762b", "#8aa04a"], shape="petal")))
    s.cam((0, 0, 60, 1.2), (s.D, 20, 90, 1.45))

    # the dagger and the spear
    s = f.shot(3, 6)
    s.add(sky("red"), drift(150, 1, 100, 10), far_hills([ROCK[1], ROCK[3]], 400, .35, 64), slope())
    a = s.at(1)
    old = s.add(piran(1190, 580, s=1.02, flip=-1, front=(20, -110), back=(-22, -84)))
    s.add(ledge(), meadow(740, "#d5c69a", "#b09a68", depth=1))
    one = s.add(gudarz(520, 836, s=1.2))
    knife = P("M-5 0L-3 -46L4 -60L6 0Z", "#dfe7ee", INK, 1.3) + rect(-9, 0, 20, 6, GOLD, INK, 1) + rect(-4, 6, 9, 16, "#5a1f2b", INK, 1)
    old.front.hand.add(Node(knife, 0, 0, r=170, size=1.5).to(1.2, .05, o=0))
    old.front.hold(.4, 20, -240, .5).hold(1.05, 96, -160, .16, IN).hold(2, -4, -112, .5)
    s.add(Node(knife, 1090, 420, o=0, size=1.5).to(1.2, .03, o=1).to(1.23, .5, LINEAR, x=560, y=650, r=-560).to(1.75, .05, o=0))
    one.lean(1.75, -10, .15).lean(2.3, 0, .5)
    one.back.hold(1.75, -4, -150, .2)
    one.front.hold(1.8, -6, -150, .3)
    lance = Node(more.spear(0, 110, 230, 0), 0, 0, r=90, o=0, size=1.2)
    one.front.hand.add(lance.to(a - .8, .2, o=1).to(a + .55, .04, o=0))
    one.front.hold(a - .8, 20, -200, .5).hold(a + .4, 98, -180, .16, IN)
    s.add(flying_spear(a + .56, 640, 600, 1160, 470, .45))
    s.add(flash(a + 1.05, .5))
    old.lean(a + 1.1, -14, .5)
    old.to(a + 1.2, 1, IN, y=720).to(a + 1.7, .5, o=0)
    s.add(Node(wash="#120e22", o=0).to(a + 1.1, 1, o=.72))
    s.cam((0, 0, 20, 1.08), (a, 0, 20, 1.12), (s.D, 90, 20, 1.2))

    # shade against the sun
    def rest():
        """Piran lies under his own flag."""
        him = piran(0, 0, s=1.05, front=(20, -112), back=(-20, -106))
        him.head.shut(0)
        return [lying(him, 1050, 792, -88), quilt_(960, 800)]

    def quilt_(x, y):
        return Node(cloth(cr([(-140, 0), (-126, -46), (-40, -66), (60, -58), (132, -40), (142, 0)], True), PURPLE, "#dfe7ee", 22), x, y, size=1.3)

    def shade(o=1, **k):
        """The flag, spread over two spears."""
        return Node(P("M-190 0V-270M190 0V-250", "none", INK, 8) + P("M-190 0V-270M190 0V-250", "none", "#7a4a2a", 5) + P("M-198 -268L-190 -300L-182 -268ZM182 -248L190 -280L198 -248Z", GOLD, INK, 1.2), 925, 812, o=o, size=1.2, kids=[Node(cloth(cr([(-200, -262), (-90, -236), (20, -230), (120, -236), (200, -246), (214, -196), (110, -178), (-10, -172), (-110, -180), (-212, -206)], True), PURPLE, "#dfe7ee", 22), wave=[8, .8, 2.4, 0, 1, 0], size=1.2)], **k)
    s = f.shot(4, 0, 2)
    s.add(sky("gold"), Node(None, 1180, 170, depth=.2, kids=[Node(None, glow=[330, "#fff3b088"]).swing("s", .06, 2), Node(sunny(0, 0, 60)).to(0, 60, LINEAR, r=60)]))
    s.add(ridge([(-240, 460), (200, 440), (560, 420), (900, 350), (1300, 300), (1860, 260)], .5, 460, 116, [ROCK[4], ROCK[2], ROCK[0]], 6), meadow(690, "#e0d3a0", "#b9a86c", step=92))
    a = s.at(1)
    s.add(*rest())
    one = s.add(gudarz(430, 836, s=1.2))
    s.add(gudarz_rides(120, 836, robe=None, s=.74))
    one.head.to(.2, .5, r=12)
    sword_ = blade(165, 1.1)
    one.front.hand.add(sword_.to(a - .9, .4, o=0))
    one.front.hold(0, 30, -100, .01).hold(a - 1, 10, -112, .5)
    banner_ = s.add(flag(690, 800, 270, PURPLE))
    one.walk(a - .3, .6, x=610, pace=.3)
    one.front.hold(a + .2, 72, -160, .4)
    banner_.to(a + .8, .7, x=735, y=812)
    one.walk(a + .8, .7, x=655, pace=.35)
    banner_.to(a + 1.6, .4, o=0)
    roof = s.add(shade(0))
    roof.to(a + 1.55, .4, o=1)
    s.add(Node(P(cr([(-230, 0), (-120, -26), (100, -28), (230, -4), (120, 22), (-120, 22)], True), "#5a4a6a", "none", 0, .3), 940, 806, o=0, size=.8).to(a + 1.6, .6, o=1))
    one.front.hold(a + 2.2, 14, -136, .5)
    one.lean(a + 2.4, 14, .5).lean(a + 3.4, 0, .4)
    one.turn(a + 3.5, -1)
    one.walk(a + 3.7, s.D - a - 3.6, x=330, pace=.5)
    s.cam((0, -60, 50, 1.18), (a, 20, 50, 1.18), (s.D, 40, 50, 1.26))

    # Kay Khosrow weeps
    s = f.shot(4, 2)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(4, 5, o=.85), twinkle(30, o=0).to(6, 3, o=1))
    s.add(ridge([(-240, 460), (200, 440), (560, 420), (900, 350), (1300, 300), (1860, 260)], .5, 460, 116, more.NIGHT, 6), meadow(690, "#a9b08c", "#7f8f70", step=92), trees(("cypress", 1290, 770, 400), ("cypress", 1430, 780, 340)))
    m = s.D * .55
    body = Node(None, kids=rest() + [shade()])
    s.add(body.to(m, 1.2, o=0))
    tomb = P("M-190 0V-70H190V0Z", "#d9d2e6", INK, 2) + P("M-150 -70V-104H150V-70Z", "#eeeaf4", INK, 2) + vine(-180, -35, 180, -35, 14, PURPLE, 56) + P(archp(-130, -104, 260, 210), "#d9d2e6", INK, 2) + P(archp(-104, -104, 208, 178), "#1f6f78", GOLD, 4) + vine(-86, -128, 86, -128, 10, GOLD, 40) + shamseh(0, -190, 32, 14)
    s.add(Node(tomb, 940, 806, o=0, size=1.2).to(m + .1, 1.3, o=1))
    s.add(candle(700, 826, .85, o=0).to(m + 1, .5, o=1), candle(1180, 826, .85, o=0).to(m + 1.2, .5, o=1))
    lord = s.add(khosrow(-60, 836, s=1.18, front=(34, -106), back=(-30, -104)))
    lord.walk(0, 1.9, x=480, pace=.42)
    sad = s.add(khosrow(480, 838, s=1.18, seated=True, front=(20, -146), back=(0, -140), o=0))
    lord.hide(2.3, .25)
    sad.show(2.25, .25)
    sad.head.to(2.4, .5, r=13)
    sad.hold.swing("r", 2, 1.3, 0, 2.6, m)
    child = Node(None, kids=[Node(None, -34, 92, kids=[Person(0, 0, "#2b4fa0", "#7a559c", "helmet", "#a8a096", s=.68, motif="#dfe7ee", front=(66, -96))]), Person(40, 92, "#f0c25a", None, "none", None, s=.42, flip=-1, motif="#c98f28")])
    s.add(thought(620, 285, child, t=2.8, s=.95).to(m + .4, 1, o=0))
    for i in range(3):
        p = s.add(foot(1, i, -260 - i * 110, 800 + i * 8, s=1))
        p.walk(.2, 2.2, x=340 - i * 110, pace=.45)
        p.head.to(2.6, .6, r=14)
        p.front.hold(2.6, 18, -146, .6)
    sad.front.hold(m + 1, 50, -170, .7)
    sad.back.hold(m + 1, 36, -164, .7)
    sad.head.to(m + 1, .6, r=-3)
    s.add(petals(900, 240, 1000, 18, o=0).to(m + 1, 1, o=1))
    s.cam((0, -60, 50, 1.16), (m, -40, 40, 1.18), (s.D, 0, 40, 1.24))
    return f
