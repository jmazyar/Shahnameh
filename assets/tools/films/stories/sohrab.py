"""Rostam and Sohrab."""
from cast import *
from sets import *
from stage import Film
from bahram_whip import tear
from khosrow_hormozd import dragon_flag
from manuchehr import later
from miller import bonfire
from twelve import gudarz, gudarz_rides

KEPT = {}


def once(make):
    """The same place in several shots is drawn only once."""
    def again(*a, **k):
        key = repr((make.__name__, a, k))
        if key not in KEPT:
            KEPT[key] = make(*a, **k)
        return KEPT[key]
    return again


sky, far_hills, meadow, trees, hall = map(once, (sky, far_hills, meadow, trees, hall))


def tahmineh(x, y, **k):
    return Person(x, y, "#a8396b", "#f3efe2", "diadem", female=True, motif="#fbf0dc", step=14, **k)


def sohrab(x, y, **k):
    k = {"front": (34, -108), "back": (-30, -102), **k}
    return Person(x, y, "#c4382f", "#2b4fa0", "helmet", None, motif="#f0d078", **k)


def jewel(x=0, y=0, s=1, **k):
    art = P(rib([(-16, 0), (0, 3), (16, 0)], [5, 6, 5], 8), GOLD, INK, 1.1) + P("M0 -9L9 0L0 9L-9 0Z", "#2fa58a", INK, 1.2) + P("M0 -5L4 0L0 5L-4 0Z", "#d7fff2", "none", 0)
    return Node(art, x, y, s=s, size=2.2, kids=[Node(None, glow=[34, "#8ff0d077"]).swing("s", .2, 1.3)], **k)


def young_rides(x, y, **k):
    """Sohrab on his horse, a son of Rakhsh's own line."""
    return Horse(x, y, **{"s": .8, "col": "#8a5a3c", "cloth": "#c4382f", "mane": "#3b2016", "robe": "#c4382f", "trousers": "#2b4fa0", "hat": "helmet", "motif": "#f0d078", "front": (100, -130), **k})


def houman(x, y, **k):
    return Person(x, y, "#5b6b3a", "#7a559c", "helmet", "#4a3a34", **{"s": 1.12, "skin": "#e9c39a", "front": (34, -108), "back": (-28, -102), **k})


def hojir(x, y, **k):
    """The prisoner, his hands tied."""
    p = noble(x, y, 2, **{"s": 1.05, "front": (34, -98), "back": (28, -92), "motif": None, **k})
    p.front.hand.add(extra(P(rib([(-9, -3), (0, 3), (9, -1)], [5, 6, 5], 8), "#d9b27a", INK, 1.1) + P(cr([(0, 2), (4, 26), (-4, 48)]), "none", "#d9b27a", 4), 0, -4, size=1.6))
    return p


def his_face(t=None, x=0, y=0, s=1):
    """Rostam as others think of him."""
    face_ = Node(G(looks(-190, "leopard", "#7a3a1c", False, more.SK2), "translate(0 255)"), 0, 0, s=1.2, size=1.4)
    return thought(x, y, face_, t=t, s=s)


def broken(arm, t):
    """The sword of this hand breaks at t: a whole one, a stump, and the point that flies away."""
    art = scenes.sword(0, 0, 0, 1)
    whole = extra(art, 0, 0, 1.1, r=150).to(t, .02, o=0)
    stump = extra(clip("M-30 -66L-2 -78L6 -64L30 -74V44H-30Z", art), 0, 0, 1.1, r=150, o=0).to(t, .02, o=1)
    arm.hand.add(whole, stump)


def splinter(t, x, y, way):
    point = extra(clip("M-30 -66L-2 -78L6 -64L30 -74V-190H-30Z", scenes.sword(0, 0, 0, 1)), x, y, 1, o=0, r=30 * way)
    return point.to(t, .02, o=1).to(t, .45, OUT, x=x + way * 90, y=y - 150, r=260 * way).to(t + .45, .5, IN, x=x + way * 190, y=850, r=520 * way).to(t + 1.3, .4, o=0)


FISH = P(cr([(-34, 0), (-10, -15), (24, -10), (42, 2), (22, 13), (-10, 14)], True), "#e8923a", INK, 1.4) + P("M-30 0L-58 -17L-50 2L-58 19Z", "#d8532f", INK, 1.3) + P("M-6 -14Q6 -28 18 -11Z", "#d8532f", INK, 1.1) + C(28, -2, 3, "#fff", INK, .9) + C(29, -2, 1.4, "#111") + "".join(P(f"M{x} -8q6 9 0 18", "none", "#8a2433", 1.3) for x in (-12, -2, 8))


def garment():
    """Sohrab's coat, empty."""
    d = cr([(-20, -46), (-44, -40), (-70, 8), (-52, 18), (-34, -10), (-42, 74), (0, 86), (42, 74), (34, -10), (52, 18), (70, 8), (44, -40), (20, -46), (0, -36)], True)
    return Node(cloth(d, "#2b4fa0", "#f0d078", 20) + cloth("M-9 -36H9L13 82H-13Z", "#c4382f", "#f0d078", 16) + P("M-37 26Q0 36 37 26V38Q0 48 -37 38Z", "#1f6f78", INK, 1.1), size=1.4)


