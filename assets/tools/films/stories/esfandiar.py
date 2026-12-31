"""Rostam and Esfandiar."""
from cast import *
from sets import *
from stage import Film
from manuchehr import aim, later
from bahram_whip import lance, tear
from shirin import tears

OLD = {"beard": "#b9ada0"}


def prince(x, y, **k):
    return Person(x, y, "#c9a24a", "#7c1f2c", "crown", "#241914", **{"motif": "#7c1f2c", "s": 1.16, **k})


def rides(x, y, **k):
    """Esfandiar on his black horse."""
    return Horse(x, y, **{"s": .84, "col": "#1d1a24", "cloth": "#7c1f2c", "mane": "#0f0c14", "robe": "#c9a24a", "trousers": "#7c1f2c", "hat": "crown", "beard": "#241914", "motif": "#7c1f2c", **k})


def old_rakhsh(x, y, **k):
    return rakhsh(x, y, True, **OLD, **k)


def shah(x, y, **k):
    return Person(x, y, "#2b4fa0", "#d9762b", "crown", "#8d8478", **{"s": 1.16, "front": (56, -80), "back": (-54, -70), **k})


def bahman(x, y, **k):
    return Person(x, y, "#d9762b", "#2b4fa0", "diadem", None, **{"s": .96, "front": (30, -108), "back": (-26, -104), **k})


def pashutan(x, y, **k):
    return Person(x, y, "#1f6f78", "#d9b27a", "diadem", "#4a3626", **{"s": 1.12, "motif": "#8a2433", "front": (34, -106), "back": (-28, -102), **k})


def katayun(x, y, **k):
    return Person(x, y, "#7a559c", "#f3a9c0", "veil", female=True, **{"s": 1.1, "hatc": "#f7f3ea", "motif": "#fbf0dc", "step": 14, "front": (28, -108), "back": (-24, -104), **k})


