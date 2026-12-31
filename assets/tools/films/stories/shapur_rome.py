"""Shapur in Rome, and the maid who saved him."""
from cast import *
from sets import *
from stage import Film
from bahram_crown import chain, priest
from cobbler import keeper
from lonbak import CUP, bricks, front

HIDE = "#a69a8d"


def shapur(x, y, **k):
    return Person(x, y, "#8a2433", "#2f7a56", "crown", "#241914", **{"motif": "#f0d078", "s": 1.14, **k})


def merchant(x, y, **k):
    """Shapur in the clothes of a merchant."""
    return Person(x, y, "#5d5a8a", "#c98f28", "turban", "#241914", **{"hatc": "#2f7a56", "s": 1.12, **k})


def freed(x, y, **k):
    """Shapur after his flight, in poor clothes."""
    return Person(x, y, "#a69a8d", "#7d7268", "none", "#241914", **{"motif": "#5a4a40", "sash": "#5a3620", "s": 1.12, **k})


def caesar(x, y, **k):
    return Person(x, y, "#f3efe2", "#7a559c", "diadem", "#8a5a3c", **{"motif": "#d9a93a", "sash": "#c4382f", "s": 1.14, **k})


def maid(x, y, **k):
    """Delafruz."""
    return Person(x, y, "#1f6f78", "#f0c25a", "veil", None, True, **{"hatc": "#c4382f", "motif": "#fbf0dc", "step": 14, "s": 1.06, "front": (30, -108), "back": (-24, -104), **k})


def gardener(x, y, **k):
    return Person(x, y, "#4f7d2a", "#c9a06f", "cap", "#8d8478", **{"hatc": "#c98f28", "s": 1.06, **k})


def roman(x, y, n=0, **k):
    return soldier(x, y, **{"n": (0, 3)[n % 2], "beard": None, "s": 1.06, **k})


def sewn(x, y, **k):
    """Shapur sewn into the donkey's skin; .hide_ is the skin."""
    p = freed(x, y, **{"seated": True, "s": 1.16, "front": (24, -66), "back": (-20, -62), **k})
    coat = P(cr([(-70, 4), (-66, -40), (-50, -96), (-34, -136), (0, -146), (36, -136), (54, -96), (74, -40), (80, 4), (0, 12)], True), HIDE, INK, 2) + P(cr([(4, -140), (12, -96), (2, -50), (8, 6)]), "none", "#5a4a40", 2.4) + "".join(P(f"M{-8 + (i % 2) * 3} {-126 + i * 14}l22 7", "none", INK, 2.2) for i in range(9)) + "".join(P(f"M{x_} {y_}q3 8 -2 14", "none", "#8a7f74", 1.5) for x_, y_ in ((-44, -84), (-34, -52), (-54, -26), (-20, -98), (36, -96), (48, -56), (30, -30), (60, -24), (-28, -20)))
    ears = "".join(P(rib([(q * 14, -64), (q * 28, -100), (q * 22, -132)], [9, 13, 0]), HIDE, INK, 1.5) + P(rib([(q * 16, -72), (q * 27, -100), (q * 22, -120)], [3, 6, 0]), "#e39f8f", "none", 0) for q in (-1, 1))
    hood = P(cr([(-27, -8), (-26, -48), (-14, -70), (4, -76), (22, -68), (28, -46), (24, -56), (4, -64), (-12, -56), (-18, -36), (-18, -2)], True), HIDE, INK, 1.6)
    p.hide_ = Node(coat, size=1.4)
    p.hood = Node(ears + hood, size=1.7)
    p.hold.add(p.hide_)
    p.hold.kids.append(p.hold.kids.pop(p.hold.kids.index(p.head)))
    p.head.add(p.hood)
    return p


