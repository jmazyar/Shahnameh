"""The envoy who found the Khaqan's daughter among five girls."""
from functools import lru_cache
import pages
from alexander_birth import litter
from bozorgmehr import anushirvan
from cast import *
from kaveh import ox_mace
from houman import armour
from luri import with_drum
from manuchehr import aim
from sets import *
from shapur_child import gems
from shirin import tears
from siavash_birth import astrolabe
from stage import Film
from yazdegerd_spring import stargazer
from bahram_khaqan import harper
from arezu import play

RED, GREEN, BLUE, TEAL, YELLOW, PURPLE, ORANGE, ROSE = "#c4382f", "#2f7a56", "#2b4fa0", "#1f6f78", "#f0c25a", "#7a559c", "#d9762b", "#a8396b"
WINE = "#7c1f2c"
STAND = dict(front=(32, -108), back=(-26, -104))
SIT = dict(seated=True, front=(56, -80), back=(-54, -70))


def khaqan(x, y, **k):
    """The Khaqan of China, with a golden band round his cap."""
    p = Person(x, y, "#3a2a5a", "#d9a93a", "cap", "#8d8478", **{"hatc": WINE, "motif": "#f6dc8b", "sash": WINE, "s": 1.16, **STAND, **k})
    p.head.add(Node(P(cr([(-22, -49), (2, -57), (25, -49), (25, -41), (2, -48), (-22, -41)], True), GOLD, INK, 1.2) + C(2, -53, 4, RED, INK, 1) + P("M2 -82V-94", "none", INK, 3) + C(2, -97, 5, GOLD, INK, 1.2), 0, 0, size=1.6))
    return p


def khatun(x, y, **k):
    return Person(x, y, "#8a2433", "#e0a83a", "crown", female=True, **{"hatc": "#e5c173", "motif": "#f0d078", "step": 14, "s": 1.12, **STAND, **k})


def princess(x, y, rich=False, **k):
    """In an old dress with nothing but her black hair; or in the clothes of her journey."""
    if rich:
        return Person(x, y, "#a8396b", "#f3e3b8", "diadem", female=True, **{"hatc": "#ecc65a", "motif": "#f0d078", "step": 14, "s": 1.08, **STAND, **k})
    p = Person(x, y, "#c9bb9e", "#a99a7f", "veil", female=True, **{"hatc": "#8c7e60", "motif": None, "sash": "#8a7a60", "s": 1.08, **STAND, **k})
    for X, Y, c, r in ((-20, -26, "#8f9a86", 9), (30, -18, "#b58f6a", -8)):
        p.hold.kids.insert(2, Node(P("M-13 -12L12 -14L14 11L-11 13Z", c, INK, 1.2) + P("M-13 -12l4 5M0 -13l1 6M12 -14l-4 5M14 11l-5 -4M-11 13l3 -6", "none", "#5a4632", 1.3), X, Y, r=r, size=1.5))
    return p


GIRLS = ((RED, YELLOW, "#f0c55a"), (TEAL, "#e39f8f", "#f0c85a"), (BLUE, ORANGE, "#f3c65a"), (PURPLE, "#f0c25a", "#f1c45a"))


def sister(x, y, n=0, **k):
    """The four with the crowns."""
    robe, coat, hatc = GIRLS[n % 4]
    return Person(x, y, robe, coat, "diadem", female=True, **{"hatc": hatc, "motif": "#f6dc8b", "step": 14, "s": 1.06, **STAND, **k})


def mehran(x, y, **k):
    """Mehran Setad, old and wise."""
    return Person(x, y, "#2f5a6a", "#dfe3da", "turban", "#f7f3ea", **{"hatc": TEAL, "motif": "#b9c4b4", "sash": "#8a5a3c", "s": 1.16, **STAND, **k})


