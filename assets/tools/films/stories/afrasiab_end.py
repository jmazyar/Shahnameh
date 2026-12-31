"""The end of Afrasiab."""
from cast import *
from sets import *
from stage import Film
from akvan import sea
from bizhan import khosrow
from episodes import _wool
from ferdowsi_son import desk, pen, poet
from hushang import smoke
from manuchehr import aim, later
from shirin import tears
from siavash_turan import city, garsivaz

WOOL, ROPE, HOAR = "#b99a6b", "#e6bf73", "#e6e0d6"
EVIL = "#c4483a66"
STAND = {"front": (34, -108), "back": (-28, -102)}


def afrasiab(x, y, **k):
    """Afrasiab, whose hair is white by now."""
    return Person(x, y, "#1b3a3a", "#7c1f2c", "crown", HOAR, **{"hair": HOAR, "s": 1.16, **STAND, **k})


def fled(x, y, **k):
    """Afrasiab without his crown."""
    return Person(x, y, "#1b3a3a", "#7c1f2c", "none", HOAR, **{"hair": HOAR, "s": 1.12, **STAND, **k})


def hum(x, y, **k):
    """The hermit, in rough wool, with his rope."""
    p = Person(x, y, WOOL, None, "none", "#f3efe6", **{"skin": more.SK2, "hair": "#8d8478", "s": 1.12, **STAND, **k})
    robe = cr([(-46, 0), (-38, -60), (-30, -104), (-36, -160), (-24, -184), (0, -190), (24, -184), (36, -160), (30, -104), (40, -60), (50, 0), (0, 8)], True)
    p.body.art = _wool(robe) + P(cr([(-31, -106), (0, -100), (31, -106), (31, -96), (0, -90), (-31, -96)], True), "#5a3620", INK, 1.2) + P(rib([(1, -186), (2, -204)], [9, 8], 4), more.SK2, INK, 1.1)
    p.head.art += G(P(cr([(-23, -228), (-21, -254), (2, -268), (24, -252), (25, -232), (6, -246)], True), "#8a6a42", INK, 1.2), "translate(-1 196)")
    return p


def line(d, w=4):
    return P(d, "none", INK, w + 3) + P(d, "none", ROPE, w)


def coil(**k):
    """A rope in the hand."""
    return Node("".join(line(f"M{-16 + i * 3} 0C-26 40 26 40 {16 - i * 3} 0", 3) for i in range(3)), size=1.4, **k)


def bound(p, t=0):
    """Ties the hands of someone, from t on."""
    p.front.hold(t, 32, -104, .4)
    p.back.hold(t, 14, -102, .4)
    knots = Node("".join(line(f"M10 {-112 + k * 6}q14 7 28 0", 3) for k in range(3)), size=1.4)
    p.hold.add(later(knots, t + .4, .2) if t else knots)
    return knots


def rope(x0, y0, x1, y1, sag=30, **k):
    """A rope from one hand to another; its sx and sy stretch it."""
    return Node(line(f"M0 0Q{(x1 - x0) / 2} {(y1 - y0) / 2 + sag} {x1 - x0} {y1 - y0}"), x0, y0, size=1.1, **k)


def turan(x, y, **k):
    """One of Afrasiab's men."""
    return Person(x, y, "#3b2a4a", None, "helmet", "#1b1118", **{"s": 1, **STAND, **k})


def lake():
    """The lake on the right: what lies behind a swimmer, and what is in front of him."""
    d = cr([(1010, 716), (1150, 690), (1450, 684), (1880, 690), (1880, 1070), (960, 1070), (920, 940), (930, 810)], True)
    art = P(d, lg("#6f9cc4", "#2b4f86"), INK, 1.8)
    r = random.Random(4)
    for i in range(80):
        x, y, w = r.uniform(1010, 1800), r.uniform(712, 1000), r.uniform(20, 44)
        art += P(cr([(x, y), (x + w / 2, y - 5), (x + w, y), (x + w * 1.5, y - 5), (x + w * 2, y)]), "none", "#dfeaf3" if i % 2 else "#8fb3d6", 1.6)
    for i, (x, y) in enumerate(((1130, 698), (1060, 712), (996, 738), (952, 780), (930, 826), (924, 876), (930, 930), (950, 990))):
        art += lump(x, y, 74, 40, more.NIGHT[i % 3])
    return Node(art, size=.9), Node(clip("M800 792H1900V1090H800Z", art), size=.9)


def ring(x, y, t, s=1):
    """A ring that spreads on the water."""
    return Node(P("M-60 0A60 13 0 1 0 60 0A60 13 0 1 0 -60 0Z", "none", "#eef5fb", 3), x, y, s=.3 * s, o=0, size=1.6).to(t, .1, o=.95).to(t + .1, 1.4, OUT, s=1.7 * s).to(t + .7, .8, o=0)


def splash(x, y, t):
    drops = "".join(P(rib([(a * .2, 0), (a * .7, -h * .7), (a, -h)], [9, 6, 0], 8), "#cfe2f2", "#4b5f74", 1.2) for a, h in ((-90, 60), (-58, 110), (-24, 140), (14, 150), (48, 118), (86, 66)))
    return Node(drops, x, y, sy=.05, o=0, size=1.2).to(t, .05, o=1).to(t, .3, OUT, sy=1).to(t + .35, .45, IN, sy=.05).to(t + .7, .15, o=0)


