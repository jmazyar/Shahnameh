"""Anushirvan the Just: how the young king kept his word, at home and in the war."""
import pages
from bahman_castle import fire_temple
from bahram_crown import monzer
from cast import *
from ctesiphon import mason
from esfandiar_labours import wolf
from hushang import smoke, wheat
from kalila import hoard
from kamus import coil
from luri import sack
from manuchehr import later
from mazandaran import hold_spear, turned
from mazdak import bare_tree
from milk import lamb
from miller import bonfire, lantern
from nushzad import dapples, roman, roman_rides
from rostam_born import bed, quilt
from ruzbeh import purse
from sets import *
from shapur_rome import SPADE, column
from shirin import carry, tears
from shoemaker import slate
from siavash_turan import city
from stage import Film
from sudabeh import chain
from tahmuras import rope
from zarir import golden_mace

STAND = {"front": (34, -108), "back": (-28, -102)}
RED, BLUE = "#c4382f", "#2b4fa0"
GREENS = [("#cfe6c0", "#7fb07a", "#3f7a4a"), ("#e2e6b0", "#a9bd6a", "#6f8a3a"), ("#c0e0d0", "#6fae98", "#2f6f60")]
DARK = [("#8d86a8", "#5d5580", "#3a3358"), ("#7f8fae", "#4d5f80", "#2e3d5a")]
COURT = dict(a="#1f6f78", b="#c98f28", bg="#f3e8d2")


# the people

def anushirvan(x, y, hat="crown", **k):
    return Person(x, y, BLUE, "#c98f28", hat, "#4a3626", **{"s": 1.16, "motif": "#f0d078", **k})


def rides(x, y, **k):
    """The king on his white horse."""
    return dapples(Horse(x, y, **{"s": .82, "col": "#fbf7ef", "cloth": RED, "mane": "#c3cbdc", "robe": BLUE, "trousers": "#7c1f2c", "hat": "crown", "beard": "#4a3626", "motif": "#f0d078", **k}))


def babak(x, y, **k):
    """The old man who inspects the army."""
    return Person(x, y, "#fbf0dc", "#8a2a4a", "turban", "#e9e4dc", **{"s": 1.12, "hatc": "#2f7a56", "motif": "#d9a93a", **STAND, **k})


def crier(x, y, **k):
    return Person(x, y, "#d9762b", BLUE, "turban", None, **{"s": 1.1, "hatc": RED, "motif": "#f0d078", **STAND, **k})


PLAIN = [("#a88a5a", "#c9b48a", "cap", "#4a3626"), ("#8f9a6a", None, "veil", None), ("#8a6a4a", None, "cap", "#b9b0a4"), ("#a87a7a", None, "veil", None), ("#7d8a9a", None, "turban", "#241914")]


def plain(x, y, n=0, **k):
    """Farmers and other people in cloth without a pattern."""
    robe, coat, hat, beard = PLAIN[n % 5]
    return Person(x, y, robe, coat, hat, beard, female=hat == "veil", **{"motif": None, "hatc": ("#8a5a3c", "#e6d5b8", "#6a5a4a", "#d9c3b0", "#e2d6c0")[n % 5], "sash": "#6a5a44", "s": 1.04, "step": 14 if hat == "veil" else 16, **STAND, **k})


def child(x, y, n=0, **k):
    robe, hat = (("#c9a27a", "none"), ("#9a8fb0", "veil"))[n % 2]
    return Person(x, y, robe, None, hat, None, female=n % 2 == 1, **{"motif": None, "hatc": "#e6d5b8", "sash": "#6a5a44", "s": .7, **STAND, **k})


def cobbler(x, y, **k):
    return Person(x, y, "#8f7150", "#5a4636", "cap", "#8d8478", **{"motif": None, "hatc": "#a8432f", "hair": "#8d8478", "sash": "#7a5a3a", "s": 1.12, **STAND, **k})


def caesar(x, y, **k):
    return Person(x, y, "#f3efe2", "#7a559c", "diadem", "#8a5a3c", **{"s": 1.16, "motif": "#d9a93a", "sash": GOLD, **STAND, **k})


def mehras(x, y, **k):
    """The wise man whom Caesar sends."""
    return Person(x, y, "#e9e2f0", "#2f6f8a", "cap", "#f7f3ea", **{"s": 1.12, "hatc": "#7a559c", "motif": "#d9a93a", "sash": GOLD, **STAND, **k})


# things and places

def shoe(c=RED, s=.8):
    return extra(pages.sm_shoe(0, 0, c, s), 0, 4, size=1.7)


def upright(arm, thing, deg=0):
    """Puts a thing into a hand so that it points deg from upright."""
    thing.at["r"] = turned(arm, deg)
    arm.hand.add(thing)
    return thing


def young(h=120):
    """A young tree with its first leaves; its foot is at 0, 0."""
    r = random.Random(h)
    o = P(rib([(0, 6), (3, -h * .5), (0, -h)], [5, 4, 2], 10), "#7a5236", INK, 1.3)
    for i in range(22):
        q, a = r.uniform(.42, 1), r.uniform(-1, 1)
        x, y = a * h * .3 * (1.25 - q), -h * q
        o += P(f"M0 {y + h * .1:.0f}L{x:.0f} {y:.0f}", "none", "#7a5236", 1.4) + G(P("M0 9C-5 7 -12 5 -12 -2C-12 -8 -5 -9 0 -15C5 -9 12 -8 12 -2C12 5 5 7 0 9Z", r.choice(("#5f9a4a", "#7fb04a", "#9cc05a")), INK, 1), f"translate({x:.0f} {y:.0f}) rotate({a * 40:.0f}) scale({h / 120:.2f})")
    return Node(o, size=1.4)


