"""Khosrow gets help from Rome, and the angel Sorush saves him."""
from bahram_end import kharrad
from bandui import FOOT, ROOF, monastery
from bandui import rides as uncle_rides
from cast import *
from gordieh import gostaham
from khosrow_hormozd import bahram, bahram_rides, dragon_flag, khosrow, khosrow_rides, rebel
from lonbak import front
from manuchehr import later
from miller import bonfire
from nushzad import dapples, ensign, roman, roman_rides
from sets import *
from shapur_rome import column, rome
from shirin import carry, maryam
from stage import Film
from sudabeh import litter

GREEN, RED, BLUE = "#2f7a56", "#c4382f", "#2b4fa0"
STAND = dict(front=(30, -110), back=(-26, -106))
SEATED = dict(seated=True, front=(56, -80), back=(-54, -70))
PLUMES = [("#2b4fa0", "#8fb3e6"), ("#3f8a5a", "#cfe39a"), ("#c4382f", "#f3a98f"), ("#5b8bc9", "#dfeaf3"), ("#d9a93a", "#fbedc4")]


def brown_horse(x, y, rider=True, **k):
    """Khosrow's brown horse, with him or without him."""
    look = {"col": "#a8532f", "cloth": "#1f6f78", "mane": "#3b1a10", "s": .82}
    return khosrow_rides(x, y, **{**look, **k}) if rider else Horse(x, y, **{**look, **k})


def caesar(x, y, **k):
    return Person(x, y, "#f3efe2", "#8a2a4a", "diadem", "#8d8478", **{"s": 1.16, "motif": "#e6bf73", "sash": GOLD, **STAND, **k})


def monk(x, y, **k):
    return Person(x, y, "#4a3a30", None, "cap", "#f7f3ea", **{"s": 1.04, "motif": "#6b5a4a", "hatc": "#2a2233", "sash": "#8a7a5a", **STAND, **k})


def qays(x, y, **k):
    """The free Arab with his caravan."""
    return Person(x, y, "#fbf0dc", "#7a4a2a", "turban", "#241914", **{"s": 1.12, "hatc": GREEN, "skin": "#dcae82", **STAND, **k})


def old_woman(x, y, **k):
    return Person(x, y, "#7a6a55", "#8f7f9a", "veil", female=True, **{"s": 1.02, "hatc": "#d9cdb8", "hair": "#d5cfc6", "motif": "#b9a88a", "step": 14, **STAND, **k})


def crier(x, y, **k):
    return Person(x, y, "#d9762b", BLUE, "turban", None, **{"s": 1.12, "hatc": RED, "motif": "#f0d078", **STAND, **k})


def gear(r, n=10, c=GOLD):
    teeth = "".join(G(rect(-4, -r - 6, 8, 10, c, INK, 1), f"rotate({i * 360 / n:.0f})") for i in range(n))
    return teeth + C(0, 0, r, c, INK, 1.5) + C(0, 0, r * .55, "#fbedc4", INK, 1.1) + C(0, 0, r * .2, "#7d5312", INK, 1)


class Statue(Person):
    """The lady whom the Romans have built. .lid is the front of her dress; behind it are the wheels."""

    def __init__(self, x, y, **k):
        super().__init__(x, y, "#e9e2f0", "#8fb0cf", "veil", female=True, **{"s": 1.2, "hatc": "#f3a9c0", "motif": "#c98f28", "step": 14, **SEATED, **k})
        inside = Node(rect(-27, -118, 54, 62, "#2a2438", GOLD, 3), o=0, size=1.6)
        for X, Y, r, way, n in ((-9, -98, 12, 1, 10), (12, -82, 10, -1, 8), (-10, -72, 8, -1, 8)):
            inside.add(Node(gear(r, n), X, Y, size=1.8).to(0, 40, LINEAR, r=way * 4000 / r * 3))
        self.inside = inside
        self.lid = Node(cloth("M-28 -120H28V-54H-28Z", "#8fb0cf", GOLD, 14) + C(20, -88, 4, GOLD, INK, 1), -28, 0, size=1.6, o=0)
        self.lid.art = G(self.lid.art, "translate(28 0)")
        self.hold.kids.insert(3, inside)
        self.hold.kids.insert(4, self.lid)

    def open(self, t):
        self.inside.show(t, .05)
        self.lid.show(t, .05).to(t + .05, .6, sx=-.35)
        return self

    def weep(self, s, t0, t1, x, floor):
        """The same tear again and again on the same spot; x is the stage place of her eye."""
        t = t0
        while t < t1:
            s.add(Node(P("M0 -9Q7 3 0 8Q-7 3 0 -9Z", "#a9d2f2", "#3f6f9c", 1.2), x, floor - 232, o=0, size=1.8).to(t, .1, o=1).to(t + .15, .75, IN, y=floor).to(t + .9, .05, o=0))
            s.add(Node(P("M-20 0a20 6 0 1 0 40 0a20 6 0 1 0 -40 0", "none", "#5f9fdc", 2.4), x, floor + 4, s=.3, o=0, size=1.4).to(t + .88, .04, o=1).to(t + .9, .5, s=1.3, o=0))
            t += 1.15
        return self


