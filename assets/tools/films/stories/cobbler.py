"""The shoemaker who rode a lion."""
from cast import *
from sets import *
from stage import Film
from bahram_crown import Lion, chain, priest
from lonbak import CUP, bahram, front, room

BIG_CUP = P("M-50 -46H50Q48 -4 14 4V18H30V28H-30V18H-14V4Q-48 -4 -50 -46Z", GOLD, INK, 1.8) + vine(-42, -28, 42, -28, 7, "#7d1f14", 34) + P("M-44 -44Q0 -34 44 -44Q0 -54 -44 -44Z", "#8a1f3a", INK, 1.2)
BOTTLE = P(cr([(-19, 0), (-24, -28), (-9, -54), (-7, -84), (8, -84), (9, -54), (24, -28), (19, 0)], True), "#5a1f4a", INK, 1.6) + rect(-8, -96, 17, 14, "#a8743f", INK, 1.2) + P("M-13 -10Q-17 -30 -5 -46", "none", "#c98fb0", 3)
JAR = P(cr([(-30, 0), (-52, -60), (-40, -112), (-20, -126), (20, -126), (40, -112), (52, -60), (30, 0)], True), "#c47a35", INK, 2) + P("M-26 -130H26V-120H-26Z", "#7a3b22", INK, 1.5) + P("M-48 -76Q0 -62 48 -76M-50 -64Q0 -50 50 -64", "none", "#7a3b22", 3)


def kebrui(x, y, **k):
    return Person(x, y, "#1f6f78", "#c98f28", "turban", "#4a3626", **{"hatc": "#a8396b", "s": 1.1, **k})


def cobbler(x, y, **k):
    return Person(x, y, "#d9762b", "#2f7a56", "cap", None, **{"s": 1.06, **k})


def bride(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "veil", None, True, **{"hatc": "#c4382f", "motif": "#fbf0dc", "step": 14, "s": 1.02, "front": (28, -108), "back": (-24, -104), **k})


def mother(x, y, **k):
    return Person(x, y, "#4f6f8a", None, "veil", None, True, **{"hatc": "#e6bf73", "hair": "#b9ada0", "motif": "#fbf0dc", "s": 1.04, **k})


def keeper(x, y, **k):
    return Person(x, y, "#8a5a3c", None, "cap", "#241914", **{"hatc": "#2b4fa0", "s": 1.06, **k})


