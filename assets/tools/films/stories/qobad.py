"""Qobad, who forgot the man that had freed him."""
from functools import lru_cache
from cast import *
from sets import *
from stage import Film
from bahram_khaqan import poor
from ferdowsi_son import desk, pen
from luri import with_drum
from manuchehr import aim, later
from mazdak import qobad as grown
from nowzar import horn
from piruz import leader, qobad_rides, sufaray, sufaray_rides, turk_foot, turk_rides
from shapur_child import babe, cradled
from shirin import tears
from sudabeh import litter

RED, GREEN, BLUE, TEAL, YELLOW, PURPLE, ORANGE, ROSE = "#c4382f", "#2f7a56", "#2b4fa0", "#1f6f78", "#f0c25a", "#7a559c", "#d9762b", "#a8396b"
STAND = dict(front=(32, -108), back=(-26, -104))
STEEL = "#8793a3"
SIT = dict(seated=True, front=(56, -80), back=(-54, -70))


def young(x, y, hat="crown", **k):
    """The king of sixteen years, still without a beard."""
    return Person(x, y, TEAL, "#c98f28", hat, None, **{"motif": "#f0d078", "s": 1.12, **STAND, **k})


def plain(x, y, **k):
    """Qobad on his flight, in the clothes of a traveller, as in the painting."""
    return Person(x, y, "#9a8a6c", "#5d6f8c", "none", "#2a1a14", **{"motif": "#8ea0b8", "sash": "#8a5a3c", "hair": "#241914", "s": 1.14, **STAND, **k})


def zarmehr(x, y, **k):
    return Person(x, y, "#5b6b3a", "#8a7a5a", "turban", "#241914", **{"motif": "#c9b98a", "hatc": "#8a5a3c", "sash": "#a8743f", "s": 1.14, **STAND, **k})


def farmer_(x, y, **k):
    """The landowner."""
    return Person(x, y, "#c9a56a", "#7a5a3c", "cap", "#d5cdc2", **{"motif": "#a07a48", "hatc": "#5b6b3a", "sash": "#b5563a", "s": 1.1, **STAND, **k})


def girl(x, y, **k):
    """His daughter, with two black plaits and flowers in her hair."""
    return Person(x, y, "#c8603f", "#f0c98a", "veil", female=True, **{"hatc": "#db563f", "motif": "#f0d9a8", "sash": "#5f8a7a", "step": 14, "s": 1.08, **STAND, **k})


def shapur(x, y, **k):
    """Shapur of Rey, who hated Sufaray."""
    return Person(x, y, "#3a4a5a", ROSE, "helmet", "#17120f", **{"motif": YELLOW, "s": 1.16, **STAND, **k})


def shapur_rides(x, y, **k):
    return Horse(x, y, **{"s": .82, "col": "#3b2f3a", "cloth": ROSE, "mane": "#17120f", "robe": ROSE, "trousers": "#3a4a5a", "hat": "helmet", "beard": "#17120f", "motif": YELLOW, **k})


def jamasp(x, y, **k):
    """The little brother."""
    return Person(x, y, "#d9762b", "#f3e3b8", "diadem", None, **{"motif": "#c98f28", "s": .74, **STAND, **k})


def whisperer(x, y, n=0, **k):
    robe, coat, hatc, beard = [("#4a4260", "#7a5a80", "#5d5580", "#241914"), ("#5b5a2f", None, "#a8396b", "#8d8478")][n]
    return Person(x, y, robe, coat, "turban", beard, **{"hatc": hatc, "motif": "#a99bc0" if n == 0 else "#b9b07a", "s": 1.12, **STAND, **k})


