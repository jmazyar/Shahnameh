"""Bahram Gur and the treasure of Jamshid, under a farmer's field."""
import copy
from cast import *
from sets import *
from stage import Film
from arezu import play
from farshidvard import bahram, king_rides
from khosrow_fall import lamp
from lonbak import CUP, bricks, coins, feast
from manuchehr import aim, later
from shoemaker import Scales
import pages
from episodes import gazelle
from gilded import lion_parts

STAND = {"front": (34, -108), "back": (-28, -102)}
SHAFT = P("M0 -74V116", "none", INK, 9) + P("M0 -74V116", "none", "#a8743f", 6) + P("M-15 -74H15", "none", INK, 9) + P("M-15 -74H15", "none", "#a8743f", 6)
SPADE = SHAFT + P("M-19 112H19L21 142Q16 168 0 178Q-16 168 -21 142Z", "#c3ccd6", INK, 1.7) + P("M0 116V164", "none", "#5f6b7c", 1.6)
PICK = P("M0 -90V60", "none", INK, 9) + P("M0 -90V60", "none", "#a8743f", 6) + P(rib([(-64, -70), (0, -96), (64, -70)], [1, 9, 1], 14), "#8793a3", INK, 1.7)
EARTH = ("#a5764c", "#5f3c28")
SHABDIZ = {"col": "#2b2630", "mane": "#0f0c14"}
PLAIN = [("#8a7a4a", "#7a3b22", "#241914"), ("#6f7f8a", "#5b6b3a", None), ("#9a6f4a", "#4a5a6a", "#4a3626"), ("#7a6a5a", "#8a4a2a", None), ("#8f8a6a", "#5a3620", "#8d8478")]


def rides(x, y, **k):
    """Bahram on Shabdiz, his black horse."""
    return king_rides(x, y, **{**SHABDIZ, **k})


def farmer(x, y, tool=True, **k):
    """The man with the spade."""
    p = Person(x, y, "#a8824e", "#7d6238", "cap", "#5a3a22", **{"motif": None, "hatc": "#8a4a2a", "sash": "#e6d6b0", "s": 1.08, "front": (52, -112), "back": (-30, -102), **k})
    if tool:
        p.tool = Node(SPADE, size=1.2)
        p.front.hand.add(p.tool)
        aim(p.front, p.tool, 0, 0, .01)
    return p


def worker(x, y, i=0, tool=None, **k):
    robe, hat, beard = PLAIN[i % 5]
    p = Person(x, y, robe, None, "cap", beard, **{"motif": None, "hatc": hat, "sash": "#d9c9a2", "s": 1.02, "front": (50, -112), "back": (-26, -100), **k})
    if tool:
        p.tool = Node(tool, size=1.2)
        p.front.hand.add(p.tool)
        aim(p.front, p.tool, 0, 0, .01)
    return p


def priest(x, y, light=False, **k):
    """The high priest: white hair, a dark blue coat."""
    p = Person(x, y, "#f7f3ea", "#22305f", "turban", "#fffdf6", **{"hair": "#f7f3ea", "hatc": "#c4382f", "sash": "#c4382f", "s": 1.12, **STAND, **k})
    if light:
        p.lamp = lamp()
        p.front.hand.add(p.lamp)
        aim(p.front, p.lamp, 0, 0, .01)
    return p


def poor(x, y, i=0, **k):
    """Widows, orphans and people with empty hands, in undyed clothes."""
    robe, hat, beard, fem, z, cloth_ = [("#a8987a", "none", None, True, 1.02, "#d9ccb2"), ("#b7a284", "none", None, False, .62, ""), ("#8f8571", "cap", "#f1ece2", False, 1.02, "#6f6250"), ("#9a8a7a", "none", None, True, 1, "#cdbfa5"), ("#a39272", "none", None, False, .7, ""), ("#8a7f6a", "turban", "#8d8478", False, 1.04, "#c9bb9d")][i % 6]
    return Person(x, y, robe, None, hat, beard, female=fem, **{"motif": None, "hatc": cloth_ or "#6f6250", "sash": "#7d6f58", "s": z, **STAND, **k})


def dig(p, t0, t1, period=1.25, phase=0):
    """Drives the spade in, lifts the earth and throws it."""
    t = t0 + phase
    out = []
    while t + period < t1:
        p.front.hold(t, 62, -84, period * .28)
        p.back.hold(t, 44, -116, period * .28)
        aim(p.front, p.tool, t, 24, period * .28)
        p.lean(t, 16, period * .28)
        p.front.hold(t + period * .45, 66, -142, period * .3)
        p.back.hold(t + period * .45, 30, -150, period * .3)
        aim(p.front, p.tool, t + period * .45, 62, period * .3)
        p.lean(t + period * .45, -3, period * .3)
        out.append(t + period * .7)
        t += period
    return out


def clods(x, y, times, flip=1):
    """Earth that flies from the spade."""
    return [Node(P(cr([(-12, 4), (-7, -8), (6, -9), (13, 1), (3, 9)], True), "#7d5234", INK, 1), x, y, o=0, size=1.2).to(t, .04, o=1).to(t, .3, OUT, y=y - 60).to(t, .62, LINEAR, x=x + flip * 110, r=200).to(t + .3, .32, IN, y=y + 60).to(t + .6, .06, o=0) for t in times]


FURROW = [(-260, 700), (-60, 716), (150, 704), (360, 728), (560, 756), (760, 762)]


def bed():
    """The dry bed of the channel through the young corn."""
    r = random.Random(3)
    corn = "".join(P(f"M{x + r.uniform(-9, 9):.0f} {y}q-5 -14 -2 -30M{x + r.uniform(-9, 9):.0f} {y}q6 -14 5 -27", "none", ("#5f9a3f", "#7fb04a", "#4f8a44")[(x + y) % 3], 3) for y in (668, 684, 828, 850, 872, 894) for x in range(L, L + WIDE, 23) if y > 800 or x < 1500)
    return [Node(corn, size=.8, wave=[4, .4, 3, 0, 1, 1]), Node(P(rib(FURROW, [36] * 6, 40), "#7d5234", INK, 1.8) + P(rib(FURROW, [27] * 6, 40), "#5f3c28", "none", 0), size=1)]


def stream(t0=None, t1=1):
    """The water in the channel; it runs in between t0 and t1, or is there from the start."""
    q = sample(FURROW, 44)
    out = []
    for k in range(11):
        part = q[k * 4:k * 4 + 5]
        n = Node(P(rib(part, [26] * 5, 10), "#6f9fc4", "none", 0) + "".join(P(cr([(a, b + d + 2 * math.sin(a * .06 + d)) for a, b in part]), "none", c, 2) for d, c in ((-14, "#dcebf5"), (-3, "#3f7096"), (9, "#dcebf5"), (17, "#3f7096"))), size=1)
        if t0 is not None:
            later(n, t0 + (t1 - t0) * k / 11, .3)
        out.append(n)
    light = Node(None, 300, 724, dust=dict(n=26, box=[-520, -14, 420, 22], vx=46, vy=2, sway=5, life=1.5, size=[1.6, 4], colors=["#ffffff", "#dcebf5"]))
    return out + ([light] if t0 is None else [later(light, t1, .4)])


