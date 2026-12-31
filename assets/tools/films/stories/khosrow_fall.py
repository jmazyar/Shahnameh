"""The fall of Khosrow Parviz."""
import episodes
from barbad import barbad
from cast import *
from gav_talhand import war_elephant
from rostam_born import bed, quilt
from sets import *
from shirin import carry, khosrow, lute_for, shirin, tears
from shirin_end import pile, shiruyeh
from stage import Film

GREY = "#b9ada0"
BLUE = "#2b4fa0"


def armed(x, y, seated=False, **k):
    """Khosrow in his mail, with the Roman helmet and the jewelled belt."""
    p = Person(x, y, BLUE, None, "helmet", GREY, **{"s": 1.14, "motif": "#f0d078", "seated": seated, **k})
    if seated:
        shape = cr([(-30, -128), (-18, -140), (18, -140), (30, -128), (36, -104), (32, -58), (50, -34), (0, -26), (-50, -34), (-32, -58), (-36, -104)], True)
        belt, up = -46, 0
    else:
        shape = cr([(-34, -124), (-20, -135), (20, -135), (34, -124), (31, -56), (44, -8), (0, -2), (-42, -8), (-31, -56)], True)
        belt, up = -92, -50
    o = G(episodes.mail(shape), f"translate(0 {up})") + P(cr([(-32, belt - 14), (0, belt - 8), (32, belt - 14), (32, belt), (0, belt + 6), (-32, belt)], True), GOLD, INK, 1.4)
    o += "".join(C(a, belt - 4, 3, "#c4382f", INK, .8) for a in (-20, -7, 7, 20)) + P(rib([(1, p.top + 5), (2, p.top - 14)], [9, 8], 4), "#f6d9bd", INK, 1)
    p.body.add(Node(o, size=1.3))
    return p


def fallen(x, y, **k):
    """Khosrow in prison, without his crown."""
    return Person(x, y, BLUE, "#c98f28", "none", GREY, **{"hair": GREY, "motif": "#f0d078", "s": 1.14, **k})


def page(x, y, **k):
    """The young servant."""
    return Person(x, y, "#2f7a56", "#f0c25a", "cap", None, **{"s": .86, "hatc": "#c4382f", "front": (34, -108), "back": (-26, -104), **k})


def zad(x, y, **k):
    """Zad Farrokh, the keeper of the king's door."""
    return Person(x, y, "#7a559c", "#2f7a56", "helmet", "#1b1420", **{"s": 1.12, "front": (34, -108), **k})


def gardener(x, y, **k):
    return Person(x, y, "#a86a3a", None, "cap", "#4a3626", **{"s": 1.04, "hatc": "#e6c98a", "motif": "#6b4f2a", "front": (30, -110), "back": (-26, -106), **k})


def elder(x, y, n=0, **k):
    """The two old men who carry the messages."""
    robe, coat, hat = (("#fbf0dc", "#1f6f78", "#c98f28"), ("#5a2a52", "#e6bf73", "#c4382f"))[n]
    return Person(x, y, robe, coat, "turban", "#f7f3ea", **{"s": 1.06, "hatc": hat, "front": (30, -110), "back": (-26, -106), **k})


def stranger(x, y, **k):
    """A barefoot man with a yellow face and blue eyes."""
    skin, hair = "#ecd08e", "#3a2a20"
    p = Person(x, y, "#7d7460", None, "none", hair, **{"s": 1.12, "skin": skin, "hair": hair, "motif": "#5d5648", "sash": "#4a3a2c", **k})
    for foot in p.shoes:
        foot.art = foot.art.replace("#7a3b22", skin)
    for eye in ((-1, -.6, 1.5), (11, -.6, 1.4)):
        p.head.art = p.head.art.replace(C(*eye, hair), C(*eye, "#2f86d6"))
    return p


def quince(x=0, y=0, **k):
    return Node(P(cr([(-13, 2), (-9, -11), (0, -15), (9, -11), (13, 2), (7, 13), (-7, 13)], True), "#f3c92f", INK, 1.5) + P("M0 -14q2 -7 7 -9", "none", "#5a3620", 2.4) + P("M2 -16q-12 -9 -16 1q9 5 16 -1Z", "#4f8a5a", INK, .9) + P("M-7 -2q2 -6 6 -7", "none", "#fff3b0", 2.4), x, y, size=2, **k)


def shield(x, y, **k):
    """The golden shield; x, y is where its straps hang."""
    o = P("M0 0L-24 38M0 0L24 38", "none", INK, 5) + C(0, 86, 60, "#e8b838", INK, 2.2) + C(0, 86, 51, "none", "#8a5a14", 2) + C(0, 86, 38, "#f3cf62", "#8a5a14", 1.8) + shamseh(0, 86, 23, 12)
    return Node(o + "".join(C(math.cos(k * .524) * 45, 86 + math.sin(k * .524) * 45, 3.2, "#fff3c4", "#8a5a14", 1) for k in range(12)), x, y, size=1.4, **k)


def big_tree():
    """The tree with the long branch, as in the painting."""
    o = union([rib([(1262, 812), (1244, 690), (1262, 520), (1230, 330)], [50, 36, 30, 20]), rib([(1258, 580), (1180, 492), (1050, 448), (922, 452)], [22, 18, 13, 7]), rib([(1258, 520), (1320, 420), (1350, 330)], [20, 13, 7])], "#8a5a3c", 2)
    for x, y, r in ((1080, 270, 104), (1370, 250, 118), (1220, 170, 140), (1010, 380, 58), (1400, 380, 76), (1190, 350, 80)):
        o += P(cr([(x + math.cos(i * .42) * r * (1 + .08 * math.sin(i * 2.6)), y + math.sin(i * .42) * r * .8 * (1 + .08 * math.sin(i * 2.6))) for i in range(15)], True), "#4f8a5a", INK, 1.6)
        o += "".join(P(f"M{x + math.cos(a) * r * q:.1f} {y + math.sin(a) * r * .8 * q:.1f}q6 -10 12 0q-6 8 -12 0Z", "#8fc07a", "#24502f", .7) for a in [k * .52 for k in range(12)] for q in (.35, .62, .86)) + "".join(flower(x + math.cos(a) * r * .5, y + math.sin(a) * r * .44, 8, "#e58aa0") for a in (.4, 2, 3.6, 5.2))
    return Node(o, size=1)


