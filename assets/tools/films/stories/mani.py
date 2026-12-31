"""Mani the painter."""
from functools import lru_cache
from cast import *
from sets import *
from stage import Film


def mani(x, y, **k):
    return Person(x, y, "#fbf0dc", "#d9762b", "turban", "#4a3626", **{"s": 1.16, **k})


def shapur(x, y, **k):
    return Person(x, y, "#2b4fa0", "#c4382f", "crown", "#241914", **{"s": 1.16, "motif": "#f0d078", **k})


def high_priest(x, y, **k):
    return Person(x, y, "#2f7a56", None, "turban", "#b9b0a4", **{"s": 1.14, "hatc": "#c98f28", "motif": "#f0d078", **k})


def priest(x, y, n=0, **k):
    robe, coat, beard = [("#7a559c", None, "#241914"), ("#fbf0dc", "#1f6f78", "#8d8478"), ("#a8396b", "#7a559c", "#4a3626")][n % 3]
    return Person(x, y, robe, coat, "turban", beard, **{"s": 1.04, "hatc": "#c98f28", "front": (30, -108), "back": (-26, -104), **k})


def brush(c="#c4382f"):
    return extra(P("M0 26L-3 -46H4Z", "#a8743f", INK, 1.3) + P("M-3 -46Q-6 -60 1 -70Q7 -58 4 -46Z", c, INK, 1.2), 0, 0, 1, r=150)


def palette():
    return extra(P(cr([(-30, 0), (-14, -20), (18, -20), (34, 2), (12, 18), (-18, 16)], True), "#d9b27a", INK, 1.5) + "".join(C(x, y, 5, c, INK, .8) for x, y, c in ((-16, 0, "#c4382f"), (-4, -10, "#f0c25a"), (12, -8, "#2b4fa0"), (20, 4, "#2f7a56"))), 0, 0)


