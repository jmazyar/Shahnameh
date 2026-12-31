"""The shoemaker who asked for one thing."""
from cast import *
from chess import shah, wise
from ferdowsi_son import desk, pen, poet
from kalila import hoard
from sets import *
from stage import Film


def cobbler(x, y, **k):
    return Person(x, y, "#c98f28", "#5a4a40", "cap", "#8d8478", **{"hatc": "#3a2a2a", "s": 1.12, **k})


def lad(x, y, **k):
    """The shoemaker's son."""
    return Person(x, y, "#c98f28", None, "none", None, **{"motif": "#fbf0dc", "s": .74, "front": (30, -108), "back": (-24, -104), **k})


def agent(x, y, **k):
    """The clever man whom Bozorgmehr sends."""
    return Person(x, y, "#2b4fa0", "#c4382f", "turban", "#241914", **{"s": 1.1, **k})


def slate(x=0, y=0, s=1, **k):
    return Node(rect(-34, -24, 68, 48, "#fffaf0", INK, 1.6) + "".join(P(f"M-24 {-12 + i * 12}q6 -5 12 0t12 0t12 0t10 0", "none", "#3b2016", 1.6) for i in range(3)), x, y, s=s, size=1.6, **k)


class Scales(Node):
    """A pair of scales; tip(t, degrees) lets the right side sink."""

    def __init__(self, x, y, s=1, **k):
        super().__init__(None, x, y, s=s, **k)
        pan = "".join(P(f"M0 0L{q * 32} 74", "none", INK, 1.6) for q in (-1, 1)) + P("M-40 74H40Q0 108 -40 74Z", GOLD, INK, 1.6)
        self.left, self.right = Node(pan, -86, 0, size=1.4), Node(pan, 86, 0, size=1.4)
        self.left.add(Node(rect(-20, 50, 40, 24, "#5f6b7a", INK, 1.6) + rect(-7, 42, 14, 9, "#5f6b7a", INK, 1.4), size=1.4))
        self.beam = Node(P("M-86 0H86", "none", INK, 8) + P("M-86 0H86", "none", GOLD, 5) + C(0, 0, 8, GOLD, INK, 1.6), 0, -150, kids=[self.left, self.right], size=1.4)
        self.add(Node(P("M0 0V-160M-40 0H40", "none", INK, 9) + P("M0 0V-160M-38 0H38", "none", "#7a4a2a", 5), size=1.4), self.beam)

    def tip(self, t, deg, dur=.6):
        self.beam.to(t, dur, r=deg)
        for pan in (self.left, self.right):
            pan.to(t, dur, r=-deg)
        return self


def coin(x, y, **k):
    return Node(C(0, 0, 8, "#dfe7ee", INK, 1.1) + C(0, 0, 4.4, "none", "#8793a3", 1.2), x, y, size=1.8, **k)


def bench(x, y):
    """His bench, with shoes on it."""
    o = rect(-150, -70, 300, 74, "#a8743f", INK, 1.8) + P("M-150 -44H150", "none", "#7a4a2a", 2)
    for i, c in enumerate(("#7a3b22", "#c4382f", "#1f6f78", "#2f7a56")):
        o += G(P("M-28 0C-28 -20 -16 -30 -10 -46H12V-14C24 -12 36 -8 38 0Z", c, INK, 1.5), f"translate({-112 + i * 72} -70)")
    return Node(o, x, y, size=1.3)


def camp(sky_, seed=5, flags=True):
    """The king's camp in the war."""
    out = [sky(sky_), far_hills([ROCK[1], ROCK[3]], 440, .35, seed), meadow(640, *SAND, step=92)]
    out.append(Node("".join(more.tent(x, y, z, c, d) for x, y, z, c, d in ((90, 700, .62, "#c4382f", "#f0c25a"), (330, 690, .5, "#2f7a56", "#e6bf73"), (1270, 690, .5, "#2b4fa0", "#e39f8f"), (1510, 700, .64, "#7a559c", "#f0c25a"))), depth=.75, size=.8))
    return out


