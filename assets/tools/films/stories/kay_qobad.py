"""Kay Qobad, the king who made peace."""
import tales
from cast import *
from sets import *
from stage import Film
from kamus import hand
from manuchehr import aim, later
from milk import dish
from nowzar import warrior
from shirin import tears
from zarir import kaveh_flag

BLACK, LAPIS = "#1b1420", "#1f3a8a"
PLAIN = ("#e9dcea", "#c5dcc0")


def qobad(x, y, beard="#241914", **k):
    return Person(x, y, "#d9762b", "#1f6f78", "crown", beard, **{"s": 1.18, "motif": "#f0d078", "sash": "#c4382f", "front": (34, -108), "back": (-28, -102), **k})


def qobad_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#e9e2d6", "cloth": "#c4382f", "mane": "#b9ada0", "robe": "#1f6f78", "trousers": "#d9762b", "hat": "crown", "beard": "#241914", "motif": "#f0d078", **k})


def old_qobad(x, y, **k):
    return qobad(x, y, "#f7f3ea", hair="#e4ddd2", **k)


def old_zal(x, y, **k):
    """Zal as a prince, with his white hair."""
    return Person(x, y, "#fbf0dc", "#2f7a56", "diadem", "#fffdf6", **{"hair": "#f7f3ea", "s": 1.14, "front": (34, -108), "back": (-28, -102), **k})


