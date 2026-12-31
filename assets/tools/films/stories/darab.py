"""Darab, the child from the river."""
from cast import *
from sets import *
from stage import Film


def homay(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "crown", female=True, **{"motif": "#fbf0dc", "step": 14, "s": 1.14, "front": (30, -108), "back": (-26, -104), **k})


def launderer(x, y, **k):
    return Person(x, y, "#c98f28", "#8a5a3c", "cap", "#4a3626", **{"hatc": "#2a2233", "s": 1.12, **k})


def wife(x, y, **k):
    return Person(x, y, "#2f7a56", "#d9762b", "veil", female=True, **{"hatc": "#f7f3ea", "motif": "#fbf0dc", "step": 14, "s": 1.06, "front": (28, -108), "back": (-24, -104), **k})


def darab(x, y, hat="none", **k):
    return Person(x, y, "#2b4fa0", None, hat, None, **{"s": 1.14, "motif": "#e6bf73", "front": (34, -106), **k})


def commander(x, y, **k):
    """Rashnavad."""
    return Person(x, y, "#7c1f2c", "#1f6f78", "helmet", "#8d8478", **{"s": 1.14, "front": (34, -106), **k})


def in_arms(p, s=.62):
    """A baby in someone's arms."""
    b = Node(more.baby(0, 0), 16, -112, s=s, r=-10, size=1.1 * s + .3)
    p.hold.kids.insert(3, b)
    p.front.hold(0, 58, -96, .01)
    p.back.hold(0, 8, -92, .01)
    return b


def chest(x, y, s=1, child=True, shut=True, **k):
    """The chest of silk; .child lies in it, .lid closes it."""
    c = Node(more.box(0, 0, 190, 70, "#a8562a"), x, y, s=s, size=1.4, **k)
    c.add(Node(cloth("M-84 -78C-30 -98 40 -98 88 -78L74 -40H-74Z", "#2b4fa0"), size=1.4))
    c.child = Node(more.baby(-6, -84, .86, -6), o=1 if child else 0, size=1.4)
    c.child.add(Node(None, -18, -92, glow=[60, "#ff9a7acc"]).swing("s", .15, 1.3), Node(C(0, 0, 7, "#e2382f", GOLD, 2.4), -18, -92, size=2))
    c.lid = Node(P("M-101 -70C-92 -132 92 -132 101 -70Z", "#a8562a", INK, 1.8) + P("M-84 -78C-74 -118 74 -118 84 -78Z", "none", GOLD, 2.6) + rect(-10, -84, 20, 22, GOLD, INK, 1.3), size=1.4, o=1 if shut else 0)
    return c.add(c.child, c.lid)


def rain(n=420, **k):
    """Slanting lines of rain over the whole stage."""
    return Node(None, 850, -260, r=104, dust=dict(n=n, box=[-100, -1100, 300, 1100], vx=1350, life=.85, size=[1.8, 3.2], colors=["#eef5fbdd", "#c3d6ecbb"], shape="line"), **k)


def line_of_cloths(x, y, w=460):
    """Washing on a line."""
    o = Node(P(f"M0 0V-230M{w} 0V-230", "none", INK, 10) + P(f"M0 0V-230M{w} 0V-230", "none", "#7a4a2a", 7) + P(f"M0 -222Q{w / 2} -196 {w} -222", "none", INK, 2.4), x, y, size=1)
    for i, c in enumerate(("#fbf6ea", "#e39f8f", "#fbf6ea", "#8fb0cf")):
        o.add(Node(cloth("M-44 0H44L48 110H-48Z", c, "#b99762", 26), 70 + i * (w - 140) / 3, -208, wave=[9, .8, 2.3, i * .23, 1, 0], size=1))
    return o


def bricks(d, x0, y0, x1, y1):
    rows = "".join(P(f"M{x0 + (r % 2) * 18 + c * 36:.0f} {y0 + r * 20:.0f}h36v20", "none", "#a67c4d", 1) for r in range(int((y1 - y0) / 20) + 1) for c in range(-1, int((x1 - x0) / 36) + 1))
    return P(d, "#dcb583") + clip(d, rows) + P(d, "none", INK, 2)


