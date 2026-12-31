"""Alexander and King Foor of India."""
from cast import *
from sets import *
from stage import Film
from alexander_wonders import alexander, hoard, rides
from kaveh import smith
from kayd import INDIA, desk, guard
from manuchehr import aim, later
from nowzar import horn
from puladvand import kettle, stick

ALEXANDER = {"col": "#26222c", "cloth": "#f0c25a", "mane": "#0f0c14"}  # his black horse
STAND = {"front": (34, -108), "back": (-28, -102)}
STEEL, RUST = "#8793a3", "#20242b"


def foor(x, y, **k):
    return Person(x, y, "#c98f28", "#5a2a6a", "crown", "#1b1118", **{"skin": INDIA, "s": 1.34, "motif": "#f0d078", **STAND, **k})


def foor_rides(x, y, **k):
    """Foor, as strong as a lion, on a horse like a dragon."""
    return Horse(x, y, **{"s": 1.04, "flip": -1, "col": "#8a3a24", "cloth": "#2f7a56", "mane": "#2a120c", "robe": "#5a2a6a", "trousers": "#c98f28", "hat": "crown", "beard": "#1b1118", "skin": INDIA, "motif": "#f0d078", **k})


def savorg(x, y, crowned=False, **k):
    return Person(x, y, "#1f6f78", "#fbf0dc", "crown" if crowned else "turban", "#4a3626", **{"skin": INDIA, "hatc": "#c98f28", "s": 1.14, "motif": "#c98f28", **STAND, **k})


def wise(x, y, i=0, **k):
    robe, coat, beard = (("#fbf0dc", "#2b4fa0", "#f7f3ea"), ("#7a559c", "#c9d5e2", "#8d8478"), ("#5b6b3a", "#f0c25a", "#e6e0d6"))[i % 3]
    return Person(x, y, robe, coat, "cap", beard, **{"hatc": ("#8a2433", "#1f6f78", "#33304a")[i % 3], "s": 1.06, **STAND, **k})


def indian(x, y, i=0, **k):
    return Person(x, y, ("#2f7a56", "#d9762b", "#a8396b", "#1f6f78")[i % 4], None, "turban", "#1b1420", **{"skin": INDIA, "hatc": ("#c98f28", "#c4382f")[i % 2], "s": 1.0, **STAND, **k})


