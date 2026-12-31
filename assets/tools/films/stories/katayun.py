"""Katayun and Goshtasp."""
from cast import *
from sets import *
from stage import Film
from esfandiar_labours import wolf
from kaveh import smith
from rostam_born import bed, quilt


def goshtasp(x, y, **k):
    return Person(x, y, "#8a5a3c", "#2f7a56", "none", None, **{"s": 1.18, "motif": "#e6bf73", "front": (34, -106), **k})


def rides(x, y, **k):
    return Horse(x, y, **{"s": .82, "col": "#8f8a96", "cloth": "#d9762b", "mane": "#4a4656", "robe": "#2f7a56", "trousers": "#8a5a3c", "hat": "none", "motif": "#e6bf73", **k})


def katayun(x, y, crowned=False, **k):
    """The veil stays; .crown is the crown over it."""
    p = Person(x, y, "#a8396b", "#f0c25a", "veil", female=True, **{"s": 1.12, "hatc": "#fbf0dc", "motif": "#fbf0dc", "step": 14, "front": (30, -108), "back": (-26, -104), **k})
    p.crown = Node(crown(2, -56, 1.1), o=1 if crowned else 0, size=1.8)
    p.head.add(p.crown)
    return p


def caesar(x, y, **k):
    return Person(x, y, "#7a559c", "#c98f28", "crown", "#8d8478", **{"s": 1.16, "front": (56, -80), "back": (-54, -70), **k})


def lohrasp(x, y, **k):
    return Person(x, y, "#2b4fa0", "#e6bf73", "crown", "#f7f3ea", **{"s": 1.16, "front": (56, -80), "back": (-54, -70), **k})


def zarir(x, y, **k):
    return Person(x, y, "#1f6f78", "#c4382f", "diadem", "#4a3626", **{"s": 1.16, "motif": "#f0d078", "front": (34, -106), **k})


def suitor(n, x, y, **k):
    robe, coat = (("#d9762b", "#1f6f78"), ("#2b4fa0", "#a8396b"))[n]
    return Person(x, y, robe, coat, "diadem", None, **{"s": 1.1, "motif": "#f0d078", "front": (34, -106), **k})


def farmer(x, y, **k):
    return Person(x, y, "#a8703f", None, "cap", "#f7f3ea", **{"s": 1.1, "hatc": "#d9c3b0", "motif": "#d9c08a", **k})


def bunch(s=1):
    """The flowers of the dream."""
    return Node("".join(flower(math.cos(a) * 18, math.sin(a) * 15 - 40, 12, c) for a, c in ((0, "#e58aa0"), (1.3, "#c4382f"), (2.5, "#f0c25a"), (3.8, "#e58aa0"), (5, "#fbf0dc"))) + flower(0, -40, 12, "#c4382f") + P("M-6 -24L-3 14M6 -24L3 14M0 -24V16", "none", "#2f6239", 4), s=s, size=1.6)


def teeth(s=1):
    """The long teeth of the wolf and the dragon."""
    return Node("".join(G(P(cr([(-9, -4), (9, -4), (7, 26), (-3, 54), (-7, 26)], True), "#fffaf0", INK, 1.8) + P("M-9 -4H9", "none", "#c98f28", 5), f"translate({X} {Y}) rotate({r})") for X, Y, r in ((-20, 4, 18), (0, 0, 0), (20, 4, -18))), 0, 4, s=s, size=1.8)


def green_rug():
    return rug(800, 640, 900, 200, "#14504f", "#5a2a52")