class Arch(Node):
    """An old arch of bricks with a broken shoulder; fall(t) brings it down."""

    def __init__(self, x, y, s=1):
        super().__init__(None, x, y, s=s)
        self.stones = []

        def stone(d, cx, cy, box):
            n = Node(G(bricks(d, *box), f"translate({-cx} {-cy})"), cx, cy, size=1.1)
            self.stones.append(n)
            self.add(n)
        stone("M-262 10L-256 -150L-262 -262H-168V10Z", -215, -130, (-262, -262, -168, 10))
        stone("M168 10V-262H258L262 -90L270 10Z", 215, -130, (168, -262, 270, 10))
        for a, b, big in ((180, 222, 258), (222, 270, 262), (270, 318, 254), (318, 360, 236)):
            out = [(math.cos(math.radians(a + (b - a) * i / 6)) * (big + 5 * math.sin(i * 2)), -262 + math.sin(math.radians(a + (b - a) * i / 6)) * (big + 5 * math.sin(i * 2))) for i in range(7)]
            inn = [(math.cos(math.radians(b + (a - b) * i / 6)) * 168, -262 + math.sin(math.radians(b + (a - b) * i / 6)) * 168) for i in range(7)]
            d = "M" + "L".join(f"{X:.1f} {Y:.1f}" for X, Y in out + inn) + "Z"
            mid = math.radians((a + b) / 2)
            stone(d, math.cos(mid) * 212, -262 + math.sin(mid) * 212, (-270, -540, 270, -250))

    def shudder(self, t0, t1):
        for i, n in enumerate(self.stones[2:]):
            n.swing("r", 1.6, .23, i * .3, t0, t1)
        return self

    def fall(self, t):
        for i, n in enumerate(self.stones[2:]):
            x = n.at["x"]
            n.to(t + (.1, 0, .05, .16)[i], .62, IN, y=(-24, -34, -30, -20)[i], x=x * .82, r=(-64, 38, -34, 82)[i])
        self.stones[0].to(t + .2, .8, IN, r=-72, x=-270, y=-26)
        self.stones[1].to(t + .3, .8, IN, r=74, x=280, y=-26)
        return self


