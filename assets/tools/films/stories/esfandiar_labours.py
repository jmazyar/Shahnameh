"""Esfandiar's seven labours."""
from cast import *
from sets import *
from stage import Film
from akvan import sea
from esfandiar import prince, rides, shah
from kaveh import smith

BRONZE = ("#c98f28", "#8a4a2a")


def arjasp(x, y, **k):
    """The King of Turan."""
    return Person(x, y, "#2f5a3a", "#5a2a52", "crown", "#1b1420", **{"motif": "#d9a93a", "s": 1.14, **k})


def merchant(x, y, **k):
    """Esfandiar in a merchant's clothes."""
    return Person(x, y, "#c9a24a", "#1f6f78", "turban", "#241914", **{"s": 1.16, "hatc": "#d9762b", "front": (34, -106), **k})


def sister(n, x, y, **k):
    p = lady(x, y, (0, 1)[n], **{"s": 1.06, **k})
    if not k.get("seated"):
        for foot in p.shoes:  # barefoot, as in the fortress
            foot.art = P(cr([(-9, 0), (9, 0), (24, 14), (20, 20), (-9, 18)], True), "#f6d9bd", INK, 1.2)
    return p


def jar(s=1):
    return extra(P(cr([(-16, -78), (-12, -60), (-34, -36), (-30, -8), (-14, 4), (14, 4), (30, -8), (34, -36), (12, -60), (16, -78)], True), "#c4743c", INK, 1.8) + P("M-32 -34H32M-30 -20H30", "none", "#f3e2c2", 3), 0, 0, s)


def wolf(x, y, s=1, flip=1, c="#7d8496", **k):
    o = union([rib([(X, -80), (X + b, -40), (X + 2, 0)], [22, 12, 8]) for X, b in ((-92, -10), (-70, 8), (62, -4), (86, 8))] + [cr([(-112, -92), (-98, -134), (-30, -138), (50, -156), (104, -138), (98, -84), (40, -62), (-70, -66)], True), rib([(82, -122), (118, -150), (142, -168)], [40, 34, 26]), cr([(122, -190), (150, -204), (178, -184), (222, -166), (218, -152), (170, -146), (128, -152)], True)], c, 1.8)
    o += P(rib([(-104, -120), (-146, -128), (-176, -96), (-184, -60)], [8, 17, 17, 0], 16), c, INK, 1.7) + P("M128 -186L124 -226L148 -200ZM148 -198L156 -230L168 -192Z", c, INK, 1.5)
    o += P(cr([(170, -152), (196, -144), (214, -138), (196, -132), (168, -140)], True), "#c4382f", INK, 1.3) + "".join(P(f"M{X} {-154 + (X - 176) * .02:.0f}l4 11l5 -10", "#fff", INK, .8) for X in (178, 190, 202)) + C(164, -178, 6, "#f9d35c", INK, 1) + C(166, -178, 2.6, "#111") + C(220, -162, 5, INK)
    o += "".join(P(f"M{X} {Y}q-5 9 -13 11", "none", "#4d5364", 1.8) for X, Y in ((-60, -124), (-30, -126), (0, -132), (30, -140), (60, -142), (84, -128), (104, -130), (-44, -100), (-10, -104), (26, -110), (58, -112)))
    return Beast(o, x, y, s, flip, **k)


class Carriage(Node):
    """The carriage of swords, on two wheels; its foot is at y = 0. .swords come one after another."""

    def __init__(self, x, y, s=1, rider=True, horses=False, **k):
        super().__init__(None, x, y, s=s, **k)
        big = max(1, 1.1 * s)
        self.swords = []
        self.hold = Node(None)
        for X, Y, r in [(-118 + i * 47, -196, -24 + i * 9.6) for i in range(6)] + [(-138, -110 - i * 34, -96 + i * 12) for i in range(3)] + [(138, -110 - i * 34, 96 - i * 12) for i in range(3)]:
            w = Node(scenes.sword(0, 0, 0, .8), X, Y, r=r, size=big)
            self.swords.append(w)
            self.hold.add(w)
        self.hold.add(Node(rect(-142, -196, 284, 134, "#8a5a3c", INK, 2.2) + "".join(P(f"M{q} -194V-64", "none", "#5a3620", 1.6) for q in range(-114, 142, 28)) + rect(-142, -196, 284, 14, GOLD, INK, 1.4) + rect(-142, -76, 284, 14, GOLD, INK, 1.4) + rect(-44, -176, 88, 90, "#2a2233", GOLD, 4) + P("M142 -80H330", "none", INK, 11) + P("M142 -80H330", "none", "#a8743f", 7), size=big))
        self.window = Node(clip("M-42 -174H42V-88H-42Z", G(looks(-190, "crown", "#241914"), "translate(0 98) scale(.95)")), size=big * 1.2, o=1 if rider else 0)
        self.hold.add(self.window)
        self.wheels = [Node(C(0, 0, 50, "none", INK, 13) + C(0, 0, 50, "none", "#a8743f", 8) + "".join(P(f"M0 0L{48 * math.cos(i * .785):.1f} {48 * math.sin(i * .785):.1f}", "none", INK, 5) for i in range(8)) + C(0, 0, 13, GOLD, INK, 2), X, -52, size=big) for X in (-88, 88)]
        self.team = []
        if horses:
            for i, (c, m) in enumerate((("#e9e2d6", "#b9ada0"), ("#8a5a3c", "#3b2016"))):
                self.team.append(Horse(395 + i * 46, -14 + i * 14, .72, 1, c, "#7c1f2c", m))
        self.add(*self.team[:1], self.hold, *self.wheels, *self.team[1:])

    def roll(self, t, dur, x, y=None, ease=LINEAR):
        way = x - self.now("x")
        self.to(t, dur, ease, x=x, **({} if y is None else {"y": y}))
        self.hold.swing("y", 3, .4, 0, t, t + dur).swing("r", .8, .7, 0, t, t + dur)
        for w in self.wheels:
            w.to(t, dur, ease, r=w.now("r") + way / 52 * 57 / self.at["s"])
        for h in self.team:
            h.gallop(t, dur)
        return self


