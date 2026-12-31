"""Bahram and the whip with his name."""
import episodes
from cast import *
from sets import *
from stage import Film
from khosrow_child import giv, giv_rides
from manuchehr import aim, later
from twelve import PURPLE, RED, champion, foot, gudarz, piran, piran_rides

NIGHT_GRASS = ("#7fa58c", "#4f7d6c")


def bahram(x, y, **k):
    """Bahram, the son of Gudarz, in gold with red flowers."""
    return Person(x, y, "#c98f28", None, "helmet", "#4a3626", **{"s": 1.14, "motif": RED, "front": (34, -108), "back": (-28, -102), **k})


def bahram_rides(x, y, rider=True, **k):
    if rider:
        k = {"robe": "#c98f28", "trousers": "#7c1f2c", "hat": "helmet", "beard": "#4a3626", "motif": RED, **k}
    return Horse(x, y, **{"s": .78, "col": "#e9e2d6", "cloth": "#2b4fa0", "mane": "#b9ada0", **k})


class Kneeling(Node):
    """Bahram on one knee, as in the painting. Hands are measured from the hip."""

    def __init__(self, x, y, s=.8, flip=1, front=(100, -24), back=(50, -34), **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        Person.count += 1
        gold = "#c98f28"
        torso = cloth(cr([(-34, -20), (-40, -70), (-30, -104), (0, -112), (30, -104), (38, -70), (32, -20)], True), gold, RED, 18)
        torso += P(cr([(-33, -26), (0, -20), (33, -26), (33, -12), (0, -6), (-33, -12)], True), "#1f6f78", GOLD, 1.4) + P(rib([(1, -106), (4, -124)], [9, 8], 4), "#f6d9bd", INK, 1.1)
        self.hold = Node(None, 4, -92, r=16)
        self.head = Head(face(0, 0, 1.16, beard="#4a3626") + helmet(1, -16, 1.14), 6, -146, 1.16, "#f6d9bd", Person.count, face_at=(0, 0))
        self.back = Arm(-22, -84, gold, 16, hand=back, bend=-1)
        self.front = Arm(24, -88, gold, 16, hand=front, bend=-1)
        self.hold.add(self.back, Node(torso), self.head, self.front)
        self.add(Node(episodes.bw_kneel()), self.hold)


def bizhan(x, y, **k):
    return Person(x, y, "#d9762b", "#2b4fa0", "helmet", None, **{"s": 1.1, "motif": "#f0d078", "front": (34, -108), **k})


def bizhan_rides(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#8a5a3c", "cloth": RED, "mane": "#3b2016", "robe": "#2b4fa0", "trousers": "#d9762b", "hat": "helmet", "motif": "#f0d078", **k})


def tazhav(x, y, **k):
    return Person(x, y, "#3a4256", "#a34a24", "helmet", "#1b1118", **{"s": 1.14, "motif": "#dfe7ee", "front": (34, -108), **k})


def tazhav_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "flip": -1, "col": "#4a3a34", "cloth": "#5a2a52", "mane": "#1b1118", "robe": "#a34a24", "trousers": "#3a4256", "hat": "helmet", "beard": "#1b1118", "motif": "#dfe7ee", **k})


def whip(c="#7a3b22", handle=GOLD, s=1, **k):
    """The whip lies to the right of its handle; the hand is at 0."""
    way = [(52, 14), (104, 26), (150, 70), (130, 122), (70, 128), (44, 156), (90, 178), (160, 160)]
    o = P(rib(way, [6, 6, 5, 5, 4, 3, 1], 50), c, INK, 1.5) + "".join(P(f"M{a - 3:.1f} {b - 3:.1f}l7 5", "none", "#e6bf73", 1.4) for a, b in sample(way, 28)[1:-3])
    o += P(rib([(-48, -14), (4, 0), (56, 15)], [8, 8, 8], 10), handle, INK, 1.6) + "".join(C(-36 + q * 16, -10.5 + q * 4.4, 4.6, (RED, "#dfeaf3", "#2b4fa0")[q % 3], INK, .9) for q in range(6))
    return Node(o, s=s, size=max(1.2, 1.3 * s), **k)


def lance():
    return Node(more.spear(0, 60, 280, 0), size=1.1)


def shield(c, s=1, **k):
    return Node(G(C(0, 0, 46, c, INK, 2) + C(0, 0, 36, "none", GOLD, 3) + shamseh(0, 0, 17, 10), "scale(1 .8)"), s=s, size=1.2, **k)