def hole(x=800, y=766, t=None):
    """Where the water breaks into the deep."""
    a = Node(P(cr([(-78, 2), (-58, -22), (-8, -31), (50, -25), (80, 0), (56, 24), (-4, 32), (-58, 24)], True), "#1a100c", INK, 2) + P(cr([(-70, 4), (-40, 22), (0, 27), (48, 20), (72, 2)]), "none", "#7d5234", 5), x, y, size=1.3)
    fall = Node(P(rib([(-84, -6), (-52, -8), (-28, 14)], [23, 21, 9], 12), "#6f9fc4", "#3f7096", 1.4) + "".join(P(cr([(-84, -6 + d), (-54, -8 + d), (-32, 10 + d * .4)]), "none", "#eef5fb", 2) for d in (-9, 0, 9)), size=1.3)
    a.add(fall, Node(None, -24, 8, dust=dict(n=18, box=[-18, -6, 18, 4], vy=-34, sway=22, life=.6, size=[2, 5], colors=["#eef5fb", "#a9cbe4"])))
    if t is not None:
        a.at.update(s=.05, o=0)
        a.to(t, .05, o=1).to(t, .5, BACK, s=1)
    return a


def rings(x, y, t0, t1, every=.55):
    """The sound of cymbals out of the ground."""
    out = []
    t, k = t0, 0
    while t < t1 - .9:
        arc = "".join(P(f"M{-r} 0A{r} {r * .7} 0 0 1 {r} 0", "none", c, w) for r, c, w in ((70, "#f6dc8b", 7), (56, "#c98f28", 3)))
        out.append(Node(arc, x, y, s=.4, o=0, size=1.3).to(t, .08, o=.95).to(t, 1.15, OUT, s=3.4, y=y - 24).to(t + .75, .4, o=0))
        t, k = t + every, k + 1
    return out


ONCE = {}
HILLS = (0, 0, 1, 1, 1, 1, 1, 7, 1, 0)  # the hunting ground, the field, the town


def once(name, make):
    """A piece that several shots show: drawn one time only."""
    if name not in ONCE:
        ONCE[name] = make()
    return copy.deepcopy(ONCE[name])


def country(kind="day", seed=0, ground=None):
    """The plain of the painting with its mountains."""
    return [sky(kind), drift(150, 1, 260 + seed * 90, 10), once(HILLS[seed], lambda: far_hills([ROCK[1], ROCK[3], ROCK[2], ROCK[0]], 410, .35, 40 + HILLS[seed])), ground or once("meadow", lambda: meadow(630, "#d9e6b4", "#a3c48c"))]


def tent(x, y, s=1, **k):
    return Node(TENT, x, y, s=s, size=max(.9, 1.1 * s), **k)


def art():
    """The drawings of the painting: made with the film, for their colours go with it."""
    global TENT, BUFFALO, ONAGER, PEACOCK, PHEASANT, MANGER, LION
    ONCE.clear()
    TENT = pages.ij_tent(0, 0)
    BUFFALO, ONAGER, PEACOCK, PHEASANT, MANGER = pages.jt_buffalo(), pages.jt_onager(), pages.jt_peacock(), pages.jt_pheasant(), pages.jt_manger(0, 0)
    LION = pages.jt_gild("".join(lion_parts()))


def vault(depth=.85):
    walls, floor = once("vault", house)
    walls.depth = depth
    return [walls, floor]


def house():
    """The hidden house from within: walls of baked brick with niches, a vaulted roof, a floor of stone."""
    r = random.Random(8)
    o = rect(L, T, WIDE, 790, "#5f3a38") + "".join(P(f"M{L + k * 64 + (j % 2) * 32} {T + j * 25}h62v23h-62Z", mix("#4a2c3c", "#8f5a40", min(1, max(0, j / 30 + r.uniform(-.13, .13)))), "#2c1826", 1) for j in range(32) for k in range(-1, 33))
    for x in (-60, 420, 1180, 1660):
        o += P(archp(x - 96, 560, 192, 330), "#c98a62", INK, 2) + P(archp(x - 78, 560, 156, 302), lg("#2a1a2e", "#5a3440"), INK, 1.6)
    roof = "M%d %dH%dV430C%d 150 1240 -10 800 -58C360 -10 -100 150 %d 430Z" % (L, T, L + WIDE, L + WIDE, L)
    o += P(roof, "#a8694c", INK, 2.4) + clip(roof, "".join(P(f"M800 1500L{800 + math.cos(a / 40 * math.pi) * 2600:.0f} {1500 - math.sin(a / 40 * math.pi) * 2600:.0f}", "none", "#6d3c2a", 1.6) for a in range(41)) + "".join(P(f"M{L - 60} {430 - k * 40}C{L + 60} {150 - k * 42} 360 {-10 - k * 42} 800 {-58 - k * 42}C1240 {-10 - k * 42} {L + WIDE - 60} {150 - k * 42} {L + WIDE + 60} {430 - k * 40}", "none", "#6d3c2a", 1.6) for k in range(1, 9)))
    floor = rect(L, 620, WIDE, 460, lg("#b9946a", "#d3b288"), INK, 2) + "".join(P(f"M{L} {y}H{L + WIDE}", "none", "#8a6444", 1.4) for y in (652, 692, 744, 810, 890)) + "".join(P(f"M{800 + (x - 800) * .8:.0f} 620L{800 + (x - 800) * 1.7:.0f} 1000", "none", "#8a6444", 1.4) for x in range(-500, 2150, 130))
    return [Node(o, size=.75), Node(floor, depth=.95, size=.75)]


def gold(art, x, y, s=1, flip=1, k=0, light=150, up=-90, **more_):
    """One of the golden animals, with a light that passes over it."""
    return Node(art, x, y, s=s, sx=flip, size=max(1, 1.15 * s), kids=[Node(None, 0, up, glow=[light, "#ffe9a03a"]).swing("s", .16, 2.2, k * .27)], **more_)


def glitter(x, y, w, h, n=22, **k):
    return Node(None, x, y, dust=dict(n=n, box=[-w / 2, -h, w / 2, 0], life=1.5, size=[1.6, 4.4], colors=["#fff6cf", "#ffffff", "#ffd45e"]), **k)