def garden_wall():
    """The wall of the king's garden with its gate."""
    o = "".join(cypress(x, 560, h) for x, h in ((-120, 260), (20, 300), (520, 270), (610, 330), (710, 250), (830, 300), (1460, 320), (1580, 260)))
    o += rect(L, 520, WIDE, 180, "#e6cfa6", INK, 1.8) + merlons(L, 520, WIDE, more.TE) + rect(L, 546, WIDE, 34, "#1a3277", GOLD, 2) + vine(L + 8, 563, L + WIDE - 8, 563, 12, GOLD, 60, "#e6c36a")
    o += tiles(130, 350, 300, 350, more.TE, more.RD, "#f3e2c2", 26) + merlons(130, 350, 300, more.BL) + P(archp(170, 700, 220, 290), GOLD, INK, 2) + P(archp(182, 700, 196, 274), "#f6e2a4", INK, 1.5)
    return Node(o, depth=.85, size=.85)


def cell():
    """The house where he is kept: brick walls, a window with bars, an open door, and dust on the floor."""
    o = rect(L, T, WIDE, HIGH, "#cdb189") + "".join(P(f"M{L + (r % 2) * 34 + c * 68} {T + r * 34}h68v34", "none", "#b1916a", 1.1) for r in range(22) for c in range(32))
    window = archp(560, 440, 210, 260)
    o += P(archp(544, 452, 242, 290), "#8a5a3c", INK, 2) + clip(window, rect(540, 170, 260, 280, lg("#6d9bd6", "#f6e6b4")) + cloud(660, 300, .45)) + "".join(P(f"M{588 + i * 38} 440V190", "none", INK, 8) for i in range(5)) + P("M560 330H770", "none", INK, 8) + P(window, "none", INK, 2)
    o += P(archp(1210, 640, 230, 420), "#7a3b22", INK, 2) + P(archp(1226, 640, 198, 396), lg("#f0d078", "#f6e6b4"), INK, 1.6)
    floor = rect(L, 640, WIDE, 500, lg("#c79a68", "#a87c4e"), INK, 2) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(660, 960):.0f}q14 -5 30 0", "none", "#8f673f", 1.3) for _ in range(120))
    return [Node(o, depth=.95, size=.7), Node(floor, depth=.95, size=.6)]


def beam(o=.5):
    """The light that falls through the window."""
    return Node(P("M570 440L760 440L900 850L420 850Z", lg("#fff3b0", "#fff3b022"), "none", 0), o=o, size=.4)


def cushion(x, y, c="#a8396b", **k):
    return Node(P(cr([(-64, 6), (-70, -20), (-40, -34), (40, -34), (70, -20), (64, 6), (0, 14)], True), c, INK, 1.7) + vine(-50, -10, 50, -10, 10, GOLD, 32) + C(-70, -10, 5, GOLD, INK, 1) + C(70, -10, 5, GOLD, INK, 1), x, y, size=1.3, **k)


def basin(x, y, **k):
    """A golden basin on a foot, with water."""
    o = P("M-62 -40C-56 0 -28 8 -16 12L-24 34H24L16 12C28 8 56 0 62 -40Z", GOLD, INK, 1.8) + vine(-44, -18, 44, -18, 7, "#7d1f14", 34)
    return Node(o + f'<ellipse cx="0" cy="-40" rx="62" ry="13" fill="#a9d2f2" stroke="{INK}" stroke-width="1.8"/>' + P("M-34 -40q12 -5 24 0t24 0", "none", "#fff", 1.6), x, y, size=1.4, **k)


def seen(*look, **k):
    """A head for the thoughts, high enough over the cloud to show its beard."""
    head = portrait(*look, s=1.4, **k)
    head.at["y"] = -30
    return head


def lamp():
    return Node(P("M0 -14V6", "none", INK, 3) + P("M-13 6H13L17 40H-17Z", "#f9d35c", INK, 1.6) + P("M-15 6L0 -8L15 6Z", GOLD, INK, 1.2) + rect(-19, 40, 38, 6, GOLD, INK, 1), size=1.5, kids=[Node(None, 0, 24, glow=[150, "#f9d35c66"]).swing("s", .07, .9)])