def film():
    f = Film("katayun", "#5a2a52")
    court = dict(a="#c4382f", b="#1f6f78")
    HAMMER = P("M0 20V-84", "none", INK, 9) + P("M0 20V-84", "none", "#a8743f", 6) + rect(-26, -108, 52, 30, "#6f7f97", INK, 1.8)

    # the father refuses
    s = f.shot(0, 0, 2)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"), rug(), seat(1060, 742, "#1f6f78", s=1.2))
    a = s.at(1)
    old = s.add(lohrasp(1060, 697, s=1.18, flip=-1, seated=True))
    boy = s.add(goshtasp(300, 836))
    boy.walk(0, 1.6, x=680, pace=.4)
    boy.lean(1.8, 14, .5).lean(3, 0, .4)
    boy.front.hold(a - .2, 100, -196, .6)
    boy.talk((a - .3, a + 1.6))
    old.talk((a + 1.8, a + 3.2))
    old.front.hold(a + 1.7, 100, -140, .4).shake(a + 2.1, s.D, 14, .5)
    old.head.to(a + 1.8, .3, r=8).to(a + 2.2, .3, r=-7).to(a + 2.6, .3, r=7).to(a + 3, .3, r=0)
    boy.front.hold(a + 2.4, 40, -100, .4)
    boy.turn(a + 3, -1)
    boy.walk(a + 3.2, 2, x=200, pace=.3)
    for i, x in enumerate((230, 1370)):
        s.add(noble(x, 800, i * 4 + 1, s=1.02, flip=1 if x < 800 else -1))
    s.cam((0, 0, 50, 1.16), (s.D, 40, 50, 1.24))

    # alone to Rum
    s = f.shot(0, 2, 4)
    s.add(sky("dusk"), drift(160, 1, 300, 12))
    s.add(Node(rect(L, 440, WIDE, 260, lg("#5d8fb8", "#8fb0cf"), "#eef5fb", 2) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(456, 590):.0f}q20 -9 40 0", "none", "#eef5fb", 2) for _ in range(60)), depth=.4, size=.6), Boat(520, 520, .36, depth=.45).to(0, 40, LINEAR, x=800))
    s.add(Node(more.castle(1230, 620, 440, 330, "#d5e2ef", "#c4382f", win=((1270, 500, 60, 90, ""), (1560, 500, 60, 90, ""))), depth=.75, size=.9), meadow(610, "#d5d6a0", "#a3a56c"))
    a = s.at(1)
    for i, (x, fl) in enumerate(((1120, -1), (1290, -1))):
        p = s.add((noble, lady)[i](x + 420, 770, i + 1, s=.98, flip=fl))
        p.walk(0, s.D, x=x - 420 - i * 60, pace=.5)
    rider = s.add(rides(-150, 850))
    rider.step(0, s.D, x=930, period=.95)
    rider.head.to(.5, .7, r=9)
    s.cam((0, -140, 50, 1.2), (s.D, 160, 40, 1.2))

    # no work for him
    s = f.shot(0, 4, 5)
    s.add(sky("day"), drift(170, 1, 300, 12), Node(more.castle(980, 640, 700, 330, "#d5e2ef", "#c4382f"), depth=.6, size=.8), meadow(640, *SAND, flowers=False), Node(more.house(60, 720, 330, 250) + more.house(440, 716, 300, 210), depth=.9, size=1))
    desk = P("M-96 -36V8M96 -36V8", "none", INK, 10) + rect(-110, -50, 220, 14, "#7a3b22", INK, 1.6) + G(more.book(0, 0, .8), "translate(0 -60)")
    clerk = s.add(Person(470, 786, "#2b4fa0", None, "turban", "#8d8478", s=1.06, seated=True, hatc="#1f6f78", front=(60, -80)))
    s.add(Node(desk, 530, 820, size=1.3))
    beast = s.add(camel(1330, 826, 1, -1, "#1f6f78"))
    beast.hold.swing("r", 1.4, 2.2)
    driver = s.add(Person(1080, 826, "#c98f28", None, "turban", "#4a3626", s=1.06, flip=-1, hatc="#c4382f"))
    boy = s.add(goshtasp(120, 836))
    boy.walk(0, .7, x=310, pace=.35)
    boy.front.hold(.6, 80, -140, .4)
    m = s.D * .5
    for p, t in ((clerk, 1.1), (driver, m + .9)):
        p.head.to(t, .25, r=8).to(t + .3, .25, r=-7).to(t + .6, .25, r=7).to(t + .9, .25, r=0)
        p.front.hold(t, 80, -140, .3).shake(t + .3, t + 1.3, 16, .4)
    boy.turn(0, 1)
    boy.front.hold(m - .6, 34, -106, .3)
    boy.walk(m - .6, 1.4, x=880, pace=.3)
    boy.front.hold(m + .7, 80, -140, .3).hold(s.D - .7, 34, -106, .4)
    boy.head.to(s.D - .8, .4, r=14)
    s.cam((0, -160, 50, 1.22), (m, -40, 50, 1.2), (s.D, 160, 50, 1.22))

    # the anvil breaks
    s = f.shot(0, 5)
    s.add(sky("gold"), far_hills([ROCK[4], ROCK[2]], 420, .35, 5), meadow(640, *SAND, step=92))
    s.add(Node(rect(120, 380, 620, 360, "#c99f6c", INK, 2) + rect(90, 360, 680, 34, "#8a5a3c", INK, 2) + P(archp(260, 740, 330, 300), "#3a2418", GOLD, 6), depth=.95, size=1), fire(330, 740, 120, 130, 7, 3, 24), Node(None, 330, 690, glow=[220, "#f9a03c55"]).swing("s", .08, .7))
    a = s.at(1)
    boss = s.add(smith(390, 832, s=1.1))
    boy = s.add(goshtasp(620, 836))
    left = P("M-44 -52H-4L4 -40L-6 -26L2 -12L-4 0H-34V-14H-18V-32H-44Z", "#5d6880", INK, 2)
    right = P("M-4 -52H52Q40 -36 18 -32V-14H34V0H-4L2 -12L-6 -26L4 -40Z", "#5d6880", INK, 2)
    halves = [s.add(Node(art, 740, 820, s=1.25, size=1.4)) for art in (left, right)]
    tool = Node(HAMMER, r=100, s=1.15, size=1.3)
    boy.front.hand.add(tool.to(3.2, .3, o=0))
    boy.front.hold(.1, 40, -236, .7).hold(1.5, 104, -120, .14, IN).hold(3, 40, -108, .6)
    s.add(flash(1.62, .7))
    halves[0].to(1.62, .4, OUT, r=-58, x=716, y=822)
    halves[1].to(1.62, .5, OUT, r=64, x=800, y=816)
    s.add(Node(None, 740, 770, o=0, dust=dict(n=40, box=[-20, -10, 20, 10], vy=-120, sway=90, life=.7, size=[2, 6], colors=["#fff6c0", "#f9d35c", "#8793a3"])).to(1.6, .04, o=1).to(2, .4, o=0))
    boss.front.hold(1.8, 50, -230, .3).hold(2.8, 100, -170, .3).shake(3.1, a - .8, 14, .4)
    boss.back.hold(1.8, -56, -220, .3).hold(2.8, -34, -100, .4)
    boss.talk((2.8, a - .8))
    boy.head.to(3.4, .5, r=13)
    host = s.add(farmer(1640, 832, flip=-1))
    host.walk(a - 2.4, 1.8, x=1150, pace=.4)
    boy.walk(a - 1.7, 1.2, x=980, y=822, pace=.38)
    host.front.hold(a - .4, 84, -140, .5)
    host.talk((a - .4, s.D - .6))
    boy.head.to(a, .5, r=0)
    boy.front.hold(a + .4, 80, -124, .5)
    s.cam((0, -130, 60, 1.26), (a - 2, -60, 50, 1.2), (s.D, 160, 60, 1.3))

    # her dream
    s = f.shot(1, 0, 1)
    s.add(*hall(560, night=True, **court), green_rug(), candle(1150, 720, 1.1))
    s.add(bed(720, 790, 560), Node(P(cr([(-60, 26), (-64, -30), (-20, -46), (36, -36), (46, 26)], True), "#f0c25a", INK, 1.8), 510, 724, size=1.3))
    girl = katayun(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
    girl.head.shut(0, s.D - 1)
    s.add(lying(girl, 806, 722, -86), quilt(806, 752, 330, 74, "#2b4fa0"))
    man = goshtasp(-30, 92, s=.8, front=(74, -130))
    man.head.at["r"] = 9
    man.front.hand.add(bunch(.95))
    s.add(thought(880, 330, man, t=.7, s=1.12))
    man.front.hold(2.6, 98, -150, 1)
    s.add(petals(900, 260, 700, 16))
    s.cam((0, -60, 50, 1.2), (s.D, 20, 30, 1.22))

    # the great gathering
    s = f.shot(1, 1)
    s.add(*hall(560, **court), green_rug(), seat(800, 690, "#2b4fa0", s=1.02))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(caesar(800, 651, s=1, seated=True))
    princes = [s.add(suitor(0, 330, 806)), s.add(noble(460, 830, 3, s=1.08)), s.add(suitor(1, 590, 806))]
    poor = s.add(goshtasp(1330, 830, s=1.12, seated=True, flip=-1, front=(30, -60)))
    poor.head.at["r"] = 14
    girl = s.add(katayun(-60, 842, crowned=True, s=1.16))
    maid = s.add(lady(-190, 846, 1, s=1.04))
    girl.walk(.2, a - .2, x=690, pace=.5)
    maid.walk(.2, a - .4, x=130, pace=.5)
    for i, p in enumerate(princes):
        t = 1.3 + i * 1.4
        p.front.hold(t, 74, -140, .4).hold(b + i * .1, 34, -106, .5)
        p.lean(t, 14, .4).lean(t + 1, 0, .4)
        p.head.to(b + .6, .5, r=9)
    girl.turn(a, -1)
    girl.front.hold(a + .3, 80, -150, .4).shake(a + .7, a + 2, 13, .4).hold(a + 2.1, 30, -108, .5)
    girl.head.to(a + .5, .3, r=7).to(a + .9, .3, r=-7).to(a + 1.3, .3, r=7).to(a + 1.7, .3, r=0)
    girl.turn(b - .5, 1)
    girl.walk(b, 2, x=1175, pace=.4)
    poor.head.to(b + 1.6, .6, r=-6)
    s.add(Node(None, 1330, 700, glow=[260, "#fff0b02a"], o=0).to(b - .3, .8, o=1))
    flying = s.add(Node(crown(0, 0, 1.4), 1180, 556, o=0, size=1.9, kids=[Node(None, glow=[100, "#fff3b0aa"])]))
    girl.front.hold(b + 2, 40, -226, .5).hold(b + 2.7, 92, -170, .9).hold(c + .6, 70, -120, .6)
    girl.back.hold(b + 2, 24, -220, .5).hold(b + 2.7, 76, -164, .9).hold(c + .6, -20, -106, .6)
    girl.crown.to(b + 2.5, .1, o=0)
    flying.to(b + 2.45, .1, o=1).to(b + 2.7, .9, x=1327, y=608).to(b + 3.7, .1, o=0)
    poor.head.add(Node(crown(1, -54, 1.2), o=0, size=1.9).to(b + 3.65, .1, o=1))
    girl.talk((c, s.D - .4))
    girl.lean(b + 2.7, 8, .6)
    poor.front.hold(c, 60, -120, .6)
    s.add(petals(1100, 200, 900, 24, o=0).to(b + 3.6, .8, o=1))
    s.cam((0, -140, 50, 1.2), (a, -60, 50, 1.16), (b, 60, 50, 1.16), (s.D, 210, 70, 1.42))

    # sent away
    s = f.shot(2, 0, 2)
    s.add(*hall(560, **court), green_rug(), seat(1080, 742, "#2b4fa0", s=1.18))
    a = s.at(1)
    lord = s.add(caesar(1080, 698, flip=-1, seated=True))
    lord.talk((.3, a + 1.6))
    lord.front.hold(.3, 80, -190, .3).shake(.7, a - .3, 18, .35).hold(a, 104, -150, .3)
    lord.back.hold(.5, -70, -130, .4)
    lord.lean(.4, 8, .4)
    girl, man = s.add(katayun(760, 830)), s.add(goshtasp(610, 836))
    girl.front.hold(.8, 70, -130, .5).hold(a, 30, -108, .5)
    man.head.to(1, .5, r=9)
    for i, p in enumerate((man, girl)):
        p.turn(a + .5 + i * .1, -1)
        p.walk(a + .8 + i * .1, 3, x=80 + i * 130, pace=.42)
    guard = s.add(soldier(1330, 806, 0, s=1.02, flip=-1))
    guard.front.hand.add(spear(220))
    s.cam((0, 60, 50, 1.2), (s.D, -90, 50, 1.2))

    # in the village
    s = f.shot(2, 2)
    cottage = lambda x=60: Node(more.house(x, 742, 360, 240), depth=.9, size=1)
    s.add(sky("day"), sun(1250, 180), drift(160, 1, 300, 12), far_hills(None, 430, .35, 21), meadow(640), cottage(), trees(("blossom", 540, 730, 360), ("cypress", 1470, 740, 330)))
    girl = s.add(katayun(560, 832))
    dealer = s.add(noble(800, 836, 4, s=1.08, flip=-1))
    stone_ = lambda: Node(C(0, 0, 13, "#e2382f", GOLD, 3), 0, 4, size=2, kids=[Node(None, glow=[70, "#ff9a7aaa"])])
    girl.front.hand.add(stone_().to(1.2, .15, o=0))
    girl.front.hold(.1, 96, -124, .5).hold(1.9, 60, -112, .5)
    purse = Node(P(cr([(-16, 16), (-20, 0), (-8, -12), (8, -12), (20, 0), (16, 16)], True), "#c98f28", INK, 1.6), 0, 6, size=1.8)
    dealer.front.hold(.4, 100, -122, .5).hold(2, 34, -106, .5)
    dealer.front.hand.add(purse.to(1.2, .15, o=0))
    girl.front.hand.add(Node(purse.art, 0, 6, o=0, size=1.8).to(1.2, .15, o=1))
    dealer.turn(2.2, 1)
    dealer.walk(2.4, 2.4, x=1500, pace=.4)
    man = s.add(rides(1800, 850, flip=-1))
    man.back.hold(0, 70, -150, .01)
    deer = Node(more.goat(0, 0, 1, 1, "#c9a06f"), -100, -70, s=.95, r=8, size=1.3)
    man.hold.add(deer)
    man.step(2.2, s.D - 2.8, x=960, period=.9)
    man.front.hold(4, 90, -220, .5).shake(4.5, s.D, 14, .5)
    girl.front.hold(3.8, 60, -210, .5).shake(4.3, s.D, 12, .5)
    s.cam((0, -120, 50, 1.24), (s.D, 0, 50, 1.2))

    # great deeds
    s = f.shot(3, 0, 2)
    s.add(*hall(560, **court), green_rug(), seat(800, 730, "#2b4fa0", s=1.18))
    a, q = s.at(1), s.at(1, .55)
    lord = s.add(caesar(800, 686, seated=True))
    lads = [s.add(suitor(0, 430, 832)), s.add(suitor(1, 1170, 832, flip=-1))]
    brides = [s.add(lady(270, 806, 2, s=1.04)), s.add(lady(1330, 806, 3, s=1.04, flip=-1))]
    lord.talk((.3, a - .5), (a, s.D - 1.4))
    lord.front.hold(.4, 80, -150, .5).hold(a, 50, -80, .5).hold(q, 96, -180, .5)
    lord.back.hold(1.4, -80, -150, .5).hold(a, -90, -180, .5).hold(q, -54, -80, .5)
    for i, p in enumerate(lads):
        p.lean(1 + i, 13, .5).lean(2.2 + i, 0, .5)
        t = (a, q)[i] + 1.4
        p.lean(t, -8, .3)
        p.front.hold(t, 60, -190, .3)
        p.hold.swing("x", 2, .2, 0, t, s.D)
        brides[i].front.hold(t + .3, 20, -146, .4)
    beast = Dragon(150, 0, .5, 1, "#8a4a7a", "#f0c25a", w=52)
    beast.blow(q + 1.2, s.D - .5)
    s.add(thought(440, 280, wolf(-26, 84, .72), t=a + .2, s=.95), thought(1130, 280, beast, t=q, s=.95))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 20, 1.14))

    # a secret visit
    s = f.shot(3, 2, 3.22)
    s.add(sky("night"), twinkle(), moonlight(1200, 180), far_hills(more.NIGHT, 440, .35, 21), meadow(640, "#6f9a88", "#4a7468"), cottage(), candle(500, 836, .9))
    a = s.at(1)
    man = s.add(goshtasp(620, 836, s=1.2))
    lads = [s.add(suitor(i, 1300 + i * 140, 836 - i * 8, flip=-1)) for i in range(2)]
    for i, p in enumerate(lads):
        p.walk(0, 1.2, x=860 + i * 140, pace=.4)
        p.head.swing("r", 7, 1.1, i * .3, 1.2, 2.4)
        p.front.hold(1.3 + i * .2, 20, -144, .4)
        p.back.hold(1.3 + i * .2, 8, -138, .4)
        p.lean(1.5 + i * .2, 14, .5)
    lads[0].talk((1.4, a))
    man.front.hold(a - .3, 80, -140, .5)
    man.nod(a, 9, .35)
    s.wash("#0d1a47", (0, .1), (s.D, .1))
    s.cam((0, -40, 50, 1.2), (s.D, -40, 60, 1.34))

    # the wolf
    s = f.shot(3, 3.22, 3.62)
    s.add(sky("dusk"), far_hills([ROCK[1], ROCK[3]], 440, .35, 31), meadow(650, "#b9c98f", "#83985f"), trees(*[("cypress", x, 740 - (i % 3) * 14, 380 + (i % 3) * 50) for i, x in enumerate((60, 190, 1130, 1260, 1390, 1520))]))
    prey = s.add(wolf(1300, 830, 1.35, -1, "#6a6478"))
    man = s.add(rides(200, 850))
    man.front.hand.add(blade(165, 1.2))
    man.front.hold(0, 60, -250, .01).hold(1.2, 136, -140, .16, IN)
    man.gallop(0, 1.2, x=520)
    prey.to(0, 1.2, IN, x=1030)
    s.add(flash(1.32, .5, fade=.3))
    prey.to(1.35, .7, IN, r=14, y=880).to(1.9, .5, o=0)
    s.cam((0, 0, 40, 1.14), (s.D, 20, 50, 1.24))

    # the dragon, and the teeth
    s = f.shot(3, 3.62)
    s.add(sky("red"), ridge([(-240, 620), (200, 600), (560, 520), (900, 380), (1300, 260), (1860, 240)], .7, 560, 120, [ROCK[1], ROCK[0], ROCK[3]], 7), meadow(700, *SAND, step=92))
    a = s.at(1)
    beast = s.add(Dragon(1050, 560, 1.05, -1, "#8a4a7a", "#f0c25a"))
    beast.blow(.1, .9)
    man = s.add(goshtasp(560, 836, s=1.2))
    man.front.hand.add(blade(165, 1.2).to(a - .4, .2, o=0))
    man.front.hold(0, 40, -240, .01).hold(1, 122, -170, .16, IN)
    man.walk(.5, .5, x=730, pace=.25)
    s.add(flash(1.12, .8))
    beast.to(1.15, .7, IN, y=790)
    beast.head.to(1.15, .7, IN, r=30)
    trophy = teeth(1)
    trophy.at["o"] = 0
    man.front.hand.add(trophy.to(a - .3, .3, o=1))
    man.front.hold(a - .4, 100, -152, .5)
    man.head.to(a, .4, r=6)
    s.cam((0, 40, 40, 1.12), (1.4, 40, 50, 1.16), (s.D, -10, 40, 1.4))

    # the games
    s = f.shot(4, 0, 1)
    s.add(sky("day"), sun(1250, 170), drift(160, 1, 300, 12), Node(more.castle(560, 600, 480, 300, "#d5e2ef", "#c4382f"), depth=.5, size=.8), meadow(600, "#bfe0a8", "#8fbf80"))
    for i in range(9):
        p = s.add((noble, lady)[i % 2](90 + i * 180, 680 + (i % 2) * 10, i, s=.7, depth=.9, flip=1 if i < 5 else -1))
        p.front.hold(2.6 + i * .06, 50, -230, .4).shake(3.1, s.D, 14, .5)
    stick = lambda: Node(P("M0 0V-170M0 -170Q14 -190 34 -178", "none", INK, 8) + P("M0 0V-170M0 -170Q14 -190 34 -178", "none", "#d9a93a", 5), r=180, size=1.2)
    for i in range(3):
        k = s.add(knight(250 - i * 190, 770 + (i % 2) * 40, i, s=.62, hat="turban"))
        k.front.hand.add(stick())
        k.gallop(0, s.D, x=850 - i * 190)
    man = s.add(rides(260, 850))
    man.front.hand.add(stick())
    man.front.hold(0, 110, -140, .01).hold(.9, 10, -230, .3).hold(1.5, 128, -110, .15, IN).hold(2.3, 60, -240, .5)
    man.gallop(0, s.D, x=1180)
    ball = s.add(Node(C(0, 0, 15, "#fbf6ea", INK, 2) + P("M-13 -6Q0 4 13 -6", "none", "#c4382f", 3), 700, 836, size=1.4))
    ball.to(0, 1.6, LINEAR, x=760).to(1.62, 1.6, OUT, x=1700, y=520)
    s.cam((0, -120, 50, 1.16), (s.D, 130, 40, 1.16))

    # the teeth tell the truth
    s = f.shot(4, 1)
    s.add(sky("gold"), drift(170, 1, 300, 12), far_hills([ROCK[4], ROCK[2]], 430, .35, 41), meadow(640, "#cfe0a0", "#9dbb74"), Node(cloth("M930 330Q1130 270 1340 330L1330 400Q1130 350 940 400Z", "#c4382f") + P("M950 390V760M1320 390V760", "none", INK, 11) + P("M950 390V760M1320 390V760", "none", GOLD, 7), size=1))
    s.add(seat(1130, 750, "#2b4fa0", s=1.1))
    a = s.at(1)
    lord = s.add(caesar(1130, 708, s=1.1, flip=-1, seated=True))
    lads = [s.add(suitor(i, 260 + i * 130, 800 + i * 10, s=1.04)) for i in range(2)]
    man = s.add(goshtasp(760, 836, s=1.2))
    show = teeth(1.05)
    man.front.hand.add(show.to(a + 1, .3, o=0))
    man.front.hold(.1, 92, -156, .5).hold(a + 1, 34, -106, .6)
    man.talk((.3, 2))
    lord.front.hold(1.2, 60, -170, .4)
    lord.back.hold(1.2, -66, -160, .4)
    lord.head.to(1.2, .4, r=-7)
    for i, p in enumerate(lads):
        p.head.to(1.6 + i * .2, .5, r=15)
        p.front.hold(1.8 + i * .2, 18, -150, .5)
    girl = s.add(katayun(-80, 846))
    girl.walk(a - 1.6, 1.9, x=825, pace=.3)
    up = s.add(caesar(1050, 832, s=1.14, flip=-1, front=(30, -110), back=(-30, -104), o=0))
    lord.hide(a - .1, .3)
    up.show(a - .15, .3)
    man.turn(a + 1, 1)
    man.walk(a - 1.2, 1, x=600, pace=.35)
    up.lean(a + .7, 14, .6).lean(a + 3, 0, .6)
    up.front.hold(a + .7, 80, -110, .5)
    up.talk((a + .7, a + 3))
    girl.front.hold(a + 1.4, 74, -112, .6)
    girl.nod(a + 2.6, 9, .4)
    badge = Node(helmet(1, -50, 1.12), o=0, size=1.6)
    man.head.add(badge.to(a + 4, .4, o=1))
    s.add(petals(800, 200, 1500, 24, o=0).to(a + 3, .8, o=1))
    s.cam((0, 60, 50, 1.16), (a, 80, 50, 1.18), (s.D, 20, 60, 1.34))

    # Lohrasp understands
    s = f.shot(5, 0, 2)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"), rug(), seat(820, 742, "#1f6f78", s=1.2))
    a = s.at(1)
    old = s.add(lohrasp(820, 697, s=1.18, flip=-1, seated=True))
    envoy = s.add(noble(120, 836, 3, s=1.08))
    envoy.walk(0, 1.2, x=530, pace=.38)
    letter = lambda: Node(more.scroll(0, 0), 0, 6, s=.66, size=1.2)
    envoy.front.hand.add(letter().to(2, .15, o=0))
    envoy.front.hold(0, 70, -120, .01).hold(1.3, 100, -130, .4).hold(2.4, 34, -108, .5)
    envoy.lean(1.3, 12, .4).lean(2.6, 0, .5)
    hers = letter()
    hers.at["o"] = 0
    old.front.hand.add(hers.to(1.95, .15, o=1))
    old.front.hold(1.3, 100, -110, .5).hold(2.2, 66, -120, .6)
    old.head.to(2.4, .4, r=8).to(a, .5, r=-6)
    old.back.hold(a, -20, -150, .5)
    old.talk((a + .4, s.D - .4))
    s.add(thought(560, 280, portrait("none", None, s=1.15), t=a, s=.95))
    son = s.add(zarir(1180, 832, flip=-1))
    son.front.hold(a + 1, 70, -130, .5)
    son.nod(a + 2, 9, .4)
    s.cam((0, 0, 50, 1.16), (s.D, 0, 40, 1.24))

    # the brothers
    s = f.shot(5, 2)
    s.add(sky("dawn"), sun(800, 200, 1.2), drift(170, 1, 900, 12), far_hills(None, 430, .35, 51), meadow(640))
    a = s.at(1)
    for i in range(4):
        k = s.add(knight(-60 + i * 110, 752 + (i % 2) * 14, i, s=.52))
        k.front.hand.add(spear(210))
        k.step(0, 2, x=120 + i * 110)
    s.add(flag(530, 760, 300, "#7a559c"))
    bro = s.add(zarir(120, 836, s=1.2))
    bro.walk(0, 2, x=600, pace=.4)
    gift = Node(crown(0, 6, 1.5), 0, -8, size=1.8, kids=[Node(None, glow=[100, "#fff3b0aa"])])
    bro.front.hand.add(gift.to(a - .8, .2, o=0))
    bro.front.hold(0, 74, -124, .01)
    girl = s.add(katayun(1500, 830, flip=-1))
    girl.walk(.2, 2, x=1080, pace=.42)
    man = s.add(goshtasp(1370, 836, s=1.2, flip=-1))
    man.walk(0, 2, x=880, pace=.4)
    bro.front.hold(a - 1.4, 98, -190, .5)
    man.lean(a - 1.4, 12, .4).lean(a - .4, 0, .4)
    man.head.add(Node(crown(1, -54, 1.22), o=0, size=1.9).to(a - .8, .2, o=1))
    bro.walk(a - .1, .6, x=718, pace=.3)
    man.walk(a - .1, .6, x=812, pace=.3)
    for p in (bro, man):
        p.front.hold(a + .1, 80, -146, .5)
        p.back.hold(a + .1, 60, -128, .5)
        p.lean(a + .2, 7, .5).lean(a + 2.4, 0, .5)
        p.front.hold(a + 2.4, 40, -110, .5)
        p.back.hold(a + 2.4, -30, -104, .5)
    man.walk(a + 2.6, .7, x=930, pace=.35)
    man.turn(a + 3.2, 1)
    girl.walk(a + 2.2, .6, x=1060, pace=.3)
    man.front.hold(a + 3.5, 66, -116, .5)
    girl.front.hold(a + 3.5, 60, -116, .5)
    bro.front.hold(a + 3.5, 70, -230, .5)
    s.add(petals(800, 200, 1500, 30))
    s.cam((0, 0, 50, 1.14), (a, 0, 50, 1.24), (s.D, 80, 60, 1.34))
    return f
