"""Zahhak and the serpents."""
from cast import *
from sets import *
from stage import Film
from bahram_whip import bonds
from jamshid import SEAT, jamshid
from kaveh import arnavaz, brother, fereydun, ox_mace
from manuchehr import aim, later
from rostam_born import bed, quilt
from ruzbeh import ox
from shirin import tears
from tahmuras import Sheep, puff

HORNS = P(cr([(-60, 0), (-70, -120), (-40, -230), (-52, -300), (-16, -262), (16, -262), (52, -300), (40, -230), (70, -120), (60, 0)], True), "#0d0b1a", "none", 0)
NIGHT_HALL = dict(a="#7a3f3f", b="#3b2a4a", bg="#d9c3b0", night=True)
LADS = [("#c98f28", "#c4382f"), ("#7a559c", "#2f7a56"), ("#2b4fa0", "#d9762b"), ("#c4382f", "#1f6f78"), ("#2f7a56", "#f0c25a"), ("#d9762b", "#2b4fa0")]


def devil(x, y, robe="#2a2233", coat="#4a3a5a", **k):
    return Person(x, y, robe, coat, k.pop("hat", "turban"), k.pop("beard", "#1b1118"), skin=k.pop("skin", "#d9c3a0"), hatc="#7d1f14", motif=k.pop("motif", "#c4382f"), **k)


def shade(s, x, y, t, size=1.5, dark=.36, at=2):
    """The shadow of the devil has horns."""
    s.nodes.insert(at, Node(HORNS, x, y, o=0, s=size, size=1).to(t, 1.4, o=dark).swing("k", 4, 2.6))


def mardas(x, y, **k):
    return Person(x, y, "#fbf0dc", "#c98f28", "crown", "#f7f3ea", **{"motif": "#8a5a3c", "s": 1.12, **k})


def prince(x, y, **k):
    """Zahhak while his father is king."""
    return Person(x, y, "#3b2a4a", "#7c1f2c", "diadem", "#241914", **{"motif": "#d9a93a", "s": 1.12, "front": (30, -108), "back": (-28, -102), **k})


def rides(x, y, **k):
    """Zahhak on his black horse."""
    return Horse(x, y, **{"s": .78, "col": "#1b1822", "cloth": "#7c1f2c", "mane": "#0f0c14", "robe": "#7c1f2c", "trousers": "#3b2a4a", "beard": "#241914", "motif": "#d9a93a", **k})


def cook(x, y, **k):
    """The devil as a young cook."""
    return devil(x, y, "#d9762b", "#fbf0dc", **{"hat": "cap", "beard": None, "skin": "#e6cfae", "motif": None, "s": 1.12, **k})


def helper(i, x, y, **k):
    """Armayel and Garmayel; cap=False before they are cooks."""
    robe, coat, beard = (("#a8743f", "#fbf0dc", "#8d8478"), ("#1f6f78", "#fbf0dc", "#4a3626"))[i]
    return Person(x, y, robe, coat, "cap", beard, **{"hatc": "#fbf6ea", "motif": None, "s": 1.1, "front": (34, -110), "back": (-26, -104), **k})


def lad(i, x, y, **k):
    robe, hat = LADS[i % 6]
    return Person(x, y, robe, None, "cap", None, **{"hatc": hat, "motif": None, "s": 1.02, "front": (30, -106), "back": (-24, -100), **k})


def wise(i, x, y, **k):
    robe, coat, beard, hat = (("#2b4fa0", None, "#8d8478", "#d9a93a"), ("#7a559c", "#e6bf73", "#4a3626", "#1f6f78"), ("#a8396b", None, "#8d8478", "#f0c25a"), ("#2f7a56", "#d9b27a", "#5a3620", "#c4382f"), ("#fbf0dc", "#1f6f78", "#f7f3ea", "#d9a93a"))[i]
    return Person(x, y, robe, coat, "turban", beard, **{"s": 1.06, "hatc": hat, "front": (22, -128), "back": (-20, -112), **k})


def lamp():
    return extra(C(0, 12, 11, "#f9d35c", INK, 1.6) + P("M-9 2H9L5 -8H-5Z", GOLD, INK, 1.2), 0, 8), Node(None, 4, 16, glow=[190, "#f9b84c4d"])


def dish(food):
    return Node(food + P("M-62 0H62Q44 24 0 24Q-44 24 -62 0Z", GOLD, INK, 1.6) + P("M-50 8Q0 20 50 8", "none", "#c4382f", 3), size=1.5)


EGG = P("M-34 0Q-30 -26 0 -28Q32 -26 34 0Z", "#fffdf6", INK, 1.4) + C(0, -15, 10, "#f0a02c", INK, 1.2) + P("M-46 0q4 -14 12 0M36 0q6 -14 12 0", "#4f8f4a", INK, 1)
PHEASANT = P(rib([(-24, -14), (-60, -30), (-92, -22)], [12, 9, 2]), "#f1eee8", INK, 1.2) + P(cr([(-34, 0), (-32, -26), (0, -36), (28, -28), (36, 0)], True), "#fffdf8", INK, 1.5) + P(rib([(24, -22), (36, -48), (44, -58)], [14, 9, 8]), "#fffdf8", INK, 1.2) + C(46, -60, 8, "#fffdf8", INK, 1.2) + P("M52 -62l12 3l-12 4Z", "#d9762b", INK, .9) + C(48, -62, 1.6, "#111") + P("M44 -68q4 -10 10 -4", "none", "#c4382f", 3) + P("M-18 -22q12 10 26 2M-14 -12q12 8 24 2", "none", "#b9ada0", 1.6)
LAMB = P(cr([(-44, 0), (-40, -28), (-8, -40), (30, -30), (44, 0)], True), "#b8662e", INK, 1.5) + P(rib([(30, -20), (56, -40), (66, -44)], [13, 7, 6]), "#f3e2c2", INK, 1.2) + P("M-28 -22q14 -8 28 -2M-18 -10q16 -8 36 0", "none", "#7a3b1c", 2) + "".join(C(x, -3, 7, c, INK, 1) for x, c in ((-50, "#c4382f"), (-36, "#e0c33a"), (38, "#e0c33a"), (52, "#c4382f"))) + "".join(P(f"M{x} -36q-8 -12 2 -20q8 10 -2 20Z", "#4f8f4a", INK, .9) for x in (-14, 4))


def shoulder_snakes(horse):
    """The snakes of the king on horseback."""
    for X, fl, n in ((-30, -1, 1), (30, 1, 2)):
        horse.rider.kids.insert(0, Snake(X, -112, .8, fl, n))
    return horse


