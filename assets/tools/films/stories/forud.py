"""Forud, the brother of Kay Khosrow."""
from cast import *
from sets import *
from stage import Film
from bizhan import khosrow
from manuchehr import aim, later
from siavash_fire import siavash


def forud(x, y, **k):
    return Person(x, y, "#2b4fa0", "#c4382f", "diadem", None, **{"s": 1.06, "motif": "#f0d078", "front": (30, -108), "back": (-26, -104), **k})


def jarireh(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "veil", female=True, **{"hatc": "#fbf0dc", "motif": "#fbf0dc", "step": 14, "s": 1.06, "front": (28, -108), "back": (-24, -104), **k})


def tokhar(x, y, **k):
    return Person(x, y, "#5b6b3a", "#7a559c", "cap", "#8d8478", **{"hatc": "#7a3b22", "s": 1.04, "front": (30, -108), **k})


def tus(x, y, **k):
    """Tus, the proud commander."""
    return Person(x, y, "#7c1f2c", "#c98f28", "helmet", "#4a3626", **{"s": 1.16, "motif": "#fbf0dc", "front": (34, -108), "back": (-28, -102), **k})


def tus_rides(x, y, **k):
    return Horse(x, y, **{"s": .78, "col": "#e9e2d6", "cloth": "#2b4fa0", "mane": "#b9ada0", "robe": "#c98f28", "trousers": "#7c1f2c", "hat": "helmet", "beard": "#4a3626", "motif": "#fbf0dc", **k})


def bahram(x, y, **k):
    return Person(x, y, "#1f6f78", "#e39f8f", "helmet", "#241914", **{"s": 1.08, "front": (30, -108), "back": (-26, -104), **k})


def bahram_rides(x, y, **k):
    return Horse(x, y, **{"s": .7, "col": "#5c6a80", "cloth": "#d9762b", "mane": "#2b3344", "robe": "#e39f8f", "trousers": "#1f6f78", "hat": "helmet", "beard": "#241914", **k})


def heights():
    """The castle of Kalat on its mountain: a ledge on the left, the plain far below on the right."""
    cliff = rocks([(-240, 690), (100, 660), (420, 670), (720, 660), (880, 760), (1010, 880)], 420, 112, [ROCK[0], ROCK[2], ROCK[4]], 5)
    top = P(cr([(L, 560), (100, 572), (400, 566), (660, 580), (800, 630), (780, 680), (560, 662), (300, 676), (60, 664), (L, 680)], True), lg("#cfe2b4", "#9dc08c"), INK, 1.8) + field(L + 10, 600, 760, 656, 60, .8)
    return [far_hills(None, 470, .3, 15), meadow(690, "#dcd6a4", "#b9b479", depth=.7), Node(more.castle(-60, 590, 300, 270, more.TE, more.RD), size=1), Node(cliff + top, size=.85)]


def hosts(s, flags=((1130, "#c4382f"), (1250, "#f0c25a"), (1370, "#2f7a56"), (1490, "#7a559c"))):
    """The army in the plain, with its flags."""
    out = [s.add(flag(x, 770, 270, c, seed=i, w=80, depth=.8)) for i, (x, c) in enumerate(flags)]
    for i in range(5):
        s.add(knight(1090 + i * 112, 800 + i % 2 * 16, i, s=.36, flip=-1, depth=.8))
    return out


def mirrored(nodes):
    """The same place, seen from the other side."""
    return [Node(n.art, 1600 - n.at["x"], n.at["y"], sx=-1, depth=n.depth, size=n.size) for n in nodes]


def slope(gate=True):
    """The way up to the castle: its gate on the left, the path coming up from the right."""
    way = [(L, 640), (330, 640), (620, 690), (900, 744), (1200, 788), (1500, 822), (1900, 850)]
    ground = P(cr([*way, (1900, 1100), (L, 1100)], True), lg("#cfe2b4", "#9dc08c"), INK, 1.8) + field(L + 10, 690, 640, 1000, 74, .9) + field(640, 800, 1850, 1000, 74, .9)
    path = P(cr([(150, 646), (330, 660), (640, 724), (980, 790), (1400, 838), (1860, 868), (1860, 930), (1300, 896), (820, 840), (480, 760), (240, 700), (90, 668)], True), "#ecd6a0", "#b99a62", 1.6)
    wall = more.castle(-90, 650, 440, 330, more.TE, more.RD, door=False) + P(archp(86, 650, 96, 150), "#0d0b1a", GOLD, 5)
    return [Node(wall, size=1), Node(ground + path, size=.85)]


def gate_doors(**k):
    """The closed gate of the castle on the slope."""
    return Node(P(archp(86, 650, 96, 150), more.BL, GOLD, 5) + P("M134 506V650", "none", GOLD, 3) + "".join(C(x, y, 3.4, GOLD, INK, .8) for x in (106, 122, 146, 162) for y in (550, 585, 620)), size=1, **k)


def tomb():
    """The tomb of a king, with a blue dome; its foot is at y = 0."""
    o = tiles(-150, -190, 300, 190, "#1f6f78", "#c98f28", "#f3e2c2", 26) + rect(-162, -206, 324, 24, "#1a3277", GOLD, 2) + vine(-156, -194, 156, -194, 8, GOLD, 50)
    o += P(cr([(-124, -206), (-142, -262), (-86, -330), (0, -384), (86, -330), (142, -262), (124, -206)]) + "Z", "#2b9aa8", INK, 2) + "".join(P(f"M{q} -206Q{q * 1.25:.0f} -310 0 -380", "none", GOLD, 2.4) for q in (-84, -42, 0, 42, 84)) + P("M0 -384V-420", "none", GOLD, 5) + C(0, -424, 7, GOLD, INK, 1.2)
    o += P(archp(-52, 0, 104, 150), "#3a2140", GOLD, 6) + clip(archp(-52, 0, 104, 150), P(cr([(-44, -6), (-40, -34), (0, -44), (40, -34), (44, -6)], True), "#2b4fa0", GOLD, 2) + crown(0, -42, .9)) + rect(-190, -6, 380, 22, "#d9d2e6", INK, 1.8)
    return o


