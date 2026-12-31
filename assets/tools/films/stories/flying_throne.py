"""King Kavus flies to the sky."""
from cast import *
from sets import *
from stage import Film


def leg():
    return extra(P(cr([(-24, 0), (-18, -24), (6, -30), (24, -10), (18, 16), (-10, 20)], True), "#c4544a", INK, 1.4) + P(cr([(-12, -4), (2, -14), (14, -2)]), "none", "#f3c9b8", 3) + P("M-20 12l-16 14", "none", "#fbf6ea", 6))


class FlyingThrone(Node):
    """The throne with its four spears; .birds are tied to it when birds=True."""

    def __init__(self, x, y, s=1, birds=True, rider=True, **k):
        super().__init__(None, x, y, s=s, **k)
        self.hold = Node(None)
        self.add(self.hold)
        self.eagles, self.legs = [], []
        for q in (-1, 1):
            self.hold.add(Node(P(rib([(0, 0), (16 * q, -250), (20 * q, -430)], [5, 5, 3], 10), GOLD, INK, 1.4), 150 * q, -10, size=1.1))
            piece = Node(None, 170 * q, -446, kids=[leg()])
            self.legs.append(piece.swing("r", 6, 1.3, .3 * (q + 1)))
        ropes = [(-250, -230), (250, -230), (-290, -20), (290, -20)]
        if birds:
            for k_, (X, Y) in enumerate(ropes):
                q = 1 if X > 0 else -1
                self.hold.add(Node(P(f"M0 0L{X - 120 * q} {Y + 30}", "none", "#5a3620", 3), 120 * q, -10, size=1))
        self.hold.add(*self.legs, Node(more.throne(220, 214, "#8a2433"), size=1.2))
        self.king = None
        if rider:
            self.king = king(0, -38, s=1.12, seated=True, front=(60, -110), back=(-56, -70))
            self.hold.add(self.king)
        if birds:
            for k_, (X, Y) in enumerate(ropes):
                e = Eagle(X, Y, 1.06, 1 if X < 0 else -1, .62 + k_ * .03, k_)
                self.eagles.append(e)
                self.hold.add(e)


