"""King Yazdegerd and the horse from the spring."""
from cast import *
from sets import *
from stage import Film
from ardashir import astrolabe
from azadeh import child
from bahram_crown import arab, khosrow, monzer, palm, priest, prince
from locked_box import roman
from lonbak import white_horse
from manuchehr import aim, later
from shirin import cup, falcon, panther

RED, GREEN, BLUE, TEAL, YELLOW, WHITE = "#c4382f", "#2f7a56", "#2b4fa0", "#1f6f78", "#f0c25a", "#fbf0dc"
PASTEL = [("#f3e6cb", "#f3c9cf", "#b9869a"), ("#fbedc4", "#cfe0ea", "#7f9fc4"), ("#f6e0b4", "#e7a58c", "#b8685f"), ("#dfeaf3", "#b9d9c5", "#6f9f88"), ("#f3cdbd", "#cbb4de", "#8d70ad")]


def king_(x, y, **k):
    """Yazdegerd as in the painting."""
    return Person(x, y, "#8a2433", "#c98f28", "crown", "#3b2f2a", **{"s": 1.16, "front": (34, -108), "back": (-28, -102), **k})


def lord(x, y, n=0, **k):
    robe, coat, hatc, beard = [("#d9762b", TEAL, RED, "#4a3626"), (GREEN, WHITE, BLUE, None), ("#7a559c", YELLOW, TEAL, "#8d8478"), (BLUE, None, YELLOW, "#241914")][n % 4]
    return Person(x, y, robe, coat, "turban", beard, **{"hatc": hatc, "s": 1.04, "front": (30, -108), "back": (-26, -104), **k})


def stargazer(x, y, n=0, **k):
    return Person(x, y, ("#1a3277", "#5a2a52")[n], None, "turban", ("#f7f3ea", "#8d8478")[n], **{"hatc": "#d9a93a", "motif": "#f6e7b0", "s": 1.1, "front": (34, -112), **k})


class Water(Horse):
    """The bare white horse of the spring, with black hooves and black eyes."""

    def __init__(self, x, y, **k):
        super().__init__(x, y, **{"s": .84, "col": "#fdfaf4", "mane": "#c9d3e6", **k})
        art = self.body.art
        self.body.art = art[:art.index(P(cr([(282, -104), (262, -138), (232, -186)]), "none", GOLD, 4))] + C(256, -156, 7, "#fff", INK, 1) + C(257, -155, 5.4, "#111") + "".join(C(a, b, r, "none", "#b9c6dd", 1.8) for a, b, r in ((-128, -26, 9), (-104, -4, 7), (-142, 6, 7), (-112, 26, 9), (-84, -30, 6), (-136, 40, 6), (134, -14, 7), (148, 14, 8), (128, 34, 6), (-96, 50, 5)))
        for a, b, hind in self.legs:
            b.art = b.art.replace(GOLD, "#1b1722")
        self.saddle = Node(saddle(), 14, -46, size=1.1, o=0)
        self.bridle = Node(P(cr([(282, -104), (262, -138), (232, -186)]), "none", GOLD, 5) + P(cr([(250, -116), (268, -128), (286, -138)]), "none", GOLD, 5) + P(cr([(276, -112), (180, -60), (50, -60)]), "none", RED, 4), size=1, o=0)
        self.hold.add(self.saddle, self.bridle)

    def kick(self, t):
        """Strikes out with both hind legs."""
        self.hold.to(t, .22, OUT, r=17, y=-self.FLOOR - 26).to(t + .55, .4, r=0, y=-self.FLOOR)
        for a, b, hind in self.legs:
            a.to(t, .2, OUT, r=74 if hind else -14).to(t + .5, .4, r=6 if hind else -3)
            b.to(t, .2, OUT, r=8 if hind else 4).to(t + .5, .4, r=-8 if hind else 4)
        return self


def saddle():
    return cloth(cr([(-62, -6), (0, 8), (66, -8), (74, 40), (66, 74), (0, 82), (-60, 72), (-70, 34)], True), RED, GOLD, 18) + P(cr([(-54, 2), (0, 16), (56, 0), (64, 38), (56, 64), (0, 72), (-52, 62), (-60, 34)], True), "none", GOLD, 3) + P(cr([(-56, 4), (-60, -30), (-44, -38), (-24, -10), (18, -12), (38, -44), (54, -40), (52, 2), (0, 12)], True), "#7a3b22", INK, 2) + P("M-6 70V104M-18 122L-6 102L6 122Z", "none", INK, 6) + P("M-6 70V104M-18 122L-6 102L6 122Z", "none", GOLD, 3.4)


LASSO = "".join(P(cr([(math.cos(t * .7) * (26 + k * 5), math.sin(t * .7) * (38 + k * 6)) for t in range(9)], True), "none", c, w) for k in range(3) for c, w in ((INK, 6), ("#e6bf73", 3.6)))