class Bird(Node):
    """A bird of many colours; it stands still until fly()."""

    def __init__(self, x, y, s=1, flip=1, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        tail = "".join(P(rib([(-22, 2), (-56, 10 + d), (-92, 26 + d * 2.4)], [7, 7, 1], 14), c, INK, 1) for d, c in ((-8, "#c4382f"), (0, "#f0c25a"), (8, "#2b4fa0")))
        body = P(cr([(-28, 2), (-8, -16), (16, -20), (30, -34), (46, -36), (52, -26), (40, -8), (18, 12), (-10, 14)], True), "#1f6f78", INK, 1.5) + P("M51 -31L66 -26L50 -22Z", "#d9762b", INK, 1) + C(43, -28, 2.6, "#fff", INK, .8) + P(cr([(-6, 6), (12, 6), (30, -10)]), "none", "#f0c25a", 4)
        wing = P(cr([(8, 0), (-10, -26), (-46, -58), (-58, -40), (-44, -14), (-14, 6)], True), "#2f7a56", INK, 1.4) + "".join(P(cr([(4, -4), (-18 - i * 5, -18 - i * 8 + 10), (-46, -46 + i * 14)]), "none", c, 2.4) for i, c in enumerate((GOLD, "#c4382f")))
        self.wing = Node(wing, 6, -8, sy=.3, r=-24, size=1.5)
        self.add(Node(tail + body, size=1.5), self.wing)

    def fly(self, t0, t1):
        self.wing.to(t0, .2, sy=1, r=0).swing("sy", .7, .34, 0, t0 + .2, t1)
        return self


@lru_cache
def layers():
    """The frame, and what is painted into it, one after another."""
    inside = "M-114 -314H114V-16H-114Z"
    return [
        P("M-130 -330H130V0H-130Z", GOLD, INK, 2.2) + vine(-122, -323, 122, -323, 4, "#7d1f14", 40) + rect(-114, -314, 228, 298, "#fbf6ea", INK, 1.4),
        clip(inside, rect(-114, -314, 228, 298, lg("#17306f", "#8fb3e6")) + cloud(-30, -264, .5)),
        clip(inside, rocks([(-120, -150), (-40, -196), (40, -160), (120, -200)], 150, 52, None, 4)),
        clip(inside, rect(-114, -92, 228, 80, "#a9cb95") + field(-110, -74, 114, -20, 34, .6)),
        clip(inside, blossom(-34, -48, 170, seed=3) + cypress(72, -44, 150)),
        clip(inside, shamseh(66, -262, 20, 12)),
    ]


def picture(x, y, s=1, start=None, step=1, bird=True, legs=True, **k):
    """The picture that Mani paints; with start it comes into being, one layer after another."""
    p = Node(None, x, y, s=s, **k)
    if legs:
        p.add(Node(P("M-90 -40L-116 34M90 -40L116 34M0 -330L0 -364", "none", INK, 13) + P("M-90 -40L-116 34M90 -40L116 34M0 -330L0 -364", "none", "#8a5a3c", 9), size=1))
    frame, *painted = layers()
    p.add(Node(frame, size=1.3))
    for i, art in enumerate(painted):
        layer = Node(art, size=1.3)
        if start is not None:
            layer.at["o"] = 0
            layer.to(start + i * step, step * .9, o=1)
        p.add(layer)
    if bird:
        p.bird = Bird(-10, -118, .8)
        if start is not None:
            p.bird.at["o"] = 0
            p.bird.to(start + 5 * step, .6, o=1)
        p.add(p.bird)
    return p


def pagoda(x, y, s=1):
    o = ""
    for i in range(4):
        w, Y = 120 - i * 22, -i * 74
        o += rect(-w / 2, Y - 60, w, 60, "#c4382f", INK, 1.6) + P(archp(-13, Y, 26, 44), "#3b2016", GOLD, 2) + P(cr([(-w / 2 - 34, Y - 52), (-w / 2, Y - 66), (0, Y - 90), (w / 2, Y - 66), (w / 2 + 34, Y - 52)], False) + "Z", "#1f6f78", INK, 1.8) + P(f"M{-w / 2 - 34} {Y - 52}H{w / 2 + 34}", "none", GOLD, 3.4)
    return G(o + P("M0 -308V-350", "none", GOLD, 6) + C(0, -350, 6, GOLD, INK, 1), f"translate({x} {y}) scale({s})")


def temple(x, y, s=1):
    """A house with pillars, as in Rome."""
    o = rect(-130, -14, 260, 14, "#efe6d6", INK, 1.6) + rect(-118, -26, 236, 12, "#f7f0e2", INK, 1.6) + rect(-96, -170, 192, 146, "#c9b8a0", INK, 1)
    o += "".join(rect(X - 11, -168, 22, 142, "#fbf6ea", INK, 1.5) + P(f"M{X - 4} -160V-34M{X + 4} -160V-34", "none", "#c9b8a0", 1.6) + rect(X - 16, -178, 32, 12, "#fbf6ea", INK, 1.3) for X in (-94, -47, 0, 47, 94))
    return G(o + rect(-124, -200, 248, 24, "#f7f0e2", INK, 1.6) + P("M-134 -200L0 -262L134 -200Z", "#efe6d6", INK, 1.8) + shamseh(0, -222, 13, 10), f"translate({x} {y}) scale({s})")


def film():
    f = Film("mani", "#14504f")
    palace = [*hall(560, a="#1f6f78", b="#7a559c", arch=(800, 330, 420), windows=(180, 1420))]
    throne = lambda x=1080: [rug(780, 640, 1000, 220, "#1a3277", "#14504f"), seat(x, 742, "#5a1f2b", s=1.2)]

    # a man from China
    s = f.shot(0, 0, 1)
    s.add(sky("dawn"), sun(250, 200), drift(160, 1, 700, 12), far_hills([ROCK[2], ROCK[0], ROCK[4]], 430, .35, 12), Node(pagoda(60, 640, .8), depth=.6, size=.8))
    s.add(Node(more.castle(1330, 690, 460, 330, more.TE, more.PU, win=((1390, 590, 90, 130, ""), (1640, 590, 90, 130, ""))), depth=.85, size=.9), meadow(660, "#e8dfae", "#c9c68c"))
    man = s.add(mani(330, 832, s=1.18))
    man.back.hand.add(extra(P("M0 90V-150", "none", INK, 9) + P("M0 90V-150", "none", "#8a5a3c", 6), 0, 0))
    man.back.hold(0, 30, -120, .01)
    man.walk(0, s.D, x=920, pace=.55)
    beast = s.add(camel(60, 826, 1, load=False))
    beast.hold.add(picture(-6, -130, .36, bird=False, legs=False), extra(more.box(0, 0, 70, 44), 40, -186, .9))
    beast.walk(0, s.D, x=650, pace=1.1)
    s.cam((0, -120, 50, 1.16), (s.D, 60, 50, 1.22))

    # nobody could paint like him
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(1300, 170), drift(160, 1, 300, 12), far_hills(None, 430, .35, 3), meadow(650), trees(("blossom", 1420, 760, 440), ("cypress", 180, 740, 380)))
    s.add(picture(880, 800, 1.24, .4, .62))
    man = s.add(mani(560, 836, s=1.24, front=(60, -120), back=(56, -100)))
    man.front.hand.add(brush())
    man.back.hand.add(palette())
    for i in range(int(s.D / .62)):
        x, y = ((104, -206), (118, -150), (112, -110), (120, -160), (108, -212))[i % 5]
        man.front.hold(.2 + i * .62, x, y, .4)
    man.front.shake(.4, s.D, 7, .3)
    for i, x in enumerate((1150, 1270)):
        p = s.add(noble(x, 812 + i * 14, i * 3, s=1.04, flip=-1))
        p.head.to(s.D * .5, .4, r=-7)
        p.front.hold(s.D * .55 + i * .2, 24, -136, .4)
    s.cam((0, 0, 40, 1.2), (s.D, 10, 30, 1.3))

    # my pictures prove it
    s = f.shot(0, 2)
    s.add(*palace, *throne())
    a = s.at(1)
    ruler = s.add(shapur(1080, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(picture(330, 806, .92))
    man = s.add(mani(610, 832, s=1.18))
    man.lean(.1, 14, .5).lean(.9, 0, .4)
    man.talk((.8, a - .2), (a, s.D - .4))
    man.front.hold(.9, 60, -190, .5).hold(a, 96, -150, .6)
    man.back.hold(1.4, -90, -140, .6).hold(a + .4, 70, -140, .6)
    ruler.head.to(1.6, .5, r=8)
    ruler.front.hold(2, 84, -130, .6)
    s.cam((0, -120, 50, 1.2), (s.D, 0, 50, 1.26))

    # the king listens
    s = f.shot(1, 0, 1)
    s.add(*hall(560, a="#1f6f78", b="#7a559c", night=True), rug(800, 640, 900, 210, "#1a3277", "#14504f"), candle(520, 670, 1.1), candle(1080, 670, 1.1))
    ruler = s.add(shapur(960, 822, seated=True, s=1.24, flip=-1, front=(30, -70), back=(-40, -60)))
    man = s.add(mani(640, 822, seated=True, s=1.24, front=(50, -80), back=(-40, -60)))
    s.add(extra(more.book(0, 0, .9), 800, 804, 1))
    man.talk((.2, s.D - .2))
    man.front.hold(.4, 66, -150, .5).hold(1.8, 90, -90, .5).hold(3, 60, -160, .5)
    ruler.nod(.8, 9, .4)
    ruler.front.hold(1.8, 20, -124, .6)
    ruler.head.to(2.4, .5, r=-8)
    s.cam((0, 0, 60, 1.3), (s.D, 0, 70, 1.44))

    # the priests
    s = f.shot(1, 1)
    s.add(*palace, *throne(480))
    a, b = s.at(1), s.at(2)
    ruler = s.add(shapur(480, 697, s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    ruler.front.hold(.1, 100, -140, .4).hold(a, 40, -100, .5)
    chief = s.add(high_priest(2000, 806, s=1.16, flip=-1))
    three = [s.add(priest(1700 + i * 130, 822 + i % 2 * 12, i, s=1.1, flip=-1)) for i in range(3)]
    for i, p in enumerate(three):
        p.walk(0, a + .2, x=790 + i * 135, pace=.4)
        p.lean(a + .1, 12, .4).lean(a + .7, 0, .4)
        p.front.hold(a + .5 + i * .5, 84, -150, .5)
    chief.walk(.6, a + 1, x=1250, pace=.4)
    three[0].talk((a + .4, b - .2), (b, s.D - .5))
    three[1].nod(a + 1.2, 9, .35)
    three[0].front.hold(b + 1, 60, -180, .5)
    three[0].back.hold(b + 2, -70, -140, .5)
    chief.front.hold(b + 1.6, 30, -136, .6)
    s.add(thought(1090, 250, picture(0, 98, .5, bird=False, legs=False), t=a + .3, s=1).to(b + .4, 1, o=0))
    s.cam((0, -60, 50, 1.22), (a, 0, 50, 1.2), (s.D, 90, 50, 1.24))

    # who made this high sky
    s = f.shot(2, 0, 2)
    s.add(*palace, rug(780, 640, 1000, 220, "#1a3277", "#14504f"), seat(800, 700, "#5a1f2b", s=1))
    a = s.at(1)
    s.add(shapur(800, 662, s=1, seated=True, front=(56, -80), back=(-54, -70))).head.swing("r", 5, 3.4)
    man = s.add(mani(500, 832, s=1.24))
    chief = s.add(high_priest(1100, 832, s=1.24, flip=-1))
    chief.talk((a - 2.4, a - .3), (a, s.D - .3))
    chief.front.hold(a - 2.4, 90, -140, .5).hold(a, 74, -120, .5).hold(a + 1.6, 50, -250, .7)
    chief.back.hold(a + 1.8, -70, -200, .7)
    chief.head.to(a + 1.6, .6, r=-9)
    man.head.to(a + 1.8, .7, r=-9)
    man.front.hold(a - 2, 18, -120, .5)
    sky_ = Node(None, 800, 250, o=0, kids=[Node(None, glow=[330, "#fff0b066"]), Node(sunny(0, 0, 60)).to(0, 200, LINEAR, r=160)])
    s.add(sky_.to(a + 1.6, 1.2, o=1))
    stars = Node(None, 800, 250, o=0, kids=[Node(flower(230 * math.cos(q), 120 * math.sin(q), 9, "#f0d078", "#fff", 5), size=1.4) for q in [k * .628 for k in range(10)]])
    s.add(stars.to(a + 2.4, 1, o=1))
    s.cam((0, 0, 50, 1.3), (a, 60, 50, 1.3), (s.D, 0, 10, 1.14))

    # night and day turn
    s = f.shot(2, 2, 4)
    m = s.at(1)
    s.add(sky("day"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c", "#4a76b4")), depth=.15, size=.3, o=0).to(1.4, 1.6, o=1).to(m + 1, 1.6, o=0), twinkle(44, o=0).to(2, 1, o=1).to(m + 1, 1, o=0))
    wheel = Node(None, 800, 760, r=-30, depth=.2)
    wheel.add(Node(None, 0, -560, kids=[Node(None, glow=[230, "#fbe08a55"]), Node(sunny(0, 0, 56))]), Node(None, 0, 560, kids=[Node(None, glow=[230, "#c9d8ff55"]), Node(C(0, 0, 46, "#f6e7b0", GOLD, 2))]))
    s.add(wheel.to(.3, m - .3, r=150).to(m + .2, s.D - m - .3, r=345))
    s.add(far_hills(None, 450, .35, 14), meadow(650), trees(("blossom", 300, 760, 440), ("cypress", 1330, 750, 380), ("cypress", 1450, 740, 280)))
    s.wash("#0d1a47", (0, 0), (1.4, 0), (3, .42), (m + 1, .42), (m + 2.6, 0))
    folk = [s.add(lady(900, 826, 1, s=1.02)), s.add(noble(1010, 834, 2, s=1.02, flip=-1))]
    for p in folk:
        p.head.to(.6, .6, r=-10).to(m, .6, r=-6)
    s.cam((0, 0, 0, 1.04), (s.D, 0, 10, 1.14))

    # can you make them move?
    s = f.shot(2, 4)
    s.add(*palace, rug(780, 640, 1000, 220, "#1a3277", "#14504f"))
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    pic = s.add(picture(800, 800, 1.2))
    man = s.add(mani(440, 832, s=1.2))
    chief = s.add(high_priest(1160, 832, s=1.2, flip=-1))
    chief.talk((.2, a - .2), (a, b - .2), (b, c - .2), (c, d - .2), (d, s.D - .4))
    chief.front.hold(.3, 84, -130, .5).hold(a, 100, -170, .5).hold(b, 100, -200, .5).hold(c, 70, -140, .5).hold(d, 100, -160, .4).hold(e, 50, -250, .6)
    chief.back.hold(e + .2, -60, -230, .6)
    chief.head.to(e, .5, r=-8)
    man.front.hold(.4, 96, -150, .6).hold(b + .6, 30, -110, .8)
    man.head.to(a, .4, r=4).to(c, .7, r=11)
    dream = Bird(788, 660, .96, o=0)
    s.add(dream.to(b, .2, o=1).to(b + .3, 1, x=700, y=430).to(b + 1.3, 1, x=880, y=330).to(b + 1.5, .8, o=0).fly(b + .1, b + 2.6))
    s.add(Node(None, 788, 640, glow=[190, "#fff0b0aa"], o=0).to(b - .1, .3, o=1).to(b + .8, .8, o=0))
    s.add(Node(None, 1160, 560, glow=[330, "#fff0b066"], o=0).to(e, .8, o=1))
    s.cam((0, 0, 50, 1.16), (a, 0, 50, 1.3), (c, 0, 50, 1.34), (s.D, 90, 40, 1.24))

    # no answer
    s = f.shot(3)
    s.add(*palace, rug(780, 640, 1000, 220, "#1a3277", "#14504f"))
    s.wash("#0d1433", (0, 0), (s.D, .42))
    man = s.add(mani(720, 832, s=1.3))
    man.head.to(.3, 1.4, r=13)
    man.front.hold(.6, 24, -84, 1)
    man.back.hold(.6, -24, -80, 1)
    man.lean(1.2, 5, 1.4)
    for i, x in enumerate((520, 410, 300)):
        p = s.add((noble, lady, noble)[i](x, 800 + i % 2 * 16, i, s=1.04))
        p.turn(s.at(1) - .4 + i * .2, -1)
        p.walk(s.at(1) - .1 + i * .2, 2.6, x=x - 620, pace=.5)
    chief = s.add(high_priest(1130, 836, s=1.2, flip=-1))
    chief.talk((0, s.D - 1))
    chief.front.hold(.1, 90, -170, .4).shake(.5, s.D - 1, 14, .5)
    s.cam((0, 30, 50, 1.3), (s.D, -40, 40, 1.6))

    # no room for this man
    s = f.shot(4, 0, 3)
    s.add(*palace, *throne(1060))
    a, b = s.at(1), s.at(2)
    man = s.add(mani(460, 832, s=1.18, front=(20, -100), back=(-20, -96)))
    man.head.at["r"] = 12
    s.add(high_priest(1340, 822, s=1.08, flip=-1))
    ruler = s.add(shapur(1060, 697, s=1.18, flip=-1, seated=True, front=(40, -80), back=(-54, -70)))
    up = s.add(shapur(960, 822, s=1.22, flip=-1, o=0))
    ruler.head.to(.2, .4, r=6)
    ruler.front.shake(.3, a - .3, 10, .35)
    ruler.hide(a - .1, .2)
    up.show(a - .15, .2)
    up.talk((a, s.D - .4))
    up.front.hold(a, 96, -160, .3).shake(a + .4, b, 12, .4).hold(b, 60, -220, .5)
    guards = [s.add(soldier(-180 - i * 110, 826 + i * 12, i, s=1.1)) for i in range(2)]
    for i, p in enumerate(guards):
        p.front.hand.add(spear(230))
        p.walk(b - .4, 1.4, x=(330, 190)[i], pace=.35)
    s.wash("#3a0f14", (0, 0), (a, .12), (s.D, .24))
    s.cam((0, 100, 50, 1.3), (a, 60, 50, 1.24), (s.D, 0, 50, 1.2))

    # at the city gate
    s = f.shot(4, 3)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#2a2f5a")), depth=.15, size=.3, o=0).to(1, s.D - 1.5, o=1), far_hills([ROCK[0], ROCK[2]], 440, .35, 22))
    gate = tiles(420, 280, 760, 430, "#5d5580", "#8a5a6a", "#cbb9a8", 26) + merlons(420, 280, 760, "#3a3f5a", 38) + "".join(rect(x, 210, 130, 500, "#b9a591", INK, 2) + merlons(x, 210, 130, "#3a3f5a", 32) + vine(x + 8, 250, x + 122, 250, 10, "#7d1f14", 50) for x in (330, 1140)) + P(archp(650, 712, 300, 360), "#5a3620", GOLD, 9) + P("M800 356V712", "none", GOLD, 4) + "".join(C(800 + q * (30 + i * 46), 440 + j * 70, 6, GOLD, INK, 1) for q in (-1, 1) for i in range(3) for j in range(4))
    s.add(Node(gate, size=.9), meadow(690, "#a39c86", "#7a7768"))
    s.add(picture(1010, 812, .72, legs=False, r=-8))
    s.add(extra(P("M0 0L70 -8", "none", INK, 8) + P("M0 0L70 -8", "none", "#a8743f", 5) + P("M70 -14Q88 -12 94 -6Q84 0 70 -2Z", "#c4382f", INK, 1.2), 830, 826, 1.1), extra(palette().art, 780, 820, 1.2))
    crowd_ = [s.add((lady if i in (1, 4) else noble)(x, 834 - i % 2 * 12, i, s=1.02, flip=1 if x < 800 else -1)) for i, x in enumerate((250, 370, 500, 1200, 1320, 1440))]
    for i, p in enumerate(crowd_):
        p.head.to(.5 + i * .25, .8, r=13)
        p.front.hold(1 + i * .3, 18, -130, .8)
        p.walk(s.D * .5 + i * .2, s.D * .5, x=p.at["x"] + (-260 if p.at["sx"] > 0 else 260), pace=.75)
        p.turn(s.D * .5 - .3 + i * .2, -p.at["sx"])
    s.wash("#0d1024", (0, 0), (2, .1), (s.D, .5))
    s.add(candle(660, 822, .8), Node(None, 1010, 700, glow=[240, "#ffe9a055"]))
    s.cam((0, 0, 20, 1.08), (s.D, 90, 70, 1.4))

    # so Ferdowsi tells it
    s = f.shot(5, 0, 1)
    s.add(sky("gold"), sun(1240, 180), far_hills(None, 440, .35, 45), meadow(650), trees(("blossom", 1420, 760, 440), ("cypress", 180, 750, 360)))
    s.add(rug(760, 730, 640, 130, "#14504f", "#7c1f2c"))
    poet = s.add(Person(680, 830, "#fbf0dc", "#2b4fa0", "turban", "#f7f3ea", s=1.24, seated=True, hatc="#c98f28", front=(84, -76), back=(-50, -70)))
    s.add(extra(more.book(0, 0, 1), 800, 800, 1.1))
    poet.front.hand.add(extra(P("M0 10L-8 -60L4 -66L6 8Z", "#d9762b", INK, 1.2), 0, 0, 1, r=30))
    poet.front.shake(.3, s.D, 6, .5)
    poet.talk((.4, s.D - .4))
    side = Node(None, kids=[portrait("crown", s=1.05, x=-60), portrait("turban", "#b9b0a4", hatc="#c98f28", s=1.05, x=70)])
    s.add(thought(1040, 260, side, t=.3, s=1))
    s.cam((0, 40, 40, 1.24), (s.D, 20, 40, 1.32))

    # from Rome to China
    s = f.shot(5, 1, 2.5)
    s.add(sky("day"), drift(160, 1, 300, 14), sun(800, 170), far_hills([ROCK[1], ROCK[3], ROCK[4]], 450, .35, 55), Node(temple(120, 690, 1.25) + pagoda(1500, 700, 1.1), depth=.85, size=1), meadow(670, *SAND, step=92))
    road = P(cr([(L, 800), (300, 780), (800, 796), (1300, 776), (L + WIDE, 796), (L + WIDE, 880), (800, 892), (L, 880)], True), "#f3e2c2", "#b99762", 1.6)
    s.add(Node(road, depth=.95, size=.8))
    s.add(camel(700, 826, .96, cl="#1f6f78")).walk(0, s.D, x=1080, pace=1.1)
    for i, x in enumerate((180, 330, 900, 1040)):
        p = s.add(Person(x, 836 - i % 2 * 10, "#fbf6ea", None, "turban", ("#241914", None, "#8d8478", "#4a3626")[i], s=1.08, hatc="#d9762b", motif="#d9c08a", front=(56, -112), back=(44, -104)))
        if i % 2 == 0:
            p.hold.kids.insert(3, extra(more.book(0, 0, .52), 62, -128, 1))
        else:
            p.hold.kids.insert(3, picture(66, -84, .24, bird=False, legs=False))
        p.walk(0, s.D, x=x + 380, pace=.6)
    s.cam((0, -200, 40, 1.2), (s.D, 220, 40, 1.2))

    # the greatest of painters
    s = f.shot(5, 2.5)
    s.add(*hall(560, a="#c98f28", b="#1f6f78", arch=None, windows=(120, 1480)))
    pic = s.add(picture(800, 690, 1.42, legs=False))
    s.nodes.insert(-1, Node(None, 800, 460, glow=[480, "#fff0b088"]))
    s.add(rug(800, 720, 800, 130, "#1a3277", "#14504f"))
    child = s.add(Person(620, 838, "#c4382f", None, "none", None, s=.74))
    viewers = [s.add(lady(490, 832, 0, s=1.1)), s.add(noble(1110, 832, 1, s=1.12, flip=-1)), s.add(noble(1250, 822, 2, s=1.08, flip=-1)), s.add(noble(350, 822, 4, s=1.08))]
    for i, p in enumerate([child, *viewers]):
        p.head.to(.5 + i * .2, .6, r=-9)
    child.front.hold(1, 60, -220, .5)
    viewers[0].front.hold(1.4, 50, -90, .5)
    viewers[1].front.hold(1.8, 90, -190, .6)
    viewers[1].talk((2, s.D - 1.4))
    viewers[2].front.hold(2.2, 20, -136, .6)
    s.add(petals(800, 200, 900, 24))
    s.cam((0, 0, 40, 1.16), (s.D, 0, 10, 1.34))
    return f
