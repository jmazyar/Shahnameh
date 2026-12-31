"""Nushzad, the king's son who chose the faith of his mother."""
from bahram_chubin import flies
from bandui import bishop as old_bishop
from bozorgmehr import anushirvan
from cast import *
from dara import canvas
from houman import armour
from manuchehr import later
from rostam_born import bed, quilt
from rostam_farrokhzad import desk, reed
from sets import *
from shirin import carry
from stage import Film
from zarir import golden_mace

BLUE, RED, WHITE = "#2b4fa0", "#c4382f", "#fbf7ef"
STAND = dict(front=(30, -110), back=(-26, -106))
CROSS = "M-5 -20H5V-6H18V4H5V26H-5V4H-18V-6H-5Z"
DUSTY = ("#f0dcb4", "#dcbb86")
CORAL = [("#f6dfe6", "#d99ab0", "#8a4a6b"), ("#e9e0f3", "#a992cc", "#5f4a8c"), ("#faeac4", "#dfb566", "#9a6a30")]


def cross(s=1, c=WHITE):
    return G(P(CROSS, c, INK, 1.3), f"scale({s})")


def helm(p):
    """Puts the Roman helmet with the red crest on someone; it is p.helm."""
    o = P(cr([(-28, 2), (-40, -24), (-26, -54), (4, -66), (32, -54), (40, -34), (30, -36), (6, -44), (-16, -34), (-22, -14)], True), RED, INK, 1.6)
    o += "".join(P(f"M{math.cos(a) * 27 + 2:.1f} {-14 + math.sin(a) * 27:.1f}L{math.cos(a) * 42 + 2:.1f} {-16 + math.sin(a) * 46:.1f}", "none", "#7d1f14", 1.4) for a in [math.pi * (1 + k * .083) for k in range(11)])
    o += P("M-22 4C-28 -22 -14 -40 4 -40C22 -40 30 -20 24 0Q2 -10 -22 4Z", "#e2b04a", INK, 1.6) + P("M-24 5Q2 -10 26 0L36 6Q4 -2 -24 13Z", GOLD, INK, 1.4) + P(cr([(-22, 6), (-10, 4), (-9, 22), (-4, 36), (-14, 34), (-21, 20)], True), GOLD, INK, 1.3) + C(2, -18, 5, RED, INK, 1)
    p.helm = Node(o, 2, *((-38, 0, 1.2) if isinstance(p, Horse) else (-44, 0, 1.12)), size=1.4)
    p.head.add(p.helm)
    return p


def nushzad(x, y, armed=False, **k):
    p = Person(x, y, BLUE, None, "none", None, **{"s": 1.14, "motif": "#f7f3ea", "sash": GOLD, **STAND, **k})
    return helm(p) if armed else p


def dapples(h, c="#cfd4e2"):
    spots = "".join(C(X, Y, r, "none", c, 1.8) for X, Y, r in ((-150, -8, 6), (-134, 18, 7), (-150, 40, 6), (-114, 44, 7), (-100, -36, 6), (-92, 14, 6), (112, -36, 6), (124, -4, 7), (108, 28, 6), (136, 30, 7), (158, 8, 6), (146, -52, 6), (170, -66, 5), (182, -96, 5), (154, -24, 5)))
    h.hold.kids.insert(h.hold.kids.index(h.body) + 1, Node(spots, size=.9))
    return h


def nushzad_rides(x, y, **k):
    return dapples(helm(Horse(x, y, **{"s": .8, "col": "#fbf7ef", "cloth": RED, "mane": "#c3cbdc", "robe": BLUE, "trousers": RED, "hat": "none", "motif": "#f7f3ea", **k})))


def mother(x, y, **k):
    """The queen, a Christian: a small cross hangs on her breast."""
    p = Person(x, y, "#a8396b", "#e9e2f0", "veil", female=True, **{"s": 1.12, "hatc": "#f7f3ea", "motif": "#d9a93a", "step": 14, **STAND, **k})
    p.body.add(Node(P(f"M-14 {p.top + 8}Q2 {p.top + 40} 18 {p.top + 8}", "none", GOLD, 2) + G(cross(.42, GOLD), f"translate(2 {p.top + 40})"), size=1.6))
    return p


def bishop(x, y, **k):
    p = old_bishop(x, y, **k)
    p.body.add(Node(P(f"M-14 {p.top + 8}Q2 {p.top + 44} 18 {p.top + 8}", "none", GOLD, 2.4) + G(cross(.6, GOLD), f"translate(2 {p.top + 46})"), size=1.6))
    return p


def ram_barzin(x, y, **k):
    return Person(x, y, "#5b6b3a", "#c98f28", "helmet", "#e9e4dc", **{"s": 1.14, "motif": "#f0d9a8", **STAND, **k})


def piruz_rides(x, y, **k):
    return armour(Horse(x, y, **{"s": .8, "flip": -1, "col": "#a8673f", "cloth": "#1f6f78", "mane": "#4a2a1a", "robe": "#8d9bb0", "trousers": "#5a3a2a", "hat": "helmet", "beard": "#f7f3ea", "motif": "#dfe7ee", **k}), "#a9b4c6")


