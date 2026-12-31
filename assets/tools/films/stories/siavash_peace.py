"""Siavash keeps his word."""
from cast import *
from sets import *
from stage import Film
from bizhan import afrasiab
from ferdowsi_son import pen
from forud import bahram
from manuchehr import aim, later
from rostam_born import bed
from siavash_fire import siavash
from siavash_turan import behzad, piran

WHITE, NIGHT_BLUE, BLACK = "#fbf0dc", "#2b4fa0", "#1b1420"
KIN = [("#5a1f2b", "#e6bf73", "cap", BLACK), ("#3b2a4a", "#d9762b", "turban", "#8d8478"), ("#1b3a3a", "#c98f28", "diadem", None), ("#7a559c", None, "cap", "#4a3626"), ("#5b6b3a", "#fbf0dc", "turban", None), ("#7c1f2c", "#1f6f78", "diadem", BLACK)]


def garsivaz(x, y, **k):
    """Afrasiab's brother, as in the painting."""
    return Person(x, y, "#5b6b3a", "#d9762b", "turban", BLACK, **{"s": 1.12, "front": (30, -108), **k})


def zangeh(x, y, **k):
    return Person(x, y, "#c4382f", NIGHT_BLUE, "helmet", "#7a5a3a", **{"s": 1.08, "front": (30, -108), "back": (-26, -104), **k})


def woken(x, y, **k):
    """Afrasiab at night: no crown, and his hair on end."""
    p = Person(x, y, WHITE, "#7a559c", "none", BLACK, **{"s": 1.16, "motif": "#c98f28", "hair": BLACK, **k})
    p.head.add(Node(G(P(cr([(-19, -174), (-26, -192), (-14, -213), (-2, -206), (8, -218), (18, -206), (28, -196), (21, -178), (15, -192), (2, -198), (-12, -192)], True), BLACK, INK, 1.1), "translate(-1 148)"), size=1.4))
    return p


def kin(i, x, y, **k):
    """One of the hundred men of the king's family."""
    robe, coat, hat, beard = KIN[i % 6]
    return Person(x, y, robe, coat, hat, beard, **{"s": .98, "hatc": ("#d9762b", "#1f6f78")[i % 2], "front": (28, -108), "back": (-24, -104), **k})


def kavus_rides(x, y, **k):
    return Horse(x, y, **{"s": .7, "col": "#e9e2d6", "cloth": "#c4382f", "mane": "#b9ada0", "robe": "#8a2433", "trousers": "#c98f28", "hat": "crown", "beard": "#8d8478", **k})


def black_rider(x, y, n=0, **k):
    return Horse(x, y, **{"s": .62, "col": ("#1d1a24", "#33303c")[n % 2], "cloth": "#4a3a5a", "mane": "#0f0c14", "robe": "#23202b", "trousers": "#2b2630", "hat": "helmet", "beard": BLACK, "motif": "#6b5f78", "front": (98, -160), **k})


def pike(h, t=0, angle=6, l=210):
    """Gives a rider a spear."""
    a = h.front.hand
    a.add(spear(l))
    aim(h.front, a.kids[-1], t, angle, .1)


def gift_horse(x, y, col, **k):
    """A horse with a golden bridle and no rider."""
    h = Horse(x, y, **{"s": .72, "flip": -1, "col": col, "cloth": "#f0c25a", "mane": mix(col, "#000000", .5), **k})
    d = "M222 -190L236 -132M236 -132L262 -112M236 -132L274 -158M262 -112L282 -146M236 -132Q180 -60 96 -58"
    h.hold.add(Node(P(d, "none", INK, 9) + P(d, "none", "#f9d35c", 6) + C(236, -132, 7, "#c4382f", GOLD, 2), size=1))
    return h


def note(s=.5):
    return extra(more.scroll(0, 0), 4, 0, s, size=1.2)


def red_cushion():
    """The crown full of jewels on its cushion, for a hand."""
    o = P(cr([(-46, 4), (0, -8), (46, 4), (40, 26), (-40, 26)], True), "#c4382f", INK, 1.5) + crown(0, 0, 1.7) + C(0, -30, 4, "#2f7a56", INK, .8)
    return extra(o, 14, -12, 1)


def balkh(x=960, y=710, **k):
    return Node(more.castle(x, y, 460, 330, more.OR, more.BL, win=((x + 50, y - 140, 80, 120, ""), (x + 330, y - 140, 80, 120, ""))), size=1, **k)


def honey():
    """A golden bowl of honey."""
    return Node(P(cr([(-76, -6), (-40, -34), (10, -40), (56, -26), (78, -6)], True), "#e8a33b", INK, 1.6) + P("M-50 -14Q-30 -30 -4 -30", "none", "#fbe08a", 5) + P("M-84 -8H84Q74 52 26 62V74H-26V62Q-74 52 -84 -8Z", GOLD, INK, 2) + vine(-66, 18, 66, 18, 13, "#8a2433", 44) + P("M34 -10V22Q40 32 46 22V-10Z", "#e8a33b", INK, 1.2), size=1.3)


def bust(hat, beard, hatc="#c4382f", x=0):
    """A head for a thought, above the cloud."""
    p = portrait(hat, beard, hatc=hatc, s=1.45, x=x)
    p.at["y"] = -42
    return p