def cell(night=True):
    """A dark little room with a barred window; .door opens on the right."""
    o = bricks(L, T, WIDE, 700, "#6d6784", "#4a4560", 70, 36)
    d = archp(520, 380, 130, 180)
    o += P(d, lg("#101f52", "#3a68b5") if night else lg("#6d9bd6", "#f9ecc4"), INK, 8) + (C(612, 270, 15, "#f6e7b0") if night else "") + "".join(P(f"M{x} 384V{222 if x != 585 else 196}", "none", INK, 9) + P(f"M{x} 384V{222 if x != 585 else 196}", "none", "#8793a3", 5) for x in (552, 585, 618)) + P(d, "none", "#3a3548", 8)
    o += P(archp(1180, 570, 170, 330), lg("#f0c878", "#c98f4a"), "#2a2438", 10)
    floor = rect(L, 570, WIDE, T + HIGH - 570, "#57516b", INK, 2) + "".join(P(f"M{L} {570 + 40 * i}H{L + WIDE}", "none", "#3a3548", 1.6) for i in range(1, 12)) + "".join(P(f"M{L + i * 120 + (r % 2) * 60} {570 + 40 * r}v40", "none", "#3a3548", 1.6) for r in range(11) for i in range(18))
    straw = "".join(P(f"M{560 + (i * 37) % 420} {800 + (i * 13) % 40}l{26 - (i * 7) % 50} {-9 + (i * 5) % 14}", "none", ("#d9b45a", "#b98f3a")[i % 2], 3) for i in range(90))
    leaf = P(archp(0, 0, 160, 320), "#4a3020", INK, 2.4) + "".join(rect(6, q, 148, 14, "#8793a3", INK, 1.2) for q in (-70, -230)) + rect(118, -160, 26, 34, "#8793a3", INK, 1.4) + C(131, -146, 4.5, INK)
    door = Node(leaf, 1185, 570, size=1.1, depth=.95)
    return [Node(o, depth=.95, size=.75), door, Node(floor, depth=.95, size=.75), Node(straw, size=1)], door


def column(x, y=600, h=560):
    return P(f"M{x - 34} {y}L{x - 28} {y - h}H{x + 28}L{x + 34} {y}Z", "#fbf6ea", INK, 1.8) + "".join(P(f"M{x + q} {y - 6}L{x + q * .85} {y - h}", "none", "#cbbfa6", 2) for q in (-18, -6, 6, 18)) + rect(x - 48, y - 6, 96, 22, "#f3e2c2", INK, 1.6) + rect(x - 46, y - h - 10, 92, 24, GOLD, INK, 1.6)


def rome():
    return [*hall(560, a="#7a559c", b="#c98f28", bg="#f7f0e2", windows=(180, 1420)), Node(column(480) + column(1120), depth=.85, size=.9)]


KEY = C(0, 0, 13, "none", INK, 9) + C(0, 0, 13, "none", GOLD, 5) + P("M0 13V52M0 50H14M0 38H12", "none", INK, 9) + P("M0 13V52M0 50H14M0 38H12", "none", GOLD, 5)
SEAL = P(cr([(-28, -6), (-20, -26), (2, -30), (24, -22), (30, 2), (20, 24), (-4, 29), (-24, 20)], True), "#b0643a", INK, 1.8) + shamseh(0, 0, 17, 10) + C(0, 0, 20, "none", "#7a3b22", 2)
JUG = P(cr([(-22, 0), (-32, -26), (-17, -52), (-18, -68), (20, -70), (16, -52), (30, -26), (20, 0)], True), "#fbf0dc", INK, 1.7) + P(cr([(-18, -58), (-42, -46), (-30, -20)]), "none", INK, 6) + P(cr([(-18, -58), (-42, -46), (-30, -20)]), "none", "#fbf0dc", 3) + P("M-28 -30Q0 -22 27 -30", "none", "#c4382f", 3)
SPADE = P("M0 -90V70", "none", INK, 8) + P("M0 -90V70", "none", "#a8743f", 5) + P("M-18 66H18V100Q0 122 -18 100Z", "#8793a3", INK, 1.6)