def mountain():
    """The mountain with the cave, whose floor is at y = 790 between x = 560 and 860."""
    back = rect(430, 640, 500, 180, more.NIGHT[0][1]) + rocks([(-240, 560), (60, 430), (330, 240), (640, 90), (900, 130), (1120, 330), (1330, 560), (1860, 660)], 560, 124, more.NIGHT, 8)
    hole = cr([(525, 800), (520, 650), (560, 510), (710, 430), (860, 510), (900, 650), (895, 800)], True)
    art = back + P(hole, lg("#1a1630", "#5a4668"), INK, 3)
    for i, (x, y) in enumerate([(e, c) for c in (790, 730, 670, 610) for e in (516, 904)] + [(710 + math.cos(k * math.pi / 8) * 188, 600 - math.sin(k * math.pi / 8) * 172) for k in range(9)]):
        art += lump(x, y, 84, 56, more.NIGHT[i % 3])
    return Node(art, size=.8)


def inside():
    """In the cave: the night is at its mouth, on the left."""
    back, low, high = cave()
    d = cr([(-60, 720), (-40, 380), (90, 230), (270, 300), (350, 520), (340, 730)], True)
    r = random.Random(2)
    night = P(d, lg("#0d1a47", "#4a76b4"), "#0d0b1a", 6) + clip(d, "".join(C(r.uniform(-60, 340), r.uniform(240, 600), 1.8, "#f0d078") for _ in range(40)) + C(150, 360, 30, "#f6e7b0", GOLD, 2) + field(-60, 640, 350, 720, 44, .8))
    return [back, Node(night, depth=.8, size=.8), low, high]


