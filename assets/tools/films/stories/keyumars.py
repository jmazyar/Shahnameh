"""Keyumars, the first king."""
from cast import *
from sets import *
from stage import Film
from alexander_wonders import ox
from bahram_crown import Lion
from bahram_dragon import axe, hidden
from esfandiar_labours import lioness, wolf
from khosrow_snow import angel
from mani import Bird
from shirin import panther, tears
from zahhak import devil

SPOTS = "#6b3a1c"


def king_(x, y, **k):
    """Keyumars, in leopard skins."""
    return Person(x, y, "#e9c98a", "#f3e3b8", k.pop("hat", "crown"), "#4a3626", **{"motif": SPOTS, "skin": more.SK2, "s": 1.16, **k})


def siyamak(x, y, **k):
    """His son. arm(t) puts the leopard skin on him."""
    p = Person(x, y, "#f3e3b8", None, "diadem", None, **{"motif": SPOTS, "skin": more.SK2, "s": 1.1, "front": (34, -108), "back": (-28, -102), **k})
    skin, head = hidden(Node(pelt(), size=1.4)), hidden(Node(leopard(2, -46, 1.12), size=1.5))
    p.hold.kids.insert(2, skin)
    p.head.add(head)
    p.arm = lambda t: (skin.show(t, .3), head.show(t, .3))
    return p


def young_hushang(x, y, **k):
    """Hushang, the grandson, still young."""
    return Person(x, y, "#f3e3b8", "#c98f28", "diadem", None, **{"motif": SPOTS, "s": 1.1, "front": (34, -108), "back": (-28, -102), **k})


def folk(x, y, n=0, blue=False, **k):
    """People in leopard skins, or in the turquoise of mourning."""
    hat, beard, hatc = (("cap", "#241914", "#a8743f"), ("veil", None, "#f3e3b8"), ("none", None, ""), ("veil", None, "#d9b27a"), ("cap", "#f7f3ea", "#8a5a3c"))[n % 5]
    robe = ("#e9c98a", "#f3e3b8", "#d9b27a")[n % 3]
    if blue:
        robe, hatc = ("#38a3a5", "#2f9096", "#4fb3b0")[n % 3], "#2a7f86" if hat == "cap" else "#bfe6e2"
    return Person(x, y, robe, None, hat, beard, hat == "veil", **{"hatc": hatc, "motif": "#e6f5f0" if blue else SPOTS, "skin": more.SK2, "s": 1, "step": 15, "front": (28, -108), "back": (-24, -104), **k})


