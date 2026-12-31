"""The birth of Siavash, and how Rostam brought him up."""
import episodes
import tales
from cast import *
from sets import *
from stage import Film
from kamus import whirl
from khosrow_child import giv, giv_rides
from manuchehr import aim, later
from forud import tus, tus_rides
from rostam_born import quilt
from seven_heroes import falcon
from shirin import tears

BLUE, LAPIS, YELLOW = "#2b4fa0", "#1f3a8a", "#f0c25a"
NIGHT_GRASS = ("#6f8f9f", "#4f7a6c")


def kavus(x, y, **k):
    return Person(x, y, "#1f6f78", "#d9762b", "crown", "#4a3626", **{"s": 1.16, "motif": "#f0d078", "sash": "#c4382f", "front": (34, -108), "back": (-28, -102), **k})


def girl(x, y, **k):
    """The girl of the forest, without her crown."""
    return Person(x, y, "#e39f8f", "#fbf0dc", "none", female=True, **{"s": 1.08, "motif": "#a8396b", "step": 14, "front": (28, -108), "back": (-24, -104), **k})


def queen(x, y, **k):
    """The same girl in yellow silk, with rubies."""
    return Person(x, y, YELLOW, "#f6d778", "diadem", female=True, **{"s": 1.1, "motif": "#c4382f", "step": 14, "front": (28, -108), "back": (-24, -104), **k})


def siavash(x, y, hat="none", **k):
    return Person(x, y, "#fbf0dc", "#2f7a56", hat, None, **{"s": 1.08, "motif": "#c98f28", "front": (30, -108), "back": (-26, -104), **k})


def siavash_rides(x, y, **k):
    return Horse(x, y, **{"s": .7, "col": "#2b2630", "cloth": "#c4382f", "robe": "#2f7a56", "trousers": "#fbf0dc", "hat": "none", "motif": "#c98f28", **k})


def nurse(x, y, **k):
    return Person(x, y, "#e39f8f", "#fbf0dc", "veil", female=True, **{"hatc": "#fffaf0", "motif": "#a8396b", "step": 14, "s": 1.06, "front": (62, -118), "back": (48, -104), **k})


def reader(x, y, **k):
    """The wise man who reads the sky."""
    return Person(x, y, "#5d6fb0", "#2b3570", "turban", "#f7f3ea", **{"hatc": GOLD, "motif": "#f0d078", "s": 1.18, **k})


def gudarz(x, y, **k):
    """Old Gudarz, red and white."""
    return Person(x, y, "#c4382f", "#fbf0dc", "helmet", "#fffdf6", **{"s": 1.16, "motif": "#c98f28", "front": (34, -108), "back": (-28, -102), **k})


def baby(s=.62, r=0, **k):
    return extra(more.baby(0, 0).replace("#c4382f", BLUE), 4, 6, s, r=r, size=1.4, **k)


def astrolabe():
    o = C(0, 0, 25, GOLD, INK, 1.8) + C(0, 0, 17, LAPIS, INK, 1) + "".join(P(f"M0 0L{math.cos(a) * 16:.1f} {math.sin(a) * 16:.1f}", "none", GOLD, 1.6) for a in (.4, 1.6, 2.7, 3.9, 5.2))
    return Node(o + C(0, -31, 6, "none", INK, 2) + P("M-14 9L14 -9", "none", "#f6dc8b", 3), 0, 20, size=1.7)


def cock():
    """The cock that wakes the morning; the head can turn. It stands at 0, 0."""
    tail = "".join(P(rib([(-26, -40), (-62, -76 - k * 14), (-84 + k * 12, -50 - k * 26)], [8, 12, 0], 12), c, INK, 1.2) for k, c in enumerate(("#1f6f78", BLUE, "#2f7a56")))
    body = P("M-8 -14V0M8 -14V0M-14 0H0M2 0H16", "none", "#c98f28", 4) + P(cr([(-38, -42), (-10, -52), (18, -66), (34, -46), (16, -16), (-16, -12)], True), "#d9762b", INK, 1.8) + P(cr([(-22, -40), (8, -42), (4, -22), (-16, -22)], True), "#8a2433", INK, 1.3)
    head = P(cr([(-14, 6), (-10, -26), (4, -42), (20, -32), (16, 6)], True), "#f0c25a", INK, 1.6) + P("M-6 -36q2 -16 8 -4q4 -16 9 -2q8 -10 6 6Z", "#c4382f", INK, 1.2) + P("M20 -34L36 -30L20 -25Z", "#c98f28", INK, 1.2) + C(10, -32, 2.6, "#111") + P("M18 -24q6 10 -2 14q-5 -6 2 -14Z", "#c4382f", INK, 1)
    a = Node(tail + body, size=1.4)
    a.head = Node(head, 20, -56, size=1.4)
    return a.add(a.head)


def forest(seed=1):
    """Between tall trees, green and dark."""
    far = "".join(cypress(L + 60 + i * 96, 610 + i * 37 % 40, 330 + i * 83 % 150) for i in range(21))
    near = Node(tales.chenar(140, 770, 560, 4, .05, ("#4f8a5a", "#6fa05a", "#3f7a4a", "#8fb05a")) + tales.chenar(1480, 770, 540, 8, -.06, ("#4f8a5a", "#6fa05a", "#3f7a4a", "#8fb05a")), size=.9, depth=.92)
    return [Node(far, depth=.6, size=.8), meadow(600, "#b9d3a0", "#7fa570", 54), near]


