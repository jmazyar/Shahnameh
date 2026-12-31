"""Rostam and the demon Puladvand."""
from cast import *
from sets import *
from stage import Film
from ashkabus import armies, mace, rohham
from bahram_whip import bizhan_rides
from bizhan import afrasiab, khosrow
from forud import tus, tus_rides
from kamus import coil, hand, line, noose, whirl
from khosrow_child import giv, giv_rides
from manuchehr import aim, later
from nowzar import horn
from seven_heroes import afrasiab_rides
from shirin import tears
from twelve import gudarz
from zarir import kaveh_flag

BLUE, SPOT = "#7288b8", "#33406e"
STAND = {"front": (34, -108), "back": (-28, -102)}


def demon_head():
    """The head of the painting: yellow horns, and a beard like fire."""
    h = "".join(G(P(rib([(22, -34), (58, -58), (60, -104), (34, -128)], [14, 12, 8, 0], 16), "#f0c25a", INK, 1.6) + "".join(P(f"M{38 + k * 7} {-52 - k * 15}l14 -4", "none", INK, 1.1) for k in range(3)), f"scale({q} 1)") for q in (-1, 1))
    h += "".join(P(rib([(math.cos(a) * 44, math.sin(a) * 42), (math.cos(a) * 66, math.sin(a) * 62), (math.cos(a + .4) * 84, math.sin(a + .4) * 78)], [14, 11, 0], 8), "#d8532f", INK, 1.2) for a in [math.radians(k) for k in range(20, 170, 22)])
    h += "".join(P(rib([(q * 46, -6), (q * 70, -20), (q * 82, -8)], [12, 10, 0], 8), BLUE, INK, 1.5) for q in (-1, 1))
    h += P(cr([(-54, -14), (-36, -46), (0, -52), (36, -46), (54, -14), (42, 32), (0, 50), (-42, 32)], True), BLUE, INK, 2)
    h += "".join(C(X, -12, 14, "#f9d35c", INK, 1.4) + C(X + 2, -10, 5.4, "#c4382f") + C(X + 2, -10, 2.4, "#111") for X in (-21, 21))
    h += P("M-40 -34L-10 -24M40 -34L10 -24", "none", SPOT, 5) + P(cr([(-9, 4), (0, -4), (9, 4), (0, 12)], True), SPOT, INK, 1.2)
    return h + P("M-32 20Q0 12 32 20Q24 44 0 44Q-24 44 -32 20Z", "#c4382f", "#fff", 1.6) + "".join(P(f"M{X - 5} 19l5 15l5 -15Z", "#fff", INK, .9) for X in (-20, 20))


class Demon(Div):
    """Puladvand. reach(t, near, x, y) brings a hand to a place in his own units."""

    def __init__(self, x, y, s=.72, flip=1, **k):
        super().__init__(x, y, s, flip, BLUE, SPOT, "#d8532f", BLUE, "#d9762b", club=False, **k)
        self.head.art = demon_head()
        self.head.at["y"] = -432
        for limb in (self.back, self.front):
            limb.art = limb.art.replace("#8793a3", GOLD)
            limb.lower.art = limb.lower.art.replace("#b9a9bd", "#f3e2c2")
        for leg in self.legs:
            leg.art = leg.art.replace("#b9a9bd", "#f3e2c2")
        self.chest.art += "".join(C(a, b, r, SPOT, INK, .6) for a, b, r in ((-72, -150, 8), (-50, -100, 6), (70, -130, 8), (84, -190, 6), (-78, -210, 6), (34, -92, 7), (4, -120, 5)))
        tail = P(rib([(0, 0), (-70, 10), (-96, -60), (-140, -84)], [13, 11, 8, 5]), BLUE, INK, 1.8) + flame([(-140, -80), (-150, -104), (-138, -126), (-150, -148)], 14)
        self.hold.kids.insert(0, Node(tail, -80, -180, wave=[10, .8, 1.7, 0, 0, 1], size=1).swing("r", 5, 2.3))

    def reach(self, t, near, x, y, dur=.5, ease=SOFT, bend=-1):
        arm = self.front if near else self.back
        a, b = reach(x - arm.at["x"], y - arm.at["y"], bend, 106, 112)
        if t:
            arm.to(t, dur, ease, r=a)
            arm.lower.to(t, dur, ease, r=b)
        else:
            arm.at["r"], arm.lower.at["r"] = a, b
        return self

    def run(self, t, dur, x, period=.6):
        self.to(t, dur, LINEAR, x=x)
        for k, leg in enumerate(self.legs):
            leg.swing("r", 24, period, k * .5, t, t + dur)
        self.hold.swing("y", 12, period / 2, 0, t, t + dur).swing("r", 3, period, 0, t, t + dur)
        return self


def demon_rides(x, y, s=.86, **k):
    """The demon on his black horse; .man is the demon."""
    h = Horse(x, y, **{"s": s, "flip": -1, "col": "#3a3346", "cloth": "#8a2433", "mane": "#15111c", **k})
    h.man = Demon(-6, 44, .74)
    h.man.hold.kids = [n for n in h.man.hold.kids if n not in h.man.legs]
    thigh = P(rib([(8, -60), (66, -24), (74, 34), (62, 88)], [44, 38, 25, 17]), BLUE, INK, 1.8) + P(rib([(42, 66), (88, 68)], [7, 7], 4), GOLD, INK, 1.4) + "".join(P(rib([(62 + q, 90), (76 + q, 104), (92 + q, 104)], [9, 7, 0], 8), "#f3e2c2", INK, 1.2) for q in (-8, 6, 20)) + C(60, -10, 7, SPOT, INK, .6) + C(76, 24, 5, SPOT, INK, .6)
    h.hold.add(Node(thigh, size=1), h.man)
    h.man.reach(0, True, 20, -190).reach(0, False, 150, -220)
    return h


def grip(h, near=False):
    """Where a hand of the riding demon is on the stage, after its last movement."""
    m, arm = h.man, h.man.front if near else h.man.back
    a, b = (math.radians(n.now("r")) for n in (arm, arm.lower))
    x, y = arm.at["x"] - 106 * math.sin(a) - 112 * math.sin(a + b), arm.at["y"] + 106 * math.cos(a) + 112 * math.cos(a + b)
    s = h.at["s"]
    return h.now("x") + s * h.now("sx") * (m.at["x"] + m.at["s"] * x), h.now("y") + s * (m.at["y"] + m.at["s"] * y - h.FLOOR)


