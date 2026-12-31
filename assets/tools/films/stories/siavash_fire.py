"""Siavash rides through fire."""
from cast import *
from sets import *
from stage import Film


def siavash(x, y, **k):
    k = {"front": (30, -108), "back": (-28, -102), **k}
    return Person(x, y, "#fbf0dc", "#2f7a56", "crown", None, motif="#c98f28", **k)


def sudabeh(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "diadem", female=True, motif="#fbf0dc", step=14, hair="#241914", **k)


def camel(x, y, s=1, seed=0):
    c = "#c99a5f"
    o = "".join(P(rib([(X, -70), (X + 4, -34), (X, 0)], [13, 8, 7]), c, INK, 1.4) for X in (-46, 44))
    body = P(cr([(-74, -76), (-66, -112), (-34, -128), (-6, -172), (24, -130), (58, -118), (72, -84), (40, -64), (-50, -60)], True), c, INK, 1.6)
    neck = P(rib([(60, -96), (98, -84), (112, -130), (108, -172)], [20, 15, 11, 11]), c, INK, 1.6) + P(cr([(94, -186), (118, -192), (150, -174), (146, -162), (116, -160), (98, -168)], True), c, INK, 1.5) + C(122, -178, 2.8, "#241914")
    wood = "".join(P(rib([(-62, -120 - k * 9), (0, -132 - k * 9), (62, -118 - k * 9)], [5, 5.5, 5]), ("#7a4a2a", "#a8743f", "#5a3620")[k % 3], INK, 1) for k in range(6)) + P("M-20 -96V-186M24 -96V-184", "none", "#c4382f", 4)
    legs = [Node(P(rib([(0, -4), (4, 34), (0, 72)], [13, 8, 7]), c, INK, 1.4), X, -72, size=1.1).swing("r", 14, 1.3, ph) for X, ph in ((-40, 0), (50, .5), (-54, .5), (36, 0))]
    return Node(None, x, y, s=s, kids=[*legs, Node(neck + body + wood, size=1.1).swing("y", 2.5, .65, seed * .3)])


def kavus(x, y, **k):
    return king(x, y, **{"s": 1.12, "front": (34, -108), "back": (-28, -102), **k})


def girl(x, y, n=0, **k):
    """One of the king's daughters."""
    robe, coat = (("#2b4fa0", "#f3a9c0"), ("#2f7a56", "#fbf0dc"), ("#d9762b", "#2b4fa0"), ("#7a559c", "#f0c25a"))[n % 4]
    return Person(x, y, robe, coat, "diadem", female=True, **{"s": 1, "motif": "#fbf0dc", "step": 14, "front": (28, -108), "back": (-24, -104), **k})