class Litter(Node):
    """A purple litter with a red roof, carried by two mules."""

    def __init__(self, x, y, s=1, rider=None, **k):
        super().__init__(None, x, y, s=s, **k)
        self.mules = [Horse(-262, 0, .5, 1, "#8a5a3c", GREEN, "#3b2016"), Horse(250, 0, .5, 1, "#5c6a80", "#d9762b", "#2b3344")]
        poles = P("M-330 -118H330", "none", INK, 12) + P("M-330 -118H330", "none", GOLD, 7)
        box = cloth("M-100 -92V-222H100V-92Z", "#6a3f94", GOLD, 18) + P("M-116 -220C-86 -270 -34 -276 0 -316C34 -276 86 -270 116 -220Z", RED, INK, 2) + P("M-116 -220H116M-102 -92H102", "none", GOLD, 7) + C(0, -320, 9, GOLD, INK, 1.4)
        d = archp(-44, -100, 88, 112)
        self.hold = Node(None, kids=[Node(poles + box + P(d, "#1a2550", GOLD, 4), size=max(.8, 1.1 * s))])
        if rider:
            self.hold.add(rider)
        self.add(*self.mules, self.hold)

    def go(self, t, dur, x):
        self.to(t, dur, LINEAR, x=x)
        for m in self.mules:
            m.step(t, dur, period=.95)
        self.hold.swing("y", 4, .48, 0, t, t + dur).swing("r", .8, .95, 0, t, t + dur)
        return self


def spring_place(kind="gold"):
    """The spring of the painting: rocks, a lilac hill, a green meadow and blue water in front. Returns the layers behind and the water."""
    back = [sky(kind), drift(160, 1, 300, 10), ridge([(-240, 330), (200, 250), (560, 330), (900, 260), (1300, 210), (1860, 290)], .45, 260, 104, PASTEL, 4), meadow(430, "#d9cbe6", "#b5a5cf", depth=.6), ridge([(-240, 560), (150, 530), (500, 575), (900, 565), (1250, 520), (1860, 540)], .8, 110, 84, PASTEL, 2), meadow(590, "#cfe3cf", "#9cc4a4", depth=.95)]
    top = [(L - 40 + i * 200, 752 + 12 * math.sin(i * 1.3)) for i in range(12)]
    pool = "".join(lump(L + i * 74, 764 + 12 * math.sin((i * 74 - 40) / 200 * 1.3), 64 + (i * 17) % 34, 34 + (i * 11) % 22, PASTEL[i % 5]) for i in range(29))
    pool += P(cr([*top, (L + WIDE + 60, 1200), (L - 60, 1200)], True), lg("#3f7fc0", "#1f4f94"), INK, 2)
    waves = lambda n: "".join(P(cr([(L - 60 + j * 60, 782 + n * 13 + r * 36 + 6 * math.sin(j * 1.1 + r * 1.4 + n)) for j in range(38)]), "none", ("#dfeaf3", "#8fc0e6")[n], 2) for r in range(7))
    return back, Node(None, kids=[Node(pool, size=1), Node(waves(0), size=.8).swing("x", 22, 6), Node(waves(1), size=.8).swing("x", -22, 5, .3)])


def rings(x, y, t, **k):
    """Circles that run out over the water."""
    a = Node(None, x, y, o=0, **k)
    for i in range(3):
        a.add(Node(P(cr([(math.cos(q * .5236) * 100, math.sin(q * .5236) * 22) for q in range(12)], True), "none", "#f3f8fc", 2.6), s=.2, size=1.3).to(t + i * .4, 2, OUT, s=1.7 + i * .5))
    return a.to(t, .2, o=1).to(t + 2, 1, o=0)


def splash(x, y, t, stay=.9):
    drops = dict(n=60, box=[-120, -10, 120, 10], vy=-240, sway=60, life=.8, size=[3, 9], colors=["#dfeaf3", "#8fc0e6", "#ffffff"])
    return Node(None, x, y, dust=drops, o=0).to(t, .1, o=1).to(t + stay, .4, o=0)


def palace_front(s):
    s.add(Node(more.castle(860, 690, 620, 400, more.TE, more.OR, win=((910, 570, 100, 150, ""), (1330, 570, 100, 150, ""))), depth=.85, size=.9))


