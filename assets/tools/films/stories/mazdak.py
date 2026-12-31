"""Mazdak."""
from cast import *
from luri import sack
from sets import *
from stage import Film


def mazdak(x, y, **k):
    return Person(x, y, "#c4382f", "#7a1f2a", "cap", "#8d8478", **{"s": 1.18, "hatc": "#c4382f", "motif": "#f0d078", **k})


def qobad(x, y, **k):
    return Person(x, y, "#1f6f78", "#c98f28", "crown", "#4a3626", **{"s": 1.16, "motif": "#f0d078", **k})


def prince(x, y, **k):
    """Khosrow, who will be King Anushirvan."""
    return Person(x, y, "#2b4fa0", "#c98f28", "diadem", None, **{"s": 1.14, "motif": "#f0d078", **k})


HUNGRY = [("#a88a5a", "cap", "#4a3626"), ("#8a7a5a", "veil", None), ("#7a6a55", "cap", None), ("#b09a78", "veil", None), ("#8a6a4a", "cap", "#b9b0a4"), ("#9a8a6a", "none", None)]


def hungry(x, y, n=0, **k):
    robe, hat, beard = HUNGRY[n % 6]
    return Person(x, y, robe, None, hat, beard, female=hat == "veil", **{"hatc": ("#8d8478", "#d9c3b0")[hat == "veil"], "motif": "#b99762", "sash": "#5a4a3a", "skin": "#eed8bc", "s": .66 if hat == "none" else 1.02, "front": (30, -106), "back": (-26, -102), **k})


def wise(x, y, n=0, **k):
    robe, coat, beard = [("#fbf0dc", "#2f7a56", "#f7f3ea"), ("#7a559c", None, "#8d8478"), ("#d9762b", "#fbf0dc", "#4a3626")][n % 3]
    return Person(x, y, robe, coat, "turban", beard, **{"s": 1.1, "hatc": "#2b4fa0", "front": (30, -108), "back": (-26, -104), **k})


def bread():
    return Node(P(cr([(-30, 0), (-20, -14), (10, -16), (30, -4), (22, 10), (-18, 12)], True), "#e8b86a", INK, 1.5) + "".join(P(f"M{x} -9l7 14", "none", "#a8743f", 2) for x in (-16, -4, 8)), 0, 4, size=1.5)


def flask():
    return Node(P(cr([(-10, 14), (-14, -4), (-4, -20), (-5, -34), (5, -34), (4, -20), (14, -4), (10, 14)], True), "#2f7a56", INK, 1.6) + rect(-6, -40, 12, 7, GOLD, INK, 1.2), 0, 2, size=1.6)


def snake_on_ground():
    way = [(-60, 0), (-40, -12), (-16, 2), (8, -10), (26, -4), (34, -26)]
    return Node(P(rib(way, [2, 7, 8, 8, 7, 7], 30), "#23202b", INK, 1.4) + P(cr([(28, -26), (34, -36), (50, -34), (54, -28), (40, -22)], True), "#23202b", INK, 1.3) + C(44, -31, 2.2, "#f9d35c"), wave=[8, .8, 1.4, 0, 0, 1], size=1.6)


def bare_tree(x, y, h, **k):
    """A tree without a leaf."""
    r = random.Random(int(x))

    def limb(X, Y, a, l, w):
        X2, Y2 = X + math.cos(a) * l, Y + math.sin(a) * l
        o = P(rib([(X, Y), ((X + X2) / 2 + r.uniform(-4, 4), (Y + Y2) / 2), (X2, Y2)], [w, w * .8, w * .5], 8), "#7a5a3e", INK, 1.2)
        return o if l < h * .09 else o + "".join(limb(X2, Y2, a + d + r.uniform(-.15, .15), l * .68, w * .52) for d in (-.5, .42))
    return Node(limb(0, 0, -math.pi / 2, h * .34, h * .06), x, y, size=1, **k)


