"""Ardashir and Golnar, and the ram that ran after them."""
import episodes
from akvan import sea
from cast import *
from darab import in_arms, rain
from haftvad import ardashir as ardashir_king
from khosrow_child import goats
from lonbak import bricks
from luri import sack
from rostam_born import bed, quilt
from sets import *
from stage import Film

BLUE, CLARET, PLUM, ORANGE = "#2b4fa0", "#8a2433", "#5a2a52", "#d9762b"
WHITE_HORSE, BLACK_HORSE = dict(col="#c9ccd6", cloth="#c4382f", mane="#7d8496"), dict(col="#26222c", cloth="#f0c25a", mane="#0f0c14")


def ardashir(x, y, **k):
    """Ardashir when he is young."""
    return Person(x, y, BLUE, None, "helmet", None, **{"s": 1.12, "front": (34, -106), "back": (-28, -102), **k})


def ardashir_rides(x, y, bag=False, **k):
    h = Horse(x, y, **{"s": .78, "robe": BLUE, "trousers": CLARET, "hat": "helmet", **WHITE_HORSE, **k})
    if bag:
        h.hold.add(Node(cloth(cr([(-22, -26), (22, -26), (30, 20), (0, 34), (-30, 20)], True), "#c98f28", CLARET, 13) + P("M-20 -28Q0 -18 20 -28", "none", INK, 4), -100, 6, size=1))
    return h