def puddle(x, y, **k):
    return Node(f'<ellipse cx="0" cy="0" rx="34" ry="9" fill="#a9d2f2" stroke="#3f6f9c" stroke-width="1.6"/>' + P("M-16 -2q8 -4 16 0", "none", "#fff", 2), x, y, size=1.6, **k)


def wing(a0, a1, l, way):
    """A wing of many colours, spread upwards; angles in degrees."""
    n, o = 9, ""
    for k in range(n):
        u = k / (n - 1)
        a, q = math.radians(a0 + (a1 - a0) * u), l * (1 - .5 * u)
        way_ = [(math.cos(a + b * way) * r, math.sin(a + b * way) * r) for r, b in ((10, 0), (q * .45, -.1), (q * .8, .02), (q, .16))]
        c, d = PLUMES[k % 5]
        o += P(rib(way_, [7, 15, 13, 0], 20), c, INK, 1.4) + P(rib(way_, [2, 8, 6, 0], 20), d, "none", 0, .85) + P(cr(sample(way_, 12)), "none", "#fff6da", 1.3)
    for rr, c in ((.52, "#f0c25a"), (.38, "#e58aa0"), (.24, "#8fb3e6")):
        for k in range(n):
            u = k / (n - 1)
            a, q = math.radians(a0 + (a1 - a0) * u), l * rr * (1 - .3 * u)
            o += G(P("M-20 -11C0 -15 18 -10 24 0C18 10 0 15 -20 11Z", c, INK, 1.1), f"translate({math.cos(a) * q:.1f} {math.sin(a) * q:.1f}) rotate({math.degrees(a):.1f}) scale({l / 260:.2f})")
    return o


def sorush(x, y, **k):
    """The angel, all in green, with wings of many colours, on a white horse."""
    h = dapples(Horse(x, y, **{"s": .8, "col": "#fdfbf5", "cloth": GREEN, "mane": "#c3cbdc", "robe": GREEN, "trousers": "#a9cf8f", "hat": "diadem", "motif": "#f6dc8b", **k}), "#bcd0ea")
    near, far = Node(wing(-112, -186, 250, -1), -20, -116, size=1), Node(wing(-68, 6, 230, 1), 16, -120, size=1)
    near.swing("r", 9, 1.4)
    far.swing("r", -9, 1.4)
    h.rider.kids[:0] = [near, far]
    h.hold.kids.insert(0, Node(None, 0, -150, glow=[430, "#fff3b0aa"]).swing("s", .06, 2.2))
    return h


def gorge():
    """A narrow gorge that is closed at the end: the rock wall on the right has a ledge at y = 640."""
    pal = [("#f6dfe6", "#d99ab0", "#8a4a6b"), ("#dce9f2", "#86acd0", "#3f6393"), ("#e3f0df", "#8fbf9f", "#467a5f"), ("#faeac4", "#dfb566", "#9a6a30")]
    back = ridge([(L, 40), (100, 120), (300, 260), (520, 420), (700, 520), (860, 430), (1000, 300), (1200, 120), (1500, 20), (1900, -20)], .7, 620, 130, pal, 7)
    wall = Node(rocks([(980, 690), (1040, 480), (1130, 330), (1260, 200), (1500, 130), (1900, 100)], 720, 130, pal[::-1], 7), size=.8)
    side = Node(rocks([(L, 180), (-60, 260), (60, 420), (150, 620), (190, 740)], 560, 120, pal, 5), size=.8)
    ledge = Node(rocks([(880, 760), (960, 690), (1040, 664), (1180, 660), (1300, 640)], 230, 90, pal[1:], 3), size=.9)
    return [sky("gold"), back, meadow(690, "#e3dccb", "#bcc9a4"), side, wall], ledge


def hut():
    """The hut of the old woman, with a mat before it."""
    mat = "".join(P(f"M{-250 + i * 25} -18l-14 40", "none", "#8a6a3a", 1.6) for i in range(21))
    return front(1180, 700, 330, 290, roof="#b98f5a"), Node(P("M-250 -20H250L280 24H-280Z", "#d9b45a", INK, 1.6) + mat, 700, 806, size=1.1)


def sieve():
    """Barley bread on an old sieve."""
    o = f'<ellipse cx="0" cy="0" rx="56" ry="15" fill="#c9a06f" stroke="{INK}" stroke-width="2"/>' + "".join(P(f"M{-46 + i * 13} -8l10 17M{-36 + i * 13} 9l10 -17", "none", "#7a4a2a", 1.1) for i in range(7)) + P("M-56 0C-50 26 50 26 56 0C48 16 -48 16 -56 0Z", "#8a5a3c", INK, 1.6)
    o += P(cr([(-34, -4), (-26, -20), (6, -25), (32, -14), (34, -2), (0, 5)], True), "#c98f4a", INK, 1.6) + "".join(P(f"M{q} -18l6 13", "none", "#7a4a2a", 2) for q in (-18, -2, 14))
    return Node(o, size=1.7)