def roses(*places):
    """Rose bushes: (x, foot, size, colour)"""
    r, o = random.Random(3), ""
    for x, y, z, c in places:
        b = P(cr([(-80, 0), (-92, -46), (-50, -92), (6, -106), (60, -86), (92, -40), (80, 0)], True), "#4f8a5a", INK, 1.6)
        b += "".join(P(f"M{r.uniform(-74, 74):.0f} {r.uniform(-80, -8):.0f}q8 -9 16 0q-8 8 -16 0Z", "#7fb07a", "none", 0) for _ in range(34))
        for _ in range(17):
            a, h = r.uniform(-70, 70), r.uniform(-88, -10)
            b += C(a, h, 11, c, INK, 1) + P(f"M{a - 6:.0f} {h:.0f}a6 6 0 1 1 7 5a4 4 0 1 1 -2 -6", "none", "#fff3f0", 1.7)
        o += G(b, f"translate({x} {y}) scale({z})")
    return Node(o, size=1)


def wide_throne(x=800, y=742, s=1):
    """The golden seat for two under its little dome; they sit at y - 38 * s."""
    return Node(tales.sb_throne(0, 0), x, y, s=s, size=1.2)


def gems(x, y, w=260, **k):
    """Gold that is poured down."""
    return Node(None, x, y, dust=dict(n=46, box=[-w / 2, -30, w / 2, 20], vx=0, vy=150, sway=12, life=2, size=[3, 6], colors=[GOLD, "#f9e08a", "#fff3c4"]), **k)