class Iron(Node):
    """An iron horse with an iron rider on a cart; x, y is the ground under its wheels."""

    def __init__(self, x, y, s=.6, flip=1, col="#a7b0bd", spots=None, robe="#6b7688", rider=True, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        big, dark = max(.8, 1.1 * s), "#2b3038"
        self.hold = Node(None, 0, -300)
        leg = lambda a, b, c: rib([(a, 40), (a + b, 120), (a + c, 170), (a + c, 216)], [30, 16, 10, 9])
        hoof = lambda a: P(f"M{a - 10} 212L{a + 10} 212L{a + 16} 232L{a - 13} 232Z", dark, INK, 1.2)
        o = feather([(-160, -22), (-206, 10), (-214, 90), (-196, 170)], [10, 22, 20, 2], dark, dark, 8, "#6b5f78")
        o += union([leg(104, 6, 0), leg(-98, -8, 0)], mix(col, "#8a86a0", .2), 1.5) + hoof(104) + hoof(-98) + union([leg(140, 8, 6), leg(-136, -10, -4)], col, 1.5) + hoof(146) + hoof(-140)
        o += scenes.horse(0, 0, 1, col, 1, "#5a6270", dark, False)[0]
        if spots:
            o += "".join(P(cr([(a - r, b), (a, b - r * .7), (a + r, b), (a, b + r * .7)], True), spots, "none", 0, .9) for a, b, r in ((-130, -14, 17), (-96, 30, 15), (-138, 34, 11), (112, -20, 15), (134, 26, 13), (100, 44, 9), (186, -76, 10), (206, -126, 8), (-84, -36, 9)))
        for q in ([(-172, -10), (-120, 8), (-70, 2)], [(78, 2), (130, -4), (180, 8)], [(-84, -58), (-90, 10), (-78, 72)], [(92, -62), (102, 0), (92, 68)], [(178, -104), (206, -96), (226, -126)]):
            o += P(cr(q), "none", RUST, 1.6) + "".join(C(a, b, 3, "#e08a4a", RUST, .8) for a, b in sample(q, 7))
        o += rect(-200, 230, 420, 20, "#7a4a2a", INK, 2) + "".join(C(a, 241, 4, GOLD, INK, .8) for a in range(-184, 216, 28))
        wheel = C(0, 0, 34, "#5a3620", INK, 2.2) + C(0, 0, 25, "#c98f5a", INK, 1.2) + "".join(P(f"M0 0l{math.cos(q) * 25:.1f} {math.sin(q) * 25:.1f}", "none", "#5a3620", 4) for q in (j * math.pi / 4 for j in range(8))) + C(0, 0, 7, GOLD, INK, 1.2)
        man = scenes.rider(robe, "#6f7788", motif="#aeb8c6") + P(rib([(2, -196), (3, -216)], [10, 9], 4), STEEL, INK, 1.1) + face(4, -236, 1.22, skin="#a9b3c0", hair=RUST) + helmet(5, -250, 1.2).replace(GOLD, STEEL)
        man += lib.arm(32, -172, 120, -190, robe, 17, "#a9b3c0", 1) + G(P("M-90 0H150", "none", INK, 9) + P("M-90 0H150", "none", STEEL, 5.5) + P("M148 -10L190 0L148 10Z", "#dfe7ee", INK, 1.4), "translate(122 -194) rotate(-8)")
        self.wheels = [Node(wheel, a, 266, size=big) for a in (-140, -10, 150)]
        self.body = Node(o, size=big)
        self.man = Node(man, size=big, o=1 if rider else 0)
        self.fire = Node(None, o=0, kids=[Node(None, 40, -60, glow=[300, "#f9a03c55"])])
        for i, (a, b, w, l, wx) in enumerate(((-150, -30, 25, 120, -34), (-112, -44, 28, 170, -40), (-74, -50, 22, 120, -30), (-168, 30, 18, 84, -40), (196, -160, 14, 84, -46), (174, -104, 16, 84, -50), (150, -50, 18, 90, -40))):
            self.fire.add(Node(flame([(0, 0), (wx * .3 - l * .12, -l * .35), (wx * .6, -l * .7), (wx - l * .1, -l)], w), a, b, wave=[14, .8, .8 + i * .05, i * .3 % 1, 1, 1], size=big).swing("sy", .16, .5 + i * .06, i * .27 % 1))
        for i, a in enumerate((-14, 3, 19)):
            self.fire.add(Node(flame([(0, 0), (32, a - 4), (66, a * 2 - 14), (106, a * 3.2 - 4)], 20), 286, -108, wave=[13, .8, .5, i * .3, 0, 0], size=big).swing("sx", .16, .4, i * .3))
        self.hold.add(self.body, self.man, *self.wheels, self.fire)
        self.add(self.hold)

    def roll(self, t, dur, x, ease=LINEAR):
        turn = math.degrees((x - self.now("x")) * self.at["sx"] / (34 * self.at["s"]))
        self.to(t, dur, ease, x=x)
        for w in self.wheels:
            w.to(t, dur, ease, r=w.now("r") + turn)
        self.hold.swing("y", 3, .23, 0, t, t + dur)
        return self

    def burn(self, t):
        self.fire.at["s"] = .3
        self.fire.to(t, .15, o=1).to(t, .7, BACK, s=1)
        return self


PAINTS = [("#e6e1d8", "#6f7788"), ("#a8562a", None), ("#38333f", None), ("#c98f5a", "#7a3b22")]


def iron(i, x, y, s=.6, **k):
    col, spots = PAINTS[i % 4]
    return Iron(x, y, s, col=col, spots=spots, **k)


def runaway(c="#aeb4c6", d="#969db3"):
    """The elephant of the painting that runs to the right with its trunk thrown up."""
    o = P(rib([(-150, -150), (-190, -168), (-206, -206), (-226, -214)], [7, 5, 4, 2]), c, INK, 1.4) + P(cr([(-222, -206), (-250, -226), (-240, -200), (-256, -196), (-226, -204)], True), "#4b4a5c", INK, 1)
    o += union([rib([(100, -96), (150, -56), (168, -14)], [30, 23, 19]), rib([(-84, -90), (-46, -50), (-54, -4)], [32, 24, 20])], d, 1.6)
    o += union([rib([(64, -92), (60, -46), (24, -12)], [33, 25, 20]), rib([(-112, -92), (-146, -50), (-178, -14)], [35, 26, 20]), cr([(-156, -130), (-122, -196), (0, -214), (110, -202), (152, -140), (112, -74), (0, -60), (-122, -68)], True), more.C2(172, -196, 54), rib([(200, -186), (242, -160), (258, -204), (238, -258), (258, -296)], [32, 23, 16, 11, 7], 30)], c, 1.7)
    for X, Y, q in ((168, -16, 0), (-54, -8, 0), (18, -14, 20), (-184, -16, 24)):
        o += G(P("M-20 -6Q0 -14 20 -6L17 6H-17Z", GOLD, INK, 1.2), f"translate({X} {Y}) rotate({q})")
    o += "".join(P(f"M{a} {b}q8 5 15 -1", "none", "#6f7690", 1.4) for a, b in ((234, -172), (240, -186), (244, -200), (238, -216), (234, -232), (232, -246)))
    o += P(cr([(134, -238), (96, -222), (84, -158), (114, -116), (150, -140), (156, -190)], True), "#c3a9b6", INK, 1.6) + P(rib([(204, -150), (236, -134), (268, -150)], [9, 8, 0]), "#fffaf0", INK, 1.4) + C(190, -206, 7.5, "#fff", INK, 1.2) + C(188, -206, 3.6, "#111") + P("M180 -218q10 -8 20 2", "none", INK, 2)
    return o


def war(x, y, s=1, cl="#c4382f", i=0, runs=False, flip=-1, **k):
    """An elephant of Foor, with a driver on its neck and a fighter in the seat; .trunk is where the trunk ends."""
    art = runaway() + P("M150 -240Q178 -258 208 -230L202 -212Q176 -234 150 -220Z", cl, GOLD, 2.4) + cloth("M-108 -202C-40 -224 40 -224 88 -206L98 -96C40 -78 -50 -78 -112 -96Z", cl) + P("M-109 -110C-50 -92 40 -92 96 -110", "none", GOLD, 4) if runs else more.elephant(0, 0, 1, 1, cl)
    e = Beast(art, x, y, s, flip, **k)
    look = -1 if runs else 1
    e.driver = indian(112, -196, i + 1, s=.7, seated=True, flip=look, front=(44, -140) if runs else (46, -104))
    e.man = indian(-20, -200, i, s=.88, seated=True, flip=look, front=(52, -160) if runs else (50, -110))
    if not runs:
        e.man.front.hand.add(spear(190))
    seat_ = cloth("M-96 -266L-84 -206C-40 -222 20 -222 56 -208L66 -266C20 -254 -50 -254 -96 -266Z", ("#2b4fa0", "#7a559c", "#c98f28")[i % 3], GOLD, 14) + P(cr([(-98, -266), (-16, -254), (68, -266)]), "none", GOLD, 6)
    e.hold.add(e.driver, e.man, Node(seat_, size=max(.9, 1.1 * s)))
    return e


def wax(s=1, **k):
    """The elephant of wax."""
    art = more.elephant(0, 0, 1, 1, "#ecd28a")
    for a, b in (("#b7bccb", "#f3e0a4"), ("#a4aabc", "#e3c67c"), ("#c4382f", "#dcb862"), (GOLD, "#c9a04a")):
        art = art.replace(a, b)
    return Node(art, s=s, size=max(1, 1.2 * s), **k)


def torch():
    a = extra(P("M0 20V-70", "none", INK, 10) + P("M0 20V-70", "none", "#8a5a3c", 6) + P("M-9 -66H9L6 -88H-6Z", "#5a3620", INK, 1.3))
    a.add(Node(None, 0, -110, glow=[110, "#f9b84c55"]), Node(flame([(0, 0), (4, -16), (-4, -32), (3, -52)], 11), 0, -84, wave=[5, .7, .7, .2, 1, 1], size=1.6))
    return a


def carry(arm, tool, *places):
    """Moves a hand and what it holds. places: (time, x, y, angle, seconds); angle 0 is upright."""
    for t, x, y, angle, dur in places:
        arm.hold(t, x, y, dur)
        aim(arm, tool, t, angle, dur)


def covered(x, y, s=1, **k):
    """Foor under a cloth, with his crown."""
    o = cloth(cr([(-150, 4), (-138, -30), (-108, -48), (-70, -36), (10, -50), (90, -34), (142, -26), (156, 4)], True), "#5a2a6a", GOLD, 22)
    return Node(o + G(crown(0, 0, 1.6), "translate(-196 2) rotate(-14)"), x, y, s=s, size=1.2, **k)


def film():
    f = Film("foor", "#1f5a6a")
    hills = far_hills([ROCK[4], ROCK[0], ROCK[1], ROCK[2]], 420, .35, 15)
    sand, cold = meadow(640, "#f0dcb0", "#dcbf86", step=88), meadow(650, "#cfdfe0", "#9fbcc0", step=88)
    blue, dawn = sky("day"), sky("dawn")
    tent_red = extra(more.tent(0, 0, 1, "#c4382f", "#f0c25a"), 0, 0, 1.5)
    canvas = [Node(rect(L, T, WIDE, HIGH, "#ecd3a8") + "".join(P(f"M{x} {T}L{x + (x - 800) * .2:.0f} 620", "none", ("#c4382f", "#f0c25a")[i % 2], 24) for i, x in enumerate(range(-200, 1900, 130))) + rect(L, 556, WIDE, 40, "#c4382f", GOLD, 3), depth=.8, size=.6), Node(rect(L, 596, WIDE, 500, "#d9b27a", INK, 2), depth=.95, size=.4), rug(800, 640, 1160, 210, "#1a3277", "#7c1f2c")]
    hosts = [flag(90, 700, 220, "#c4382f", seed=1, depth=.8), flag(1500, 700, 220, "#7a559c", seed=3, flip=-1, depth=.8)]

    def armies(s):
        """The Romans on the left, the Indians on the right, small and far."""
        s.add(*hosts)
        for i in range(3):
            s.add(soldier(0 + i * 100, 716 + i % 2 * 12, i * 2, s=.62, front=(24, -108), depth=.8), indian(1400 + i * 100, 716 + i % 2 * 12, i, s=.62, flip=-1, depth=.8))
        s.add(war(1330, 716, .5, "#2f7a56", 1, depth=.8))

    # through mountains and rivers
    s = f.shot(0, 0, 1)
    s.add(blue, drift(150, 1, 300, 12), ridge([(-240, 330), (100, 250), (460, 330), (800, 240), (1150, 320), (1500, 230), (1860, 300)], .5, 520, 124, [ROCK[0], ROCK[2], ROCK[1], ROCK[4]], 6), meadow(610, "#cfe2b4", "#9dc08c"))
    for i in range(5):
        h = s.add(knight(-620 + i * 190, 690 + i % 2 * 10, i, s=.44))
        h.front.hand.add(spear(200))
        h.front.hold(0, 70, -170, .1)
        h.step(0, s.D, x=h.at["x"] + 820, period=.9)
    s.add(water(700, 260))
    s.add(flag(180, 790, 330, "#c4382f", w=120).to(0, s.D, LINEAR, x=700))
    lord = s.add(rides(330, 868, s=.92, **ALEXANDER))
    lord.step(0, s.D, x=920, period=1)
    lord.front.hold(.4, 116, -170, .7)
    s.add(Node(None, dust=dict(n=40, box=[-240, -20, 240, 10], vy=-50, vx=-30, sway=22, life=.9, size=[3, 8], colors=["#ffffffcc", "#dcecf7"]), x=330, y=850).to(0, s.D, LINEAR, x=920))
    s.add(Node(P(cr([(L, 844), (0, 838), (400, 848), (800, 838), (1200, 848), (L + WIDE, 838), (L + WIDE, 1000), (L, 1000)], True), "#8fb0cfcc", "#eef5fb", 2), size=.8).swing("x", 24, 5))
    s.cam((0, -80, 30, 1.16), (s.D, 60, 30, 1.12))

    # the elephants stand like a wall
    s = f.shot(0, 1, 3)
    s.add(sky("gold"), hills, sand)
    b = s.at(1)
    r = random.Random(3)
    s.add(Node("".join(more.spear(300 + i * 34, 700, r.uniform(190, 260), r.uniform(-5, 5)) for i in range(42)), depth=.88, size=.9))
    for i in range(11):
        s.add(indian(330 + i * 122, 730 + i % 2 * 8, i, s=.74, flip=-1, depth=.9))
    for i, x in enumerate((660, 1110, 1560)):
        e = s.add(war(x + 90, 812 + i % 2 * 10, 1.0, ("#c4382f", "#1f6f78", "#7a559c")[i], i))
        e.to(b + i * .3, 1.2, x=x)
        e.hold.swing("r", 1.4, 1.9, i * .3).swing("y", -4, .95, i * .2)
        e.man.front.hold(b + .6 + i * .3, 50, -190, .5).shake(b + 1, s.D, 9, .7)
    king_ = s.add(foor_rides(190, 852, s=.84))
    king_.front.hold(.6, 60, -220, .6).hold(b + 1.4, 90, -110, .6)
    king_.back.hold(0, 60, -104, .1)
    s.cam((0, -330, 30, 1.34), (b, -270, 30, 1.3), (s.D, 0, 20, 1.08))

    # what the spies say
    s = f.shot(0, 3, 4)
    s.add(sky("dusk"), hills, sand, Node(tent_red.art, 1330, 780, s=1.5, size=1.5), flag(1060, 780, 330, "#c4382f", w=110))
    lord = s.add(alexander(1010, 832, flip=-1))
    for i, x in enumerate((480, 330)):
        p = s.add(Person(x - 500, 826 + i * 12, ("#5b6b3a", "#5d5580")[i], None, "cap", ("#241914", None)[i], hatc="#7a3b22", s=1.04, **STAND))
        p.walk(0, 1, x=x + 200, pace=.3)
        p.lean(1.1, 12, .4)
        p.talk((1.1, s.D - .2) if not i else (s.D - 1, s.D - .3))
        p.front.hold(1.1, 84, -170, .4).shake(1.5, s.D, 14, .5)
    tiny = Horse(120, 30, .26, -1, "#e9e2d6", "#2b4fa0", "#b9ada0")
    beast = Beast(more.elephant(0, 0, 1, 1, "#c4382f"), -60, 66, .52)
    tiny.to(1.9, .7, OUT, x=190, y=-60, r=70).to(2.6, .5, IN, x=230, y=40, r=120)
    beast.to(1.6, .3, x=-10, r=-5).to(2.1, .5, x=-50, r=0)
    s.add(thought(830, 300, beast, tiny, t=.5, s=.86))
    lord.front.hold(1.6, 20, -132, .6)
    lord.head.to(1.6, .5, r=-6)
    s.cam((0, -40, 30, 1.14), (s.D, 30, 20, 1.24))

    # the elephant of wax
    s = f.shot(0, 4)
    s.add(*canvas, candle(330, 700, 1.1), candle(1330, 700, 1.1))
    a = s.at(1)
    for i, x in enumerate((420, 1130, 1260)):
        p = s.add(wise(x, 812 + i % 2 * 20, i, flip=1 if x < 700 else -1))
        if x < 700:
            p.front.hold(.3, 100, -150, .5)
        p.front.hold(a + .4 + i * .2, 18, -138, .6)
        p.head.to(a + .6 + i * .2, .5, r=9)
    s.add(desk(830, 836, 340))
    turning = s.add(Node(None, 850, 766, kids=[wax(.62)]))
    turning.to(1.2, .5, sx=-1).to(a - 1.4, .5, sx=1)
    lord = s.add(alexander(590, 836))
    lord.lean(.3, 9, .8).lean(a - .4, 0, .5)
    lord.front.hold(.4, 84, -130, .6).hold(a, 22, -134, .5).hold(a + 1.3, 90, -160, .5)
    lord.talk((a, s.D - .5))
    s.add(Node(None, 850, 700, glow=[230, "#ffe9a055"]))
    s.cam((0, -20, 40, 1.36), (a, -20, 50, 1.3), (s.D, 10, 30, 1.14))

    # the smiths
    s = f.shot(1, 0, 2)
    s.add(sky("dusk"), hills, sand)
    a = s.at(1)
    forge = rect(-110, -120, 220, 120, "#b8734a", INK, 2) + P(archp(-50, 0, 100, 96), "#2a1a16", INK, 2) + rect(-124, -136, 248, 20, "#d9a37a", INK, 1.6)
    s.add(Node(forge, 190, 800, size=1.2), fire(190, 794, 66, 80, 6, 3, 28), fire(190, 668, 130, 100, 8, 6, 30), Node(None, 190, 640, glow=[300, "#f9a84c66"]).swing("s", .08, .7))
    s.add(extra(P("M-60 0H60L44 -20H22V-46H76L50 -74H-70L-40 -46H-22V-20H-44Z", "#4b5160", INK, 2), 470, 822, 1.15))
    hot = s.add(Node(rect(-46, -10, 92, 12, "#f08a2c", "#7d1f14", 1.6), 470, 734, size=1.4, kids=[Node(None, glow=[70, "#f9b84c99"])]))
    works = s.add(Iron(1010, 832, .72, rider=False))
    for i, (x, t0, flip) in enumerate(((380, .3, 1), (580, .75, -1), (780, .5, 1), (1290, .95, -1))):
        p = s.add(smith(x, 834, s=1.08, flip=flip, beard=("#241914", "#8d8478", None, "#7a3a1c")[i], hatc=("#8a5a3c", "#2f7a56", "#2b4fa0", "#7c1f2c")[i], front=(50, -200)))
        ham = extra(P("M0 20V-60", "none", INK, 9) + P("M0 20V-60", "none", "#a8743f", 5) + rect(-24, -84, 48, 28, "#8793a3", INK, 1.6), r=150)
        p.front.hand.add(ham)
        k, end = t0, s.D if i < 2 else s.D
        while k < end - .5:
            p.front.hold(k, 82, -96 if i < 2 else -130, .18, IN).hold(k + .2, 46, -206, .45)
            tx, ty = (470, 736) if i < 2 else (x + flip * 104, 834 - 150)
            s.add(Node(None, tx, ty, o=0, dust=dict(n=14, box=[-6, -6, 6, 6], vy=-70, sway=90, life=.4, size=[2, 5], colors=["#fff6c0", "#f9a03c"])).to(k + .16, .04, o=1).to(k + .3, .16, o=0))
            k += .9
    works.man.to(a, .1, o=1)
    works.man.at["y"] = -330
    works.man.to(a, 1.6, y=0)
    s.cam((0, -160, 40, 1.24), (a, 20, 40, 1.14), (s.D, 110, 40, 1.24))

    # black oil, and wheels
    s = f.shot(1, 2, 3)
    s.add(blue, drift(150, 1, 900, 10), hills, sand, Node(tent_red.art, 1400, 760, s=1.4, size=1.5))
    m = s.D * .5
    beast = s.add(Iron(480, 834, .74))
    man = s.add(smith(238, 760, s=1.04, front=(84, -170), back=(66, -150)))
    s.nodes.remove(man)
    s.nodes.insert(s.nodes.index(beast), man)
    jar = Node(P(cr([(-22, 0), (-38, -44), (-28, -80), (-14, -92), (14, -92), (28, -80), (38, -44), (22, 0)], True), "#c47a35", INK, 1.8) + P("M-20 -96H20V-88H-20Z", "#7a3b22", INK, 1.4), 330, 560, r=20, size=1.4)
    s.add(jar.to(.2, .5, r=108).to(m - .5, .4, r=20).to(m, .3, o=0))
    s.add(Node(P(rib([(0, 0), (20, 30), (24, 90)], [5, 7, 6]), "#17131c", INK, 1), 418, 548, o=0, sy=.1, size=1.4).to(.6, .1, o=1).to(.6, .3, sy=1).to(m - .5, .2, o=0))
    man.hide(m, .3)
    crew = [s.add(smith(x, 838, s=1.08, front=(92, -130), back=(70, -124), hatc=c, beard=b)) for x, c, b in ((140, "#2f7a56", "#8d8478"), (40, "#2b4fa0", None))]
    beast.roll(m, s.D - m - .4, 800)
    for p in crew:
        p.lean(m - .3, 10, .3)
        p.walk(m, s.D - m - .4, x=p.at["x"] + 330, pace=.45)
    lord = s.add(alexander(1260, 832, flip=-1))
    lord.front.hold(m + .5, 90, -170, .6)
    lord.back.hold(m + .5, -60, -150, .6)
    lord.talk((s.D - 1.2, s.D - .2))
    s.cam((0, -130, 20, 1.2), (m, -60, 30, 1.14), (s.D, 70, 40, 1.16))

    # more than a thousand
    s = f.shot(1, 3)
    s.add(dawn, sun(300, 200, 1.1), hills, sand)
    for row, (y, z, n, x0, step) in enumerate(((676, .26, 9, 60, 190), (724, .36, 7, 120, 250), (782, .5, 5, 240, 340))):
        for i in range(n):
            h = s.add(iron(i + row, x0 + i * step - 260, y, z))
            h.roll(0, s.D * .8, x0 + i * step, OUT)
    s.add(flag(420, 800, 330, "#c4382f", w=110))
    lord = s.add(rides(560, 852, s=.84, flip=-1, **ALEXANDER))
    lord.step(.2, s.D - .4, x=1080, period=1)
    lord.at["sx"] = 1
    lord.front.hold(1, 118, -170, .7).hold(s.D - 2, 90, -120, .7)
    painter = s.add(Person(1290, 838, "#a8396b", None, "turban", None, hatc="#2b4fa0", s=1.04, flip=-1, **STAND))
    pot = extra(P("M-20 0H20L26 -34H-26Z", "#c47a35", INK, 1.6) + P("M-26 -34A26 7 0 1 0 26 -34A26 7 0 1 0 -26 -34Z", "#e6e1d8", INK, 1.4), 0, 24)
    painter.front.hand.add(pot)
    painter.lean(s.D * .6, 14, .5)
    s.cam((0, -60, 10, 1.2), (s.D, 80, 40, 1.08))

    # set fire to the oil
    s = f.shot(2, 0, 2)
    s.add(blue, drift(150, 1, 300, 12), hills, cold)
    a = s.at(1)
    for i, x in enumerate((90, 220)):
        p = s.add(soldier(x, 740 + i * 10, i + 1, s=.84))
        pipe = horn()
        p.head.add(Node(None, 16, -20, kids=[pipe]))
        p.front.hold(0, 78, -186, .1)
        p.head.at["r"] = -6
        pipe.swing("r", 3, .4, i * .4, 0, a + .4)
        pipe.to(a + .8, .3, o=0)
        p.front.hold(a + .8, 34, -108, .5)
    for i, (x, y, z) in enumerate(((560, 760, .56), (420, 846, .74), (960, 830, .7))):
        h = s.add(iron(i, x, y, z))
        t = a + .5 + i * .35
        p = s.add(soldier(x - 230 * z / .7 - 20, y - 2, i, s=.92 + z * .2))
        fire_ = torch()
        p.front.hand.add(fire_)
        p.front.hold(0, 60, -130, .1)
        aim(p.front, fire_, 0, 0, .1)
        p.front.hold(t - .5, 96, -160, .4)
        aim(p.front, fire_, t - .5, 50, .4)
        h.burn(t)
        h.roll(t + .7, s.D - t - .6, x + 1100, IN)
        p.front.hold(t + .8, 50, -120, .5)
        aim(p.front, fire_, t + .8, 0, .5)
        p.lean(t + .7, -5, .4)
        s.add(sparks(x, y - 200 * z, 300 * z, 200, 24, o=0).to(t, .2, o=1).to(t + .7, s.D - t - .6, IN, x=x + 1100))
    s.cam((0, -140, 20, 1.18), (a, -60, 30, 1.14), (s.D, 110, 30, 1.1))

    # the trunks are burned
    s = f.shot(2, 2, 3)
    s.add(blue, hills, cold)
    m = s.D * .5
    pairs = ((930, 744, .74, "#1f6f78", 1), (1190, 820, 1.0, "#c4382f", 0))
    for x, y, z, cl, i in pairs:
        e = s.add(war(x + 160, y, z, cl, i))
        e.walk(0, m - .2, x=x)
        e.hold.to(m - .5, .4, r=5)
        e.hide(m + .25, .12)
        run = s.add(war(x, y, z, cl, i, True, flip=1, o=0).show(m + .2, .12))
        run.hold.to(m + .2, .3, OUT, r=-9).to(m + .8, .4, r=0)
        run.man.front.shake(m + .3, s.D, 20, .3)
        run.walk(m + .9, s.D - m - .9, x=x + 420, pace=.4)
        s.add(Node(None, x - 250 * z, y - 90 * z, glow=[170, "#f9a03ccc"], o=0).to(m - .1, .15, o=1).to(m + .5, .6, o=0))
        s.add(sparks(x - 250 * z, y - 80 * z, 90, 200, 30, o=0).to(m - .1, .1, o=1).to(m + .9, .5, o=0))
    for i, (x, y, z) in enumerate(((300, 752, .54), (480, 838, .74))):
        h = s.add(iron(1 - i, x - 420, y, z))
        h.fire.at["o"] = 1
        h.roll(0, m, x, OUT)
        h.roll(m + 1, s.D - m - 1, x + 220)
        s.add(sparks(x, y - 220 * z, 260 * z, 200, 24))
    s.add(flash(m, .4, "#ffd27a", .5))
    s.cam((0, 0, 20, 1.08), (m, 40, 40, 1.22), (s.D, 90, 30, 1.12))

    # the whole army runs until night
    s = f.shot(2, 3)
    s.add(blue, Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(s.D * .5, s.D * .4, o=1), twinkle(34, o=0).to(s.D * .7, 1, o=1), moonlight(1240, 190).to(0, .01, o=0).to(s.D * .65, 1, o=1), hills, cold)
    for i, (x, y, z, cl, t) in enumerate(((300, 740, .62, "#7a559c", 0), (-60, 800, .84, "#c4382f", .3), (-760, 760, .7, "#1f6f78", .1))):
        e = s.add(war(x, y, z, cl, i, True, flip=1))
        e.walk(0, s.D * .8, x=x + 1500, pace=.36)
        e.man.front.shake(0, s.D, 20, .3)
        s.add(dustcloud(x - 100, y + 6, 300 * z, "#dfe7ee88", 16).to(0, s.D * .8, LINEAR, x=x + 1400))
    for i in range(8):
        p = s.add(indian(560 - i * 170, 836 - i % 3 * 24, i, s=.94, front=(40, -200), back=(-44, -190)))
        p.lean(0, 11, .1)
        p.walk(0, s.D * .8, x=p.at["x"] + 1500 - i * 20, pace=.24)
    lord = s.add(rides(-1000, 852, s=.84, **ALEXANDER))
    sword_ = blade(165, 1.1)
    lord.front.hand.add(sword_)
    lord.front.hold(0, 76, -210, .1)
    lord.gallop(s.D * .3, s.D * .5, x=700)
    carry(lord.front, sword_, (s.D * .82, 80, -110, 130, .6))
    s.wash("#0d1a47", (0, 0), (s.D * .5, 0), (s.D * .95, .34), (s.D, .34))
    s.cam((0, -40, 20, 1.08), (s.D, 0, 30, 1.18))

    # between the armies
    s = f.shot(3, 0, 5)
    s.add(dawn, sun(1240, 200, 1.1), hills, cold)
    armies(s)
    a, b, c, d = (s.at(i) for i in range(1, 5))
    lord = s.add(rides(-240, 846, s=.8, **ALEXANDER))
    lord.step(0, a - .2, x=560, period=.85)
    sword_ = blade(165, 1.1)
    lord.front.hand.add(sword_)
    lord.head.talk((a, b), (c, d - .2), (d, s.D - .2))
    carry(lord.front, sword_, (0, 60, -170, 8, .1), (a, 90, -120, 130, .5), (c, 112, -176, 40, .5))
    lord.back.hold(a, 96, -170, .5).hold(c, 30, -110, .5)
    foe = s.add(foor_rides(1900, 850))
    foe.step(a, c - a - .3, x=1130, period=.95)
    foe.head.to(c, .4, r=6)
    s.add(thought(820, 262, Node(crown(0, 40, 3.6), size=1.2, kids=[Node(None, 0, 0, glow=[130, "#ffe9a099"])]), t=d, s=.86))
    s.cam((0, -110, 20, 1.16), (a, -90, 10, 1.2), (c, 0, 20, 1.1), (s.D, 10, 10, 1.2))

    # a lion and a reed
    s = f.shot(3, 5, 8)
    s.add(dawn, hills, cold)
    armies(s)
    a = s.at(1)
    lord = s.add(rides(420, 846, s=.78, **ALEXANDER))
    foe = s.add(foor_rides(1120, 850))
    foe.front.hold(.4, 110, -170, .6).shake(1.2, a - .8, 10, .6)
    foe.back.hold(.4, -100, -170, .6)
    big = Node(None, kids=[extra(more.lion(0, 0, 1, 1), 10, 70, .72)])
    s.add(thought(1080, 215, big, t=.5, s=.8).to(a - .5, .5, o=0))
    reed = Node("".join(P(rib([(x, 80), (x + 6, 0), (x + 2 + q, -90)], [4, 3.6, 2]), "#7fae5a", "#2f6239", 1) for x, q in ((-26, -4), (0, 6), (28, 2))) + "".join(P(rib([(x, -86), (x + 2, -110), (x + 4, -132)], [2, 8, 2]), "#a8562a", INK, 1) for x in (-28, 7, 31)), 0, 0, size=1.3).swing("r", 5, 1.7)
    s.add(thought(470, 250, reed, t=1.5, s=.8).to(a - .5, .5, o=0))
    foe.head.talk((a, s.D - .3))
    foe.head.to(a, .4, r=-9)
    tool = later(blade(160, 1.4), a)
    foe.front.hand.add(tool)
    foe.back.hold(a - .2, 60, -104, .5)
    foe.front.hold(a - .2, 60, -220, .5)
    foe.rear(a + .3, -14, .4, .3)
    s.cam((0, 0, 0, 1.1), (a - .4, 0, 0, 1.12), (s.D, 170, 20, 1.34))

    # they circle
    s = f.shot(3, 8, 9)
    s.add(sky("gold"), hills, cold)
    armies(s)
    h = s.D * .5

    def armed(h_, z=1.1):
        tool = blade(165, z)
        h_.front.hand.add(tool)
        h_.front.hold(0, 84, -170, .1).shake(0, s.D, 12, .5)
        return h_
    far_ = armed(foor_rides(1180, 812, s=.92), 1.4)
    near_ = armed(rides(380, 852, s=.8, **ALEXANDER))
    s.add(far_, near_)
    near_.gallop(0, h, x=1130, period=.6)
    far_.gallop(0, h, x=430, period=.6)
    far2 = armed(rides(1130, 852, s=.8, flip=-1, o=0, **ALEXANDER))
    near2 = armed(foor_rides(430, 812, s=.92, flip=1, o=0), 1.4)
    s.add(far2, near2)
    for old, new in ((near_, far2), (far_, near2)):
        old.hide(h, .12)
        new.show(h - .05, .1)
    far2.to(h, .4, y=808, s=.74)
    near2.to(h, .4, y=856, s=1.02)
    far2.gallop(h, s.D - h, x=420, period=.6)
    near2.gallop(h, s.D - h, x=1150, period=.6)
    s.add(dustcloud(780, 860, 1100, "#dfe7ee99", 40))
    s.add(sparks(780, 520, 40, 60, 16, o=0).to(h * .5 - .1, .05, o=1).to(h * .5 + .3, .2, o=0))
    s.cam((0, 0, 30, 1.12), (s.D, 0, 30, 1.2))

    # a cry
    s = f.shot(3, 9)
    s.add(sky("gold"), hills, cold)
    armies(s)
    a, b = s.at(1), s.at(2)
    hit = a + (b - a) * .6
    foe = s.add(foor_rides(1000, 850))
    armed(foe, 1.4)
    lord = s.add(rides(460, 850, s=.8, **ALEXANDER))
    armed(lord)
    for i in range(4):
        s.add(Node(P("M0 -70A70 70 0 0 1 0 70", "none", "#c4382f", 7), 1560, 560, o=0, s=.4, sx=-1, size=1.2).to(.2 + i * .35, .1, o=.8).to(.2 + i * .35, 1.4, OUT, s=2.6, x=1240).to(1.5 + i * .35, .3, o=0))
    foe.head.to(a, .3, sx=-1)
    foe.front.hold(a, 90, -100, .4)
    lord.gallop(hit - .8, .8, x=720, ease=IN)
    lord.front.hold(hit - .6, 40, -236, .4).hold(hit - .12, 122, -160, .16, IN)
    s.add(flash(hit, .8, "#fff3c4", .4))
    lord.front.hold(b, 70, -110, .6)
    lord.head.to(b + .4, .6, r=12)
    top = Node(crown(0, 0, 1.9), 1000, 850 - 1.04 * 460, o=0, size=1.4)
    s.add(top.to(b - .3, .05, o=1).to(b - .25, .9, IN, x=880, y=820, r=-200))
    foe.rider.to(hit + .1, .5, r=12).to(b - .1, .9, IN, r=74, x=150, y=170)
    foe.rider.to(b + .75, .2, o=0)
    foe.gallop(b + .8, 2.4, x=2300)
    foe.to(b + .6, .2, sx=1)
    s.add(later(dustcloud(850, 846, 420, "#dfe7ee99", 30), b + .55, .15))
    s.wash("#1a1030", (0, 0), (b, 0), (b + 1.2, .66), (s.D, .74))
    s.cam((0, 40, 20, 1.12), (a, 60, 0, 1.24), (b, 20, 20, 1.24), (s.D, 10, 60, 1.4))

    # the Indians weep
    s = f.shot(4, 0, 1)
    s.add(sky("dusk"), hills, cold, flag(1240, 770, 280, "#5a2a6a", seed=2))
    s.add(covered(800, 788, 1.1))
    for i, (x, y, fl) in enumerate(((260, 822, 1), (420, 838, 1), (1180, 838, -1), (1340, 822, -1))):
        p = s.add(indian(x, y, i, s=1.06, flip=fl))
        tool = spear(230) if i % 2 else blade(165, 1.05)
        p.front.hand.add(tool)
        p.front.hold(0, 56, -116, .1)
        aim(p.front, tool, 0, 0, .1)
        t = .8 + i * .3
        p.front.hold(t, 70, -70, .4)
        aim(p.front, tool, t, 100, .4)
        tool.to(t + .4, .15, o=0)
        s.add(later(Node(tool.art, x + fl * 40, 846 - i % 2 * 8, r=78 * fl, size=1.2), t + .45, .1))
        p.front.hold(t + .8, 16, -146, .5)
        p.head.to(t + .7, .5, r=15)
        p.hold.swing("r", 2, 1.1, i * .2, t + 1, s.D)
    s.add(Node(None, 800, 760, glow=[320, "#fff0b044"]))
    s.wash("#1a1030", (0, .5), (1, .1), (s.D, .1))
    s.cam((0, 0, 50, 1.3), (s.D, 0, 30, 1.14))

    # their weapons, and the treasure
    s = f.shot(4, 1)
    s.add(dawn, hills, cold, flag(180, 770, 300, "#c4382f", seed=4))
    a, b = s.at(1), s.at(2)
    men = [s.add(indian(x, 836 - i % 2 * 18, i, s=1.06, flip=-1)) for i, x in enumerate((900, 1040, 1180))]
    lord = s.add(alexander(620, 834))
    gift = blade(20, 1.05)
    lord.front.hand.add(gift)
    carry(lord.front, gift, (0, 40, -110, 10, .1), (.2, 104, -124, 0, .6))
    gift.to(1.1, .15, o=0)
    tool = later(blade(20, 1.05), 1.1, .15)
    men[0].front.hand.add(tool)
    carry(men[0].front, tool, (.4, 96, -124, 0, .5), (1.3, 46, -116, 0, .5))
    for i, p in enumerate(men[1:]):
        t = later(spear(230), 1.4 + i * .3)
        p.front.hand.add(t)
        p.front.hold(1.2 + i * .3, 56, -116, .3)
        aim(p.front, t, 1.3 + i * .3, 0, .3)
        p.head.at["r"] = 10
        p.head.to(a + .5, .6, r=0)
    lord.talk((a, s.D - .3))
    lord.front.hold(a - .2, 60, -140, .5).hold(b, -40, -150, .5, bend=1)
    lord.back.hold(b, -90, -140, .5)
    for i, x in enumerate((250, 420)):
        s.add(extra(hoard(), x, 836, .92, o=0).to(b - .5 + i * .2, .4, o=1), Node(None, x, 740, glow=[130, "#ffe9a099"], o=0).to(b - .3 + i * .2, .4, o=1))
    guard_ = s.add(soldier(100, 836, 0, s=1.04))
    guard_.walk(b + 1, 1, x=-120, pace=.4)
    s.cam((0, 40, 40, 1.3), (a, 30, 40, 1.24), (b, -70, 40, 1.14), (s.D, -80, 40, 1.18))

    # Savorg
    s = f.shot(5, 0, 3)
    s.add(*hall(560, a="#2f7a56", b="#d9762b", bg="#f6e7cc"), rug(800, 640, 1000, 210, "#7c1f2c", "#14504f"), seat(1100, 742, "#7a3b6a", s=1.2))
    a, b = s.at(1), s.at(2)
    for i, x in enumerate((210, 330)):
        s.add(guard(x, 816 + i * 16, i))
    lord = s.add(alexander(780, 834))
    man = s.add(savorg(1010, 830, flip=-1))
    man.lean(.3, 14, .5)
    gift = Node(crown(0, 0, 1.25), 0, -4, size=1.6, kids=[Node(None, glow=[70, "#ffe9a099"])])
    lord.front.hand.add(gift)
    carry(lord.front, gift, (0, 70, -130, 0, .1), (.9, 96, -200, 0, .7))
    gift.to(1.7, .1, o=0)
    crowned = s.add(savorg(1010, 830, True, flip=-1, o=0).show(1.65, .1))
    crowned.lean(0, 14, .01).lean(2, 0, .5)
    man.hide(1.7, .1)
    sits = savorg(1100, 697, True, s=1.18, flip=-1, seated=True, o=0, front=(56, -80), back=(-54, -70))
    crowned.walk(a - 1.1, .7, x=1090, y=780, pace=.35)
    crowned.hide(a - .4, .2)
    s.add(sits.show(a - .45, .2))
    lord.front.hold(2, 40, -110, .5).hold(a, 84, -160, .5)
    lord.talk((a, s.D - .3))
    sits.head.to(a + .5, .5, r=8).to(b, .5, r=0)
    heads = [Node(G(looks(-190, "crown", None, False, "#f6d9bd", "#c4382f", 1.12), "translate(0 255)"), 0, -34, s=1.2, size=1.3), Node(G(looks(-190, "crown", "#1b1118", False, INDIA, "#c4382f", 1.12), "translate(0 255)"), 0, -34, s=1.2, size=1.3, o=0)]
    s.add(thought(800, 285, *heads, t=b - .2, s=.95))
    turn = b + (s.D - b) * .5
    heads[0].to(turn - .2, .4, o=0)
    heads[1].to(turn - .2, .4, o=1)
    s.cam((0, 40, 40, 1.3), (a, 40, 40, 1.26), (s.D, 40, 10, 1.2))

    # red and yellow flags
    s = f.shot(5, 3)
    s.add(dawn, sun(1200, 240, 1.4), hills, sand, Node(more.castle(-150, 680, 460, 330, "#2f7a56", "#d9762b", win=((-90, 560, 80, 120, ""), (180, 560, 80, 120, ""))), depth=.8, size=.8))
    for i in range(6):
        h = s.add(knight(-200 + i * 190, 742 + i % 2 * 16, i, s=.5))
        h.step(0, s.D, x=h.at["x"] + 640, period=.9)
        s.add(flag(h.at["x"] + 60, 760 + i % 2 * 10, 330, ("#c4382f", "#f0c25a")[i % 2], seed=i, w=100).to(0, s.D, LINEAR, x=h.at["x"] + 700))
    drum = s.add(kettle(330, 836, .95))
    beater = s.add(indian(230, 832, 1, s=1.06))
    for q, arm in enumerate((beater.front, beater.back)):
        arm.hand.add(stick())
        for k in range(int(s.D / .6)):
            t = .1 + k * .6 + q * .3
            arm.hold(t, 104 - q * 30, -110, .12, IN).hold(t + .13, 84 - q * 30, -180, .15)
    lord = s.add(rides(500, 852, s=.86, **ALEXANDER))
    lord.step(0, s.D, x=1240, period=.95)
    lord.front.hold(.6, 60, -230, .6).hold(2.6, 100, -110, .7)
    s.add(dustcloud(900, 850, 1200, n=30))
    s.cam((0, -80, 20, 1.14), (s.D, 100, 0, 1.12))
    return f