ROMANS = [("#2b4fa0", "#8a5a3c", "#1f6f78"), ("#7a559c", "#c9a27a", "#2f7a56"), ("#2f7a56", "#5c6a80", "#d9762b")]


def roman_rides(x, y, n=0, **k):
    robe, col, cloth_ = ROMANS[n % 3]
    return helm(Horse(x, y, **{"s": .5, "col": col, "cloth": cloth_, "mane": mix(col, "#000000", .45), "robe": robe, "trousers": RED, "hat": "none", "beard": "#4a3626" if n % 2 else None, "front": (98, -160), **k}))


def roman(x, y, n=0, **k):
    return helm(Person(x, y, ROMANS[n % 3][0], None, "none", "#4a3626" if n % 2 else None, **{"front": (40, -120), **k}))


def ensign(x, y, h=300, c=BLUE, flip=1, emblem=None, seed=0, w=110, **k):
    """A flag with an emblem: a white cross, or the drawing that is given."""
    silk = cloth(cr([(3, -34), (w * .5, -40), (w, -34), (w * 1.35, -4), (w, 30), (w * .5, 36), (3, 34)], True), c, GOLD, 18) + (G(cross(1.1), f"translate({w * .55} -4)") if emblem is None else emblem)
    return Node(P(f"M0 0V{-h}", "none", INK, 7) + P(f"M0 0V{-h}", "none", "#7a4a2a", 5) + P(f"M-8 {-h}L0 {-h - 30}L8 {-h}Z", GOLD, INK, 1.2), x, y, sx=flip, kids=[Node(silk, 2, -h + 38, wave=[13, .9, 1.7, seed * .27 % 1, 0, 0], size=1.3)], **k)


def chapel():
    """A small white chapel with a golden cross in its niche."""
    o = rect(L, T, WIDE, 720, "#ece3d2") + "".join(P(f"M{L + (r % 2) * 40 + c * 80} {T + r * 40}h80v40", "none", "#cbbfa6", 1.2) for r in range(18) for c in range(27))
    for x, w, h in ((180, 190, 380), (1420, 190, 380)):
        d = archp(x - w / 2, 480, w, h)
        o += P(d, "#a992cc", INK, 8) + clip(d, rect(x - w, 60, w * 2, 440, lg("#4a7cc0", "#f9ecc4")) + cypress(x - 30, 490, 230)) + P(d, "none", GOLD, 4) + P(f"M{x} 480V{480 - h}M{x - w / 2} 330H{x + w / 2}", "none", GOLD, 4)
    d = archp(620, 590, 360, 480)
    o += P(d, lg("#1a3277", "#3a68b5"), GOLD, 9) + clip(d, "".join(flower(x, y, 3, "#f0d078", "#fff", 5) for x, y in ((680, 330), (730, 230), (870, 220), (920, 320), (700, 440), (905, 440)))) + G(cross(3.6, GOLD), "translate(800 350)")
    o += rect(650, 500, 300, 100, "#f7f3ea", INK, 1.8) + vine(664, 530, 936, 530, 12, GOLD, 56) + rect(L, 560, WIDE, 30, "#c9b48a", INK, 1.6)
    floor = rect(L, 590, WIDE, 500, "#d9cdb8", INK, 2) + "".join(P(f"M{L + c * 110 + (r % 2) * 55} {590 + r * 44}h110v44", "none", "#a99a80", 1.4) for r in range(12) for c in range(20))
    return [Node(o, depth=.85, size=.75), Node(floor, depth=.95, size=.6)]


def palace(a="#7a559c", b="#1f6f78"):
    """A palace: the front with its dark doorway, and the two wings of the gate."""
    o = more.castle(420, 720, 760, 470, a, b, win=((480, 560, 110, 170, ""), (1010, 560, 110, 170, "")), door=False) + P(archp(680, 720, 240, 340), "#2a1a2e", GOLD, 9)
    wings = []
    for q in (-1, 1):
        half = clip(f"M{0 if q > 0 else -120} -350h120v350h-120Z", P(archp(-120, 0, 240, 336), "#7a3b22", INK, 2)) + "".join(rect(min(q * 6, q * 112), -c, 106, 13, "#8793a3", INK, 1.3) for c in (60, 150, 230)) + C(q * 20, -120, 9, GOLD, INK, 1.6)
        wings.append(Node(G(half, f"translate({-120 * q} 0)"), 800 + 120 * q, 720, size=1.1))
    return Node(o, size=1.05), wings


def bars(x, w, top, low):
    """An iron grating in front of a window."""
    return Node("".join(P(d, "none", INK, 9) + P(d, "none", "#8793a3", 5) for d in [f"M{x - w / 2 + 14 + i * (w - 28) / 5:.0f} {low}V{top + abs(i - 2.5) * w * .07:.0f}" for i in range(6)] + [f"M{x - w / 2} {top + (low - top) * q:.0f}H{x + w / 2}" for q in (.4, .72)]), depth=.8, size=1)


def letter(s=.5):
    return extra(more.scroll(0, 0), 4, 0, s, size=1.2)


