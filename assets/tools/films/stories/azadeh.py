"""Azadeh, who felt pity for a gazelle."""
import re

import episodes
from arezu import play
from bahram_crown import TAN, monzer, palm, priest, prince, yazdegerd
from cast import *
from shapur_birth import stick
from sets import *
from stage import Film

RED, BLUE, PLUM, YELLOW, WHITE = "#c4382f", "#2b4fa0", "#a8396b", "#f0c25a", "#fbf0dc"
HILLS = [ROCK[3], ROCK[1], ROCK[0]]


def child(x, y, **k):
    """Bahram as a boy."""
    return Person(x, y, RED, BLUE, "diadem", None, **{"s": .74, **k})


def azadeh(x, y, harp=False, **k):
    if harp:
        k = {"seated": True, "front": (92, -66), "back": (60, -54), **k}
    p = Person(x, y, PLUM, YELLOW, "veil", female=True, **{"hatc": WHITE, "motif": WHITE, "step": 14, "s": 1.12, "front": (24, -108), "back": (-20, -104), **k})
    if harp:
        p.hold.kids.insert(3, Node(more.harp(0, 0, .93), 82, -62, size=1.5))
    return p


class Camel(Node):
    """The camel of the painting; it can walk. .bahram and .azadeh ride on it (Horse riders: .front, .back, .head)."""

    def __init__(self, x, y, s=.9, flip=1, both=True, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        c, d, size = "#d3a467", "#9a6a3a", max(.9, 1.1 * s)
        self.hold = Node(None, 0, -250)
        self.legs = []

        def leg(X, Y, w, colour, hind):
            up = Node(P(rib([(0, -14), (6 if hind else 0, 44), (0, 100)], [w, w * .62, w * .42]), colour, INK, 1.5), X, Y, r=8 if hind else -6, size=size)
            low = Node(P(rib([(0, -5), (0, 44), (0, 92)], [w * .42, 10, 9]), colour, INK, 1.5) + P("M-13 86H12L24 102H-14Z", d, INK, 1.3), 0, 98, r=-10 if hind else 5, size=size)
            self.legs.append((up, low, hind))
            return up.add(low)
        body = P(rib([(-172, -20), (-204, 20), (-200, 80)], [6, 5, 4]), c, INK, 1.4) + P(rib([(-200, 70), (-206, 96), (-196, 116)], [7, 9, 0]), d, INK, 1)
        body += P(cr([(-182, -20), (-140, -66), (-70, -84), (0, -116), (70, -84), (130, -60), (160, -6), (130, 60), (30, 76), (-70, 64), (-150, 60)], True), c, INK, 1.7)
        neck = union([rib([(-30, -14), (46, 42), (100, 10), (122, -70), (150, -104)], [48, 34, 24, 19, 18]), cr([(128, -128), (150, -140), (180, -128), (222, -102), (224, -84), (196, -78), (156, -84), (134, -98)], True), cr([(134, -130), (126, -152), (146, -138)], True)], c, 1.7)
        neck += "".join(P(rib([(a, e), (a + 4, e + 20), (a - 6, e + 36)], [7, 7, 0], 8), d, INK, .9) for a, e in ((0, 42), (22, 54), (46, 66), (68, 56), (88, 38)))
        neck += C(172, -114, 5.4, "#fff", INK, 1) + C(174, -114, 3, "#111") + P("M162 -122Q172 -128 184 -120", "none", INK, 2.4) + C(216, -96, 2.4, INK) + P("M196 -86Q210 -84 222 -90", "none", INK, 1.6)
        neck += P("M190 -128Q182 -104 190 -78M136 -104Q162 -98 188 -104", "none", RED, 4) + "".join(P(f"M{a} {e}l-5 16l10 0Z", RED, INK, .9) for a, e in ((112, -20), (122, -50), (96, 8)))
        self.neck = Node(neck, 150, 0, size=size).swing("r", 1.6, 2.3)
        cover = cloth("M-150 -70C-110 -100 -50 -104 0 -122C50 -104 90 -90 124 -66C128 -20 122 24 108 58C40 76 -70 74 -136 54C-150 10 -154 -30 -150 -70Z", RED, GOLD, 22) + P("M-142 -60C-100 -88 -50 -92 0 -110C50 -92 86 -78 116 -58C120 -20 114 18 102 48C40 64 -66 62 -128 44C-140 6 -146 -26 -142 -60Z", "none", GOLD, 3)
        far = mix(c, "#7a4a2a", .22)
        self.hold.add(leg(112, 50, 32, far, False), leg(-116, 46, 36, far, True), leg(92, 52, 34, c, False), leg(-140, 46, 38, c, True), self.neck, Node(body, size=size), Node(cover, size=size))
        self.azadeh = None
        if both:
            self.azadeh = Horse(0, 0, s, robe=PLUM, trousers=YELLOW, hat="veil", female=True, hatc=WHITE, motif=WHITE, front=(86, -128), back=(64, -120)).rider
            self.azadeh.kids.insert(3, Node(more.harp(0, 0, .86), 74, -46, size=1.3))
            self.hold.add(Node(None, -104, -48, s=.94, kids=[self.azadeh]))
        self.bahram = Horse(0, 0, s, robe=RED, trousers=BLUE, hat="diadem", beard="#241914", front=(92, -120), back=(40, -110)).rider
        self.hold.add(Node(None, 62, -54, s=.98, kids=[self.bahram]))
        for rider in (self.azadeh, self.bahram):
            if rider:
                rider.hold, rider.back, rider.head, rider.front = rider, rider.kids[0], rider.kids[2], rider.kids[-1]
        irons = "".join(P(f"M{x - 14} 74Q{x} 40 {x + 14} 74L{x + 18} 84H{x - 18}Z", "none", q, w) for x, col in ((-40, "#dfe7ee"), (132, GOLD)) for q, w in ((INK, 7), (col, 4)))
        self.hold.add(Node(irons, size=size))
        self.add(self.hold)

    def walk(self, t, dur, x=None, period=1.3, **k):
        self.to(t, dur, LINEAR, **({"x": x} if x is not None else {}), **k)
        for i, (up, low, hind) in enumerate(self.legs):
            p = (.25 if hind else 0) + (.5 if i >= 2 else 0)
            up.swing("r", 15, period, p, t, t + dur)
            low.swing("r", 11, period, p + .3, t, t + dur)
        self.hold.swing("y", 5, period / 2, .1, t, t + dur).swing("r", 1.3, period, .3, t, t + dur)
        return self

    def take_bow(self, t, shoot=None):
        """Bahram lifts his bow; it is drawn until he shoots."""
        arm = self.bahram.front
        arm.hold(t, 118, -128, .6)
        turn = -(arm.now("r") + arm.lower.now("r")) + 5
        full, slack = bow(0, 4, turn, 1), extra(scenes.bow(0, 0, 1, 0, 24).replace(P("M54 -5L76 0L54 5Z", "#dfe7ee", INK, 1), ""), 0, 4, 1, r=turn)
        full.at["o"] = slack.at["o"] = 0
        full.to(t + .1, .2, o=1)
        self.bahram.back.hold(t + .2, 34, -122, .5)
        if shoot:
            full.to(shoot, .04, o=0)
            slack.to(shoot, .04, o=1)
            self.bahram.back.hold(shoot, 6, -126, .15)
        arm.hand.add(full, slack)
        return self


class Gazelle(Node):
    """A gazelle; its feet stand at y. scratch() lifts a hind foot to the ear."""

    def __init__(self, x, y, horns=True, s=1, flip=1, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        c, dark, w, size = "#d99a5a", mix("#d99a5a", "#7a4a2a", .2), "#fff6e6", 1.3 * max(1, s)
        self.hold = Node(None)
        self.legs = []

        def leg(X, colour, hind):
            up = Node(P(rib([(0, -8), (-2 if hind else 0, 14), (0, 32)], [17 if hind else 12, 9, 6]), colour, INK, 1.2), X, -60, size=size)
            low = Node(P(rib([(0, -2), (0, 14), (0, 28)], [6, 4, 4]), colour, INK, 1.1) + P("M-3 24H4L7 31H-4Z", "#3b2016", INK, .8), 0, 31, size=size)
            self.legs.append((up, low, hind))
            return up.add(low)
        body = P(cr([(-64, -70), (-48, -88), (0, -84), (44, -90), (56, -68), (36, -50), (-10, -50), (-52, -50)], True), c, INK, 1.4) + P(cr([(-44, -54), (0, -56), (38, -56), (20, -47), (-20, -46)], True), w, INK, .8) + P(cr([(-62, -74), (-78, -86), (-72, -66)], True), w, INK, 1)
        h = union([rib([(-6, 4), (14, -28), (20, -56)], [20, 10, 8]), cr([(8, -62), (22, -72), (42, -58), (56, -44), (48, -38), (24, -44)], True), cr([(12, -64), (-8, -76), (6, -56)], True)], c, 1.4) + C(30, -56, 3.4, "#111")
        if horns:
            h += "".join(P(rib(q, [4, 4, 3, 0]), "#2a2233", INK, 1) for q in ([(20, -68), (8, -98), (-12, -116), (-8, -136)], [(26, -68), (20, -100), (4, -120), (10, -140)]))
        self.neck = Node(h, 46, -74, size=size)
        self.hold.add(leg(34, dark, False), leg(-42, dark, True), leg(42, c, False), self.neck, Node(body, size=size), leg(-50, c, True))
        self.add(self.hold)

    def run(self, t, dur, x, y=None, period=.5):
        self.to(t, dur, LINEAR, x=x, **({"y": y} if y is not None else {}))
        for i, (up, low, hind) in enumerate(self.legs):
            p = (0 if hind else .45) + (.08 if i > 1 else 0)
            up.swing("r", 42, period, p, t, t + dur)
            low.swing("r", 28, period, p + .25, t, t + dur)
        self.hold.swing("y", -16, period, .1, t, t + dur).swing("r", 5, period, .3, t, t + dur)
        return self

    def step(self, t, dur, x):
        self.to(t, dur, LINEAR, x=x)
        for i, (up, low, hind) in enumerate(self.legs):
            up.swing("r", 16, .9, (.25 if hind else 0) + (.5 if i > 1 else 0), t, t + dur)
        return self

    def scratch(self, t, until):
        up, low, _ = self.legs[-1]
        self.neck.to(t, .4, r=-46)
        up.to(t + .1, .4, r=-128).swing("r", 9, .3, 0, t + .5, until)
        low.to(t + .1, .4, r=-20)
        return self


def ostrich(s=1, flip=1, x=0, y=0):
    o = "".join(P(rib([(X, -78), (X + 10, -40), (X, -4)], [9, 6, 5]) + f"M{X - 2} -5h16l4 7h-20Z", "#e39f8f", INK, 1.2) for X in (-14, 12))
    o += P(rib([(30, -106), (54, -140), (50, -186)], [16, 9, 7]), "#e39f8f", INK, 1.3) + P(cr([(40, -196), (54, -206), (68, -196), (86, -190), (66, -182), (46, -182)], True), "#e39f8f", INK, 1.3) + C(58, -196, 2.6, "#111")
    o += P(cr([(-60, -110), (-30, -136), (20, -134), (42, -108), (20, -78), (-30, -76)], True), "#2b2630", INK, 1.5) + "".join(P(cr([(-50, -112 + i * 8), (-84, -126 + i * 14), (-78, -104 + i * 12)], True), WHITE, INK, 1.2) for i in range(3))
    return G(o, f"translate({x} {y}) scale({s * flip} {s})")


def inked(art):
    """A coloured drawing as the painters of Yemen made it: black ink on silk."""
    def dark(c):
        return re.match("#[0-9a-f]{6}$", c) and sum(int(c[i:i + 2], 16) for i in (1, 3, 5)) < 170 or c == "#111"
    return re.sub('(fill|stroke)="([^"]+)"', lambda m: m[0] if m[2] == "none" else f'{m[1]}="{"#1d1826" if m[1] == "stroke" or dark(m[2]) else "#fbf3dc"}"', art)


def silk(x, y, s=1, start=None, step=1.3):
    """The picture on silk; from start on, its figures come one after another."""
    a = Node(None, x, y, s=s)
    frame = P(cr([(-404, -222), (-200, -228), (200, -218), (404, -224), (398, 0), (406, 216), (200, 224), (-200, 214), (-404, 222), (-398, 0)], True), "#fbf3dc", INK, 2) + rect(-384, -206, 768, 410, "none", GOLD, 4) + rect(-374, -196, 748, 390, "none", RED, 1.6) + rect(-424, -240, 848, 18, "#7a4a2a", INK, 1.6) + C(-428, -231, 12, GOLD, INK, 1.4) + C(428, -231, 12, GOLD, INK, 1.4)
    a.add(Node(frame, size=1.1 * s))
    head = looks(-200, "diadem", "#241914", False, "#f6d9bd", RED, 1.22)
    body = scenes.rider(RED, BLUE) + scenes.arm(-30, -172, 22, -178, RED, 17) + P(rib([(2, -196), (3, -216)], [10, 9], 4), "#f6d9bd", INK, 1.1) + head + scenes.arm(32, -172, 108, -190, RED, 17) + scenes.bow(116, -192, 1, .1, 80, 80)
    ground = P("M-360 176Q-180 164 0 176T360 172", "none", INK, 2) + "".join(P(f"M{X} 178q-4 -16 -10 -20M{X} 178q0 -18 2 -24M{X} 178q5 -14 12 -18", "none", INK, 1.6) for X in (-340, -130, 20, 190, 346))
    parts = [ground + G(episodes.camel() + G(cloth("M-150 -70C-110 -100 -50 -104 0 -122C50 -104 90 -90 124 -66C128 -20 122 24 108 58C40 76 -70 74 -136 54C-150 10 -154 -30 -150 -70Z", RED, GOLD, 22)) + G(body, "translate(20 -56) scale(.98)"), "translate(-180 26) scale(.6)"), more.lion(110, 172, .6, -1), G(episodes.gazelle(), "translate(104 -14) scale(.8)"), ostrich(.8, -1, 300, 176) + ostrich(.66, -1, 250, 12) + ostrich(.62, -1, 318, -44)]
    for i, art in enumerate(parts):
        n = Node(inked(art), size=1.4 * s)
        a.add(n if start is None else n.to(0, .01, o=0).to(start + i * step, .8, o=1))
    return a


def plain(kind=None):
    """The hunting ground of the painting."""
    air = sky(kind) if kind else Node(rect(L, T, WIDE, HIGH, lg("#2f8a96", "#a9d9d0", "#fbf0cf")), depth=.15, size=.3)
    return [air, drift(170, 1, 300, 10), far_hills(HILLS, 430, .35, 51), meadow(660, "#f0dcae", "#d9c08a", step=76), trees(("cypress", 60, 750, 330), ("cypress", 1530, 750, 330))]


def fallen_harp(x, y, s=1.05):
    """Her harp in the grass."""
    grass = "".join(P(rib([(X, 26), (X + d * .4, 8), (X + d, -14 - i % 3 * 7)], [4, 5, 0], 8), "#7fae5a" if i % 2 else "#5f9a5a", "#2f6239", .9) for i, (X, d) in enumerate((q, (-1) ** k * 7) for k, q in enumerate(range(-96, 104, 13))))
    a = Node(None, x, y, s=s)
    a.harp = Node(more.harp(0, 0), 0, -26, r=-74, size=2)
    return a.add(a.harp, Node(grass, size=1.8), Node(tuft(-112, 24, 1.1) + tuft(108, 22, 1.2), size=1.8))


def film():
    f = Film("azadeh", "#1f5a6a")
    yemen = lambda: [sky("day"), sun(300, 170), drift(170, 1, 700, 10), meadow(520, "#f6deb0", "#e6c08a", flowers=False, depth=.6, wavy=36), Node(palm(1330, 720, 400, 40) + palm(1470, 740, 330, -20) + palm(60, 730, 420, 24), depth=.85, size=.9), meadow(680, *SAND, step=120)]

    # a hard father, and priests who are afraid
    s = f.shot(0, 0, 2)
    s.add(*hall(560, a="#5a3a5a", b="#8a2433", bg="#e3d0b0"), rug(800, 640, 1040, 200, "#3b2a4a", "#7c1f2c"), seat(1060, 742, "#3b2a4a", s=1.22))
    a = s.at(1)
    father = s.add(yazdegerd(1060, 696, s=1.18, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    father.front.hold(.4, 104, -160, .4).shake(.9, a - .5, 12, .4).hold(a + 1.2, 96, -110, .6)
    father.talk((.4, a - .5))
    nurse = s.add(lady(1700, 836, 3, s=1.1, flip=-1, front=(50, -120), back=(40, -96)))
    nurse.front.hand.add(extra(more.baby(0, 0), 4, 6, .62, size=1.3))
    nurse.walk(a - 1.4, 1.8, x=1270, pace=.45)
    nurse.hold.swing("r", 1.6, 2.2, 0, a + .6, s.D)
    men = [s.add(priest(x, 822 + i % 2 * 12, flip=q)) for i, (x, q) in enumerate(((330, 1), (510, -1), (690, 1)))]
    men[0].talk((a + .5, a + 2.6))
    men[1].talk((a + 2.8, a + 5))
    for i, p in enumerate(men):
        p.head.to(a + 1 + i * .3, .5, r=9)
        p.front.hold(a + .6 + i * .5, (60, 60, 20)[i], -140, .5).hold(a + 3.4 + i * .3, 20, -144, .6)
    men[2].turn(a + 2.4, -1)
    s.cam((0, 100, 60, 1.24), (a, 20, 60, 1.18), (s.D, 10, 70, 1.18))

    # far away to Yemen
    s = f.shot(0, 2, 3)
    s.add(sky("gold"), sun(1240, 190), drift(170, 1, 300, 10), meadow(500, "#f6deb0", "#e6c08a", flowers=False, depth=.5, wavy=50), Node(palm(1290, 720, 420, 30) + palm(1440, 740, 340, -24), depth=.85, size=.9), meadow(660, *SAND, step=120))
    ride = s.add(Horse(-100, 846, .8, col="#e9e2d6", cloth="#2f7a56", mane="#b9ada0", robe="#f3efe2", trousers="#2f7a56", hat="turban", beard="#8d8478", skin=TAN, motif="#c98f28", front=(76, -130), back=(56, -110)))
    ride.front.hand.add(extra(more.baby(0, 0), -6, -2, .7, size=1.4, r=60))
    ride.step(0, s.D, x=880, period=.95)
    for i in range(2):
        s.add(knight(-360 - i * 230, 824, i, hat="turban", skin=TAN, beard="#241914")).step(0, s.D, x=600 - i * 240, period=.95)
    s.cam((0, -120, 50, 1.16), (s.D, 60, 80, 1.3))

    # four nurses, and a boy who wants teachers
    s = f.shot(0, 3)
    s.add(*yemen(), rug(760, 720, 1150, 110, "#1f6f78", "#c4382f"))
    a = s.at(1)
    four = [s.add(lady(x, 786 + i % 2 * 26, i + 1, s=1, flip=1 if x < 700 else -1, **({"skin": TAN} if i % 2 else {}))) for i, x in enumerate((330, 470, 920, 1060))]
    boy = s.add(child(690, 832, s=.6))
    for i, p in enumerate(four):
        p.front.hold(.2 + i * .3, 80, -120, .5).hold(a, 28, -108, .5)
        p.lean(.3 + i * .3, 10, .5).lean(a, 0, .5)
        p.walk(a + .1 + i * .1, 1.6, x=(60, 190, 1330, 1460)[i], pace=.5)
    boy.walk(.6, 1.4, x=740, pace=.3)
    boy.to(a - .3, .6, s=.74)
    old = s.add(monzer(1650, 830, flip=-1))
    old.walk(a - 1.2, 2, x=1010)
    boy.turn(a, 1)
    boy.talk((a + .4, s.D - .4))
    boy.front.hold(a + .5, 76, -180, .4).shake(a + 1, a + 3.4, 12, .5).hold(a + 4.2, 20, -200, .5)
    boy.head.to(a + .5, .4, r=-8)
    old.lean(a + 1, 9, .5)
    old.back.hold(a + 4, -60, -170, .5)
    old.front.hold(a + 4, 64, -170, .5)
    s.cam((0, -60, 60, 1.18), (a, 60, 80, 1.28), (s.D, 70, 110, 1.44))

    # writing, falcons, polo and the bow
    s = f.shot(1, 0, 1)
    s.add(*yemen()[:-1], meadow(680, "#d6dfa8", "#a9bf7c", step=90))
    aim = rect(-6, 0, 12, 130, "#7a4a2a", INK, 1.5) + "".join(C(0, -30, q, c, INK, 1.5) for q, c in ((54, "#f7f3ea"), (38, RED), (21, "#f7f3ea"), (9, RED)))
    s.add(Node(aim, 1480, 700, size=1.2), rug(330, 760, 420, 90, "#7c1f2c", "#1a3277"))
    first = s.add(Person(210, 826, "#7a559c", None, "turban", "#f7f3ea", s=1.06, seated=True, front=(70, -90)))
    page = Node(more.scroll(0, 0, .62), 330, 770, r=6, size=1.4)
    s.add(page)
    second = s.add(Person(800, 806, "#8a5a3c", "#2f7a56", "turban", "#241914", s=1.08, skin=TAN, front=(74, -150)))
    perch = second.front
    perch.hand.add(extra(episodes.sh_falcon(0, -18), 0, 8, .8, r=-(perch.at["r"] + perch.lower.at["r"]), size=1.5))
    third = s.add(Person(1130, 800, "#1f6f78", "#c98f28", "turban", "#8d8478", s=1.08))
    third.back.hand.add(stick())
    sit = s.add(child(430, 832, seated=True, flip=-1, front=(76, -60), s=.8))
    sit.front.shake(.2, 1.7, 10, .3)
    boy = s.add(child(430, 832, o=0))
    sit.hide(1.8, .15)
    boy.show(1.8, .15)
    boy.walk(1.9, .9, x=950, pace=.28)
    boy.turn(2.8, -1)
    boy.front.hold(2.8, 80, -170, .4)
    second.lean(2.8, 8, .4)
    boy.turn(4, 1)
    boy.walk(4, .7, x=1240, pace=.28)
    arm = boy.front.hold(4.4, 98, -150, .3)
    boy.back.hold(4.4, 36, -152, .3)
    draw = bow(0, 0, -(arm.now("r") + arm.lower.now("r")), .8)
    draw.at["o"] = 0
    arm.hand.add(draw.to(4.5, .15, o=1).to(5.5, .05, o=0))
    s.add(arrow(5.5, 1330, 718, 1470, 676, .16, s=.8))
    third.front.hold(4.6, 80, -170, .4)
    boy.front.hold(5.8, 50, -220, .4)
    s.cam((0, -300, 90, 1.34), (1.8, -260, 90, 1.34), (3, 60, 90, 1.34), (4, 80, 90, 1.34), (s.D, 300, 90, 1.34))

    # a hundred horses
    s = f.shot(1, 1)
    s.add(sky("dawn"), sun(300, 180), drift(170, 1, 700, 10), far_hills([ROCK[3], ROCK[1]], 450, .35, 52), meadow(620, *SAND, step=110))
    a = s.at(1)
    kinds = ("#5c6a80", "#e9e2d6", "#2b2630", "#c9a06f", "#a69a8d", "#8a5a3c")
    for i in range(9):
        c = kinds[i % 6]
        s.add(Horse(-900 + i * 150, 716 + i % 2 * 14, .44, col=c, cloth=COATS[i % 4][3], mane=mix(c, "#000000", .45))).step(0, 3.4, x=250 + i * 140, period=.8)
    old = s.add(monzer(1330, 830, flip=-1))
    old.front.hold(1, 90, -150, .6)
    old.talk((1, 3))
    young = s.add(prince(1130, 830, flip=-1))
    young.front.hold(2, 70, -180, .5)
    rider_ = dict(robe=RED, trousers=BLUE, hat="diadem", beard="#241914")
    young.hide(a - .9, .3)
    tired = s.add(Horse(-160, 850, .72, col="#5c6a80", cloth="#2f7a56", mane="#2b3344", **rider_))
    tired.step(a - 1, 2.6, x=560, period=1.2, ease=OUT)
    tired.hold.to(a + 1, .8, r=7, y=-194)
    tired.hold.swing("y", 3, .5, 0, a + 1.4, a + 2.6)
    tired.head.to(a + 1.2, .4, r=12)
    s.wash("#f3dcb8", (0, 0), (a + 2.3, 0), (a + 2.6, .8), (a + 2.9, 0), (s.D, 0))
    tired.hide(a + 2.5, .15)
    fast = [Horse(-900, 806, .72, col="#5a2f22", cloth="#1f6f78", mane="#1b1420"), Horse(-700, 850, .76, col="#b5602f", cloth=BLUE, mane="#5a2416", **rider_)]
    s.add(*fast)
    for h, x in zip(fast, (860, 1230)):
        h.gallop(a + 2.4, s.D - a - 2.4, x=x, period=.42)
    s.add(dustcloud(-900, 846, 500).to(a + 2.4, s.D - a - 2.4, LINEAR, x=900))
    fast[1].front.hold(a + 3.4, 60, -250, .4)
    s.cam((0, 60, 40, 1.12), (a, -40, 60, 1.18), (s.D, 60, 70, 1.2))

    # people were bought and sold
    s = f.shot(2, 0, 1.6)
    s.add(sky("dusk"), Node(more.castle(-160, 690, 760, 360, "#d9762b", "#1f6f78", win=((40, 560, 80, 120, ""), (400, 560, 80, 120, ""))) + more.house(1000, 680, 300, 230) + more.house(1360, 690, 300, 240), depth=.85, size=.95), meadow(650, "#e6cfa0", "#c4a474", flowers=False), rug(520, 726, 560, 90, "#8a5a3c", "#5a3620"))
    girls = [azadeh(600, 826), Person(440, 818, "#1f6f78", None, "veil", female=True, s=1.08, hatc="#f3a9c0", motif=WHITE, step=14, front=(20, -108), back=(-20, -104))]
    s.add(girls[1], girls[0])
    for p in girls:
        p.head.to(.2, .5, r=13)
    seller = s.add(Person(790, 826, "#5b6b3a", "#c98f28", "turban", "#241914", s=1.1, skin=TAN, hatc="#7a559c"))
    old = s.add(monzer(1640, 830, flip=-1))
    young = s.add(prince(1800, 836, flip=-1))
    old.walk(0, 2, x=1000)
    young.walk(0, 2.2, x=1190)
    purse = lambda: Node(P(cr([(-20, 6), (-24, -14), (-8, -30), (8, -30), (24, -14), (20, 6)], True), "#7a3b22", INK, 1.6) + P("M-9 -28h18", "none", GOLD, 5) + C(0, -10, 6, GOLD, INK, 1), 0, 20, size=1.6)
    seller.front.hold(1.6, 70, -130, .5).hold(2.6, 88, -118, .5).hold(4.3, 34, -108, .5)
    seller.talk((.4, 2))
    old.front.hold(2.6, 88, -118, .5).hold(4.3, 40, -108, .5)
    old.front.hand.add(purse().to(3.8, .1, o=0))
    seller.front.hand.add(purse().to(0, .01, o=0).to(3.8, .1, o=1))
    girls[0].head.to(4.4, .7, r=0)
    s.cam((0, -140, 70, 1.24), (s.D, 0, 90, 1.34))

    # she plays the harp
    s = f.shot(2, 1.6, 3)
    s.add(sky("night"), twinkle(36), moonlight(1200, 180), meadow(560, "#a9bccf", "#7f97b0", flowers=False, depth=.6), Node(palm(200, 740, 420, 30) + palm(1430, 740, 380, -30) + palm(1290, 720, 300, 20), depth=.85, size=.9), meadow(670, "#8ba58c", "#5f7f70", step=90), rug(800, 730, 960, 100, "#7c1f2c", "#1a3277"), candle(1040, 770, 1))
    girl = s.add(azadeh(560, 836, True, s=1.2))
    play(girl, 0, s.D)
    young = s.add(prince(1160, 836, s=1.18, seated=True, flip=-1, front=(20, -112), back=(-50, -66)))
    young.head.swing("r", 4, 2.4)
    young.lean(.6, 8, 1)
    young.front.hold(2, 14, -96, .6)
    s.cam((0, -60, 90, 1.34), (s.D, 0, 110, 1.46))

    # together on the camel
    s = f.shot(2, 3)
    s.add(*plain())
    ride = s.add(Camel(-260, 836, .92))
    ride.walk(0, s.D, x=960)
    play(ride.azadeh, 1.4, s.D)
    ride.bahram.head.talk((1, 3.4), (6, 7.6))
    ride.bahram.front.hold(1, 70, -220, .6).hold(3.6, 92, -60, .6)
    ride.azadeh.head.swing("r", 3, 2.2)
    s.cam((0, -140, 40, 1.12), (s.D, 90, 90, 1.34))

    # four gazelles
    s = f.shot(3, 0, 4)
    s.add(*plain())
    b, c = s.at(1), s.at(3)
    herd = [s.add(Gazelle(x + 900, y, h, z, -1)) for x, y, h, z in ((1010, 716, True, .78), (1190, 726, False, .74), (1130, 826, True, 1.05), (1350, 822, False, 1))]
    for i, g in enumerate(herd):
        g.run(.1 + i * .1, b - .4, x=g.at["x"] - 900)
        g.neck.to(b + 1 + i * .7, .4, r=24).to(b + 2.6 + i * .7, .4, r=0)
    ride = s.add(Camel(260, 836, .92))
    ride.walk(0, 1.2, x=400)
    man, girl = ride.bahram, ride.azadeh
    man.head.talk((b, c - .2))
    man.front.hold(b, 108, -140, .5).hold(b + 1.6, 100, -100, .5)
    man.head.swing("y", -3, .4, 0, b + 2.4, c - .2)
    girl.head.talk((c, s.D - .2))
    girl.back.hold(c, 30, -150, .5)
    girl.head.to(c, .5, r=-5)
    man.head.to(c, .25, sx=-1)
    s.cam((0, 40, 50, 1.14), (b, 0, 60, 1.18), (s.D, -30, 65, 1.24))

    # what she says, and his bow
    s = f.shot(3, 4)
    s.add(*plain())
    z = s.at(1)
    herd = [s.add(Gazelle(x, y, h, q, -1)) for x, y, h, q in ((1090, 716, True, .78), (1270, 726, False, .74), (1210, 826, True, 1.05), (1420, 822, False, 1))]
    ride = s.add(Camel(400, 836, .92))
    man, girl = ride.bahram, ride.azadeh
    man.head.at["sx"] = -1
    girl.head.talk((.2, z - .8))
    girl.back.hold(.4, 40, -160, .5).hold(z - .6, 64, -60, .5)
    small = Gazelle(20, 88, True, 1.15)
    clay = Node(C(0, 0, 9, "#b5653a", INK, 1.6), -190, -10, o=0, size=1.6)
    dream = s.add(thought(1010, 325, small, clay, t=.8, s=.95))
    clay.to(2.8, .1, o=1).to(2.9, .7, LINEAR, x=58, y=-74).to(3.6, .9, IN, x=20, y=80).to(4.5, .2, o=0)
    small.neck.to(3.6, .12, r=-9).to(3.8, .2, r=0)
    small.scratch(4.4, z - 1)
    dream.to(z - 1, .7, o=0)
    man.head.to(z - 1, .25, sx=1)
    ride.take_bow(z - .9, z + 1.1)
    # the arrow leaves the picture, and so do the gazelles
    s.add(arrow(z + 1.1, 660, 470, 2000, 520, .5, stay=False))
    for i, g in enumerate(herd):
        g.to(z + .5 + i * .08, .15, sx=1)
        g.run(z + .7 + i * .08, 1.8, x=g.at["x"] + 1150, period=.4)
    s.add(dustcloud(1400, 836, 700, o=0).to(z + .8, .2, o=1).to(z + 2.2, .5, o=0))
    s.cam((0, -120, 60, 1.28), (2, 30, 60, 1.18), (z - .6, 30, 60, 1.18), (s.D, 0, 50, 1.14))

    # her heart burns, and he is angry
    s = f.shot(4, 0, 5)
    s.add(*plain("dusk"))
    a = s.at(1)
    ride = s.add(Camel(800, 836, 1.02))
    man, girl = ride.bahram, ride.azadeh
    girl.head.to(.3, .6, r=14)
    girl.back.hold(.5, 14, -160, .7)
    girl.front.hold(.8, 26, -154, .7)
    s.add(Node(None, 700, 560, glow=[150, "#e2552c44"]).swing("s", .12, 1.2).to(a, .6, o=0))
    man.head.to(a - .3, .25, sx=-1)
    man.head.talk((a + .3, s.D - .4))
    man.front.hold(a, 92, -196, .4).shake(a + .6, s.D - .8, 14, .4)
    girl.head.to(a + .8, .5, r=-4)
    girl.front.hold(a + 1, 80, -70, .6)
    s.wash("#5a1a24", (0, 0), (a, 0), (s.D, .3))
    s.cam((0, -70, -90, 1.4), (a, -10, -90, 1.4), (s.D, 10, -100, 1.6))

    # the camel goes on; the harp lies in the grass
    s = f.shot(4, 5)
    s.add(*plain("dusk"))
    a = s.at(1)
    ride = s.add(Camel(880, 790, .72, both=False))
    ride.walk(0, s.D, x=2050, period=1.1)
    harp_ = s.add(fallen_harp(560, 800))
    harp_.harp.swing("r", 3, .5, 0, 0, 1.2)
    s.add(petals(700, 300, 1500, 14))
    deer = s.add(Gazelle(-140, 812, False, 1.15))
    deer.step(a - .6, 2.8, x=318)
    deer.neck.to(a + 2.3, .9, r=62)
    s.wash("#1a1040", (0, .05), (a, .12), (s.D, .4))
    s.cam((0, 120, 60, 1.2), (a, -40, 80, 1.24), (s.D, -260, 120, 1.7))

    # his arrows are praised
    s = f.shot(5, 0, 1)
    s.add(*yemen())
    folk = [s.add(Person(x, 760 + i % 2 * 20, c, None, "turban", b, s=.94, skin=TAN, hatc=h, flip=1 if x < 700 else -1)) for i, (x, c, h, b) in enumerate(((200, "#2f7a56", RED, "#241914"), (340, "#7a559c", "#c98f28", None), (480, "#d9762b", BLUE, "#8d8478"), (1090, BLUE, "#d9762b", "#241914"), (1240, "#a8396b", "#2f7a56", "#f7f3ea"), (1380, "#f3efe2", "#1f6f78", "#241914")))]
    for i, p in enumerate(folk):
        p.front.hold(.3 + i * .12, 54, -220, .4).shake(.8 + i * .1, s.D, 13, .45)
        p.back.hold(.5 + i * .12, -44, -210, .4)
        p.talk((.5 + i * .3, 2.4 + i * .3))
    h = s.add(Horse(-300, 852, .78, col="#b5602f", cloth=BLUE, mane="#5a2416", robe=RED, trousers=BLUE, hat="diadem", beard="#241914", front=(118, -188), back=(36, -182)))
    h.front.hand.add(bow(0, 4, -(h.front.at["r"] + h.front.lower.at["r"]), 1))
    h.gallop(0, s.D, x=1150)
    s.add(dustcloud(-420, 850, 300).to(0, s.D, LINEAR, x=1000))
    s.cam((0, -60, 60, 1.18), (s.D, 60, 70, 1.24))

    # the painters of Yemen
    s = f.shot(5, 1, 2)
    s.add(*hall(600, a="#2f7a56", b="#c98f28", bg="#f6e7cc", arch=None, windows=(20, 1580)), rug(800, 690, 1100, 170, "#1a3277", "#7c1f2c"))
    s.add(silk(800, 430, .92, .8, 1.8))
    brush = lambda: Node(P("M-3 -30L-2 34H2L3 -30Z", "#a8743f", INK, 1.2) + P("M-5 34Q0 40 0 56Q5 42 5 34Z", "#1d1826", INK, 1), 0, 6, size=1.6)
    for i, (x, robe, coat, beard, flip, t) in enumerate(((330, "#a8396b", "#9cc7a6", "#241914", 1, .5), (1270, "#8a5a3c", YELLOW, "#8d8478", -1, 2.4))):
        p = s.add(Person(x, 800, robe, coat, "turban", beard, s=1.08, flip=flip, skin=TAN))
        p.front.hand.add(brush())
        for k in range(3):
            p.front.hold(t + k * 2.3, 100, -190 + k * 26, .5).shake(t + .6 + k * 2.3, t + 2 + k * 2.3, 9, .4)
    old = s.add(monzer(1430, 846, flip=-1, s=1.06))
    old.front.hold(2, 80, -170, .6).hold(5, 40, -110, .6)
    old.talk((2, 4))
    s.cam((0, 0, 0, 1.12), (s.D, 0, -10, 1.36))

    # a rider takes it to the king
    s = f.shot(5, 2, 2.4)
    s.add(sky("gold"), drift(170, 1, 300, 12), far_hills([ROCK[3], ROCK[1]], 430, .35, 53), meadow(650, *SAND, step=110))
    h = s.add(Horse(-160, 850, .8, col="#2b2630", cloth="#d9762b", robe="#2f7a56", trousers="#c98f28", hat="turban", beard="#241914", skin=TAN, back=(-10, -130)))
    h.hold.add(Node(rect(-70, -12, 140, 24, "#fbf3dc", INK, 1.8) + rect(-30, -12, 10, 24, RED, INK, 1) + rect(20, -12, 10, 24, RED, INK, 1) + C(-72, 0, 10, GOLD, INK, 1.3) + C(72, 0, 10, GOLD, INK, 1.3), -50, -160, r=-58, size=1.2))
    h.gallop(0, s.D, x=1250)
    s.add(dustcloud(-300, 846, 300).to(0, s.D, LINEAR, x=1080))
    s.cam((0, -60, 70, 1.24), (s.D, 80, 70, 1.24))

    # everything is on the silk but her
    s = f.shot(5, 2.4, 4)
    s.add(*hall(600, a="#5a3a5a", b="#8a2433", bg="#e3d0b0", arch=None, windows=(20, 1580)), rug(800, 690, 1100, 170, "#3b2a4a", "#7c1f2c"))
    b = s.at(1)
    s.add(silk(860, 430, .92))
    father = s.add(yazdegerd(60, 836, s=1.18))
    father.walk(0, 1.4, x=370)
    father.front.hold(1.5, 90, -170, .7).hold(b, 24, -112, .7)
    father.back.hold(2, 20, -120, .6)
    for i, x in enumerate((1370, 1500)):
        p = s.add(noble(x, 830 + i * 12, i, flip=-1))
        p.front.hold(1 + i * .4, 60, -190, .5)
        p.head.to(1 + i * .4, .4, r=-6)
    s.cam((0, -60, 40, 1.14), (b, 10, 0, 1.2), (s.D, 70, -24, 1.7))

    # her harp
    s = f.shot(5, 4)
    s.add(sky("night"), twinkle(44), moonlight(1130, 210), far_hills(more.NIGHT, 440, .35, 51), meadow(660, "#a3a98c", "#6f7f6a", step=76), trees(("cypress", 60, 750, 330), ("cypress", 1530, 750, 330)))
    s.add(Node(None, 800, 760, glow=[330, "#fff0b066"]).swing("s", .06, 2.6), fallen_harp(800, 800, 1.15), petals(800, 300, 1500, 18))
    deer = s.add(Gazelle(525, 812, False, 1.15))
    deer.neck.at["r"] = 58
    deer.neck.to(1.6, .9, r=0)
    s.cam((0, 0, 80, 1.3), (s.D, 0, 100, 1.5))
    return f
