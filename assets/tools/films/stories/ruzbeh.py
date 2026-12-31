"""Ruzbeh, who destroyed a village with a word."""
from cast import *
from sets import *
from stage import Film
from lonbak import CUP, white_horse

DRY = ("#ead9b4", "#c9b98a")
STICK = P("M0 -56V104", "none", INK, 7) + P("M0 -56V104", "none", "#a8743f", 4)


def ruzbeh(x, y, **k):
    return Person(x, y, "#33304a", None, "turban", "#f7f3ea", **{"s": 1.12, "sash": "#7c1f2c", **k})


def ruzbeh_rides(x, y, **k):
    return Horse(x, y, **{"s": .74, "col": "#5c6a80", "cloth": "#f0c25a", "mane": "#23202b", "robe": "#33304a", "trousers": "#7c1f2c", "hat": "turban", "beard": "#f7f3ea", **k})


def elder(x, y, stick=True, **k):
    """The old man who becomes chief."""
    p = Person(x, y, "#a69a8d", "#7d6a50", "turban", "#fffdf6", **{"motif": "#5a4a40", "hatc": "#8a7a5a", "s": 1.06, "front": (46, -98), **k})
    if stick:
        p.stick = Node(STICK, size=1.2)
        p.front.hand.add(p.stick)
    return p


def farmer(x, y, n=0, **k):
    robe, hat, hatc, beard = [("#c98f28", "cap", "#c4382f", "#241914"), ("#2f7a56", "veil", "#f7f3ea", None), ("#d9762b", "cap", "#1f6f78", None), ("#7a559c", "veil", "#f3a9c0", None), ("#2b4fa0", "turban", "#d9762b", "#4a3626"), ("#a8396b", "cap", "#2f7a56", "#8d8478")][n % 6]
    female = hat == "veil"
    return Person(x, y, robe, None, hat, beard, female, **{"hatc": hatc, "motif": "#fbf0dc" if female else GOLD, "s": 1.0, "front": (32, -106), **k})


def ox(x, y, s=1, flip=1, c="#b97a4a", **k):
    o = union([rib([(X, -70), (X + 2, -36), (X, 0)], [17, 10, 9]) for X in (-82, -58, 50, 76)] + [cr([(-104, -90), (-96, -142), (-20, -146), (50, -158), (104, -130), (98, -76), (30, -58), (-70, -58)], True), rib([(88, -120), (122, -138), (140, -150)], [30, 24, 18])], c, 1.6)
    o += P(cr([(120, -176), (150, -182), (188, -152), (194, -134), (178, -124), (140, -134), (122, -150)], True), c, INK, 1.6) + C(156, -160, 3.4, "#111") + P(cr([(176, -146), (196, -142), (192, -128), (176, -126)], True), "#f0dcc0", INK, 1)
    for X in (126, 146):
        o += P(rib([(X, -176), (X + 2, -204), (X + 20, -216)], [8, 6, 0]), "#f7f3ea", INK, 1.2)
    o += P("M122 -168L100 -164L118 -156Z", c, INK, 1.2) + P(rib([(-100, -136), (-122, -100), (-118, -50)], [4, 3, 7]), c, INK, 1.2) + P("M100 -106q20 6 32 -10", "none", "#c4382f", 6)
    return Beast(o, x, y, s, flip, **k)


PLOUGH = P(rib([(120, -70), (0, -56), (-120, -26), (-176, -92)], [6, 7, 8, 5]), "#8a5a3c", INK, 1.5) + P(rib([(-110, -30), (-96, 6), (-60, 14)], [9, 9, 2]), "#8793a3", INK, 1.5)


def bare_tree(x, y, h):
    k = h / 170
    return G(union([rib([(0, 0), (8, -80), (-6, -150)], [14, 10, 5]), rib([(4, -90), (44, -140), (50, -176)], [7, 4, 1]), rib([(4, -70), (-40, -120), (-52, -160)], [7, 4, 1]), rib([(-2, -130), (14, -170)], [5, 1])], "#8a5a3c", 1.4), f"translate({x} {y}) scale({k:.2f})")


