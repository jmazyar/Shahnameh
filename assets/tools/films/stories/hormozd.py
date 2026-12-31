"""Hormozd, whom his father taught justice, and the wise men whom he feared."""
import random
from cast import *
from chess import wise
from ferdowsi_son import pen
from kalila import hoard
from manuchehr import later
from rostam_born import bed, quilt
from sets import *
from shapur_rome import cell
from shirin import carry, tears
from shoemaker import Scales
from stage import Film

STAND = dict(front=(30, -110), back=(-26, -106))
SIT = dict(seated=True, front=(56, -80), back=(-54, -70))
PLAIN = dict(hat="none", motif=None, sash="#7d6a52")
COURT = dict(a="#1f6f78", b="#c98f28", bg="#f0e4d0")


def father(x, y, **k):
    """Anushirvan, with hair as white as camphor."""
    return Person(x, y, "#8a2433", "#c98f28", "crown", "#f7f3ea", **{"motif": "#fff0c0", "hair": "#f7f3ea", "s": 1.14, **STAND, **k})


def hormozd(x, y, hat="crown", **k):
    return Person(x, y, "#1f3f4a", "#7a559c", hat, "#4a3626", **{"motif": "#e6bf73", "s": 1.14, **STAND, **k})


def scribe(x, y, free=False, **k):
    """Old Izad-Goshasp, in prison in undyed cloth."""
    if free:
        return Person(x, y, "#f3efe2", "#1f6f78", "turban", "#f7f3ea", **{"hatc": "#d9762b", "s": 1.1, **STAND, **k})
    return Person(x, y, "#c2ad86", None, beard="#f7f3ea", **{"hair": "#f7f3ea", "s": 1.12, **PLAIN, **STAND, **k})


def priest(x, y, turban=True, **k):
    return Person(x, y, "#c98f28", "#fbf6ea", "turban" if turban else "none", "#f7f3ea", **{"hatc": "#fbf6ea", "hair": "#f7f3ea", "motif": "#d9c08a", "sash": "#c4382f", "s": 1.12, **STAND, **k})


def bahram(x, y, free=True, **k):
    """The nobleman Bahram."""
    if free:
        return Person(x, y, "#2b4fa0", "#d9762b", "turban", "#241914", **{"hatc": "#2f7a56", "s": 1.12, **STAND, **k})
    return Person(x, y, "#a99878", None, beard="#241914", **{"s": 1.12, **PLAIN, **STAND, **k})


def simah(x, y, **k):
    """Simah-Borzin."""
    return Person(x, y, "#f0c25a", "#2f7a56", "turban", "#8d8478", **{"hatc": "#a8396b", "s": 1.12, **STAND, **k})


def khosrow(x, y, **k):
    return Person(x, y, "#e8b84a", None, "diadem", None, **{"motif": "#c4382f", "s": 1, **STAND, **k})


def farmer(x, y, n=0, **k):
    robe, hat, beard = (("#8a5a3c", "#2f7a56", "#8d8478"), ("#5d7d5a", "#c4382f", "#241914"), ("#a8703f", "#2b4fa0", None))[n % 3]
    return Person(x, y, robe, None, "cap", beard, **{"hatc": hat, "motif": "#c9a77a", "s": 1.06, **STAND, **k})


def black(x, y, **k):
    """Khosrow's young horse."""
    return Horse(x, y, **{"s": .74, "col": "#26222c", "cloth": "#c4382f", "mane": "#0f0c14", **k})


def brown(x, y, **k):
    """The king on his horse."""
    return Horse(x, y, **{"s": .8, "col": "#e9e2d6", "cloth": "#7a559c", "mane": "#b9ada0", "robe": "#7a559c", "trousers": "#1f3f4a", "hat": "crown", "beard": "#4a3626", "motif": "#e6bf73", "front": (96, -70), **k})


def silk(s=1, **k):
    """The white silk with the father's writing; its upper edge is at y = 0."""
    o = P("M-92 0Q-86 70 -94 140Q-92 180 -90 210H90Q92 180 94 140Q86 70 92 0Z", "#fffdf6", INK, 1.8)
    o += "".join(P(cr([(-66 + j * 34, 34 + i * 27), (-54 + j * 34, 26 + i * 27), (-44 + j * 34, 36 + i * 27), (-36 + j * 34, 28 + i * 27)]), "none", "#2a2348", 3) + (C(-52 + j * 34, 42 + i * 27, 1.9, "#2a2348") if (i + j) % 2 else "") for i in range(6) for j in range(4))
    return Node(o + rect(-102, -9, 204, 14, GOLD, INK, 1.6), s=s, size=1.6 * max(1, s), **k)


def chest(x, y, s=1, **k):
    """The plain black chest; .lid opens."""
    art = rect(-90, -84, 180, 84, "#241d2a", INK, 2) + rect(-81, -75, 162, 66, "none", "#6f6478", 1.8) + "".join(rect(a, -84, 13, 84, "#5d6472", INK, 1.2) for a in (-58, 45)) + rect(-12, -78, 24, 24, GOLD, INK, 1.5) + C(0, -66, 4, INK)
    c = Node(None, x, y, s=s, **k)
    c.lid = Node(P("M0 0H180L168 -36Q90 -56 12 -36Z", "#3a3040", INK, 2) + rect(32, -46, 13, 46, "#5d6472", INK, 1.2) + rect(135, -46, 13, 46, "#5d6472", INK, 1.2), -90, -84, size=1.4 * max(1, s))
    return c.add(Node(P("M-86 -84H86L78 -96H-78Z", "#7c1f2c", INK, 1.2), size=1.3), c.lid, Node(art, size=1.4 * max(1, s)))