def film():
    f = Film("yazdegerd-spring", "#3a2a5a")
    dark_hall = hall(560, a="#5a3a5a", b="#8a2433", bg="#e3d0b0", windows=(180, 1420))
    feast_hall = hall(560, a="#5a3a5a", b="#8a2433", bg="#e3d0b0", windows=(180, 1420), night=True)

    # the Sinner
    s = f.shot(0, 0, 1)
    s.add(*dark_hall, rug(800, 640, 1000, 210, "#3b2a4a", "#7c1f2c"), seat(800, 746, "#5a2a52", s=1.26))
    old = s.add(king_(800, 698, s=1.22, seated=True, front=(56, -80), back=(-54, -72)))
    old.front.hold(.5, 104, -156, .3).shake(.9, 3.2, 16, .35)
    old.lean(.5, 7, .3)
    old.talk((.5, s.D - .4))
    for i, x in enumerate((300, 450, 1150, 1300)):
        p = s.add(lord(x, 812 + (i % 2) * 20, i, flip=1 if x < 800 else -1))
        p.lean(.9 + i * .1, -8, .25).lean(2.3 + i * .1, 30, .6)
        p.front.hold(.9 + i * .1, 56, -178, .25).hold(2.3 + i * .1, 56, -84, .5)
    s.wash("#1a1030", (0, .1), (s.D, .24))
    s.cam((0, 0, 60, 1.16), (s.D, 0, 80, 1.4))

    # with the kind king of Yemen
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(320, 180), drift(160, 1, 800, 10), meadow(540, "#f6deb0", "#e6c08a", flowers=False, depth=.6, wavy=36))
    s.add(Node(palm(1340, 720, 400, 40) + palm(1480, 740, 330, -20) + more.tent(200, 720, 1.1, GREEN, YELLOW), depth=.85, size=.9), meadow(690, *SAND, step=130))
    kind = s.add(monzer(620, 826))
    boy, man = s.add(child(840, 826, s=.62, flip=-1)), later(prince(860, 826, s=1.16, flip=-1), 2.4, .5)
    s.add(man)
    kind.front.hold(.3, 96, -140, .5).shake(.8, 2, 8, .5)
    kind.head.to(.3, .5, r=9).to(2.4, .6, r=-4)
    boy.head.to(.4, .5, r=-9)
    boy.to(2.3, .5, s=.95, o=0)
    kind.front.hold(2.8, 78, -124, .4)
    man.front.hold(3.1, 78, -132, .5).hold(3.9, 74, -156, .5)
    sword = blade(160, .95)
    man.front.hand.add(later(sword, 3.5, .15))
    aim(man.front, sword, 3.1, 24, .3)
    aim(man.front, sword, 3.9, 8, .5)
    kind.talk((.4, 2), (3.4, s.D - .2))
    kind.back.hold(3.4, -44, -80, .4)
    s.cam((0, -60, 70, 1.3), (s.D, -40, 60, 1.42))

    # home again
    s = f.shot(0, 2)
    a = s.at(1)
    s.add(sky("gold"), sun(300, 170), drift(160, 1, 500, 10), far_hills(None, 420, .35, 12))
    palace_front(s)
    s.add(meadow(660, step=90))
    old = s.add(king_(1180, 826, flip=-1))
    for i, x in enumerate((1330, 1430)):
        s.add(lord(x, 812 + i * 16, i, flip=-1))
    pack = [s.add(Horse(-330 - i * 230, 806 + i * 10, .68, 1, c, cl, m)) for i, (c, cl, m) in enumerate((("#8a5a3c", GREEN, "#3b2016"), ("#c76a3a", BLUE, "#5a2416"), ("#2b2630", "#d9762b", "#0f0c14")))]
    for i, h in enumerate(pack):
        h.step(0, 2.9, x=430 - i * 240, period=.95)
    boy = s.add(prince(-60, 832, s=1.2))
    boy.walk(0, 2.9, x=800, pace=.48)
    sword = blade(165)
    boy.front.hand.add(sword)
    boy.front.hold(0, 64, -140, .01).hold(3, 62, -120, .5)
    aim(boy.front, sword, .01, 14, .01)
    aim(boy.front, sword, 3, 30, .5)
    boy.back.hold(.1, -66, -110, .1)
    boy.lean(3.3, 16, .5).lean(4.3, 0, .5)
    old.lean(1.9, -8, .4).lean(3.2, 0, .5)
    old.front.hold(1.9, 60, -196, .4).hold(a, -60, -232, .6)
    old.back.hold(1.9, -60, -186, .4).hold(3.2, -28, -102, .5)
    old.talk((a, s.D - .5))
    old.front.hold(a + 2.2, 70, -130, .6)
    s.cam((0, -130, 60, 1.16), (a, 170, 40, 1.24), (s.D, 190, 20, 1.2))

    # asleep on his feet
    s = f.shot(1, 0, 2.4)
    a = s.at(1)
    s.add(*feast_hall, rug(800, 640, 1000, 210, "#3b2a4a", "#7c1f2c"), seat(1060, 746, "#5a2a52", s=1.24), candle(440, 660, 1.1), candle(1370, 690, 1.1))
    for i, x in enumerate((190, 330)):
        g = s.add(lord(x, 800 + i * 34, i + 1, seated=True, front=(50, -90)))
        c = cup(0, 6)
        g.front.hand.add(c)
        aim(g.front, c, .01, 0, .01)
        for t in range(3):
            g.front.hold(.5 + t * 2.2 + i, 32, -136, .5).hold(1.5 + t * 2.2 + i, 58, -84, .5)
            aim(g.front, c, .5 + t * 2.2 + i, 0, .5)
    old = s.add(king_(1060, 699, s=1.2, seated=True, flip=-1, front=(56, -80), back=(-54, -72)))
    boy = s.add(prince(680, 826, s=1.18, front=(20, -112), back=(-14, -112)))
    boy.head.to(1.6, 1.1, r=15).to(2.9, .3, r=2).to(3.6, 1.3, r=20).shut(1.9, 2.9).shut(3.7, a + .7)
    boy.lean(3.8, 7, 1.2)
    boy.hold.swing("r", 2.2, 2.4, 0, 3.4, a)
    old.head.to(4.4, .4, r=8)
    old.front.hold(a - .1, 110, -170, .25).shake(a + .3, s.D, 16, .3)
    old.lean(a - .1, 11, .25)
    old.talk((a - .1, s.D - .2))
    boy.lean(a + .6, -5, .2)
    boy.head.to(a + .6, .2, r=0)
    for i, q in enumerate((1, -1)):
        g = s.add(soldier(480 if q > 0 else 860, 836, i * 2, s=1.08, flip=q))
        later(g, a + .1, .15)
        g.walk(a + .1, .7, x=590 if q > 0 else 780, pace=.35)
        g.front.hold(a + .6, 60, -130, .25)
    s.cam((0, -20, 60, 1.18), (a - .5, 40, 70, 1.26), (s.D, 60, 90, 1.5))

    # locked up in his own house
    s = f.shot(1, 2.4, 3)
    s.add(sky("night"), twinkle(), moonlight(1300, 170), meadow(700, "#8c9a9a", "#5f7078"))
    wall = lambda c: rect(330, 130, 940, 610, c, INK, 2) + tiles(330, 130, 940, 610, BLUE, RED, "#d8c3a0", 34)
    window = archp(620, 640, 360, 400)
    s.add(Node(wall("#e2c79a") + rect(320, 120, 960, 40, "#1a3277", GOLD, 2) + merlons(330, 122, 940, TEAL, 44) + P(window, "#2a2140", GOLD, 9), size=.9))
    boy = s.add(prince(800, 716, s=1.2, front=(44, -140), back=(-40, -140)))
    boy.head.to(.6, .8, r=13)
    s.add(Node("".join(P(f"M{x} 636V{270 + abs(x - 800) * .55:.0f}", "none", INK, 14) + P(f"M{x} 636V{270 + abs(x - 800) * .55:.0f}", "none", "#8793a3", 8) for x in range(670, 960, 65)) + P("M622 470H978", "none", INK, 13) + P("M622 470H978", "none", "#8793a3", 7) + rect(600, 634, 400, 20, "#c98f5a", INK, 1.6) + rect(345, 654, 910, 86, "#14504f", INK, 1.6) + vine(350, 697, 1250, 697, 22, GOLD, 80, "#e6c36a"), size=1))
    for i, x in enumerate((450, 1150)):
        g = s.add(soldier(x, 822, i * 2, s=1.1, flip=1 if i else -1))
        g.front.hand.add(spear(240))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
    s.cam((0, 0, 30, 1.2), (s.D, 0, 10, 1.5))

    # the envoy from Rome
    s = f.shot(1, 3, 4)
    s.add(*dark_hall, rug(800, 640, 1000, 210, "#3b2a4a", "#7c1f2c"), seat(1060, 746, "#5a2a52", s=1.24))
    old = s.add(king_(1060, 699, s=1.2, seated=True, flip=-1, front=(56, -80), back=(-54, -72)))
    envoy = s.add(roman(700, 828, s=1.16))
    envoy.talk((.1, 2.6))
    envoy.front.hold(.2, 80, -150, .5).hold(2.7, 26, -120, .5)
    envoy.lean(2.7, 16, .5)
    boy = s.add(prince(330, 826, s=1.16))
    chest = s.add(extra(more.box(0, 0, 130, 74), 545, 846, 1.05))
    old.front.hold(1.9, 100, -156, .5).hold(2.6, 90, -120, .4)
    old.nod(2, 10, .4)
    for i, x in enumerate((210, 440)):
        g = s.add(soldier(x, 836, i * 2, s=1.06, flip=1 if i == 0 else -1))
        g.front.hold(0, 60, -120, .01).hold(2.4, 30, -100, .4)
        g.walk(2.6, 1.2, x=x + (-130 if i == 0 else 60), pace=.4)
    boy.front.hold(2.8, 22, -144, .5)
    boy.back.hold(2.8, 4, -138, .5)
    s.cam((0, 60, 60, 1.24), (s.D, -80, 70, 1.3))

    # back to Monzer like the wind
    s = f.shot(1, 4)
    s.add(sky("night"), twinkle(44), moonlight(1180, 180), drift(150, .9, 700, -40, c="#6a7fb0", c2="#2b3f7a"), Node(ridge([(-240, 500), (200, 430), (560, 510), (900, 450), (1300, 400), (1860, 480)], 1, 330, 118, more.NIGHT, 4).art, 120, 0, depth=.4, size=.75).to(0, s.D, LINEAR, x=-160))
    s.add(meadow(660, "#7f97b0", "#4f6688"))
    bushes = Node("".join(tuft(x, 760 + (x * 7) % 110, 1.5) for x in range(-200, 3200, 90)), size=1).to(0, s.D, LINEAR, x=-1300)
    s.add(bushes)
    s.add(dustcloud(560, 806, 700, "#aebcd877", n=36))
    for i in range(3):
        r = s.add(arab(120 + i * 170 - 200, 780 + (i % 2) * 20, i, s=.6))
        r.gallop(0, s.D, x=300 + i * 170 - 200, period=.5 + i * .02)
    boy = s.add(white_horse(700, 846, rider=True, hat="diadem", s=.86))
    boy.gallop(0, s.D, x=930, period=.48)
    boy.front.hold(0, 116, -130, .01)
    boy.rider.at["r"] = 9
    s.cam((0, -40, 60, 1.16), (s.D, 60, 60, 1.22))

    # what the stars say
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(sky("night"), twinkle(50), Node(None, depth=.15, kids=[Node(flower(x, y, 9, "#f6dc8b", "#fff", 6), size=1.2).swing("s", .1, 2, x * .01 % 1) for x, y in ((1330, 170), (1440, 240), (190, 200), (300, 140))]))
    s.add(Node(rect(L, 610, WIDE, 500, "#8d86a8", INK, 2) + "".join(P(f"M{L + i * 100} 610l-70 500M{L} {610 + (i % 9) * 52}H{L + WIDE}", "none", "#6d6590", 1.5) for i in range(24)) + rect(L, 560, WIDE, 54, "#c9b394", INK, 1.8) + merlons(L, 562, WIDE, TEAL, 60), size=.75))
    s.add(candle(180, 760, 1.1))
    old = s.add(king_(430, 830, s=1.2))
    old.talk((.2, a - .4))
    old.front.hold(.3, 60, -210, .6).hold(1.8, 84, -140, .5).hold(a, 22, -140, .7)
    wise = [s.add(stargazer(x, 822 + i * 14, i, flip=-1)) for i, x in enumerate((980, 1190))]
    disc = astrolabe()
    wise[0].front.hand.add(disc)
    wise[0].front.hold(.3, 54, -200, .5).hold(a, 60, -130, .5)
    aim(wise[0].front, disc, .3, 0, .5)
    aim(wise[0].front, disc, a, 0, .5)
    wise[1].front.hand.add(extra(more.scroll(0, 0), 0, 0, .7))
    for i, w in enumerate(wise):
        w.head.to(.4, .5, r=-10).to(a - .3, .4, r=2)
        w.talk((a + i * .3, s.D - .4))
    pic = Node(ridge([(-150, 10), (-60, -40), (40, -10), (150, -50)], 1, 60, 60, PASTEL, 2).art + P(cr([(-170, 46), (-80, 26), (40, 34), (170, 22), (160, 84), (0, 100), (-160, 88)], True), lg("#3f7fc0", "#1f4f94"), INK, 2) + "".join(P(f"M{-110 + i * 60} {50 + (i % 2) * 18}q18 -8 36 0", "none", "#dfeaf3", 2.4) for i in range(5)), size=1.4)
    s.add(thought(710, 262, pic, t=a + .4, s=1))
    old.lean(a + 1.2, -8, .4)
    s.cam((0, -20, 50, 1.16), (s.D, 0, 40, 1.26))

    # an oath by the holy fire
    s = f.shot(2, 2, 5)
    a = s.at(1)
    s.add(*hall(560, a="#8a5a3c", b="#c98f28", bg="#f0dcc0", arch=(800, 460, 440), windows=None, night=True))
    s.add(Node(P("M-90 0H90L70 -30H-70ZM-46 -30H46V-110H-46ZM-80 -110H80L96 -146H-96Z", "#e2cfae", INK, 2.2) + vine(-44, -70, 44, -70, 14, GOLD, 30), 900, 806, s=1.1, size=1.4), Node(None, 900, 560, glow=[430, "#f9a84c66"]).swing("s", .07, .9), fire(900, 648, 130, 190, 8, 4, 30), sparks(900, 560, 90, 300, 26))
    pr = s.add(priest(1240, 822, flip=-1))
    pr.front.hold(.2, 24, -142, .5)
    pr.back.hold(.2, 4, -136, .5)
    old = s.add(king_(540, 828, s=1.22))
    old.front.hold(.4, 84, -214, .7).shake(a + .3, s.D - .6, 9, .4)
    old.head.to(.5, .5, r=-4)
    old.talk((a, s.D - .3))
    old.back.hold(a, -44, -88, .4)
    pr.lean(a + 1, 13, .6)
    s.cam((0, 40, 60, 1.18), (s.D, -90, 70, 1.44))

    # no doctor can help
    s = f.shot(2, 5)
    a = s.at(1)
    s.add(*hall(560, a="#5a3a5a", b="#8a2433", bg="#e3d0b0", arch=None, windows=(500, 1100)), rug(800, 640, 1000, 210, "#3b2a4a", "#7c1f2c"), seat(760, 746, "#5a2a52", s=1.24))
    old = s.add(king_(760, 699, s=1.2, seated=True, front=(24, -146), back=(-54, -72)))
    hanky = P(cr([(-24, -20), (6, -26), (26, -12), (24, 18), (4, 34), (-20, 24)], True), "#fffdf6", INK, 1.6) + C(0, 2, 7, "#c8453a") + C(8, 13, 4, "#c8453a")
    old.front.hand.add(Node(hanky, -2, -2, size=1.6))
    old.head.to(.1, .3, r=-9)
    old.hold.swing("r", 1.5, 2.2)
    docs = [s.add(Person(x, 820, c, co, "turban", b, s=1.08, flip=q, hatc=TEAL, front=(50, -120))) for x, c, co, b, q in ((500, WHITE, "#7a559c", "#8d8478", 1), (330, "#1f6f78", None, "#241914", 1))]
    flask = Node(P(cr([(-6, -40), (-7, -20), (-20, 4), (0, 16), (20, 4), (7, -20), (6, -40)], True), "#8fd0b8", INK, 1.6) + rect(-9, -46, 18, 9, GOLD, INK, 1.2), 0, 6, size=1.5)
    docs[0].front.hand.add(flask)
    aim(docs[0].front, flask, .01, 0, .01)
    docs[0].front.hold(.4, 90, -170, .5).hold(1.9, 50, -110, .5)
    aim(docs[0].front, flask, .4, 0, .5)
    aim(docs[0].front, flask, 1.9, 0, .5)
    for i, d in enumerate(docs):
        d.head.swing("r", 9, .9, i * .3, 1.8, a)
        d.turn(a - .2 + i * .1, -1)
        d.walk(a + .1 + i * .1, 2, x=d.at["x"] - 420, pace=.45)
    pr = s.add(priest(1420, 822, flip=-1))
    pr.walk(a - 1.3, 1.3, x=1090, pace=.4)
    pr.talk((a, s.D - .5))
    pr.front.hold(a, 84, -150, .5).hold(a + 1.6, 30, -150, .5)
    pr.back.hold(a + 1.6, 12, -144, .5)
    s.add(thought(930, 256, pic, t=a + .5, s=.8))
    s.cam((0, -110, 60, 1.24), (a - .4, -60, 60, 1.24), (s.D, 100, 40, 1.24))

    # three hundred litters
    s = f.shot(3, 0, 1)
    s.add(sky("day"), sun(300, 180), drift(160, 1, 700, 10), ridge([(-240, 400), (200, 330), (560, 420), (900, 350), (1300, 300), (1860, 380)], .4, 330, 110, PASTEL, 4), meadow(520, "#e3d2ea", "#c3b1d8", depth=.6))
    for i in range(7):
        s.add(Litter(1330 - i * 300, 612, .34, depth=.75).go(0, s.D, 1560 - i * 300))
    s.add(meadow(650, "#cfe3cf", "#9cc4a4"))
    face_ = portrait("crown", "#3b2f2a", s=.62)
    face_.at.update(y=-176)
    big = s.add(Litter(420, 830, 1.02, face_))
    big.go(0, s.D, 980)
    for i, x in enumerate((-170, -330)):
        s.add(lord(x, 832, i, s=1.02).walk(0, s.D, x=x + 560, pace=.5))
    herald = s.add(soldier(960, 834, 0, s=1.04))
    herald.front.hand.add(spear(240))
    aim(herald.front, herald.front.hand.kids[-1], .01, 0, .01)
    herald.walk(0, s.D, x=1520, pace=.5)
    s.cam((0, -160, 50, 1.14), (s.D, 160, 60, 1.22))

    # the water heals him, and he grows proud
    s = f.shot(3, 1)
    a = s.at(1)
    back, water_ = spring_place("day")
    s.add(*back, Litter(1420, 700, .56))
    old = s.add(king_(620, 730, s=1.14))
    down = later(king_(760, 752, s=1.14, seated=True, front=(70, -60), back=(54, -60)), 1.1, .2)
    up = later(king_(760, 744, s=1.14), a - .2, .25)
    old.walk(0, 1, x=750, y=744, pace=.45)
    old.hide(1.15, .2)
    down.lean(1.4, 24, .6).lean(2.7, 0, .5)
    down.front.hold(1.5, 78, -14, .6).hold(2.6, 44, -200, .6).hold(4, 32, -148, .6)
    down.back.hold(1.5, 60, -16, .6).hold(2.6, 20, -200, .6).hold(4, 14, -142, .6)
    down.head.to(3.9, .5, r=-9).shut(4, a - .4)
    down.hide(a - .05, .2)
    s.add(down, up)
    s.add(Node(None, 770, 556, o=0, dust=dict(n=26, box=[-18, 0, 26, 4], vy=130, sway=8, life=.9, size=[3, 6], colors=["#5f9fdc", "#a9d2f2"])).to(3, .1, o=1).to(4.1, .3, o=0))
    for i, x in enumerate((330, 460)):
        p = s.add(lord(x, 726 + i * 8, i, s=.98))
        p.front.hold(a - 1 + i * .2, 46, -196, .5)
        p.head.to(a + 1.6 + i * .3, .5, r=9)
    up.front.hold(a + .1, 48, -92, .5, bend=1).hold(a + 1.8, 90, -190, .5).hold(a + 4, 40, -200, .5)
    up.back.hold(a + .1, -40, -88, .5)
    up.lean(a + .2, -7, .5)
    up.head.to(a + .2, .5, r=-8)
    up.turn(a + 1.7, -1)
    up.talk((a + 1.2, s.D - .5))
    s.add(water_, rings(840, 800, 1.7))
    s.cam((0, -90, 80, 1.28), (a, -40, 90, 1.4), (s.D, -110, 70, 1.4))

    # a white horse out of the water
    s = f.shot(4, 0, 2)
    a = s.at(1)
    back, water_ = spring_place()
    s.add(*back)
    old = s.add(king_(300, 740, s=1.08))
    old.lean(1.6, -10, .3).lean(a + .6, 0, .4)
    old.front.hold(1.6, 60, -186, .3).hold(a + .4, 100, -160, .5)
    old.talk((a + .3, a + 1.8))
    foal = s.add(Water(760, 1090, s=.86))
    foal.to(.9, 1.7, OUT, y=742)
    foal.rear(2.7, -22, .4, .5)
    riders = []
    for i in range(5):
        r = s.add(knight(-330 - i * 170, 700 + (i % 2) * 34, i, s=.6))
        r.front.hand.add(Node(LASSO, 0, 0, s=.9, size=1).swing("sx", .3, .5, i * .2))
        r.front.hold(0, 60, -236, .01).shake(0, s.D, 22, .5)
        riders.append(r)
    foal.gallop(a - .2, 1.8, x=1720, y=700)
    for i, r in enumerate(riders):
        r.gallop(a - .4 + i * .12, 2.4, x=1500 - i * 120)
    foal.to(a + 1.7, .1, sx=-1)
    foal.gallop(a + 2, s.D - a - 1.9, x=430, y=715, period=.46)
    for i, r in enumerate(riders):
        r.to(a + 2.6 + i * .08, .25, sx=-1)
        r.gallop(a + 2.9 + i * .1, max(.8, s.D - a - 2.8), x=960 + i * 110, period=.56)
    s.add(water_, splash(760, 770, .8, 1.8), rings(760, 806, 1))
    s.cam((0, -40, 90, 1.22), (a, 20, 70, 1.2), (s.D, 20, 60, 1.16))

    # it stands quite still
    s = f.shot(4, 2, 4)
    a = s.at(1)
    s.add(*back)
    foal = s.add(Water(900, 744, s=.92))
    foal.hold.swing("y", 2, 2.4)
    herd = s.add(Person(1340, 716, "#8a5a3c", YELLOW, "cap", "#241914", s=1.02, flip=-1, hatc=RED, front=(56, -120)))
    herd.front.hand.add(Node(LASSO, 0, 18, s=.8, size=1.1))
    herd.lean(1.5, -8, .4)
    for i, x in enumerate((180, 300)):
        p = s.add(lord(x, 720 + i * 8, i, s=.98))
        p.front.hold(1 + i * .4, 26, (-196, -146)[i], .5)
    old = s.add(king_(440, 756, s=1.2, front=(70, -130), back=(56, -110)))
    load = Node(saddle(), 74, -132, s=.86, size=1.1)
    old.hold.kids.insert(-1, load)
    old.walk(.2, 2, x=800, pace=.5)
    old.front.hold(a - .3, 96, -196, .6).hold(a + 1, 88, -140, .5)
    old.back.hold(a - .3, 70, -190, .6)
    load.to(a - .3, .6, x=100, y=-190).to(a + .35, .1, o=0)
    foal.saddle.to(a + .3, .12, o=1)
    foal.bridle.to(2.4, .3, o=1)
    old.front.shake(a + 1.2, s.D, 9, .5)
    s.add(water_)
    s.cam((0, -60, 80, 1.24), (s.D, 20, 100, 1.5))

    # both hooves
    s = f.shot(4, 4)
    a = s.at(1)
    s.add(*back)
    foal = s.add(Water(900, 744, s=.92))
    foal.saddle.at["o"] = foal.bridle.at["o"] = 1
    for i, x in enumerate((180, 300)):
        p = s.add(lord(x, 716 + i * 8, i, s=.98))
        p.lean(a - 1.2, -9, .3)
        p.front.hold(a - 1.2, 60, -190, .3).hold(a + 1.6, 22, -176, .5)
        p.head.to(a + 1.6, .5, r=14)
    old = s.add(king_(830, 760, s=1.2, flip=-1))
    old.walk(.2, 1.4, x=560, pace=.45)
    old.turn(1.7, 1)
    old.front.hold(1.9, 88, -150, .5).shake(2.4, a - 1.6, 8, .4)
    hit = a - 1.35
    foal.kick(hit)
    s.add(flash(hit + .12, .75, "#fff3d6", .6))
    old.hide(hit + .12, .08)
    cr_ = later(Node(crown(0, 0, 1.6), 600, 470, size=2), hit + .12, .05)
    s.add(cr_.to(hit + .2, .7, IN, x=560, y=722, r=-24).to(hit + .92, .2, y=700).to(hit + 1.13, .2, y=722))
    shroud = later(Node(cloth(cr([(-170, 0), (-150, -44), (-90, -62), (0, -48), (100, -40), (170, -16), (180, 0)], True), "#8a2433", GOLD, 20), 380, 736, size=1.3), hit + .5, .5)
    s.add(shroud)
    s.wash("#140c22", (0, 0), (hit + .1, 0), (hit + .25, .8), (hit + .5, .8), (hit + 1.4, .15), (s.D, .3))
    foal.to(a + .1, .25, sx=-1)
    s.nodes.remove(foal)
    s.add(foal)
    foal.gallop(a + .3, 1.2, x=1130, y=790, period=.46)
    foal.to(a + 1.5, 1.1, IN, y=1130)
    s.add(water_, splash(1130, 800, a + 1.5, 1), rings(1130, 818, a + 2))
    s.cam((0, -80, 80, 1.28), (hit, -100, 80, 1.3), (a + .6, 60, 80, 1.2), (s.D, -70, 90, 1.34))

    # the crown goes to another
    s = f.shot(5, 0, 2)
    a = s.at(1)
    s.add(*hall(560, a="#2f7a56", b="#c98f28"), rug(), seat(860, 746, "#5a2a52", s=1.22))
    men = [s.add(lord(x, 806 + (i % 2) * 20, i, flip=1 if x < 800 else -1)) for i, x in enumerate((230, 370, 1240, 1380))]
    for i, p in enumerate(men):
        p.front.hold(.3 + i * .15, 80, -190, .3).shake(.7 + i * .1, a - .4, 20, .35).hold(a + i * .1, 30, -110, .5)
        p.head.swing("r", 7, .8, i * .25, .3, a - .4)
        p.talk((.3 + i * .3, 1.4 + i * .3))
        p.lean(s.D - 1.3 + i * .06, 15, .5)
    old = s.add(khosrow(860, 700, seated=True, front=(52, -76), back=(-50, -70)))
    new = later(khosrow(860, 700, "crown", seated=True, front=(52, -76), back=(-50, -70)), s.D - 1.7, .12)
    s.add(new)
    old.hide(s.D - 1.68, .12)
    lead = s.add(lord(560, 822, 3, s=1.1))
    gold = Node(crown(0, 0, 1.6), 0, -6, size=1.8)
    lead.front.hand.add(gold)
    lead.front.hold(.1, 60, -130, .1)
    aim(lead.front, gold, .1, 0, .1)
    lead.walk(a - .2, .9, x=730, pace=.4)
    lead.front.hold(a + .7, 116, -230, .6)
    aim(lead.front, gold, a + .7, 0, .6)
    gold.to(s.D - 1.7, .1, o=0)
    lead.front.hold(s.D - 1.4, 34, -110, .5)
    s.cam((0, 0, 50, 1.14), (s.D, 20, 70, 1.38))

    # with falcons and cheetahs
    s = f.shot(5, 2)
    s.add(sky("dawn"), sun(1150, 230, 1.2), drift(160, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 430, .35, 21), meadow(620, *SAND, step=120))
    m = 3.4
    for i in range(6):
        r = s.add(arab(-330 - i * 210, 716 + (i % 3) * 14, i, s=.5))
        r.front.hand.add(extra(more.banner(0, 0, 260, COATS[i % 4][0]), 0, 60) if i % 3 == 0 else spear(230))
        r.front.hold(0, 66, -190, .01)
        r.step(m - 1.6, s.D - m + 1.6, x=1330 - i * 210, period=.9)
    s.add(dustcloud(500, 730, 1500, n=40, o=0).to(m, 1, o=1))
    mourn = s.add(prince(560, 828, s=1.2, front=(22, -176), back=(-10, -120)))
    friend = s.add(monzer(400, 826))
    mourn.head.to(0, .1, r=15).to(m - 1.2, .4, r=0)
    mourn.hold.swing("r", 1.8, 1.7, 0, 0, m - 1.2)
    friend.front.hold(.4, 78, -150, .5)
    mourn.front.hold(m - 1.2, 40, -110, .4)
    for p in (mourn, friend):
        p.hide(m - .3, .4)
    lead = s.add(later(white_horse(560, 846, rider=True, hat="diadem", s=.84), m - .3, .4))
    lead.step(m, s.D - m, x=1160, period=1)
    bird = Node(falcon(), 0, -14, s=1.2, size=1.8)
    lead.front.hand.add(bird)
    lead.front.hold(0, 92, -170, .01)
    aim(lead.front, bird, .01, 0, .01)
    old = s.add(later(Horse(250, 834, .8, 1, "#c98f5a", "#2f7a56", "#5a3620", robe="#f3efe2", trousers="#2f7a56", hat="turban", beard="#8d8478", hatc=TEAL, skin="#dcaa80", motif="#c98f28"), m - .3, .4))
    old.step(m, s.D - m, x=800, period=1.05)
    for i, x in enumerate((760, 60)):
        c = s.add(later(panther(x, 848, 1.02), m - .3, .4))
        c.walk(m, s.D - m, x=x + 640, pace=.7)
    s.cam((0, -230, 70, 1.36), (m - .6, -220, 70, 1.36), (m + .6, -60, 50, 1.14), (s.D, 130, 50, 1.16))
    return f