def film():
    f = Film("flying-throne", "#1f4a7a")
    ice = [("#dfeaf6", "#a9c8e2", "#6f97bd"), ("#f3e6c0", "#e0c070", "#b08a3a"), ("#e6dff0", "#b7a8d0", "#8573a8")]

    # palaces on the mountain
    s = f.shot(0, 0, 2)
    s.add(sky("day"), sun(280, 180), drift(160, 1, 400, 12), drift(300, .8, 1100, 10, -1))
    s.add(ridge([(-240, 560), (200, 500), (560, 380), (900, 330), (1300, 360), (1860, 500)], .55, 560, 122, None, 7))
    for i, (x, y, w, h, t) in enumerate(((620, 420, 260, 170, .4), (1080, 410, 320, 220, 2.4), (300, 560, 240, 150, 4))):
        s.add(Node(more.castle(-w / 2, 0, w, h, more.TE if i % 2 else more.BL, more.OR, door=True), x, y, sy=.02, o=0, depth=.6, size=1).to(t, .1, o=1).to(t + .1, 1.6, OUT, sy=1))
    s.add(meadow(690))
    a = s.at(1)
    ruler = s.add(king(330, 836, s=1.16))
    ruler.front.hold(.5, 96, -170, .6).hold(a, 80, -220, .5)
    ruler.talk((.5, a - .4))
    demons = [s.add(Div(x, 846, .6, -1, c, d, "#3b2016", "#2a1a12", "#2f7a56" if i else "#8a2433", club=False)) for i, (x, c, d) in enumerate(((900, "#8a6a5a", "#4a3020"), (1180, "#8fa3b5", "#4d5f80"), (1450, "#b58a6a", "#6a4a2a")))]
    for i, d in enumerate(demons):
        stone = extra(rect(-60, -40, 120, 70, "#e2d3b0", INK, 2) + vine(-52, -5, 52, -5, 10, GOLD, 40), 40, 120, 1.2)
        d.front.hand.add(Node(rect(-46, -30, 92, 56, "#e2d3b0", INK, 2), 0, 20, size=.8))
        d.pose(0, (-150, -20), (-150, -20), .01)
        d.stamp(0, s.D, 1.1 + i * .1)
        d.to(0, s.D, LINEAR, x=d.at["x"] - 130)
    s.cam((0, 0, 0, 1.08), (s.D, 0, 30, 1.2))

    # the demons complain
    s = f.shot(0, 2)
    s.add(*cave())
    s.add(fire(800, 840, 190, 150, 8, 2, 30), Node(None, 800, 760, glow=[520, "#f08a2c44"]).swing("s", .05, .8))
    a = s.at(0, .5)
    crew = [s.add(Div(x, 830, .72, fl, c, d, m, "#2a1a12", sk, club=False)) for x, fl, c, d, m, sk in ((230, 1, "#8a6a5a", "#4a3020", "#3b2016", "#8a2433"), (480, 1, "#8fa3b5", "#4d5f80", "#dfe7ee", "#d9762b"), (1360, -1, "#b58a6a", "#6a4a2a", "#5a2416", "#2f7a56"))]
    devil = s.add(Div(1110, 836, .92, -1, "#7d2a24", "#4a1512", "#1b1118", "#1d1826", "#f0c25a", club=False))
    for i, d in enumerate(crew):
        d.pose(0, (-10, -10), (20, -30), .01)
        d.pose(.8 + i * .3, (-40, -70), (20, -30), .7)
        d.head.to(a + i * .2, .4, r=6)
    devil.pose(0, (-20, -20), (30, -40), .01).pose(a, (-110, -20), (30, -40), .7)
    devil.head.swing("y", 4, .4, 0, a, s.D)
    crew[1].pose(s.D - 1.6, (-160, -10), (20, -30), .5)
    s.cam((0, -40, 40, 1.16), (s.D, 50, 40, 1.34))

    # the handsome young man
    s = f.shot(1)
    s.add(sky("day"), Node(None, kids=[sun(1240, 170, 1.2)], depth=1), drift(170, 1, 200, 12), far_hills(None, 430, .35, 5), meadow(640))
    s.add(trees(("blossom", 160, 760, 440), ("cypress", 1480, 750, 340)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    ruler = s.add(king(560, 830, s=1.16))
    visitor = s.add(Person(1700, 830, "#c4382f", "#f0c25a", "diadem", None, s=1.12, flip=-1, front=(60, -130)))
    bunch = extra("".join(flower(x, y, 13, c_, "#f0d078", 6) + P(f"M{x} {y}L0 40", "none", "#3f7a4a", 2.4) for x, y, c_ in ((-24, -20, "#c4382f"), (0, -36, "#e58aa0"), (24, -20, "#7a559c"), (-10, -8, "#2b4fa0"), (12, -6, "#d9762b"))), 6, -30, 1.1)
    visitor.front.hand.add(bunch.to(2.9, .2, o=0))
    visitor.walk(0, 1.8, x=770, pace=.42)
    visitor.lean(1.9, 16, .5).lean(3.2, 0, .5)
    ruler.front.hand.add(extra(bunch.art, 6, -30, 1.1, o=0).to(2.9, .2, o=1))
    ruler.front.hold(2.2, 76, -120, .6).hold(3.4, 40, -120, .6)
    visitor.talk((a, s.D - .4))
    visitor.front.hold(a + .5, 70, -160, .6).hold(c, -70, -240, .7)
    visitor.walk(b, .6, x=860, pace=.3)
    ruler.head.to(c, .8, r=-11)
    s.add(Node(None, 1240, 170, glow=[330, "#ffe9a077"], o=0).to(c, 1, o=1))
    s.cam((0, -60, 60, 1.24), (b, -30, 50, 1.3), (s.D, 90, -10, 1.14))

    # young eagles
    s = f.shot(2, 0, 2)
    s.add(sky("gold"), drift(170, 1, 300, 10))
    s.add(ridge([(-240, 420), (200, 360), (560, 500), (900, 460), (1200, 330), (1860, 260)], .6, 560, 122, None, 7), meadow(690, *SAND, step=96))
    a = s.at(1)
    ruler = s.add(king(300, 836, s=1.14, front=(20, -146)))
    ruler.head.to(0, .1, r=-10)
    ruler.head.swing("r", 4, 3)
    nest_ = extra(P(cr([(-130, 0), (-100, -40), (0, -24), (100, -40), (130, 0), (80, 40), (-80, 40)], True), "#8a5a3c", INK, 2) + "".join(P(f"M{R.uniform(-120, 60):.0f} {R.uniform(-20, 34):.0f}l{R.uniform(40, 70):.0f} {R.uniform(-14, 14):.0f}", "none", "#5a3620", 2) for _ in range(26)), 1010, 840)
    birds = [Eagle(940 + i * 70, 800 - (i % 2) * 16, .34, 1 if i % 2 else -1, .5 + i * .06, i, size=1) for i in range(4)]
    for i, e in enumerate(birds):
        s.add(e.to(a + 2.4 + i * .3, 3, SOFT, s=.92, x=700 + i * 210, y=430 - (i % 2) * 110))
    s.add(nest_)
    man = s.add(Person(620, 840, "#8a5a3c", "#2f7a56", "cap", "#4a3626", s=1.08, front=(50, -130)))
    man.front.hand.add(leg())
    man.walk(a, 1, x=780, pace=.4)
    man.front.hold(a + 1, 100, -160, .5).shake(a + 1.6, s.D, 8, .8)
    s.cam((0, -60, 60, 1.22), (a + 1, 60, 60, 1.25), (s.D, 40, 0, 1.08))

    # the throne is ready
    s = f.shot(2, 2)
    s.add(sky("day"), sun(260, 170), drift(170, 1, 900, 10), far_hills(None, 470, .35, 45), meadow(660))
    s.add(trees(("cypress", 80, 760, 330), ("cypress", 1540, 760, 330)))
    a, b = s.at(1), s.at(2)
    seat_ = s.add(FlyingThrone(800, 790, 1, birds=False, rider=False))
    for i, q in enumerate((0, 1)):
        seat_.legs[q].at.update(o=0, y=-300)
        seat_.legs[q].to(a + i * .6, .7, o=1, y=-446)
    ruler = s.add(king(330, 836, s=1.12))
    ruler.walk(b + .6, 1.1, x=560, pace=.38)
    ruler.hide(b + 1.8, .4)
    sat = king(0, -38, s=1.12, seated=True, front=(60, -110), back=(-56, -70), o=0)
    seat_.hold.add(sat.show(b + 1.9, .4))
    sat.front.hand.add(extra(P("M-16 -22H16Q14 2 3 6V18H12V22H-12V18H-3V6Q-14 2 -16 -22Z", "#c4382f", GOLD, 2), 0, -4))
    for k, (X, Y, fx) in enumerate(((550, 560, -300), (1050, 560, 1900), (510, 770, -260), (1090, 770, 1860))):
        e = Eagle(fx, 200, 1.06, 1 if X < 800 else -1, .62 + k * .03, k)
        s.add(e.to(b - 1 + k * .25, 1.7, OUT, x=X, y=Y))
        q = 1 if X > 800 else -1
        s.add(Node(P(f"M0 0L{X - 800 - 120 * q} {Y - 780 + 20}", "none", "#5a3620", 3), 800 + 120 * q, 780, o=0, size=1).to(b + 1, .4, o=1))
    s.cam((0, 0, 10, 1.1), (a, 0, -20, 1.06), (s.D, 0, 30, 1.14))

    # up
    s = f.shot(3, 0, 1)
    s.add(sky("day"))
    s.add(ridge([(-240, 700), (200, 600), (560, 700), (900, 640), (1200, 720), (1860, 620)], 1, 420, 122, None, 5).to(0, s.D, IN, y=560))
    for i, (x, y, z) in enumerate(((260, 200, 1.3), (1300, 60, 1.5), (700, -200, 1.2), (150, -420, 1.6), (1250, -560, 1.7), (650, -820, 1.5))):
        s.add(Node(cloud(0, 0, 1, 1 if i % 2 else -1), x, y, s=z, size=1.4).to(0, s.D, IN, y=y + 1150))
    fly = s.add(FlyingThrone(800, 1050, .92))
    fly.to(0, 2.4, OUT, y=690).swing("x", 18, 3.4).hold.swing("r", 3, 2.6)
    fly.king.front.hold(1.6, 70, -190, .6)
    fly.king.head.to(1.6, .6, r=-8)
    s.add(Node(cloud(0, 0, 1), 250, -300, s=2.2, size=2, o=.95).to(1, s.D - 1, IN, y=1100), Node(cloud(0, 0, 1, -1), 1350, -700, s=2.4, size=2, o=.95).to(1, s.D - 1, IN, y=900))
    s.cam((0, 0, 0, 1.02), (s.D, 0, 0, 1.08))

    # tired, and down
    s = f.shot(3, 1, 4)
    a, b = s.at(1), s.at(2)
    s.add(sky("storm"))
    for i, (x, y, z) in enumerate(((300, 700, 1.7), (1300, 640, 1.9), (800, 830, 1.8))):
        s.add(Node(cloud(0, 0, 1, 1 if i % 2 else -1, "#dfe7ee", "#5d7da3"), x, y, s=z, size=1.6).swing("x", 20, 6, i * .3).to(b, 1.6, IN, y=y - 1500))
    wood = Node(None, 0, 900, kids=[Node(field(L, 700, L + WIDE, 1000, 60, 1) + "".join(cypress(L + i * 150, 760 + (i % 3) * 30, 330 + (i * 37) % 90) for i in range(14)), size=.8), Node("".join(blossom(L + 90 + i * 300, 860, 330, seed=i + 2) for i in range(7)), size=.8)])
    ground_ = Node(rect(L, 760, WIDE, 600, "#9dc08c", INK, 1.6), 0, 900, size=.5)
    s.add(ground_.to(b, 2, IN, y=0), wood.to(b, 2, IN, y=0))
    fly = FlyingThrone(800, 640, .92)
    s.nodes.insert(-1, fly)
    fly.swing("y", 22, 1.7, 0, 0, b)
    for i, e in enumerate(fly.eagles):
        e.to(a + i * .2, 1.4, y=e.at["y"] + 90, r=(18 if i % 2 else -18))
    fly.hold.swing("r", 5, 1.3, 0, a, b)
    fly.king.front.hold(a, 60, -190, .5)
    fly.king.back.hold(a, -70, -190, .5)
    fly.king.talk((b, b + 2))
    fly.hold.to(b, 2, IN, r=-34)
    fly.to(b, 2, IN, y=830, x=880)
    s.add(Node(None, 0, 0, o=0, dust=dict(n=70, box=[-100, 900, 1700, 1300], vy=-1300, life=.7, size=[2, 4], colors=["#ffffff99"])).to(b, .4, o=1).to(b + 1.8, .2, o=0))
    s.add(Node(None, 0, 0, dust=dict(n=90, box=[-100, -200, 1700, 700], vy=420, vx=-60, life=1.3, size=[1.6, 3], colors=["#cfe0f0aa"]), o=0).to(.3, .6, o=1).to(b, .5, o=0))
    s.add(flash(b + 2, .7), Node(None, 880, 800, o=0, dust=dict(n=50, box=[-240, -60, 240, 40], vy=-90, sway=40, life=1.3, size=[8, 24], colors=["#e8cfae99", "#5f8f5799"])).to(b + 1.95, .1, o=1).to(b + 3.2, .8, o=0))
    s.cam((0, 0, 20, 1.08), (b, 0, 20, 1.14), (b + 2, 0, 40, 1.1), (s.D, 30, 60, 1.3))

    # ashamed
    s = f.shot(3, 4)
    wood_ = trees(("cypress", 60, 760, 420), ("cypress", 220, 740, 360), ("blossom", 420, 750, 380), ("cypress", 1180, 740, 380), ("blossom", 1400, 760, 420), ("cypress", 1560, 750, 400))
    s.add(sky("dusk"), far_hills(None, 430, .35, 55), meadow(650, "#b9cf9c", "#7f9f74"), wood_)
    s.add(Node(more.throne(220, 214, "#8a2433"), 1010, 800, r=62, size=1.2), Node(P("M0 0L20 -330", "none", GOLD, 7), 1200, 850, r=-64, size=1.1), Node(P("M0 0L-150 -270", "none", GOLD, 7), 760, 860, r=-30, size=1.1))
    for i, (x, y) in enumerate(((300, 300), (1350, 260))):
        s.add(Eagle(x, y, .6, 1 if i else -1, .6, i).to(0, s.D, LINEAR, x=x + (900 if i else -900), y=60))
    ruler = s.add(king(740, 846, s=1.14, seated=True, front=(20, -148), back=(4, -140)))
    ruler.head.to(.2, .8, r=17)
    ruler.hold.swing("r", 1.4, 1.5)
    s.cam((0, 0, 50, 1.2), (s.D, -30, 90, 1.55))

    # the heroes find him
    s = f.shot(4, 0, 3)
    s.add(sky("dawn"), sun(1240, 190), drift(170, 1, 300, 12), far_hills(None, 430, .35, 55), meadow(650), wood_)
    a, b = s.at(1), s.at(2)
    ruler = s.add(king(960, 846, s=1.12, seated=True, front=(20, -148), back=(4, -140), flip=-1))
    ruler.head.at["r"] = 15
    men = [rostam(-100, 836, s=1.16), soldier(-240, 820, 1, s=1.06), soldier(-370, 836, 3, s=1.06)]
    old = Person(20, 830, "#2b4fa0", "#8a2433", "helmet", "#f7f3ea", s=1.12)
    s.add(*men, old)
    for i, m in enumerate((old, *men)):
        m.walk(0, a - .1, x=(660, 500, 370, 250)[i], pace=.42)
    old.talk((a, s.D - .4))
    old.front.hold(a, 92, -160, .6).hold(b, 84, -190, .4).shake(b + .5, b + 3, 12, .5).hold(b + 3.2, 40, -240, .6)
    men[0].head.to(b, .6, r=8)
    ruler.head.to(a, .5, r=2).to(b + .5, .8, r=17)
    s.cam((0, -40, 50, 1.14), (s.D, 10, 80, 1.42))

    # forty days
    s = f.shot(4, 3)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28", night=True))
    s.add(rug(800, 640, 700, 170, "#14504f", "#1a3277"), candle(520, 720, 1.1), candle(1080, 720, 1.1))
    a = s.at(1)
    ruler = s.add(king(800, 820, s=1.2, seated=True, front=(60, -170), back=(44, -166)))
    ruler.head.at["r"] = 12
    ruler.lean(1, 22, .9).lean(2.6, 0, .9).lean(4, 22, .9).lean(5.5, 0, .9)
    s.wash("#ffe9a0", (0, 0), (a + 2.5, 0), (s.D, .16))
    s.add(Node(None, 800, 250, glow=[620, "#fff0b066"], o=0).to(a + 1.5, 2, o=1))
    ruler.head.to(6, .8, r=-6) if s.D > 7 else None
    s.cam((0, 0, 60, 1.3), (s.D, 0, 40, 1.12))
    return f