def morsel():
    """A golden bowl."""
    return Node(P("M-34 -14H34Q28 14 10 18H-10Q-28 14 -34 -14Z", GOLD, INK, 1.7) + P("M-34 -14A34 8 0 1 0 34 -14A34 8 0 1 0 -34 -14Z", "#7a5a34", INK, 1.4) + vine(-22, 2, 22, 2, 6, "#8a2433", 24), size=1.6)


def bread():
    return Node(P("M-26 0Q0 -22 26 0Q0 14 -26 0Z", "#d9a34a", INK, 1.5) + P("M-10 -6l5 7M4 -8l5 7", "none", "#8a5a3c", 1.6), size=1.7)


def board(x, y, w=300):
    """A low table with dishes."""
    o = P(f"M{-w / 2} -46H{w / 2}L{w / 2 + 14} -30H{-w / 2 - 14}Z", "#a8562a", INK, 1.8) + rect(-w / 2 - 14, -30, w + 28, 14, "#7a3b22", INK, 1.6) + P(f"M{-w / 2 + 10} -16V8M{w / 2 - 10} -16V8", "none", INK, 13) + P(f"M{-w / 2 + 10} -16V7M{w / 2 - 10} -16V7", "none", "#8a5a3c", 9)
    return Node(o + G(scenes.fruit(0, 0), f"translate({-w * .32} -50) scale(.9)") + G(scenes.ewer(0, 0), f"translate({w * .36} -46) scale(.8)"), x, y, size=1.3)


def wheat(x0, x1, y, h=120, n=40, seed=3, depth=1, c=("#e6bf55", "#d9a93a", "#c9982f"), **k):
    """A strip of ripe corn that moves in the wind."""
    r = random.Random(seed)
    out = Node(None, 0, 0, depth=depth, **k)
    per = 10
    for g in range(math.ceil(n / per)):
        X = x0 + (x1 - x0) * g * per / n
        o = ""
        for i in range(per):
            a, t = (x1 - x0) / n * i + r.uniform(-6, 6), h * r.uniform(.82, 1.06)
            b, q = r.uniform(-8, 14), c[(i + g) % 3]
            o += P(f"M{a:.0f} 0Q{a:.0f} {-t * .6:.0f} {a + b:.0f} {-t:.0f}", "none", mix(q, "#6f8a3a", .3), 3.4)
            o += "".join(P(f"M{a + b:.1f} {-t + j * 7:.1f}q{e * 11} -3 {e * 9} -14q{-e * 10} 3 {-e * 9} 14Z", q, "#8a6414", .9) for j in range(4) for e in (-1, 1)) + P(f"M{a + b:.0f} {-t:.0f}l2 -16", "none", "#a87c22", 1.6)
        out.add(Node(o, X, y, size=1.1, wave=[9, .7, 2.3, g * .11 % 1, 1, 0]))
    return out


def grapes(x, y, s=1, c="#a9c94a"):
    return G("".join(C(a, b, 7, c, "#4f7d2a", 1.2) + C(a - 2, b - 2, 1.8, "#eef6c4") for a, b in ((-13, 0), (0, -2), (13, 0), (-7, 11), (7, 11), (0, 21))), f"translate({x} {y}) scale({s})")


def leaf(x, y, r, s=1):
    return G(P("M0 14L-4 4L-18 8L-13 -4L-20 -12L-8 -13L0 -24L8 -13L20 -12L13 -4L18 8L4 4Z", "#5f9a4a", "#2f6239", 1.3) + P("M0 12V-16M0 0L-13 -8M0 0L13 -8", "none", "#a9cf8c", 1), f"translate({x} {y}) rotate({r}) scale({s})")


def vines(x, y, n=3, seed=1):
    """A row of vines on their posts, full of green grapes."""
    r, o = random.Random(seed), ""
    for i in range(n + 1):
        o += P(f"M{i * 220} 8V-262", "none", INK, 12) + P(f"M{i * 220} 7V-262", "none", "#a8743f", 8)
    o += P(f"M-20 -244H{n * 220 + 20}M-20 -170H{n * 220 + 20}", "none", INK, 8) + P(f"M-20 -244H{n * 220 + 20}M-20 -170H{n * 220 + 20}", "none", "#b98f5a", 5)
    for i in range(n):
        X = i * 220 + 110
        o += P(rib([(X, 6), (X - 14, -70), (X + 12, -130), (X - 6, -190), (X + 4, -244)], [11, 9, 8, 7, 4], 20), "#7a4a2a", INK, 1.6)
        o += P(cr([(X, -190), (X - 50, -232), (X - 104, -246)]), "none", "#7a4a2a", 5) + P(cr([(X, -190), (X + 50, -230), (X + 104, -246)]), "none", "#7a4a2a", 5)
        o += "".join(grapes(X + a, -206 + r.uniform(-8, 30), 1.05) for a in (-86, -46, 40, 84)) + grapes(X - 16, -120, .9)
        o += "".join(leaf(X + r.uniform(-112, 112), r.uniform(-268, -212), r.uniform(-60, 60), r.uniform(.9, 1.4)) for _ in range(17)) + "".join(leaf(X + r.uniform(-50, 50), r.uniform(-170, -120), r.uniform(-60, 60), 1) for _ in range(4))
    return Node(o, x, y, size=1.1)