def big_tree(x, y, h, seed=3, berries=False, **k):
    """A broad green tree."""
    r = random.Random(seed)
    o = P(rib([(0, 10), (h * .02, -h * .3), (-h * .01, -h * .62)], [h * .055, h * .04, h * .028], 14), "#7a5236", INK, 1.7)
    o += "".join(P(rib([(0, -h * .34), (q * h * .15, -h * .5), (q * h * .26, -h * .62)], [h * .028, h * .02, 3], 10), "#7a5236", INK, 1.4) for q in (-1, 1))
    balls = [(-.26, -.62, .17), (.26, -.62, .17), (-.14, -.8, .18), (.15, -.81, .18), (0, -.64, .19), (0, -.9, .14)]
    o += union([f"M{(a - z) * h:.0f} {b * h:.0f}a{z * h:.0f} {z * h:.0f} 0 1 0 {2 * z * h:.0f} 0a{z * h:.0f} {z * h:.0f} 0 1 0 {-2 * z * h:.0f} 0Z" for a, b, z in balls], "#4f8a4e", 1.8)
    for a, b, z in balls:
        for i in range(17):
            w, d = r.uniform(0, 6.28), z * h * r.uniform(.1, .92)
            X, Y = a * h + math.cos(w) * d, b * h + math.sin(w) * d
            o += P(f"M{X:.0f} {Y:.0f}q-9 -6 -5 -17q13 4 5 17Z", r.choice(("#7fae5a", "#5f9a4a", "#93bd66", "#3f7a42")), "none", 0)
            if berries and i % 4 == 0:
                o += C(X + 5, Y + 4, 4.6, "#6a1f3a", INK, .8)
    return Node(o, x, y, size=1.05, **k)


def trumpet():
    return Node(P("M0 -6L150 -16Q178 -22 196 -40V40Q178 20 150 14L0 6Z", GOLD, INK, 1.8) + P("M40 -9V9M96 -12V12", "none", INK, 2), size=1.4)


def field_of(x, y, w, ripe=False, rows=4, **k):
    """Rows of wheat."""
    return Node("".join(G(wheat(w, ripe), f"translate({(i % 2) * 6} {i * 26})") for i in range(rows)), x, y, size=1, **k)


def wall(x, y, w, h, c="#d9c3a0", line="#a98f68", top=more.TE):
    """A town wall with battlements; its foot is at y."""
    o = rect(x, y - h, w, h, c, INK, 1.8) + clip(f"M{x} {y - h}h{w}v{h}h{-w}Z", "".join(P(f"M{x + (r % 2) * 26 + i * 52 - 52} {y - h + r * 28}h52v28", "none", line, 1.1) for r in range(int(h / 28) + 1) for i in range(int(w / 52) + 3)))
    return o + merlons(x, y - h, w, top, 34) + rect(x - 3, y - h, w + 6, 16, "#1a3277", GOLD, 2)


def wings(x, y, w=240, h=336, c="#7a3b22", bars=GOLD):
    """The two wings of a gate; sx=1 is shut."""
    out = []
    for q in (-1, 1):
        half = clip(f"M{0 if q > 0 else -w / 2} {-h - 14}h{w / 2}v{h + 14}h{-w / 2}Z", P(archp(-w / 2, 0, w, h), c, INK, 2)) + "".join(rect(min(q * 6, q * (w / 2 - 8)), -h * z, w / 2 - 14, 13, bars, INK, 1.3) for z in (.18, .44, .68)) + C(q * 20, -h * .34, 9, GOLD, INK, 1.6)
        out.append(Node(G(half, f"translate({-w / 2 * q} 0)"), x + w / 2 * q, y, size=1.1))
    return out


def garden(x, y, w, h, **k):
    """What is seen through an open gate: trees, flowers and a stream."""
    d = archp(x - w / 2, y, w, h)
    o = rect(x - w, y - h - 40, w * 2, h + 60, lg("#6d9bd6", "#f9ecc4")) + rect(x - w, y - h * .42, w * 2, h * .5, "#a9cb95") + blossom(x - w * .26, y - h * .22, h * .56, seed=4) + cypress(x + w * .06, y - h * .3, h * .5) + blossom(x + w * .3, y - h * .2, h * .52, seed=9)
    o += P(cr([(x - w * .1, y - h * .3), (x + w * .02, y - h * .2), (x - w * .12, y - h * .08), (x - w * .04, y + 10), (x + w * .3, y + 10), (x + w * .14, y - h * .1), (x + w * .16, y - h * .22)], True), "#8fb0cf", "#4b5f74", 1.6) + "".join(P(f"M{x - w * .02 + i * 4} {y - h * (.05 + i * .06)}q14 -6 28 0", "none", "#eef5fb", 2) for i in range(4)) + field(x - w / 2, y - h * .3, x + w / 2, y, 42, .7)
    return Node(clip(d, o) + P(d, "none", GOLD, 8), size=1.1, **k)


def romans_town(x, w, h, gate=False, y=720):
    """The front of a Roman town: a strong wall with two towers, temples above it."""
    o = "".join(G(P("M-90 0V-120H90V0Z", "#f7f0e2", INK, 1.6) + P("M-106 -120L0 -176L106 -120Z", "#c9695a", INK, 1.8) + "".join(rect(q - 9, -112, 18, 112, "#fbf6ea", INK, 1.2) for q in (-70, -24, 24, 70)), f"translate({x + q * w} {y - h + 6}) scale({z})") for q, z in ((.27, .9), (.72, 1.05)))
    o += wall(x, y, w, h, top="#7a559c")
    for X in (x - 30, x + w - 90):
        o += wall(X, y, 120, h + 90, top="#7a559c") + P(archp(X + 40, y - h * .62, 40, 80), "#3a2a4a", GOLD, 4)
    return o


def peace_flag():
    return Node(P("M0 80V-190", "none", INK, 8) + P("M0 80V-190", "none", "#a8743f", 5), size=1.3, kids=[Node(P(cr([(0, -30), (50, -34), (104, -26), (100, 26), (50, 20), (0, 28)], True), "#fffdf6", INK, 1.6), 0, -156, wave=[11, .9, 1.6, 0, 0, 0], size=1.3)])


def rolled():
    """A letter, rolled up."""
    return Node(rect(-34, -9, 68, 18, "#fffaf0", INK, 1.5) + rect(-40, -11, 9, 22, GOLD, INK, 1.1) + rect(31, -11, 9, 22, GOLD, INK, 1.1) + C(0, 0, 7, RED, INK, 1.2), size=1.6)


def shaft(s, x, y, t=0):
    """Rays of the sun that turn slowly."""
    return Node("".join(P(f"M0 0L{math.cos(a) * 1300:.0f} {math.sin(a) * 1300:.0f}L{math.cos(a + .1) * 1300:.0f} {math.sin(a + .1) * 1300:.0f}Z", "#fff6da55", "none", 0) for a in [i * math.tau / 16 for i in range(16)]), x, y, size=.5, depth=.2).to(0, s.D, LINEAR, r=16)