def between(x0, y0, x1, y1, k=.06):
    return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k


def thrown():
    """Puladvand on his back in the air, as in the painting; 0 is the middle of his back."""
    o = P(rib([(96, -40), (128, -104), (86, -134), (112, -176)], [13, 11, 8, 5]), BLUE, INK, 1.8) + flame([(111, -172), (122, -192), (114, -210), (128, -228)], 13)

    def claw(x, y, a):
        at = lambda k, l: (x + math.cos(math.radians(a + k)) * l, y + math.sin(math.radians(a + k)) * l)
        return "".join(P(rib([(x, y), at(k, 20), at(k + 14, 34)], [8, 6, 0], 8), "#f3e2c2", INK, 1.2) for k in (-34, -4, 26))
    o += claw(-58, -178, -60) + claw(-168, 130, 90) + claw(292, -66, -10) + claw(288, 8, 8)
    body_ = cr([(-150, -30), (-110, -66), (-20, -60), (70, -54), (140, -52), (160, -6), (130, 38), (40, 40), (-60, 44), (-126, 40), (-154, 8)], True)
    o += union([rib([(-96, -26), (-110, -110), (-60, -176)], [32, 25, 17]), rib([(-104, 6), (-176, 60), (-168, 128)], [32, 25, 17]), rib([(120, -22), (206, -96), (290, -66)], [46, 36, 19]), rib([(124, 8), (216, 2), (286, 8)], [46, 36, 19]), body_], BLUE, 2)
    o += "".join(C(x, y, r, SPOT, INK, .6) for x, y, r in ((-124, -46, 5), (-98, 20, 7), (-82, -30, 4), (-56, 32, 6), (-40, -6, 5), (10, 14, 7), (28, -36, 4), (-106, -92, 6), (-84, -134, 5), (-150, 44, 6), (-172, 92, 5), (244, 8, 5), (246, -84, 5)))
    o += cloth("M60 -62C110 -70 150 -64 172 -78L236 -70C214 -30 222 10 206 34L150 54C120 40 90 50 66 46C80 10 76 -30 60 -62Z", "#d9762b", "#f0c25a", 20) + P("M56 -62C70 -30 72 10 60 46L74 48C88 10 86 -30 72 -64Z", GOLD, INK, 1.4)
    o += "".join(P(rib([(a, b), (c, d)], [8, 8], 4), GOLD, INK, 1.4) for a, b, c, d in ((-92, -138, -62, -124), (-190, 82, -154, 92), (252, -94, 248, -54), (256, -14, 257, 28)))
    return o + G(P(rib([(0, 20), (30, 40)], [24, 30], 5), BLUE, INK, 1.6), "translate(-176 -30)") + G(demon_head(), "translate(-206 -44) rotate(-24)")


class Strong:
    """Rostam with his feet apart, to wrestle and to lift. .low is his body, .over the near arm; hands are measured from the hips."""

    def __init__(self, x, y, s=.8, flip=1, front=(120, -70), back=(120, -110)):
        Person.count += 1
        boot = lambda a: P(cr([(a - 18, 92), (a + 14, 92), (a + 18, 114), (a + 50, 126), (a + 46, 138), (a - 16, 136)], True), "#7a3b22", INK, 1.5)
        legs = P(rib([(-20, -50), (-70, 14), (-96, 96)], [33, 25, 15]), "#2b4fa0", INK, 1.6) + boot(-96) + P(rib([(22, -50), (70, 10), (64, 96)], [34, 26, 15]), "#2b4fa0", INK, 1.6) + boot(64)
        top = lib.tiger(cr([(-52, -216), (0, -226), (52, -214), (56, -150), (48, -86), (78, -10), (20, 4), (-30, 0), (-78, -10), (-46, -86), (-56, -150)], True)) + P("M-48 -100C-16 -88 20 -88 50 -100L50 -82C20 -70 -16 -70 -47 -82Z", "#1f6f78", GOLD, 2) + C(2, -84, 8, GOLD, INK, 1.2) + P(rib([(0, -218), (4, -240)], [13, 12], 4), more.SK2, INK, 1.2)
        self.head = Head(G(face(6, -256, 1.45, skin=more.SK2, beard="#7a3a1c") + leopard(7, -277, 1.4), "translate(0 236)"), 0, -176, 1.45, more.SK2, Person.count, face_at=(6, -20))
        self.shoulders = [(-42, -136), (42, -136)]
        self.arms = [Arm(0, 0, "#2f7a56", 15, more.SK2, (30, 60), b, size=1.6) for b in (-1, -1)]
        self.holds = [Node(None, 0, -60, r=8, kids=k) for k in ([Node(None, *self.shoulders[0], s=1.7, kids=[self.arms[0]])], [Node(G(top, "translate(0 60)")), self.head], [Node(None, *self.shoulders[1], s=1.7, kids=[self.arms[1]])])]
        place = dict(x=x, y=y - 138 * s, s=s, sx=flip)
        self.low = Node(None, **place, kids=[self.holds[0], Node(legs), self.holds[1]])
        self.over = Node(None, **place, kids=[self.holds[2]])
        for i, p in enumerate((back, front)):
            self.hands(0, i, *p)

    def hands(self, t, i, x, y, dur=.6, ease=SOFT, bend=-1):
        a, b = reach((x - self.shoulders[i][0]) / 1.7, (y - self.shoulders[i][1]) / 1.7, bend)
        arm = self.arms[i]
        if t:
            arm.to(t, dur, ease, r=a)
            arm.lower.to(t, dur, ease, r=b)
        else:
            arm.at["r"], arm.lower.at["r"] = a, b
        return self

    def lean(self, t, deg, dur=.6):
        for h in self.holds:
            h.to(t, dur, r=deg)

    def to(self, *a, **k):
        for n in (self.low, self.over):
            n.to(*a, **k)

    def struggle(self, t0, t1, period=1.5):
        for h in self.holds:
            h.swing("r", 5, period, 0, t0, t1)
        for n in (self.low, self.over):
            n.swing("x", 18, period * 1.6, .1, t0, t1)


def shideh(x, y, **k):
    """The son of Afrasiab, in orange as in his own film."""
    return Person(x, y, "#d9762b", None, "helmet", "#1b1420", **{"s": 1.08, "motif": "#f6dc8b", "sash": "#2f7a56", **STAND, **k})