def film():
    f = Film("darab", "#1f4a7a")
    room = dict(a="#d9762b", b="#2b4fa0")
    grove = lambda: [sky("day"), sun(1240, 180), drift(160, 1, 300, 12), far_hills(None, 420, .35, 11), meadow(600)]

    # the queen on her throne
    s = f.shot(0, 0, 1)
    s.add(*hall(560, **room))
    s.add(rug(), seat(800, 742, "#2b4fa0", s=1.22))
    s.add(homay(800, 696, s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    for i, x in enumerate((300, 440, 1160, 1300)):
        p = s.add(noble(x, 806 + (i % 2) * 24, i, s=1.04, flip=1 if x < 800 else -1))
        p.lean(1 + i * .15, 16, .6).lean(2.5 + i * .15, 0, .6)
    s.cam((0, 0, 50, 1.12), (s.D, 0, 40, 1.26))

    # a secret by candlelight
    s = f.shot(0, 1, 3)
    s.add(*hall(560, night=True, **room))
    s.add(rug(800, 660, 900, 180), seat(1230, 720, "#2b4fa0", s=1.0), candle(1010, 690, 1))
    a, q = s.at(1), s.at(1, .5)
    maid = s.add(lady(180, 826, 4, s=1.04))
    box_ = s.add(chest(590, 830, 1.05, child=False, shut=False))
    queen = s.add(homay(880, 832, s=1.2))
    child = in_arms(queen)
    child.swing("r", 3, 1.6)
    queen.head.to(.2, .5, r=12).to(2, .5, r=-4)
    queen.lean(2, 3)
    s.add(thought(1090, 300, Node(more.throne(170, 190, "#2b4fa0"), 0, 80, s=.7, size=1), t=1.6, s=.8).to(a - .8, .6, o=0))
    queen.turn(a - .4, -1)
    queen.head.to(a, .5, r=10)
    queen.walk(a, .7, x=720, pace=.35)
    queen.lean(a + .8, 22, .7).lean(a + 2.3, 4, .7)
    child.to(a + 1.5, .15, o=0)
    box_.child.to(a + 1.45, .2, o=1)
    queen.front.hold(a + 1.7, 84, -90, .5)
    queen.back.hold(a + 1.7, 30, -90, .5)
    gold_ = Node("".join(C(X, Y, 10, GOLD, INK, 1.4) for X, Y in ((-22, 8), (0, 10), (22, 8), (-11, -6), (11, -6))) + C(0, -18, 9, "#2f7a56", INK, 1.4) + C(-26, -8, 8, "#c4382f", INK, 1.4), 0, 6, size=1.6)
    maid.front.hand.add(gold_)
    maid.front.hold(0, 60, -110, .01)
    maid.walk(q - 1.4, 1.5, x=430, pace=.4)
    maid.lean(q + .4, 14, .5).lean(q + 1.8, 0, .5)
    maid.front.hold(q + .4, 92, -84, .6)
    gold_.to(q + 1.2, .2, o=0)
    s.add(Node(gold_.art, 535, 762, s=.95, o=0, size=1.6).to(q + 1.15, .2, o=1))
    s.cam((0, 60, 60, 1.28), (a, 0, 60, 1.26), (s.D, -170, 100, 1.55))

    # the Euphrates by night
    s = f.shot(0, 3)
    s.add(sky("night"), twinkle(), moonlight(1130, 190), far_hills(more.NIGHT, 440, .35, 9), Node(more.castle(120, 560, 330, 240, more.TE, more.OR), depth=.7, size=.8), meadow(570, "#6f9a88", "#4a7468"))
    s.add(water(640, 230, "#5d7da3", "#3d5f8c"))
    box_ = s.add(chest(640, 740, .95))
    box_.to(1.1, 1, x=700, y=764).to(2, s.D, LINEAR, x=1330).swing("r", 3, 2.1).swing("y", 5, 1.7)
    s.add(meadow(800, "#5f8a7a", "#3f6a64", depth=1))
    one = s.add(noble(470, 826, 3, s=1.08, front=(90, -90), back=(40, -84)))
    two = s.add(lady(330, 836, 4, s=1.06))
    one.lean(0, 22, .1).lean(1.4, 0, .8)
    one.front.hold(1.5, 80, -150, .7)
    two.front.hold(1.8, 26, -142, .7)
    two.head.to(1.8, .6, r=10)
    s.wash("#0d1a47", (0, .16), (s.D, .16))
    s.cam((0, -120, 50, 1.2), (s.D, 100, 50, 1.2))

    # the launderer at the river
    s = f.shot(1, 0, 2)
    s.add(*grove(), trees(("cypress", 180, 660, 300), ("blossom", 1400, 670, 340)))
    s.add(water(630, 230))
    a, b = s.at(1), s.at(1, .55)
    box_ = s.add(chest(150, 730, .95))
    box_.to(0, a - .7, LINEAR, x=790, y=770).swing("r", 3, 2.1, 0, 0, a).swing("y", 5, 1.7, 0, 0, a)
    s.add(meadow(800, depth=1))
    basket = P("M-70 -10L-56 34H56L70 -10Z", "#b98f5a", INK, 1.8) + P(cr([(-66, -10), (-40, -40), (-6, -26), (24, -46), (64, -10)], True), "#fbf6ea", INK, 1.6)
    s.add(Node(basket, 1240, 800, size=1.3))
    man = s.add(launderer(1010, 836, flip=-1, front=(74, -64), back=(46, -60)))
    linen = Node(cloth("M-34 0H34L44 84H-44Z", "#fbf6ea", "#8fb0cf", 26), 0, 0, wave=[8, .8, 1.1, 0, 1, 0], size=1.4)
    man.front.hand.add(linen)
    man.lean(0, 20, .01)
    man.front.shake(0, a - 2, 16, .6)
    man.back.shake(0, a - 2, 16, .6)
    man.lean(a - 1.9, 0, .5)
    man.front.hold(a - 1.8, 84, -150, .5)
    linen.to(a - 1.9, .3, o=0)
    man.walk(a - .9, .6, x=920, pace=.3)
    man.lean(a - .2, 18, .5)
    man.front.hold(a - .2, 96, -100, .5)
    man.back.hold(a - .2, 60, -100, .5)
    box_.to(a - .6, .8, y=812, x=800)
    box_.lid.to(b - .6, .7, OUT, r=-70, x=-96, y=-40).to(b + .1, .4, o=0)
    s.add(Node(None, 800, 720, glow=[230, "#fff3b066"], o=0).to(b - .4, .8, o=1))
    man.front.hold(b, 70, -160, .5)
    man.back.hold(b, 40, -150, .5)
    man.lean(b, 6, .5)
    s.cam((0, 0, 50, 1.14), (a, 60, 60, 1.24), (s.D, 80, 90, 1.5))

    # a child again
    s = f.shot(1, 2)
    house_ = lambda x: Node(more.house(x, 740, 330, 230), depth=.9, size=1)
    s.add(*grove(), house_(120), trees(("blossom", 1360, 740, 420)), line_of_cloths(620, 730, 420))
    a = s.at(1)
    mum = s.add(wife(560, 832, s=1.14))
    man = s.add(launderer(1500, 836, flip=-1, s=1.2))
    child = in_arms(man, .64)
    man.walk(0, 1.7, x=810, pace=.4)
    mum.walk(.6, .9, x=640, pace=.35)
    mum.front.hold(.5, 80, -140, .5)
    mum.back.hold(1.6, 10, -146, .6)
    theirs = Node(more.baby(0, 0), 16, -112, s=.64, r=-10, o=0, size=1.1)
    mum.hold.kids.insert(3, theirs)
    child.to(2.7, .2, o=0)
    theirs.to(2.65, .2, o=1)
    mum.front.hold(2.5, 58, -96, .5)
    mum.back.hold(2.5, 8, -92, .5)
    theirs.swing("r", 5, 1.5, 0, 3, s.D)
    mum.head.to(3, .5, r=13)
    man.front.hold(2.9, 14, -148, .6).hold(a, 80, -120, .7)
    man.back.hold(2.9, -34, -100, .5)
    man.head.to(3, .5, r=9)
    s.add(Node(None, 725, 640, glow=[300, "#fff0b02e"], o=0).to(3, 1, o=1), petals(900, 200, 1200, 22))
    man.talk((a, s.D - .4))
    s.cam((0, 0, 50, 1.16), (s.D, -70, 80, 1.55))

    # he would rather shoot
    s = f.shot(2, 0, 3)
    s.add(*grove(), house_(60), line_of_cloths(420, 736, 400))
    target = "".join(C(0, 0, r, c, INK, 1.4) for r, c in ((62, "#fbf0dc"), (46, "#2b4fa0"), (30, "#f0c25a"), (14, "#c4382f")))
    s.add(Node(P("M-30 50L-50 150M30 50L50 150", "none", INK, 9) + target, 1390, 680, size=1.2))
    a, b = s.at(1), s.at(2)
    man = s.add(launderer(330, 836))
    boy = s.add(darab(560, 832, s=1.06, front=(70, -80), back=(44, -80)))
    wet = Node(linen.art, 0, 0, size=1.4)
    boy.front.hand.add(wet)
    boy.front.shake(0, a, 12, .6)
    boy.head.to(a, .3, r=9).to(a + .4, .3, r=-7).to(a + .8, .3, r=7).to(a + 1.2, .3, r=0)
    wet.to(a + .9, .4, y=70, r=30).to(a + 1.3, .2, o=0)
    man.front.hold(a + .4, 90, -170, .4).shake(a + .9, b, 14, .4)
    man.talk((a + .3, b))
    boy.walk(a + 1.4, 1.5, x=880, pace=.3)
    weapon = bow()
    weapon.at["o"] = 0
    boy.front.hand.add(weapon.to(b, .2, o=1))
    boy.front.hold(b, 96, -166, .4)
    boy.back.hold(b, 14, -160, .4)
    for k in range(2):
        t = b + .9 + k * 1.1
        s.add(arrow(t, 990, 640, 1376 + k * 14, 668 + k * 22, .35))
        boy.back.hold(t - .1, -34, -160, .12).hold(t + .3, 14, -160, .4)
    s.add(thought(1040, 262, Node(more.book(0, 0, .8), -74, 24, size=1.1), Horse(66, 78, .3, 1, "#8a5a3c", "#c4382f", "#3b2016"), t=b + 1.5, s=.9))
    s.cam((0, -230, 50, 1.24), (a + 1.2, -160, 50, 1.2), (s.D, 170, 30, 1.18))

    # who am I?
    s = f.shot(2, 3)
    room_ = [Node(rect(L, T, WIDE, 700, "#e8cda0", INK, 1.4) + rect(L, 520, WIDE, 44, "#8a5a3c", INK, 1.6) + "".join(P(archp(x, 440, 130, 220), "#5a3620", GOLD, 5) + rect(x + 14, 330, 102, 9, "#a8743f", INK, 1) + C(x + 40, 316, 15, "#1f6f78", INK, 1.3) + C(x + 84, 318, 13, "#c4382f", INK, 1.3) for x in (240, 1230)) + clip(archp(690, 520, 220, 330), rect(690, 180, 220, 200, lg("#5a3a78", "#d98a6f")) + rect(690, 370, 220, 160, "#7fa58c") + cypress(740, 500, 200)) + P(archp(690, 520, 220, 330), "none", "#8a5a3c", 9), depth=.85, size=.75), Node(rect(L, 560, WIDE, 520, "#c99f6c", INK, 1.6) + "".join(P(f"M{L} {y}H{L + WIDE}", "none", "#a67c4d", 1.4) for y in range(600, 1080, 44)), depth=.95, size=.5)]
    s.add(*room_, rug(800, 690, 860, 160, "#2f5a3a", "#8a2433"), candle(1220, 740, 1))
    a, b = s.at(1), s.at(2)
    boy = s.add(darab(600, 836, s=1.2))
    mum = s.add(wife(980, 832, flip=-1, s=1.14))
    boy.talk((.1, b - .2))
    boy.front.hold(.2, 40, -140, .5).hold(a, 88, -150, .5)
    mum.head.to(.8, .6, r=11).to(b, .5, r=0)
    mum.front.hold(.8, 20, -144, .6).hold(b, 60, -190, .6)
    mum.talk((b, s.D - 1.8))
    vision = chest(0, 60, .8, shut=False)
    vision.swing("r", 3, 2)
    s.add(thought(800, 290, Node(P(cr([(-170, 56), (-80, 46), (0, 56), (80, 46), (170, 56), (150, 96), (-150, 96)], True), "#8fb0cf", "#4b5f74", 2), size=1.1), vision, t=b + .3, s=.85))
    boy.head.to(b + .4, .6, r=-7).to(s.D - 1.8, .5, r=10)
    boy.front.hold(b + .4, 34, -120, .5).hold(s.D - 2, 92, -112, .6)
    pouch = Node("".join(C(X, Y, 10, GOLD, INK, 1.4) for X, Y in ((-22, 8), (0, 10), (22, 8), (-11, -6), (11, -6))), 0, 8, size=1.8, o=0)
    mum.front.hand.add(pouch.to(s.D - 2.7, .3, o=1))
    mum.front.hold(s.D - 2.6, 100, -112, .8)
    mum.walk(s.D - 2.6, .7, x=840, pace=.35)
    s.cam((0, 0, 50, 1.2), (b, 0, 40, 1.18), (s.D, -20, 40, 1.26))

    # a common soldier
    s = f.shot(3, 0, 1)
    s.add(sky("gold"), drift(170, 1, 300, 12), far_hills([ROCK[4], ROCK[2]], 420, .35, 5), meadow(630, "#e6dba8", "#c4b878"))
    for i in range(4):
        s.add(knight(-20 + i * 260, 736, i, s=.56)).step(0, s.D, x=360 + i * 260, period=.95)
    s.add(flag(340, 760, 300, "#7c1f2c")).to(0, s.D, LINEAR, x=720)
    for i in range(7):
        me = i == 4
        p = s.add(darab(0, 0, "helmet", s=1.04) if me else soldier(0, 0, (0, 2, 3, 4)[i % 4], s=.98))
        p.at.update(x=-140 + i * 150, y=836 if me else 818 + (i % 2) * 10)
        p.front.hand.add(spear(220))
        p.front.hold(0, 40, -120, .01)
        p.walk(0, s.D, x=p.at["x"] + 420, pace=.5)
    s.cam((0, -120, 50, 1.16), (s.D, 90, 60, 1.3))

    # the arch in the storm
    NIGHT_ = lambda: [sky("storm"), Node(rect(L, T, WIDE, HIGH, "#101a3c"), o=.62, depth=.15, size=.3), Node(cloud(0, 0, 1, 1, "#6a7391", "#2a3150"), 300, 150, s=2.2, size=1.3).to(0, 40, LINEAR, x=700), Node(cloud(0, 0, 1, 1, "#5a6384", "#2a3150"), 1250, 190, s=1.9, size=1.2).to(0, 40, LINEAR, x=1500), far_hills(more.NIGHT, 470, .35, 14), meadow(660, "#5f7f86", "#3c5a66")]
    s = f.shot(3, 1, 3)
    s.add(*NIGHT_())
    a = s.at(1)
    s.add(Node(more.tent(230, 740, .8, "#7c1f2c", "#1f6f78"), depth=.9, size=1), Node(more.tent(30, 760, .7, "#2b4fa0", "#f0c25a"), depth=.9, size=1))
    s.add(Arch(1010, 780))
    man = s.add(darab(330, 836, "helmet"))
    man.back.hold(0, 12, -196, .01)
    man.lean(0, 12, .01)
    man.walk(0, a + 1.4, x=980, y=806, pace=.42)
    bed = lying(darab(0, 0, "helmet", s=1.06, front=(20, -112), back=(-20, -106)), 1125, 794, -88, o=0)
    bed.kids[0].head.shut(0)
    man.lean(a + 1.5, 40, .5)
    man.hide(a + 1.9, .25)
    s.add(bed.show(a + 1.85, .25), rain())
    for t in (.7, a + 1):
        s.add(flash(t, .5, "#dfe9ff", .5))
    s.wash("#0d1433", (0, .2), (s.D, .2))
    s.cam((0, -160, 40, 1.14), (a, 60, 30, 1.12), (s.D, 170, 50, 1.3))

    # the voice
    s = f.shot(3, 3)
    s.add(*NIGHT_())
    a, b, c = s.at(1), s.at(2), s.at(3)
    ruin = s.add(Arch(1060, 780))
    glow_ = s.add(Node(None, 1060, 560, glow=[420, "#ffe9a0aa"], o=0))
    s.add(Node(crown(0, 0, 1.7), 1060, 440, o=0, size=2, kids=[Node(None, glow=[120, "#fff3b0aa"])]).to(a, .7, o=1).swing("y", 7, 2.4).to(c, .5, o=0))
    for t in (.7, a + .2, b + .2):
        glow_.to(t, .4, o=1).to(t + .9, .8, o=.15)
        ruin.shudder(t, t + 1.1)
    bed = s.add(lying(darab(0, 0, "helmet", s=1.06, front=(20, -112), back=(-20, -106)), 1175, 794, -88))
    bed.kids[0].head.shut(0, c + 1.2)
    lord = s.add(Horse(180, 850, .78, 1, "#e9e2d6", "#7c1f2c", "#b9ada0", robe="#7c1f2c", trousers="#1f6f78", hat="helmet", beard="#8d8478"))
    lord.step(0, 1.6, x=400)
    lord.head.to(1.2, .5, r=-6)
    lord.front.hold(a, 70, -200, .5).hold(b, 40, -190, .5).hold(c, 130, -180, .5).hold(c + 1.5, 108, -104, .5)
    lord.head.talk((c, c + 1.5))
    man = s.add(soldier(90, 836, 3, s=1.04))
    man.walk(0, 1.6, x=230, pace=.45)
    man.walk(c + .3, 1.6, x=850, pace=.28)
    man.front.hold(c + 1.9, 90, -100, .4)
    bed.to(c + 2.2, .5, r=-30).hide(c + 2.5, .2)
    wet = s.add(darab(1080, 832, "helmet", flip=-1, o=0))
    wet.show(c + 2.45, .2)
    man.turn(c + 2.7, -1)
    man.walk(c + 2.8, 1, x=610, pace=.28)
    wet.walk(c + 2.8, 1.2, x=730, pace=.28)
    ruin.fall(c + 4.1)
    s.add(flash(c + 4.8, .55, "#dfe9ff", .5))
    s.add(Node(None, 1060, 800, o=0, dust=dict(n=60, box=[-330, -60, 330, 20], vy=-70, sway=40, life=1.7, size=[10, 34], colors=["#cbb89a88", "#8f86a077"])).to(c + 4.6, .2, o=1).to(s.D - .3, .3, o=.8))
    wet.turn(c + 5, 1)
    wet.front.hold(c + 5, 60, -196, .3)
    wet.back.hold(c + 5, -56, -180, .3)
    lord.rear(c + 4.7, -16, .4, .3)
    s.add(rain())
    s.wash("#0d1433", (0, .16), (s.D, .16))
    s.cam((0, -40, 40, 1.12), (a, 60, 40, 1.24), (b, 0, 40, 1.12), (c + 3, 20, 40, 1.12), (s.D, -10, 40, 1.18))

    # clothes and a horse
    s = f.shot(4, 0, 1)
    s.add(sky("dawn"), sun(1180, 190), far_hills([ROCK[4], ROCK[2]], 430, .35, 14), meadow(650))
    s.add(Node(more.tent(260, 770, 1.2, "#7c1f2c", "#1f6f78"), size=1))
    lord = s.add(commander(560, 836, s=1.18))
    hero = s.add(darab(930, 836, "helmet", flip=-1, s=1.18))
    steed = s.add(Horse(1700, 850, .8, -1, "#8a5a3c", "#c4382f", "#3b2016"))
    steed.step(0, 2.2, x=1270)
    coat = Node(cloth("M-40 -6H40L48 90H-48Z", "#c4382f"), 0, 0, wave=[6, .8, 1.9, 0, 1, 0], size=1.4)
    lord.front.hand.add(coat.to(2.6, .2, o=0))
    lord.front.hold(.1, 100, -130, .5)
    lord.walk(.5, 1.2, x=700, pace=.4)
    hero.front.hold(1.6, 90, -122, .6)
    hero.talk((2, s.D - .3))
    lord.nod(3, 9, .4)
    s.cam((0, 40, 50, 1.16), (s.D, 60, 50, 1.3))

    # against the Romans
    s = f.shot(4, 1, 2)
    s.add(sky("red"), far_hills([ROCK[1], ROCK[3]], 420, .35, 6), meadow(640, *SAND, step=92))
    ride = lambda x, y, **k: Horse(x, y, **{"s": .84, "col": "#8a5a3c", "cloth": "#c4382f", "mane": "#3b2016", "robe": "#c4382f", "trousers": "#2b4fa0", "hat": "helmet", **k})
    foes = [s.add(knight(980 + i * 150, 730 + (i % 3) * 44, 3 if i % 2 else 1, s=.62, flip=-1)) for i in range(5)]
    for i, n in enumerate(foes):
        n.front.hand.add(spear(200))
        n.gallop(0, 1.4, x=n.at["x"] - 60)
        n.turn = n.to(1.7 + i * .1, .25, sx=1)
        n.gallop(1.9 + i * .1, 2, x=n.at["x"] + 1100)
    for i in range(3):
        k = s.add(knight(-260 - i * 150, 740 + i * 20, i, s=.6))
        k.front.hand.add(blade(165, 1.1))
        k.front.hold(0, 60, -250, .01)
        k.gallop(0, s.D, x=760 - i * 170)
    hero = s.add(ride(-60, 850))
    hero.front.hand.add(blade(165, 1.2))
    hero.front.hold(0, 60, -250, .01).hold(1.5, 130, -150, .2, IN).hold(1.9, 60, -250, .3).hold(2.6, 130, -150, .2, IN).hold(3, 60, -250, .3)
    hero.gallop(0, s.D, x=1000, ease=OUT)
    s.add(dustcloud(700, 840, 1300))
    s.cam((0, -40, 40, 1.12), (s.D, 80, 50, 1.22))

    # the gem comes home
    s = f.shot(4, 2, 4)
    s.add(*hall(560, **room))
    s.add(rug(), seat(1040, 742, "#2b4fa0", s=1.2))
    a = s.at(1)
    queen = s.add(homay(1040, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    post = s.add(noble(60, 832, 0, s=1.12, front=(80, -120)))
    s.add(lady(1330, 816, 4, s=1.02, flip=-1))
    post.walk(0, 2, x=790, pace=.4)
    post.lean(2.1, 16, .5)
    jewel_ = lambda: Node(C(0, 0, 13, "#e2382f", GOLD, 3), 0, 4, size=2, kids=[Node(None, glow=[80, "#ff9a7acc"]).swing("s", .15, 1.2)])
    gem, hers = jewel_(), jewel_()
    letter = Node(more.scroll(0, 0), 0, 0, s=.62, size=1.2)
    post.back.hand.add(letter)
    post.back.hold(0, 40, -108, .01)
    post.front.hand.add(gem.to(a - .7, .15, o=0))
    hers.at["o"] = 0
    queen.front.hand.add(hers.to(a - .75, .15, o=1))
    queen.front.hold(a - 1.6, 98, -104, .7).hold(a - .5, 50, -140, .7)
    queen.back.hold(a + .2, 0, -146, .6)
    queen.head.to(a, .6, r=13)
    queen.talk((a + .5, s.D - .3))
    queen.hold.swing("r", 1.4, 1.1, 0, a + .5, s.D)
    s.add(thought(740, 290, Node(more.baby(-20, 6, 1.1, -6), size=1.5), t=a + .3, s=.8))
    s.cam((0, 40, 50, 1.16), (a, 120, 50, 1.24), (s.D, 90, 40, 1.28))

    # the crown
    s = f.shot(4, 4)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 700, 12), Node(more.castle(420, 640, 760, 400, more.OR, more.BL, win=((520, 520, 110, 160, ""), (970, 520, 110, 160, ""))), depth=.8, size=.9), meadow(640))
    s.add(rug(800, 700, 760, 130))
    a, q = s.at(1), s.at(0, .45)
    for i, x in enumerate((180, 290, 400, 1440, 1540, 1640)):
        p = s.add((lady if i % 2 else noble)(x, 790 + (i % 2) * 20, i, s=.98, flip=1 if x < 800 else -1))
        p.front.hold(q + 1.4 + i * .1, 50, -220, .5).shake(q + 2, s.D, 10, .5)
    queen = s.add(homay(700, 830, s=1.18))
    son = s.add(Person(960, 832, "#2b4fa0", "#c4382f", "none", None, s=1.18, flip=-1, motif="#e6bf73", front=(34, -106)))
    queen.front.hold(.2, 34, -138, .5)
    queen.talk((.2, q - 1), (q + 1.6, a - .2))
    queen.lean(.5, 13, .7).lean(q - 1, 0, .6)
    son.front.hold(1.2, 90, -130, .6)
    son.lean(q - .4, 14, .6).lean(q + 1.5, 0, .6)
    crown_ = s.add(Node(crown(0, 0, 1.45), 760, 590, o=0, size=1.8, kids=[Node(None, glow=[110, "#fff3b088"])]))
    crown_.to(q - 1, .3, o=1).to(q - .8, .9, y=556, x=800).to(q + .1, .9, x=893, y=558)
    queen.front.hold(q - 1, 84, -196, .8).hold(q + 1.2, 80, -150, .6)
    queen.back.hold(q - 1, 70, -190, .8).hold(q + 1.2, -26, -104, .6)
    crown_.to(q + 1.3, .15, o=0)
    son.head.add(Node(crown(1, -50, 1.22), o=0, size=1.8).to(q + 1.25, .15, o=1))
    man = s.add(launderer(1640, 836, flip=-1, s=1.12))
    mum = s.add(wife(1760, 830, flip=-1))
    man.walk(a - 1.6, 1.4, x=1180, pace=.35)
    mum.walk(a - 1.6, 1.5, x=1310, pace=.35)
    son.turn(a - .4, 1)
    son.front.hold(a, 90, -120, .5).hold(a + 1.6, 70, -170, .5)
    son.talk((a + 1.2, s.D - .3))
    sack = P(cr([(-34, 30), (-42, 0), (-16, -26), (16, -26), (42, 0), (34, 30)], True), "#c98f28", INK, 1.8) + P("M-18 -26q18 -16 36 0", "none", INK, 2) + "".join(C(X, -32, 9, GOLD, INK, 1.4) for X in (-14, 0, 14))
    gift = s.add(Node(sack, 1040, 700, o=0, size=1.5).to(a, .3, o=1).to(a + .4, .9, x=1100, y=716))
    man.front.hold(a + .5, 70, -108, .6)
    man.back.hold(a + .5, 50, -100, .6)
    man.lean(a + 1.6, 12, .5).lean(a + 2.6, 0, .5)
    mum.front.hold(a + 1.2, 20, -140, .6)
    s.add(Node(None, 1100, 716, o=0, dust=dict(n=16, box=[-60, -40, 60, 10], vy=-40, sway=12, life=1.2, size=[2, 4], colors=["#f9d35c", "#ffffff"])).to(a + 1, .4, o=1), petals(800, 200, 1500, 30))
    s.cam((0, 20, 50, 1.2), (a - .6, 20, 50, 1.24), (s.D, 170, 60, 1.32))
    return f
