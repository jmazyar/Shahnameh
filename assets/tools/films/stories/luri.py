"""The Luris, the travelling musicians."""
from bahram_dragon import BROWN, bahram, hidden, indian, palm, shangol
from cast import *
from sets import *
from stage import Film

MEN = [("#d9762b", "#1f6f78", "#c4382f", None), ("#7a559c", "#f0c25a", "#2f7a56", "#241914"), ("#2f7a56", "#c4382f", "#2b4fa0", "#4a3626")]
WOMEN = [("#a8396b", "#f0c25a", "#f0c25a"), ("#1f6f78", "#e39f8f", "#c4382f")]
PALE = "#ecdcc6"


def luri(x, y, n=0, pale=False, **k):
    robe, coat, hat, beard = MEN[n % 3]
    return Person(x, y, robe, coat, "turban", beard, **{"hatc": hat, "skin": PALE if pale else BROWN, "s": 1.1, "front": (30, -108), "back": (-26, -104), **k})


def lurian(x, y, n=0, pale=False, **k):
    robe, coat, veil = WOMEN[n % 2]
    return Person(x, y, robe, coat, "veil", female=True, **{"hatc": veil, "skin": PALE if pale else BROWN, "motif": "#fbf0dc", "step": 14, "s": 1.04, "front": (28, -108), "back": (-24, -104), **k})


def with_lute(p):
    """Puts a lute in the arms, with the hands on it."""
    y = -72 if p.seated else -120
    p.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, y, .95, r=48))
    p.front.hold(0, 20, y + 2, .01)
    p.back.hold(0, 50, y - 38, .01)
    return p


def strum(p, t0, t1, period=.42):
    p.front.shake(t0, t1, 13, period)
    p.hold.swing("r", 2, period * 4, 0, t0, t1)
    return p


def with_drum(p):
    drum = Node(C(0, 0, 40, "#f3e2c2", INK, 2) + C(0, 0, 46, "none", "#c4382f", 6) + "".join(C(math.cos(k * .785) * 46, math.sin(k * .785) * 46, 5, GOLD, INK, 1) for k in range(8)), 58, -132, size=1.4)
    p.hold.kids.insert(3, drum)
    p.back.hold(0, 40, -96, .01)
    p.front.hold(0, 56, -124, .01)
    return p


def ox(x, y, s=1, flip=1, c="#b5794a", **k):
    o = union([rib([(X, -70), (X + 2, -36), (X, 0)], [17, 11, 9]) for X in (-82, -58, 50, 76)] + [cr([(-104, -90), (-96, -142), (-20, -148), (50, -160), (104, -132), (96, -76), (30, -58), (-70, -58)], True), rib([(88, -120), (124, -138), (140, -150)], [30, 24, 20])], c, 1.8)
    o += P(cr([(120, -180), (150, -186), (186, -158), (198, -134), (184, -122), (140, -134), (122, -154)], True), c, INK, 1.8) + P(cr([(178, -156), (198, -136), (186, -122), (168, -130)], True), "#e8cfae", INK, 1.2) + C(156, -164, 3.6, "#111")
    o += "".join(P(rib([(X, -182), (X - 12, -212), (X + 14, -230)], [9, 7, 0]), "#f3ead8", INK, 1.3) for X in (130, 146)) + P("M122 -172L98 -166L118 -158Z", c, INK, 1.3) + P(rib([(-100, -136), (-122, -100), (-118, -50)], [4, 3, 8]), c, INK, 1.2)
    return Beast(o + P("M100 -110q20 6 32 -10", "none", "#c4382f", 6), x, y, s, flip, **k)


class Dog(Beast):
    """A thin dog of the road; it trots."""

    def __init__(self, x, y, s=1, flip=1, c="#d9b27a", **k):
        o = union([rib([(X, -34), (X + 3, -16), (X, 0)], [9, 6, 5]) for X in (-38, -28, 26, 36)] + [cr([(-48, -44), (-36, -60), (10, -58), (46, -62), (48, -40), (10, -30), (-36, -34)], True), rib([(40, -52), (56, -72), (62, -82)], [16, 13, 12]), cr([(50, -92), (70, -96), (100, -78), (96, -70), (62, -70)], True)], c, 1.5)
        o += P("M56 -92L46 -112L68 -98Z", c, INK, 1.3) + C(74, -86, 2.8, "#111") + C(98, -77, 3.4, "#241914") + P("M52 -66q10 8 20 2", "none", "#c4382f", 5)
        super().__init__(o, x, y, s, flip, **k)
        self.hold.kids.append(Node(P(rib([(0, 0), (-22, -16), (-26, -40)], [6, 5, 1]), c, INK, 1.3), -44, -52, behind=True, size=1.1).swing("r", 14, .5))