def film():
    f = Film("afrasiab-end", "#2f5a3a")
    court = hall(560, a="#1b3a3a", b="#c4382f", bg="#e6d3b4", night=True)
    peak, (water_, near), ground = mountain(), lake(), meadow(770, "#8fae8c", "#5f8a70", depth=1)
    gang = Node(more.castle(-280, 0, 560, 330, "#1b3a3a", "#7c1f2c", win=((-220, -110, 70, 100, ""), (150, -110, 70, 100, ""))), 1180, 690, depth=.9)

    # before the city of Gang
    s = f.shot(0, 0, 2)
    s.add(sky("day"), sun(260, 170), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 420, .3, 5))
    s.add(flag(1010, 420, 200, "#2b2630", depth=.9), flag(1360, 420, 200, "#2b2630", seed=3, depth=.9), *[turan(x, 414, s=.42, flip=-1, depth=.9) for x in (1080, 1270)], gang, meadow(670, *SAND, step=92))
    a = s.at(1)
    men = [s.add(soldier(-330 + i % 4 * 100, 770 + i // 4 * 44, i, s=.94)) for i in range(8)]
    for i, m in enumerate(men):
        m.front.hand.add(spear(200))
        m.walk(0, 2.4, x=m.at["x"] + 440, pace=.5)
    lord = s.add(khosrow(-60, 836, **STAND))
    lord.walk(0, 2.6, x=620, pace=.5)
    lord.front.hold(2.8, 96, -190, .6).hold(a - .3, 30, -120, .6)
    lord.talk((2.9, a - .5))
    s.add(thought(640, 285, portrait("crown", None, s=1.05), t=a, s=1).to(a + 2.8, .6, o=0))
    s.add(thought(700, 285, portrait("crown", "#1b1118", s=1.05), t=a + 3.2, s=.9, light=EVIL))
    lord.head.to(a + .2, .6, r=-8).to(a + 3.4, .8, r=12)
    lord.front.hold(a + 3, 16, -140, .6)
    s.cam((0, -120, 50, 1.14), (2.6, 0, 40, 1.12), (a, 0, 40, 1.14), (s.D, 0, 70, 1.3))

    # under the wall
    s = f.shot(0, 2, 3)
    burn = s.D * .34
    fall = s.D * .56
    s.add(sky("gold"), city(800, 600, .8, depth=.9))
    def bricks_(x, y, w, h):
        o = rect(x, y, w, h, "#d9b98c", INK, 1.8)
        for r in range(int(h / 26)):
            o += "".join(rect(x + c * 48 + r % 2 * 24, y + r * 26, 44, 22, mix("#e6cfa4", "#c08f5f", (c * 5 + r * 3) % 7 / 7), "#8a5a3c", 1) for c in range(int((w - r % 2 * 24) / 48)))
        return o
    earth = rect(L, 596, WIDE, 500, lg("#9a7a55", "#4a3626"), INK, 2) + "".join(lump(R.uniform(L, L + WIDE), R.uniform(850, 1000), 60, 30, ROCK[i % 4]) for i in range(40))
    hole = cr([(L - 60, 640), (300, 634), (800, 640), (1180, 650), (1230, 740), (1180, 836), (500, 842), (L - 60, 842)], True)
    s.add(Node(earth + P(hole, lg("#33233f", "#1b1424"), INK, 3), size=.9))
    s.add(Node(G(bricks_(L, 250, 700, 346) + merlons(L, 250, 700, "#7c1f2c") + bricks_(1140, 250, 700, 346) + merlons(1140, 250, 700, "#7c1f2c")), size=.8))
    s.add(Node(None, 800, 760, glow=[420, "#f9843c88"], o=0).to(burn, .8, o=1))
    for i, x in enumerate((520, 680, 840, 1000, 1120)):
        s.add(Node(rect(-9, -192, 18, 192, "#a8743f", INK, 1.6) + rect(-40, -200, 80, 14, "#8a5a3c", INK, 1.6), x, 838, size=1.1).to(fall - .2 + i * .05, .4, IN, r=(-1) ** i * 80, o=0))
    miners = [s.add(soldier(x, 832, i, s=.66)) for i, x in enumerate((420, 590, 750, 910, 1080))]
    for i, m in enumerate(miners):
        pick = extra(P("M-4 20V-96H4V20Z", "#a8743f", INK, 1.4) + P("M-44 -78Q0 -112 44 -78Q0 -96 -44 -78Z", "#c9d3de", INK, 1.4), size=1.2)
        m.front.hand.add(pick)
        aim(m.front, pick, 0, 40, .01)
        m.front.swing("r", 24, .8, i * .2, 0, burn - .2)
        m.turn(burn - .4 + i * .04, -1)
        m.walk(burn - .2, 1.6, x=m.at["x"] - 1000, pace=.3)
    s.add(fire(820, 842, 680, 230, 16, 3, o=0).to(burn, .6, o=1), sparks(820, 800, 640, o=0).to(burn, .4, o=1))
    for i in range(12):
        c, r = i % 4, i // 4
        X, Y = 460 + c * 170, 250 + r * 116
        part = bricks_(-85, -58, 170, 116) + (merlons(-85, -58, 170, "#7c1f2c") if r == 0 else "")
        t = fall + (2 - r) * .13 + abs(c - 1.5) * .06
        s.add(Node(part, X + 85, Y + 58, size=.8).to(t, .9, IN, y=690 + r * -34 + c % 2 * 20, r=(c - 1.5) * 26 + (r - 1) * 14, x=X + 85 + (c - 1.5) * 30))
    s.add(Node(bricks_(460, 250, 680, 346) + merlons(460, 250, 680, "#7c1f2c"), size=.8).to(fall - .05, .05, o=0))
    s.add(later(dustcloud(800, 640, 900, "#e8cfaecc", 70), fall + .5, .3), later(dustcloud(800, 560, 700, "#c9a98299", 50), fall + .7, .3), smoke(800, 520, 260, 20, 40, o=0).to(burn + .6, .6, o=.8))
    s.cam((0, 0, 90, 1.34), (burn, 0, 70, 1.24), (fall, 0, 20, 1.1), (s.D, 0, 20, 1.14))

    # on the roof
    s = f.shot(0, 3, 4)
    s.add(sky("red"), city(250, 660, .5, depth=.6), city(1240, 670, .56, depth=.65), Node(None, 1100, 640, glow=[420, "#f9843c77"]).swing("s", .06, 1.1))
    s.add(fire(1010, 680, 360, 120, 8, 5), smoke(1060, 560, 170, 34, 70), smoke(330, 580, 80, -40, 34))
    s.add(Node(rect(L, 690, WIDE, 60, "#1b3a3a", INK, 2) + vine(L + 6, 720, L + WIDE, 720, 15, GOLD, 80, "#e6c36a") + merlons(L, 690, WIDE, "#7c1f2c", 52) + rect(L, 750, WIDE, 400, lg("#d9b98c", "#a8865f"), INK, 2), size=.8))
    king_ = s.add(afrasiab(330, 832, **STAND))
    king_.walk(0, 1.3, x=640, pace=.4)
    king_.front.hold(1.3, 44, -226, .4).hold(2.5, 96, -170, .4)
    king_.lean(1.4, 8, .5).lean(2.5, -6, .4)
    king_.back.hold(2.5, -70, -170, .4)
    s.cam((0, 0, 50, 1.16), (s.D, 0, 60, 1.34))

    # goodbye to the throne
    s = f.shot(0, 4)
    s.add(*court, rug(800, 640, 1000, 200, "#1b3a3a", "#7c1f2c"), seat(560, 742, "#5a1f2b", s=1.18), candle(330, 680, 1))
    out = archp(1180, 600, 190, 330)
    s.add(Node(P(out, lg("#0d0b1a", "#33233f"), GOLD, 7) + "".join(P(f"M{1196 + i * 8} {596 - i * 20}H{1354 - i * 8}", "none", "#6d6590", 5) for i in range(5)), size=1.1))
    s.add(Node(tiles(0, -316, 176, 316, "#1b3a3a", "#c4382f", "#e6d3b4", 26) + rect(0, -316, 176, 316, "none", GOLD, 5), 1187, 602, size=1.1).to(1.5, .8, sx=.12))
    go = 2.3
    king_ = s.add(afrasiab(760, 822, flip=-1, front=(80, -130), back=(-28, -102)).hide(.75, .1))
    bare = s.add(later(fled(760, 822, s=1.16, flip=-1, front=(60, -210), back=(50, -206)), .75, .1))
    king_.front.hold(.1, 30, -232, .5)
    king_.back.hold(.1, 4, -232, .5)
    crown_ = s.add(later(Node(crown(0, 0, 1.3), 750, 535, size=1.6), .75, .05))
    crown_.to(.95, .8, x=560, y=622)
    bare.front.hold(.95, 98, -150, .6).hold(1.9, 34, -108, .4)
    bare.back.hold(.95, 60, -130, .6).hold(1.9, -28, -102, .4)
    bare.head.to(1.1, .4, r=14).to(go, .3, r=0)
    bare.turn(go - .2, 1)
    light = extra(P("M-5 10V-60H5V10Z", "#7a4a2a", INK, 1.4) + flame([(0, -58), (4, -76), (-3, -92), (2, -112)], 11), size=1.4)
    light.add(Node(None, 0, -80, glow=[150, "#f9b84c66"]))
    bare.front.hand.add(later(light, go, .3))
    bare.front.hold(go, 70, -150, .4)
    aim(bare.front, light, go, 6, .3)
    bare.walk(go, 1.5, x=1270, y=625, s=.96, pace=.34)
    bare.to(go + 1.5, .6, x=1282, y=600, s=.84).hide(go + 1.9, .35)
    s.cam((0, -140, 60, 1.3), (go - .3, -80, 60, 1.26), (go + 1.4, 160, 60, 1.24), (s.D, 240, 60, 1.36))

    # the wide sea
    s = f.shot(1, 0, 4)
    s.add(sky("dusk"), sun(1130, 330, .9), drift(180, 1, 400, 12), *sea(520))
    a, b, c = s.at(1), s.at(2), s.at(3)
    ship = Boat(1010, 760, .92, sail="#e3c7a0")
    sail = ship.hold.kids[1]
    sail.at.update(sy=.1, y=-333)
    s.add(ship)
    s.add(Node(P(cr([(L - 40, 650), (200, 660), (560, 700), (760, 790), (800, 900), (700, 1080), (L - 40, 1080)], True), lg(*SAND), INK, 1.8) + "".join(lump(x, y, 60, 34, ROCK[i % 4]) for i, (x, y) in enumerate(((630, 730), (720, 780), (782, 850), (60, 680), (-60, 720)))), size=.8))
    old = s.add(Person(620, 822, "#8a7a5a", None, "cap", "#f7f3ea", **{"hatc": "#1f6f78", "motif": "#d9c08a", "s": 1.06, "flip": -1, **STAND}))
    king_ = s.add(fled(-160, 830))
    mates = [s.add(turan(-290 - i * 120, 820 + i * 14)) for i in range(2)]
    king_.walk(0, a - .2, x=390, pace=.4)
    for i, m in enumerate(mates):
        m.walk(0, a, x=230 - i * 130, pace=.4)
        m.front.hold(a + 2, 18, -140, .6)
    old.talk((a + .2, b - .4))
    old.front.hold(a, 80, -140, .5).hold(a + 2.8, 30, -120, .4)
    old.turn(a + 3, 1)
    old.front.hold(a + 3.3, 96, -180, .5).shake(a + 4, b - .3, 12, .8)
    old.turn(b - .3, -1)
    old.head.to(a + 4.6, .3, r=8).to(a + 5, .3, r=-7).to(a + 5.4, .3, r=0)
    king_.head.to(a + 3, .7, r=-7)
    king_.talk((b, c - .2))
    king_.front.hold(b, 92, -170, .4).shake(b + .5, c - 1, 12, .5).hold(c - .8, 34, -108, .4)
    king_.walk(c - .7, .9, x=720, y=812, pace=.3)
    for i, m in enumerate(mates):
        m.walk(c - .7, 1.1, x=640 - i * 110, y=812, pace=.3)
        m.hide(c + .2, .3)
    king_.hide(c + .1, .3)
    aboard = [ship.deck.add(later(q, c + .2, .3)).kids[-1] for q in (fled(-70, -40, s=1.02, front=(90, -170)), turan(-165, -40, s=.92), turan(150, -40, s=.92, flip=-1, front=(60, -200), back=(40, -190)))]
    aboard[2].front.shake(c + .4, s.D, 20, .5)
    old.to(c - .7, .5, y=770, x=520)
    old.front.hold(c + .6, 20, -146, .5)
    old.turn(c, 1)
    sail.to(c + .4, 1.5, sy=1, y=0)
    ship.to(c + 1.7, s.D - c - 1.5, IN, x=1240)
    s.cam((0, -90, 40, 1.12), (a, -110, 50, 1.22), (b, -110, 50, 1.22), (c - .6, 20, 40, 1.14), (s.D, 100, 40, 1.14))

    # seven months
    s = f.shot(1, 4, 5)
    dark = Node(rect(L, T, WIDE, HIGH, lg(*SKIES["night"])), depth=.15, size=.3, o=0)
    s.add(sky("day"), dark.to(s.D * .28, .5, o=1).to(s.D * .66, .6, o=0), twinkle(30, o=0).to(s.D * .3, .4, o=1).to(s.D * .66, .4, o=0))
    s.add(sun(500, 200, .9).to(0, s.D * .36, IN, x=1500, y=600), later(moonlight(300, 440), s.D * .28, .3).to(s.D * .28, s.D * .48, LINEAR, x=1420, y=260).to(s.D * .66, .3, o=0), later(sun(100, 560, .9), s.D * .62, .3).to(s.D * .62, s.D * .4, OUT, x=420, y=190))
    waves_ = sea(560)
    s.add(*waves_[:2], Boat(230, 660, .5, sail="#d9762b").to(0, s.D, LINEAR, x=460), waves_[2])
    ship = s.add(Boat(520, 790, 1, sail="#5b3a8a"))
    ship.to(0, s.D, LINEAR, x=960)
    lord, mate = khosrow(120, -40, s=1, front=(96, -160), back=(-28, -102)), rostam(-100, -40, s=1, front=(34, -108))
    ship.deck.add(mate, lord)
    lord.front.hold(s.D * .5, 44, -226, .5)
    mate.front.hold(s.D * .4, 80, -170, .5)
    s.add(waves_[3])
    s.cam((0, 0, 40, 1.14), (s.D, 0, 40, 1.2))

    # the castle on the other side
    s = f.shot(1, 5)
    day = s.D * .5
    s.add(sky("night"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["dawn"])), depth=.15, size=.3, o=0).to(day - .4, .8, o=1), moonlight(1200, 170).to(day - .4, .6, o=0), far_hills(more.NIGHT, 440, .35, 15))
    s.add(Node(more.castle(-250, 0, 500, 320, more.TE, more.OR, win=((-190, -110, 64, 94, ""), (130, -110, 64, 94, ""))), 640, 690, depth=.95, size=.9), meadow(670, "#a9bf98", "#6f9a7a"))
    s.add(trees(("cypress", 270, 740, 330), ("blossom", 1010, 740, 300), depth=.95))
    s.add(Node(P(archp(-46, 0, 92, 136), lg("#0d0b1a", "#33233f"), GOLD, 5), 640, 690, depth=.95, size=1.2))
    veil = Node(wash="#0d1a47", o=.38).to(day - .4, .8, o=0)
    thief = s.add(fled(640, 700, s=.5, o=0).show(.1, .4))
    thief.walk(.3, 1, x=790, y=826, s=1.1, pace=.3)
    thief.head.swing("r", 10, .9, 0, 1.2, 2)
    thief.walk(1.3, 2.2, x=1780, pace=.3)
    s.add(veil)
    lord = s.add(khosrow(-220, 832, **STAND))
    lads = [s.add(soldier(-340 - i * 110, 812 + i % 2 * 24, i, s=1)) for i in range(3)]
    lord.walk(day - .2, 1.5, x=560, pace=.36)
    for i, m in enumerate(lads):
        m.walk(day - .1, 1.6, x=390 - i * 130, pace=.36)
        m.front.hold(day + 2.1, 90, -170, .4)
    lord.front.hold(day + 1.6, 84, -140, .4)
    lord.back.hold(day + 1.6, -80, -140, .4)
    lord.head.to(day + 1.5, .3, r=-9).to(day + 2.2, .5, r=9)
    s.cam((0, 0, 60, 1.26), (1.4, 60, 50, 1.16), (day, -40, 50, 1.16), (s.D, -110, 60, 1.34))

    # the mountain of the hermit
    s = f.shot(2, 0, 2)
    s.add(sky("dusk"), drift(150, 1, 200, 10), peak, ground, water_, near, trees(("cypress", 250, 850, 300), depth=1))
    a = s.at(1)
    king_ = s.add(fled(-120, 850, s=1.06))
    king_.walk(0, a - 1.1, x=640, y=812, s=1, pace=.4)
    king_.turn(a - 1.1, -1)
    king_.head.swing("r", 7, .8, 0, a - 1.1, a - .3)
    king_.turn(a - .4, 1)
    king_.walk(a - .3, 1, x=770, y=790, s=.86, pace=.4)
    king_.hide(a + .1, .6)
    monk = s.add(hum(-160, 842))
    monk.walk(a + .4, 1.9, x=440, pace=.5)
    monk.front.hold(a + 2.4, 44, -168, .7)
    monk.back.hold(a + 2.4, 30, -164, .7)
    monk.head.to(a + 2.6, .7, r=-9)
    s.cam((0, -60, 0, 1.02), (a, -100, 50, 1.16), (a + 2, -230, 60, 1.34), (s.D, -260, 70, 1.5))

    # someone weeps in the rock
    s = f.shot(2, 2, 5)
    s.add(*inside())
    a, b = s.at(1), s.at(2)
    sad = s.add(fled(1010, 832, flip=-1, seated=True, front=(20, -140), back=(4, -136)))
    sad.head.at["r"] = 14
    tears(sad, 0, s.D)
    s.add(Node(None, 1010, 700, glow=[330, "#8f86c455"]))
    sad.hold.swing("r", 2, 1.1)
    sad.front.hold(a, 74, -120, .6).hold(b, 80, -90, .5)
    sad.talk((a, s.D - .3))
    sad.head.to(a, .6, r=-7)
    s.add(thought(1010, 325, Node(crown(0, 0, 3), 0, 60, size=2.4), t=a + .1, s=.8).to(b - .2, .6, o=0))
    s.add(thought(1010, 325, *[Node(None, x, 80, s=.46, kids=[turan(0, 0)]) for x in (-90, 0, 90)], t=b + .3, s=1).to(s.D - .5, .5, o=0))
    monk = s.add(hum(60, 800, s=1))
    monk.walk(.2, 1.3, x=300, pace=.45)
    monk.front.hold(1.5, 34, -206, .5)
    monk.lean(1.6, 8, .6)
    s.cam((0, 60, 50, 1.2), (a, -40, 50, 1.18), (s.D, -110, 60, 1.34))

    # his rope
    s = f.shot(2, 5)
    s.add(sky("night"), twinkle(), moonlight(200, 190), peak, ground, water_, near, trees(("cypress", 210, 850, 300), depth=1))
    a = s.at(1)
    sad = s.add(fled(745, 806, s=1.06, flip=-1, seated=True, front=(20, -140), back=(4, -136)))
    sad.head.at["r"] = 14
    monk = s.add(hum(400, 838))
    monk.head.to(.2, .4, r=-7)
    monk.front.hold(.4, 50, -220, .5).hold(a - .8, 28, -98, .4)
    monk.talk((.6, a - .9))
    lasso = coil(o=0).show(a - .4, .15)
    monk.front.hand.add(lasso)
    monk.front.hold(a - .3, 60, -140, .4)
    monk.walk(a, 1, x=570, y=826, pace=.36)
    up = s.add(later(fled(745, 822, flip=-1), a + .7, .25))
    sad.hide(a + .75, .25)
    up.front.hold(a + .8, 60, -170, .3)
    up.lean(a + .8, -8, .4).lean(a + 1.6, 0, .5)
    monk.front.hold(a + 1.1, 90, -125, .4)
    monk.back.hold(a + 1.1, 76, -110, .4)
    bound(up, a + 1.6)
    lasso.to(a + 2, .2, o=0)
    tie = s.add(later(rope(660, 688, 709, 704, 10), a + 2.1, .15))
    monk.walk(a + 2.5, .9, x=480, pace=.45)
    tie.to(a + 2.5, .9, LINEAR, x=572, y=686, sx=2.8, sy=1.1)
    monk.back.hold(a + 2.5, -30, -100, .5)
    s.nodes.remove(monk)
    s.add(monk)
    s.cam((0, -230, 60, 1.34), (a, -190, 60, 1.34), (s.D, -170, 70, 1.5))

    # a little looser
    s = f.shot(3)
    s.add(sky("night"), twinkle(), moonlight(200, 190), peak, ground, water_, trees(("cypress", 210, 850, 300), depth=1))
    a, b = s.at(1), s.at(2)
    sad = s.add(fled(780, 832, flip=-1))
    near_ = s.add(near)
    monk = s.add(hum(530, 838, front=(80, -124)))
    knots = bound(sad)
    tie = s.add(rope(620, 699, 745, 716, 26))
    sad.talk((.3, a - .4))
    sad.lean(.6, 12, .6)
    sad.head.swing("r", 5, .8, 0, .4, a)
    tears(sad, 1.6, b - .4)
    sad.lean(a + .3, 0, .6)
    monk.head.to(a - 1, .6, r=10)
    monk.back.hold(a - .8, 20, -138, .6)
    monk.walk(a + .5, .7, x=610, pace=.35)
    tie.to(a + .5, .7, LINEAR, x=700, sx=.36, sy=1)
    monk.front.hold(a + 1.1, 104, -108, .4).shake(a + 1.4, b - .4, 8, .4)
    monk.back.hold(a + 1.1, 90, -104, .4).shake(a + 1.5, b - .4, 8, .4)
    knots.to(a + 1.6, .8, sx=1.25, sy=1.5, y=52)
    tie.to(b - .1, .2, o=0)
    knots.to(b, .35, IN, y=120).to(b + .2, .2, o=0)
    sad.front.hold(b - .1, 90, -190, .25)
    sad.back.hold(b - .1, -80, -190, .25)
    monk.lean(b, -14, .25).lean(b + .7, 8, .5)
    monk.front.hold(b, 90, -140, .3).hold(b + 1, 96, -150, .4)
    monk.back.hold(b, -60, -170, .3).hold(b + 1, -30, -100, .4)
    sad.turn(b + .3, 1)
    sad.walk(b + .5, .7, x=930, y=812, pace=.24)
    sad.to(b + 1.2, .45, OUT, x=1090, y=690, r=50).to(b + 1.65, .5, IN, x=1230, y=1180, r=112)
    sad.hide(b + 2.2, .1)
    s.add(splash(1230, 800, b + 1.85), ring(1230, 806, b + 2, 1), ring(1230, 806, b + 2.7, 1.3), ring(1230, 806, b + 3.5, 1.5))
    monk.walk(b + 1.4, 1, x=800, pace=.34)
    monk.front.hold(b + 2.6, 90, -110, .6)
    monk.head.to(b + 2.6, .6, r=10)
    s.cam((0, -140, 70, 1.5), (a, -110, 70, 1.5), (b, -40, 60, 1.34), (b + 1.4, 130, 50, 1.2), (s.D, 200, 60, 1.34))

    # the shore, in the morning
    shore = [sky("dawn"), sun(1260, 210), far_hills(more.NIGHT, 430, .35, 35), meadow(660, "#cfdcae", "#93b584", depth=1), water_, trees(("cypress", 80, 730, 300), ("blossom", 230, 730, 300), depth=.95)]
    s = f.shot(4, 0, 3)
    s.add(*shore, near)
    a, b = s.at(1), s.at(2)
    monk = s.add(hum(830, 822, flip=-1))
    lads = [s.add(soldier(-300 - i * 100, 786, i + 1, s=.98)) for i in range(3)]
    old, lord = s.add(king(-240, 826, s=1.12, **STAND)), s.add(khosrow(-90, 836, **STAND))
    for p, x in ((lord, 620), (old, 460), *zip(lads, (330, 225, 120))):
        p.walk(0, a - .1, x=x, pace=.42)
    monk.lean(a - .8, 12, .4).lean(a - .2, 0, .3)
    monk.talk((a, b - .3))
    monk.front.hold(a, 84, -140, .4)
    monk.turn(a + .8, 1)
    monk.front.hold(a + 1, 96, -170, .4)
    s.add(thought(850, 265, portrait("turban", "#241914", hatc="#5a1f2b", s=1.05), t=a + 1.5, s=.88).to(b + .4, .6, o=0))
    lord.head.to(a + 1.6, .5, r=-6)
    lord.front.hold(b - .9, 80, -150, .4).hold(b + .4, 34, -108, .5)
    lord.turn(b - .8, -1)
    bad = s.add(garsivaz(-200, 836))
    bound(bad)
    guard = s.add(soldier(-330, 830, 1, s=1.04, front=(84, -130)))
    for p, x in ((lord, 560), (old, 400), *zip(lads, (290, 185, 80))):
        p.walk(b - .2, .8, x=x - 60, y=776 if p in (lord, old) else 756, pace=.4)
    lord.turn(b + .8, 1)
    bad.walk(b, 2.2, x=745, pace=.4)
    guard.walk(b, 2.2, x=610, pace=.4)
    monk.walk(b, 1, x=930, y=752, s=1, pace=.4)
    monk.turn(b + 1.1, -1)
    kneel = s.add(later(garsivaz(760, 838, seated=True, front=(32, -56), back=(14, -54)), b + 2.4, .25))
    kneel.hold.add(Node("".join(line(f"M10 {-64 + k * 6}q14 7 28 0", 3) for k in range(3)), size=1.4))
    bad.hide(b + 2.45, .25)
    kneel.lean(b + 2.8, 12, .5)
    kneel.head.to(b + 2.8, .4, r=-12)
    kneel.talk((b + 2.7, s.D))
    kneel.hold.swing("x", 3, .3, 0, b + 2.8, s.D)
    tears(kneel, b + 3, s.D)
    s.cam((0, -180, 50, 1.14), (a, -110, 50, 1.2), (b, -130, 50, 1.18), (b + 2.2, -110, 50, 1.18), (s.D, -70, 60, 1.3))

    # his brother's voice
    s = f.shot(4, 3)
    a = s.at(1)
    s.add(*shore)
    swim = s.add(fled(1440, 1150, flip=-1, front=(60, -150), back=(20, -150)))
    swim.to(0, .9, OUT, y=966).to(.7, a - .5, LINEAR, x=1130)
    swim.front.swing("r", 22, .9, 0, .4, a)
    swim.back.swing("r", 22, .9, .5, .4, a)
    swim.hold.swing("y", 6, 1.3, 0, 0, a + .8)
    s.add(near)
    s.add(ring(1430, 806, .2, 1.1), *[ring(1330 - i * 66, 806, .9 + i * .55, .9) for i in range(4)])
    tears(swim, .9, a + 2)
    lord, old = s.add(khosrow(450, 776, **STAND)), s.add(king(300, 776, s=1.12, **STAND))
    kneel = s.add(garsivaz(760, 838, seated=True, front=(32, -56), back=(14, -54)))
    kneel.hold.add(Node("".join(line(f"M10 {-64 + k * 6}q14 7 28 0", 3) for k in range(3)), size=1.4))
    kneel.talk((0, a))
    kneel.lean(.6, 14, .6)
    monk = s.add(hum(600, 780, s=1.06))
    monk.front.hand.add(coil().to(a + .4, .1, o=0))
    monk.front.hold(a - .5, 64, -250, .5).hold(a + .3, 98, -180, .2)
    s.add(later(rope(704, 590, 1130, 748, -90, sx=.1, sy=.1), a + .35, .05).to(a + .35, .5, OUT, sx=1, sy=1).to(a + 1.4, .4, x=683, y=580).to(a + 1.5, 1.1, sx=.62, sy=.62).to(a + 2.7, .5, x=704, y=590))
    loop = s.add(later(Node(line("M-40 0A40 12 0 1 0 40 0A40 12 0 1 0 -40 0Z"), 710, 600, s=.5, size=1.5), a + .35, .05))
    loop.to(a + .35, .5, OUT, x=1130, y=766, s=1.15).to(a + .95, .3, sx=.75).to(a + 1.5, 1.1, x=970, y=694)
    swim.front.hold(a + .9, 32, -104, .3)
    swim.back.hold(a + .9, 14, -102, .3)
    swim.to(a + 1.5, 1.1, x=970, y=832)
    monk.lean(a + 1.4, -6, .4).lean(a + 2.7, 0, .5)
    monk.back.hold(a + 1.3, 70, -170, .3)
    for i, p in enumerate((lord, old)):
        p.front.hold(.8 + i * .3, 90, -160, .5)
    s.cam((0, 270, 60, 1.34), (a - .3, 70, 60, 1.26), (s.D, -20, 60, 1.34))

    # why?
    s = f.shot(5, 0, 3)
    s.add(sky("dusk"), sun(1260, 330), far_hills(more.NIGHT, 430, .35, 35), *shore[3:], near)
    a, b = s.at(1), s.at(2)
    lads = [s.add(soldier(x, 776, i + 1, s=.98)) for i, x in enumerate((150, 270))]
    old = s.add(king(390, 812, s=1.12, **STAND))
    lord = s.add(khosrow(560, 834, **STAND))
    lord.front.hand.add(blade(0, 1))
    lord.front.hold(0, 34, -96, .01)
    aim(lord.front, lord.front.hand.kids[-1], 0, 160, .01)
    sad = s.add(fled(840, 834, flip=-1))
    bound(sad)
    sad.talk((.2, b - .4))
    sad.lean(.3, 8, .5)
    lord.talk((b, s.D - .3))
    lord.back.hold(b, 70, -150, .5).hold(b + 2.4, 24, -140, .6)
    folk = [Node(None, x, 84, s=z, kids=[Person(0, 0, c, None, h, beard, female=h == "veil", hatc="#d9c3b0")]) for x, z, c, h, beard in ((-110, .42, "#a8396b", "veil", None), (-38, .46, "#2f7a56", "turban", "#8d8478"), (36, .32, "#d9762b", "none", None), (110, .44, "#2b4fa0", "helmet", "#241914"))]
    s.add(thought(700, 275, *folk, t=b + .1, s=1).to(b + 2.5, .4, o=0))
    s.add(thought(700, 285, portrait("crown", None, s=1.1), t=b + 2.7, s=1))
    sad.head.to(b + 2.6, .8, r=14)
    old.front.hold(b + 2.8, 18, -140, .6)
    s.cam((0, -140, 60, 1.36), (b, -130, 50, 1.26), (s.D, -130, 50, 1.3))

    # darkness
    s = f.shot(5, 3, 4)
    s.add(sky("red"), sun(1000, 420, 1.2).to(0, s.D, IN, y=720), far_hills(more.NIGHT, 470, .35, 35), *shore[3:5], near)
    s.add(flag(720, 770, 330, "#2b2630").to(1.6, 1.3, IN, r=82))
    lord = s.add(khosrow(420, 834, **STAND))
    old = s.add(king(230, 822, s=1.12, **STAND))
    steel = blade(0, 1.1)
    lord.front.hand.add(steel)
    lord.front.hold(0, 34, -96, .01).hold(.3, 50, -236, .6).hold(2, 34, -96, .8)
    aim(lord.front, steel, 0, 160, .01)
    aim(lord.front, steel, .3, 10, .6)
    aim(lord.front, steel, 2, 160, .8)
    lord.head.to(2.2, .8, r=14)
    old.head.to(1.6, .8, r=14)
    s.wash("#0d0b1a", (0, 0), (.9, .05), (2.3, .72), (s.D, .97))
    s.cam((0, -200, 50, 1.24), (s.D, -120, 50, 1.16))

    # the poet
    s = f.shot(5, 4, 5)
    s.add(*hall(560, a="#1f6f78", b="#d9762b", night=True), rug(800, 660, 900, 190), candle(1090, 800, 1.1))
    man = s.add(poet(690, 832, seated=True, front=(70, -80), back=(-30, -60)))
    s.add(desk(880))
    quill = pen()
    man.front.hand.add(quill)
    man.front.hold(0, 96, -96, .01).shake(.2, 1.4, 8, .4).hold(1.6, 104, -128, .5)
    man.talk((1.5, s.D - .2))
    man.head.to(0, .1, r=8).to(1.5, .5, r=0)
    s.cam((0, 0, 60, 1.34), (s.D, 0, 70, 1.5))

    # the crown and the head
    s = f.shot(5, 5)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"), rug(), seat(800, 742, "#1f6f78", s=1.24))
    s.add(Node(None, 800, 400, glow=[420, "#fff0b077"]).swing("s", .06, 2.4))
    young = s.add(Person(800, 695, "#f0c25a", "#2b4fa0", "none", "#241914", s=1.2, seated=True, front=(56, -80), back=(-54, -70)))
    done = s.add(later(khosrow(800, 695, s=1.2, seated=True), 3.4, .15))
    young.hide(3.45, .15)
    young.head.to(.2, .8, r=-6).to(2.2, .8, r=0)
    s.add(Node(crown(0, 0, 1.35), 802, 300, size=1.8).swing("y", 5, 1.6, 0, 0, 2.2).to(2.3, 1.2, y=456).to(3.5, .1, o=0))
    for i, x in enumerate((300, 440, 1160, 1300)):
        p = s.add(noble(x, 816 + i % 2 * 14, i, s=1.04, flip=1 if x < 800 else -1))
        p.lean(3.7 + i * .1, 14, .5).lean(5 + i * .1, 0, .5)
    done.front.hold(4.2, 20, -112, .7)
    done.lean(4.4, 6, .5).lean(5.4, 0, .5)
    s.add(petals(800, 240, 1300, 40, o=0).to(3.4, .5, o=1))
    s.cam((0, 0, 100, 1.5), (2.4, 0, 90, 1.4), (s.D, 0, 50, 1.16))
    return f