class Crow(Node):
    """A crow that beats its wings until it sits: .sit(t)."""

    def __init__(self, x, y, s=1, flip=1, seed=0, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        wing = feather([(0, 0), (-26, -34), (-66, -58)], [9, 19, 2], "#23202b", "#3a3548", 7, "#5d5870", 1.2)
        body = P(cr([(-58, 8), (-26, -8), (10, -16), (26, -26), (40, -20), (38, -8), (18, 8), (-20, 12)], True), "#23202b", INK, 1.4) + P("M38 -20L58 -12L38 -8Z", "#6d6478", INK, 1) + C(30, -18, 2.6, "#f0d078")
        self.wings = [Node(wing, 0, -6, sx=q, size=1.3) for q in (.8, 1)]
        for i, w in enumerate(self.wings):
            w.swing("r", 34, .5, seed * .17 % 1 + i * .06, 0, 60)
        self.add(self.wings[0], Node(body, size=1.3), self.wings[1])

    def sit(self, t):
        for w in self.wings:
            w.swings[0][5] = t
            w.to(t, .3, r=-52, sx=.7, sy=.5)
        return self


def rider(cat, **k):
    """The young man on the lion's back, holding on to its ears."""
    p = cobbler(-14, -106, **{"s": .92, "seated": True, "front": (112, -76), "back": (84, -84), **k})
    cat.hold.add(p)
    return p


def film():
    f = Film("cobbler", "#7a2a4a")

    # seven cups
    s = f.shot(0, 0, 2.75)
    s.add(*hall(560, a="#a8396b", b="#1f6f78"))
    s.add(rug(), seat(1130, 742, "#1f6f78", s=1.2))
    a, b = s.at(1), s.at(1) + 3.4
    ruler = s.add(bahram(1130, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    ruler.front.hand.add(Node(CUP, 0, 4, size=1.5))
    ruler.front.hold(.5, 14, -112, .5).hold(1.8, 62, -90, .5)
    player = s.add(Person(330, 800, "#7a559c", "#f0c25a", "turban", None, seated=True, s=1, front=(20, -70), back=(48, -108)))
    player.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
    player.front.shake(.2, s.D, 12, .42)
    s.add(noble(1380, 800, 0, s=1, seated=True, flip=-1), noble(1490, 830, 1, s=1, seated=True, flip=-1))
    man = s.add(kebrui(-80, 832))
    man.walk(a - 1.4, 2.4, x=700)
    tray = scenes.fruit(0, 0, 1.3) + "".join(flower(X, -44 - abs(X) * -.3, 12, c, "#f0d078", 6) for X, c in ((-44, "#e58aa0"), (-18, "#fff3f0"), (12, "#a8396b"), (40, "#f3b6c2")))
    held = Node(tray, 10, 16, size=1.3).to(b - .6, .1, o=0)
    man.front.hand.add(held)
    man.front.hold(.1, 70, -110, .1)
    man.back.hold(.1, 50, -100, .1)
    man.lean(b - 1.2, 12, .4).lean(b - .4, 0, .4)
    s.add(Node(tray, 900, 836, size=1.3, o=0).to(b - .6, .1, o=1))
    cup_ = Node(BIG_CUP, -4, 8, size=1.5, o=0).to(b - .1, .2, o=1)
    man.front.hand.add(cup_)
    step = (s.D - b - 1.2) / 7
    for i in range(7):
        t = b + .2 + i * step
        man.front.hold(t, 40, -160, step * .4).hold(t + step * .55, 58, -118, step * .4)
        man.back.hold(t, 24, -156, step * .4).hold(t + step * .55, 44, -110, step * .4)
        man.head.to(t, step * .4, r=-12).to(t + step * .55, step * .4, r=0)
        s.add(Node(CUP, 520 + i * 60, 350, s=1.3, o=0, size=1.8).to(t + step * .5, .2, o=1))
    ruler.lean(b + 2, -5, .4)
    ruler.back.hold(b + 2, -80, -150, .5)
    s.cam((0, 40, 50, 1.14), (a, 0, 65, 1.18), (s.D, -40, 105, 1.34))

    # the crow
    s = f.shot(0, 2.75, 5)
    s.add(sky("day"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["storm"])), depth=.15, size=.3, o=0).to(s.at(2), 1.5, o=1), drift(170, 1, 300, 12))
    s.add(ridge([(-240, 560), (300, 520), (760, 420), (1050, 230), (1330, 200), (1860, 330)], .75, 620, 122, None, 7), meadow(670))
    a, b = s.at(1), s.at(2)
    ride = s.add(Horse(-160, 850, .74, 1, "#8a5a3c", "#a8396b", "#3b2016", robe="#1f6f78", trousers="#c98f28", hat="turban", beard="#4a3626", front=(90, -120)))
    ride.step(0, a + .6, x=560, period=1.2)
    ride.rider.swing("r", 11, 1.5, 0, .2, a + .8)
    ride.head.to(.6, .6, r=10)
    ride.front.hold(a, 24, -262, .5)
    ride.rider.hide(a + 1, .3)
    ride.step(a + 1.6, 4, x=1700, period=1)
    man = kebrui(0, 0, s=1.04, front=(20, -110), back=(-20, -106))
    man.head.shut(0)
    s.add(lying(man, 960, 836, -88, o=0).to(a + 1.05, .3, o=1).swing("sy", .012, 3))
    spots = [(740, 770, 1)]
    for i, (x, y, q) in enumerate(spots):
        c = s.add(Crow(1500 - i * 60 if q < 0 else i * 90 - 100, 160 + i * 50, 1.05, q, i))
        c.to(b - .6 + i * .15, 1.5, OUT, x=x + q * -40, y=y - 130).to(b + 1.4 + i * .15, .8, x=x, y=y)
        c.sit(b + 2.2 + i * .15)
        c.swing("r", 9, .5, i * .2, b + 2.6, s.D)
    s.wash("#0d0b1a", (0, 0), (b + 1, 0), (s.D, .78))
    s.cam((0, -120, 50, 1.14), (a, -60, 70, 1.2), (s.D, -40, 120, 1.4))

    # no more wine
    s = f.shot(0, 5)
    s.add(*hall(560, a="#a8396b", b="#1f6f78"))
    s.add(rug(), seat(800, 742, "#1f6f78", s=1.2))
    a = s.at(1)
    ruler = s.add(bahram(800, 697, s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    news = s.add(noble(520, 832, 5, s=1.06))
    news.talk((0, a))
    news.front.hold(.1, 70, -150, .3)
    news.lean(.1, 12, .3)
    ruler.lean(.4, -8, .3).lean(a, 0, .4)
    ruler.front.hold(.4, 40, -176, .3).hold(a, 96, -170, .4).shake(a + .4, a + 3.4, 12, .4)
    ruler.back.hold(.4, -44, -170, .3).hold(a, -54, -80, .4)
    ruler.talk((a, s.D - .4))
    hero = s.add(soldier(1090, 830, 0, s=1.1, flip=-1))
    smith = s.add(Person(1230, 822, "#8a5a3c", None, "none", "#4a3626", s=1.04, flip=-1, sash="#5a3620"))
    for i, p in enumerate((hero, smith)):
        p.front.hand.add(Node(CUP, 0, 4, size=1.5).to(a + 2 + i * .3, .3, o=0))
        p.front.hold(.1, 60, -130, .1).hold(a + 1.8 + i * .3, 50, -100, .5)
        p.nod(a + 2.2 + i * .3, 14)
    for i, x in enumerate((960, 610, 1380)):
        t = a + 1.4 + i * .5
        s.add(Node(P(cr([(0, 0), (40, -14), (120, -8), (170, 6), (110, 20), (30, 14)], True), "#8a1f3a", INK, 1.2), x + 90, 842, sx=.05, o=0, size=1).to(t + .5, .1, o=1).to(t + .5, 1.2, OUT, sx=1))
        s.add(Node(JAR, x, 850, s=.8, size=1.2).to(t, .5, IN, r=84, y=822))
    s.cam((0, -60, 95, 1.3), (a, 0, 70, 1.2), (s.D, 60, 80, 1.24))

    # the wedding
    s = f.shot(1, 0, 2)
    s.add(sky("gold"), sun(260, 180), drift(170, 1, 500, 9), far_hills(None, 400, .35, 71), Node(more.house(1150, 650, 260, 200) + more.house(-160, 660, 300, 220), depth=.7, size=.9), meadow(640), front(620, 700, 520, 390))
    s.add(trees(("blossom", 1290, 760, 400)))
    s.add(Node(P(cr([(380, 420), (500, 470), (620, 430), (740, 470), (860, 420)]), "none", "#3f7a4a", 6) + "".join(flower(380 + i * 40, 422 + 34 * abs(math.sin(i * math.pi / 6)), 13, c, "#f0d078", 6) for i, c in zip(range(13), ("#c4382f", "#fff3f0", "#e58aa0") * 5)), size=1.1))
    boy = s.add(cobbler(-160, 830))
    girl = s.add(bride(-60, 826))
    boy.walk(0, s.D * .4, x=620)
    girl.walk(0, s.D * .4, x=740)
    girl.front.hold(.1, 40, -120, .1)
    girl.turn(s.D * .42, -1)
    boy.front.hold(s.D * .42, 56, -124, .5)
    girl.front.hold(s.D * .42, 52, -128, .5)
    boy.head.to(s.D * .5, .5, r=12)
    for i, x in enumerate((330, 220, 1030, 1160, 1290)):
        p = s.add((noble, lady)[i % 2](x, 806 + (i % 2) * 20, i, s=1.02, flip=1 if x < 700 else -1))
        p.front.hold(.4 + i * .1, 56, -220, .4).shake(.8, s.D, 20, .5)
        p.back.hold(.4 + i * .1, -52, -210, .4)
    mom = s.add(mother(905, 834, flip=-1))
    mom.front.hold(.3, 26, -140, .5)
    s.add(petals(800, 220, 1500, 50))
    s.cam((0, -100, 60, 1.16), (s.D, -90, 105, 1.34))

    # a shy husband
    s = f.shot(1, 2, 3)
    s.add(*room(570, True))
    s.add(rug(800, 680, 1000, 160, "#a8396b", "#1a3277"), candle(800, 770, 1.1))
    girl = s.add(bride(1040, 826, seated=True, s=1.14, flip=-1, front=(30, -66), back=(-20, -60)))
    boy = s.add(cobbler(540, 830, seated=True, s=1.16, flip=-1, front=(24, -70), back=(-10, -66)))
    girl.head.to(.6, .5, r=-4).to(s.D * .6, .6, r=13)
    girl.front.hold(.8, 84, -90, .6).hold(s.D * .55, 30, -66, .6)
    boy.head.to(.2, .5, r=14)
    boy.turn(1.5, 1)
    boy.front.hold(1.7, 60, -80, .4).hold(2.4, 24, -70, .3)
    boy.turn(2.4, -1)
    boy.lean(2.6, 10, .6)
    boy.head.to(2.6, .5, r=20)
    s.wash("#5a2a4a", (0, .06), (s.D, .12))
    s.cam((0, 0, 80, 1.24), (s.D, -10, 130, 1.44))

    # the hidden bottle
    s = f.shot(1, 3)
    s.add(*room(570, False, "#dcb98f"))
    a, b = s.at(1), s.at(2)
    trunk = s.add(extra(more.box(0, 0, 190, 100, "#1f6f78"), 1080, 800, 1.1))
    lid = s.add(Node(rect(-104, -26, 208, 28, "#1f6f78", INK, 1.8) + rect(-94, -20, 188, 16, "none", GOLD, 2), 1080, 690, size=1.2, o=0).to(a + .5, .1, o=1).to(a + .5, .5, r=-24, y=668))
    boy = s.add(cobbler(500, 830, front=(24, -110)))
    boy.head.to(.1, .3, r=14)
    mom = s.add(mother(760, 830, s=1.08, flip=-1))
    mom.front.hold(.2, 26, -146, .4)
    mom.head.to(.2, .4, r=8)
    mom.turn(a - .2, 1)
    mom.walk(a - .1, .7, x=930, pace=.35)
    mom.head.to(a, .4, r=0)
    mom.front.hold(a + .5, 80, -110, .4)
    glass = Node(BOTTLE, 0, 40, size=1.7, o=0).to(a + .9, .15, o=1).to(b + 2, .15, o=0)
    mom.front.hand.add(glass)
    mom.front.hold(a + 1, 50, -170, .5)
    mom.turn(b - .5, -1)
    mom.walk(b - .4, .8, x=670, pace=.4)
    mom.lean(b + .5, 7, .4)
    mom.talk((b + .3, s.D - .2))
    mom.front.hold(b + .5, 80, -140, .5)
    mom.back.hold(b + .5, 40, -170, .5)
    boy.head.to(b + .8, .5, r=0)
    boy.front.hold(b + 1.4, 70, -140, .5).hold(b + 2.4, 46, -120, .5)
    boy.front.hand.add(Node(BOTTLE, 0, 40, size=1.7, o=0).to(b + 2, .15, o=1))
    s.cam((0, -60, 80, 1.24), (a, 60, 80, 1.24), (s.D, -110, 140, 1.5))

    # brave at last
    s = f.shot(2, 0, 2)
    s.add(*room(570, True))
    a = s.at(1)
    s.add(rug(800, 680, 1000, 160, "#a8396b", "#1a3277"), candle(1230, 760, 1.1))
    girl = s.add(bride(1040, 826, s=1.1, flip=-1))
    boy = s.add(cobbler(470, 830, s=1.1))
    s.add(Node(BOTTLE, 350, 836, size=1.4))
    goblet = Node(CUP, 0, 4, size=1.5).to(a - .2, .2, o=0)
    boy.front.hand.add(goblet)
    n, t0 = 8, .2
    step = (a - .5 - t0) / n
    for i in range(n):
        t = t0 + i * step
        boy.front.hold(t, 26, -154, step * .4).hold(t + step * .5, 60, -120, step * .4)
        s.add(Node(CUP, 560 + i * 34, 846 - i % 2 * 8, r=180 if i % 2 else 0, o=0, size=1.4).to(t + step * .6, .1, o=1).to(a + .2, .3, o=0))
    boy.to(a - .3, .5, s=1.2)
    boy.back.hold(a - .3, -60, -130, .4)
    boy.walk(a + .2, 1.2, x=850, pace=.4)
    boy.front.hold(a + 1.2, 66, -130, .5)
    girl.front.hold(a + 1.3, 66, -128, .5)
    girl.head.to(a + 1.3, .4, r=-5)
    boy.talk((a + 1.2, s.D - .3))
    s.add(petals(900, 260, 700, 24, o=0).to(a + 1.4, .6, o=1))
    s.cam((0, -140, 105, 1.34), (a, -60, 80, 1.24), (s.D, 120, 130, 1.46))

    # a lion in the street
    s = f.shot(2, 2, 4)
    s.add(sky("day"), sun(1300, 170), drift(160, 1, 400, 10), far_hills(None, 400, .35, 73), Node(more.house(850, 650, 250, 190), depth=.7, size=.9), meadow(640, "#ecdcb4", "#cbb685", step=110))
    s.add(front(340, 700, 480, 380), front(1400, 700, 420, 350, door="#1f6f78"))
    a = s.at(1)
    folk = [s.add((lady, noble, noble)[i](x, 780 + i % 2 * 12, i + 1, s=.98, flip=-1)) for i, x in enumerate((900, 1010, 1120))]
    for i, p in enumerate(folk):
        p.front.hold(a + .3, 60, -216, .3)
        p.back.hold(a + .3, -56, -210, .3)
        p.walk(a + .5 + i * .1, 2, x=-260 - i * 60, pace=.26)
    beast = s.add(Lion(1820, 806, 1.1, -1))
    beast.walk(a - .1, 3, x=1090)
    beast.roar(a + .9, a + 2)
    boy = s.add(cobbler(330, 760, s=1.0))
    boy.walk(0, a, x=560, y=828, s=1.1)
    boy.hold.swing("r", 5, 1.5, 0, 0, s.D)
    boy.head.talk((.4, a))
    boy.front.hold(.4, 80, -190, .5).shake(.8, a, 14, .6)
    boy.back.hold(.4, -70, -170, .5)
    boy.lean(a + 1, -4, .4)
    s.cam((0, -180, 80, 1.24), (a, 0, 60, 1.16), (s.D, 0, 80, 1.24))

    # as if it were a donkey
    s = f.shot(2, 4)
    s.add(sky("day"), sun(1300, 170), drift(160, 1, 700, 10), far_hills(None, 400, .35, 73), Node(more.house(140, 650, 250, 190) + more.house(1150, 650, 280, 200), depth=.7, size=.9), meadow(640, "#ecdcb4", "#cbb685", step=110))
    s.add(trees(("cypress", 760, 720, 330)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    eyes = [s.add((lady, noble, lady, noble)[i](x, 716 + i % 2 * 10, i + 1, s=.8, flip=1 if x < 700 else -1)) for i, x in enumerate((330, 430, 1010, 1110))]
    for i, p in enumerate(eyes):
        p.front.hold(a + 1 + i * .15, 22, -150, .4).hold(c + i * .2, 70, -180, .4)
        p.lean(a + 1, -6, .3)
    cat = s.add(Lion(1040, 806, 1.24, -1))
    boy = s.add(cobbler(520, 830, s=1.12))
    boy.hold.swing("r", 5, 1.3, 0, 0, a)
    boy.walk(.2, a - .4, x=700, pace=.6)
    boy.head.talk((.3, a - .2))
    boy.front.hold(a - .3, 80, -200, .3)
    boy.back.hold(a - .3, 60, -210, .3)
    boy.to(a, .45, OUT, x=880, y=560).to(a + .45, .3, IN, x=1050, y=700)
    boy.hide(a + .66, .1)
    up = rider(cat, o=0)
    up.to(a + .66, .1, o=1)
    cat.hold.swing("y", -6, .5, 0, a + .8, a + 1.6)
    cat.roar(a + .8, b + 1.4)
    up.hold.swing("r", 4, 1.1, 0, a + 1, s.D)
    up.head.talk((b + .3, b + 1.6), (c + 1, s.D - 1))
    cat.walk(b, c - b, x=850, pace=1.3)
    cat.to(c - .1, .4, sx=1)
    cat.walk(c + .4, s.D - c, x=1060, pace=1.3)
    man = s.add(keeper(-140, 834))
    man.front.hand.add(Node(chain(110, 20), 0, 6, r=70, size=1.4))
    noose = P(rib([(0, 0), (10, 40), (4, 80)], [4, 4, 4]), "#c9a06f", INK, 1) + P(cr([(4, 76), (34, 90), (30, 130), (-8, 136), (-28, 108)], True), "none", INK, 8) + P(cr([(4, 76), (34, 90), (30, 130), (-8, 136), (-28, 108)], True), "none", "#c9a06f", 5)
    man.back.hand.add(Node(noose, 0, 4, size=1.4))
    man.walk(c, 1.8, x=560, pace=.3)
    man.front.hold(c, 80, -170, .3).hold(c + 2, 60, -210, .3)
    man.back.hold(c, -66, -150, .3).hold(c + 2, -60, -200, .3)
    man.lean(c + 1.9, -10, .25).lean(c + 3, 0, .5)
    man.talk((c + 2.2, c + 4))
    s.cam((0, -20, 60, 1.16), (a, 80, 80, 1.24), (c, -30, 70, 1.2), (s.D, 20, 95, 1.3))

    # who were his fathers?
    s = f.shot(3)
    s.add(*hall(560, a="#a8396b", b="#1f6f78"))
    s.add(rug(), seat(1060, 742, "#1f6f78", s=1.2))
    a, b, c, d = s.at(1), s.at(3), s.at(4), s.at(5)
    ruler = s.add(bahram(1060, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    wise = [s.add(priest(790, 806)), s.add(noble(1330, 806, 5, s=1.04, flip=-1)), s.add(noble(1450, 826, 1, s=1.04, flip=-1))]
    boy = s.add(cobbler(360, 822))
    for i, p in enumerate(wise):
        p.front.hold(.3 + i * .2, 60, -190, .4).hold(a + i * .2, 40, -110, .5)
        p.lean(.3 + i * .2, -6, .3).lean(a, 0, .5)
    s.add(thought(360, 262, portrait("helmet", "#241914", s=1.1), t=a, s=.85).to(b + .2, .5, o=0))
    ruler.talk((a, b - .2))
    ruler.front.hold(a, 100, -150, .5)
    mom = s.add(mother(-120, 834, s=1.08))
    mom.walk(b - 1, 1.8, x=600)
    wise[0].turn(b - .5, -1)
    wise[0].front.hold(b, 74, -150, .5)
    wise[0].talk((b, b + 1.4))
    mom.lean(b + .9, 12, .4).lean(b + 1.8, 0, .4)
    mom.talk((b + 1.6, s.D - .3))
    mom.front.hold(b + 1.8, 70, -150, .4).hold(c, 60, -190, .4).hold(d, 84, -130, .4)
    s.add(thought(600, 262, Node(BOTTLE, 0, 74, s=1.4, size=2), t=c - .8, s=.9).to(d - .1, .4, o=0))
    three = Node(None, kids=[Node(CUP, -70, 60, s=2, size=2.6), Node(CUP, 0, 50, s=2, size=2.6), Node(CUP, 70, 60, s=2, size=2.6)])
    s.add(thought(600, 262, three, t=d + .1, s=.9))
    boy.nod(d + .5, 12)
    ruler.lean(d + .6, -7, .4)
    s.cam((0, 0, 45, 1.12), (a, 40, 60, 1.16), (b, 0, 50, 1.14), (s.D, -20, 70, 1.2))

    # drink, but not too much
    s = f.shot(4)
    s.add(sky("dusk"), drift(170, 1, 200, 9), far_hills([ROCK[1], ROCK[3], ROCK[0]], 420, .35, 75), meadow(640), trees(("blossom", 130, 760, 420), ("cypress", 1500, 750, 380), ("blossom", 1390, 760, 340)))
    a, b = s.at(1), s.at(2)
    s.add(rug(800, 720, 1200, 120), seat(800, 756, "#1f6f78", s=1.16))
    ruler = s.add(bahram(800, 712, s=1.16, seated=True, front=(20, -60), back=(-10, -56)))
    ruler.hold.swing("y", -5, .34, 0, .2, a - .2).swing("r", 5, 1.1, 0, .2, a - .2)
    ruler.head.talk((.2, a - .3), (a, s.D - 1.6))
    ruler.head.to(.2, .4, r=-9).to(a - .2, .4, r=0)
    wise = s.add(priest(1060, 826, flip=-1))
    guests = [s.add(noble(330, 800, 0, s=1.02, seated=True)), s.add(cobbler(480, 834, s=1.06, seated=True)), s.add(lady(1230, 806, 3, s=1, seated=True, flip=-1)), s.add(soldier(1350, 834, 0, s=1.04, seated=True, flip=-1))]
    for i, p in enumerate(guests):
        p.hold.swing("r", 3, .9, i * .2, .4, a - .2)
        p.front.hand.add(Node(CUP, 0, 4, size=1.5, o=0).to(a + 1 + i * .15, .3, o=1))
        p.front.hold(a + 1 + i * .15, 60, -140, .5).hold(a + 2.4 + i * .15, 20, -102, .5).hold(a + 3.4 + i * .15, 60, -80, .5)
    ruler.front.hold(a, 90, -150, .5).hold(b, 70, -190, .5).shake(b + .5, s.D - 1.5, 9, .5)
    wise.nod(a + 1.2, 12)
    good = Node(None, kids=[Node(more.lion(0, 0, 1, 1), 0, 80, s=.62, size=1), Node(None, -8, 16, s=.6, kids=[cobbler(0, 0, seated=True, s=.92, front=(112, -76), back=(84, -84))])])
    s.add(thought(520, 300, good, t=b + .2, s=.95))
    bad_man = kebrui(0, 0, s=.62, front=(20, -110), back=(-20, -106))
    bad_man.head.shut(0)
    bad = Node(None, kids=[lying(bad_man, 90, 48, -88), *[Crow(x, y, .6, q, i) for i, (x, y, q) in enumerate(((-60, -30, 1),))]])
    s.add(thought(1090, 300, bad, t=b + (s.D - b) * .42, s=.95))
    s.cam((0, 0, 120, 1.4), (a, 0, 80, 1.24), (b, 0, 50, 1.14), (s.D, 0, 45, 1.12))
    return f