def field_of_war(s, y=660, colour=SAND, tents=True):
    s.add(far_hills([ROCK[3], ROCK[1], ROCK[0]], 430, .35, 31))
    if tents:
        s.add(Node(None, depth=.7, kids=[extra(more.tent(0, 0, 1, c, d), x, 690, z) for x, z, c, d in ((120, .62, RED, "#f0c25a"), (330, .5, GREEN, "#e6bf73"), (1290, .52, BLUE, "#e39f8f"), (1490, .64, PURPLE, "#f0c25a"))]))
    s.add(meadow(y, *colour, step=92))


RED, GREEN, BLUE, PURPLE = "#c4382f", "#2f7a56", "#2b4fa0", "#7a559c"


def film():
    KEPT.clear()
    f = Film("sohrab", "#1f5a6a")

    # 1 the stolen horse
    s = f.shot(0, 0, 1)
    s.add(sky("day"), sun(300, 190), drift(160, 1, 500, 10), drift(250, .8, 1100, 9, -1))
    s.add(far_hills(None, 420, .35, 16), meadow(650))
    s.add(trees(("blossom", 330, 760, 420), ("cypress", 90, 730, 330), ("cypress", 1450, 720, 260)))
    a = 2.3
    hero = rostam(0, 0, s=1.02, front=(20, -120), back=(-20, -110))
    hero.head.shut(a - .8)
    bed = lying(hero, 520, 812, 0)
    bed.at["y"] = 800
    bed.to(a - 1.4, 1, r=-90, y=812)
    hero.front.hold(.8, 90, -150, .6)
    hero.front.hand.add(extra(scenes.bow(0, 0, 1, 0), 0, 0, .9, o=1).to(a - 1.6, .3, o=0))
    horse = s.add(rakhsh(1020, 830, s=.8, flip=-1))
    s.add(bed)
    s.add(Node(None, 330, 740, dust=dict(n=4, box=[-10, -10, 10, 0], vx=16, vy=-34, life=2.4, size=[2, 4], colors=["#ffffff"], **{"from": a})))
    for i, (x, c) in enumerate(((1840, "#7a559c"), (2050, "#d9762b"))):
        h = s.add(Horse(x, 800 + i * 66, .62, -1, "#4a3a34" if i else "#e9e2d6", "#2b4fa0", "#1b1118", robe=c, hat="helmet", beard="#241914", front=(100, -120)))
        h.step(a, 2.2, x=x - 640, period=.9)
        h.to(a + 2.4, .3, sx=1)
        h.step(a + 2.8, 4, x=x + 160, period=.9)
    horse.to(a + 2, .3, sx=1)
    horse.step(a + 2.8, 4, x=1700, period=.9)
    s.cam((0, -40, 40, 1.08), (a - .5, -60, 60, 1.16), (s.D, 60, 40, 1.08))

    # Samangan
    s = f.shot(0, 1, 2.25)
    s.add(sky("day"), drift(150, 1, 300, 10))
    s.add(far_hills(None, 420, .35, 16), meadow(650))
    s.add(extra(more.castle(820, 720, 560, 420, more.OR, more.BL, win=((880, 560, 110, 170, ""), (1210, 560, 110, 170, ""))), size=1, depth=.85))
    hero = s.add(rostam(-60, 830, s=1.12))
    host = s.add(Person(1080, 800, "#1f6f78", "#c98f28", "crown", "#8d8478", s=1.06, flip=-1))
    s.add(noble(1210, 800, 0, s=1, flip=-1), noble(1310, 812, 3, s=1, flip=-1))
    hero.back.hand.add(extra(cloth("M-40 -10C-20 -22 20 -22 40 -10L46 30C20 40 -20 40 -46 30Z", "#1f6f78"), 0, 16))
    hero.walk(0, 2.2, x=700)
    host.walk(.6, 1.6, x=880)
    host.front.hold(2.2, 90, -150, .6)
    host.back.hold(2.2, 70, -180, .7)
    host.lean(2.5, 8, .5)
    hero.front.hold(2.5, 84, -140, .6)
    host.talk((2.4, s.D))
    s.cam((0, -80, 40, 1.08), (s.D, 0, 60, 1.24))

    # Tahmineh
    s = f.shot(0, 2.25, 4.4)
    s.add(*hall(560, a="#2b4fa0", b="#7a559c", bg="#d9d3ee", night=True))
    s.add(rug(800, 620, 1000, 220, "#7a2a4a", "#14504f"), curtain(1640, -1))
    a, b, c = s.at(1), s.at(2), s.D - .3
    hero = s.add(rostam(560, 800, s=1.14))
    maid = s.add(tahmineh(1700, 800, s=1.12, flip=-1, front=(46, -128)))
    light = extra(P("M-12 0H12L7 -10H-7Z", GOLD, INK, 1.1) + rect(-3, -34, 6, 24, "#fbf6ea", INK, .9), 4, 4, size=1.6)
    light.add(Node(flame([(0, 0), (3, -10), (-2, -20), (2, -30)], 6), 0, -33, wave=[3, .6, .8, 0, 1, 1], size=2), Node(None, 0, -44, glow=[230, "#f9b84c50"]).swing("s", .05, .7))
    maid.front.hand.add(light)
    maid.walk(0, a - .4, x=850, ease=OUT)
    hero.head.to(1.2, .5, r=-5)
    maid.talk((a, c - .3))
    maid.back.hold(b, 18, -150, .7)
    hero.front.hold(c - .3, 92, -140, .7)
    maid.back.hold(c, 76, -134, .7)
    hero.nod(c, 8)
    s.cam((0, 60, 40, 1.06), (a, -60, 70, 1.3), (s.D, -90, 90, 1.6))

    # the wedding
    s = f.shot(0, 4.4)
    s.add(*hall(560, a="#1f6f78", b="#d9762b"))
    s.add(rug(800, 620, 1100, 220, "#7a2a4a", "#14504f"), curtain(-60, 1), curtain(1660, -1))
    a = s.at(1)
    s.add(Person(800, 760, "#1f6f78", "#c98f28", "crown", "#8d8478", s=1.1, front=(66, -150), back=(-62, -148)))
    for i, (x, n) in enumerate(((330, 0), (450, 3), (1150, 5), (1270, 1))):
        who = s.add((noble if i % 2 else lady)(x, 776 + i % 2 * 14, n, s=1, flip=1 if x < 800 else -1))
        who.front.hold(.9 + i * .15, 56, -190, .5)
        who.swing("y", -6, .7, i * .23, 1.1, s.D)
    hero = s.add(rostam(690, 830, s=1.14))
    maid = s.add(tahmineh(910, 830, s=1.12, flip=-1))
    hero.front.hold(.3, 94, -136, .7)
    maid.front.hold(.4, 90, -138, .7)
    maid.talk((.1, a - .3))
    hero.nod(a, 8)
    maid.nod(a + .2, 9)
    s.add(petals(800, 240, 1700, 46, over=True))
    s.cam((0, 0, 40, 1.08), (s.D, 0, 90, 1.42))

    # the jewel
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), sun(1300, 220), drift(150, 1, 300, 10))
    s.add(far_hills(None, 420, .35, 16), meadow(650))
    s.add(trees(("blossom", 180, 740, 360), ("cypress", 420, 720, 260), ("cypress", 1500, 740, 320)))
    a = s.at(1)
    b = a + .9
    hero = s.add(rostam(690, 830, s=1.14))
    maid = s.add(tahmineh(872, 830, s=1.12, flip=-1))
    gem = jewel(0, 8, 1)
    hero.front.hand.add(gem.to(b + 1.6, .3, o=0))
    hero.back.hold(0, 40, -186, .3)
    hero.front.hold(0, 30, -150, .1).hold(.7, 86, -146, .7).hold(b + .2, 88, -140, .7)  # to her arm
    maid.front.hold(b + .3, 60, -130, .7)
    maid.front.hand.add(jewel(0, 8, 1, o=0).to(b + 1.6, .3, o=1))
    hero.talk((a, s.D - .4))
    hero.back.hold(1, -30, -100, .6)
    maid.head.to(a + .6, .6, r=-6).to(b, .5, r=7)
    maid.front.hold(b + 2, 26, -130, .6)
    s.add(petals(900, 260, 1300, 16))
    s.cam((0, -40, 60, 1.3), (s.D, -10, 90, 1.6))

    # the farewell at the gate
    s = f.shot(1, 2)
    s.add(sky("gold"), drift(170, 1, 700, 10), drift(280, .8, 200, 9, -1))
    s.add(far_hills(None, 420, .35, 16), meadow(650))
    s.add(extra(more.castle(20, 720, 520, 440, more.OR, more.BL, win=((90, 560, 100, 160, ""), (360, 560, 100, 160, ""))), size=1, depth=.85))
    s.add(trees(("cypress", 1240, 740, 300), ("blossom", 1430, 740, 360)))
    b = 0
    father = s.add(Person(250, 806, "#1f6f78", "#c98f28", "crown", "#8d8478", s=1.04, front=(34, -108)))
    maid = s.add(tahmineh(560, 830, s=1.12, front=(30, -112)))
    ride = s.add(rakhsh(940, 850, True, s=.84))
    ride.gallop(b + .9, 2.6, x=2150, ease=IN)
    ride.front.hold(b + .1, 60, -230, .4).shake(b + .5, s.D, 10, .6)
    maid.walk(b + .6, 1, x=690)
    maid.front.hold(b + .2, 60, -210, .5).hold(b + 2.3, 18, -166, .7)
    maid.back.hold(b + 2.3, 6, -160, .7)
    maid.nod(b + 2.3, 15, .7, back=False)
    tear(maid, b + .5)
    tear(maid, b + 1.9)
    father.front.hold(b + .3, 60, -210, .5).shake(b + .8, s.D, 8, .7)
    s.add(petals(700, 260, 1500, 22))
    s.cam((0, 100, 40, 1.12), (s.D, -120, 90, 1.5))

    # 2 the boy
    s = f.shot(2, 0, 2)
    s.add(*hall(560, a="#1f6f78", b="#d9762b"))
    s.add(rug(800, 620, 1000, 220, "#14504f", "#7c1f2c"))
    a = 2.9
    maid = s.add(tahmineh(560, 800, s=1.12, front=(54, -118), back=(46, -100)))
    child = extra(more.baby(0, 0), 4, 6, .62, size=1.3)
    maid.front.hand.add(child.to(a - .7, .4, o=0))
    maid.nod(1, 14, .8)
    maid.swing("r", 1.6, 2.2, 0, 0, a - .6)
    maid.front.hold(a - .4, 30, -108, .5)
    maid.back.hold(a - .4, -24, -104, .5)
    boy = s.add(sohrab(1000, 800, s=.84, o=0).show(a - .5, .4))
    man = s.add(soldier(1160, 800, 3, s=1.05, flip=-1, o=0).show(a - .5, .4))
    boy.front.hold(a, 80, -140, .4)
    man.front.hold(a, 90, -120, .4)
    boy.walk(a + .2, .7, x=1050, pace=.4)
    fall = a + 1
    man.to(fall, .7, IN, r=82, x=1290)
    boy.front.hold(fall + .5, 40, -224, .5)
    boy.back.hold(fall + .5, -36, -220, .5)
    boy.swing("y", -10, .5, 0, fall + .8, s.D)
    s.cam((0, -120, 60, 1.35), (a - .4, 0, 50, 1.12), (s.D, 80, 60, 1.25))

    # who is my father?
    s = f.shot(2, 2, 5)
    s.add(sky("dusk"), drift(160, 1, 300, 10), drift(280, .8, 1100, 10, -1))
    s.add(far_hills(None, 420, .35, 16), meadow(650))
    s.add(extra(more.castle(1180, 720, 460, 400, more.OR, more.BL, win=((1240, 560, 100, 150, ""), (1480, 560, 90, 150, ""))), size=1, depth=.85))
    s.add(trees(("cypress", 120, 740, 340), ("blossom", 330, 740, 360), ("cypress", 1120, 730, 260)))
    s.add(rug(800, 720, 760, 170, "#14504f", "#7c1f2c"))
    a = s.at(2)
    box = s.add(extra(more.box(0, 0, 130, 70, "#7a3b22"), 800, 820, 1))
    maid = s.add(tahmineh(990, 836, s=1.16, flip=-1, seated=True, front=(56, -70), back=(-44, -66)))
    son = s.add(sohrab(330, 840, s=.98))
    son.walk(0, 1.1, x=610, pace=.4)
    son.talk((.5, a - .4))
    son.front.hold(.8, 70, -160, .5).hold(a, 40, -112, .6)
    maid.talk((a, s.D - .5))
    letter = extra(more.scroll(0, 0, .5), 4, -8, size=1.7, o=0)
    maid.front.hand.add(letter.to(a + .5, .2, o=1))
    maid.front.hold(a - .2, 108, -34, .5).hold(a + .6, 104, -150, .6)
    son.front.hold(a + 1.1, 92, -140, .6)
    s.add(his_face(a + .6, 800, 330, .95))
    son.head.to(a + 1, .5, r=-10)
    s.cam((0, -60, 50, 1.16), (a, 0, 40, 1.24), (s.D, 60, 110, 1.62))

    # the vow
    s = f.shot(2, 5)
    s.add(sky("gold"), drift(160, 1, 300, 10), drift(280, .8, 900, 10, -1))
    s.add(far_hills(None, 420, .35, 16), meadow(650))
    a = 2
    for i in range(3):
        for side in (-1, 1):
            m = s.add(soldier(800 + side * (250 + i * 150), 770 - i * 12, i + (side > 0), s=.92 - i * .05, flip=-side))
            m.front.hand.add(spear(210))
            m.front.hold(a + .5 + i * .25, 50, -200, .35)
            m.swing("y", -8, .6, i * .2, a + 1 + i * .2, s.D)
    s.add(flag(300, 760, 330, RED, 1, seed=1), flag(1300, 760, 330, RED, -1, seed=4))
    horse = s.add(Horse(1040, 836, .78, -1, "#8a5a3c", "#c4382f", "#3b2016"))
    s.add(Node(None, 790, 560, glow=[430, "#fff0b055"]).swing("s", .05, 2))
    son = s.add(sohrab(780, 836, s=1.16))
    son.front.hand.add(blade(165, .95).show(.5, .2))
    son.front.hold(.4, 30, -130, .3).hold(.8, 60, -236, .5)
    son.talk((.3, s.D - 1.2))
    son.back.hold(a, -64, -156, .6)
    son.head.to(.8, .5, r=-7)
    horse.rear(a + 1.2, -14, .4, .3)
    s.cam((0, -20, 90, 1.56), (a, 0, 60, 1.3), (s.D, 0, 30, 1.08))

    # a secret order
    s = f.shot(3, 0, 1)
    s.add(*hall(560, a="#7a559c", b="#1f6f78", bg="#e9d9c0", night=True))
    s.add(rug(800, 610, 1000, 230, "#3a1f3f", "#7c1f2c"), seat(800, 742, "#5a1f2b", s=1.1), candle(560, 640), candle(1040, 640))
    turan = s.add(Person(800, 700, "#3b2a4a", "#7c1f2c", "crown", "#241914", s=1.12, seated=True, front=(56, -70), back=(-54, -70)))
    two = [s.add(soldier(x, 800, i + 2, s=1.06, flip=fl)) for i, (x, fl) in enumerate(((470, 1), (1130, -1)))]
    turan.talk((.4, s.D * .75))
    turan.front.hold(.5, 90, -130, .6).hold(s.D * .45, 24, -150, .7)
    turan.lean(s.D * .45, 6)
    two[0].walk(s.D * .4, .9, x=590)
    two[1].walk(s.D * .4, .9, x=1010)
    for g in two:
        g.lean(s.D * .55, 9).nod(s.D * .72, 12)
    s.cam((0, 0, 40, 1.1), (s.D, 0, 80, 1.5))

    # into Iran
    s = f.shot(3, 1)
    s.add(sky("day"), sun(1250, 190), drift(170, 1, 300, 12), far_hills([ROCK[3], ROCK[1], ROCK[0]], 430, .35, 31), meadow(660, *SAND, step=92))
    s.add(dustcloud(500, 850, 1100, "#e8cfae88", 34))
    back = [s.add(knight(-60 - i * 210, 770 + i % 2 * 14, i + 1, s=.56)) for i in range(4)]
    lead = s.add(young_rides(420, 850, s=.84))
    front = [s.add(knight(60 - i * 330, 858, i, s=.72)) for i in range(2)]
    for h in (*back, *front):
        h.front.hand.add(spear(210))
        h.gallop(0, s.D + .2, x=h.at["x"] + 560, period=.5 + h.at["s"] * .1)
    back[0].front.hand.add(extra(more.banner(0, 60, 330, RED, -1, 80), 0, 0))
    lead.gallop(0, s.D + .2, x=1060)
    lead.front.hand.add(blade(165, 1))
    lead.front.hold(.4, 90, -240, .4)
    s.cam((0, -120, 40, 1.14), (s.D, 90, 40, 1.14))

    # 4 which tent?
    def hillside():
        s.add(sky("dawn"), drift(150, 1, 500, 10))
        field_of_war(s)
        s.add(Node(None, depth=.75, kids=[extra(more.tent(0, 0, 1, GREEN, "#f0c25a"), 850, 706, .84), flag(1010, 706, 250, GREEN, seed=2)]))
        hill = P(cr([(-300, 900), (-240, 700), (60, 640), (430, 650), (640, 760), (720, 960), (-300, 960)], True), lg("#cfe2b4", "#94bb86"), INK, 1.8) + field(-200, 690, 560, 900, 70, 1)
        s.add(Node(hill, size=.9))
    s = f.shot(4, 0, 2)
    hillside()
    a, b = 1.9, s.at(1)
    man = s.add(hojir(-260, 745))
    son = s.add(sohrab(-120, 720, s=1.1))
    son.walk(.1, a - .6, x=390)
    man.walk(.3, a + .4, x=215)
    son.front.hold(a - .3, 60, -200, .5).hold(b - .3, 100, -160, .5, bend=-1)  # shades his eyes, then points
    son.talk((b, s.D - .2))
    man.head.to(a + 1, .4, r=-8)
    s.cam((0, -80, 20, 1.1), (b, -60, 20, 1.14), (s.D, -50, 40, 1.24))

    # the man in the green tent
    s = f.shot(4, 2, 4)
    s.add(sky("dawn"), drift(150, 1, 700, 10), far_hills([ROCK[3], ROCK[1], ROCK[0]], 430, .35, 31), meadow(660, *SAND, step=92))
    s.add(extra(more.tent(0, 0, 1, GREEN, "#f0c25a"), 800, 726, 1.75, depth=.95))
    s.add(dragon_flag(290, 780, 540, 1, 170, over=True))
    horse = s.add(rakhsh(1330, 800, s=.8, flip=-1))
    horse.hold.swing("r", 1.2, 2.2)
    s.add(rug(800, 742, 620, 130), seat(800, 800, "#7a3b22", s=1.25))
    men = [s.add(soldier(x, 822 + i % 2 * 14, i + 1, s=.88, flip=fl, front=(30, -106))) for i, (x, fl) in enumerate(((420, 1), (545, 1), (1055, -1), (1175, -1)))]
    hero = s.add(rostam(800, 752, s=1.42, seated=True, front=(56, -70), back=(-54, -70)))
    hero.head.to(.8, .6, r=-6).to(2.6, .6, r=6)
    hero.front.hold(.8, 84, -120, .7)
    hero.talk((1, 3))
    for i, m in enumerate(men):
        m.head.to(.6 + i * .3, .5, r=-11)
        m.nod(2.2 + i * .2, 12)
    s.cam((0, -60, -40, 1.04), (s.D, 0, 60, 1.34))

    # Hojir hides the truth
    s = f.shot(4, 4)
    hillside()
    b, c = 1, 2.4
    man = s.add(hojir(215, 745, s=1.1))
    son = s.add(sohrab(420, 735, s=1.1, flip=-1, front=(70, -140)))
    man.head.to(.1, .4, r=10)
    man.talk((.8, 2.6))
    for i in range(3):
        man.head.to(b + i * .5, .25, r=-7).to(b + .25 + i * .5, .25, r=8)
    man.front.hold(.6, 50, -140, .6).hold(b + .3, 34, -98, .6)
    man.back.hold(.6, 42, -132, .6).hold(b + .3, 28, -92, .6)
    son.front.hold(.2, 90, -160, .4).hold(b, 36, -108, .7)
    son.turn(c - .2, 1)
    son.nod(c + .4, 16, .8, back=False)
    son.front.hold(c + .3, 16, -138, .8)
    man.head.to(c + .2, .5, r=14)
    s.wash("#101f52", (0, 0), (c, 0), (s.D, .22))
    s.cam((0, -400, 120, 1.62), (c, -390, 120, 1.7), (s.D, -340, 130, 1.9))

    # 5 I think you are Rostam
    s = f.shot(5, 0, 2)
    s.add(sky("day"), sun(800, 170), drift(200, 1, 200, 10))
    field_of_war(s)
    a, b = s.at(0, .4), s.at(1)
    old = s.add(rakhsh(-100, 850, True, s=.8))
    young = s.add(young_rides(1700, 850, flip=-1))
    old.step(0, a, x=500)
    young.step(0, a, x=1110)
    young.head.talk((a, b - .3))
    young.front.hold(a, 110, -170, .6)
    old.head.to(b - .2, .3, r=6)
    old.head.talk((b, b + 1.6))
    old.front.hold(b, 70, -176, .5)
    young.head.to(b + 1, .7, r=10)
    s.cam((0, 0, 20, 1.02), (a, 0, 60, 1.22), (s.D, -40, 90, 1.42))

    # the fight
    s = f.shot(5, 2)
    s.add(sky("dusk"), drift(180, 1, 200, 12))
    field_of_war(s, 660, ROSE)
    old = s.add(rakhsh(430, 850, True, s=.84))
    young = s.add(young_rides(1180, 850, s=.84, flip=-1))
    n = 2
    end = .6 + (n - 1) * 1.15 + .55  # the last blow: both swords break
    for h, x0 in ((old, 610), (young, 1000)):
        broken(h.front, end)
        h.gallop(0, .7, x=x0)
        for i in range(n):
            q = .6 + i * 1.15
            h.front.hold(q, 40, -260, .3, OUT).hold(q + .35, 136, -190, .2, IN)
        h.front.hold(end + .2, 100, -150, .5)
        h.hold.swing("r", 3, 1.15, .2 if h is old else .7, .7, end)
        h.step(end + .3, 1.4, x=x0 - 60 if h is old else x0 + 60)
        h.head.to(end + .3, .4, r=9)
    for i in range(n):
        q = 1.15 + i * 1.15
        s.add(Node(None, 805, 610, o=0, dust=dict(n=14, box=[-6, -6, 6, 6], vx=0, vy=-40, sway=46, life=.5, size=[1.5, 3.6], colors=["#fff6c0", "#f9d35c"])).to(q, .05, o=1).to(q + .25, .2, o=0))
    s.add(splinter(end, 780, 600, -1), splinter(end, 830, 600, 1), flash(end, .5))
    s.add(Node(None, 800, 850, dust=dict(n=30, box=[-420, -10, 420, 10], vy=-26, sway=24, life=1.6, size=[5, 14], colors=["#e8cfae55", "#d9b98a55"])))
    s.cam((0, 0, 40, 1.1), (s.D, 0, 100, 1.4))

    # 6 let us make peace
    s = f.shot(6, 0, 2.3)
    s.add(sky("dawn"), sun(1180, 250, 1.1), drift(150, 1, 300, 10), drift(260, .8, 1000, 9, -1))
    field_of_war(s, 660)
    a, c = s.at(1), s.at(2)
    b = a + 1.4
    old = s.add(rostam(540, 832, s=1.18, front=(34, -108), back=(-30, -102)))
    young = s.add(sohrab(1480, 832, s=1.14, flip=-1))
    sword_ = blade(20, .9)
    young.front.hand.add(sword_.to(a + 1.2, .05, o=0))
    young.walk(0, a - .1, x=950)
    young.front.hold(a, 66, -150, .5).hold(a + .8, 30, -84, .4)
    s.add(extra(scenes.sword(0, 0, 0, 1), 905, 740, .95, r=200, o=0).to(a + 1.2, .05, o=1).to(a + 1.2, .5, IN, y=850, x=960, r=268))
    young.talk((a, c - .3))
    young.front.hold(b, 92, -140, .6)
    young.back.hold(b, -60, -150, .6)
    young.walk(b + .5, 1, x=830)
    old.head.to(a, .4, r=6)
    for i in range(2):
        old.head.to(c - .4 + i * .5, .25, r=-6).to(c - .15 + i * .5, .25, r=7)
    old.front.hold(c - .2, 80, -166, .5)
    old.back.hold(c - .1, 64, -124, .5)
    old.lean(c, 7, .5)
    s.add(petals(800, 300, 1500, 14))
    s.cam((0, 60, 40, 1.12), (a, 0, 50, 1.2), (s.D, -110, 90, 1.6))

    # wrestling
    s = f.shot(6, 2.3, 4)
    s.add(sky("day"), drift(180, 1, 700, 12))
    field_of_war(s)
    a, b = s.at(1), s.at(1, .72)
    old = s.add(rostam(650, 830, s=1.16, front=(70, -160), back=(60, -120)))
    young = s.add(sohrab(850, 830, s=1.14, flip=-1, front=(70, -160), back=(60, -120)))
    for p, w in ((old, 1), (young, -1)):
        p.hold.swing("r", 5 * w, 1.1, 0, 0, a - 1.2).swing("x", 14 * w, 1.1, .1, 0, a - 1.2)
        for k, foot in enumerate(p.shoes):
            foot.swing("x", 9, .55, k * .5, 0, a - 1.2)
    old.to(a - 1.3, .7, IN, r=-86, x=560, y=838)
    young.lean(a - 1.3, 14, .5).lean(a - .3, 0, .4)
    young.walk(a - .6, .5, x=760)
    young.front.hold(a - .2, 60, -240, .4)
    young.front.hand.add(blade(160, .8).show(a - .5, .2).hide(b, .3))
    old.head.talk((a, b))
    old.front.hold(a + .2, 60, -210, .5)
    young.head.to(a + 1, .5, r=8)
    young.front.hold(b, 34, -108, .7)
    young.turn(b + .5, 1)
    young.walk(b + .8, s.D - b, x=1200)
    old.to(b + .6, .9, r=0, x=620, y=830)
    s.cam((0, -30, 60, 1.3), (a, -70, 110, 1.4), (s.D, 0, 60, 1.18))

    # Rostam asks for his strength
    s = f.shot(6, 4, 5)
    s.add(sky("dusk"), drift(170, 1, 300, 10), drift(280, .8, 1000, 9, -1), far_hills([ROCK[3], ROCK[1], ROCK[0]], 430, .35, 31), meadow(650))
    s.add(trees(("cypress", 1290, 730, 330), ("cypress", 1410, 720, 260), ("blossom", 210, 730, 340)))
    s.add(water(730, 200, speed=30))
    s.add(Node(P(cr([(-300, 760), (100, 752), (480, 772), (640, 810), (700, 960), (-300, 1000)], True), lg("#cfe2b4", "#94bb86"), INK, 1.8) + field(-200, 800, 580, 940, 70, .9), size=.9))
    old = s.add(rostam(560, 850, s=1.2, seated=True, front=(60, -120), back=(48, -126)))
    old.lean(0, 9, .1)
    c = .7
    old.lean(c, -3, .6)
    old.head.to(c, .6, r=-14)
    old.front.hold(c, 70, -190, .7)
    old.back.hold(c, 58, -196, .7)
    old.talk((c + .5, s.D - .2))
    s.add(Node(None, 640, 600, o=0, glow=[420, "#fff0b066"]).to(c, .9, o=1))
    s.cam((0, -120, 80, 1.24), (s.D, -110, 90, 1.56))

    # the third meeting
    s = f.shot(6, 5)
    s.add(sky("storm"), drift(160, 1.2, 300, 22, c="#dfe3ec", c2="#59657f"), drift(260, 1, 900, 26, -1, c="#dfe3ec", c2="#59657f"))
    field_of_war(s, 660, ("#dcc9ae", "#c2a783"))
    old = s.add(rostam(690, 830, s=1.18, front=(70, -160), back=(60, -120)))
    young = s.add(sohrab(880, 830, s=1.14, flip=-1, front=(70, -160), back=(60, -120)))
    for p, w in ((old, 1), (young, -1)):
        p.hold.swing("r", 6 * w, .9, 0, 0, 2.2).swing("x", 16 * w, .9, .1, 0, 2.2)
    young.to(2.1, .7, IN, r=84, x=960, y=838)
    old.lean(2.1, 16, .6)
    old.walk(2.7, .5, x=810)
    old.front.hand.add(blade(170, .55).show(2.4, .2))
    old.front.hold(2.8, 50, -230, .4).hold(3.4, 74, -70, .2, IN)
    old.lean(3.3, 26, .25)
    s.add(Node(wash="#ffffff", o=0).to(3.58, .05, o=.75).to(3.65, .5, o=0))
    s.wash("#101f52", (0, .08), (3.6, .1), (s.D, .5))
    s.cam((0, 0, 60, 1.25), (3.4, 40, 90, 1.5), (s.D, 60, 110, 1.62))

    # 7 my father is Rostam
    def sorrow():
        s.add(sky("storm"), drift(160, 1.2, 300, 14, c="#dfe3ec", c2="#59657f"), drift(260, 1, 900, 16, -1, c="#dfe3ec", c2="#59657f"))
        field_of_war(s, 660, ("#dcc9ae", "#c2a783"))

    def dying():
        young = sohrab(0, 0, s=1.14, front=(40, -110), back=(-28, -100))
        s.add(lying(young, 1130, 830, -78))
        return young
    s = f.shot(7, 0, 3)
    sorrow()
    b = s.at(2)
    s.wash("#0b1433", (0, .1), (b, .15), (b + 1.2, .8), (s.D, .8))
    old = s.add(rostam(690, 836, s=1.24, seated=True, front=(70, -76), back=(50, -90)))
    young = dying()
    q, m = s.at(0, .35), s.at(1)
    fish = Node(None, 0, 6, kids=[Node(FISH, size=1.6).swing("y", 7, 1.6).swing("r", 9, 1.6, .2)]).swing("x", 26, 5)
    s.add(thought(930, 370, Node(P(cr([(-120, 30), (-60, 20), (0, 28), (60, 20), (120, 30), (104, 84), (0, 104), (-104, 84)], True), lg("#b9d3e6", "#5d7da3"), INK, 1.6), size=1.2), fish, t=q, s=.95, light="#a9c8ff55").to(m - .3, .6, o=0), his_face(m + .2, 930, 370, .95).to(b, .8, o=0))
    young.head.to(.4, .6, r=8)
    young.head.talk((.3, b - .3))
    young.front.hold(.6, 66, -170, .9).hold(b, 34, -104, 1)
    old.head.to(.8, .7, r=14)
    old.head.to(b - 1.4, .3, r=-4)
    old.front.hold(b, 22, -160, .6)
    old.back.hold(b, 4, -166, .7)
    old.lean(b, -5)
    s.cam((0, 60, 110, 1.4), (b, 0, 110, 1.5), (s.D, 0, 120, 1.62))

    # the jewel on his arm
    s = f.shot(7, 3)
    sorrow()
    a = s.at(1)
    s.wash("#0b1433", (0, .5), (1.4, .25), (s.D, .38))
    old = s.add(rostam(690, 836, s=1.24, seated=True, front=(22, -160), back=(4, -166)))
    young = dying()
    young.head.to(0, .1, r=8)
    old.front.hold(.4, 92, -56, .8)
    old.back.hold(.5, 30, -80, .8)
    old.lean(.4, 9)
    gem = jewel(948, 742, 1.35, o=0)
    s.add(gem.to(1.5, .5, o=1), Node(None, 948, 742, o=0, glow=[210, "#8ff0d066"]).to(1.5, .8, o=1).swing("s", .1, 1.4))
    old.nod(2.2, 16, .8, back=False)
    tear(old, 2.6)
    tear(old, a + 1)
    tear(old, a + 3)
    young.head.talk((a, s.D - 1.2))
    young.front.hold(a - .5, 40, -240, 1.2)  # his hand on his father's cheek
    old.back.hold(a + .9, 20, -150, .8)
    young.front.hold(s.D - 1.3, 34, -104, 1.1)
    young.head.shut(s.D - .7)
    s.cam((0, 60, 160, 1.7), (2, 80, 190, 1.95), (a, 40, 160, 1.72), (s.D, 20, 130, 1.5))

    # 8 the medicine that did not come
    s = f.shot(8, 0, 1)
    s.add(*hall(560, a="#1f6f9a", b="#c4382f", night=True))
    s.add(rug(), seat(980, 742, "#1f6f78", s=1.1), candle(760, 640), candle(1210, 640))
    kavus = s.add(king(980, 700, seated=True, s=1.12, flip=-1, front=(56, -70), back=(-54, -70)))
    man = s.add(gudarz(560, 806, s=1.12))
    man.walk(0, .8, x=660, pace=.42)
    man.front.hold(.5, 84, -130, .5)
    man.back.hold(.5, 74, -116, .5)
    man.lean(.6, 10)
    vial = scenes.ewer(0, 0, .5, "#2fa58a")
    kavus.front.hand.add(Node(vial, 2, 22, size=1.6), Node(None, 2, 4, glow=[60, "#8ff0d066"]))
    q = s.D * .62
    kavus.front.hold(.2, 60, -110, .7).hold(q, -6, -90, .7)
    kavus.talk((.7, q))
    kavus.head.to(q, .3, r=-8).to(q + .35, .25, r=8).to(q + .6, .25, r=-7).to(q + .85, .25, r=5)
    man.head.to(q + .7, .7, r=20)
    s.cam((0, 0, 40, 1.14), (s.D, 60, 80, 1.42))

    # the way home
    s = f.shot(8, 1, 2.2)
    s.add(sky("night"), twinkle(), moonlight(260, 180), drift(170, 1, 500, 6, c="#8fa3d6", c2="#2b4fa0"))
    s.add(far_hills(more.NIGHT, 430, .35, 31), meadow(650, "#5f7f86", "#3f6070", step=92))
    old = s.add(rostam(420, 836, s=1.18, front=(66, -112), back=(56, -96)))
    horse = s.add(rakhsh(-130, 846, s=.8))
    horse.step(0, s.D + .3, x=300, period=1.2)
    son = sohrab(0, 0, s=.98, front=(20, -110), back=(-20, -104))
    son.head.shut(0)
    son.head.to(0, .01, r=12)
    old.hold.add(Node(None, 150, -96, r=-92, kids=[son]))
    old.walk(0, s.D + .3, x=860, pace=.95)
    old.nod(1, 16, 1, back=False)
    s.cam((0, -40, 40, 1.08), (s.D, 0, 50, 1.26))

    # Tahmineh
    s = f.shot(8, 2.2)
    s.add(sky("dusk"), twinkle(18), drift(160, 1, 300, 7), drift(270, .8, 1000, 6, -1))
    s.add(far_hills(None, 420, .35, 16), meadow(650, "#b9c9a4", "#7f9f84"))
    s.add(extra(more.castle(1130, 720, 520, 430, more.OR, more.BL, win=((1200, 560, 100, 160, ""), (1470, 560, 100, 160, ""))), size=1, depth=.85))
    s.add(trees(("cypress", 140, 740, 330), ("blossom", 330, 740, 380), ("cypress", 1080, 726, 250)))
    horse = s.add(Horse(1010, 822, .8, -1, "#8a5a3c", "#c4382f", "#3b2016"))
    horse.hold.swing("r", 1.2, 3)
    horse.step(.4, 1.6, x=960)
    mother = s.add(tahmineh(650, 838, s=1.24, seated=True, front=(40, -84), back=(34, -58)))
    coat = garment()
    coat.at.update(x=2, y=2, s=.72, r=-14)
    mother.front.hand.add(coat)
    mother.nod(.3, 15, .9, back=False)
    mother.front.hold(1.2, 28, -96, 1)
    mother.back.hold(1.2, 30, -70, 1)
    mother.hold.swing("r", 2.4, 3.2, 0, 1, s.D)
    for q in (1.2, 3.4, 5.6):
        tear(mother, q)
    s.add(petals(760, 260, 1500, 34))
    s.wash("#101f52", (0, .05), (s.D, .28))
    s.cam((0, 40, 40, 1.12), (s.D, -110, 130, 1.66))
    return f