def gourd():
    """Half a gourd with wine in it."""
    return Node(P(cr([(-24, -8), (-20, 12), (0, 20), (20, 12), (24, -8)], False) + "Z", "#c9a24a", INK, 1.6) + f'<ellipse cx="0" cy="-8" rx="24" ry="6.5" fill="#7c1f2c" stroke="{INK}" stroke-width="1.5"/>' + P("M22 -4q16 -2 20 -14", "none", INK, 6) + P("M22 -4q16 -2 20 -14", "none", "#a8803a", 3.4), size=1.8)


def thorns(x, y, s=1, seed=0, **k):
    r, o = random.Random(seed), ""
    for i in range(7):
        a = -90 + (i - 3) * 23 + r.uniform(-7, 7)
        l = r.uniform(80, 130)
        q = [(0, 0), (math.cos(math.radians(a)) * l * .5, math.sin(math.radians(a)) * l * .6), (math.cos(math.radians(a + 14)) * l, math.sin(math.radians(a + 14)) * l)]
        o += P(rib(q, [5, 4, 1.4], 14), "#7a6a3f", INK, 1)
        for X, Y in sample(q, 8)[2:]:
            o += "".join(P(f"M{X:.0f} {Y:.0f}l{d * 13} {r.uniform(-11, -3):.0f}", "none", "#4a3a22", 2.2) for d in (-1, 1))
        o += C(*q[-1], 6, "#a8396b" if i % 2 else "#c98fc0", INK, 1)
    return Node(o, x, y, s=s, size=1.2, **k)