def folk(x, y, n=0, **k):
    """People of the villages and the bazaar, in plain clothes: men, and women for every odd n."""
    robe = ("#8a7a5a", "#9a6a58", "#6f7f86", "#a5805a", "#7c8a62", "#5f6f8a", "#b0956a", "#8d7488")[n % 8]
    k = {"motif": None, "sash": ("#6a5a48", "#4f6a66", "#7a4a3a")[n % 3], "front": (30, -108), "back": (-26, -104), **k}
    if n % 2:
        return Person(x, y, robe, None, "veil", female=True, hatc=("#7a559c", "#c98f28", "#2f7a56", "#a8396b")[n // 2 % 4], **{"step": 14, **k})
    return Person(x, y, robe, None, ("turban", "none", "cap", "turban")[n // 2 % 4], ("#241914", None, "#8d8478", "#5a3620")[n // 2 % 4], hatc="#7a5a40", **k)


def on_fire(x, y, w, h, n, seed, wide=40, light=None, **k):
    """A hill of flames with its light."""
    return [Node(None, x, y - h * .5, glow=[light or int(w * .95), "#f9803c66"], **k).swing("s", .05, .7, seed * .13 % 1), fire(x, y, w, h, n, seed, wide, **k)]


def pile(x, y, k):
    """A hill of wood."""
    r, o = random.Random(k), ""
    for i in range(90):
        u = r.random()
        w, h = 190 * (1 - u * .8), -u * 230
        X = r.uniform(-w, w)
        o += P(f"M{X - 50:.0f} {h + r.uniform(-12, 12):.0f}L{X + 50:.0f} {h + r.uniform(-12, 12):.0f}", "none", INK, 11) + P(f"M{X - 50:.0f} {h:.0f}L{X + 50:.0f} {h + r.uniform(-9, 9):.0f}", "none", r.choice(["#7a4a2a", "#a8743f", "#5a3620", "#8a5a3c"]), 8)
    return Node(o, x, y, size=1)


def weep(p, t, end):
    """Hands before the face, and the head shakes."""
    p.front.hold(t, 18, -166, .6)
    p.back.hold(t + .1, 4, -160, .6)
    p.head.to(t, .6, r=13)
    p.hold.swing("y", 2, .5, p.seed * .3 % 1, t, end)
    return p


def cheer(p, t, end, high=7):
    for arm, sx in ((p.front, 1), (p.back, -1)):
        arm.hold(t, 56 * sx, -226, .5).shake(t + .5, end, 10, .5)
    p.swing("y", -high, .45, p.seed * .2 % 1, t, end)
    return p


def letter(s=.5):
    return extra(more.scroll(0, 0), 4, 0, s, size=1.2)


def torch():
    return Node(P("M0 34V-40", "none", INK, 9) + P("M0 34V-40", "none", "#8a5a3c", 6), size=1.2, kids=[Node(flame([(0, 0), (5, -16), (-4, -32), (3, -52)], 13), 0, -36, wave=[5, .6, .7, .3, 1, 1], size=1.6), Node(None, 0, -56, glow=[70, "#f9a03c88"])])


def film():
    from houman import mace
    from puppets import looks
    from manuchehr import aim, later
    from rostam_born import bed
    from seven_heroes import running_deer
    from shirin import tears
    from siavash_birth import astrolabe
    f = Film("siavash-fire", "#7c1f2c")

    # what comes back in several shots is drawn once
    court, court_dark = hall(560, a="#1f6f9a", b="#c4382f"), hall(560, a="#1f6f9a", b="#c4382f", night=True)
    ROOMS = dict(a="#a8396b", b="#1f6f78", bg="#f6e7cc")
    rooms, rooms_dark = hall(560, **ROOMS), hall(560, night=True, **ROOMS)
    day, dusk, red, dawn, night = sky("day"), sky("dusk"), sky("red"), sky("dawn"), sky("night")
    hills, rosy, burning = far_hills(None, 390, .35, 4), far_hills([ROCK[2], ROCK[0], ROCK[1]], 400, .35, 14), far_hills([ROCK[1], ROCK[3], ROCK[0]], 420, .35, 14)
    lawn, plain = meadow(640), meadow(640, *ROSE, step=90)
    carpet, throne = rug(), lambda x, s=1.1: seat(x, 742, "#1f6f78", s=s)
    soft, golden = rug(800, 620, 980, 220, "#7a2a4a", "#14504f"), lambda x, s=1.06: seat(x, 730, "#c98f28", s=s)
    castle = Node(more.castle(1010, 700, 460, 380, win=((1060, 560, 110, 170, ""), (1310, 560, 110, 170, ""))), size=1, depth=.85)
    black = dict(s=.72, col="#1b1822", cloth="#c4382f", mane="#0f0c14", robe="#fbf0dc", trousers="#2f7a56", motif="#c98f28", front=(94, -116))
    white = dict(col="#1b1822", cloth="#fbf0dc", mane="#0f0c14", robe="#fbf8ef", trousers="#e8e2d2", hat="helmet", motif="#d9b45e", front=(80, -124))
    pure = lambda x, y, **k: Person(x, y, "#fbf8ef", "#efe7d2", "helmet", None, **{"s": 1.12, "motif": "#d9b45e", "front": (30, -108), "back": (-28, -102), **k})

    # far from the court, with Rostam
    s = f.shot(0, 0, 1.55)
    s.add(sky("gold"), sun(300, 180), drift(160, 1, 700, 12), far_hills([ROCK[4], ROCK[2]], 420, .35, 9), meadow(640, "#dcd59a", "#b3ab6c"))
    s.add(trees(("cypress", 90, 730, 320), ("blossom", 1430, 740, 340), ("cypress", 1290, 720, 230)))
    a = s.at(1)
    prey = s.add(running_deer(840, 780, .95))
    prey.to(0, a + .2, LINEAR, x=1000).to(a + .2, 3.4, LINEAR, x=2050)
    man = s.add(rakhsh(0, 800, True, s=.74))
    boy = s.add(Horse(190, 852, **{**black, "hat": "none"}))
    man.step(0, a, x=290)
    boy.step(0, a, x=500)
    man.head.talk((.8, a))
    man.front.hold(.6, 104, -170, .6).hold(a + .2, 110, -196, .4)
    arch_ = later(bow(0, 0, 0, 1), a - .1)
    boy.front.hand.add(arch_)
    boy.front.hold(a - .2, 124, -166, .5)
    aim(boy.front, arch_, a - .2, 0, .3)
    boy.back.hold(a, 36, -166, .5)
    boy.gallop(a + .3, 3.4, x=1200)
    man.step(a + .6, s.D, x=700)
    s.cam((0, -100, 40, 1.12), (a, -60, 40, 1.12), (s.D, 130, 60, 1.24))

    # the prince comes home
    s = f.shot(0, 1.55)
    s.add(day, sun(1310, 180), drift(160, 1, 260, 10), hills, lawn)
    s.add(trees(("cypress", -60, 720, 330), ("blossom", 170, 720, 320), ("cypress", 330, 710, 230)), castle)
    crowd = [s.add(noble(x, 800 + (i % 2) * 20, i, s=.92, flip=-1)) if i in (1, 3) else s.add(folk(x, 806, i + 1, s=.92, flip=-1)) for i, x in enumerate((930, 1040, 1150, 1260, 1380))]
    b = s.at(1)
    old = s.add(rakhsh(-220, 838, True, s=.68))
    prince = s.add(Horse(60, 860, **{**black, "s": .7, "hat": "crown"}))
    old.step(0, b + .8, x=320)
    prince.step(0, b + .8, x=600)
    prince.front.hold(b + .6, 96, -212, .7).shake(b + 1.2, s.D, 10, .7)
    for i, c in enumerate(crowd):
        c.front.hold(b + .1 + i * .15, 60, -210, .6).shake(b + .8, s.D, 9, .55 + i * .04)
        c.swing("y", -5, .5 + i * .03, i * .2, b, s.D)
    s.add(petals(900, 200, 1500, 30))
    s.cam((0, -60, 40, 1.12), (s.D, 60, 60, 1.2))

    # beside his father
    s = f.shot(1, 0, 1)
    s.add(*court)
    s.add(carpet, throne(900))
    s.add(noble(1330, 800, 1, flip=-1, s=1))
    s.add(kavus(900, 700, seated=True, flip=-1, front=(56, -70), back=(-54, -70))).talk((.2, 2))
    prince = s.add(siavash(1130, 806, s=1.1, flip=-1))
    prince.nod(1.2)
    queen = s.add(sudabeh(130, 806, s=1.12))
    queen.walk(0, 2.6, x=500, pace=.5)
    queen.front.hold(2.7, 12, -140, .5)
    queen.back.hold(2.9, 4, -128, .5)
    queen.head.to(3, .6, r=6)
    s.add(Node(None, 512, 660, glow=[120, "#e8395a88"], o=0).to(2.9, .5, o=1).swing("s", .16, .62))
    s.cam((0, 0, 40, 1.1), (2.6, -60, 50, 1.2), (s.D, -210, 90, 1.6))

    # the king sends him
    s = f.shot(1, 1)
    s.add(*court)
    s.add(carpet, throne(620))
    a = s.at(1)
    b, c = a + .8, a + 2.1
    lord_ = s.add(kavus(620, 700, seated=True, front=(56, -70), back=(-54, -70)))
    lord_.at["sx"] = -1
    queen = s.add(sudabeh(370, 806, s=1.1, front=(70, -130)))
    queen.talk((.3, a - .8))
    queen.front.shake(.6, a - 1, 8, .8).hold(a - .6, 30, -108, .5)
    lord_.nod(a - 1.6, 10, .35)
    lord_.to(a - .5, .3, sx=1)
    prince = s.add(siavash(1500, 806, flip=-1, s=1.12))
    prince.walk(a - 2, 2, x=960, pace=.45)
    prince.talk((a, c - .3))
    prince.front.hold(a, 84, -150, .5).hold(b, 60, -190, .5).hold(c - .2, 14, -140, .4)
    lord_.front.hold(b + .6, 92, -120, .5).hold(c - .4, 40, -190, .4)
    lord_.head.talk((c - .6, c + .5))
    prince.lean(c, 18, .4).lean(c + .7, 0, .4)
    queen.head.to(c, .4, r=-6)
    s.cam((0, -150, 60, 1.3), (a, 0, 50, 1.16), (s.D, 60, 60, 1.28))

    # behind the curtain
    s = f.shot(2, 0, 2)
    s.add(*rooms)
    s.add(soft, golden(1120), candle(1370, 690, .9))
    for i, (x, fl) in enumerate(((180, 1), (300, 1), (1420, -1))):
        w = s.add(lady(x, 776 + i * 8, i + 1, s=.96, flip=fl, motif=None))
        w.lean(.8 + i * .2, 12, .5).lean(2 + i * .2, 0, .5)
    queen = s.add(sudabeh(1060, 806, s=1.12, flip=-1))
    prince = s.add(siavash(60, 806, s=1.12))
    prince.walk(0, 2, x=640, pace=.42)
    queen.walk(.8, 1.4, x=774, pace=.42)
    for who, d in ((queen, 9), (prince, -8)):
        who.lean(2.4, d, .5)
    queen.front.hold(1.8, 92, -146, .5)
    queen.back.hold(1.9, 84, -122, .5)
    prince.back.hold(2.6, -56, -140, .5)
    prince.front.hold(2.6, 60, -84, .5)
    prince.head.to(2.8, .4, r=-9)
    queen.head.to(2.6, .5, r=12)
    for x, fl in ((L, 1), (L + WIDE, -1)):
        d = cr([(0, 0), (1060, 0), (1050, 300), (1062, 640), (1040, 940), (0, 940)], True)
        s.add(Node(cloth(d, "#c4382f", GOLD, 44, 2), x, -60, sx=fl, size=.6).to(0, 1.7, SOFT, sx=.13 * fl))
    s.cam((0, 0, 20, 1.06), (1.8, 0, 50, 1.2), (s.D, -90, 90, 1.6))

    # she threatens him
    s = f.shot(2, 2)
    s.add(*rooms_dark)
    s.add(soft, candle(330, 690, 1), candle(1290, 690, 1))
    a = s.at(1)
    queen, prince = s.add(sudabeh(660, 812, s=1.14, front=(70, -130))), s.add(siavash(900, 812, s=1.14, flip=-1))
    s.add(Node(wash="#5a0d1e", o=0).to(.8, 1.6, o=.24).to(a, .8, o=.05))
    queen.talk((.2, a - .4))
    queen.walk(.8, .7, x=720, pace=.4)
    queen.front.hold(1.2, 84, -196, .4).shake(1.6, a - .5, 13, .35)
    queen.head.to(1.2, .4, r=5)
    prince.head.to(1.6, .5, r=-6)
    prince.front.hold(a, 78, -182, .4).shake(a + .4, a + 2.6, 7, .5).hold(a + 3, 34, -108, .4)
    prince.talk((a, a + 3))
    prince.turn(a + 3.2, 1)
    prince.walk(a + 3.4, 2.6, x=1500, pace=.42)
    queen.front.hold(a + 3.2, 96, -128, .3).shake(a + 3.6, s.D, 8, .4)
    queen.lean(a + 3.3, 9, .5)
    s.cam((0, 0, 60, 1.3), (a, 0, 80, 1.46), (a + 2.8, 20, 70, 1.4), (s.D, 60, 50, 1.2))

    # the lie
    s = f.shot(3, 0, 2)
    s.add(*rooms_dark)
    s.add(soft, candle(330, 690, 1), candle(1290, 690, 1))
    queen = s.add(sudabeh(760, 800, s=1.16, front=(18, -168), back=(-10, -160)))
    a = s.at(1)
    queen.lean(.2, 4).walk(.8, 1.4, x=640)
    queen.turn(1.6, 1)
    torn = Node(P("M-18 -158L-8 -128L-16 -104L-2 -76L8 -108L2 -132L14 -156Z", "#f6d9bd", INK, 1.2) + P("M-18 -158L-8 -128L-16 -104M14 -156L2 -132L8 -108", "none", "#7d1f14", 1.8), 0, 0, o=0, size=1.3)
    queen.hold.add(torn)
    queen.front.hold(a, 6, -150, .25).hold(a + .4, 66, -130, .25, OUT)
    queen.back.hold(a, -4, -150, .25).hold(a + .4, -62, -128, .25, OUT)
    torn.show(a + .4, .15)
    queen.front.hold(a + 1, 70, -232, .3)
    queen.back.hold(a + 1, -66, -228, .3)
    queen.front.shake(a + 1.3, a + 3, 12, .35)
    queen.back.shake(a + 1.3, a + 3, 12, .35)
    queen.head.to(a + .9, .3, r=-10).to(a + 3.2, .3, r=4)
    queen.talk((a + .9, s.D))
    lord_ = s.add(kavus(1660, 806, flip=-1, s=1.14))
    lord_.walk(a + 1.8, 1.5, x=930, pace=.32)
    lord_.front.hold(a + 3.2, 80, -140, .4)
    queen.front.hold(a + 3.2, 60, -190, .4).hold(a + 4.2, 14, -142, .5)
    queen.back.hold(a + 3.2, -70, -150, .4).hold(a + 4.2, 4, -134, .5)
    for i, (x, fl) in enumerate(((-60, 1), (1780, -1))):
        w = s.add(lady(x, 790 + i * 10, i + 1, s=1, flip=fl, motif=None))
        w.walk(a + 1.4, 1.8, x=x + 360 * fl, pace=.4)
        w.front.hold(a + 2.4, 20, -160, .5)
    s.cam((0, -80, 60, 1.2), (a, -80, 60, 1.25), (a + .8, -80, 80, 1.45), (s.D, -20, 50, 1.16))

    # the king looks for the truth
    s = f.shot(3, 2, 4)
    s.add(*court_dark)
    s.add(carpet, throne(590), candle(420, 640, .9), candle(1190, 640, .9))
    a = s.at(1)
    stand = s.add(kavus(790, 806, front=(40, -120)))
    prince = s.add(siavash(1010, 806, s=1.12, flip=-1, front=(74, -122)))
    queen = s.add(sudabeh(360, 806, s=1.12, front=(20, -140), back=(-20, -110)))
    stand.front.hold(.3, 84, -126, .5)
    stand.lean(.7, 9, .6)
    stand.nod(1, 12, .5)
    stand.lean(a - .3, 0, .4)
    stand.turn(a, -1)
    stand.walk(a + .1, .9, x=580, pace=.4)
    stand.front.hold(a + .5, 92, -140, .5)
    stand.lean(a + 1.1, 8, .4)
    stand.head.to(a + 1.8, .3, r=-9)
    stand.front.hold(a + 1.9, 76, -190, .4)
    s.add(Node(None, 370, 660, o=0, dust=dict(n=34, box=[-60, -80, 60, 60], vx=26, vy=-30, sway=20, life=2.4, size=[3, 6], colors=["#f3a9c0", "#e58aa0", "#fbe4ea"], shape="petal")).to(a + .4, .6, o=1))
    queen.head.to(a + 1.8, .4, r=11)
    queen.lean(a + 1.9, -8, .4)
    s.cam((0, 90, 80, 1.5), (a, 50, 70, 1.4), (s.D, -180, 70, 1.42))

    # he loves her still
    s = f.shot(3, 4)
    s.add(*court_dark)
    s.add(carpet, throne(960), candle(1290, 680, 1))
    lord_ = s.add(kavus(960, 700, seated=True, flip=-1, front=(20, -146), back=(-54, -70)))
    lord_.head.at["r"] = 8
    lord_.front.hold(1.2, 52, -190, .4).hold(3.4, 40, -72, .9)
    lord_.head.to(1.1, .4, r=-4).to(3.4, .8, r=13)
    wall = Node(rect(-170, -170, 340, 280, "#5d6474", "#23262f", 3) + "".join(P(f"M-170 {y}H170", "none", "#3a3f4e", 2) for y in (-120, -70, -20, 30, 80)) + P(archp(40, -20, 100, 120), "#8fb3e6", INK, 5) + P("M66 -128V-20M90 -140V-20M114 -128V-20", "none", INK, 6), size=1.1)
    then = [wall, Person(-70, 112, "#8a2433", None, "none", "#8d8478", s=.72, motif=None, seated=True, hair="#8d8478", front=(56, -80), back=(-40, -60)), sudabeh(66, 112, s=.72, flip=-1, front=(76, -118), back=(60, -112))]
    then[2].front.hand.add(Node(P("M-20 -8H20Q14 12 0 12Q-14 12 -20 -8Z", GOLD, INK, 1.4), 4, 2, size=1.6))
    then[2].lean(1.6, 10, .8)
    s.add(thought(540, 340, *then, t=.7, s=1.15))
    s.cam((0, 60, 60, 1.24), (2, -40, 40, 1.24), (s.D, 0, 50, 1.36))

    # 4 the counsel
    s = f.shot(4, 0, 2)
    council = hall(560, a="#2b4fa0", b="#d9762b")
    mat = rug(800, 610, 1000, 230, "#14504f", "#7c1f2c")
    s.add(*council)
    s.add(mat, throne(930))
    lord_ = s.add(kavus(930, 700, seated=True, flip=-1, front=(12, -132), back=(-54, -70)))
    a, b = .5, 2.6
    priests = [s.add(Person(x, 790 + i * 16, "#fbf0dc", "#c9d3ee", "turban", bd, motif="#8fa3d6", hatc="#d9a93a", s=1.06, front=(34, -110), back=(-28, -104))) for i, (x, bd) in enumerate(((290, "#8d8478"), (420, "#f7f3ea")))]
    lord_.front.hold(.1, 80, -120, .4).hold(a, 12, -132, .6)
    priests[1].front.hold(a - .2, 88, -150, .6).hold(b, 50, -200, .7)
    priests[1].talk((a, s.D - .4))
    priests[0].nod(a + 1.2)
    lord_.head.to(b, .5, r=-6)
    fl = Node(None, 640, 560, o=0, kids=[fire(0, 40, 90, 170, 6, 3, 24), Node(None, 0, -20, glow=[190, "#f9a03c66"])])
    s.add(fl.to(a + 1, .8, o=1))
    small = pure(0, 0, s=.3)
    s.add(later(Node(None, 570, 604, kids=[small]), b).to(b + .2, 2.2, LINEAR, x=712))
    s.cam((0, 40, 50, 1.2), (a, -120, 60, 1.28), (s.D, -110, 60, 1.46))

    # who will go
    s = f.shot(4, 2)
    s.add(*council)
    s.add(mat, throne(800))
    a = s.at(1)
    lord_ = s.add(kavus(800, 700, seated=True, front=(56, -70), back=(-54, -70)))
    lord_.at["sx"] = -1
    queen = s.add(sudabeh(480, 806, s=1.12, front=(80, -170)))
    queen.front.shake(0, a - .3, 13, .3)
    queen.head.to(0, .3, r=8).to(.3, .3, r=-8).to(.6, .3, r=8).to(.9, .3, r=0)
    queen.turn(1.1, -1)
    queen.walk(1.3, 1.1, x=250, pace=.4)
    queen.front.hold(1.1, 30, -108, .4)
    lord_.to(a - .2, .3, sx=1)
    prince = s.add(siavash(1380, 812, s=1.14, flip=-1))
    prince.walk(a - 1.2, 1.4, x=1080, pace=.4)
    prince.front.hold(a + .2, 88, -170, .5).hold(a + 2.2, 56, -230, .5)
    prince.back.hold(a + 2.2, 10, -138, .5)
    prince.talk((a + .4, s.D - .5))
    prince.head.to(a + 2.2, .5, r=-8)
    s.add(thought(1290, 330, *on_fire(0, 100, 260, 250, 9, 21, 32, 200), t=a + 1.4, s=.8, light="#f9803c55"))
    s.cam((0, -120, 50, 1.24), (a, 110, 50, 1.2), (s.D, 200, 80, 1.46))

    # the hills of wood
    s = f.shot(5, 0, .55)
    s.add(day, sun(800, 160), drift(150, 1, 300, 9), drift(240, .8, 1000, 9, -1), hills, plain)
    for i, x in enumerate((420, 1180)):
        s.add(pile(x, 760, i + 2))
        s.nodes[-1].at["sy"] = .5
        s.nodes[-1].to(0, s.D, LINEAR, sy=1)
    log = P("M-60 0H60", "none", INK, 13) + P("M-60 0H60", "none", "#a8743f", 9) + P("M-52 -9H48", "none", INK, 12) + P("M-52 -9H48", "none", "#7a4a2a", 8)
    for i, (x, fl) in enumerate(((640, -1), (960, 1), (150, 1), (1440, -1))):
        w = s.add(Person(x, 780, ("#c98f28", "#2f7a56", "#7a559c", "#8a5a3c")[i], None, "cap", "#241914" if i % 2 else None, s=.8, flip=fl, motif=None, hatc="#5a3620", front=(62, -176), back=(46, -168)))
        w.front.hand.add(later(Node(log, 0, 0, size=1.2), 0, .01))
        w.walk(0, 2.2, x=x + 90 * fl, pace=.45)
        w.front.hold(2.4, 80, -200, .4)
        w.front.hand.kids[-1].to(2.7, .3, o=0)
    for i in range(6):
        s.add(camel(520 - i * 230, 846, .92, i).to(0, s.D, LINEAR, x=520 - i * 230 + 760))
    s.cam((0, -120, 60, 1.16), (s.D, 0, 20, 1.04))

    # smoke and flames
    s = f.shot(5, .55, 2)
    s.add(dusk, rosy, plain)
    a = s.at(1)
    b = a + 2.2
    lit = .8
    for i, x in enumerate((420, 1180)):
        s.add(pile(x, 760, i + 2))
        for n in on_fire(x, 770, 440, 470, 13, i + 5):
            s.add(n)
            n.at["o"] = 0
            n.to(b - .8 + i * .3, 1.4, o=1)
        s.add(sparks(x, 560, 380, 420, 34, o=0).to(b, 1, o=1))
        s.add(later(fire(x + (120 if i == 0 else -120), 772, 120, 110, 5, i + 31, 26), lit + .3 + i * .2, .6))
        m = s.add(Person((760, 840)[i], 800, ("#c4382f", "#2b4fa0")[i], None, "cap", None, s=.92, motif=None, hatc="#5a3620", flip=(-1, 1)[i], front=(60, -150)))
        m.front.hand.add(torch())
        m.front.hold(.2, 92, -84, .5)
        m.lean(.3, 10, .5)
        m.walk(a - .6, 2, x=(680, 920)[i], y=905, pace=.4)
        for k in range(3):
            s.add(Node(cloud(0, 0, 1, 1, "#5d5866", "#2b2630"), x + (k - 1) * 60, 640, s=.5, o=0, size=1.6).to(lit + .6 + k * .5, .6, o=.92).to(lit + .6 + k * .5, 3.4, OUT, x=x + (k - 1) * 260, y=150 + k * 50, s=2.1).to(b + .6, 2, o=.35))
    dark = Node(wash="#0d0b16", o=0).to(a - .3, 1.5, o=.55).to(b - .5, 1.2, o=.08)
    s.add(dark)
    crowd = []
    for i, x in enumerate((90, 220, 350, 480, 1130, 1260, 1390, 1510)):
        p = s.add(folk(x, 892 + i % 2 * 14, i, s=1.02, flip=1 if x < 800 else -1))
        weep(p, b + .5 + i * .12, s.D)
        crowd.append(p)
    s.cam((0, 0, 30, 1.18), (a, 0, 0, 1.06), (b, 0, 0, 1.05), (s.D, -60, 60, 1.2))

    # white clothes, a golden helmet
    s = f.shot(5, 2, 3)
    s.add(dusk, drift(150, 1, 700, 9), rosy, plain)
    s.add(*on_fire(180, 700, 420, 420, 12, 9, 40, 440))
    for i, x in enumerate((520, 660, 800, 940, 1080, 1220, 1360, 1500)):
        p = s.add(folk(x, 752, i, s=.84) if i % 4 else noble(x, 752, i, s=.84))
        p.turn(1.4 + (1500 - x) / 330, -1)
        (weep if i % 2 else lambda p, t, e: p.lean(t, 18, .6))(p, 1.2 + (1500 - x) / 330, s.D)
    prince = s.add(Horse(1760, 862, .88, -1, **white))
    prince.step(0, s.D, x=640, period=1.25)
    prince.rider.add(Node(None, 0, -60, dust=dict(n=16, box=[-60, -60, 60, 60], vy=24, vx=22, sway=10, life=2, size=[1.4, 3], colors=["#ffffff", "#f7f3ea"])))
    prince.head.to(3, .8, r=6)
    s.cam((0, 160, 30, 1.14), (3, 60, 70, 1.34), (s.D, -70, 80, 1.46))

    # do not be sad
    s = f.shot(5, 3)
    s.add(dusk, rosy, plain)
    s.add(*on_fire(1530, 700, 420, 420, 12, 9, 40, 470))
    a = s.at(1)
    for i, x in enumerate((90, 200, 310)):
        s.add(noble(x, 750, i, s=.86))
    lord_ = s.add(kavus(500, 806, s=1.1, front=(20, -150)))
    prince = s.add(Horse(1010, 850, .84, -1, **white))
    prince.step(0, 1, x=890)
    prince.hold.swing("r", .8, 2.2)
    prince.head.to(.2, .5, r=8)
    prince.head.talk((.1, s.D - .7))
    prince.front.hold(.4, 104, -112, .6).hold(a, 96, -190, .7)
    weep(lord_, 0, 3)
    lord_.head.to(a - .4, .6, r=-7)
    lord_.front.hold(a - .2, 74, -150, .8)
    lord_.back.hold(a - .2, -26, -104, .8)
    tears(lord_, .4, s.D)
    s.cam((0, -40, 50, 1.22), (s.D, -110, 40, 1.52))

    # into the fire
    s = f.shot(6, 0, 1)
    s.add(red, drift(150, 1, 300, 14, 1, c="#eab99a", c2="#a8462f"), burning)
    ember = meadow(660, "#eec7a4", "#cf9070", step=90)
    s.add(ember)
    s.add(*on_fire(1080, 760, 960, 640, 18, 11, 46, 640))
    prince = s.add(Horse(230, 850, .84, 1, **white))
    prince.front.hold(.1, 64, -210, .5).hold(1.5, 90, -120, .4)
    prince.back.hold(.1, 40, -200, .5).hold(1.5, 40, -120, .4)
    prince.head.to(.1, .5, r=-10).to(1.5, .4, r=4)
    prince.gallop(1.7, 2.6, x=1130, ease=IN)
    prince.hide(3.8, .4)
    s.add(fire(1080, 850, 960, 520, 16, 12, 44), sparks(1080, 640, 1100, 560, 70))
    for i, x in enumerate((-60, 60, 1480, 1590)):
        p = s.add(folk(x, 890, i + 1, s=1.02))
        if x > 800:
            p.at["sx"] = -1
        weep(p, 3.4 + i * .2, s.D)
    s.cam((0, -170, 50, 1.28), (1.7, -120, 50, 1.22), (4, 60, 30, 1.12), (s.D, 60, 40, 1.2))

    # and out again
    s = f.shot(6, 1, 2)
    s.add(dawn, sun(1250, 200), drift(150, 1, 500, 12))
    s.add(hills)
    fresh = meadow(650, "#f6dfc4", "#e4c39c", step=80)
    s.add(fresh)
    s.add(*on_fire(260, 770, 900, 600, 16, 15, 44, 520))
    prince = Horse(250, 850, .9, 1, o=0, **white)
    s.add(prince)
    s.add(fire(200, 860, 760, 460, 14, 16, 42), sparks(260, 640, 900, 520, 50))
    prince.show(.3, .4)
    prince.gallop(0, 2.8, x=1010, ease=OUT)
    prince.rear(2.9, -20, .5, .7)
    prince.front.hold(2.9, 92, -226, .5)
    for i, x in enumerate((1330, 1440, 1550)):
        cheer(s.add(folk(x, 800 + i * 10, i + 2, s=.98, flip=-1)), 2 + i * .1, s.D)
    s.cam((0, -160, 40, 1.16), (2.8, 90, 40, 1.14), (s.D, 110, 60, 1.36))

    # the people cheer
    s = f.shot(6, 2, 4)
    s.add(dawn, sun(300, 190), hills, fresh, castle)
    a = 1.2
    for i, x in enumerate((120, 260, 400, 540, 860, 1000, 1140, 1280, 1420)):
        p = s.add(folk(x, 760 + i % 2 * 8, i + 2, s=.86) if i % 4 else noble(x, 760, i, s=.86))
        if x > 700:
            p.at["sx"] = -1
        cheer(p, a - .4 + i * .08, s.D)
    prince = s.add(Horse(200, 862, .92, 1, **white))
    prince.step(0, a + .6, x=790, period=1.2)
    prince.front.hold(a + .5, 80, -236, .5)
    prince.head.to(.4, .8, r=10).to(a, .6, r=-4)
    s.add(Node(None, 800, 260, dust=dict(n=50, box=[-800, -200, 800, 100], vx=-30, vy=52, sway=30, life=9, size=[4, 7], colors=["#ffffff", "#fffdf6", "#fbeec8"], shape="petal")))
    s.cam((0, -200, 80, 1.5), (a, -60, 60, 1.32), (s.D, 20, 20, 1.1))

    # father and son
    s = f.shot(6, 4)
    s.add(dawn, sun(1250, 200), hills, fresh)
    s.add(Horse(1210, 846, .8, -1, "#1b1822", "#fbf0dc", "#0f0c14"))
    s.add(knight(300, 790, 1, s=.56), knight(150, 800, 2, s=.56))
    father, son = s.add(kavus(540, 830, s=1.14)), s.add(pure(960, 830, s=1.12, flip=-1))
    father.walk(0, .9, x=742, pace=.34)
    son.walk(0, .9, x=850, pace=.4)
    for p, d in ((son, 14), (father, 14)):
        p.front.hold(.5, 84, -128, .5)
        p.back.hold(.5, 70, -108, .5)
        p.head.to(1, .5, r=d)
        p.head.shut(1.2)
        p.hold.swing("y", 1.6, .55, 0, 1.6, s.D)
    tears(father, 1.2, s.D)
    s.cam((0, 0, 50, 1.24), (s.D, 0, 110, 1.8))

    # she shall die
    s = f.shot(7, 0, 1)
    s.add(*court)
    s.add(carpet, throne(960))
    a = 1.5
    club = Node(None, s=.72, r=0, kids=[mace()])
    lord_ = s.add(kavus(960, 700, seated=True, flip=-1, front=(80, -120), back=(-54, -70)))
    lord_.front.hand.add(club)
    aim(lord_.front, club, 0, 20, .1)
    lord_.front.hold(.4, 104, -140, .5)
    aim(lord_.front, club, .4, 14, .5)
    lord_.front.hold(a + .8, 60, -80, 1)
    aim(lord_.front, club, a + .8, 40, 1)
    lord_.talk((.3, 1.7))
    lord_.head.to(a + .8, .9, r=13)
    queen = s.add(sudabeh(560, 812, s=1.12, front=(18, -112), back=(6, -106)))
    queen.head.to(.4, .7, r=15)
    tears(queen, .4, s.D)
    guards = [s.add(soldier(x, 806 + i * 8, i, s=1.02)) for i, x in enumerate((420, 690))]
    guards[1].at["sx"] = -1
    guards[0].turn(a - .9, -1)
    queen.turn(a - .7, -1)
    for p in (*guards, queen):
        p.walk(a - .3, 3.4, x=p.at["x"] - 280, pace=.55)
    prince = s.add(siavash(1330, 812, s=1.12, flip=-1))
    prince.head.to(a + .8, .5, r=6)
    prince.front.hold(a + 1.6, 14, -142, .6)
    prince.walk(a + 2.6, 1.4, x=1200, pace=.45)
    s.cam((0, -60, 50, 1.16), (a - .3, -40, 50, 1.2), (a + 1.6, 200, 90, 1.5), (s.D, 190, 80, 1.44))

    # give her to me
    s = f.shot(7, 1, 3)
    s.add(*court)
    s.add(carpet, throne(960))
    for i, x in enumerate((230, 330, 430)):
        p = s.add(soldier(x, 780, i, s=.92) if i != 1 else sudabeh(x, 784, s=.96, front=(18, -140), back=(6, -132)))
        if i == 1:
            p.head.at["r"] = 14
            p.head.to(2.4, .5, r=-6)
    lord_ = s.add(kavus(960, 700, seated=True, flip=-1, front=(40, -72), back=(-54, -70)))
    lord_.head.at["r"] = 13
    lord_.head.to(.8, .6, r=2)
    prince = s.add(siavash(700, 820, s=1.14, seated=True, front=(80, -120), back=(20, -90)))
    prince.head.at["r"] = -7
    prince.talk((.1, s.D - .5))
    prince.front.hold(.6, 92, -140, .6)
    prince.back.hold(1, 12, -100, .6)
    lord_.front.hold(2.8, 84, -96, .7)
    lord_.nod(3.4, 9, .4)
    s.cam((0, 20, 60, 1.3), (s.D, 20, 90, 1.56))

    # she is forgiven
    s = f.shot(7, 3, 4)
    s.add(*rooms)
    s.add(soft)
    lord_ = s.add(kavus(960, 812, s=1.14, flip=-1))
    queen = s.add(sudabeh(420, 830, s=1.12, seated=True, front=(20, -120), back=(6, -112)))
    up = s.add(later(sudabeh(700, 812, s=1.12, front=(60, -120)), 1.5, .3))
    queen.to(.3, 1.2, x=700, y=812)
    queen.hide(1.55, .3)
    lord_.walk(0, 1.2, x=880, pace=.4)
    lord_.front.hold(.8, 84, -96, .5).hold(1.8, 82, -122, .5)
    up.front.hold(1.8, 78, -120, .5)
    up.head.to(2, .5, r=-5)
    lord_.head.to(2, .5, r=10)
    lord_.back.hold(2.6, 64, -140, .6)
    up.lean(2.9, 6, .6)
    lord_.talk((2.4, s.D - .5))
    s.add(petals(800, 180, 1300, 26))
    s.cam((0, 20, 60, 1.24), (s.D, 0, 80, 1.5))

    # and again she whispers
    s = f.shot(7, 4)
    s.add(*court_dark)
    s.add(carpet, throne(1040), candle(1330, 690, 1), candle(640, 660, .8))
    lord_ = s.add(kavus(1040, 700, seated=True, flip=-1, front=(20, -136), back=(-54, -70)))
    queen = s.add(sudabeh(1300, 800, s=1.12, flip=-1, front=(40, -186), back=(-24, -104)))
    queen.walk(0, 1, x=1156, pace=.45)
    queen.lean(1, 10, .5)
    queen.front.hold(.9, 50, -196, .5)
    queen.talk((1.3, s.D - 1.6))
    lord_.head.to(1.6, .6, r=-6).to(3, .8, r=11)
    prince = s.add(siavash(520, 836, s=1.16, flip=-1))
    prince.walk(.6, 4.6, x=230, pace=.62)
    prince.head.to(.8, .8, r=10)
    s.add(Node(wash="#120c20", o=0).to(1, 3.4, o=.42))
    s.add(Node(None, 560, 600, glow=[260, "#fff0b055"]).to(.6, 4.6, LINEAR, x=270))
    s.cam((0, 100, 50, 1.2), (2.4, 60, 50, 1.2), (s.D, -40, 30, 1.08))
    return f