def shideh_rides(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#b8683a", "cloth": "#7a559c", "mane": "#4a1f14", "robe": "#d9762b", "trousers": "#7a559c", "hat": "helmet", "beard": "#1b1420", "motif": "#f6dc8b", **k})


def wild(x, y, n=0, **k):
    """One of the wild men of the mountain, with horns on his cap."""
    robe, skin, hatc = (("#5b6b3a", "#c9a27a", "#7a3b22"), ("#7a4a2a", "#a9b3c9", "#33406e"), ("#5d5580", "#d9b08a", "#8a2433"))[n % 3]
    p = Person(x, y, robe, None, "cap", "#d8532f" if n % 2 else "#1b1118", **{"skin": skin, "hatc": hatc, "motif": "#d9b27a", "s": .98, **STAND, **k})
    horns = "".join(P(rib([(q * 14, -60), (q * 32, -72), (q * 30, -96)], [6, 5, 0], 8), "#f0c25a", INK, 1.2) for q in (-1, 1))
    p.head.add(Node(horns, 0, 4, size=1.3, behind=True))
    return p


def kettle(x, y, s=1, **k):
    """A great war drum on the ground."""
    o = P("M-78 -96C-78 -20 -40 0 0 0C40 0 78 -20 78 -96Z", "#a8562a", INK, 2) + vine(-60, -50, 60, -50, 12, GOLD, 40) + P("M-80 -96A80 20 0 1 0 80 -96A80 20 0 1 0 -80 -96Z", "#f3e2c2", INK, 2) + P("M-80 -96A80 20 0 0 0 80 -96", "none", "#c4382f", 6)
    return Node(o, x, y, s=s, size=1.2, **k)


def stick():
    return extra(P("M0 10V-56", "none", INK, 8) + P("M0 10V-56", "none", "#c98f4a", 5) + C(0, -62, 10, "#c4382f", INK, 1.5))


def down(s, rider, horse_, body_, t, x, y=836, away=0, deg=-80):
    """A rider falls: he comes off his horse and sits on the ground at x; the horse runs away."""
    side = horse_.now("sx")
    horse_.rider.to(t, .45, IN, r=deg, x=(x - horse_.now("x")) * side / horse_.at["s"], y=150).to(t + .4, .1, o=0)
    s.add(body_)
    body_.at["o"] = 0
    body_.show(t + .42, .1)
    body_.lean(t + .5, -10, .3).lean(t + .9, 6, .5)
    body_.head.to(t + .8, .5, r=12)
    s.add(later(dustcloud(x, y, 260, n=22), t + .35, .1).to(t + 1.6, .6, o=0))
    if away:
        horse_.gallop(t + .3, 2.2, x=away)


def film():
    f = Film("puladvand", "#7c1f2c")
    violet = ("#3a2560", "#7a4a92", "#d99ab0")
    dusk = [Node(rect(L, T, WIDE, HIGH, lg(*violet)), depth=.15, size=.3), twinkle(34), drift(170, .8, 300, 8, c="#efe6f3", c2="#8a6fb0")]
    coral = far_hills([ROCK[1], ROCK[3], ROCK[0], ROCK[2]], 430, .35, 12)
    plain = meadow(640, "#f6e3c0", "#dcbf8e", step=92)
    dark_hall = hall(560, a="#5a2a52", b="#1f6f78", bg="#e6d3b4", night=True)
    throne = seat(1060, 742, "#5a1f2b", s=1.18)
    dark_rug = rug(800, 640, 1100, 210, "#1b3a3a", "#7c1f2c")
    bright = hall(560, a="#2b4fa0", b="#c98f28")
    day = sky("day")

    # the king of Turan is afraid
    s = f.shot(0, 0, 1)
    s.add(*dark_hall, dark_rug, throne, candle(420, 690, 1.1))
    lord = s.add(afrasiab(1060, 698, flip=-1, seated=True))
    lord.hold.swing("x", 1.8, .2, 0, .8, s.D)
    lord.front.hold(.6, 20, -140, .6)
    lord.back.hold(1, 10, -136, .6)
    lord.head.to(.8, .6, r=9)
    for i, x in enumerate((230, 560, 690)):
        n = s.add(Person(x, 812 + i % 2 * 18, ("#3f5a5a", "#5a2a52", "#33304a")[i], ("#d9762b", None, "#7a559c")[i], "turban", ("#8d8478", "#1b1118", "#4a3626")[i], s=1.02, **STAND))
        n.lean(.8 + i * .2, 10, .6)
        n.head.to(1.4 + i * .3, .5, r=-8)
    s.cam((0, 20, 40, 1.14), (s.D, 90, 60, 1.4))

    # Rostam is on his way
    s = f.shot(0, 1, 2)
    s.add(sky("dawn"), sun(1240, 230, 1.2), far_hills([ROCK[4], ROCK[2]], 430, .35, 5), plain)
    for row in range(2):
        for i in range(5):
            h = s.add(knight(-560 + i * 200 + row * 90, 700 + row * 62, i + row, s=.44 + row * .1))
            h.front.hand.add(spear(210))
            h.front.hold(0, 70, -170, .1).shake(0, s.D, 5, .6)
            h.step(0, s.D, x=h.at["x"] + 760, period=.95)
        s.add(flag(-380 + row * 260, 700 + row * 60, 270, ("#2f7a56", "#c4382f")[row], seed=row).to(0, s.D, LINEAR, x=380 + row * 260))
    hero = s.add(rakhsh(60, 850, rider=True, s=.94))
    club = mace()
    club.at["s"] = .8
    hero.front.hand.add(club)
    hero.front.hold(0, 84, -120, .1)
    aim(hero.front, club, 0, 16, .1)
    hero.step(0, s.D, x=900, period=1)
    s.add(dustcloud(500, 850, 1300, n=30))
    s.cam((0, -140, 30, 1.2), (s.D, 60, 40, 1.16))

    # the letter
    s = f.shot(0, 2, 4)
    s.add(*dark_hall, dark_rug, throne)
    a = s.at(1)
    lord = s.add(afrasiab(1060, 698, flip=-1, seated=True))
    note = lambda **k: extra(more.scroll(0, 0), 4, 0, .72, size=1.2, **k)
    mine = lord.front.hand.add(note()).kids[-1]
    boy = s.add(shideh(300, 832))
    boy.walk(0, 1.6, x=780, pace=.42)
    boy.lean(1.7, 14, .5).lean(2.8, 0, .5)
    lord.talk((a, s.D - 1.6))
    lord.front.hold(.4, 60, -130, .6).hold(s.D - 1.7, 104, -112, .6)
    mine.to(s.D - 1.1, .15, o=0)
    boy.front.hold(s.D - 1.8, 104, -128, .6).hold(s.D - .7, 40, -130, .6)
    boy.front.hand.add(later(note(), s.D - 1.1, .15))
    peak = Node(None, kids=[Node(rocks([(-170, 40), (-70, -40), (60, -60), (170, 30)], 110, 60, [ROCK[0], ROCK[1]], 3), size=1), Demon(0, 46, .3)])
    s.add(thought(560, 310, peak, t=.8, s=.9).to(a - .3, .5, o=0))
    half = Node(None, kids=[Node(crown(0, 20, 3.6), size=1.2), Node(P("M4 -110L-10 -60L12 -20L-8 30L6 60", "none", "#7d1f14", 7), size=1.2)])
    s.add(thought(560, 310, half, t=a + .4, s=.9))
    s.cam((0, 40, 20, 1.14), (s.D, 60, 40, 1.3))

    # down from the mountain
    s = f.shot(0, 4)
    s.add(*dusk)
    s.add(ridge([(-240, 330), (100, 300), (420, 360), (760, 500), (1060, 600), (1500, 640), (1860, 650)], .8, 420, 120, [ROCK[1], ROCK[0], ROCK[3], ROCK[2]], 6), plain)
    m = s.D * .42
    drum = s.add(kettle(610, 830, 1.15))
    big = s.add(Demon(420, 836, .74))
    for near in (True, False):
        big.reach(0, near, 150 if near else 210, -330)
        (big.front if near else big.back).hand.add(stick())
        for k in range(int(m / .7)):
            t = .15 + k * .7 + (0 if near else .35)
            big.reach(t, near, 160 if near else 236, -230, .16, IN).reach(t + .17, near, 150 if near else 210, -330, .18)
    for k in range(int(m / .7) * 2):
        drum.to(.31 + k * .35, .05, sy=.94).to(.37 + k * .35, .12, sy=1)
    big.to(m, .4, x=440)
    drum.to(m, .4, o=0)
    for near in (True, False):
        limb = big.front if near else big.back
        limb.hand.kids[-1].to(m, .3, o=0)
        big.reach(m, near, 40 if near else 170, -190)
    big.run(m + .3, s.D - m - .3, 1000, .8)
    for i in range(7):
        w = s.add(wild(-60 - i * 105, 812 + i % 3 * 16, i, s=.94))
        w.front.hand.add(spear(220))
        w.front.hold(0, 46, -120, .1).shake(0, s.D, 8, .6)
        w.walk(.4, s.D - .4, x=w.at["x"] + 860, pace=.42)
    s.nodes.remove(big)
    s.add(big)
    s.cam((0, -150, 20, 1.24), (m, -110, 20, 1.2), (s.D, 20, 40, 1.12))

    # Tus
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), coral, plain)
    armies(s)
    a = s.at(1)
    foe = s.add(demon_rides(1760, 846))
    foe.step(0, a, x=1010, period=.9)
    man = s.add(tus_rides(-120, 846, s=.8))
    tool = spear(230)
    man.front.hand.add(tool)
    man.front.hold(0, 80, -190, .1)
    aim(man.front, tool, 0, 20, .1)
    man.gallop(.3, a - .3, x=640)
    foe.man.reach(a - .2, False, 268, -300, .5)
    m = a + .45
    man.front.hold(m, 40, -240, .3)
    tool.to(m, .2, o=0)
    man.rider.swing("x", 5, .2, 0, m, m + .7)
    man.rider.to(m + .1, .6, OUT, y=-150, x=125, r=-14)
    foe.man.reach(m + .1, False, 262, -440, .6)
    t = m + 1
    foe.man.reach(t, False, 230, -140, .4, IN)
    man.rider.to(t, .45, IN, x=20, y=190, r=-70).to(t + .4, .1, o=0)
    man.gallop(t + .2, 2, x=-700)
    man.to(t + .1, .2, sx=-1)
    low = s.add(tus(700, 832, seated=True, s=1.12, front=(56, -40), back=(-50, -30), o=0).show(t + .42, .1))
    low.lean(t + .5, -12, .3).lean(t + 1, 8, .6)
    low.head.to(t + .9, .6, r=12)
    s.add(later(dustcloud(700, 836, 300, n=26), t + .35, .1).to(t + 1.7, .6, o=0))
    foe.rear(t + .7, -14, .4, .2)
    s.cam((0, 0, 20, 1.08), (a, -30, 20, 1.16), (s.D, -40, 40, 1.26))

    # Giv, Rohham and Bizhan
    s = f.shot(1, 2, 3)
    s.add(day, drift(170, 1, 900, 10), coral, plain)
    armies(s)
    foe = s.add(demon_rides(1130, 846))
    ring = whirl()
    foe.man.back.hand.add(ring)
    foe.man.reach(0, False, 150, -520)
    ring.at["r"] = -(foe.man.back.now("r") + foe.man.back.lower.now("r"))
    m = s.D * .56
    man = s.add(giv_rides(60, 836, s=.74))
    man.gallop(0, .9, x=400)
    man.front.hold(0, 70, -210, .1)
    club = mace()
    club.at["s"] = .7
    man.front.hand.add(club)
    aim(man.front, club, 0, 10, .1)
    foe.man.reach(.6, False, 262, -320, .25, IN)
    ring.to(.8, .05, o=0)
    x0, y0 = grip(foe)
    x1, y1 = hand(man, 0, -146)
    s.add(line((.8, x0, y0, *between(x0, y0, x1, y1)), (1.15, x0, y0, x1, y1), (1.5, x0, y0, x1, y1), (1.9, x0 + 40, y0, x1 + 90, 740), (s.D, x0 + 40, y0, x1 + 110, 740)).to(.8, .03, o=1).to(m + .2, .3, o=0))
    man.rider.add(noose(-90, o=0).to(1.15, .05, o=1))
    aim(man.front, club, 1.2, 120, .25)
    club.to(1.4, .2, o=0)
    low = giv(x1 + 110, 834, seated=True, front=(20, -66), back=(-12, -64))
    low.hold.add(noose(-104, .82))
    man.rider.to(1.2, .3, r=16)
    man.rider.to(1.5, .42, IN, r=74, x=130, y=180).to(1.9, .1, o=0)
    s.add(low)
    low.at["o"] = 0
    low.show(1.9, .1)
    low.head.to(2.2, .5, r=12)
    s.add(later(dustcloud(x1 + 110, 836, 260, n=22), 1.8, .1).to(3.2, .6, o=0))
    man.gallop(1.9, 1.6, x=-600)
    man.to(1.8, .2, sx=-1)
    one = s.add(rohham(-500, 826, s=.72))
    two = s.add(bizhan_rides(1880, 836, flip=-1, s=.74))
    one.front.hold(0, 84, -190, .1)
    two.front.hold(0, 84, -190, .1)
    one.gallop(m - .8, 1, x=790)
    two.gallop(m - .8, 1, x=1430)
    foe.man.reach(m + .1, False, 266, -250, .25, IN).reach(m + .6, True, -230, -300, .3, IN, 1)
    foe.man.reach(m + 1.3, False, 160, -200, .5).reach(m + 1.6, True, 10, -190, .5)
    down(s, one, one, Person(720, 832, "#8793a3", "#2b4fa0", "helmet", "#4a3626", s=1.04, seated=True, motif="#dfe7ee", front=(50, -40), back=(-46, -30)), m + .3, 720, away=-700)
    one.to(m + .5, .2, sx=-1)
    down(s, two, two, Person(1420, 832, "#d9762b", "#2b4fa0", "helmet", None, s=1.04, flip=-1, seated=True, motif="#f0d078", front=(50, -40), back=(-46, -30)), m + .8, 1420, away=2300)
    two.to(m + 1, .2, sx=1)
    s.cam((0, 0, 20, 1.08), (m, -20, 30, 1.12), (s.D, -120, 40, 1.1))

    # the banner of Iran, and old Gudarz
    s = f.shot(1, 3, 5)
    s.add(sky("storm"), drift(170, 1.1, 300, 14, c="#dfe3ec", c2="#59657f"), coral, plain)
    a = s.at(1)
    whole, stump, falls = (kaveh_flag(400, x=760, y=800) for _ in range(3))
    s.add(whole)
    foe = s.add(demon_rides(1900, 846))
    knife = blade(150, 1.5)
    foe.man.back.hand.add(knife)
    foe.man.reach(0, False, 200, -480)
    foe.gallop(0, 1.5, x=1080)
    foe.man.reach(1.3, False, 262, -250, .22, IN)
    s.add(flash(1.45, .5, "#fff3c4", .4))
    whole.to(1.45, .02, o=0)
    pole = Node(P("M0 0V-190", "none", INK, 9) + P("M0 0V-190L4 -200", "none", "#7a4a2a", 6), 760, 800, o=0, size=1.2).to(1.45, .02, o=1)
    s.add(pole, Node(None, 760, 600, o=0, kids=[kaveh_flag(200, x=0, y=0).to(1.6, .7, sx=.4)]).to(1.45, .02, o=1).to(1.47, .8, IN, r=-86, y=790, x=740))
    foe.man.reach(1.9, False, 200, -200, .5)
    foe.gallop(2, 2, x=2200)
    foe.to(1.8, .3, sx=1)
    old = s.add(gudarz(330, 832))
    bare = Person(330, 832, "#8a2433", "#c98f28", "none", "#f7f3ea", s=1.16, motif="#f0d078", hair="#e6e0d6", o=0, front=(60, -120))
    bare.head.art += G(clip("M-16 -236H22V-207H-16Z", face(2, -226, 1.12)), "translate(-1 196)")
    old.head.to(1.6, .4, r=-8)
    old.front.hold(a, 24, -236, .6)
    old.hide(a + .65, .1)
    s.add(bare.show(a + .6, .1))
    bare.front.hold(0, 24, -236, .1).hold(a + .8, 56, -96, .7)
    cap = Node(helmet(0, 0, 1.2), 0, 4, size=1.5)
    bare.front.hand.add(cap)
    bare.head.to(a + 1, .6, r=16)
    bare.back.hold(a + 1.4, 18, -152, .6)
    tears(bare, a + 1.2, s.D)
    bare.hold.swing("r", 2, 1, 0, a + 1.4, s.D)
    s.cam((0, -20, 0, 1.1), (a - .3, -40, 20, 1.14), (a + 1.4, -270, 60, 1.5), (s.D, -300, 80, 1.62))

    # Rostam cuts the rope
    s = f.shot(2, 0, 2)
    s.add(sky("gold"), coral, plain)
    armies(s)
    a, b = s.at(1), s.at(1, .5)
    foe = s.add(demon_rides(1190, 846))
    ring = whirl()
    foe.man.back.hand.add(ring)
    foe.man.reach(0, False, 150, -520)
    ring.at["r"] = -(foe.man.back.now("r") + foe.man.back.lower.now("r"))
    hero = s.add(rakhsh(-320, 846, rider=True, s=.92))
    hero.gallop(0, a, x=470)
    sword_ = blade(165, 1.25)
    hero.front.hand.add(sword_)
    hero.front.hold(0, 84, -130, .1)
    foe.man.reach(a, False, 262, -320, .25, IN)
    ring.to(a + .2, .05, o=0)
    x0, y0 = grip(foe)
    s.add(line((a + .2, x0, y0, *between(x0, y0, 560, 440)), (b, x0, y0, 560, 440), (s.D, x0, y0, 560, 440)).to(a + .2, .03, o=1).to(b + .16, .04, o=0))
    loop = P(cr([(-70, 0), (0, -32), (70, 0), (0, 32)], True), "none", INK, 8) + P(cr([(-70, 0), (0, -32), (70, 0), (0, 32)], True), "none", "#e6bf73", 5)
    s.add(Node(loop, x0, y0, o=0, s=.6, size=1.3).to(a + .2, .03, o=1).to(a + .23, b - a - .2, LINEAR, x=520, y=430, s=1).to(b + .2, .7, IN, y=800, x=590, r=40))
    hero.head.to(a + .3, .3, r=16).to(b + .7, .4, r=0)
    hero.rider.to(a + .3, .3, r=-10).to(b + .7, .4, r=0)
    hero.front.hold(a + .3, 60, -230, .3).hold(b + .02, 124, -150, .16, IN)
    s.add(flash(b + .16, .5, "#fff3c4", .35))
    ends = s.add(later(line((0, x0, y0, 730, 410), (b + .2, x0, y0, 730, 410), (b + .8, x0, y0, x0 - 30, 660)), b + .18, .03))
    s.cam((0, -40, 20, 1.08), (a, 0, 20, 1.12), (s.D, 0, 0, 1.24))

    # the mace on the helmet
    s = f.shot(2, 2, 3)
    s.add(sky("gold"), coral, plain)
    armies(s)
    m = s.D * .3
    foe = s.add(demon_rides(1060, 846, s=.88))
    hat = Node(helmet(0, 0, 2.2), 0, -44, size=1.3)
    foe.man.head.add(hat)
    foe.man.reach(0, False, 210, -200)
    hero = s.add(rakhsh(-100, 850, rider=True, s=.96))
    club = mace()
    hero.front.hand.add(club)
    hero.front.hold(0, 40, -240, .1)
    aim(hero.front, club, 0, -30, .1)
    hero.gallop(0, m, x=715)
    hero.front.hold(m - .1, 118, -224, .2, IN)
    aim(hero.front, club, m - .1, 62, .2)
    s.add(flash(m + .1, .8, "#fff3c4", .5))
    head_x, head_y = 1060, 846 - .88 * (206 - 44 + .74 * 450)
    for i in range(3):
        s.add(Node(C(0, 0, 60, "none", "#fff3c4", 5), head_x, head_y, o=0, s=.4, size=2).to(m + .1 + i * .3, .05, o=.9).to(m + .15 + i * .3, 1.3, OUT, s=7).to(m + .7 + i * .3, .7, o=0))
    hat.to(m + .1, .08, sy=.8).to(m + .3, .2, sy=.94)
    foe.man.to(m + .1, .3, r=-17).to(m + 1.2, .8, r=8).to(m + 2.4, .8, r=-3)
    foe.man.head.to(m + .1, .3, r=-16).to(m + 1.2, .8, r=14)
    foe.man.reach(m + .3, True, 30, -250, .5).reach(m + 2, True, 20, -190, .6)
    foe.rear(m + .15, -10, .4, .2)
    hero.front.hold(m + .8, 80, -120, .6)
    aim(hero.front, club, m + .8, 20, .6)
    for i in range(8):
        st = P("M0 -16L5 -5L16 0L5 5L0 16L-5 5L-16 0L-5 -5Z", "#f9d35c", INK, 1.2)
        q = i * math.pi / 4
        s.add(Node(st, head_x + 90 * math.cos(q), head_y - 40 + 34 * math.sin(q), o=0, size=1.3).to(m + .6 + i * .08, .2, o=1).swing("y", 8, .9, i / 8).swing("x", 14, .9, i / 8 + .25).to(s.D - 1, .6, o=0))
    s.cam((0, 0, 20, 1.1), (m, -30, 0, 1.2), (s.D, -60, 0, 1.32))

    # they wrestle
    s = f.shot(2, 3)
    s.add(*dusk, coral, plain)
    armies(s)
    a, b = s.at(1), s.at(2)
    for who, x, side in ((rakhsh, 260, 1), (None, 1370, -1)):
        h = who(x, 786, s=.66) if who else Horse(x, 786, .66, -1, "#3a3346", "#8a2433", "#15111c")
        s.add(h).hold.swing("sy", .012, 1.4)
    hero, foe = Strong(420, 836, .74, front=(60, -40), back=(20, -40)), Demon(1200, 836, .7, -1)
    s.add(foe, hero.low, hero.over)
    foe.reach(0, True, -60, -170).reach(0, False, 150, -190)
    hero.to(.2, 1.6, LINEAR, x=700)
    for n in (hero.low, hero.over):
        n.swing("y", -5, .5, 0, .2, 1.8)
    foe.run(.2, 1.6, 950, .8)
    hero.hands(a - .2, 1, 90, -330, .5).hands(b - .4, 1, 176, -60, .5)
    hero.hands(b - .4, 0, 150, -120, .5)
    hero.head.talk((a, b - .3))
    foe.reach(a, False, 150, -540, .5)
    foe.reach(b - .4, False, 250, -230, .5).reach(b - .4, True, 170, -190, .5)
    hero.to(b - .3, .5, x=722)
    foe.to(b - .3, .5, x=930)
    hero.struggle(b + .3, s.D)
    foe.hold.swing("r", 4, 1.5, .5, b + .3, s.D)
    foe.swing("x", 18, 2.4, .1, b + .3, s.D)
    s.add(later(dustcloud(826, 844, 420, "#c9a27a66", 24), b + .3, .3))
    s.cam((0, 0, 20, 1.1), (b, -10, 30, 1.24), (s.D, -14, 10, 1.42))

    # use your dagger!
    s = f.shot(3, 0, 3)
    s.add(*dusk, coral, plain)
    a, b = s.at(1), s.at(2)
    foe, hero = s.add(Demon(500, 836, .62, -1)), Strong(330, 836, .65, front=(176, -60), back=(150, -120))
    s.add(hero.low, hero.over)
    foe.reach(0, False, 250, -230).reach(0, True, 170, -190)
    hero.struggle(0, s.D)
    foe.hold.swing("r", 4, 1.5, .5, 0, s.D)
    foe.swing("x", 18, 2.4, .1, 0, s.D)
    lord = s.add(afrasiab_rides(1900, 850, flip=-1, s=.84))
    lord.gallop(0, a, x=1060, ease=OUT)
    lord.head.talk((a, b - .2))
    knife = blade(170, .85)
    lord.front.hand.add(later(knife, a - .3))
    lord.front.hold(a - .2, 60, -220, .4).shake(a + .3, b, 14, .5)
    lord.front.hold(b + .4, 80, -120, .5)
    foe.head.to(a + .4, .5, r=14)
    lad = s.add(shideh_rides(2300, 820, flip=-1, s=.72))
    lad.step(a - 1, b - a + .4, x=1370, period=.8)
    lad.head.to(b + .1, .6, r=18)
    lad.front.hold(b, 66, -120, .6)
    lad.back.hold(b, 60, -100, .6)
    s.cam((0, -60, 20, 1.12), (a, 0, 20, 1.1), (b, 40, 20, 1.14), (s.D, 300, 60, 1.46))

    # I am the one who is fighting
    s = f.shot(3, 3, 7)
    s.add(*dusk, coral, plain)
    a, b, c = s.at(1), s.at(2), s.at(3)
    foe, hero = s.add(Demon(1010, 836, .7, -1)), Strong(812, 836, .74, front=(176, -60), back=(150, -120))
    s.add(hero.low, hero.over)
    foe.reach(0, False, 250, -230).reach(0, True, 170, -190)
    foe.hold.swing("r", 3, 1.7, .5, 0, s.D)
    hero.struggle(0, s.D, 1.7)
    man = s.add(giv(-160, 832))
    man.walk(0, a - .3, x=500, pace=.34)
    tool = later(blade(165, 1.05), .3)
    man.front.hand.add(tool)
    man.front.hold(.2, 84, -170, .4)
    man.talk((.6, a - .2))
    hero.head.to(a - .2, .4, r=-10)
    hero.head.talk((a, b - .1), (c, s.D - .2))
    man.front.hold(b, 50, -80, .7)
    aim(man.front, tool, b, 172, .7)
    man.lean(c, 9, .5)
    s.cam((0, -90, 20, 1.14), (s.D, -10, 20, 1.34))

    # high above his shoulders
    s = f.shot(3, 7)
    s.add(*dusk, coral, plain)
    armies(s)
    lift, fall = .3, s.D * .66
    hero = Strong(800, 836, .8, front=(110, -40), back=(60, -40))
    bulk = thrown()
    foe = Node(bulk, 880, 690, s=.62, r=-26, size=.9)
    s.add(foe, hero.low, hero.over)
    for q in (0, 1):
        hero.hands(lift, q, (-84, 84)[q], -368, 1.1, SOFT, (1, -1)[q])
    hero.lean(lift, 0, .8)
    foe.to(lift, 1.1, x=800, y=410, r=0).swing("r", 3, .5, 0, lift + 1.1, fall)
    for n in (hero.low, hero.over):
        n.swing("x", 3, .3, 0, lift + 1, fall)
    for q in (0, 1):
        hero.hands(fall, q, (120, 150)[q], (-150, -120)[q], .4, IN, -1)
    hero.lean(fall, 16, .4)
    foe.to(fall, .55, IN, x=1110, y=752, r=8).to(fall + .56, .12, y=738).to(fall + .7, .12, y=752)
    s.add(flash(fall + .52, .5, "#fff3c4", .4), later(dustcloud(1100, 836, 620, n=44), fall + .48, .1))
    s.cam((0, -40, 20, 1.14), (fall, 0, -20, 1.2), (fall + .5, 70, 20, 1.16), (s.D, 100, 30, 1.24))

    # up and away
    s = f.shot(4, 0, 3)
    s.add(sky("dusk"), drift(170, 1, 900, 10), coral, plain)
    a, b = s.at(1), s.at(2)
    for i, x in enumerate((110, 250)):
        p = s.add(soldier(x, 800 + i * 12, i + 1, s=.96, front=(60, -160)))
        pipe = horn()
        p.head.add(Node(None, 16, -20, kids=[pipe]))
        p.front.hold(0, 78, -186, .1)
        p.head.at["r"] = -6
        pipe.swing("r", 3, .5, i * .4, 0, a)
        p.front.hold(a + 1, 40, -110, .5)
        pipe.to(a + .8, .3, o=0)
    foe = s.add(Node(bulk, 1130, 752, s=.62, r=8, size=.9))
    hero = s.add(rakhsh(760, 850, rider=True, s=.88))
    hero.to(a - .2, .3, sx=-1)
    hero.step(a, b - a + .6, x=430, period=.9)
    hero.head.to(b, .3, r=-10)
    hero.to(b + .9, .3, sx=1)
    up = b + (s.D - b) * .4
    foe.to(up, .18, r=-30, y=640).to(up + .16, .1, o=0)
    runs = s.add(Demon(1130, 836, .7, o=0).show(up + .14, .1))
    runs.reach(0, True, -190, -560, bend=1).reach(0, False, 230, -480)
    runs.run(up + .3, s.D - up - .3, 2000, .42)
    s.add(later(dustcloud(1190, 840, 420, n=26), up + .1, .2))
    for i in range(4):
        w = s.add(wild(1290 + i * 90, 806 + i % 2 * 26, i, s=.9, flip=-1))
        w.lean(up, -10, .3)
        w.front.hold(up, 40, -220, .3)
        w.turn(up + .3, 1)
        w.walk(up + .5, s.D - up - .5, x=w.at["x"] + 720, pace=.25)
    s.nodes.remove(runs)
    s.add(runs)
    s.cam((0, -110, 20, 1.14), (a, -40, 20, 1.14), (up, 90, 20, 1.14), (s.D, 130, 20, 1.12))

    # enough killing
    s = f.shot(4, 3)
    s.add(sky("dawn"), sun(330, 210, 1.1), coral, plain)
    a, b = s.at(1), s.at(2)
    s.add(flag(1130, 780, 330, "#33304a", w=130))
    lord = s.add(afrasiab_rides(1000, 806, s=.7))
    lord.gallop(0, 2.6, x=2100)
    lord.head.to(.3, .4, r=-8)
    hero = s.add(rostam(-140, 836, s=1.2, **STAND))
    hero.walk(a, b - a, x=700, pace=.42)
    hero.talk((b, s.D - .2))
    hero.front.hold(b, 60, -236, .4).hold(s.at(4), 90, -140, .5)
    hero.turn(b - .1, -1)
    crew = [giv(500, 826, s=1.06), tus(360, 812, s=1.08), soldier(230, 830, 2), soldier(110, 812, 4)]
    for i, p in enumerate(crew):
        x = p.at["x"]
        p.at["x"] = x - 620
        s.add(p).walk(a + .2 + i * .1, b - a, x=x, pace=.42)
        tool = blade(165)
        p.front.hand.add(tool)
        p.front.hold(0, 60, -150, .1)
        aim(p.front, tool, 0, 4, .1)
        t = s.at(4) - .3 + i * .2
        p.front.hold(t, 40, -70, .4)
        aim(p.front, tool, t, 170, .4)
        tool.to(t + .5, .2, o=0)
        s.add(later(Node(scenes.sword(0, 0, 0, 1), x + 62, 838 - i % 2 * 12, r=82, size=1.2), t + .6, .1))
        p.lean(t + .7, 9, .5)
    s.cam((0, 120, 20, 1.14), (a, 20, 20, 1.08), (b, -70, 30, 1.18), (s.D, -200, 50, 1.34))

    # music in every street
    s = f.shot(5, 0, 1)
    s.add(day, drift(150, 1, 300, 12), Node(more.castle(-60, 660, 420, 320, more.TE, more.OR, win=((0, 560, 74, 110, ""), (220, 560, 74, 110, ""))) + more.castle(1090, 660, 480, 360, more.BL, more.RD, win=((1150, 550, 80, 120, ""), (1420, 550, 80, 120, ""))) + "".join(P(f"M{a} 330Q{a + 160} 420 {a + 320} 330", "none", "#7a4a2a", 3) + "".join(P(f"M{a + 20 + k * 40} {344 + 40 * math.sin((k + .5) / 8 * math.pi):.0f}h26l-13 34Z", ("#c4382f", "#f0c25a", "#2f7a56", "#2b4fa0")[k % 4], INK, 1.2) for k in range(8)) for a in (380, 720)), depth=.8, size=.9), meadow(640, "#ecdcb4", "#cbb685", step=110))
    for i, (x, z, c) in enumerate(((-260, .98, "#c4382f"), (-760, .9, "#2f7a56"))):
        paint_ = more.elephant(0, 0, 1, 1, c).replace("#b7bccb", "#eec25a").replace("#a4aabc", "#dba43a") + "".join(flower(X, Y, 9, "#c4382f", "#fff6da", 6) for X, Y in ((170, -160), (196, -206), (-130, -110), (64, -40), (-120, -30), (222, -110)))
        e = s.add(Beast(paint_, x, 800 - i * 24, z * 1.15))
        e.walk(0, s.D, x=x + 1320, pace=1)
        rider_ = noble(-14, -192, i + 1, s=.86, seated=True, front=(44, -120))
        e.hold.add(rider_)
        rider_.front.shake(0, s.D, 16, .5)
    from_left = ((330, 2), (470, 0), (1240, 3), (1390, 4))
    for i, (x, n) in enumerate(from_left):
        p = s.add((lady if i % 2 else noble)(x, 838, n, s=1.02, flip=1 if x < 800 else -1))
        if i % 2:
            p.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -104, .95, r=48))
            p.front.hold(0, 24, -104, .1).shake(0, s.D, 12, .42)
            p.back.hold(0, 48, -142, .1)
        else:
            p.front.hold(.2, 40, -230, .4).shake(.6, s.D, 14, .5)
        p.swing("y", -8, .56, i * .3)
    s.add(petals(800, 260, 1500, 30))
    s.cam((0, 60, 20, 1.1), (s.D, -30, 40, 1.16))

    # the king holds Rostam in his arms
    s = f.shot(5, 1, 3)
    s.add(*bright, rug(), seat(1180, 742, "#1f6f78", s=1.16))
    a, m = s.at(1), 1.4
    old = s.add(gudarz(330, 822))
    ruler = s.add(khosrow(1120, 832, flip=-1, front=(80, -130), back=(60, -120)))
    hero = s.add(rostam(420, 836, s=1.2, front=(80, -130), back=(60, -120)))
    ruler.walk(0, m, x=842, pace=.4)
    hero.walk(0, m, x=748, pace=.4)
    old.walk(.3, m, x=520, pace=.45)
    for p in (ruler, hero):
        p.front.hold(m - .3, 92, -140, .5)
        p.back.hold(m - .3, 74, -120, .5)
        p.lean(m, 5, .5)
        p.head.shut(m + .4, a - .6)
        p.hold.swing("r", 1.2, 2.4, 0, m + .5, a - .4)
    ruler.lean(a - .5, 0, .5)
    hero.lean(a - .5, 0, .5)
    ruler.walk(a - .4, .8, x=950, pace=.4)
    hero.walk(a - .4, .8, x=640, y=826, pace=.4)
    old.walk(a - .4, .6, x=430, pace=.4)
    hero.turn(a + .3, -1)
    ruler.front.hold(a - .4, 40, -108, .6)
    ruler.back.hold(a - .4, -30, -104, .6)
    hero.front.hold(a - .4, 34, -108, .6)
    hero.back.hold(a - .4, -28, -102, .6)
    old.talk((a, a + (s.D - a) * .6))
    old.front.hold(a, 80, -170, .5).shake(a + .5, a + 2.6, 12, .5)
    tiny = Demon(-60, 74, .34)
    tiny.reach(0, True, -190, -560, bend=1).reach(0, False, 230, -480)
    tiny.run(0, 9, 60, .42)
    s.add(thought(760, 262, tiny, t=a + .3, s=.9))
    h = a + (s.D - a) * .5
    ruler.head.to(h, .4, r=-12)
    ruler.head.talk((h, s.D - .2))
    ruler.hold.swing("y", 4, .32, 0, h, s.D)
    ruler.back.hold(h, 6, -104, .4)
    ruler.front.hold(h, 34, -100, .4)
    s.cam((0, 0, 40, 1.14), (m + .6, 0, 40, 1.5), (a - .4, 0, 40, 1.5), (a + .5, 40, 10, 1.24), (s.D, -10, 20, 1.3))

    # home to Zal
    s = f.shot(5, 3)
    s.add(sky("gold"), sun(420, 210, 1.1), drift(170, 1, 700, 10), far_hills([ROCK[4], ROCK[0], ROCK[3]], 430, .35, 25), Node(more.castle(1090, 690, 460, 360, "#2f7a56", "#d9762b", win=((1150, 560, 80, 120, ""), (1410, 560, 80, 120, ""))), depth=.85, size=.9), meadow(640), trees(("cypress", 120, 740, 340), ("blossom", 960, 720, 300)))
    m = s.D * .52
    old = s.add(zal(1500, 832, s=1.12, flip=-1))
    old.walk(m - 1.2, 1.8, x=1010, pace=.5)
    old.front.hold(m - .4, 90, -170, .6)
    old.back.hold(m - .4, 66, -140, .6)
    hero = s.add(rakhsh(-260, 850, rider=True, s=.9))
    hero.step(0, m - .4, x=420, period=.9)
    hero.front.hold(m - 1.6, 60, -230, .5)
    hero.rider.to(m, .4, o=0)
    foot_ = s.add(rostam(520, 836, s=1.2, o=0, **STAND).show(m, .35))
    foot_.walk(m + .4, 1.4, x=890, pace=.42)
    foot_.front.hold(m + 1, 92, -140, .6)
    foot_.back.hold(m + 1, 74, -120, .6)
    old.to(m + .7, .9, x=982)
    old.front.hold(m + 1.5, 92, -140, .5)
    for p in (foot_, old):
        p.lean(m + 1.8, 5, .5)
        p.head.shut(m + 2)
    s.cam((0, -60, 20, 1.1), (m, 40, 30, 1.16), (s.D, 110, 60, 1.44))
    return f
