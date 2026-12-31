"""The birth of Shapur, and the ball that found him."""
import episodes
from cast import *
from lonbak import front, room
from sets import *
from stage import Film

CREAM, BLUE = "#fbf0dc", "#2b4fa0"
PONIES = [("#8a5a3c", "#2f7a56", "#3b2016"), ("#5c6a80", "#d9762b", "#2b3344"), ("#2b2630", "#1f6f78", "#0f0c14"), ("#c9a06f", "#7a559c", "#5a3620")]


def ardashir(x, y, old=False, **k):
    """The king; old=True when he is a grandfather."""
    return Person(x, y, "#7a559c", "#c98f28", "crown", "#8d8478" if old else "#3b2016", **{"s": 1.16, **k})


def minister(x, y, **k):
    return Person(x, y, "#2f7a56", CREAM, "turban", "#ffffff", **{"s": 1.12, "front": (34, -108), "back": (-28, -102), **k})


def queen(x, y, **k):
    """Ardavan's daughter."""
    return Person(x, y, "#1f6f78", "#f3a9c0", "veil", female=True, **{"hatc": "#f7f3ea", "motif": CREAM, "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def bride(x, y, **k):
    """Mehrak's daughter."""
    return Person(x, y, "#d9762b", None, "veil", female=True, **{"hatc": "#9cc7a6", "motif": CREAM, "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def shapur(x, y, **k):
    """Shapur when he is grown."""
    return Person(x, y, CREAM, BLUE, "diadem", "#3b2016", **{"s": 1.14, "motif": "#c4382f", **k})


def lad(x, y, **k):
    """One of the hundred boys, off his horse."""
    return Person(x, y, CREAM, None, "turban", None, **{"s": .82, "motif": "#c4382f", **k})


def hormozd(x, y, hat="cap", **k):
    return Person(x, y, "#c4382f", None, hat, None, **{"s": .66, "hatc": "#1f6f78", **k})


def treasurer(x, y, **k):
    return Person(x, y, "#a8396b", "#1f6f78", "turban", "#4a3626", **{"hatc": "#c98f28", "s": 1.06, "front": (30, -108), "back": (-26, -104), **k})


def stick():
    return Node(P("M0 -20V118", "none", INK, 8) + P("M0 -20V118", "none", "#d9a35c", 5) + P(cr([(-5, 112), (5, 112), (38, 116), (38, 130), (0, 128)], True), "#a8562a", INK, 1.6), size=1.3)


def pony(x, y, i=0, rider=True, s=.56, **k):
    """A boy's horse; the boys are all dressed alike."""
    col, cl, mane = PONIES[i % 4] if i >= 0 else ("#c76a3a", "#c4382f", "#7a2f1c")
    who = dict(robe=CREAM, trousers=BLUE, hat="turban", motif="#c4382f", front=(92, -120)) if rider else {}
    h = Horse(x, y, s, col=col, cloth=cl, mane=mane, **who, **k)
    if rider:
        h.rider.at["s"] = .82
        h.front.hand.add(stick())
    return h


def king_horse(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#e9e2d6", "cloth": "#8a2433", "mane": "#8d8478", **k})


def ball(x, y, **k):
    return Node(C(0, 0, 13, CREAM, INK, 2) + P("M-9 -4Q0 6 9 -5", "none", "#c4382f", 2.4), x, y, size=1.8, **k)


def cup():
    return Node(P(cr([(-18, -24), (18, -24), (14, -4), (0, 4), (-14, -4)], True), "#f4c21f", INK, 1.6) + P("M0 2V13M-10 14H10", "none", INK, 5) + P("M-15 -20H15", "none", "#fff3b0", 3), 0, 4, size=1.7)


def shards(x, y, **k):
    bits = "".join(P(f"M{a} {b}l{c} -13l11 15Z", "#f4c21f", INK, 1.4) for a, b, c in ((-34, 0, 9), (-10, 7, 4), (12, -2, 12), (30, 9, 5)))
    return Node(P(cr([(-74, 2), (-30, -12), (30, -10), (80, 4), (34, 18), (-36, 17)], True), "#e9efdc", "#9fb0a0", 1.4) + "".join(C(-50 + (i * 37) % 104, 2 + (i * 5) % 11, 2.6, "#c9a24a") for i in range(16)) + bits, x, y, size=1.5, **k)


def sealed(seal=True, s=1):
    art = more.box(0, 0, 92, 58)
    if seal:
        art += P("M0 -58V0M-46 -29H46", "none", "#f7f3ea", 4) + C(0, -29, 10, "#c4382f", INK, 1.4) + C(0, -29, 5, "none", "#7d1f14", 1.4)
    return Node(art, s=s, size=1.5)


def hen(x, y, c, flip=1, s=1.25):
    h = Node(None, x, y, s=s, sx=flip)
    h.body = Node(episodes.hen(c), size=1.6)
    return h.add(h.body)


def goal(x, y):
    return "".join(rect(x + d - 7, y - 130, 14, 130, "#c4382f", INK, 1.6) + C(x + d, y - 136, 11, GOLD, INK, 1.4) for d in (0, 84))


def polo_field(kind="day"):
    """The field before the castle of the painting."""
    fort = more.castle(-60, 660, 380, 300, "#1f6f78", "#a8396b", win=((0, 520, 70, 100, ""), (250, 520, 70, 100, "")), door=False)
    return [sky(kind), drift(160, 1, 500, 10), far_hills(None, 420, .35, 41), Node(fort + cypress(420, 690, 270) + goal(1390, 690), depth=.85, size=1), meadow(650, "#bcd9a0", "#8fbb80")]


def film():
    f = Film("shapur-birth", "#5b4a1f")
    court = dict(a="#a8396b", b="#1f6f78")
    throne = lambda x, s=1.2: seat(x, 742, "#8a2433", s=s)

    # a new king, and the daughter of the old one
    s = f.shot(0, 0, 1)
    s.add(*hall(560, **court), rug(), throne(860))
    ruler = s.add(ardashir(860, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(Node(crown(0, 0, 1.5), 640, 812, r=-24, size=1.6))
    for i, x in enumerate((1160, 1300)):
        s.add(noble(x, 806 + i * 16, i + 3, flip=-1)).lean(2 + i * .2, 12, .6)
    wife = s.add(queen(120, 830, s=1.12))
    wife.walk(0, 2.6, x=500)
    wife.head.to(2.6, .6, r=13)
    wife.front.hold(3, 20, -146, .7)
    ruler.front.hold(2.4, 100, -130, .7)
    s.cam((0, -40, 50, 1.16), (s.D, -110, 90, 1.34))

    # the poison
    s = f.shot(0, 1, 2)
    s.add(sky("dusk"), drift(170, 1, 900, 9), far_hills([ROCK[0], ROCK[2]], 430, .35, 42), Node(more.castle(980, 690, 620, 380, "#a8396b", "#1f6f78", win=((1050, 540, 90, 130, ""), (1420, 540, 90, 130, ""))), depth=.9, size=.95), meadow(660, "#c9c79a", "#93a07a"), trees(("cypress", 180, 770, 420), ("blossom", 420, 740, 330)))
    wife = s.add(queen(960, 830, s=1.14, flip=-1))
    man = s.add(Person(180, 830, "#33304a", "#5d5a8a", "turban", None, s=1.1, hatc="#d9762b"))
    man.walk(0, 1.7, x=740, pace=.45)
    flask = lambda: Node(P(cr([(-13, 14), (-15, -4), (-5, -14), (-5, -28), (5, -28), (5, -14), (15, -4), (13, 14)], True), "#4f7d2a", INK, 1.5) + rect(-7, -36, 14, 9, "#5a3620", INK, 1.2), 0, 4, size=1.8)
    given = 3.3
    man.front.hand.add(flask().to(given, .1, o=0))
    man.talk((1.8, given))
    man.front.hold(2, 84, -126, .7).hold(given + .3, 40, -106, .5)
    wife.front.hand.add(flask().to(0, .01, o=0).to(given, .1, o=1))
    wife.front.hold(2.6, 82, -122, .6).hold(given + .4, 24, -132, .6)
    wife.back.hold(given + .6, 20, -122, .6)
    wife.head.to(given + .5, .6, r=14)
    wife.turn(s.D - 1, 1)
    s.cam((0, -120, 60, 1.24), (s.D, 30, 100, 1.46))

    # the yellow cup, and the hens
    s = f.shot(0, 2)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 700, 10), far_hills(None, 420, .35, 43), Node(more.castle(-140, 690, 560, 380, "#a8396b", "#1f6f78", win=((-60, 540, 90, 130, ""), (270, 540, 90, 130, ""))), depth=.9, size=.95), meadow(660), trees(("blossom", 1440, 750, 400)))
    a, b = s.at(1), s.at(2)
    horse = s.add(king_horse(1480, 846, flip=-1))
    horse.step(0, 1.6, x=1330)
    wife = s.add(queen(260, 826, s=1.12))
    ruler = s.add(ardashir(1120, 830, flip=-1))
    ruler.walk(0, 1.6, x=930)
    wife.walk(.3, 2.1, x=690, pace=.34)
    glass = cup()
    wife.front.hold(.1, 70, -122, .2)
    wife.front.hand.add(glass.to(4.2, .05, o=0))
    wife.talk((2.4, 4))
    wife.front.hold(3.1, 92, -128, .6).hold(4.4, 30, -112, .6)
    held = cup()
    held.at["o"] = 0
    ruler.front.hand.add(held.to(4.2, .05, o=1).to(a, .05, o=0))
    ruler.front.hold(3.4, 92, -128, .7).hold(4.6, 66, -140, .6).hold(a + .1, 80, -150, .3).hold(b, 90, -90, .6)
    fall = cup()
    fall.at.update(x=870, y=680, s=1.16, o=0)
    s.add(fall.to(a, .04, o=1).to(a + .04, .5, IN, y=794, r=110).to(a + .56, .04, o=0))
    s.add(shards(870, 804, o=0).to(a + .54, .08, o=1))
    wife.walk(a + .6, .7, x=600, pace=.3)
    wife.front.hold(a + .5, 16, -150, .4)
    wife.back.hold(a + .5, 4, -140, .4)
    wife.hold.swing("x", 1.6, .22, 0, a + 1.2, s.D)
    ruler.head.to(a + .7, .4, r=12).to(b + 2.4, .4, r=-2)
    ruler.walk(a + 1, .9, x=1110, pace=.4)
    for i, (x, c, d) in enumerate(((760, "#fbf6ea", 1), (830, "#a8562a", 1), (925, "#c98f28", -1), (985, "#fbf6ea", -1))):
        h = s.add(hen(x - d * 460 if d > 0 else x + 460, 800 + (i % 2) * 18, c, d))
        t = a + 1 + i * .15
        h.to(t, b - t, LINEAR, x=x).swing("y", -7, .24, i * .2, t, b)
        for k in range(3):
            h.body.to(b + k * .55 + i * .08, .2, r=34).to(b + k * .55 + i * .08 + .24, .2, r=0)
        h.body.to(b + 2 + i * .22, .5, IN, r=-96, y=-10)
    s.cam((0, 0, 60, 1.18), (a, 60, 70, 1.24), (b, 90, 120, 1.46), (s.D, 80, 125, 1.5))

    # "I am carrying his child"
    s = f.shot(1, 0, 2)
    s.add(*hall(560, night=True, **court), rug(), throne(1060), candle(1330, 730, 1.1))
    a = s.at(1)
    ruler = s.add(ardashir(1060, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    ruler.talk((.2, a - .3))
    ruler.front.hold(.3, 104, -150, .5).shake(.9, a - .6, 12, .4).hold(a, 56, -84, .6)
    old = s.add(minister(690, 830))
    wife = s.add(queen(440, 830, s=1.12))
    old.head.to(1, .6, r=10)
    old.turn(a - .4, -1)
    wife.talk((a, s.D - .2))
    wife.front.hold(a - .2, 30, -104, .5)
    wife.back.hold(a - .2, 18, -92, .5)
    wife.hold.swing("x", 1.5, .24, 0, 1, s.D)
    s.add(thought(440, 262, Node(more.baby(0, 0), size=1.4).swing("r", 4, 2.2), t=a + .5, s=.8))
    old.front.hold(a + 1.8, 20, -140, .6)
    s.cam((0, 160, 70, 1.28), (a, 40, 60, 1.18), (s.D, -170, 70, 1.3))

    # he hides her
    s = f.shot(1, 2, 4)
    s.add(sky("night"), twinkle(36), moonlight(300, 180), far_hills(more.NIGHT, 420, .35, 44), meadow(640, "#8ba58c", "#5f7f70", step=84))
    home = s.add(front(1060, 700, 620, 420, True, "#5a1f2b"))
    s.add(trees(("cypress", 1470, 760, 400), ("cypress", 640, 730, 330)))
    a = s.at(1)
    old = s.add(minister(330, 830))
    wife = s.add(queen(190, 836))
    old.front.hand.add(Node(P("M0 0V16", "none", INK, 3) + P("M-15 18H15L11 56H-11Z", "#f9d35c", INK, 2) + rect(-17, 14, 34, 7, GOLD, INK, 1.2), size=1.6, kids=[Node(None, 0, 36, glow=[150, "#f9b84c66"])]))
    old.front.hold(.1, 74, -130, .2)
    old.walk(0, 2.3, x=890)
    wife.walk(0, 2.3, x=740)
    home.open(2.1)
    old.head.to(2.4, .3, r=-4)
    wife.walk(2.7, 1.5, x=1055, y=722, s=.98)
    wife.hide(4.3, .3)
    home.close(4.5)
    old.turn(4.7, -1)
    old.back.hold(4.9, 28, -166, .4)
    old.head.to(4.9, .4, r=0)
    s.cam((0, -140, 60, 1.2), (2.6, 60, 70, 1.24), (s.D, 100, 90, 1.36))

    # the sealed box
    s = f.shot(1, 4, 5)
    s.add(*room(570, True, "#d9c09a"))
    s.add(Node(rect(-240, 0, 480, 20, "#8a5a3c", INK, 1.8) + rect(-216, 20, 18, 84, "#7a4a2a", INK, 1.6) + rect(198, 20, 18, 84, "#7a4a2a", INK, 1.6), 860, 726, size=1.2), candle(1030, 726, 1))
    old = minister(600, 836, s=1.16, front=(60, -120), back=(40, -116))
    s.nodes.insert(2, old)
    old.head.at["r"] = 12
    box_ = Node(None, 800, 726, s=1.15, kids=[sealed(False), sealed().to(0, .01, o=0).to(3.2, .2, o=1)])
    s.add(box_)
    wax = Node(P("M-5 -34H5V20H-5Z", "#c4382f", INK, 1.4) + P(rib([(0, 20), (0, 30)], [5, 2], 4), "#e8733f", INK, .8), 0, 4, size=1.6)
    old.front.hand.add(wax.to(3.8, .2, o=0))
    old.front.hold(.4, 170, -150, .7).hold(1.4, 158, -130, .6).shake(2, 3.2, 6, .4).hold(3.8, 120, -110, .6)
    old.back.hold(3.9, 20, -128, .6)
    old.lean(.4, 9, .6).lean(4, 13, .7)
    old.head.shut(4.4)
    s.cam((0, -60, 60, 1.3), (s.D, -40, 90, 1.56))

    # given to the treasurer
    s = f.shot(1, 5)
    s.add(*hall(560, windows=(180, 1420), **court), rug(), throne(1120))
    ruler = s.add(ardashir(1120, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    keeper = s.add(treasurer(830, 830, flip=-1))
    old = s.add(minister(200, 830, front=(58, -112), back=(40, -108)))
    chest, taken = sealed(s=.8), sealed(s=.8)
    chest.at.update(x=6, y=26)
    taken.at.update(x=6, y=26, o=0)
    old.front.hand.add(chest.to(2.8, .1, o=0))
    keeper.front.hand.add(taken.to(2.8, .1, o=1))
    old.lean(0, 8, .1)
    old.walk(0, 2, x=600, pace=.5)
    old.front.hold(2.1, 96, -118, .5).hold(3.1, 34, -108, .5)
    keeper.front.hold(2, 92, -118, .6).hold(3, 50, -110, .5)
    keeper.back.hold(3, 40, -100, .5)
    ruler.front.hold(1.8, 96, -140, .5)
    ruler.talk((1.6, 3.2))
    s.cam((0, -60, 60, 1.18), (s.D, 0, 90, 1.34))

    # a boy
    s = f.shot(2, 0, 1)
    s.add(*room(570, False, "#e9d3b0"), rug(800, 690, 1000, 150, "#1f6f78", "#a8396b"))
    wife = s.add(queen(860, 832, s=1.16, seated=True, flip=-1, front=(40, -66), back=(-10, -60)))
    wife.head.at["r"] = 12
    wife.hold.add(Node(more.baby(0, 0), 26, -74, s=.8, r=-8, size=1.5))
    wife.hold.swing("r", 2, 2.4)
    old = s.add(minister(300, 830))
    old.walk(0, 1.2, x=600)
    old.lean(1.3, 10, .5)
    old.front.hold(1.3, 92, -124, .6)
    old.talk((1.4, s.D - .4))
    s.cam((0, -40, 80, 1.3), (s.D, -40, 110, 1.5))

    # "You have a son!"
    s = f.shot(2, 1)
    s.add(*hall(560, **court), rug(), throne(980))
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    ruler = s.add(ardashir(980, 697, s=1.18, flip=-1, seated=True, front=(16, -142), back=(-54, -70)))
    ruler.head.at["r"] = 14
    tear = P("M0 -9Q8 3 0 8Q-8 3 0 -9Z", "#bfe0f5", "#4f77ad", 1.2)
    for k in range(2):
        s.add(Node(tear, 966, 505, o=0, size=1.6).to(.8 + k * 2.2, .15, o=1).to(.9 + k * 2.2, 1.1, IN, y=600).to(1.9 + k * 2.2, .2, o=0))
    old = s.add(minister(200, 830))
    old.walk(0, 2, x=640)
    old.lean(2.1, 12, .4).lean(3, 0, .4)
    ruler.talk((a, b - .2))
    ruler.front.hold(a, 80, -110, .6)
    old.talk((b, b + 1.2), (c, s.D - .3))
    old.front.hold(b, 60, -160, .5).hold(b + 1, 40, -112, .5)
    keeper = s.add(treasurer(1750, 836, flip=-1, front=(58, -112), back=(40, -108)))
    keeper.front.hand.add(chest := sealed(s=.8))
    chest.at.update(x=6, y=26)
    keeper.walk(b - .4, 2.2, x=1290, pace=.4)
    old.front.hold(c, 90, -140, .5).hold(d, 24, -128, .6)
    ruler.head.to(c, .5, r=0)
    vision = s.add(thought(800, 262, Node(None, 0, 30, kids=[lad(0, 88, s=.72, front=(40, -120))]), t=e - .6, s=.95))
    vision.kids[1].kids[0].talk((e + .4, s.D))
    old.front.hold(e, 96, -190, .5)
    ruler.front.hold(e, 80, -200, .4)
    ruler.back.hold(e, -76, -170, .4)
    ruler.head.to(e, .4, r=-9)
    s.cam((0, 100, 80, 1.36), (b, 60, 60, 1.18), (d, 20, 60, 1.18), (s.D, -10, 60, 1.28))

    # a hundred boys, and a ball
    s = f.shot(3, 0, 2)
    s.add(*polo_field(), rug(300, 746, 460, 84, "#7c1f2c", "#1a3277"), seat(300, 770, "#8a2433", s=1.1))
    a = s.at(1)
    ruler = s.add(ardashir(300, 728, s=1.08, seated=True, front=(66, -80), back=(-54, -70)))
    old = s.add(minister(130, 824, s=1.08))
    old.front.hold(1.2, 90, -150, .6)
    old.talk((1.3, 3.4))
    for i in range(12):
        x, y = 690 + (i % 6) * 150 + (i // 6) * 70, 730 + (i // 6) * 96
        h = s.add(pony(x + 900, y, i, s=.42 + (i // 6) * .06, flip=-1))
        h.step(0, 2.4 + (i % 3) * .3, x=x, period=.7)
    man = s.add(noble(520, 836, 4, s=1.02, flip=-1, front=(40, -100)))
    man.front.hand.add(stick())
    man.at["o"] = 0
    man.show(a - .8, .3)
    man.front.hold(a - .4, -30, -90, .4).hold(a + .7, 66, -72, .16, IN)
    s.add(ball(468, 836, o=0).show(a - .6, .2).to(a + .84, 1.4, OUT, x=395, r=-400))
    s.cam((0, 160, 60, 1.18), (a - .4, 20, 50, 1.12), (s.D, -240, 120, 1.44))

    # only one comes on
    s = f.shot(3, 2, 5)
    s.add(*polo_field(), rug(300, 746, 460, 84, "#7c1f2c", "#1a3277"), seat(300, 770, "#8a2433", s=1.1))
    a, b = s.at(1), s.at(2)
    halt = 3.1
    ruler = s.add(ardashir(300, 728, s=1.08, seated=True, front=(66, -80), back=(-54, -70)))
    old = s.add(minister(130, 824, s=1.08))
    ball_ = ball(470, 828)
    for i in range(7):
        x, y = 860 + (i % 4) * 170 + (i // 4) * 80, 736 + (i // 4) * 96
        h = s.add(pony(x + 1000, y, i, s=.44 + (i // 4) * .07, flip=-1))
        h.gallop(0, halt, x=x, ease=LINEAR)
        h.rear(halt, -13, .35, .2)
        h.head.to(halt + 1, .4, r=10)
    s.add(dustcloud(1240, 846, 900, "#e8dfb877").to(halt, .8, o=0))
    s.add(ball_)
    boy = s.add(pony(1900, 846, -1, s=.62, flip=-1))
    boy.gallop(0, a + .3, x=770)
    ground = s.add(lad(560, 838, flip=-1, o=0))
    # he gets off, and his horse waits behind him
    empty = s.add(pony(770, 846, -1, False, s=.62, flip=-1, o=0))
    s.nodes.remove(ground)
    s.add(ground)
    off = a + .6
    empty.show(off, .15)
    boy.hide(off + .1, .15)
    ground.show(off, .2)
    ground.walk(off + .2, .5, x=540, pace=.25)
    ground.lean(off + .6, 38, .4).lean(off + 1.3, 0, .4)
    ground.front.hold(off + .6, 74, -20, .4).hold(off + 1.3, 64, -190, .4)
    ball_.hide(off + 1.15, .06)
    grip = ball(0, 8, o=0)
    ground.front.hand.add(grip.show(off + 1.15, .06))
    ruler.lean(a, 8, .5)
    ruler.front.hold(b - .2, 96, -170, .4)
    ruler.back.hold(b - .2, -76, -170, .4)
    ruler.head.to(b - .2, .4, r=-6)
    old.front.hold(b, 60, -200, .4)
    s.cam((0, 200, 60, 1.14), (halt, 40, 60, 1.16), (off + .4, -210, 100, 1.4), (s.D, -260, 120, 1.54))

    # father, son and mother
    s = f.shot(3, 5)
    s.add(sky("gold"), drift(170, 1, 300, 9), far_hills(None, 430, .35, 45), meadow(650, "#cfe2b4", "#8fbb80"), trees(("cypress", 190, 760, 400), ("blossom", 1400, 760, 430)), petals())
    ruler = s.add(ardashir(520, 830, s=1.18))
    son = s.add(lad(1000, 836, flip=-1, front=(70, -130), back=(50, -120)))
    son.walk(0, 1.1, x=640, pace=.26)
    ruler.front.hold(.2, 96, -120, .5).hold(1.2, 78, -112, .4)
    ruler.back.hold(.2, 70, -170, .5).hold(1.2, 66, -130, .4)
    ruler.lean(1.2, 13, .5)
    ruler.head.to(1.4, .4, r=10)
    wife = s.add(queen(1330, 830, s=1.12, flip=-1))
    wife.walk(1.6, 1.5, x=930)
    ruler.lean(2.9, 0, .5)
    ruler.back.hold(3, 40, -128, .5)
    ruler.front.hold(3, 112, -150, .5)
    ruler.head.to(3, .4, r=0)
    ruler.talk((3.1, s.D))
    wife.lean(3.2, 10, .5)
    wife.front.hold(3.1, 24, -146, .5)
    old = s.add(minister(330, 822, s=1.08))
    old.front.hold(2.2, 30, -140, .6)
    s.cam((0, -120, 80, 1.3), (s.D, -40, 90, 1.36))

    # a girl at a well
    s = f.shot(4, 0, 6)
    s.add(sky("day"), sun(300, 160), drift(160, 1, 700, 10), far_hills([ROCK[4], ROCK[3], ROCK[0]], 420, .35, 46), Node(more.house(80, 660, 260, 190) + more.house(1200, 660, 280, 210) + more.house(-180, 680, 230, 170), depth=.8, size=.95), meadow(640, "#ecdcb4", "#cbb685", step=110), trees(("blossom", 1500, 760, 400)))
    a, b, d = s.at(1), s.at(2), s.at(4)
    pull = a + s.at(1, .5) - a
    WX = 960
    frame = P("M-104 0V-250M104 0V-250", "none", INK, 15) + P("M-104 0V-250M104 0V-250", "none", "#8a5a3c", 11) + rect(-126, -262, 252, 16, "#8a5a3c", INK, 1.8) + C(0, -236, 17, "#a8743f", INK, 1.8) + C(0, -236, 5, INK)
    wall = rect(-92, -84, 184, 88, "#cdb18a", INK, 2) + "".join(P(f"M{-92 + (r % 2) * 20 + i * 40} {-84 + r * 22}h40v22", "none", "#8a6a48", 1.4) for r in range(4) for i in range(4)) + P("M-92 -84A92 20 0 1 0 92 -84A92 20 0 1 0 -92 -84Z", "#2a2233", INK, 2)
    s.add(Node(frame + wall, WX, 800, size=1.1))
    girl = s.add(bride(1140, 822, flip=-1, front=(80, -160), back=(66, -130)))
    pail = P("M-24 0Q-26 -52 0 -56Q26 -52 24 0", "none", INK, 3) + P("M-29 0H29L22 46H-22Z", "#7a4a2a", INK, 1.8) + rect(-28, 10, 56, 7, GOLD, INK, 1)
    bucket = s.add(Node(pail, WX, 780, size=1.3, o=0).to(pull + 1.5, .3, o=1))
    rope = s.add(Node(P("M0 0V170", "none", INK, 4), WX, 562, size=1.3))
    s.add(Node(clip("M-100 -86H100V10H-100Z", rect(-92, -84, 184, 88, "#cdb18a", INK, 2) + "".join(P(f"M{-92 + (r % 2) * 20 + i * 40} {-84 + r * 22}h40v22", "none", "#8a6a48", 1.4) for r in range(4) for i in range(4))) + P("M-92 -84A92 20 0 0 0 92 -84", "none", INK, 2), WX, 800, size=1.1))
    s.add(king_horse(-120, 846, s=.7, col="#c76a3a", cloth="#2b4fa0", mane="#7a2f1c")).step(0, 2.4, x=330)
    servant = s.add(noble(110, 826, 4, s=1.04))
    prince = s.add(shapur(-20, 834))
    prince.walk(0, 2.4, x=560)
    servant.walk(0, 2.6, x=760, pace=.45)
    girl.front.shake(.4, 2.6, 14, .8)
    girl.head.to(2.8, .4, r=-4)
    # first the servant pulls, then the prince
    servant.walk(a - .8, .5, x=810, pace=.3)
    servant.front.hold(a - .3, 121, -176, .4)
    servant.back.hold(a - .3, 84, -160, .4)
    servant.lean(a + .2, -12, .4).lean(a + .9, -4, .3).lean(a + 1.3, -13, .4).lean(pull - .3, 0, .3)
    rope.swing("x", 2, .3, 0, a + .3, pull - .4)
    servant.turn(pull - .1, -1)
    servant.walk(pull, 1, x=660, y=812, pace=.35)
    servant.back.hold(pull, 30, -200, .4)
    servant.front.hold(pull, 30, -108, .4)
    prince.walk(pull, .8, x=805, pace=.35)
    prince.front.hold(pull + .8, 122, -164, .3)
    prince.back.hold(pull + .8, 88, -150, .3)
    prince.lean(pull + 1.1, -14, .6).lean(b, 0, .5)
    bucket.to(pull + 1.1, b - pull - .7, y=640)
    rope.to(pull + 1.1, b - pull - .7, sy=.15)
    bucket.swing("x", 3, .8, 0, pull + 1.1, b + 2)
    servant.turn(pull + 1.1, 1)
    prince.talk((b, d - .2))
    prince.front.hold(b + .3, 70, -130, .5)
    prince.back.hold(b + .3, -30, -104, .5)
    girl.talk((d, s.D - .2))
    girl.front.hold(b, 28, -110, .5).hold(d, 76, -140, .5).hold(d + 3.6, 22, -152, .5)
    girl.back.hold(b, -24, -104, .5)
    s.add(thought(1130, 290, portrait("turban", "#241914", hatc="#5b6b3a", s=1.2, x=-60), portrait("crown", "#3b2016", s=1.2, x=80), t=d + .5, s=.95))
    s.cam((0, -160, 50, 1.16), (a, 40, 70, 1.24), (b, 100, 80, 1.32), (s.D, 170, 60, 1.34))

    # the wedding
    s = f.shot(4, 6)
    s.add(sky("dusk"), twinkle(16), far_hills([ROCK[4], ROCK[0]], 420, .35, 46), Node(more.house(200, 670, 280, 210) + more.house(1100, 670, 280, 210), depth=.85, size=.95), meadow(650, "#dfd3a0", "#b5a878", step=90), trees(("blossom", 420, 750, 430), ("blossom", 1220, 750, 430)), petals(n=40))
    s.add(Node(None, 800, 640, glow=[420, "#fff0b055"]))
    prince = s.add(shapur(500, 830))
    girl = s.add(bride(1100, 830, flip=-1))
    prince.walk(0, 1.1, x=720)
    girl.walk(0, 1.1, x=885)
    prince.front.hold(1, 74, -112, .5)
    girl.front.hold(1, 78, -112, .5)
    girl.head.to(1.4, .5, r=9)
    prince.back.hold(2.2, 22, -176, .5)
    s.cam((0, 0, 60, 1.24), (s.D, 0, 100, 1.5))

    # the ball comes again
    s = f.shot(5, 0, 6)
    s.add(sky("dawn"), sun(1230, 200), drift(170, 1, 300, 9), far_hills(None, 420, .35, 47), Node(more.castle(-60, 660, 380, 300, "#1f6f78", "#a8396b", win=((0, 520, 70, 100, ""), (250, 520, 70, 100, "")), door=False) + cypress(420, 690, 270), depth=.85, size=1), meadow(650, "#cfe2b4", "#8fbb80"))
    a, b, d = s.at(1), s.at(2), s.at(4)
    kids_ = [s.add(Person(x, 760 + i % 2 * 18, c, None, h, None, s=.7, hatc=q)) for i, (x, c, h, q) in enumerate(((330, "#2f7a56", "cap", "#c98f28"), (450, "#d9762b", "none", ""), (200, "#7a559c", "turban", "#c4382f"), (90, "#2b4fa0", "cap", "#a8396b")))]
    horse = s.add(king_horse(1700, 846, s=.74, flip=-1))
    horse.step(0, 2.4, x=1280)
    ruler = s.add(ardashir(1420, 830, True, s=1.18, flip=-1))
    ruler.walk(0, 2.4, x=1030)
    toy = s.add(ball(260, 800).to(.3, 2.3, OUT, x=910, y=836, r=900))
    for i, p in enumerate(kids_):
        p.walk(.6 + i * .1, 1.5, x=p.at["x"] + 200, pace=.3)
        p.lean(2.3 + i * .1, -9, .3)
        p.front.hold(2.4 + i * .1, 20, -146, .4)
        p.head.to(a + .6 + i * .2, .4, r=6)
    small = s.add(hormozd(190, 826, s=.74))
    small.walk(a - .6, 1.7, x=850, pace=.26)
    small.lean(a + 1.2, 34, .3).lean(a + 1.8, 0, .3)
    small.front.hold(a + 1.2, 74, -24, .3).hold(a + 1.8, 60, -120, .4)
    toy.hide(a + 1.6, .05)
    small.front.hand.add(ball(0, 8, o=0).show(a + 1.6, .05))
    ruler.lean(b, 11, .5)
    ruler.talk((b, d - .2))
    ruler.front.hold(b, 80, -130, .5).hold(d + 2, 40, -110, .5)
    small.head.to(b, .4, r=-9)
    small.talk((d, s.D - .5))
    small.back.hold(d, 20, -150, .4)
    both = thought(740, 315, portrait("diadem", "#3b2016", s=1, x=-70), portrait("veil", None, True, "#9cc7a6", s=1, x=80), t=d + 1.2, s=.85)
    s.add(both)
    s.cam((0, -60, 60, 1.16), (a, -40, 70, 1.18), (b, 100, 100, 1.38), (s.D, 90, 80, 1.36))

    # a golden crown
    s = f.shot(5, 6)
    s.add(*hall(560, **court), rug(), throne(700))
    ruler = s.add(ardashir(700, 697, True, s=1.18, seated=True, front=(76, -100), back=(-54, -70)))
    small = s.add(hormozd(860, 836, s=.8, flip=-1))
    prince = s.add(shapur(1160, 826, flip=-1))
    girl = s.add(bride(1300, 832, flip=-1))
    s.add(minister(330, 826)).front.hold(3.4, 30, -146, .6)
    set_ = 2.6
    ring = Node(crown(0, 0, .85), 0, 8, size=1.8)
    ruler.front.hand.add(ring.to(set_, .06, o=0))
    ruler.front.hold(.4, 100, -170, .6).hold(1.6, 128, -114, .7).hold(set_ + .4, 90, -100, .6)
    ruler.lean(1.6, 11, .6).lean(set_ + .5, 0, .6)
    ruler.talk((.2, 1.6), (3.4, 5))
    crowned = s.add(hormozd(860, 836, "crown", s=.8, flip=-1, o=0).show(set_, .08))
    small.hide(set_ + .06, .08)
    crowned.front.hold(set_ + .8, 50, -190, .5)
    crowned.back.hold(set_ + .8, -44, -180, .5)
    crowned.turn(set_ + 1.8, 1)
    for p in (prince, girl):
        p.lean(1, 10, .5).lean(set_ + 1.2, 0, .5)
        p.front.hold(set_ + 1, 60, -150, .5)
    s.add(petals(o=0).to(set_, 1, o=1))
    s.cam((0, 20, 60, 1.22), (s.D, 60, 90, 1.38))
    return f