def belt():
    """The golden belt with a jewel in every link."""
    o = P(cr([(-78, -8), (-40, 12), (0, 18), (40, 12), (78, -8)]), "none", INK, 17) + P(cr([(-78, -8), (-40, 12), (0, 18), (40, 12), (78, -8)]), "none", GOLD, 13)
    return Node(o + "".join(C(a, b, 6, c, INK, 1.2) for a, b, c in ((-66, -2, "#c4382f"), (-44, 10, "#1f6f78"), (-22, 16, "#c4382f"), (0, 18, "#2b4fa0"), (22, 16, "#c4382f"), (44, 10, "#1f6f78"), (66, -2, "#c4382f"))), size=1.8)


def prize(x, y, s=1.4, **k):
    return Node(crown(0, 0, s), x, y, size=1.8, **k)


def film():
    f = Film("hormozd", "#23495f")
    court = hall(560, **COURT)
    court_night = hall(560, night=True, **COURT)
    old_court = hall(560, a="#2b4fa0", b="#d9762b", bg="#f6e7cc")
    old_night = hall(560, a="#2b4fa0", b="#d9762b", bg="#f6e7cc", night=True)
    room, _ = cell(True)
    land = [far_hills(None, 420, .35, 9), meadow(610, "#e3e6b8", "#b9d09a")]

    # who will be kind to the poor?
    s = f.shot(0, 0, 3)
    s.add(*old_night, rug(800, 640, 1000, 210, "#8a2433", "#1a3277"), seat(900, 742, "#8a2433", s=1.2), candle(1200, 740, 1.2))
    a = s.at(1)
    old = s.add(father(900, 696, s=1.2, flip=-1, **SIT))
    old.head.to(.4, .8, r=9).to(a, .6, r=-3)
    old.front.hold(.6, 34, -150, .8).hold(a, 92, -124, .7)
    old.talk((a, s.D - .5))
    poor = [Person(-60, 92, "#a89a84", None, "none", "#8d8478", s=.66, hair="#8d8478", motif=None, sash="#7d6a52", front=(52, -128)), Person(56, 96, "#8f9a84", None, "none", None, s=.48, motif=None, sash="#7d6a52", flip=-1, front=(46, -120))]
    s.add(thought(560, 300, *poor, t=a - .2, s=1))
    s.cam((0, 60, 53, 1.12), (a, 0, 66, 1.17), (s.D, -40, 66, 1.17))

    # six sons
    s = f.shot(0, 3)
    s.add(*old_court, rug(800, 660, 1240, 190, "#14504f", "#7c1f2c"))
    sons = [("#c4382f", None, "#241914"), ("#2f7a56", "#f0c25a", None), ("#2b4fa0", None, None), ("#d9762b", "#5d5580", None), ("#a8396b", "#e6bf73", None)]
    for i, (c, d, b) in enumerate(sons):
        x = (330, 500, 1010, 1170, 1330)[i]
        p = s.add(Person(x, 770, c, d, "diadem", b, s=(1.06, 1.02, .98, .92, .84)[i], flip=1 if x < 760 else -1, **STAND))
        p.head.to(1 + i * .1, .5, r=5)
    young = s.add(hormozd(750, 776, "diadem"))
    young.walk(.8, 1.3, y=838, pace=.4, s=1.24)
    young.front.hold(2.2, 20, -140, .6)
    young.nod(2.6, 12, .5)
    s.cam((0, 0, 44, 1.1), (s.D, -30, 110, 1.34))

    # question after question
    s = f.shot(1, 0, 1)
    s.add(*old_night, rug(800, 650, 1160, 200, "#8a2433", "#1a3277"))
    sage = s.add(wise(560, 832, front=(30, -110)))
    s.add(seat(960, 742, "#1f6f78", s=.96))
    young = s.add(hormozd(960, 705, "diadem", flip=-1, s=1.12, **SIT))
    n = s.D
    sage.talk((.4, n - .8))
    for i in range(4):
        sage.front.hold(.4 + i * n * .22, (88, 70, 90, 74)[i], (-150, -190, -130, -176)[i], .6)
    for i, x in enumerate((420, 1130, 1290)):
        c = candle(x, 700, 1.1)
        for part in c.kids:
            part.at["o"] = 0
            part.to(1 + i * n * .22, .4, o=1)
        s.add(c)
    for i, (x, q) in enumerate(((200, 1), (330, 1), (1240, -1), (1390, -1))):
        p = s.add(noble(x, 822 + (i % 2) * 14, i, flip=q, s=1.02))
        p.head.to(n * .4 + i * .3, 1.2, r=15)
        if i % 2:
            p.head.shut(n * .55 + i * .2)
    s.wash("#120f2a", (0, 0), (n, .2))
    s.cam((0, -40, 57, 1.14), (n, 0, 80, 1.22))

    # from an unjust king it is best to run away
    s = f.shot(1, 1, 3)
    s.add(*old_night, rug(800, 650, 1000, 200, "#8a2433", "#1a3277"), candle(1230, 720, 1.2), seat(960, 742, "#1f6f78", s=.96))
    a = s.at(1)
    sage = s.add(wise(400, 832))
    young = s.add(hormozd(930, 826, "diadem", flip=-1, s=1.2))
    young.at["y"] = 760
    young.to(0, .6, y=826)
    young.talk((.7, s.D - .4))
    young.front.hold(.6, 60, -140, .5).hold(a, 92, -156, .5)
    young.back.hold(a, -70, -130, .5)
    way = Node(P(cr([(-150, 96), (-60, 82), (20, 92), (150, 78), (150, 118), (-150, 118)], True), "#e2bd8c", INK, 1.4) + G(more.castle(0, 0, 130, 120, "#5a2a34", "#7a3b22"), "translate(20 84)"), size=1.3)
    flee = [Person(-20 - i * 52, 104 + i % 2 * 5, c, None, h, None, s=.42, flip=-1, motif=None, hatc="#7a5a34") for i, (c, h) in enumerate((("#8a7a5a", "cap"), ("#6f7d8a", "none")))]
    s.add(thought(640, 292, way, *flee, t=a - .2, s=.94))
    for p in flee:
        p.walk(a, 4, x=p.at["x"] - 40, pace=.4)
    sage.nod(a + 1.4, 12, .5)
    s.cam((0, 60, 53, 1.12), (s.D, -20, 66, 1.17))

    # the crown and the letter
    s = f.shot(1, 3, 5)
    s.add(*old_court, rug(800, 640, 1000, 210, "#8a2433", "#1a3277"), seat(700, 742, "#8a2433", s=1.2))
    a = s.at(1)
    old = s.add(father(700, 696, s=1.2, **SIT))
    old.talk((.3, a - .2), (a + 1.2, s.D - .6))
    old.front.hold(.2, 90, -130, .5).hold(a, 78, -80, .6)
    old.front.shake(a + .6, s.D - .8, 7, .4)
    desk_ = Node(P("M-70 -46H70L82 0H-82Z", "#a8562a", INK, 1.8) + vine(-62, -22, 62, -22, 11, GOLD, 40) + rect(-52, -56, 104, 10, "#fffdf6", INK, 1.4), 880, 834, size=1.4, o=0)
    s.add(desk_.show(a, .5))
    q = old.front.hand.add(later(pen(), a, .3)).kids[-1]
    old.head.to(a + .4, .5, r=9)
    young = s.add(hormozd(1110, 832, "diadem", flip=-1))
    prince = s.add(hormozd(1110, 832, "crown", flip=-1, o=0))
    gift = s.add(prize(820, 560))
    gift.to(.5, 1.1, x=1108, y=832 - 1.14 * 254).to(1.6, .1, o=0)
    young.hide(1.6, .1)
    prince.show(1.55, .1)
    for p in (young, prince):
        p.lean(.4, 10, .6).lean(2.2, 0, .5)
    prince.front.hold(2.2, 20, -146, .6)
    s.add(thought(800, 270, wise(-60, 98, s=.54), noble(58, 98, 4, s=.52, flip=-1), t=a + .8, s=.95))
    s.cam((0, 60, 53, 1.12), (a, 0, 66, 1.17), (s.D, -40, 66, 1.17))

    # a year later
    s = f.shot(1, 5)
    s.add(*old_night, rug(800, 640, 1000, 210, "#5a2a34", "#1a3277"), seat(800, 742, "#8a2433", s=1.2), petals(800, 300, 900, 12))
    s.add(Node(None, 800, 560, glow=[210, "#fff0b066"]).to(.4, s.D - .5, o=.2), Node(cloth(cr([(-56, -18), (0, -30), (56, -18), (52, 14), (-52, 14)], True), "#c4382f", GOLD, 16), 800, 676, size=1.4), prize(800, 650))
    s.wash("#120f2a", (0, .12), (s.D, .4))
    s.cam((0, 0, 142, 1.5), (s.D, 0, 100, 1.3))

    # he ruled well, then he grew hard
    s = f.shot(2, 0, 2)
    s.add(*court, rug(800, 640, 1100, 220, "#3a2a5a", "#7c1f2c"), seat(800, 742, "#1f3f4a", s=1.24))
    a = s.at(1)
    ruler = s.add(hormozd(800, 695, s=1.22, **SIT))
    ruler.front.hold(.3, 88, -130, .6).hold(a + .4, 66, -84, .5)
    ruler.talk((.3, a - .4))
    ruler.back.hold(a + .4, -66, -84, .5)
    ruler.head.to(a, .6, r=-6)
    for i, (x, q) in enumerate(((300, 1), (450, 1), (1150, -1), (1300, -1))):
        p = s.add((noble if i % 3 else farmer)(x, 820 + (i % 2) * 18, i, flip=q))
        p.front.hold(.4 + i * .1, 70, -170, .5).hold(a + .3, 26, -112, .6)
        p.lean(a + .5 + i * .1, 14, .6)
        p.head.to(a + .5, .6, r=9)
    s.wash("#2a0f1e", (0, 0), (a, 0), (s.D, .36))
    s.cam((0, 0, 57, 1.14), (a, 0, 69, 1.18), (s.D, 0, 142, 1.5))

    # the men whom his father had loved
    s = f.shot(2, 2, 3)
    s.add(*court, rug(800, 650, 1160, 200, "#3a2a5a", "#7c1f2c"))
    ruler = s.add(hormozd(1290, 846, s=1.3, flip=-1))
    ruler.front.hold(.4, 24, -156, .6)
    ruler.head.swing("r", 5, 2, 0, .4, s.D)
    ruler.turn(s.D - 1.1, 1)
    elders = [scribe(430, 800, True), priest(580, 818), simah(730, 804, flip=-1), bahram(860, 816, flip=-1)]
    for i, p in enumerate(elders):
        s.add(p)
        p.talk((.3 + i * .8, 1.3 + i * .8))
        p.front.hold(.3 + i * .7, 70, -146, .5)
    s.wash("#2a0f1e", (0, .16), (s.D, .3))
    s.cam((0, -60, 74, 1.2), (s.D, 90, 85, 1.24))

    # to prison
    s = f.shot(2, 3, 4)
    s.add(*room)
    old = s.add(scribe(1210, 640, flip=-1, s=1))
    guard = [s.add(soldier(1320, 660, 1, flip=-1, s=.98)), s.add(soldier(1090, 660, 2, flip=1, s=.98))]
    guard[1].turn(.1, -1)
    old.head.to(.2, .5, r=12)
    old.walk(0, 2.4, x=700, y=800, pace=.5, s=1.12)
    guard[1].walk(0, 2.2, x=560, y=780, pace=.45)
    guard[0].walk(0, 2.2, x=870, y=770, pace=.45)
    guard[1].turn(2.5, 1)
    for i, p in enumerate(guard):
        p.walk(2.9 + i * .2, 1.6, x=1230, y=600, pace=.36, s=.8)
        p.hide(4.3 + i * .2, .2)
    guard[0].turn(2.8, 1)
    old.turn(3, 1)
    old.front.hold(3.1, 66, -150, .5).hold(4.6, 26, -108, .7)
    old.head.to(3, .4, r=0).to(4.6, .7, r=14)
    s.wash("#14102a", (0, .2), (s.D, .4))
    s.cam((0, 160, 74, 1.2), (3, -20, 85, 1.24), (s.D, -40, 123, 1.4))

    # his friend is hungry
    s = f.shot(2, 4, 5)
    s.add(*hall(560, a="#8fb0cf", b="#c98f28", bg="#f7f3ea", night=True), rug(800, 660, 900, 180, "#1f6f78", "#7c1f2c"), candle(1160, 720, 1.2))
    good = s.add(priest(860, 832, s=1.18, flip=-1))
    man = s.add(farmer(330, 836, 1))
    man.walk(0, .9, x=600, pace=.3)
    man.talk((.8, s.D - .6))
    man.front.hold(.8, 80, -160, .4)
    good.front.hold(1.6, 22, -144, .6).shake(1.8, s.D, 7, .3)
    good.head.to(1.6, .5, r=10)
    sad = scribe(0, 90, s=.78, seated=True, front=(30, -70), back=(20, -66))
    sad.head.at["r"] = 14
    s.add(thought(760, 290, sad, t=.9, s=.95))
    s.cam((0, -40, 53, 1.12), (s.D, 20, 66, 1.17))

    # two old friends
    s = f.shot(2, 5)
    s.add(*room)
    lamp = candle(1120, 806, 1)
    old = s.add(scribe(640, 806, s=1.16))
    good = s.add(priest(1240, 650, flip=-1, s=.95))
    loaf = bread()
    good.front.hand.add(loaf)
    carry(good, loaf, 0, 64, -112, .01)
    good.front.shake(.1, 1.7, 5, .3)
    good.walk(0, 2, x=850, y=812, pace=.42, s=1.16)
    old.front.hold(1, 80, -150, .5)
    s.add(later(bread(), 2.4, .2))
    s.nodes[-1].at.update(x=1010, y=818)
    loaf.to(2.4, .2, o=0)
    s.add(lamp)
    good.to(2.6, .6, x=806)
    old.to(2.6, .6, x=654)
    old.front.hold(2.6, 74, -128, .6)
    good.front.hold(2.6, 74, -134, .6)
    old.back.hold(2.7, 60, -112, .6)
    good.back.hold(2.7, 58, -116, .6)
    for p in (old, good):
        p.lean(2.7, 5, .7)
        p.head.to(2.9, .7, r=9)
        p.head.shut(3.4)
        tears(p, 3.3, s.D)
    s.wash("#14102a", (0, .3), (s.D, .16))
    s.cam((0, 90, 74, 1.2), (2.6, 0, 110, 1.34), (s.D, -90, 159, 1.6))

    # a spy
    s = f.shot(3, 0, 1)
    s.add(*court_night, rug(800, 640, 1000, 220, "#3a2a5a", "#7c1f2c"), seat(960, 742, "#1f3f4a", s=1.2), candle(1250, 720, 1.1))
    ruler = s.add(hormozd(960, 696, s=1.2, flip=-1, **SIT))
    spy = s.add(Person(200, 834, "#33304a", "#4a3a5a", "cap", "#241914", s=1.08, hatc="#1b1720", **STAND))
    spy.walk(0, 1.2, x=730, pace=.3)
    spy.lean(1.2, 14, .4)
    spy.front.hold(1.2, 74, -184, .4)
    spy.talk((1.3, s.D - .8))
    ruler.head.to(1.3, .4, r=8).to(s.D - 1, .4, r=-5)
    ruler.back.hold(s.D - 1.2, -80, -120, .4)
    ruler.front.hold(s.D - 1.2, 96, -120, .4)
    home = Node(P("M-110 96V-20H110V96Z", "#d9b48c", INK, 1.6) + rect(-124, -34, 248, 18, "#a8743f", INK, 1.4) + P(archp(-36, 96, 72, 92), "#2a1a2e", INK, 1.6) + rect(-92, 10, 34, 34, "#f6dfa4", INK, 1.4) + rect(58, 10, 34, 34, "#f6dfa4", INK, 1.4), size=1.3)
    s.add(thought(520, 280, home, t=s.D * .55, s=.95))
    s.wash("#120f2a", (0, .16), (s.D, .4))
    s.cam((0, 40, 50, 1.12), (s.D, 0, 66, 1.17))

    # at the king's table
    s = f.shot(3, 1, 3)
    s.add(*court, rug(800, 660, 1160, 190, "#3a2a5a", "#7c1f2c"))
    a = s.at(1)
    cook = s.add(farmer(1150, 770, 2, flip=-1, s=1))
    good = s.add(priest(540, 806, s=1.2, seated=True, front=(50, -76), back=(-44, -64)))
    ruler = s.add(hormozd(1030, 806, s=1.24, flip=-1, **SIT))
    s.add(board(785, 830, 270))
    dish = s.add(morsel())
    dish.at.update(x=1080, y=640)
    cook.front.hold(0, 60, -110, .01)
    dish.to(.9, .9, x=800, y=766)
    cook.front.hold(.9, 96, -100, .6).hold(2, 30, -108, .5)
    cook.walk(2.3, 1.4, x=1560, pace=.4)
    cook.turn(2.2, 1)
    ruler.front.hold(a - .6, 104, -80, .5).hold(a + .2, 108, -120, .6)
    bite = ruler.front.hand.add(later(Node(C(0, 0, 8, "#c98f4a", INK, 1.3) + C(5, -4, 5, "#e6c36a", INK, 1), 0, 8, size=2), a - .1, .1))
    ruler.talk((a, s.D - .4))
    ruler.lean(a, 9, .5)
    good.head.to(2, .6, r=9)
    good.back.hold(a, 26, -96, .6)
    good.front.hold(a + .5, 56, -124, .5)
    good.lean(a + .4, -7, .5)
    s.cam((0, 0, 63, 1.16), (a, 0, 110, 1.34), (s.D, 10, 135, 1.46))

    # the king had commanded
    s = f.shot(3, 3, 4)
    s.add(*court, rug(800, 660, 1160, 190, "#3a2a5a", "#7c1f2c"))
    good = s.add(priest(640, 822, s=1.44, seated=True, front=(56, -84), back=(-44, -64)))
    s.add(board(930, 850, 300))
    dish = s.add(morsel())
    dish.at.update(x=935, y=780, s=1.2)
    good.head.at["r"] = 10
    good.head.shut(1.2, 2.4)
    good.head.to(2.4, .6, r=-6)
    good.front.hold(.4, 24, -120, .7).hold(2.8, 66, -92, .8)
    good.back.hold(.4, 8, -112, .7)
    good.nod(s.D - 1.2, 14, .6, back=False)
    s.add(hormozd(1220, 836, s=1.44, flip=-1, seated=True, front=(70, -80), back=(-54, -70)))
    s.wash("#120f2a", (0, .06), (s.D, .5))
    s.cam((0, 0, 85, 1.24), (s.D, -110, 152, 1.56))

    # before a judge who makes us equal
    s = f.shot(3, 4, 5)
    s.add(*hall(560, a="#8fb0cf", b="#c98f28", bg="#f7f3ea", night=True), rug(800, 680, 900, 160, "#1f6f78", "#7c1f2c"), candle(1130, 740, 1.2))
    a = s.D * .6
    s.add(bed(640, 810, 470, "#1f6f78"))
    good = s.add(priest(600, 760, s=1.14, turban=False, seated=True, front=(46, -70), back=(-40, -60)))
    s.add(quilt(650, 768, 400, 74, "#2f7a56"))
    good.talk((.6, s.D - .5))
    good.lean(0, -8, .1)
    good.front.hold(.5, 78, -170, .8).hold(a, 98, -130, .6)
    tears(good, 1, s.D)
    man = s.add(noble(930, 832, 1, flip=-1, s=1.12))
    man.head.to(.8, .8, r=12)
    man.front.hold(a, 14, -186, .6)
    man.lean(.8, 8, .8)
    tears(man, a + .4, s.D)
    pans = Scales(0, 96, 1.02)
    for q, who in ((pans.left, priest(0, 74, s=.34)), (pans.right, hormozd(0, 74, s=.34, flip=-1))):
        q.kids.clear() if q is pans.left else None
        q.add(who)
    pans.tip(0, 9, .01).tip(1.8, 0, 1.6)
    s.add(Node(None, 790, 250, glow=[260, "#fff6d0aa"]), thought(790, 280, pans, t=.7, s=.96))
    s.wash("#120f2a", (0, .12), (s.D, .2))
    s.cam((0, -80, 53, 1.12), (s.D, 0, 66, 1.17))

    # too late
    s = f.shot(3, 5)
    s.add(*court_night, rug(800, 640, 1000, 220, "#3a2a5a", "#7c1f2c"), seat(1000, 742, "#1f3f4a", s=1.2))
    ruler = s.add(hormozd(1000, 696, s=1.2, flip=-1, **SIT))
    man = s.add(noble(600, 832, 1, s=1.1))
    man.head.at["r"] = 13
    tears(man, 0, 2.4)
    man.talk((0, 1.4))
    man.turn(2, -1)
    man.walk(2.3, 2, x=60, pace=.45)
    ruler.front.hold(1, 22, -150, .7)
    ruler.back.hold(1.4, -34, -76, .7)
    ruler.lean(1.6, 11, 1).lean(3.2, 15, .8)
    ruler.head.to(1.6, .9, r=16)
    s.wash("#120f2a", (0, .2), (s.D, .5))
    s.cam((0, -40, 74, 1.2), (s.D, 100, 142, 1.5))

    # speak against him
    s = f.shot(4, 0, 2)
    s.add(*court_night, rug(800, 640, 1000, 220, "#3a2a5a", "#7c1f2c"), candle(420, 740, 1.2))
    a = s.at(1)
    ruler = s.add(hormozd(980, 836, s=1.24, flip=-1))
    lord = s.add(bahram(690, 836, seated=True, s=1.2, front=(46, -76), back=(30, -70)))
    lord.head.at["r"] = -8
    ruler.front.hold(.2, 24, -150, .4).hold(a, 92, -150, .4)
    ruler.walk(.2, 1.2, x=900, pace=.4)
    ruler.talk((a - .2, s.D - .2))
    ruler.lean(a, 13, .5)
    lord.front.hold(a + .8, 18, -100, .5)
    s.wash("#120f2a", (0, .34), (s.D, .3))
    s.cam((0, 0, 53, 1.12), (s.D, -10, 66, 1.17))

    # a black chest
    s = f.shot(4, 2, 3)
    s.add(*court_night, rug(800, 640, 1000, 220, "#3a2a5a", "#7c1f2c"), seat(1040, 742, "#1f3f4a", s=1.2), candle(1290, 730, 1.1))
    ruler = s.add(hormozd(1040, 696, s=1.2, flip=-1, **SIT))
    lord = s.add(bahram(610, 832, False, s=1.16))
    s.add(soldier(420, 822, 1, s=1.02))
    lord.talk((.3, s.D - .4))
    lord.front.hold(.3, 88, -150, .5)
    lord.back.hold(.8, 60, -120, .5)
    ruler.head.to(.8, .5, r=8)
    s.add(thought(780, 280, chest(0, 80, .8), t=.7, s=.95))
    s.wash("#120f2a", (0, .26), (s.D, .24))
    s.cam((0, -40, 50, 1.12), (s.D, 0, 66, 1.17))

    # the father's writing
    s = f.shot(4, 3, 5)
    s.add(*court_night, rug(800, 660, 1200, 190, "#3a2a5a", "#7c1f2c"), candle(330, 800, 1.5), candle(1270, 800, 1.5))
    a = s.at(1)
    trunk_ = s.add(chest(800, 838, 1.4))
    trunk_.lid.to(.2, .8, OUT, r=-74)
    s.add(Node(None, 800, 420, glow=[330, "#fff6d066"], o=0).to(.8, .8, o=1))
    page = silk(1.5, x=800, y=690, sy=.04, o=0)
    s.nodes.insert(s.nodes.index(trunk_), page)
    page.to(.9, .15, o=1).to(1, 1.6, OUT, y=270).to(1.5, 1.4, OUT, sy=1.5)
    page.swing("r", 1.2, 3.4, 0)
    shades = Node(None, o=0, depth=.8)
    for i, x in enumerate((150, 330, 1270, 1450)):
        shades.add(Node(rider_shade(), x, 520 + i % 2 * 26, s=.34, sx=1 if x < 800 else -1, size=1).swing("y", 5, .8, i * .23))
    s.add(shades.to(a, 1.2, o=.85))
    s.wash("#120f2a", (0, .12), (a, .12), (s.D, .28))
    s.cam((0, 0, 60, 1.14), (a, 0, 100, 1.3), (s.D, 0, 69, 1.18))

    # no wise man is left
    s = f.shot(4, 5)
    s.add(*court_night, rug(800, 640, 1000, 220, "#3a2a5a", "#7c1f2c"), seat(800, 742, "#1f3f4a", s=1.2))
    a = s.at(1)
    ruler = s.add(hormozd(800, 696, s=1.2, front=(44, -112), back=(-40, -108), seated=True))
    page = s.add(silk(.5, x=800, y=596))
    ruler.head.at["r"] = 12
    ruler.head.to(.8, .4, r=-4).to(a, .8, r=14)
    page.to(a - .3, .8, IN, y=790, r=24, x=850)
    ruler.front.hold(a - .3, 62, -84, .6)
    ruler.back.hold(a - .3, -58, -80, .6)
    ghosts = [scribe(270, 822, True), priest(420, 836), simah(1180, 836, flip=-1), bahram(1330, 822, flip=-1)]
    for i, p in enumerate(ghosts):
        p.at["o"] = .55
        s.add(p.hide(a + .3 + i * .5, 1.1))
    s.wash("#0d1a47", (0, .2), (s.D, .5))
    s.cam((0, 0, 142, 1.5), (a, 0, 74, 1.2), (s.D, 0, 50, 1.12))

    # justice in every land
    s = f.shot(5, 0, 3)
    a = s.at(1)
    s.add(sky("dawn"), sun(1250, 190), drift(170, 1, 300, 12), *land, Node(more.house(1240, 700, 230, 170) + more.house(1010, 690, 170, 130), depth=.8, size=.9), trees(("cypress", 940, 720, 270), ("blossom", 180, 730, 300)))
    s.add(wheat(620, 1700, 780, 110, 60, 3, .95))
    ruler = s.add(brown(-120, 838, s=.8))
    ruler.step(0, a + .6, x=360, period=.9)
    ruler.front.hold(a, 100, -150, .5)
    crier = s.add(Person(700, 842, "#c4382f", "#f0c25a", "turban", "#241914", s=1.16, hatc="#1f6f78", **STAND))
    crier.front.hold(a - .5, 60, -206, .4)
    crier.back.hold(a - .4, 26, -188, .4)
    crier.talk((a, s.D - .2))
    crier.lean(a, -5, .4)
    for i, x in enumerate((960, 1110, 1260)):
        p = s.add(farmer(x, 846 + i % 2 * 8, i, flip=-1))
        p.lean(.9 + i * .2, 18, .6).lean(a + .6, 0, .5)
        p.front.hold(a + .9 + i * .2, 66, -170, .5)
    s.cam((0, -60, 57, 1.14), (s.D, 40, 85, 1.24))

    # a black horse in the corn
    s = f.shot(5, 3, 5)
    a = s.at(1)
    s.add(sky("day"), sun(320, 180), drift(170, 1, 700, 12), *land, trees(("cypress", 1320, 720, 270), ("blossom", 1450, 740, 300)))
    s.add(wheat(500, 1760, 730, 100, 64, 5, .95), wheat(470, 1760, 790, 110, 64, 6))
    wild = s.add(black(-160, 836))
    wild.gallop(0, 2.2, x=840, period=.46)
    wild.rear(2.4, -20, .4, .3)
    s.add(wheat(560, 1760, 862, 96, 60, 7))
    man = s.add(farmer(1250, 846, 0, flip=-1, s=1.12))
    man.front.hold(1.2, 66, -210, .3)
    man.back.hold(1.2, -66, -206, .3)
    man.front.shake(1.5, a + 1, 16, .4)
    man.talk((1.3, a))
    boy = s.add(khosrow(-60, 846, s=1.12))
    boy.walk(a - .4, 1.5, x=360, pace=.26)
    boy.front.hold(a + 1.1, 84, -160, .4)
    boy.back.hold(a + 1.4, 14, -188, .4)
    boy.talk((a + 1.2, s.D - .3))
    s.cam((0, -20, 57, 1.14), (a, 10, 69, 1.18), (s.D, 10, 80, 1.22))

    # and Khosrow had to pay
    s = f.shot(5, 5)
    s.add(sky("gold"), *land, wheat(760, 1760, 730, 100, 50, 5, .95), wheat(820, 1760, 800, 110, 46, 6))
    boy = s.add(khosrow(560, 838, s=1.2))
    man = s.add(farmer(960, 842, 0, flip=-1, s=1.2))
    s.add(Node(hoard("#7a3b22", 140, 66, "#dfe7ee"), 770, 852, size=1.4))
    boy.front.hold(.1, 88, -130, .4)
    boy.nod(.6, 10, .5)
    r = random.Random(2)
    for i in range(16):
        t = .5 + i * (s.D - 1.6) / 16
        s.add(Node(C(0, 0, 8, "#dfe7ee", INK, 1.1) + C(0, 0, 4.4, "none", "#8793a3", 1.2), 664, 690, o=0, size=1.8).to(t, .05, o=1).to(t, .42, IN, x=740 + r.uniform(0, 60), y=780).to(t + .43, .04, o=0))
    boy.front.shake(.5, s.D - 1, 9, .4)
    man.front.hold(.8, 20, -140, .6)
    man.lean(s.D - 1.4, 13, .6)
    s.cam((0, 0, 85, 1.24), (s.D, -10, 119, 1.38))

    # the farmers bless him
    s = f.shot(6, 0, 1)
    s.add(sky("gold"), *land, wheat(-240, 1760, 720, 90, 100, 9, .9))
    ruler = s.add(brown(420, 832, s=.82))
    ruler.step(0, s.D, x=760, period=.9)
    ruler.front.hold(.4, 100, -160, .5)
    for i, x in enumerate((200, 1080, 1230, 1380)):
        p = s.add(farmer(x, 848 - i % 2 * 12, i, flip=1 if x < 500 else -1))
        p.front.hold(.1 + i * .1, 62, -206, .4).shake(.4, s.D, 14, .5)
        p.back.hold(.2 + i * .1, -60, -200, .4)
        p.talk((.3, s.D - .3))
    s.cam((0, 0, 63, 1.16), (s.D, 30, 85, 1.24))

    # enemies from every side
    s = f.shot(6, 1)
    s.add(sky("storm"), drift(150, 1.2, 200, 20, c="#8f98ae", c2="#4a5470"), drift(230, .9, 1100, 16, -1, c="#8f98ae", c2="#4a5470"), far_hills(more.NIGHT, 440, .35, 9), meadow(620, "#9fae92", "#6f8a74"))
    for i in range(12):
        left = i < 6
        x = (-60 + i * 74) if left else (1660 - (i - 6) * 74)
        k = s.add(knight(x, 650 + (i % 3) * 26, i, s=.32 + (i % 3) * .03, flip=1 if left else -1))
        k.front.hand.add(spear(200))
        k.step(0, s.D, x=x + (110 if left else -110), period=.9)
    s.add(flag(120, 660, 210, "#33304a", 1, 90, 1).to(0, s.D, LINEAR, x=230), flag(1480, 660, 210, "#8a2433", -1, 90, 2).to(0, s.D, LINEAR, x=1370))
    wall = rect(L, 730, WIDE, 400, "#c9b79a", INK, 2) + "".join(P(f"M{L + i * 90 + (j % 2) * 45} {730 + j * 40}v40M{L} {730 + j * 40}H{L + WIDE}", "none", "#8f7a5a", 1.4) for j in range(8) for i in range(24))
    s.add(Node(wall, size=.9), Node(merlons(L, 734, WIDE, "#8a7656", 60), size=.9))
    ruler = s.add(hormozd(800, 850, s=1.24))
    ruler.head.to(.6, .5, r=-6)
    ruler.turn(1.6, -1)
    ruler.front.hold(1.7, 60, -180, .5)
    ruler.turn(3.2, 1)
    ruler.front.hold(3.4, 22, -146, .7)
    ruler.head.to(4, .8, r=13)
    b = s.D * .56
    for i, p in enumerate((scribe(400, 846, True), priest(540, 852), simah(1060, 852, flip=-1), bahram(1200, 846, flip=-1))):
        p.at["o"] = 0
        s.add(p.to(b + i * .1, .7, o=.5).to(b + 1.6 + i * .2, 1, o=0))
    s.wash("#1b2038", (0, .12), (s.D, .34))
    s.cam((0, 0, 50, 1.12), (b, 0, 85, 1.24), (s.D, 0, 110, 1.34))
    return f


def rider_shade():
    """A dark rider with a spear, far away."""
    o = scenes.horse(0, 0, 1, "#2a2348", 1, "#2a2348", "#2a2348")[0] + rib_man()
    import re
    return re.sub(r'fill="(?!none)[^"]*"', 'fill="#2a2348"', re.sub(r'stroke="[^"]*"', 'stroke="#2a2348"', o))


def rib_man():
    return P(cr([(-34, -40), (-30, -150), (0, -176), (30, -150), (36, -40)], True), "#2a2348") + C(2, -206, 28, "#2a2348") + P("M96 90L60 -330", "none", INK, 9)