def film():
    f = Film("siavash-birth", "#1f5a6a")
    woods, hills, green = forest(), far_hills(None, 430, .35, 8), meadow(640)
    palace = hall(560, a="#1f6f78", b="#c4382f", bg="#fbf0dc")
    night = hall(560, a="#1f6f78", b=LAPIS, bg="#e9e0cc", night=True)
    carpet_, dais = rug(800, 660, 1200, 180, "#7c1f2c", LAPIS), wide_throne()

    # the cock crows
    s = f.shot(0, 0, 1)
    s.add(sky("dawn"), sun(1180, 260, 1.2).to(0, s.D, y=170), drift(150, 1, 200, 12), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 18), meadow(645, *SAND, step=92))
    s.add(extra(more.tent(0, 0, 1, "#c4382f", "#f0c25a"), 150, 770, 1.15))
    crower = s.add(cock())
    crower.at.update(x=330, y=640, s=1.25)
    s.nodes.insert(-1, Node("".join(P(f"M{x} 0V-190", "none", INK, 15) + P(f"M{x} 0V-190", "none", "#a8743f", 11) for x in (-90, 0, 90)) + "".join(P(f"M-120 {y}H120", "none", INK, 13) + P(f"M-120 {y}H120", "none", "#c98f4a", 9) for y in (-176, -90)), 330, 816, size=1.1))
    for k in (0, 1):
        t = .5 + k * 1.1
        crower.head.to(t, .25, r=-34, y=-62).to(t + .7, .25, r=0, y=-56)
        s.add(Node("".join(P(f"M{r} {-r}A{r * 1.4:.0f} {r * 1.4:.0f} 0 0 1 {r} {r}", "none", "#c98f28", 5) for r in (22, 40, 58)), 390, 530, r=-30, o=0, size=1.3).to(t + .1, .15, o=1).to(t + .6, .2, o=0))
    one, two = s.add(tus_rides(-250, 840)), s.add(giv_rides(-560, 850))
    one.gallop(1, s.D - 1, x=1190)
    two.gallop(1, s.D - 1, x=860)
    bird = falcon(.8)
    one.front.hand.add(bird)
    one.front.hold(0, 84, -180, .01)
    aim(one.front, bird, 0, 0, .01)
    two.front.hand.add(spear(230))
    two.front.hold(0, 60, -200, .01)
    s.cam((0, -180, 60, 1.22), (1.2, -140, 50, 1.18), (s.D, 110, 40, 1.14))

    # in the forest
    s = f.shot(0, 1, 2)
    s.add(sky("day"), *woods)
    maid = s.add(girl(1150, 820, seated=True, flip=-1, front=(20, -120), back=(4, -114)))
    maid.head.to(0, .1, r=13)
    s.add(Node(None, 1150, 660, glow=[240, "#fff3c477"]).swing("s", .06, 2.4))
    one, two = s.add(tus_rides(-160, 836, s=.74)), s.add(giv_rides(-460, 850, s=.76))
    m = s.D * .5
    one.step(0, m, x=690, period=.8)
    two.step(0, m, x=390, period=.8)
    maid.head.to(m - .4, .4, r=-8)
    maid.front.hold(m - .2, 40, -96, .5)
    for i, h in enumerate((one, two)):
        h.front.hold(m + i * .3, 40, -176, .5)
        h.head.to(m + i * .2, .4, r=-6)
    s.cam((0, 150, 79, 1.3), (m, 20, 50, 1.16), (s.D, 60, 64, 1.24))

    # her night
    s = f.shot(0, 2)
    s.add(sky("day"), *woods)
    a = s.at(1)
    maid = s.add(girl(980, 832, s=1.18, flip=-1))
    one, two = s.add(tus(560, 834)), s.add(giv(400, 822))
    maid.talk((.2, a - .3), (a, s.D - .3))
    maid.front.hold(.2, 80, -150, .5).hold(a, 74, -120, .5).hold(a + 1.6, 30, -112, .6)
    maid.head.to(a + 1.6, .6, r=9)
    father = Person(40, 106, "#5b6b3a", "#5a1f2b", "turban", "#241914", s=.84, front=(70, -170), back=(-56, -120), flip=-1)
    father.front.hand.add(Node(P("M-5 0L-4 -50L3 -66L7 0Z", "#dfe7ee", INK, 1.3) + rect(-11, 0, 24, 6, GOLD, INK, 1), r=150, size=1.5))
    father.back.hand.add(Node(P("M-13 -12H13Q12 6 3 8V16H9V20H-9V16H-3V8Q-12 6 -13 -12Z", GOLD, INK, 1.3), r=20, size=1.6))
    father.swing("r", 5, 1.5)
    lost = girl(-120, 106, s=.7, flip=-1, front=(60, -140), back=(-50, -130))
    lost.walk(.4, a - .4, x=-190, pace=.4)
    s.add(thought(740, 285, father, lost, t=.4, s=1, light="#c4483a66").to(a - .3, .4, o=0))
    thief = [Person(x, 106, c, None, "turban", "#241914", s=.74, flip=fl, hatc="#4a4a52", motif="#6b5f78", front=(66, -150), back=(-30, -100)) for x, c, fl in ((10, "#3a3344", 1), (100, "#4a3f36", 1))]
    thief[0].front.hand.add(Node(crown(0, 0, 1.3), 0, -4, r=0, size=1.6))
    aim(thief[0].front, thief[0].front.hand.kids[0], 0, 0, .01)
    nag = Horse(-130, 108, .4, -1, "#8a5a3c", "#7a559c", "#3b2016")
    nag.at["r"] = 0
    nag.hold.swing("sy", .03, 1.1)
    for q in thief:
        q.walk(a + 1.4, s.D - a - 1.4, x=q.at["x"] + 60, pace=.5)
    s.add(thought(740, 285, nag, *thief, t=a, s=1, light="#c4483a66"))
    for i, p in enumerate((one, two)):
        p.front.hold(a + .6 + i * .3, 18, -128, .5)
        p.head.to(a + .6 + i * .3, .5, r=9)
    s.cam((0, 0, 40, 1.14), (s.D, 20, 53, 1.2))

    # I found her!
    s = f.shot(1, 0, 5)
    s.add(sky("day"), *woods)
    b, c = s.at(2), s.at(4)
    maid = s.add(girl(720, 770, s=1))
    maid.hold.swing("x", 1.4, .24, 0, b, c)
    one, two = s.add(tus(500, 834, s=1.2)), s.add(giv(1100, 836, s=1.2, flip=-1))
    one.talk((.1, b - .2))
    one.lean(.1, 8, .3).lean(b, 0, .4)
    one.front.hold(.1, 90, -160, .3).shake(.5, b, 14, .4).hold(b + .3, 80, -120, .4)
    two.talk((b, c - .2))
    two.lean(b, 9, .3).lean(c, 0, .4)
    two.front.hold(b, 50, -230, .3).shake(b + .4, c - .3, 14, .4).hold(c + .3, 34, -106, .5)
    maid.turn(b, -1)
    maid.turn(c, 1)
    maid.front.hold(.4, 20, -132, .5)
    man = s.add(Person(1740, 838, "#7a559c", "#e6bf73", "turban", "#8d8478", s=1.18, flip=-1, hatc="#2f7a56", front=(34, -108), back=(-28, -102)))
    s.nodes.remove(maid)
    s.nodes.insert(-3, maid)
    man.walk(c - 1.3, 1.3, x=880, pace=.36)
    man.front.hold(c, 92, -150, .4)
    man.back.hold(c, -88, -150, .4)
    man.talk((c + .1, s.D - .2))
    one.front.hold(c + .3, 34, -106, .5)
    one.head.to(c + .6, .5, r=8)
    two.head.to(c + .6, .5, r=8)
    s.cam((0, -60, 64, 1.24), (b, 50, 64, 1.24), (c, 0, 50, 1.18), (s.D, 0, 69, 1.26))

    # fit only for a king
    s = f.shot(1, 5, 7)
    s.add(*palace, carpet_, dais)
    a = s.at(1)
    ruler = s.add(kavus(800, 704, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    maid, one, two = s.add(girl(-60, 826)), s.add(tus(-240, 834)), s.add(giv(-400, 822))
    for p, x in ((maid, 550), (one, 400), (two, 260)):
        p.walk(0, 1.6, x=x, pace=.4)
        p.lean(1.8, 11, .4).lean(a, 0, .4)
    ruler.talk((1.3, a - .3), (a, s.D - .3))
    ruler.hold.swing("y", -4, .36, 0, 1.3, a)
    ruler.head.to(1.2, .3, r=-8).to(a, .4, r=0)
    ruler.front.hold(1.2, 30, -120, .4).hold(a, 92, -150, .5)
    deer = Node(None, kids=[Node(episodes.gazelle(), 0, 96, size=1.1).swing("y", 8, .7)])
    s.add(thought(1210, 290, deer, t=a, s=.9))
    s.cam((0, -110, 60, 1.18), (a, -50, 50, 1.16), (s.D, 30, 59, 1.22))

    # yellow silk and rubies
    s = f.shot(1, 7)
    s.add(*palace, carpet_, dais)
    s.add(kavus(706, 704, s=1.1, seated=True, front=(60, -84), back=(-54, -70)))
    lady_ = s.add(queen(894, 704, s=1.1, seated=True, flip=-1, front=(46, -86), back=(-40, -70)))
    lady_.head.to(.8, .7, r=8)
    s.add(gems(880, 470, 150, o=0).to(.3, .4, o=1))
    for i, (x, fl) in enumerate(((380, 1), (240, 1), (1220, -1), (1360, -1))):
        m = s.add(lady(x, 822 + i % 2 * 12, i, flip=fl, s=1.02))
        tray = Node(P("M-34 -6H34L22 12H-22Z", GOLD, INK, 1.4) + "".join(C(-22 + k * 11, -10 - k % 2 * 5, 7, ("#c4382f", "#2fa3ad", LAPIS)[k % 3], INK, .9) for k in range(5)), size=1.5)
        m.front.hand.add(tray)
        m.front.hold(0, 66, -120, .01)
        aim(m.front, tray, 0, 0, .01)
        m.back.hold(0, 50, -104, .01)
        m.walk(0, 1.1, x=x + fl * 90, pace=.45)
        m.lean(1.3, 10, .5)
    s.add(petals(800, 240, 1300, 22))
    s.cam((0, 40, 105, 1.42), (s.D, 0, 50, 1.18))

    # a child in spring
    s = f.shot(2, 0, 2)
    s.add(sky("day"), sun(300, 170), drift(160, 1, 700, 12), hills, green, trees(("blossom", 150, 730, 420), ("cypress", 330, 720, 340), ("cypress", 1270, 720, 340), ("blossom", 1450, 730, 420)))
    a = s.at(1)
    s.add(rug(800, 690, 1000, 150, "#7c1f2c", LAPIS))
    mum = s.add(queen(700, 800, s=1.18, seated=True, front=(44, -72), back=(26, -62)))
    babe = baby(.66)
    mum.front.hand.add(babe)
    mum.head.at["r"] = 12
    mum.hold.swing("r", 2, 2.4)
    s.add(Node(None, 760, 700, glow=[210, "#ffe9a099"]).swing("s", .07, 2.2))
    dad = s.add(kavus(1500, 830, flip=-1))
    dad.walk(.4, a - 1.4, x=960, pace=.5)
    dad.lean(a - .9, 10, .5).lean(a + .6, 0, .5)
    dad.front.hold(a - .9, 90, -96, .5)
    dad.back.hold(a - .9, 74, -88, .5)
    babe.to(a - .1, .2, o=0)
    held = later(baby(.66), a - .1)
    dad.front.hand.add(held)
    dad.front.hold(a + .3, 66, -176, .6)
    dad.back.hold(a + .3, 50, -160, .6)
    aim(dad.front, held, a + .3, 0, .6)
    dad.talk((a + .3, s.D - .3))
    mum.front.hold(a + .3, 50, -120, .6)
    mum.head.to(a + .3, .5, r=-6)
    s.add(petals(800, 260, 1500, 40))
    s.cam((0, -60, 93, 1.36), (a - 1, 0, 53, 1.2), (s.D, 30, 64, 1.24))

    # the troubled stars
    s = f.shot(2, 2, 3)
    s.add(sky("night"), twinkle(30), moonlight(300, 190), far_hills(more.NIGHT, 470, .35, 28), meadow(650, *NIGHT_GRASS), trees(("cypress", 1420, 760, 420), ("blossom", 170, 760, 330)))
    s.add(Node(G("".join(rect(k * 60, -84, 14, 90, "#b23a2c", INK, 1.2) for k in range(35)) + rect(0, -78, 2080, 13, "#b23a2c", INK, 1.2) + rect(0, -30, 2080, 13, "#b23a2c", INK, 1.2), "translate(-240 0)"), 0, 760, size=.8))
    man = s.add(reader(560, 836))
    disc = astrolabe()
    man.front.hand.add(disc)
    man.front.hold(0, 70, -150, .01)
    aim(man.front, disc, 0, 0, .01)
    m = s.D * .5
    man.front.hold(.4, 66, -212, .8)
    aim(man.front, disc, .4, 0, .8)
    man.head.to(.3, .8, r=-13).to(m + .8, .8, r=12)
    signs = ((820, 300), (900, 215), (1000, 260), (1080, 190), (1170, 270), (1060, 340), (930, 350))
    s.add(Node(P("M" + "L".join(f"{x} {y}" for x, y in signs) + "Z", "none", "#f0d078", 2, .7), o=0, size=1).to(.6, 1, o=1).to(m, .8, o=.2))
    for i, (x, y) in enumerate(signs):
        s.add(Node(flower(0, 0, 9, "#f6e7b0", "#fff", 5), x, y, o=0, size=2, kids=[Node(None, glow=[34, "#fff3b0aa"])]).to(.5 + i * .12, .3, o=1).swing("x", 9, .7 + i * .06, i * .2, m, s.D).swing("y", 7, .6 + i * .05, i * .3, m, s.D).to(m + i * .1, .8, o=.55))
    s.add(Node(cloud(0, 0, 1.3, 1, "#4a5578", "#8f9fc4"), 1500, 270, o=.9, size=1).to(m - .6, 2.6, x=1040))
    man.back.hold(m + .8, 6, -134, .7)
    man.front.hold(m + .9, 56, -124, .7)
    aim(man.front, disc, m + .9, 0, .7)
    s.cam((0, 30, 29, 1.12), (s.D, 0, 53, 1.2))

    # no better nurse
    s = f.shot(2, 3)
    s.add(*palace, carpet_, dais)
    a = s.at(1)
    s.add(kavus(706, 704, s=1.1, seated=True, front=(56, -80), back=(-54, -70)).nod(a + 1.6))
    s.add(queen(894, 704, s=1.1, seated=True, flip=-1, front=(46, -86), back=(-40, -70)))
    maid = s.add(nurse(270, 830))
    babe = baby(.62)
    maid.front.hand.add(babe)
    hero = s.add(rostam(1640, 838, s=1.3, flip=-1, front=(34, -106)))
    m = a - 1.4
    hero.walk(0, m, x=490, pace=.42)
    hero.front.hold(m - .4, 90, -110, .5)
    hero.back.hold(m - .4, 74, -96, .5)
    babe.to(m + .4, .2, o=0)
    held = later(baby(.7), m + .4)
    hero.front.hand.add(held)
    hero.front.hold(m + .7, 40, -110, .6)
    hero.back.hold(m + .7, -20, -98, .6)
    aim(hero.front, held, m + .7, -8, .6)
    maid.front.hold(m + .8, 30, -112, .6)
    maid.back.hold(m + .8, 10, -106, .6)
    hero.turn(a - .1, 1)
    hero.head.to(m + .9, .5, r=12).to(a + .2, .4, r=0).to(s.D - 1.4, .5, r=12)
    hero.talk((a, s.D - .5))
    hero.hold.swing("r", 1.8, 2.2, 0, a, s.D)
    s.cam((0, 60, 50, 1.14), (a, -100, 64, 1.24), (s.D, -190, 105, 1.42))

    # the rose garden
    garden = [sky("dawn"), drift(150, 1, 500, 8), far_hills([ROCK[4], ROCK[0]], 430, .35, 38), green, Node(scenes.pool(1130, 700, 260, 70), size=1, depth=.95)]
    bushes = roses((120, 730, 1.3, "#d8432f"), (330, 700, 1, "#f3a9c0"), (1330, 730, 1.15, "#d8432f"), (1500, 760, 1.35, "#fbf0dc"), (800, 690, .85, "#e58aa0"))
    s = f.shot(3, 0, 1)
    s.add(*garden, bushes, petals(800, 300, 1400, 20))
    hero = s.add(rostam(640, 830, s=1.24, seated=True, front=(54, -90), back=(-46, -66)))
    boy = s.add(siavash(1240, 834, s=.5, flip=-1, front=(66, -150)))
    bloom = Node(P("M0 20V-16", "none", "#2f6239", 4) + C(0, -24, 14, "#d8432f", INK, 1.3) + P("M-8 -24a8 8 0 1 1 9 7a5 5 0 1 1 -3 -8", "none", "#fff3f0", 2), size=2)
    boy.front.hand.add(bloom)
    aim(boy.front, bloom, 0, 0, .01)
    boy.walk(0, s.D * .5, x=770, pace=.3)
    bloom.to(s.D * .62, .1, o=0)
    got = later(Node(bloom.art, size=1.4), s.D * .62, .1)
    hero.front.hand.add(got)
    hero.front.hold(s.D * .45, 90, -80, .5).hold(s.D * .7, 40, -124, .6)
    aim(hero.front, got, s.D * .7, 0, .6)
    boy.front.hold(s.D * .7, 40, -230, .4)
    hero.head.to(s.D * .4, .5, r=11)
    s.cam((0, 40, 64, 1.24), (s.D, -40, 105, 1.42))

    # to ride and to shoot
    s = f.shot(3, 1, 1.5)
    s.add(sky("day"), sun(1240, 170), drift(170, 1, 300, 12), hills, green)
    mark = Node(P("M-30 60L0 -40L30 60", "none", INK, 13) + P("M-30 60L0 -40L30 60", "none", "#a8743f", 8) + "".join(C(0, -70, q, c, INK, 1.4) for q, c in ((58, "#fbf0dc"), (42, "#c4382f"), (26, "#fbf0dc"), (11, "#c4382f"))), 1350, 740, size=1.3)
    s.add(mark)
    hero = s.add(rostam(420, 836, s=1.22, front=(34, -106)))
    boy = s.add(siavash_rides(-160, 800, s=.5))
    wood = bow(s=.85)
    boy.front.hand.add(wood)
    boy.front.hold(0, 112, -164, .01)
    boy.back.hold(0, 40, -164, .01)
    boy.gallop(0, s.D * .62, x=880, ease=OUT)
    t = s.D * .56
    x1 = 760 + 60
    s.add(arrow(t, 930, 616, 1342, 668, .35, drop=4, s=.8))
    mark.swing("r", 5, .2, 0, t + .36, t + .9)
    hero.front.hold(.4, 92, -170, .5).hold(t + .5, 50, -230, .4)
    hero.talk((.4, 1.8))
    s.cam((0, -140, 53, 1.2), (s.D, 90, 48, 1.18))

    # the lasso, and justice
    s = f.shot(3, 1.5, 2)
    s.add(*garden, bushes)
    hero = s.add(rostam(500, 836, s=1.24, front=(34, -106)))
    boy = s.add(siavash(760, 834, s=.72))
    ring = whirl()
    ring.at["s"] = .8
    boy.front.hand.add(ring)
    boy.front.hold(0, 40, -240, .01)
    aim(boy.front, ring, 0, 0, .01)
    s.add(Node(P("M0 0V-150", "none", INK, 22) + P("M0 0V-150", "none", "#a8743f", 17) + C(0, -156, 13, "#c98f28", INK, 1.6), 1130, 826, size=1.2))
    t = s.D * .34
    ring.to(t, .06, o=0)
    boy.front.hold(t - .1, 84, -150, .2)
    loop = P(cr([(-60, 0), (0, -20), (60, 0), (0, 20)], True), "none", INK, 8) + P(cr([(-60, 0), (0, -20), (60, 0), (0, 20)], True), "none", "#e6bf73", 5)
    ropes = s.add(Node(loop, 820, 700, s=.6, o=0, size=1.3).to(t, .04, o=1).to(t + .04, .4, LINEAR, x=1130, y=712, r=360).to(t + .46, .3, s=.4), Node(P("M0 0Q170 40 300 -8", "none", INK, 7) + P("M0 0Q170 40 300 -8", "none", "#e6bf73", 4), 820, 722, o=0, sx=.1, size=1.3).to(t, .04, o=1).to(t + .04, .4, LINEAR, sx=1))
    for rope in ropes:
        rope.to(t + .95, .15, o=0)
    scale = Node(P("M0 -96V70M-40 74H40", "none", INK, 11) + P("M0 -96V70M-40 74H40", "none", GOLD, 7), size=1.4, kids=[Node(P("M-96 0H96", "none", INK, 9) + P("M-96 0H96", "none", GOLD, 5) + "".join(P(f"M{x} 0L{x - 30} 66M{x} 0L{x + 30} 66", "none", INK, 1.8) + P(f"M{x - 36} 66H{x + 36}Q{x} 100 {x - 36} 66Z", GOLD, INK, 1.6) for x in (-92, 92)), 0, -84, size=1.4, r=14).to(t + 1.2, 1.3, r=0)])
    s.add(thought(690, 300, scale, t=t + .8, s=.85))
    hero.front.hold(t + .8, 90, -160, .5)
    hero.talk((t + .9, s.D - .1))
    boy.turn(t + 1, -1)
    boy.head.to(t + 1.1, .4, r=-9)
    s.cam((0, 0, 42, 1.16), (s.D, -40, 59, 1.22))

    # as tall as a cypress
    s = f.shot(3, 2, 4)
    s.add(*garden, bushes, trees(("cypress", 1010, 800, 560), depth=1))
    a = s.at(1)
    sizes = (.5, .74, 1.12)
    step = max(1, (a - .6) / 3)
    for i, z in enumerate(sizes):
        boy = s.add(siavash(800, 834, s=z, o=0 if i else 1))
        if i:
            boy.to(i * step - .15, .3, o=1).to(i * step - .15, .5, BACK, s=z)
        if i < 2:
            boy.to((i + 1) * step - .1, .3, o=0)
    hero = s.add(rostam(470, 838, s=1.24, front=(34, -106)))
    hero.head.to(step, .5, r=5).to(2 * step, .5, r=0)
    hero.front.hold(2 * step, 80, -170, .5).hold(a, 34, -106, .5)
    boy.turn(a - .3, -1)
    boy.talk((a, s.D - .4))
    boy.front.hold(a, 24, -122, .6)
    s.add(thought(740, 262, portrait("crown", "#4a3626", s=1.1), t=a + .1, s=.85))
    hero.nod(a + 1.2)
    s.cam((0, 60, 53, 1.2), (a, 0, 42, 1.16), (s.D, -40, 59, 1.22))

    # gold from the roofs
    s = f.shot(3, 4)
    s.add(sky("day"), drift(130, 1, 300, 12), far_hills([ROCK[4], ROCK[2]], 380, .35, 48))
    roofs = ((-180, 330, 400), (170, 300, 320), (500, 300, 430), (860, 330, 340), (1210, 300, 410), (1530, 300, 330))
    pals = (("#1f6f78", "#c4382f"), ("#c98f28", "#2b4fa0"), ("#7a559c", "#c98f28"), ("#2f7a56", "#d9762b"))
    for i, (x, w, h) in enumerate(roofs):
        for k in range(2):
            p = s.add((lady if (i + k) % 2 else noble)(x + 80 + k * 130, 700 - h + 66, i + k * 2, s=.62, depth=.9, front=(64, -190), back=(-56, -180)))
            p.swing("y", -5, .8, i * .2 + k * .4)
        o = tiles(x, 700 - h, w, h, *pals[i % 4], "#f3e2c2", 28) + merlons(x, 700 - h, w, "#1f6f78") + rect(x - 4, 700 - h + 14, w + 8, 24, LAPIS, GOLD, 2) + "".join(P(archp(x + q, 704, 84, 130), "#5a3620", GOLD, 4) for q in (40, w - 124)) + "".join(P(archp(x + q, 700 - h + 150, 60, 84), LAPIS, GOLD, 4) for q in (52, w - 112))
        s.add(Node(o, size=.8, depth=.9))
        s.add(gems(x + 150, 700 - h + 40, 260, depth=.9))
    s.add(Node(rect(L, 696, WIDE, 500, lg("#ead2a8", "#cfae7c"), INK, 1.8), depth=.95, size=.5))
    hero, boy = s.add(rakhsh(140, 838, True, s=.82)), s.add(siavash_rides(470, 846, s=.8))
    hero.step(0, s.D, x=720, period=1)
    boy.step(0, s.D, x=1060, period=1.05)
    boy.front.hold(1, 60, -220, .6).shake(1.6, s.D, 9, .7)
    for i in range(3):
        s.add(knight(-130 - i * 210, 836, i, s=.62)).step(0, s.D, x=430 - i * 210, period=1)
    s.add(gems(500, 330, 700).to(0, s.D, LINEAR, x=1080))
    s.cam((0, -130, 40, 1.14), (s.D, 90, 40, 1.14))

    # three hundred servants
    s = f.shot(4, 0, 2)
    s.add(*palace, carpet_, dais)
    a = s.at(1)
    for row in range(3):
        for i in range(4):
            for q in (-1, 1):
                x, y = 800 + q * (330 + i * 118 + row * 40), 640 + row * 52
                p = s.add((noble if (i + row) % 2 else lady)(x, y, i + row, s=.66 + row * .11, flip=-q, front=(46, -118), back=(30, -108)))
                p.lean(1.2 + i * .12, 9, .5)
                if row == 2 and i % 2 == 0:
                    p.front.hand.add(Node(P("M-12 -4H12L7 12H-7Z", GOLD, INK, 1.3), size=1.4))
                    s.add(Node(None, x - q * 44, y - 118, dust=dict(n=8, box=[-4, -4, 4, 4], vx=6, vy=-46, sway=14, life=2.6, size=[4, 11], colors=["#ffffff55", "#d9d3ee55"])))
    ruler = s.add(kavus(800, 704, seated=True, front=(56, -80), back=(-54, -70)))
    boy = s.add(siavash(-60, 834, s=1.14))
    boy.walk(0, a, x=560, pace=.5)
    down = s.add(later(siavash(560, 834, s=1.14, seated=True, front=(74, -30), back=(54, -28)), a, .25))
    boy.hide(a, .25)
    down.lean(a + .1, 30, .6)
    m = a + (s.D - a) * .45
    down.lean(m - .4, 0, .4)
    down.hide(m, .25)
    ruler.hide(a + .5, .25)
    up = s.add(later(kavus(800, 760, flip=-1), a + .5, .25))
    up.walk(a + .8, m - a - .6, x=660, y=832, pace=.45)
    son_ = s.add(later(siavash(560, 834, s=1.14), m, .25))
    son_.front.hold(m + .3, 108, -140, .5)
    up.front.hold(m + .3, 112, -146, .5)
    up.lean(m + .4, 6, .5)
    son_.lean(m + .4, 6, .5)
    s.cam((0, 0, 20, 1.08), (a, -40, 40, 1.14), (s.D, -150, 93, 1.36))

    # thanks
    s = f.shot(4, 2, 3)
    s.add(*palace, rug(800, 680, 1000, 160, "#7c1f2c", LAPIS))
    ruler = s.add(kavus(860, 832, s=1.24, seated=True, front=(70, -36), back=(50, -34)))
    boy = s.add(siavash(610, 832, s=1.18, seated=True, front=(40, -70), back=(-34, -62)))
    ruler.lean(0, 24, .01)
    ruler.lean(.9, 0, .7)
    ruler.front.hold(1, 58, -178, .8)
    ruler.back.hold(1, -52, -178, .8)
    ruler.head.to(1, .7, r=-11)
    ruler.talk((1.4, s.D - .4))
    boy.front.hold(1.8, 28, -128, .6)
    boy.back.hold(1.8, 8, -122, .6)
    boy.head.to(1.8, .6, r=8)
    s.add(Node(P("M800 -100L560 860H1160L960 -100Z", "#fff3c4", "none", 0, .17), o=0, size=.4).to(1, 1, o=1), Node(None, 860, 560, glow=[360, "#fff0b066"], o=0).to(1, 1, o=1))
    s.cam((0, -20, 64, 1.24), (s.D, 0, 93, 1.36))

    # a week of music
    s = f.shot(4, 3, 4)
    s.add(sky("night"), twinkle(30), moonlight(1250, 180), far_hills(more.NIGHT, 440, .35, 28), meadow(640, *NIGHT_GRASS), trees(("blossom", 130, 740, 400), ("cypress", 330, 730, 330), ("blossom", 1470, 740, 400), ("cypress", 1290, 730, 330)))
    s.add(rug(800, 680, 1240, 170, "#7c1f2c", LAPIS))
    s.add(kavus(650, 736, s=1.04, seated=True), siavash(950, 736, s=1.02, seated=True, flip=-1))
    for i, (x, fl, art) in enumerate(((330, 1, "lute"), (500, 1, "harp"), (1110, -1, "harp"), (1280, -1, "lute"))):
        m = s.add((lady if i % 2 else noble)(x, 830, i, s=1.04, flip=fl, seated=True, front=(20, -70), back=(48, -108)))
        m.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48) if art == "lute" else extra(more.harp(0, 0, .8), 44, -70, .9))
        m.front.shake(0, s.D, 13, .42)
        m.hold.swing("r", 2, 1.7, i * .25)
    dance = s.add(lady(800, 838, 0, s=1.02, front=(50, -220), back=(-60, -150)))
    dance.swing("x", 50, 2.6).swing("sx", .5, 2.6, .25)
    dance.front.shake(0, s.D, 20, 1.3)
    dance.back.shake(0, s.D, 20, 1.3)
    s.add(candle(470, 836, .8), candle(1150, 836, .8), petals(800, 260, 1400, 30))
    s.cam((0, -60, 50, 1.18), (s.D, 40, 64, 1.24))

    # the golden crown
    s = f.shot(4, 4)
    s.add(*palace, carpet_, dais)
    ruler = s.add(kavus(860, 826, s=1.18, flip=-1))
    boy = s.add(siavash(640, 834, s=1.14))
    boy.lean(.2, 10, .5)
    m = s.D * .5
    gold = Node(crown(0, 0, 1.25), 0, -4, size=1.8, kids=[Node(None, 0, -10, glow=[80, "#ffe9a0aa"])])
    ruler.front.hand.add(gold)
    ruler.front.hold(0, 70, -120, .01)
    aim(ruler.front, gold, 0, 0, .01)
    ruler.front.hold(.4, 92, -226, m - .5)
    aim(ruler.front, gold, .4, 0, m - .5)
    gold.to(m + .1, .15, o=0)
    crowned = s.add(later(siavash(640, 834, "crown", s=1.14), m + .1, .15))
    boy.hide(m + .15, .15)
    crowned.lean(0, 10, .01)
    crowned.lean(m + .4, 0, .5)
    ruler.front.hold(m + .5, 80, -150, .5)
    for i, x in enumerate((250, 380, 1130, 1270)):
        p = s.add(noble(x, 820 + i % 2 * 14, i, s=1.02, flip=1 if x < 800 else -1))
        p.front.hold(m + .5 + i * .1, 50, -226, .4)
        p.swing("y", -6, .5, i * .2, m + .7, s.D)
    s.cam((0, -40, 93, 1.36), (s.D, -40, 64, 1.24))

    # his mother died
    s = f.shot(5, 0, 2)
    room = [*night, curtain(-60, 1, 640, "#5d6fb0"), curtain(1660, -1, 640, "#5d6fb0")]
    bed = [Node(P("M-250 0V-60H250V0Z", "#a8743f", INK, 1.8) + vine(-240, -30, 240, -30, 14, GOLD, 50), 1010, 750, size=1.1), quilt(1010, 694, 460, 80, "#fbf0dc"), Node(crown(0, 0, 1.3), 1010, 620, size=1.6), candle(720, 700, 1), candle(1310, 700, 1)]
    s.add(*room, rug(800, 700, 1100, 140, "#1f3f4a", LAPIS), *bed)
    s.add(petals(1010, 500, 460, 8))
    a = s.at(1)
    boy = s.add(siavash(120, 834, "crown", s=1.14))
    boy.walk(0, a, x=520, pace=.7)
    boy.head.to(.4, .8, r=13)
    down = s.add(later(siavash(520, 834, s=1.16, seated=True, front=(20, -130), back=(4, -124)), a, .3))
    boy.hide(a + .05, .3)
    s.add(Node(crown(0, 0, 1.3), 590, 570, o=0, size=1.6).to(a, .05, o=1).to(a + .05, .7, IN, x=680, y=796, r=160))
    rip = Node(P("M-8 -140L10 -122L-6 -106L12 -88L-2 -76L-20 -90L-16 -112L-24 -126Z", "#f3e2c2", INK, 1.4), size=1.4)
    down.hold.kids.insert(2, later(rip, a + 1))
    down.front.hold(a + .5, 26, -118, .3).hold(a + 1, 60, -90, .25).hold(a + 1.9, 16, -196, .5).hold(a + 3.2, 20, -132, .6)
    down.back.hold(a + .5, -6, -116, .3).hold(a + 1, -50, -90, .25).hold(a + 1.9, -14, -196, .5).hold(a + 3.2, 4, -126, .6)
    down.head.to(a + .4, .6, r=14)
    down.hold.swing("r", 2.4, 1.3, 0, a + 3, s.D)
    tears(down, a + 1, s.D)
    s.add(later(Node(None, 520, 640, dust=dict(n=26, box=[-30, -20, 30, 0], vx=0, vy=60, sway=16, life=1.6, size=[3, 8], colors=["#8a7a6699", "#6a5f5588"])), a + 2, .2).to(a + 3.8, .5, o=0))
    dusk, t = [(0, .1)], a + 2.6
    while t < s.D - 1.2:
        dusk += [(t, .1), (t + .5, .5), (t + .8, .5), (t + 1.2, .1)]
        t += 1.5
    s.wash("#0d1a47", *dusk, (s.D, .1))
    s.cam((0, 0, 50, 1.14), (a, -40, 53, 1.2), (s.D, -170, 113, 1.46))

    # the heroes weep with him
    s = f.shot(5, 2, 4)
    s.add(*room, rug(800, 700, 1100, 140, "#1f3f4a", LAPIS), *bed)
    a = s.at(1)
    boy = s.add(siavash(560, 834, s=1.16, seated=True, front=(20, -130), back=(4, -124)))
    boy.hold.kids.insert(2, Node(rip.art, size=1.4))
    boy.head.to(0, .01, r=14)
    boy.hold.swing("r", 2, 1.5, 0, 0, a)
    old, one, two = s.add(gudarz(1500, 836, flip=-1)), s.add(tus(1660, 822, flip=-1)), s.add(giv(1820, 836, flip=-1))
    for p, x in ((old, 760), (one, 950), (two, 1110)):
        p.walk(0, a - 1.5, x=x, pace=.55)
        p.head.to(a - 1.3, .6, r=12)
        p.front.hold(a - 1.2, 20, -138, .6)
        tears(p, a - 1, s.D)
    tears(boy, 0, s.D)
    old.front.hold(a - .3, 84, -108, .7)
    old.lean(a - .2, 10, .6)
    old.talk((a, s.D - .3))
    boy.head.to(a + .8, .7, r=-4)
    s.cam((0, 40, 50, 1.16), (a, -60, 53, 1.2), (s.D, -110, 101, 1.4))

    # paradise, and a quiet heart
    s = f.shot(5, 4)
    s.add(*room, Node(rect(L, T, WIDE, HIGH, "#f0c9b0"), o=0, size=.2).to(s.at(1), 2, o=.22), rug(800, 700, 1100, 140, "#1f3f4a", LAPIS), *bed[4:])
    a = s.at(1)
    boy = s.add(siavash(560, 834, s=1.2, seated=True, front=(20, -112), back=(4, -106)))
    boy.head.to(.3, .8, r=-10)
    old = s.add(gudarz(770, 836, s=1.2, flip=-1, front=(80, -108)))
    old.talk((.1, a - .3))
    old.back.hold(.1, -70, -190, .7).hold(a, -28, -102, .7)
    heaven = Node(None, kids=[Node(None, 0, -10, glow=[330, "#fff3c4cc"]).swing("s", .05, 3), Node(G(roses((-190, 106, .8, "#d8432f"), (190, 106, .8, "#f3a9c0")).art, "") + cypress(-100, 104, 190) + cypress(104, 104, 190), size=1.1), queen(0, 100, s=.86, front=(60, -140), back=(-54, -130))])
    s.add(thought(1160, 385, heaven, t=.2, s=1.05))
    s.add(petals(1160, 230, 500, 16))
    boy.talk((a + 1, a + 1.8))
    boy.front.hold(a + .6, 24, -96, .8)
    boy.back.hold(a + .6, -40, -62, .8)
    boy.head.to(a + 1, .9, r=0)
    s.cam((0, 60, 40, 1.14), (s.D, 0, 50, 1.19))
    return f