def film():
    from ashkabus import mace  # here, for some of these films take Tus or Bahram from this one
    from bahram_whip import shield, tear
    from esfandiar_labours import wolf
    from houman import bizhan, bizhan_rides
    from khosrow_child import giv, giv_rides
    from nushzad import ensign
    from twelve import buckle, gudarz, gudarz_rides

    f = Film("forud", "#1c2350")
    top = heights()
    other = mirrored(top)
    up = slope()
    room = [*hall(560, a="#1f4f5a", b="#7a559c", bg="#cfc7dc", night=True), rug(800, 680, 1000, 170, "#1f3f4a", "#7a2a4a")]
    bright = hall(560, a="#1f6f78", b="#c98f28")
    red_rug = rug(800, 640, 900, 200, "#7c1f2c", "#1a3277")
    signs = [("#7c1f2c", G(more.elephant(0, 0), "translate(54 26) scale(.24)")), ("#f0c25a", G(wolf(0, 0).hold.art, "translate(54 26) scale(.29)")), ("#2f7a56", G(more.lion(0, 0), "translate(66 26) scale(.29)"))]

    def standard(k, x, y, h=300, **more_):
        """The banner of Tus (0), Giv (1) or Gudarz (2)."""
        return ensign(x, y, h, signs[k][0], emblem=signs[k][1], w=128, **{"seed": k * 2, **more_})

    def great_banner():
        """The banner that the king gives to the commander."""
        o = P("M0 40V-320", "none", INK, 7) + P("M0 40V-320", "none", "#c98f28", 5) + P("M-8 -320L0 -352L8 -320Z", GOLD, INK, 1.2)
        silk = cloth(cr([(3, -36), (70, -44), (130, -34), (168, -4), (130, 30), (70, 38), (3, 36)], True), "#7a559c", GOLD, 20) + shamseh(70, -3, 28, 10)
        return Node(o, size=1.2, kids=[Node(silk, 2, -278, wave=[13, .9, 1.7, 0, 0, 0], size=1.3)])

    # Jarireh and her son
    s = f.shot(0, 0, 1)
    s.add(*bright)
    s.add(curtain(1660, -1, 640, "#7a559c"), red_rug)
    man = s.add(siavash(560, 830, s=1.12))
    girl = s.add(jarireh(870, 830, flip=-1, front=(54, -118), back=(46, -100)))
    girl.front.hand.add(extra(more.baby(0, 0), 4, 6, .62, size=1.3))
    girl.nod(.6, 12, .7)
    girl.hold.swing("r", 1.6, 2.4)
    man.front.hold(.6, 84, -130, .7)
    man.walk(.8, .8, x=650, pace=.4)
    man.lean(1.8, 9, .6)
    man.walk(s.D * .62, 3, x=-200)
    man.to(s.D * .6, .3, sx=-1)
    girl.head.to(s.D * .7, .6, r=-3)
    s.cam((0, 0, 60, 1.24), (s.D, 40, 70, 1.4))

    # the castle on the mountain
    s = f.shot(0, 1)
    s.add(sky("day"), sun(1240, 190), drift(170, 1, 600, 12), *top)
    son, mother = s.add(forud(430, 626)), s.add(jarireh(300, 626))
    son.walk(.2, 1.6, x=640, y=634, pace=.45)
    mother.walk(.4, 1.6, x=480, y=632, pace=.45)
    son.front.hold(2, 90, -170, .6)
    mother.front.hold(2.4, 74, -130, .6)
    mother.talk((2.4, s.D - .4))
    for i in range(2):
        s.add(Eagle(1000 + i * 260, 320 + i * 60, .42, -1, seed=i).to(0, s.D, LINEAR, x=760 + i * 260))
    s.cam((0, 60, 60, 1.06), (s.D, -120, -10, 1.32))

    # the great banner
    s = f.shot(1, 0, 1)
    s.add(sky("dawn"), sun(1080, 210), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 440, .35, 15), meadow(650))
    s.add(Node(more.castle(-160, 730, 460, 430, more.BL, more.OR), size=1), trees(("cypress", 380, 720, 300)))
    a = 4.2
    crew = [s.add(knight(1160 + i * 130, 780 + i % 2 * 26, i, s=.56, flip=-1)) for i in range(4)]
    for i, h in enumerate(crew):
        h.front.hand.add(spear(220))
        h.front.hold(0, 70, -190, .1)
        h.to(a - .2 + i * .1, .3, sx=1)
        h.step(a + .3, s.D - a, x=h.at["x"] + 420, period=.95)
    s.add(thought(440, 270, portrait("crown", None, s=1.1), t=.2, s=.8).to(a - .9, .6, o=0))
    ruler = s.add(khosrow(520, 834, front=(40, -120), back=(-34, -100)))
    lord = s.add(tus_rides(900, 850, flip=-1, s=.8))
    pole = great_banner()
    ruler.front.hand.add(pole)
    ruler.front.hold(0, 60, -130, .1)
    aim(ruler.front, pole, 0, 0, .1)
    ruler.talk((.3, a - 1.6))
    ruler.walk(a - 2.6, 1, x=660, pace=.5)
    ruler.front.hold(a - 1.8, 96, -170, .7)
    aim(ruler.front, pole, a - 1.8, 4, .7)
    lord.front.hold(a - 1.8, 112, -120, .7)
    pole.to(a - .9, .15, o=0)
    held = great_banner()
    lord.front.hand.add(later(held, a - .95, .15))
    aim(lord.front, held, a - 1, 0, .05)
    ruler.front.hold(a - .5, 60, -200, .6)
    lord.front.hold(a - .5, 60, -150, .5)
    aim(lord.front, held, a - .5, 0, .5)
    lord.to(a, .35, sx=1)
    lord.step(a + .5, s.D - a - .3, x=1130, period=1)
    lord.head.to(a, .4, r=-8)
    s.cam((0, -140, 40, 1.14), (a, -30, 30, 1.16), (s.D, 190, 30, 1.26))

    # the king's order
    s = f.shot(1, 1, 3)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"))
    s.add(red_rug, seat(1040, 742, "#1f6f78", s=1.18))
    b = s.at(1)
    c = s.D - 1.7
    ruler = s.add(khosrow(1040, 697, seated=True, flip=-1))
    s.add(bahram(340, 816), gudarz(210, 822))
    man = s.add(tus(560, 830))
    ruler.talk((.1, c - .3))
    ruler.front.hold(.1, 92, -170, .5).shake(.6, b, 12, .5).hold(b, 60, -190, .6).hold(c, 50, -84, .7)
    home = Node(None, kids=[Node(rocks([(-120, 50), (0, 0), (120, 50)], 90, 74, [ROCK[0], ROCK[2]], 2) + more.castle(-44, 0, 88, 76, more.TE, more.RD), 0, 20, size=1.2)])
    s.add(thought(790, 320, home, t=.4, s=.95).to(b - .2, .5, o=0))
    s.add(thought(790, 320, portrait("diadem", None, s=1.2), t=b, s=.95))
    man.head.to(1, .5, r=5)
    man.front.hold(c - .2, 14, -136, .5)
    man.lean(c, 17, .5).lean(c + 1.2, 0, .5)
    man.talk((c + .3, s.D - .4))
    s.cam((0, 40, 40, 1.16), (c, 20, 40, 1.24), (s.D, -90, 50, 1.34))

    # two roads
    fork = [meadow(560, "#f6deb0", "#e0b070", flowers=False, depth=.6, wavy=34), ridge([(860, 560), (1040, 420), (1240, 330), (1460, 300), (1860, 340)], .6, 420, 116, None, 5), Node(more.castle(1350, 330, 150, 120, more.TE, more.RD), depth=.6, size=1), ridge([(1000, 620), (1200, 520), (1440, 470), (1860, 480)], .62, 260, 110, None, 3), meadow(670, "#ecd6a0", "#cfb878", step=100)]
    s = f.shot(1, 3)
    s.add(sky("gold"), sun(330, 210, 1.4), drift(170, .9, 1000, 10), *fork)
    a = 1.7
    s.add(Node(P(rib([(0, 0), (-6, -60), (10, -120)], [16, 12, 7]), "#8a6a4a", INK, 1.6) + P(rib([(-2, -60), (-40, -96), (-52, -140)], [9, 6, 1]), "#8a6a4a", INK, 1.4) + P(rib([(8, -110), (44, -140), (60, -180)], [7, 5, 1]), "#8a6a4a", INK, 1.4), 130, 690, depth=.7, size=1.2))
    lead = s.add(tus_rides(-160, 850, s=.8))
    pals = [s.add(knight(-330 - i * 130, 800 + i % 2 * 26, i, s=.54)) for i in range(5)]
    lead.step(0, a, x=700, period=.85)
    for i, h in enumerate(pals):
        h.step(0, a, x=500 - i * 130, period=.85)
    q = a + (s.D - a) * .5
    lead.to(a + .1, .3, sx=-1)
    lead.front.hold(a + .2, 100, -160, .5)
    lead.to(q, .3, sx=1)
    lead.front.hold(q + .1, 112, -190, .5)
    s.add(Node(None, 200, 500, glow=[330, "#f9b84c66"], o=0).to(a + .2, .6, o=1).to(q, .6, o=0), Node(None, 1330, 330, glow=[330, "#fff6da99"], o=0).to(q + .1, .6, o=1))
    s.cam((0, -150, 40, 1.12), (a, -130, 30, 1.14), (q, -90, 30, 1.14), (s.D, 170, 0, 1.18))

    # the army under the mountain
    s = f.shot(2, 0, 1)
    s.add(sky("day"), drift(170, 1, 500, 10), *top)
    s.add(dustcloud(1300, 800, 700, "#dccfae88", 30, depth=.8))
    for i in range(6):
        h = s.add(knight(1240 + i * 120, 800 + i % 2 * 16, i, s=.36, flip=-1, depth=.8))
        h.front.hand.add(spear(220))
        h.front.hold(0, 60, -190, .1)
        h.step(0, s.D, x=h.at["x"] - 190, period=.9)
    boy, mother = s.add(forud(520, 632)), s.add(jarireh(150, 624))
    boy.walk(0, .7, x=640, pace=.35)
    boy.front.hold(.5, 96, -150, .4)
    boy.turn(1.8, -1)
    boy.walk(2, 1, x=530, pace=.4)
    boy.front.hold(2, 78, -130, .5)
    boy.talk((1.9, s.D - .2))
    mother.walk(.4, 1.8, x=370, y=628, pace=.45)
    mother.front.hold(2, 30, -140, .5)
    s.cam((0, 90, 40, 1.12), (s.D, -130, 20, 1.3))

    # his mother's advice
    s = f.shot(2, 1)
    s.add(*bright)
    s.add(red_rug)
    a, b = s.at(1), s.at(2)
    mother = s.add(jarireh(660, 832, s=1.16))
    boy = s.add(forud(980, 836, s=1.16, flip=-1))
    mother.talk((.1, a - .3), (a, b - .2), (b, s.D - .3))
    mother.front.hold(.1, 80, -140, .6).hold(a, 86, -180, .4).hold(b, 90, -130, .6)
    mother.back.hold(b, 70, -120, .6)
    mother.walk(b, .8, x=730, pace=.4)
    s.add(thought(500, 280, portrait("crown", None, s=1.1), t=.2, s=.85).to(a, .5, o=0))
    host = Node(None, 0, 60, kids=[Horse(-110, 26, .34, 1, "#2b2630", "#c4382f", "#0f0c14", robe="#c4382f", trousers="#2b4fa0", hat="diadem", motif="#f0d078"), *[knight(40 + i * 66, 22, i, s=.24) for i in range(3)]])
    host.kids[0].at["x"] = 140
    for i, h in enumerate(host.kids[1:]):
        h.at["x"] = -120 + i * 76
    for h in host.kids:
        h.gallop(a, b - a + .4)
    s.add(thought(1120, 280, host, t=a, s=.9).to(b + .1, .5, o=0))
    s.add(thought(500, 280, portrait("helmet", "#241914", s=1.1), t=b + .1, s=.85))
    boy.head.to(a + .2, .4, r=-6)
    boy.front.hold(a + .3, 40, -230, .4).hold(b, 82, -128, .5)
    boy.nod(b + 1, 11, .4)
    s.cam((0, 0, 50, 1.22), (b, 20, 50, 1.3), (s.D, 30, 60, 1.46))

    # Bahram is sent
    s = f.shot(3, 0, 1)
    s.add(sky("day"), sun(1330, 180), far_hills(None, 520, .3, 15), *up)
    lord = s.add(tus_rides(1340, 866, flip=-1, s=.74))
    lord.head.talk((.1, 1.8))
    lord.front.hold(.1, 108, -190, .4)
    guest = s.add(bahram_rides(1130, 850, flip=-1, s=.7))
    guest.gallop(.9, s.D - .7, x=560, y=752, s=.6)
    s.cam((0, 240, 40, 1.2), (s.D, 40, 10, 1.16))

    # then you are Forud!
    s = f.shot(3, 1, 4)
    s.add(sky("day"), drift(170, 1, 900, 10), *top)
    a = s.at(1)
    friend, boy = s.add(tokhar(330, 622)), s.add(forud(520, 634, s=1.1))
    man = s.add(bahram(792, 652, flip=-1))
    man.walk(0, .8, x=735, y=638, pace=.4)
    boy.talk((.2, a - .3))
    boy.front.hold(.2, 88, -140, .5).hold(1.6, 14, -132, .5)
    s.add(thought(300, 250, Node(G(looks(-190, "veil", None, True, hatc="#fbf0dc", robe="#a8396b"), "translate(0 255)"), size=1.2), t=.4, s=.7).to(a - .3, .5, o=0))
    man.head.to(1.2, .4, r=6)
    man.front.hold(a - .2, 60, -200, .3).hold(a + 1, 90, -150, .4)
    man.back.hold(a - .1, -60, -160, .3)
    man.talk((a, s.D - .5))
    man.lean(a - .1, -7, .3).lean(a + .7, 5, .4)
    friend.head.to(a, .4, r=8)
    s.cam((0, -120, -10, 1.3), (s.D, -150, -30, 1.56))

    # the mark of the kings
    s = f.shot(3, 4, 5)
    s.add(sky("gold"), drift(170, 1, 700, 8), *top)
    boy = s.add(forud(540, 634, s=1.14))
    man = s.add(bahram(740, 638, flip=-1, s=1.12))
    boy.front.hold(.1, 88, -164, .6)
    boy.back.hold(.3, 66, -150, .5).hold(1.3, -30, -104, .5)
    arm = Node(P(rib([(0, 2), (0, 22), (0, 42)], [12, 11, 8.5], 12), "#f6d9bd", INK, 1.3), size=1.6, o=0)
    mark = Node(C(0, 0, 5.4, "#241914"), 0, 22, size=2.4, o=0, kids=[Node(None, glow=[64, "#ffe9a0ff"])])
    boy.front.lower.add(arm.to(1, .4, o=1), mark.show(1.3, .5))
    man.head.to(1.4, .5, r=10)
    m = s.D * .55
    knee = s.add(later(bahram(775, 640, flip=-1, s=1.12, seated=True, front=(40, -60), back=(20, -56)), m, .25))
    man.lean(m - .5, 20, .5)
    man.hide(m + .05, .2)
    knee.lean(m + .2, 25, .7)
    knee.lean(s.D - 1.1, 6, .7)
    boy.front.hold(s.D - 1.3, 92, -110, .6)
    s.cam((0, -150, -10, 1.5), (1.6, -140, -30, 1.8), (s.D, -120, 10, 1.6))

    # brave, but not wise
    s = f.shot(3, 5)
    s.add(sky("storm"), drift(170, 1.1, 600, 14, c="#dfe3ec", c2="#59657f"), *other)
    a, b = .7, s.at(1)
    man = s.add(bahram(900, 638, s=1.14))
    boy = s.add(forud(1110, 634, flip=-1, s=1.14, front=(26, -112)))
    man.front.hold(.1, 16, -146, .5).hold(a, -50, -150, .5).hold(b, 88, -160, .5).shake(b + .5, s.D - .4, 10, .5)
    man.head.to(.2, .5, r=12).to(a, .4, r=0)
    man.talk((a, b - .3), (b, s.D - .3))
    s.add(thought(620, 270, portrait("helmet", "#4a3626", s=1.1), t=a, s=.8, light="#c4483a66").to(b, .5, o=0))
    door = [Node(P(archp(-44, 60, 88, 140), "#0d0b1a", GOLD, 5), size=1.3), *[Node(P(f"M0 60V-62Q{k * 34} -50 {k * 44} -10V60Z", more.BL, GOLD, 3) + C(k * 10, 6, 3.6, GOLD, INK, .8), size=1.3, sx=.1).to(b + 1.1, .7, IN, sx=1) for k in (-1, 1)]]
    door[1].at["x"], door[2].at["x"] = 0, 0
    s.add(thought(620, 270, *door, t=b + .2, s=.95))
    boy.head.to(b + .6, .5, r=9)
    boy.back.hold(b + .5, 20, -118, .5)
    s.cam((0, 160, -20, 1.4), (s.D, 90, -40, 1.36))

    # Tus is angry
    s = f.shot(4, 0, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[0], ROCK[4]], 430, .35, 25), meadow(650, "#cdbf8c", "#a39a68", step=92))
    s.add(extra(more.tent(0, 0, 1, "#7c1f2c", "#f0c25a"), 1230, 800, 1.3), standard(0, 860, 740, 300, flip=-1))
    a, b = s.at(1), s.D - .9
    lord = s.add(tus(980, 830, flip=-1))
    man = s.add(bahram(560, 830))
    for i in range(2):
        s.add(soldier(330 - i * 130, 822 - i * 10, 4 - i * 4, s=1.04)).head.to(a + i * .2, .4, r=8)
    lord.talk((.1, b - .3))
    lord.walk(.2, .8, x=930, pace=.4)
    lord.front.hold(.1, 70, -210, .3).hold(a, 10, -130, .3).hold(a + 1, 100, -130, .25, IN).shake(a + 1.4, b, 18, .35)
    lord.lean(.2, 9, .3)
    s.add(thought(740, 300, portrait("diadem", None, s=.95), Node(crown(0, 0, 1.3), 0, -76, size=1.6), t=a, s=.8).to(b, .5, o=0))
    man.front.hold(b - .2, 92, -170, .4).shake(b + .2, s.D - .3, 12, .5)
    man.back.hold(b - .2, -50, -150, .4)
    man.walk(b, .6, x=640, pace=.35)
    man.talk((b, s.D - .2))
    lord.head.to(b + .3, .3, r=-9)
    lord.turn(b + 1, 1)
    s.cam((0, 60, 50, 1.24), (b, 40, 50, 1.34), (s.D, 0, 50, 1.28))

    # the arrows
    s = f.shot(4, 2)
    s.add(sky("red"), drift(170, 1, 500, 12, c="#f0c9b0", c2="#8a2433"), *top)
    hosts(s)
    b = s.at(1)
    friend, boy = s.add(tokhar(430, 624)), s.add(forud(610, 636))
    friend.talk((.3, 2), (b, b + 1.4))
    friend.front.hold(.3, 92, -150, .4).shake(.8, s.D - 1, 10, .6)
    arms = bow(0, 0, 0, .9)
    boy.front.hand.add(arms)
    boy.front.hold(0, 86, -140, .1)
    aim(boy.front, arms, 0, 34, .1)
    boy.back.hold(0, 10, -152, .1)
    for i, (t, robe, horse) in enumerate(((b - .8, "#d9762b", "#8a5a3c"), (b + 2.4, "#c4382f", "#c76a3a"))):
        h = s.add(Horse(1560, 862, .58, -1, horse, "#1f6f78", "#3b2016", robe=robe, trousers="#2b4fa0", hat="helmet", motif="#f0d078"))
        h.gallop(max(0, t - 2.2), min(2.2, t), x=1060, y=810)
        h.front.hand.add(blade(150, 1.1))
        h.front.hold(max(0, t - 1), 50, -240, .4)
        s.add(arrow(t, 710, 520, 1040, 680, .22, stay=False))
        boy.back.hold(t, -20, -150, .1).hold(t + .5, 10, -152, .3)
        h.rear(t + .22, -18, .25, .1)
        h.rider.to(t + .3, .6, IN, r=-64, x=-60, y=60).to(t + .75, .3, o=0)
        s.add(Node(helmet(0, 0, .8), 1080, 660, o=0, size=1.4).to(t + .3, .05, o=1).to(t + .35, .6, IN, x=1130, y=806, r=100).to(t + 2, .5, o=0))
        h.to(t + .9, .3, sx=1)
        h.gallop(t + 1.2, 1.3, x=1950, y=880)
    boy.front.hold(b + 3.9, 50, -96, .8)
    boy.head.to(b + 3.9, .7, r=12)
    s.cam((0, 90, 60, 1.12), (b, 100, 60, 1.18), (s.D, 20, 30, 1.26))

    def shooter(s, x=430, y=690):
        """Forud with his bow on the slope; shoot(t, x, y) lets an arrow fly."""
        boy = s.add(forud(x, y))
        arms = bow(0, 0, 0, .9)
        boy.front.hand.add(arms)
        boy.front.hold(0, 86, -140, .1)
        aim(boy.front, arms, 0, 20, .1)
        boy.back.hold(0, 10, -152, .1)

        def shoot(t, x1, y1):
            s.add(arrow(t, x + 100, y - 140, x1, y1, .24, stay=False))
            boy.back.hold(t, -20, -150, .1).hold(t + .5, 10, -152, .3)
        return boy, shoot

    # only the horse
    s = f.shot(5, 0, 1)
    s.add(sky("day"), drift(170, 1, 700, 10), far_hills(None, 520, .3, 15))
    girls = [s.add(lady(34 + i * 78, 418, i, s=.72, front=(40, -120))) for i in range(4)]
    s.add(*up)
    a = .8
    boy, shoot = shooter(s)
    lord = s.add(tus_rides(1750, 880, flip=-1, s=.74))
    lord.gallop(0, a + .3, x=1010, y=822)
    lord.front.hand.add(blade(150, 1.1))
    lord.front.hold(.3, 50, -240, .4)
    t = a + .2
    shoot(t, 950, 720)
    buckle(lord, t + .3, .5)
    lord.rider.hide(t + .9, .2)
    lord.hide(t + 3.4, .8)
    foot_ = s.add(later(tus(1110, 838, flip=-1, s=1.02), t + .9, .2))
    foot_.front.hold(t + 1.2, 50, -220, .3).shake(t + 1.5, t + 2.4, 16, .35)
    foot_.talk((t + 1.2, t + 2.4))
    foot_.turn(t + 2.7, 1)
    foot_.hold.kids.insert(0, later(shield("#7c1f2c", 1, x=-24, y=-150), t + 2.7, .2))
    foot_.lean(t + 2.8, 11, .5)
    foot_.front.hold(t + 2.7, 30, -100, .4)
    foot_.head.to(t + 2.9, .5, r=10)
    foot_.walk(t + 3, s.D - t - 3, x=1360, y=862, pace=.6)
    for i, g in enumerate(girls):
        g.talk((t + 2.6 + i * .2, s.D - .3))
        g.front.hold(t + 2.4 + i * .2, 26, -156, .4)
        g.hold.swing("y", -5, .45, i * .23, t + 2.6, s.D)
    boy.front.hold(t + 1.6, 40, -112, .6)
    boy.head.to(t + 2, .4, r=-6)
    s.cam((0, 60, 40, 1.12), (t, 20, 40, 1.12), (t + 2.6, 60, 40, 1.16), (s.D, -100, 10, 1.18))

    # Bizhan's oath
    s = f.shot(5, 1, 2)
    s.add(sky("dusk"), far_hills([ROCK[0], ROCK[4]], 430, .35, 25), meadow(650, "#cdbf8c", "#a39a68", step=92))
    s.add(extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 1330, 790, 1.2), standard(1, 1080, 740, 300))
    a = 1.6
    dad = s.add(giv(80, 836))
    dad.hold.kids.insert(0, shield("#2f7a56", 1, x=-24, y=-150))
    dad.lean(0, 10, .1)
    dad.head.at["r"] = 9
    dad.walk(0, a + .2, x=560, pace=.5)
    boy = s.add(bizhan(900, 836, flip=-1, s=1.16))
    ready = s.add(bizhan_rides(1250, 846, flip=-1))
    s.nodes.remove(ready)
    boy.head.to(.6, .4, r=8)
    boy.front.hold(a - .3, 80, -230, .4)
    boy.talk((a, s.D - .3))
    boy.lean(a, 7, .3)
    boy.back.hold(a, 10, -130, .4)
    dad.head.to(a + .3, .4, r=-4)
    dad.front.hold(a + .8, 84, -130, .6)
    s.cam((0, -80, 50, 1.2), (a, -40, 50, 1.26), (s.D, 60, 40, 1.46))

    # up on foot
    s = f.shot(5, 2)
    s.add(sky("storm"), drift(170, 1.2, 600, 22, c="#dfe3ec", c2="#59657f"), far_hills(more.NIGHT, 520, .3, 35), *up)
    boy, shoot = shooter(s)
    chaser = s.add(bizhan_rides(1650, 876, flip=-1, s=.72))
    chaser.gallop(0, 1.5, x=1100, y=830)
    shoot(1.3, 1040, 730)
    buckle(chaser, 1.6, .45)
    chaser.rider.hide(2.1, .2)
    chaser.hide(4.6, .8)
    man = s.add(later(bizhan(1080, 836, "#8793a3", flip=-1, s=1.04), 2.1, .2))
    man.front.hand.add(blade(165, 1.1))
    man.front.hold(2.2, 50, -230, .4).shake(2.8, s.D, 14, .5)
    m = s.D * .58
    man.walk(2.5, m - 2.5, x=640, y=752, pace=.34, s=.98)
    man.talk((2.6, m - .4))
    boy.front.hold(m - 1.6, 50, -110, .4)
    boy.turn(m - 1.3, -1)
    boy.walk(m - 1, 1.6, x=142, y=656, pace=.28, s=.8)
    boy.hide(m + .5, .25)
    s.add(later(gate_doors(), m + .8, .15), man)
    s.nodes.remove(man)
    s.nodes.insert(-1, man)
    man.walk(m, 1.3, x=300, y=690, pace=.3, s=.94)
    for k in range(4):
        q = m + 1.5 + k * .55
        if q < s.D - .4:
            man.front.hold(q, 100, -130, .14, IN).hold(q + .18, 60, -220, .3)
    s.cam((0, 200, 50, 1.2), (2.4, 170, 50, 1.22), (m, -40, 20, 1.2), (s.D, -240, -10, 1.4))

    # a mountain full of spears
    s = f.shot(6, 0, 1)
    s.add(sky("night"), moonlight(1300, 170), *top)
    a = 1.6
    for i in range(16):
        s.add(Node(more.spear(0, 0, 230, 0), 880 + i * 54, 760 + i * 37 % 70, r=(i * 7) % 9 - 4, depth=.8, size=.9)).swing("r", 2, 1.4, i * .17)
    for i in range(5):
        x = 960 + i * 150
        s.add(Node(None, x, 700 + i % 2 * 50, depth=.8, kids=[Node(None, glow=[110, "#f9a03c77"]), Node(flame([(0, 0), (6, -20), (-5, -38), (4, -58)], 12), wave=[6, .7, .7, i * .2, 1, 1], size=1.2)]))
    s.wash("#0d1a47", (0, .3), (s.D, .2))
    mother = s.add(jarireh(420, 628))
    mother.walk(0, .8, x=620, y=638, pace=.35)
    mother.front.hold(.7, 94, -150, .4)
    mother.back.hold(1, 20, -140, .4)
    mother.turn(a - .4, -1)
    mother.front.hold(a - .3, 80, -120, .5)
    boy = s.add(forud(60, 620, s=1.12))
    boy.walk(.6, a - .6, x=460, y=632, pace=.35)
    boy.front.hand.add(blade(165, 1.05))
    boy.front.hold(0, 40, -96, .1).hold(a, 44, -230, .5)
    boy.back.hold(a + 1.4, 60, -128, .6)
    boy.talk((a, s.D - .4))
    mother.head.to(a + 1, .6, r=13)
    tear(mother, a + 1.6)
    s.cam((0, 60, 30, 1.16), (a, -120, 0, 1.3), (s.D, -190, -20, 1.6))

    # until he was alone
    s = f.shot(6, 1, 3)
    s.add(sky("dawn"), drift(170, 1, 300, 14), far_hills([ROCK[0], ROCK[4]], 430, .35, 45), meadow(640, "#bcc79a", "#8f9c74"))
    s.add(Node(more.castle(-140, 730, 420, 400, more.TE, more.RD), size=1), extra(P(archp(26, 730, 88, 130), "#0d0b1a", GOLD, 5), size=1))
    a = s.at(1)
    foes = [s.add(knight(1900 + i * 140, 780 + i % 3 * 34, i, s=.62, flip=-1)) for i in range(4)]
    walkers = [s.add(soldier(1760 + i * 120, 836, i, s=1.04, flip=-1)) for i in range(2)]
    ride = s.add(Horse(300, 846, .74, 1, "#2b2630", "#c4382f", "#0f0c14", robe="#c4382f", trousers="#2b4fa0", hat="diadem", motif="#f0d078"))
    men = [s.add(soldier(x, 800 + i % 2 * 30, i * 2 + 1, s=1)) for i, x in enumerate((40, 150, 240))]
    ride.gallop(0, 1.7, x=780)
    ride.front.hand.add(blade(150, 1.15))
    ride.front.hold(.2, 60, -240, .3)
    ride.hide(a - .4, .3)
    boy = s.add(later(forud(740, 834, s=1.12), a - .4, .3))
    for i, m in enumerate(men):
        m.walk(0, 1.9, x=(520, 630, 900)[i], pace=.28)
        m.front.hand.add(blade(165, 1))
        m.front.hold(.2, 44, -230, .3).shake(1.4, a + .4, 24, .6)
        t = a + .1 + i * .7
        m.to(t, .6, IN, r=-80, y=838).to(t + .5, .5, o=0)
    for i, h in enumerate(foes):
        h.gallop(.3, 1.8, x=1120 + i * 130, ease=OUT)
        h.front.hand.add(blade(150, 1))
        h.front.hold(.2, 50, -240, .3).shake(2, s.D, 24, .6)
        h.hold.swing("r", 4, .8, i * .2, 2.1, s.D)
    for i, w in enumerate(walkers):
        w.walk(.2, 2.2, x=980 + i * 110, pace=.3)
        w.front.hand.add(blade(165, 1))
        w.front.hold(.4, 40, -230, .3).shake(2, s.D, 30, .6)
    boy.front.hand.add(blade(165, 1.1))
    boy.front.hold(0, 40, -236, .1)
    t = a
    while t < s.D - .7:
        boy.front.hold(t, 110, -140, .16, IN).hold(t + .35, 40, -236, .25)
        s.add(Node(None, 890, 660, o=0, dust=dict(n=12, box=[-6, -6, 6, 6], vy=-40, sway=46, life=.5, size=[1.5, 3.6], colors=["#fff6c0", "#f9d35c"])).to(t + .1, .05, o=1).to(t + .3, .2, o=0))
        t += .85
    s.add(dustcloud(1000, 836, 900, "#dccfae66", 34))
    s.wash("#1a1030", (0, 0), (a, 0), (s.D, .25))
    s.cam((0, -60, 50, 1.12), (a, 60, 50, 1.16), (s.D, 0, 50, 1.4))

    # the last strength
    s = f.shot(6, 3)
    s.add(sky("dusk"), far_hills([ROCK[0], ROCK[4]], 520, .3, 45), *up)
    s.add(Node(None, 134, 590, glow=[190, "#ffd98acc"]))
    boy = s.add(forud(620, 756, flip=-1, s=1.04, front=(10, -124), back=(4, -114)))
    boy.hold.at["r"] = 14
    boy.head.at["r"] = 10
    boy.walk(0, s.D - 1.2, x=236, y=682, pace=.85, s=.9)
    for i, (x, n) in enumerate(((60, 1), (120, 0))):
        maid = s.add(jarireh(x + 20, 664, s=.86) if i else lady(x - 20, 660, n, s=.84, motif=None))
        maid.walk(.5, s.D - 1.9, x=x + 40, y=672, pace=.5)
        maid.front.hold(1, 88, -130, .7)
        maid.back.hold(1.1, 70, -120, .7)
    s.wash("#1a1030", (0, .15), (s.D, .4))
    s.cam((0, -170, 30, 1.3), (s.D, -390, 0, 1.6))

    # his last words
    bier = Node(P(cr([(-250, -30), (-240, -54), (0, -60), (240, -54), (250, -30), (250, 0), (-250, 0)], True), "#fbf0dc", INK, 1.8) + rect(-260, -20, 520, 34, "#8a5a3c", INK, 1.8) + vine(-250, -3, 250, -3, 9, GOLD, 60), 860, 812, size=1.2)
    quilt = lambda: Node(cloth(cr([(-150, 0), (-130, -44), (0, -60), (120, -48), (150, 0)], True), "#7a559c", GOLD, 20), 970, 798, size=1.3)
    s = f.shot(7, 0, 1)
    s.add(*room, candle(330, 700, 1), candle(1330, 700, 1), bier)
    boy = forud(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
    s.add(lying(boy, 1070, 762, -84), quilt())
    mother = s.add(jarireh(690, 836, s=1.12, seated=True, front=(80, -100), back=(66, -90)))
    mother.head.at["r"] = 12
    tear(mother, 1)
    tear(mother, 4)
    maid = s.add(lady(480, 816, 1, front=(18, -146), motif=None))
    maid.head.at["r"] = 12
    maid.hold.swing("r", 1.6, 1.5)
    boy.head.talk((.3, s.D * .55))
    boy.front.hold(.3, 60, -170, .6).hold(s.D * .56, 20, -112, 1)
    boy.head.shut(s.D * .7)
    mother.lean(s.D * .74, 12, 1)
    s.wash("#0b1433", (0, .05), (s.D * .6, .1), (s.D, .4))
    s.cam((0, 0, 70, 1.3), (s.D, 40, 90, 1.56))

    # beside her son
    s = f.shot(7, 1)
    s.add(*room, bier)
    s.add(*[extra(more.box(0, 0, 130, 76, c), x, y, 1) for x, y, c in ((1230, 740, "#7a3b22"), (1370, 770, "#1f6f78"), (1300, 670, "#7a559c"))])
    b = s.at(1)
    m = 1.6
    s.add(fire(1300, 780, 300, 330, 11, 4, 38, o=0).to(m - .3, 1.4, o=1), Node(None, 1300, 620, glow=[620, "#f9803c77"], o=0).to(m - .3, 1.6, o=1).swing("s", .05, .7), sparks(1300, 640, 260, 480, 40, o=0).to(m + .3, 1, o=1))
    boy = forud(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
    boy.head.shut(0)
    s.add(lying(boy, 1070, 762, -84), quilt())
    mother = s.add(jarireh(1080, 836, s=1.12, front=(70, -130)))
    torch = Node(P("M-5 40L-7 -30H7L5 40Z", "#8a5a3c", INK, 1.4), 0, 0, size=1.4, kids=[Node(flame([(0, 0), (6, -24), (-6, -46), (4, -70)], 14), 0, -28, wave=[6, .7, .7, 0, 1, 1], size=1.4)])
    mother.front.hand.add(torch.to(m + .4, .3, o=0))
    aim(mother.front, torch, 0, 20, .1)
    mother.front.hold(.4, 96, -90, .6)
    aim(mother.front, torch, .4, 76, .6)
    mother.turn(b - .7, -1)
    mother.walk(b - .4, 1.3, x=640, pace=.45)
    mother.hide(b + .9, .3)
    down = s.add(jarireh(640, 838, s=1.12, seated=True, front=(90, -84), back=(70, -76), o=0).show(b + .9, .3))
    down.lean(b + 1.4, 20, 1.2)
    down.head.to(b + 1.6, 1, r=14)
    down.head.shut(b + 2.5)
    s.wash("#120a1c", (0, .1), (b + 1.6, .15), (s.D, .58))
    s.cam((0, 200, 60, 1.24), (b - .5, 180, 60, 1.24), (s.D, 0, 90, 1.5))

    # Bahram weeps
    rest = lambda: [bier, lying(sleeper(), 1070, 762, -84), quilt()]

    def sleeper():
        boy = forud(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
        boy.head.shut(0)
        return boy
    pale = [room[0], room[1], room[2], candle(330, 700, 1), candle(1330, 700, 1)]
    s = f.shot(8, 0, 2)
    s.add(*pale, *rest())
    s.add(Node(None, 800, 330, glow=[520, "#fff0c055"]))
    a = s.at(1)
    lord = s.add(tus(1760, 822, flip=-1))
    lord.walk(a - .6, 1.8, x=1290, pace=.45)
    mate = s.add(giv(1880, 806, flip=-1))
    mate.walk(a - .3, 1.8, x=1430, pace=.45)
    man = s.add(bahram(120, 830, s=1.14))
    man.walk(0, a - .6, x=560, pace=.45)
    man.front.hold(a - .7, 18, -146, .5)
    man.head.to(a - .7, .5, r=14)
    tear(man, a - .2)
    man.head.to(a + .8, .4, r=-3)
    man.talk((a + .8, s.D - .3))
    man.front.hold(a + .8, 96, -160, .5).shake(a + 1.4, a + 3.2, 10, .5).hold(a + 3.4, 88, -84, .6)
    lord.front.hold(a + 2.2, 16, -124, .6)
    lord.head.to(a + 3.4, .7, r=14)
    s.cam((0, -120, 50, 1.2), (a, 0, 50, 1.16), (s.D, 60, 60, 1.28))

    # too late
    s = f.shot(8, 2, 3)
    s.add(*pale, *rest())
    crew = [s.add(p) for p in (gudarz(420, 812), giv(560, 826), bizhan(1390, 806, flip=-1))]
    for i, p in enumerate(crew):
        p.front.hold(.2 + i * .3, 18, -144, .7)
        p.back.hold(.2 + i * .3, 0, -138, .7)
        p.head.to(.3 + i * .3, .7, r=15)
        p.hold.swing("r", 1.5, 1.4, i * .3, .8, s.D)
    b = 2.4
    lord = s.add(tus(1230, 832, flip=-1, front=(16, -124)))
    lord.lean(b - 1.9, 14, .5)
    lord.hide(b - 1.2, .25)
    kneel = s.add(later(tus(1220, 838, flip=-1, seated=True, front=(40, -60), back=(20, -56)), b - 1.25, .25))
    kneel.lean(b - 1, 18, .9)
    kneel.front.hold(b - .7, 20, -112, .8)
    kneel.head.to(b - .6, .8, r=12)
    tear(kneel, b + .2)
    s.wash("#1f2f5a", (0, .05), (b, .1), (s.D, .3))
    s.cam((0, -60, 50, 1.2), (b - .8, 120, 60, 1.34), (s.D, 160, 80, 1.6))

    # the tomb on the mountain
    s = f.shot(8, 3)
    s.add(sky("dawn"), sun(1180, 230, 1.2), drift(170, 1, 300, 10), *top[:2], top[3])
    b = 1.4
    s.add(Node(tomb(), 300, 590, s=.92, size=1.1))
    s.add(Node(None, 300, 470, glow=[330, "#fff0b077"], o=0).to(b, 1.4, o=1))
    s.nodes.insert(-2, s.nodes.pop())
    old = s.add(gudarz(610, 640, flip=-1, s=1.0))
    old.head.to(.2, .5, r=8)
    old.talk((.3, b - .3))
    old.front.hold(.3, 80, -140, .5).hold(b, 18, -128, .6)
    for i, p in enumerate((bahram(490, 632, flip=-1, s=.96, front=(18, -130)), tus(730, 646, flip=-1, s=.98, front=(18, -126)), giv(110, 640, s=.94, front=(18, -128)))):
        s.add(p)
        p.head.at["r"] = 13
        p.lean(b + .4 + i * .3, 16, .8)
    for i in range(4):
        h = s.add(knight(1080 + i * 130, 806 + i % 2 * 14, i, s=.4, flip=-1, depth=.8))
        h.head.at["r"] = 14
    s.add(flag(1010, 786, 250, "#2b4fa0", -1, depth=.8))
    for i in range(2):
        s.add(Eagle(700 + i * 300, 300 + i * 70, .36, 1, seed=i).to(0, s.D, LINEAR, x=1000 + i * 320, y=180 + i * 60))
    s.add(petals(500, 260, 1500, 30))
    s.cam((0, -70, 0, 1.36), (b, -110, 10, 1.3), (s.D, 60, 50, 1.08))
    return f
