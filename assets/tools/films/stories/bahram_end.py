"""The end of Bahram Chubin among the Turks."""
from bahram_chubin import bahram, turk
from bahram_chubin import rides as black_rides
from cast import *
from gordieh import gordieh, khaqan
from khosrow_child import fur
from kalila import hoard
from rostam_born import bed, quilt
from sets import *
from shirin import carry, cup, khosrow, table, tears
from stage import Film

FLINT = [("#a9a6bd", "#55516b", "#24222f"), ("#8f9bb0", "#434c62", "#1d2230"), ("#a898ac", "#51445c", "#251c2c")]
STAND = dict(front=(30, -110), back=(-26, -106))
LADY = dict(female=True, step=14, motif="#fbf0dc", **STAND)


def rides(x, y, **k):
    """Bahram on his white horse with the black spots."""
    h = black_rides(x, y, **{"s": .76, "col": "#f3ece0", "mane": "#17131d", **k})
    spots = "".join(P(cr([(X - a, Y), (X, Y - e), (X + a, Y - 3), (X + 4, Y + e)], True), "#3b2f3a", "none", 0) for X, Y, a, e in ((-110, -20, 26, 20), (-130, 24, 18, 14), (104, -28, 20, 22), (112, 30, 22, 16), (160, -90, 12, 18), (150, -20, 16, 20), (190, -110, 10, 18), (-150, -24, 16, 14)))
    h.hold.kids.insert(h.hold.kids.index(h.body) + 1, Node(spots, size=.9))
    return h


def queen(x, y, **k):
    return Person(x, y, "#e6bf73", "#2b4fa0", "diadem", **{"s": 1.08, **LADY, **k})


def lost(x, y, **k):
    """The daughter whom the beast took."""
    return Person(x, y, "#7a559c", "#f3e3b8", "diadem", **LADY, **k)


def bride(x, y, **k):
    return Person(x, y, "#a8396b", "#f3a9c0", "veil", **{"hatc": "#fbf6ea", "s": 1.04, **LADY, **k})


def kharrad(x, y, **k):
    return Person(x, y, "#5b3a6a", "#d9c3a0", "turban", "#f7f3ea", **{"s": 1.1, "motif": "#e6bf73", "hatc": "#2f7a56", **STAND, **k})


def qolun(x, y, **k):
    """The poor old man in his black sheepskin."""
    p = Person(x, y, "#7a6a55", None, "cap", "#e9e4dc", **{"s": 1.04, "motif": "#5a4a3a", "hatc": "#2b2630", "skin": "#e0bd98", **STAND, **k})
    skin = fur([(-34, -170), (-14, -184), (16, -184), (34, -170), (32, -106), (42, -50), (4, -38), (-40, -50), (-32, -106)])
    for a, b in (("#c9a06f", "#2b2630"), ("#7a5230", "#4a4452"), ("#f3e2c2", "#6b6478")):
        skin = skin.replace(a, b)
    p.hold.kids.insert(2, Node(skin, size=1.3))
    return p


def seal():
    """The Khaqan's seal in red clay, on a ribbon."""
    return Node(P("M-7 -4L-12 -30M7 -4L12 -30", "none", GOLD, 4) + C(0, 8, 15, "#c4382f", INK, 1.5) + C(0, 8, 10, "none", "#f0c25a", 2) + P("M-4 12L0 2L4 12Z", "#f0c25a"), size=2)


def pomegranate(x=0, y=0):
    return C(x, y, 13, "#c4382f", INK, 1.4) + P(f"M{x - 5} {y - 12}l-2 -8l5 4l2 -5l3 5l5 -4l-2 8Z", "#c4382f", INK, 1)


def turk_rides(x, y, n=0, **k):
    robe, cap_ = (("#1b3a3a", "#d9762b"), ("#8a5a3c", "#c4382f"), ("#5d5580", "#c98f28"))[n % 3]
    _, trousers, col, cloth_ = COATS[n % 4]
    return Horse(x, y, **{"flip": -1, "col": col, "cloth": cloth_, "mane": mix(col, "#000000", .45), "robe": robe, "trousers": trousers, "hat": "cap", "hatc": cap_, "beard": "#241914" if n % 2 else None, "front": (98, -160), **k})