def old_rudabeh(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "veil", female=True, **{"hair": "#8d8478", "hatc": "#f7f3ea", "motif": "#fbf0dc", "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def links(n=9):
    """The chain that the king asks for."""
    return "".join(P(f"M{i * 17} 0m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", "#5c6172", 6) + P(f"M{i * 17} 0m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", "#c3cbd6", 3.4) for i in range(n))


def spark(s, t, x, y, n=14):
    s.add(Node(None, x, y, o=0, dust=dict(n=n, box=[-5, -5, 5, 5], vx=-40, vy=-40, sway=50, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t, .04, o=1).to(t + .2, .3, o=0))


def stuck(x, y, r, s=1, col="#c4382f"):
    """An arrow that has hit: only its shaft and feathers are seen."""
    return Node(P("M-52 0H20", "none", INK, 5) + P("M-52 0H20", "none", "#a8743f", 3) + P("M-52 0l-12 -8h18l8 8l-8 8h-18Z", col, INK, .9), x, y, r=r, s=s, size=1.3)


def roast():
    """A wild ass on the trunk of a tree. The hand holds the trunk at 0, 0."""
    o = P(rib([(0, 90), (4, -40), (0, -190), (6, -360)], [17, 15, 13, 9], 20), "#7a4a2a", INK, 1.8) + "".join(P(f"M{-5 + k % 3 * 4} {60 - k * 42}q3 -10 0 -22", "none", "#4a2a18", 1.6) for k in range(10))
    c, dark = "#b8662f", "#6b3216"
    o += "".join(P(rib([(18, Y), (74, Y + d), (128, Y + d * 2.2)], [w, 15, 9], 12), c, INK, 1.8) + P(f"M{118} {Y + d * 2.1 - 9:.0f}l22 {d * .3:.0f}l-2 18l-22 0Z", "#3b2016", INK, 1.2) for Y, d, w in ((-128, -12, 34), (-112, 12, 38), (-262, -10, 28), (-246, 12, 30)))
    o += P(cr([(-30, -92), (-44, -130), (-38, -190), (-42, -250), (-34, -296), (6, -304), (34, -280), (40, -230), (36, -180), (46, -120), (28, -84), (0, -78)], True), c, INK, 2)
    o += P(rib([(-12, -288), (-34, -334), (-26, -372)], [40, 27, 22], 14), c, INK, 1.8) + P(cr([(-46, -372), (-30, -396), (-4, -392), (34, -372), (44, -354), (28, -344), (-8, -354), (-36, -354)], True), c, INK, 1.8) + "".join(P(rib([(a, -388), (a - 12, -414), (a - 6, -432)], [9, 8, 0], 8), c, INK, 1.2) for a in (-30, -18)) + P("M4 -376l12 5", "none", INK, 2)
    o += "".join(P(f"M-32 {y}q26 12 50 4", "none", dark, 3) for y in (-150, -186, -222, -258)) + P("M-32 -286q-10 80 0 180", "none", "#e09a5c", 4)
    return Node(o, size=1.3)


def boulder(x, y, s=1, **k):
    o = P(cr([(-88, 26), (-96, -30), (-54, -82), (10, -92), (70, -66), (96, -10), (78, 52), (20, 84), (-46, 72)], True), lg("#dfeaf3", "#6d7f9c"), INK, 2.4) + P(cr([(-54, -82), (-30, -34), (-50, 20), (-46, 72)]), "none", "#4f5f7d", 2.4) + P(cr([(-30, -34), (30, -20), (96, -10)]), "none", "#4f5f7d", 2.2) + P(cr([(30, -20), (24, 30), (20, 84)]), "none", "#4f5f7d", 1.8)
    return Node(o, x, y, s=s, size=1.2, **k)


def tamarisk(lean=0):
    trunk = P(rib([(0, 10), (-14, -120), (20, -230), (0, -340)], [30, 22, 15, 7], 20), "#5a3620", INK, 1.8)
    for q, (x, y, x2, y2) in enumerate(((-8, -150, -130, -260), (14, -210, 140, -310), (4, -290, -80, -400), (0, -330, 60, -430))):
        trunk += P(rib([(x, y), ((x + x2) / 2, y - 30), (x2, y2)], [12, 9, 4], 12), "#5a3620", INK, 1.4)
        trunk += "".join(P(cr([(x2 + dx, y2 + dy), (x2 + dx + 14, y2 + dy - 34), (x2 + dx + 34, y2 + dy - 50)]), "none", ("#5f9a8a", "#7fb0a0", "#c98fa8")[(k + q) % 3], 5) for k, (dx, dy) in enumerate(((R.uniform(-60, 40), R.uniform(-20, 40)) for _ in range(26))))
    return trunk


def loose_bow():
    """A bow after the shot."""
    b = P(cr([(-24, -78), (-4, -64), (16, -33), (4, 0), (16, 33), (-4, 64), (-24, 78)]), "none", INK, 8) + P(cr([(-24, -78), (-4, -64), (16, -33), (4, 0), (16, 33), (-4, 64), (-24, 78)]), "none", "#c4382f", 5)
    return b + P("M-24 -78V78", "none", INK, 1.3)


def coffin():
    return P("M-92 0V-40L-72 -62H72L92 -40V0Z", "#7a8494", INK, 2) + P("M-92 -40H92M-46 -62V0M46 -62V0", "none", "#3c4454", 4) + "".join(C(x, y, 3, "#dfe7ee", INK, .8) for x in (-78, -46, 0, 46, 78) for y in (-30, -8)) + P("M-92 0V-40L-72 -62H72L92 -40V0Z", "none", GOLD, 1.4)


def film():
    f = Film("esfandiar", "#7c1f2c")
    green = [ROCK[4], ROCK[2], ROCK[0]]
    day_hall = hall(560, a="#2b4fa0", b="#c98f28")
    river = [sky("gold"), sun(1250, 170), far_hills([ROCK[1], ROCK[3], ROCK[4]], 420, .35, 5), meadow(560, "#d5e6b8", "#a9c894"), water(630, 100), meadow(725, "#cfe2b4", "#9dc08c", 46)]
    night_hill = [sky("night"), twinkle(), moonlight(1300, 160), far_hills(more.NIGHT, 450, .35, 25), meadow(650, "#7fa58c", "#4f7d6c")]
    war = [sky("storm"), drift(170, 1, 300, 14), far_hills([ROCK[4], ROCK[2]], 420, .35, 15), meadow(560, "#c9c493", "#a9a56c"), water(620, 80, "#8294ad", "#4b5f7d"), meadow(700, "#d9d3a0", "#a9a56c")]

    # no weapon can wound him
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), drift(170, 1, 300, 14), far_hills([ROCK[1], ROCK[3]], 440, .35, 5), meadow(650, "#e6dcae", "#c2b57e"))
    for i, x in enumerate((1330, 1450, 1390, 1530)):
        p = s.add(soldier(x, 770 + i * 26, i, s=.96, flip=-1, front=(80, -160), back=(20, -150)))
        p.hold.swing("x", 4, 1.7, i * .2)
        p.front.hand.add(bow(0, 0, 90, .8))
    son = s.add(rides(-150, 850))
    son.front.hand.add(blade(165, 1.15))
    son.front.hold(0, 90, -190, .1)
    son.gallop(0, 2, x=560)
    son.rear(2.2, -18, .5, .5)
    for k in range(6):
        t = 1.9 + k * .75
        s.add(arrow(t, 1290, 610 + k % 3 * 26, 640, 560 + k % 3 * 55, .32, stay=False), arrow(t + .36, 640, 560 + k % 3 * 55, 720 + k * 14, 400 + k * 20, .3, stay=False))
        spark(s, t + .35, 640, 562 + k % 3 * 55)
    son.front.hold(3.6, 60, -230, .5)
    s.cam((0, -120, 40, 1.12), (2, 0, 40, 1.12), (s.D, -60, 50, 1.34))

    # what the wise man told the king
    s = f.shot(0, 1, 3)
    s.add(*day_hall)
    s.add(rug(800, 620, 1000, 230), seat(1000, 742, "#2b4fa0", s=1.18))
    a = s.at(1)
    ruler = s.add(shah(1000, 698, flip=-1, seated=True))
    ruler.front.hold(.4, 28, -196, .6).hold(a, 50, -76, .7)
    ruler.back.hold(.4, -24, -196, .6).hold(a, -54, -70, .7)
    ruler.head.to(.6, .6, r=8).to(a + .2, .5, r=-4).to(a + 2.6, .7, r=12)
    sage = s.add(Person(300, 812, "#5d5580", "#8fa3b5", "turban", "#f7f3ea", s=1.08, hatc="#c98f28"))
    sage.walk(a - 2, 2, x=690, pace=.55)
    sage.talk((a, s.D - .4))
    sage.front.hold(a, 74, -160, .5).hold(a + 2.4, 20, -140, .7)
    sage.lean(a, 9, .5)
    tears(sage, a + 1.6, s.D - .2)
    tale_ = Node(None, kids=[portrait("leopard", "#b9ada0", s=1.05, x=-76), portrait("crown", "#241914", s=1.05, x=88)])
    s.add(thought(730, 262, tale_, t=a + .3, s=.96, light="#c46a8a66"))
    s.cam((0, 160, 50, 1.4), (a, 30, 40, 1.18), (s.D, 40, 40, 1.28))

    # the king's order
    s = f.shot(0, 3)
    s.add(*day_hall)
    s.add(rug(800, 620, 1000, 230), seat(1120, 742, "#2b4fa0", s=1.18))
    a, b = s.at(1), s.at(2)
    ruler = s.add(shah(1120, 698, flip=-1, seated=True))
    s.add(noble(1370, 800, 2, flip=-1))
    son = s.add(prince(330, 826))
    son.walk(0, 1.4, x=640, pace=.5)
    ruler.talk((.3, a - .3))
    ruler.front.hold(.4, 104, -150, .5).hold(2, 30, -196, .6).hold(a, 56, -80, .6)
    s.add(thought(850, 262, portrait("leopard", "#b9ada0", s=1.15), Node(links(), -95, 34, s=1.4, size=2, wave=[10, .8, 2, 0, 0, 0]), t=.8, s=.95).to(a - .3, .5, o=0))
    son.talk((a, s.D - .4))
    son.front.hold(a, 80, -160, .5).hold(a + 1.7, 14, -140, .5).hold(b, 20, -132, .5)
    son.head.to(a, .4, r=-6)
    ruler.head.to(a + 1.4, .6, r=13)
    son.lean(b, 18, .6)
    s.cam((0, 60, 40, 1.18), (a, 20, 40, 1.22), (s.D, -40, 50, 1.4))

    # they meet by the river
    s = f.shot(1, 0, 1)
    s.add(*river)
    s.add(Node(more.tent(1320, 790, 1.1, "#7c1f2c", "#c9a24a"), size=1))
    hero = s.add(rostam(200, 836, s=1.24, **OLD))
    son = s.add(prince(1300, 830, s=1.18, flip=-1))
    hero.walk(0, 1.9, x=690, pace=.5)
    son.walk(0, 1.9, x=852, pace=.5)
    hero.front.hold(.4, 90, -170, .5).hold(1.7, 104, -150, .4)
    hero.back.hold(.4, -80, -170, .5).hold(1.7, 76, -120, .5)
    son.front.hold(1, 84, -160, .5).hold(1.8, 104, -138, .4)
    son.back.hold(1.8, 60, -110, .5)
    hero.lean(1.9, 5, .4)
    son.lean(1.9, 5, .4)
    s.add(petals(800, 260, 1400, 22))
    s.cam((0, -20, 40, 1.1), (s.D, -30, 50, 1.4))

    # only not in chains
    s = f.shot(1, 1, 3)
    s.add(*river)
    s.add(Node(more.tent(1320, 790, 1.1, "#7c1f2c", "#c9a24a"), size=1), noble(250, 800, 3, s=1.02))
    b = s.at(1)
    hero = s.add(rostam(640, 836, s=1.24, **OLD))
    son = s.add(prince(1000, 830, s=1.18, flip=-1))
    hero.lean(.2, 12, .5).lean(1.3, 0, .5)
    hero.talk((.2, s.D - .3))
    hero.front.hold(.1, 20, -140, .5).hold(1.4, 92, -150, .6).hold(b + .4, 66, -196, .5)
    hero.back.hold(b, -40, -190, .5)
    son.nod(1.6, 9)
    s.add(thought(840, 262, Node(links(), -95, 20, s=1.4, size=2, wave=[10, .8, 2, 0, 0, 0]), t=b, s=.9))
    hero.head.swing("r", 7, .8, 0, b + .6, b + 2.2)
    son.front.hold(b + .8, 50, -140, .6)
    s.cam((0, -10, 50, 1.24), (b, 10, 40, 1.24), (s.D, 20, 40, 1.38))

    # his father's word
    s = f.shot(1, 3)
    s.add(sky("dusk"), sun(420, 300), *river[2:])
    s.add(Node(more.tent(1300, 790, 1.2, "#7c1f2c", "#c9a24a"), size=1))
    son = s.add(prince(760, 830, s=1.2, flip=-1, front=(46, -110), back=(30, -108)))
    son.front.hand.add(Node(links(5), 0, 0, r=60, size=1.5, wave=[8, .8, 2, 0, 0, 0]).swing("r", 8, 2.2))
    far = s.add(old_rakhsh(560, 760, s=.5, flip=-1))
    far.step(0, s.D, x=140)
    s.add(thought(1010, 260, portrait("crown", "#8d8478", s=1.15), t=1.2, s=.92))
    son.turn(1.4, 1)
    son.head.to(1.8, .6, r=-9)
    son.head.to(3, .7, r=13)
    s.cam((0, -100, 40, 1.2), (s.D, 40, 40, 1.4))

    # at the table
    tent_in = [*hall(560, wall="plain", a="#7c1f2c", b="#c9a24a", bg="#a8485a", arch=(800, 330, 400), windows=None, night=True), curtain(-40, 1, c="#7c1f2c"), curtain(1640, -1, c="#7c1f2c"), rug(800, 690, 860, 160, "#1a3277", "#7c1f2c")]
    cup = P("M-16 -22H16Q14 2 3 6V18H12V22H-12V18H-3V6Q-14 2 -16 -22Z", GOLD, INK, 1.4)
    s = f.shot(2, 0, 1)
    s.add(*tent_in)
    s.add(pashutan(1260, 800, flip=-1), noble(330, 800, 3))
    hero = s.add(rostam(560, 820, s=1.24, seated=True, front=(60, -80), **OLD))
    son = s.add(prince(1040, 816, s=1.18, seated=True, flip=-1, front=(60, -80)))
    s.add(extra(scenes.fruit(0, 0), 800, 820, 1.2), extra(scenes.ewer(0, 0, 1, "#7c1f2c"), 730, 830, 1.1), candle(800, 720, 1.1))
    for p, d in ((hero, .3), (son, 1)):
        p.front.hand.add(Node(cup, size=1.4))
        p.front.hold(d, 84, -170, .4).hold(d + 1.4, 26, -130, .4)
        p.talk((d, d + 1.3))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 60, 1.3))

    # the hands
    s = f.shot(2, 1, 3)
    s.add(*tent_in)
    a = s.at(1)
    hero = s.add(rostam(664, 820, s=1.24, seated=True, front=(106, -100), **OLD))
    son = s.add(prince(936, 816, s=1.18, seated=True, flip=-1, front=(112, -100)))
    s.add(candle(1120, 740, 1.1), extra(scenes.fruit(0, 0), 480, 836, 1.1))
    for p, t0, t1 in ((son, .5, a - .5), (hero, a + .2, s.D - .4)):
        p.lean(t0, 7, .5).lean(t1, 0, .4)
        p.front.shake(t0 + .4, t1, 5, .22)
    hero.front.shake(.9, a - .5, 5, .22)
    son.front.shake(a + .6, s.D - .4, 5, .22)
    son.head.to(.6, .5, r=8).to(a - .4, .5, r=-6)
    hero.head.to(1.6, .6, r=-7)
    blush = Node(P(cr([(-14, -8), (0, -14), (15, -8), (17, 4), (0, 10), (-14, 4)], True), "#d832326e", "none", 0), 3, -29, s=1.12, o=0, size=1.4)
    son.head.add(blush.to(a + 1, 1.4, o=1))
    son.head.to(a + 1.6, .6, r=12)
    son.lean(a + 1.4, -7, .8)
    son.back.hold(a + 1.6, -56, -90, .5)
    hero.head.talk((a + 2.2, s.D - .5))
    s.cam((0, 0, 110, 1.55), (a, 0, 110, 1.75), (s.D, 20, 100, 1.75))

    # spears and swords
    s = f.shot(3, 0, 2)
    s.add(*war)
    a, d = s.at(1), s.D
    foe = s.add(rides(1800, 818, flip=-1))
    hero = s.add(old_rakhsh(-200, 850, s=.86))
    hit, two = a + .5, a + 1.5
    pikes, swords = [lance() for _ in range(2)], [blade(165, 1.2) for _ in range(2)]
    for h, side, pike, sword in ((hero, -1, pikes[0], swords[0]), (foe, 1, pikes[1], swords[1])):
        h.front.hold(0, 70, -170, .1)
        h.front.hand.add(pike, later(sword, two - .3, .1))
        aim(h.front, pike, .15, 30, .1)
        h.gallop(0, 1.6, x=800 + side * 480)
        h.front.hold(1.8, 104, -120, .5)
        aim(h.front, pike, 2.35, 88, .3)
        h.gallop(hit - 1, 1, x=800 + side * 215)
        pike.to(hit, .04, o=0)
        h.rider.to(hit, .12, r=-9).to(hit + .3, .3, r=0)
        s.add(later(Node(more.spear(0, 0, 120, 0), 800 + side * 20, 560, r=side * -80, size=1.2), hit, .02).to(hit + .02, .7, OUT, y=300, x=800 + side * 170, r=side * -300).to(hit + .72, .5, IN, y=816, r=side * -450))
        n = max(2, int((d - two - 2.2) / .7))
        for i in range(n):
            h.front.hold(two + i * .7, 56, -232, .3).hold(two + i * .7 + .34, 112, -150, .16, IN)
        end = two + n * .7
        sword.to(end - .1, .04, o=0)
        s.add(later(Node(P("M-5 0L-4 -86L6 -100L8 0Z", "#dfe7ee", INK, 1.4), 800, 560, r=side * -40, size=1.2), end - .1, .02).to(end - .08, .5, OUT, y=380, x=800 + side * 110, r=side * -260).to(end + .42, .5, IN, y=820, r=side * -450))
        h.gallop(end, .7, x=800 + side * 122)
        h.front.hold(end + .3, 118, -70, .5)
        h.back.hold(end + .3, 90, -60, .5)
        h.rider.swing("r", 6, 1.1, 0 if side > 0 else .5, end + .8, d)
    spark(s, hit, 800, 580, 30)
    s.add(flash(hit, .4))
    for i in range(n):
        spark(s, two + i * .7 + .48, 800, 560, 20)
    s.add(dustcloud(800, 850, 700))
    s.cam((0, 0, 30, 1.06), (hit, 0, 50, 1.24), (d, 0, 60, 1.46))

    # the arrows
    s = f.shot(3, 2)
    s.add(*war)
    a = s.at(1)
    hero = s.add(old_rakhsh(280, 850, s=.86))
    foe = s.add(rides(1320, 846, flip=-1))
    for h in (hero, foe):
        h.front.hand.add(bow(0, 0, 90))
        h.front.hold(.1, 120, -190, .3)
        h.back.hold(.1, 60, -186, .3)
    hero.gallop(0, 1.6, x=430)
    foe.gallop(0, 1.6, x=1170)
    t, k, half = a, 0, a + (s.D - a) * .4
    while t + .5 < s.D - .9:
        if t < half:
            y = 600 + (k % 3) * 34
            s.add(arrow(t, 560, 560, 1100, y, .3, stay=False), arrow(t + .34, 1100, y, 1010, 400, .3, stay=False))
            spark(s, t + .32, 1100, y)
        else:
            s.add(arrow(t, 1040, 560, 500, 600 + (k % 4) * 40, .3, stay=False))
            q = stuck((30, -60, 90, -20, 50)[k % 5], (-70, 0, -10, -110, -96)[k % 5], 172, 1.1)
            hero.hold.add(later(q, t + .32, .03))
            hero.hold.to(t + .32, .1, r=-3).to(t + .45, .2, r=0)
        t += .74
        k += 1
    hero.rider.to(s.D - 1.4, .8, r=14)
    hero.head.to(s.D - 1.4, .8, r=12)
    s.cam((0, 0, 40, 1.08), (half, 60, 50, 1.22), (s.D, -90, 60, 1.4))

    # the feather
    brazier = P("M-50 -50H50L34 -20H-34ZM-6 -20H6V0H26V8H-26V0H-6Z", GOLD, INK, 1.8)
    s = f.shot(4, 0, 1)
    s.add(*night_hill)
    a = 2.4
    for i, (x, y, z) in enumerate(((300, 750, .7), (470, 740, .7), (640, 818, 1))):
        s.add(fire(x, y - 38 * z, 90 * z, 90 * z, 6, 4 + i, 26), Node(brazier, x, y, s=z, size=1.3), Node(None, x, y - 80, glow=[220 * z, "#f9a03c55"]).swing("s", .08, .7, i * .3))
    dad = s.add(zal(440, 832, s=1.14))
    dad.talk((.2, a - .4))
    dad.front.hold(.2, 40, -200, .5)
    plume = Node(feather([(0, 0), (10, -40), (0, -86), (16, -120)], [3, 15, 14, 1], "#d9762b", "#2f7a56", 8, GOLD), 0, 0, size=1.6)
    dad.front.hand.add(plume)
    plume.to(0.01, .01, r=170)
    dad.front.hold(a - .3, 118, -128, .7)
    aim(dad.front, plume, a - .3, 40, .7)
    plume.to(a + .7, .5, o=0)
    dad.front.hold(a + 1.6, 50, -210, .6)
    dad.back.hold(a + 1.6, -50, -200, .6)
    dad.head.to(a + 1.4, .5, r=-13)
    s.add(Node(None, 640, 720, o=0, dust=dict(n=60, box=[-20, -10, 20, 10], vy=-150, sway=30, life=1.6, size=[4, 12], colors=["#f9d35c", "#f08a2c", "#7fb0cfaa"])).to(a + .5, .3, o=1))
    hero = s.add(rostam(1010, 826, s=1.16, seated=True, flip=-1, front=(40, -60), back=(-40, -56), **OLD))
    hero.head.at["r"] = 14
    for x, y, r in ((24, -120, 200), (-20, -90, 160), (30, -60, 188)):
        hero.hold.add(stuck(x, y, r))
    hero.head.to(a + 2, .7, r=-10)
    bird = Simurgh(1900, -260, .5, -1)
    bird.fly(0, s.D)
    s.add(bird.to(a + .5, 2.4, OUT, x=1090, y=310, s=.62))
    s.cam((0, -230, 70, 1.4), (a, -140, 60, 1.34), (s.D, 30, 0, 1.12))

    # she heals them
    s = f.shot(4, 1, 2)
    s.add(*night_hill)
    b = 3.6
    horse = s.add(rakhsh(420, 820, s=.8))
    hero = s.add(rostam(800, 832, s=1.16, seated=True, front=(40, -60), back=(-40, -56), **OLD))
    hero.head.at["r"] = 12
    bird = s.add(Simurgh(1190, 440, .66, -1))
    bird.fly(0, s.D, 1.7, 13)
    i = 0
    for who, x, y, r in ((hero, 24, -120, 200), (hero, -20, -90, 160), (hero, 30, -60, 188), (horse, -40, -30, 210), (horse, 60, -44, 215), (horse, -100, 0, 195)):
        q = stuck(x, y, r, 1 if who is hero else 1.3)
        who.hold.add(q)
        t = .5 + i * (b - 2) / 6
        q.to(t, .4, x=x + 30, y=y - 130, r=r + 60).to(t + .25, .3, o=0)
        if i % 3 == 0:
            bird.to(t - .3, .5, x=1190 if who is hero else 900, y=520 if who is hero else 500)
            bird.hold.to(t - .3, .4, r=-9)
        i += 1
    bird.to(b - 1.2, .8, x=1160, y=400)
    for x, y, z in ((800, 730, 1), (430, 680, 1.3)):
        s.add(Node(None, x, y, s=z, glow=[250, "#ffe9a088"], o=0).to(b - 1.8, .7, o=1).to(s.D - 1.2, 1, o=.3), Node(None, x, y, s=z, o=0, dust=dict(n=40, box=[-110, -110, 110, 90], vy=-26, sway=16, life=1.7, size=[2, 5], colors=["#ffe9a0", "#ffffff"])).to(b - 1.8, .5, o=1))
    horse.rear(b, -20, .5, .7)
    hero.head.to(b - .6, .5, r=-12)
    hero.front.hold(b + .2, 60, -200, .5)
    hero.back.hold(b + .2, -56, -190, .5)
    hero.hold.swing("y", 4, .42, 0, b + .6, s.D)
    s.cam((0, 60, 50, 1.2), (b - 1, -40, 60, 1.24), (s.D, -30, 40, 1.24))

    # her warning
    s = f.shot(4, 2, 3)
    s.add(sky("night"), twinkle(), moonlight(420, 190), far_hills(more.NIGHT, 450, .35, 45), meadow(660, "#7fa58c", "#4f7d6c"))
    b = 2.1
    s.add(Node(rocks([(860, 860), (960, 790), (1060, 700), (1180, 660), (1330, 670), (1470, 720), (1700, 760)], 260, 90, more.NIGHT, 4), size=1))
    bird = s.add(Simurgh(1200, 500, .72, -1))
    bird.fold(.01, .1)
    bird.hold.swing("y", 6, 3).swing("r", 3, 1.6, 0, .2, s.D)
    hero = s.add(rostam(640, 838, s=1.24, **OLD))
    hero.head.to(.2, .5, r=-9).to(1, .7, r=13)
    hero.front.hold(.8, 20, -140, .7)
    dark = Node(None, kids=[portrait("crown", "#241914", s=1.1), Node(None, glow=[150, "#2a103888"])])
    s.add(thought(690, 252, dark, t=.2, s=.85, light="#c46a8a77").to(b - .3, .5, o=0))
    hero.head.to(b + .2, .6, r=-8)
    hero.front.hold(b + .6, 84, -136, .6)
    hero.back.hold(b + .6, 70, -126, .6)
    s.cam((0, 120, 0, 1.24), (s.D, 90, 20, 1.42))

    # through the night to the sea
    sea = Node(rect(L, 470, WIDE, 260, lg("#2b4f8a", "#4a76b4")) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(490, 660):.0f}q20 -9 40 0", "none", "#a9c8e2", 2) for _ in range(80)), depth=.4, size=.6)
    shore = [sky("night"), twinkle(), moonlight(560, 190), sea, meadow(660, "#7fa58c", "#4f7d6c")]
    tree = tamarisk()
    s = f.shot(4, 3, 4)
    s.add(*shore)
    s.add(Node(tree, 1330, 800, wave=[10, .3, 3.4, 0, 1, 1], size=1.1))
    bird = s.add(Simurgh(560, 370, .54, 1))
    bird.fly(0, s.D, 1.3)
    bird.to(0, s.D, LINEAR, x=1240, y=340)
    hero = s.add(old_rakhsh(120, 850, s=.8))
    hero.gallop(0, s.D, x=880)
    hero.front.hold(0, 90, -110, .1)
    hero.head.to(.1, .3, r=-9)
    s.cam((0, -150, 30, 1.18), (s.D, 170, 30, 1.18))

    # the tamarisk
    s = f.shot(4, 4)
    s.add(*shore)
    b = s.at(1)
    s.add(Node(None, 1130, 560, glow=[330, "#ffe9a077"]).swing("s", .06, 2.6), Node(tree, 1130, 800, wave=[10, .3, 3.4, 0, 1, 1], size=1.1))
    bird = s.add(Simurgh(520, 480, .56, 1))
    bird.fold(.01, .1)
    bird.hold.swing("y", 6, 3)
    bird.near.to(b, .8, r=-10, sx=.9, sy=.8)
    hero = s.add(rostam(800, 836, s=1.14, **OLD))
    hero.walk(0, .9, x=950, pace=.45)
    hero.front.hold(.9, 104, -200, .5)
    twig = Node(P("M0 30V-130", "none", INK, 7) + P("M0 30V-130", "none", "#c98f28", 4) + P("M-7 -128L0 -160L7 -128Z", "#dfe7ee", INK, 1.2) + P("M0 34l-9 -14v30l9 -12l9 12v-30Z", "#f7f3ea", INK, 1), 0, 0, o=0, size=1.4)
    hero.front.hand.add(twig.to(1.7, .3, o=1))
    hero.front.shake(1.2, 1.8, 7, .2)
    hero.front.hold(2, 78, -160, .7)
    aim(hero.front, twig, 2, 10, .7)
    aim(hero.front, twig, b + .2, 84, .6)
    hero.head.to(b + 1, .7, r=11)
    s.add(thought(770, 262, portrait("crown", "#241914", s=1.15), t=b + .3, s=.86, light="#c46a8a66"))
    s.cam((0, 120, 30, 1.2), (s.D, 110, 50, 1.4))

    # once more he begs
    plain = [sky("dawn"), sun(800, 170, 1.1), drift(170, 1, 200, 12), far_hills(green, 440, .35, 35), meadow(650, "#d9d3a0", "#a9a56c")]
    s = f.shot(5, 0, 1)
    s.add(*plain)
    a = 2.8
    horse = s.add(rakhsh(280, 830, s=.8))
    horse.hold.swing("y", 3, 2.6)
    foe = s.add(rides(1210, 846, flip=-1))
    foe.step(0, 1.6, x=1080)
    hero = s.add(rostam(480, 838, s=1.22, **OLD))
    hero.walk(0, 1.4, x=640, pace=.5)
    hero.talk((1, s.D - .3))
    hero.lean(1.4, 14, .5).lean(a + .4, 0, .6)
    hero.front.hold(1.2, 84, -140, .6).hold(a, 90, -170, .6)
    hero.back.hold(1.2, 60, -120, .6).hold(a, -76, -160, .6)
    gold = extra(more.box(0, 0, 150, 84) + "".join(C(-50 + i * 14, -112 - (i * 7) % 16, 10, GOLD, INK, 1.2) for i in range(8)) + "".join(C(-34 + i * 24, -126, 7, c, INK, 1) for i, c in enumerate(("#c4382f", "#2b4fa0", "#2f7a56", "#c4382f"))), 0, 88, 1)
    s.add(thought(860, 262, gold, t=1.6, s=.92))
    foe.head.to(1.8, .6, r=7)
    s.cam((0, -70, 40, 1.14), (s.D, 40, 40, 1.3))

    # chains or war
    s = f.shot(5, 1, 3)
    s.add(*plain)
    b, c = .6, s.at(1)
    hero = s.add(rostam(640, 838, s=1.22, **OLD))
    foe = s.add(rides(1080, 846, flip=-1))
    s.nodes.insert(5, rakhsh(260, 830, s=.8))
    hero.talk((.1, c - .3))
    hero.front.hold(.1, 92, -140, .5).hold(b, 78, -196, .4).hold(c, 30, -110, .6)
    hero.back.hold(.1, 20, -130, .5).hold(b, 66, -200, .4).hold(c, -34, -100, .6)
    hero.head.swing("r", 7, .8, 0, b + .2, b + 1.6)
    foe.head.talk((c, s.D - .2))
    foe.front.hold(c - .2, 60, -250, .4)
    foe.front.hand.add(later(blade(165, 1.15), c - .4, .2))
    foe.rear(c + .3, -16, .4, .5)
    hero.head.to(c + .6, .6, r=11)
    s.cam((0, 10, 40, 1.26), (c, 60, 30, 1.24), (s.D, 100, 20, 1.36))

    # the arrow
    s = f.shot(5, 3)
    s.add(sky("storm"), drift(170, 1, 200, 12), far_hills(green, 440, .35, 35), meadow(650, "#b9b48c", "#8a865c"))
    a = s.at(1)
    hero = s.add(old_rakhsh(420, 846, s=.92))
    hero.head.to(.3, .8, r=-14)
    hero.head.talk((.5, a - .8))
    hero.front.hand.add(later(bow(0, 0, 90, 1), a - .7, .2).to(a + .5, .05, o=0))
    hero.front.hand.add(later(Node(loose_bow(), 0, 0, r=90, size=1.2), a + .5, .02))
    hero.front.hold(.2, 40, -200, .6).hold(a - .8, 124, -186, .6)
    hero.back.hold(.2, -50, -200, .6).hold(a - .8, 60, -182, .6).hold(a + .5, -20, -180, .2)
    hero.head.to(a - .8, .5, r=0)
    beam = P(cr([(0, 0), (-90, 760), (120, 760)], True), "#fff3c022", "none", 0)
    s.add(Node(beam, 420, -60, o=0, size=.5).to(.5, 1, o=1))
    s.add(arrow(a + .5, 580, 640, 1900, 560, 1.1, stay=False, s=1.6))
    s.add(flash(a + 1.5, .9, "#ffffff", 1))
    s.cam((0, -120, 20, 1.3), (a, -100, 30, 1.5), (s.D, 60, 30, 1.2))

    # he bows over his horse's neck
    evening = [sky("dusk"), sun(1250, 230), drift(170, 1, 300, 8), far_hills(green, 440, .35, 35), meadow(650, "#c9c68c", "#94955f")]
    s = f.shot(6, 0, 1)
    s.add(*evening)
    a = 2.4
    horse = s.add(rakhsh(180, 820, s=.76))
    foe = s.add(rides(980, 836, flip=-1, s=.86))
    foe.front.hold(0, 110, -40, .1)
    foe.back.hold(0, 90, -30, .1)
    foe.rider.to(.1, 1.3, r=32)
    foe.head.to(.1, 1.2, r=18)
    foe.head.shut(.8)
    foe.hold.swing("y", 3, 2.4)
    hero = s.add(rostam(260, 836, s=1.2, **OLD))
    hero.walk(.8, a - .4, x=640, pace=.5)
    hero.head.to(a, .5, r=12)
    hero.back.hold(a + .2, 14, -150, .6)
    hero.front.hold(a + .2, 104, -150, .6)
    tears(hero, a, s.D)
    s.cam((0, 120, 40, 1.4), (a, 40, 50, 1.26), (s.D, 0, 50, 1.4))

    def resting():
        """Esfandiar on the ground, his black horse behind him."""
        s.add(*evening)
        s.add(Horse(1190, 770, .66, -1, "#1d1a24", "#7c1f2c", "#0f0c14"))
        lies = Person(800, 838, "#c9a24a", "#7c1f2c", "crown", "#241914", motif="#7c1f2c", s=1.14, seated=True, front=(20, -100), back=(-30, -60), flip=-1)
        lies.lean(0, -18, .01)
        lies.head.shut(0)
        return lies

    # it was my father
    s = f.shot(6, 1, 3)
    dying = resting()
    b = s.at(1)
    hero = s.add(rostam(560, 832, s=1.18, seated=True, front=(90, -96), **OLD))
    s.add(dying)
    dying.talk((.2, b - .3), (b, s.D - .4))
    dying.front.hold(.2, 84, -90, .6).hold(b, 60, -150, .6)
    tears(hero, 0, s.D)
    hero.head.at["r"] = 13
    hero.head.swing("r", 5, .9, 0, .4, 2.2)
    s.add(thought(980, 270, portrait("crown", "#8d8478", s=1.1), t=b, s=.86, light="#c46a8a66"))
    s.cam((0, -60, 80, 1.5), (s.D, 10, 50, 1.4))

    # Bahman
    s = f.shot(6, 3, 4)
    dying = resting()
    b = s.D - 2
    hero = s.add(rostam(560, 832, s=1.18, seated=True, front=(60, -70), **OLD))
    boy = s.add(bahman(1330, 822, flip=-1))
    s.add(dying)
    boy.walk(0, 1.8, x=930, pace=.42)
    boy.head.to(1.8, .5, r=13)
    boy.back.hold(1.9, 10, -140, .5)
    tears(boy, 1.2, s.D)
    dying.talk((.2, b - .3))
    dying.back.hold(1.4, -84, -110, .6)
    dying.front.hold(1.9, 80, -120, .6)
    dying.head.to(1.4, .5, r=-6)
    hero.front.hold(b, 12, -96, .6)
    hero.head.to(b, .4, r=-3).to(b + .7, .4, r=14).to(b + 1.4, .5, r=0)
    hero.talk((b + 1.3, s.D - .2))
    s.cam((0, 40, 50, 1.3), (s.D, -40, 80, 1.5))

    # the throne and the coffin
    s = f.shot(6, 4, 6)
    dying = resting()
    c = s.at(1)
    b = c
    hero = s.add(rostam(540, 832, s=1.18, seated=True, front=(40, -60), **OLD))
    hero.head.at["r"] = 14
    boy = s.add(bahman(960, 822, flip=-1, back=(10, -140)))
    boy.head.at["r"] = 12
    s.add(dying)
    dying.talk((.6, b - .3))
    dying.front.hold(.6, 60, -140, .6)
    pair = Node(None, kids=[seat(-96, 96, "#2b4fa0", s=.62), Node(crown(0, 0, 1.3), -96, 30, size=1.4), Node(coffin(), 100, 92, size=1.3, s=.9)])
    s.add(thought(700, 306, pair, t=1, s=.88).to(b - .3, .5, o=0))
    tears(boy, 1.6, s.D)
    dying.lean(c, -30, 1.4)
    dying.head.to(c, 1.2, r=-10)
    dying.front.hold(c, 30, -52, 1.2)
    hero.head.to(c + .3, .8, r=20)
    s.wash("#1a1030", (0, 0), (c, .06), (s.D, .4))
    s.cam((0, 40, 50, 1.26), (b, 20, 60, 1.32), (s.D, -10, 70, 1.42))

    # Rostam keeps his word
    s = f.shot(6, 6)
    s.add(sky("day"), sun(1290, 170), drift(170, 1, 300, 12), far_hills(None, 420, .35, 54), meadow(650))
    s.add(Node(more.castle(60, 740, 380, 330, more.OR, more.TE), depth=.95, size=.9), trees(("blossom", 520, 750, 330), ("cypress", 1440, 735, 330)))
    goal = P("M0 0V-150", "none", INK, 12) + P("M0 0V-150", "none", "#7a4a2a", 8) + C(0, -190, 52, "#fbf0dc", INK, 2) + C(0, -190, 36, "#c4382f", INK, 1.4) + C(0, -190, 18, "#f0c25a", INK, 1.2)
    s.add(Node(goal, 1300, 810, size=1.2))
    dad = s.add(zal(400, 826, s=1.1))
    hero = s.add(rostam(610, 836, s=1.24, **OLD))
    boy = s.add(bahman(800, 832, s=1.04))
    drawn, slack = bow(0, 0, 0, .8), Node(loose_bow(), size=1.2, s=.8)
    boy.front.hand.add(drawn, slack)
    boy.front.hold(.1, 100, -156, .4)
    boy.back.hold(.1, 8, -156, .4)
    for q in (drawn, slack):
        aim(boy.front, q, .1, 0, .4)
    shot_ = s.D * .52
    drawn.to(shot_, .03, o=0)
    later(slack, shot_, .03)
    boy.back.hold(shot_, -34, -140, .2)
    hero.front.hold(.4, 98, -150, .6).hold(shot_ + .8, 60, -220, .5)
    hero.lean(.6, 8, .5).lean(shot_ + .5, 0, .5)
    hero.talk((.6, shot_ - .6))
    s.add(arrow(shot_, 930, 650, 1276, 622, .35))
    boy.swing("y", -10, .5, 0, shot_ + .7, s.D - .6)
    dad.front.hold(shot_ + .7, 50, -200, .5)
    dad.nod(shot_ + 1, 9)
    s.add(petals(800, 220, 1500, 26))
    s.cam((0, -60, 50, 1.16), (shot_, 60, 40, 1.24), (s.D, 0, 50, 1.34))
    return f