def fortress(x=1000, y=690, w=560, h=380, night=False, **k):
    return Node(more.castle(x, y, w, h, *BRONZE, top="#8a5a2a", win=((x + 60, y - 120, 80, 110, ""), (x + w - 140, y - 120, 80, 110, ""))), **{"depth": .85, "size": .9, **k})


def lioness():
    """The lion without its mane."""
    c = "#e6b765"
    o = P(rib([(-120, -90), (-170, -120), (-190, -70), (-168, -40)], [7, 6, 6, 9]), c, INK, 1.4) + C(-166, -38, 10, "#7a3b22", INK, 1.2)
    o += union([rib([(70, -70), (96, -30), (84, 0)], [24, 15, 11]), rib([(-94, -70), (-70, -30), (-92, 0)], [27, 16, 11]), cr([(-130, -80), (-100, -122), (0, -118), (80, -132), (110, -92), (60, -50), (-40, -54), (-110, -44)], True), rib([(50, -70), (56, -30), (40, 2)], [24, 15, 11]), rib([(-110, -70), (-104, -28), (-126, 2)], [27, 16, 11])], c, 1.6)
    o += C(82, -172, 11, c, INK, 1.4) + C(122, -174, 11, c, INK, 1.4) + C(102, -140, 40, c, INK, 1.6) + P(cr([(104, -138), (140, -140), (152, -124), (138, -108), (106, -108)], True), "#f3d9a8", INK, 1.3) + P("M138 -140l16 4l-8 10Z", "#5a3620", INK, 1) + P("M112 -118Q134 -112 148 -122Q142 -92 118 -96Z", "#c4382f", INK, 1.2) + P("M120 -117l4 9l4 -9M136 -119l3 9l4 -10", "#fff", INK, .8)
    return o + "".join(C(X, -150, 6, "#fff", INK, 1) + C(X + 2, -150, 2.8, "#111") for X in (98, 122))