def film():
    f = Film("khosrow-fall", "#2f5a3a")
    court = hall(560, a="#1f6f78", b="#c4382f")
    chamber = hall(560, a="#a8396b", b="#2b4fa0", night=True)
    sons_court = hall(560, a="#5b7f8f", b="#8a2433")
    wall, tree, green, prison = garden_wall(), big_tree(), meadow(680), cell()
    plants = Node("".join(episodes.narcissus(x, y, z) for x, y, z in ((560, 800, 1), (700, 846, 1.1), (850, 790, .9), (1370, 830, 1.1), (1450, 780, 1))), size=1.1)

    def garden(s, kind="day", *lights):
        s.add(sky(kind), *lights, wall, green, tree, plants)

    # rich and hard
    s = f.shot(0, 0, 1)
    s.add(*court)
    s.add(rug(), seat(1040, 742, "#1f6f78", s=1.18))
    man = s.add(khosrow(1040, 698, "old", flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(pile(1250, 836, 1.1), pile(1390, 826, .9), pile(850, 846, .8))
    guard = s.add(soldier(1210, 770, 1, flip=-1, s=1.02))
    poor = s.add(Person(620, 830, "#8a7a5a", None, "cap", "#f7f3ea", s=1.04, hatc="#5a4a40", motif="#6b5f48", front=(40, -96)))
    child = s.add(Person(520, 836, "#7a6a78", None, "none", None, s=.68, motif="#5a4a58"))
    poor.lean(.2, 14, .6)
    poor.front.hold(.3, 96, -122, .6).shake(1, 2.6, 9, .6)
    poor.talk((.6, 2.8))
    man.front.hold(2.6, 100, -124, .4).shake(3, 4, 14, .5).hold(4.3, 44, -72, .7)
    man.talk((2.8, 4))
    poor.lean(3.6, 0, .4)
    poor.front.hold(3.6, 26, -110, .5)
    poor.head.to(3.8, .5, r=12)
    for p, t in ((poor, 4.4), (child, 4.5)):
        p.turn(t, -1)
        p.walk(t + .3, 3, x=p.at["x"] - 560)
    for i in range(2):
        boy = s.add(Person(-330 - i * 190, 806 + i * 24, ("#d9762b", "#2f7a86")[i], None, "cap", None, hatc="#f0c25a", front=(58, -96), back=(44, -92)))
        chest = s.add(Node(more.box(0, 0, 104, 58, ("#2b4fa0", "#7a3b22")[i]) + "".join(C(-36 + j * 12, -78 - (j % 3) * 7, 8, GOLD, INK, 1) for j in range(7)), boy.at["x"] + 62, 736 + i * 24, size=1.2))
        boy.walk(3.4, s.D - 3.4, x=660 - i * 190)
        chest.to(3.4, s.D - 3.4, LINEAR, x=722 - i * 190)
    s.cam((0, 70, 50, 1.26), (3.4, 40, 50, 1.22), (s.D, 20, 50, 1.14))

    # Shirin wakes him
    s = f.shot(0, 1, 4)
    s.add(*chamber)
    a = s.at(1)
    s.add(rug(720, 720, 1000, 130, "#1a3277", "#3a1420"), candle(1130, 740, 1.1), bed(640, 792, 560, "#2b4fa0"))
    asleep = fallen(0, 0, s=1.08, flip=-1, front=(26, -78), back=(-26, -78))
    asleep.head.shut(0)
    laid = s.add(lying(asleep, 480, 706, 88))
    up = s.add(fallen(730, 738, s=1.08, seated=True, front=(40, -80), back=(-40, -66), o=0))
    s.add(quilt(560, 756, 340, 96, "#c4382f"))
    wife = s.add(shirin(1090, 830, "queen", flip=-1))
    wife.walk(0, .7, x=915)
    wife.lean(.7, -0.01, .1).lean(.8, 16, .4)
    wife.front.hold(.7, 110, -92, .4).shake(1.1, a - .2, 14, .35)
    laid.to(a - .5, .25, o=0)
    up.show(a - .55, .25)
    wife.lean(a - .2, 0, .4)
    wife.talk((a, s.D - 1))
    wife.turn(a + .3, 1)
    wife.front.hold(a + .3, 92, -176, .5).shake(a + .9, s.D, 8, .6)
    up.front.hold(a + 1, 26, -160, .6)
    up.head.to(a + .8, .5, r=-6)
    s.cam((0, 0, 70, 1.4), (a, 0, 60, 1.36), (s.D, 90, 50, 1.26))

    # the watchmen
    s = f.shot(0, 4)
    s.add(sky("night"), twinkle(), moonlight(300, 190), far_hills(more.NIGHT, 440, .35, 28))
    glow = rect(0, 0, 1600, 900, "#f9d35c")
    s.add(Node(more.castle(980, 700, 420, 330, more.TE, more.PU, win=((1030, 590, 80, 120, glow), (1270, 590, 80, 120, glow))) + cypress(900, 720, 300) + cypress(1480, 720, 330), depth=.85, size=.95), meadow(680, "#7fa58c", "#4f7d6c"))
    a = s.at(1)
    for i, (x, to_) in enumerate(((180, 470), (1290, 1010))):
        p = s.add(Person(x, 832 - i * 14, ("#5d5580", "#2f7a86")[i], ("#d9762b", None)[i], "helmet", ("#241914", None)[i], s=1.1, flip=1 - 2 * i))
        light = lamp()
        p.front.hand.add(light)
        carry(p, light, 0, 84, -140, .01)
        p.walk(0, 2.4, x=to_, pace=.6)
        p.back.hold(1 + i * 1.2, 26, -156, .5)
        p.head.to(1 + i * 1.2, .4, r=-9)
        p.talk((1.3 + i * 1.2, 2.9 + i), (a + .3 + i * .8, a + 2 + i * .8), (a + 3.4 + i * .5, s.D - .3))
    old = Node(None, kids=[seen("crown", GREY)]).to(a - 1, .8, o=0, x=-60)
    bars = Node("".join(P(f"M{x} -72V92", "none", INK, 9) + P(f"M{x} -72V92", "none", "#6d7a8a", 5) for x in (-70, -35, 0, 35, 70)) + P("M-84 -72H84M-84 92H84", "none", INK, 10), size=1.4)
    son = Node(None, o=0, kids=[seen("none", None), bars.to(a + 2.6, 1, y=-200, o=0)]).to(a - .6, .7, o=1)
    son.add(Node(crown(0, 0, 1.75), 6, -170, o=0, size=1.6).to(a + 3.3, .3, o=1).to(a + 3.3, .8, OUT, y=-19))
    s.add(thought(740, 272, old, son, t=.3, s=.95))
    s.cam((0, -40, 40, 1.12), (s.D, 0, 20, 1.24))

    # the shield on the branch
    s = f.shot(1, 0, 2)
    garden(s, "dawn", drift(200, 1, 500, 10))
    a = s.at(1)
    disc = s.add(shield(0, 0))
    man, boy = s.add(armed(260, 826), page(110, 836))
    man.walk(0, a - .2, x=880)
    boy.walk(0, a, x=720)
    man.front.hold(0, 70, -150, .01)
    disc.at.update(x=350, y=640)
    disc.to(0, a - .2, LINEAR, x=970).swing("r", 5, 1.24, 0, 0, a)
    man.front.hold(a - .1, 72, -236, .8)
    disc.to(a - .1, .8, x=934, y=454).swing("r", 5, 1.8, 0, a + .8, s.D)
    man.front.hold(a + 1, 34, -110, .5)
    man.walk(a + 1.4, 1.1, x=1090)
    sits = s.add(armed(1090, 826, True, front=(56, -70), back=(-50, -62), o=0))
    man.hide(a + 2.7, .25)
    sits.show(a + 2.65, .25)
    sits.turn(a + 3.3, -1)
    s.add(extra(scenes.sword(0, 0, -86, 1), 1200, 838, o=0).show(a + 2.9, .3))
    boy.lean(a + 3, 12, .4).lean(a + 3.7, 0, .4)
    s.cam((0, -230, 50, 1.3), (a, 60, 40, 1.24), (s.D, 170, 60, 1.36))

    # a piece of the belt
    s = f.shot(1, 2, 5)
    garden(s, "day", sun(700, 170), drift(230, .8, 150, 12))
    a, b = s.at(1), s.at(2)
    s.add(shield(934, 454).swing("r", 3, 2.6))
    man = s.add(armed(1090, 826, True, flip=-1, front=(12, -64), back=(-20, -60)))
    s.add(extra(scenes.sword(0, 0, -86, 1), 1200, 838))
    boy = s.add(page(1290, 820, flip=-1))
    boy.head.at["r"] = 7
    work = s.add(gardener(610, 826, flip=-1))
    hoe = extra(P("M0 60V-150", "none", INK, 7) + P("M0 60V-150", "none", "#a8743f", 4.6) + P("M-6 62H34L30 74H-6Z", "#8793a3", INK, 1.3), 0, 0)
    work.front.hand.add(hoe)
    carry(work, hoe, 0, 60, -110, .01, 14)
    work.lean(0, 12, .3).lean(.7, 0, .4).lean(1.2, 14, .3).lean(1.7, 0, .3)
    man.head.to(.3, .5, r=9)
    man.hold.swing("r", 1.5, 1.6, 0, 0, a)
    hoe.to(a - .1, .3, o=0)
    work.turn(a - .2, 1)
    work.walk(a + .1, 1.2, x=870, pace=.4)
    kneels = s.add(gardener(870, 830, seated=True, front=(40, -70), back=(-34, -56), o=0))
    work.hide(a + 1.3, .2)
    kneels.show(a + 1.25, .2)
    gem = Node(rect(-24, -9, 48, 18, GOLD, INK, 1.6) + "".join(C(x, 0, 5, c, INK, .9) for x, c in ((-14, "#c4382f"), (0, "#2f7a56"), (14, "#c4382f"))), size=2, o=0)
    man.head.to(a, .4, r=0)
    man.front.hand.add(gem.to(a + .5, .2, o=1))
    carry(man, gem, a + .9, 94, -118, .6)
    kneels.front.hold(a + 1.5, 100, -110, .5)
    gem.to(b - .5, .1, o=0)
    got = Node(gem.art, size=2, o=0).to(b - .5, .1, o=1)
    kneels.front.hand.add(got)
    carry(kneels, got, b - .3, 60, -80, .5)
    man.talk((b - .2, b + 1.4))
    man.front.hold(b, 100, -140, .5)
    kneels.nod(b + .2, 10, .25)
    kneels.hide(b + 1.1, .2)
    work.show(b + 1.05, .2)
    work.turn(b + 1.2, -1)
    work.walk(b + 1.4, s.D - b - 1.3, x=740, pace=.36)
    s.cam((0, 90, 50, 1.26), (a + 1.4, 190, 80, 1.5), (s.D, 110, 60, 1.34))

    # the jeweller
    s = f.shot(1, 5)
    s.add(sky("gold"), Node(more.house(-60, 700, 300, 300) + more.house(980, 700, 260, 250) + more.house(1290, 700, 300, 320), depth=.8, size=.9), Node(rect(L, 690, WIDE, 450, lg("#eed6ac", "#d9b888"), INK, 2), depth=.9, size=.5))
    who = s.add(Person(960, 756, "#5a2a52", "#f0c25a", "turban", "#8d8478", flip=-1, hatc="#2f7a56", s=1.08))
    awning = G(cloth("M-230 -350H230L206 -276L154 -296L104 -274L52 -296L0 -274L-52 -296L-104 -274L-154 -296L-206 -276Z", "#1f6f78", GOLD, 22), "translate(0 -88)")
    table_ = rect(-190, -92, 380, 92, "#8a5a3c", INK, 1.8) + vine(-176, -44, 176, -44, 18, GOLD, 66) + rect(-204, -108, 408, 20, "#a8743f", INK, 1.6) + P("M-190 -92V-428M190 -92V-428", "none", INK, 9)
    goods = "".join(C(-150 + i * 20, -116, 7, ("#c4382f", GOLD, "#2b4fa0")[i % 3], INK, 1) for i in range(5)) + G(scenes.ewer(0, 0, .8, GOLD), "translate(130 -108)")
    s.add(Node(table_ + awning + goods, 960, 816, size=1.1))
    baker = s.add(Person(470, 812, "#fbf0dc", "#d9762b", "cap", "#4a3626", s=1.02, hatc="#f7f3ea"))
    work = s.add(gardener(300, 832))
    work.walk(0, .9, x=640, pace=.36)
    got = Node(gem.art, size=2)
    work.front.hand.add(got)
    carry(work, got, 0, 60, -120, .01)
    carry(work, got, .8, 100, -134, .4)
    got.to(1.5, .1, o=0)
    his = Node(gem.art, size=2, o=0).to(1.5, .1, o=1)
    who.front.hand.add(his)
    carry(who, his, 1, 92, -130, .4)
    carry(who, his, 1.6, 54, -156, .4)
    who.lean(2.2, -8, .3).lean(3, 0, .5)
    who.talk((2.3, s.D - .3))
    who.back.hold(2.3, 14, -190, .4)
    s.add(thought(700, 262, seen("crown", GREY), t=2.2, s=.85))
    work.lean(2.8, -7, .4)
    work.back.hold(2.8, -56, -130, .4)
    baker.front.hold(2.7, 30, -140, .4)
    s.cam((0, -20, 60, 1.24), (s.D, 20, 50, 1.4))

    # three hundred riders
    s = f.shot(2, 0, 3)
    s.add(sky("day"), drift(180, 1, 500, 10))
    lances = s.add(Node("".join(more.spear(i * 27, (i % 3) * 14, 190 + (i * 37) % 60, (i % 5) - 2) for i in range(26)), -760, 640, depth=.85, size=1))
    s.add(wall, green, tree, plants, shield(934, 454).swing("r", 3, 2.6))
    a, b = s.at(1), s.at(2)
    boy = s.add(page(1330, 812, flip=-1))
    boy.back.hold(.6, 20, -128, .5)
    lances.to(0, a + .4, LINEAR, x=20).swing("y", 9, .5, 0, 0, a + .4)
    lances.to(b + 1.4, s.D - b - 1.4, IN, x=-600)
    sits = s.add(armed(1090, 826, True, flip=-1, front=(56, -70), back=(-50, -62)))
    man = s.add(armed(1090, 830, flip=-1, o=0))
    sits.hide(1.4, .2)
    man.show(1.35, .2)
    sword = blade(150, 1.05)
    man.front.hand.add(sword)
    man.front.hold(1.4, 40, -90, .1).hold(a - .1, 88, -196, .5).hold(b + 1.4, 70, -96, .8)
    man.walk(a, .5, x=1070, pace=.4)
    for i, (x, y, z) in enumerate(((300, 752, .48), (520, 764, .48), (130, 800, .54), (390, 822, .56), (640, 834, .56))):
        k = s.add(knight(x - 980, y, i, s=z))
        k.gallop(i * .06, a - .2, x=x)
        t = b + .3 + i * .12
        k.rider.to(b - .3 + i * .1, .5, r=7)
        k.head.to(b - .3 + i * .1, .5, r=16)
        k.front.hold(b - .3 + i * .1, 34, -182, .5)
        tears(k, b, s.D)
        k.to(t + 1, .35, sx=-1)
        k.gallop(t + 1.4, s.D - t - 1.4, x=x - 520)
    s.cam((0, -60, 40, 1.1), (a, 20, 40, 1.14), (s.D, 40, 40, 1.24))

    # all Iran is against you
    s = f.shot(2, 3, 5)
    garden(s, "gold", drift(190, 1, 300, 8))
    a = s.at(1)
    s.add(shield(934, 454).swing("r", 3, 2.6), page(1350, 812, flip=-1))
    man = s.add(armed(1090, 830, flip=-1))
    sword = blade(150, 1.05)
    man.front.hand.add(sword)
    man.front.hold(0, 60, -92, .01)
    foe = s.add(zad(280, 800))
    foe.walk(.2, a - 1.6, x=770, y=830, pace=.6)
    man.front.hold(1, 84, -130, .5)
    foe.lean(a - 1.2, 14, .4).lean(a - .5, 0, .4)
    foe.talk((a - .2, s.D - .5))
    foe.front.hold(a - .3, 92, -140, .5).hold(a + 1, 70, -170, .5)
    foe.back.hold(a - .3, -84, -140, .6)
    host = Node(None, kids=[Node(portrait("helmet", b_, s=.86).art, x, y, s=.86, size=1.2) for x, y, b_ in ((-96, -14, None), (0, -22, "#241914"), (96, -14, "#4a3626"), (-48, 26, "#1b1420"), (48, 26, None))])
    s.add(thought(600, 276, host, t=a, s=.9))
    man.front.hold(a + 1, 40, -84, .8)
    man.head.to(a + 1.2, .8, r=11)
    s.cam((0, 0, 50, 1.16), (a, 110, 50, 1.34), (s.D, 90, 40, 1.3))

    # on the elephant
    s = f.shot(2, 5)
    s.add(sky("dusk"), sun(420, 330), far_hills([ROCK[4], ROCK[2]], 440, .35, 7), Node(more.castle(1340, 690, 330, 330, more.PU, more.OR, win=((1390, 590, 60, 100, ""), (1560, 590, 60, 100, ""))), depth=.75, size=.9), meadow(670, *SAND, step=110))
    for i in range(4):
        k = s.add(knight(40 + i * 330, 746 + (i % 2) * 8, i, s=.44))
        k.front.hand.add(spear(230))
        k.step(0, s.D, x=k.at["x"] + 190)
    man = armed(-14, -200, True, s=.94, front=(50, -66), back=(-46, -60))
    man.head.at["r"] = 12
    big = s.add(war_elephant(560, 836, man, "#7c1f2c", 1))
    big.walk(0, s.D, x=760)
    foe = s.add(zad(890, 834, s=1.08))
    foe.walk(0, s.D, x=1090, pace=.75)
    foe.front.hold(0, 60, -130, .01)
    boy = s.add(page(280, 836))
    boy.walk(0, s.D, x=480)
    boy.head.at["r"] = 8
    s.add(dustcloud(640, 846, 900))
    s.cam((0, -150, 30, 1.18), (s.D, 60, 30, 1.18))

    def jail(s, x=690):
        s.add(*prison, beam(.4))
        s.add(rug(x, 700, 840, 140, "#d9a93a", "#7c1f2c"))

    # a quince in his hand
    s = f.shot(3, 0, 2)
    jail(s)
    a = s.at(1)
    s.add(cushion(410, 800, "#1f6f78"), cushion(660, 806))
    man = s.add(fallen(500, 806, seated=True, front=(70, -108), back=(-62, -30)))
    man.hold.at["r"] = -7
    fruit = quince(0, 4)
    man.front.hand.add(fruit)
    man.front.hold(1, 44, -134, .8).hold(2.8, 74, -108, .8)
    man.head.to(1, .7, r=7).to(a, .5, r=0)
    guard = s.add(soldier(1450, 800, 4, flip=-1))
    guard.back.hand.add(spear(200))
    men = [s.add(elder(1420 + i * 150, 790 + i * 20, i, flip=-1)) for i in range(2)]
    letter = extra(more.scroll(0, 0), 0, 18, .62)
    men[0].front.hand.add(letter)
    carry(men[0], letter, 0, 50, -112, .01)
    for i, p in enumerate(men):
        p.walk(a - 1.6 + i * .2, 2.2, x=1130 + i * 130, y=806 + i * 14)
        p.lean(a + .8 + i * .2, 18, .5).lean(a + 1.8 + i * .2, 0, .5)
    carry(men[0], letter, a + 2, 88, -132, .5)
    men[0].talk((a + 2.2, s.D - .1))
    s.cam((0, -170, 70, 1.42), (a - .6, -90, 60, 1.3), (s.D, 40, 50, 1.2))

    # it rolls into the dust
    s = f.shot(3, 2, 3)
    jail(s)
    s.add(cushion(410, 800, "#1f6f78"), cushion(660, 806))
    man = s.add(fallen(500, 806, seated=True, front=(74, -108), back=(-62, -30)))
    men = [s.add(elder(1200 + i * 130, 796 + i * 14, i, flip=-1)) for i in range(2)]
    man.front.hold(.1, 100, -46, .9).hold(1.4, 50, -80, .7)
    fruit = s.add(quince(585, 694))
    fruit.to(.1, .9, x=660, y=759).to(1.7, 1, IN, x=722, y=770, r=100).to(2.7, .35, IN, y=786, x=756, r=170)
    fruit.to(3.05, 2.2, LINEAR, x=1090, r=880).to(5.25, .5, OUT, x=1146, y=806, r=1010)
    s.add(dustcloud(1146, 818, 70, "#8f673f88", 14, o=0).to(5.3, .2, o=1).to(6.3, .5, o=0))
    man.head.to(2, .6, r=9)
    man.lean(2.2, 8, .7)
    man.front.hold(2.7, 96, -90, .5).hold(5.4, 40, -84, .7)
    for i, p in enumerate(men):
        p.head.to(2.4, .6, r=9)
        p.front.hold(4.6 + i * .3, 26, -142, .5)
    men[0].lean(5.9, 22, .7)
    men[0].front.hold(5.9, 60, -62, .7)
    s.cam((0, -150, 100, 1.5), (2.6, -110, 110, 1.6), (5.3, 200, 110, 1.6), (s.D, 210, 100, 1.5))

    # he looks up to heaven
    s = f.shot(3, 3, 6)
    s.add(*prison)
    s.add(rug(760, 716, 900, 140, "#d9a93a", "#7c1f2c"))
    s.wash("#1b1836", (0, .15), (1.6, .42), (s.D, .42))
    a = s.at(1)
    s.add(beam(.35).to(.2, 1.4, o=.95), Node(None, 665, 330, glow=[330, "#fff3b088"]).swing("s", .06, 3))
    man = s.add(fallen(830, 826, s=1.34, flip=-1, seated=True, front=(50, -70), back=(-50, -60)))
    man.head.to(.3, .9, r=-15)
    man.front.hold(a - .6, 84, -176, .9)
    man.back.hold(a - .3, 60, -170, .9)
    man.talk((a, s.D - 1))
    s.add(quince(1050, 828, r=80))
    s.add(Node(None, 660, 620, dust=dict(n=24, box=[-130, -200, 170, 200], vy=-14, sway=16, life=3, size=[1.6, 3.8], colors=["#ffe9a0", "#fff6da"])))
    s.cam((0, 40, 80, 1.36), (s.D, -20, 10, 1.44))

    # the garden and its wall
    s = f.shot(3, 6)
    s.add(sky("day"), sun(1230, 190), drift(190, 1, 300, 12), far_hills(None, 430, .35, 14), meadow(630))
    a = s.at(1)
    dark = s.add(Node(rect(L, T, WIDE, HIGH, lg("#2b3350", "#6f7c9c")), depth=.15, size=.3, o=0).to(a, 1.6, o=.62))
    guards = []
    for i in range(12):
        p = s.add(soldier(140 + i * 120, 716, i, s=.92, front=(34, -116)))
        lance = p.front.hand.add(spear(170)).kids[0]
        lance.at["r"] = -(p.front.now("r") + p.front.lower.now("r"))
        p.at["y"] = 740
        p.to(.1 + i * .08, .5, OUT, y=716)
        guards.append(p)
    s.add(Node(blossom(330, 800, 380, seed=5) + blossom(1290, 800, 400, seed=9, c="#fff3f0"), size=1), Node(scenes.pool(800, 800, 330, 84), size=1.1))
    mother = s.add(lady(560, 826, 3))
    kid = s.add(Person(1050, 832, "#c4382f", None, "none", None, s=.66, flip=-1))
    kid.walk(.4, 2.2, x=990)
    kid.front.hold(.5, 60, -190, .4).shake(1, 3, 14, .5)
    mother.front.hold(.8, 84, -150, .5).hold(a, 90, -110, .5)
    for i, p in enumerate(guards[7:]):
        p.turn(a + i * .06, 1)
        p.walk(a + .2 + i * .06, s.D - a - .2, x=p.at["x"] + 560, pace=.4)
    kid.walk(a + .3, 1.3, x=640, pace=.34)
    mother.lean(a + 1.2, 10, .4)
    s.add(petals(800, 260, 1500, 24), Node(None, 800, 460, o=0, dust=dict(n=60, box=[-900, -300, 900, 260], vx=-420, vy=70, sway=30, life=2, size=[4, 8], colors=["#f3b6c2", "#fff3f0", "#8fc07a"], shape="petal")).to(a + .3, .6, o=1))
    s.cam((0, -40, 40, 1.16), (a, 0, 40, 1.12), (s.D, 90, 50, 1.22))

    # Shiruyeh weeps, and is afraid
    s = f.shot(4, 0, 2)
    s.add(*sons_court)
    a = s.at(1)
    s.add(rug(), seat(760, 742, "#8a2433", s=1.16))
    son = s.add(shiruyeh(760, 700, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    men = [s.add(elder(520 - i * 140, 826 - i * 18, i)) for i in range(2)]
    men[0].talk((0, 1.6))
    men[0].front.hold(0, 84, -128, .4)
    son.front.hold(.4, 18, -118, .6)
    son.head.to(.5, .6, r=11)
    tears(son, .3, a + 2.5)
    son.hold.swing("r", 1.6, 1.6, 0, .4, a)
    for i, p in enumerate(men):
        p.front.hold(1.6, 22, -124, .5)
        p.head.to(1.5, .5, r=10)
        p.turn(a - .1 + i * .1, -1)
        p.walk(a + .2, 3, x=p.at["x"] - 640)
    lords = [s.add(p) for p in (Person(1700, 800, "#d9762b", "#1f6f78", "helmet", "#241914", s=1.08, flip=-1), zad(1560, 830, flip=-1), Person(1840, 832, "#5a2a52", "#8793a3", "helmet", "#4a3626", s=1.1, flip=-1))]
    for i, (p, x) in enumerate(zip(lords, (1150, 1010, 1300))):
        p.walk(a - .5, 1.9, x=x, pace=.5)
        p.lean(a + 1.8 + i * .2, 9, .5)
        p.front.hold(a + 1.7 + i * .2, 96, -146, .4).shake(a + 2.4 + i * .2, s.D, 12, .5)
        p.talk((a + 1.7 + i * .9, a + 3.2 + i * .9), (a + 5 + i * .3, s.D - .2))
    son.turn(a + 1, 1)
    son.head.to(a + 1.1, .4, r=-5)
    son.front.hold(a + 1.8, 52, -122, .4)
    son.back.hold(a + 1.8, 34, -112, .4)
    son.lean(a + 1.9, -8, .5)
    old = Node(None, kids=[seen("none", GREY, hair=GREY)])
    s.add(thought(1080, 262, old, t=a + 2.6, s=.85).to(s.D - 1.7, 1.2, o=0))
    son.head.to(s.D - 1.6, .7, r=13)
    s.cam((0, -110, 50, 1.3), (a, -20, 50, 1.24), (s.D, 130, 40, 1.24))

    # the stranger at the door
    s = f.shot(4, 2, 3.5)
    jail(s)
    s.wash("#2a1f4a", (0, .3), (s.D, .38))
    a = s.at(1)
    s.add(Node(None, 1325, 520, glow=[260, "#f0a04a66"]))
    man = s.add(fallen(620, 806, seated=True, front=(56, -70), back=(-50, -60)))
    boy = s.add(page(830, 826, flip=-1))
    foe = s.add(stranger(1480, 700, flip=-1, front=(30, -84), back=(-26, -96)))
    foe.front.hand.add(extra(scenes.sword(0, 0, 0, .52), 0, 0, r=170))
    foe.walk(0, 1.6, x=1325, pace=.6)
    man.head.to(1.2, .4, r=-4)
    man.lean(1.3, -6, .5).lean(a - .2, 4, .5)
    boy.turn(1.4, 1)
    boy.back.hold(1.5, 20, -130, .4)
    boy.turn(a - .3, -1)
    man.talk((a, s.D - .4))
    man.front.hold(a - .1, 88, -126, .5)
    boy.nod(a + 1.4, 12, .3)
    s.cam((0, 330, 20, 1.44), (1.8, 300, 20, 1.44), (a, 60, 60, 1.3), (s.D, 30, 70, 1.4))

    # water, a prayer, a new cloth
    s = f.shot(4, 3.5, 5)
    jail(s, 760)
    s.wash("#2a1f4a", (0, .38), (s.D, .5))
    a = s.at(1)
    b, c = a + 1.4, a + 3.1
    s.add(candle(1090, 740, 1.1), candle(430, 740, 1.1))
    man = s.add(fallen(640, 824))
    bowl = s.add(basin(1000, 700))
    boy = s.add(page(1100, 832, flip=-1, front=(60, -128), back=(44, -124)))
    boy.walk(0, 1.3, x=830)
    bowl.at.update(x=1044, y=726)
    bowl.to(0, 1.3, LINEAR, x=774)
    man.lean(1.2, 9, .4).lean(b - .3, 0, .3)
    man.front.hold(1.2, 98, -114, .4).hold(2, 22, -168, .4).hold(2.6, 98, -114, .4).hold(b - .4, 40, -110, .3)
    man.back.hold(1.2, 82, -108, .4).hold(2, 8, -164, .4).hold(2.6, 82, -108, .4).hold(b - .4, -30, -100, .3)
    s.add(Node(None, 752, 690, dust=dict(n=14, box=[-12, -30, 12, 0], vy=60, life=.5, size=[1.8, 3.4], colors=["#a9d2f2", "#ffffff"]), o=0).to(1.5, .2, o=1).to(b - .4, .3, o=0))
    white = s.add(Person(640, 816, "#fbf6ea", None, "none", GREY, hair=GREY, motif="#d9c08a", s=1.16, seated=True, front=(48, -120), back=(38, -116), o=0))
    man.hide(b, .4)
    white.show(b - .05, .4)
    boy.turn(b - .2, 1)
    boy.walk(b, 1.2, x=960)
    boy.head.to(b + .6, .5, r=14)
    bowl.to(b, 1.2, LINEAR, x=1016)
    s.add(Node(None, 640, 640, glow=[300, "#fff3b077"], o=0).to(b, .8, o=1).swing("s", .05, 2.4))
    white.head.to(b + .3, .5, r=11).to(c - .1, .4, r=0)
    veil = Node(G(cloth(cr([(-27, -196), (-16, -222), (3, -229), (22, -220), (31, -194), (42, -128), (34, -88), (0, -80), (-32, -88), (-44, -128)], True), "#fffdf6", "#d9c08a", 22), "translate(0 84)"), 0, -84, sy=.08, o=0, size=1.5)
    white.hold.add(veil.to(c - .1, .2, o=1).to(c, 1.1, sy=1))
    white.front.hold(c, 34, -210, 1).hold(c + 1.1, 40, -80, .6)
    white.back.hold(c, -30, -206, 1).hold(c + 1.1, -34, -76, .6)
    s.cam((0, 0, 60, 1.26), (b, -60, 70, 1.4), (s.D, -120, 70, 1.6))

    # the door is shut
    s = f.shot(4, 5)
    brick = rect(L, T, WIDE, HIGH, lg("#26233f", "#4a4566")) + "".join(P(f"M{L + (r % 2) * 34 + c * 68} {T + r * 34}h68v34", "none", "#5d5878", 1.1) for r in range(25) for c in range(32))
    s.add(Node(brick + P(archp(644, 716, 312, 470), "#7a3b22", GOLD, 5) + P(archp(664, 716, 272, 444), lg("#f0b85a", "#f6e2a4"), INK, 2), size=.7), Node(rect(L, 716, WIDE, 500, lg("#6a6480", "#3f3a58"), INK, 2), size=.4))
    light = s.add(Node(P("M664 716H936L1040 860H560Z", "#f6d98a", "none", 0), o=.5, size=.4))
    foe = s.add(stranger(850, 716, flip=-1, s=1.1, front=(70, -120)))
    foe.walk(0, .8, x=800, y=690, pace=.4)
    foe.head.to(.1, .5, r=9)
    for q in (-1, 1):
        door = P("M0 0V-300C0 -372 62 -410 136 -444V0Z", "#7a3b22", GOLD, 4) + "".join(C(q_, -60 - i * 78, 6, GOLD, INK, 1) for i in range(4) for q_ in (28, 100)) + C(120, -150, 8, GOLD, INK, 1.2)
        s.add(Node(door, 800 - 136 * q, 716, sx=q * .1, o=0, size=1).to(.6, .15, o=1).to(.7, 1, IN, sx=q))
    light.to(.8, .9, o=0)
    boy = s.add(page(470, 826, seated=True, front=(20, -118), back=(-34, -60)))
    boy.head.at["r"] = 14
    s.add(basin(610, 806))
    s.wash("#0b0a16", (0, .05), (1.2, .15), (s.D, .72))
    s.cam((0, 0, 60, 1.2), (s.D, 0, 100, 1.4))

    # the lament of Barbad
    s = f.shot(5, 0, 1.4)
    garden(s, "dusk", drift(190, 1, 400, 10))
    s.add(shield(934, 454).swing("r", 4, 2.6), Node(None, 934, 570, glow=[170, "#ffe9a055"]).swing("s", .08, 2.4))
    singer = s.add(lute_for(barbad(690, 826, seated=True, s=1.16)))
    singer.front.shake(.2, s.D, 11, .6)
    singer.head.talk((.5, s.D - .4))
    singer.hold.swing("r", 2, 2.4)
    tears(singer, .4, s.D)
    wife = s.add(shirin(1090, 822, "dark", flip=-1, seated=True, s=1.14, front=(18, -122), back=(-40, -66)))
    wife.head.to(.4, 1, r=12)
    tears(wife, .4, s.D)
    s.add(page(1290, 816, flip=-1, front=(20, -124)))
    s.add(petals(900, 300, 1300, 40))
    s.cam((0, 140, 20, 1.4), (s.D, 90, 50, 1.24))

    # the inn
    s = f.shot(5, 1.4)
    s.add(sky("gold"), sun(330, 300), far_hills([ROCK[1], ROCK[3], ROCK[0]], 440, .35, 19), meadow(670, *SAND, step=110))
    inn = tiles(520, 380, 560, 340, more.TE, more.OR, "#f3e2c2", 28) + merlons(520, 380, 560, more.BL) + rect(514, 400, 572, 36, "#1a3277", GOLD, 2) + vine(524, 418, 1076, 418, 12, GOLD, 60, "#e6c36a")
    inn += "".join(P(archp(x, 720, 96, 170), "#5a1f2b", GOLD, 4) for x in (550, 954)) + P(archp(690, 720, 220, 270), lg("#3a2140", "#8a5a3c"), GOLD, 6)
    s.add(Node(inn, size=1), trees(("cypress", 440, 740, 330), ("cypress", 1160, 740, 330)))
    train = [s.add(camel(x, 830, z, 1, c)) for x, z, c in ((880, .86, "#c4382f"), (240, .86, "#1f6f78"), (-90, .8, "#7a559c"))]
    folk = [s.add(p) for p in (elder(1110, 834, 1, s=1), Person(1210, 834, "#c4382f", None, "none", None, s=.66), lady(620, 834, 1), lute_for(barbad(480, 836)))]
    for p in train + folk:
        p.walk(0, s.D, x=p.at["x"] + 74 * s.D)
    host = s.add(Person(1310, 838, "#2f7a56", None, "turban", "#f7f3ea", s=.98, flip=-1, hatc="#d9762b"))
    host.front.hold(1, 70, -190, .5).shake(1.6, s.D, 14, .6)
    s.wash("#3a1420", (0, 0), (s.D - 2.6, 0), (s.D, .35))
    s.cam((0, 0, 40, 1.24), (s.D, 0, 0, 1.08))
    return f