def film():
    f = Film("siavash-peace", "#3a2a5a")
    TURAN = dict(a="#7a559c", b="#c98f28", bg="#f0e4d0")
    turan, iran = hall(560, **TURAN), hall(560, a="#1f6f9a", b="#c4382f")
    night, rose, green, many = far_hills(more.NIGHT, 440, .35, 5), far_hills([ROCK[1], ROCK[3]], 440, .35, 14), far_hills([ROCK[4], ROCK[2]], 430, .35, 24), far_hills(None, 430, .35, 14)
    lawn, pink = meadow(640), meadow(650, *ROSE, step=90)
    BEDROOM = dict(a="#2b4fa0", b="#7a559c", bg="#8f9cc4", night=True)

    # the oath is broken
    s = f.shot(0, 0, 1)
    s.add(sky("storm"), drift(170, 1.2, 300, 22, c="#dfe3ec", c2="#59657f"), drift(250, 1, 900, 24, -1, c="#dfe3ec", c2="#59657f"))
    s.add(night, meadow(640, "#b9bfa0", "#8a9278"))
    s.add(flag(1330, 760, 330, "#33304a", -1, 120).to(0, s.D, LINEAR, x=1130))
    for i in range(7):
        h = s.add(black_rider(1180 + i * 130, 760 + i % 3 * 24, i, s=.54, flip=-1))
        pike(h)
        h.step(0, s.D, x=h.at["x"] - 260, period=.95)
    boss = s.add(Horse(1340, 838, .84, -1, "#6a3a2a", "#1b3a3a", "#1b1118", robe="#7c1f2c", trousers="#1b3a3a", hat="crown", beard="#1b1118"))
    boss.step(0, 1.9, x=820)
    oath = note(.62)
    boss.front.hand.add(oath.to(2.7, .05, o=0))
    boss.front.hold(.6, 96, -190, .6).hold(2.4, 110, -110, .3, IN).hold(3.3, 104, -170, .5)
    boss.head.talk((.8, 2.4), (3.4, s.D - .4))
    s.add(later(extra(more.scroll(0, 0), 690, 590, .7), 2.65, .05).to(2.7, .7, IN, x=640, y=800, r=-100))
    s.cam((0, 60, 50, 1.16), (2.6, 0, 60, 1.26), (s.D, -60, 60, 1.18))

    # the prince rides out, and his father with him
    s = f.shot(0, 1, 2.7)
    s.add(sky("dawn"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["day"])), depth=.15, o=0, size=.3).to(1.5, 2.5, o=1), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["dusk"])), depth=.15, o=0, size=.3).to(s.at(1) + .3, 2.2, o=1))
    s.add(sun(260, 300, .9).to(0, s.D * .55, OUT, x=800, y=170).to(s.D * .55, s.D * .45, IN, x=1400, y=330))
    s.add(many, lawn, trees(("cypress", 60, 730, 300), ("blossom", 1430, 740, 330)))
    a = s.at(1)
    s.add(flag(-150, 780, 350, "#7a3b22", 1, 130, 1).to(0, s.D, LINEAR, x=560))
    for i in range(8):
        h = s.add(knight(-60 - i * 120, 756 + i % 3 * 22, i, s=.5))
        pike(h)
        h.step(0, s.D, x=h.at["x"] + 760, period=1)
    father = s.add(kavus_rides(-700, 838))
    big = s.add(rakhsh(-40, 836, True, s=.72))
    prince = s.add(behzad(330, 838, True, s=.72))
    prince.step(0, s.D, x=1080)
    big.step(0, s.D, x=700)
    father.gallop(a - 1.4, 1.6, x=-160)
    father.step(a + .2, s.D - a - .2, x=330)
    prince.front.hold(.8, 100, -200, .6).hold(3, 94, -110, .6)
    prince.head.talk((1, 2.8))
    father.head.talk((a + .5, s.D - .3))
    father.front.hold(a + .5, 104, -150, .5)
    s.cam((0, -120, 50, 1.2), (a, 20, 50, 1.16), (s.D, 0, 50, 1.2))

    # they hold each other
    s = f.shot(0, 2.7, 4)
    s.add(sky("dusk"), sun(1330, 330, .9), rose, pink, trees(("cypress", 180, 750, 340)))
    s.add(rakhsh(1330, 836, True, s=.68, flip=-1))
    horse = s.add(behzad(410, 846, s=.7))
    horse.hold.to(1, 1, r=4)
    father, prince = s.add(king(620, 830, s=1.14, front=(40, -120))), s.add(siavash(1000, 830, s=1.12, flip=-1))
    father.walk(0, .9, x=760, pace=.4)
    prince.walk(0, .9, x=868, pace=.4)
    for p, d in ((prince, 14), (father, 12)):
        p.front.hold(.5, 84, -128, .5)
        p.back.hold(.5, 70, -108, .5)
        p.head.to(1, .5, r=d)
        p.head.shut(1.2)
        p.hold.swing("y", 1.6, .55, 0, 1.6, s.D)
    s.cam((0, 0, 50, 1.2), (s.D, 20, 110, 1.75))

    # three days at the gates of Balkh
    s = f.shot(0, 4)
    dark = [(0, 0)]
    for t in (1, 2.5):
        dark += [(t, 0), (t + .35, .62), (t + .65, .62), (t + 1, 0)]
    s.add(sky("day"), green, meadow(640, *SAND, step=92))
    up = [s.add(Person(x, 455, "#5b6b3a", "#2a2233", "helmet", BLACK, s=.62, flip=-1, front=(60, -150), depth=.92)) for x in (1000, 1090, 1190, 1290, 1380)]
    old, new = flag(1190, 385, 170, "#33304a", -1, 100, depth=.92), flag(1190, 385, 170, "#2f7a56", -1, 100, 2, depth=.92)
    end = 3.9
    s.add(old.to(end, .6, IN, y=640), later(new, end + .5, .3))
    s.add(balkh(depth=.92))
    s.add(later(Node(P(archp(1146, 710, 88, 130), lg("#fbe08a", "#d9a566"), GOLD, 5), size=1.2, depth=.92), end + .2, .4))
    for i, p in enumerate(up):
        p.front.hand.add(bow(0, 0, 0, .8))
        p.front.shake(.2, end, 10, .5 + i * .05)
        p.hide(end + i * .06, .3)
    men = [s.add(soldier(x, 800 + i % 2 * 26, i, s=1)) for i, x in enumerate((180, 290, 400, 510, 620))]
    for i, m in enumerate(men):
        tool = bow(0, 0, 0, .9)
        m.front.hand.add(tool.to(end, .2, o=0))
        m.front.hold(.1, 84, -156, .3)
        m.front.shake(.2, end, 9, .5 + i * .04)
        m.front.hold(end + .3 + i * .05, 54, -228, .4)
        m.walk(.5, 2.8, x=m.at["x"] + 60)
    for i in range(12):
        t = .2 + i * .29
        a = (300 + i % 5 * 90, 640, 1010 + i % 4 * 100, 420) if i % 2 else (1000 + i % 4 * 100, 380, 420 + i % 5 * 90, 800)
        s.add(arrow(t, *a, .5, i % 2 == 0, 18, .8))
    prince = s.add(behzad(-300, 850, True, s=.72))
    prince.gallop(end - 1.1, 1.8, x=780, ease=OUT)
    prince.front.hold(end + .5, 80, -230, .4)
    s.wash("#0d1a47", *dark, (s.D, 0))
    s.cam((0, 0, 30, 1.06), (end, 30, 40, 1.14), (s.D, 110, 40, 1.25))

    # a scream in the night
    s = f.shot(1, 0, 2.2)
    s.add(*hall(560, **BEDROOM), rug(850, 690, 1000, 170))
    s.add(bed(330, 770, 430))
    a, b = s.at(1), s.at(2)
    sleeper = woken(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
    sleeper.head.shut(0, 1.2)
    sleeper.head.swing("r", 7, .8, 0, .2, 1.2)
    sleeper.head.talk((1.2, 2.6))
    laid = s.add(lying(sleeper, 470, 712, -88))
    cover = s.add(Node(cloth(cr([(-150, 0), (-130, -52), (0, -66), (130, -50), (170, 60), (90, 70), (60, 6)], True), "#1f6f78", GOLD, 20), 400, 738, size=1.3))
    laid.to(1.2, .4, OUT, r=-40, y=740).to(1.8, .6, IN, x=640, y=840, r=-12).hide(2.35, .15)
    cover.to(1.3, 1, x=470, y=780, r=12)
    boss = s.add(woken(640, 828, seated=True, front=(44, -60), back=(-50, -30), o=0).show(2.3, .15))
    boss.lean(2.4, 16, .2)
    boss.head.talk((2.4, 3.2), (b, s.D))
    top = s.add(Node(crown(0, 0, 1.6), 500, 700, size=2).to(1.6, .9, IN, x=400, y=826, r=-28))
    boss.lean(a + 1.4, 3, .7)
    boss.front.hold(a + 1.5, 30, -120, .5)
    boss.hold.swing("x", 3, .22, 0, 2.6, s.D)
    boss.head.to(a + 1.8, .5, r=-4)
    run = s.add(garsivaz(1560, 830, flip=-1))
    run.walk(2.4, 1.8, x=850, pace=.32)
    run.front.hold(3.2, 84, -130, .4)
    run.hide(4.3, .2)
    held = s.add(garsivaz(800, 832, flip=-1, seated=True, front=(60, -90), back=(-40, -60), o=0).show(4.25, .2))
    held.front.hold(4.4, 100, -84, .5)
    held.back.hold(4.5, 70, -60, .5)
    held.lean(4.6, 8, .5)
    held.head.talk((a + 1.5, a + 3))
    for i, (x, y, r_, c, z) in enumerate(((1060, 770, "#c4382f", "#f0c25a", .92), (1210, 832, NIGHT_BLUE, "#1f6f78", 1.02))):
        p = s.add(Person(x + 620, y, r_, c, "turban", None, s=z, flip=-1, front=(70, -126)))
        p.front.hand.add(candle(4, 8, .8))
        p.walk(a + .5 + i * .3, 2, x=x, pace=.45)
    s.wash("#0b1030", (0, .5), (a, .42), (a + 2, .06), (s.D, .06))
    s.add(Node(wash="#f7f3ea", o=0).to(s.D - .5, .5, o=.9))
    s.cam((0, -230, 90, 1.35), (2.4, -150, 85, 1.3), (a + 1, -20, 75, 1.22), (s.D, -90, 120, 1.55))

    # the dream: snakes, eagles, a storm
    ember = lambda: Node(rect(L, T, WIDE, HIGH, lg("#5b2f5f", "#d9824f", "#f0c878")), depth=.15, size=.3)
    def mist(s):
        """The white edge of a dream."""
        for i, (x, y, z, d) in enumerate(((60, 110, 2, 1), (1540, 120, 2, -1), (40, 850, 2.1, 1), (1560, 860, 2.1, -1), (800, 900, 2, 1))):
            s.add(Node(cloud(0, 0, 1, 1, "#f7f3ea", "#5d7dc0"), x, y, s=z, sx=d, size=1.6, depth=1.05).swing("x", 14, 5, i * .2))
    s = f.shot(1, 2.2, 4)
    desert = P(cr([(L, 610), (200, 590), (700, 614), (1200, 586), (L + WIDE, 610), (L + WIDE, 1040), (L, 1040)], True), "#d9b071", INK, 1.8) + "".join(P(f"M{R.uniform(-150, 1700):.0f} {R.uniform(640, 860):.0f}l26 16l-9 22l30 13l-6 16", "none", "#8a5a3c", 2.4) for _ in range(34))
    s.add(ember(), Node(desert, depth=.9, size=.8))
    b = s.at(1)
    camp = s.add(extra(more.tent(0, 0, 1, "#c4382f", "#f0c25a"), 1180, 760, 1.15))
    camp.to(b + .5, .9, IN, r=15).swing("k", 4, .3, 0, b + .3, s.D)
    pole = s.add(flag(960, 790, 380, "#33304a", 1, 150))
    pole.to(b + .5, .7, IN, r=38)
    pole.kids[0].to(b + .7, 1.6, IN, x=640, y=-420, r=70)
    birds = [s.add(Eagle(x, y, z, d, .7, i)) for i, (x, y, z, d) in enumerate(((300, 250, .72, 1), (560, 190, .56, 1), (820, 260, .66, -1), (1080, 180, .54, -1), (1330, 270, .7, -1), (700, 350, .46, 1)))]
    for i, e in enumerate(birds):
        e.to(0, s.D, LINEAR, x=e.at["x"] + (170 if e.at["sx"] > 0 else -170), y=e.at["y"] + 40)
    boss = s.add(woken(660, 826, front=(40, -110), back=(-40, -108)))
    for i, (x, y, z, d) in enumerate(((190, 780, 1, 1), (330, 830, 1.2, 1), (470, 770, .95, 1), (840, 830, 1.15, -1), (900, 760, .9, -1), (1340, 830, 1.2, -1), (1450, 780, 1, -1))):
        k = s.add(Snake(x, y, z, d, i))
        k.at.update(sy=.05)
        k.to(.2 + i * .15, .8, BACK, sy=1).to(1.6, s.D, LINEAR, x=x + 60 * d)
    boss.head.to(.6, .4, r=8).to(2.6, .5, r=-12)
    boss.turn(1.6, -1).turn(3.2, 1)
    boss.front.hold(2.6, 60, -222, .5)
    boss.back.hold(2.8, -56, -218, .5)
    boss.hold.swing("x", 3, .25, 0, .5, s.D)
    boss.lean(b + .6, -9, .6)
    s.add(later(Node(None, dust=dict(n=130, box=[-300, 100, 1500, 860], vx=680, vy=20, life=1.4, size=[1.4, 2.8], colors=["#f3e2c2aa", "#c9905aaa"], shape="line")), b - .3, .6))
    s.add(later(dustcloud(500, 840, 1800, "#e8cfae99", 50), b, .6))
    mist(s)
    s.add(Node(wash="#f7f3ea", o=.9).to(0, .7, o=0))
    s.cam((0, -60, 20, 1.08), (b, 0, 30, 1.14), (s.D, 120, 40, 1.24))

    # riders in black, and a boy on a throne
    s = f.shot(1, 4, 5)
    s.add(ember(), Node(desert, depth=.9, size=.8))
    s.add(Node(None, 1130, 560, glow=[430, "#eef3ffcc"]).swing("s", .05, 2), Node(C(0, 0, 190, "#f6f1dc", GOLD, 3), 1130, 520, size=1), seat(1130, 760, "#8fa3d6", s=1.1))
    boy = s.add(siavash(1130, 718, s=.86, seated=True, flip=-1, front=(40, -66), back=(-40, -66)))
    s.add(Node(None, 1010, 640, glow=[260, "#ffffff88"], o=0).to(2.8, .8, o=1))
    for i in range(4):
        h = s.add(black_rider(-40 - i * 170, 770 + i % 2 * 20, i, s=.6))
        pike(h)
        h.step(0, 2.4, x=h.at["x"] + 520, period=.8)
    boss = s.add(woken(120, 834, front=(26, -92), back=(14, -88)))
    boss.hold.add(Node("".join(P(cr([(-35, k), (0, k + 8), (36, k)]), "none", c, w) for k in (-150, -138, -126) for c, w in ((INK, 6), ("#e6bf73", 3.6))), size=1.3))
    boss.walk(0, 2.2, x=740, pace=.4)
    boss.head.to(2.4, .5, r=-9)
    rise = s.add(siavash(1010, 816, s=.9, flip=-1, front=(30, -108), o=0).show(2.7, .25))
    boy.hide(2.75, .25)
    rise.front.hand.add(blade(165, 1.15))
    rise.front.hold(2.9, 84, -214, .5).hold(4.9, 116, -130, .2, IN)
    rise.head.talk((3, 4.5))
    boss.lean(3.4, -14, .6)
    mist(s)
    s.add(flash(4.96, .9), Node(wash="#0d0b1a", o=0).to(5.02, .3, o=1))
    s.cam((0, -60, 40, 1.12), (2.6, 80, 40, 1.16), (4.6, 90, 60, 1.4), (s.D, 90, 60, 1.42))

    # the wise men
    s = f.shot(1, 5)
    s.add(*turan)
    s.add(rug(800, 650, 1000, 190, "#1b3a3a", "#7c1f2c"), seat(1030, 742, "#5a1f2b", s=1.16))
    boss = s.add(afrasiab(1030, 698, seated=True, flip=-1))
    wise = [s.add(Person(x, y, WHITE, c, "turban", b_, s=1.06, motif="#8fa3d6", hatc="#d9a93a", front=(30, -108), back=(-26, -104))) for x, y, c, b_ in ((330, 800, "#7fb0cf", "#8d8478"), (470, 826, "#c9d3ee", "#f7f3ea"), (640, 832, "#d9b27a", "#f7f3ea"))]
    wise[2].front.hold(.3, 80, -160, .5).shake(.9, 3.4, 9, .7)
    wise[2].talk((.4, s.D - .5))
    wise[0].nod(1.4)
    wise[1].nod(2)
    fall = Node(None, kids=[Node(more.castle(-90, 80, 180, 130, "#3b2a4a", "#7c1f2c"), size=.8), fire(0, 100, 250, 170, 9, 4, 30)])
    s.add(thought(480, 300, bust("crown", None), t=.3, s=.9), thought(790, 300, fall, t=1.7, s=.8, light="#f9803c77"))
    boss.front.hold(1.8, 22, -140, .5)
    boss.head.to(2, .6, r=12)
    held = s.add(garsivaz(1290, 826, flip=-1))
    held.front.hold(2.4, 20, -140, .5)
    s.cam((0, -20, 40, 1.12), (s.D, 0, 40, 1.24))

    # gifts at Balkh
    s = f.shot(2, 0, 3)
    s.add(sky("day"), sun(1300, 170), drift(170, 1, 500, 10), green, lawn)
    s.add(balkh(20, 690, depth=.85), flag(250, 366, 150, "#2f7a56", 1, 90, 2, depth=.85), trees(("blossom", 1480, 740, 340), ("cypress", 1340, 730, 260)))
    a, b = s.at(1), s.at(2)
    s.add(rug(520, 720, 620, 130))
    big = s.add(rostam(300, 822, s=1.18))
    hero = s.add(siavash(520, 830, s=1.14))
    steeds = [s.add(gift_horse(x, y, c)) for x, y, c in ((1900, 800, "#e9e2d6"), (2200, 826, "#8a5a3c"))]
    grooms = [s.add(Person(x, y, c, None, "cap", None, s=1, flip=-1, hatc="#c4382f", front=(30, -110), back=(-54, -132))) for x, y, c in ((1620, 806, "#7a559c"), (1920, 832, "#1f6f78"))]
    bearer = s.add(Person(1430, 834, "#c98f28", "#5a1f2b", "turban", None, s=1.02, flip=-1, front=(66, -112), back=(56, -100)))
    bearer.front.hand.add(red_cushion())
    guest = s.add(garsivaz(1240, 834, flip=-1))
    guest.walk(0, 2.8, x=750, pace=.45)
    bearer.walk(.2, 3.2, x=970, pace=.45)
    for h, g, x in ((steeds[0], grooms[0], 1290), (steeds[1], grooms[1], 1590)):
        h.step(0, 3.6, x=x + 20)
        g.walk(0, 3.6, x=x - 180, pace=.45)
    guest.lean(3, 24, .6).lean(4.4, 0, .6)
    guest.front.hold(3, 60, -60, .5).hold(4.6, 30, -108, .5)
    guest.back.hold(4.8, -86, -130, .5).hold(a, -26, -104, .5)
    guest.head.talk((4.6, a - .2))
    bearer.front.hold(5, 88, -130, .5)
    hero.front.hold(a, 84, -140, .5)
    hero.head.to(a, .5, r=5)
    hero.walk(a, .8, x=580, pace=.4)
    hero.head.talk((b, s.D - .4))
    hero.front.hold(b + .2, 78, -170, .5).shake(b + .8, b + 3.2, 9, .8).hold(b + 3.4, 90, -140, .5)
    asp = Snake(0, 6, .8, 1, 3)
    asp.at.update(sy=.02)
    asp.to(b + 1.2, .8, BACK, sy=1)
    s.add(thought(700, 320, asp, honey(), t=b + .1, s=.85).to(b + 3.4, .5, o=0))
    family = [bust(h, bd, c, x) for h, bd, c, x in (("diadem", BLACK, "#c4382f", -125), ("cap", None, "#d9762b", 125), ("turban", "#8d8478", "#1f6f78", 0))]
    s.add(thought(700, 350, *family, t=b + 3.6, s=.9))
    big.front.hold(b, 30, -132, .6)
    big.nod(b + 2, 9)
    guest.nod(s.D - 1.6, 14)
    s.cam((0, 60, 40, 1.08), (3.4, 60, 50, 1.16), (a, 0, 50, 1.22), (b, -80, 40, 1.24), (s.D, -90, 40, 1.3))

    # the hundred, and the oath
    s = f.shot(2, 3)
    s.add(*hall(560, a="#2f7a56", b="#d9762b"))
    s.add(rug(560, 700, 760, 150, "#1a3277", "#7c1f2c"))
    men = []
    for i in range(14):
        row = 2 - i // 5
        men.append(s.add(kin(i, 1540 + i % 5 * 125 + row % 2 * 60, 826 - row * 44, s=1 - row * .09, flip=-1)))
    for i, m in enumerate(men):
        m.walk(0, 1.8, x=m.at["x"] - 640, pace=.45)
        m.front.hold(2 + i * .04, 14, -140, .5)
        m.lean(3 + i * .03, 10, .6)
    s.add(rostam(300, 816, s=1.16), Node(None, 570, 560, glow=[400, "#fff0b0aa"], o=0).to(1.6, 1.2, o=1))
    s.add(later(Node(P("M520 -140L620 -140L800 860L340 860Z", "#fff3b0", "none", 0, .22), size=.5), 1.6, 1))
    hero = s.add(siavash(570, 830, s=1.16))
    hero.back.hold(1.3, 12, -140, .5)
    hero.front.hold(1.5, 56, -232, .6)
    hero.head.to(1.6, .6, r=-9)
    hero.talk((1.9, s.D - .5))
    s.cam((0, 60, 40, 1.1), (1.8, 0, 50, 1.16), (s.D, -90, 50, 1.38))

    # the king's anger
    s = f.shot(3, 0, 5)
    s.add(*iran)
    s.add(rug(), seat(560, 742, "#1f6f78", s=1.12))
    a, b, c, d = s.at(1), s.at(2), s.at(3), s.at(4)
    kavus = s.add(king(560, 700, seated=True, s=1.12, front=(56, -70), back=(-54, -70)))
    s.add(noble(250, 806, 2, s=1), noble(1330, 800, 1, s=1, flip=-1))
    big = s.add(rostam(1500, 834, s=1.18, flip=-1, front=(60, -120)))
    letter = note()
    big.front.hand.add(letter.to(2.5, .15, o=0))
    big.walk(0, 1.7, x=790, pace=.42)
    big.front.hold(1.5, 96, -132, .5).hold(3, 30, -108, .5)
    big.lean(1.7, 7, .5).lean(3, 0, .5)
    big.walk(3.2, .9, x=940, pace=.45)
    kavus.front.hold(1.7, 100, -106, .5).hold(2.7, 64, -112, .5)
    read = later(note(), 2.5, .15)
    kavus.front.hand.add(read.to(a - .2, .2, o=0))
    kavus.head.to(2.9, .5, r=12).to(a - .5, .3, r=-3)
    for i, (x, y, z) in enumerate(((560, 300, 1.7), (440, 340, 1.3), (690, 335, 1.3))):
        s.add(Node(cloud(0, 0, 1, 1, "#3a3550", "#17132a"), x + (x - 560) * 2, y - 120, s=z, o=0, size=1.6).to(3.6 + i * .2, 1.4, x=x, y=y, o=.96).swing("x", 8, 1.7, i * .3))
    room = Node(wash="#120c20", o=0).to(3.6, 1.6, o=.34).to(b, 6, o=.2)
    up = s.add(king(700, 812, s=1.14, front=(40, -120), o=0).show(a, .2))
    kavus.hide(a + .05, .2)
    s.nodes.insert(-1, room)
    s.add(flash(a, .35))
    up.head.talk((a, b + .5), (c, s.D - .3))
    up.front.hold(a + .1, 92, -170, .3).shake(a + .5, b + 1, 13, .3).hold(c, 50, -232, .3).hold(c + 1, 112, -120, .25, IN).hold(d, 96, -190, .4).shake(d + .5, s.D, 12, .35)
    up.back.hold(a + .1, -56, -130, .3)
    up.head.to(a, .3, r=-5)
    three = [bust(h, bd, k, x) for h, bd, k, x in (("diadem", BLACK, "#c4382f", -125), ("cap", None, "#d9762b", 125), ("turban", "#8d8478", "#1f6f78", 0))]
    steel = Node(scenes.sword(0, 0, 0, 1), 190, -40, r=30, s=1.2, size=1.5, o=0).to(c, .3, o=1).to(c + .9, .3, IN, r=-60)
    s.add(thought(1010, 330, *three, steel, t=a + .5, s=.85, light="#c4483a88").to(d, .4, o=0))
    big.head.to(c, .5, r=5)
    s.cam((0, 20, 50, 1.14), (2, -80, 60, 1.28), (a - .3, -160, 60, 1.42), (b, 20, 50, 1.24), (s.D, 30, 50, 1.3))

    # Rostam speaks for the prince
    s = f.shot(3, 5, 6)
    s.add(*iran)
    s.add(rug())
    up = s.add(king(560, 822, s=1.14, front=(20, -124), back=(-14, -118)))
    big = s.add(rostam(930, 834, s=1.18, flip=-1))
    big.talk((.1, s.D - .5))
    big.front.hold(.1, 88, -140, .5).hold(1.8, 6, -140, .5).hold(3, 80, -120, .5)
    big.lean(.3, 6, .6)
    vow = siavash(0, 110, s=.72, front=(56, -232), back=(12, -140))
    s.add(thought(1130, 400, vow, t=.3, s=1))
    up.turn(1.9, -1)
    up.head.to(2.2, .4, r=-9)
    up.front.hold(2.6, 60, -190, .3).shake(2.9, s.D, 12, .3)
    s.cam((0, 40, 50, 1.26), (s.D, 0, 60, 1.38))

    # and rides away
    s = f.shot(3, 6)
    s.add(sky("red"), drift(170, 1, 900, 14, -1, c="#eab99a", c2="#a8462f"), rose, pink)
    s.add(extra(more.castle(1010, 710, 480, 380, win=((1060, 570, 110, 170, ""), (1330, 570, 110, 170, ""))), size=1, depth=.9))
    s.add(Node(P(archp(1196, 710, 110, 220), "#17121f", GOLD, 6), size=1.1, depth=.9))
    up = s.add(king(1250, 742, s=.82, flip=-1, depth=.9))
    up.front.hold(.2, 90, -180, .4).shake(.6, s.D, 14, .35)
    up.head.talk((.2, 2.4))
    horse = s.add(rakhsh(560, 850, s=.8, flip=-1))
    big = s.add(rostam(1040, 834, s=1.16, flip=-1))
    big.walk(0, 1.5, x=640, pace=.36)
    big.hide(1.5, .2)
    horse.hide(1.55, .15)
    away = s.add(rakhsh(560, 850, True, s=.8, flip=-1, o=0).show(1.5, .15))
    away.rear(1.75, -18, .35, .15)
    away.gallop(2.6, 2, x=-320, ease=IN)
    s.add(later(dustcloud(480, 846, 300, "#f3d9c499", 26), 2.7, .3).to(2.7, 1.8, x=-100))
    s.cam((0, 160, 30, 1.2), (1.6, -40, 50, 1.24), (s.D, -150, 40, 1.14))

    # the father's letter
    s = f.shot(4, 0, 3)
    s.add(sky("night"), twinkle(36), moonlight(1180, 180), night, meadow(640, "#7fa58c", "#4f7d6c"))
    s.add(extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 250, 770, 1.3))
    a, b = s.at(1), s.at(2)
    s.add(Node(None, 1330, 660, glow=[320, "#f9a03c77"]).swing("s", .06, .7))
    for i, (x, y, fl) in enumerate(((1130, 742, 1), (1230, 726, 1), (1430, 726, -1), (1530, 746, -1))):
        s.add(kin(i, x, y, s=.78, seated=True, flip=fl, front=(56, -70), back=(-40, -60)))
    s.add(fire(1330, 760, 90, 120, 6, 5, 24))
    for i, (x, fl) in enumerate(((1190, 1), (1480, -1))):
        s.add(kin(i + 4, x, 800, s=.84, seated=True, flip=fl, front=(56, -80), back=(-40, -60)))
    friends = [s.add(bahram(430, 826)), s.add(zangeh(830, 830, flip=-1))]
    hero = s.add(siavash(630, 834, s=1.14, front=(50, -122)))
    letter = note()
    hero.front.hand.add(letter.to(a - .5, .2, o=0))
    hero.head.at["r"] = 11
    hero.front.hold(2, 10, -150, .7).hold(a - .3, 40, -110, .5)
    hero.head.shut(2.4, a - .3)
    for i, p in enumerate(friends):
        p.front.hold(1 + i * .4, 88, -140, .5)
        p.back.hold(2 + i * .4, 12, -150, .6).hold(a, -26, -104, .5)
        p.head.to(1.4 + i * .3, .6, r=12)
        p.head.shut(2.2, a)
        p.hold.swing("y", 1.4, .6, i * .3, 2, a - .4)
        p.front.hold(a + .2, 30, -108, .5)
        p.head.to(a + .2, .5, r=0)
    friends[1].turn(a + .4, 1)
    hero.head.to(a - .3, .5, r=0)
    hero.front.hold(a, 90, -152, .5).hold(b - .1, 56, -232, .5)
    hero.back.hold(b - .1, 10, -140, .5)
    hero.head.to(b - .1, .5, r=-9)
    hero.talk((a, b - .2), (b, s.D - .3))
    s.add(Node(None, 640, 560, glow=[360, "#fff0b077"], o=0).to(b - .2, .8, o=1))
    s.cam((0, -110, 60, 1.3), (a - .4, -130, 70, 1.45), (a + 1.2, 90, 60, 1.18), (b, 20, 60, 1.24), (s.D, -90, 60, 1.42))

    # they go home
    s = f.shot(4, 3)
    s.add(sky("dawn"), sun(1220, 250, 1.1), drift(160, 1, 300, 12), many, water(560, 100, depth=.7), Node(lawn.art, 0, 15, depth=.85, size=.75))
    rows = []
    for i in range(12):
        k = i % 2
        rows.append(s.add(kin(i, 860 + i * 48, 748 + k * 34, s=.8 + k * .06)))
    lead = s.add(gift_horse(1560, 838, "#e9e2d6", flip=1, s=.7))
    guide = s.add(zangeh(1760, 832))
    guide.back.hold(0, -56, -130, .1)
    chest = [s.add(donkey(x, 850, .56, 1, c)) for x, c in ((760, "#7a3b22"), (520, "#1f6f78"))]
    for i, p in enumerate(rows):
        p.walk(0, s.D, x=p.at["x"] + 200)
        if i % 3 == 0:
            p.front.hold(.6 + i * .1, 54, -226, .5).shake(1.2 + i * .1, s.D, 11, .5)
    for h in (lead, *chest):
        h.step(0, s.D, x=h.at["x"] + 200)
    guide.walk(0, s.D, x=1960)
    hero = s.add(siavash(260, 834, s=1.14))
    hero.front.hold(.4, 62, -228, .6).shake(1, s.D, 12, .7)
    s.add(bahram(110, 826))
    s.cam((0, -20, 50, 1.14), (s.D, 90, 40, 1.08))

    # Piran's counsel
    s = f.shot(5, 0, 3)
    s.add(*turan)
    s.add(rug(800, 640, 1000, 210, "#1b3a3a", "#7c1f2c"), seat(800, 742, "#5a1f2b", s=1.16))
    a, b = s.at(1), s.at(2)
    boss = s.add(afrasiab(800, 698, seated=True, flip=-1))
    back = [s.add(kin(i, x, y, s=.98)) for i, (x, y) in enumerate(((170, 796), (290, 812)))]
    man = s.add(zangeh(500, 832))
    man.talk((.2, 2.6))
    man.front.hold(.2, 84, -150, .5).hold(2.8, 30, -108, .5)
    for i, p in enumerate(back):
        p.front.hold(1 + i * .3, 10, -140, .5)
        p.lean(1.4 + i * .3, 14, .6).lean(3, 0, .6)
    boss.front.hold(1.4, 8, -104, .6)
    boss.head.to(1.6, .7, r=11).to(a + .4, .6, r=0)
    old = s.add(piran(1330, 832, flip=-1))
    old.walk(a - .9, 1.3, x=1060, pace=.42)
    boss.to(a, .3, sx=1)
    old.talk((a, s.D - .4))
    old.front.hold(a + .2, 80, -164, .5).shake(a + .8, b - .4, 8, .8).hold(b, 90, -120, .5)
    prince = siavash(-70, 110, s=.72, front=(60, -120))
    gem = Node(crown(0, 0, 1.2), -70, -72, size=1.8, o=0)
    bare = Person(-70, 110, WHITE, "#2f7a56", "none", None, s=.72, motif="#c98f28", front=(70, -110), back=(-28, -102), o=0)
    free = [kin(i, x, 110, s=.6) for i, x in enumerate((60, 120))]
    prince.to(a + 1.4, .2, o=0)
    bare.to(a + 1.4, .2, o=1)
    gem.to(a + 1.4, .1, o=1).to(a + 1.7, 1, IN, x=-10, y=108, r=20)
    s.add(thought(1020, 390, prince, bare, *free, gem, t=a, s=.95))
    boss.nod(b + .8, 12)
    s.cam((0, -120, 50, 1.22), (a, 60, 40, 1.18), (s.D, 110, 40, 1.32))

    # you shall be my son
    s = f.shot(5, 3, 5)
    s.add(*hall(560, **TURAN, night=True))
    s.add(rug(800, 660, 900, 190, "#1b3a3a", "#7c1f2c"), candle(1130, 760, 1.1))
    a = s.at(1)
    boss = s.add(afrasiab(700, 826, seated=True, s=1.2, front=(76, -40), back=(60, -20)))
    boss.head.at["r"] = 11
    s.add(Node(P("M-120 -62H120L140 0H-140Z", "#a8562a", INK, 1.8) + vine(-110, -24, 110, -24, 13, GOLD, 48) + P("M-46 -92L62 -92L76 -62L-60 -62Z", "#fffaf0", INK, 1.4) + "".join(P(f"M{-34 - k * 4} {-85 + k * 7}q8 -4 16 0t16 0t16 0t16 0t16 0", "none", "#3b2016", 1.4) for k in range(3)), 830, 846, size=1.5))
    boss.front.hand.add(pen())
    boss.front.hold(0, 92, -72, .1).shake(.2, s.D - 1, 7, .4)
    boss.talk((.2, s.D - .4))
    boss.head.to(a, .6, r=-4)
    pair = [Person(-62, 110, "#1b3a3a", "#7c1f2c", "crown", "#1b1118", s=.74, front=(74, -120)), siavash(56, 110, s=.7, flip=-1, front=(74, -120))]
    s.add(thought(980, 400, *pair, t=.5, s=1))
    s.add(piran(430, 806, s=1.08))
    s.cam((0, 0, 60, 1.24), (s.D, 40, 70, 1.42))

    # the open road
    s = f.shot(5, 5)
    s.add(sky("gold"), sun(1240, 230, 1.2), drift(170, 1, 200, 10), many, Node(lawn.art, 0, -40, depth=.85, size=.75))
    road = P(cr([(L, 850), (240, 790), (660, 760), (980, 706), (1130, 660), (1050, 632), (1190, 606), (1230, 612), (1140, 634), (1260, 664), (1130, 740), (820, 830), (480, 900), (200, 1010), (L, 1030)], True), lg("#f9edd0", "#e2c795"), "#b99762", 1.6)
    s.add(Node(more.castle(1160, 612, 170, 120, "#7a559c", "#c98f28", door=False), depth=.85, size=.8), Node(road, depth=.85, size=.8))
    s.add(trees(("cypress", 1420, 760, 330), ("blossom", 700, 700, 180), ("cypress", 960, 660, 120)))
    horse = s.add(behzad(130, 838, s=.8))
    hero = s.add(siavash(420, 836, s=1.16))
    post = s.add(Horse(1200, 640, .16, -1, "#8a5a3c", "#7a559c", "#3b2016", robe="#d9762b", trousers="#1b3a3a", hat="turban", front=(100, -150), size=1))
    post.gallop(0, 1.5, x=1120, y=712, s=.34)
    post.gallop(1.5, 1.7, x=900, y=824, s=.66, ease=OUT)
    post.rider.hide(3.4, .2)
    man = s.add(Person(850, 834, "#1b3a3a", "#d9762b", "turban", None, s=1.06, flip=-1, front=(40, -112), o=0).show(3.35, .2))
    man.walk(3.6, .9, x=620, pace=.36)
    letter = note(.6)
    man.front.hand.add(letter.to(5, .15, o=0))
    man.front.hold(4.2, 84, -128, .5).hold(5.3, 14, -132, .5)
    man.lean(5.4, 12, .5).lean(6.4, 0, .5)
    hero.front.hold(4.2, 88, -136, .5)
    hero.front.hand.add(later(note(.6), 5, .15))
    hero.front.hold(5.3, 54, -126, .5)
    hero.head.to(5.4, .4, r=9).to(6.8, .6, r=-5)
    hero.back.hold(6.6, 8, -138, .5)
    s.add(petals(900, 200, 1500, 34))
    s.cam((0, 160, 10, 1.16), (3.4, -60, 40, 1.2), (5.6, -130, 60, 1.34), (s.D, 0, 20, 1.08))
    return f