def people(x, y, n=0, **k):
    """Townspeople and soldiers, all in their daily clothes."""
    if n % 4 == 1:
        return Person(x, y, ("#7a8a9c", "#8a6a4a")[n // 4 % 2], None, "helmet", "#241914", **{"motif": None, "s": 1.04, **STAND, **k})
    robe, coat, hat, beard, hatc = [("#a88a5a", None, "cap", "#4a3626", "#8a4f2c"), None, ("#8a6f86", "#d9cbb0", "veil", None, "#d9c3b0"), ("#6f8a6a", "#c9b48a", "turban", "#8d8478", "#5b6b3a")][n % 4]
    return Person(x, y, robe, coat, hat, beard, hat == "veil", **{"motif": None, "hatc": hatc, "sash": "#7a5a3c", "s": 1.04, **STAND, **k})


def fetters(trail=True):
    """Irons on both feet, and the chain between them; it is put into a person, at the floor."""
    links = [(-14, 2), (-4, 8), (8, 10), (18, 3)] + ([(34, 9), (50, 13), (66, 10), (82, 13), (98, 9)] if trail else [])
    o = "".join(P(f"M{x} {y}m-9 0a9 5 0 1 0 18 0a9 5 0 1 0 -18 0", "none", c, w) for c, w in ((INK, 6), ("#b3bfcc", 3)) for x, y in links)
    return Node(o + "".join(rect(x - 12, -13, 25, 11, STEEL, INK, 1.6) for x in (-14, 18)), size=1.6)


def bound(p, trail=True):
    p.irons = fetters(trail)
    p.add(p.irons)
    return p


def ring_(s=1, light=True):
    """The ring with the dark red stone."""
    a = Node(None, s=s)
    if light:
        a.add(Node(None, glow=[70, "#fff0b0aa"]).swing("s", .12, 1.6))
    return a.add(Node(C(0, 4, 12, "none", INK, 7) + C(0, 4, 12, "none", GOLD, 4.4) + P("M-9 -9L-5 -17H5L9 -9L0 1Z", RED, INK, 1.3) + P("M-4 -14H2", "none", "#fff", 1.4), size=2.4))


def paper(s=.62):
    return Node(more.scroll(0, 0), 0, 0, s=s, size=1.2)


def bring(p, thing, *places):
    """The front hand goes to places (time, x, y), and what it holds stays upright. The first is the beginning."""
    if thing not in p.front.hand.kids:
        p.front.hand.add(thing)
    for i, (t, x, y) in enumerate(places):
        p.front.hold(t, x, y, .5 if i else .01)
        aim(p.front, thing, t if i else .01, 0, .5 if i else .01)


def green_shower(x, y, **k):
    return Node(None, x, y, dust=dict(n=26, box=[-90, -10, 90, 10], vy=130, sway=10, life=1.5, size=[3, 6], colors=["#3fae7a", "#8fe0b0", GOLD, "#dff5e6"]), **k)


@lru_cache
def hills(n=0):
    """The mountains: warm, cool or by night; and the same drawing for all places, so that the film stays small."""
    return far_hills(([ROCK[1], ROCK[3]], [ROCK[4], ROCK[3], ROCK[0]], more.NIGHT)[n], (420, 400, 430)[n], .35, (23, 31, 14)[n])


@lru_cache
def ground_(c1="#e4dcb0", c2="#c4ba88", flowers=True):
    return meadow(620, c1, c2, flowers=flowers)


@lru_cache
def farm():
    """The village of the landowner, his house on the left and the stream before it."""
    house_ = more.house(-40, 700, 420, 280)
    small = "".join(more.house(*p) for p in ((720, 640, 180, 130), (930, 630, 150, 110), (1480, 660, 230, 170)))
    rows = "".join(P(f"M{1080 + i * 12} {690 - i * 12}H{1400 - i * 6}", "none", "#8a6a35", 4) + "".join(P(f"M{1090 + i * 12 + k * 17} {690 - i * 12}q-5 -10 -2 -20M{1090 + i * 12 + k * 17} {690 - i * 12}q5 -10 4 -18", "none", ("#6f9a3f", "#8fb04a")[k % 2], 3) for k in range(17 - i)) for i in range(5))
    return [ground_("#dfe6b4", "#a9c088"), Node(small + rows, depth=.85, size=.9), Node(house_ + cypress(440, 700, 330), depth=.92, size=1)]


def hamlet(kind="day", seed=0):
    """The village of the landowner, his house on the left."""
    return [sky(kind), drift(160, 1, 420 + seed * 60, 9), hills(1), *farm()]


def gate(x, y, s=1):
    """The gate of the city, with its towers."""
    o = more.castle(-260, 0, 520, 380, TEAL, ORANGE, door=False, top=BLUE) + P(archp(-86, 0, 172, 250), "#1a1430", GOLD, 6)
    return Node(o, x, y, s=s, size=1)


def seven(s, y, x0, gap, go, t0, dur, size=.62, king=None, period=.6, dark=False):
    """The seven riders: Qobad, Zarmehr and the five."""
    robes = [("#6b5a4a", "#3a3a4a", "#4a3a30"), ("#4a5a6a", "#5a4a3a", "#8a7a6a"), ("#7a5a4a", "#3f4a3a", "#2b2630"), ("#5a4a6a", "#4a4a3a", "#6a5040"), ("#4a6a5a", "#4a3a3a", "#a08a70")]
    out = []
    for i in range(7):
        x = x0 - i * gap
        if i == 0:
            h = Horse(x, y + 16, s=size * 1.08, col="#dcd7cf", cloth="#7a5a80", mane="#8d8794", robe="#5d6f8c", trousers="#9a8a6c", hat="none", beard="#2a1a14", motif="#8ea0b8")
        elif i == 1:
            h = Horse(x, y - 8, s=size * 1.04, col="#8a4f2c", cloth="#5f7f55", mane="#2a1a14", robe="#8a7a5a", trousers="#5b6b3a", hat="turban", beard="#241914", motif="#c9b98a")
        else:
            robe, trousers, col = robes[i - 2]
            h = Horse(x, y + (-22, 12, -30, 4, -14)[i - 2], s=size, col=col, cloth=("#7a4a3a", "#4a5a4a")[i % 2], mane=mix(col, "#000000", .4), robe=robe, trousers=trousers, hat=("cap", "turban")[i % 2], hatc="#6a5a4a", beard=(None, "#241914", "#4a3626")[i % 3], motif=None)
        (h.gallop if period < .8 else h.step)(t0, dur, x=x + go, period=period + i * .013)
        out.append(h)
    for h in sorted(out, key=lambda h: h.at["y"]):
        s.add(h)
    return out


def lift(s, d=50):
    """The people in front stand a little higher, so that their feet and the irons can be seen."""
    for n in s.nodes:
        if n.at["y"] > 780:
            n.at["y"] -= d
            if "y" in n.keys:
                n.keys["y"] = [(t, v - d, e) for t, v, e in n.keys["y"]]


def film():
    f = Film("qobad", "#1f4a7a")
    palace = hall(560, a="#1f4a7a", b="#c98f28", bg="#f3e6cc")
    dark = hall(560, a="#1f4a7a", b="#c98f28", bg="#f3e6cc", night=True)
    carpet = rug(800, 640, 1040, 220, "#1f4a7a", "#7c1f2c")
    throne = lambda x, c=RED: seat(x, 742, c, s=1.2)

    # sixteen years old
    s = f.shot(0, 0, .55)
    a = .3
    s.add(*palace, carpet, throne(800))
    boy = s.add(young(800, 697, s=1.14, **SIT))
    for i, x in enumerate((210, 350, 490, 1110, 1250, 1390)):
        p = s.add(noble(x, 812 + i % 2 * 22, i, s=1.05, flip=1 if x < 800 else -1))
        p.lean(.5 + i * .1, 15, .5).lean(1.7 + i * .1, 0, .5)
        if i in (2, 3):
            p.front.hold(a + 2 + i * .1, 84, -196, .5)
        else:
            p.nod(a + 2 + i * .15, 8, .4)
    boy.talk((a, s.D - 1.2))
    boy.front.hold(a, 86, -166, .5).shake(a + .6, a + 2.2, 8, .7).hold(s.D - 1.8, 60, -84, .6)
    boy.head.to(1, .5, r=6)
    s.add(green_shower(800, 430, o=0).to(a + 2.8, .4, o=1))
    s.cam((0, 0, 30, 1.08), (a, 0, 50, 1.2), (s.D, 0, 70, 1.42))

    # Sufaray does the work
    s = f.shot(0, .55, 2)
    a = s.at(1)
    s.add(*palace, carpet, throne(1090))
    boy = s.add(young(1090, 697, s=1.14, flip=-1, **{**SIT, "back": (-40, -96)}))
    boy.head.to(.6, .7, r=9)
    hero = s.add(sufaray(660, 826))
    clerk = s.add(Person(850, 844, "#f3efe2", GREEN, "turban", None, seated=True, s=1.04, flip=-1, hatc=BLUE, front=(70, -88), back=(44, -50)))
    s.add(desk(770, 866))
    clerk.front.hand.add(pen())
    clerk.front.shake(.2, s.D - .3, 10, .45)
    clerk.head.at["r"] = 8
    for i, x in enumerate((-160, -330, -500)):
        p = s.add(noble(x, 812 + i * 12, i + 3, s=1.04))
        p.walk(0, 2.2, x=x + 640, pace=.42)
        bring(p, paper(.5), (0, 50, -120), (1.6 + i * .5, 84, -150), (3.2 + i * .5, 50, -112))
    hero.turn(.2, -1)
    hero.talk((1, a - .2), (a + 1, s.D - .5))
    hero.front.hold(.4, 92, -150, .5).hold(2, 60, -120, .4).hold(2.8, 96, -164, .5).hold(a, 40, -190, .6).hold(a + 3, 84, -130, .6)
    cell = Node(None, kids=[bound(young(-86, 92, "none", s=.62)), sufaray(76, 92, s=.68, flip=-1)])
    cell.kids[1].front.hold(a + .8, 118, -60, .7)
    cell.kids[1].lean(a + .8, 14, .6)
    cell.kids[0].irons.to(a + 2, .5, IN, y=70, o=0)
    cell.kids[0].front.hold(a + 2.4, 60, -200, .4)
    s.add(thought(760, 270, cell, t=a, s=1.02))
    s.cam((0, -120, 50, 1.18), (a, -40, 30, 1.14), (s.D, 0, 30, 1.2))

    # home to Shiraz
    s = f.shot(0, 2)
    s.add(sky("day"), sun(1280, 170), drift(150, 1, 200, 12), hills(0), Node(cypress(1180, 660, 300) + cypress(1250, 668, 240) + blossom(1390, 676, 280, seed=6), depth=.7, size=.9), ground_())
    for i in range(4):
        r = s.add(knight(330 - i * 210, 716 + i % 2 * 18, i, s=.52))
        r.front.hand.add(extra(more.banner(0, 0, 250, (RED, YELLOW, GREEN, BLUE)[i]), 0, 60))
        r.step(0, s.D, x=r.at["x"] + 520, period=.95)
    for i, x in enumerate((250, 90)):
        p = s.add(with_drum(Person(x, 822 + i * 14, (ORANGE, GREEN)[i], None, "turban", None, s=1.02, hatc=(BLUE, RED)[i])))
        p.walk(0, s.D, x=x + 430, pace=.5)
        p.front.shake(0, s.D, 26, .45)
        p.back.shake(0, s.D, 22, .45)
    hero = s.add(sufaray_rides(560, 846))
    hero.step(0, s.D, x=1060, period=1)
    hero.front.hold(.6, 104, -216, .6).shake(1.3, s.D - .6, 10, .6)
    hero.head.to(.6, .5, r=-5)
    s.cam((0, -160, 50, 1.14), (s.D, 110, 60, 1.2))

    # evil tongues
    s = f.shot(1, 0, 3)
    a, b = s.at(1), s.at(2)
    s.add(*dark, carpet, throne(800, "#4a4260"), candle(420, 700, 1.1), candle(1180, 700, 1.1))
    s.wash("#120d2a", (0, .3), (s.D, .36))
    ruler = s.add(grown(800, 697, **SIT))
    left, right = s.add(whisperer(120, 826), whisperer(1480, 822, 1, flip=-1))
    left.walk(0, a - .3, x=640, pace=.55)
    right.walk(.3, a + .2, x=962, pace=.55)
    left.lean(a - .3, 13, .5)
    right.lean(a + .6, 13, .5)
    left.front.hold(a - .2, 66, -200, .5)
    right.front.hold(a + 1, 62, -200, .5)
    left.talk((a, b - .2))
    right.talk((b, s.D - .2))
    ruler.head.to(a, .5, r=-6).to(b, .5, r=8)
    ruler.turn(b + .1, -1)
    ruler.front.hold(b + 1.4, 40, -60, .4)
    s.cam((0, -60, 50, 1.16), (a, -20, 40, 1.34), (s.D, 20, 40, 1.56))

    # what he forgot, and whom he called
    s = f.shot(1, 3)
    a = s.at(1)
    s.add(*palace, carpet, throne(560))
    ruler = s.add(grown(560, 697, **SIT))
    ruler.head.to(.3, .6, r=8).to(a, .5, r=0)
    ruler.back.hold(.3, -30, -100, .5)
    past = Node(None, kids=[Node(None, glow=[200, "#fff0b0aa"]), bound(young(-86, 92, "none", s=.62)), sufaray(76, 92, s=.68, flip=-1, front=(110, -100))])
    s.add(thought(800, 260, past, s=1).to(1.2, a - 1.4, o=0))
    man = s.add(shapur(1500, 828, flip=-1))
    man.walk(a - .6, 1.6, x=850, pace=.36)
    man.lean(a + 1.1, 15, .4).lean(a + 1.8, 0, .4)
    for i in range(4):
        g = s.add(soldier(1660 + i * 130, 806 + i % 2 * 26, i, s=1.04, flip=-1))
        g.walk(a - .3, 2, x=1060 + i * 120, pace=.4)
        g.front.hand.add(spear(230))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
    letter = paper()
    bring(ruler, letter, (0, 56, -80), (a + .6, 84, -150), (a + 2.1, 116, -116))
    letter.at["o"] = 0
    letter.show(a + .5, .3).hide(a + 2.9, .1)
    got = paper()
    bring(man, got, (0, 32, -108), (a + 2.2, 116, -150), (a + 3.2, 70, -190))
    got.at["o"] = 0
    got.show(a + 2.9, .1)
    ruler.talk((a + .8, a + 2.6))
    man.nod(a + 3.6, 10, .4)
    s.cam((0, -140, 60, 1.34), (a, -60, 50, 1.26), (s.D, 0, 50, 1.2))

    # the letter
    s = f.shot(2, 0, 1)
    a = 1.2
    s.add(sky("dusk"), hills(0), ground_(), Node(more.tent(-40, 730, 1.15, RED, YELLOW) + more.tent(1330, 720, 1.1, ROSE, "#3a4a5a"), depth=.9, size=.9), rug(800, 690, 860, 170, "#7c1f2c", "#1f4a7a"))
    for i, x in enumerate((250, 1390)):
        s.add(Horse(x, 800, .56, (1, -1)[i], ("#e0b56a", "#3b2f3a")[i], (BLUE, ROSE)[i], ("#7a4a20", "#17120f")[i])).step(0, .01)
    hero, man = s.add(sufaray(640, 838, seated=True, s=1.22, front=(70, -150), back=(56, -130)), shapur(980, 838, seated=True, s=1.2, flip=-1, front=(56, -70), back=(-50, -66)))
    sheet = paper(.7)
    bring(hero, sheet, (0, 78, -136), (a - .8, 70, -100), (a + 1, 60, -56))
    hero.back.hold(a, -30, -70, .6)
    hero.head.at["r"] = 5
    hero.head.swing("r", 3, 1.6, 0, 0, a - .8)
    hero.head.to(a - .8, .8, r=15)
    hero.lean(a - .7, 5, .8)
    s.wash("#20183a", (0, 0), (a - .8, 0), (a + .6, .34), (s.D, .34))
    man.front.hold(a, 90, -130, .5).hold(a + 2.4, 60, -76, .6)
    man.talk((a, s.D - .5))
    man.head.to(a + 2, .5, r=8)
    s.cam((0, 0, 60, 1.2), (a, -60, 70, 1.46), (s.D, 0, 80, 1.4))

    # how he set him free
    s = f.shot(2, 1, 2)
    s.add(sky("red"), hills(0), ground_("#e2b98a", "#b9805a", False))
    prisoner = s.add(bound(young(1240, 812, "none", s=1.02, flip=-1, front=(24, -92), back=(-16, -92))))
    for i, x in enumerate((1370, 1490)):
        t = s.add(turk_foot(x, 806 + i * 16, i, flip=-1))
        t.front.hand.add(spear(220))
        aim(t.front, t.front.hand.kids[-1], .01, 10, .01)
        t.turn(1.5 + i * .15, 1)
        t.walk(1.7 + i * .15, 2, x=x + 520, pace=.24)
    for i in range(4):
        r = s.add(knight(-330 - i * 170, 726 + i % 2 * 26, i, s=.54))
        r.front.hand.add(spear(230))
        r.gallop(0, s.D, x=850 - i * 170)
    hero = s.add(sufaray_rides(-60, 850))
    hero.front.hand.add(blade())
    hero.front.hold(0, 96, -216, .01)
    hero.gallop(0, 2.4, x=880, ease=OUT)
    hero.head.talk((.2, s.D - .6))
    prisoner.irons.to(2.7, .4, IN, o=0)
    prisoner.head.to(1, .5, r=-6)
    prisoner.front.hold(2.7, 60, -210, .4)
    prisoner.back.hold(2.7, -56, -200, .4)
    hero.front.hold(2.6, 120, -130, .5)
    s.add(dustcloud(500, 850, 1300, "#e2b98a88", 34))
    s.cam((0, -120, 50, 1.1), (s.D, 160, 60, 1.28))

    # like a jewel
    s = f.shot(2, 2)
    a, b = s.at(1), s.at(2)
    s.add(sky("dusk"), hills(0), ground_(), Node(more.tent(1330, 720, 1.1, ROSE, "#3a4a5a"), depth=.9, size=.9))
    for i, x in enumerate((130, 250, 370)):
        g = s.add(knight(x, 760 + i * 12, i, s=.5))
        g.head.to(a + i * .1, .6, r=12)
    hero = s.add(sufaray(720, 830, s=1.24))
    chain_ = fetters()
    hero.add(later(chain_, b - .3, .2))
    man = s.add(shapur(1130, 826, flip=-1, s=1.18))
    smith_ = s.add(Person(930, 846, "#6b7f8f", None, "cap", "#4a3626", seated=True, s=1.02, flip=-1, motif=None, hatc="#5a3620", front=(70, -46), back=(48, -40)))
    held = s.add(Node(fetters(False).art, 850, 822, size=1.6).to(b - .7, .5, x=760, y=828).to(b - .25, .1, o=0))
    smith_.lean(b - .8, 14, .5)
    smith_.front.hold(b - .8, 108, -26, .5).shake(b, s.D - 1.6, 7, .4)
    hero.talk((.1, a - .2), (a, b - .2), (b, s.D - .5))
    hero.front.hold(.1, 84, -160, .5).hold(a, 64, -90, .5).hold(b, 50, -150, .6).hold(b + 2, 30, -112, .6)
    hero.head.to(a, .4, r=6).to(b + .4, .7, r=-6)
    man.head.to(b, .8, r=12)
    man.front.hold(b, 24, -100, .6)
    s.add(Node(None, 728, 832, glow=[130, "#fff0b8cc"], o=0).to(b + .3, .8, o=1).swing("s", .12, 1.5))
    s.add(Node(None, 728, 812, o=0, dust=dict(n=12, box=[-60, -8, 60, 16], vy=-16, life=1, size=[2, 5], colors=["#fff8d8", "#f9d35c"])).to(b + .4, .5, o=1))
    lift(s, 66)
    s.cam((0, -20, 40, 1.26), (b, -40, 60, 1.34), (s.D, -90, 150, 1.5))

    # nobody thanked him
    s = f.shot(3, 0, 1)
    a = .9
    h = s.D * .55
    s.add(*palace, carpet, throne(1050))
    ruler = s.add(grown(1050, 697, flip=-1, **SIT))
    evil = [s.add(whisperer(1230, 822, 0, flip=-1)), s.add(whisperer(1370, 832, 1, flip=-1))]
    hero = s.add(bound(sufaray(60, 832, s=1.22)))
    hero.walk(0, 2.2, x=560, pace=.7)
    for i, x in enumerate((-40, -180)):
        g = s.add(soldier(x, 818 + i * 18, i + 2, s=1.04))
        g.walk(0, 2.2, x=x + 440, pace=.55)
        g.front.hand.add(spear(230))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
    hero.head.to(2.3, .5, r=-4)
    ruler.turn(2, 1)
    ruler.front.hold(2.2, 40, -70, .5)
    evil[0].lean(a - .1, 14, .4)
    evil[0].front.hold(a - .1, 76, -190, .4)
    evil[0].talk((a, h))
    evil[1].front.hold(a + .4, 60, -170, .4)
    ruler.nod(a + 1.4, 10, .4)
    # only his helmet is left, and the candle goes out
    gone = [*dark, Node(None, 800, 610, glow=[250, "#ffe2a077"]), candle(980, 780, 1.3), Node(helmet(0, 0, 2), 780, 812, r=-9, size=2.6), Node(fetters().art, 590, 822, r=6, s=1.3, size=2)]
    veil = Node(rect(L, T, WIDE, HIGH, "#0e0b20"), size=.3, o=0).to(h - .4, .5, o=1)
    s.add(veil, Node(None, o=0, kids=gone).to(h, .6, o=1))
    s.wash("#0e0b20", (0, 0), (h + .3, 0), (h + 1, .3), (s.D - .6, .66), (s.D, .72))
    s.cam((0, -40, 50, 1.16), (h - .3, 60, 50, 1.26), (h, 0, 130, 1.3), (s.D, 0, 150, 1.6))

    # a cry of pain
    s = f.shot(3, 1, 2.3)
    a = s.at(1) - .3
    s.add(sky("storm"), hills(0), gate(1240, 690, 1), ground_("#d3cdb0", "#a8a488", False))
    crowd_ = [(n, x, y) for n, (x, y) in enumerate(((90, 742), (260, 750), (430, 738), (600, 748), (20, 820), (180, 830), (340, 816), (500, 834), (660, 822)))]
    for n, x, y in crowd_:
        p = s.add(people(x, y, n, s=1.06 if y > 780 else .86))
        z = p.at["s"]
        p.front.hold(.1 + n * .04, 40, -218, .5).hold(a - .1 + n * .04, 60, -214, .4).shake(a + .3, s.D, 14, .5)
        p.back.hold(.1 + n * .04, -34 if n % 2 else 30, -214, .5)
        p.head.to(.1, .5, r=-10 if n % 3 else 14).to(a, .4, r=-4)
        p.hold.swing("r", 3, 1.3, n * .17, 0, a)
        p.walk(a, s.D - a, x=x + 360 * z, pace=.34)
        if n in (2, 5, 6):
            tears(p, .4, a)
    s.cam((0, -230, 60, 1.34), (a, -120, 40, 1.22), (s.D, 100, 20, 1.18))

    # irons for the king, a crown for the boy
    s = f.shot(3, 2.3)
    m = s.D * .46
    s.add(*palace, carpet, throne(1010))
    little = later(jamasp(1010, 697, s=.92, **SIT), m + .3, .2)
    walks = s.add(jamasp(1350, 818, flip=-1))
    walks.walk(.4, m - .4, x=1080, y=780, pace=.36)
    walks.hide(m + .1, .2)
    s.add(little)
    old = s.add(noble(1230, 818, 2, s=1.08, flip=-1))
    crown_ = s.add(Node(crown(0, 0, 1.1), 1180, 610, size=1.6, o=0).to(m + .4, .2, o=1).to(m + .7, .9, x=1011, y=524).to(m + 1.7, .1, o=0))
    old.front.hold(m + .3, 90, -200, .4).hold(m + .8, 116, -214, .6).hold(m + 2, 40, -110, .5)
    king_ = s.add(plain(520, 830, front=(20, -92), back=(-12, -92)))
    king_.add(later(fetters(), 1.1, .2))
    king_.head.to(.8, .6, r=13)
    smith_ = s.add(Person(690, 846, "#6b7f8f", None, "cap", "#4a3626", seated=True, s=1.02, flip=-1, motif=None, hatc="#5a3620", front=(96, -30), back=(70, -30)))
    smith_.front.shake(.2, 1.6, 10, .4)
    for i, x in enumerate((240, 370)):
        p = s.add(people(x, 824 + i * 10, (1, 3)[i]))
        p.front.hold(.4, 80, -150, .4).shake(.8, m, 8, .4)
    lift(s, 46)
    s.cam((0, -150, 70, 1.32), (m, -60, 60, 1.24), (s.D, 100, 50, 1.3))

    # given to Zarmehr
    s = f.shot(4, 0, 1)
    room = hall(560, wall="plain", bg="#d9c3a0", arch=None, windows=(1230,))
    s.add(*room, rug(840, 680, 760, 150, "#5b6b3a", "#8a5a3c"))
    son = s.add(zarmehr(1060, 826, flip=-1))
    king_ = s.add(bound(plain(90, 832, front=(20, -92), back=(-12, -92))))
    king_.head.at["r"] = 12
    king_.walk(0, 2.6, x=660, pace=.8)
    for i, x in enumerate((-50, -170, 200)):
        p = s.add(people(x, 814 + i * 14, (3, 1, 0)[i]))
        p.walk(0, 2.6, x=x + (500, 460, 330)[i], pace=.6)
    p.turn(2.8, 1)
    blade_ = Node(scenes.sword(0, 0, 0, 1), 0, 0, size=1.4)
    p.front.hand.add(blade_)
    p.front.hold(0, 60, -120, .01).hold(3, 110, -140, .5)
    aim(p.front, blade_, .01, 80, .01)
    aim(p.front, blade_, 3, 10, .5)
    p.talk((3, s.D - .4))
    son.head.to(2.6, .6, r=10)
    son.front.hold(3.8, 70, -196, .5).hold(s.D - 1.2, 40, -120, .5)
    lift(s, 40)
    s.cam((0, -140, 50, 1.16), (s.D, 20, 60, 1.34))

    # he served him
    s = f.shot(4, 1, 3)
    a = s.at(1)
    s.add(*room, rug(800, 690, 860, 150, "#5b6b3a", "#8a5a3c"), candle(1130, 720, 1.05))
    king_ = s.add(plain(640, 836, seated=True, s=1.24, front=(56, -70), back=(-50, -66)))
    s.add(Node(fetters().art, 700, 850, size=1.8))
    s.add(extra(more.fruit(0, 0), 470, 846, 1.1))
    son = s.add(zarmehr(1240, 830, flip=-1))
    son.walk(0, 1.3, x=850, pace=.4)
    son.lean(1.4, 14, .5).lean(a - .6, 0, .5)
    bowl_ = Node(P("M-26 -14H26Q20 12 0 12Q-20 12 -26 -14Z", GOLD, INK, 1.8) + P("M-26 -14Q0 -7 26 -14", "none", TEAL, 3), size=1.8)
    bring(son, bowl_, (0, 56, -120), (1.3, 104, -112), (2.6, 60, -120))
    bowl_.hide(2.35, .1)
    mine = Node(bowl_.art, size=1.8)
    bring(king_, mine, (0, 56, -70), (1.6, 84, -120), (2.6, 50, -150), (a - .4, 60, -76))
    mine.at["o"] = 0
    mine.show(2.35, .1).hide(a + .1, .2)
    king_.head.to(1.4, .4, r=-5).to(a, .6, r=12)
    king_.lean(a + .2, 9, .6)
    king_.front.hold(a + .3, 40, -120, .6).shake(a + 1, s.D - .4, 5, .8)
    king_.talk((a + .3, s.D - .3))
    son.front.hold(a, 34, -112, .5)
    tears(king_, a + .8, s.D)
    lift(s, 62)
    s.cam((0, 0, 60, 1.24), (a, -40, 70, 1.42), (s.D, -80, 80, 1.6))

    # the chains fall
    s = f.shot(4, 3, 4)
    a = s.at(0, .45)
    s.add(*room, rug(800, 690, 860, 150, "#5b6b3a", "#8a5a3c"), candle(1130, 720, 1.05))
    king_ = s.add(plain(690, 830, s=1.2))
    irons_ = fetters()
    king_.add(irons_)
    son = s.add(zarmehr(960, 830, s=1.18, flip=-1))
    low = s.add(later(zarmehr(900, 846, seated=True, s=1.16, flip=-1, front=(90, -60), back=(70, -50)), a, .15))
    son.talk((.2, a - .3))
    son.front.hold(.2, 92, -150, .4).shake(.6, a - .6, 8, .5)
    son.head.swing("r", 5, .8, 0, .3, 1.8)
    son.hide(a + .02, .15)
    low.lean(a + .1, 16, .4)
    low.front.hold(a + .3, 124, -24, .4)
    irons_.to(a + 1.1, .4, IN, x=60, y=12, r=16)
    s.add(Node(None, 700, 812, o=0, dust=dict(n=20, box=[-50, -8, 60, 14], vy=-30, sway=20, life=.7, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(a + 1, .06, o=1).to(a + 1.5, .5, o=0))
    king_.head.to(a + .4, .4, r=12).to(a + 1.6, .5, r=-4)
    king_.shoes[0].to(a + 1.6, .4, x=34)
    king_.front.hold(a + 1.7, 84, -140, .5)
    king_.back.hold(a + 1.7, -56, -140, .5)
    lift(s, 62)
    s.cam((0, 20, 60, 1.34), (a, 0, 110, 1.5), (s.D, 0, 80, 1.3))

    # seven riders in the night
    s = f.shot(4, 4)
    s.add(sky("night"), twinkle(), moonlight(1200, 170), drift(210, .9, 300, 14, c="#9fb0d8", c2="#33457a"), hills(2), gate(170, 710, 1.05), meadow(670, "#6f8a86", "#3f5a62"))
    for x in (60, 290):
        g = s.add(soldier(x, 330, x % 3, s=.5, depth=.9))
        g.head.at["r"] = 18
        g.head.shut(0)
    seven(s, 812, 170, 118, 1180, 0, s.D, .58, period=.56)
    s.add(dustcloud(700, 840, 1500, "#8fa0c055", 30))
    s.cam((0, -190, 60, 1.16), (s.D, 170, 60, 1.22))

    # a village on the way
    s = f.shot(5, 0, .4)
    s.add(*hamlet("dusk"))
    s.add(sun(1330, 270, 1).to(0, s.D, LINEAR, y=310))
    father = s.add(farmer_(430, 812))
    father.front.hold(1.6, 84, -160, .5).hold(2.8, 60, -120, .5)
    father.lean(2, 10, .5)
    s.add(Beast(episodes_hen("#fbf6ea"), 640, 790, .8), Beast(episodes_hen("#a8562a"), 700, 830, .8, -1))
    seven(s, 820, -1000, -170, 0, 0, .01, .56, period=1)
    riders = [n for n in s.nodes if isinstance(n, Horse)]
    for i, h in enumerate(sorted(riders, key=lambda h: h.at["x"])):
        h.at.update(x=1300 + i * 170, sx=-1)
        h.keys.pop("x", None)
        h.step(0, 2.6, x=830 + i * 130, period=.95)
        h.head.to(.2, .5, r=8)
    s.cam((0, 120, 50, 1.12), (s.D, -90, 40, 1.26))

    # the girl
    s = f.shot(5, .4, 1)
    s.add(*hamlet("day", 1), water(716, 70, depth=.95), Node(blossom(1330, 706, 450, seed=12), size=1))
    jug = Node(P(cr([(-14, 0), (-24, -26), (-10, -46), (-11, -62), (11, -62), (10, -46), (24, -26), (14, 0)], True), "#b5653a", INK, 1.6) + P("M-18 -36Q0 -28 18 -36", "none", "#f0d078", 3), 0, 12, size=1.7)
    maid = s.add(girl(1330, 836, flip=-1, s=1.14))
    bring(maid, jug, (0, 52, -104))
    maid.walk(0, 2, x=1000, pace=.5)
    maid.head.to(2.4, .5, r=7).to(3.6, .6, r=-3)
    king_ = s.add(plain(600, 836, s=1.18))
    son = s.add(zarmehr(410, 826))
    king_.head.to(1.2, .6, r=-5)
    king_.front.hold(1.8, 26, -140, .8)
    son.head.to(2.4, .4, r=6)
    son.front.hold(3, 60, -160, .5)
    heart = Node(P("M0 14C-26 -4 -20 -26 -6 -24Q0 -22 0 -14Q0 -22 6 -24C20 -26 26 -4 0 14Z", ROSE, INK, 1.4), size=1.8)
    for i in range(5):
        s.add(Node(None, 640 + i * 6, 640 - i * 4, o=0, s=.5 + i % 3 * .15, kids=[heart]).to(2.4 + i * .45, .2, o=.95).to(2.4 + i * .45, 1.9, OUT, y=430 - i * 16, x=600 + (i * 53) % 130).to(3.7 + i * .45, .6, o=0))
    s.add(petals(1100, 330, 900, 24))
    s.cam((0, 60, 50, 1.2), (2, 20, 50, 1.26), (s.D, 0, 60, 1.46))

    # the ring
    s = f.shot(5, 1, 4)
    a, b = s.at(1), s.at(2)
    c = b + 1
    s.add(*hamlet("day", 2), water(716, 70, depth=.95), Node(blossom(300, 706, 480, seed=8) + blossom(1380, 704, 450, seed=12), size=1))
    for i, (p, x, y) in enumerate(((farmer_, 330, 806), (zarmehr, 1240, 806))):
        w = s.add(p(x, y, flip=1 if x < 800 else -1))
        w.front.hold(.3, 60, -170, .4).hold(1.6, 40, -112, .4)
        w.nod(1.2 + i * .3, 9, .4)
    king_, bride = s.add(plain(660, 838, s=1.24, front=(82, -130)), girl(950, 838, s=1.18, flip=-1, front=(82, -132)))
    king_.lean(.2, 8, .5).lean(1.2, 0, .5)
    bride.lean(.2, 8, .5).lean(1.2, 0, .5)
    jewel = s.add(Node(None, 720, 700, o=0, kids=[ring_(1.25)]).to(a + .2, .3, o=1).to(a + .9, 1, x=826, y=668).to(b + .4, .8, x=872, y=664).to(c + 1, 1, x=918, y=690))
    king_.front.hold(a - .2, 50, -110, .3).hold(a + .9, 118, -138, 1).hold(b + 1.2, 60, -120, .6)
    king_.back.hold(c, 40, -140, .6)
    bride.front.hold(a + 1, 78, -146, .6).hold(c + 1, 30, -126, 1)
    bride.back.hold(c + 1, 16, -120, 1)
    bride.head.to(a + .8, .6, r=9).to(b, .5, r=0).to(c + 1.4, .8, r=9)
    king_.talk((b, c - .2), (c, s.D - .5))
    s.add(petals(800, 200, 1500, 34))
    s.cam((0, 0, 50, 1.14), (a, 0, 60, 1.3), (b, 20, 40, 1.66), (s.D, 60, 40, 1.82))

    # over the Oxus
    h = 4.42
    s = f.shot(5, 4, h)
    s.add(sky("dawn"), sun(330, 200), hills(1), meadow(520, "#dfe6c4", "#b6c79a", depth=.7), water(560, 420, "#8fb0cf", "#5d7da3", depth=1))
    seven(s, 756, 700, 150, 560, 0, s.D, .6, period=1.05)
    s.add(Node(water(780, 260, "#9cbbd6", "#5d7da3").kids[0].art, 0, 0, size=.9, o=.72))
    s.add(Node(None, 640, 800, dust=dict(n=60, box=[-640, -10, 740, 10], vy=-46, sway=26, life=.8, size=[3, 8], colors=["#eef5fb", "#ffffff"])))
    s.cam((0, -120, 40, 1.12), (s.D, 80, 50, 1.2))

    # thirty thousand riders
    s = f.shot(5, h)
    s.add(sky("day"), sun(330, 170), drift(150, 1, 700, 10), hills(0), ground_(), Node(more.tent(1360, 740, 1.5, "#14504f", YELLOW), depth=.92, size=1))
    for row in range(3):
        for i in range(5):
            r = s.add(turk_rides(-300 - i * 190 - row * 60, 640 + row * 50, i + row, s=.36 + row * .07, depth=.9))
            r.front.hand.add(spear(220) if (i + row) % 3 else extra(more.banner(0, 0, 250, (RED, YELLOW, ORANGE)[row]), 0, 60))
            r.step(0, s.D, x=760 - i * 165 - row * 60, period=.8 + row * .05)
    s.add(rug(1120, 750, 640, 130, RED, "#14504f"))
    lord = s.add(leader(1290, 824, flip=-1, s=1.22))
    king_ = s.add(plain(930, 832, s=1.18))
    king_.lean(.2, 12, .4).lean(1.2, 0, .5)
    lord.talk((.4, 2.6))
    lord.front.hold(.4, 116, -170, .5).hold(2.8, 90, -130, .5)
    king_.turn(1.8, -1)
    king_.head.to(2, .4, r=-5)
    king_.front.hold(2.2, 80, -210, .5)
    s.cam((0, 160, 60, 1.3), (1.4, 130, 50, 1.24), (s.D, -10, 20, 1.08))

    # good news
    s = f.shot(6, 0, 3)
    a, b = s.at(1), s.at(2)
    s.add(*hamlet("dawn", 3))
    for i in range(4):
        r = s.add(turk_rides(1500 + i * 150, 700 + i % 2 * 24, i, s=.46, flip=-1))
        r.front.hand.add(spear(220))
        r.step(0, 2.4, x=1300 + i * 130, period=.95)
    king_ = s.add(Horse(1500, 840, .74, -1, "#dcd7cf", "#7a5a80", "#8d8794", "#5d6f8c", "#9a8a6c", "none", "#2a1a14", motif="#8ea0b8"))
    king_.step(0, 2.6, x=1180, period=.9)
    for i, n in enumerate((0, 2, 3, 6)):
        x = 250 + i * 60
        p = s.add(people(x, 812 + i % 2 * 20, n, s=1.02) if i else farmer_(x, 820))
        p.walk(.1 + i * .1, 2, x=x + 260 + i * 60, pace=.24)
        p.front.hold(.3 + i * .1, 70, -216, .4).shake(.9 + i * .1, s.D, 13, .5)
        p.back.hold(.5 + i * .1, -50, -200, .4)
        p.talk((a + i * .1, b - .3), (b + i * .1, s.D - .8))
        p.hold.swing("y", -9, .5, i * .25, a, s.D)
    boy_ = s.add(Person(700, 842, "#c9a06f", None, "none", None, s=.62, motif=None))
    boy_.walk(0, 1.8, x=860, pace=.2)
    boy_.front.hold(.4, 60, -214, .3).shake(.8, s.D, 16, .4)
    boy_.hold.swing("y", -16, .45, 0, 1.8, s.D)
    king_.head.to(a, .4, r=-5)
    king_.front.hold(b + .6, 60, -230, .5)
    king_.back.hold(b + .6, -60, -210, .5)
    s.cam((0, 60, 50, 1.12), (a, 40, 60, 1.24), (s.D, 90, 40, 1.36))

    # the child who will be Anushirvan
    s = f.shot(6, 3, 4)
    m = s.at(0, .45)
    s.add(*hall(560, wall="plain", bg="#e6cfa8", arch=(1080, 300, 390), windows=None), rug(760, 680, 900, 160, "#c8603f", "#5b6b3a"))
    s.add(extra(P("M-190 -40H190V24H-190Z", "#a8743f", INK, 2) + cloth(cr([(-190, -44), (0, -66), (190, -44), (196, -4), (0, 10), (-196, -4)], True), "#f0c98a", RED, 18), 560, 826, 1.1))
    mum = s.add(girl(520, 790, seated=True, s=1.2, front=(60, -40), back=(0, -40)))
    child = cradled(mum, .6)
    child.swing("r", 5, 2.4)
    mum.head.to(.2, .5, r=10).to(m + 1, .7, r=-3)
    king_ = s.add(plain(960, 834, s=1.2, flip=-1))
    king_.walk(0, 1.2, x=800, pace=.4)
    king_.lean(1.2, 13, .5)
    king_.front.hold(1.3, 104, -130, .5)
    king_.head.to(1.3, .5, r=9)
    son = s.add(zarmehr(1160, 824, flip=-1, s=1.1))
    son.nod(2.4, 8, .4)
    light = Node(None, kids=[Node(None, glow=[190, "#fff0b0bb"]), Node(P(cr([(0, -120), (90, -84), (120, 0), (84, 88), (0, 120), (-84, 88), (-120, 0), (-90, -84)], True), "none", GOLD, 0)), grown(0, 96, s=.72, front=(30, -108), back=(-26, -104))])
    light.kids[2] = Person(0, 100, "#2b4fa0", "#c98f28", "crown", "#4a3626", s=.76, motif="#f0d078", front=(40, -120), back=(-40, -120))
    s.add(thought(740, 270, light, t=m, s=1.05))
    s.cam((0, -100, 70, 1.4), (m, -90, 50, 1.3), (s.D, -70, 30, 1.26))

    # with wife and child
    s = f.shot(6, 4, 5)
    s.add(sky("day"), sun(1260, 180), drift(150, 1, 200, 11), hills(1), ground_("#dfe6b4", "#a9c088"), trees(("cypress", 1320, 700, 300), ("blossom", 90, 710, 320), depth=.75))
    for i in range(6):
        r = s.add(turk_rides(620 - i * 180, 690 + i % 2 * 20, i, s=.46))
        r.front.hand.add(spear(220) if i % 2 else extra(more.banner(0, 0, 250, (RED, YELLOW, BLUE)[i // 2]), 0, 60))
        r.step(0, s.D, x=r.at["x"] + 460, period=.9)
    king_ = s.add(Horse(830, 838, .76, 1, "#dcd7cf", "#7a5a80", "#8d8794", "#5d6f8c", "#9a8a6c", "none", "#2a1a14", motif="#8ea0b8"))
    king_.step(0, s.D, x=1210, period=1)
    ship = litter(420, 846, 1.2)
    lady_ = Node(clip("M-52 -98H52V0H-52Z", G(girl(0, 0).body.art, "translate(0 104) scale(.62)") + G(looks(-190, "veil", None, True, "#f6d9bd", "#db563f", 1.12, "#241914", "#c8603f"), "translate(0 102) scale(.62)")), 0, -186, size=1.6)
    open_ = P("M-50 -96V-2H50V-96Z", "#3a1c30", INK, 1.4)
    ship.hold.add(Node(open_, 0, -186, size=1.4), lady_, Node(babe(0, 0, .3).art, 6, -204, s=.32, size=1), Node(cloth("M-56 -98H-14Q-20 -44 -48 -30L-50 0H-52Z", ROSE, GOLD, 15) + cloth("M56 -98H14Q20 -44 48 -30L50 0H52Z", ROSE, GOLD, 15) + P("M-62 -96H62M-54 0H54", "none", GOLD, 6), 0, -186, size=1.4))
    ship.walk(0, s.D, x=800)
    s.add(ship)
    son = s.add(Horse(60, 850, .72, 1, "#8a4f2c", "#5f7f55", "#2a1a14", "#8a7a5a", "#5b6b3a", "turban", "#241914", motif="#c9b98a"))
    son.step(0, s.D, x=440, period=1.02)
    s.cam((0, -90, 50, 1.14), (s.D, 60, 60, 1.22))

    # the old men, on foot
    s = f.shot(6, 5, 7)
    a = s.at(1)
    s.add(sky("dawn"), drift(150, 1, 500, 9), hills(1), gate(140, 690, .92), ground_("#e4dcb0", "#c4ba88", False))
    for i in range(3):
        r = s.add(turk_rides(1260 + i * 150, 716 + i % 2 * 24, i, s=.5, flip=-1))
        r.front.hand.add(spear(220))
    king_ = s.add(plain(1050, 830, s=1.2, flip=-1))
    s.add(zarmehr(1210, 822, s=1.12, flip=-1))
    olds = []
    for i, (x, n) in enumerate(((60, 0), (-60, 2), (-190, 5), (-310, 0))):
        p = s.add(Person(x, 812 + i % 2 * 20, ("#8a7f95", "#a08a6a", "#6f7f8a", "#94806a")[i], ("#b9ad9a", None, "#c2b49a", None)[i], "turban", ("#f7f3ea", "#b9b0a4")[i % 2], motif=None, hatc="#8d8478", s=1.06, **STAND))
        p.walk(0, a - .3, x=x + 600, pace=.62)
        p.lean(a - .2 + i * .08, 20, .6)
        p.front.hold(a + .2, 62, -110, .5)
        p.back.hold(a + .2, 48, -112, .5)
        olds.append(p)
    boy = s.add(jamasp(190, 838, s=.8))
    boy.walk(0, a - .3, x=790, pace=.5)
    boy.lean(a - .2, 14, .5)
    olds[0].talk((a, s.D - .3))
    s.add(dustcloud(420, 840, 900, "#c9b08a99", 34).to(a, 1, o=.35))
    king_.head.to(a, .6, r=8)
    s.cam((0, -140, 50, 1.16), (a, 20, 60, 1.28), (s.D, 90, 70, 1.44))

    # nobody had to die
    s = f.shot(6, 7)
    a = 1.9
    s.add(*palace, carpet, throne(800))
    for i, x in enumerate((180, 310, 1290, 1420)):
        p = s.add(Person(x, 810 + i % 2 * 22, ("#8a7f95", "#a08a6a", "#6f7f8a", "#94806a")[i], ("#b9ad9a", None, "#c2b49a", None)[i], "turban", ("#f7f3ea", "#b9b0a4")[i % 2], motif=None, hatc="#8d8478", s=1.05, flip=1 if x < 800 else -1, **STAND))
        p.front.hold(a + .4 + i * .1, 54, -210, .5).shake(a + 1, s.D - 2, 12, .6)
    king_ = s.add(plain(690, 832, s=1.2))
    boy = s.add(jamasp(960, 836, flip=-1, s=.84))
    king_.lean(.3, 14, .4).lean(a - .4, 0, .4)
    king_.front.hold(.2, 96, -120, .4)
    king_.back.hold(.3, 76, -116, .4)
    boy.walk(.1, .9, x=826, pace=.3)
    for p in (king_, boy):
        p.hide(a, .4)
    s.add(later(grown(800, 697, s=1.18, **SIT), a, .4), later(jamasp(1010, 826, flip=-1, s=.84), a, .4), later(zarmehr(590, 826, s=1.12), a, .4))
    ruler, brother, friend = s.nodes[-3:]
    ruler.front.hold(a + 1, 90, -150, .6).hold(s.D - 1.6, 60, -84, .6)
    brother.lean(a + 1.6, 12, .5).lean(a + 2.6, 0, .5)
    friend.lean(a + 1.2, 12, .5).lean(a + 2.2, 0, .5)
    s.add(petals(800, 200, 1500, 30, o=0).to(a + .4, .6, o=1))
    s.cam((0, 0, 70, 1.42), (a, 0, 50, 1.28), (s.D, 0, 40, 1.14))
    return f


def episodes_hen(c):
    import episodes
    return episodes.hen(c)