def mehran_rides(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#b98a5a", "cloth": TEAL, "mane": "#5a3a20", "robe": "#dfe3da", "trousers": "#2f5a6a", "hat": "turban", "beard": "#f7f3ea", "motif": "#b9c4b4", **k})


def counsel(x, y, n=0, **k):
    """The men about the Khaqan."""
    robe, coat, hatc, beard = [("#5b7a6a", "#c9a56a", "#2b3a4a", "#f7f3ea"), ("#8a4f2c", "#6f8aa0", "#5a2a52", "#241914"), ("#4a5a8a", None, ORANGE, None), ("#7a6a3a", "#b5563a", TEAL, "#8d8478"), ("#8f4a5a", None, "#3a4a5a", "#4a3626")][n % 5]
    return Person(x, y, robe, coat, "cap", beard, **{"hatc": hatc, "motif": "#e0c98a", "s": 1.08, **STAND, **k})


def maid(x, y, n=0, **k):
    robe, coat, veil = [("#6f8aa0", None, "#f3a9c0"), ("#b5563a", "#e6cfa6", "#f7f3ea"), ("#5f8a7a", None, "#f0c25a"), ("#8f6a9a", "#f3e3b8", "#9cc7a6"), ("#c98f28", None, "#f7f3ea")][n % 5]
    return Person(x, y, robe, coat, "veil", female=True, **{"hatc": veil, "motif": "#fbf0dc", "step": 14, "s": 1.02, **STAND, **k})


def rider_(x, y, n=0, **k):
    """A horseman of the Khaqan."""
    robe, trousers, col, cl, hatc = [("#6f8aa0", WINE, "#8a5a3c", YELLOW, WINE), (WINE, "#4a5a8a", "#2b2630", TEAL, "#2b3a4a"), ("#c98f28", "#5b7a6a", "#e9e2d6", RED, "#5a2a52"), ("#5b7a6a", "#8a4f2c", "#b5703a", BLUE, ORANGE)][n % 4]
    return Horse(x, y, **{"s": .6, "col": col, "cloth": cl, "mane": mix(col, "#000000", .4), "robe": robe, "trousers": trousers, "hat": "cap", "hatc": hatc, "beard": "#241914" if n % 2 else None, "front": (98, -160), **k})


def dragon_flag(x, y, h=300, c=YELLOW, flip=1, seed=0, **k):
    """A flag with a little dragon."""
    a = flag(x, y, h, c, flip, 96, seed, **k)
    sign = P(cr([(24, 14), (40, -16), (62, 12), (82, -14), (104, 6)]), "none", INK, 11) + P(cr([(24, 14), (40, -16), (62, 12), (82, -14), (104, 6)]), "none", GREEN if c != GREEN else RED, 7) + C(106, 4, 8, GREEN if c != GREEN else RED, INK, 1.4) + C(108, 2, 2, "#fff")
    a.kids[0].add(Node(sign, size=1.3))
    return a


def silk(s=.6):
    """A letter on red silk."""
    return Node(cloth(cr([(-46, -60), (0, -64), (46, -58), (42, 0), (48, 60), (0, 56), (-46, 62), (-40, 0)], True), RED, "#f0d078", 40) + "".join(P(f"M-28 {-38 + i * 15}q8 -7 16 0t16 0t16 0t8 0", "none", "#fff6da", 3.4) for i in range(6)) + rect(-56, -68, 112, 11, GOLD, INK, 1.5) + rect(-56, 58, 112, 11, GOLD, INK, 1.5), s=s, size=1.4)


def bring(p, thing, *places):
    """The front hand goes to places (time, x, y), and what it holds stays upright. The first is the beginning."""
    if thing not in p.front.hand.kids:
        p.front.hand.add(thing)
    for i, (t, x, y) in enumerate(places):
        p.front.hold(t, x, y, .5 if i else .01)
        aim(p.front, thing, t if i else .01, 0, .5 if i else .01)


@lru_cache
def hills(n=0):
    """The same mountains for all places: by day, in warm colours, by night."""
    return far_hills(([ROCK[2], ROCK[4], ROCK[0]], [ROCK[1], ROCK[3]], more.NIGHT)[n], (410, 420, 430)[n], .35, (12, 34, 9)[n])


@lru_cache
def plain_(c1="#e2e4b8", c2="#b9c890", flowers=True, y=620):
    return meadow(y, c1, c2, flowers=flowers)


def lantern(x, y, s=1.3):
    return Node(pages.kc_lantern(0, 0), x, y, s=s, size=1.6, depth=.85).swing("r", 2.4, 3.1, x * .001 % 1)


@lru_cache
def court_(night=False):
    return tuple(hall(560, a=WINE, b="#d9a93a", bg="#f3e2c2", night=night, arch=(800, 330, 420)))


def khaqans(night=False):
    """The Khaqan's hall."""
    return [*court_(night), lantern(500, 200), lantern(1100, 200)]


@lru_cache
def rooms_():
    """The women's rooms of the painting, with the round window."""
    o = tiles(L, T, WIDE, 690, TEAL, "#c9824a", "#f3e6cc", 32) + rect(L, 58, WIDE, 60, WINE, GOLD, 2.4) + vine(L + 8, 88, L + WIDE - 8, 88, 21, GOLD, 82, "#e6c36a")
    view = rect(560, 80, 480, 480, lg("#5f8fd0", "#cfe0ea")) + cloud(840, 220, .7) + rocks([(540, 400), (660, 350), (780, 390), (920, 340), (1060, 390)], 110, 62) + P(cr([(520, 430), (800, 412), (1080, 430), (1080, 600), (520, 600)], True), "#b3d09a", INK, 1.2) + blossom(700, 520, 230, seed=8) + cypress(920, 510, 180) + cypress(966, 516, 140)
    o += C(800, 330, 218, "#a8322a", INK, 2) + C(800, 330, 206, "none", GOLD, 5) + clip(C2(800, 330, 198), view) + C(800, 330, 198, "none", INK, 1.6)
    o += rect(L, 504, WIDE, 56, WINE, INK, 1.6) + vine(L + 6, 532, L + WIDE - 6, 532, 19, GOLD, 80, "#e6c36a")
    return Node(o, depth=.8, size=.75), court_()[1]


def C2(x, y, r):
    return f"M{x - r} {y}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z"


def rooms():
    return [*rooms_(), lantern(420, 210), lantern(1180, 210), curtain(40, 1, 600, ROSE), curtain(1560, -1, 600, ROSE)]


SEAT_Y = 700


def bench():
    """The long throne for five; they sit at SEAT_Y - 14."""
    return Node(pages.kc_seat(-430, 0, 860), 800, SEAT_Y, size=1.1)


def five(s, only=None, **k):
    """The five girls on the long throne, the Khatun's daughter in the middle."""
    out = []
    for i, x in enumerate((465, 632, 800, 968, 1135)):
        hands = dict(front=((40, -62), (24, -74), (30, -52), (44, -90), (36, -60))[i], back=((-34, -56), (-28, -60), (6, -56), (-30, -58), (-36, -56))[i])
        q = 1 if i < 2 else -1
        g = princess(x, SEAT_Y - 14, seated=True, flip=-1, s=1.06, **hands) if i == 2 else sister(x, SEAT_Y - 14, i if i < 2 else i - 1, seated=True, flip=q, **hands)
        out.append(s.add(g))
    return out


def treasure(s):
    for x, c in ((465, "#1f3a8a"), (640, "#7a3b22"), (960, "#14504f"), (1135, WINE)):
        s.add(Node(more.box(0, 0, 92, 46, c) + "".join(C(-34 + j * 11, -74 - (j % 3) * 7, 7, (GOLD, RED, GREEN, "#fbf6ea")[j % 4], INK, 1) for j in range(7)), x, 806, size=1.3))


def carriage(x, y, s=1, **k):
    """The golden litter between two mules, and the princess in it."""
    a = litter(x, y, False, s=s, **k)
    lady_ = G(looks(-190, "diadem", None, True, "#f6d9bd", "#ecc65a", 1.12, "#241914", "#a8396b"), "translate(0 255)")
    bust_ = cloth(cr([(-58, 100), (-44, 70), (-14, 62), (18, 62), (48, 70), (62, 100)], True), ROSE, "#f0d078", 14)
    a.lady = Node(clip("M-80 -120H80V92H-80Z", bust_ + lady_), 0, -202, s=.94, size=1.3)
    a.hold.kids.insert(1, a.lady)
    a.hold.kids.insert(1, Node(P(archp(-62, -114, 124, 126), "#3a1c30", "none", 0), size=1))
    return a


def go(a, t, dur, x, period=1):
    """The litter moves on, and rocks a little."""
    a.to(t, dur, LINEAR, x=x)
    for m in a.mules:
        m.step(t, dur, period=period)
    a.hold.swing("r", 1.1, period, 0, t, t + dur).swing("y", 3, period / 2, 0, t, t + dur)


def mail(x, y, s=1):
    """The heavy armour on its stand."""
    d = cr([(-52, -150), (-24, -172), (24, -172), (52, -150), (44, -84), (50, -6), (0, 6), (-50, -6), (-42, -84)], True)
    return Node(cloth(d, "#a9b4c6", "#e6ecf2", 11, 1.8, "mail") + P("M-44 -84Q0 -74 44 -84", "none", GOLD, 9) + P("M-24 -172Q0 -150 24 -172", "none", GOLD, 6), x, y, s=s, size=1.4)


def iwan():
    """Anushirvan's hall."""
    return hall(560, a="#2b4fa0", b="#c98f28", bg="#f6e7cc")


def film():
    f = Film("khaqan-daughter", "#7c1f2c")
    persian = iwan()
    blue = rug(800, 640, 1040, 220, "#1a3277", "#5a2a52")
    red = rug(800, 640, 1040, 220, WINE, "#1f3a5a")
    seat_c = lambda x: seat(x, 742, "#1f3a5a", s=1.2)
    seat_a = lambda x: seat(x, 742, "#14504f", s=1.2)

    # the Khaqan looks for a friend
    s = f.shot(0, 0, .5)
    s.add(*khaqans(), red, seat_c(980))
    lord = s.add(khaqan(980, 697, flip=-1, **SIT))
    man = s.add(counsel(640, 842, 1, seated=True, s=1.06, front=(66, -92), back=(44, -60)))
    letter = Node(silk(.6).art, 726, 756, s=.62, size=1.4)
    s.add(letter)
    man.front.shake(.4, s.D, 9, .45)
    s.add(counsel(270, 818, 0), counsel(1300, 822, 3, flip=-1))
    lord.talk((.4, s.D - .4))
    lord.front.hold(.5, 96, -150, .5).hold(2.4, 60, -90, .6)
    s.add(thought(640, 300, anushirvan(0, 100, s=.8, front=(50, -130)), t=.5, s=.95))
    s.cam((0, 0, 40, 1.12), (s.D, -10, 40, 1.26))

    # two armies
    s = f.shot(0, .5, 1)
    s.add(sky("gold"), sun(800, 210), hills(0), plain_())
    for q, x0 in ((1, 0), (-1, 0)):
        for i in range(8):
            row, c = divmod(i, 4)
            x = 800 - q * (330 + c * 130 + row * 60)
            r = s.add((rider_ if q > 0 else knight)(x - q * 420, 700 + row * 62, i, s=.48 + row * .1, flip=q))
            r.front.hand.add(spear(230) if i % 3 else extra(more.banner(0, 0, 260, YELLOW if q > 0 else PURPLE), 0, 60))
            r.step(0, 2.6, x=x, period=.8 + row * .06)
    one = s.add(Horse(-140, 852, .78, 1, "#e9e2d6", WINE, "#b9ada0", "#d9a93a", "#3a2a5a", "cap", "#8d8478", hatc=WINE, motif="#f6dc8b"))
    one.step(0, 2.8, x=430, period=.85)
    two = s.add(Horse(1740, 852, .78, -1, "#3a3038", BLUE, "#17120f", BLUE, "#c98f28", "crown", "#4a3626"))
    two.step(0, 2.8, x=1170, period=.85)
    s.cam((0, 0, 30, 1.02), (s.D, 0, 60, 1.22))

    # do not make war
    s = f.shot(1, 0, 1)
    s.add(sky("dusk"), hills(0), Node(more.tent(1300, 760, 1.9, WINE, YELLOW), depth=.92, size=1), plain_("#d6d2ae", "#a9b080", False, 700), dragon_flag(250, 760, 360, RED), rug(820, 740, 860, 130, "#1f3a5a", WINE))
    lord = s.add(khaqan(1040, 830, flip=-1, s=1.24))
    sword_ = blade(150)
    lord.front.hand.add(sword_)
    lord.front.hold(0, 60, -218, .01).shake(.2, 1.2, 10, .5).hold(s.D - 2, 40, -92, .7)
    lord.head.to(s.D - 1.6, .6, r=8)
    man = s.add(counsel(560, 834, 0, s=1.18))
    man.talk((.1, s.D - .6))
    man.front.hold(.1, 84, -170, .4).hold(1.6, 90, -130, .5).hold(3, 50, -190, .5)
    man.back.hold(1.6, 60, -120, .5)
    s.cam((0, -20, 60, 1.26), (s.D, 0, 70, 1.46))

    # the armour that nobody could lift
    s = f.shot(1, 1, 2)
    h = s.at(0, .5)
    s.add(sky("day"), sun(300, 170), drift(150, 1, 700, 11), hills(0), plain_())
    for i in range(5):
        p = s.add(counsel(1130 + i * 96, 716 + i % 2 * 14, i, s=.8, flip=-1))
        p.front.hold(h + 1 + i * .1, 56, -196, .5)
        p.lean(h + 2.4 + i * .06, 14, .5)
    heavy = s.add(mail(700, 838, 1.1))
    strong = [s.add(soldier(560, 838, 0, s=1.16)), s.add(soldier(842, 838, 2, s=1.16, flip=-1))]
    for i, p in enumerate(strong):
        p.lean(.1, 18, .4)
        p.front.hold(.1, 108, -70, .4).shake(.5, h - .5, 6, .3)
        p.back.hold(.1, 86, -60, .4)
        p.lean(h - .4, -8, .3)
        p.front.hold(h - .4, 30, -90, .3)
        p.walk(h - .2, 1, x=(-120, 1760)[i], pace=.2)
        p.turn(h - .3, -p.at["sx"] / abs(p.at["sx"]))
    heavy.swing("r", 1.2, .3, 0, .5, h - .5)
    heavy.hide(h - .1, .2)
    hero = Horse(-420, 852, .86, 1, "#3a3038", BLUE, "#17120f", BLUE, "#c98f28", "crown", "#4a3626")
    armour(hero, "#a9b4c6")
    club = ox_mace(.9, 0)
    hero.front.hand.add(club)
    hero.front.hold(0, 84, -220, .01)
    aim(hero.front, club, .01, 10, .01)
    hero.front.shake(h, s.D, 12, .5)
    hero.gallop(h - .6, 2, x=760, ease=OUT)
    hero.rear(h + 1.5, stay=.3)
    s.add(hero)
    s.add(dustcloud(760, 850, 900, "#d9cfa088", 20, o=0).to(h, .4, o=1))
    s.cam((0, -100, 80, 1.3), (h - .3, -40, 70, 1.24), (s.D, 40, 40, 1.16))

    # he roars like a cloud
    s = f.shot(1, 2)
    h = s.at(0, .5)
    s.add(*khaqans(), red, seat_c(480))
    lord = s.add(khaqan(480, 697, **SIT))
    men = [s.add(counsel(1010 + i * 135, 826 + i % 2 * 16, i + 1, s=1.1, flip=-1)) for i in range(3)]
    men[0].talk((.1, h - .2))
    men[1].talk((h, s.D - .4))
    men[0].front.hold(.1, 80, -200, .4).shake(.6, h - .3, 14, .4).hold(h, 34, -110, .5)
    men[0].back.hold(.2, -60, -200, .4).hold(h, -26, -104, .5)
    men[1].front.hold(h, 40, -140, .5)
    angry = Node(None, kids=[Node(G(cloud(0, 0, 1, 1, "#7f8aa6", "#33406a"), "scale(1.5)"), -40, -56, size=1.2).swing("x", 6, .3), Node(P("M-8 0L-34 52L-10 46L-30 104L24 34L-2 40L16 0Z", "#f9d35c", INK, 1.8), 40, -16, size=1.4).swing("o", .5, .6), Node(P("M-8 0L-34 52L-10 46L-30 104L24 34L-2 40L16 0Z", "#f9d35c", INK, 1.8), -90, -10, s=.8, size=1.4).swing("o", .5, .7, .4)])
    warm = Node(None, o=0, kids=[Node(None, glow=[210, "#ffd99acc"]), anushirvan(-30, 100, s=.78, front=(60, -140), back=(-20, -112)), *[Node(P("M0 14C-26 -4 -20 -26 -6 -24Q0 -22 0 -14Q0 -22 6 -24C20 -26 26 -4 0 14Z", ROSE, INK, 1.4), 50 + i * 30, 10 - i * 34, s=.7 + i * .2, size=1.6).swing("y", 8, 1.6, i * .3) for i in range(3)]])
    s.add(thought(760, 290, angry.to(h - .3, .5, o=0), warm.to(h, .6, o=1), t=.1, s=1.05))
    lord.head.to(.6, .4, r=-8).to(h + .6, .6, r=4)
    lord.lean(.6, -5, .4).lean(h + .4, 0, .6)
    s.cam((0, 0, 30, 1.18), (h, 0, 30, 1.24), (s.D, -40, 40, 1.34))

    # better to be his family
    s = f.shot(2, 0, 1)
    a = .6
    s.add(*khaqans(), red, seat_c(620))
    lord = s.add(khaqan(620, 697, **SIT))
    pale = Node(C(1, -28, 25, "#e6dcae", x_='opacity=".34"'), o=0, size=1.4).to(.2, .8, o=1).to(a + 1.6, 1, o=0)
    lord.head.add(pale)
    lord.head.to(.2, .6, r=11).to(a, .5, r=0)
    lord.front.hold(.3, 26, -146, .6).hold(a + .2, 96, -150, .5).hold(a + 3, 60, -84, .6)
    lord.talk((a, s.D - 1.6))
    kin_ = [s.add(counsel(950 + i * 125, 826 + i % 2 * 14, (0, 4, 2)[i], s=1.1, flip=-1)) for i in range(3)]
    for i, p in enumerate(kin_):
        p.lean(.4 + i * .1, 9, .5).lean(a, 0, .4)
        p.nod(a + 2 + i * .2, 10, .4)
        p.turn(s.D - 1.5 + i * .1, 1)
        p.walk(s.D - 1.4 + i * .1, 1.6, x=1350 + i * 125, pace=.34)
    s.add(thought(1030, 305, sister(-50, 96, 0, s=.7), sister(46, 96, 2, s=.7, flip=-1), t=a + 1.6, s=.86).to(s.D - 1.7, .5, o=0))
    s.cam((0, -140, 70, 1.6), (a, -90, 50, 1.34), (s.D, 40, 40, 1.16))

    # glad, but careful
    s = f.shot(2, 1, 2)
    a = 2.7
    s.add(*persian, blue, seat_a(560))
    host = s.add(anushirvan(560, 697, **SIT))
    note = silk(.55)
    bring(host, note, (0, 78, -130), (a - .8, 56, -86))
    note.hide(a - .3, .2)
    host.head.to(.8, .5, r=-5).to(1.9, .5, r=5)
    host.back.hold(1.9, 2, -146, .5).hold(a, -50, -72, .4)
    man = s.add(mehran(1350, 830, flip=-1))
    man.walk(.1, 1.7, x=880, pace=.55)
    man.lean(1.9, 14, .4)
    host.front.hold(a + .1, 92, -170, .5)
    s.add(noble(1230, 820, 1, flip=-1), noble(1360, 830, 3, flip=-1))
    s.cam((0, -110, 60, 1.4), (a, -60, 40, 1.24), (s.D, -20, 40, 1.34))

    # find the queen's own daughter
    s = f.shot(2, 2)
    m = 2.7
    s.add(sky("dawn"), sun(330, 200), drift(150, 1, 700, 10), hills(1), plain_(), trees(("cypress", 130, 700, 320), ("blossom", 1440, 700, 340), depth=.8))
    host = s.add(anushirvan(420, 830, s=1.18, front=(80, -150)))
    host.talk((.2, m + .6))
    host.front.hold(.2, 92, -160, .5).hold(m, 60, -218, .6).shake(m + .6, s.D, 10, .6)
    man = s.add(mehran_rides(840, 850))
    man.head.to(.3, .5, r=9).to(m, .5, r=-3)
    man.front.hold(m - .3, 70, -210, .5).hold(m + 1, 108, -110, .5)
    man.step(m, s.D - m, x=1420, period=.85)
    for i in range(3):
        r = s.add(knight(1010 + i * 170, 716 + i % 2 * 20, i, s=.5))
        r.front.hand.add(spear(220) if i else extra(more.banner(0, 0, 250, PURPLE), 0, 60))
        r.step(m, s.D - m, x=1600 + i * 170, period=.8)
    s.add(thought(690, 250, khatun(-52, 98, s=.7), princess(46, 98, s=.62, flip=-1), t=.6, s=.86).to(m + .8, .6, o=0))
    s.cam((0, -110, 50, 1.26), (m, -60, 50, 1.2), (s.D, 90, 40, 1.14))

    # five daughters
    s = f.shot(3, 0, 2)
    a = s.at(1)
    s.add(*rooms(), red)
    for i, (x, y) in enumerate(((330, 806), (470, 822), (1260, 822), (1400, 806))):
        g = s.add(sister(x, y, i, flip=1 if x < 800 else -1, s=1.04))
        g.nod(1 + i * .4, 8, .5)
        g.front.hold(1 + i * .3, 52, -150 + i % 2 * 24, .6).hold(3 + i * .2, 30, -110, .6)
    mum = s.add(khatun(700, 826, s=1.14))
    child = s.add(princess(890, 830, flip=-1, s=1.1))
    mum.front.hold(1.8, 92, -160, .6)
    child.head.to(1.8, .6, r=7)
    child.front.hold(2, 60, -120, .6)
    lord = s.add(khaqan(1700, 836, flip=-1))
    lord.walk(a - 1.4, 1.8, x=1075, pace=.4)
    lord.head.to(a + .6, .5, r=6)
    lord.front.hold(a + 1, 26, -146, .7)
    child.turn(a + .8, 1)
    s.nodes.insert(s.nodes.index(child), Node(None, 890, 690, glow=[190, "#fff0c0cc"], o=0).to(a, .8, o=1))
    s.cam((0, 0, 40, 1.08), (a - .4, 20, 60, 1.3), (s.D, 150, 60, 1.6))

    # in the evening
    s = f.shot(3, 2)
    s.add(*khaqans(True), red, candle(1120, 700, 1.1), candle(450, 690, 1))
    s.wash("#120d2a", (0, .22), (s.D, .3))
    lord = s.add(khaqan(690, 832, s=1.2))
    wife_ = s.add(khatun(920, 832, flip=-1, s=1.16))
    lord.lean(.1, 9, .4)
    lord.talk((.2, s.D - .5))
    lord.front.hold(.2, 74, -190, .4)
    wife_.lean(.5, 6, .5)
    wife_.nod(2, 10, .5)
    wife_.front.hold(s.D - 1.6, 30, -150, .5)
    s.add(thought(1130, 390, sister(-40, 96, 1, s=.72), Node(P("M-30 0H22M4 -16L26 0L4 16", "none", INK, 10) + P("M-30 0H22M4 -16L26 0L4 16", "none", GOLD, 6), 50, 10, size=1.6), t=1, s=.86))
    s.cam((0, 0, 60, 1.3), (s.D, 10, 60, 1.5))

    # five girls in a row
    s = f.shot(4, 0, 2)
    s.add(*rooms(), bench())
    row = five(s)
    treasure(s)
    s.add(red)
    s.nodes.insert(-1 - 4 - 5 - 1, s.nodes.pop())
    for i, g in enumerate(row):
        if i != 2:
            g.head.to(.6 + i * .25, .5, r=-5).to(2 + i * .25, .5, r=2)
            g.front.hold(1 + i * .3, 60, -110, .6).hold(3.2 + i * .2, 40, -62, .6)
    row[2].head.at["r"] = 9
    man = s.add(mehran(60, 846, s=1.2))
    man.walk(0, 2.6, x=250, pace=.6)
    man.head.to(2.6, .5, r=-6)
    s.cam((0, -190, 60, 1.3), (s.at(1), -40, 60, 1.34), (s.D, 150, 60, 1.28))

    # like the new moon above a cypress
    s = f.shot(4, 2, 3)
    h = s.at(0, .6)
    s.add(*rooms(), bench())
    vision = Node(None, o=0, kids=[Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#2a4a8c")), size=.3), twinkle(), Node(cypress(0, 0, 420), 800, 690, size=1), Node(None, 850, 210, kids=[Node(None, glow=[190, "#e6ecff88"]), Node(P("M10 -44A46 46 0 1 0 44 20A38 38 0 0 1 10 -44Z", "#fdf3cf", GOLD, 2), size=2)])])
    row = five(s)
    treasure(s)
    s.nodes[-4 - 5:-4 - 5] = [vision.to(h - .3, 1, o=.96)]
    for i in (0, 1, 3, 4):
        row[i].to(h - .3, .8, o=0)
    girl_ = row[2]
    girl_.head.at["r"] = 10
    girl_.head.to(1.6, .7, r=3)
    girl_.front.hold(2.6, 30, -150, .7).hold(4.6, 26, -60, .8)
    girl_.head.to(h + 1, .8, r=-3)
    s.cam((0, 0, 10, 1.7), (h, 0, 0, 2.1), (s.D, 0, -40, 1.5))

    # I choose this one
    s = f.shot(4, 3, 6)
    a, b = s.at(1), s.at(2)
    s.add(*rooms(), red, bench())
    row = five(s)
    treasure(s)
    man = s.add(mehran(655, 866, s=1.16))
    s.add(counsel(250, 836, 1, s=1.1))
    man.front.hold(.1, 16, -150, .5).hold(a - .2, 104, -150, .5).hold(b + .2, 90, -100, .5).hold(b + 1.6, 104, -150, .5)
    man.head.to(.2, .5, r=6).to(a - .2, .4, r=-5)
    man.talk((a, b - .2), (b, s.D - .3))
    row[2].head.to(a + .3, .6, r=-6)
    row[2].front.hold(a + .5, 26, -120, .5)
    for i in (0, 1, 3, 4):
        row[i].head.to(a + .5, .5, r=9)
    s.cam((0, -130, 60, 1.26), (a, -60, 60, 1.34), (s.D, 0, 60, 1.42))

    # not ready for a throne
    s = f.shot(4, 6, 8)
    s.add(*rooms(), red)
    lady_ = s.add(khatun(640, 834, s=1.24))
    man = s.add(mehran(980, 834, flip=-1, s=1.22))
    lady_.talk((.1, s.D - .7))
    lady_.front.hold(.1, 88, -196, .3).shake(.5, s.D - .8, 14, .35)
    lady_.back.hold(.2, -60, -160, .4)
    lady_.lean(.1, 9, .3)
    man.lean(.4, -5, .4)
    man.head.swing("r", 5, .9, 0, 1.2, s.D)
    s.add(counsel(1310, 822, 3, flip=-1))
    s.cam((0, -40, 70, 1.44), (s.D, -10, 70, 1.6))

    # or I will go home
    s = f.shot(4, 8)
    h = s.at(0, .55)
    s.add(*khaqans(), red, seat_c(520))
    lord = s.add(khaqan(520, 697, **SIT))
    s.add(khatun(330, 822, s=1.08))
    man = s.add(mehran(860, 834, flip=-1, s=1.2))
    man.talk((.1, s.D - .3))
    man.front.hold(.1, 90, -150, .4).hold(h, 40, -200, .4)
    man.back.hold(h, -84, -150, .4)
    man.turn(h + .1, 1)
    man.walk(h + .3, s.D - h - .3, x=1130, pace=.42)
    lord.front.hold(h + .4, 100, -160, .4)
    lord.lean(h + .4, 9, .4)
    s.cam((0, 0, 60, 1.36), (s.D, 60, 60, 1.26))

    # the stars
    s = f.shot(5, 0, 2)
    a = s.at(1)
    b = a + .7
    s.add(sky("night"), twinkle(40), moonlight(330, 170), hills(2))
    s.add(Node(rect(L, 690, WIDE, 400, "#8a7a9a", INK, 2) + merlons(L, 690, WIDE, "#3a2a5a", 46) + tiles(L, 700, WIDE, 46, "#3a2a5a", WINE, "#c9b8c9", 26) + "".join(P(f"M{L} {770 + i * 40}H{L + WIDE}", "none", "#6a5a7a", 1.6) for i in range(8)), depth=.95, size=.75))
    old, young_ = s.add(stargazer(470, 842, 0, s=1.2), stargazer(660, 834, 1, s=1.1))
    disc = astrolabe()
    old.front.hand.add(disc)
    old.front.hold(.1, 60, -216, .5).hold(b, 90, -170, .6)
    old.head.to(.2, .5, r=-10).to(a, .5, r=0)
    young_.front.hold(.3, 76, -220, .5).shake(1, a, 10, .8).hold(a, 34, -110, .5)
    young_.head.to(.2, .5, r=-10)
    lord = s.add(khaqan(1110, 836, flip=-1, s=1.18))
    lord.head.at["r"] = 11
    lord.head.to(b + 1, .6, r=-7)
    old.talk((a, s.D - .4))
    points = [(640, 330), (730, 230), (850, 190), (970, 240), (1040, 350), (840, 340)]
    for i, (x, y) in enumerate(points):
        s.add(Node(flower(0, 0, 9, "#fff3c4", "#fff", 5), x, y, o=0, size=2, depth=.3).to(.6 + i * .25, .3, o=1).swing("s", .16, 1.3, i * .2))
    s.add(Node(P("M" + "L".join(f"{x} {y}" for x, y in points) + "Z", "none", "#f0d078", 2.4, .8), o=0, depth=.3, size=1).to(2.2, .8, o=1))
    prince_ = Node(None, 840, 420, s=.9, o=0, depth=.3, kids=[Node(None, glow=[210, "#fff0b0aa"]), Person(0, 40, "#2f7a56", "#f0c25a", "crown", None, s=.72, motif="#f0d078", front=(44, -130), back=(-44, -130))]).to(b + .5, 1, o=1)
    s.add(prince_)
    s.cam((0, -60, 10, 1.1), (a, 0, 20, 1.18), (s.D, 20, -10, 1.3))

    # the truth
    s = f.shot(5, 2, 3)
    s.add(*khaqans(), red, seat_c(640))
    lord = s.add(khaqan(640, 697, **SIT))
    lady_ = s.add(khatun(420, 826, s=1.12))
    man = s.add(mehran(1080, 832, flip=-1, s=1.18))
    girl_ = s.add(princess(1560, 830, True, flip=-1, s=1.12))
    girl_.walk(.8, 1.9, x=850, pace=.5)
    lord.talk((.2, 1.6), (2.6, s.D - 1))
    lord.head.to(.2, .4, r=-6)
    lord.front.hold(.2, 80, -190, .5).hold(2.6, 106, -140, .5)
    lord.back.hold(.2, -70, -170, .5).hold(2.6, -54, -70, .5)
    lady_.head.to(.6, .4, r=-8)
    lady_.hold.swing("y", -4, .4, 0, .8, 2.4)
    lady_.talk((.8, 2.4))
    lady_.front.hold(.8, 30, -146, .4).hold(3, 80, -140, .5)
    man.lean(2.9, 15, .5).lean(4, 0, .5)
    girl_.head.to(3, .5, r=7)
    s.add(petals(800, 180, 1400, 22))
    s.cam((0, -90, 40, 1.3), (s.D, 30, 50, 1.24))

    # the golden litter
    s = f.shot(5, 3, 4)
    s.add(sky("day"), sun(1270, 180), drift(150, 1, 300, 10), hills(0), plain_(), trees(("cypress", 90, 710, 330), ("blossom", 1480, 700, 360), depth=.8))
    for i in range(2):
        e = s.add(elephant(1010 - i * 760, 742, .78, cl=(WINE, BLUE)[i], top=more.box(0, -196, 130, 60, ("#7a3b22", TEAL)[i])))
        e.walk(0, s.D, x=e.at["x"] + 300)
    for i in range(7):
        g = s.add(maid(300 - i * 170, 764 + i % 2 * 12, i, s=.84))
        g.front.hand.add(extra(P("M0 30V-120", "none", INK, 5) + P("M0 -118H52L40 -100L52 -82H0Z", (RED, YELLOW, GREEN, ROSE, BLUE)[i % 5], INK, 1.4), 0, 0))
        g.front.hold(0, 48, -150, .01)
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
        g.walk(0, s.D, x=g.at["x"] + 420, pace=.5)
    lord = s.add(Horse(1130, 846, .74, 1, "#e9e2d6", WINE, "#b9ada0", "#d9a93a", "#3a2a5a", "cap", "#8d8478", hatc=WINE, motif="#f6dc8b"))
    lord.step(0, s.D, x=1480, period=1)
    ship = s.add(carriage(520, 856, 1.05))
    go(ship, 0, s.D, 890)
    s.add(petals(800, 180, 1500, 22))
    s.cam((0, -100, 50, 1.12), (s.D, 90, 70, 1.3))

    # at the Oxus
    s = f.shot(5, 4)
    a, h = s.at(1), s.at(1, .5)
    s.add(sky("dusk"), sun(1240, 250), hills(0), Node(P(cr([(900, 560), (1200, 540), (1600, 548), (L + WIDE + 40, 540), (L + WIDE + 40, 620), (900, 610)], True), "#b7bb8c", INK, 1.6) + cypress(1500, 560, 150) + blossom(1330, 566, 150, seed=4), depth=.85, size=1), water(590, 330, "#a3a9cf", "#6d74a8", depth=.95))
    s.add(Node(P(cr([(L, 700), (100, 690), (420, 706), (600, 760), (640, 840), (620, 1000), (L, 1010)], True), lg("#dcd2a0", "#a9a878"), INK, 2) + field(L, 740, 560, 960, 80, .9), size=1))
    boat_ = Boat(780, 790, .84, sail="#f3e3b8")
    boat_.deck.add(princess(-90, -40, True, flip=-1, s=.86), mehran(70, -40, s=.9))
    boat_.to(1, h + .4, SOFT, x=1290, y=640, s=.42)
    s.nodes.insert(-1, boat_)
    boat_.deck.kids[0].front.hold(1.2, 70, -200, .5).shake(1.8, h, 14, .6)
    lord = s.add(khaqan(330, 838, s=1.22))
    lord.front.hold(.6, 70, -210, .6).shake(1.4, a, 12, .7).hold(a + .6, 24, -120, .8)
    lord.head.to(a, .6, r=4)
    tears(lord, a + .3, s.D)
    lord.turn(h + 1, -1)
    lord.head.to(h + 1.2, .6, r=13)
    lord.walk(h + 1.6, s.D - h - 1.6, x=110, pace=.8)
    s.add(Horse(90, 800, .6, 1, "#e9e2d6", WINE, "#b9ada0"))
    s.nodes.insert(-2, s.nodes.pop())
    s.cam((0, -40, 40, 1.12), (a, -60, 40, 1.18), (h, -120, 50, 1.3), (s.D, -260, 80, 1.56))

    # every town was decorated
    s = f.shot(6, 0, 1)
    a = .8
    town = "".join(more.castle(x, 690, w, h_, c, d, win=((x + 30, 600, 70, 110, ""),), top=t_) for x, w, h_, c, d, t_ in ((-220, 330, 330, TEAL, ORANGE, BLUE), (150, 280, 270, ROSE, GREEN, TEAL), (1160, 290, 280, GREEN, ORANGE, ROSE), (1490, 340, 340, BLUE, RED, TEAL)))
    s.add(sky("day"), drift(150, 1, 600, 10), hills(1), Node(town, depth=.85, size=.9), plain_("#ecdcb0", "#d9c08a", False, 680))
    for x0, x1, y in ((110, 520, 330), (460, 830, 300), (800, 1180, 300), (1130, 1500, 330)):
        way = [(x0, y), ((x0 + x1) / 2, y + 70), (x1, y)]
        s.add(Node(P(cr(way), "none", INK, 3) + "".join(P(f"M{X - 13:.0f} {Y:.0f}h26l-13 32Z", (RED, YELLOW, GREEN, BLUE, ROSE)[i % 5], INK, 1.2) for i, (X, Y) in enumerate(sample(way, 9))), size=1.1, depth=.88, wave=[5, .5, 1.9, 0, 1, 0]))
    for i, x in enumerate((180, 330, 1270, 1420)):
        p = s.add((maid if i % 2 else noble)(x, 742 + i % 2 * 10, i, s=.84, flip=1 if x < 800 else -1))
        p.front.hold(.3 + i * .15, 64, -212, .4).shake(1, s.D, 14, .5)
        p.hold.swing("y", -8, .5, i * .2, .4, s.D)
    ship = s.add(carriage(330, 812, .9))
    go(ship, 0, s.D, 980)
    ride = s.add(mehran_rides(860, 806, s=.66))
    ride.step(0, s.D, x=1460, period=1)
    for i, (kind_, x) in enumerate((("harp", 250), ("drum", 1290), ("drum", 1420))):
        if kind_ == "harp":
            p = s.add(harper(x, 868, 1, s=1.1))
            play(p, a, s.D)
        else:
            p = s.add(with_drum(noble(x, 868, i + 2, s=1.06, flip=-1)))
            p.front.shake(.4, s.D, 24, .4)
            p.back.shake(.4, s.D, 20, .4)
    s.add(gems(800, 60, 1500, 230, 60, o=0).to(a - .4, .4, o=1), Node(None, 800, 120, o=0, dust=dict(n=50, box=[-760, -60, 760, 40], vy=90, sway=26, life=4.6, size=[4, 9], colors=["#e8923acc", "#f2b13ccc", "#d9562baa"])).to(a - .2, .5, o=1))
    s.cam((0, -110, 30, 1.1), (s.D, 90, 50, 1.2))

    # the king looks into the litter
    s = f.shot(6, 1, 3)
    a = s.at(1)
    s.add(sky("dawn"), sun(330, 190), hills(0), plain_(), Node(more.tent(-10, 740, 1.3, BLUE, YELLOW), depth=.9, size=1))
    ship = carriage(1010, 850, 1.5)
    s.add(Node(None, 1010, 540, glow=[330, "#fff0c0dd"], o=0).to(a, .8, o=1), ship)
    host = s.add(anushirvan(300, 838, s=1.24))
    host.walk(0, 1.6, x=720, pace=.45)
    host.lean(1.8, 9, .5)
    host.front.hold(1.8, 96, -170, .5).hold(a + 2.2, 40, -150, .7)
    host.back.hold(a + 2.2, 24, -150, .7)
    host.head.to(1.8, .5, r=-4).to(a + 2.6, .6, r=-9)
    host.talk((a + 2.6, s.D - .8))
    ship.lady.swing("r", 2, 3)
    s.add(petals(900, 160, 1300, 24, o=0).to(a, .8, o=1))
    s.cam((0, -40, 40, 1.16), (a, 150, 50, 1.5), (a + 2.4, 180, 125, 2.05), (s.D, 100, 60, 1.6))

    # not one bow had to be strung
    s = f.shot(6, 3, 4)
    s.add(sky("gold"), sun(1230, 230), hills(1), plain_())
    for q in (1, -1):
        for i in range(5):
            r = s.add((knight if q > 0 else rider_)(800 + q * (120 + i * 150), 706 + i % 2 * 24, i, s=.5, flip=q))
            r.front.hand.add(spear(220) if i % 2 else extra(more.banner(0, 0, 250, PURPLE if q > 0 else YELLOW), 0, 60))
            r.step(0, s.D, x=800 + q * (470 + i * 170), period=.9)
    man = s.add(Person(760, 796, GREEN, None, "helmet", "#241914", seated=True, s=1.2, front=(70, -90), back=(30, -60)))
    slack = Node(P(cr([(0, -120), (26, -80), (10, -30), (4, 0), (10, 30), (26, 80), (0, 120)]), "none", INK, 11) + P(cr([(0, -120), (26, -80), (10, -30), (4, 0), (10, 30), (26, 80), (0, 120)]), "none", "#a8562a", 7) + P(cr([(0, -120), (-30, -70), (-14, -10), (-40, 40), (-20, 100)]), "none", "#fbf6ea", 2.6), 870, 688, r=14, size=1.5)
    s.add(slack.to(1.4, 1, r=78, x=900, y=786))
    man.front.hold(1.4, 96, -40, .9).hold(3, 40, -120, .6)
    man.back.hold(3, -50, -80, .6)
    man.head.to(1, .5, r=7).to(3, .6, r=-6)
    s.add(Node(P(cr([(-16, 0), (-20, -50), (0, -60), (20, -50), (16, 0)], True), RED, INK, 1.6) + "".join(P(f"M{x} -56V-84M{x - 5} -86l5 -14l5 14Z", "#f7f3ea", INK, 1.4) for x in (-10, 0, 10)), 590, 798, r=-20, size=1.4))
    s.cam((0, 0, 40, 1.1), (s.D, 0, 80, 1.36))

    # not even an ant
    s = f.shot(6, 4)
    h = s.at(0, .5)
    s.add(sky("dawn"), sun(1220, 230), drift(150, 1, 300, 9), hills(0), plain_(), trees(("cypress", 200, 720, 390), ("blossom", 1430, 730, 420), depth=.85))
    host = s.add(anushirvan(700, 806, seated=True, s=1.34, front=(56, -80), back=(-40, -70)))
    host.front.hold(.3, 66, -196, .8).hold(h + 1.4, 78, -60, .8)
    host.back.hold(.3, 40, -190, .8).hold(h + 1.4, -44, -66, .8)
    host.head.to(.3, .6, r=-9).to(h + 1.2, .8, r=12)
    host.talk((.3, h + .6), (h + 1.6, s.D - 2.4))
    ant = P("M-7 0Q-12 -6 -17 -2Q-19 4 -13 5Q-8 5 -7 0ZM-7 0Q-2 -5 3 0Q-2 4 -7 0ZM3 0Q8 -6 12 -1Q10 4 3 0Z", "#33201a", INK, 1) + P("M-5 1l-5 9M-2 2v9M1 1l5 9M11 -3l5 -7M12 -2l8 -4", "none", INK, 1.6)
    for i in range(4):
        n = s.add(Node(ant + (P("M-6 -14q6 -7 12 0q-3 8 -10 6Z", "#7fae5a", "#2f6239", 1) if i % 2 == 0 else ""), 1100 + i * 66, 772 + i % 2 * 6, s=1.7, sx=-1, size=3))
        n.to(0, s.D, LINEAR, x=865 + i * 66).swing("y", 1.4, .24, i * .3)
    s.add(petals(900, 160, 1400, 20))
    s.cam((0, -40, 50, 1.2), (h, -10, 60, 1.3), (h + 2.4, 130, 165, 2), (s.D, 140, 170, 2.1))
    return f