def film():
    f = Film("anushirvan", "#5e3a16")
    green, coral, dark = far_hills(GREENS, 430, .35, 7), far_hills([ROCK[0], ROCK[1], ROCK[3]], 430, .35, 15), far_hills(DARK, 430, .35, 33)
    grass, dusty, dim = meadow(650), meadow(650, "#ead9ae", "#c9b07a", step=84), meadow(650, "#8f9a86", "#5f6f66", step=90)
    room = [*hall(560, **COURT), rug(800, 640, 1100, 220, "#7c1f2c", "#1a3277")]

    # the crown
    s = f.shot(0, 0, 2)
    a = s.at(1)
    s.add(*room, seat(800, 742, "#2b4fa0", s=1.2))
    boy = s.add(anushirvan(800, 697, seated=True, hat="none", front=(54, -76), back=(-54, -70), s=1.18))
    old = s.add(Person(420, 836, "#fbf6ea", None, "turban", "#f7f3ea", hatc="#d9a93a", motif="#d9c08a", s=1.12, front=(60, -150), back=(48, -140)))
    ring = upright(old.front, extra(crown(0, 0, 1.15), 0, -4))
    old.walk(0, 1.5, x=610, pace=.5)
    old.front.hold(1.5, 92, -236, .8)
    ring.to(1.5, .8, r=turned(old.front, 0))
    ring.to(2.6, .05, o=0)
    boy.head.add(later(Node(crown(1, -40, 1.05), size=1.6), 2.55, .05))
    old.front.hold(2.8, 50, -130, .7)
    old.lean(3.6, 14, .7)
    boy.head.to(2, .5, r=-6).to(3, .5, r=0)
    boy.front.hold(a, 20, -138, .7)
    boy.talk((a + 1, s.D - .6))
    for i, x in enumerate((170, 1190, 1400)):
        p = s.add(noble(x, 810 + (i % 2) * 24, i + 1, s=1.04, flip=1 if x < 800 else -1))
        p.lean(2.8 + i * .2, 15, .7).lean(4.6 + i * .2, 0, .7)
        p.front.hold(a + .4 + i * .2, 50, -220, .5).shake(a + 1, s.D, 11, .5)
    s.add(petals(800, 160, 1300, 24, o=0).to(2.7, .6, o=1))
    s.cam((0, -40, 40, 1.14), (a, 0, 50, 1.3), (s.D, 0, 50, 1.44))

    # "Do not be afraid"
    s = f.shot(0, 2, 3)
    s.add(sky("day"), sun(1330, 170), drift(170, 1, 500, 10), green, Node(more.castle(100, 700, 420, 420, more.TE, more.OR, win=((160, 540, 80, 130, ""), (380, 540, 80, 130, "")), door=False) + P(archp(250, 700, 120, 210), "#4a2f28", GOLD, 6), depth=.9, size=.95), grass)
    man = s.add(anushirvan(300, 826))
    man.walk(0, 1.2, x=470, pace=.5)
    man.talk((.4, s.D - .3))
    man.front.hold(1, 94, -150, .6)
    man.back.hold(1, -76, -140, .6)
    for i, x in enumerate((800, 960, 1120, 1290)):
        p = s.add(plain(x, 826 + (i % 2) * 24, i, flip=-1))
        p.hold.at["r"] = 15
        p.head.at["r"] = 10
        p.lean(1.4 + i * .25, 0, .7).head.to(1.4 + i * .25, .7, r=-6)
    c = s.add(child(880, 860, 0, flip=-1))
    c.walk(1.8, 1.6, x=690, pace=.36)
    s.cam((0, 60, 60, 1.2), (s.D, -40, 80, 1.4))

    # by day or by night
    s = f.shot(0, 3)
    m = s.D * .42
    s.add(*hall(560, night=True, **COURT), rug(800, 660, 900, 200, "#2f4a5a", "#1a2550"))
    s.add(bed(480, 800, 500), candle(180, 806, 1.05))
    sleeper = s.add(lying(anushirvan(0, 0, hat="none", s=1.06, front=(20, -108), back=(-20, -102)), 610, 760, -90))
    sleeper.kids[0].head.shut(0) if sleeper.kids else None
    cover = s.add(quilt(590, 794, 262, 106, "#8a2433"))
    up = s.add(later(anushirvan(560, 712, seated=True, front=(50, -80), back=(-50, -70)), m + .5, .3))
    sleeper.hide(m + .5, .3)
    cover.to(m + .5, .4, x=560, y=790, sy=.6)
    who = s.add(plain(1500, 836, 3, front=(74, -130), hatc="#d9c3b0"))
    who.at["sx"] = -1
    lamp = lantern()
    upright(who.front, lamp, 0)
    who.walk(0, m + .3, x=960, pace=.55)
    who.lean(m + 1, 9, .5)
    who.talk((m + 1.3, m + 2.8))
    up.front.hold(m + 1.6, 94, -120, .7)
    up.talk((m + 3, s.D - .4))
    s.cam((0, 60, 60, 1.16), (m, 0, 90, 1.36), (s.D, -50, 100, 1.56))

    # new seed
    s = f.shot(1, 0, 2)
    m = s.D * .4
    s.add(sky("dusk"), coral, Node(more.house(1140, 690, 220, 150), depth=.8, size=.95), dusty)
    s.add(bare_tree(230, 740, 300))
    crop = s.add(field_of(620, 760, 1000, True, 2, depth=.95))
    crop.to(.6, m, sy=.16, o=.55)
    s.add(Node(None, 200, 440, dust=dict(n=210, box=[-300, -200, 900, 380], vx=150, vy=26, sway=50, life=2.6, size=[5, 12], colors=["#5f6b2a", "#4a4a22", "#8a8a3a"], shape="petal")).to(m, .8, o=0))
    he = s.add(plain(480, 846, 0, s=1.1))
    she = s.add(plain(330, 846, 1, s=1.06))
    he.front.hold(.3, 40, -230, .5).shake(.8, m, 16, .5)
    he.back.hold(.3, -60, -210, .5).shake(.8, m, 16, .5)
    she.front.hold(.4, 20, -150, .5)
    he.front.hold(m, 40, -108, .6)
    he.back.hold(m, -34, -100, .6)
    he.head.to(m, .5, r=12).to(m + 1.6, .4, r=-4)
    man = s.add(anushirvan(1500, 846, flip=-1, front=(66, -112)))
    helper = s.add(crier(1640, 836, flip=-1, front=(58, -120), back=(50, -112)))
    helper.front.hand.add(sack(0, 26, .72, r=turned(helper.front, 0)))
    man.walk(m - .8, 2.2, x=850, pace=.5)
    helper.walk(m - .7, 2.3, x=1010, pace=.5)
    for x in (650, 726):
        s.add(later(sack(x, 846, .8), m + 1.7, .3))
    he.front.hold(m + 2, 94, -118, .6)
    man.front.hold(m + 1.8, 92, -118, .6)
    man.talk((m + 1.8, s.D - .4))
    she.front.hold(m + 2.2, 34, -140, .6)
    s.cam((0, -150, 40, 1.2), (m, -60, 60, 1.2), (s.D, -90, 100, 1.5))

    # sheep and wolf
    s = f.shot(1, 2)
    s.add(sky("dawn"), sun(320, 190, 1.1), drift(170, 1, 800, 9), green, grass)
    s.add(trees(("cypress", 1240, 730, 330), ("blossom", 1430, 740, 340), ("blossom", 180, 736, 330), depth=.9))
    s.add(water(770, 150, depth=1))
    beast = s.add(wolf(-200, 790, .82))
    beast.walk(0, 2.4, x=520, pace=.8)
    beast.to(2.5, .9, r=12)
    beast.hold.swing("r", 1.6, 1.2, 0, 3.4, s.D)
    for i, (x, fl) in enumerate(((1010, -1), (1170, -1), (880, -1))):
        p = s.add(lamb(x + 380, 790 + i * 5, 1.15, fl))
        p.walk(.2 + i * .2, 2 + i * .2, x=x, pace=.5)
        p.to(2.8 + i * .2, .6, r=-11)
        p.hold.swing("r", 2, .9, i * .3, 3.6, s.D)
    herd = s.add(plain(1420, 800, 2, flip=-1, s=.98))
    herd.back.hold(1, 14, -120, .5)
    herd.front.hold(1, 60, -200, .6)
    s.add(petals(800, 160, 1500, 22))
    s.cam((0, 0, 60, 1.14), (s.D, -10, 130, 1.5))

    # one is missing
    s = f.shot(2, 0, 1)
    a = 3.2
    s.add(sky("day"), drift(170, 1, 900, 10, -1), coral, Node("".join(more.tent(x, 690, .56, c, d) for x, c, d in ((990, "#2f7a56", "#f0c25a"), (1250, "#7a559c", "#e6bf73"), (1500, "#c4382f", "#f0c25a"))), depth=.8, size=.95), dusty)
    s.add(Node(rect(-190, -74, 380, 84, "#a8743f", INK, 2) + vine(-176, -32, 176, -32, 15, GOLD, 62), 300, 850, size=1.1), rug(300, 760, 330, 34, "#7c1f2c", "#1a3277"))
    flags = s.add(flag(90, 850, 330, "#7a559c"))
    judge = s.add(babak(290, 774, s=1.14))
    page = upright(judge.back, slate(0, -4, .8))
    judge.back.hold(0.01, 30, -120, .01)
    page.at["r"] = turned(judge.back, 0)
    men = [s.add(knight(760 + i * 250, 800 + (i % 2) * 46, i, s=.7, flip=-1)) for i in range(4)]
    for i, h in enumerate(men):
        hold_spear(h.front)
        h.to(0, .01, x=h.at["x"] + 700).step(.05, a - .3, x=h.at["x"])
    judge.front.hold(.6, 96, -150, .5).shake(1, a, 12, .5)
    b = a + 1.2
    judge.head.swing("r", 7, .8, 0, a, b + .6)
    judge.talk((a, a + 1.6), (b + 1, b + 2))
    judge.front.hold(b, 80, -210, .5).shake(b + .5, b + 2, 14, .5)
    for i, h in enumerate(men):
        h.to(b + 1 + i * .15, .35, sx=1)
        h.step(b + 1.4 + i * .15, 3, x=h.now("x") + 480)
    s.cam((0, 0, 60, 1.1), (s.D, -60, 60, 1.22))

    # "Everyone must come"
    s = f.shot(2, 1, 2)
    s.add(sky("dawn"), sun(1200, 190), drift(170, 1, 300, 10), green, Node(None, depth=.85, kids=[city(1080, 700, .95)]), grass)
    s.add(Node(rect(-150, -86, 300, 96, "#a8743f", INK, 2) + vine(-138, -38, 138, -38, 15, GOLD, 60), 560, 850, size=1.1))
    man = s.add(crier(560, 764, s=1.16))
    horn = trumpet()
    man.front.hand.add(horn)
    man.front.hold(0.01, 62, -176, .01)
    horn.at["r"] = turned(man.front, -14)
    man.back.hold(0.01, 46, -168, .01)
    horn.to(1.7, .1, o=0)
    man.front.hold(1.6, 60, -230, .5).shake(2.2, s.D, 10, .5)
    man.back.hold(1.6, -70, -170, .5)
    man.talk((2, s.D - .4))
    man.head.to(1.8, .4, r=-7)
    for i, x in enumerate((900, 1060, 1240, 210)):
        p = s.add(soldier(x, 836 + (i % 2) * 22, i, flip=-1 if x > 560 else 1, s=1.04))
        p.head.to(2 + i * .2, .4, r=-9)
        p.hold.swing("y", 2, .6, i * .2, 2.4, s.D)
    s.cam((0, -60, 30, 1.2), (s.D, -90, 30, 1.44))

    # the king laughs and arms himself
    s = f.shot(2, 2, 3.45)
    a = s.at(1)
    s.add(*room)
    man = s.add(anushirvan(800, 838, s=1.22, back=(-40, -104)))
    man.hold.swing("y", 4, .32, 0, .1, a + .2)
    man.head.talk((.1, a + .2))
    man.head.to(.1, .3, r=-10).to(a + .2, .4, r=0)
    page = s.add(crier(1120, 838, flip=-1, s=1.06, front=(66, -128), back=(58, -120)))
    cap = upright(page.front, extra(helmet(0, 4, 1.15), 0, -4))
    page.walk(0, a, x=985, pace=.4)
    man.front.hold(a - .3, 96, -140, .4)
    cap.to(a + .3, .05, o=0)
    mine = later(extra(helmet(0, 4, 1.15), 0, -4), a + .3, .05)
    man.front.hand.add(mine)
    man.front.hold(a + .4, 30, -262, .8)
    mine.at["r"] = turned(man.front, 0)
    mine.to(a + 1.1, .1, o=0)
    man.head.add(later(Node(helmet(4, -40, 1.24), size=1.6), a + 1.05, .1))
    man.front.hold(a + 1.3, 50, -120, .5)
    lady_ = s.add(lady(480, 836, 0, s=1.06, front=(40, -150)))
    lady_.hold.swing("y", 3, .34, .2, .4, a + .4)
    s.cam((0, 0, 70, 1.3), (s.D, 0, 60, 1.6))

    # past the old man, and one coin more
    s = f.shot(2, 3.45)
    a = s.at(1)
    s.add(sky("day"), sun(1300, 180), drift(170, 1, 400, 10), coral, Node("".join(more.tent(x, 690, .56, c, d) for x, c, d in ((990, "#2f7a56", "#f0c25a"), (1250, "#7a559c", "#e6bf73"))), depth=.8, size=.95), dusty)
    s.add(Node(rect(-190, -74, 380, 84, "#a8743f", INK, 2) + vine(-176, -32, 176, -32, 15, GOLD, 62), 300, 850, size=1.1), rug(300, 760, 330, 34, "#7c1f2c", "#1a3277"), flag(90, 850, 330, "#7a559c"))
    judge = s.add(babak(330, 774, s=1.14))
    for i in range(2):
        h = s.add(knight(1330 + i * 230, 790 + i * 40, i + 1, s=.66, flip=-1))
        h.head.to(.6, .5, r=-6)
    man = s.add(rides(1700, 852, flip=-1, hat="helmet", s=.86, front=(80, -170)))
    club = golden_mace(.8)
    upright(man.front, club, 14)
    man.rider.kids.insert(0, Node(G(scenes.bow(0, 0, 1, 0), "translate(-52 -110) rotate(200) scale(.8)"), size=1))
    man.hold.add(Node(None, 74, -34, s=.95, kids=[coil()]))
    man.gallop(0, a - .6, x=690, ease=OUT)
    man.front.shake(.4, a - .8, 8, .5)
    judge.head.to(.5, .5, r=-5).to(a, .4, r=6)
    gift = purse()
    gift.at.update(s=.8)
    judge.front.hand.add(gift)
    judge.front.hold(a - .8, 96, -124, .6)
    club.to(a - .5, .3, o=0)
    man.front.hold(a - .4, 134, -196, .6)
    s.add(later(Node(C(0, 0, 11, GOLD, INK, 1.4) + C(0, 0, 6, "none", "#a8743f", 1.4), 474, 600, size=2), a + 1.1, .15).to(a + 1.3, .5, x=486, y=640).to(a + 2, .5, y=652, o=0))
    judge.talk((a + .3, s.D - .4))
    s.cam((0, 0, 50, 1.12), (a, -110, 70, 1.3), (s.D, -180, 60, 1.6))

    # in the green forest
    s = f.shot(3, 0, 1)
    a = 1.7
    s.add(sky("day"), drift(150, 1, 500, 10), far_hills(GREENS, 380, .35, 9), Node(None, depth=.8, kids=[big_tree(x, 690 + (i % 2) * 12, 400 + (i * 47) % 70, i + 2) for i, x in enumerate((-60, 200, 470, 1010, 1290, 1560))]), meadow(660, "#a9cf8c", "#6f9a5a"))
    man = s.add(rides(-260, 846, s=.84))
    man.step(0, a + .4, x=470, period=1)
    mate = s.add(knight(-620, 826, 2, s=.68))
    mate.step(0, a + .6, x=130, period=1)
    he = s.add(plain(980, 842, 2, flip=-1, s=1.1))
    she, kid = s.add(plain(1130, 830, 1, flip=-1)), s.add(child(1240, 852, 0, flip=-1))
    he.lean(a - .6, 14, .5).lean(a + .5, 0, .5)
    he.talk((a + .2, s.D - .6))
    he.front.hold(a + .6, 84, -180, .6)
    he.back.hold(a + .6, -70, -170, .6)
    q = a + (s.D - a) * .55
    he.front.hold(q, 60, -120, .6)
    he.back.hold(q, -50, -110, .6)
    he.head.to(q, .5, r=12)
    she.front.hold(q, 20, -146, .6)
    man.head.to(a + 1, .6, r=8)
    s.cam((0, -60, 30, 1.1), (a, 0, 60, 1.2), (s.D, 0, 80, 1.44))

    # tears
    s = f.shot(3, 1, 4)
    a = s.at(1)
    s.add(sky("dusk"), green, Node(None, depth=.8, kids=[big_tree(x, 690, 400, i + 5) for i, x in enumerate((60, 320, 1480))]), meadow(660, "#a9bd8c", "#6f8a5a"))
    s.add(thought(1130, 390, Node(None, 0, 60, s=.62, kids=[Node(more.house(-190, 40, 160, 120, True), size=1), plain(20, 70, 2, s=1), plain(130, 70, 3, s=1, flip=-1)]), t=.2, s=.95))
    man = s.add(anushirvan(700, 846, s=1.36))
    man.head.to(.1, .7, r=10).to(a + .2, .5, r=-4)
    tears(man, .3, s.D - .5)
    man.front.hold(.6, 24, -150, .7).hold(a + .2, 84, -170, .6)
    man.talk((a, s.D - .7))
    s.cam((0, 60, 40, 1.14), (s.D, 90, 40, 1.34))

    # a wall out of the sea
    s = f.shot(3, 4)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 600, 10), far_hills(None, 420, .35, 21))
    s.add(water(610, 420, "#7fa9cf", "#41709c", depth=.95))
    grow = Node(None, 860, 1030, sy=.36, kids=[Node(G(wall(0, 0, 1100, 620, "#c9bda8", "#8f8068"), ""), size=.95)])
    for k in range(4):
        grow.to(.4 + k * (s.D - 3.4) / 4, .8, sy=.52 + k * .16)
    s.add(grow)
    door = wings(1240, 840, 210, 270, "#5f6b7a", "#8793a3")
    gate = Node(P(archp(1135, 840, 210, 270), "#2a2438", INK, 14) + P(archp(1135, 840, 210, 270), "none", "#8793a3", 8), size=1)
    s.add(later(gate, s.D - 3.2, .5))
    for q, w in zip((-1, 1), door):
        w.at.update(o=0, sx=.1)
        w.to(s.D - 3.1, .4, o=1).to(s.D - 2.5, 1.1, IN, sx=1)
    s.add(Node(None, depth=1, kids=[water(836, 260, "#7fa9cf", "#41709c", depth=1)]))
    ship = s.add(Boat(-240, 850, .74))
    ship.to(0, 3.4, LINEAR, x=420)
    ship.deck.add(mason(-90, -40, 4, s=.92), mason(60, -40, 0, s=.92))
    s.add(*door)
    for i, (x, n) in enumerate(((930, 1), (1090, 2), (1400, 5))):
        p = mason(x, 1030 - 620 * .36 + 36, n, s=.8, flip=-1 if i else 1, front=(56, -70), back=(44, -60))
        for k in range(4):
            p.to(.4 + k * (s.D - 3.4) / 4, .8, y=1066 - 620 * (.52 + k * .16))
        p.front.shake(0, s.D, 22, .5)
        p.lean(0, 12, .01)
        s.nodes.insert(s.nodes.index(grow), p)
    s.cam((0, -60, 40, 1.1), (s.D * .6, 0, 30, 1.06), (s.D, 160, 50, 1.3))

    # Caesar's riders
    s = f.shot(4, 0, 1)
    s.add(sky("gold"), sun(300, 170), far_hills([ROCK[1], ROCK[3]], 430, .35, 5), Node(cypress(80, 690, 200) + "".join(more.tent(x, 700, z, "#5a4a40", "#8a6a4a") for x, z in ((180, .6), (430, .7), (690, .56))), depth=.85, size=.95), meadow(650, *SAND, step=92))
    chief = s.add(monzer(420, 842))
    folk = [s.add(plain(270, 836, 1)), s.add(plain(560, 850, 4)), s.add(child(190, 856, 0))]
    chief.front.hold(.6, 80, -190, .5)
    for i, p in enumerate(folk):
        p.lean(1 + i * .1, -9, .4)
        p.back.hold(1, -40, -190, .5)
        p.walk(1.6 + i * .1, 3, x=p.at["x"] - (240, 60, 240)[i], pace=.36)
    for i in range(4):
        h = s.add(roman_rides(1700 + i * 250, 800 + (i % 2) * 50, i, s=.76, flip=-1))
        hold_spear(h.front, 10)
        h.gallop(0, s.D + .2, x=840 + i * 230)
    s.add(dustcloud(1250, 830, 900, n=36))
    chief.walk(1.8, 2.6, x=300, pace=.45)
    s.cam((0, 40, 40, 1.1), (s.D, 30, 60, 1.24))

    # do not touch a fruit tree
    s = f.shot(4, 1, 2)
    s.add(sky("day"), drift(170, 1, 300, 10), coral, Node("".join(more.tent(x, 700, z, c, d) for x, z, c, d in ((40, .66, "#2b4fa0", "#f0c25a"), (330, .6, "#c4382f", "#e6bf73"), (620, .64, "#2f7a56", "#d9762b"))), depth=.85, size=.95), grass)
    s.add(field_of(1380, 760, 560, True, 3, depth=1))
    fruit = big_tree(1130, 800, 430, 8)
    fruit.art += "".join(C(x, -y, 11, "#d9762b", INK, 1.3) for x, y in ((-120, 270), (-60, 330), (20, 250), (80, 300), (130, 250), (-10, 390), (50, 360), (-90, 240)))
    s.add(fruit)
    rider = s.add(knight(1500, 846, 0, s=.74, flip=-1))
    man = s.add(crier(-60, 842, s=1.14))
    m = 2.2
    man.walk(0, m, x=660, pace=.3)
    man.talk((.5, s.D - .4))
    man.front.hold(.2, 60, -230, .4).shake(.8, m, 10, .4).hold(m + .2, 98, -176, .5)
    man.back.hold(.2, -60, -150, .4)
    for i, x in enumerate((180, 420)):
        p = s.add(soldier(x, 806, i + 1, s=1))
        p.head.to(.9 + i * .5, .4, r=-7)
    thief = s.add(soldier(930, 850, 3, s=1.08, front=(50, -240)))
    thief.head.at["r"] = -9
    thief.turn(m + .6, -1)
    thief.front.hold(m + .5, 30, -108, .6)
    thief.lean(m + 1.4, 14, .6)
    rider.to(m + 1, .4, sx=1)
    rider.step(m + 1.4, s.D - m - 1.3, x=1950)
    s.cam((0, -120, 40, 1.12), (m, 60, 50, 1.16), (s.D, 100, 60, 1.36))

    # three days
    s = f.shot(4, 2, 3)
    s.add(sky("day"), Node(romans_town(860, 780, 340), depth=.92, size=.95))
    s.nodes.insert(1, coral)
    s.add(*wings(1250, 736, 180, 240, "#5a3620"))
    d = s.D / 3
    for i in range(3):
        orb = Node(None, 60, 480, depth=.2, kids=[Node(glow=[200, "#fbe08a4d"]), Node(sunny(0, 0, 44))])
        orb.at["o"] = 0
        orb.to(i * d, .1, o=1).to(i * d + .1, d - .3, LINEAR, x=1500).swing("y", -300, d * 2, 0, i * d, i * d + d).to(i * d + d - .2, .1, o=0)
        s.nodes.insert(1, orb)
    s.add(dusty)
    s.wash("#101c4a", (0, 0), (d - .6, .08), (d, .6), (d + .5, .05), (2 * d - .5, .05), (2 * d, .6), (2 * d + .5, .05), (s.D, .05))
    s.add(extra(more.tent(0, 0, 1, "#2b4fa0", "#c98f28"), 170, 810, 1.25), rug(560, 800, 360, 70))
    s.add(seat(540, 822, "#8a2433", s=1.02))
    man = s.add(anushirvan(540, 784, seated=True, s=1.1, front=(50, -80), back=(-50, -70)))
    man.front.hold(.4, 34, -122, .6)
    man.head.to(d, .6, r=8).to(2 * d, .6, r=-5)
    guard = s.add(soldier(770, 846, 1, s=1.06))
    guard.front.hold(d + .3, 90, -170, .6)
    man.front.hold(d + .6, 80, -150, .5).hold(d + 1.8, 34, -122, .5)
    s.cam((0, -60, 40, 1.12), (s.D, -40, 60, 1.28))

    # Antioch
    s = f.shot(4, 3)
    a = s.at(1)
    s.add(sky("dawn"), sun(200, 190), drift(170, 1, 700, 10), coral, Node(romans_town(420, 1000, 460, y=740), depth=.95, size=.95))
    s.add(garden(920, 740, 300, 400, depth=.95))
    for w in wings(920, 740, 300, 400, "#5a3620"):
        w.depth = .95
        w.to(.5, 1.6, sx=.12)
        s.add(w)
    s.add(grass)
    bid = [s.add(plain(710, 826, 0, flip=-1, s=1)), s.add(plain(1200, 826, 1, flip=-1, s=1)), s.add(roman(1310, 836, 1, flip=-1, s=1.02))]
    for i, p in enumerate(bid):
        p.lean(1.6 + i * .2, 14, .6)
    man = s.add(rides(-160, 852, s=.9))
    man.step(0, a - .4, x=370, period=1)
    man.front.hold(a - .2, 116, -190, .6)
    man.head.talk((a, s.D - .6))
    man.head.to(a - .4, .6, r=-7)
    s.add(petals(920, 420, 600, 34, o=0).to(1.4, .8, o=1))
    s.cam((0, 0, 30, 1.06), (a, 20, 20, 1.2), (s.D, 50, 10, 1.3))

    # the new city, and no more chains
    s = f.shot(5, 0, 1)
    s.add(sky("day"), sun(1300, 170), drift(170, 1, 400, 10), green, Node(None, depth=.85, kids=[Node(cypress(300, 700, 280) + blossom(1330, 706, 260, seed=5) + cypress(1440, 700, 300), size=.95), city(520, 700, .92), city(1090, 696, .92)]), grass)
    man = s.add(anushirvan(420, 842, s=1.18))
    man.front.hold(.4, 92, -170, .6)
    m = s.D * .45
    for i, (n, x) in enumerate(((0, 760), (1, 930), (4, 1090), (2, 1250))):
        p = s.add(plain(x + 260, 838 + (i % 2) * 22, n, flip=-1, front=(34, -96), back=(-20, -96)))
        p.walk(0, 1.7 + i * .05, x=x, pace=.45)
        c = chain(4, 14)
        c.at.update(x=-20, y=-92)
        p.hold.add(c)
        c.to(m + i * .2, .6, IN, y=0, r=18).to(m + 1 + i * .2, .5, o=0)
        p.front.hold(m + .3 + i * .2, 46, -226, .5).shake(m + 1, s.D, 12, .5)
        p.back.hold(m + .3 + i * .2, -56, -216, .5)
        p.hold.swing("y", 4, .5, i * .2, m + .8, s.D)
    s.cam((0, 60, 20, 1.08), (m, 40, 60, 1.24), (s.D, 0, 50, 1.2))

    # the cobbler
    s = f.shot(5, 1, 4)
    a, b = s.at(1), s.at(2)
    s.add(sky("day"), drift(170, 1, 900, 10, -1), green, Node(None, depth=.9, kids=[city(1220, 690, .8)]), grass)
    s.add(Node(None, 150, -50, s=1, kids=[Node(pages.an_house(), size=1.05)]))
    man = s.add(rides(1700, 852, s=.92, flip=-1))
    man.step(0, 1.5, x=1220)
    he = s.add(cobbler(560, 846, s=1.2))
    he.walk(0, 1.1, x=700, pace=.4)
    boot = shoe()
    he.front.hand.add(boot)
    he.front.hold(.5, 70, -220, .4).shake(1, a, 15, .35)
    boot.at["r"] = turned(he.front, 0)
    he.talk((.3, s.D - .4))
    he.lean(.8, 8, .4).lean(a, 0, .4)
    he.back.hold(a, -76, -150, .5)
    he.head.to(b, .4, r=-8)
    he.back.hold(b, -80, -120, .5)
    he.front.hold(b, 90, -130, .5)
    s.add(thought(770, 250, Node(None, 0, 96, s=.56, kids=[Node(more.house(-250, 30, 200, 150), size=1), big_tree(60, 30, 330, 11, True)]), t=a + .1, s=.95).to(b + .2, .6, o=0))
    man.head.to(1.6, .5, r=7)
    man.back.hold(b, -50, -170, .5)
    wife = s.add(lady(450, 838, 2, s=1.02, motif=None, hatc="#e6d5b8"))
    wife.front.hold(1.2, 24, -150, .6)
    s.cam((0, -20, 20, 1.1), (a, -20, 10, 1.16), (s.D, 90, 40, 1.26))

    # green trees at the door
    s = f.shot(5, 4)
    a = 2.1
    s.add(sky("gold"), sun(1300, 180), drift(170, 1, 700, 10), green, Node(None, depth=.9, kids=[city(1220, 690, .8)]), grass)
    s.add(Node(None, 150, -50, kids=[Node(pages.an_house(), size=1.05)]))
    man = s.add(anushirvan(1180, 846, flip=-1, s=1.2))
    man.head.to(.3, .4, r=-6)
    man.hold.swing("y", 2.4, .4, 0, .3, a)
    man.front.hold(a - .6, 92, -170, .6)
    man.talk((a - .8, a + 1))
    he = s.add(cobbler(960, 846, s=1.14))
    he.turn(a + .4, -1)
    he.head.to(.2, .4, r=6)
    spots = ((690, 860, 160), (440, 866, 140), (830, 870, 140))
    for i, (x, y, h) in enumerate(spots):
        s.add(Node(P(cr([(-50, 4), (-24, -13), (22, -13), (52, 4), (26, 13), (-28, 13)], True), "#7a5236", INK, 1.4), x, y, o=0, size=1.3).to(a - .3 + i * .5, .3, o=1))
        t_ = young(h)
        t_.at.update(x=x, y=y, s=.05, o=0)
        s.add(t_.to(a + .1 + i * .5, .1, o=1).to(a + .2 + i * .5, 1.2, BACK, s=1.15))
    dig = s.add(plain(555, 826, 2, s=1.04, front=(52, -112), back=(40, -140)))
    dig.front.hand.add(extra(SPADE, 0, 0, 1, r=turned(dig.front, 0)))
    dig.hold.swing("r", 5, .9, 0, a - .4, a + 2.4)
    wife = s.add(lady(350, 838, 2, s=1.02, motif=None, hatc="#e6d5b8"))
    wife.front.hold(a + 1.4, 60, -210, .6).shake(a + 2, s.D, 10, .5)
    he.front.hold(a + 1.6, 40, -146, .6)
    he.back.hold(a + 1.6, 24, -142, .6)
    s.cam((0, 160, 50, 1.3), (a, 60, 50, 1.2), (s.D, -40, 70, 1.36))

    # Mehras
    s = f.shot(6, 0, 2)
    a = s.at(1)
    s.add(*room, seat(480, 742, "#2b4fa0", s=1.2))
    man = s.add(anushirvan(480, 697, seated=True, s=1.18, front=(54, -76), back=(-54, -70)))
    old = s.add(mehras(1500, 838, flip=-1))
    old.walk(0, 2, x=840, pace=.5)
    for i in range(2):
        p = s.add(roman(1700 + i * 190, 834 + i * 18, i, s=1.04, flip=-1, front=(66, -108), back=(56, -104)))
        p.front.hand.add(Node(more.box(6, 12, 110, 56, ("#7a3b22", "#1f6f78")[i]) + "".join(C(-36 + q * 14, -70 - (q % 3) * 6, 9, GOLD, INK, 1.1) for q in range(7)), size=1.4, r=turned(p.front, 0)))
        p.walk(.1 + i * .1, 2.2, x=1060 + i * 190, pace=.5)
    old.lean(2.1, 18, .5).lean(a - .3, 0, .5)
    old.talk((a, s.D - .4))
    old.front.hold(a, 92, -150, .6).hold(a + 1.8, 20, -146, .6)
    man.head.to(a + .4, .5, r=6)
    man.front.hold(a + 1.4, 24, -130, .7)
    s.cam((0, 60, 40, 1.12), (a, 0, 60, 1.24), (s.D, -40, 60, 1.5))

    # like a spring garden
    s = f.shot(6, 2, 3)
    s.add(sky("dawn"), sun(1240, 180, 1.1), drift(170, 1, 400, 10), green, Node(None, depth=.85, kids=[city(800, 690, .8)]), grass)
    s.add(trees(("blossom", 230, 760, 400), ("blossom", 1390, 760, 400), ("cypress", 470, 740, 330), ("cypress", 1150, 740, 330), depth=.95))
    for i, x in enumerate((90, 330, 560, 1060, 1280, 1500)):
        s.add(Node(pages.iris(0, 0, 1.3, ("#c4382f", "#f0b43c", "#3d62ad")[i % 3]), x, 866, s=.05, size=1.4).to(.3 + i * .15, .9, BACK, s=1))
    man = s.add(anushirvan(440, 842, s=1.22))
    old = s.add(mehras(1160, 842, flip=-1, s=1.16))
    man.walk(0, 1.2, x=690, pace=.45)
    old.walk(0, 1.2, x=905, pace=.45)
    man.front.hold(1.1, 88, -128, .5)
    old.front.hold(1.1, 92, -136, .5)
    man.back.hold(1.8, 60, -150, .6)
    old.lean(1.9, 9, .5)
    man.head.to(2, .5, r=5)
    man.talk((2, s.D - .5))
    s.add(petals(800, 180, 1500, 50))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 70, 1.5))

    # like the sun
    s = f.shot(6, 3)
    a, m = s.D * .36, s.D * .5
    s.add(sky("gold"), shaft(s, 800, 260), Node(None, 800, 260, depth=.2, kids=[Node(glow=[420, "#fff0b0aa"]), Node(sunny(0, 0, 150)).to(0, 200, 0, r=200)]), green, Node(None, depth=.85, kids=[city(270, 690, .7), city(1330, 690, .7)]), grass)
    man = s.add(anushirvan(800, 850, s=1.42))
    steel = upright(man.back, extra(scenes.sword(0, 0, 0, 1), 0, 0, .95), 0)
    man.back.hold(.8, -86, -190, .8)
    steel.at["r"] = 0
    steel.to(.8, .8, r=turned(man.back, 180))
    rose = Node(P("M0 30V-40", "none", "#3f7a4a", 5) + P("M0 6q18 -16 26 -4q-10 14 -26 4Z", "#7fb04a", INK, 1.2) + flower(0, -52, 24, "#c4382f", "#f0c25a", 7) + flower(0, -52, 13, "#e58a97", "#f0c25a", 6), size=1.8, o=0)
    man.front.hand.add(rose)
    man.front.hold(m, 92, -160, .9)
    rose.at["r"] = turned(man.front, 0)
    rose.to(m + .5, .5, o=1)
    crowd = [s.add(plain(x, 858 + (i % 2) * 14, n, flip=1 if x < 800 else -1)) for i, (x, n) in enumerate(((180, 2), (350, 1), (1200, 0), (1370, 3)))] + [s.add(child(500, 872, 1)), s.add(child(1080, 872, 0, flip=-1))]
    for i, p in enumerate(crowd):
        p.walk(.2 + i * .1, 1.2, x=p.at["x"] + (60 if p.at["sx"] > 0 else -60), pace=.4)
        p.front.hold(m + .6 + i * .15, 50, -220, .5).shake(m + 1.2, s.D, 11, .5)
    s.add(petals(800, 160, 1500, 40, o=0).to(m, 1, o=1))
    s.cam((0, 0, -20, 1.3), (a, 0, 0, 1.2), (s.D, 0, 20, 1.06))
    return f