def film():
    f = Film("khosrow-rome", "#5a2a52")
    dunes = [far_hills([ROCK[1], ROCK[3]], 440, .35, 9), meadow(640, *SAND, step=130)]
    plain = [far_hills(None, 420, .35, 13), meadow(640, "#d9dfb0", "#a9bf86")]

    # hungry through the desert
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), sun(1240, 200, 1.2), *dunes)
    s.add(Node(None, 800, 640, dust=dict(n=40, box=[-900, -60, 900, 160], vx=60, vy=-6, sway=20, life=3, size=[2, 6], colors=["#f6e6b4aa", "#c98f2866"])))
    crew = [s.add(uncle_rides(300, 800, "gostaham", s=.6)), s.add(knight(90, 806, 1, s=.58, hat="turban")), s.add(knight(-80, 796, 2, s=.56, hat="turban"))]
    boy = s.add(brown_horse(520, 850, s=.8))
    for i, k in enumerate((boy, *crew)):
        k.step(0, s.D, x=k.at["x"] + 250, period=1.3)
        k.head.at["r"] = 12
        k.rider.swing("r", 2.4, 2.1, i * .2)
    boy.front.hold(1.6, 34, -66, .7)
    s.add(thought(620, 292, seat(0, 84, "#1f6f78", s=.66), bahram(0, 59, s=.66, **SEATED), t=.3, s=.84))
    s.cam((0, -60, 40, 1.16), (s.D, 40, 50, 1.26))

    # roast meat without bread
    s = f.shot(0, 1, 2)
    s.add(sky("dusk"), *dunes, Node(more.tent(1240, 740, 1.3, "#5a3620", "#e6bf73"), depth=.95, size=1), camel(300, 740, .9, 1, "#1f6f78"))
    s.add(rug(800, 730, 900, 116, "#8a5a3c", "#3f5a3a"))
    s.add(*bonfire(800, 800, .62), Node(P("M-120 -8L-104 -130M120 -8L104 -130M-132 -112H132", "none", INK, 9) + P("M-120 -8L-104 -130M120 -8L104 -130M-132 -112H132", "none", "#8a5a3c", 5) + P(cr([(-54, -112), (-34, -138), (20, -140), (56, -114), (30, -88), (-30, -88)], True), "#a8562a", INK, 2) + P("M-30 -128q10 20 0 34M0 -134q10 22 0 40M28 -128q8 18 0 30", "none", "#6b2a1c", 3), 800, 812, size=1.3))
    boy = s.add(khosrow(560, 826, seated=True, s=1.2, front=(54, -80), back=(-44, -66)))
    host = s.add(qays(1050, 826, seated=True, s=1.16, flip=-1, front=(80, -120), back=(-44, -66)))
    host.talk((.2, 2))
    host.front.shake(.4, 2.4, 9, .7)
    meat = boy.front.hand.add(Node(P(cr([(-16, 2), (-10, -14), (8, -16), (18, -2), (8, 12), (-10, 12)], True), "#a8562a", INK, 1.5) + P("M14 0L30 10", "none", INK, 6) + P("M14 0L30 10", "none", "#fbf6ea", 3), size=1.7)).kids[-1]
    for i in range(4):
        carry(boy, meat, .5 + i * 1.1, 30, -136, .4)
        carry(boy, meat, 1.1 + i * 1.1, 58, -100, .4)
    boy.head.swing("r", 4, .5)
    s.cam((0, 0, 60, 1.2), (s.D, -60, 70, 1.4))

    # the monk
    s = f.shot(0, 2)
    wall, wings, top = monastery(1010, 430)
    s.add(sky("day"), drift(170, 1, 300, 12), *plain, wall, *wings, top)
    a = s.at(1)
    s.add(Node("".join(P(d, "none", c, w) for c, w in ((INK, 11), ("#a8743f", 7)) for d in ["M-30 0L-24 -390M30 0L24 -390"] + [f"M-28 {-24 - i * 38}H28" for i in range(10)]), 740, 776, size=1.1))
    s.add(Horse(250, 806, .7, 1, "#a8532f", "#1f6f78", "#3b1a10"))
    boy = s.add(khosrow(480, 834, s=1.12))
    boy.head.to(.4, .5, r=-10).to(2.6, .5, r=0)
    old = s.add(monk(740, 480, s=.72))
    old.walk(.2, 2, y=770, s=.96, pace=.4)
    old.front.hold(.2, 28, -190, .2).hold(2.2, 30, -110, .4)
    old.back.hold(.2, -24, -186, .2).hold(2.2, -26, -106, .4)
    old.turn(2.2, -1)
    old.walk(2.5, .8, x=700, y=832, s=1.08, pace=.3)
    old.lean(3.3, 9, .5)
    old.talk((a, s.D - .4))
    old.front.hold(a, 78, -160, .5)
    boy.front.hold(a + .8, 24, -128, .5)
    s.add(thought(600, 304, Node(None, 0, 0, glow=[220, "#fff0b088"]), seat(0, 84, "#8a2433", s=.7), khosrow(0, 58, s=.7, **SEATED), t=a + .2, s=.88))
    s.cam((0, 60, 30, 1.18), (a, -20, 40, 1.2), (s.D, -90, 40, 1.24))

    # comfort my daughter
    hall_ = rome()
    s = f.shot(1, 0, 3)
    s.add(*hall_, rug(860, 640, 1000, 200, "#1a3277", "#8a2a4a"), seat(1120, 742, "#c98f28", s=1.2))
    a, b = s.at(1), s.at(2)
    girl = s.add(Statue(1120, 696, flip=-1, front=(30, -80), back=(-40, -70)))
    girl.head.at["r"] = 7
    s.add(puddle(1098, 802, s=.5).to(0, s.D, s=1))
    girl.weep(s, .3, s.D - 1, 1098, 798)
    lord = s.add(caesar(520, 820))
    men = [s.add(gostaham(130, 832)), s.add(kharrad(0, 824)), s.add(noble(-130, 812, 3))]
    lord.walk(0, 2, x=720, pace=.45)
    for i, p in enumerate(men):
        p.walk(.1, 2.2, x=(500, 340, 200)[i], pace=.4)
    lord.turn(a - .3, -1)
    lord.talk((a, a + 1.5))
    lord.back.hold(a, -90, -150, .5)
    lord.turn(b - .1, 1)
    men[0].walk(b - 1, 1, x=900, pace=.3)
    men[0].front.hold(b - .1, 86, -130, .4).shake(b + .2, s.D - .8, 12, .5)
    men[0].back.hold(b, 74, -110, .4)
    men[0].talk((b - .1, s.D - .8))
    men[0].head.to(s.D - .7, .5, r=14)
    s.cam((0, -40, 50, 1.16), (b - .5, 40, 50, 1.18), (s.D, 80, 50, 1.3))

    # all her tears fall on the same spot
    s = f.shot(1, 3, 5)
    s.add(*hall_, rug(860, 640, 1000, 200, "#1a3277", "#8a2a4a"), seat(1000, 742, "#c98f28", s=1.2))
    a = s.at(1)
    girl = s.add(Statue(1000, 696, flip=-1, front=(30, -80), back=(-40, -70)))
    girl.head.at["r"] = 7
    s.add(puddle(978, 802, s=1.05))
    girl.weep(s, .1, s.D - .6, 978, 798)
    maid = s.add(lady(1260, 812, 1, flip=-1))
    wise = s.add(kharrad(560, 832, s=1.14))
    wise.walk(0, 1, x=760, pace=.4)
    wise.lean(1, 20, .6)
    wise.head.to(1, .6, r=10).to(a, .5, r=20)
    wise.front.hold(1, 18, -138, .5).hold(a + .2, 90, -70, .5)
    s.cam((0, 60, 60, 1.3), (a, 80, 90, 1.5), (s.D, 110, 150, 1.9))

    # the Romans have built her
    s = f.shot(1, 5)
    s.add(*hall_, rug(860, 640, 1000, 200, "#1a3277", "#8a2a4a"), seat(800, 742, "#c98f28", s=1.2))
    a, b = s.at(1), s.at(2)
    girl = s.add(Statue(800, 696, front=(66, -70), back=(-60, -66)))
    girl.open(a - .2)
    wise = s.add(kharrad(570, 832, s=1.14))
    wise.head.swing("r", 7, .42, 0, .1, a - .3)
    wise.hold.swing("y", 5, .42, 0, .1, a - .3)
    wise.talk((.1, b - .3))
    wise.back.hold(.1, 24, -104, .3)
    wise.front.hold(a - .7, 92, -128, .4).hold(a + .6, 84, -170, .5)
    lord = s.add(caesar(1300, 826, flip=-1))
    lord.walk(.2, 1.2, x=1070, pace=.4)
    lord.front.hold(b - .2, 60, -146, .3).shake(b, s.D, 20, .34)
    lord.back.hold(b - .2, 56, -134, .3)
    lord.talk((b, s.D - .3))
    lord.swing("y", -8, .4, 0, b, s.D)
    s.add(gostaham(340, 820), noble(210, 806, 3))
    s.cam((0, 0, 50, 1.2), (a, 0, 50, 1.46), (b, 40, 50, 1.3), (s.D, 40, 50, 1.26))

    # peace, and a wife
    s = f.shot(2, 0, 2)
    s.add(sky("dawn"), drift(170, 1, 700, 12), *plain)
    s.add(Node(more.castle(960, 690, 560, 360, "#8a2a4a", "#c98f28", win=((1000, 550, 90, 140, ""), (1380, 550, 90, 140, "")), door=False) + "".join(G(column(0, 0, 230), f"translate({x} 684)") for x in (1130, 1230, 1330)), depth=.9, size=.95))
    a = s.at(1)
    ranks = [s.add(roman(1010 + (i % 5) * 110, 740 + (i // 5) * 34, i, s=.76, flip=-1, o=0)) for i in range(10)]
    for i, p in enumerate(ranks):
        p.front.hand.add(spear(150))
        p.show(a - .4 + i * .05, .3)
    s.add(ensign(1500, 740, 330, "#7a559c", -1, "", 2), ensign(130, 740, 330, RED, 1, "", 1))
    s.add(gostaham(250, 812), kharrad(380, 806))
    boy = s.add(khosrow(420, 834))
    lord = s.add(caesar(1100, 834, flip=-1))
    boy.walk(0, 1.3, x=640, pace=.4)
    lord.walk(0, 1.3, x=860, pace=.4)
    boy.front.hold(1.2, 92, -128, .5).shake(1.8, a - .4, 7, .5).hold(a + 1.6, 88, -120, .6)
    lord.front.hold(1.2, 92, -128, .5).hold(a, 40, -108, .5)
    girl = s.add(maryam(1400, 836, flip=-1))
    girl.walk(a - .4, 1.7, x=830, pace=.4)
    girl.front.hold(a + 1.5, 82, -120, .6)
    girl.head.to(a + 1.6, .5, r=8)
    lord.walk(a - .6, .8, x=1010, y=806, pace=.3)
    lord.front.hold(a + .5, 88, -150, .5)
    s.add(petals(760, 300, 1200, 18, o=0).to(a + 1.6, .6, o=1))
    s.cam((0, -40, 50, 1.22), (a, 0, 50, 1.16), (s.D, -40, 50, 1.28))

    # the two armies on the road
    s = f.shot(2, 2)
    s.add(sky("red"), *plain)
    for row in range(2):
        for i in range(5):
            k = s.add(roman_rides(-300 + i * 150 - row * 50, 700 + row * 50, i + row, s=.4 + row * .06))
            k.step(0, s.D, x=k.at["x"] + 300, period=.9)
            e = s.add(rebel(1420 + i * 140 + row * 50, 700 + row * 50, i + row, s=.4 + row * .06))
            e.step(0, s.D, x=e.at["x"] - 210, period=.9)
    for x, c in ((-140, "#7a559c"), (40, RED)):
        s.add(ensign(x, 716, 330, c, 1, "", 1).to(0, s.D, LINEAR, x=x + 300))
    s.add(dragon_flag(1500, 730, 330, -1).to(0, s.D, LINEAR, x=1290))
    van = litter(60, 822, .62)
    s.add(van)
    van.walk(0, s.D, x=310)
    boy = s.add(brown_horse(330, 850, s=.7))
    boy.step(0, s.D, x=620, period=.9)
    man = s.add(bahram_rides(1480, 850, s=.7))
    man.step(0, s.D, x=1130, period=.9)
    s.add(dustcloud(800, 850, 1500, n=40))
    s.cam((0, -100, 40, 1.2), (s.D, 20, 50, 1.14))

    # fourteen friends
    s = f.shot(3, 0, 1.75)
    s.add(sky("day"), drift(170, 1, 300, 14), *plain)
    m = s.at(1) + .2
    s.add(*[roman(170 + i * 62, 660 + (i % 2) * 10, i, s=.44) for i in range(4)], ensign(150, 666, 190, RED, 1, "", 1, 80))
    mates = [knight(-120 - (i // 2) * 120 + (i % 2) * 50, 740 + (i % 2) * 62, i, s=.42 + (i % 2) * .06, hat="helmet" if i % 3 else "turban") for i in range(14)]
    for row in (0, 1):
        for i, k in enumerate(mates):
            if i % 2 == row:
                s.add(k)
                goal = k.at["x"] + 960
                k.gallop(0, m, x=goal, period=.48)
                if goal > 60:
                    k.to(m + i * .03, .3, sx=-1)
                    k.gallop(m + .3, s.D - m, x=goal - 1300, y=k.at["y"] + (i % 5 - 2) * 14, period=.42)
    boy = s.add(brown_horse(-60, 850, s=.74))
    boy.front.hand.add(blade(165, 1.2))
    boy.front.hold(0, 60, -236, .01).hold(m + .4, 90, -120, .4)
    boy.gallop(0, m, x=860, period=.48)
    boy.head.to(m + .3, .3, sx=-1).to(m + 1.4, .3, sx=1)
    for i, (x, y) in enumerate(((1690, 740), (1840, 770), (1960, 750))):
        s.add(rebel(x, y, i, s=.5)).gallop(m - 1.6, s.D - m + 1.6, x=x - 620, period=.46)
    man = s.add(bahram_rides(1800, 848, s=.74))
    man.front.hand.add(blade(165, 1.2))
    man.front.hold(0, 60, -236, .01)
    man.gallop(m - 1.6, s.D - m + 1.6, x=1270, period=.46)
    s.add(dustcloud(700, 840, 1300, n=60))
    s.cam((0, -60, 40, 1.14), (m, 0, 40, 1.16), (s.D, 60, 40, 1.24))

    # rock in front of him
    s = f.shot(3, 1.75, 5)
    place, ledge = gorge()
    s.add(*place)
    a, b = s.at(1, .5), s.at(2)
    s.add(Node(None, 1000, 420, glow=[340, "#fff3c0aa"], o=0).to(b, 1, o=1), Horse(610, 770, .62, 1, "#a8532f", "#1f6f78", "#3b1a10"))
    boy = s.add(khosrow(700, 800, s=1.06))
    s.add(ledge)
    boy.walk(.1, 1.8, x=1000, y=660, s=1, pace=.32)
    boy.front.hold(1.7, 60, -230, .4).hold(2.5, 88, -170, .5)
    boy.back.hold(1.7, 50, -224, .4)
    boy.head.to(1.8, .4, r=-9)
    man = s.add(bahram(-60, 834, s=1.26))
    man.front.hand.add(blade(165, 1.2))
    man.front.hold(0, 84, -170, .01)
    man.walk(a - 1.9, 1.9, x=300, pace=.36)
    man.front.shake(a + .1, b - .5, 9, .5).hold(b - .4, 58, -104, .5)
    boy.turn(a + .1, -1)
    boy.front.hold(a + .2, 60, -150, .4)
    boy.back.hold(a + .2, -50, -130, .4)
    boy.hide(b - .4, .15)
    low = s.add(later(khosrow(1000, 656, s=1, seated=True, front=(84, -186), back=(-76, -182)), b - .4, .15))
    s.nodes.append(s.nodes.pop(s.nodes.index(ledge)))
    s.nodes.append(s.nodes.pop(s.nodes.index(man)))
    low.head.to(b - .3, .5, r=-12)
    low.talk((b, s.D - .3))
    s.cam((0, 40, 50, 1.16), (a, -20, 50, 1.16), (s.D, 20, 30, 1.2))

    # the angel Sorush
    s = f.shot(3, 5)
    s.add(*place)
    m = 2.3
    s.add(Node(None, 900, 300, glow=[460, "#fff3c0aa"]), Horse(610, 770, .62, 1, "#a8532f", "#1f6f78", "#3b1a10"))
    low = s.add(khosrow(1040, 656, s=1, seated=True, flip=1, front=(84, -186), back=(-30, -90)))
    low.head.at["r"] = -10
    low.hide(m, .15)
    angel = sorush(1560, 470, s=.62, flip=-1)
    angel.gallop(0, m, x=885, y=750, period=.8, ease=OUT)
    held = khosrow(-250, 60, front=(110, -170), back=(-40, -130), s=1.42, o=0)
    angel.hold.add(held.show(m, .15))
    angel.back.hold(m - .6, -118, -84, .5)
    for foot in held.shoes:
        foot.swing("x", 5, 1.2)
    angel.gallop(m + .5, s.D - m - .3, x=690, y=510, period=.8, ease=SOFT)
    s.add(ledge, angel)
    man = s.add(bahram(330, 834, s=1.26))
    steel = man.front.hand.add(blade(165, 1.2)).kids[-1]
    man.front.hold(0, 84, -170, .01).hold(m - .4, 70, -76, .8)
    man.back.hold(m + .4, 12, -212, .6)
    man.lean(m, -7, .6)
    man.head.to(m, .6, r=-8)
    s.add(sparks(960, 640, 700, 420, 46, o=0).to(m, .5, o=.8))
    s.cam((0, 40, 20, 1.12), (m, 40, 30, 1.18), (s.D, 0, 10, 1.14))

    # the king forgives everybody
    s = f.shot(4, 0, 3)
    s.add(sky("night"), twinkle(), moonlight(800, 170), far_hills(more.NIGHT, 420, .35, 13), meadow(640, "#7fa58c", "#4f7d6c"))
    a, b = s.at(1), s.at(2)
    s.add(Node(more.tent(200, 730, 1, "#7a559c", "#f0c25a") + more.tent(430, 716, .8, "#1f6f78", "#f0c25a"), depth=.95, size=1), Node(more.tent(1400, 740, 1.05, "#1a3277", "#e6bf73") + more.tent(1170, 720, .85, "#5a3620", "#e6bf73"), depth=.95, size=1))
    s.add(ensign(70, 740, 300, "#7a559c", 1, "", 1), dragon_flag(1530, 740, 300, -1), *bonfire(330, 776, .4), *bonfire(1290, 780, .4))
    s.wash("#120f2a", (0, .26), (s.D, .22))
    k = s.add(Horse(-160, 846, .74, 1, "#e9e2d6", "#c4382f", "#b9ada0", robe="#d9762b", trousers=BLUE, hat="turban", motif="#f0d078"))
    k.gallop(0, 1.6, x=640, period=.5, ease=OUT)
    light = k.back.hand.add(Node(None, glow=[190, "#f9d38c77"]))
    k.front.hold(1.6, 84, -190, .4).shake(a, b, 12, .6)
    k.back.hold(1.6, 22, -194, .4)
    k.head.talk((a - .2, s.D - .3))
    men = [s.add(soldier(x, 772 + (i % 2) * 44, i, s=.92, flip=-1, o=0)) for i, x in enumerate((1130, 1230, 1370, 1460))]
    for i, p in enumerate(men):
        t = a + .3 + i * .3
        p.show(t, .4)
        steel = p.front.hand.add(blade(165, 1)).kids[-1]
        p.front.hold(0, 60, -90, .01)
        steel.to(t + 1.2, .1, o=0)
        s.add(later(extra(scenes.sword(0, 0, -90), p.at["x"] - 60, p.at["y"] - 80, .9), t + 1.2, .05).to(t + 1.2, .35, IN, y=p.at["y"] + 6))
        p.front.hold(t + 1.4, 24, -126, .4)
        p.walk(t + 1.7, 3.6, x=p.at["x"] - 1000, pace=.45)
    s.nodes.append(s.nodes.pop(s.nodes.index(k)))
    s.cam((0, -70, 40, 1.16), (a, 0, 40, 1.16), (s.D, 10, 50, 1.24))

    # empty tents
    s = f.shot(4, 3)
    s.add(sky("dawn"), drift(170, 1, 300, 14), *plain)
    s.add(Node(more.tent(250, 730, 1.1, "#1a3277", "#e6bf73") + more.tent(560, 714, .8, "#5a3620", "#e6bf73") + more.tent(860, 712, .8, "#1a3277", "#e6bf73") + more.tent(1300, 740, 1.15, "#5a3620", "#e6bf73"), depth=.95, size=1))
    s.add(dragon_flag(1060, 746, 300, 1, r=12), *[extra(scenes.sword(0, 0, 80 + i * 9), x, y, .8) for i, (x, y) in enumerate(((330, 800), (700, 812), (1190, 800)))])
    man = s.add(bahram_rides(560, 848, s=.8, flip=1))
    man.step(0, 1.4, x=760, period=.9)
    man.head.to(.5, .3, sx=-1).to(1.4, .3, sx=1)
    man.back.hold(1.2, -60, -140, .4).hold(2.2, 30, -110, .4)
    man.front.hold(1.2, 100, -150, .4).hold(2.2, 108, -104, .4)
    man.gallop(2.4, 2.4, x=1950, period=.46)
    s.add(dustcloud(760, 850, 300, n=30, o=0).to(2.4, .3, o=1).to(2.6, 2.2, LINEAR, x=1800))
    s.cam((0, -40, 40, 1.18), (s.D, 60, 40, 1.2))

    # barley bread and a gourd
    s = f.shot(5, 0, 2)
    home, mat = hut()
    house_ = [far_hills([ROCK[4], ROCK[2]], 430, .35, 17), meadow(650, "#d5d6a0", "#a3a56c")]
    s.add(sky("dusk"), *house_, home, bahram_rides(330, 760, rider=False, s=.62, flip=1), mat)
    home.door.at["sx"] = .14
    a = s.at(1)
    man = s.add(bahram(620, 822, seated=True, front=(44, -70), back=(-44, -64)))
    gran = s.add(old_woman(1180, 706, s=.86, flip=-1))
    tray, bowl_ = sieve(), gourd()
    gran.front.hand.add(tray)
    gran.back.hand.add(bowl_)
    carry(gran, tray, 0, 74, -112, .01)
    gran.back.hold(0, -44, -100, .01)
    bowl_.at["r"] = -(gran.back.now("r") + gran.back.lower.now("r"))
    gran.walk(.2, 1.7, x=850, y=832, s=1.04, pace=.5)
    gran.lean(1.9, 14, .5).lean(a + .2, 0, .5)
    tray.to(2.5, .1, o=0)
    bowl_.to(3, .1, o=0)
    dish, drink = sieve(), gourd()
    dish.at.update(x=730, y=812, s=1.1)
    drink.at.update(x=640, y=836, s=1)
    s.add(later(dish, 2.5, .1), later(drink, 3, .1))
    gran.front.hold(2.6, 34, -108, .4)
    man.front.hold(2.7, 92, -70, .5)
    man.head.to(2.4, .5, r=8)
    gran.head.to(a, .5, r=-4)
    gran.talk((a, s.D - .4))
    s.cam((0, 60, 60, 1.16), (s.D, -20, 70, 1.24))

    # who laughs at Bahram Chubin
    s = f.shot(5, 2, 4)
    s.add(sky("dusk"), *house_, home, mat)
    b = s.at(1)
    nag = s.add(bahram_rides(330, 760, rider=False, s=.62, flip=1))
    dish, drink = sieve(), gourd()
    dish.at.update(x=760, y=812, s=1.1)
    s.add(dish)
    gran = s.add(old_woman(960, 832, flip=-1, s=1.06))
    man = s.add(bahram(620, 822, seated=True, front=(48, -84), back=(-44, -64)))
    man.front.hand.add(drink)
    carry(man, drink, 0, 56, -92, .01)
    gran.talk((.1, b - .4))
    gran.front.hold(.2, 84, -180, .4).shake(.6, b - .4, 16, .4)
    gran.head.swing("r", 6, .5, 0, 1.2, b - .4)
    s.add(thought(780, 300, Node(bahram(0, 0).head.art, 0, 62, s=1.35, size=1.8), t=.3, s=.9).to(b - .3, .4, o=0))
    man.head.to(b - 1, .6, r=11).to(b, .4, r=-5)
    man.talk((b, b + 1.2))
    carry(man, drink, b + 1, 22, -142, .5)
    e = s.D - 1.7
    man.hide(e - .3, .2)
    nag.hide(e - .1, .2)
    away = s.add(later(bahram_rides(400, 846, s=.8), e - .3, .2))
    away.gallop(e, 1.8, x=-500, period=.46)
    gran.front.hold(e, 40, -190, .5)
    s.cam((0, -20, 70, 1.24), (b, -30, 70, 1.24), (s.D, -70, 60, 1.18))

    # among the thorns
    s = f.shot(5, 4, 5)
    s.add(sky("dawn"), far_hills(None, 420, .35, 13), meadow(650, "#e6dcb4", "#b9b070", step=130))
    s.add(Horse(300, 770, .62, 1, "#a8532f", "#1f6f78", "#3b1a10"), thorns(560, 740, .9, 1), thorns(1130, 746, 1, 2), thorns(1330, 770, 1.2, 3))
    s.add(Node(None, 800, 420, glow=[420, "#fff3c0bb"]).swing("s", .06, 2.4))
    boy = s.add(khosrow(800, 818, hat="none", seated=True, s=1.2, front=(84, -186), back=(-76, -182)))
    boy.head.at["r"] = -10
    boy.head.shut(.4)
    boy.head.to(1.9, .8, r=14)
    boy.front.hold(1.9, 74, -34, .9)
    boy.back.hold(1.9, 56, -28, .9)
    boy.lean(1.9, 34, .9)
    s.add(Node(crown(0, 0, 1.4), 1010, 800, size=1.7), thorns(440, 846, 1.15, 4), thorns(1180, 860, 1.1, 5))
    s.cam((0, 0, 50, 1.22), (s.D, 20, 60, 1.42))

    # do not seek revenge
    s = f.shot(5, 5)
    s.add(*hall(560, a="#1f6f78", b="#c98f28", bg="#f0e4d0"), rug(800, 620, 1000, 230, "#1a3277", "#7c1f2c"), seat(700, 742, "#8a2433", s=1.2), seat(960, 742, "#7a559c", s=1.04))
    m = s.at(0, .45)
    s.add(maryam(960, 702, s=1.02, seated=True, front=(40, -76), back=(-40, -70)))
    boy = s.add(khosrow(700, 696, s=1.2, **SEATED))
    boy.front.hold(m, 86, -150, .6)
    men = []
    for i, (x, q) in enumerate(((130, 1), (250, 1), (1290, -1), (1420, -1))):
        p = s.add(soldier(x, 806 + (i % 2) * 24, i, s=1, flip=q))
        steel = p.front.hand.add(blade(165, 1)).kids[-1]
        p.front.hold(0, 60, -170, .01).hold(m + 1.2 + i * .15, 70, -60, .6)
        steel.to(m + 1.9 + i * .15, .1, o=0)
        s.add(later(extra(scenes.sword(0, 0, 90 * q), x + 20 * q, 830, .9), m + 1.9 + i * .15, .1))
        p.front.hold(m + 2.3 + i * .15, 24, -126, .5)
        p.lean(m + 2.6 + i * .15, 14, .6)
        men.append(p)
    man = s.add(crier(390, 838, s=1.12))
    man.walk(.2, 1.1, x=460, pace=.4)
    man.talk((m, s.D - 1))
    man.front.hold(m - .2, 90, -196, .4)
    man.back.hold(m - .2, 30, -200, .4)
    s.add(petals(800, 260, 1400, 24, o=0).to(m + 1.5, 1, o=1))
    s.cam((0, 0, 50, 1.26), (s.D, 0, 40, 1.14))
    return f