def cracked(y=640):
    """Dry ground."""
    r, o = random.Random(8), ""
    for i in range(110):
        X, Y = r.uniform(L, L + WIDE), r.uniform(y + 40, 1000)
        o += P(f"M{X:.0f} {Y:.0f}l{r.uniform(18, 34):.0f} {r.uniform(-9, 9):.0f}l{r.uniform(12, 26):.0f} {r.uniform(4, 14):.0f}m-24 -8l{r.uniform(-14, 14):.0f} {r.uniform(12, 22):.0f}", "none", "#a87a4a", 2)
    base = meadow(y, "#ecd0a0", "#d0a56e", flowers=False)
    base.art += o
    return base


def store(x, y, s=1):
    """A storehouse with a wide door."""
    o = rect(-230, -300, 460, 300, "#e2bf8c", INK, 2) + P("M-250 -300C-150 -420 150 -420 250 -300Z", "#c98f5a", INK, 2) + tiles(-230, -296, 460, 40, "#1f6f78", "#c4382f", "#f3e2c2", 22)
    return Node(o + P(archp(-80, 0, 160, 210), "#3b2016", GOLD, 6), x, y, s=s, size=1)


def film():
    f = Film("mazdak", "#3a1420")
    palace = hall(560, a="#c4382f", b="#2b4fa0")
    carpet_ = lambda: rug(800, 640, 1000, 220, "#14504f", "#3a1420")

    # the drought
    s = f.shot(0, 0, 2)
    a = s.at(1)
    s.add(sky("gold"), Node(None, 1180, 190, depth=.2, kids=[Node(None, glow=[480, "#fff3b080"]).swing("s", .08, 2), Node(sunny(0, 0, 74)).to(0, 60, LINEAR, r=60)]))
    s.add(ridge([(L + i * 230, 460 + 50 * math.sin(i * 1.6)) for i in range(11)], .4, 340, 120, [ROCK[3], ROCK[1]], 4), cracked(), bare_tree(240, 790, 420, depth=.9), bare_tree(1420, 780, 340, depth=.9))
    for i, (x, n) in enumerate(((560, 0), (690, 1), (950, 4))):
        p = s.add(hungry(x, 832 - i % 2 * 12, n, seated=True, flip=1 if x < 800 else -1, s=1.12, front=(40, -56), back=(-36, -56)))
        p.head.to(.3 + i * .2, .8, r=10)
        p.front.hold(a + i * .5, 70, -100, .8)
        p.head.to(a + .4 + i * .3, .7, r=-10)
    s.add(Node(P("M-34 -20H34Q28 8 0 10Q-28 8 -34 -20Z", "#a8743f", INK, 1.6) + P("M-34 -20Q0 -8 34 -20", "none", INK, 2), 810, 838, size=1.4))
    child = s.add(hungry(-60, 838, 5))
    mother = s.add(hungry(-130, 826, 3, s=1.1))
    for p in (child, mother):
        p.walk(0, s.D, x=p.at["x"] + 460, pace=.9)
        p.lean(0, 8, .01)
    s.add(dustcloud(800, 800, 1700, "#d9b27a55", 26))
    s.cam((0, 60, 20, 1.08), (s.D, 0, 60, 1.28))

    # Mazdak at the king's side
    s = f.shot(0, 2)
    s.add(*palace, carpet_(), seat(900, 742, "#1a3277", s=1.2))
    ruler = s.add(qobad(900, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(mazdak(250, 830, s=1.22))
    man.walk(0, 1.5, x=620, pace=.42)
    man.lean(1.5, 12, .4).lean(2.1, 0, .4)
    man.talk((2, s.D))
    man.front.hold(2, 70, -160, .5)
    for i, x in enumerate((1180, 1310)):
        s.add(noble(x, 822 + i * 10, i + 1, s=1.04, flip=-1)).nod(2.6 + i * .3, 9, .4)
    s.cam((0, -60, 50, 1.16), (s.D, -20, 50, 1.26))

    # the man with the medicine
    s = f.shot(1, 0, 5)
    s.add(*palace, carpet_(), seat(1080, 742, "#1a3277", s=1.2))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    ruler = s.add(qobad(1080, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(mazdak(560, 830, s=1.22))
    man.talk((.4, a - .2), (a, b - .2), (b, c - .2), (c, d - .2))
    man.front.hold(.4, 60, -130, .5).hold(a, 90, -160, .5).hold(b, 60, -190, .6).hold(c, 100, -130, .5)
    victim = noble(0, 0, 4, s=.62, front=(20, -112), back=(-20, -106))
    victim.head.shut(0)
    keeper = Person(90, 84, "#c98f28", "#7a559c", "turban", "#4a3626", s=.62, flip=-1, front=(40, -120))
    keeper.front.hand.add(flask())
    keeper.head.swing("r", 7, .9, 0, b + 1, c)
    keeper.front.hold(b + .6, 70, -150, .5).hold(b + 1.8, 12, -110, .5)
    worm_ = snake_on_ground()
    worm_.at.update(x=-140, y=74, s=.9)
    keeper.at["o"] = 0
    keeper.show(b - .2, .5)
    s.add(thought(760, 290, lying(victim, 20, 62, -88), worm_, keeper, t=a, s=1.12))
    ruler.head.to(a + 1, .5, r=-5).to(d - .3, .4, r=5)
    ruler.front.hold(d, 90, -170, .4).shake(d + .5, s.D, 12, .4)
    ruler.talk((d, s.D - .4))
    s.cam((0, 0, 40, 1.18), (c, 0, 30, 1.22), (s.D, 90, 40, 1.3))

    # the man with the bread
    s = f.shot(1, 5)
    s.add(*hall(560, a="#c4382f", b="#2b4fa0", night=True), carpet_(), seat(480, 742, "#1a3277", s=1.2), candle(260, 680, 1), candle(1240, 670, 1.1))
    a, b = s.at(1), s.at(2)
    ruler = s.add(qobad(480, 697, s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(mazdak(1300, 830, s=1.22, flip=-1))
    man.walk(0, 1.2, x=1000, pace=.42)
    man.talk((.9, a - .2), (a, b - .2))
    man.front.hold(1.2, 80, -160, .5).hold(a, 96, -130, .5)
    tied = hungry(-80, 84, 2, s=.66, seated=True, front=(16, -60), back=(-8, -56))
    tied.hold.add(Node("".join(P(f"M-32 {y}q32 14 64 0", "none", "#5a3620", 6) for y in (-96, -80, -64)), size=1.4))
    tied.head.at["r"] = 10
    tied.hold.swing("r", 4, 1.1)
    rich = Person(80, 84, "#7a559c", "#f0c25a", "turban", "#241914", s=.62, flip=-1, front=(50, -110))
    rich.front.hand.add(bread())
    rich.front.hold(a + .5, 80, -150, .5).hold(a + 1.6, 10, -110, .5)
    rich.turn(a + 1.7, 1)
    s.add(thought(750, 290, tied, rich, t=1.5, s=1.12))
    ruler.head.to(b, .4, r=6)
    ruler.talk((b, s.D - .3))
    ruler.front.hold(b, 90, -150, .4)
    s.cam((0, 0, 40, 1.2), (b, 0, 30, 1.22), (s.D, -80, 40, 1.3))

    # to the crowd
    s = f.shot(2, 0, 2)
    s.add(sky("dusk"), drift(170, 1, 500, 10), ridge([(L + i * 230, 460 + 50 * math.sin(i * 1.6)) for i in range(11)], .4, 340, 120, [ROCK[3], ROCK[1]], 4), Node(more.castle(-140, 690, 440, 330, more.RD, more.BL, win=((-80, 590, 90, 130, ""), (150, 590, 90, 130, ""))), depth=.9, size=.9), cracked(), bare_tree(1460, 770, 360, depth=.9))
    a = s.at(1)
    man = s.add(mazdak(200, 820, s=1.24))
    man.walk(0, a - .3, x=520, pace=.45)
    man.talk((a, s.D - .3))
    man.front.hold(a, 80, -190, .5).shake(a + .6, s.D, 12, .5)
    man.back.hold(a + .8, -60, -210, .6)
    folk = [s.add(hungry(x, 834 - i % 2 * 14, i, flip=-1, s=.68 if i == 5 else 1.08)) for i, x in enumerate((780, 890, 1000, 1110, 1220, 830))]
    for i, p in enumerate(folk):
        p.head.at["r"] = 10
        p.head.to(a + .2 + i * .1, .5, r=-6)
        p.front.hold(a + 1.4 + i * .15, 50, -220, .4).shake(a + 1.9 + i * .1, s.D, 14, .4)
    s.cam((0, -60, 40, 1.14), (s.D, 0, 50, 1.26))

    # the storehouses
    s = f.shot(2, 2, 3)
    s.add(sky("dusk"), drift(170, 1, 300, 10), ridge([(L + i * 230, 460 + 50 * math.sin(i * 1.6)) for i in range(11)], .4, 340, 120, [ROCK[3], ROCK[1]], 4), store(480, 700, 1.15), store(1130, 700, 1.15), cracked(690))
    for i in range(7):
        p = hungry((480, 1130)[i % 2], 716, i if i != 5 else 0, s=.98)
        q = 1 if i % 4 < 2 else -1
        p.at["sx"] = q
        load = sack(-18, -196, .74, r=-12)
        p.hold.kids.insert(1, load)
        p.back.hold(0, -44, -206, .01)
        p.lean(0, 9, .01)
        t = i * .42
        p.at["o"] = 0
        p.show(t, .2).walk(t, 3.4, x=p.at["x"] + q * 640, y=838, pace=.4)
        s.add(p)
    for x in (330, 640, 980, 1290):
        s.add(sack(x, 740, .8))
    s.cam((0, 0, 40, 1.1), (s.D, 0, 50, 1.2))

    # what you said yourself
    s = f.shot(2, 3)
    s.add(*palace, carpet_(), seat(1080, 742, "#1a3277", s=1.2))
    a = s.at(1)
    ruler = s.add(qobad(1080, 697, s=1.18, flip=-1, seated=True, front=(90, -160), back=(-54, -70)))
    ruler.front.shake(.1, 1.4, 14, .3).hold(1.8, 56, -80, .6)
    ruler.talk((.1, 1.4))
    man = s.add(mazdak(560, 830, s=1.24))
    man.lean(.2, 12, .4).lean(1, 0, .4)
    man.talk((1.6, a - .2), (a, s.D - .4))
    man.front.hold(1.6, 96, -150, .5).hold(a - .5, 20, -110, .4).hold(a, 80, -150, .5)
    man.front.hand.add(Node(None, o=0, kids=[bread()]).show(a - .1, .2))
    s.add(Node(None, 690, 640, glow=[190, "#ffe9a099"], o=0).to(a, .6, o=1))
    ruler.head.to(a + .6, .6, r=7)
    s.cam((0, 40, 50, 1.24), (a, 0, 50, 1.26), (s.D, -60, 60, 1.4))

    # his teaching
    s = f.shot(3, 0, 5)
    s.add(sky("day"), sun(1260, 170), drift(160, 1, 300, 12), far_hills(None, 440, .35, 24), meadow(650, "#dfe0b0", "#b3b98a"), trees(("cypress", 120, 750, 380), ("blossom", 1480, 760, 400)))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    s.add(Node(rect(-120, -40, 240, 60, "#d9b27a", INK, 2) + vine(-110, -10, 110, -10, 12, "#7d1f14", 44), 800, 790, size=1.1))
    man = s.add(mazdak(800, 748, s=1.2))
    man.talk((a, b - .2), (b, c - .2), (c, d - .2), (d, s.D - .3))
    man.front.hold(a, 90, -160, .5).hold(b, 60, -200, .5).hold(c, 40, -240, .5).shake(c + .5, d - .2, 10, .6).hold(d, 96, -140, .6)
    man.back.hold(a, -90, -160, .5).hold(b, -34, -110, .5).hold(d, -96, -140, .6)
    left = [s.add(noble(-140 + i * 100, 826 + i % 2 * 12, (1, 3, 0)[i], s=1.08)) for i in range(3)]
    right = [s.add(hungry(1740 - i * 100, 826 + i % 2 * 12, (0, 1, 4)[i], s=1.08, flip=-1)) for i in range(3)]
    for i, p in enumerate(left):
        p.walk(0, a - .2, x=330 + i * 125, pace=.4)
        p.head.to(a, .5, r=-6)
    for i, p in enumerate(right):
        p.walk(0, a - .2, x=1270 - i * 125, pace=.4)
        p.head.to(a, .5, r=-6)
    lot = [Node(C(0, 0, 11, GOLD, INK, 1.4) + C(0, 0, 6, "#f0d078"), -90 + (i % 4) * 22 - (i // 4) * -11, 66 - (i // 4) * 20, size=1.6) for i in range(7)]
    for i, coin in enumerate(lot):
        if i % 2:
            coin.to(b + 2 + i * .3, .8, x=70 + (i // 2) * 22, y=66)
    pan = Node(P("M-140 80H-20Q-30 104 -80 104Q-130 104 -140 80ZM20 80H140Q130 104 80 104Q30 104 20 80Z", "#c98f28", INK, 1.8), size=1.4)
    s.add(thought(800, 236, *lot, pan, t=b, s=1).to(c + 1, .8, o=0))
    gift = s.add(extra(more.box(0, 0, 90, 50), 660, 846, 1, o=0).show(d - .4, .3).to(d + .4, 1, x=930))
    left[2].front.hold(d - .4, 80, -90, .5).hold(d + 1.4, 50, -110, .5)
    right[2].front.hold(d + .6, 80, -90, .5)
    right[2].lean(d + .8, 12, .5)
    s.cam((0, 0, 50, 1.12), (b, 0, 40, 1.18), (d, 0, 50, 1.18), (s.D, 0, 60, 1.3))

    # beside the throne
    s = f.shot(3, 5)
    s.add(*palace, carpet_(), seat(700, 742, "#1a3277", s=1.2), seat(1010, 742, "#7a1f2a", s=1.04))
    ruler = s.add(qobad(700, 697, s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(mazdak(1240, 826, s=1.16, flip=-1))
    man.walk(0, .9, x=1030, y=780, pace=.35)
    man.hide(.9, .25)
    sat = s.add(mazdak(1010, 703, s=1.08, seated=True, flip=-1, o=0, front=(40, -70), back=(-46, -66)))
    sat.show(.85, .25)
    ruler.front.hold(.1, 110, -120, .5).hold(1.6, 60, -90, .5)
    ruler.nod(1.4, 9, .4)
    boy = s.add(prince(260, 826, s=1.18, front=(20, -112), back=(-30, -100)))
    boy.head.to(1.4, .5, r=8)
    for i, x in enumerate((1290, 1400)):
        s.add(noble(x, 822 + i * 10, i + 1, s=1.02, flip=-1)).lean(1.4 + i * .2, 14, .5).lean(2.4 + i * .2, 0, .4)
    s.cam((0, 60, 50, 1.24), (s.D, -40, 50, 1.18))

    # the prince and the wise men
    s = f.shot(4, 0, 2)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"), carpet_(), seat(1080, 742, "#1a3277", s=1.2))
    a = s.at(1)
    ruler = s.add(qobad(1080, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    boy = s.add(prince(660, 830, s=1.22))
    boy.talk((.2, a - .1), (a, a + 1.8))
    boy.front.hold(.2, 80, -170, .4).hold(a, 60, -200, .5).hold(a + 2, 30, -110, .5)
    boy.head.swing("r", 6, .8, 0, .2, a - .3)
    moons = Node(None, kids=[Node(C(0, 0, 22, "#f6e7b0", GOLD, 2) + P("M-4 -13A14 14 0 1 0 12 8A12 12 0 0 1 -4 -13Z", "#e6bd5a", "none", 0), -110 + i * 55, 30, o=0, size=1.5).to(a + .5 + i * .3, .3, o=1) for i in range(5)])
    s.add(thought(860, 250, moons, t=a + .1, s=1))
    guests = [s.add(wise(-140 - i * 130, 820 + i % 2 * 14, i, s=1.12)) for i in range(3)]
    for i, p in enumerate(guests):
        p.walk(a + 1.2, 2, x=500 - i * 130, pace=.42)
        p.lean(a + 3.3, 12, .4).lean(a + 3.9, 0, .4)
    s.cam((0, 60, 50, 1.26), (a + 1, 0, 50, 1.18), (s.D, -60, 50, 1.22))

    # the debate
    s = f.shot(4, 2)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"), carpet_(), seat(800, 700, "#1a3277", s=1))
    a, b = s.at(1), s.at(2)
    ruler = s.add(qobad(800, 662, s=1, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(mazdak(1090, 832, s=1.24, flip=-1))
    boy = s.add(prince(250, 822, s=1.14))
    sage = [s.add(wise(530, 832, 0, s=1.22)), s.add(wise(390, 820, 1, s=1.12))]
    sage[0].talk((.2, a - .2), (a, b - .2))
    sage[0].front.hold(.2, 90, -160, .5).hold(a, 70, -200, .5).hold(b, 30, -110, .5)
    family = Node(None, kids=[noble(-70, 96, 1, s=.58), lady(0, 96, 0, s=.56), Person(60, 96, "#c4382f", None, "none", s=.4, flip=-1), Node(P("M-16 -26C-16 -52 20 -52 18 -26C16 -10 0 -12 0 6M0 16v5", "none", "#c4382f", 8), 116, 40, size=1.4)])
    work = Node(None, kids=[noble(-80, 96, 3, s=.58, seated=True), noble(10, 96, 1, s=.58, seated=True, flip=-1), extra(P("M0 50V-90", "none", INK, 9) + P("M0 50V-90", "none", "#a8743f", 5) + P("M-20 -92H26L16 -66H-10Z", "#8793a3", INK, 1.6), 100, 50, .8)])
    s.add(thought(620, 290, family.to(a - .3, .5, o=0), Node(None, o=0, kids=[work]).to(a, .5, o=1), t=.4, s=1).to(b, .8, o=0))
    man.front.hold(a - 1, 60, -150, .5).hold(b, 24, -90, .8)
    man.head.to(b, .8, r=12)
    man.back.hold(b, -24, -86, .8)
    ruler.head.to(b + .8, .5, r=9)
    ruler.turn(b + 1.8, -1)
    ruler.front.hold(b + 1, 96, -130, .4)
    ruler.talk((b + 1, s.D - .6))
    man.turn(b + 2, 1)
    man.walk(b + 2.3, 2, x=1500, pace=.6)
    s.cam((0, 0, 30, 1.18), (b, 20, 40, 1.24), (s.D, 80, 50, 1.3))

    # the garden
    s = f.shot(5, 0, 3)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#2a2f5a")), depth=.15, size=.3, o=0).to(1, s.D - 2, o=1), far_hills(more.NIGHT, 440, .35, 14))
    s.add(Node(rect(L, 470, WIDE, 200, "#b99a80", INK, 2) + merlons(L, 470, WIDE, "#5d5580", 40) + tiles(L, 520, WIDE, 40, "#5d5580", "#8a5a6a", "#d9c3b0", 24), depth=.8, size=.8), meadow(650, "#8fa08a", "#5f7568", flowers=False))
    a, b = s.at(1), s.at(2)
    for row in range(2):
        for i in range(6):
            x, y = 640 + i * 165 + row * 80, 716 + row * 74
            s.add(Node(P(cr([(-52, 10), (-30, -14), (0, -22), (32, -13), (54, 10), (0, 18)], True), "#7a5a42", INK, 1.6), x, y, size=1.1), bare_tree(x, y - 14, 130 + row * 24))
    cap = P(cr([(-20, 6), (-14, -18), (4, -32), (20, -16), (24, 6), (2, 0)], True), "#c4382f", INK, 1.5) + P(cr([(-22, 8), (2, 2), (26, 8), (26, -1), (2, -8), (-22, -1)], True), "#5a3620", INK, 1.3)
    for x, y in ((700, 750), (1040, 752), (1200, 818)):
        s.add(Node(cap, x, y, r=14, s=.9, size=1.3))
    boy = s.add(prince(300, 832, s=1.24, front=(30, -108)))
    man = s.add(mazdak(-120, 826, s=1.22))
    guard = s.add(soldier(-250, 836, 3, s=1.1))
    guard.front.hand.add(spear(230))
    boy.walk(0, 1.4, x=470, pace=.5)
    boy.head.to(1.4, .5, r=5)
    man.walk(b - 1.8, 1.7, x=290, pace=.42)
    guard.walk(b - 1.6, 1.7, x=140, pace=.42)
    boy.turn(b - .4, -1)
    boy.talk((b, b + 2.6))
    boy.back.hold(b, -100, -160, .6)
    man.head.to(b + .8, .8, r=13)
    man.front.hold(b + 1, 16, -146, .7)
    man.back.hold(b + 1, 2, -142, .7)
    end = s.D - 3
    dark = Node(wash="#0b0a18", o=0).to(end, 1.2, o=.8)
    man.hide(end + .4, .7)
    left_cap = Node(cap, 300, 806, r=-10, o=0, s=1.2, size=1.5).to(end + .6, .5, o=1)
    s.add(dark, Node(None, 300, 790, glow=[150, "#ffe9a066"], o=0).to(end + .8, .6, o=1), left_cap)
    s.cam((0, 60, 40, 1.12), (b, -90, 50, 1.2), (s.D, -220, 60, 1.36))

    # the poet's counsel
    s = f.shot(5, 3)
    s.add(sky("dawn"), sun(1240, 190), drift(160, 1, 300, 10), far_hills(None, 440, .35, 45), meadow(650), trees(("blossom", 1420, 760, 440), ("cypress", 180, 750, 360)))
    s.add(rug(760, 730, 640, 130, "#14504f", "#7c1f2c"))
    poet = s.add(Person(680, 830, "#fbf0dc", "#2b4fa0", "turban", "#f7f3ea", s=1.24, seated=True, hatc="#c98f28", front=(84, -76), back=(-50, -70)))
    s.add(extra(more.book(0, 0, 1), 800, 800, 1.1))
    poet.talk((.3, s.D - 2))
    poet.front.hold(.4, 70, -170, .6).shake(1.2, s.D - 2.4, 9, .7).hold(s.D - 2, 60, -90, .7)
    boys = [s.add(Person(x, 834 - i * 10, c, None, h, None, s=.86, seated=True, flip=-1, hatc="#2b4fa0", front=(40, -60))) for i, (x, c, h) in enumerate(((1020, "#c4382f", "cap"), (1130, "#1f6f78", "none")))]
    for i, p in enumerate(boys):
        p.nod(1.6 + i * .5, 9, .4)
    s.cam((0, 40, 40, 1.22), (s.D, 40, 40, 1.32))
    return f