def village(kind="day", dry=False, seed=0):
    """The village, as its layers and turn(t, dur, to_dry), which lets it dry up or become green again."""
    places = ((-150, 670, 260, 200), (200, 650, 230, 180), (980, 650, 240, 190), (1370, 670, 280, 210))
    tops = [(L - 40 + i * 220, 712 + 8 * math.sin(i * 1.9)) for i in range(11)]
    bed = cr([*tops, *[(x, y + 52) for x, y in reversed(tops)]], True)
    rows = "".join(P(f"M{560 + i * 14} {676 - i * 11}H{930 - i * 6}", "none", "#7a5a30", 4) for i in range(6))
    wheat = "".join(P(f"M{570 + i * 14 + k * 16} {676 - i * 11}q-5 -12 -2 -24M{570 + i * 14 + k * 16} {676 - i * 11}q5 -12 4 -22", "none", ("#5f9a3f", "#7fb04a")[k % 2], 3) for i in range(6) for k in range(int(22 - i * 1.4)))
    good = [meadow(630), Node("".join(more.house(*p) for p in places), depth=.85, size=.9), Node(rows + wheat, depth=.85, size=.9), Node(blossom(500, 700, 330, seed=9 + seed) + blossom(1290, 700, 300, seed=4) + cypress(110, 690, 280) + cypress(1700, 690, 300), depth=.85, size=.9), water(712, 52, depth=.85)]
    dead = [meadow(630, *DRY, flowers=False), Node("".join(more.house(*p, True) for p in places), depth=.85, size=.9), Node(rows, depth=.85, size=.9), Node(bare_tree(500, 700, 230) + bare_tree(1290, 700, 210) + bare_tree(110, 690, 190) + bare_tree(1700, 690, 200), depth=.85, size=.9), Node(P(bed, lg("#c9a878", "#a98a5c"), "#7a5a30", 2) + "".join(P(f"M{L + i * 62} {728 + (i * 17) % 22}l16 -9l14 8l18 -7", "none", "#7a5a30", 1.4) for i in range(33)), depth=.85, size=.9)]
    for n in good if dry else dead[1:]:
        n.at["o"] = 0

    def turn(t, dur, to_dry):
        step = dur / 5
        for i, (g, d) in enumerate(zip(good, dead)):
            g.to(t + i * step * .8, step * 1.5, o=0 if to_dry else 1)
            if i:
                d.to(t + i * step * .8, step * 1.5, o=1 if to_dry else 0)
    layers = [sky(kind), drift(170, 1, 500, 9), far_hills([ROCK[4], ROCK[3], ROCK[0]], 400, .35, 80 + seed), dead[0], *good, *dead[1:]]
    return layers, turn


def purse(**k):
    return Node(P(cr([(-22, 0), (-32, 34), (0, 52), (32, 34), (22, 0), (8, -14), (-8, -14)], True), "#c4382f", INK, 1.6) + P("M-20 0H20", "none", GOLD, 5) + shamseh(0, 26, 12, 8), 0, 8, size=1.6, **k)