def zal_rides(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#8a5a3c", "cloth": "#fbf0dc", "mane": "#3b2016", "robe": "#2f7a56", "trousers": "#fbf0dc", "hat": "turban", "beard": "#fffdf6", "hatc": "#1f6f78", **k})


def youth(x, y, **k):
    """Rostam, still without a beard."""
    p = rostam(x, y, **{"s": 1.18, "front": (34, -106), "back": (-28, -100), **k})
    p.head.art = G(looks(p.top, "leopard", None, skin=more.SK2), f"translate(-1 {6 - p.top})")
    return p


def youth_rides(x, y, **k):
    return rakhsh(x, y, True, **{"beard": None, **k})


def black_prince(x, y, **k):
    """Afrasiab, all in black, with iron and gold on his head."""
    return Person(x, y, "#3a3344", BLACK, "helmet", "#1b1118", **{"s": 1.14, "motif": "#b98a34", "sash": "#c98f28", "front": (34, -108), "back": (-28, -102), **k})


def black_rides(x, y, **k):
    return Horse(x, y, **{"s": .84, "col": "#3a3444", "cloth": "#7a1f2a", "mane": "#0f0c14", "robe": BLACK, "trousers": "#3a3344", "hat": "helmet", "beard": "#1b1118", "motif": "#b98a34", **k})


def pashang(x, y, **k):
    return Person(x, y, "#3f5a5a", "#d9762b", "crown", "#f7f3ea", **{"s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def envoy(x, y, **k):
    return Person(x, y, "#7a559c", "#f0c25a", "turban", "#4a3626", **{"hatc": "#2b4fa0", "s": 1.12, "front": (34, -108), "back": (-28, -102), **k})


def kavus(x, y, **k):
    return Person(x, y, "#8a2433", "#c98f28", "diadem", "#4a3626", **{"s": 1.12, "motif": "#fff0c0", "front": (34, -108), "back": (-28, -102), **k})


def ox_head(s=.8):
    """Rostam's mace: the head of an ox. It stands upright in a hand."""
    return Node(tales.kq_mace(0, 0, 0), s=s, size=1.2)


def letter(s=1):
    """The letter, painted in many colours."""
    return Node(tales.kq_letter(0, 0), s=s, size=max(1.2, 1.4 * s))


def throne_(x=800, y=742, s=1.15):
    """The golden throne with its blue back; whoever sits on it is at y - 41 * s."""
    return Node(tales.kq_throne(0, 0), x, y, s=s, size=1.2 * s)


def leaf_(c):
    return P("M0 10L-3 3L-12 5L-7 -2L-11 -9L-3 -7L0 -15L3 -7L11 -9L7 -2L12 5L3 3Z", c, INK, .8) + P("M0 9V-10M0 2L-8 -5M0 2L8 -5", "none", "#f3e2a0", .7, .8)


def turquoise(x, y, s=.8):
    """An elephant with a litter of blue turquoise."""
    c = lg("#7fd6d6", "#2fa3ad")
    o = P(cr([(-86, -300), (-54, -344), (0, -368), (54, -344), (86, -300)], True), c, INK, 1.8) + rect(-76, -304, 152, 92, "#1f6f78", INK, 1.6) + P(archp(-52, -214, 104, 84), LAPIS, GOLD, 3) + rect(-86, -216, 172, 20, c, INK, 1.6)
    o += "".join(C(X, Y, 6, "#a9ecea", INK, .8) for Y in (-206, -300) for X in range(-72, 80, 24)) + "".join(rect(X - 6, -304, 12, 92, c, INK, 1.2) for X in (-72, 72)) + C(0, -374, 9, GOLD, INK, 1.2)
    return elephant(x, y, s, 1, "#c4382f", o)


def town(x, y, s=1, n=3, seed=1):
    """Small houses with domes, and trees between them."""
    r, o = random.Random(seed), cypress(-150, -6, 190)
    for i in range(n):
        w, h = r.uniform(110, 150), r.uniform(80, 130)
        o += more.house(-110 + i * 118, (-14, 6)[i % 2], w, h).replace("#c98f5a", ("#2f8f98", "#c4382f", "#d9a93a")[(i + seed) % 3])
    return Node(o + blossom(-110 + n * 122, 4, 170, seed=seed + 3), x, y, s=s, size=1)


def grows(node, t, dur=.8):
    """Something that rises from the ground."""
    s = node.at["s"]
    node.at.update(s=.02, o=0)
    return node.to(t, .05, o=1).to(t, dur, BACK, s=s)


def film():
    f = Film("kay-qobad", "#1a3277")
    garden = [sky("gold"), drift(150, .9, 200, 8), flag(230, 480, 250, "#c4382f", depth=.6, seed=1), flag(1390, 480, 260, "#7a559c", -1, depth=.6, seed=2), ridge([(-240, 420), (200, 350), (560, 400), (900, 340), (1300, 370), (1860, 330)], .6, 330, 118), meadow(560, *PLAIN)]
    court = [Node(tales.chenar(130, 720, 520, 5, .08), depth=.9, size=1), trees(("blossom", 1450, 720, 400), depth=.9), rug(800, 660, 1240, 180, "#7c1f2c", LAPIS), throne_(), Node(tales.kq_awning(800, 176, 560, 92), size=1.1)]
    hills, green, sand = far_hills(None, 430, .35, 8), meadow(645), meadow(650, *SAND, step=92)
    dawn_hills = far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 18)
    king_at = 742 - 41 * 1.15

    # the crown
    s = f.shot(0, 0, 2)
    s.add(*garden, *court[1:])
    a = s.at(1)
    ruler = s.add(qobad(800, king_at, seated=True, front=(56, -80), back=(-54, -70)))
    mountain = Node(clip("M-300 -400H300V112H-300Z", rocks([(-130, 80), (-80, 10), (0, -60), (80, 10), (130, 80)], 50, 84, [("#f7fafd", "#a9c4e0", "#4f73a3"), ("#eef2fa", "#8fa9d6", "#3f5a94")], 2)), size=1)
    two = [youth_rides(-170, 104, s=.26), qobad_rides(-260, 108, s=.26)]
    for i, h in enumerate(two):
        h.step(a, s.D - a, x=h.at["x"] + 250, period=.9)
    s.add(thought(330, 275, mountain, *two, t=a, s=.95))
    crew = [s.add(youth(1130, 832, flip=-1)), s.add(old_zal(420, 826)), s.add(envoy(250, 836)), s.add(noble(1370, 820, 1, flip=-1, s=1.06))]
    crew[0].front.hold(a - .2, 90, -150, .6).hold(a + 1.8, 34, -106, .6)
    for i, p in enumerate(crew[1:]):
        t = .7 + i * .3
        p.front.hand.add(Node(P("M-30 -4H30L20 12H-20Z", GOLD, INK, 1.4) + "".join(C(-20 + k * 10, -8 - k % 2 * 5, 6, ("#c4382f", "#fbf6ea", "#2fa3ad", GOLD)[k % 4], INK, .9) for k in range(5)), 0, 6, r=60, size=1.5))
        p.front.hold(0, 62, -120, .01).hold(t, 74, -216, .5)
        p.lean(t, 7, .5)
    s.add(Node(None, 800, 330, dust=dict(n=54, box=[-150, -40, 150, 20], vx=0, vy=150, sway=10, life=1.9, size=[3, 6.5], colors=[GOLD, "#f9e08a", "#c4382f", "#ffffff", "#2fa3ad"]), o=0).to(1, .4, o=1))
    s.cam((0, 0, 64, 1.24), (a, -30, 29, 1.12), (s.D, -50, 53, 1.2))

    # the banner of Kaveh
    s = f.shot(0, 2)
    s.add(sky("dawn"), sun(1230, 200), dawn_hills, sand)
    for row in range(2):
        for i in range(6):
            h = s.add(knight(-520 + i * 190 + row * 80, 696 + row * 54, i + row, s=.38 + row * .1))
            h.front.hand.add(spear(200))
            h.step(0, s.D, x=h.at["x"] + 620, period=.95)
    bearer = s.add(knight(640, 836, 1, s=.7))
    bearer.front.hold(0, 60, -170, .01)
    pole = s.add(kaveh_flag(300, 1.25))
    pole.at.update(x=682, y=640)
    lord, father, son_ = s.add(qobad_rides(330, 842)), s.add(zal_rides(20, 838)), s.add(youth_rides(-300, 850, s=.84))
    for h, x in ((bearer, 1130), (lord, 760), (father, 430), (son_, 120)):
        h.step(0, s.D, x=x, period=1)
    pole.to(0, s.D, LINEAR, x=1172)
    lord.front.hand.add(blade(165, 1.1))
    lord.front.hold(1, 60, -240, .5).shake(1.6, s.D, 8, .7)
    s.add(dustcloud(500, 856, 1300, n=26))
    s.cam((0, -160, 40, 1.14), (s.D, 90, 48, 1.18))

    # where is Afrasiab?
    s = f.shot(1, 0, 4)
    s.add(sky("day"), drift(170, 1, 200, 12), hills, green)
    s.add(extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 160, 770, 1.2), flag(330, 740, 260, "#c4382f"))
    a, b, c = s.at(1), s.at(2), s.at(3)
    boy, old = s.add(youth(560, 836, s=1.24)), s.add(old_zal(960, 830, s=1.2, flip=-1))
    boy.talk((.2, a - .3))
    boy.front.hold(.3, 92, -150, .5).hold(a - .1, 34, -106, .6)
    old.talk((a, b - .2), (b, c - .3), (c, s.D - .3))
    old.back.hold(a, -84, -180, .6).hold(b, -34, -106, .6)
    foe = black_prince(20, 96, s=.7, flip=-1)
    s.add(thought(1250, 270, flag(-90, 96, 200, BLACK, w=90), foe, t=a, s=.95).to(b - .3, .4, o=0))
    beast = Dragon(-120, 0, .32, -1, "#4a4560", "#8f88b5")
    beast.blow(1, s.D)
    s.add(thought(1230, 262, beast, t=b - .1, s=.95))
    old.front.hold(b, 40, -118, .5).hold(c, 86, -160, .4).shake(c + .4, s.D - .3, 11, .5)
    old.lean(c, 6, .4)
    boy.front.hold(c + .3, 16, -128, .6)
    boy.back.hold(c + .3, -50, -92, .6)
    boy.head.to(c + .4, .4, r=-6)
    s.cam((0, -40, 48, 1.18), (a, 60, 36, 1.14), (s.D, 90, 64, 1.24))

    # by the belt
    s = f.shot(1, 4, 6)
    s.add(sky("storm"), drift(150, 1.2, 300, 14, c="#dfe3ec", c2="#59657f"), dawn_hills, sand)
    for i in range(5):
        s.add(warrior(1120 + i * 120, 716 + i % 2 * 12, i, s=.36, flip=-1), knight(-20 + i * 110, 716 + i % 2 * 12, i, s=.36))
    s.add(flag(1330, 700, 230, BLACK), flag(1080, 700, 210, BLACK, seed=3))
    m, brk = s.D * .3, s.at(1)
    foe = s.add(black_rides(1720, 840, flip=-1))
    foe.front.hand.add(blade(165, 1.15))
    foe.front.hold(0, 60, -230, .01)
    foe.gallop(0, m, x=1010)
    hero = s.add(youth_rides(-260, 850, s=.94))
    hero.gallop(0, m, x=610)
    hero.front.hold(m - .4, 120, -140, .4, IN).hold(m + .15, 100, -196, .7, OUT)
    x0, y0 = hand(hero, 120, -140)
    x1, y1 = hand(hero, 100, -196)
    z = 1.08
    foe.rider.to(m + .02, .1, o=0)
    foe.step(m + .3, 1.6, x=1330)
    held = s.add(black_prince(x0 + 30, y0 + 100 * z, s=z, flip=-1, front=(70, -150), back=(-66, -120)))
    held.at["o"] = 0
    held.to(m, .08, o=1).to(m + .15, .7, OUT, x=x1 + 6, y=y1 + 104 * z, r=10)
    held.swing("r", 5, .8, 0, m + .8, brk)
    held.front.shake(m + .4, brk, 26, .36)
    held.back.shake(m + .4, brk, 26, .4)
    for k, foot in enumerate(held.shoes):
        foot.swing("x", 12, .5, k * .5, m + .3, brk)
    hero.head.talk((m + 1.2, brk - .5))
    held.to(brk - .02, .02, y=y1 + 104 * z).to(brk, .5, IN, y=828, x=x1 + 190).to(brk + .48, .1, o=0)
    down = s.add(later(black_prince(x1 + 200, 832, s=z, flip=-1, seated=True, front=(60, -40), back=(-50, -34)), brk + .46, .1))
    down.lean(brk + .5, -14, .2).lean(brk + 1.2, 0, .6)
    down.head.to(brk + .6, .4, r=13)
    s.add(later(dustcloud(x1 + 190, 842, 340, n=34), brk + .45, .1))
    strap = Node(P(cr([(-34, 18), (-10, 0), (6, 4), (30, 34)]), "none", INK, 14) + P(cr([(-34, 18), (-10, 0), (6, 4), (30, 34)]), "none", "#c98f28", 10) + rect(-9, -8, 20, 20, GOLD, INK, 1.4), 0, 0, size=1.4)
    hero.front.hand.add(later(strap, brk, .05))
    aim(hero.front, strap, 0, 0, .01)
    hero.front.hold(brk + .6, 84, -170, .6)
    hero.head.to(brk + .8, .4, r=9)
    for i, x in enumerate((1840, 2010, 1930)):
        s.add(warrior(x, 806 + i * 20, i, s=.62, flip=-1)).gallop(brk + .3, 1.5, x=(1130, 1410, 1270)[i], ease=OUT)
    s.cam((0, 0, 30, 1.1), (m, 0, 48, 1.18), (brk, -20, 53, 1.2), (s.D, 30, 53, 1.2))

    # over the river
    s = f.shot(1, 6)
    s.add(sky("dusk"), drift(170, 1, 900, 10), hills, green, water(700, 230))
    s.add(kaveh_flag(230).to(0, s.D, LINEAR, x=330))
    s.nodes[-1].at.update(x=120, y=700)
    s.add(youth_rides(-120, 716, s=.5)).gallop(0, s.D * .5, x=250)
    riders = [s.add(warrior(300 + i * 170, 762 + i * 41 % 74, i, s=.56)) for i in range(6)]
    lead = s.add(black_rides(560, 846, s=.7))
    lead.rider.at["r"] = 9
    lead.head.at["r"] = 8
    for i, h in enumerate(riders):
        h.gallop(0, s.D, x=h.at["x"] + 1250)
    lead.gallop(0, s.D, x=1720)
    s.add(Node(None, 300, 800, dust=dict(n=60, box=[-100, -30, 900, 40], vx=30, vy=-90, sway=10, life=.8, size=[2, 5], colors=["#ffffff", "#cfe2ee"])).to(0, s.D, LINEAR, x=1500))
    s.cam((0, -140, 40, 1.14), (s.D, 170, 53, 1.2))

    # only a gnat
    s = f.shot(2, 0, 3)
    s.add(*hall(560, a="#5a2a52", b="#1f6f78", bg="#e6d3b4", arch=(560, 330, 420), windows=(60, 1500)))
    s.add(rug(800, 640, 1100, 210, "#1b3a3a", "#7c1f2c"), seat(1100, 742, "#5a1f2b", s=1.18))
    a, b = s.at(1), s.at(2)
    old = s.add(pashang(1100, 697, s=1.16, flip=-1, seated=True))
    man = s.add(black_prince(-80, 834, s=1.16))
    man.walk(0, 1.4, x=620, pace=.45)
    gnat = Node(C(0, 0, 5, "#2b2630", INK, 1) + C(8, -2, 4, "#2b2630", INK, .8) + P("M-2 -4C-12 -22 -20 -18 -8 -2M2 -4C6 -24 -4 -26 -2 -4", "#ffffffaa", INK, .9) + P("M0 4l-4 9M4 3l2 9M-4 3l-8 7M11 0l7 5", "none", INK, 1), 0, -20, s=2.5, size=3).swing("y", 5, .6).swing("x", 4, .43)
    giant = youth(-20, 108, s=.84, front=(74, -150))
    giant.front.hand.add(gnat)
    aim(giant.front, gnat, 0, 0, .01)
    s.add(thought(840, 330, giant, t=.8, s=.95).to(b - .4, .5, o=0))
    man.talk((1.2, a - .2), (a, b - .2))
    man.front.hold(1.3, 80, -140, .5).hold(a, 74, -170, .4)
    man.back.hold(a, -60, -150, .4)
    man.lean(a, 8, .4)
    man.front.hold(b, 20, -110, .7)
    man.back.hold(b, 0, -104, .7)
    man.lean(b, 13, .7)
    old.head.to(b - .2, .6, r=11)
    old.front.hold(b, 26, -132, .7)
    tears(old, b, s.D)
    s.cam((0, 0, 40, 1.14), (a, -30, 53, 1.2), (b, 60, 79, 1.3), (s.D, 170, 141, 1.62))

    # the gifts
    s = f.shot(2, 3, 4)
    s.add(sky("day"), sun(330, 170), drift(170, 1, 800, 12), far_hills([ROCK[4], ROCK[2]], 430, .35, 28), sand, trees(("cypress", 1330, 740, 330), ("blossom", 120, 740, 360)))
    post = s.add(Horse(430, 846, .8, 1, "#e9e2d6", "#7a559c", "#b9ada0", robe="#f0c25a", trousers="#7a559c", hat="turban", beard="#4a3626", hatc="#2b4fa0"))
    note = letter(.6)
    post.front.hand.add(note)
    post.front.hold(0, 84, -200, .01)
    aim(post.front, note, 0, 0, .01)
    post.step(0, s.D, x=1180, period=1.05)
    beasts = [camel(90, 830, 1.08, 1, "#1f6f78", load=False), camel(-270, 830, 1.08, 1, "#a8396b")]
    beasts[0].hold.add(Node(more.throne(120, 130, "#d9a93a"), 0, -184, size=1.4))
    for i, beast in enumerate(beasts):
        s.add(beast).walk(0, s.D, x=beast.at["x"] + 700)
    for i, x in enumerate((-90, -440)):
        s.add(warrior(x, 806, i, s=.6)).step(0, s.D, x=x + 700, period=1)
    s.cam((0, -120, 48, 1.18), (s.D, 100, 48, 1.18))

    # let the river be the border
    s = f.shot(2, 4)
    s.add(*garden, *court)
    a = s.at(1)
    ruler = s.add(qobad(800, king_at, seated=True, front=(56, -80), back=(-54, -70)))
    hero, old = s.add(youth(1270, 832, flip=-1)), s.add(old_zal(1130, 812, flip=-1, s=1.1))
    man = s.add(envoy(470, 836, s=1.24, seated=True, front=(66, -112), back=(40, -70)))
    note = letter(.72)
    man.front.hand.add(note)
    aim(man.front, note, 0, 0, .01)
    man.talk((.2, a - .3), (a, s.D - .3))
    s.add(extra(more.box(0, 0, 120, 62), 300, 830, 1.1))
    s.add(Node("".join(C(-40 + k * 13, -4 - k % 3 * 7, 8, ("#c4382f", "#fbf6ea", "#1f6f78", GOLD)[k % 4], INK, 1) for k in range(7)), 300, 760, size=1.4))
    lands = Node(clip("M-175 -80H175V90H-175Z", rect(-175, -80, 350, 170, "#cfe2b4") + P(cr([(-30, -90), (14, -30), (-16, 30), (20, 100)]), "none", "#5d8bc4", 56) + P(cr([(-30, -90), (14, -30), (-16, 30), (20, 100)]), "none", "#b9d3e6", 44) + P(cr([(-34, -90), (10, -30), (-20, 30), (16, 100)]), "none", "#ffffff", 2)) + more.tent(-112, 74, .38, "#2f7a56", "#f0c25a") + more.tent(112, 74, .38, "#5a2a52", "#2b2630") + rect(-175, -80, 350, 170, "none", GOLD, 5), size=1.3)
    s.add(thought(360, 262, lands, t=a, s=.95))
    ruler.head.to(.5, .6, r=8)
    old.head.to(a + .5, .5, r=8)
    hero.front.hold(a + .4, 10, -122, .6)
    hero.back.hold(a + .4, -50, -92, .6)
    hero.head.to(a + .6, .4, r=-6)
    s.cam((0, -120, 89, 1.34), (a, -110, 45, 1.17), (s.D, -40, 29, 1.12))

    # the mace
    s = f.shot(3, 0, 3)
    s.add(*garden, *court)
    b = s.at(2)
    ruler = s.add(qobad(800, king_at, seated=True, front=(82, -96), back=(-54, -70)))
    note = letter(.62)
    ruler.front.hand.add(note)
    aim(ruler.front, note, 0, 6, .01)
    man, old = s.add(envoy(330, 830, front=(14, -126), back=(-4, -118))), s.add(old_zal(480, 812, s=1.1))
    hero = s.add(youth(1330, 836, s=1.3, flip=-1))
    tool = ox_head(.86)
    hero.back.hand.add(tool)
    hero.back.hold(0, -48, -112, .01)
    aim(hero.back, tool, 0, -8, .01)
    hero.walk(0, 1, x=1120, pace=.5)
    hero.talk((.3, b - .2), (b, s.D - .3))
    hero.front.hold(.4, 92, -160, .4).shake(.8, b - .3, 14, .45).hold(b, 34, -110, .4)
    hero.back.hold(b, -60, -226, .5)
    aim(hero.back, tool, b, 0, .5)
    hero.lean(.4, 6, .4)
    man.head.to(b, .5, r=12)
    man.lean(b, 8, .5)
    ruler.head.to(.8, .5, r=5)
    s.cam((0, 90, 53, 1.2), (b, 130, 64, 1.24), (s.D, 140, 79, 1.3))

    # a tree in the garden of greatness
    s = f.shot(3, 3, 5)
    s.add(*garden, *court)
    a = s.at(1)
    ruler = s.add(qobad(800, king_at, seated=True, front=(82, -96), back=(-54, -70)))
    note = letter(.62)
    ruler.front.hand.add(note)
    aim(ruler.front, note, 0, 6, .01)
    ruler.head.to(.2, .5, r=9).to(1.4, .5, r=0)
    ruler.talk((1.5, a - .3))
    ruler.back.hold(1.5, -78, -140, .6).hold(a, -54, -70, .6)
    hero, old = s.add(youth(1190, 832, flip=-1)), s.add(old_zal(1330, 814, flip=-1, s=1.1))
    man = s.add(envoy(310, 836, seated=True, s=1.2, front=(40, -80), back=(-30, -66)))
    hero.lean(a - .8, 13, .6)
    note.to(a - .1, .3, o=0)
    ruler.front.hold(a, 60, -64, .5).shake(a + .5, s.D - .6, 7, .4)
    paper = Node(P("M-60 -8L-46 -58H54L60 -8Z", "#fff6de", INK, 1.6) + "".join(P(f"M{-44 + k} {-48 + k * 1.1}h{88 - k * .4}", "none", c, 3) for k, c in ((0, "#c4382f"), (9, "#2b4fa0"), (18, "#2f7a56"), (27, "#d9762b"))) + P("M-92 -6H92L84 12H-84Z", "#a8562a", INK, 1.8), 846, 700, size=1.5)
    s.add(later(paper, a - .1, .3))
    quill = Node(P("M0 4L-5 -50L4 -58L6 2Z", "#7a4a2a", INK, 1.2), size=1.5)
    ruler.front.hand.add(later(quill, a, .2))
    aim(ruler.front, quill, a, 24, .5)
    young = s.add(Node(blossom(0, 0, 330, c="#fff3f0", seed=9), 530, 800, s=.02, o=0, size=1.1))
    young.to(a + .9, .1, o=1).to(a + .9, 2.8, OUT, s=1)
    s.add(Node(None, 530, 660, o=0, glow=[260, "#fff0b088"]).to(a + .9, 1.2, o=1), petals(640, 520, 700, 14, o=0).to(a + 2.6, 1, o=1))
    s.cam((0, 0, 101, 1.4), (a, 0, 69, 1.26), (s.D, -60, 48, 1.18))

    # five elephants
    s = f.shot(3, 5)
    s.add(sky("day"), sun(1280, 170), drift(170, 1, 300, 12), hills, green)
    old = s.add(old_zal(1280, 836, s=1.24, flip=-1))
    s.add(extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 1500, 760, 1.2))
    for i in range(5):
        s.add(turquoise(560 - i * 330, 730 + i % 2 * 14, .7)).walk(0, s.D, x=930 - i * 330)
    s.nodes.remove(old)
    s.add(old)
    guide = s.add(noble(840, 838, 3, s=1.04)).walk(0, s.D * .6, x=1050)
    guide.front.hold(s.D * .6, 76, -140, .5)
    old.front.hold(.8, 60, -196, .7)
    old.back.hold(.8, -62, -190, .7)
    old.head.to(.8, .6, r=-6)
    s.cam((0, -140, 30, 1.12), (s.D, 90, 48, 1.18))

    # towns and villages
    s = f.shot(4, 0, 2)
    s.add(sky("dawn"), sun(300, 200), drift(170, 1, 700, 14), far_hills(None, 420, .35, 38), meadow(560), Node(None, kids=[water(655, 70)]))
    a = s.at(1)
    for i, (x, y, z, n) in enumerate(((330, 630, .52, 3), (690, 620, .48, 2), (1000, 636, .56, 3), (1330, 624, .5, 3), (140, 810, .8, 2), (1200, 800, .84, 3), (560, 780, .6, 2))):
        s.add(grows(town(x, y, z, n, i + 1), .5 + (a - .4) * i / 2.4 if i < 2 else a - .2 + (i - 2) * .55))
    ride = s.add(qobad_rides(-220, 850, s=.76))
    ride.step(0, s.D, x=960, period=.95)
    ride.front.hold(a, 96, -190, .5).hold(a + 1.8, 80, -110, .5)
    follow = s.add(knight(-470, 846, 2, s=.62))
    follow.step(0, s.D, x=640, period=.95)
    s.cam((0, -110, 40, 1.14), (s.D, 80, 23, 1.1))

    # come and eat with me
    s = f.shot(4, 2)
    s.add(sky("gold"), drift(150, 1, 300, 8), hills, meadow(600, *PLAIN), town(330, 650, .6, 3, 2), town(1240, 650, .6, 3, 4))
    s.add(Node(more.carpet(-560, 0, 1120, 130, "#fbf0dc", "#c4382f"), 800, 716, size=.9))
    a = s.at(1)
    ruler = s.add(qobad(800, 726, seated=True, s=1.22, front=(60, -84), back=(-54, -70)))
    s.add(extra(scenes.fruit(0, 0), 690, 800, 1.2), extra(scenes.fruit(0, 0), 960, 800, 1.2), dish(820, 806, s=1.2), extra(scenes.ewer(0, 0), 570, 806, 1.1))
    guests = [s.add(Person(x, y, c, None, h, b, s=z, seated=True, flip=fl, female=h == "veil", hatc="#d9c3b0", motif="#d9c08a", front=(54, -70), back=(-40, -62))) for x, y, c, h, b, z, fl in ((420, 770, "#a88a5a", "veil", None, 1.06, 1), (1180, 770, "#8a5a3c", "cap", "#f7f3ea", 1.06, -1), (270, 826, "#5f7a6a", "cap", "#4a3626", 1.1, 1))]
    ruler.talk((.2, a - .3), (a, s.D - .3))
    loaf = Node(P(cr([(-34, 0), (-20, -13), (20, -13), (34, 0), (20, 11), (-20, 11)], True), "#e0ac62", INK, 1.6) + P("M-16 -6l8 10M-2 -8l8 12M12 -7l6 9", "none", "#8a5a2c", 2), 6, 4, r=70, size=1.6)
    ruler.front.hand.add(loaf)
    ruler.front.hold(.5, 90, -110, .7)
    loaf.to(1.5, .15, o=0)
    guests[1].front.hold(1, 78, -120, .5).hold(2, 26, -114, .6)
    more_ = Node(loaf.art, 6, 4, r=70, o=0, size=1.6)
    guests[1].front.hand.add(more_.to(1.45, .15, o=1))
    beggar = s.add(Person(1760, 836, "#8a7a5a", None, "none", None, s=1.1, flip=-1, motif="#6a5a3a", front=(20, -100)))
    kid = s.add(Person(1880, 838, "#c98f5a", None, "none", None, s=.72, flip=-1, motif="#8a5a2c", front=(20, -100)))
    beggar.walk(a - 1.6, 2, x=1330, pace=.5)
    kid.walk(a - 1.6, 2, x=1450, pace=.4)
    ruler.front.hold(a, 96, -150, .5).hold(a + 1.3, 60, -90, .6)
    ruler.head.to(a, .4, r=-4)
    beggar.front.hold(a + .8, 16, -126, .5)
    beggar.lean(a + .9, 14, .5)
    s.cam((0, -20, 69, 1.26), (a, 60, 40, 1.14), (s.D, 90, 64, 1.24))

    # the green leaf
    s = f.shot(5, 0, 2)
    s.add(sky("dusk"), drift(170, 1, 700, 10), ridge([(-240, 420), (200, 350), (560, 400), (900, 340), (1300, 370), (1860, 330)], .6, 330, 118, [ROCK[1], ROCK[3], ROCK[4]]), meadow(560, "#ead9c0", "#c9c08f"))
    s.add(Node(tales.chenar(420, 740, 640, 5, .08), size=1), rug(760, 720, 760, 110, "#7c1f2c", LAPIS))
    a = s.at(1)
    ruler = s.add(old_qobad(700, 800, seated=True, s=1.24, front=(56, -80), back=(-54, -70)))
    leaf = s.add(Node(leaf_("#6fae5a"), 560, 330, s=1.6, size=2.2).to(.4, a - .2, x=700 + 1.24 * 66, y=676, r=300))
    brown = s.add(later(Node(leaf_("#c9702f"), 700 + 1.24 * 66, 676, s=1.6, r=300, size=2.2), a - .1, 1.6))
    leaf.swing("x", 26, 1.7, 0, .4, a - .4)
    ruler.front.hold(a * .4, 62, -96, .7)
    ruler.head.to(a * .5, .6, r=9)
    for i in range(7):
        x = 260 + i * 130 % 520
        s.add(Node(leaf_(("#c9702f", "#d9a23a")[i % 2]), x, 250 + i * 47 % 120, s=1.1, size=1.5).to(i * .9, 3.4, LINEAR, x=x - 60 + i * 30, y=780 + i % 3 * 22, r=260 - i * 90))
    boy = s.add(kavus(1700, 834, flip=-1))
    boy.walk(a, 2, x=1090, pace=.5)
    boy.front.hold(a + 2, 16, -126, .5)
    boy.lean(a + 2.1, 14, .5).lean(a + 3, 0, .5)
    ruler.back.hold(a, -54, -70, .5)
    ruler.talk((a + .1, a + 1.6))
    s.cam((0, -110, 40, 1.14), (a, 0, 64, 1.24), (s.D, 60, 79, 1.3))

    # down from Mount Alborz
    s = f.shot(5, 2, 4)
    room = [*hall(560, a="#1f6f78", b="#c98f28", night=True), rug(800, 650, 1100, 190, "#7c1f2c", LAPIS), throne_(), candle(1330, 700, 1.1), candle(270, 700, 1.1)]
    s.add(*room)
    a = s.at(1)
    ruler = s.add(old_qobad(800, king_at, seated=True, front=(56, -80), back=(-54, -70)))
    boy = s.add(kavus(1080, 832, s=1.14, flip=-1, seated=True, front=(40, -76), back=(-30, -66)))
    ruler.talk((.2, a - .3), (a, s.D - .3))
    peak = Node(mountain.art, size=1)
    memory = qobad_rides(20, 20, s=.3)
    memory.at["r"] = 18
    memory.step(0, a, x=-160, y=108, period=.9).to(a * .7, .8, r=0)
    memory.at["sx"] = -1
    memory.at["r"] = -18
    s.add(thought(410, 280, peak, memory, t=.4, s=1).to(a - .1, .6, o=0))
    ruler.front.hold(.5, 30, -122, .6).hold(a, 92, -150, .6).hold(a + 2, 104, -118, .6)
    ruler.head.to(.4, .5, r=-6).to(a, .5, r=6)
    boy.front.hold(a + 1.6, 86, -128, .6)
    boy.head.to(a, .5, r=-7).to(a + 2.4, .5, r=6)
    s.cam((0, -60, 48, 1.18), (a, 20, 64, 1.24), (s.D, 100, 113, 1.46))

    # he left the wide world
    s = f.shot(5, 4)
    s.add(*room)
    m = s.D * .3
    s.add(Node(None, 800, 520, glow=[330, "#fff0b088"]).swing("s", .05, 2.6))
    ruler = s.add(old_qobad(800, king_at, seated=True, front=(20, -80), back=(-20, -76)))
    ruler.head.shut(.1)
    ruler.head.to(0, 1, r=7)
    ruler.to(m, 1.6, o=0)
    s.add(later(Node(crown(0, 0, 1.5), 800, 684, size=1.6, kids=[Node(None, 0, -14, glow=[120, "#ffe9a088"]).swing("s", .1, 2)]), m + .5, 1.2))
    s.add(Node(None, 800, 560, o=0, dust=dict(n=30, box=[-60, -80, 60, 90], vy=-80, sway=20, life=2, size=[2, 4.5], colors=["#ffe9a0", "#ffffff"])).to(m, .6, o=1).to(m + 2, 1, o=0))
    s.add(Node(leaf_("#c9702f"), 980, 200, s=1.6, size=2.2).to(m, 3, x=890, y=812, r=220).swing("x", 30, 1.7, 0, m, m + 2.8))
    boy = s.add(kavus(1080, 832, s=1.14, flip=-1, seated=True, front=(20, -132), back=(4, -126)))
    boy.head.to(.4, .9, r=15)
    boy.lean(.4, 7, 1)
    s.wash("#101a3c", (0, 0), (m, 0), (s.D, .26))
    s.cam((0, 60, 89, 1.34), (s.D, 20, 16, 1.08))
    return f