def fallen(x, y, c, flip=1, s=1, **k):
    """One of the dead, under a cloth, with his helmet beside him."""
    o = cloth(cr([(-150, 4), (-138, -30), (-108, -48), (-70, -36), (10, -50), (90, -34), (142, -26), (156, 4)], True), c, GOLD, 22)
    return Node(o + at_(helmet(0, 0, 1.05), -186, 2, -52), x, y, s=s, sx=flip, size=1.1, **k)


def at_(art, x, y, r=0):
    return G(art, f"translate({x} {y}) rotate({r})")


def bonds(p):
    """Ropes round the arms of a captive."""
    k = "".join(P(cr([(-37, y), (0, y + 9), (38, y)]), "none", c, w) for y in (-150, -138, -126) for c, w in ((INK, 6), ("#e6bf73", 3.6)))
    p.hold.add(Node(k, size=1.3))
    return p


def after_battle(s, seed=0):
    """What is left on the field: flags, lances, shields and covered men."""
    s.add(Node(at_(more.banner(0, 0, 250, RED), 250, 720, -14) + at_(more.banner(0, 0, 250, PURPLE, -1), 1290, 716, 13) + more.spear(130, 730, 160, -8) + more.spear(1450, 724, 170, 12) + more.spear(640, 706, 140, -12), depth=.9, size=1))
    for x, y, c, d, z in ((330, 744, "#2f7a56", 1, .6), (1180, 742, "#7a559c", -1, .6), (760, 728, "#c4382f", 1, .5)):
        s.add(fallen(x, y, c, d, z))


def tear(p, t, x=9, y=-18):
    drop = P("M0 -6Q5 2 0 6Q-5 2 0 -6Z", "#bfe0f0", "#4b7fa0", .8)
    p.head.add(Node(drop, x, y, o=0, size=2).to(t, .3, o=1).to(t + .3, 1.3, IN, y=y + 28).to(t + 1.5, .3, o=0))