def sack(x, y, s=1, **k):
    return Node(P(cr([(-34, 0), (-44, -50), (-14, -90), (14, -90), (44, -50), (34, 0)], True), "#d9b97c", INK, 1.8) + P("M-14 -88q14 10 28 0", "none", "#c4382f", 6) + P("M-10 -90q-8 -16 4 -18q12 4 14 0q8 6 2 18", "#d9b97c", INK, 1.4), x, y, s=s, size=1.2, **k)


def wheat(x0, x1, y0, y1):
    """A field of ripe wheat."""
    o, r = "", random.Random(5)
    for y in range(int(y0), int(y1), 17):
        for x in range(int(x0), int(x1), 19):
            X, Y = x + r.uniform(-8, 8), y + r.uniform(-6, 6)
            o += P(f"M{X:.0f} {Y:.0f}q3 -20 0 -36", "none", "#b98f3a", 2) + P(f"M{X:.0f} {Y - 32:.0f}q-7 -12 0 -24q7 12 0 24Z", "#f0c25a", "#a8743f", 1)
    return Node(o, size=.8, wave=[5, .4, 3, 0, 1, 1], depth=.9)


def wreath():
    """Flowers for the head."""
    return Node("".join(flower(26 * math.cos(q), -36 + 16 * math.sin(q), 9, c, "#f9d35c", 6) for q, c in ((-3.1, "#e58aa0"), (-2.5, "#fff3f0"), (-1.9, "#c4382f"), (-1.3, "#fff3f0"), (-.7, "#e58aa0"), (-.05, "#c4382f"))), 2, -6, size=1.6)


def cup():
    return Node(P("M-13 -22H13L8 4H-8Z", "#a8743f", INK, 1.4), 0, 8, size=1.5)


def poor(x, y, n=0, **k):
    robe, hat, beard, cap = [("#8a7a5a", "cap", "#4a3626", "#a88a5a"), ("#a88a6a", "cap", "#8d8478", "#6a5a4a"), ("#7a6a55", "cap", None, "#c9a06f")][n % 3]
    return Person(x, y, robe, None, hat, beard, **{"hatc": cap, "motif": None, "sash": "#5a4a3a", **k})