def pelt():
    """A leopard skin around the shoulders."""
    d = cr([(-38, -168), (-20, -186), (0, -178), (22, -186), (38, -168), (32, -120), (44, -74), (26, -84), (14, -46), (0, -72), (-16, -48), (-26, -86), (-44, -72), (-32, -120)], True)
    return P(d, "#e8b04a", INK, 1.7) + clip(d, "".join(C(X + (Y // 17 % 2) * 9, Y, 4.4, "none", "#4a2a14", 2.6) for Y in range(-180, -44, 17) for X in range(-46, 50, 18)))


def sorush(x, y, **k):
    """The angel Sorush, in a leopard skin. .figure is the person."""
    a = angel(x, y, **k)
    old = a.figure
    a.figure = Person(0, 0, "#fbf0dc", "#f0c25a", "diadem", s=1, motif=SPOTS, front=(40, -112), back=(-28, -104))
    a.figure.hold.kids = [*old.hold.kids[:2], *a.figure.hold.kids]
    a.figure.hold.kids.insert(4, Node(pelt(), size=1.3))
    a.kids = [*a.kids[:-1], a.figure]
    return a


def black_div(x, y, s=.9, flip=1, **k):
    return Div(x, y, s, flip, "#4a4460", "#15121f", "#1b1822", "#262033", "#7d1f14", club=False, **k)


def tiger_(x, y, s=1, flip=1, **k):
    o = lioness().replace("#e6b765", "#ea9a35")
    o += "".join(P(rib([(X, -114), (X + 6, -94), (X - 3, -72)], [4, 6, 0]), "#3b1d10", "none", 0) for X in range(-104, 62, 23))
    o += "".join(P(rib([(X, Y), (X + 3, Y + 8), (X, Y + 17)], [3, 4, 0]), "#3b1d10", "none", 0) for X, Y in ((90, -180), (102, -181), (113, -180), (70, -150), (72, -132)))
    return Beast(o, x, y, s, flip, **k)


def fairy(x, y, n=0, **k):
    """A winged fairy."""
    p = lady(x, y, n, **{"s": .62, "hat": "diadem", "front": (60, -130), **k})
    for q in (-1, 1):
        p.hold.kids.insert(0, Node(P(cr([(0, 0), (54, -80), (120, -96), (104, -40), (60, 6)], True), ("#f3a9c0", "#8fd0c8", "#f0d078")[n % 3], INK, 1.4) + P(cr([(8, -4), (56, -56), (100, -76)]), "none", "#ffffff", 3), 8 * q, -156, sx=q, size=.9).swing("r", 14, .8, n * .3))
    return p.swing("y", 9, 1.9, n * .3)


class Tame(Node):
    """A beast that comes, bows and lies down. cut: where its legs begin; paws: how they are folded."""

    def __init__(self, art, x, y, s, flip, cut, c, paws):
        super().__init__(None, x, y, s=s, sx=flip)
        low = "M-300 -400H300V%dH-300Z" % cut
        big = 1.2 * s
        self.up = Node(art, size=big)
        self.down = Node(G(clip(low, art) + "".join(P(rib(p, w), c, INK, 1.5) for p, w in paws), f"translate(0 {-cut - 6})"), o=0, size=big).swing("sy", .012, 2.7, x * .01 % 1)
        self.add(self.up, self.down)

    def come(self, t, dur, x):
        self.to(t, dur, LINEAR, x=x)
        self.up.swing("y", -6, .45, 0, t, t + dur).swing("r", 1.8, .9, 0, t, t + dur)
        self.up.to(t + dur + .1, .5, r=11).to(t + dur + 1.1, .4, r=0)
        self.up.to(t + dur + 1.5, .3, sy=.7).to(t + dur + 1.75, .15, o=0)
        self.down.to(t + dur + 1.65, .15, o=1)
        return self


LION = (-50, "#e0a445", (([(-112, -68), (-72, -46), (-30, -50)], [30, 17, 11]), ([(54, -62), (90, -46), (134, -52)], [22, 14, 11])))
GOAT = (-30, None, (([(-34, -38), (-18, -28), (2, -31)], [10, 6, 4]), ([(24, -38), (42, -28), (62, -31)], [9, 6, 4])))
PANTHER = (-40, "#e6b45a", (([(-66, -52), (-40, -36), (-10, -40)], [14, 9, 7]), ([(46, -52), (72, -36), (102, -40)], [13, 9, 7])))


def tame(kind, x, y, s=1, flip=1, c="#fbf6ea"):
    art, (cut, col, paws) = {"lion": lambda: (more.lion(0, 0), LION), "goat": lambda: (more.goat(0, 0, 1, 1, c), GOAT), "panther": lambda: (panther(0, 0).hold.art, PANTHER)}[kind]()
    return Tame(art, x, y, s, flip, cut, col or c, paws)


def heights(kind="gold", pals=None, depth=.5):
    """The mountain of the first king."""
    return [sky(kind), ridge([(-240, 560), (160, 430), (520, 270), (800, 200), (1080, 280), (1440, 420), (1860, 560)], depth, 520, 122, pals, 6)]


def rock_seat(x=800, y=800, s=1):
    """A rock for a throne; whoever sits on it is at y - 152 * s."""
    return Node(lump(-140, 6, 170, 130, ROCK[2]) + lump(142, 8, 180, 120, ROCK[0]) + lump(0, 0, 330, 170, ROCK[3]), x, y, s=s, size=1.2 * s)


def cry(x, y, t, flip=1, s=1):
    """The sound of a roar."""
    return Node("".join(P(f"M{q * 26} {-20 - q * 12}Q{q * 26 + 24 + q * 6} 0 {q * 26} {20 + q * 12}", "none", "#fff0b0", 6) for q in range(3)), x, y, s=s, sx=flip, o=0, size=1.2).to(t, .1, o=.95).to(t + .7, .3, o=0)


def smoke_(x, y, t, stay=1.5, w=120):
    return Node(None, x, y, o=0, dust=dict(n=60, box=[-w, -240, w, 20], vy=-70, sway=40, life=1.3, size=[12, 38], colors=["#1b1822bb", "#4a4460aa", "#2a223399"])).to(t, .15, o=1).to(t + stay, .8, o=0)


def stone_axe():
    """An axe with a blade of stone; there is no iron yet."""
    a = axe()
    a.at["s"] = .8
    a.art = a.art.replace("#c9d3de", "#a9a59c").replace('"#fff"', '"#d9d4c8"')
    return a


def club():
    return Node(P(rib([(0, 30), (1, -40), (0, -110)], [6, 9, 15], 12), "#8a5a3c", INK, 1.7), r=165, size=1.2)


def film():
    f = Film("keyumars", "#5a3a1c")

    # the first crown
    s = f.shot(0, 0, 2)
    s.add(*heights("dawn"), drift(150, 1, 250, 10), meadow(650, flowers=False))
    a = s.at(1)
    s.add(Node(field(L + 20, 690, L + WIDE, 1000, 60, .95), depth=.85, size=.75, o=.12).to(a - .3, 1.6, o=1))
    for i, (x, y, h) in enumerate(((190, 730, 330), (1420, 740, 360), (420, 700, 230))):
        s.add(Node(blossom(0, 0, h, seed=9 + i), x, y, s=.3, depth=.85, size=1).to(a - .4 + i * .3, 1.7, OUT, s=1))
    for i, x in enumerate((330, 440, 1130, 1250, 1370)):
        p = s.add(folk(x, 806 + (i % 2) * 22, i, flip=1 if x < 800 else -1))
        p.lean(a - .9 + i * .1, 16, .5).lean(a + .9 + i * .1, 0, .5)
    bare_, ruler = s.add(king_(800, 830, hat="none")), hidden(king_(800, 830))
    old = s.add(folk(300, 836, 4, s=1.06))
    old.walk(0, 1.8, x=640)
    gold = Node(crown(0, 0, 1.3), 24, -128, size=1.7)
    old.add(gold)
    old.front.at.update(r=0)
    old.front.hold(0, 40, -118, .1).hold(1.9, 70, -210, .8)
    old.back.hold(0, 10, -116, .1).hold(1.9, 60, -200, .8)
    gold.to(1.9, .8, x=72, y=-228).to(2.8, .1, o=0)
    s.add(Node(crown(0, 0, 1.38), 716, 594, o=0, size=1.6).to(2.75, .05, o=1).to(2.8, .7, x=803, y=547).to(3.6, .1, o=0))
    ruler.show(3.5, .1)
    bare_.hide(3.62, .05)
    s.add(ruler, Node(None, 803, 540, o=0, glow=[210, "#fff0b0bb"]).to(3.4, .4, o=1).to(4.8, 1, o=.3))
    old.front.hold(3.6, 34, -108, .6)
    old.back.hold(3.6, -20, -104, .6)
    ruler.front.hold(a, 92, -180, .7)
    ruler.back.hold(a, -88, -180, .7)
    for i in range(3):
        b = s.add(Bird(-120 - i * 130, 330 + i * 50, 1.1))
        b.fly(0, s.D)
        b.to(a - .5 + i * .2, 4.6, LINEAR, x=1750)
    s.add(petals(o=0).to(a, 1, o=1))
    s.cam((0, 0, 76, 1.34), (a - .4, 0, 66, 1.3), (s.D, 0, 20, 1.08))

    # beasts at the throne
    s = f.shot(0, 2)
    a = s.at(1)
    s.add(*heights(), sun(300, 170), drift(160, 1, 1000, 9), meadow(640), trees(("cypress", 150, 740, 330), ("blossom", 1450, 750, 360)))
    s.add(rock_seat(800, 786, 1.05))
    ruler = s.add(king_(800, 628, seated=True, front=(66, -76), back=(-58, -66)))
    for i, x in enumerate((400, 520, 1090, 1210)):
        p = s.add(folk(x, 772 + (i % 2) * 14, i + 1, flip=1 if x < 800 else -1))
        p.front.hold(.5 + i * .3, 60, -146, .5).hold(1.8 + i * .2, 28, -108, .5)
        p.lean(a - .4, 8, .5)
    big = s.add(elephant(1900, 806, .66, -1, "#c98f28"))
    big.walk(a - 1, 2.4, x=1330)
    big.hold.to(a + 1.6, .6, r=8).to(a + 2.8, .6, r=0)
    for kind, x0, x, y, z, fl, t, c in (("goat", -200, 590, 802, 1.05, 1, -1, "#c98a4a"), ("panther", 1900, 1060, 826, 1.2, -1, -.4, None), ("lion", -260, 330, 838, .98, 1, -.6, None), ("goat", -120, 700, 836, 1.1, 1, -.2, "#fbf6ea"), ("goat", 1800, 890, 842, 1.1, -1, -.8, "#a8743f")):
        s.add(tame(kind, x0, y, z, fl, c or "#fbf6ea")).come(max(.1, a + t), 2.1, x)
    ruler.front.hold(a + 1.2, 96, -118, .8)
    ruler.back.hold(a + 1.2, -92, -118, .8)
    ruler.head.to(a + 1.2, .6, r=8)
    for i in range(2):
        b = s.add(Bird(1750 + i * 160, 260 + i * 50, 1, -1))
        b.fly(0, s.D)
        b.to(1 + i * .3, 5, LINEAR, x=-200)
    s.cam((0, 0, 81, 1.36), (a, 0, 37, 1.2), (s.D, 0, 40, 1.12))

    # father and son
    s = f.shot(1, 0, 1)
    s.add(sky("dusk"), sun(1180, 230), far_hills([ROCK[1], ROCK[3], ROCK[0]], 470, .35, 14), meadow(650, "#d9d8a0", "#a3b27c"), trees(("blossom", 330, 770, 470), ("cypress", 1330, 760, 360)))
    ruler, son = s.add(king_(420, 830, s=1.24)), s.add(siyamak(620, 836, s=1.18))
    ruler.walk(0, 1.7, x=680)
    son.walk(0, 1.8, x=880)
    son.turn(1.9, -1)
    ruler.front.hold(2, 118, -160, .7)
    son.front.hold(2.5, 88, -124, .6)
    ruler.talk((2.2, 4))
    s.add(thought(780, 330, portrait("diadem", None, s=1.1).to(4.6, 1.6, o=.08), t=3, s=.86))
    ruler.back.hold(4.3, 16, -146, .7)
    ruler.head.to(4.2, .6, r=10)
    tears(ruler, 3.8, s.D)
    son.lean(4.6, 9, .6)
    son.front.hold(4.4, 96, -150, .6)
    s.cam((0, -60, 40, 1.2), (s.D, -10, 116, 1.52))

    # Ahriman and the Black Div
    s = f.shot(1, 1)
    a, b = s.at(1), s.at(2)
    s.add(*cave(), Node(None, 1080, 560, glow=[420, "#c4382f55"]).swing("s", .06, 1.7))
    dark = [("#5d5580", "#3a3358", "#1b1730"), ("#6a4a6a", "#432c46", "#1f1322")]
    s.add(Node(lump(-110, 6, 190, 260, dark[0]) + lump(110, 6, 190, 270, dark[1]) + lump(0, 10, 330, 150, dark[0]), 1080, 800, size=1.2))
    host = [s.add(hidden(black_div(x, y, .5, fl))) for x, y, fl in ((560, 752, 1), (740, 742, 1), (380, 760, 1), (1330, 756, -1), (1470, 764, -1), (210, 764, 1))]
    lord = s.add(devil(1080, 664, hat="crown", s=1.18, flip=-1, seated=True, front=(56, -74), back=(-54, -70)))
    s.add(thought(700, 400, portrait("crown", "#4a3626", s=1.1), t=.5, s=.95, light="#f0c25a77").to(a - .4, .8, o=0))
    lord.head.to(.6, .5, r=-6)
    lord.front.hold(1.2, 78, -176, .5).shake(1.7, a, 13, .4)
    lord.talk((1.4, a - .3), (b, s.D - .6))
    beast = s.add(black_div(-220, 836, .84))
    pack = [s.add(wolf(-420 - i * 190, 838, .8, 1, "#4d4a5e")) for i in range(2)]
    beast.stamp(a - .6, a + 1.5)
    beast.to(a - .6, 2.1, LINEAR, x=640)
    for i, w in enumerate(pack):
        w.walk(a - .4, 2.2, x=390 - i * 200)
    beast.pose(a + 1.6, (-150, 30), (150, -30), .5).pose(b, (-70, -20), (30, -30), .6)
    beast.head.swing("y", 6, .32, 0, a + 1.7, b)
    s.add(cry(740, 500, a + 1.9, s=1.3), cry(750, 500, a + 2.9, s=1.3))
    for i, d in enumerate(host):
        d.show(b - .4 + i * .3, .5)
        d.pose(b + 1 + (i % 2) * .3, (-150, 30), (150, -30), .5)
        d.hold.swing("y", -10, .6, i * .2, b + 1.4, s.D)
    lord.front.hold(b, 104, -150, .4)
    lord.back.hold(b + .8, -70, -196, .5)
    s.cam((0, 170, 100, 1.44), (a - .6, 120, 81, 1.36), (a + 1.6, -20, 49, 1.24), (s.D, 0, 30, 1.1))

    # Sorush brings the news
    s = f.shot(2, 0, 3)
    a, b = s.at(1), s.at(2)
    s.add(sky("night"), twinkle(), moonlight(260, 180), far_hills(more.NIGHT, 440, .35, 24), meadow(650, "#7fa58c", "#4f7d6c"), trees(("cypress", 170, 750, 340), ("blossom", 1450, 760, 380)))
    son = s.add(siyamak(560, 834, s=1.16))
    light = s.add(sorush(1020, 60))
    light.figure.at["sx"] = -1
    light.to(0, 1.6, OUT, y=770)
    son.head.to(.4, .5, r=-12)
    son.head.to(1.8, .5, r=0)
    son.lean(1.7, 12, .4).lean(2.5, 0, .4)
    light.figure.talk((1.8, a - .2))
    light.figure.front.hold(1.8, 96, -170, .5)
    foe = black_div(0, 116, .42)
    s.add(thought(780, 300, foe, t=2.2, s=.85, light="#c4382f77").to(a + 1, .7, o=0))
    son.front.hold(a, 58, -226, .35).shake(a + .4, b, 12, .3)
    son.talk((a, a + 1.4))
    light.to(a + 1, 1.8, IN, y=-160)
    man = s.add(folk(-140, 836, 0, s=1.08))
    fold = Node(G(pelt(), "translate(0 116) scale(.8)"), 0, 6, size=1.3)
    man.front.hand.add(fold)
    man.front.hold(0, 62, -130, .1)
    fold.at["r"] = -(man.front.now("r") + man.front.lower.now("r"))
    man.walk(b - 1.7, 1.7, x=400)
    fold.to(b + .35, .1, o=0)
    son.turn(b - .3, -1)
    son.front.hold(b, 70, -140, .3).hold(b + .5, 20, -168, .4).hold(b + 1.2, 34, -108, .4)
    son.arm(b + .35)
    son.turn(b + 1.7, 1)
    son.walk(b + 1.9, s.D - b - 1.9, x=1180, pace=.4)
    son.back.hand.add(hidden(stone_axe()).show(b + 1.5, .2))
    son.back.hold(b + 1.5, 20, -140, .4)
    man.walk(b + 2.1, s.D - b - 2.1, x=850, pace=.4)
    crew = [s.add(folk(-160 - i * 110, 822 + (i % 2) * 20, (0, 2, 4)[i])) for i in range(3)]
    for i, p in enumerate(crew):
        p.walk(b, s.D - b, x=700 - i * 120, pace=.4)
        p.front.hand.add(club())
        p.front.hold(.1, 40, -150, .1)
    s.cam((0, 0, 20, 1.12), (a, -20, 49, 1.24), (b + 1, -150, 76, 1.34), (s.D, 100, 40, 1.2))

    # the fight
    s = f.shot(2, 3)
    a = s.at(1)
    s.add(sky("storm"), drift(150, 1.2, 200, 24, c="#8f98b0", c2="#4d5773"), drift(220, 1, 1000, 20, -1, c="#8f98b0", c2="#4d5773"), far_hills([ROCK[0], ROCK[2]], 440, .35, 34), meadow(650, "#b9b98a", "#8a8f68"))
    for i, x in enumerate((1280, 1400, 1520)):
        d = s.add(black_div(x, 770 + (i % 2) * 14, .48, -1))
        d.pose(.3 + i * .3, (-150, 30), (150, -30), .5)
        d.hold.swing("y", -9, .6, i * .3, .8, a + 2)
    for i, x in enumerate((90, 190, 290)):
        p = s.add(folk(x, 770 + (i % 2) * 20, (0, 2, 4)[i]))
        p.front.hand.add(club())
        p.front.hold(.3 + i * .2, 40, -226, .4).hold(a + 1.2 + i * .1, 20, -140, .4)
        p.lean(a + 1.4, 10, .6)
    beast = s.add(black_div(1160, 836, .86, -1))
    son = siyamak(420, 836, s=1.16)
    son.arm(.01)
    s.add(son)
    son.walk(0, .8, x=700, pace=.3)
    beast.stamp(0, .9)
    beast.to(0, .9, LINEAR, x=890)
    beast.pose(.7, (-66, -30), (-60, -44), .4)
    son.front.hold(.8, 94, -170, .3)
    son.back.hold(.8, 72, -150, .3)
    son.hold.swing("x", 13, .9, 0, 1.1, a)
    son.hold.swing("r", 6, .9, .2, 1.1, a)
    beast.hold.swing("x", -13, .9, 0, 1.1, a)
    beast.hold.swing("r", 4, 1.3, .2, 1.1, a)
    s.add(dustcloud(760, 836, 380))
    son.to(a, .5, y=640, r=-24)
    beast.pose(a, (-128, -20), (-120, -30), .5).pose(a + .8, (-40, -40), (-30, -50), .25, IN).pose(a + 1.8, (-16, -14), (12, -20), .6)
    son.to(a + .8, .4, IN, x=750, y=806, r=-90)
    son.front.hold(a + .8, 60, -90, .4)
    son.head.shut(a + 1.3)
    s.add(Node(None, 600, 830, o=0, dust=dict(n=40, box=[-160, -20, 160, 14], vy=-90, sway=40, life=1, size=[6, 20], colors=["#c9b98caa", "#8a8f6888"])).to(a + 1.15, .1, o=1).to(a + 2, .8, o=0))
    s.wash("#0b0f24", (0, 0), (a + 1.4, 0), (s.D - .4, .82))
    s.add(Node(G(crown(0, 0, 1.25), ""), 420, 760, o=0, r=-20, size=1.6, kids=[Node(None, 0, -10, glow=[90, "#fff0b066"])]).to(a + 1.2, .1, o=1).to(a + 1.2, .6, OUT, x=380, y=846, r=-74))
    s.cam((0, 0, 40, 1.14), (a, 0, 50, 1.24), (s.D, -170, 91, 1.4))

    # the king weeps
    s = f.shot(3, 0, 2)
    a = s.at(1)
    s.add(*heights("storm", [ROCK[2], ROCK[0], more.NIGHT[1]]), meadow(650, "#c3cfb4", "#8fa88f", flowers=False))
    s.add(Node(lump(-170, 0, 220, 330, ROCK[2]) + lump(170, 0, 220, 340, ROCK[0]) + lump(0, -60, 420, 380, ROCK[2]) + P(archp(-92, 0, 184, 280), "#2a2140", "#8a5a3c", 7), 1180, 740, size=1), rock_seat(840, 800, .92))
    ruler = s.add(king_(840, 662, seated=True, flip=-1, front=(56, -74), back=(-54, -70)))
    man = s.add(folk(520, 836, 0, s=1.08, front=(66, -124)))
    man.front.hand.add(Node(G(pelt(), "translate(0 116) scale(.8)"), 0, 6, r=-(man.front.at["r"] + man.front.lower.at["r"]), size=1.3).to(1.7, .2, o=0))
    man.head.at["r"] = 12
    ruler.front.hold(.1, 20, -132, .4)
    down = s.add(hidden(king_(840, 700, flip=-1, front=(20, -140))))
    ruler.hide(.7, .15)
    down.show(.65, .15)
    down.walk(.8, .8, x=670, y=836, pace=.3)
    down.front.hold(1.5, 74, -128, .3)
    kneel = s.add(hidden(king_(670, 838, flip=-1, seated=True, front=(20, -126), back=(30, -112))))
    kneel.hold.add(hidden(Node(G(pelt(), "translate(0 116) scale(.8)"), 34, -52, r=74, s=.8, size=1.4)).show(2, .2))
    down.hide(2.3, .15)
    kneel.show(2.25, .15)
    kneel.head.to(2.4, .6, r=15)
    kneel.hold.swing("r", 2.4, 1.3, 0, 2.6, s.D)
    tears(kneel, 2.4, s.D)
    man.walk(a - .4, 1.2, x=360)
    man.turn(a + .9, 1)
    blue = [s.add(folk(x0, y, i, True)) for i, (x0, y) in enumerate(((-120, 826), (-220, 800), (-320, 834), (1720, 834), (1820, 806), (1920, 836), (1620, 806)))]
    for i, (p, x) in enumerate(zip(blue, (480, 270, 170, 960, 1090, 1230, 1370))):
        if x > 800:
            p.at["sx"] = -1
        p.walk(a - .6 + i * .08, 2.4, x=x)
        p.front.hold(a + 1.9 + i * .1, 16, -146, .5)
        p.head.to(a + 1.9 + i * .1, .5, r=11)
        p.hold.swing("r", 1.8, 1.5, i * .2, a + 2.4, s.D)
        tears(p, a + 2, s.D)
    man.hide(a + 1.2, .6)
    s.cam((0, -100, 81, 1.36), (a, -80, 76, 1.34), (s.D, 0, 30, 1.12))

    # a year of mourning
    s = f.shot(3, 2, 4)
    a = s.at(1)
    s.add(*heights("dusk", [ROCK[1], ROCK[0], ROCK[3]]))
    s.add(meadow(640, "#cfcf9c", "#a3ab78"))
    snowy = [hidden(ridge([(-240, 560), (160, 430), (520, 270), (800, 200), (1080, 280), (1440, 420), (1860, 560)], .5, 520, 122, more.SNOW, 6)), hidden(meadow(640, "#ffffff", "#d5e2ef", flowers=False))]
    for n in snowy:
        s.add(n.show(a - .5, .9))
    s.add(rock_seat(800, 786, 1))
    ruler = s.add(king_(800, 634, seated=True, front=(18, -136), back=(-40, -66)))
    ruler.head.at["r"] = 14
    tears(ruler, 0, s.D)
    herd = [Lion(-160, 836, .92), panther(-330, 800, 1.2), Beast(more.goat(0, 0, 1, 1, "#c98a4a"), -60, 800, 1.1), Beast(more.goat(0, 0), 1700, 838, 1.15, -1), wolf(1830, 812, .8, -1), ox(2000, 838, .8, -1)]
    for i, (p, x) in enumerate(zip(herd, (420, 230, 560, 1010, 1180, 1390))):
        s.add(p).walk(0, 2.3 + i * .1, x=x)
        p.hold.to(2.5 + i * .1, .6, r=9)
    for i in range(4):
        b = s.add(Bird(-140 - i * 90 if i % 2 else 1700 + i * 90, 240 + i * 60, 1.05, 1 if i % 2 else -1))
        b.fly(0, 2.4 + i * .1)
        b.to(0, 2.4 + i * .1, OUT, x=(1130, 440, 1010, 640)[i], y=(588, 598, 690, 690)[i])
        b.wing.to(2.5 + i * .1, .4, sy=.3, r=-24)
    for x, y, h in ((1130, 700, 100), (440, 710, 100)):
        s.nodes.insert(5, Node(lump(0, 0, 130, h, ROCK[4]), x, y, size=1))
    s.add(snow(150, o=0).to(a - .5, .6, o=1))
    s.wash("#1a2a5a", (0, 0), (a - .6, 0), (a + .4, .22), (s.D, .1))
    s.cam((0, 0, 30, 1.1), (s.D, 0, 55, 1.26))

    # Sorush comes again
    s = f.shot(3, 4)
    a, b = s.at(1), s.at(2)
    s.add(*heights("dawn"), sun(1260, 200), meadow(650), trees(("blossom", 180, 750, 360), ("cypress", 1440, 750, 330)))
    s.add(rock_seat(620, 794, .95))
    ruler = s.add(king_(620, 650, seated=True, s=1.2, front=(18, -136), back=(-50, -66)))
    ruler.head.at["r"] = 14
    tears(ruler, 0, a + .6)
    light = s.add(sorush(1000, 40))
    light.figure.at["sx"] = -1
    light.to(0, 1.6, OUT, y=750)
    light.figure.talk((a, s.D - .7))
    light.figure.front.hold(a, 84, -150, .5).hold(b, 70, -220, .5)
    ruler.head.to(a, .6, r=-7)
    ruler.front.hold(a + .3, 56, -74, .7)
    stand = s.add(hidden(king_(700, 832, s=1.2)))
    ruler.hide(b + .75, .15)
    stand.show(b + .7, .15)
    stand.lean(b + 1.1, 12, .5).lean(b + 2.2, 0, .5)
    stand.front.hold(b + 1, 20, -140, .4).hold(b + 2.3, 56, -226, .5)
    s.add(petals(o=.8))
    s.cam((0, 0, 20, 1.12), (s.D, 20, 76, 1.34))

    # Hushang
    s = f.shot(4, 0, 2)
    a = s.at(1)
    s.add(*heights("day"), drift(150, 1, 200, 10), meadow(650, "#d5e6a8", "#9dbb74"), trees(("cypress", 120, 750, 350), ("blossom", 1470, 760, 380)))
    for i, x in enumerate((230, 350, 1240, 1370)):
        s.add(folk(x, 794 + (i % 2) * 18, i, flip=1 if x < 800 else -1)).nod(1 + i * .2, 10)
    ruler, boy = s.add(king_(640, 832, s=1.2)), s.add(young_hushang(1500, 836, s=1.14, flip=-1))
    boy.walk(0, 1.6, x=880, pace=.4)
    boy.lean(1.7, 15, .5).lean(2.8, 0, .4)
    ruler.front.hold(1.5, 100, -170, .6)
    tool = stone_axe()
    ruler.back.hand.add(tool.to(a + 1.1, .1, o=0))
    ruler.talk((a, s.D - .5))
    ruler.back.hold(a + .3, 90, -130, .6).hold(a + 1.3, -20, -104, .5)
    boy.front.hold(a + .5, 84, -130, .5)
    boy.front.hand.add(hidden(stone_axe()).show(a + 1.05, .1))
    ruler.front.hold(a + 1.3, 110, -190, .5)
    boy.turn(a + 2, 1)
    boy.front.hold(a + 2, 56, -236, .5)
    s.cam((0, 0, 40, 1.18), (s.D, 10, 95, 1.42))

    # the army of beasts
    s = f.shot(4, 2, 3)
    s.add(sky("gold"), drift(150, 1, 700, 12), far_hills([ROCK[1], ROCK[0], ROCK[3]], 450, .35, 44), meadow(640, *SAND, step=92))
    way = 460
    for i, (p, x, y) in enumerate(((elephant(0, 0, .62, 1, "#c98f28"), 60, 746), (wolf(0, 0, .74), 420, 750), (wolf(0, 0, .74, 1, "#9a8f86"), 620, 756), (panther(0, 0, 1.25), 800, 760))):
        p.at.update(x=x - way, y=y)
        s.add(p).walk(0, s.D, x=x + 140, pace=.8 + i * .05)
    ruler = s.add(king_(-10 - way, 822))
    ruler.walk(0, s.D, x=130, pace=.5)
    for i, (p, x, y) in enumerate(((tiger_(0, 0, .95), 330, 836), (Lion(0, 0, .98), 640, 840), (panther(0, 0, 1.4), 900, 842))):
        p.at.update(x=x - way, y=y)
        s.add(p).walk(0, s.D, x=x + 140, pace=.7 + i * .06)
        if i == 1:
            p.roar(2, 3.2)
    boy = s.add(young_hushang(1100 - way, 836, s=1.2))
    boy.front.hand.add(stone_axe())
    boy.front.hold(0, 56, -236, .1)
    boy.walk(0, s.D, x=1290, pace=.5)
    for i in range(3):
        g = s.add(fairy(260 + i * 270 - way, 470 - (i % 2) * 60, i))
        g.to(0, s.D, LINEAR, x=360 + i * 270)
    for i in range(4):
        b = s.add(Bird(380 + i * 230 - way, 240 + (i % 2) * 80, 1.1) if i % 2 else Eagle(380 + i * 230 - way, 250, .4, seed=i))
        if i % 2:
            b.fly(0, s.D)
        b.to(0, s.D, LINEAR, x=520 + i * 230)
    s.add(dustcloud(500, 840, 1400))
    s.cam((0, -30, 20, 1.08), (s.D, 30, 30, 1.14))

    # the end of the Black Div
    s = f.shot(4, 3)
    a = s.at(1)
    s.add(sky("red"), Node(rect(L, T, WIDE, HIGH, lg("#6d9bd6", "#f6e6b4")), depth=.15, size=.3, o=0).to(a + 2, 1.4, o=1), far_hills([ROCK[1], ROCK[0]], 450, .35, 54), meadow(650, "#cdbb8c", "#9a8a5f"))
    beast = s.add(black_div(1150, 836, .92, -1))
    for t in (.2, 1.3):
        beast.pose(t, (-20, -20), (-10, -30), .3).pose(t + .45, (-170, 10), (160, -10), .3)
        s.add(Node(None, 1130, 800, o=0, dust=dict(n=90, box=[-190, -30, 190, 20], vy=-520, vx=-60, sway=60, life=1, size=[6, 24], colors=["#c9a878cc", "#8a6a4aaa", "#5d4a3a99"])).to(t + .4, .1, o=1).to(t + 1.1, .5, o=0))
    m = 2.8
    crew = [tiger_(90, 836, .92), Lion(270, 780, .92), wolf(90, 756, .74), Lion(450, 836, 1), panther(270, 846, 1.3)]
    for i, p in enumerate(crew):
        s.add(p)
        p.hold.swing("r", 3, .5, i * .2, m, a)
        if isinstance(p, Lion):
            p.roar(m, a + .2)
        s.add(cry(p.at["x"] + 170 * p.at["s"], p.at["y"] - 140 * p.at["s"], m + .1 + i * .12, s=1.1), cry(p.at["x"] + 170 * p.at["s"], p.at["y"] - 140 * p.at["s"], m + 1.3 + i * .12, s=1.1))
    beast.pose(m + .5, (-24, -20), (14, -26), .5)
    beast.hold.swing("x", 5, .16, 0, m + .5, a + 1)
    beast.head.to(m + .5, .5, r=12)
    boy = s.add(young_hushang(690, 836, s=1.18))
    boy.front.hand.add(stone_axe())
    boy.front.hold(.4, 58, -120, .4).hold(a - .8, 30, -240, .5)
    boy.walk(a - .5, .4, x=790, pace=.25)
    boy.to(a, .4, OUT, x=930, y=640).to(a + .4, .3, IN, x=1000, y=836)
    boy.front.hold(a + .4, 96, -120, .18, IN).hold(a + 1.4, 34, -108, .5)
    s.add(flash(a + .52, .9))
    beast.to(a + .6, .8, IN, r=78, x=1230)
    beast.hide(a + 1.3, .6)
    s.add(smoke_(1330, 800, a + 1.1, 1, 190))
    boy.front.hold(a + 2.2, 50, -238, .5)
    for i, p in enumerate(crew):
        p.swing("y", -10, .45, i * .2, a + 2, s.D)
    s.cam((0, 40, 20, 1.1), (m, -20, 40, 1.14), (a, 60, 43, 1.22), (s.D, 40, 55, 1.26))

    # only a story
    s = f.shot(5)
    a, b = s.at(1), s.at(2)
    s.add(*heights("dusk"), hidden(sky("night")).show(a, 3.5), hidden(twinkle(40)).show(a + 1, 2.5), meadow(650, "#c9d3a4", "#8fa87c"), trees(("cypress", 170, 750, 340), ("blossom", 1430, 760, 380)))
    s.nodes.insert(2, s.nodes.pop(1))
    s.add(rock_seat(800, 790, 1.05))
    glow_ = s.add(Node(None, 800, 540, glow=[330, "#fff0b0aa"], o=0))
    ruler = s.add(king_(800, 632, s=1.2, seated=True, front=(60, -74), back=(-56, -66)))
    boy = s.add(young_hushang(180, 836, s=1.16))
    boy.front.hand.add(stone_axe().to(1.9, .3, o=0))
    boy.walk(0, 1.7, x=560)
    boy.lean(1.8, 16, .5).lean(3.2, 0, .5)
    ruler.back.hold(2, -104, -92, .6).hold(3.6, -56, -66, .8)
    ruler.head.to(1, .5, r=8)
    ruler.talk((2.1, 3.4))
    ruler.head.to(3.7, .8, r=0)
    ruler.head.shut(4)
    glow_.to(3.8, 1.2, o=1).to(a + 1.6, 2, o=.35)
    for i, x in enumerate((1050, 1170, 1290)):
        p = s.add(folk(x, 806 + (i % 2) * 22, i, flip=-1))
        p.lean(4.4 + i * .1, 14, .8)
        p.front.hold(4.2 + i * .1, 14, -140, .6)
    s.add(Node(crown(0, 0, 1.45), 804, 632 - 196 * 1.2, size=1.8, o=0).to(a - .5, .1, o=1).to(a + .5, 1.8, y=622))
    ruler.hide(a - .4, 1.4)
    s.add(Node(None, 800, 560, o=0, dust=dict(n=50, box=[-60, -120, 60, 90], vy=-80, sway=24, life=2.2, size=[2, 5], colors=["#ffe9a0", "#ffffff"])).to(a - .4, .5, o=1).to(a + 2, 1.5, o=0))
    boy.front.hold(a - .2, 16, -142, .6)
    boy.head.to(a, .6, r=8)
    boy.head.to(b, .8, r=-10)
    s.add(petals(o=.7))
    for i in range(2):
        bird = s.add(Bird(1700 + i * 130, 330 + i * 60, 1, -1))
        bird.fly(0, s.D)
        bird.to(b - .5, 6, LINEAR, x=-200 + i * 130, y=200 + i * 60)
    s.cam((0, -40, 49, 1.24), (a, 0, 76, 1.34), (s.D, 0, 3, 1.1))
    return f