def golnar(x, y, **k):
    return Person(x, y, "#a8396b", None, "veil", female=True, **{"hatc": "#fbf6ea", "motif": "#fbf6ea", "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def golnar_rides(x, y, **k):
    return Horse(x, y, **{"s": .72, "robe": "#a8396b", "trousers": "#f0c25a", "hat": "veil", "hatc": "#fbf6ea", "female": True, "motif": "#fbf6ea", **BLACK_HORSE, **k})


def ardavan(x, y, **k):
    """The great king."""
    return Person(x, y, ORANGE, PLUM, "crown", "#6b5f58", **{"s": 1.16, "motif": "#f0d078", **k})


def ardavan_rides(x, y, **k):
    return Horse(x, y, **{"s": .78, "col": "#8a5a3c", "cloth": "#1f6f78", "mane": "#3b2016", "robe": PLUM, "trousers": ORANGE, "hat": "crown", "beard": "#6b5f58", "motif": "#f0d078", **k})


def minister_rides(x, y, **k):
    return Horse(x, y, **{"s": .72, "col": "#d9b27a", "cloth": "#7a559c", "mane": "#8a5a3c", "robe": "#2f7a56", "trousers": "#c98f28", "hat": "turban", "beard": "#f7f3ea", **k})


def prince(x, y, **k):
    """The son of Ardavan who lies."""
    return Person(x, y, "#c4382f", "#f0c25a", "diadem", None, **{"s": 1.06, "front": (30, -108), "back": (-26, -104), **k})


def babak(x, y, **k):
    return Person(x, y, "#c98f28", "#1f6f78", "turban", "#f7f3ea", **{"s": 1.14, "hatc": "#c98f28", **k})


def sasan(x, y, royal=False, **k):
    if royal:
        return Person(x, y, "#fbf0dc", BLUE, "diadem", "#3b2016", **{"s": 1.1, "motif": "#c98f28", **k})
    return Person(x, y, "#a39678", None, "cap", "#3b2016", **{"s": 1.1, "hatc": "#7a6a4a", "motif": "#c9bd9c", "sash": "#7a4a2a", **k})


def ass(x, y, **k):
    """A wild ass, without any tack."""
    c = "#cfa06a"
    h = Horse(x, y, **{"s": .5, "col": c, "cloth": c, "mane": "#4a2f1c", **k})
    o = union([cr([(-168, -20), (-120, -58), (-30, -48), (70, -56), (150, -46), (182, 10), (150, 66), (60, 72), (-40, 66), (-120, 80), (-172, 38)], True), rib([(128, 2), (174, -64), (190, -120), (222, -150)], [62, 44, 32, 26]), cr([(200, -172), (232, -178), (262, -156), (296, -116), (300, -94), (280, -88), (256, -100), (226, -116), (204, -136)], True), cr([(204, -166), (188, -212), (196, -238), (222, -174)], True), cr([(220, -170), (218, -222), (230, -240), (240, -170)], True)], c, 1.8)
    o += P(cr([(-130, 74), (-40, 62), (60, 68), (146, 60), (60, 46), (-60, 46)], True), "#fbeed3", INK, 1) + P(cr([(276, -118), (298, -110), (298, -94), (280, -90), (268, -102)], True), "#fbeed3", INK, 1) + P(cr([(150, -46), (20, -50), (-120, -56)]), "none", "#4a2f1c", 6)
    o += "".join(P(rib([(196 - 66 * q, -172 + 122 * q), (172 - 66 * q, -174 + 122 * q), (160 - 66 * q, -150 + 122 * q)], [10, 9, 0], 8), "#4a2f1c", INK, .8) for q in (i / 8 for i in range(9))) + C(254, -142, 5, "#fff", INK, 1) + C(255, -142, 2.8, "#111")
    h.body.art = o
    return h


class Ram(Node):
    """The ram of the painting; it runs all the time."""

    def __init__(self, x, y, s=1, seed=0, **k):
        super().__init__(None, x, y, s=s, **k)
        self.light = Node(None, 10, -80, glow=[230, "#ffe58acc"]).swing("s", .08, 1.3)
        self.add(self.light, Node(G(episodes.ram(), "translate(0 -14)"), size=max(1, 1.2 * s)).swing("y", -16, .52, seed).swing("r", 6, .52, seed + .25))


def star_wheel():
    """The sky of the astrologers."""
    o = C(0, 0, 170, "#12245c", GOLD, 7) + C(0, 0, 118, "none", GOLD, 2.4) + C(0, 0, 60, "none", GOLD, 2)
    for i in range(12):
        c, d = math.cos(i * math.pi / 6), math.sin(i * math.pi / 6)
        o += P(f"M{c * 60:.1f} {d * 60:.1f}L{c * 166:.1f} {d * 166:.1f}", "none", "#e6c36a", 1.4) + flower(math.cos(i * math.pi / 6 + .26) * 142, math.sin(i * math.pi / 6 + .26) * 142, 11, "#f0d078", "#fff", 6)
    return o + "".join(C(math.cos(i * 1.9) * (76 + i * 13 % 34), math.sin(i * 1.9) * (76 + i * 13 % 34), 3, "#fff6da") for i in range(20)) + sunny(0, 0, 44)


def astrolabe():
    return Node(C(0, -8, 5, "none", GOLD, 3) + C(0, 20, 24, GOLD, INK, 1.6) + C(0, 20, 16, "#fbf0dc", INK, 1.1) + P("M-14 30L14 10M0 4V36", "none", CLARET, 2.4), size=1.8)


def stable(night=False):
    """The king's stables, open to the yard."""
    wall, wood = ("#8f7f86", "#4a3340") if night else ("#e2c493", "#7a4a2a")
    o = bricks(L, T, WIDE, 700, wall, mix(wall, "#4a2f1c", .3), 64, 32)
    for x in (520, 860, 1200, 1540):
        d = archp(x - 130, 560, 260, 420)
        o += P(d, "#241a26" if night else "#5a3c2c", wood, 10)
    o += rect(L, 96, WIDE, 30, wood, INK, 1.8) + "".join(rect(x - 14, 96, 28, 480, wood, INK, 1.8) for x in (350, 690, 1030, 1370, 1710))
    ground = rect(L, 560, WIDE, 520, "#7d7086" if night else "#d9b57e", INK, 2) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(590, 1000):.0f}l{R.uniform(-26, 26):.0f} 8", "none", "#c9a75a", 2.4) for _ in range(230))
    return [Node(o, depth=.85, size=.75), Node(ground, depth=.95, size=.75)]


def hay(x, y, s=1):
    r = random.Random(4)
    return Node(P(cr([(-120, 0), (-90, -46), (-20, -74), (50, -64), (110, -30), (130, 0)], True), "#e6c25a", INK, 1.8) + "".join(P(f"M{r.uniform(-96, 96):.0f} {r.uniform(-34, -6):.0f}l{r.uniform(-18, 18):.0f} -18", "none", "#a8803a", 2) for _ in range(46)), x, y, s=s, size=1.2)


def groom(x, y, n=0, **k):
    return Person(x, y, ("#8a5a3c", "#5d7d5a")[n], None, "cap", (None, "#4a3626")[n], **{"s": 1, "hatc": ("#2f7a56", "#c4382f")[n], "motif": "#c9a77a", **k})


def jewels():
    """Golnar's box, open and full of gold."""
    r = random.Random(8)
    o = P("M-50 -50L-60 -92H60L50 -50Z", "#7a3b22", INK, 1.8) + "".join(C(r.uniform(-38, 38), -50 - r.uniform(0, 16), 8, c, INK, 1.1) for c in (GOLD, "#c4382f", GOLD, "#1f6f78", GOLD, "#f7f3ea", GOLD, "#c4382f", GOLD, GOLD, "#2b4fa0", GOLD))
    return Node(o + more.box(0, 0, 100, 54), size=1.4)


def film():
    f = Film("ardashir", "#1c2350")

    day = [sky("day"), far_hills(None, 440, .35, 34), meadow(650)]
    dark = [sky("night"), far_hills(more.NIGHT, 440, .35, 34), meadow(650, "#7fa58c", "#4f7d6c")]
    moon = [twinkle(36), moonlight(250, 180), drift(160, 1, 420, 7, c="#8fa3d6", c2="#2b4fa0")]

    # the shepherd
    s = f.shot(0, 0, 1)
    s.add(day[0], sun(1240, 180), drift(170, 1, 500, 10), *day[1:], Node(more.house(-150, 750, 300, 230), depth=.95, size=1))
    man = s.add(sasan(960, 830, flip=-1))
    man.back.hand.add(extra(P("M0 90V-120q2 -30 26 -26", "none", INK, 9) + P("M0 90V-120q2 -30 26 -26", "none", "#a8743f", 5)))
    man.back.hold(0, -50, -100, .01)
    goats(s, (1130, 800, 1.2), (1300, 830, 1.3), (760, 838, 1.1), (1240, 745, 1), (1450, 780, 1.1))
    old = s.add(babak(-60, 830))
    old.walk(0, 2.2, x=520)
    old.front.hold(2.3, 84, -130, .6)
    man.lean(2.5, 16, .5)
    man.front.hold(2.5, 20, -120, .5)
    s.cam((0, -90, 50, 1.14), (s.D, 30, 70, 1.3))

    # Babak's dream
    s = f.shot(0, 1, 2)
    s.add(sky("night"), twinkle(36), Node(rect(L, 690, WIDE, 400, "#27345e", INK, 2) + "".join(P(f"M{L} {y}H{L + WIDE}", "none", "#1a2447", 2) for y in range(730, 1000, 40)), size=.5), rug(500, 760, 760, 130, "#7c1f2c", "#1a3277"))
    s.add(bed(430, 800), lying(babak(0, 0, s=1.05, front=(30, -90), back=(-20, -90)), 570, 752, -90), quilt(510, 768, 260, 84, "#1f6f78"), candle(750, 806, .8))
    beast = elephant(-130, 60, .78, cl="#c4382f")
    rider = sasan(-14, -200, s=1, seated=True, front=(60, -150))
    rider.front.hand.add(blade(165, 1))
    beast.hold.add(rider)
    beast.walk(1, s.D - 1.4, x=20, pace=1.1)
    dream = Node(None, 1040, 440, s=.94, o=0, kids=[Node(None, 0, -110, glow=[470, "#ffe9a0aa"]).swing("s", .04, 3), beast]).swing("y", 5, 4)
    for i, (x, fl) in enumerate(((-330, 1), (-430, 1), (330, -1), (440, -1))):
        p = noble(x, 70 + i % 2 * 14, i, s=.74, flip=fl)
        p.lean(1.6 + i * .15, 34, .7)
        p.front.hold(1.6 + i * .15, 50, -80, .7)
        dream.add(p)
    dream.add(*(Node(cloud(x, y, z, q), size=1.3) for x, y, z, q in ((-300, 116, 1.3, 1), (60, 124, 1.5, -1), (380, 116, 1.2, 1))))
    s.add(dream.to(.5, 1.1, o=1))
    s.cam((0, -90, 70, 1.12), (s.D, 20, 20, 1.09))

    # of royal blood
    s = f.shot(0, 2)
    s.add(*hall(560, a="#1f6f78", b="#c98f28"), rug(), seat(1130, 742, "#8a5a3c", s=1.14))
    a = s.at(1)
    old = s.add(babak(1130, 699, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    poor, lord = s.add(sasan(120, 830)), s.add(sasan(720, 830, True, o=0))
    poor.walk(0, 1.4, x=720)
    poor.lean(1.5, 14, .4).lean(2.2, 0, .4)
    poor.front.hold(1.5, 16, -126, .5)
    poor.talk((1.8, a - .3))
    s.add(thought(500, 262, Node(crown(0, 20, 2.1), size=2), t=1.9, s=.85).to(a - .2, .4, o=0))
    old.front.hold(2.6, 90, -140, .6)
    poor.hide(a, .5)
    lord.show(a, .5)
    old.talk((a, a + 1.6))
    bride = s.add(lady(1560, 826, 3, s=1.08, flip=-1))
    bride.walk(a - .6, 1.6, x=900, pace=.4)
    lord.front.hold(a + 1.1, 78, -112, .6).hold(a + 2.6, 60, -140, .6)
    bride.front.hold(a + 1.1, 70, -112, .6)
    born = a + 2.4
    mother = s.add(lady(900, 826, 3, s=1.08, flip=-1, o=0).show(born, .3))
    bride.hide(born + .05, .3)
    in_arms(mother)
    mother.head.to(born, .5, r=12)
    s.add(Node(None, 880, 700, glow=[230, "#ffe9a0bb"], o=0).to(born, .8, o=1))
    s.cam((0, -40, 50, 1.14), (a, 0, 60, 1.24), (s.D, 20, 90, 1.5))

    # at the court of Ardavan
    court = dict(a="#7a559c", b=ORANGE, bg="#f3e2c2")
    palace = hall(560, **court)
    s = f.shot(1, 0, 1)
    s.add(*palace, rug(), seat(1000, 742, "#1f6f78", s=1.2))
    ruler = s.add(ardavan(1000, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    for i, x in enumerate((1210, 1330, 1450)):
        s.add(prince(x, 812 + i * 12, flip=-1) if i == 0 else noble(x, 812 + i * 12, i, flip=-1)).talk((1 + i, 2.4 + i))
    page = s.add(groom(-140, 836, s=1))
    page.front.hand.add(extra(more.box(0, 0, 74, 46), 6, 20))
    page.front.hold(0, 60, -96, .01)
    page.walk(0, 2.6, x=440)
    boy = s.add(ardashir(20, 830))
    boy.walk(0, 2.6, x=640)
    boy.lean(2.7, 20, .5).lean(3.6, 0, .4)
    ruler.front.hold(2.7, 100, -150, .6).hold(3.9, 90, -110, .5)
    ruler.talk((3.2, s.D - .3))
    boy.walk(3.9, .7, x=770, pace=.35)
    s.cam((0, -80, 50, 1.14), (s.D, 60, 70, 1.36))

    # the hunt
    s = f.shot(1, 1, 3)
    s.add(sky("gold"), drift(160, 1, 200, 12), far_hills([ROCK[1], ROCK[3]], 430, .35, 52), meadow(640, "#e6deaa", "#c3bd7a", step=84))
    a = s.at(1)
    hit = 2
    herd = [s.add(ass(420 + i * 210, 760 + (i % 2) * 40, s=.44)) for i in range(3)]
    for i, p in enumerate(herd):
        p.gallop(0, 3.6 + i * .1, x=1960 + i * 260, period=.46 + i * .02)
    prey = s.add(ass(560, 826, s=.52))
    prey.gallop(0, hit + 1.2, x=1200, period=.5)
    prey.add(Node(P("M-52 0H20", "none", INK, 9) + P("M-52 0H20", "none", "#a8743f", 5) + P("M-52 0l-16 -12h22l12 12l-12 12h-22Z", "#f7f3ea", INK, 1.4), -40, -230, r=10, s=1.5, o=0, size=1.4).to(hit + .32, .03, o=1))
    prey.hold.to(hit + 1.1, .7, y=-118, r=5)
    for leg, low, hind in prey.legs:
        leg.to(hit + 1.1, .7, r=-74 if hind else -62)
        low.to(hit + 1.1, .7, r=118 if hind else 126)
    hero = s.add(ardashir_rides(-160, 850, front=(120, -178), back=(30, -170)))
    hero.gallop(0, hit + .6, x=620, ease=OUT).step(a - 1.2, 1, x=840)
    hero.front.hand.add(bow(0, 0, 90, 1).to(hit, .05, o=0), extra(scenes.bow(0, 0, 1, 0, 8), 0, 0, .9, r=90, o=0).to(hit, .05, o=1).to(a - .8, .3, o=0))
    s.add(arrow(hit, 640, 640, 990, 700, .3, stay=False))
    ruler = s.add(ardavan_rides(-500, 742, s=.52))
    ruler.gallop(a - 2.2, 2.2, x=510, ease=OUT)
    s.nodes.insert(s.nodes.index(hero), s.nodes.pop())
    liar = s.add(Horse(-420, 806, .7, col="#d9b27a", cloth="#2f7a56", mane="#8a5a3c", robe="#c4382f", trousers="#f0c25a", hat="diadem"))
    liar.gallop(1.4, 2, x=190, ease=OUT)
    liar.front.hold(3.2, 60, -210, .4).hold(3.9, 26, -130, .5)
    liar.head.talk((3, a - .3))
    hero.front.hold(hit + .8, 100, -60, .5)
    hero.to(a - .3, .3, sx=-1)
    hero.head.talk((a, s.D - .4))
    hero.front.hold(a, 80, -190, .5).hold(a + 1.4, 110, -120, .6)
    liar.head.to(a + .6, .6, r=13)
    s.cam((0, 40, 60, 1.16), (hit + 1.4, 60, 70, 1.2), (a, -120, 60, 1.2), (s.D, -270, 70, 1.4))

    # to the stables
    s = f.shot(1, 3)
    s.add(*stable(), hay(1560, 730))
    for x, look in ((1010, BLACK_HORSE), (1350, WHITE_HORSE)):
        s.add(Horse(x, 780 if x < 1100 else 830, .7, -1, **look)).swing("r", .6, 3 + x % 7 * .2)
    ruler = s.add(ardavan(250, 830, s=1.2))
    ruler.front.hold(.1, 110, -160, .4).shake(.6, s.D * .5, 8, .4)
    ruler.talk((.1, s.D * .55))
    ruler.lean(.1, 6, .3)
    boy = s.add(ardashir(440, 836))
    boy.head.to(.3, .5, r=13)
    boy.walk(1, 1.8, x=730)
    broom = Node(P("M0 -90V60", "none", INK, 8) + P("M0 -90V60", "none", "#a8743f", 5) + P("M-9 56H9L20 112H-20Z", "#e6c25a", INK, 1.6), size=1.3, o=0)
    boy.front.hand.add(broom.to(3.1, .3, o=1))
    boy.front.hold(3, 58, -96, .5).shake(3.5, s.D, 16, .8)
    boy.head.to(3.6, .5, r=6)
    s.cam((0, -150, 60, 1.24), (s.D, 60, 70, 1.3))

    # the keeper of the treasures
    s = f.shot(2, 0, 1)
    s.add(*hall(560, a=ORANGE, b="#a8396b", bg="#ecd8b0", arch=None, windows=(260, 1340)), rug(800, 660, 900, 170, "#1f3f4a", "#7c1f2c"))
    for x, c in ((420, "#1f6f78"), (1180, "#7a3b22"), (1360, "#2f7a56")):
        s.add(extra(more.box(0, 0, 150, 84, c), x, 742, 1.1))
    girl = s.add(golnar(640, 830, s=1.18))
    s.add(Node(None, 850, 750, glow=[240, "#ffe58a99"]).swing("s", .07, 2.1), extra(more.box(0, 0, 150, 60, "#1f6f78"), 850, 846, 1.1))
    chest = s.add(jewels())
    chest.at.update(x=850, y=782, s=1.3)
    chain = Node("".join(C(math.sin(i * .52) * 21, 22 - math.cos(i * .52) * 25, 5.6, (GOLD, "#c4382f", "#f7f3ea")[i % 3], INK, 1) for i in range(12)), size=1.8)
    girl.front.hand.add(chain)
    girl.front.hold(0, 90, -96, .01).hold(.6, 78, -150, .8).hold(2.2, 100, -100, .7)
    chain.to(2.9, .2, o=0)
    girl.head.to(.5, .7, r=8)
    s.cam((0, -30, 60, 1.3), (s.D, 0, 80, 1.5))

    # from the roof, and down on a rope
    wall = Node(more.castle(900, 750, 560, 380, more.PU, more.OR, door=False, top=more.NV), size=.95)
    s = f.shot(2, 1, 3)
    a = s.at(1)
    s.add(day[0], drift(160, 1, 300, 12), *day[1:])
    s.add(*(Node(p.art, size=p.size, depth=p.depth, o=0, kids=p.kids).to(a - .5, .7, o=1) for p in (dark[0], moonlight(250, 180), *dark[1:])))
    s.nodes[-3].at.update(x=250, y=180)
    s.add(trees(("cypress", 120, 760, 380)))
    girl = s.add(golnar(1090, 495, flip=-1))
    s.add(wall)
    ride = s.add(Horse(330, 816, .72, 1, **WHITE_HORSE))
    friend = s.add(groom(460, 830, 1))
    boy = s.add(ardashir(660, 836, flip=-1))
    boy.talk((.2, a - .8))
    friend.talk((1, 2))
    boy.hold.swing("r", 3, .5, 0, .4, a - 1)
    boy.front.hold(.4, 60, -150, .5).hold(a, 34, -106, .5)
    girl.front.hold(.9, 18, -136, .6)
    girl.back.hold(.9, 6, -128, .6)
    girl.head.to(.9, .6, r=13)
    s.add(Node(None, 1080, 340, glow=[150, "#ff9ab888"], o=0).to(1, .6, o=1).to(a - .5, .4, o=0))
    for p in (friend, ride):
        p.hide(a - .6, .4)
    rope = P(cr([(0, 0), (4, 130), (-3, 270), (0, 450)]), "none", INK, 7) + P(cr([(0, 0), (4, 130), (-3, 270), (0, 450)]), "none", "#e6bf73", 4) + "".join(C(0, q, 6, "#e6bf73", INK, 1.2) for q in range(60, 450, 60))
    s.add(Node(rope, 940, 372, sy=.03, o=0, size=1.1).to(a - .2, .1, o=1).to(a - .1, .5, OUT, sy=1))
    girl.hide(a + .1, .2)
    down = s.add(golnar(925, 560, o=0, front=(30, -215), back=(24, -180)))
    down.show(a + .2, .2)
    fall = s.D - a - 1
    down.to(a + .3, fall, LINEAR, y=832)
    down.front.shake(a + .3, a + .3 + fall, 16, .6)
    down.back.shake(a + .3, a + .3 + fall, 16, .6)
    down.front.hold(s.D - .7, 58, -120, .5)
    down.back.hold(s.D - .7, -22, -106, .5)
    down.turn(s.D - .8, -1)
    boy.turn(a - .3, 1)
    boy.head.to(a - .1, .4, r=-12)
    boy.walk(a + .4, 1, x=780, pace=.35)
    boy.front.hold(a + 1.2, 86, -140, .6)
    s.cam((0, 0, 0, 1.06), (a - .4, 80, 0, 1.14), (s.D, 100, 70, 1.34))

    # what the stars say
    s = f.shot(2, 3, 4)
    s.add(*hall(560, arch=None, windows=None, **court), rug(980, 660, 900, 180, "#1f3f4a", "#7c1f2c"))
    s.add(Node(star_wheel(), 860, 300, depth=.85, size=1.1).to(0, s.D, LINEAR, r=26), candle(1130, 700, 1))
    ruler = s.add(ardavan(1290, 836, flip=-1, seated=True, s=1.2, front=(50, -80)))
    wise = [s.add(Person(x, y, c, d, "turban", "#f7f3ea" if i else "#8d8478", s=1.1, flip=fl, hatc="#1f6f78")) for i, (x, y, c, d, fl) in enumerate(((760, 822, "#1a3277", None, 1), (960, 834, "#7a559c", "#e6bf73", 1)))]
    wise[0].front.hand.add(astrolabe())
    wise[0].front.hold(.2, 76, -170, .6)
    wise[1].front.hold(.5, 60, -190, .6).hold(3, 92, -130, .7)
    wise[1].talk((.6, s.D - .8))
    omen = Node(None, kids=[ardashir_rides(0, 100, s=.36), extra(crown(0, 0, 1.3), 6, -72)])
    s.add(thought(1130, 262, omen, t=2, s=.86))
    omen.kids[0].gallop(2, s.D - 2)
    ruler.head.to(3, .6, r=-8)
    ruler.front.hold(3.4, 20, -140, .7)
    girl = s.add(golnar(462, 832, s=1.12, front=(24, -128)))
    girl.lean(.6, 9, .7)
    girl.front.hold(3, 18, -140, .6)
    girl.head.to(3, .5, r=-5)
    s.add(curtain(300, 1, 720, CLARET), Node(rect(L, T, 545, HIGH, "#14504f", INK, 2) + vine(275, T, 275, 1000, 16, GOLD, 80, "#e6c36a"), size=.9))
    s.cam((0, 60, 40, 1.12), (s.D, -10, 50, 1.2))

    # come with me
    yard = trees(("cypress", 230, 770, 420), ("blossom", 1390, 770, 400))
    s = f.shot(2, 4)
    s.add(dark[0], *moon, *dark[1:], yard, candle(560, 822, .8))
    a, b, c = s.at(1), s.at(2), s.at(3)
    boy = s.add(ardashir(900, 836, s=1.2, flip=-1))
    girl = s.add(golnar(200, 832, s=1.16))
    girl.walk(0, 1.1, x=690, pace=.36)
    girl.talk((.7, a - .1), (c, s.D - .9))
    girl.front.hold(.8, 70, -150, .4)
    boy.turn(a - .1, 1)
    boy.front.hold(a, 104, -170, .5)
    boy.talk((a, b - .2), (b + .1, c - .2))
    girl.front.hold(a, 28, -108, .6)
    boy.turn(b - .3, -1)
    boy.front.hold(b, 92, -116, .5)
    girl.front.hold(c + .2, 88, -114, .6)
    girl.back.hold(c + 1, 14, -132, .6)
    girl.head.to(c, .5, r=-6)
    s.add(Node(None, 795, 690, glow=[250, "#ffe9a099"], o=0).to(c + .5, 1, o=1), petals(900, 260, 1300, 24))
    s.cam((0, -60, 50, 1.2), (b, 0, 70, 1.36), (s.D, 0, 90, 1.56))

    # gold, and two horses
    s = f.shot(3, 0, .55)
    s.add(*stable(True), hay(1500, 780, .9))
    for i, x in enumerate((1395, 1505)):
        p = s.add(groom(x, 838, i, seated=True, flip=-1, front=(40, -40)))
        p.head.at["r"] = 20
        p.head.shut(0)
        p.hold.swing("r", 2, 2.6, i * .4)
    s.add(Horse(1150, 780, .72, 1, **BLACK_HORSE), candle(360, 720, .8))
    s.add(Horse(940, 826, .78, 1, **WHITE_HORSE))
    boy = s.add(ardashir(700, 838, front=(80, -130)))
    boy.front.shake(0, 1.4, 12, .5)
    boy.turn(1.5, -1)
    girl = s.add(golnar(-40, 832))
    box = Node(None, 10, 18, kids=[jewels()], s=.8)
    girl.front.hand.add(box)
    girl.front.hold(0, 62, -100, .01)
    girl.back.hand.add(sack(0, 74, .7))
    girl.walk(0, 2, x=520, pace=.4)
    boy.front.hold(2, 76, -112, .5)
    boy.nod(2.6, 10, .4)
    s.wash("#101a44", (0, .16), (s.D, .16))
    s.cam((0, -120, 60, 1.2), (s.D, 80, 80, 1.26))

    # away in the night
    s = f.shot(3, .55, 1)
    s.add(dark[0], *moon, *dark[1:], Node(more.castle(40, 610, 210, 150, more.PU, more.OR, door=False, top=more.NV), depth=.6, size=1))
    she, he = s.add(golnar_rides(-60, 786)), s.add(ardashir_rides(140, 850, True))
    she.gallop(0, s.D, x=1130)
    he.gallop(0, s.D, x=1330, period=.5)
    s.add(dustcloud(60, 846, 260, "#c9d8e855").to(0, s.D, LINEAR, x=1200))
    s.cam((0, -140, 50, 1.2), (s.D, 150, 50, 1.2))

    # the king races after them
    morning = [sky("dusk"), sun(1240, 300, 1.3), drift(170, 1, 300, 14), far_hills([ROCK[0], ROCK[1], ROCK[3]], 440, .35, 53), meadow(650, "#e6d9a8", "#a9c08a")]
    s = f.shot(3, 1, 2)
    s.add(*morning, Node(more.castle(60, 700, 330, 300, more.PU, more.OR, top=more.NV), depth=.9, size=1))
    team = [s.add(knight(-300 - i * 190, 800 + (i % 2) * 24, i, s=.6)) for i in range(3)]
    for i, k in enumerate(team):
        k.front.hand.add(spear(200))
        k.gallop(0, s.D, x=700 - i * 190, period=.5 + i * .03)
    aide, ruler = s.add(minister_rides(-60, 800)), s.add(ardavan_rides(160, 850))
    aide.gallop(0, s.D, x=950, period=.54)
    ruler.gallop(0, s.D, x=1210)
    ruler.front.hold(0, 100, -180, .3)
    s.cam((0, -120, 50, 1.16), (s.D, 100, 50, 1.2))

    # two riders came by
    village = [day[0], drift(170, 1, 500, 12), *day[1:], Node(more.house(1060, 740, 280, 210) + more.house(1340, 720, 230, 170) + cypress(1010, 740, 300), depth=.9, size=1)]
    s = f.shot(3, 2, 3)
    s.add(*village)
    aide, ruler = s.add(minister_rides(-240, 790)), s.add(ardavan_rides(-60, 850))
    ruler.step(0, 1.1, x=420, period=.8)
    aide.step(0, 1.1, x=130, period=.8)
    folk = [s.add(Person(870, 836, "#5d7d5a", None, "cap", "#8d8478", s=1.12, flip=-1, hatc="#c4382f", motif="#c9d3a0")), s.add(lady(1010, 822, 1, flip=-1)), s.add(groom(1120, 836, 0, s=.8, flip=-1))]
    folk[0].talk((.8, s.D - .3))
    folk[0].front.hold(.8, 70, -170, .5)
    folk[0].back.hold(2, -90, -160, .5)
    folk[1].talk((2.6, 4))
    small = Node(None, kids=[golnar_rides(0, 76, s=.26), ardashir_rides(110, 96, s=.29), Ram(-140, 96, .56)])
    small.kids[2].light.at["o"] = .7
    s.add(thought(730, 262, small, t=.9, s=1.05))
    for p in small.kids[:2]:
        p.gallop(.5, s.D - .5)
    ruler.head.to(1.6, .6, r=-7)
    s.cam((0, -120, 50, 1.14), (s.D, -40, 30, 1.2))

    # the glory of kings
    s = f.shot(3, 3)
    s.add(*village[:4], Node(cypress(1420, 760, 380), size=1))
    a = s.at(1)
    ruler = s.add(ardavan_rides(480, 850, s=.84))
    aide = s.add(minister_rides(1130, 850, s=.82, flip=-1))
    aide.head.talk((.1, s.D - .5))
    aide.front.hold(.3, 80, -210, .6).hold(a, 110, -160, .6).hold(a + 1.8, 70, -200, .6)
    big = Ram(0, 84, .72)
    s.add(thought(800, 270, big, extra(crown(0, 0, 1.2), -20, -46).swing("y", 5, 2), t=.4))
    ruler.front.hold(a + .6, 30, -130, .7)
    ruler.head.to(.6, .6, r=-6).to(a + .8, .7, r=11)
    s.cam((0, 0, 30, 1.14), (s.D, 0, 20, 1.26))

    # do not stop
    s = f.shot(4, 0, 4)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(day[0], sun(300, 170), drift(170, 1, 700, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 55), meadow(650, "#e8dfae", "#c9c68c", step=90))
    s.add(trees(("cypress", 1440, 760, 360), ("blossom", 1250, 740, 320)), Node(scenes.pool(0, 0, 500, 120), 1000, 776, size=1.1))
    lads = [s.add(Person(x, y, d, None, "turban", None, s=1.08, flip=-1, hatc=h, motif="#fbf0dc")) for x, y, d, h in ((1290, 836, ORANGE, "#2f7a56"), (1420, 822, "#1f6f78", "#c4382f"))]
    she, he = s.add(golnar_rides(-260, 790)), s.add(ardashir_rides(-60, 850, True))
    she.step(0, 3, x=330, period=1.3)
    he.step(0, 3, x=530, period=1.3)
    for p, t in ((she, .4), (he, .8)):
        p.head.to(t, .7, r=15)
        p.rider.to(t, .7, r=9)
        p.head.to(a, .3, r=-3)
        p.rider.to(a, .3, r=0)
    he.front.hold(2.4, 116, -70, .6).hold(a + .3, 100, -60, .5)
    for i, p in enumerate(lads):
        p.walk(a - .6, .8, x=p.at["x"] - 60, pace=.3)
        p.front.hold(a - .2 + i * .15, 112, -190, .3).shake(a + .1, s.D, 14, .4)
        p.back.hold(a - .2 + i * .15, -106, -176, .3)
        p.talk((a, b), (c - .1, s.D)) if i else p.talk((a, s.D))
    s.cam((0, -140, 60, 1.2), (a, 40, 60, 1.2), (s.D, 80, 70, 1.3))

    # the ram catches up
    s = f.shot(4, 4)
    a = s.at(1)
    s.add(sky("dusk"), sun(1180, 300, 1.4), drift(160, 1, 500, 14), far_hills([ROCK[0], ROCK[1], ROCK[3]], 440, .35, 53).to(0, s.D, LINEAR, x=-160), morning[4])
    s.add(Node(blossom(0, 0, 330, seed=15) + cypress(150, 10, 330) + cypress(900, 0, 300) + blossom(1500, 6, 340, seed=9), 700, 740, size=.9).to(0, s.D, LINEAR, x=-1100))
    she, he = s.add(golnar_rides(560, 780)), s.add(ardashir_rides(740, 846, True))
    for p, x in ((she, 1010), (he, 1210)):
        p.gallop(0, s.D, x=x)
    ram = s.add(Ram(-160, 850, 1.1))
    ram.to(.2, a - .6, SOFT, x=760).to(a - .2, s.D - a + .2, LINEAR, x=850)
    he.head.to(1.4, .5, r=-4)
    s.add(Node(None, 1000, 700, glow=[460, "#ffe58a55"], o=0).to(a - .8, 1, o=1))
    aide, ruler = s.add(minister_rides(-420, 800, s=.66)), s.add(ardavan_rides(-260, 850, s=.76))
    ruler.gallop(a - 1, 1.3, x=270, ease=OUT)
    aide.gallop(a - 1, 1.3, x=30, ease=OUT)
    ruler.front.hold(a - .2, 80, -200, .4).hold(a + .8, 90, -60, .5)
    ruler.head.to(a + .7, .4, r=14)
    for p, t in ((ruler, a + 1.2), (aide, a + 1)):
        p.to(t, .3, sx=-1)
        p.step(t + .3, s.D - t - .3, x=p.now("x") - 330, period=.8)
    s.cam((0, 40, 60, 1.14), (a - .4, 30, 50, 1.12), (a + .5, -90, 50, 1.12), (s.D, -120, 50, 1.14))

    # the people come
    s = f.shot(5, 0, 1)
    s.add(sky("dawn"), sun(300, 200), drift(170, 1, 800, 10), *sea(470), Node(None, depth=.7, kids=[Boat(1130, 640, .62).to(0, 3, OUT, x=1010), Boat(1500, 610, .5, sail="#f0c25a").to(0, 4, OUT, x=1370)]), meadow(700, "#f0e2b4", "#d9c48c", step=110))
    boy, girl = s.add(ardashir(420, 830, s=1.18)), s.add(golnar(270, 822))
    boy.front.hold(.5, 90, -150, .6)
    boy.back.hold(1.4, -60, -140, .6)
    boy.talk((1.4, s.D - .4))
    for i in range(6):
        x = 720 + i * 126
        p = s.add((soldier if i % 3 == 1 else noble)(x + 760, 806 + (i % 3) * 16, i, s=1, flip=-1))
        p.walk(0, 1.8 + i * .12, x=x, pace=.4)
        p.lean(2.1 + i * .12, 13, .5)
        p.front.hold(2.1 + i * .12, 16, -124, .5)
    s.cam((0, 30, 50, 1.12), (s.D, -20, 60, 1.2))

    # forty days, and a storm
    s = f.shot(5, 1, 2)
    m = s.D * .48
    s.add(sky("dusk"), Node(None, depth=.15, o=0, kids=[Node(sky("storm").art, size=.3)]).to(m - .7, .8, o=1), far_hills([ROCK[4], ROCK[2]], 440, .35, 56), meadow(650, "#c9c68c", "#94955f"))
    for x, y, z, q in ((330, 170, 1.5, 1), (900, 140, 1.8, -1), (1380, 190, 1.4, 1)):
        s.add(Node(cloud(0, 0, 1, 1, "#6a7391", "#2a3150"), x + 500, y, s=z, sx=q, o=0, depth=.4, size=1.4).to(m - 1, .8, o=1).to(m - 1, 1.6, OUT, x=x))
    for q in range(2):
        for i in range(3):
            k = s.add(knight(-40 - i * 150 if q == 0 else 1640 + i * 150, 780 + (i % 2) * 24, i + q, s=.56, flip=1 - 2 * q))
            k.front.hand.add(extra(more.banner(0, 0, 230, (BLUE, PLUM)[q]), 0, 40) if i == 1 else spear(200))
            k.gallop(0, 1.5, x=430 - i * 150 if q == 0 else 1170 + i * 150, ease=OUT)
            if q:
                k.head.to(m + .8 + i * .15, .5, r=16)
                k.to(m + 1.1 + i * .15, .3, sx=1)
                k.gallop(m + 1.4 + i * .15, s.D - m - 1.4, x=2100 + i * 150)
    hero, ruler = s.add(ardashir_rides(-60, 850)), s.add(ardavan_rides(1660, 850, flip=-1))
    hero.gallop(0, 1.4, x=640, ease=OUT)
    ruler.gallop(0, 1.4, x=990, ease=OUT)
    for p, t in ((hero, 1.2), (ruler, 1.6)):
        p.front.hand.add(blade(165, 1.05))
        p.front.hold(.3, 60, -230, .5)
        for i in range(3):
            if t + i * .8 + .5 < m + .4:
                p.front.hold(t + i * .8, 120, -140, .2, IN).hold(t + i * .8 + .3, 60, -230, .3)
    foot = [s.add(soldier(x, 842, i, s=1, flip=-1)) for i, x in enumerate((1220, 1370))]
    low = [s.add(soldier(x, 842, i, s=1, flip=-1, seated=True, front=(40, -130), back=(30, -120), o=0)) for i, x in enumerate((1220, 1370))]
    for i, (p, q) in enumerate(zip(foot, low)):
        t = m + .9 + i * .25
        w = spear(200)
        p.front.hand.add(w.to(t - .3, .2, o=0))
        p.hide(t, .2)
        q.show(t, .2).lean(t + .2, 16, .5)
        s.add(extra(more.spear(0, 0, 200, -84), p.at["x"] - 10, 846, o=0).to(t - .2, .2, o=1))
    s.add(rain(o=0).to(m, .5, o=1), flash(m + .1, .7), flash(m + 1.5, .6))
    bolt = Node(P("M0 0L-34 110L6 104L-44 250L70 76L24 84L60 0Z", "#fff6c8", "#f0c25a", 2), 1130, 150, o=0, size=1.4)
    s.add(bolt.to(m + .05, .05, o=1).to(m + .3, .25, o=0))
    ruler.front.hold(m + .5, 100, -50, .6)
    ruler.head.to(m + .6, .6, r=16)
    s.wash("#18203f", (0, 0), (m - .5, 0), (m + .4, .24), (s.D, .2))
    s.cam((0, 0, 50, 1.1), (s.D, 70, 60, 1.24))

    # a city full of gardens
    s = f.shot(5, 2)
    city = more.castle(150, 640, 330, 230, more.TE, more.OR, top=more.NV) + more.castle(1080, 640, 360, 260, more.PU, more.OR, top=more.NV) + more.castle(620, 620, 340, 300, more.TE, more.RD, top=more.NV)
    s.add(day[0], sun(300, 170), drift(160, 1, 900, 10), day[1])
    s.add(Node(G(city, "translate(0 -620)"), 0, 620, sy=.02, depth=.75, size=1).to(.2, 1.8, OUT, sy=1))
    s.add(meadow(660, "#cfe8b0", "#8fc080", step=46))
    for i, (kind, x, y, h) in enumerate((("cypress", 60, 760, 330), ("blossom", 240, 780, 320), ("cypress", 400, 750, 280), ("cypress", 1190, 750, 280), ("blossom", 1370, 780, 330), ("cypress", 1540, 760, 340))):
        art = cypress(0, 0, h) if kind == "cypress" else blossom(0, 0, h, seed=i + 5)
        s.add(Node(art, x, y, s=.03, o=0, size=1).to(1 + i * .2, .1, o=1).to(1 + i * .2, 1.3, OUT, s=1))
    s.add(Node(scenes.pool(0, 0, 520, 110), 800, 722, size=1.1))
    lord = s.add(ardashir_king(800, 838, s=1.22, front=(34, -106), back=(-28, -102)))
    lord.front.hold(1, 90, -160, .8)
    lord.back.hold(1.6, -88, -156, .8)
    lord.front.hold(4.4, 40, -110, .8)
    lord.back.hold(4.4, -34, -104, .8)
    lord.talk((1.2, 3.4))
    for i, (x, fl) in enumerate(((330, 1), (470, 1), (1130, -1), (1270, -1))):
        p = s.add(noble(x, 822 + (i % 2) * 16, i, flip=fl) if i % 2 else lady(x, 822, i, flip=fl))
        p.lean(2.2 + i * .15, 18, .6).lean(3.6 + i * .15, 0, .6)
    s.add(petals(800, 200, 1500, 44))
    s.cam((0, 0, 20, 1.06), (s.D, 0, 60, 1.26))
    return f