def film():
    f = Film("esfandiar-labours", "#6b2a1c")

    # carried off
    s = f.shot(0, 0, 1)
    s.add(sky("dusk"), drift(160, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 420, .35, 8), fortress(1120, 690), meadow(650, *SAND, step=92))
    chief = s.add(Horse(560, 756, .64, 1, "#2b2630", "#5a2a52", robe="#5a2a52", trousers="#2f5a3a", hat="crown", beard="#1b1420"))
    chief.gallop(0, s.D, x=1330)
    for i, (x, y) in enumerate(((330, 742), (90, 736), (-150, 746), (-390, 740))):
        k = s.add(knight(x, y, i, s=.56))
        k.front.hand.add(spear(210))
        k.gallop(0, s.D, x=x + 780)
    for i in range(2):
        robe, coat, veil = (("#a8396b", "#f0c25a", ""), ("#2b4fa0", "#f7f3ea", ""))[i]
        h = Horse(300 - i * 400, 846, .76, 1, ("#8a5a3c", "#e9e2d6")[i], "#d9762b", ("#3b2016", "#b9ada0")[i], robe=robe, trousers=coat, hat="none", female=True, motif="#fbf0dc")
        h.gallop(0, s.D, x=1080 - i * 400)
        h.back.hold(1 + i, -90, -170, .5).shake(1.6 + i, s.D, 18, .5)
        h.head.to(1 + i, .5, r=-12)
        h.head.talk((1.4 + i, s.D - 1))
        s.add(h)
    s.add(dustcloud(500, 840, 1500))
    s.cam((0, -160, 50, 1.18), (s.D, 110, 40, 1.14))

    # the king's promise
    s = f.shot(0, 1)
    s.add(*hall(560, a="#c4382f", b="#1f6f78"), rug(), seat(1040, 742, "#1f6f78", s=1.2))
    father = s.add(shah(1040, 697, s=1.18, flip=-1, seated=True))
    son = s.add(prince(330, 832))
    son.walk(0, 1.1, x=640, pace=.36)
    son.lean(1.3, 16, .5).lean(s.D - 1.5, 0, .5)
    father.talk((.5, s.D - .5))
    father.front.hold(.5, 90, -150, .5).hold(2.6, 60, -190, .6)
    s.add(thought(800, 280, Node(more.throne(170, 190, "#1f6f78"), 0, 82, s=.72, size=1), Node(crown(0, 0, 1.4), 0, -78, size=1.4), t=2.4, s=.9))
    son.front.hold(s.D - 1.5, 6, -138, .5)
    for i, x in enumerate((230, 1360)):
        s.add(noble(x, 800, i * 3, s=1.02, flip=1 if x < 800 else -1))
    s.cam((0, 0, 50, 1.16), (s.D, 30, 40, 1.24))

    # the short road
    s = f.shot(1)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 800, 12), far_hills([ROCK[4], ROCK[2]], 440, .35, 18), meadow(650))
    s.add(Node(more.tent(180, 770, 1.1, "#7c1f2c", "#c9a24a") + more.tent(1450, 760, 1, "#1f6f78", "#c9a24a"), size=1))
    a, b, c = s.at(1), s.at(2), s.at(3)
    hero = s.add(prince(560, 836, s=1.2))
    man = s.add(Person(1500, 832, "#8a7a5a", None, "none", "#4a3626", s=1.12, flip=-1, motif="#b99762", front=(22, -112), back=(12, -108)))
    guard = s.add(soldier(1640, 822, 1, s=1.06, flip=-1))
    man.walk(0, 1.8, x=1040, pace=.42)
    guard.walk(0, 1.8, x=1190, pace=.42)
    man.add(Node(C(0, 0, 13, "none", "#5a3620", 5), 20, -112, size=1.4))
    man.talk((a, c - .3))
    man.lean(b, 8, .5)
    chart = P("M-190 -100H190V100H-190Z", "#f3e2c2", INK, 2) + rect(-182, -92, 364, 184, "none", "#c98f28", 2.4)
    long_ = P(cr([(-150, 62), (-90, 74), (-60, 30), (-120, -10), (-70, -66), (0, -72), (30, -40), (90, -74), (150, -50)]), "none", "#2b4fa0", 6, x='stroke-dasharray="12 8"')
    short = P("M-150 62L-60 40L40 10L150 -46", "none", "#c4382f", 7)
    castle_ = G(more.castle(-30, 0, 60, 44, *BRONZE, door=False, top="#8a5a2a"), "translate(152 -36) scale(.62)") + P("M-162 70L-150 44L-138 70Z", "#c4382f", INK, 1.6)
    map_ = Node(chart, 800, 290, o=0, size=1.2)
    map_.add(Node(long_, o=0, size=1.2).to(a + .3, .6, o=1).to(c, .5, o=.25), Node(short, o=0, size=1.2).to(b, .5, o=1), Node(castle_, size=1.4))
    for i, (X, Y) in enumerate(((-98, 48), (-52, 36), (-6, 25), (38, 11), (78, -10), (114, -28))):
        map_.add(Node(C(0, 0, 9, "#2a2233", GOLD, 2.4), X, Y, o=0, size=1.4).to(b + 1 + i * .35, .2, o=1))
    s.add(map_.to(a - .6, .6, o=1))
    hero.head.to(a, .5, r=-6)
    hero.front.hold(b, 14, -142, .6).hold(c, 76, -200, .5)
    hero.head.talk((c, s.D - .4))
    guard.head.to(c + .4, .4, r=9)
    s.cam((0, 0, 40, 1.12), (a, 0, 20, 1.12), (s.D, 0, 10, 1.16))

    # 1 the wolves
    s = f.shot(2, 0, 1)
    s.add(sky("gold"), far_hills(None, 420, .35, 28), meadow(650, "#c9d68f", "#93a865"), trees(("cypress", 120, 740, 380), ("cypress", 1300, 720, 420), ("cypress", 1450, 740, 360), ("cypress", 1180, 700, 330)))
    pack = [s.add(wolf(1500, 780, 1.35, -1)), s.add(wolf(1720, 846, 1.5, -1, "#a89a8a"))]
    hero = s.add(rides(-200, 850))
    hero.gallop(0, 1.6, x=440)
    hero.front.hand.add(bow(0, 0, 0, 1))
    hero.front.hold(.2, 132, -170, .5)
    hero.back.hold(.2, 40, -160, .5)
    for i, w in enumerate(pack):
        w.walk(0, 1.4 + i * .3, x=1010 + i * 140, pace=.45)
        for q in range(2):
            t = 1.7 + i * .8 + q * .4
            s.add(arrow(t, 590, 580, 960 + i * 130 + q * 40, 640 + i * 40 + q * 26, .28, False))
        w.to(2.4 + i * .8, .6, IN, y=870 + i * 20, r=10).to(3 + i * .7, .5, o=0)
    s.cam((0, 0, 40, 1.12), (s.D, 60, 40, 1.2))

    # 2 the lions
    s = f.shot(2, 1, 2)
    s.add(sky("dawn"), sun(1250, 190), far_hills([ROCK[1], ROCK[0]], 430, .35, 38), meadow(640, *SAND, step=92), trees(("blossom", 190, 740, 380)))
    cats = [s.add(lion(1300, 780, 1.15, -1, True)), s.add(Beast(lioness(), 1520, 840, 1.15, -1))]
    hero = s.add(rides(200, 850))
    hero.gallop(0, 1.5, x=560)
    hero.front.hand.add(blade(165, 1.2))
    hero.front.hold(0, 60, -250, .01)
    for i, c_ in enumerate(cats):
        t = 1.35 + i * .9
        c_.to(0, 1.2 + i * .9, IN, x=890 + i * 40, y=(790, 840)[i])
        hero.front.hold(t - .1, 134, -140, .18, IN).hold(t + .25, 60, -250, .35)
        s.add(flash(t, .5))
        c_.to(t + .05, .5, x=1060 + i * 60, y=860 + i * 10, r=16).to(t + .5, .4, o=0)
    hero.rear(1.52, -16, .3, .15)
    s.cam((0, 40, 40, 1.14), (s.D, 0, 50, 1.24))

    # the carriage of swords
    s = f.shot(2, 2, 4)
    s.add(sky("day"), drift(170, 1, 200, 12), far_hills([ROCK[4], ROCK[2]], 430, .35, 48), meadow(650, "#d5e6a8", "#9dbb74"))
    a = s.at(1)
    s.add(Node(more.tent(1440, 750, 1, "#7c1f2c", "#c9a24a"), size=1))
    beast = Dragon(120, 10, .46, 1, "#2f7f86", "#e6d79a")
    beast.blow(1.4, a)
    car = Carriage(800, 810, 1.18, rider=False)
    s.add(car)
    for i, w in enumerate(car.swords):
        x, y = w.at["x"], w.at["y"]
        w.at.update(y=y - 90, o=0)
        w.to(a + .2 + i * .36, .1, o=1).to(a + .2 + i * .36, .3, IN, y=y)
    s.add(thought(800, 270, beast, t=.3, s=.95).to(a - .5, .7, o=0))
    hero = s.add(prince(330, 836, s=1.16))
    scout = s.add(soldier(120, 836, 2, s=1.04))
    scout.walk(0, 1, x=220, pace=.35)
    scout.talk((1, a - 1))
    hero.head.to(1, .5, r=7)
    hero.front.hold(a - .8, 100, -160, .5).hold(a + 2.4, 34, -106, .6)
    hero.talk((a - .8, a + 1.4))
    for i, (x, fl) in enumerate(((560, 1), (1060, -1))):
        m = s.add(smith(x, 836, s=1.06, flip=fl, beard=(None, "#8d8478")[i]))
        m.front.hand.add(Node(P("M0 20V-84", "none", INK, 9) + P("M0 20V-84", "none", "#a8743f", 6) + rect(-26, -108, 52, 30, "#6f7f97", INK, 1.8), r=100, size=1.2))
        for q in range(int(a + 4.6)):
            t = .4 * i + q
            m.front.hold(t, 44, -230, .4).hold(t + .5, 88, -140, .16, IN)
        m.front.hold(a + 5.1, 40, -110, .4)
    m = a + 5
    hero.walk(m - .4, 1.2, x=690, pace=.35)
    hero.to(m + .9, .5, y=790, s=.95).hide(m + 1.2, .25)
    car.window.to(m + 1.4, .3, o=1)
    s.cam((0, -60, 40, 1.12), (a, 0, 40, 1.14), (s.D, 0, 40, 1.24))

    # 3 the dragon
    s = f.shot(2, 4)
    s.add(sky("red"), far_hills([ROCK[1], ROCK[3]], 400, .35, 58), meadow(650, "#c9b88a", "#a08a5a"))
    a = s.at(1)
    beast = Dragon(1900, 560, 1.15, -1, "#2f7f86", "#e6d79a")
    beast.to(0, 1.6, x=1240).to(2.6, .35, IN, x=1080, y=620).to(3.3, .8, x=1180, y=540)
    beast.blow(.7, 2.2)
    beast.head.to(2.2, .35, r=-16).to(2.9, .3, r=8)
    car = Carriage(-120, 836, .92, horses=True)
    car.roll(0, 2.7, 470)
    car.to(2.7, .5, IN, x=1010, y=700, s=.08).hide(3.1, .08)
    stuck = Node(None, -46, 0, o=0, kids=[Node(scenes.sword(0, 0, 0, .8), 8 * i - 24, 0, r=r, size=1.1) for i, r in enumerate((-52, -18, 14, 40, 146, 176, 210))])
    beast.kids.insert(0, stuck)
    s.add(beast, car)
    stuck.to(3.7, .15, o=1)
    s.add(flash(3.7, .5))
    beast.swing("x", 16, .34, 0, 3.7, a).swing("r", 3, .5, 0, 3.7, a)
    beast.head.to(3.8, .5, r=-34)
    hero = s.add(prince(960, 836, s=1.18, o=0))
    hero.front.hand.add(blade(165, 1.2))
    hero.front.hold(0, 40, -240, .01).hold(a + .8, 122, -170, .18, IN).hold(a + 1.8, 40, -108, .6)
    s.add(Node(None, 1000, 640, o=0, dust=dict(n=30, box=[-60, -30, 60, 60], vy=-60, sway=30, life=1.2, size=[10, 28], colors=["#e8cfae99", "#8fb0a077"])).to(a - 1.6, .2, o=1).to(a - .4, .6, o=0))
    hero.show(a - 1.3, .3)
    hero.to(a - 1.3, .5, x=900)
    s.add(flash(a + .95, .8))
    beast.to(a + 1, .8, IN, y=790)
    beast.head.to(a + 1, .8, IN, r=30)
    s.cam((0, -40, 40, 1.1), (2.6, 90, 40, 1.12), (a, 110, 40, 1.18), (s.D, 90, 60, 1.24))

    # 4 the witch
    s = f.shot(3, 0, 2)
    s.add(sky("day"), sun(1250, 180), far_hills(None, 430, .35, 68), meadow(640), trees(("blossom", 200, 760, 440), ("blossom", 1400, 750, 380), ("cypress", 1260, 730, 320)))
    s.add(rug(760, 730, 800, 140, "#1f3f4a", "#7a559c"), extra(scenes.fruit(0, 0), 780, 830, 1.1), extra(scenes.ewer(0, 0, 1, GOLD), 880, 830, 1))
    a = s.at(1)
    hero = s.add(prince(560, 812, s=1.16, seated=True, front=(20, -70), back=(48, -108)))
    tune = extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48)
    hero.hold.kids.insert(3, tune.to(a - .9, .3, o=0))
    hero.front.shake(.2, a - 1.3, 12, .42)
    hero.talk((.3, 2))
    maid = s.add(lady(1540, 832, 4, s=1.14, flip=-1, hat="none"))
    maid.walk(.5, 2.3, x=1030, pace=.45)
    maid.front.hold(3, 80, -130, .6)
    links = "".join(C(i * 19, 14 * math.sin(i * .42), 8, "none", GOLD, 4.6) for i in range(20))
    chain = Node(links, 680, 640, sx=.04, o=0, size=1.4)
    hero.front.hold(a - .6, 96, -190, .3)
    s.add(chain.to(a - .4, .08, o=1).to(a - .35, .4, OUT, sx=.8).to(a + 2.4, .5, o=0))
    ring = lambda: Node(None, 4, -186, o=0, kids=[Node(None, glow=[70, "#ffe9a0aa"]), Node("".join(C(22 * math.cos(q * .57), 9 * math.sin(q * .57), 6, "none", GOLD, 3.6) for q in range(11)), size=1.6)])
    one, two = ring(), ring()
    maid.hold.add(one.to(a, .1, o=1))
    hag = s.add(Person(1030, 832, "#2a2233", "#4a3a5a", "veil", female=True, skin="#8a8a72", hair="#e9e4ea", hatc="#1b1730", motif="#7a559c", s=1.08, flip=-1, front=(60, -190), back=(-60, -190), o=0))
    hag.hold.add(two.to(0, .01, o=1))
    maid.hide(a + .9, .25)
    hag.show(a + .85, .25)
    s.add(Node(None, 1030, 700, o=0, dust=dict(n=30, box=[-90, -160, 90, 100], vy=-70, sway=26, life=1.4, size=[8, 24], colors=["#2a223399", "#4a3a5a88"])).to(a + .5, .3, o=1).to(a + 2.2, 1, o=0))
    hag.hold.swing("x", 6, .24, 0, a + 1, a + 3)
    hag.lean(a + 2.6, 26, .8)
    hag.front.hold(a + 2.6, 40, -90, .7)
    hag.back.hold(a + 2.6, 10, -90, .7)
    hag.hide(a + 4.2, .8)
    s.cam((0, -40, 50, 1.18), (a, 0, 50, 1.2), (s.D, 40, 60, 1.32))

    # 5 the wild Simurgh
    s = f.shot(3, 2, 3)
    s.add(sky("dawn"), drift(150, 1.1, 200, 14), ridge([(-240, 480), (100, 420), (400, 520), (760, 600), (1050, 380), (1300, 230), (1860, 180)], .6, 520, 122, [ROCK[3], ROCK[1], ROCK[0]], 7), meadow(690, *SAND, step=92))
    car = Carriage(-60, 836, .95, horses=True)
    car.roll(0, 2.2, 520)
    bird = Simurgh(1500, 60, .6, -1)
    bird.fly(0, 6)
    bird.to(.4, 2.6, x=1000, y=300).to(3.4, .7, IN, x=700, y=560).to(4.3, .9, OUT, x=1010, y=330).to(5.2, .5, IN, x=740, y=540).to(6, 1.4, IN, x=1400, y=690)
    bird.hold.to(3.2, .6, r=-14).to(4.2, .5, r=10).to(5.1, .5, r=-14).to(6, 1, r=20)
    bird.fold(6.4, .9)
    s.add(car, bird)
    for t in (4.05, 5.65):
        s.add(flash(t, .5))
    s.add(Node(None, 760, 520, o=0, dust=dict(n=34, box=[-200, -90, 240, 60], vx=20, vy=70, sway=44, life=2.6, size=[7, 13], colors=["#d9762b", "#1f6f78", "#c4382f", "#f0c25a"], shape="petal")).to(4.05, .1, o=1).to(s.D - 1, 1, o=.4))
    s.cam((0, -40, 30, 1.08), (3.2, 20, 20, 1.08), (s.D, 90, 40, 1.18))

    # 6 the snow
    s = f.shot(3, 3, 4)
    s.add(sky("storm"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["dawn"])), depth=.15, size=.3, o=0).to(s.D - 2.6, 1.4, o=1), Node(None, 800, 210, depth=.2, o=0, kids=[Node(None, glow=[260, "#fbe08a88"]), Node(sunny(0, 0, 58))]).to(s.D - 2.4, 1.3, o=1))
    WHITE = [("#f7fafd", "#cfe0ee", "#9db8d0"), ("#eef2fa", "#c3cfe6", "#8f9fc4")]
    s.add(far_hills(WHITE, 440, .4, 78), meadow(650, *WINTER, flowers=False))
    for x, z, c in ((250, 1, "#7c1f2c"), (1370, 1.05, "#1f6f78")):
        s.add(Node(more.tent(x, 750, z, c, "#c9a24a") + P(cr([(x - 60 * z, 750 - 200 * z), (x, 750 - 296 * z), (x + 60 * z, 750 - 200 * z), (x + 30 * z, 750 - 214 * z), (x, 750 - 200 * z), (x - 30 * z, 750 - 214 * z)], True), "#ffffff", "#9db8d0", 1.4), size=1))
    folk = [soldier(x, y, i, s=.98, seated=True, front=(20, -140), back=(0, -136)) for i, (x, y) in enumerate(((420, 770), (560, 776), (1000, 770), (1140, 776), (330, 830), (490, 836), (1090, 836), (1250, 830)))]
    folk.append(prince(780, 832, s=1.16, seated=True, front=(20, -140), back=(0, -136)))
    for i, p in enumerate(folk):
        s.add(p)
        p.hold.swing("x", 1.6, .22, i * .1, 0, 2.6)
        p.head.at["r"] = 12
        p.front.hold(2.6 + i * .08, 62, -190, .8)
        p.back.hold(2.6 + i * .08, -46, -186, .8)
        p.head.to(2.6 + i * .08, .8, r=-7)
        p.talk((3.4, s.D - 2.4))
    s.add(snow(300).to(s.D - 2.8, 1.4, o=0), Node(None, dust=dict(n=150, box=[0, -300, 2100, 700], vx=-380, vy=300, life=2.2, size=[2, 6], colors=["#ffffff", "#eef4fb"])).to(s.D - 3.2, 1.2, o=0))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 30, 1.2))

    # 7 the river
    s = f.shot(3, 4)
    s.add(sky("dusk"), drift(160, 1, 400, 12), far_hills(more.NIGHT, 400, .35, 88), fortress(1240, 520, 300, 190, depth=.45, size=.8), meadow(500, "#a9b58c", "#7f9470", depth=.6))
    waves = sea(560)
    s.add(waves[0], waves[1])
    skin_ = P(cr([(-62, -4), (-40, -30), (10, -36), (52, -22), (66, 0), (44, 24), (-10, 30), (-48, 20)], True), "#b98a5a", INK, 2) + P("M62 -4l22 -10l2 16Z", "#8a5a3c", INK, 1.4) + "".join(P(f"M{X} {Y}l{a} {b}", "none", INK, 7) for X, Y, a, b in ((-46, 14, -10, 16), (34, 22, 8, 14), (-46, -22, -12, -12))) + P("M-40 -8Q0 -22 46 -8", "none", "#7a4a2a", 2)

    def swimmer(p, y, x0, x1, seed):
        g = Node(None, x0, y, kids=[p, Node(skin_, 58, -96, size=1.3)]).swing("y", 9, 2.1, seed).swing("r", 2.5, 2.6, seed)
        p.at.update(x=0, y=0)
        p.front.hold(0, 62, -124, .01)
        p.back.hold(0, 40, -116, .01)
        p.lean(0, 16, .01)
        return s.add(g.to(0, s.D + 1, LINEAR, x=x1))
    for i in range(4):
        swimmer(soldier(0, 0, i, s=.9), 770, 60 + i * 230, 420 + i * 250, i * .27)
    s.add(waves[2])
    swimmer(prince(0, 0, s=1.1), 890, 620, 1050, .4)
    for i in range(2):
        swimmer(soldier(0, 0, i + 3, s=1.05), 890, 160 + i * 230, 520 + i * 250, .6 + i * .2)
    s.add(waves[3])
    s.cam((0, -60, 50, 1.14), (s.D, 90, 40, 1.16))

    # the merchant
    s = f.shot(4, 0, 2)
    s.add(sky("gold"), drift(160, 1, 200, 12), far_hills([ROCK[1], ROCK[3]], 440, .35, 98), fortress(850, 690, 640, 460), meadow(660, *SAND, step=92))
    a = s.at(1)
    hero = s.add(prince(330, 836))
    hero.head.to(.4, .6, r=-9)
    hero.front.hold(.8, 14, -142, .5)
    trader = s.add(merchant(330, 836, o=0))
    s.add(Node(None, 330, 690, o=0, dust=dict(n=24, box=[-60, -130, 60, 130], vy=-30, sway=20, life=.9, size=[3, 7], colors=["#ffe9a0", "#ffffff"])).to(a - .3, .2, o=1).to(a + .5, .5, o=0))
    hero.hide(a - .05, .3)
    trader.show(a - .1, .3)
    trader.walk(a + .5, s.D - a, x=690, pace=.42)
    for i in range(2):
        c_ = s.add(camel(-150 - i * 330, 830, .95, 1, ("#7c1f2c", "#2b4fa0")[i]))
        c_.walk(a - 1.4, s.D - a + 1.6, x=430 - i * 330)
    s.cam((0, -40, 30, 1.1), (s.D, 30, 40, 1.16))

    # gifts, and two water carriers
    s = f.shot(4, 2, 4)
    s.add(*hall(560, a=BRONZE[0], b="#5a2a52", bg="#ecd2a6"), rug(820, 640, 900, 200, "#2f5a3a", "#5a2a52"), seat(1130, 742, "#5a2a52", s=1.18))
    a = s.at(1)
    lord = s.add(arjasp(1130, 698, s=1.16, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(soldier(1370, 800, 3, s=1.02, flip=-1))
    crates = [s.add(Node(more.box(0, 0, 150, 92, c), x, y, size=1.3)) for x, y, c in ((230, 760, "#7a3b22"), (400, 750, "#1f6f78"), (300, 836, "#7c1f2c"))]
    peep = Node(rect(-46, -92, 92, 17, "#120e1a", GOLD, 1.6) + "".join(P(f"M{X - 9} -84Q{X} -92 {X + 9} -84Q{X} -78 {X - 9} -84Z", "#fff", INK, .8) + C(X + 1, -84, 3, "#111") for X in (-14, 14)), o=0, size=1.6)
    crates[2].add(peep.to(2.4, .3, o=1).to(4.6, .3, o=0))
    man = s.add(merchant(760, 832, s=1.18))
    man.front.hand.add(Node("".join(C(X, Y, 9, c, INK, 1.3) for X, Y, c in ((-20, 6, GOLD), (0, 10, "#c4382f"), (20, 6, GOLD), (-10, -6, "#2b4fa0"), (11, -6, GOLD))) + P("M-34 10H34Q24 26 0 27Q-24 26 -34 10Z", "#dfe7ee", INK, 1.4), 0, 6, size=1.8).to(3.6, .2, o=0))
    man.walk(.2, .9, x=890, pace=.35)
    man.front.hold(0, 60, -110, .01).hold(1.6, 104, -120, .6).hold(4, 60, -140, .6).hold(a + 3, 20, -154, .4)
    man.lean(1.6, 13, .5).lean(3.8, 0, .5)
    man.talk((.8, 3), (4.2, a + 1.6))
    lord.front.hold(2.6, 96, -110, .6).hold(3.8, 40, -100, .6)
    lord.talk((3.2, 4.2))
    girls = [s.add(sister(n, -140 - n * 130, 826 + n * 10)) for n in range(2)]
    for n, g in enumerate(girls):
        pot = jar(.9)
        pot.at.update(x=12, y=-104)
        g.hold.kids.insert(3, pot)
        g.front.hold(0, 44, -112, .01)
        g.back.hold(0, -8, -116, .01)
        g.walk(a - 2.6, 2.6, x=590 - n * 140, pace=.5)
        g.head.to(a + .3 + n * .3, .3, r=-8)
        g.lean(a + 1 + n * .3, 7, .5)
        g.front.hold(a + 1.2 + n * .3, 84, -150, .5)
        g.talk((a + 1.4 + n * .5, a + 2.6 + n * .5))
    man.turn(a + 2.6, -1)
    s.cam((0, 60, 50, 1.18), (a - 2.4, 20, 50, 1.14), (s.D, -70, 50, 1.34))

    # the fire on the roof
    s = f.shot(4, 4, 5)
    s.add(sky("night"), twinkle(), far_hills(more.NIGHT, 430, .35, 108), meadow(520, "#4f7a70", "#2f5a58", flowers=False, depth=.6))
    host = Node(None, -500, 0, depth=.6)
    for i in range(7):
        k = knight(i * 105, 610 + (i % 2) * 18, i, s=.27)
        k.gallop(2, s.D - 2)
        host.add(k, Node(None, i * 105 + 26, 520 + (i % 2) * 18, glow=[34, "#f9b84caa"]))
    s.add(host.to(2, s.D - 2, LINEAR, x=60))
    s.add(Node(rect(L, 690, WIDE, 400, lg("#c98f28", "#8a5a2a"), INK, 2) + "".join(P(f"M{x} 690l-60 380", "none", "#8a4a2a", 1.6) for x in range(L, L + WIDE + 400, 90)) + rect(L, 640, WIDE, 52, "#8a4a2a", INK, 1.8) + vine(L, 666, L + WIDE, 666, 14, GOLD, 80, "#e6c36a") + merlons(L, 642, WIDE, "#8a5a2a", 44), size=.8))
    s.add(Node(None, 560, 700, glow=[420, "#f9a03c66"]).swing("s", .06, .8), fire(560, 790, 230, 330, 12, 6, 32), sparks(560, 720, 200, 420, 50), Node(P("M-140 0H140L116 34H-116Z", "#5a3620", INK, 2), 560, 786, size=1.1))
    host_ = s.add(merchant(300, 836, s=1.16))
    host_.front.hold(.4, 60, -236, .6).shake(1, 3, 12, .5).hold(3.2, 90, -140, .6)
    lord = s.add(arjasp(1080, 826, seated=True, s=1.14, flip=-1, front=(50, -130)))
    cup = lambda: extra(P("M-13 -20H13Q11 2 3 6V16H10V20H-10V16H-3V6Q-11 2 -13 -20Z", GOLD, INK, 1.4), 0, 0, 1)
    lord.front.hand.add(cup())
    lord.front.hold(1, 30, -150, .6).hold(2.2, 60, -110, .6)
    lord.hold.swing("r", 3, 2.6)
    for i, x in enumerate((900, 1260)):
        m = s.add(soldier(x, 832, i * 3, s=1.02, seated=True, flip=1 if i == 0 else -1, front=(40, -120)))
        m.front.hand.add(cup())
        m.front.hold(.6 + i, 26, -146, .5).hold(2 + i, 50, -110, .5)
        m.hold.swing("r", 3, 2.2, i * .4)
    s.cam((0, 60, 40, 1.14), (s.D, -60, 30, 1.18))

    # the chests open
    s = f.shot(4, 5)
    s.add(*hall(560, a=BRONZE[0], b="#5a2a52", bg="#ecd2a6", night=True), rug(820, 640, 900, 200, "#2f5a3a", "#5a2a52"), seat(1130, 742, "#5a2a52", s=1.18))
    a = s.at(1)
    lord = s.add(arjasp(1130, 698, s=1.16, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    lord.front.hold(1.2, 80, -180, .3)
    lord.head.to(1.2, .3, r=-7)
    for i, (x, y, c) in enumerate(((230, 750, "#7a3b22"), (430, 746, "#1f6f78"), (150, 836, "#2f5a3a"), (350, 836, "#7c1f2c"))):
        t = .3 + i * .22
        m = s.add(soldier(x, y + 40, i, s=.96, o=0))
        m.front.hand.add(blade(165, 1))
        m.front.hold(0, 34, -160, .01).hold(t + .4, 50, -240, .4)
        m.to(t, .1, o=1).to(t, .5, OUT, y=y - 40)
        s.add(Node(rect(-75, -92, 150, 92, c, INK, 2) + rect(-68, -85, 136, 78, "none", GOLD, 2.6) + vine(-60, -46, 60, -46, 16, GOLD, 40, "#e6c36a"), x, y, size=1.3))
        s.add(Node(P("M-81 0L-63 -26H63L81 0Z", c, INK, 1.8), x - 20, y - 92, size=1.3).to(t - .1, .5, OUT, r=-74, x=x - 104, y=y - 60))
    man = s.add(merchant(620, 836, s=1.18))
    man.front.hand.add(blade(165, 1.1).to(a + 1.5, .3, o=0))
    man.front.hold(.4, 44, -240, .4)
    man.walk(1.6, .7, x=880, pace=.3)
    man.front.hold(a - .3, 120, -160, .2, IN).hold(a + 1.4, 34, -106, .5)
    s.add(flash(a - .1, .6))
    s.add(Node(wash="#120e22", o=0).to(a - .05, .3, o=.72).to(a + 1, .8, o=0))
    lord.hide(a + .1, .3)
    s.add(Node(crown(0, 0, 1.3), 1120, 690, o=0, size=1.6).to(a, .1, o=1).to(a + .1, .6, IN, y=806, x=1060, r=-150))
    girls = [s.add(sister(n, 1560 + n * 110, 832 - n * 8, flip=-1)) for n in range(2)]
    for n, g in enumerate(girls):
        g.walk(a + .9, 1.1, x=990 + n * 120, pace=.28)
        g.front.hold(a + 1.6, 70, -140, .5)
        g.lean(a + 2, 8, .4)
    man.front.hold(a + 1.9, 84, -130, .5)
    s.cam((0, -120, 50, 1.16), (a - .3, 0, 50, 1.18), (s.D, 120, 50, 1.34))
    return f