def film():
    f = Film("bahram-whip", "#14504f")

    # the crown falls into the dust
    s = f.shot(0, 0, 2)
    s.add(sky("red"), drift(170, 1, 300, 12, c="#e9b89a", c2="#8a3a2c"), far_hills([ROCK[1], ROCK[3]], 420, .35, 4), meadow(640, "#d9b98a", "#a8805a", step=92))
    a = s.at(1)
    s.add(flag(420, 730, 260, RED, 1).to(a - 1.6, .9, IN, r=-78), flag(1200, 730, 280, PURPLE, -1))
    for i in range(4):
        y = 740 + i * 30
        h, g = s.add(champion(1, i, -120 - i * 40, y, s=.5 + i * .03)), s.add(champion(-1, i, 1720 + i * 40, y, s=.5 + i * .03))
        for q, p in enumerate((h, g)):
            p.front.hand.add(blade(165, 1.1) if (i + q) % 2 else spear(210))
            p.front.hold(0, 60, -246, .1).hold(1.4 + i * .15, 132, -150, .2, IN).hold(1.9 + i * .15, 60, -246, .4)
        h.gallop(0, 1.5 + i * .1, x=560 - i * 60)
        g.gallop(0, 1.5 + i * .1, x=860 + i * 70)
        s.add(flash(1.5 + i * .15, .16, fade=.2))
        h.to(a - 2 + i * .15, .25, sx=-1)
        h.gallop(a - 1.8 + i * .15, 2.2, x=-300 - i * 60)
        g.gallop(a - 1.4 + i * .1, 3, x=-260)
    young = s.add(Horse(-240, 850, .8, 1, "#1d1a24", RED, robe="#7a559c", trousers="#f0c25a", hat="none", motif="#f0d078"))
    young.gallop(a - 1.3, 1.5, x=700)
    ring = Node(crown(0, 0, 1.25), 0, -46, size=1.5)
    young.head.add(ring.to(a + .9, .02, o=0))
    s.add(arrow(a + .5, 1500, 330, 745, 500, .4, False))
    loose = s.add(Node(crown(0, 0, 1.5), 703, 480, o=0, size=1.6).to(a + .9, .02, o=1).to(a + .92, .5, OUT, x=800, y=400, r=80).to(a + 1.42, .6, IN, x=930, y=796, r=350).to(a + 2.02, .3, y=776, x=960).to(a + 2.32, .2, IN, y=800, x=980, r=374))
    s.add(dustcloud(975, 806, 130, n=16, o=0).to(a + 2, .1, o=1).to(a + 3, .8, o=0))
    young.rider.to(a + .95, .7, r=-16)
    young.gallop(a + 1.1, 2, x=1900)
    s.cam((0, 0, 30, 1.06), (a, 0, 51, 1.16), (a + 1.2, 60, 63, 1.2), (s.D, 170, 200, 1.8))

    # on the point of his lance
    s = f.shot(0, 2)
    s.add(sky("gold"), drift(170, 1, 900, 10), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 14), meadow(640, "#e0c896", "#b9965f", step=92))
    a = s.at(1)
    watch = [s.add(foot(side, i, 800 - side * (690 - i * 92), 716 + i % 2 * 14, s=.72, depth=.9)) for side in (1, -1) for i in range(4)]
    loose = s.add(Node(crown(0, 0, 1.1), 760, 776, r=12, size=1.6, kids=[Node(None, 0, -10, glow=[90, "#ffe9a088"]).swing("s", .12, 1.2)]))
    foes = [s.add(foot(-1, i, 1240 + i * 130, 800 + i * 20, s=1.05)) for i in range(2)]
    for i, p in enumerate(foes):
        p.walk(.2, a - .7, x=960 + i * 140, pace=.4)
        p.front.hold(a - 1, 90, -90, .5)
    hero = s.add(bahram_rides(-260, 850))
    pike = lance()
    hero.front.hand.add(pike)
    hero.front.hold(0, 70, -200, .1)
    aim(hero.front, pike, 0, 40, .1)
    hero.gallop(.3, a - .3, x=573)
    hero.front.hold(a - 1.2, 100, -50, .7)
    aim(hero.front, pike, a - 1.2, 145, .7)
    loose.to(a, .03, o=0)
    pike.add(Node(crown(0, 0, 1.4), 0, -232, size=1.5, o=0, kids=[Node(None, 0, -10, glow=[110, "#ffe9a0aa"])]).to(a, .03, o=1))
    hero.gallop(a, .7, x=740)
    hero.front.hold(a + .1, 60, -246, .7)
    aim(hero.front, pike, a + .1, 6, .7)
    for i, p in enumerate(foes):
        p.lean(a + .1, -14, .3).lean(a + 1, 0, .5)
        p.walk(a + .1, .5, x=p.now("x") + 90, pace=.3)
        p.front.hold(a + .3, 20, -150, .4)
        p.head.to(a + .5, .4, r=-10)
    for i, p in enumerate(watch):
        p.head.to(a + .4 + i * .05, .4, r=-9)
        p.front.hold(a + .5 + i * .05, 26, -150, .5)
    hero.rear(a + .8, -20, .4, .5)
    hero.to(a + 2.3, .3, sx=-1)
    hero.gallop(a + 2.6, s.D - a - 2.2, x=-300)
    s.cam((0, -60, 51, 1.16), (a, 0, 63, 1.2), (a + 1.6, 0, 39, 1.12), (s.D, -80, 39, 1.12))

    peaks = lambda pals=None: ridge([(-240, 330), (120, 250), (420, 330), (760, 240), (1080, 330), (1400, 230), (1860, 300)], .5, 600, 124, pals or [ROCK[4], ROCK[2], ROCK[1]], 7)
    tents = lambda: Node(more.tent(250, 724, .8, RED, "#f0c25a") + more.tent(1420, 730, .82, "#2b4fa0", "#e39f8f"), depth=.85, size=.9)
    # my name is written on it
    s = f.shot(1, 0, 4)
    s.add(sky("dusk"), peaks(), meadow(660, "#c5c08c", "#8f9468"), tents(), flag(110, 740, 250, RED))
    a, b, c = s.at(1), s.at(2), s.at(3)
    for x, n, d in ((1150, 0, -1), (1270, 2, -1)):
        q = s.add(foot(d, n, x, 744, s=.82, seated=True, front=(30, -70)))
        q.head.at["r"] = 14
        q.hold.swing("r", 1.6, 2.4, n * .2)
    old = s.add(gudarz(980, 830, flip=-1))
    son = s.add(bahram(200, 836))
    son.walk(0, 2, x=640, pace=.46)
    son.front.hold(2.1, 26, -92, .3).hold(2.6, -10, -88, .4)
    son.back.hold(2.1, -40, -78, .4)
    son.head.to(2.2, .4, r=14).to(a - .5, .4, r=0)
    son.talk((a, b - .2), (b, c - .2), (c, s.D - .3))
    son.front.hold(a - .4, 88, -140, .6).hold(b, 60, -160, .5).hold(c, 90, -120, .5).hold(c + 1.6, 16, -134, .5)
    old.front.hold(a + .5, 22, -142, .7)
    old.head.to(b + .6, .5, r=9)
    s.add(thought(800, 262, Node(None, kids=[whip(s=1.05, x=-62, y=-36), Node(None, -60, -40, glow=[130, "#ffe9a077"]).swing("s", .1, 1.4)]), t=a + .2, s=.95).to(c - .4, .5, o=0))
    laugh = piran(0, 96, s=.62, front=(80, -160))
    laugh.front.hand.add(whip(s=.8, r=-20))
    laugh.hold.swing("r", 5, .6)
    s.add(thought(800, 262, laugh, t=c, s=.95, light="#7d1f1488"))
    son.head.to(c + 1.6, .6, r=16)
    s.cam((0, -120, 70, 1.2), (a, 0, 34, 1.1), (s.D, 0, 40, 1.12))

    # seven whips of gold
    s = f.shot(1, 4)
    dark = Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(sky("dusk"), dark.to(b, 2, o=1), twinkle(30, o=0).to(c - .5, 1, o=1), peaks([ROCK[4], more.NIGHT[0], ROCK[2]]), meadow(660, "#a9b08c", "#77866a"), tents(), flag(110, 740, 250, RED))
    horse = s.add(bahram_rides(330, 846, False, s=.76, flip=-1))
    s.add(rug(1090, 752, 440, 74, "#1a3277", "#7c1f2c"))
    colours = [("#8a2433", GOLD), ("#1f6f78", "#dfe7ee"), ("#7a3b22", "#f0d078"), ("#7a559c", GOLD), ("#2f7a56", "#e6bd5a")]
    for i, (q, w) in enumerate(colours):
        s.add(whip(q, w, .62, x=940 + i * 72, y=768 + i % 2 * 12).to(1 + i * .2, .2, s=.72).to(1.2 + i * .2, .3, s=.62))
        s.add(Node(None, 950 + i * 72, 776, o=0, glow=[46, "#fff6c0cc"]).to(.8 + i * .25, .2, o=1).to(1.1 + i * .25, .5, o=.25))
    old = s.add(gudarz(1330, 826, flip=-1))
    big = s.add(giv(900, 832, flip=-1))
    big.front.hand.add(whip("#8a2433", GOLD, .8, r=60))
    big.back.hand.add(whip("#1f6f78", "#dfe7ee", .8, r=70))
    big.front.hold(.2, 92, -150, .6).hold(a, 100, -160, .3).hold(b, 90, -120, .5)
    big.back.hold(.3, 66, -128, .6)
    big.talk((a, b - .2), (b, c - .4))
    big.lean(b, 9, .5)
    son = s.add(bahram(620, 836))
    son.head.to(a, .3, r=-7).to(a + .5, .3, r=7).to(a + 1, .3, r=0)
    son.front.hold(a + .2, 84, -150, .5).hold(b + .4, 30, -106, .5)
    old.front.hold(b, 90, -150, .5)
    son.turn(b + 1.1, -1)
    son.walk(b + 1.4, 1, x=400, pace=.4)
    son.hide(c + .1, .2)
    horse.hide(c + .1, .2)
    ride = s.add(later(bahram_rides(330, 846, s=.76, flip=-1), c + .05))
    ride.gallop(c + .5, 1.6, x=-420, ease=IN)
    big.front.hold(c + .2, 100, -170, .4)
    big.walk(c + .3, .9, x=760, pace=.35)
    s.cam((0, 90, 74, 1.24), (b, 40, 66, 1.2), (c, -90, 46, 1.13), (s.D, -110, 40, 1.12))

    night = lambda y=640: [sky("night"), twinkle(), moonlight(420, 180), drift(190, .9, 1000, 6, c="#cfd9ee", c2="#5d7dc0"), far_hills(more.NIGHT, 430, .35, 28), meadow(y, *NIGHT_GRASS)]
    # the moon on the battlefield
    s = f.shot(2, 0, 2)
    s.add(*night())
    after_battle(s)
    a = s.at(1)
    s.add(fallen(1010, 796, "#7a559c", 1, 1.05))
    ride = s.add(bahram_rides(-240, 836, s=.74))
    ride.step(0, a - .5, x=440, period=1.1)
    ride.head.to(1.5, .6, r=11)
    ride.rider.to(a - .3, .25, o=0)
    son = s.add(later(Kneeling(720, 826, front=(70, -20), back=(40, -20)), a - .25))
    son.head.at["r"] = 10
    son.front.hold(a + .3, 60, -128, .7)
    son.hold.swing("r", 2.4, 1.2, 0, a + .8, s.D)
    tear(son, a + .5, 7, 6)
    tear(son, a + 2.2, 7, 6)
    s.add(shield("#8a2433", 1, x=1250, y=824), shield("#2b4fa0", .8, x=560, y=790))
    s.cam((0, -120, 26, 1.08), (a, -20, 63, 1.2), (s.D, 30, 129, 1.5))

    # he finds the whip, and loses the horse
    s = f.shot(2, 2)
    s.add(*night(650))
    after_battle(s)
    a, b, c = s.at(1), s.at(2), s.at(3)
    lost = s.add(whip(x=850, y=758, s=1.05), Node(None, 890, 780, glow=[170, "#ffe9a077"]).swing("s", .12, 1.4))[0]
    horse = s.add(bahram_rides(400, 836, False, s=.76))
    up = s.add(bahram_rides(400, 836, s=.76).hide(a - .1, .15))
    up.head.to(.3, .5, r=10)
    son = s.add(later(Kneeling(720, 826), a))
    son.front.hold(a + .4, 98, -28, .5)
    lost.hide(a + 1.1, .1)
    son.front.hand.add(whip(s=1.15, r=-16, o=0).to(a + 1.1, .1, o=1))
    son.front.hold(a + 1.5, 66, -140, .7)
    son.head.to(a + 1.6, .5, r=-6)
    mares = Node(None, kids=[Horse(-90, 90, .34, 1, "#c98f6a", "#e39f8f", "#5a3620"), Horse(100, 96, .34, 1, "#8f8a96", "#7a559c", "#3a3a4a")])
    for q in mares.kids:
        q.hold.swing("r", 4, 1.1)
    s.add(thought(1130, 262, mares, t=b, s=.95).to(c - .2, .6, o=0))
    horse.hold.to(b + .1, .3, r=-5)
    horse.rear(b + .8, -26, .4, .5)
    stand = s.add(later(bahram(700, 836), b + .7))
    stand.front.hand.add(whip(s=.7, r=80))
    son.hide(b + .75, .2)
    stand.turn(b + .8, -1)
    stand.back.hold(b + 1, -30, -100, .3)
    stand.front.hold(b + 1.1, 92, -160, .4)
    horse.gallop(b + 2.3, 1.7, x=1950, y=790, ease=IN)
    stand.turn(b + 2.6, 1)
    stand.walk(b + 2.8, 1.3, x=900, pace=.32)
    stand.front.hold(b + 2.9, 96, -160, .4).hold(c, 34, -100, .7)
    stand.head.to(c, .6, r=13)
    s.cam((0, -40, 72, 1.22), (a + 1, 0, 135, 1.5), (b, 0, 40, 1.12), (c, 40, 40, 1.12), (s.D, 90, 97, 1.34))

    # a hundred riders
    s = f.shot(3, 0, 2)
    s.add(sky("dawn"), sun(260, 200), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 28), meadow(650, "#d5d6a0", "#a3a56c"))
    a = s.at(1)
    band = [s.add(champion(-1, i, 1900 + (i % 5) * 120, 716 + i // 5 * 52, s=.46 + i // 5 * .06)) for i in range(10)]
    for i, h in enumerate(band):
        h.front.hand.add(spear(210) if i % 2 else blade(165, 1.1))
        h.front.hold(0, 60, -246, .1)
        h.gallop(0, a + .3, x=h.at["x"] - 900 - (i % 2) * 40)
    son = s.add(bahram(420, 836, s=1.2))
    s.add(Node(P("M-60 20Q0 -26 70 16Q10 40 -60 20Z", "#a89a72", INK, 1.6) + "".join(at_(P("M0 0V-70", "none", "#a8743f", 4) + P("M0 -56l-8 -9v-16l8 7l8 -7v16Z", "#f7f3ea", INK, .9), x, 6, r) for x, r in ((-30, -16), (-10, -6), (12, 5), (34, 15))), 300, 826, size=1.2))
    son.front.hand.add(later(bow(0, 0, 0, 1), a - .3))
    buckler = shield("#8a2433", 1.15, y=36)
    son.back.hand.add(buckler)
    son.front.hold(a - 1.4, 96, -160, .5)
    son.back.hold(.8, -8, -258, .7)
    for i in range(4):
        s.add(arrow(1 + i * .5, 1300, 200 + i * 30, 380 + i * 40, 520, .5, False))
    n = int((s.D - a - .4) / .85)
    for i in range(n):
        t = a + .2 + i * .85
        son.front.hold(t, 100, -160, .1).hold(t + .3, 92, -158, .3)
        k = (5, 6, 0, 7, 2, 8, 1, 9)[i % 8]
        h = band[k]
        s.add(arrow(t, 560, 636, h.now("x") - 20, h.at["y"] - 200, .35, False))
        h.rear(t + .4, -18, .2, .1)
        h.to(t + .9, .25, sx=1)
        h.gallop(t + 1.1, 1.6, x=2100)
        s.add(arrow(t + .3, 1350, 190, 400, 560, .5, False))
    s.cam((0, 40, 20, 1.06), (a, -20, 40, 1.12), (s.D, -50, 73, 1.24))

    # bread and salt
    s = f.shot(3, 2, 7)
    s.add(sky("day"), sun(1290, 170), drift(180, 1, 300, 12), far_hills(None, 430, .35, 28), meadow(650))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    s.add(flag(1500, 740, 250, PURPLE, -1))
    guards = [s.add(champion(-1, i, 1330 + i * 150, 740 + i * 12, s=.5)) for i in range(2)]
    son = s.add(bahram(480, 836, s=1.2))
    son.back.hand.add(shield("#8a2433", 1))
    son.back.hold(0, -20, -96, .1)
    lord = s.add(piran_rides(1800, 846))
    lord.step(0, a - .1, x=960, period=.95)
    lord.talk = lord.head.talk
    lord.talk((a, b - .1), (b, c - .2))
    lord.front.hold(a, 92, -170, .5).hold(b, 100, -140, .5)
    meal = P("M-120 40H120L104 62H-104Z", "#7a3b22", INK, 1.6) + "".join(P(cr([(x - 44, y), (x - 30, y - 18), (x + 30, y - 18), (x + 44, y), (x, y + 8)], True), "#e0b070", INK, 1.5) + "".join(C(x + q * 14, y - 9, 2.4, "#a8743f") for q in (-1, 0, 1)) for x, y in ((-54, 34), (-44, 14))) + P(cr([(26, 6), (96, 6), (78, 40), (44, 40)], True), "#2b9aa8", INK, 1.5) + P("M30 6L48 -14L62 -20L78 -12L92 6Z", "#ffffff", INK, 1.2)
    s.add(thought(720, 255, Node(meal, size=1.3), t=a + .2, s=.9).to(c - .3, .5, o=0))
    son.head.to(a + .6, .5, r=-9)
    son.front.hold(b + .5, 14, -132, .6)
    son.talk((c, d - .2))
    son.front.hold(c, 96, -160, .5)
    s.add(thought(720, 255, bahram_rides(0, 92, False, s=.36), t=c + .1, s=.9).to(d + .7, .6, o=0))
    for q in range(3):
        lord.head.to(d + .1 + q * .5, .22, r=9).to(d + .35 + q * .5, .22, r=-5)
    lord.head.to(d + 1.7, .4, r=15)
    lord.front.hold(d, 60, -110, .5)
    lord.to(d + 1.9, .35, sx=1)
    lord.step(d + 2.3, s.D - d - 2.2, x=1290, period=1.2)
    son.front.hold(d + 1.8, 34, -104, .7)
    son.head.to(d + 1.6, .5, r=8)
    s.cam((0, 60, 34, 1.1), (a, 0, 40, 1.12), (d, 0, 40, 1.12), (s.D, 60, 40, 1.12))

    # Tazhav
    s = f.shot(3, 7)
    s.add(sky("storm"), drift(160, 1.2, 200, 14, c="#dfe7ee", c2="#5d7da3"), far_hills([ROCK[4], ROCK[2]], 430, .35, 28), meadow(650, "#b9bc93", "#868c68"))
    m = s.D * .5
    ring = [s.add(champion(-1, i, x + (-500 if x < 800 else 500), y, s=z, flip=1 if x < 800 else -1)) for i, (x, y, z) in enumerate(((170, 736, .54), (400, 716, .5), (1200, 716, .5), (1440, 736, .54)))]
    for h in ring:
        h.front.hand.add(spear(210))
        h.front.hold(0, 90, -140, .1)
        h.gallop(0, 1.3, x=h.at["x"] + (500 if h.at["x"] < 800 else -500))
    son = s.add(bahram(760, 836, s=1.2, flip=1))
    son.front.hand.add(blade(165, 1.1))
    son.front.hold(0, 60, -236, .1).hold(1.5, 104, -150, .15, IN).hold(1.8, 50, -236, .3).hold(2.4, 104, -150, .15, IN).hold(2.7, 60, -230, .3)
    foe = s.add(tazhav_rides(-380, 850, flip=1))
    foe.front.hand.add(blade(165, 1.2))
    foe.front.hold(0, 40, -250, .1).hold(m + .15, 128, -130, .14, IN)
    foe.gallop(m - 1.3, 1.5, x=540)
    s.add(flash(m + .28, .8, "#ffffff"), Node(wash="#120e22", o=0).to(m + .35, .9, o=.72))
    son.lean(m + .3, 26, .4)
    son.to(m + .5, .7, IN, r=80, y=846).to(m + 1.4, .5, o=0)
    s.add(later(Node(helmet(0, 0, 1.3), 900, 640, size=1.6), m + .5, .1).to(m + .6, .5, IN, y=800, x=990, r=100))
    s.cam((0, 0, 40, 1.12), (m, -20, 73, 1.24), (s.D, 40, 146, 1.6))

    def lies(x=760, y=780, **k):
        him = bahram(0, 0, s=1.12, front=(22, -112), back=(-20, -106), **k)
        him.head.at["r"] = 6
        return him, Node(None, 0, 0, kids=[lying(him, x, y, -86)])

    # his brother and Bizhan
    s = f.shot(4, 0, 2)
    s.add(sky("dusk"), sun(1290, 330), far_hills([ROCK[4], ROCK[2]], 430, .35, 28), meadow(650, "#c9b88c", "#94855f"))
    after_battle(s)
    a = s.at(1)
    him, bed = lies(820)
    him.head.shut(0, a + 1.9)
    s.add(bed)
    one, two = s.add(giv_rides(-460, 780, s=.66)), s.add(bizhan_rides(1980, 790, s=.62, flip=-1))
    one.gallop(0, a - 1.6, x=300)
    two.gallop(.2, a - 1.6, x=1230)
    for h, w in ((one, 1), (two, -1)):
        h.head.to(.6, .4, r=10).to(1.3, .5, r=-6).to(2, .4, r=8)
        h.rider.to(a - 1.2, .2, o=0)
    big = s.add(later(giv(430, 834, seated=True, s=1.16, front=(60, -80), back=(48, -76)), a - 1.1))
    lad = s.add(later(bizhan(1020, 832, seated=True, flip=-1, front=(20, -140), back=(6, -132)), a - 1))
    big.lean(a - .6, 13, .5)
    big.head.at["r"] = 12
    lad.head.at["r"] = 14
    lad.hold.swing("r", 2, 1.2, 0, a, s.D)
    for q in range(2):
        tear(big, a + .1 + q * 1.4)
        tear(lad, a + .5 + q * 1.4)
    him.head.to(a + 1.9, .5, r=14)
    him.front.hold(a + 2.2, 70, -150, .8)
    big.front.hold(a + 2.3, 84, -60, .7)
    s.cam((0, 0, 26, 1.08), (a - .6, -40, 79, 1.26), (s.D, -120, 149, 1.62))

    # the lasso
    s = f.shot(4, 2, 3)
    s.add(sky("night"), twinkle(), moonlight(1290, 170), far_hills(more.NIGHT, 430, .35, 48), meadow(650, *NIGHT_GRASS))
    big, foe = s.add(giv_rides(-300, 850)), s.add(tazhav_rides(700, 846, flip=1))
    foe.gallop(0, 1.8, x=1080)
    big.gallop(0, 1.8, x=470)
    big.front.hold(0, 40, -250, .1).shake(.1, 1.3, 30, .4).hold(1.4, 130, -170, .25, IN)
    way = [(0, 0), (150, -50), (300, -46), (470, 0)]
    line = P(cr(way), "none", INK, 7) + P(cr(way), "none", "#e6bf73", 4.4)
    s.add(Node(line, 572, 510, sx=.05, o=0, size=1.1).to(1.55, .05, o=1).to(1.58, .35, OUT, sx=1))
    noose = Node("".join(P(cr([(-48, y), (0, y + 12), (50, y)]), "none", c, w) for y in (-158, -146) for c, w in ((INK, 8), ("#e6bf73", 5))), o=0, size=1.2)
    foe.rider.add(noose.to(1.9, .1, o=1))
    foe.front.hold(2, 40, -110, .3)
    foe.rider.to(2, .5, r=-16)
    foe.rear(1.95, -14, .3, .2)
    foe.head.to(2.2, .4, r=12)
    s.cam((0, -40, 39, 1.12), (s.D, 0, 79, 1.26))

    # let him live
    s = f.shot(4, 3)
    s.add(sky("night"), twinkle(), moonlight(260, 180), far_hills(more.NIGHT, 430, .35, 28), meadow(650, *NIGHT_GRASS))
    after_battle(s)
    s.add(candle(300, 776, .8))
    a, b = s.at(1), s.at(2)
    him, bed = lies(720)
    s.add(bed)
    lad = s.add(bizhan(300, 834, seated=True, front=(70, -70), back=(50, -60)))
    lad.head.at["r"] = 13
    foe = s.add(bonds(tazhav(1130, 832, flip=-1, seated=False, front=(12, -96), back=(4, -92))))
    foe.lean(.2, 16, .5)
    foe.head.at["r"] = 12
    big = s.add(giv(940, 836, flip=-1))
    big.front.hold(.1, 60, -110, .1)
    him.head.talk((.1, a - .3))
    him.front.hold(.1, 90, -170, .6).shake(.8, a - .4, 7, .9)
    big.head.to(.4, .5, r=9)
    big.turn(a - .2, 1)
    big.front.hand.add(later(blade(165, 1.1), a - .1))
    big.front.hold(a - .1, 20, -240, .4)
    big.back.hold(a, -10, -150, .4)
    him.front.hold(a - .2, 60, -150, .5).hold(a + 1.6, 20, -112, .8)
    foe.lean(a + .1, -10, .4)
    big.front.hold(a + .9, 104, -140, .14, IN)
    s.add(flash(a + 1, .9, "#7d1f14", .8))
    foe.to(a + 1.05, .3, o=0)
    crowded = s.add(Node(wash="#0b1020", o=0).to(a + 1, .5, o=.6).to(b - .9, .9, o=.12))
    big.hide(b - 1, .2)
    grief = giv(900, 834, seated=True, s=1.16, flip=-1, front=(16, -140), back=(2, -132))
    grief.head.at["r"] = 14
    s.nodes.insert(s.nodes.index(crowded), later(grief, b - 1))
    grief.hold.swing("r", 2.4, 1.2, 0, b - .4, s.D)
    him.head.to(b + .3, .8, r=2)
    him.head.shut(b + .8)
    s.add(Node(None, 470, 740, glow=[330, "#fff0b055"], o=0).to(b + .6, 1.4, o=1))
    s.cam((0, 0, 73, 1.24), (a, 60, 79, 1.26), (a + 1.6, 60, 88, 1.3), (b, -60, 118, 1.44), (s.D, -110, 149, 1.62))

    # a tomb like a palace
    s = f.shot(5, 0)
    a, b = s.at(1), s.at(2)
    s.add(sky("gold"), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 58), meadow(650))
    s.add(trees(("cypress", 170, 760, 380), ("cypress", 1430, 760, 380), ("blossom", 330, 750, 300)))
    house = rect(400, 300, 800, 440, "#f3e2c2", INK, 2) + tiles(410, 330, 780, 400, "#1f6f78", RED, "#f3e2c2", 30) + merlons(392, 300, 816, "#1f6f78")
    dome = P(cr([(620, 300), (600, 240), (660, 160), (800, 96), (940, 160), (1000, 240), (980, 300)]) + "Z", "#2b9aa8", INK, 2) + "".join(P(f"M{800 + q} 300Q{800 + q * 1.25} 190 800 100", "none", GOLD, 2.4) for q in (-120, -60, 0, 60, 120)) + rect(610, 292, 380, 14, GOLD, INK, 1.4)
    arch_ = archp(590, 740, 420, 410)
    s.add(Node(dome + house + P(arch_, "#3a2140", GOLD, 9) + clip(arch_, vine(610, 372, 990, 372, 14, GOLD, 70) + rect(590, 690, 420, 60, "#7c1f2c", INK, 1.4)) + rect(370, 736, 860, 26, "#d9d2e6", INK, 1.8), size=1.1))
    s.add(Node(None, 800, 560, glow=[300, "#ffe9a066"]).swing("s", .06, 2))
    s.add(Node(more.throne(170, 190, "#fbf6ea"), 800, 726, size=1.3))
    him = s.add(bahram(800, 688, s=1, seated=True, front=(40, -60), back=(-40, -60)))
    him.head.shut(0)
    him.body.swings.clear()
    him.head.swings.clear()
    s.add(Node(crown(0, 0, 1.3), 800, 430, size=1.6, o=0, kids=[Node(None, 0, -10, glow=[120, "#fff0b0aa"]), Node(P("M0 -34V-64", "none", GOLD, 3))]).to(a + .6, 1, o=1).swing("y", 2, 3))
    s.add(candle(620, 736, .7), candle(980, 736, .7))
    big, lad = s.add(giv(-140, 836)), s.add(bizhan(-280, 830))
    big.walk(0, a - .2, x=440, pace=.5)
    lad.walk(0, a - .2, x=290, pace=.5)
    old = s.add(gudarz(1740, 836, flip=-1))
    old.walk(0, a - .2, x=1170, pace=.5)
    for i, p in enumerate((big, lad, old)):
        p.head.to(a, .6, r=14)
        p.front.hold(a + .2 + i * .2, 18, -138, .6)
        p.lean(b, 12, .8)
    s.add(petals(800, 260, 1300, 26, o=0).to(b - .4, .8, o=1))
    s.cam((0, 0, 11, 1.04), (a, 0, 39, 1.12), (s.D, 0, 102, 1.36))
    return f