def kitchen():
    """The kitchen of the palace; drawn once."""
    o = rect(L, T, WIDE, 700, "#8f6a56") + "".join(P(f"M{L + (r % 2) * 40 + c * 80} {T + r * 34}h80v34", "none", "#6d4a3c", 1.4) for r in range(21) for c in range(26))
    o += P(archp(420, 590, 330, 400), "#5a3620", INK, 2) + P(archp(440, 590, 290, 372), "#24110f", INK, 2)
    o += rect(860, 300, 560, 14, "#7a4a2a", INK, 1.6) + rect(860, 420, 560, 14, "#7a4a2a", INK, 1.6)
    for i, x in enumerate((900, 990, 1080, 1170, 1260, 1360)):
        o += G(scenes.ewer(0, 0, 1.05, ("#1f6f78", "#c4382f", "#2b4fa0")[i % 3]), f"translate({x} 300)") if i % 2 else P(cr([(x - 26, 300), (x - 34, 274), (x - 18, 250), (x + 18, 250), (x + 34, 274), (x + 26, 300)], True), "#c98f28", INK, 1.5)
        o += rect(x - 26, 404 - (i % 3) * 8, 52, 16 + (i % 3) * 8, ("#c98f5a", "#8793a3", "#d9a93a")[i % 3], INK, 1.4) + P(f"M{x - 30} {402 - (i % 3) * 8}h60", "none", INK, 4)
    o += P("M60 210H360", "none", INK, 7) + "".join(P(f"M{x} 210V{260 + i * 9}", "none", INK, 3) + C(x, 280 + i * 9, 21, ("#c98f28", "#8793a3")[i % 2], INK, 1.6) for i, x in enumerate((90, 150, 210, 270, 330)))
    ground = rect(L, 570, WIDE, 500, "#c9a880", INK, 2) + "".join(P(f"M{L + c * 130 + (r % 2) * 65} {570 + r * 50}h130v50h-130Z", "none", "#8f6a48", 1.6) for r in range(10) for c in range(17))
    return [Node(o, depth=.85, size=.75), Node(ground, depth=.95, size=.6)]


def hearth(s):
    s.add(fire(585, 604, 210, 130, 8, 3, 28), Node(None, 585, 540, glow=[420, "#f9a03c66"]).swing("s", .06, .7))
    pot = P(cr([(-90, -100), (-104, -40), (-70, 0), (70, 0), (104, -40), (90, -100)], True), "#4a4560", INK, 2) + rect(-104, -112, 208, 16, "#6d6590", INK, 1.6) + P("M-98 -108C-90 -220 90 -220 98 -108", "none", INK, 6)
    s.add(Node(pot, 585, 582, s=.86, size=1.1), Node(None, 585, 480, dust=dict(n=18, box=[-60, -10, 60, 10], vy=-60, sway=18, life=2.4, size=[8, 20], colors=["#ffffff33", "#f3efe244"])))