def coffin():
    """A plain coffin of wood under a white cloth with a cross."""
    o = P("M-150 0L-140 -56H140L150 0Z", "#8a5a3c", INK, 2) + cloth("M-112 -4L-104 -62H104L112 -4Z", "#fbf7ef", "#c9b8e2", 24) + G(cross(1.1, GOLD), "translate(0 -32)")
    return Node(o, size=1.3)


def film():
    f = Film("nushzad", "#14504f")
    court = dict(a="#2f7a56", b="#c98f28", bg="#f3e8d2")
    hills = far_hills(CORAL, 430, .35, 7)
    plain = [hills, meadow(640, *DUSTY, step=84)]
    green = [hills, meadow(650)]

    # a face like the sun
    s = f.shot(0, 0, 1)
    s.add(*hall(560, **court), rug(800, 620, 1000, 230, "#1a3277", "#7c1f2c"), seat(560, 742, "#8a2433", s=1.18))
    king_ = s.add(anushirvan(560, 698, seated=True, front=(56, -80), back=(-54, -70)))
    lady_ = s.add(mother(1250, 830, flip=-1))
    s.add(Node(None, 1130, 660, glow=[230, "#ffe9a0aa"]).to(.6, 2.2, x=790))
    boy = s.add(nushzad(1130, 836, s=.66, flip=-1))
    boy.walk(.6, 2.2, x=790, pace=.36)
    lady_.front.hold(.2, 88, -100, .5)
    lady_.walk(1, 1.8, x=1080)
    king_.front.hold(1.4, 92, -120, .8)
    king_.lean(2.4, 12, .6)
    boy.front.hold(2.6, 60, -170, .5)
    s.cam((0, 60, 50, 1.16), (s.D, 0, 70, 1.36))

    # the faith of his mother
    s = f.shot(0, 1, 2)
    s.add(*chapel(), rug(800, 660, 620, 180, "#7a559c", "#1a3277"))
    s.add(Node(None, 800, 350, glow=[300, "#fff0b088"]).swing("s", .06, 3))
    s.add(candle(676, 520, .8), candle(924, 520, .8))
    lady_ = s.add(mother(560, 822))
    old = s.add(bishop(1050, 822, flip=-1))
    m = s.D * .42
    boy = s.add(nushzad(700, 838, s=.66))
    man = s.add(nushzad(740, 838, o=0))
    lady_.front.hold(.3, 90, -120, .6).hold(m, 34, -124, .6)
    lady_.head.to(.4, .6, r=8)
    boy.front.hold(.5, 26, -140, .4)
    boy.back.hold(.5, 10, -136, .4)
    boy.hide(m, .8)
    man.show(m, .8)
    man.front.hold(m + .2, 24, -146, .6)
    man.back.hold(m + .2, 6, -142, .6)
    man.lean(m + 1.2, 17, .9)
    man.head.to(m + 1.2, .9, r=10)
    old.talk((m, s.D - .4))
    old.front.hold(m + .8, 96, -196, .8)
    s.cam((0, 0, 20, 1.16), (s.D, 0, 60, 1.4))

    # the gates are shut
    s = f.shot(0, 2)
    front, wings = palace()
    a = s.at(1)
    s.add(sky("dusk"), drift(170, 1, 300, 10), *green, front)
    boy = s.add(nushzad(800, 696, s=.92))
    for w in wings:
        w.at["sx"] = .14
    s.add(*wings)
    s.add(trees(("cypress", 330, 750, 330), ("cypress", 1290, 750, 330), depth=1))
    king_ = s.add(anushirvan(420, 834, back=(-30, -100)))
    men = [s.add(soldier(x, 806, i, s=1, flip=q)) for i, (x, q) in enumerate(((600, 1), (1000, -1)))]
    king_.talk((.3, 2.6))
    king_.front.hold(.3, 96, -180, .5).hold(a, 20, -146, .8)
    king_.head.to(a, .8, r=15)
    boy.front.hold(.8, 84, -140, .5)
    for i, (p, w) in enumerate(zip(men, wings)):
        q = p.at["sx"]
        p.walk(1.2, 1.4, x=p.at["x"] + 85 * q, pace=.45)
        p.front.hold(1.2, 88, -140, .4)
        w.to(1.6, 1.3, IN, sx=1)
        p.walk(3.4, 1, x=p.at["x"], pace=.45)
        p.front.hold(3.4, 40, -110, .4)
    s.add(later(Node(rect(-140, -13, 280, 26, "#5a3620", INK, 2) + "".join(rect(q, -22, 22, 44, "#8793a3", INK, 1.6) for q in (-90, 68)), 800, 500, size=1.2), 3.1, .1).to(3.1, .5, IN, y=590))
    king_.turn(a + 1.6, -1)
    s.wash("#1a1c3a", (0, 0), (a, 0), (s.D, .26))
    s.cam((0, -30, 50, 1.2), (a, 0, 60, 1.22), (s.D, 0, 80, 1.42))

    # a messenger with false news
    s = f.shot(1, 0, 3)
    s.add(*hall(560, a="#7a559c", b="#1f6f78", bg="#e9dfd0"))
    s.add(bars(800, 300, 90, 502), bars(180, 160, 130, 502), bars(1420, 160, 130, 502), rug(800, 640, 900, 200, "#1f3f4a", "#7a559c"))
    a, b = s.at(1), s.at(2)
    boy = s.add(nushzad(1060, 816, seated=True, s=1.2, flip=-1, front=(50, -66), back=(-46, -62)))
    boy.head.at["r"] = 10
    post = s.add(Person(120, 830, "#d9762b", None, "turban", "#4a3626", s=1.1, hatc="#1f6f78", **STAND))
    post.walk(0, 1.7, x=640, pace=.36)
    boy.head.to(.7, .5, r=-6)
    post.lean(1.7, 18, .4).lean(a + .2, 4, .4)
    post.talk((a, b - .2))
    post.front.hold(a, 90, -150, .5).hold(b, 34, -108, .7)
    boy.front.hold(a + 1.2, 30, -124, .5)
    boy.head.to(a + 1.2, .5, r=8)

    def sick(awake):
        n = Node(None, 0, 78, s=.62, kids=[bed(0, 0, 360, "#1f6f78")])
        if awake:
            p = anushirvan(-70, -36, seated=True, front=(60, -110), back=(-50, -60))
        else:
            man = anushirvan(0, 0, front=(20, -112), back=(-20, -106))
            man.head.shut(0)
            p = lying(man, 130, -52, -90)
        return n.add(p, quilt(70, -36, 280 if not awake else 230, 74, "#8a2433"))
    s.add(thought(800, 300, sick(False), t=a + .4, s=1).to(b - .2, .5, o=0), thought(800, 300, sick(True), t=b + .1, s=1))
    s.cam((0, 0, 40, 1.16), (a, 20, 10, 1.22), (s.D, 0, 0, 1.26))

    # he throws the gates open
    s = f.shot(1, 3, 4.4)
    front, wings = palace()
    a = s.at(1)
    s.add(sky("dawn"), sun(300, 190), drift(170, 1, 700, 12), *green, front)
    boy = s.add(nushzad(800, 696, True, s=.92))
    s.add(*wings)
    for w in wings:
        w.to(.5, .5, IN, sx=.14)
    boy.front.hold(.4, 92, -150, .3)
    boy.back.hold(.4, -88, -150, .3)
    boy.walk(1.1, 1.3, y=826, s=1.16, pace=.4)
    boy.front.hold(1.6, 40, -110, .5)
    boy.back.hold(1.6, -34, -104, .5)
    boy.talk((a + .6, s.D))
    boy.front.hold(a + .5, 58, -240, .5)
    folk = [s.add((bishop if i == 1 else lady if i % 3 == 2 else noble if i % 2 else roman)(-160 - i * 90 if way > 0 else 1760 + i * 90, 800 + (i % 2) * 34, *([] if i == 1 else [i]), s=1, flip=way)) for i, way in ((0, 1), (1, 1), (2, 1), (3, -1), (4, -1), (5, -1))]
    for i, p in enumerate(folk):
        p.walk(a - .8 + i * .1, 1.7, x=(560, 420, 270, 1050, 1190, 1330)[i], pace=.36)
        p.front.hold(a + 1.3 + i * .12, 50, -226 if i != 1 else -170, .4)
    for x, c, q in ((330, BLUE, 1), (1270, RED, -1)):
        s.nodes.insert(-6, ensign(x - q * 700, 800, 380, c, q, seed=q).to(a - .8, 1.7, LINEAR, x=x))
    s.cam((0, 0, 60, 1.3), (a, 0, 50, 1.16), (s.D, 0, 40, 1.14))

    # thirty thousand riders
    s = f.shot(1, 4.4)
    s.add(sky("gold"), drift(170, 1, 300, 12), *plain)
    for row in range(3):
        for i in range(6):
            k = s.add(roman_rides(-440 + i * 220 + row * 80, 690 + row * 48, i + row, s=.36 + row * .07))
            k.gallop(0, s.D, x=k.at["x"] + 420, period=.56)
            if (i + row) % 3 == 0:
                k.rider.kids.insert(-1, ensign(96, 20, 330, (BLUE, RED, "#2f7a56")[row], seed=i))
        s.add(dustcloud(600, 700 + row * 50, 1700, n=36))
    boy = s.add(nushzad_rides(480, 848))
    mace = boy.front.hand.add(golden_mace(.9)).kids[-1]
    carry(boy, mace, 0, 84, -190, .01, 20)
    boy.gallop(0, s.D, x=900, period=.54)
    s.cam((0, -60, 40, 1.14), (s.D, 60, 40, 1.18))

    # the sick king and his scribe
    s = f.shot(2, 0, 2)
    s.add(*canvas(True), rug(760, 650, 1050, 190, "#7c1f2c", "#1a3277"), candle(330, 716, 1.2))
    a = s.at(1)
    s.add(bed(560, 800, 520))
    king_ = s.add(anushirvan(450, 748, seated=True, front=(56, -70), back=(-50, -60)))
    s.add(quilt(650, 756, 330, 84, "#2f7a56"))
    man = s.add(Person(1480, 836, "#7a559c", None, "turban", "#8d8478", hatc="#c98f28", s=1.1, flip=-1, **STAND))
    man.walk(0, 1.8, x=1050, pace=.36)
    man.lean(1.8, 14, .3).hide(2.2, .2)
    low = s.add(later(Person(1050, 836, "#7a559c", None, "turban", "#8d8478", hatc="#c98f28", s=1.1, flip=-1, seated=True, front=(66, -92), back=(-40, -66)), 2.2, .2))
    low.front.hand.add(reed())
    low.front.shake(a, s.D, 7, .4)
    low.head.at["r"] = 10
    s.add(later(desk(930, 836), 2.1, .2))
    king_.head.to(.4, .6, r=12).to(a - .4, .5, r=-3)
    king_.front.hold(.3, 18, -128, .5).hold(1.2, 88, -110, .5).hold(a, 84, -126, .5)
    king_.talk((a, s.D - .3))
    old = ram_barzin(0, 86, s=.72, front=(48, -116))
    s.add(thought(740, 300, old, *[soldier(x, 86, i, s=.56) for i, x in enumerate((-150, -95, 95, 150))], t=a + .5, s=.95))
    s.cam((0, 0, 60, 1.2), (a, -30, 60, 1.2), (s.D, -40, 50, 1.18))

    # let nobody insult him
    s = f.shot(2, 2)
    s.add(sky("day"), *green, Node(more.castle(1080, 690, 420, 340, "#2f7a56", "#d9762b"), depth=.85, size=.9))
    a = s.at(1)
    men = [s.add(soldier(x, 800 + (i % 2) * 30, i, s=1, flip=-1)) for i, x in enumerate((900, 1030, 1160, 1290))]
    old = s.add(ram_barzin(600, 832, s=1.2))
    page_ = letter(.6)
    old.front.hand.add(page_)
    carry(old, page_, 0, 66, -146, .01)
    old.head.at["r"] = 7
    old.talk((.3, s.D - .5))
    s.add(thought(400, 296, anushirvan(-66, 88, s=.7, front=(92, -116)), nushzad(56, 88, s=.7, flip=-1), t=.3, s=1))
    men[1].front.hold(a - .9, 58, -230, .3).shake(a - .6, a + .6, 16, .3).hold(a + .9, 34, -106, .6)
    men[1].talk((a - .8, a + .5))
    men[2].front.hold(a - .6, 80, -170, .3).hold(a + 1.1, 34, -106, .6)
    old.turn(a - .1, 1)
    old.head.to(a, .4, r=-4)
    old.back.hold(a + .2, 84, -186, .4)
    for i, p in enumerate(men):
        p.lean(a + 1.4 + i * .15, 15, .5)
        p.head.to(a + 1.4 + i * .15, .5, r=9)
    s.cam((0, -120, 30, 1.2), (a, -30, 40, 1.18), (s.D, 20, 50, 1.22))

    # two armies
    s = f.shot(3, 0, 2)
    s.add(sky("dusk"), drift(180, 1.1, 500, 10, c="#ecd2a0", c2="#a97b45"), *plain)
    a = s.at(1)
    for row in range(2):
        for i in range(4):
            k = s.add(roman_rides(-240 + i * 135 - row * 60, 716 + row * 56, i + row, s=.42 + row * .06))
            e = s.add(knight(1840 - i * 135 + row * 60, 716 + row * 56, i + row, s=.42 + row * .06, flip=-1))
            e.front.hand.add(spear(200))
            for h, way in ((k, 1), (e, -1)):
                h.step(0, a, x=h.at["x"] + way * 270, period=.9)
        s.add(ensign(-160 + row * 140, 720 + row * 50, 330, (BLUE, RED)[row], seed=row).to(0, a, LINEAR, x=110 + row * 140))
        s.add(ensign(1760 - row * 140, 720 + row * 50, 330, ("#2f7a56", "#7a559c")[row], -1, "", row).to(0, a, LINEAR, x=1490 - row * 140))
    boy = s.add(nushzad_rides(140, 850, s=.7))
    boy.step(0, a, x=470, period=.9)
    old = s.add(piruz_rides(1700, 850, s=.7))
    old.step(a - 1, s.D - a + .8, x=1060, period=.8)
    s.cam((0, 0, 40, 1.12), (s.D, 0, 50, 1.2))

    # get down from your horse
    s = f.shot(3, 2, 7)
    s.add(sky("dusk"), *plain, ensign(150, 740, 330, BLUE, seed=1), ensign(1450, 740, 330, "#2f7a56", -1, "", 2))
    b, c, d = s.at(2), s.at(3), s.at(4)
    boy = s.add(nushzad_rides(400, 850, s=.86))
    old = s.add(piruz_rides(1200, 850, s=.86))
    old.head.talk((.1, 1.2), (b, s.D - .3))
    old.front.hold(0, 84, -210, .3).hold(b, 120, -150, .5).hold(c, 30, -126, .5).hold(d, 118, -130, .5).shake(d + .4, s.D, 14, .5)
    old.rider.to(b, .6, r=5)
    boy.head.to(b, .6, r=-4).to(c, .6, r=9)
    frame_ = Node(rect(-84, -118, 168, 196, "#f6e7cc", GOLD, 9) + rect(-75, -109, 150, 178, "none", "#1a3277", 3) + clip("M-74 -108h148v176h-148Z", G(lib.body(BLUE, None, motif="#f7f3ea") + looks(-190, "none"), "translate(0 208) scale(1.08)")), size=1.4)
    s.add(thought(800, 290, frame_, t=b + .1, s=.95).to(c - .1, .4, o=0))
    heart = Node(P("M0 34C-46 0 -36 -36 -14 -34Q-2 -32 0 -18Q2 -32 14 -34C36 -36 46 0 0 34Z", RED, INK, 2), 62, 10, size=1.6, kids=[Node(flame([(0, -18), (6, -40), (-5, -62), (4, -88)], 16), wave=[8, .7, .7, 0, 1, 1], size=1.6)]).swing("s", .07, .9)
    s.add(thought(800, 280, Node(None, -52, 0, kids=[portrait("crown", "#4a3626", s=1.1)]), heart, t=c, s=.95).to(d, .5, o=0))
    s.cam((0, 60, 50, 1.16), (c, 20, 30, 1.18), (s.D, 0, 50, 1.26))

    # I am not afraid
    s = f.shot(3, 7, 9)
    s.add(sky("gold"), *plain, ensign(300, 740, 360, BLUE, seed=1), ensign(150, 760, 330, RED, seed=2))
    a = s.at(1)
    boy = s.add(nushzad_rides(620, 852, s=1.0))
    old = s.add(piruz_rides(1300, 846, s=.84))
    boy.head.talk((.2, s.D - .3))
    boy.front.hold(.2, 18, -126, .5).hold(a, 104, -196, .5)
    s.add(thought(1000, 262, mother(-40, 92, s=.72, front=(26, -122), back=(6, -118)), Node(cross(2.1, GOLD), 78, 4, size=2), t=.4, s=1))
    old.head.to(a + .6, .8, r=14)
    old.front.hold(a + .6, 60, -96, .8)
    s.cam((0, 0, 40, 1.16), (s.D, 0, 30, 1.22))

    # arrows like hail
    s = f.shot(3, 9)
    s.add(sky("storm"), *plain)
    a = s.at(1)
    foes = [s.add(soldier(x, 740 + (i % 2) * 24, i, s=.76, flip=-1)) for i, x in enumerate((1210, 1290, 1370, 1450))]
    for i, p in enumerate(foes):
        p.front.hand.add(bow(0, 0, 90, .8))
        p.front.hold(.05, 88, -186, .3)
    boy = s.add(nushzad_rides(-160, 850, s=.84))
    mace = boy.front.hand.add(golden_mace(.9)).kids[-1]
    carry(boy, mace, 0, 84, -200, .01, 24)
    s.add(dustcloud(0, 850, 500, n=50).to(0, a + .6, LINEAR, x=800))
    boy.gallop(0, a + .5, x=760, period=.46)
    flies(s, a - .3, s.D - .3, 1080, 110, 420, 800, 40)
    flies(s, a - .2, s.D - .3, 860, 130, 260, 790, 30)
    boy.rear(a + .8, -16, .4, .5)
    boy.head.to(a + 1, .4, r=14)
    carry(boy, mace, a + 1, 60, -90, .6, 100)
    s.wash("#120f24", (0, 0), (a + .4, 0), (s.D - .1, .62))
    s.cam((0, -40, 50, 1.16), (a, 20, 50, 1.2), (s.D, 0, 50, 1.34))

    # against one's father
    s = f.shot(4, 0, 2)
    s.add(sky("dusk"), *plain, ensign(190, 760, 340, BLUE, seed=1), ensign(1380, 750, 330, RED, -1, seed=2))
    a = s.at(1)
    pale = dict(skin="#efe0bd")
    boy = s.add(nushzad_rides(1240, 846, s=.8, flip=-1, front=(60, -96), **pale))
    boy.step(0, a - .3, x=860, period=1.3)
    boy.rider.at["r"] = 12
    boy.head.at["r"] = 13
    men = [s.add(roman(x, 820 + (i % 2) * 14, i, s=1.02, flip=1 if x < 700 else -1)) for i, x in enumerate((60, 180, 1500))]
    for i, p in enumerate(men):
        p.walk(.5 + i * .2, 1.8, x=(330, 470, 1180)[i], pace=.4)
        p.front.hold(a - .4, 88, -150, .5)
        p.head.to(a + .6, .6, r=8)
    boy.head.talk((a, s.D - .4))
    boy.front.hold(a, 24, -126, .7)
    s.add(thought(520, 262, portrait("crown", "#4a3626", s=1.15), t=a + .3, s=.95))
    s.cam((0, 60, 50, 1.16), (a, 0, 40, 1.2), (s.D, -20, 30, 1.3))

    # he closed his lips
    s = f.shot(4, 2)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c", "#4a76b4")), depth=.15, size=.3, o=0).to(3, 6, o=1), twinkle(30, o=0).to(6, 2, o=1))
    s.add(*plain, ensign(1290, 760, 360, BLUE, -1, seed=1))
    b, c, d, e = (s.at(i) for i in range(1, 5))
    old = s.add(bishop(620, 820, seated=True, s=1.22, front=(60, -46), back=(-40, -56)))
    old.head.at["r"] = 13
    boy = nushzad(0, 0, front=(24, -114), back=(-20, -106), s=1.12, **pale)
    s.add(lying(boy, 940, 776, -86))
    old.front.hold(.4, 74, -52, .6)
    s.add(Node(helm(nushzad(0, 0)).helm.art, 1030, 818, s=1.1, r=14, size=1.5))
    boy.head.talk((b, d - .1), (d, e - .3))
    boy.head.shut(e + .3)
    rider_ = s.add(roman(1170, 830, 0, s=1.04, seated=True, flip=-1, front=(40, -70)))
    rider_.front.hold(b + .6, 22, -122, .5)
    rider_.lean(b + .8, 12, .5)
    s.add(thought(980, 300, mother(0, 92, s=.76, front=(20, -140), back=(4, -136)), t=b, s=1).to(d - .1, .5, o=0))
    tomb = Node(P(cr([(-120, 70), (-90, 40), (0, 28), (90, 40), (120, 70)], True), lg("#9dc08c", "#6f9a6a"), INK, 1.8) + G(cross(2.4), "translate(0 -16)"), size=1.6)
    s.add(thought(980, 300, tomb, t=d + .1, s=1).to(e, .8, o=0))
    light = s.add(candle(480, 836, 1.1))
    light.kids[0].to(e, .5, o=0)
    light.kids[1].to(e, .5, o=0)
    s.wash("#0b1030", (0, 0), (c, .06), (e, .2), (s.D - .2, .72))
    s.cam((0, -20, 60, 1.24), (d, 20, 50, 1.26), (s.D, 0, 70, 1.46))

    # the fighting stops
    s = f.shot(5, 0, 2)
    s.add(sky("storm"), *plain, ensign(330, 750, 330, BLUE, seed=1).to(.6, 1.6, r=8), ensign(1330, 750, 330, "#2f7a56", -1, "", 2).to(.6, 1.6, r=-8))
    a = s.at(1)
    men = [s.add((roman if x < 800 else soldier)(x, 780 + (i % 2) * 18, i, s=.92, flip=1 if x < 800 else -1)) for i, x in enumerate((150, 280, 410, 1190, 1330, 1460))]
    for i, p in enumerate(men):
        q, steel = p.at["sx"], blade(165, 1)
        p.front.hand.add(steel.to(.8 + i * .1, .1, o=0))
        p.front.hold(0, 60, -200, .01).hold(.5 + i * .1, 60, -90, .5).hold(1.6 + i * .1, 24, -112, .5)
        s.add(later(extra(scenes.sword(0, 0, 90 * q), p.at["x"] + 40 * q, 700, .9), .8 + i * .1, .05).to(.8 + i * .1, .4, IN, y=806))
        p.head.to(1.4 + i * .1, .6, r=14)
    s.add(Node(cloth(cr([(-190, 6), (-176, -34), (-120, -56), (-60, -44), (40, -56), (130, -36), (184, -26), (196, 6)], True), WHITE, "#c9b8e2", 24) + G(cross(1.2, GOLD), "translate(-6 -26)"), 800, 806, size=1.3))
    s.add(Node(helm(nushzad(0, 0)).helm.art, 590, 810, s=1.15, size=1.5))
    priest_ = s.add(bishop(660, 776, seated=True, s=1.08, front=(40, -70)))
    priest_.head.at["r"] = 14
    s.nodes.insert(-3, s.nodes.pop())
    old = s.add(ram_barzin(1700, 830, flip=-1))
    old.walk(a - .5, 1.8, x=1060, pace=.3)
    old.front.hold(a - .5, 80, -150, .4)
    old.hide(a + 1.5, .15)
    low = s.add(later(ram_barzin(1050, 828, flip=-1, seated=True, front=(16, -142), back=(4, -136)), a + 1.5, .15))
    low.head.at["r"] = 14
    low.hold.swing("r", 2.2, 1.1, 0, a + 1.6, s.D)
    s.cam((0, 0, 50, 1.16), (s.D, 20, 60, 1.32))

    # on their hands
    s = f.shot(5, 2, 3)
    s.add(sky("dawn"), drift(170, 1, 500, 6), Node(hills.art, depth=.35, size=.75).to(0, s.D, LINEAR, x=-120))
    s.add(Node(meadow(640, "#d9dfb0", "#a9b87c").art, size=.75).to(0, s.D, LINEAR, x=-330), trees(("cypress", 380, 730, 300), ("cypress", 900, 720, 260), ("blossom", 1500, 730, 280), depth=1).to(0, s.D, LINEAR, x=-330))
    bearers = [(roman, 0, 560), (noble, 0, 690), (roman, 1, 820), (noble, 3, 950), (roman, 2, 1070)]
    box = coffin()
    box.at.update(x=815, y=584)
    s.add(ensign(420, 780, 400, BLUE, seed=1).swing("r", 2, 1.3))
    behind = [s.add((lady if i % 2 else noble)(x, 786, i + 1, s=.94, front=(18, -140))) for i, x in enumerate((180, 300))]
    s.add(box.swing("y", 4, .7))
    row = [s.add(who(x, 830, n, s=1, front=(16, -244), back=(-16, -242))) for who, n, x in bearers]
    lead = s.add(bishop(1210, 836, front=(40, -150)))
    staff = lead.front.hand.add(Node(P("M0 -96V130", "none", INK, 8) + P("M0 -96V130", "none", "#a8743f", 5) + G(cross(1.5, GOLD), "translate(0 -120)"), size=1.4)).kids[-1]
    carry(lead, staff, 0, 60, -120, .01)
    for i, p in enumerate((*behind, *row, lead)):
        p.walk(0, s.D, pace=.62)
        p.head.at["r"] = 9
    s.cam((0, -40, 30, 1.16), (s.D, 50, 30, 1.2))

    # his mother ran to meet it
    s = f.shot(5, 3, 4)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills(CORAL, 420, .3, 17))
    s.add(Node(more.castle(980, 700, 520, 400, "#7a559c", "#1f6f78"), depth=.85, size=.9), Node(more.house(700, 690, 230, 180), depth=.85, size=.9), meadow(660, "#d9dfb0", "#a9b87c"))
    box = coffin()
    box.at.update(x=-20, y=606)
    row = [Person(x, 832, c, None, "cap" if i != 1 else "turban", b, s=1, hatc="#8a5a3c", front=(16, -240), back=(-16, -238)) for i, (x, c, b) in enumerate(((-150, "#2f7a56", None), (-20, "#c98f28", "#8d8478"), (110, BLUE, "#241914")))]
    s.add(box.to(0, 2.4, LINEAR, x=490).swing("y", 3, .7, 0, 0, 2.4), *row)
    folk = [s.add((lady if i % 2 else noble)(x, 786 + (i % 2) * 16, i, s=.94, flip=-1, front=(18, -146), back=(4, -140))) for i, x in enumerate((1130, 1240, 1350, 1450))]
    for p in row:
        p.walk(0, 2.4, x=p.at["x"] + 510)
        p.head.at["r"] = 8
    for i, p in enumerate(folk):
        p.head.at["r"] = 13
        p.hold.swing("r", 1.8, 1.3 + i * .1)
    lady_ = s.add(mother(1330, 836, flip=-1))
    lady_.walk(.3, 2.2, x=800, pace=.32)
    lady_.front.hold(.3, 90, -180, .4).hold(2.8, 86, -200, .6)
    lady_.back.hold(.3, 60, -190, .4).hold(2.8, 70, -160, .6)
    lady_.lean(2.6, 12, .6)
    lady_.head.to(3, .6, r=12)
    s.cam((0, 40, 40, 1.16), (s.D, -60, 50, 1.34))

    # the rose of this world
    s = f.shot(5, 4)
    s.add(sky("gold"), drift(170, 1, 500, 10), *green, trees(("cypress", 330, 750, 360), ("cypress", 1270, 750, 360)))
    mound = Node(P(cr([(-250, 30), (-200, -20), (0, -50), (200, -20), (250, 30)], True), lg("#b9d49c", "#7fa870"), INK, 1.8) + field(-180, -16, 190, 24, 60, .7) + G(cross(3.8), "translate(0 -132)"), 860, 806, size=1.2)
    s.add(Node(None, 860, 640, glow=[330, "#fff3c488"]).swing("s", .05, 3), mound)
    bush = "".join(P(d, "none", "#2f6239", 4) for d in ("M0 0Q-10 -60 -44 -104", "M0 0Q10 -70 6 -140", "M4 0Q30 -50 60 -92")) + "".join(P(f"M{x} {y}q14 -16 30 -6q-10 16 -30 6Z", "#4f8a5a", INK, 1) for x, y in ((-22, -56), (4, -84), (26, -44), (-48, -78)))
    for x, y, r in ((-46, -114, 21), (6, -156, 25), (64, -102, 21)):
        bush += C(x, y, r, RED, INK, 1.6) + P(f"M{x - r * .6:.0f} {y}q{r * .6:.0f} {-r:.0f} {r * 1.2:.0f} 0q{-r * .6:.0f} {r * .8:.0f} {-r * 1.2:.0f} 0M{x - r * .3:.0f} {y}q{r * .3:.0f} {-r * .5:.0f} {r * .6:.0f} 0", "#d8534a", "#7d1f14", 1.6)
    s.add(Node(bush, 1110, 832, s=1.1, size=1.5).swing("r", 1.6, 3))
    lady_ = s.add(mother(560, 826, seated=True, s=1.16, front=(24, -128), back=(8, -122)))
    lady_.head.at["r"] = 11
    lady_.front.hold(1.4, 92, -70, 1.2)
    lady_.lean(1.4, 9, 1.2)
    s.add(petals(900, 380, 1300, 20))
    s.cam((0, 0, 30, 1.14), (s.D, 80, 60, 1.42))
    return f