def film():
    f = Film("ruzbeh", "#5b4a1f")

    # a hot day
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), Node(None, 1100, 190, depth=.2, kids=[Node(None, glow=[430, "#fff3b080"]).swing("s", .08, 2), Node(sunny(0, 0, 74)).to(0, 60, LINEAR, r=60)]))
    s.add(far_hills([ROCK[1], ROCK[3]], 420, .3, 81), meadow(660, *SAND, step=130))
    old = s.add(ruzbeh_rides(-420, 820, s=.68))
    hero = s.add(white_horse(-100, 852, rider=True))
    for h, x in ((old, 440), (hero, 940)):
        h.step(0, s.D + .3, x=x, period=1.5)
        h.rider.to(.6, 1, r=9)
        h.head.to(.8, .8, r=9)
    hero.front.hold(2, 34, -262, .6).shake(2.6, 4, 12, .5).hold(4.2, 100, -130, .6)
    s.cam((0, -160, 70, 1.2), (s.D, 60, 95, 1.3))

    # nobody greets the king
    s = f.shot(0, 1, 3)
    layers, _ = village()
    s.add(*layers)
    a = s.at(1)
    folk = [s.add(farmer(x, 780 + i % 2 * 14, i, flip=-1)) for i, x in enumerate((820, 940, 1070, 1190, 1310))]
    s.add(Beast(more.goat(0, 0), 1420, 826, 1.2, -1).walk(1, 5, x=1500))
    old = s.add(ruzbeh_rides(-420, 826, s=.68))
    hero = s.add(white_horse(-120, 852, rider=True))
    hero.step(0, a - .5, x=520, period=.9)
    old.step(0, a - .5, x=170, period=.9)
    for i, p in enumerate(folk):
        p.head.to(a - 1 + i * .15, .4, r=-5)
        p.head.swing("r", 4, 1.7, i * .2, a, s.D)
    hero.front.hold(a - .2, 116, -130, .5).hold(a + 2, 60, -100, .6)
    hero.head.to(a + 2, .5, r=7)
    folk[1].turn(a + 1.6, 1)
    folk[3].turn(a + 2.2, 1)
    folk[1].walk(a + 2, 3, x=1560, y=752)
    s.cam((0, -140, 65, 1.18), (a, 20, 50, 1.14), (s.D, 0, 95, 1.3))

    # the curse
    s = f.shot(0, 3)
    layers, _ = village("dusk")
    s.add(*layers)
    h = s.at(0, .52)
    folk = [s.add(farmer(x, 780 + i % 2 * 14, i, flip=-1)) for i, x in ((0, 1010), (1, 1130), (2, 1250))]
    old = s.add(ruzbeh_rides(230, 826, s=.7))
    hero = s.add(white_horse(560, 852, rider=True, s=.82))
    hero.head.talk((.2, s.D - 1))
    hero.front.hold(.2, 120, -200, .4).shake(.7, s.D - 1.4, 11, .4)
    for i, p in enumerate(folk):
        p.lean(.8 + i * .1, -8, .4)
        p.front.hold(.8 + i * .1, 26, -150, .4)
    s.wash("#1a1030", (0, 0), (s.D, .28))
    beasts = Node(None, kids=[Node(more.house(-100, 76, 180, 130, True), size=1), Node(more.lion(40, 92, .5, -1, True), size=1.2), Node(more.goat(-84, 90, .8, 1, "#8d86a8"), size=1.2)])
    s.add(thought(800, 330, beasts, t=.5, s=.92).to(h, .6, o=0))
    black = P(rib([(-170, 30), (-60, 60), (40, 30), (170, 66)], [30, 34, 32, 36]), "#23202b", "#0d0b1a", 2) + "".join(P(f"M{-130 + i * 48} {40 + (i % 2) * 16}q12 -7 26 0", "none", "#6d6478", 2) for i in range(6)) + bare_tree(-60, 36, 120) + bare_tree(110, 30, 100)
    s.add(thought(800, 330, Node(black, size=1.2), t=h + .1, s=.92))
    old.head.to(1.4, .5, r=9)
    s.cam((0, 0, 60, 1.16), (s.D, 0, 80, 1.24))

    # the priest comes back alone
    s = f.shot(1, 0, 2)
    layers, _ = village(seed=1)
    s.add(*layers)
    a = s.at(1)
    folk = [s.add(farmer(x, 790 + i % 2 * 20, i, flip=-1)) for i, x in enumerate((1120, 1240, 1360, 1480, 1600))]
    child = s.add(farmer(1700, 830, 2, s=.66, flip=-1))
    s.add(ox(1440, 752, .8, -1))
    rider = s.add(ruzbeh_rides(-200, 852, s=.8))
    rider.step(0, a, x=430, period=.8)
    s.add(thought(430, 262, portrait("crown", s=1.1), t=.6, s=.8).to(a, .5, o=0))
    rider.front.hold(1, 40, -236, .6).hold(a, 110, -230, .5).shake(a + .5, s.D, 18, .5)
    rider.head.talk((a, s.D - .3))
    for i, p in enumerate((*folk, child)):
        p.walk(a + .3 + i * .12, 1.7, x=p.at["x"] - 380 + i * 10, pace=.42)
    s.cam((0, -160, 70, 1.2), (a, -40, 60, 1.16), (s.D, 0, 80, 1.24))

    # everyone is a chief
    s = f.shot(1, 2)
    layers, _ = village("dusk", seed=1)
    s.add(*layers)
    a, b, c = s.at(1), s.at(2), s.at(3)
    rider = s.add(ruzbeh_rides(330, 852, s=.8))
    rider.head.talk((.1, s.D - .5))
    rider.front.hold(.1, 60, -240, .4).hold(a, 120, -190, .4).shake(a + .4, b - .2, 14, .6).hold(b, 80, -120, .4).hold(b + 1.6, 120, -170, .4).hold(c, 90, -240, .5).shake(c + .5, s.D - .4, 13, .6)
    folk = [s.add(farmer(x, 786 + i % 2 * 30, i, flip=-1)) for i, x in enumerate((700, 830, 960, 1090, 1220))]
    child = s.add(farmer(1330, 830, 2, s=.68, flip=-1))
    for i, p in enumerate((*folk, child)):
        k = p.at["s"]
        t = a + .5 + i * .4
        s.add(Node(crown(0, 0, 1.5 * k), p.at["x"], 330, o=0, size=1.5, kids=[Node(None, glow=[60, "#ffe9a055"])]).to(t, .2, o=1).to(t, .8, y=p.at["y"] - 296 * k).swing("y", 5, 1.6, i * .2))
        p.head.to(t + .3, .4, r=-9)
        p.front.hold(t + .7, 56, -160, .4).hold(c + i * .15, 66, -210, .4).shake(c + .6 + i * .15, s.D, 18, .45)
        p.back.hold(c + i * .15, -60, -206, .4)
    s.cam((0, 60, 65, 1.18), (b, 60, 65, 1.18), (s.D, 100, 105, 1.34))

    # nobody works, nobody listens
    s = f.shot(2, 0, 2)
    layers, _ = village(seed=1)
    s.add(*layers)
    a = s.at(1)
    plough_ = s.add(Node(PLOUGH, 650, 826, size=1.1))
    pair = s.add(ox(820, 812, .95))
    folk = [s.add(farmer(x, 800 + i % 2 * 20, i, flip=q)) for i, x, q in ((0, 420, 1), (2, 1080, -1), (3, 1200, -1), (4, 1320, -1))]
    for i, p in enumerate(folk):
        p.front.hold(.2 + i * .1, 60, -220, .4).shake(.7, a - .4, 20, .4).hold(a, 34, -108, .5)
        p.back.hold(.2 + i * .1, -56, -216, .4).hold(a, -40, -100, .5)
        p.swing("y", -9, .5, i * .2, .4, a - .4)
    boss, lazy = folk[0], folk[1]
    boss.front.hold(a, 100, -150, .5).shake(a + .5, s.D, 12, .4)
    boss.talk((a, s.D - 2))
    sit = s.add(farmer(1080, 832, 2, seated=True, flip=-1, front=(20, -90), back=(-20, -70), o=0).to(a + .5, .3, o=1))
    lazy.hide(a + .55, .25)
    sit.head.shut(a + 1.8)
    sit.head.to(a + 1.6, .6, r=12)
    folk[2].turn(a + .8, 1)
    folk[3].front.hold(a + .8, 90, -160, .4).shake(a + 1.3, s.D, 14, .4)
    folk[3].talk((a + .8, s.D))
    folk[2].front.hold(a + 1.2, 80, -170, .4).shake(a + 1.6, s.D, 14, .5)
    folk[2].talk((a + 1.8, s.D))
    pair.hold.swing("r", 1, 2.4)
    s.cam((0, -20, 65, 1.18), (s.D, 20, 105, 1.34))

    # the fight
    s = f.shot(2, 2, 4)
    layers, _ = village("red", seed=2)
    s.add(*layers)
    a = s.at(1)
    m = (a) * .4
    fighters = [s.add(farmer(x, 800 + i % 2 * 26, n, flip=q, s=1.06)) for i, (x, n, q) in enumerate(((430, 0, 1), (610, 4, -1), (960, 5, 1), (1140, 2, -1)))]
    for i, p in enumerate(fighters):
        p.talk((.1 + i * .2, a))
        p.front.hold(.1, 80, -170, .3).shake(.4, m, 16, .35)
        club = Node(STICK, 0, 0, r=160, o=0, size=1.2).to(m, .2, o=1).to(a - .1, .2, o=0)
        p.front.hand.add(club)
        t = m + i * .2
        while t < a - .8:
            p.front.hold(t, 30, -236, .28).hold(t + .35, 96, -160, .16, IN)
            t += .9
        p.hold.swing("x", 8, .5, i * .25, m, a)
        way = -1 if i < 2 else 1
        p.turn(a + .1, way)
        p.front.hold(a + .1, 50, -140, .3)
        p.walk(a + .2 + i * .1, 2.2, x=800 + way * 1150, pace=.26)
    s.add(Node(None, 790, 836, o=0, dust=dict(n=54, box=[-440, -10, 440, 10], vy=-46, sway=30, life=1.7, size=[10, 30], colors=["#e8cfae99", "#cbb68588"])).to(m, .5, o=1).to(a + 1.5, 1.2, o=0))
    mum = s.add(farmer(760, 786, 3, s=1))
    kid = s.add(farmer(690, 796, 2, s=.62))
    mum.front.hold(.4, 30, -156, .5)
    for p, x in ((mum, 1950), (kid, 1880)):
        p.walk(a + .5, 2.8, x=x, pace=.28)
    s.wash("#5a1a24", (0, .1), (a, .22), (s.D, .1))
    s.cam((0, 0, 70, 1.2), (m, 0, 95, 1.3), (a, 0, 50, 1.14), (s.D, 0, 65, 1.18))

    # left alone
    s = f.shot(2, 4)
    layers, turn = village("dusk", seed=2)
    s.add(*layers)
    a = s.at(1)
    turn(max(.8, a - 1), s.D - a - .1, True)
    man = s.add(elder(700, 832, s=1.1))
    wife = s.add(Person(880, 836, "#6d7a8a", None, "veil", None, True, s=1.02, flip=-1, seated=True, hair="#e6ddd0", hatc="#d9c3b0", motif="#fbf0dc", front=(26, -90), back=(-20, -70)))
    man.back.hold(.4, -84, -160, .5).hold(a - .6, -30, -104, .5)
    man.lean(a, 8, 1)
    man.head.to(a, .8, r=12)
    wife.head.to(.6, .6, r=12)
    s.add(Node(None, 0, 0, o=0, dust=dict(n=44, box=[-100, 300, 1500, 800], vx=170, vy=26, sway=34, life=4, size=[4, 8], colors=["#c98f28", "#8a7a3a", "#a8743f"], shape="petal")).to(a, .8, o=1))
    s.cam((0, 0, 105, 1.34), (s.D, 0, 50, 1.14))

    # a year later
    s = f.shot(3)
    layers, _ = village("storm", True, 2)
    s.add(*layers)
    a, b, c = s.at(1), s.at(3), s.at(4)
    old = s.add(ruzbeh_rides(1580, 836, s=.74, flip=-1))
    hero = s.add(white_horse(1760, 852, rider=True, flip=-1, s=.8))
    hero.step(0, a + .6, x=980, period=.9)
    old.step(0, a + .6, x=560, period=.9)
    old.to(b - .5, .3, sx=1)
    hero.rider.to(a + .7, .4, r=-8).to(b - .3, .5, r=0)
    hero.back.hold(a + .7, -60, -210, .4).hold(b, 26, -110, .5)
    hero.front.hold(a + .7, 70, -200, .4).hold(b, 40, -150, .5).hold(b + 1, 110, -170, .4).hold(c, 120, -130, .4)
    hero.head.talk((a + 1.6, s.D - .5))
    gold = purse(o=0).to(c - .3, .2, o=1).to(c + 1.2, .1, o=0)
    hero.front.hand.add(gold)
    old.front.hold(c + .3, 120, -150, .5).hold(c + 1.6, 60, -110, .5)
    old.front.hand.add(purse(o=0).to(c + 1.2, .1, o=1))
    old.head.to(b + .6, .4, r=8)
    s.cam((0, 100, 60, 1.16), (a, 40, 70, 1.2), (s.D, -30, 105, 1.34))

    # one old man
    s = f.shot(4, 0, 4)
    layers, _ = village("day", True, 3)
    s.add(*layers)
    a, b = s.at(1), s.at(3)
    man = s.add(elder(930, 832, seated=True, flip=-1, s=1.14, stick=False, front=(30, -70), back=(-20, -60)))
    s.add(Node(STICK, 1050, 838, r=84, size=1.2))
    s.add(Beast(more.goat(0, 0, 1, 1, "#c9a27a"), 1250, 820, 1.2, -1).swing("r", 2, 1.7))
    man.head.to(.1, .4, r=13)
    good = s.add(ruzbeh(-60, 832))
    good.walk(0, a - .2, x=650)
    good.talk((a, b - .2))
    good.front.hold(a, 80, -160, .5).hold(b - .3, 40, -120, .5)
    good.back.hold(a + .3, -84, -170, .5).hold(b - .3, -34, -104, .5)
    man.head.to(a + .4, .5, r=-9)
    man.talk((b, s.D - .2))
    man.front.hold(b, 74, -120, .5).shake(b + .6, s.D, 14, .5)
    fool = ruzbeh_rides(-20, 96, s=.42)
    fool.front.hold(0, 110, -230, .01)
    crowns = [Node(crown(0, 0, .8), X, Y, size=1.4) for X, Y in ((84, 40), (120, 70), (150, 34))]
    s.add(thought(880, 350, fool, *crowns, t=b + .3, s=.85))
    good.head.to(b + 1.6, .5, r=14)
    good.front.hold(b + 1.6, 24, -148, .6)
    s.cam((0, -140, 65, 1.18), (a, 0, 80, 1.24), (s.D, 20, 95, 1.3))

    # then you be the chief
    s = f.shot(4, 4)
    layers, _ = village("dawn", True, 3)
    s.add(*layers)
    a, b, c = s.at(1), s.at(2), s.at(3)
    pair = s.add(ox(1760, 800, .9, -1), ox(1960, 820, .95, -1, "#8d6a5a"))
    for i, p in enumerate(pair):
        p.walk(a, 2.8, x=1160 + i * 210)
    good = s.add(ruzbeh(620, 832, s=1.16))
    man = s.add(elder(890, 832, flip=-1, s=1.12))
    good.talk((.1, s.D - .6))
    good.front.hold(.1, 84, -170, .5)
    man.lean(.6, -7, .3).lean(1.6, 0, .4)
    good.front.hand.add(purse(o=0).to(a - .3, .2, o=1).to(a + 1.1, .1, o=0))
    good.front.hold(a - .3, 100, -140, .5).hold(a + 1.5, 60, -130, .5).hold(b, 90, -180, .4).hold(c, 76, -150, .5).hold(s.at(4), 22, -148, .6)
    man.back.hand.add(purse(o=0).to(a + 1.1, .1, o=1))
    man.back.hold(a + .4, 90, -140, .5).hold(a + 1.6, 40, -130, .5)
    lad = s.add(farmer(-140, 836, 2))
    lad.front.hold(.1, 34, -236, .1)
    lad.back.hold(.1, -20, -236, .1)
    sack = P(cr([(-44, 0), (-54, -34), (-22, -58), (22, -58), (54, -34), (44, 0)], True), "#e2bf8c", INK, 1.6) + P("M-18 -56L-26 -74H26L18 -56", "#e2bf8c", INK, 1.4) + "".join(C(x, -74 - abs(x) * -.2, 5, "#d9a93a", INK, .8) for x in range(-18, 19, 9))
    lad.hold.add(Node(sack, 6, -232, size=1.3))
    lad.walk(a, 2, x=400)
    man.lean(b + 1, 12, .4).lean(b + 2, 0, .4)
    man.nod(s.at(3) + 1, 12)
    good.head.to(s.at(4), .5, r=10)
    s.cam((0, -60, 105, 1.34), (a, 60, 50, 1.14), (s.D, -30, 130, 1.46))

    # the water runs again
    s = f.shot(5, 0, 3.4)
    layers, turn = village("day", True, 3)
    s.add(*layers)
    a, b = s.at(1), s.at(2)
    turn(a, s.D - a - .4, False)
    s.add(Node(PLOUGH, -10, 830, size=1.1).to(0, a + 1.5, LINEAR, x=360))
    pair = s.add(ox(170, 816, .95))
    pair.walk(0, a + 1.5, x=540)
    man = s.add(elder(-160, 836, stick=False, front=(50, -110)))
    man.walk(0, a + 1.5, x=210, pace=.5)
    man.front.hold(a + 1.7, 60, -220, .5).shake(a + 2.3, s.D, 16, .5)
    for i in range(6):
        p = s.add(farmer(1720 + i * 110, 790 + i % 2 * 30, i, flip=-1, s=.66 if i == 2 else 1))
        p.walk(a - .4, 3, x=780 + i * 120, pace=.42)
        p.front.hold(a + 2.8 + i * .1, 60, -214, .4).shake(a + 3.4, s.D, 18, .5)
    s.cam((0, -120, 65, 1.18), (a, 0, 50, 1.14), (s.D, 0, 50, 1.14))

    # green as paradise
    s = f.shot(5, 3.4)
    layers, _ = village("gold", seed=0)
    s.add(*layers)
    a, b = s.at(1), s.at(2)
    folk = [s.add(farmer(x, 776 + i % 2 * 16, i, flip=-1, s=.96)) for i, x in enumerate((1060, 1170, 1280, 1390))]
    man = s.add(elder(935, 826, flip=-1))
    good = s.add(ruzbeh(290, 834))
    hero = s.add(white_horse(-100, 852, rider=True))
    hero.step(0, 1.6, x=630, period=.8)
    man.back.hand.add(Node(CUP, 0, 4, size=1.6))
    man.back.hold(1, 100, -170, .6)
    hero.front.hold(1.8, 120, -150, .5).hold(a, 70, -130, .5).hold(b, 90, -220, .5)
    man.lean(1.2, 12, .5).lean(2.6, 0, .5)
    for i, p in enumerate(folk):
        p.lean(1 + i * .1, 14, .5).lean(2.4 + i * .1, 0, .5)
        p.front.hold(a + i * .1, 60, -210, .5).shake(a + .6, s.D, 16, .5)
    good.talk((a, b - .2))
    good.front.hold(a, 80, -170, .5)
    hero.head.talk((b, s.D - .6))
    hero.head.to(b, .5, r=8)
    good.lean(b + .5, 12, .5)
    good.front.hold(b + .5, 24, -146, .6)
    s.add(petals(800, 220, 1500, 40))
    s.cam((0, -60, 70, 1.2), (a, -60, 95, 1.3), (s.D, -60, 70, 1.2))
    return f