def film():
    f = Film("luri", "#6b2a1c")
    palace = hall(560, a="#1f6f78", b="#c4382f")

    # the letter to the governors
    s = f.shot(0, 0, 2)
    s.add(*palace, rug(), seat(800, 742, "#5a1f2b", s=1.2))
    a = s.at(1)
    ruler = s.add(bahram(800, 697, seated=True, s=1.18, front=(56, -80), back=(-54, -70)))
    ruler.talk((.4, a - .2), (a + 1, s.D - .6))
    ruler.front.hold(.4, 70, -170, .6).hold(a, 84, -130, .4)
    folk = Node(None, kids=[noble(-70, 90, 1, s=.56), lady(0, 90, 0, s=.54), noble(66, 90, 3, s=.56)])
    s.add(thought(560, 256, folk, t=.6, s=1.05).to(a + .4, .8, o=0))
    for i, (x, goal) in enumerate(((1060, 1800), (1200, 1900), (420, -300))):
        p = s.add(soldier(x, 822 + i % 2 * 12, i, s=1.06, flip=-1 if x > 800 else 1, front=(40, -120)))
        p.front.hold(a + i * .4, 80, -140, .4).hold(a + 1.2 + i * .4, 40, -120, .4)
        p.front.hand.add(hidden(Node(more.scroll(0, 0, .5), 0, 4, r=-60, size=1.2)).show(a + .6 + i * .5, .2))
        p.turn(a + 1.9 + i * .5, 1 if goal > 0 else -1)
        p.walk(a + 2.1 + i * .5, 2.6, x=goal, pace=.4)
    s.cam((0, 0, 50, 1.3), (a, 0, 50, 1.14), (s.D, 0, 50, 1.2))

    # the land is rich
    s = f.shot(0, 2, 3)
    s.add(sky("day"), sun(1240, 170), drift(160, 1, 300, 14), far_hills(None, 430, .35, 7), Node(more.castle(-40, 640, 300, 240, more.TE, more.OR), depth=.7, size=.8), meadow(630), wheat(330, 1800, 690, 800))
    beast = s.add(ox(-160, 830, 1))
    beast.walk(0, s.D, x=420)
    s.add(poor(100, 838, 2, s=1.04)).walk(0, s.D, x=680)
    for i, x in enumerate((900, 1240)):
        p = s.add(poor(x, 800 + i * 30, i, s=1.02, flip=-1 if i else 1))
        p.front.hand.add(extra(P(cr([(0, 0), (6, -30), (34, -40), (56, -20)]), "none", INK, 7) + P(cr([(0, 0), (6, -30), (34, -40), (56, -20)]), "none", "#c9d3de", 4)))
        p.lean(.1, 22, .1)
        p.front.hold(.1, 80, -60, .1).shake(.2, s.D, 26, 1)
    s.cam((0, -60, 50, 1.14), (s.D, 60, 50, 1.22))

    # the rich and the poor
    s = f.shot(0, 3)
    s.add(sky("dusk"), drift(170, 1, 500, 10), far_hills([ROCK[4], ROCK[2]], 440, .35, 17), meadow(650, "#c9d09c", "#94a56f"))
    s.add(trees(("blossom", 40, 760, 440), ("cypress", 700, 740, 340), depth=1), Node(more.house(1040, 690, 200, 150) + more.house(1420, 700, 240, 170), size=1))
    a, b = s.at(1), s.at(2)
    s.add(rug(360, 740, 700, 110, "#7c1f2c", "#1a3277"), candle(690, 800, .9), candle(20, 800, .9))
    for i, x in enumerate((180, 330, 520)):
        p = s.add(noble(x, 822 + i % 2 * 12, (1, 3, 0)[i], s=1.06, seated=True, hat="none", flip=1 if i < 2 else -1, front=(40, -80), back=(-40, -60)))
        p.head.add(wreath())
        p.front.hand.add(cup())
        for k in range(3):
            p.front.hold(a - 1 + i * .4 + k * 2, 24, -128, .4).hold(a + i * .4 + k * 2, 54, -90, .4)
        p.hold.swing("r", 3, 1.7, i * .3, a, b)
    player = s.add(strum(with_lute(lady(610, 760, 2, s=1, flip=-1)), a - .5, b))
    player.talk((a, b - .3))
    s.add(Node(None, 610, 520, o=0, dust=dict(n=16, box=[-40, 0, 40, 60], vx=-24, vy=-40, sway=24, life=2.6, size=[3, 6], colors=["#ffe9a0", "#f3a9c0"], shape="petal")).to(a, .4, o=1).to(b, .4, o=0))
    for i, x in enumerate((1080, 1230, 1390)):
        p = s.add(poor(x, 832 - i % 2 * 10, i, s=1.08, seated=True, flip=1 if i == 0 else -1, front=(40, -76), back=(-40, -60)))
        p.front.hand.add(cup())
        p.head.to(.3 + i * .2, .5, r=9)
        p.talk((.4 + i * .7, 1.5 + i * .7), (b + 1 + i * 1.4, b + 2.4 + i * 1.4))
        p.back.hold(b + .3 + i * 1.4, -20, -150, .5).hold(b + 2.4 + i * 1.4, -40, -60, .5)
        p.head.to(b + .3, .5, r=-5).to(b + 5, .6, r=10)
    s.cam((0, 330, 50, 1.3), (a - .4, 330, 50, 1.34), (a + 1, -300, 50, 1.3), (b - .4, -290, 50, 1.36), (b + 1, 330, 50, 1.3), (s.D, 330, 60, 1.46))

    # he laughs and sends a rider
    s = f.shot(1, 0, 2)
    a = s.at(1)
    s.add(sky("day"), sun(300, 170), drift(160, 1, 700, 12), far_hills(None, 430, .35, 27), Node(more.castle(-60, 700, 520, 400, more.TE, more.RD, win=((20, 590, 110, 160, ""), (300, 590, 110, 160, ""))), depth=.9, size=.9), meadow(660))
    ruler = s.add(bahram(560, 826, s=1.2))
    ruler.hold.swing("y", 4, .32, 0, .3, a - .2)
    ruler.lean(.3, -8, .4).lean(a - .2, 0, .4)
    ruler.talk((.3, a - .2), (a + .3, a + 1.6))
    ruler.front.hold(.4, 20, -110, .4).hold(a, 90, -150, .5).hold(a + 1.7, 100, -190, .4)
    post = s.add(Horse(880, 850, .78, 1, "#8a5a3c", "#d9762b", "#3b2016", robe="#2b4fa0", trousers="#c98f28", hat="turban"))
    post.back.hold(a + .3, -10, -120, .4)
    s.add(Node(more.scroll(0, 0, .6), 650, 690, o=0, r=-20, size=1.2).show(a, .2).to(a + .7, .7, x=880, y=640).hide(a + 1.5, .2))
    post.gallop(a + 2, s.D - a - 1.9, x=1900)
    s.add(dustcloud(1100, 850, 500, "#e8dfbe77", o=0).to(a + 2.2, .3, o=1))
    s.cam((0, -140, 50, 1.3), (s.D, 80, 50, 1.16))

    # Shangol reads
    s = f.shot(1, 2)
    s.add(*hall(560, a="#d9762b", b="#7a559c"), rug(), seat(1000, 742, "#7a559c", s=1.2))
    a = s.at(1)
    lord = s.add(shangol(1000, 697, s=1.18, flip=-1, seated=True, front=(40, -96), back=(-54, -70)))
    lord.front.hand.add(Node(more.scroll(0, 0, .7), 8, -8, r=20, size=1.3))
    lord.head.to(.2, .4, r=8)
    lord.talk((.3, s.D - 2))
    post = s.add(Person(560, 826, "#2b4fa0", None, "turban", "#241914", s=1.12, hatc="#c4382f"))
    post.lean(.4, 16, .5).lean(1.4, 0, .5)
    wise = s.add(indian(1310, 826, 0, s=1.06, flip=-1))
    wise.nod(a + 1, 12, .4).walk(s.D - 2, 2, x=1700, pace=.4)
    wise.turn(s.D - 2.2, 1)
    band = Node(None, kids=[strum(with_lute(luri(-84, 94, 0, s=.62)), a, s.D), strum(with_lute(luri(0, 94, 2, s=.62)), a, s.D, .46), lurian(84, 94, 0, s=.6, flip=-1, front=(60, -190), back=(-56, -176))])
    s.add(thought(760, 250, band, t=a, s=1.1))
    lord.back.hold(a + .5, -80, -150, .5)
    s.cam((0, 100, 50, 1.3), (a, 0, 40, 1.2), (s.D, 0, 40, 1.26))

    # the Luris set out
    s = f.shot(2, 0, 1)
    s.add(sky("gold"), sun(280, 180), drift(170, 1, 700, 12), far_hills([("#cfe6c0", "#7fb07a", "#3f7a4a"), ("#e2e6b0", "#a9bd6a", "#6f8a3a")], 430, .35, 9), meadow(650, "#d9d9a0", "#a3b36c"), palm(200, 770, 480, depth=.8), palm(1400, 770, 540, depth=.8))
    lord = s.add(shangol(1180, 780, s=1.08, flip=-1))
    lord.front.hold(.3, 80, -210, .4).shake(.8, s.D, 16, .5)
    line_ = [strum(with_lute(luri(500, 836, 1)), 0, s.D), lurian(360, 826, 0), strum(with_lute(luri(210, 840, 2)), 0, s.D, .46), donkey(20, 836, .56), lurian(-150, 830, 1), strum(with_lute(luri(-280, 840, 0)), 0, s.D)]
    for p in line_:
        s.add(p)
        x = p.at["x"] + s.D * 95
        p.step(0, s.D, x=x) if isinstance(p, Horse) else p.walk(0, s.D, x=x, pace=.6)
    s.cam((0, -120, 50, 1.2), (s.D, 0, 50, 1.2))

    # the gifts
    s = f.shot(2, 1)
    s.add(sky("day"), sun(1300, 160), drift(160, 1, 500, 12), Node(more.castle(-180, 700, 560, 400, more.TE, more.RD, win=((-100, 590, 110, 160, ""), (190, 590, 110, 160, ""))), depth=.9, size=.9), meadow(650), trees(("cypress", 1500, 750, 360)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    beast, ass_ = s.add(ox(-60, 790, .92), donkey(-330, 800, .56, load=None))
    ruler = s.add(bahram(270, 826, s=1.2))
    ruler.talk((.3, 2), (a, s.D - .5))
    ruler.front.hold(.3, 80, -150, .5).hold(a, 60, -180, .5).hold(b, 96, -150, .5).hold(c, 70, -190, .5)
    band = [luri(1040, 836, 1, flip=-1), lurian(1160, 822, 0, flip=-1), luri(1280, 840, 2, flip=-1), lurian(1400, 826, 1, flip=-1)]
    for p in band:
        s.add(p)
        p.lean(1 + p.at["x"] * .0004, 14, .5).lean(2.3, 0, .5)
    beast.walk(1.5, 2.6, x=770)
    ass_.step(1.5, 2.6, x=520)
    for i, (x, y) in enumerate(((600, 806), (690, 806), (560, 846), (645, 850), (735, 846))):
        s.add(sack(x, y - 60, .82, o=0).to(3.4 + i * .3, .1, o=1).to(3.4 + i * .3, .35, IN, y=y))
    ruler.back.hold(1.5, -40, -150, .5).hold(a, -34, -100, .5)
    plough = Node(None, kids=[ox(-50, 92, .56), Node(P("M-10 0H-150M-150 0L-196 -60M-130 0L-120 26L-96 4", "none", INK, 9) + P("M-10 0H-150M-150 0L-196 -60M-130 0L-120 26L-96 4", "none", "#8a5a3c", 5), -60, 66, s=.7, size=1.2), poor(-206, 94, 2, s=.62, front=(40, -90))])
    s.add(thought(790, 250, plough.to(c - .4, .6, o=0), Node(None, o=0, kids=[strum(with_lute(luri(-70, 94, 0, s=.62)), c, s.D), poor(20, 94, 0, s=.62, flip=-1), poor(90, 94, 1, s=.6, flip=-1)]).to(c - .1, .6, o=1), t=b - .3, s=1.1))
    plough.to(b, c - b - .4, LINEAR, x=70)
    band[0].nod(b + 1, 10, .4)
    band[2].front.hold(c + .4, 60, -180, .5)
    s.cam((0, 0, 50, 1.1), (a, 20, 50, 1.12), (s.D, 0, 40, 1.18))

    # they eat it all
    s = f.shot(3, 0, 2)
    a = s.at(1)
    s.add(sky("dusk"), drift(170, 1, 400, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 37), meadow(650, "#c9b98c", "#a08a5f"), Node(more.tent(260, 760, .9, more.GR, more.OR) + more.tent(1360, 760, .9, more.PU, more.YE), size=1))
    s.add(sack(560, 750, .8), sack(630, 756, .8))
    s.add(fire(800, 822, 130, 84, 8, 5, 30))
    pot = P(cr([(-76, -70), (-84, -20), (-40, 16), (40, 16), (84, -20), (76, -70)], True), "#4a4560", INK, 2) + P("M-82 -72H82", "none", INK, 10) + P("M-82 -72H82", "none", GOLD, 6)
    s.add(Node(pot, 800, 786, size=1.1), Node(None, 800, 700, dust=dict(n=22, box=[-60, -6, 60, 6], vy=-56, sway=22, life=1.9, size=[8, 20], colors=["#ffffff44"])))
    crew = [luri(480, 836, 1, seated=True), lurian(620, 846, 1, seated=True), luri(1130, 836, 2, seated=True, flip=-1), lurian(985, 846, 0, seated=True, flip=-1)]
    for i, p in enumerate(crew):
        s.add(p)
        p.front.hand.add(Node(P(cr([(-14, 6), (-20, -14), (0, -24), (20, -14), (14, 6)], True), "#e8b86a" if i % 2 else "#b0602c", INK, 1.4), 0, 6, size=1.4))
        t = .2 + i * .2
        while t + .9 < s.D:
            p.front.hold(t, 22, -128, .35).hold(t + .5, 46, -80, .35)
            t += 1.1
    s.cam((0, 0, 60, 1.2), (s.D, 0, 70, 1.34))

    # with pale faces
    s = f.shot(3, 2)
    s.add(*palace, rug(), seat(1060, 742, "#5a1f2b", s=1.2))
    ruler = s.add(bahram(1060, 697, seated=True, s=1.18, flip=-1, front=(56, -80), back=(-54, -70)))
    ruler.head.to(1.4, .4, r=-7)
    ruler.front.hold(1.6, 40, -110, .5)
    for i, p in enumerate((luri(60, 830, 1, True), lurian(-70, 822, 0, True), luri(-200, 836, 2, True), lurian(-330, 826, 1, True))):
        s.add(p)
        p.lean(0, 11, .01)
        p.front.hold(0, 18, -96, .01)
        p.back.hold(0, 0, -92, .01)
        p.head.to(.1, .5, r=8)
        p.walk(0, 2.4, x=p.at["x"] + 640, pace=.8)
    s.cam((0, -20, 50, 1.2), (s.D, 0, 50, 1.3))

    # take to the road
    s = f.shot(4)
    s.add(*palace, rug(), seat(1060, 742, "#5a1f2b", s=1.2))
    a, b = s.at(1), s.at(2)
    ruler = s.add(bahram(1060, 697, seated=True, s=1.18, flip=-1, front=(56, -80), back=(-54, -70)))
    ruler.talk((.2, a - .3), (a, s.D - .5))
    ruler.front.hold(.2, 60, -180, .4).shake(.7, a - .2, 14, .5).hold(a, 84, -130, .5).hold(b + 2, 100, -160, .5)
    ruler.hold.swing("y", 3, .34, 0, a - .2, a + 1.2)
    crew = [luri(700, 830, 1, True), lurian(570, 822, 0, True), luri(440, 836, 2, True), lurian(310, 826, 1, True)]
    for i, p in enumerate(crew):
        s.add(p)
        p.head.at["r"] = 10
        p.lean(.1, 9, .1).lean(b, 0, .8)
        p.head.to(b, .6, r=0)
    for i, p in enumerate((crew[0], crew[2])):
        t = b + 1.4 + i * .3
        p.hold.kids.insert(3, hidden(extra(more.lute(0, 0, 0, 1), 16, -120, .95, r=48)).show(t, .3))
        p.front.hold(t, 20, -118, .4)
        p.back.hold(t, 50, -158, .4)
        p.front.shake(t + .6, s.D, 12, .42)
    ass_ = donkey(0, 96, .4)
    s.add(thought(600, 250, ass_, t=a, s=1.1))
    ass_.step(a, s.D - a)
    s.cam((0, 60, 50, 1.26), (b, -40, 40, 1.2), (s.D, -60, 40, 1.28))

    # on the road by day and by night
    s = f.shot(5)
    n = s.at(1) + (s.D - s.at(1)) * .4
    s.add(sky("day"), sun(1200, 190).to(n - .8, 1.6, y=420, o=0), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c", "#4a76b4")), depth=.15, size=.3, o=0).to(n - .6, 2, o=1), twinkle(40, o=0).to(n, 1.4, o=1), Node(None, 0, 0, o=0, depth=.2, kids=[moonlight(1160, 180)]).to(n, 1.6, o=1))
    s.add(Node(None, depth=.35, kids=[ridge([(L + i * 230, 430 + 80 * math.sin(i * 1.3)) for i in range(17)], 1, 380, 120, None, 5)]).to(0, s.D, LINEAR, x=-330))
    ground_ = Node(None, depth=.85, kids=[meadow(650, "#e8dfae", "#c9c68c")])
    s.add(ground_)
    road = P(cr([(L, 790), (300, 776), (800, 792), (1300, 776), (L + WIDE, 790), (L + WIDE, 880), (800, 890), (L, 876)], True), "#ecd0a0", "#b99762", 1.6)
    s.add(Node(road, size=.8))
    s.wash("#0d1a47", (0, 0), (n - .6, 0), (n + 1.4, .4), (s.D, .4))
    crew = [luri(700, 836, 1), lurian(560, 826, 0), with_drum(luri(1010, 838, 0)), donkey(330, 836, .58), lurian(160, 832, 1), luri(10, 838, 2)]
    with_lute(crew[0]), with_lute(crew[5])
    for i, p in enumerate(crew):
        s.add(p)
        x = p.at["x"] + 260
        p.step(0, s.D, x=x) if isinstance(p, Horse) else p.walk(0, s.D, x=x, pace=.62 + i % 3 * .03)
    for p in (crew[0], crew[5]):
        p.front.shake(.2, s.D, 13, .42)
    crew[2].front.shake(.2, s.D, 22, .4)
    crew[1].talk((.4, s.D - 1))
    crew[4].front.hold(.5, 60, -200, .5).shake(1, s.D, 20, .8)
    crew[4].back.hold(.5, -56, -186, .5)
    for i, (x, y, c) in enumerate(((880, 846, "#d9b27a"), (420, 850, "#8a7a6a"), (1160, 842, "#c98f5a"))):
        s.add(Dog(x, y, .95, 1, c)).walk(0, s.D, x=x + 270, pace=.42)
    s.cam((0, -60, 40, 1.12), (s.D, 90, 50, 1.26))
    return f