def film():
    from hushang import blaze, stick
    f = Film("zahhak", "#3f1420")
    # drawn once, seen in several shots
    court, dark, stove = hall(560, a="#c98f28", b="#1f6f78", bg="#f6e7cc"), hall(560, **NIGHT_HALL), kitchen()
    carpet_, black_rug = rug(800, 610, 1000, 230, "#7c1f2c", "#1a3277"), rug(800, 610, 1000, 230, "#3a1f3f", "#7c1f2c")
    sands, dunes = meadow(660, *SAND, step=96), meadow(500, "#f6deb0", "#e0b070", flowers=False, depth=.5, wavy=36)
    home = extra(more.castle(1040, 690, 420, 330, more.OR, more.TE, win=((1110, 560, 96, 150, ""), (1300, 560, 96, 150, ""))), size=1, depth=.8)
    lawn, garden = meadow(640), trees(("cypress", 90, 740, 360), ("blossom", 1440, 740, 380), ("cypress", 1260, 730, 280), ("blossom", 250, 730, 300))
    dim_lawn, night_hills = meadow(640, "#4f7a72", "#335a5a"), far_hills(more.NIGHT, 450, .35, 7)
    hills = far_hills([ROCK[1], ROCK[3]], 440, .35, 9)

    # milk for everybody
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), sun(1240, 180), drift(170, 1, 300, 9), dunes, home, sands)
    s.add(trees(("cypress", 120, 740, 320), ("cypress", 260, 730, 240)))
    a, d = 1.4, s.D
    white = s.add(ox(200, 806, .95, 1, "#efe6d6"))
    white.hold.swing("r", 1.2, 2.8)
    for i, (x, y, fl) in enumerate(((60, 846, 1), (330, 850, 1), (1290, 850, -1))):
        s.add(Sheep(x, y, 1, fl, i)).to(1 + i, 3, LINEAR, x=x + 40 * fl)
    for i, (x, y, c, fl) in enumerate(((470, 852, "#c9a06f", -1), (1180, 838, "#fbf6ea", -1))):
        s.add(extra(more.goat(0, 0, 1, 1, c), x, y, 1.05, fl).swing("r", 4, .9 + i * .2, i * .3))
    father = s.add(mardas(620, 830, s=1.16))
    jar = lambda: extra(scenes.ewer(0, 40, 1.1, "#c98f5a"), 0, 6)
    given = jar().to(a + 1.6, .08, o=0)
    father.front.hand.add(given)
    father.front.hold(.2, 58, -124, .5).hold(a + .7, 92, -136, .6).hold(a + 2, 40, -112, .7)
    father.head.to(.4, .5, r=5)
    father.talk((.2, a + .4))
    poor = s.add(lady(1120, 832, 1, motif=None, s=1.04, flip=-1, front=(40, -112)))
    poor.walk(0, a + .5, x=838, pace=.44)
    poor.front.hold(a + .8, 82, -132, .6).hold(a + 2.1, 44, -126, .6)
    poor.front.hand.add(later(jar(), a + 1.6, .08))
    poor.lean(a + 2.3, 14, .5).lean(a + 3.1, 0, .4)
    kid = s.add(Person(1230, 846, "#d9762b", None, "none", None, motif=None, s=.66, flip=-1, front=(40, -130)))
    kid.walk(0, a + .5, x=945, pace=.3)
    kid.swing("y", -9, .5, 0, a + 1.8, d)
    s.cam((0, 30, 40, 1.16), (a, -20, 50, 1.2), (d, -50, 60, 1.34))

    # the prince and his horses
    s = f.shot(0, 1, 2)
    d = s.D
    s.add(sky("gold"), drift(150, 1, 200, 14), dunes, sands)
    for i, (x, y, c, z) in enumerate(((-420, 740, "#e9e2d6", .56), (-640, 770, "#8a5a3c", .6), (-160, 720, "#c76a3a", .54), (-820, 748, "#5c6a80", .56))):
        h = s.add(Horse(x, y, z, 1, c, "#c98f28", mix(c, "#000000", .45)))
        h.gallop(0, d, x=x + 1750, period=.5 + i * .02)
    s.add(dustcloud(300, 790, 900).to(0, d, LINEAR, x=1100))
    young = s.add(rides(-180, 850, s=.86, hat="diadem"))
    young.gallop(0, 2.5, x=900, ease=OUT)
    young.rear(2.5, -26, .45, .7)
    young.front.hold(.2, 90, -150, .3).hold(2.5, 74, -236, .4)
    young.head.to(2.6, .4, r=-9)
    s.cam((0, -130, 20, 1.12), (d, 80, 20, 1.24))

    # a friend comes in the morning
    s = f.shot(0, 2, 3)
    s.add(sky("dawn"), sun(330, 210), drift(160, 1, 700, 10), hills, lawn, garden)
    a, d = 2.1, s.D
    young = s.add(prince(560, 826))
    guest = devil(1090, 826, s=1.14, flip=-1)
    shade(s, 1000, 800, 2.4, 1.45, .3, at=6)
    s.add(puff(1090, 720, .1, ("#2a2233aa", "#7d1f1466"), 80), later(guest, .3, .5))
    guest.walk(.7, 1.2, x=820)
    guest.lean(1.9, 14, .4).lean(2.7, 0, .4)
    young.turn(.2, -1)
    young.turn(.8, 1)
    guest.talk((a - .1, d - .2))
    guest.front.hold(.9, 60, -120, .5).hold(a, 30, -178, .5).hold(a + 1.6, 92, -170, .5)
    young.back.hold(a, 6, -112, .6)
    young.head.to(a + .4, .7, r=9)
    s.cam((0, 0, 40, 1.16), (a, -60, 50, 1.3), (d, -90, 40, 1.48))

    # the oath
    s = f.shot(0, 3)
    s.add(sky("red"), drift(150, 1, 300, 14, c="#5a4a5a", c2="#2a2233"), hills, lawn, garden)
    a, d = s.at(1), s.D
    s.nodes.append(Node(wash="#5a1a24", o=.28))
    young = prince(620, 830, s=1.3)
    guest = devil(960, 830, s=1.34, flip=-1, front=(80, -150))
    shade(s, 1070, 860, .1, 2, .5, at=6)
    s.add(young, guest)
    guest.talk((.1, a - .2))
    guest.front.shake(.3, a - .4, 9, .7)
    young.head.to(.5, .7, r=8).to(a - .2, .4, r=-5)
    young.front.hold(a - .5, 44, -238, .5)
    young.talk((a, a + 1.2))
    band = P("M-60 0Q-60 20 0 24Q60 20 60 0", "none", INK, 9) + P("M-60 0Q-60 20 0 24Q60 20 60 0", "none", "#e2552c", 6) + P("M-56 4Q-50 18 0 21Q50 18 56 4", "none", "#f9d35c", 1.8)
    s.add(Node(None, 622, 590, o=0, glow=[190, "#f9843c99"]).to(a + .5, .3, o=1), Node(band, 622, 584, s=2.6, o=0, size=1.4).to(a + .4, .2, o=1).to(a + .5, .8, IN, s=.55))
    s.cam((0, -10, 0, 1.24), (d, -50, -30, 1.44))

    # behind the throne
    s = f.shot(1, 0, 2)
    s.add(*court)
    s.add(carpet_, seat(1130, 730, "#1f6f78", s=1))
    a, d = s.at(1), s.D
    father = s.add(mardas(1130, 692, s=1.02, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    asker = s.add(noble(890, 780, 4, motif=None, s=.94, front=(56, -130)))
    asker.talk((0, d))
    asker.front.shake(0, d, 9, .9)
    father.nod(1, 9).head.to(3, .5, r=5)
    s.add(noble(1370, 780, 2, s=.94, flip=-1))
    young = s.add(prince(500, 866, s=1.42))
    guest = s.add(devil(60, 866, s=1.44))
    guest.walk(0, 1.1, x=285, pace=.4)
    guest.lean(1.2, 9, .5)
    guest.talk((.6, d - .3))
    guest.front.hold(1, 60, -190, .5).hold(a - .3, 124, -172, .4).shake(a + .3, d, 8, .5)
    young.head.to(1.4, .7, r=7).to(a, .4, r=-6)
    young.front.hold(a + .2, 24, -140, .6)
    s.cam((0, 0, 70, 1.12), (d, -90, 60, 1.3))

    # that is not right
    s = f.shot(1, 2, 4)
    s.add(*dark)
    s.add(black_rug, candle(330, 640, 1.1), candle(1230, 640, 1.1))
    a, d = s.at(1), s.D
    young = prince(930, 826, s=1.2, flip=-1)
    guest = devil(1230, 826, s=1.22, flip=-1)
    shade(s, 1250, 800, .2, 1.7, .42)
    s.add(guest, young)
    young.turn(.1, 1)
    young.front.hold(.2, 88, -150, .4).shake(.7, 1.7, 12, .5)
    young.talk((.2, 1.9))
    young.turn(1.7, -1)
    young.front.hold(1.8, 6, -128, .5)
    young.back.hold(1.8, 14, -118, .5)
    young.walk(1.9, a - 1.9, x=560, pace=.6)
    young.head.to(1.9, .6, r=13).to(a + .8, .5, r=-6).to(a + 2, .7, r=14)
    guest.walk(1.7, a - 1.5, x=850, pace=.5)
    guest.front.hold(a, 100, -176, .4)
    guest.back.hold(a, 40, -150, .4)
    guest.talk((a, d - .3))
    rope = Node(P("M0 0Q-90 44 -195 -10", "none", INK, 9) + P("M0 0Q-90 44 -195 -10", "none", "#e2552c", 6) + P("M0 -1Q-90 42 -195 -11", "none", "#f9d35c", 1.6) + G(band, "translate(-195 -14) scale(.62)"), 742, 618, o=0, size=1.3, wave=[5, .8, 1, 0, 0, 0])
    s.add(rope.to(a + .4, .4, o=1))
    young.lean(a + .7, -7, .3).lean(a + 1.6, 4, .6)
    s.cam((0, 130, 40, 1.24), (a, -30, 40, 1.24), (d, -90, 20, 1.44))

    # the pit
    def grove(s, moon=300):
        s.add(sky("night"), twinkle(), moonlight(moon, 170), night_hills, dim_lawn, garden)
    pit = P(cr([(-150, 0), (-90, -30), (60, -34), (150, -6), (90, 28), (-80, 30)], True), "#0d0b1a", INK, 2)
    leaf = "".join(P(f"M{-130 + i * 26} {-6 + (i * 7) % 14}q14 -16 30 -2q-12 12 -30 2Z", ("#5f9a5a", "#3f7a4a", "#8aa04a")[i % 3], "#24502f", .8) for i in range(11))
    s = f.shot(1, 4, 5)
    grove(s)
    d = s.D
    s.add(Node(pit, 760, 806, sx=.4, sy=.5, size=1.2).to(0, 2.1, sx=1, sy=1))
    digger = s.add(devil(1010, 812, s=1.16, flip=-1, front=(70, -100), back=(50, -80)))
    spade_ = extra(P("M0 -70V60", "none", INK, 8) + P("M0 -70V60", "none", "#8a5a3c", 5) + P("M-14 60H14L10 96Q0 106 -10 96Z", "#8793a3", INK, 1.4), 0, 6, r=-30)
    digger.front.hand.add(spade_.to(2.1, .2, o=0))
    digger.hold.swing("r", 9, .7, 0, 0, 2)
    digger.front.swing("r", 20, .7, .1, 0, 2)
    s.add(Node(None, 830, 800, dust=dict(n=16, box=[-20, -6, 20, 6], vy=-60, vx=70, sway=20, life=.8, size=[3, 9], colors=["#5a3620", "#7a4a2a"])).to(1.9, .3, o=0))
    digger.front.hold(2.2, 100, -170, .4).shake(2.6, d - .5, 14, .4)
    digger.back.hold(2.2, 80, -140, .4)
    s.add(Node(None, 790, 660, o=0, dust=dict(n=26, box=[-110, -20, 110, 10], vy=130, sway=20, life=1, size=[6, 10], colors=["#5f9a5a", "#3f7a4a", "#8aa04a"], shape="petal")).to(2.3, .2, o=1).to(d - .7, .4, o=0))
    s.add(Node(leaf, 760, 806, o=0, size=1.2).to(2.9, .8, o=1))
    digger.head.to(d - .8, .4, r=-9)
    s.cam((0, 60, 80, 1.3), (d, 20, 80, 1.46))

    # the old king falls, and the young one takes his crown
    s = f.shot(1, 5)
    grove(s)
    d = s.D
    s.add(Node(pit, 760, 806, size=1.2), Node(leaf, 760, 806, size=1.2).to(1.95, .1, o=0))
    father = s.add(mardas(230, 806))
    father.front.hand.add(*lamp())
    father.front.hold(.01, 66, -112, .01)
    father.walk(0, 1.95, x=750, pace=.5)
    father.to(1.98, .5, IN, y=1010, r=14).hide(2.25, .2)

    s.wash("#0b1433", (0, .15), (1.9, .15), (2.4, .5), (3, .2), (d, .2))
    gold = Node(crown(0, 0, 1.4), 770, 790, r=0, o=0, size=1.7)
    s.add(gold.to(2.3, .05, o=1).to(2.35, .35, OUT, x=880, y=700, r=160).to(2.7, .3, IN, x=930, y=812, r=345))
    young = s.add(prince(1500, 806, flip=-1, s=1.14))
    young.walk(1.6, 1.3, x=1010, pace=.4)
    young.lean(2.9, 18, .35)
    young.front.hold(2.85, 78, -20, .4).hold(3.6, 50, -200, .6)
    gold.to(3.5, .65, x=1006, y=566, r=360)
    young.lean(3.55, 0, .45)
    kinged = zahhak(1010, 806, s=1.14, flip=-1, front=(30, -108), back=(-28, -102))
    s.add(later(kinged, 4.15, .1))
    gold.to(4.2, .1, o=0)
    young.hide(4.2, .1)
    kinged.head.to(4.4, .6, r=-7)
    ghost = s.add(devil(1330, 812, s=1.12, flip=-1, o=0))
    ghost.show(3.4, .8)
    ghost.lean(4.3, 14, .5)
    s.cam((0, -140, 60, 1.24), (2, -20, 70, 1.3), (d, 170, 40, 1.44))

    # a young cook in the kitchen
    s = f.shot(2, 0, .5)
    s.add(*stove)
    d = s.D
    chef = s.add(cook(752, 700, flip=-1, s=1.16, front=(92, -206)))
    hearth(s)
    ladle = Node(P("M0 -10V96", "none", INK, 7) + P("M0 -10V96", "none", "#d9a93a", 4) + C(0, 100, 13, "#d9a93a", INK, 1.5), size=1.4)
    chef.front.hand.add(ladle)
    aim(chef.front, ladle, .01, 168, .01)
    chef.front.swing("r", 8, .8)
    chef.back.hold(1, 20, -236, .4).hold(1.7, 88, -232, .3)
    s.add(Node(None, 630, 420, o=0, dust=dict(n=24, box=[-30, -10, 30, 10], vy=70, sway=20, life=.8, size=[2, 5], colors=["#f9d35c", "#e2552c"])).to(1.8, .1, o=1).to(2.6, .4, o=0))
    s.add(sparks(585, 560, 160, 300, 30, o=0).to(2, .3, o=1))
    chef.head.to(1.9, .4, r=-8)
    shade(s, 960, 740, 1.4, 1.6, .42)
    s.cam((0, -60, 0, 1.3), (d, -40, -10, 1.46))

    # richer every day
    s = f.shot(2, .5, 2)
    s.add(*court)
    s.add(carpet_, seat(980, 742, "#1f6f78", s=1.14))
    a, d = s.at(1), s.D
    ruler = s.add(zahhak(980, 699, s=1.16, flip=-1, seated=True))
    table = rect(-190, -60, 380, 16, "#7a3b22", INK, 1.6) + P("M-168 -44V10M168 -44V10", "none", INK, 12) + P("M-168 -44V10M168 -44V10", "none", "#7a3b22", 8)
    s.add(Node(table, 690, 836, size=1.2))
    chef = s.add(cook(-60, 806, front=(72, -130), back=(58, -120)))
    step = a / 2
    s.add(Node(EGG + dish("").art, 565, 748, s=1, size=1.5))
    for i, (food, x) in enumerate(((PHEASANT, 690), (LAMB, 818))):
        t = i * step + .1
        chef.walk(t, step * .42, x=420 + i * 12, pace=.32)
        chef.front.hold(t + step * .3, 96, -120, .3).hold(t + step * .62, 60, -130, .3)
        tray = dish(food)
        tray.at.update(x=74, y=-128, s=.92)
        if i:
            later(tray, t - .1, .01)
        tray.to(t + step * .45, .05, o=0)
        plate = dish(food)
        plate.at.update(x=x, y=748, o=0)
        s.add(plate.to(t + step * .45, .05, o=1))
        chef.hold.add(tray)
        if i < 1:
            chef.walk(t + step * .62, step * .36, x=60, pace=.32)
        ruler.front.hold(t + step * .6, 104, -84, .4).hold(t + step * .85, 24, -148, .4)
        ruler.head.to(t + step * .6, .4, r=8).to(t + step * .9, .4, r=-3)
    chef.lean(a, 14, .5)
    chef.lean(a + 1.6, 0, .5)
    ruler.talk((a, d - .5))
    ruler.front.hold(a, 100, -156, .5).hold(a + 1.8, 90, -128, .5)
    s.cam((0, -110, 60, 1.14), (a, -30, 70, 1.24), (d, 60, 50, 1.4))

    # the kiss
    s = f.shot(2, 2, 4)
    s.add(*dark)
    s.add(black_rug, seat(800, 742, "#1f6f78", s=1.15), candle(500, 640, 1), candle(1100, 640, 1))
    a, d = s.at(1), s.D
    ruler = s.add(zahhak(800, 698, s=1.18, seated=True))
    chef = s.add(cook(1130, 806, flip=-1, front=(40, -120)))
    chef.lean(.1, 12, .4)
    chef.lean(1, 0, .4)
    chef.talk((.2, a - .8))
    chef.front.hold(.5, 84, -170, .6)
    ruler.nod(a - 1.2, 9, .4)
    chef.walk(a - .7, .7, x=905, pace=.3)
    chef.lean(a, 17, .4)
    chef.front.hold(a - .1, 66, -150, .4)
    chef.lean(a + 1, 0, .3)
    s.add(Node(None, 905, 740, o=0, dust=dict(n=34, box=[-70, -200, 70, 60], vy=-60, sway=22, life=1.2, size=[8, 26], colors=["#2a2233aa", "#7d1f1488"])).to(a + 1.3, .2, o=1).to(a + 2.4, .8, o=0))
    chef.to(a + 1.4, .7, IN, y=1060).hide(a + 1.9, .2)
    ruler.turn(a + 2, 1)
    ruler.head.to(a + 1.6, .4, r=10)
    s.wash("#7d1f14", (0, 0), (a, 0), (a + 1.4, .2), (d, .1))
    s.cam((0, 60, 50, 1.2), (a, 50, 30, 1.4), (d, 20, 30, 1.5))

    # two black snakes
    s = f.shot(2, 4)
    s.add(*dark)
    s.add(seat(800, 1010, "#1f6f78", s=1.9), candle(420, 700, 1.4), candle(1180, 700, 1.4))
    d = s.D
    ruler = zahhak(800, 940, s=1.96, seated=True)
    with_snakes(ruler, .3)
    s.add(ruler)
    ruler.head.to(.4, .3, r=-11).to(1.1, .3, r=10).to(1.8, .4, r=-4)
    ruler.front.hold(.3, 74, -150, .4)
    ruler.back.hold(.3, -72, -150, .4)
    ruler.head.talk((.6, d))
    s.wash("#7d1f14", (0, .1), (.6, .34), (d, .16))
    s.cam((0, 0, 30, 1.1), (d, 0, 10, 1.24))

    # cut off, and back again
    s = f.shot(3, 0, 1)
    s.add(*dark)
    s.add(black_rug, seat(800, 742, "#1f6f78", s=1.15), candle(500, 640, 1), candle(1100, 640, 1))
    d = s.D
    ruler = zahhak(800, 698, s=1.2, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    guard = s.add(soldier(1330, 806, 2, s=1.12, flip=-1))
    guard.front.hand.add(blade(165, 1))
    guard.walk(0, 1, x=1000, pace=.35)
    guard.front.hold(.6, 50, -240, .4).hold(1.35, 110, -190, .15, IN)
    for k in ruler.hold.kids[:2]:
        k.to(1.5, .12, sy=.08).to(2.7, 1.3, BACK, sy=1.15)
    s.add(flash(1.45, .6))
    guard.front.hold(2.7, 40, -200, .4)
    guard.walk(2.9, .7, x=1110, pace=.3)
    guard.lean(2.9, -9, .4)
    ruler.head.to(.6, .4, r=6).to(1.5, .3, r=-10).to(2.8, .5, r=9)
    ruler.front.hold(2.8, 74, -180, .4)
    ruler.back.hold(2.8, -72, -180, .4)
    ruler.talk((2.9, d - .3))
    s.wash("#7d1f14", (0, .05), (2.6, .05), (3.2, .22), (d, .12))
    s.cam((0, 30, 40, 1.3), (d, 0, 10, 1.6))

    # the doctor
    s = f.shot(3, 1)
    s.add(*dark)
    a, d = s.at(1), s.D
    s.add(seat(560, 800, "#1f6f78", s=1.4), candle(330, 660, 1.2), candle(1260, 660, 1.2))
    shade(s, 1130, 850, 1.6, 2.1, .5)
    ruler = zahhak(560, 748, s=1.46, seated=True, front=(20, -140))
    with_snakes(ruler)
    s.add(ruler)
    healer = s.add(devil(1500, 870, "#1f3f3a", "#5d5580", beard="#8d8478", s=1.5, flip=-1))
    healer.walk(0, 1.7, x=960, pace=.42)
    healer.back.hand.add(extra(more.book(0, 0, .5), 0, 10))
    healer.back.hold(.01, 40, -120, .01)
    healer.front.hold(1.6, 84, -178, .4).shake(2, a - .1, 12, .5).hold(a + .1, 60, -216, .5).hold(a + 1.8, 100, -160, .5)
    healer.talk((1.8, d - .3))
    ruler.head.to(a, .5, r=12).to(a + 1.8, .5, r=-4)
    s.wash("#3b1a5a", (0, 0), (d, .16))
    s.cam((0, -20, 20, 1.16), (d, 0, 0, 1.34))

    # Jamshid alone
    s = f.shot(4, 0, 1)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"))
    s.add(rug(800, 610, 1000, 230), seat(800, 742, "#8a2433", s=1.24))
    d = s.D
    king_ = s.add(jamshid(800, 697, s=1.2, seated=True, **{**SEAT, "front": (60, -120)}))
    king_.head.at["r"] = -9
    for i, x in enumerate((240, 380, 520, 1080, 1220, 1360)):
        w = 1 if x < 800 else -1
        p = s.add(noble(x, 800 + (i % 2) * 22, i, s=1.02, flip=w))
        p.head.to(.3 + i * .1, .4, r=8)
        p.turn(1.1 + i * .22, -w)
        p.walk(1.4 + i * .22, 3, x=x - 760 * w, pace=.5)
    king_.head.to(d - 3.2, .8, r=13)
    king_.front.hold(d - 3.2, 36, -84, .8)
    s.wash("#1b1730", (0, 0), (2, 0), (d, .4))
    s.cam((0, 0, 50, 1.1), (d, 0, 30, 1.36))

    # like the wind
    s = f.shot(4, 1, 2)
    s.add(sky("storm"), drift(150, 1.2, 100, 40, c="#8a8494", c2="#3a3a55"), drift(240, 1, 900, 36, -1, c="#8a8494", c2="#3a3a55"), dunes)
    s.add(sands)
    a, d = 2.1, s.D
    for i, (x, y) in enumerate(((560, 800), (380, 826), (210, 850))):
        k = s.add(knight(x - 700, y, i, s=.68))
        k.front.hand.add(spear(230))
        k.gallop(0, 1.5, x=x, ease=OUT)
        k.front.hold(1.1 + i * .1, 84, -230, .4)
        k.rider.to(a + 1.3 + i * .1, .5, r=12)
        k.head.talk((1.1 + i * .1, 2.2))
    host = [s.add(knight(x, y, i, s=.6, flip=-1)) for i, (x, y) in enumerate(((2080, 740), (2240, 770), (2420, 745)))]
    for i, k in enumerate(host):
        k.front.hand.add(spear(220))
        k.gallop(a - .5, 2.4, x=1240 + i * 150, ease=OUT)
    s.add(dustcloud(1900, 830, 700, "#d9c3a088", 40).to(a - .6, 2.4, OUT, x=1200))
    lord = s.add(shoulder_snakes(rides(1960, 850, s=.9, flip=-1)))
    lord.gallop(a - .6, 2.2, x=980, ease=OUT)
    lord.rear(a + 1.7, -24, .45, .6)
    lord.front.hold(a + 1.7, 74, -230, .4)
    s.add(Node(None, 800, 500, dust=dict(n=50, box=[-900, -300, 1000, 330], vx=-460, vy=20, sway=16, life=1.4, size=[2, 5], colors=["#f3dcb8aa", "#e2bd8caa"]), o=0).to(a - .8, .8, o=1))
    s.cam((0, -200, 40, 1.2), (a - .4, -120, 40, 1.16), (a + 1.6, 40, 20, 1.14), (d, 80, 10, 1.3))

    # every night two young men
    s = f.shot(4, 2)
    d = s.D
    s.add(sky("night"), twinkle(), moonlight(1290, 170), night_hills)
    for x, fl, n in ((610, -1, 3), (960, 1, 4)):
        s.add(Node(None, depth=.7, o=.85, kids=[Snake(x, 325, 1.4, fl, n)]))
    s.add(Node(more.castle(420, 690, 760, 370, "#5a1f2b", "#3b2a4a", win=((500, 540, 110, 160, ""), (980, 540, 110, 160, "")), top="#2a2233"), depth=.8, size=.9), Node(None, 800, 620, glow=[200, "#f9a03c88"], depth=.8).swing("s", .08, 1), meadow(690, "#4a4f6a", "#2d3350", step=100))
    for i, x in enumerate((330, 170)):
        p = s.add(bonds(lad(i, x, 800, front=(30, -100), back=(20, -96))))
        p.head.at["r"] = 14
        p.walk(0, d, x=x + 330, y=780, pace=.7, s=.94)
    for i, x in enumerate((40, 480)):
        g = s.add(soldier(x, 826, 0, s=1.12))
        g.front.hand.add(spear(230))
        g.walk(0, d, x=x + 330, y=806, pace=.7)
    s.cam((0, -120, 30, 1.24), (d, -20, -10, 1.12))

    # the first two
    s = f.shot(5, 0, 2)
    s.add(*stove)
    hearth(s)
    a, d = s.at(1), s.D
    good, friend = s.add(helper(0, 300, 806)), s.add(helper(1, 800, 806, flip=-1, front=(76, -150)))
    good.turn(.8, 1)
    friend.turn(.9, 1)
    friend.front.hold(.9, 30, -110, .5)
    boys, down = [], []
    for i, x in enumerate((1010, 1240)):
        p = s.add(bonds(lad(i, x + 760, 826, flip=-1, front=(24, -100), back=(-10, -96))))
        p.walk(0, 2, x=x, pace=.34)
        low = bonds(lad(i, x - 10, 826, flip=-1, seated=True, front=(24, -76), back=(-10, -70)))
        low.head.at["r"] = 16
        p.lean(2, 20, .3).hide(2.3, .15)
        s.add(later(low, 2.25, .15))
        down.append(low)
    for i, x in enumerate((1890, 2110)):
        g = s.add(soldier(x, 846, 0, s=1.16, flip=-1))
        g.front.hand.add(spear(230))
        g.walk(0, 2, x=x - 730, pace=.34)
        g.back.hold(1.9, 60, -120, .3)
        g.turn(3 + i * .1, 1)
        g.walk(3.3 + i * .1, 1.8, x=x + 100, pace=.4)
    good.walk(3.4, 1.1, x=560, pace=.4)
    good.turn(4.6, 1)
    friend.turn(3.6, -1)
    for p in (good, friend):
        tears(p, 4.5, a + 1)
        p.head.to(4.6, .5, r=6)
    good.back.hold(4.9, 8, -146, .5)
    friend.turn(a - .2, 1)
    friend.walk(a, .5, x=850, pace=.3)
    friend.lean(a + .5, 18, .5)
    friend.front.hold(a + .5, 92, -96, .5)
    ropes = down[0].hold.kids[-1]
    ropes.to(a + 1.2, .3, o=0, y=30)
    down[0].head.to(a + 1.3, .5, r=-10)
    down[0].front.hold(a + 1.7, 70, -110, .5)
    down[1].hold.swing("r", 3, 1.6, 0, 3, d)
    s.wash("#0d0b1a", (0, 0), (a, 0), (d, .2))
    s.cam((0, 120, 40, 1.14), (3, 100, 50, 1.16), (a, 0, 50, 1.24), (d, 50, 60, 1.5))

    # the door to the mountains
    s = f.shot(5, 2)
    a, d = 1.3, s.D
    s.add(sky("night"), twinkle(), moonlight(1180, 160), night_hills, dim_lawn, trees(("cypress", 1010, 720, 250), ("cypress", 1450, 740, 330)))
    wall = tiles(L, 160, 700, 560, "#5a1f2b", "#3b2a4a", "#d9c3b0", 30) + merlons(L, 160, 700, "#2a2233", 34) + P(archp(230, 720, 190, 330), GOLD, INK, 2) + P(archp(244, 720, 162, 308), "#f0b860", INK, 1.6)
    s.add(Node(wall, depth=.95, size=.8), Node(None, 325, 600, glow=[300, "#f9b84c77"]).swing("s", .05, .9))
    boy = s.add(lad(0, 560, 800, flip=-1, s=1.08))
    good, friend = s.add(helper(0, 250, 800)), s.add(helper(1, 400, 812))
    friend.front.hold(.1, 100, -190, .5)
    friend.talk((.1, d - .6))
    boy.lean(.4, 16, .5)
    boy.lean(1, 0, .3)
    boy.turn(a + .1, 1)
    boy.walk(a + .4, d - a - .4, x=1130, y=716, pace=.36, s=.62)
    good.front.hand.add(*lamp())
    good.front.hold(.01, 62, -130, .01)
    good.back.hold(a + 1, -10, -150, .5)
    friend.front.hold(a + 1.1, 60, -232, .5).shake(a + 1.5, d, 12, .5)
    s.cam((0, -230, 60, 1.34), (a, -160, 50, 1.24), (d, 60, 20, 1.14))

    # three warriors in a dream
    s = f.shot(6, 0, 1)
    d = s.D
    s.add(sky("night"), twinkle(40), Node(None, 800, 420, glow=[520, "#c9d8ff66"]).swing("s", .05, 2))
    s.add(Node(more.castle(560, 640, 480, 330, "#2b4fa0", "#c98f28", win=((620, 510, 80, 130, ""), (900, 510, 80, 130, ""))), depth=.8, size=.9))
    s.add(*(Node(cloud(0, 0, 1, fl), x, y, s=z, size=1.6, depth=.9).to(0, d, LINEAR, x=x + 40 * fl) for x, y, z, fl in ((420, 700, 1.8, 1), (1180, 700, 1.8, -1), (800, 740, 2, 1))))
    men = [s.add(brother(0, 660, 730, s=.8)), s.add(brother(1, 940, 730, s=.8, flip=-1)), s.add(fereydun(800, 740, s=.86, hat="diadem", front=(44, -238)))]
    men[2].front.hand.add(ox_mace(.9, 165))
    for i, p in enumerate(men):
        p.walk(0, 2.8, x=(560, 1040, 800)[i], y=(826, 826, 846)[i], pace=.6, s=(1.12, 1.12, 1.3)[i])
    men[2].front.hold(2.6, 80, -226, .5)
    for i, x in enumerate((300, 1290, 700)):
        s.add(Node(cloud(0, 0, 1, 1), x, 910, s=2, size=1.6, depth=1.05).to(0, d, LINEAR, x=x + 30))
    s.add(Node(wash="#8fa3d6", o=.14))
    s.cam((0, 0, -10, 1.24), (d, 0, 40, 1.12))

    # the rope
    s = f.shot(6, 1, 2)
    s.add(sky("night"), twinkle(40))
    s.add(ridge([(-240, 640), (200, 560), (560, 420), (860, 180), (1080, 150), (1360, 380), (1860, 560)], .7, 700, 122, more.NIGHT, 7))
    s.add(Node(None, 960, 170, dust=dict(n=16, box=[-20, 0, 20, 10], vy=-50, vx=26, life=3, size=[10, 34], colors=["#c9c3e644", "#8fa3d644"]), depth=.7))
    s.add(meadow(700, "#5f7f96", "#3f5a78"))
    h = s.D
    hero = s.add(Horse(-300, 850, .84, 1, "#e9e2d6", "#1f6f78", "#b9ada0", robe="#2f7a56", trousers="#c98f28", hat="diadem", motif="#f0d078", front=(80, -220)))
    hero.front.hand.add(ox_mace(r=160))
    ruler = zahhak(860, 836, s=1.14, flip=-1, front=(20, -120))
    with_snakes(ruler)
    s.add(ruler)
    hero.gallop(0, 1.9, x=440, ease=OUT)
    ruler.front.hold(1, 40, -210, .4)
    hero.front.hold(1.6, 40, -262, .4)
    go = h * .4
    noose = Node(P(cr([(0, 0), (120, -46), (240, -36), (345, 0)]) + "M345 -14a34 14 0 1 0 .1 0Z", "none", "#e6bf73", 6), 515, 606, sx=.05, o=0)
    s.add(noose.to(2.1, .05, o=1).to(2.1, .4, OUT, sx=1).to(go, .15, o=0))
    ruler.back.hold(2.4, 30, -196, .3)
    hero.gallop(go, 1.4, x=1260)
    ruler.to(go + .7, .6, IN, r=80, x=730, y=846)
    line_ = Node(P(cr([(0, 0), (110, -30), (270, -165)]), "none", "#e6bf73", 6), 960, 806, o=0)
    s.add(line_.show(go + 1.3, .15))
    last = h - go - 1.5
    hero.step(go + 1.5, last, x=1460)
    line_.to(go + 1.5, last, LINEAR, x=1160)
    ruler.to(go + 1.5, last, LINEAR, x=930)
    s.add(Node(wash="#8fa3d6", o=.12))
    s.cam((0, -120, 40, 1.14), (go, -60, 40, 1.16), (go + 1.5, 120, 20, 1.1), (h, 300, 10, 1.08))

    # the scream
    def bedroom(s):
        s.add(*dark)
        for x in (240, 1360):
            s.add(Node(rect(-26, -520, 52, 520, "#8a5a6a", INK, 2) + "".join(P(f"M{q} -500V-20", "none", "#5a2f42", 3) for q in (-12, 0, 12)) + rect(-40, -540, 80, 26, GOLD, INK, 1.6) + rect(-40, -20, 80, 24, GOLD, INK, 1.6), x, 640, depth=.95, size=1))
        s.add(candle(450, 640, 1), candle(1150, 640, 1), bed(800, 790, 560, "#7c1f2c"))
    s = f.shot(6, 2)
    d = s.D
    bedroom(s)
    sleeper = zahhak(0, 0, s=1.08, front=(34, -90), back=(-20, -90))
    with_snakes(sleeper)
    sleeper.head.shut(0)
    s.add(lying(sleeper, 960, 728, -90).to(1, .1, o=0))
    up = zahhak(700, 728, s=1.16, seated=True, front=(70, -190), back=(-70, -190))
    with_snakes(up)
    s.add(later(up, .95, .1))
    up.head.at["r"] = -10
    up.talk((1, d - .3))
    up.hold.swing("r", 2.4, .25, 0, 1, d - .4)
    s.add(quilt(890, 762, 330, 84, "#2b4fa0"))
    for i, x in enumerate((300, 620, 980, 1300)):
        s.add(Node(None, x, 60, o=0, dust=dict(n=14, box=[-50, 0, 50, 10], vy=300, sway=6, life=1.4, size=[3, 9], colors=["#d9c3b0", "#a98a7a"])).to(1.1 + i * .1, .1, o=1))
    s.add(flash(1, .45))
    s.cam((0, 0, 60, 1.2), (.9, 0, 60, 1.24), (d, -30, 30, 1.3))
    s.camera.swing("x", 11, .16, 0, 1, d - .2).swing("y", 7, .13, .3, 1, d - .2)

    # three days of silence
    s = f.shot(7, 0, 3)
    a, d = s.at(2), s.D
    s.add(*dark)
    s.add(black_rug, seat(1080, 742, "#1f6f78", s=1.18), candle(860, 640, 1), candle(1310, 640, 1))
    ruler = zahhak(1080, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    ruler.talk((.2, a - .3))
    ruler.front.hold(.3, 40, -236, .5).hold(1.7, 80, -120, .5).hold(3, 104, -170, .3).shake(3.3, a - .2, 14, .4)
    ruler.lean(3, 8, .3)
    ruler.lean(a, 0, .6)
    ruler.head.to(a + .3, .6, r=8)
    guard = s.add(soldier(1330, 806, 0, s=1.1, flip=-1))
    sword_ = blade(165, 1)
    guard.front.hand.add(sword_)
    guard.front.hold(3.2, 60, -230, .4)
    sages = [s.add(wise(i, x, 800 + (i % 2) * 24)) for i, x in enumerate((210, 330, 450, 570, 700))]
    for i, w in enumerate(sages):
        w.hold.swing("x", 1.7, .17, i * .3)
        w.lean(3.3 + i * .06, -8, .3)
        w.lean(a + .2, 6, .6)
        w.head.to(a + .5 + i * .3, .5, r=14)
        if i % 2:
            w.turn(a + 1 + i * .2, -1)
            w.turn(a + 2.4 + i * .1, 1)
    n = (d - a) / 6
    veil = Node(wash="#f6d890", o=0)
    black = Node(wash="#070a22", o=0)
    for q in range(3):
        veil.to(a + q * 2 * n, n, o=.26).to(a + (q * 2 + 1) * n, n, o=0)
        black.to(a + q * 2 * n, n, o=0).to(a + (q * 2 + 1) * n, n, o=.42)
    s.add(veil, black)
    s.cam((0, 60, 50, 1.2), (a, 90, 50, 1.26), (d, -120, 50, 1.18))

    # the truth
    s = f.shot(7, 3, 6)
    a, b, d = s.at(1), s.at(2), s.D
    s.add(*dark)
    s.add(black_rug, seat(1040, 742, "#1f6f78", s=1.18), candle(830, 640, 1), candle(1290, 640, 1))
    ruler = zahhak(1040, 698, s=1.18, flip=-1, seated=True)
    with_snakes(ruler)
    s.add(ruler)
    sages = [s.add(wise(i, x, 800 + (i % 2) * 18)) for i, x in enumerate((210, 330, 450))]
    for w in sages:
        w.hold.swing("x", 1.6, .17, w.seed * .3)
        w.lean(1.4, -7, .5)
    brave = s.add(wise(4, 520, 832, s=1.18))
    brave.walk(1.6, 1.8, x=690, pace=.5)
    brave.front.hold(a - .2, 88, -168, .6).hold(b, 64, -230, .6).hold(b + 2.2, 96, -160, .5)
    brave.talk((a - .1, d - .3))
    ruler.front.hold(a + .2, 90, -130, .4).hold(b + .6, 10, -150, .7)
    ruler.head.to(a + .2, .4, r=-10).to(b + .8, .7, r=14)
    dream = Node(None, 690, 290, o=0, kids=[Node(None, glow=[250, "#fff0b077"]).swing("s", .08, 2.2), Node(more.baby(0, 0), s=.8, size=1.3).swing("r", 4, 2), Node(cloud(-50, 60, .9)), Node(cloud(70, 66, .7, -1))])
    s.add(dream.to(a + .4, 1.2, o=1).swing("y", 7, 4))
    s.cam((0, -130, 50, 1.2), (a, -40, 40, 1.2), (d, 50, 30, 1.42))

    # the fall
    s = f.shot(7, 6)
    d = s.D
    s.add(*dark)
    s.add(black_rug, seat(940, 742, "#1f6f78", s=1.2), candle(700, 640, 1), candle(1200, 640, 1))
    brave = s.add(wise(4, 420, 806, s=1.1))
    others = [s.add(wise(i, x, 800 + i * 10)) for i, x in enumerate((180, 300))]
    ruler = zahhak(940, 697, s=1.22, flip=-1, seated=True, front=(20, -150), back=(10, -140))
    with_snakes(ruler)
    s.add(ruler)
    ruler.head.to(.2, .5, r=-14).to(1.1, .5, r=12)
    ruler.hold.swing("r", 4, .7, 0, .3, 1.4)
    ruler.front.hold(1.5, 60, -190, .3)
    ruler.back.hold(1.5, -50, -170, .3)
    ruler.to(1.5, .85, IN, x=800, y=806, r=-84)
    ruler.head.shut(1.7)
    s.add(dustcloud(700, 836, 260, "#e8cfae99", o=0).to(2.3, .1, o=1).to(2.9, .7, o=0))

    for w in (brave, *others):
        w.front.hold(1.8, 56, -196, .4)
        w.lean(1.9, -10, .4)
        w.lean(3, 6, .8)
    queen = s.add(arnavaz(1560, 826, s=1.12, flip=-1))
    queen.walk(1.8, 1.8, x=1060, pace=.36)
    queen.front.hold(2.4, 50, -200, .5).hold(3.8, 70, -110, .6)
    queen.lean(3.7, 14, .6)
    s.wash("#0d0b1a", (0, 0), (d - 3, 0), (d, .45))
    s.cam((0, 60, 40, 1.34), (2.4, -20, 80, 1.24), (d, -40, 90, 1.36))

    s.camera.swing("y", 6, .2, 0, 2.3, 2.8)
    return f