class LionApe(Node):
    """The yellow beast with the two black locks: .head turns on the neck, the locks swing."""

    def __init__(self, x, y, s=1, flip=1, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        c, k, r, big = "#e3a13c", "#1d1826", random.Random(4), max(.9, s)
        o = union([rib([(-20, -190), (-10, -90), (20, -6)], [40, 28, 20]), rib([(-120, -90), (-60, -60), (-84, -4)], [48, 34, 20]), cr([(-170, -60), (-160, -140), (-90, -210), (10, -250), (90, -230), (96, -160), (40, -110), (-40, -60), (-110, -30)], True), rib([(50, -190), (100, -100), (92, -6)], [44, 31, 22])], c, 2)
        o += "".join(P(f"M{r.uniform(-140, 40):.0f} {r.uniform(-200, -80):.0f}q5 9 -2 16", "none", "#a8662a", 1.8) for _ in range(34))
        o += "".join(P(rib([(X + j, -10), (X + j + 10, 6), (X + j + 20, 8)], [7, 6, 0], 8), k, "#6b5f78", 1) for X in (96, 24, -80) for j in (-16, -2, 12))
        o += P(cr([(56, -226), (110, -240), (140, -196), (120, -140), (80, -130), (56, -170)], True), k, INK, 1.6)
        tail = P(rib([(0, 0), (-56, 0), (-66, -80), (-20, -136), (16, -160)], [13, 13, 11, 9, 7], 30), c, INK, 1.8) + C(16, -160, 14, k, INK, 1.2)
        h = C(66, -318, 20, k, INK, 1.5) + C(158, -322, 20, k, INK, 1.5) + P(cr([(58, -262), (64, -316), (112, -336), (160, -318), (170, -266), (148, -212), (108, -200), (74, -214)], True), c, INK, 2)
        h += P(cr([(92, -250), (130, -262), (176, -246), (180, -216), (150, -190), (108, -196), (90, -220)], True), "#3a3346", INK, 1.6) + P("M140 -256L166 -254L154 -240Z", k, "#a99bc0", 1.6)
        h += P("M102 -228Q142 -214 176 -230Q170 -190 136 -190Q108 -194 102 -228Z", "#c4382f", INK, 1.5) + "".join(P(f"M{X} -225l5 14l6 -13Z", "#fff", INK, .9) for X in (110, 126, 144, 160)) + P("M116 -196l5 -12l5 13ZM146 -194l5 -12l5 10Z", "#fff", INK, .9)
        h += "".join(C(X, -280, 11, "#fff6c8", INK, 1.4) + C(X + 3, -279, 4.6, "#c4382f") + C(X + 3, -279, 2.2, "#111") for X in (100, 146)) + P("M82 -302L114 -290M168 -302L138 -290", "none", INK, 5)
        self.hold = Node(None)
        self.head = Node(G(h, "translate(-100 220)"), 100, -220, size=big)
        for i, q in enumerate(([(108, -338), (62, -338), (40, -290), (46, -220), (30, -150), (44, -90)], [(116, -338), (168, -340), (192, -290), (186, -220), (202, -150), (190, -96)])):
            X, Y = q[0]
            lock = P(rib(q, [8, 10, 10, 9, 9, 8], 40), k, "#6b5f78", 1.4) + "".join(P(f"M{a - 10:.0f} {e - 5:.0f}q10 11 20 0", "none", "#8f86a6", 1.8) for a, e in sample(q, 19)[1:-1]) + C(*q[-1], 10, "#c4382f", INK, 1.3) + P(rib([q[-1], (q[-1][0] - 6, q[-1][1] + 20), (q[-1][0] + 4, q[-1][1] + 44)], [7, 12, 0]), k, "#6b5f78", 1.2)
            self.head.add(Node(G(lock, f"translate({-X} {-Y})"), X - 100, Y + 220, size=big).swing("r", 4, 1.9, i * .3))
        self.body = Node(o, size=big).swing("sy", .012, 2.4)
        self.hold.add(Node(tail, -140, -90, size=big).swing("r", 9, 2.1), self.body, self.head.swing("r", 2.5, 2.7))
        self.add(self.hold)

    def roar(self, t0, t1):
        self.head.to(t0, .25, r=-15).swing("r", 5, .3, 0, t0, t1).to(t1, .5, r=0)
        return self

    def walk(self, t, dur, x=None, y=None, pace=.8, ease=LINEAR):
        self.to(t, dur, ease, **{k: v for k, v in dict(x=x, y=y).items() if v is not None})
        self.hold.swing("r", 3, pace, 0, t, t + dur).swing("y", -10, pace / 2, .2, t, t + dur)
        return self


def splash(x, y, w=260, **k):
    return Node(None, x, y, dust=dict(n=70, box=[-w / 2, -20, w / 2, 10], vy=-150, sway=30, life=.9, size=[3, 8], colors=["#dfeaf3", "#8fb8d6", "#ffffff"]), **k)


def film():
    f = Film("bahram-end", "#7a2a4a")
    steppe = [far_hills([ROCK[4], ROCK[2]], 440, .35, 5), meadow(650, "#c9d69c", "#94a86a")]
    green = [far_hills(None, 430, .35, 14), meadow(650)]
    black = [ridge([(560, 700), (660, 560), (800, 470), (1000, 400), (1250, 340), (1500, 380), (1860, 420)], .95, 470, 116, FLINT, 6)]
    slab = Node("".join(lump(X, Y, W_, H_, FLINT[j]) for X, Y, W_, H_, j in ((1080, 660, 220, 100, 0), (1270, 650, 250, 110, 1))), depth=.95, size=.9)
    pool = Node(P(cr([(-230, 0), (-130, -44), (60, -50), (210, -24), (240, 24), (90, 56), (-130, 48)], True), "#6d9bb8", INK, 1.8) + "".join(P(cr([(-170 + k * 34, -26 + q * 19 + 4 * math.sin(k * 1.4 + q)) for k in range(11)]), "none", "#dfeaf3", 1.6) for q in range(4)), size=1.1)
    court = hall(560, a="#d9762b", b="#1b3a3a", bg="#f0e0c4")
    camp = [Node(more.tent(1080, 740, 1.75, "#d9762b", "#1b3a3a", False), size=.95), rug(1010, 720, 760, 120, "#1b3a3a", "#d9762b"), seat(1100, 770, "#1b3a3a", s=1.08)]

    # the lost battle
    s = f.shot(0, 0, 1)
    s.add(sky("storm"), drift(170, 1, 900, 24), far_hills([ROCK[1], ROCK[3]], 430, .35, 9), meadow(650, *SAND, step=92))
    s.add(flag(1130, 800, 210, "#c4382f", seed=1).to(.3, 1, IN, r=74), flag(1330, 790, 210, "#1a3277", seed=2).to(.7, 1, IN, r=80))
    prize = Node(crown(0, 0, 1.3), 860, 566, size=1.7, o=0)
    man = s.add(rides(1000, 846))
    mates = [s.add(knight(1250 + i * 190, 800 + i * 10, i + 1, s=.56)) for i in range(3)]
    s.nodes.append(s.nodes.pop(s.nodes.index(man)))
    for i, k in enumerate((man, *mates)):
        k.at["sx"] = -1
        k.gallop(0, s.D, x=k.at["x"] - 1050, period=.56)
        k.head.at["r"] = 11
    s.add(prize.to(.8, .1, o=1).to(.8, .8, IN, y=826, x=900, r=-30), dustcloud(1000, 846, 700, n=40).to(0, s.D, LINEAR, x=300))
    s.cam((0, 80, 50, 1.2), (s.D * .5, 0, 50, 1.2), (s.D, -40, 50, 1.26))

    # ten thousand riders to meet him
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(1250, 180), drift(170, 1, 300, 12), *steppe)
    for row in range(3):
        for i in range(6):
            k = s.add(turk_rides(1240 + i * 170 + row * 60, 690 + row * 46, i + row, s=.36 + row * .07))
            k.gallop(0, s.D * .55, x=k.at["x"] - 480, period=.54)
            k.front.hold(s.D * .6 + i * .06, 90, -240, .4)
            k.back.hold(s.D * .6, 40, -120, .4)
            k.rider.to(s.D * .75 + i * .05, .4, r=12)
        s.add(dustcloud(1300, 700 + row * 46, 1000, n=26).to(s.D * .6, 1, o=0))
    man = s.add(rides(-200, 846))
    man.step(0, s.D * .6, x=400)
    man.front.hold(s.D * .7, 72, -96, .5)
    man.rider.to(s.D * .85, .4, r=9)
    s.cam((0, 60, 40, 1.14), (s.D, 0, 50, 1.22))

    # like my own child
    s = f.shot(0, 2)
    s.add(sky("gold"), drift(170, 1, 300, 10), *steppe, *camp)
    a = s.at(1)
    for i, x in enumerate((925, 1370)):
        p = s.add(turk(x, 800, i, s=1.02, flip=-1))
        carry(p, p.front.hand.add(spear(220)).kids[0], 0, 44, -118, .01)
    man = s.add(bahram(130, 836))
    man.walk(0, 1.4, x=572, pace=.45)
    man.lean(1.5, 14, .4).lean(2.6, 0, .4)
    sits, lord = s.add(khaqan(1100, 729, flip=-1, seated=True)), s.add(khaqan(1100, 776, flip=-1, o=0, front=(40, -104), back=(-34, -100)))
    sits.hide(.9, .2)
    lord.show(.8, .2)
    lord.walk(1.1, 1.6, x=742, y=836, s=1.2, pace=.45)
    lord.front.hold(2.8, 98, -204, .5).shake(3.3, a - .1, 11, .5).hold(a + .4, 104, -150, .5)
    s.add(Node(None, 625, 590, o=0, dust=dict(n=18, box=[-20, -20, 20, 20], vx=-24, vy=26, sway=10, life=1, size=[3, 8], colors=["#d9b98ccc"])).to(3.2, .3, o=1).to(a - .2, .4, o=0))
    lord.back.hold(a + .4, 70, -126, .6)
    lord.talk((a, s.D - .2))
    man.front.hold(a + .7, 84, -120, .5)
    man.lean(a + 1.6, 5, .5)
    s.cam((0, 0, 50, 1.14), (2.8, -90, 50, 1.3), (s.D, -130, 50, 1.5))

    # the lion-ape
    s = f.shot(1, 0, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 12), *green, *black)
    a = s.at(1)
    beast = LionApe(1480, 600, .95, -1)
    beast.walk(.2, 2.4, x=1180, y=628)
    beast.roar(2.8, a)
    beast.roar(a + 3.4, s.D - .4)
    s.add(beast, slab)
    poor = s.add(Horse(420, 800, .5, 1, "#8a5a3c", "#c4382f", "#3b2016"))
    poor.rear(2.8, -24, .4, .4)
    poor.to(a + .5, .3, sx=-1)
    poor.gallop(a + .8, 2, x=-400)
    s.cam((0, 0, 50, 1.14), (a, 60, 30, 1.2), (a + 2, 250, 0, 1.6), (s.D, 280, 0, 1.75))

    # the daughter in the meadow
    s = f.shot(1, 2, 3)
    s.add(sky("dawn"), *green, trees(("blossom", 230, 760, 420), ("cypress", 420, 740, 300)))
    s.add(petals(500, 260, 1100, 22), *black)
    beast = LionApe(1500, 560, .8, -1)
    beast.walk(.3, s.D * .5, x=1040, y=660)
    s.add(beast)
    girl = s.add(lost(520, 826))
    girl.at["sx"] = -1
    girl.front.hold(.2, 74, -56, .5).hold(1.4, 34, -124, .6)
    girl.lean(.2, 12, .5).lean(1.3, 0, .5)
    girl.front.hand.add(Node(flower(0, -4, 13, "#c4382f", "#f9d35c", 6) + P("M0 6v20", "none", "#2f6239", 3), size=1.6))
    n = s.D * .56
    girl.turn(n, 1)
    girl.back.hold(n + .2, -70, -170, .3)
    beast.roar(n, s.D)
    girl.to(n + 1, .4, o=0)
    s.add(Node(wash="#0d0b1a", o=0).to(n + .5, .6, o=.93).to(n + 1.5, .5, o=.35))
    left = Node(crown(0, 0, 1.1), 540, 766, r=-24, size=1.6, o=0, kids=[Node(None, glow=[120, "#fff0b088"])])
    s.add(left.to(n + 1.1, .1, o=1))
    beast.to(n + 1, .3, o=0)
    s.cam((0, -60, 50, 1.24), (n, 0, 50, 1.2), (s.D, -90, 80, 1.5))

    # avenge my child
    s = f.shot(1, 3)
    s.add(*court, rug(800, 620, 1000, 230, "#1b3a3a", "#c4382f"), seat(1190, 742, "#1b3a3a", s=1.12))
    a = s.at(1)
    lord = s.add(khaqan(1190, 700, flip=-1, seated=True))
    for i, x in enumerate((210, 340)):
        s.add(turk(x, 800, i + 1, seated=True, s=1, front=(50, -80))).front.hold(.5 + i * .4, 24, -122, .6)
    s.add(table(950, 846, .95), extra(scenes.fruit(0, 0), 950, 782, 1.05))
    man = s.add(bahram(760, 832, seated=True, flip=-1, s=1.2, front=(56, -84), back=(-46, -66)))
    his = cup()
    man.front.hand.add(his)
    carry(man, his, 0, 44, -108, .01)
    carry(man, his, 1.6, 70, -70, .6)
    his.to(a - .3, .2, o=0)
    lady_ = s.add(tears(queen(-80, 826, front=(20, -124)), a - .6, s.D))
    lady_.walk(0, a - 1, x=520)
    lady_.talk((a, s.D - .3))
    lady_.front.hold(a - .2, 88, -140, .4).hold(s.at(2), 60, -150, .5)
    lady_.back.hold(s.at(2), 46, -144, .5)
    lady_.lean(s.at(2) - .2, 13, .6)
    s.add(thought(650, 285, portrait("diadem", None, True, s=1.1), t=a - .9, s=.85))
    man.head.to(a, .5, r=-9)
    man.front.hold(a + 1.4, 10, -104, .5)
    lord.head.to(a, .6, r=14)
    s.cam((0, -20, 50, 1.16), (a, -120, 50, 1.3), (s.D, -140, 50, 1.36))

    # alone to the black mountain, and the beast in the spring
    s = f.shot(2, 0, 2)
    s.add(sky("dawn"), sun(330, 330, .9).to(0, 6, y=230), *green, *black)
    a = s.at(1)
    man = s.add(rides(-180, 846, s=.68))
    carry(man, man.front.hand.add(spear(230)).kids[0], 0, 80, -190, .01)
    man.step(0, a + .6, x=430)
    pit = Node(pool.art, 1070, 810, size=1.1)
    beast = LionApe(1070, 690, .72, -1)
    beast.hold.at.update(r=180, y=-120)
    beast.hold.swing("r", 20, 1.1, 0, 0, a + .8)
    beast.hold.to(a + .8, .5, r=360, y=0)
    beast.to(a + .8, .5, y=800)
    beast.walk(a + 1.4, 1, x=900, y=826)
    beast.roar(a + 1.9, s.D)
    s.add(pit, beast)
    s.add(Node(clip("M-260 10H260V80H-260Z", pool.art), 1070, 810, size=1.1).to(a + 1.2, .3, o=0), splash(1070, 800).to(a + 1.3, .4, o=0))
    s.add(splash(0, -60, 200, o=0).to(a + 1.4, .3, o=1).to(a + 3, .6, o=0))
    s.nodes[-1].at.update(x=900, y=720)
    man.rear(a + 2, -16, .4, .4)
    s.cam((0, -110, 50, 1.2), (a - .6, 20, 50, 1.16), (s.D, 40, 50, 1.24))

    # arrows, spear and sword
    s = f.shot(2, 2, 3)
    s.add(sky("red"), *green, *black)
    n = s.D
    beast = s.add(LionApe(1130, 836, .92, -1))
    man = s.add(rides(330, 846))
    tight = bow(0, 0, 90, 1)
    lance, steel = spear(230), blade(170, 1.25)
    lance.at["o"] = 0
    steel.at["o"] = 0
    man.front.hand.add(tight, lance, steel)
    man.front.hold(0, 140, -176, .01)
    man.back.hold(0, 60, -170, .01)
    beast.roar(.05, .9)
    for i in range(4):
        s.add(arrow(.35 + i * .32, 470, 600, 990 + i * 16, 560 + i * 30, .3, stay=False, s=1.5))
        beast.hold.to(.62 + i * .32, .1, x=14).to(.74 + i * .32, .16, x=0)
    b, c = 1.75, n * .6
    tight.to(b, .1, o=0)
    lance.to(b, .1, o=1).to(b + .75, .03, o=0)
    carry(man, lance, b, 66, -262, .3, 92)
    carry(man, lance, b + .55, 150, -170, .18, 92)
    man.back.hold(b, 40, -120, .3)
    thrown = Node(spear(230).art, 450, 590, r=92, o=0, size=1.2)
    s.add(thrown.to(b + .74, .02, o=1).to(b + .76, .28, LINEAR, x=790, y=626).to(b + 1.06, .15, o=0))
    s.add(flash(b + 1.04, .5))
    beast.hold.to(b + 1.05, .2, x=26, r=8).to(b + 1.4, .3, x=0, r=0)
    steel.to(c - .3, .1, o=1)
    man.front.hold(c - .3, 40, -262, .3).hold(c + .5, 150, -130, .2, IN)
    man.gallop(c - .3, .85, x=690, period=.42)
    s.add(flash(c + .62, .6, "#fff0c0", .5))
    beast.hold.to(c + .66, .8, IN, r=-64, y=-40, x=170)
    beast.head.to(c + .7, .6, r=38)
    beast.to(c + 1.1, .9, o=.2)
    s.wash("#1a0d14", (0, 0), (c + .7, 0), (n, .5))
    s.cam((0, -30, 50, 1.16), (b, 0, 50, 1.2), (n, 60, 50, 1.4))

    # the queen's thanks, a wife and an army
    s = f.shot(2, 3)
    s.add(sky("day"), sun(280, 180), drift(170, 1, 900, 10, -1), *steppe)
    a = s.at(1)
    troop = []
    s.add(camp[0])
    for i in range(8):
        k = s.add(turk_rides(1720 + (i % 4) * 170, 752 + i // 4 * 34, i, s=.46))
        carry(k, k.front.hand.add(spear(200)).kids[0], 0, 76, -190, .01)
        troop.append(k)
    man = s.add(bahram(640, 832))
    lady_ = s.add(queen(1300, 830, flip=-1))
    lady_.walk(0, .9, x=850, pace=.3)
    lady_.front.hold(.7, 60, -128, .3)
    man.front.hold(.6, 92, -122, .4).hold(a - .1, 40, -104, .5)
    lady_.lean(1.1, 19, .4).lean(2.1, 0, .4)
    lady_.walk(a, 1, x=1240, y=812, pace=.4)
    lady_.turn(a - .2, 1)
    lady_.turn(a + 1.1, -1)
    lord = s.add(khaqan(1390, 830, flip=-1, front=(80, -118), back=(-34, -100)))
    girl = s.add(bride(1290, 836, flip=-1))
    girl.head.at["r"] = 7
    lord.walk(a, 1.3, x=980, pace=.4)
    girl.walk(a, 1.3, x=870, pace=.4)
    lord.talk((a + 1.2, a + 2.8))
    man.front.hold(a + 1.5, 86, -112, .5)
    girl.front.hold(a + 1.6, 70, -124, .5)
    for i, k in enumerate(troop):
        k.step(a + .9, s.D - a - .9, x=k.at["x"] - 1250, period=.7)
    lord.back.hold(a + 2.9, -80, -170, .5)
    s.add(petals(760, 240, 700, 22, o=0).to(a + 1.2, .6, o=1))
    s.cam((0, -60, 50, 1.3), (a, -40, 50, 1.3), (s.D, 40, 40, 1.16))

    # Khosrow is afraid
    s = f.shot(3, 0, 2)
    s.add(*hall(560, a="#1f6f78", b="#c4382f"), rug(), seat(1120, 742, "#1f6f78", s=1.18))
    a = s.at(1)
    ruler = s.add(khosrow(1120, 698, flip=-1, seated=True, front=(24, -124), back=(-54, -70)))
    ruler.head.to(.4, .6, r=8)
    s.add(thought(800, 288, portrait("helmet", "#1b1420", s=1.2), t=.3, s=.9).to(a + .6, .8, o=0))
    old = s.add(kharrad(720, 826))
    old.lean(a - .4, 14, .4).lean(a + .5, 0, .4)
    ruler.front.hold(a - .2, 100, -150, .5)
    ruler.talk((a - .2, a + 1.6))
    load = camel(300, 846, .98, -1, "#c98f28", False)
    load.hold.add(Node(G(hoard("#7a3b22", 110, 52), "translate(0 -164)"), size=1.4))
    s.add(load)
    boy = s.add(Person(110, 836, "#d9762b", None, "cap", None, hatc="#1f6f78", flip=-1, **STAND))
    old.turn(a + 1.6, -1)
    old.walk(a + 1.9, 2.6, x=470)
    load.walk(a + 2.1, 3, x=-60)
    boy.walk(a + 2.1, 3, x=-260)
    s.cam((0, 160, 50, 1.26), (a, 60, 40, 1.16), (s.D, -110, 50, 1.2))

    # a promise is a promise
    s = f.shot(3, 2, 3)
    s.add(sky("dusk"), drift(170, 1, 300, 10), *steppe, *camp)
    lord = s.add(khaqan(1100, 729, flip=-1, seated=True))
    old = s.add(kharrad(620, 832))
    s.add(Node(hoard("#7a3b22", 140, 66), 820, 846, size=1.3))
    old.front.hold(.1, 92, -90, .4).hold(1.6, 40, -112, .5)
    old.talk((.1, 1.3))
    lord.front.hold(1.2, 100, -160, .3).shake(1.6, 3, 18, .4).hold(3.1, 14, -96, .5)
    lord.talk((1.3, s.D - .3))
    s.add(thought(800, 288, portrait("helmet", "#1b1420", s=1.2), t=1.6, s=.85))
    old.lean(3, 12, .5)
    s.cam((0, 40, 50, 1.22), (s.D, 90, 50, 1.4))

    # pomegranate juice for the sick daughter
    s = f.shot(3, 3, 4)
    n = s.D
    s.add(*court, rug(800, 660, 900, 190, "#7a559c", "#1b3a3a"), bed(1010, 800, 520))
    ill = bride(0, 0, s=.98, front=(20, -112), back=(-20, -106))
    ill.head.shut(0, n * .5)
    s.add(lying(ill, 880, 728, 88).to(n * .55, .3, o=0))
    well = s.add(bride(1090, 756, seated=True, flip=-1, front=(40, -76), back=(-34, -70), o=0))
    well.show(n * .55, .3)
    s.add(quilt(950, 764, 330, 66, "#2f7a56"))
    lady_ = s.add(queen(1330, 822, flip=-1, front=(20, -124)))
    old = s.add(kharrad(620, 832))
    glass = cup(0, 0, 1.3)
    old.front.hand.add(glass)
    carry(old, glass, 0, 50, -112, .01)
    old.walk(0, .8, x=780, pace=.4)
    s.add(table(560, 846, .9), Node(pomegranate(-34, -68) + pomegranate(0, -70) + pomegranate(32, -68) + pomegranate(-14, -90), 560, 846, size=1.5))
    old.lean(.9, 10, .5)
    carry(old, glass, .9, 110, -128, .6)
    glass.to(n * .5, .3, o=0)
    old.lean(n * .5, 0, .5)
    old.front.hold(n * .5, 40, -112, .5).hold(n * .68, 80, -150, .5)
    well.front.hold(n * .6, 60, -130, .6)
    well.head.to(n * .55, .4, r=-6)
    lady_.front.hold(n * .58, 80, -160, .5)
    old.talk((n * .66, n - .3))
    token = seal()
    token.at.update(y=-10, s=2.4)
    s.add(thought(800, 262, token, t=n * .7, s=.95))
    lady_.nod(n * .8, 11, .4)
    s.cam((0, 60, 60, 1.34), (n * .5, 90, 50, 1.3), (n, 70, 40, 1.24))

    # the seal, and a knife
    s = f.shot(3, 4)
    s.add(sky("night"), twinkle(), moonlight(300, 190), far_hills(more.NIGHT, 440, .35, 28), meadow(640, "#8a9a7c", "#5a6f5c"))
    s.add(Node(more.house(1100, 750, 300, 240), size=1), Node(None, 800, 700, glow=[330, "#f9b84c44"]))
    a = s.at(1)
    old = s.add(kharrad(660, 830))
    poor = s.add(qolun(1270, 834, flip=-1))
    poor.walk(0, 1.3, x=890, pace=.55)
    poor.hold.at["r"] = 7
    token, his = seal(), seal()
    his.at["o"] = 0
    old.front.hand.add(token)
    poor.front.hand.add(his)
    carry(old, token, 0, 40, -110, .01)
    carry(old, token, 1.5, 102, -122, .6)
    poor.front.hold(1.7, 104, -122, .6)
    token.to(2.5, .05, o=0)
    his.to(2.5, .05, o=1)
    carry(poor, his, 2.8, 44, -116, .6)
    his.to(a - .2, .3, o=0)
    old.front.hold(2.8, 40, -112, .5).hold(a, 88, -150, .5)
    old.talk((a, s.D - .3))
    old.lean(a, 8, .5)
    knife = Node(P("M-5 0L-3 -50L5 -64L7 0Z", "#dfe7ee", INK, 1.3) + rect(-9, 0, 22, 6, GOLD, INK, 1) + rect(-4, 6, 11, 20, "#7a3b22", INK, 1.2), size=1.8, o=0)
    poor.front.hand.add(knife)
    k = a + (s.D - a) * .4
    knife.to(k, .3, o=1)
    carry(poor, knife, k - .2, 76, -132, .4)
    poor.front.hold(k + 1.3, 22, -100, .6)
    knife.to(k + 1.3, .6, r=knife.now("r") + 160).to(k + 1.7, .3, o=0)
    poor.nod(s.D - 1, 10, .3, False)
    s.cam((0, 40, 50, 1.24), (a, 0, 50, 1.4), (s.D, 10, 60, 1.6))

    # a message for your ear
    s = f.shot(4)
    a, b, c, d = (s.at(i) for i in range(1, 5))
    s.add(*hall(560, a="#a8396b", b="#1a3277", bg="#efe0c8", arch=None, windows=(800, 1420)))
    s.add(Node(P(archp(140, 640, 230, 420), lg("#f0c9b0", "#f9ecc4"), GOLD, 10) + clip(archp(140, 640, 230, 420), field(130, 580, 380, 645, 40, .7)), depth=.95, size=.9), rug(860, 640, 900, 200, "#1a3277", "#a8396b"))
    s.add(table(1220, 836, 1), Node(pomegranate(-34, -68) + pomegranate(32, -68) + C(0, -70, 13, "#f0c25a", INK, 1.4), 1220, 836, size=1.4))
    man = s.add(bahram(980, 830, seated=True, flip=-1, front=(56, -70), back=(-46, -64)))
    fruit_ = Node(pomegranate(), size=1.5)
    man.front.hand.add(fruit_.to(a, .3, o=0))
    man.front.hold(.6, 40, -100, .6).hold(1.8, 60, -74, .6)
    poor = s.add(qolun(-120, 800, front=(30, -96)))
    poor.hold.at["r"] = 8
    poor.walk(a - 1.6, 1.5, x=280, pace=.6)
    poor.talk((a, b - .3))
    poor.front.hold(a, 70, -118, .5).hold(b, 24, -98, .5)
    man.head.to(a, .5, r=4)
    man.talk((b, c - .4))
    man.front.hold(b, 92, -130, .5).shake(b + .5, b + 1.7, 16, .45).hold(b + 2, 50, -72, .5)
    poor.walk(b + 1.2, c - b - 1, x=840, y=836, pace=.6)
    poor.lean(c, 26, .7)
    man.head.to(c, .5, r=9)
    e = c + 1.7
    s.add(flash(e, .6, "#7d1f14", .8))
    man.front.hold(e, 80, -150, .2)
    man.head.to(e, .2, r=-13)
    man.lean(e, -9, .3).lean(d + .6, -20, 1.2)
    man.head.talk((e, e + .8))
    poor.lean(e + .3, 0, .3)
    poor.turn(e + .5, -1)
    poor.walk(e + .8, 2, x=300, pace=.35)
    man.front.hold(d, 16, -90, .5)
    s.wash("#0d0b1a", (0, 0), (e, 0), (d, .3), (s.D, .82))
    s.cam((0, -40, 50, 1.14), (b, -60, 50, 1.18), (c, 90, 60, 1.4), (s.D, 150, 70, 1.6))

    # in his sister's lap
    room = hall(560, a="#a8396b", b="#1a3277", bg="#efe0c8", night=True, arch=None, windows=(330, 1270))
    s = f.shot(5, 0, 6)
    s.add(*room, rug(800, 640, 1000, 220, "#1a3277", "#a8396b"), candle(330, 740, 1), candle(1320, 740, 1))
    a, b, c, d, e = s.at(1), s.at(3), s.at(4), s.at(5), s.D
    runs = s.add(gordieh(-60, 826))
    runs.walk(0, 1.2, x=560, pace=.24)
    runs.hide(1.3, .3)
    sister = s.add(tears(gordieh(560, 812, seated=True, s=1.2, front=(74, -60), back=(-40, -60), o=0), 2.4, b))
    sister.show(1.25, .3)
    man = bahram(0, 0, s=1.16, front=(20, -112), back=(-20, -106))
    s.add(lying(man, 900, 784, -90).to(1.2, .7, x=886, y=768))
    sister.head.to(1.8, .6, r=13)
    sister.talk((a, b - .4))
    sister.front.hold(a, 40, -112, .5).hold(b, 70, -58, .7)
    man.talk((b, d + 1.6))
    s.add(thought(1010, 325, Node(crown(-70, 40, 1.8), size=1.3), Div(40, 96, .36, -1, "#4a3f5a", "#2a2233", "#7a6a8a", club=False), t=b + 1, s=.8, light="#7a3a7a66").to(c + .4, .7, o=0))
    s.add(thought(1010, 290, Node(more.castle(-90, 80, 180, 130, more.TE, more.OR), size=1), t=d + .1, s=.95))
    for i, x in enumerate((1080, 1210, 1340)):
        p = s.add(soldier(x + 420, 812 + (i % 2) * 20, i, s=1.02, flip=-1, front=(24, -118)))
        p.walk(1.6 + i * .2, 1.8, x=x, pace=.45)
        p.head.to(3.6 + i * .2, .5, r=14)
        p.front.hold(d + .8 + i * .15, 18, -146, .5)
        p.lean(d + 1.2 + i * .15, 9, .5)
    s.wash("#0b0f2a", (0, .3), (2, .14), (e, .16))
    s.cam((0, -60, 50, 1.2), (a, -110, 70, 1.44), (d, -60, 60, 1.36), (e, 40, 40, 1.2))

    # the silver coffin
    s = f.shot(5, 6)
    s.add(*room, rug(800, 640, 1000, 220, "#1a3277", "#a8396b"))
    a = s.at(1)
    sister = s.add(gordieh(560, 812, seated=True, s=1.2, front=(74, -60), back=(-40, -60)))
    man = bahram(0, 0, s=1.16, front=(20, -112), back=(-20, -106))
    man.talk((.2, 1.4))
    man.head.shut(2)
    down = s.add(lying(man, 886, 768, -90))
    sister.lean(.1, 17, .4).lean(2.4, 10, .8)
    sister.head.to(.1, .4, r=15)
    s.wash("#0b0f2a", (0, .16), (2, .2), (a - .4, .94), (a + .3, .94), (a + 1, .18), (s.D, .3))
    for p in (sister, down):
        p.to(a - .1, .05, o=0)
    chest = P("M-190 0L-172 -70H172L190 0Z", "#dfe7ee", INK, 2) + vine(-164, -36, 164, -36, 13, "#8793a3", 60, "#8fa3b5") + P("M-180 -70H180V-80H-180Z", "#b9c6d3", INK, 1.6)
    chest += cloth(cr([(-164, -78), (-150, -116), (-60, -122), (80, -118), (150, -108), (166, -78)], True), "#c4382f", "#f0c25a", 18)
    late = [Node(chest, 860, 800, size=1.4, kids=[Node(helmet(0, 0, 1.2), -110, -116, size=1.4)]), candle(625, 815, .95), candle(1100, 815, .95), gordieh(480, 820, "mourning", front=(26, -128), back=(16, -122))]
    late += [soldier(x, 806 + (i % 2) * 18, i, s=1, flip=-1, front=(20, -140)) for i, x in enumerate((1190, 1310, 1420))]
    for p in late:
        p.at["o"] = 0
        s.add(p.to(a - .05, .05, o=1))
    late[3].head.at["r"] = 13
    late[3].front.hold(a + 1.6, 84, -104, .8)
    late[3].lean(a + 1.6, 10, .8)
    for i, p in enumerate(late[4:]):
        p.head.to(a + 1 + i * .2, .5, r=14)
        p.lean(a + 1.4 + i * .2, 8, .6)
    s.cam((0, -90, 70, 1.4), (a - .2, -110, 90, 1.6), (a, 40, 50, 1.2), (s.D, 20, 60, 1.36))
    return f