def town(sky_="day", seed=15):
    return [sky(sky_), far_hills(None, 430, .35, seed), Node(more.castle(980, 680, 230, 240, more.TE, more.OR), depth=.75, size=.9), meadow(650), Node(more.house(60, 760, 330, 300) + more.house(1330, 720, 230, 190), depth=.95, size=1)]


def film():
    f = Film("shoemaker", "#5b4a1f")

    # the money has run out
    s = f.shot(0, 0, 2)
    s.add(*camp("storm"), drift(150, 1.1, 400, 16, c="#c9cfdc", c2="#5d6a88"), flag(420, 760, 260, "#8a2433", seed=1), flag(1200, 760, 260, "#8a2433", -1, seed=2))
    a = s.at(1)
    ruler = s.add(shah(880, 830, flip=-1, front=(40, -110), back=(-34, -100)))
    chest = Node(rect(-90, -80, 180, 80, "#7a3b22", INK, 2) + rect(-82, -72, 164, 64, "none", GOLD, 2.6) + P("M-86 -80L-70 -130H70L86 -80Z", "#33201a", INK, 2), 680, 830, size=1.4)
    s.add(chest)
    ruler.front.hold(.6, 84, -84, .6)
    ruler.lean(.6, 12, .6).lean(3.4, 0, .5)
    ruler.head.to(.8, .5, r=10)
    chest.to(1.8, .5, r=-24).to(3.3, .5, r=0)
    for i in range(2):
        s.add(coin(612 - i * 20, 760, o=0).to(2.3 + i * .3, .1, o=1).to(2.3 + i * .3, .5, IN, y=836))
    ruler.front.hold(3.4, 18, -146, .7)
    troop = [s.add(soldier(x, 806 + (i % 2) * 26, i, flip=fl, s=.98)) for i, (x, fl) in enumerate(((230, 1), (350, 1), (470, 1), (1130, -1), (1250, -1), (1370, -1)))]
    for i, p in enumerate(troop):
        p.front.hold(a + i * .15, 76, -120, .5)
        p.back.hold(a + i * .15, 60, -112, .5)
    s.cam((0, -40, 70, 1.4), (a, 0, 50, 1.14), (s.D, 0, 50, 1.2))

    # borrow it
    s = f.shot(0, 2)
    s.add(*camp("gold", 15), sun(300, 170))
    a = s.at(1)
    ruler = s.add(shah(480, 830, front=(40, -104), back=(-34, -100)))
    man = s.add(wise(800, 830, flip=-1))
    far = Node(None, kids=[Node(more.castle(-70, 60, 150, 100, more.TE, more.OR), size=1.2)])
    s.add(thought(1130, 262, far, t=.1, s=.9).to(.3, a - .2, LINEAR, x=1230, s=.55).to(a, .5, o=0))
    ruler.head.to(.3, .5, r=-6).to(a, .5, r=0)
    man.talk((a, s.D - 1.4))
    man.front.hold(a, 86, -160, .5).hold(a + 2.6, 60, -120, .5)
    sent = s.add(agent(1080, 830, flip=-1))
    horse = s.add(Horse(1330, 846, .74, 1, "#8a5a3c", "#d9762b", "#3b2016"))
    b = s.D - 2.6
    man.turn(b - .4, 1)
    man.front.hold(b - .2, 92, -170, .4)
    sent.lean(b, 14, .4).lean(b + .7, 0, .3)
    sent.turn(b + .9, 1)
    sent.walk(b + 1.1, 1, x=1230, pace=.34)
    horse.hold.swing("r", 1.5, 1.4)
    s.cam((0, 0, 40, 1.12), (a, -110, 50, 1.26), (s.D, 90, 50, 1.2))

    # the scales
    s = f.shot(1, 0, 3)
    s.add(*town(), sun(1250, 170), drift(160, 1, 300, 12), bench(330, 830))
    b, c = s.at(1), s.at(2)
    man = s.add(cobbler(580, 830, s=1.16))
    guest = s.add(agent(1500, 830, flip=-1, s=1.14))
    guest.walk(0, 1.2, x=1120, pace=.4)
    man.talk((.6, b + .4))
    man.front.hold(.6, 66, -140, .5)
    guest.front.hold(1.4, 60, -190, .5).hold(c, 44, -112, .5)
    s.add(Node(rect(-150, -46, 300, 16, "#7a3b22", INK, 1.6) + P("M-130 -30V6M130 -30V6", "none", INK, 12), 830, 840, size=1.3))
    weigh = Scales(830, 790, .92, o=0)
    s.add(weigh.to(c - .5, .4, o=1).tip(c, -9, .3))
    s.add(Node(hoard("#7a3b22", 130, 64, "#dfe7ee"), 1010, 846, o=0, size=1.3).to(c + 2.2, .5, o=1), Node(hoard("#1f6f78", 130, 64, "#dfe7ee"), 690, 850, o=0, size=1.3).to(s.D - 2, .5, o=1))
    man.front.hold(c - .5, 90, -120, .4)
    n = 12
    for i in range(n):
        t = c + .5 + i * (s.D - c - 2.4) / n
        weigh.right.add(coin(-20 + (i % 5) * 10, 68 - (i // 5) * 9, o=0).to(t + .32, .05, o=1))
        s.add(coin(686, 690, o=0).to(t, .05, o=1).to(t, .32, IN, x=904, y=700).to(t + .33, .04, o=0))
        if i % 3 == 0:
            man.front.hold(t, 108, -124, .25).hold(t + .35, 70, -110, .3)
    weigh.tip(c + .8, 8, s.D - c - 2.4)
    man.head.to(c, .4, r=7)
    s.cam((0, 60, 50, 1.18), (c, 40, 70, 1.32), (s.D, 30, 80, 1.5))

    # I have a son
    s = f.shot(1, 3)
    s.add(*town("gold"), drift(160, 1, 700, 10), trees(("blossom", 1290, 770, 420)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    guest = s.add(agent(1050, 830, flip=-1, s=1.14))
    man = s.add(cobbler(700, 830, s=1.16))
    s.add(Node(hoard("#7a3b22", 130, 64, "#dfe7ee"), 900, 846, size=1.3))
    boy = s.add(lad(240, 806, s=.7))
    man.talk((.3, s.D - .4))
    man.front.hold(.3, 60, -190, .5).hold(a, 40, -110, .5)
    man.turn(a - .1, -1)
    boy.walk(a, 1.6, x=570, y=836, pace=.3)
    man.front.hold(a + .5, 80, -170, .4).hold(a + 1.7, 82, -150, .5)
    man.turn(b, 1)
    man.back.hold(b, -80, -140, .4)
    man.front.hold(b, 80, -130, .5)
    lesson = Node(None, kids=[lad(-44, 86, seated=True, s=.62), Person(70, 86, "#2f7a56", "#e6bf73", "turban", "#f7f3ea", s=.66, seated=True, flip=-1, front=(60, -120)), slate(-2, 56, .7)])
    s.add(thought(800, 290, lesson, t=b + .3, s=1.05))
    boy.front.hand.add(slate(0, 14, .62, r=200))
    boy.front.hold(a + 1.8, 50, -130, .4)
    boy.head.to(b, .5, r=-9).to(c + 1, .4, r=6)
    guest.head.to(c, .4, r=9).to(c + .8, .4, r=0)
    guest.front.hold(c, 34, -112, .5)
    s.cam((0, 40, 50, 1.3), (a, -80, 50, 1.2), (s.D, 0, 30, 1.24))

    # the news goes to the king
    s = f.shot(2)
    s.add(*camp("day", 25), sun(300, 170))
    s.add(Node(more.tent(1240, 770, 1.15, "#1a3277", "#f0c25a"), size=1))
    a, b = s.at(1), s.at(2)
    beasts = [camel(-140 - i * 300, 800, .86, 1, c) for i, c in enumerate(("#c98f28", "#2f7a56"))]
    s.add(*beasts)
    for i, p in enumerate(beasts):
        p.walk(0, a, x=330 - i * 290)
    ruler = s.add(shah(1200, 830, flip=-1, front=(40, -104), back=(-34, -100)))
    man = s.add(wise(800, 830, flip=-1))
    guest = s.add(agent(200, 836))
    guest.walk(0, 1.5, x=600, pace=.32)
    guest.talk((1.5, a - .1))
    guest.front.hold(1.5, 84, -160, .4)
    guest.back.hold(1.5, -80, -140, .4)
    man.nod(2.3, 9, .3)
    man.turn(a, 1)
    man.walk(a + .3, 1.2, x=1000, pace=.32)
    man.talk((a + 1.5, s.D - .3))
    man.front.hold(a + 1.5, 84, -160, .4)
    s.add(thought(850, 300, lad(0, 96, s=.72), slate(42, 26, .75), t=b, s=.9))
    s.cam((0, -160, 50, 1.2), (a, 0, 50, 1.16), (s.D, 180, 40, 1.26))

    # has a demon covered your eyes?
    s = f.shot(3, 0, 2)
    s.add(*camp("dusk", 35))
    s.add(Node(more.tent(1240, 770, 1.15, "#1a3277", "#f0c25a"), size=1))
    a = s.at(1)
    beasts = [camel(420 - i * 300, 800, .86, 1, c) for i, c in enumerate(("#c98f28", "#2f7a56"))]
    s.add(*beasts)
    ruler = s.add(shah(1130, 830, flip=-1, s=1.2, front=(40, -104), back=(-34, -100)))
    man = s.add(wise(820, 830, s=1.18))
    ruler.talk((.2, s.D - .3))
    ruler.front.hold(.2, 90, -190, .4).shake(.7, a, 14, .4).hold(a, 98, -160, .3).shake(a + .4, s.D, 9, .35)
    ruler.lean(.2, 8, .3)
    fiend = Div(0, 96, .34, -1, "#8a6a8a", "#4a3a5a", club=False)
    fiend.pose(.3, (-150, 30), (-120, -30), .4)
    s.add(thought(800, 296, fiend, t=.3, s=1, light="#c4382f77").to(a - .3, .6, o=0))
    man.front.hold(.8, 20, -112, .5)
    man.back.hold(.8, 0, -106, .5)
    man.head.to(1, .6, r=10)
    for i, p in enumerate(beasts):
        p.to(a + .8 + i * .3, .4, sx=-1)
        p.walk(a + 1.3 + i * .3, s.D - a - 1.2, x=p.at["x"] - 260)
    s.cam((0, 160, 40, 1.24), (a, 60, 50, 1.2), (s.D, -40, 50, 1.16))

    # what the king fears
    s = f.shot(3, 2, 5)
    s.add(*hall(560, a="#2b4fa0", b="#d9762b", bg="#f6e7cc"))
    s.add(rug(800, 640, 1100, 220, "#14504f", "#7c1f2c"))
    a, b = s.at(1), s.at(2)
    boy = s.add(lad(560, 830, seated=True, s=.96, front=(76, -70)))
    table = desk(690, 836, .95)
    s.add(table)
    boy.front.hand.add(pen())
    boy.front.shake(0, a, 9, .4)
    boy.head.to(.4, .5, r=9)
    grown = s.add(Person(620, 760, "#c98f28", "#2f7a56", "turban", None, s=1.18, o=0, hatc="#2b4fa0", motif="#fbf0dc", front=(66, -120)))
    grown.front.hand.add(extra(more.scroll(0, 0), 4, 14, .7))
    s.add(seat(1000, 742, "#7a559c", s=1.18, o=0).to(a - .2, .6, o=1))
    prince = s.add(Person(1000, 698, "#f0c25a", "#a8396b", "crown", None, s=1.12, seated=True, flip=-1, front=(56, -80), back=(-54, -70), o=0))
    prince.show(a - .2, .6)
    prince.front.hold(a + 1, 92, -130, .6)
    prince.talk((a + 1, b - .4))
    boy.hide(a - .1, .5)
    table.hide(a - .1, .5)
    step_ = Node(rect(-90, 0, 180, 26, GOLD, INK, 2) + rect(-120, 26, 240, 30, "#a8562a", INK, 2) + vine(-110, 41, 110, 41, 8, GOLD, 40), 620, 776, o=0, size=1.3)
    s.nodes.insert(s.nodes.index(grown), step_)
    step_.show(a - .1, .5)
    grown.show(a, .5)
    grown.talk((b - 1.2, s.D - .5))
    lords = [s.add(noble(x, 846, n, seated=True, s=.98, flip=fl, front=(60, -70), back=(40, -64), o=0)) for x, n, fl in ((230, 0, 1), (370, 3, 1), (820, 2, -1), (1240, 5, -1), (1370, 1, -1))]
    for i, p in enumerate(lords):
        p.show(b - .6 + i * .1, .4)
        p.lean(b + i * .15, 22, .7)
    s.wash("#f0d078", (0, .12), (s.D, .16))
    s.cam((0, -150, 80, 1.5), (a, 0, 50, 1.16), (s.D, -10, 40, 1.16))

    # I do not want his silver
    s = f.shot(3, 5)
    s.add(*camp("red", 45))
    s.add(Node(more.tent(1240, 770, 1.15, "#1a3277", "#f0c25a"), size=1))
    a = s.at(1)
    ruler = s.add(shah(1060, 830, flip=-1, s=1.2, front=(18, -146), back=(-34, -100)))
    man = s.add(wise(560, 830, s=1.18))
    s.add(Node(hoard("#7a3b22", 130, 64, "#dfe7ee"), 800, 846, size=1.3))
    ruler.talk((.2, s.D - .4))
    tomb = Node(P(archp(-50, 90, 100, 120), "#dfe3ea", INK, 2) + shamseh(0, 26, 20, 12) + rect(-70, 80, 140, 16, "#b9ada0", INK, 1.6), size=1.3)
    crowd_ = [noble(-150, 96, 2, s=.5), lady(-104, 100, 1, s=.5), noble(110, 96, 0, s=.5, flip=-1), noble(156, 100, 5, s=.5, flip=-1)]
    for i, p in enumerate(crowd_):
        p.front.hold(.5, 60, -180, .4).shake(.9, 9, 24, .5 + i * .05)
    s.add(thought(810, 262, tomb, *crowd_, t=.2, s=1).to(a - .2, .6, o=0))
    ruler.front.hold(a, 98, -130, .3).shake(a + .3, a + 1.6, 16, .35).hold(a + 2.2, 96, -170, .4)
    ruler.head.swing("r", 8, .8, 0, a, a + 2)
    ruler.turn(s.D - 1.4, 1)
    ruler.front.hold(s.D - 1.4, 34, -106, .4)
    man.head.to(a + 1, .6, r=13)
    man.front.hold(a + 1, 30, -106, .6)
    s.cam((0, 20, 40, 1.2), (s.D, 0, 50, 1.32))

    # back that same night
    s = f.shot(4)
    s.add(*town("night", 15), twinkle(30), moonlight(1200, 180))
    s.add(bench(470, 806))
    man = s.add(cobbler(700, 830, s=1.18))
    boy = s.add(lad(590, 840, s=.74))
    beasts = [camel(1330 + i * 300, 826, .96, -1, c) for i, c in enumerate(("#c98f28", "#2f7a56"))]
    s.add(*beasts)
    for i, p in enumerate(beasts):
        p.walk(0, 2.6, x=1080 + i * 290)
    man.head.to(2, .8, r=14)
    man.front.hold(2.4, 24, -120, .8)
    man.back.hold(2.8, -66, -120, .6)
    boy.head.to(1.6, .5, r=-8).to(3.4, .8, r=13)
    boy.front.hold(3.4, 18, -100, .8)
    s.wash("#0d1a47", (0, .3), (s.D, .34))
    s.cam((0, 40, 50, 1.2), (s.D, -90, 60, 1.46))

    # Ferdowsi adds no word of blame
    s = f.shot(5, 0, 2)
    s.add(*hall(560, a="#1f6f78", b="#2b4fa0", bg="#f3e2c2", night=True))
    s.add(rug(800, 660, 1100, 210, "#1a3277", "#5a2a52"), candle(1130, 720, 1.1))
    a = s.at(1)
    man = s.add(poet(600, 830, s=1.26, seated=True, front=(104, -80), back=(-40, -60)))
    man.front.hand.add(pen())
    s.add(desk(800))
    man.head.at["r"] = 8
    man.front.shake(0, a - .2, 8, .4)
    just = Node(None, kids=[portrait("crown", "#8d8478", s=1.05, x=-50), Scales(90, 56, .6)])
    s.add(thought(840, 270, just, t=.3, s=.95).to(a + .4, 1, o=0))
    man.front.hold(a, 78, -110, .5)
    man.head.to(a, .5, r=-4)
    s.cam((0, 0, 50, 1.2), (s.D, -20, 70, 1.36))

    # night fell, and the guards went out
    s = f.shot(5, 2, 3)
    s.add(*camp("night", 35), twinkle(34), moonlight(300, 180))
    s.add(Node(more.tent(1240, 770, 1.15, "#1a3277", "#f0c25a"), size=1))
    ruler = s.add(shah(1130, 830, flip=-1, front=(40, -104), back=(-34, -100)))
    ruler.front.hold(.4, 96, -180, .5)
    ruler.talk((.4, 1.6))
    for i in range(4):
        way = (-1) ** i
        p = s.add(soldier(960 - i * 130, 820 + (i % 2) * 18, i, s=1.02, flip=-1))
        p.hold.add(candle(54, -112, .7))
        p.front.hold(.1, 50, -128, .1)
        p.back.hand.add(spear(180))
        p.back.hold(.1, -40, -120, .1)
        p.walk(1 + i * .15, s.D - 1, x=560 - i * 190, pace=.5)
    s.wash("#0d1a47", (0, .22), (s.D, .3))
    s.cam((0, 120, 50, 1.2), (s.D, -90, 50, 1.2))

    # the boy who wanted to learn
    s = f.shot(5, 3)
    s.add(sky("night"), twinkle(46), moonlight(1240, 180), far_hills(more.NIGHT, 450, .35, 45), meadow(650, "#7fa58c", "#4f7d6c"))
    n = s.D
    s.add(Node(None, 800, 690, glow=[480, "#fff0b0bb"]), Node(more.book(0, 0), 800, 780, s=3.3, size=3.6))
    folk = [noble(250, 836, 2, s=1.06), lady(390, 830, 0, s=1.04), Person(1210, 830, "#5d5580", None, "turban", "#f7f3ea", s=1.06, flip=-1, hatc="#c98f28"), lady(1350, 836, 4, s=1.04, flip=-1)]
    for i, p in enumerate(folk):
        p.at["o"] = 0
        s.add(p.show(.6 + i * n * .1, .8))
        p.head.at["r"] = 7
        p.front.hold(1.4 + i * n * .1, 18, -146, .7)
    boy = s.add(lad(800, 776, seated=True, s=1.02, front=(66, -40)))
    twig = P("M0 0L-8 -70", "none", "#7a4a2a", 5)
    boy.front.hand.add(Node(twig, size=1.4, r=30))
    boy.head.to(.5, .5, r=10)
    boy.front.shake(.4, n * .6, 13, .8)
    line = P(cr([(-70, 0), (-50, -14), (-30, 2), (-6, -14), (14, 4), (40, -12), (70, 2)]), "none", "#c98f28", 5) + C(4, 16, 4, "#c98f28") + C(-34, 18, 4, "#c98f28")
    s.add(Node(line, 940, 756, sx=.02, size=1.8).to(.8, n * .5, LINEAR, sx=1))
    boy.head.to(n * .62, .8, r=-9)
    boy.front.hold(n * .62, 40, -70, .6)
    s.cam((0, 0, 60, 1.42), (n * .6, 0, 40, 1.14), (n, 0, 40, 1.2))
    return f