def treasure(s, near=1):
    """The two buffaloes at their manger."""
    s.add(gold(PHEASANT, 420, 560, 1.25, 1, 1), gold(PHEASANT, 1180, 560, 1.25, -1, 2))
    a, b = s.add(gold(BUFFALO, 452, 792, 1.28, 1, 0, 200, -150)), s.add(gold(BUFFALO, 1148, 792, 1.28, -1, 2, 200, -150))
    m = s.add(Node(MANGER, 800, 826, s=1.22, size=1.4, kids=[Node(None, 0, -110, glow=[170, "#ff8a7a55"]).swing("s", .1, 1.4)]))
    s.add(glitter(800, 730, 260, 70, 16))
    return a, b, m


def front_of_house():
    """The front of the brick house, as it comes out of the earth; the floor is y = 0."""
    d = "M-400 0V-300C-400 -430 -190 -520 0 -560C190 -520 400 -430 400 -300V0Z"
    o = P(d, "#c98a62", INK, 2.6) + clip(d, "".join(P(f"M{-420 + k * 46 + (j % 2) * 23} {-j * 23}h46v-23", "none", "#8a5236", 1.4) for j in range(26) for k in range(19)))
    i = "M-352 0V-290C-352 -396 -168 -474 0 -508C168 -474 352 -396 352 -290V0Z"
    o += P(i, "none", "#8a5236", 7) + P(i, "none", "#e6b98f", 2.4) + P(d, "none", INK, 2.4)
    o += P(archp(-108, 0, 216, 340), "#e6b98f", INK, 2) + P(archp(-90, 0, 180, 314), GOLD, INK, 1.8) + P(archp(-80, 0, 160, 298), "#5a3620", INK, 1.8)
    o += "".join(P(f"M{x} -4V{-226 + abs(x) * .9:.0f}", "none", "#3b2214", 2.4) for x in (-40, 0, 40)) + "".join(C(x, y, 5, GOLD, INK, 1) for y in (-40, -100, -160) for x in (-60, -20, 20, 60)) + C(-14, -124, 9, GOLD, INK, 1.6) + C(14, -124, 9, GOLD, INK, 1.6)
    return o


def soil(points, seed=1, c=EARTH):
    """Earth with stones in it, from a line down to the bottom of the stage."""
    r = random.Random(seed)
    top = [(L - 60, points[0][1]), *points, (L + WIDE + 60, points[-1][1])]
    d = cr([*top, (L + WIDE + 60, 1300), (L - 60, 1300)], True)
    low = min(b for _, b in points)
    o = "".join(P(f"M{r.uniform(L, L + WIDE):.0f} {r.uniform(low, 1100):.0f}q10 -8 22 -2t24 0", "none", r.choice(("#5a3822", "#c49a6a")), 1.8) for _ in range(120))
    o += "".join(P(cr([(x - z, y), (x - z * .7, y - z * .7), (x + z * .2, y - z * .85), (x + z, y - z * .1), (x + z * .5, y + z * .4)], True), r.choice(("#d8cfc4", "#cbb79a", "#b9b4ae", "#e0c4b0")), INK, 1.3) for x, y, z in ((r.uniform(L, L + WIDE), r.uniform(low, 1080), r.uniform(9, 24)) for _ in range(58)))
    return P(d, lg(*c), INK, 2.2) + clip(d, o)


def old_man(x, y, **k):
    """Mahyar, a hundred and sixty-four years old."""
    p = Person(x, y, "#e6dcc8", "#6f7fa0", "turban", "#ffffff", **{"hair": "#ffffff", "hatc": "#8a7a9a", "motif": "#e6d6a0", "s": 1.04, "front": (50, -96), **k})
    p.stick = Node(P("M0 -52V104", "none", INK, 8) + P("M0 -52V104", "none", "#a8743f", 5), size=1.2)
    return p


def rubies(x=0, y=0, s=1, **k):
    r = random.Random(2)
    art = "".join(C(a, b, 8, c, INK, 1.1) + C(a - 2.4, b - 2.8, 2, "#fff") for a, b, c in ((-44 + i * 13 + j * 6, -j * 11 + r.uniform(-2, 2), ("#d8283a", "#2f9a6a", "#fbf6ea")[(i + j) % 3]) for j in range(4) for i in range(8 - j)))
    return Node(art, x, y, s=s, size=1.5 * s, **k)