def film():
    f = Film("shapur-rome", "#1c2350")

    # the astrologers warn
    s = f.shot(0, 0, 1.45)
    s.add(*hall(560, a="#2b4fa0", b="#d9762b"))
    s.add(rug(), seat(980, 742, "#1f6f78", s=1.2))
    a = s.at(1)
    ruler = s.add(shapur(980, 697, s=1.18, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    s.add(thought(980, 262, portrait("diadem", "#8a5a3c", s=1.1), t=.5, s=.85).to(a, .6, o=0))
    ruler.talk((.6, a - .4))
    ruler.front.hold(.6, 100, -140, .5).hold(a, 56, -80, .5)
    wise = [s.add(priest(330, 806)), s.add(noble(500, 830, 2, s=1.1))]
    wise[1].front.hand.add(Node(C(0, 0, 34, GOLD, INK, 2) + shamseh(0, 0, 26, 12) + C(0, -40, 7, "none", INK, 3), 4, 18, size=1.6))
    for i, p in enumerate(wise):
        p.front.hold(a - .2, 90, -160, .4)
        p.back.hold(a, -60, -170, .4).shake(a + .4, s.D, 16, .5)
        p.talk((a + i * .8, s.D))
        p.head.swing("r", 7, .9, 0, a, s.D)
    s.cam((0, 40, 60, 1.16), (a, 0, 60, 1.16), (s.D, -60, 90, 1.28))

    # a merchant on the road to Rome
    s = f.shot(0, 1.45, 2)
    s.add(sky("gold"), sun(300, 180), drift(170, 1, 500, 10), far_hills([ROCK[1], ROCK[3]], 420, .3, 101))
    s.add(Node(more.castle(1150, 680, 460, 330, more.PU, more.OR) + column(1080, 690, 300) + column(1680, 690, 300), depth=.8, size=.9), meadow(660, *SAND, step=120))
    herd = [s.add(camel(-60 - i * 330, 838, 1.05, 1, c)) for i, c in enumerate(("#c4382f", "#2b4fa0"))]
    man = s.add(merchant(180, 840))
    man.walk(0, s.D, x=880, pace=.55)
    man.front.hold(.1, 60, -120, .1)
    for i, c in enumerate(herd):
        c.walk(0, s.D, x=640 - i * 330)
    s.cam((0, -120, 70, 1.2), (s.D, 80, 70, 1.2))

    # dinner with Caesar
    s = f.shot(0, 2, 5)
    s.add(*rome())
    a, b = s.at(1), s.at(2)
    boss = s.add(caesar(800, 800, seated=True, s=1.16, front=(60, -100), back=(-50, -90)))
    guest = s.add(merchant(1080, 800, seated=True, flip=-1, front=(50, -100), back=(-40, -90)))
    spy = s.add(Person(560, 800, "#2f7a56", "#e39f8f", "turban", "#4a3626", s=1.1, seated=True, hatc="#d9762b", front=(50, -100), back=(-40, -90)))
    lord = s.add(noble(330, 800, 5, s=1.06, seated=True, front=(50, -100)))
    table = P("M190 742H1240L1270 838H160Z", "#fbf6ea", INK, 2) + P("M190 742H1240L1244 758H186Z", "#c4382f", GOLD, 3) + vine(190, 802, 1240, 802, 13, "#7a559c", 80)
    s.add(Node(table + scenes.fruit(450, 742, 1.1) + scenes.ewer(690, 752, 1) + scenes.fruit(940, 742, 1.1) + "".join(P(cr([(X - 26, 750), (X - 14, 736), (X + 14, 736), (X + 26, 750), (X, 756)], True), "#e8b565", INK, 1.3) for X in (580, 1130, 250)), size=1.1))
    for p in (boss, guest):
        p.front.hand.add(Node(CUP, 0, 4, size=1.5))
    boss.talk((.3, a - .2))
    boss.front.hold(.4, 90, -150, .5).hold(1.6, 60, -100, .5)
    guest.front.hold(1, 80, -150, .5).hold(2, 18, -112, .4).hold(a, 60, -100, .5)
    spy.head.to(a - .6, .4, r=-6)
    spy.lean(a, 13, .5).lean(b - .4, 0, .4)
    spy.to(a, .5, x=640)
    spy.front.hold(a + .3, 60, -146, .4)
    spy.talk((a + .4, b - .3))
    s.add(thought(1080, 330, portrait("crown", s=1.1), t=a + .8, s=.8).to(b, .4, o=0))
    boss.head.to(a + .5, .4, r=-8).to(b - .5, .3, r=4)
    boss.front.hold(b - .4, 104, -170, .3)
    runs = s.add(merchant(1330, 836, o=0).to(b, .2, o=1))
    guest.hide(b, .2)
    runs.walk(b, .5, x=1400, pace=.3)
    for i, x in enumerate((1290, 1510)):
        g = s.add(roman(x + 460 * (1 if i else -.2), 842, i, flip=-1 if i else 1, o=0).to(b - .1, .2, o=1))
        g.walk(b, .7, x=x, pace=.25)
        g.front.hold(b + .5, 76, -140, .3)
        g.back.hand.add(spear(200))
    runs.front.hold(b + .7, 40, -190, .3).hold(b + 1.6, 10, -110, .4)
    runs.back.hold(b + .7, -40, -186, .3).hold(b + 1.6, -4, -108, .4)
    runs.hold.swing("r", 5, .4, 0, b + .7, b + 1.7)
    s.cam((0, 0, 60, 1.16), (a, -60, 90, 1.28), (b - .2, 0, 70, 1.2), (s.D, 330, 105, 1.34))

    # in the donkey's skin
    s = f.shot(0, 5)
    layers, door = cell()
    s.add(*layers)
    a = s.at(1)
    door.at["sx"] = .16
    man = s.add(sewn(720, 830))
    man.head.to(.3, .6, r=8)
    man.hold.swing("r", 3, .7, 0, .3, a - 1)
    tailor = s.add(roman(520, 834, 0))
    tailor.front.hand.add(Node(P("M0 0L10 -34", "none", "#dfe7ee", 4) + P("M8 -30q30 -20 60 6", "none", "#fbf6ea", 2), size=1.6).to(a - 1.6, .2, o=0))
    tailor.lean(.1, 12, .3).lean(a - 1.6, 0, .4)
    tailor.front.hold(.1, 100, -100, .3).shake(.4, a - 1.8, 16, .6)
    tailor.turn(a - 1.2, 1)
    tailor.walk(a - 1.1, 1.8, x=1500, pace=.36)
    boss = s.add(caesar(1010, 826, flip=-1))
    girl = s.add(maid(1230, 826, flip=-1))
    s.nodes.remove(tailor)
    s.nodes.insert(len(layers), tailor)
    boss.front.hold(.3, 80, -120, .5).hold(a, 96, -160, .5).shake(a + .5, s.D, 9, .6)
    boss.talk((a, s.D - .4))
    boss.back.hand.add(Node(KEY, 0, 2, size=1.8).to(a - .5, .1, o=0))
    boss.back.hold(a - 1.6, -96, -120, .5).hold(a, -46, -100, .4)
    girl.front.hold(a - 1.4, 80, -124, .5).hold(a, 34, -120, .5)
    girl.front.hand.add(Node(KEY, 0, 2, size=1.8, o=0).to(a - .5, .1, o=1))
    girl.head.to(a, .5, r=12)
    s.wash("#101a4a", (0, .1), (s.D, .18))
    s.cam((0, -100, 80, 1.24), (a, 60, 65, 1.18), (s.D, 90, 105, 1.34))

    # Iran burns
    s = f.shot(1)
    s.add(sky("red"), drift(170, 1.2, 300, 14, c="#5a4560", c2="#2a1a30"), far_hills([ROCK[2], ROCK[0]], 420, .35, 103))
    s.add(Node(more.castle(150, 690, 330, 260, more.TE, more.OR) + more.house(620, 680, 220, 170) + more.house(1230, 690, 260, 190), depth=.85, size=.9))
    s.add(fire(310, 440, 260, 230, 9, 2, 32, depth=.85), fire(730, 540, 170, 180, 7, 5, 30, depth=.85), fire(1360, 530, 190, 190, 7, 8, 30, depth=.85), sparks(760, 540, 1300, 360, 50))
    s.add(meadow(680, "#b9a07a", "#8f7a5c", step=130))
    for i in range(4):
        k = s.add(knight(-420 - i * 190, 800 + i % 2 * 30, (0, 3)[i % 2], s=.6, beard=None))
        k.front.hand.add(spear(210))
        k.step(0, s.D, x=430 - i * 190, period=.7)
    lead = s.add(Horse(-160, 852, .74, 1, "#2b2630", "#7a559c", "#0f0c14", robe="#7a559c", trousers="#f3efe2", hat="diadem", beard="#8a5a3c"))
    lead.step(0, s.D, x=690, period=.7)
    lead.front.hold(.3, 124, -190, .5)
    for i, x in enumerate((960, 1080, 1180, 1280)):
        p = s.add((noble, lady, noble, lady)[i](x, 824 + i % 2 * 14, i, s=(1, 1, .66, 1)[i]))
        p.walk(0, s.D, x=x + 420, pace=.32)
        p.head.at["r"] = 8
    s.cam((0, -60, 60, 1.16), (s.D, 80, 80, 1.24))

    # who are you?
    s = f.shot(2, 0, 3)
    layers, door = cell()
    s.add(*layers)
    a, b = s.at(1), s.at(2)
    door.to(.2, .6, sx=.16)
    s.add(candle(420, 760, 1))
    man = s.add(sewn(640, 830))
    man.head.at["r"] = 13
    girl = s.add(maid(1250, 640, s=.92, flip=-1, o=0).to(.6, .3, o=1))
    girl.walk(.8, 1.6, x=930, y=828, s=1.1)
    girl.front.hand.add(Node(P(cr([(-26, 0), (-14, -15), (14, -15), (26, 0), (0, 7)], True), "#e8b565", INK, 1.4), 0, 6, size=1.7))
    girl.head.to(a, .5, r=12)
    girl.back.hold(a, 20, -146, .5)
    girl.front.hold(a, 74, -110, .5)
    girl.talk((b, b + 1.8))
    girl.lean(b, 9, .5)
    man.head.to(b - .3, .6, r=-7)
    man.talk((b + 2, s.D - .4))
    s.add(thought(640, 330, portrait("crown", s=1.1), t=b + 2, s=.95))
    girl.lean(b + 3, -8, .3).lean(b + 4, 0, .4)
    girl.back.hold(b + 3, -50, -170, .3)
    s.cam((0, 60, 50, 1.14), (a, 0, 70, 1.2), (s.D, -20, 120, 1.4))

    # warm milk
    s = f.shot(2, 3, 4)
    layers, door = cell()
    s.add(*layers)
    day, _ = cell(False)
    light = s.add(day[0])
    light.at["o"] = 0
    s.nodes.remove(light)
    s.nodes.insert(1, light)
    n = 4
    e = s.D * .62
    for i in range(n):
        light.to(.3 + i * e / n, .5, o=1).to(.3 + (i + .5) * e / n, .5, o=0)
    light.to(e, .5, o=1)
    man = s.add(sewn(700, 830))
    girl = s.add(maid(930, 828, s=1.1, flip=-1))
    jug = Node(JUG, 0, 30, size=1.6, r=0)
    girl.front.hand.add(jug)
    girl.front.hold(.1, 96, -196, .4)
    jug.to(.3, .5, r=96).to(e, .4, r=0)
    milk = P(rib([(0, 0), (-9, 40), (-10, 100)], [6, 9, 12]), "#fffdf6", "#cbbfa6", 1.4)
    s.add(Node(milk, 770, 640, size=1.4, o=0, wave=[4, .8, .6, 0, 1, 1]).to(.8, .2, o=1).to(e, .2, o=0))
    s.add(Node(P(cr([(-120, 0), (-50, -9), (70, -8), (130, 2), (40, 12), (-70, 11)], True), "#fffdf6", "#cbbfa6", 1.4), 720, 842, sx=.1, size=1).to(1, e, sx=1.2))
    man.hold.swing("r", 3.4, .6, 0, e, e + 1.8)
    man.head.to(e, .3, r=-8).to(e + 2, .5, r=0)
    man.hood.to(e + .9, .7, IN, r=60, y=40, o=0)
    man.hide_.to(e + 1.3, 1, IN, y=96, sy=.32)
    man.front.hold(e + 1.6, 60, -170, .6).hold(e + 2.8, 76, -130, .5)
    man.back.hold(e + 1.6, -50, -160, .6).hold(e + 2.8, -20, -70, .5)
    girl.front.hold(e + .3, 40, -120, .4).hold(e + 2.7, 84, -120, .5)
    girl.back.hold(e + 1.6, -56, -186, .4)
    s.cam((0, 40, 80, 1.24), (e, 0, 105, 1.34), (s.D, 0, 130, 1.44))

    # the flight
    s = f.shot(2, 4)
    s.add(sky("night"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["gold"])), depth=.15, size=.3, o=0).to(s.D * .5, 2, o=1), twinkle(26).to(s.D * .5, 1.5, o=0))
    s.add(Node(far_hills(None, 420, 1, 105).art, 0, 0, depth=.35, size=.75).to(0, s.D, LINEAR, x=-160))
    city = more.castle(300, 690, 420, 300, more.PU, more.OR) + column(240, 700, 280) + column(800, 700, 280)
    s.add(Node(city, depth=.8, size=.9).to(s.D * .28, s.D * .5, IN, x=-1500))
    s.add(meadow(660, "#b9c79a", "#8fa878", step=90))
    trees_ = cypress(0, 0, 330) + blossom(330, 0, 330, seed=6) + cypress(900, 0, 300) + blossom(1400, 0, 360, seed=12) + cypress(1900, 0, 340)
    s.add(Node(trees_, 1500, 730, size=.9).to(s.D * .3, s.D * .7, LINEAR, x=-900))
    rides = [Horse(620, 822, .74, 1, "#8a5a3c", "#2f7a56", "#3b2016", robe="#1f6f78", trousers="#f0c25a", hat="veil", hatc="#c4382f", female=True, motif="#fbf0dc"), Horse(990, 852, .78, 1, "#2b2630", "#c4382f", "#0f0c14", robe="#7d7268", trousers="#5a3620", hat="none", beard="#241914")]
    m = s.D * .26
    for i, h in enumerate(rides):
        s.add(h)
        h.rider.at["o"] = 0
        h.rider.to(m, .3, o=1)
        h.gallop(m + .4, s.D - m, x=(590, 930)[i], period=.5)
    girl, man = s.add(maid(200, 836), freed(80, 840))
    girl.walk(.9, m - 1.1, x=600, pace=.4)
    man.walk(.6, m - .8, x=960, pace=.36)
    girl.front.hold(.2, 90, -130, .4)
    girl.talk((.3, m - .8))
    man.hide(m, .3)
    girl.hide(m, .3)
    rides[0].hold.add(Node(more.box(0, 0, 90, 50, "#7a3b22"), -96, -50, size=1.1))
    rides[1].front.hand.add(spear(220))
    rides[1].front.hold(m, 80, -190, .4)
    s.add(dustcloud(760, 846, 700, o=0).to(m + .6, .4, o=1))
    s.cam((0, -160, 65, 1.18), (m, -120, 65, 1.18), (s.D, 0, 65, 1.18))

    # the gardener
    s = f.shot(3, 0, 4)
    s.add(sky("dusk"), drift(170, 1, 500, 9), far_hills(None, 410, .35, 106), meadow(640, "#c9dca0", "#94b878"))
    s.add(trees(("blossom", 1180, 740, 420), ("cypress", 1340, 750, 420), ("blossom", 1480, 750, 380), ("cypress", 130, 740, 380)))
    house = s.add(front(700, 712, 500, 360))
    a, b, c = s.at(1), s.at(2), s.at(3)
    man, girl = s.add(freed(260, 830)), s.add(maid(130, 826))
    man.walk(0, .8, x=560, pace=.35)
    girl.walk(0, .8, x=420, pace=.35)
    man.front.hold(.8, 84, -176, .2).shake(1, a - .8, 20, .28)
    house.open(a - .9)
    host = s.add(gardener(710, 732, s=.96, flip=-1, o=0).to(a - .7, .3, o=1))
    host.walk(a - .4, .8, x=830, y=830, s=1.08, pace=.35)
    host.front.hold(a, 76, -140, .4)
    man.front.hold(a, 70, -140, .4)
    man.talk((a, b + .8))
    host.front.hold(c - .2, 26, -152, .4)
    host.back.hold(c - .2, 8, -146, .4)
    host.head.to(c - .2, .5, r=15)
    host.talk((c, s.D - .4))
    host.hold.swing("r", 2, .6, 0, c, s.D)
    s.add(Node(None, 806, 610, dust=dict(n=5, box=[-10, 0, 14, 4], vy=60, life=1, size=[3, 4.6], colors=["#8fc4e8"]), o=0).to(c, .3, o=1))
    man.back.hold(c + 1, 20, -140, .5)
    girl.front.hold(c + .6, 26, -140, .5)
    s.cam((0, -160, 70, 1.2), (a, -120, 80, 1.24), (s.D, -120, 130, 1.46))

    # the ring in clay
    s = f.shot(3, 4)
    s.add(*hall(560, a="#1f6f78", b="#c98f28", bg="#f6e7cc", arch=(1180, 280, 400), windows=(180,)))
    a = s.at(1)
    s.add(rug(800, 660, 1000, 180), candle(620, 640, .9), candle(980, 640, .9))
    old = s.add(priest(980, 830, s=1.18, flip=-1))
    host = s.add(gardener(-80, 832, s=1.12))
    host.walk(0, 1.5, x=690, pace=.36)
    host.front.hand.add(Node(SEAL, 6, 10, size=1.8).to(a - .5, .1, o=0))
    host.front.hold(.1, 60, -120, .1).hold(1.4, 104, -140, .5).hold(a, 40, -110, .5)
    host.talk((1.2, a - .8))
    old.front.hold(a - 1.1, 90, -140, .5).hold(a - .2, 60, -166, .4)
    old.front.hand.add(Node(SEAL, 6, 10, size=1.8, o=0).to(a - .5, .1, o=1))
    old.back.hold(a + .6, 34, -196, .5)
    old.head.to(a + .6, .4, r=-8)
    old.talk((a + .3, s.D - .3))
    old.hold.swing("y", -4, .5, 0, a + .8, s.D)
    s.add(thought(980, 340, portrait("crown", s=1.1), t=a, s=1), Node(None, 930, 620, glow=[260, "#ffe9a077"], o=0).to(a, .6, o=1))
    s.cam((0, -60, 65, 1.18), (s.D, 60, 120, 1.4))

    # the dark night
    s = f.shot(4, 0, 3)
    s.add(sky("night"), twinkle(30), moonlight(260, 170), far_hills(more.NIGHT, 420, .35, 108), meadow(640, "#7fa58c", "#55806c"))
    s.add(Node(more.tent(1290, 750, 1.5, more.PU, more.YE), size=1), trees(("cypress", 150, 740, 400), ("cypress", 420, 700, 300)))
    a, b = s.at(1), s.at(2)
    s.add(rug(1080, 770, 460, 70), candle(1180, 790, .8))
    boss = s.add(caesar(1080, 826, seated=True, flip=-1, front=(50, -90)))
    boss.front.hand.add(Node(CUP, 0, 4, size=1.5).to(b + .8, .2, o=0))
    for t in (a - 1.4, a + .6, a + 2.6):
        boss.front.hold(t, 20, -112, .4).hold(t + 1, 70, -110, .5)
    boss.talk((a, a + .5), (a + 1.7, a + 2.5))
    guards = [s.add(roman(x, 790, i, flip=-1, s=1)) for i, x in enumerate((900, 1400))]
    guards[0].head.to(1, 1, r=14)
    guards[0].head.shut(1.4, b + .2)
    men = [s.add(soldier(-100 - i * 105, 800 + i % 3 * 18, (1, 2, 4)[i % 3], s=1, beard="#241914")) for i in range(6)]
    chief_ = s.add(shapur(-60, 838))
    chief_.front.hand.add(blade(165, 1.1).to(b + 1.6, .2, o=0))
    for i, m in enumerate((*men, chief_)):
        x = m.at["x"]
        m.walk(.2, a - .4, x=x + 580, pace=.8)
        m.lean(.2, 7, .4)
        if m is not chief_:
            m.front.hand.add(spear(200))
            m.front.hold(b - .1, 60, -230, .3)
        m.walk(b, .9, x=x + (830 if m is not chief_ else 960), pace=.24)
    chief_.front.hold(b - .2, 50, -240, .3).hold(b + .8, 100, -150, .3).hold(b + 2, 90, -140, .4)
    s.add(flash(b + .1, .4, "#f0d078"))
    boss.lean(b + .2, -12, .3).lean(b + 2, 14, .6)
    boss.front.hold(b + .3, 60, -190, .3).hold(b + 2, 14, -80, .5)
    boss.back.hold(b + .3, -60, -186, .3).hold(b + 2, 0, -78, .5)
    boss.hold.add(Node(chain(60, 10), -12, -76, size=1.4, o=0).to(b + 2.4, .2, o=1))
    for i, g in enumerate(guards):
        g.turn(b + .4, 1)
        g.walk(b + .5, 1.4, x=2100, pace=.24)
    s.cam((0, -120, 60, 1.16), (a, 160, 80, 1.24), (b, 40, 60, 1.16), (s.D, 160, 115, 1.38))

    # a tree for every tree
    s = f.shot(4, 3)
    s.add(sky("day"), sun(1300, 170), drift(170, 1, 400, 10), far_hills(None, 410, .35, 109), Node(more.castle(-80, 690, 360, 280, more.TE, more.OR), depth=.8, size=.9), meadow(640))
    h = s.D * .36
    ruler = s.add(shapur(420, 828))
    boss = s.add(caesar(800, 830))
    boss.turn(0.01, -1)
    ruler.talk((.2, h))
    ruler.front.hold(.2, 90, -150, .4).hold(h, 100, -170, .5)
    for i, (x, c) in enumerate(((560, "#7a3b22"), (650, "#1f6f78"))):
        s.add(extra(more.box(0, 0, 110, 62, c), x, 800 + i * 46, 1, o=0).to(.8 + i * .5, .3, o=1))
    boss.front.hold(.4, 90, -110, .4).hold(h - .6, 40, -110, .4)
    boss.nod(1.2, 14)
    boss.turn(h - .3, 1)
    boss.front.hand.add(Node(SPADE, size=1.4, r=0, o=0).to(h - .3, .2, o=1))
    step = (s.D - h - .8) / 3
    for i in range(3):
        t, x = h + i * step, 960 + i * 190
        boss.walk(t, step * .3, x=x - 110, pace=.35)
        boss.front.hold(t + step * .3, 76, -150, step * .15).hold(t + step * .5, 84, -96, step * .15)
        boss.lean(t + step * .3, 0, .2).lean(t + step * .5, 10, step * .15).lean(t + step * .8, 0, step * .15)
        tree = blossom(0, 0, 190, seed=5 + i) if i % 2 == 0 else cypress(0, 0, 200)
        s.add(Node(tree, x, 836, s=.05, o=0, size=1.2).to(t + step * .6, .1, o=1).to(t + step * .6, 1.4, OUT, s=1))
    guard = s.add(keeper(300, 836))
    guard.front.hand.add(spear(220))
    s.cam((0, -120, 80, 1.24), (h, 60, 65, 1.18), (s.D, 130, 65, 1.18))

    # she who lights the heart
    s = f.shot(5)
    s.add(*hall(560, a="#2b4fa0", b="#d9762b"))
    s.add(rug(), seat(720, 742, "#1f6f78", s=1.16), seat(960, 742, "#8a2433", s=1.16))
    a = s.at(1)
    ruler = s.add(shapur(720, 698, s=1.16, seated=True, front=(56, -80), back=(-54, -70)))
    girl = s.add(maid(960, 698, s=1.12, seated=True, flip=-1, front=(40, -70), back=(-40, -66)))
    ruler.talk((.4, 3))
    ruler.front.hold(.3, 96, -140, .5).hold(a - .4, 56, -80, .5)
    s.add(Node(crown(0, 0, 1.1), 962, 330, o=0, size=1.6).to(.8, .4, o=1).to(1, 1.6, y=698 - 210 * 1.12))
    s.add(Node(None, 960, 480, glow=[230, "#ffe9a099"], o=0).to(1.6, 1, o=1))
    s.add(candle(560, 700, 1.1), candle(1130, 700, 1.1))
    for i, x in enumerate((160, 280, 400, 1500)):
        p = s.add((noble, lady)[i % 2](x, 806 + i % 2 * 20, i, s=1.02, flip=1 if x < 800 else -1))
        p.lean(2.6 + i * .1, 14, .5).lean(3.8 + i * .1, 0, .5)
    host = s.add(gardener(1230, 834, flip=-1))
    helper = s.add(noble(1860, 836, 3, s=1.04, flip=-1))
    helper.front.hold(.1, 50, -120, .1)
    helper.back.hold(.1, 20, -112, .1)
    box_ = Node(more.box(0, 0, 100, 58, "#7a3b22"), 50, -92, size=1.3)
    helper.hold.kids.insert(3, box_)
    helper.walk(a - 1.2, 1.8, x=1400, pace=.35)
    host.lean(a + .8, 16, .5).lean(a + 1.8, 0, .4)
    host.turn(a + .5, 1)
    host.front.hold(a + .6, 80, -110, .5)
    ruler.back.hold(a, -70, -120, .5)
    s.add(petals(800, 200, 1500, 34))
    s.cam((0, 40, 105, 1.34), (a, 60, 80, 1.24), (s.D, 0, 50, 1.14))
    return f