def film():
    f = Film("jamshid-treasure", "#17474d")
    art()

    # the hunt, and a man who runs with a spade
    s = f.shot(0, 0, 1)
    s.add(*country(), trees(("cypress", 1380, 720, 330), ("cypress", 1500, 740, 280)))
    for i in range(2):
        d = s.add(Node(gazelle(not i), 1240 + i * 190, 770 - i * 30, s=1.05, size=1.3))
        d.to(0, s.D, LINEAR, x=2100 + i * 190).swing("y", -16, .5, i * .4).swing("r", 5, .5, i * .4 + .2)
    crew = [s.add(knight(330 - i * 170, 738 + i % 2 * 12, i, s=.5)) for i in range(4)]
    for i, h in enumerate(crew):
        h.gallop(0, s.D, x=h.at["x"] + 760, period=.5 + i * .02)
    lord = s.add(rides(640, 846, s=.84))
    lord.gallop(0, s.D, x=1180)
    lord.front.hold(.6, 116, -190, .5)
    man = s.add(farmer(-120, 836))
    man.walk(.4, s.D - .4, x=560, pace=.34)
    man.front.shake(.4, s.D, 7, .5)
    man.lean(.4, 9, .3)
    s.add(dustcloud(900, 850, 1500, n=30))
    s.cam((0, 40, 40, 1.2), (s.D, -10, 50, 1.24))

    # he will speak to nobody else
    s = f.shot(0, 1, 4)
    s.add(*country(seed=1))
    b = s.at(2)
    s.add(knight(1330, 730, 0, s=.5, flip=-1), knight(1480, 744, 1, s=.5, flip=-1), knight(1200, 722, 2, s=.46, flip=-1))
    men = [s.add(noble(1080, 822, 0, flip=-1)), s.add(priest(930, 834, flip=-1)), s.add(noble(1220, 838, 3, flip=-1))]
    man = s.add(farmer(330, 836))
    man.walk(0, 1.1, x=640, pace=.34)
    man.talk((1, b - .7), (b, s.D - .2))
    man.back.hold(.9, 70, -170, .4).hold(b, -56, -150, .4).shake(b + .4, s.D - .2, 14, .5)
    man.head.to(b, .3, r=-6)
    men[1].front.hold(1.6, 70, -150, .5).hold(b + .6, 34, -108, .6)
    men[1].talk((b - .7, b - .1))
    men[0].front.hold(2, 30, -200, .5)
    men[2].head.swing("r", 6, 1.2, 0, b, s.D)
    s.cam((0, -40, 60, 1.34), (s.D, -10, 90, 1.5))

    # the king goes aside with him
    s = f.shot(0, 4)
    s.add(*country(seed=2), trees(("blossom", 1330, 760, 420)))
    for i in range(4):
        s.add(knight(-40 + i * 120, 722 + i % 2 * 10, i, s=.44))
    lead = s.add(priest(250, 826))
    lead.front.hold(.1, 80, -140, .4)
    lord = s.add(rides(560, 846, s=.82))
    man = s.add(farmer(860, 838, flip=-1))
    lord.step(1.2, s.D - 1.2, x=880, period=.95)
    man.lean(.2, 18, .4).lean(.9, 0, .3)
    man.turn(1.2, 1)
    man.walk(1.3, s.D - 1.3, x=1180, pace=.5)
    lord.front.hold(.4, 112, -150, .5)
    s.cam((0, -120, 50, 1.26), (s.D, 150, 60, 1.34))

    # he leads water to his field
    s = f.shot(1, 0, 2)
    s.add(*country("dawn", 3), sun(360, 210, 1.1), Node(more.house(1180, 650, 240, 170), depth=.8, size=.9), *bed(), *stream(.8, s.D - 1.2))
    man = s.add(farmer(930, 852, flip=-1))
    times = dig(man, 0, s.D - 1.2, 1.3)
    s.add(*clods(850, 800, times, -1))
    man.talk((.2, s.at(0, 1)))
    man.head.to(s.D - 1, .5, r=-8)
    s.cam((0, 60, 60, 1.24), (s.D, -40, 70, 1.3))

    # the ground opens, and something rings
    s = f.shot(1, 2, 4)
    a, b = s.at(0, .42), s.at(1)
    s.add(*country("dawn", 3), Node(more.house(1180, 650, 240, 170), depth=.8, size=.9), *bed(), *stream(), hole(t=.9))
    s.add(*rings(800, 750, a, s.D))
    s.add(Node(None, 800, 760, o=0, dust=dict(n=26, box=[-60, -16, 60, 10], vy=-90, sway=70, life=.6, size=[3, 8], colors=["#7d5234", "#a5764c"])).to(.85, .1, o=1).to(1.5, .3, o=0))
    man = s.add(farmer(1010, 850, flip=-1))
    man.front.hold(.8, 60, -150, .3)
    man.lean(.9, -10, .25).lean(1.6, 12, .6).lean(a + .2, -9, .3)
    man.head.to(1.6, .5, r=12).to(a + .2, .3, r=-4)
    man.walk(a + .3, .9, x=1120, pace=.3)
    man.back.hold(a + .3, 18, -218, .4)
    man.hold.swing("x", 3, .19, 0, b, s.D)
    s.cam((0, 40, 70, 1.4), (a, 40, 90, 1.56), (s.D, 100, 80, 1.44))

    # the way to a treasure
    s = f.shot(1, 4)
    s.add(*country(seed=2), trees(("blossom", 1330, 760, 420)))
    lord = s.add(rides(520, 846, s=.84))
    man = s.add(farmer(940, 838, flip=-1))
    man.talk((.1, s.D - .4))
    man.back.hold(.2, -70, -130, .5).hold(1.5, -40, -205, .5)
    lord.head.to(1.2, .5, r=8)
    lord.front.hold(1.4, 70, -200, .6)
    pot = Node(None, kids=[rubies(0, 48, 1.6), Node(pages.jt_manger(0, 0), 0, 92, size=1.1, s=.01), Node(crown(0, 0, 2), 0, -6, size=1.3)])
    s.add(thought(750, 290, pot, t=.5, s=.95), glitter(750, 320, 220, 130, 18, o=0).to(.8, .5, o=1))
    s.cam((0, -70, 40, 1.24), (s.D, -60, 20, 1.36))

    # fires beside the field
    s = f.shot(2, 0, 1)
    s.add(*country("night", 4, meadow(630, "#6f9088", "#46685c")), twinkle(), moonlight(330, 190), *bed()[:1])
    s.add(tent(1070, 760, .95))
    s.add(Node(None, 560, 700, glow=[300, "#f9a03c55"]).swing("s", .08, 1), Node(None, 1450, 790, glow=[220, "#f9a03c55"]).swing("s", .08, .9))
    s.add(fire(560, 772, 120, 150, 12, 4), sparks(560, 750, 100, 260, 26), fire(1460, 838, 90, 120, 9, 6), fire(190, 720, 60, 70, 6, 2))
    lord = s.add(bahram(1070, 826, flip=-1, s=1.1))
    lord.front.hold(1, 60, -150, .6).hold(2.8, 34, -108, .7)
    guests = [s.add(noble(390, 830, 0, seated=True, front=(64, -100))), s.add(noble(750, 836, 1, seated=True, flip=-1, front=(64, -100))), s.add(soldier(1330, 838, 1, flip=-1))]
    for i, p in enumerate(guests[:2]):
        p.front.shake(.4 + i, s.D, 7, .9)
        p.talk((.6 + i * 1.6, 2 + i * 1.6))
    guests[2].front.hand.add(spear(250))
    s.cam((0, -110, 40, 1.2), (s.D, 90, 40, 1.24))

    # the workmen come like an army
    s = f.shot(2, 1, 2)
    s.add(*country("dawn", 4), Node(None, 800, 420, depth=.35, kids=[Node(None, glow=[420, "#ffe08a88"]), Node(sunny(0, 0, 60))]).to(0, s.D, y=300))
    s.add(ridge([(L, 560), (200, 520), (600, 560), (1000, 520), (1400, 550), (L + WIDE, 530)], .5, 200, 84, [ROCK[1], ROCK[0], ROCK[3]], 3), meadow(650, "#d9e6b4", "#a3c48c"))
    s.add(tent(1300, 730, .5))
    for i in range(15):
        side = -1 if i % 3 == 2 else 1
        row = i // 5
        x = (-60 - (i % 5) * 150 - row * 40) if side > 0 else 1660 + (i % 5) * 130
        p = s.add(worker(x, 716 + row * 62, i, SPADE if i % 2 else PICK, flip=side, s=.72 + row * .17))
        p.front.hold(0, 46, -140, .01)
        aim(p.front, p.tool, .02, 158 if i % 2 else 28, .01)
        p.walk(0, s.D, x=x + side * 780, pace=.52 + i % 3 * .03)
    s.add(dustcloud(500, 850, 1500, n=26))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 60, 1.2))

    # they dig one deep pit
    s = f.shot(2, 2, 3)
    s.add(*country(seed=5), tent(1330, 700, .5))
    for i in range(5):
        p = s.add(worker(180 + i * 300, 706, i + 1, None, s=.62, flip=-1 if i % 2 else 1))
        p.front.hold(.3 + i * .3, 60, -150, .4).shake(.8 + i * .3, s.D, 12, .6)
    rim = Node(soil([(L, 0), (200, 14), (600, -4), (1000, 12), (1400, -2), (L + WIDE, 8)], 4, ("#6b4630", "#3f281c")), 0, 716, sy=.4, size=.8)
    s.add(rim)
    for i, x in enumerate((210, 470, 760, 1090, 1370)):
        side = 1 if x < 800 else -1
        p = s.add(worker(x, 800 + i % 2 * 12, i, SPADE, flip=side))
        p.to(.2, s.D - .4, LINEAR, y=868 + i % 2 * 10)
        s.add(*clods(x + side * 80, 760, dig(p, 0, s.D - .2, 1.15 + i % 3 * .1, i * .17), side))
    s.cam((0, 0, 20, 1.1), (s.D, 0, 70, 1.24))

    # the house of brick
    s = f.shot(2, 3)
    s.add(sky("day"), drift(20, 1, 300, 8), Node(soil([(L, 120), (200, 96), (600, 130), (1000, 104), (1400, 128), (L + WIDE, 100)], 7), depth=.8, size=.75))
    h = s.at(0, .5)
    house = s.add(Node(front_of_house(), 800, 1330, size=1))
    house.to(0, h - .2, y=842).swing("x", 3, .16, 0, 0, h - .3)
    s.add(Node(None, 800, 700, dust=dict(n=40, box=[-460, -40, 460, 60], vy=-60, sway=50, life=1, size=[4, 13], colors=["#c49a6a", "#8a6040"])).to(h, 1.4, o=.15))
    mound = s.add(Node(soil([(L, 800), (120, 770), (420, 640), (800, 590), (1180, 640), (1480, 770), (L + WIDE, 800)], 9), 0, 0, size=.8))
    mound.to(h, s.D - h - 1.2, x=0, y=236)
    s.add(Node(soil([(L, 846), (300, 836), (800, 848), (1300, 836), (L + WIDE, 846)], 11), size=.8))
    for i, x in enumerate((150, 330, 1270, 1450)):
        side = 1 if x < 800 else -1
        p = s.add(worker(x, 866 + i % 2 * 8, i, PICK if i in (1, 2) else SPADE, flip=side))
        if i in (1, 2):
            t = .2 + i * .2
            while t + 1.2 < s.D - 1.5:
                p.front.hold(t, 40, -230, .35)
                aim(p.front, p.tool, t, -20, .35)
                p.front.hold(t + .5, 84, -110, .16, IN)
                aim(p.front, p.tool, t + .5, 62, .16)
                p.lean(t, -5, .35).lean(t + .5, 12, .16)
                t += 1.2
        else:
            s.add(*clods(x + side * 80, 800, dig(p, 0, h, 1.2, i * .2), side))
        p.back.hold(s.D - 1.2, 40, -210, .5)
    s.add(later(glitter(800, 760, 180, 220, 16), s.D - 1.4, .5))
    s.cam((0, 0, 60, 1.14), (h, 0, 0, 1.1), (s.D, 0, 110, 1.4))

    # the high priest goes in; two buffaloes of gold
    s = f.shot(3, 0, 2)
    a = s.at(1)
    s.add(*vault())
    treasure(s)
    s.wash("#0d0b1a", (0, .86), (a - .4, .72), (a + 1.4, .12), (s.D, .06))
    old = s.add(priest(-60, 850, light=True, front=(66, -186)))
    old.walk(.1, a + .2, x=250, pace=.62)
    old.lean(a + .5, -8, .5)
    old.back.hold(a + .5, -40, -190, .5)
    other = s.add(noble(-260, 840, 1))
    other.walk(.4, a + .6, x=110, pace=.62)
    other.front.hold(a + 1.1, 26, -200, .5)
    s.cam((0, -330, 40, 1.4), (a, -180, 40, 1.24), (a + 1.8, -30, 40, 1.08), (s.D, -50, 70, 1.12))

    # apples, quinces and pearls
    s = f.shot(3, 2, 3)
    s.add(*vault())
    big = s.add(gold(BUFFALO, 860, 1010, 2.7, 1, 0, 320, -150))
    s.add(glitter(780, 690, 330, 200, 26))
    old = s.add(priest(300, 1010, light=True, s=1.75, front=(74, -196)))
    old.lean(.4, 7, .8)
    old.back.hold(1, 86, -150, .8).hold(s.D - 1.8, 30, -196, .7)
    old.head.to(.5, .6, r=8).to(s.D - 1.6, .6, r=-4)
    pearl = Node(None, 700, 640, s=1.3, kids=[Node(P(cr([(0, -30), (17, 2), (14, 22), (0, 30), (-14, 22), (-17, 2)], True), "#dff0fa", "#5f8fae", 1.8) + P(cr([(-7, -4), (-9, 10), (-3, 20)]), "none", "#fff", 4), size=2), Node(C(0, 0, 21, lg("#ffffff", "#e6dcd0", "#b9aea6"), "#7a6a5a", 1.6) + C(-7, -8, 5.4, "#fff"), 0, 4, size=2, o=0).to(s.D * .62, .7, o=1), Node(None, glow=[90, "#ffffff77"])])
    pearl.at["o"] = 0
    pearl.to(s.D * .34, .3, o=1).to(s.D * .34, 1.6, x=640, y=330)
    s.add(pearl)
    s.cam((0, -60, 60, 1.06), (s.D * .35, -20, 130, 1.3), (s.D, -40, 40, 1.24))

    # lions, wild asses and peacocks
    s = f.shot(3, 3)
    s.add(*vault(.8))
    s.add(gold(PHEASANT, 420, 560, 1.2, 1, 1), gold(PHEASANT, 1180, 560, 1.2, -1, 2))
    s.add(gold(ONAGER, 90, 770, 1.4, 1, 0), gold(LION, 1520, 780, 1.4, -1, 3), gold(ONAGER, 1130, 760, 1.32, -1, 2), gold(LION, 560, 780, 1.34, 1, 1))
    s.add(gold(PEACOCK, 330, 868, 1.42, 1, 1), gold(PEACOCK, 1360, 872, 1.42, -1, 2))
    s.add(glitter(800, 850, 1500, 260, 46))
    old = s.add(priest(-150, 878, light=True, s=1.24, front=(70, -190)))
    old.walk(0, s.D - .8, x=840, pace=.66)
    old.back.hold(1.6, 60, -120, .6).hold(3.4, -40, -150, .7)
    old.head.swing("r", 6, 2.4, 0, 0, s.D)
    s.wash("#0d0b1a", (0, .1), (s.D, .06))
    s.cam((0, -330, 60, 1.34), (s.D, 210, 60, 1.34))

    # rise, my king!
    s = f.shot(4, 0, 5)
    a, b = s.at(2), s.at(3)
    s.add(*country(seed=6), tent(980, 790, 1.12))
    s.add(rug(980, 770, 520, 84))
    lord = s.add(bahram(980, 790, flip=-1, seated=True, s=1.16, front=(56, -84), back=(-50, -66)))
    guard = [s.add(soldier(1330, 830, 1, flip=-1)), s.add(soldier(1450, 842, 2, flip=-1))]
    for g in guard:
        g.front.hand.add(spear(250))
    old = s.add(priest(180, 838))
    old.walk(0, 1.2, x=620, pace=.36)
    old.lean(1.2, 14, .3).lean(a - .3, 0, .4)
    old.talk((.2, b - .3))
    old.front.hold(.9, 86, -150, .4).hold(a, 60, -210, .5)
    old.back.hold(a, -60, -190, .5).hold(b + .4, -28, -102, .6)
    heap = Node(None, kids=[Node(more.box(0, 0, 170, 90), 0, 84, size=1.2), rubies(0, -8, 1.5), Node(None, 0, -20, glow=[120, "#ffe9a0aa"])])
    s.add(thought(520, 270, heap, t=a - .2, s=.8).to(b, .5, o=0))
    lord.talk((b, s.D - .2))
    lord.front.hold(b, 82, -140, .5)
    lord.head.to(b, .4, r=5)
    s.cam((0, -40, 30, 1.2), (b, 0, 40, 1.26), (s.D, 110, 60, 1.5))

    # the seal of Jamshid
    s = f.shot(4, 5, 7)
    a = s.at(1)
    s.add(*vault())
    s.add(gold(BUFFALO, 760, 1050, 2.8, 1, 0, 320, -150))
    seal = s.add(Node(C(0, 0, 64, "#f6dc8b", "#5a3806", 3) + C(0, 0, 53, "#1f3a8a", "#5a3806", 2) + G(crown(0, 24, 1.9), "") + "".join(C(math.cos(k * math.pi / 6) * 58.5, math.sin(k * math.pi / 6) * 58.5, 4.6, ("#d8283a", "#fbf6ea")[k % 2], "#5a3806", 1) for k in range(12)), 960, 610, size=1.8))
    seal.add(Node(None, glow=[190, "#fff0b088"]).swing("s", .12, 1.4))
    old = s.add(priest(1420, 1010, light=True, flip=-1, s=1.75, front=(76, -190)))
    old.to(0, .9, x=1330)
    old.back.hold(.7, 104, -160, .6)
    old.lean(.6, 8, .6)
    old.head.to(.6, .5, r=6).to(a + .3, .4, r=-5)
    old.talk((a, s.D - .3))
    s.add(glitter(960, 700, 260, 200, 22))
    s.cam((0, 110, 40, 1.12), (s.D, 190, 50, 1.44))

    # the great king of ancient times
    s = f.shot(4, 7)
    s.add(sky("gold"), drift(180, 1.1, 150, 24, c="#fff6de", c2="#c98f28"), drift(640, 1.4, 1100, -20, -1, depth=.8, c="#fff6de", c2="#c98f28"))
    seat_ = Node(None, 800, 640, kids=[Node(None, 0, -200, glow=[430, "#fff3c4aa"]).swing("s", .05, 2.4), Node(pages.jm_throne(0, 0, 1.0), size=1.15)]).swing("y", 9, 3.4)
    jam = Person(0, -42, "#fbf0dc", "#c98f28", "crown", "#241914", seated=True, s=1.22, motif="#c4382f", front=(66, -110), back=(-54, -70))
    jam.front.hold(.4, 74, -180, .8)
    seat_.add(jam)
    s.add(seat_, drift(700, 1.6, 480, 16, depth=1.05, c="#fff6de", c2="#c98f28"), drift(760, 1.5, 900, -14, -1, depth=1.05, c="#fff6de", c2="#c98f28"))
    s.cam((0, 0, 0, 1.12), (s.D, 0, -10, 1.26))

    # why should I take it?
    s = f.shot(5, 0, 3)
    b = s.at(2)
    s.add(*country(seed=6), tent(800, 780, 1.16))
    left = [s.add(noble(250, 838, 0)), s.add(priest(420, 838)), ]
    right = [s.add(noble(1190, 836, 3, flip=-1)), s.add(noble(1350, 842, 4, flip=-1))]
    lord = s.add(bahram(800, 836, flip=-1, s=1.18))
    lord.talk((.2, s.at(1) - .1), (b, s.D - .2))
    lord.front.hold(.1, 84, -130, .5).hold(1.5, 70, -170, .5)
    lord.head.swing("r", 6, 1.1, 0, .5, s.at(1))
    lord.back.hold(b - .3, -20, -86, .4)
    lord.turn(b - .1, 1)
    sword = later(blade(180, .9), b + 1.2, .2)
    lord.front.hand.add(sword)
    lord.front.hold(b, 60, -150, .5).hold(b + 1.4, 74, -214, .5)
    for i, p in enumerate(left + right):
        p.head.to(.8 + i * .2, .4, r=-5)
        p.front.hold(b + 1.8 + i * .15, 26, -150, .5)
    s.cam((0, -40, 50, 1.3), (b, 0, 60, 1.36), (s.D, 20, 50, 1.5))

    # to the widows, the orphans and the poor
    s = f.shot(5, 3, 4)
    s.add(*country("day", 7, meadow(640, "#ecdcb4", "#cbb685", step=110)), Node(more.house(1060, 650, 240, 180) + more.house(1340, 660, 280, 210) + more.house(-140, 660, 260, 190), depth=.75, size=.9))
    buyer = s.add(Person(250, 822, "#7a559c", "#c98f28", "turban", "#241914", hatc="#2f7a56", s=1.06, front=(62, -120), back=(40, -112)))
    chest = s.add(extra(more.box(0, 0, 150, 84), 100, 850, 1), rubies(100, 756, 1.2))
    old = s.add(priest(620, 826))
    s.add(Node(P("M-250 -78H250V-60H-250ZM-226 -60h22V0h-22ZM204 -60h22V0h-22Z", "#a8562a", INK, 1.8) + "".join(C(-20 + j * 17 + k * 8, -84 - k * 12, 9, GOLD, INK, 1.2) + C(-20 + j * 17 + k * 8, -84 - k * 12, 5, "none", "#a87a1c", 1) for k in range(5) for j in range(12 - k)), 500, 850, size=1.3))
    weigh = s.add(Scales(345, 774, .8))
    weigh.tip(.4, 9).tip(1.8, -4).tip(3, 5)
    for i in range(6):
        goal = 850 + i * 128
        p = s.add(poor(goal + 150, 838 - i % 2 * 12, i, flip=-1))
        p.walk(0, 1.1, x=goal, pace=.4)
        z, t = p.at["s"], 1.2 + i * .62
        p.front.hold(t, 74, -130, .35).hold(t + .8, 20, -128, .5)
        s.add(coins(720, 690, 3, o=0).to(t + .1, .05, o=1).to(t + .1, .5, x=goal - 62 * z, y=838 - 132 * z).to(t + .62, .15, o=0))
        old.front.hold(t - .1, 100, -146, .18).hold(t + .12, 70, -118, .3)
        p.head.to(t + .8, .4, r=-7)
    s.cam((0, -110, 50, 1.2), (s.D, 120, 60, 1.28))

    # a tenth for the man with the spade
    s = f.shot(5, 4, 5)
    s.add(*country("day", 8), *bed(), *stream())
    ass = s.add(donkey(1130, 838, .56, -1, "#7c1f2c"))
    ass.hold.swing("y", 2, 1.6)
    lord = s.add(bahram(420, 840))
    lord.talk((.1, s.D - .4))
    lord.front.hold(.2, 96, -150, .5)
    man = s.add(farmer(800, 844, flip=-1))
    man.lean(.9, 20, .5).lean(2.2, 0, .5)
    man.back.hold(1, 20, -130, .5).hold(2.4, -70, -150, .6)
    man.head.to(2.4, .5, r=-6)
    s.add(glitter(1130, 690, 170, 80, 14))
    s.cam((0, 10, 70, 1.34), (s.D, 60, 70, 1.44))

    # my horse and my sword
    s = f.shot(5, 5, 6)
    s.add(sky("dusk"), far_hills([ROCK[1], ROCK[3]], 420, .35, 44), meadow(650, *SAND, step=120))
    lord = s.add(rides(640, 846, s=1.06, front=(70, -150)))
    lord.front.hand.add(blade(180, 1.05))
    lord.front.hold(.4, 60, -280, .5)
    lord.rear(.8, -20, .5, .5)
    lord.gallop(2.3, s.D - 2.3, x=1240, ease=IN)
    lord.head.talk((.1, 2))
    s.add(dustcloud(700, 850, 600, n=26))
    s.cam((0, -110, 0, 1.12), (2.3, -80, -10, 1.2), (s.D, 60, 20, 1.12))

    # a year's pay from his own treasure
    s = f.shot(5, 6)
    s.add(*hall(590, a="#2b4fa0", b="#c98f28", bg="#ecd9b8", arch=None, windows=(330, 1270)))
    lord = s.add(bahram(560, 826))
    s.add(extra(more.box(0, 0, 170, 96, "#1f6f78"), 720, 852, 1.1), extra(more.box(0, 0, 150, 84, "#7c1f2c"), 330, 846, 1.1))
    s.add(Node("".join(C(-62 + j * 18 + k * 9, -k * 13, 10, GOLD, INK, 1.3) for k in range(4) for j in range(8 - k)), 720, 744, size=1.5))
    for i in range(6):
        x = 930 + i * 140
        p = s.add(soldier(x + 120, 838 + i % 2 * 8, i, flip=-1, front=(34, -110)))
        p.walk(0, .9, x=x, pace=.32)
        t = 1 + i * .5
        p.front.hold(t, 78, -140, .3).hold(t + .7, 40, -224, .4)
        purse = Node(P(cr([(-15, 14), (-19, -4), (-6, -18), (7, -18), (19, -3), (15, 15), (0, 19)], True), "#a8562a", INK, 1.5) + P("M-9 -17h18", "none", GOLD, 4), 640, 690, o=0, size=1.6)
        s.add(purse.to(t - .1, .05, o=1).to(t - .1, .5, x=x - 80, y=686).to(t + .45, .1, o=0))
        lord.front.hold(t - .2, 100, -160, .16).hold(t + .02, 72, -110, .26)
    s.cam((0, -40, 40, 1.2), (s.D, 110, 60, 1.28))

    # a feast as bright as spring
    s = f.shot(6, 0, 3)
    a = s.at(1)
    s.add(*hall(590, a="#1f6f78", b="#a8396b", bg="#f6ead0", arch=(800, 460, 470)))
    s.add(rug(800, 660, 1240, 200, "#7c1f2c", "#1a3277"), seat(800, 756, "#1f3a8a", s=1.16))
    lord = s.add(bahram(800, 712, s=1.16, seated=True, front=(56, -96), back=(-54, -70)))
    cup_ = Node(CUP, size=1.7)
    lord.front.hand.add(cup_)
    aim(lord.front, cup_, 0, 0, .01)
    lord.front.hold(.5, 60, -150, .6)
    aim(lord.front, cup_, .5, 0, .6)
    lord.talk((a, s.D - .2))
    lord.back.hold(a, -76, -140, .6)
    for i, (x, n) in enumerate(((330, 0), (510, 1), (1100, 3), (1280, 4))):
        p = s.add(noble(x, 834 + i % 2 * 8, n, s=1.06, seated=True, flip=1 if x < 800 else -1, front=(56, -84), back=(-46, -60)))
        c = Node(CUP, size=1.6)
        p.front.hand.add(c)
        aim(p.front, c, 0, 0, .01)
        p.front.hold(.7 + i * .15, 58, -140, .5)
        aim(p.front, c, .7 + i * .15, 0, .5)
        p.head.to(a + .2 + i * .1, .5, r=-6)
    girl = s.add(lady(150, 846, 0, s=1.04, seated=True, front=(20, -70), back=(48, -108)))
    girl.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
    play(girl, 0, s.D)
    s.add(feast(800, 856, True), petals(800, 260, 1500, 40))
    s.cam((0, -70, 10, 1.1), (s.D, 0, 20, 1.3))

    # what is left of the old kings
    s = f.shot(6, 3)
    a, b = s.at(1), s.at(2)
    s.add(*hall(590, a="#1f6f78", b="#a8396b", bg="#f6ead0", arch=None, windows=(120, 1480)))
    s.add(rug(800, 690, 1100, 170, "#7c1f2c", "#1a3277"))
    s.wash("#1a1f4a", (0, 0), (a, .3), (s.D, .34))
    kings = Node(None, 0, 300)
    for i, (x, robe, coat, beard, hair) in enumerate(((330, "#8a5a3c", "#d9a066", "#f1ece2", "#f1ece2"), (560, "#2f7a56", "#f0c25a", "#8d8478", "#8d8478"), (1040, "#c98f28", "#fbf0dc", "#241914", "#241914"), (1270, "#7a559c", "#e6bf73", "#4a3626", "#4a3626"))):
        go = a + .8 + i * (s.D - a - 2.4) / 3.4
        k_ = Node(None, x, 0, o=0, kids=[Node(None, 0, 0, glow=[170, "#fff0b077"])])
        who = Person(0, 130, robe, coat, "crown", beard, hair=hair, s=.86, **STAND)
        k_.add(who, Node(cloud(0, 0, .5), 0, 136, size=1.2))
        k_.to(.2 + i * .3, .6, o=.95).to(go, 1.2, o=0).to(go, 1.2, y=-46)
        kings.add(k_)
    s.add(kings)
    lord = s.add(bahram(800, 850, s=1.34, seated=True, front=(60, -100), back=(-54, -70)))
    lord.talk((.1, s.D - .4))
    lord.front.hold(.3, 78, -160, .6).hold(a, 60, -110, .6).hold(b, 86, -140, .6)
    lord.back.hold(b, -80, -138, .6)
    lord.head.to(.4, .5, r=-8).to(a, .6, r=4).swing("r", 5, 1.3, 0, b, s.D - .6)
    s.cam((0, 0, 20, 1.12), (a, 0, 10, 1.16), (s.D, 0, 90, 1.42))

    # a very old man stands up
    s = f.shot(7, 0, 2)
    a = s.at(1)
    s.add(*hall(590, a="#1f6f78", b="#a8396b", bg="#f6ead0", arch=(520, 380, 440), windows=(1060, 1420)))
    s.add(rug(800, 680, 1300, 180, "#7c1f2c", "#1a3277"))
    for i, (x, n, q) in enumerate(((330, 1, 1), (500, 4, 1), (1070, 0, -1), (1240, 3, -1))):
        p = s.add(noble(x, 834 + i % 2 * 8, n, s=1.04, seated=True, flip=q, front=(40, -70), back=(-46, -60)))
        p.head.to(.8 + i * .15, .5, r=-9)
    sits = s.add(old_man(790, 838, seated=True, front=(46, -66)))
    sits.lean(.1, 14, .7)
    sits.hide(.85, .25)
    stands = s.add(old_man(790, 842, o=0))
    stands.front.hand.add(stands.stick)
    stands.show(.8, .25)
    stands.hold.at.update(r=26, sy=.84)
    aim(stands.front, stands.stick, 0, -20, .01)
    stands.hold.to(1, 1.5, r=5, sy=1)
    aim(stands.front, stands.stick, 1, 0, 1.5)
    stands.head.swing("r", 3, .8, 0, 1, s.D)
    stands.front.shake(1.4, s.D, 2, .4)
    stands.back.hold(a, 30, -132, .7)
    s.cam((0, 0, 50, 1.2), (s.D, 0, 80, 1.6))

    # the Treasure of the Buffaloes: nobody knew where it was
    s = f.shot(7, 2, 3)
    m = s.at(0, .5)
    s.add(*country("dusk", 9))
    s.add(Node(soil([(L, 660), (150, 650), (500, 664), (900, 650), (1300, 662), (L + WIDE, 652)], 13), size=.8))
    den = Node(P(archp(-330, 150, 660, 330), "#c98a62", INK, 2.4) + P(archp(-300, 150, 600, 296), lg("#2a1a2e", "#6b4038"), INK, 2), 800, 800, size=1)
    s.add(den, Node(BUFFALO, 660, 944, s=.62, size=1), Node(BUFFALO, 940, 944, s=.62, sx=-1, size=1), Node(MANGER, 800, 948, s=.52, size=1.1), glitter(800, 930, 460, 170, 26), Node(None, 800, 860, glow=[300, "#ffe28a66"]).swing("s", .07, 2))
    for i, (x, q, t) in enumerate(((160, 1, 0), (520, -1, .3), (1050, 1, .2), (1450, -1, .5))):
        p = s.add(worker(x, 676, i, None, s=.86, flip=q))
        p.walk(.3 + t, 1.8, x=x + q * 130, pace=.5)
        p.front.hold(.6 + t, 34, -206, .5).hold(m + t, 70, -84, .5)
        p.head.to(.6 + t, .4, r=-6).to(m + t, .4, r=12).swing("r", 8, 1.6, t, m, s.D)
        p.turn(m + .4 + t, -q)
    s.cam((0, 0, -40, 1.12), (m, 0, 10, 1.14), (s.D, 0, 130, 1.36))

    # he did not even look at it
    s = f.shot(7, 3, 4)
    s.add(*country("day", 6), tent(1290, 720, .6))
    cart = Node(P("M-210 -26H210V-4H-210Z", "#a8743f", INK, 2), size=1.2)
    load = s.add(Node(None, -60, 806, kids=[cart, gold(BUFFALO, 0, -26, .92, 1, 0, 150, -120)]))
    for x in (-150, -50, 50, 150):
        load.add(Node(C(0, 0, 17, "#8a5a3c", INK, 2) + C(0, 0, 8, "none", "#5a3620", 2), x, 12, size=1.4).to(0, s.D, LINEAR, r=900))
    load.to(0, s.D, LINEAR, x=560)
    rope = Node(P("M206 -20L430 -96", "none", INK, 6) + P("M206 -20L430 -96", "none", "#d9b27a", 3.6), size=1.2)
    load.add(rope)
    for i, dx in enumerate((400, 520)):
        p = s.add(worker(-60 + dx, 822, i, None, front=(30, -104), back=(-40, -100)))
        p.walk(0, s.D, x=560 + dx, pace=.6)
        p.lean(0, 13, .3)
    lord = s.add(rides(1210, 850, s=.86, front=(80, -120)))
    lord.front.hold(.6, 140, -190, .7).shake(1.3, s.D, 5, .8)
    lord.head.to(.6, .5, r=6)
    s.cam((0, -40, 50, 1.16), (s.D, 100, 40, 1.24))

    # may your name live on
    s = f.shot(7, 4)
    s.add(sky("gold"), Node(None, 1180, 300, depth=.2, kids=[Node(None, glow=[360, "#fff3b088"]), Node(sunny(0, 0, 64)).to(0, 60, LINEAR, r=40)]), far_hills([ROCK[1], ROCK[3], ROCK[0]], 420, .35, 46), meadow(630, "#d9e6b4", "#a3c48c"))
    s.add(Node(more.house(80, 650, 240, 180) + more.house(360, 646, 200, 150), depth=.8, size=.9), trees(("blossom", 1400, 750, 420), ("blossom", 660, 700, 260)), *bed(), *stream())
    lord = s.add(rides(640, 690, s=.6))
    lord.step(0, s.D, x=1330, period=1)
    lord.front.hold(1, 100, -230, .7).shake(1.6, 5, 12, .6)
    for i, (x, n) in enumerate(((330, 0), (430, 1), (540, 4), (1040, 3), (1150, 2))):
        p = s.add(poor(x, 848 - i % 2 * 8, n, flip=1 if x < 900 else 1))
        p.front.hold(.4 + i * .25, 52, -214, .5).shake(1 + i * .25, s.D - 1, 15, .5)
        if p.at["s"] < .8:
            p.hold.swing("y", -14, .5, i * .2, .8, s.D - 1.4)
    man = s.add(farmer(800, 852))
    man.back.hold(.8, 40, -214, .5).shake(1.4, s.D - 1.2, 12, .6)
    s.add(petals(900, 300, 1500, 34))
    s.cam((0, -60, 30, 1.24), (s.D, 40, 20, 1.1))
    return f
