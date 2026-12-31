"""How Rostam was born."""
from cast import *
from sets import *
from stage import Film


def rudabeh(x, y, **k):
    return lady(x, y, 0, **k)


def bed(x, y, w=460, c="#1f6f78"):
    o = P(cr([(-w / 2, -40), (-w / 2 + 10, -64), (0, -70), (w / 2 - 10, -64), (w / 2, -40), (w / 2, 0), (-w / 2, 0)], True), "#fbf0dc", INK, 1.8) + rect(-w / 2 - 10, -26, w + 20, 34, "#8a5a3c", INK, 1.8) + vine(-w / 2, -9, w / 2, -9, 9, GOLD, 60) + P(f"M{-w / 2} 8V34M{w / 2} 8V34", "none", INK, 12)
    return Node(o, x, y, size=1.2)


def quilt(x, y, w=250, h=64, c="#c4382f"):
    return Node(cloth(cr([(-w / 2, 0), (-w / 2 + 16, -h * .8), (0, -h), (w / 2 - 20, -h * .6), (w / 2, 0)], True), c, GOLD, 20), x, y, size=1.3)


def feather_(s=1):
    return Node(feather([(0, 0), (16, -50), (6, -104), (30, -150)], [3, 11, 12, 1], "#d9762b", "#1f6f78", 9), 0, 0, s=s, size=1.6)


def film():
    f = Film("rostam-born", "#1f3f6a")
    room = dict(a="#2b4fa0", b="#c98f28", bg="#f3e2c2")

    # she faints
    s = f.shot(0, 0, 3)
    s.add(*hall(560, **room))
    s.add(rug())
    a, b = s.at(1), s.at(2)
    man = s.add(young_zal(560, 820, s=1.12))
    wife = s.add(rudabeh(860, 826, s=1.1, flip=-1, front=(20, -112), back=(10, -100)))
    maids = [s.add(lady(x, 806, n, s=1, flip=-1)) for x, n in ((1120, 1), (1240, 4))]
    man.front.hold(1, 80, -130, .7)
    wife.hold.swing("r", 1.5, 2.4)
    wife.to(a, 1.1, IN, r=-76, x=940, y=850)
    wife.front.hold(a, 40, -190, .5)
    wife.head.shut(a + .3)
    man.walk(a + .2, .8, x=700, pace=.3)
    man.lean(a + 1.2, 20, .6)
    man.front.hold(a + 1.2, 86, -70, .6)
    for i, m in enumerate(maids):
        m.walk(a + .5 + i * .2, .8, x=m.at["x"] - 80, pace=.3)
        m.front.hold(a + .4 + i * .2, 40, -196, .4)
        m.back.hold(a + .4 + i * .2, -10, -196, .4)
    man.head.to(b, .6, r=14)
    s.cam((0, 0, 50, 1.2), (s.D, 40, 90, 1.45))

    # the feather
    s = f.shot(0, 3)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(s.at(1), 3, o=1), drift(170, 1, 300, 10))
    s.add(far_hills(more.NIGHT, 450, .35, 15), meadow(650, "#7fa58c", "#4f7d6c"))
    s.add(trees(("cypress", 130, 750, 340), ("cypress", 1480, 750, 300)))
    a, b = s.at(1), s.at(2)
    brazier = P("M-50 -50H50L34 -20H-34ZM-6 -20H6V0H26V8H-26V0H-6Z", GOLD, INK, 1.8)
    s.add(fire(760, 790, 90, 90, 6, 4, 26), Node(brazier, 760, 830, size=1.3), Node(None, 760, 760, glow=[260, "#f9a03c55"]).swing("s", .08, .7))
    man = s.add(young_zal(560, 836, s=1.14, front=(84, -140)))
    plume = feather_(.8)
    man.front.hand.add(plume.to(a + 1.1, .1, o=0))
    man.head.to(.3, .5, r=8)
    man.front.hold(a - .2, 116, -120, .9)
    s.add(Node(None, 760, 740, o=0, dust=dict(n=50, box=[-20, -10, 20, 10], vy=-150, sway=30, life=1.8, size=[4, 12], colors=["#f9d35c", "#f08a2c", "#7fb0cfaa"])).to(a + 1, .3, o=1).to(b + 2, 1, o=.3))
    bird = Simurgh(1900, -260, .5, -1)
    bird.fly(0, s.D)
    s.add(bird.to(b, s.D - b - .3, OUT, x=1130, y=370))
    man.head.to(b, .7, r=-12)
    man.front.hold(b + .4, 40, -200, .6)
    s.add(Node(None, 800, 800, o=0, dust=dict(n=40, box=[-600, -60, 700, 40], vx=-120, vy=-40, sway=26, life=1.6, size=[4, 14], colors=["#cfe2b466"])).to(b + .6, .6, o=1))
    s.cam((0, -120, 80, 1.4), (a, -80, 60, 1.35), (b, 0, 20, 1.12), (s.D, 0, 0, 1.06))

    # she speaks
    s = f.shot(1, 0, 4)
    s.add(sky("night"), twinkle(), drift(150, 1, 200, 8, c="#8fa3d6", c2="#2b4fa0"))
    s.add(far_hills(more.NIGHT, 450, .35, 15), meadow(650, "#7fa58c", "#4f7d6c"), trees(("cypress", 130, 750, 340)))
    a = s.at(2)
    bird = Simurgh(1090, 510, .74, -1)
    s.add(bird)
    bird.fold(.2, .9)
    bird.hold.swing("y", 6, 3.2)
    man = s.add(young_zal(420, 836, s=1.12, front=(20, -190)))
    man.head.to(0, .01, r=14).to(.8, .8, r=-10)
    man.front.hold(1, 40, -140, .7)
    cub = Node(None, kids=[Node(more.baby(0, 0), 0, 40, s=.9, size=1.4).swing("r", 5, 2)])
    s.add(thought(560, 260, cub, t=a, s=.95))
    man.front.hold(a + .8, 60, -210, .6)
    s.cam((0, 40, 40, 1.14), (s.D, 0, 30, 1.28))

    # what must be done
    s = f.shot(1, 4)
    s.add(*hall(560, **room))
    s.add(rug(), candle(430, 690, 1.1), candle(1170, 690, 1.1))
    s.add(bed(800, 790, 520))
    wife = rudabeh(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
    wife.head.shut(0)
    s.add(lying(wife, 960, 730, -90))
    s.add(quilt(870, 752, 300, 74))
    a = s.at(1)
    priest = s.add(Person(1160, 830, "#fbf0dc", "#2b4fa0", "turban", "#f7f3ea", s=1.1, flip=-1, hatc="#c98f28", front=(60, -130)))
    cup = extra(P("M-16 -22H16Q14 2 3 6V18H12V22H-12V18H-3V6Q-14 2 -16 -22Z", GOLD, INK, 1.4), 0, 0, 1.1)
    priest.front.hand.add(cup.to(a - .8, .3, o=0))
    priest.walk(.4, 1, x=1060, pace=.4)
    priest.lean(1.5, 12, .6)
    priest.front.hold(1.5, 104, -120, .7)
    maid = s.add(lady(420, 836, 1, s=1.04))
    maid.walk(.8, 1, x=520, pace=.4)
    maid.front.hold(2, 80, -120, .6)
    maid.head.to(2, .6, r=9)
    pl = feather_(1)
    priest.front.hand.add(pl.to(0, .01, o=0).to(a, .4, o=1))
    priest.front.hold(a, 110, -150, .5).shake(a + .6, s.D - .3, 14, 1.1)
    s.add(Node(None, 880, 690, o=0, dust=dict(n=40, box=[-160, -30, 160, 40], vy=-26, sway=14, life=1.8, size=[2, 5], colors=["#ffe9a0", "#ffffff"])).to(a + .6, .6, o=1))
    s.add(Node(None, 880, 700, glow=[300, "#ffe9a066"], o=0).to(a + .6, 1, o=1))
    s.cam((0, 0, 60, 1.2), (s.D, 30, 90, 1.5))

    # the boy
    s = f.shot(2, 0, 4)
    s.add(*hall(560, **room))
    s.add(rug(), bed(720, 790, 520))
    a, b = s.at(1), s.at(3)
    wife = s.add(rudabeh(640, 758, s=1.08, seated=True, front=(20, -100), back=(-20, -80)))
    wife.head.shut(0, a + .3)
    wife.head.at["r"] = 12
    wife.head.to(a, .8, r=0)
    s.add(quilt(690, 762, 330, 70))
    maid = s.add(lady(1240, 826, 3, s=1.06, flip=-1, front=(52, -120), back=(46, -110)))
    baby_ = Node(more.baby(0, 0), 1170, 700, s=.95, sx=-1, size=1.5)
    s.add(baby_)
    maid.walk(a, 1.4, x=960, pace=.45)
    baby_.to(a, 1.4, LINEAR, x=890)
    baby_.to(a + 1.5, .8, x=745, y=668, r=-6)
    baby_.swing("r", 5, 1.2, 0, a + 2.4, s.D)
    wife.front.hold(a + 1.2, 90, -84, .7)
    wife.head.to(a + 1.6, .6, r=10)
    wife.talk((s.at(2), b))
    man = s.add(young_zal(330, 826, s=1.12))
    man.front.hold(a + 1.6, 60, -220, .5).hold(b, 90, -160, .6)
    man.back.hold(a + 1.6, -40, -220, .5).hold(b, -30, -104, .6)
    s.add(petals(800, 240, 1300, 24))
    s.cam((0, 0, 60, 1.18), (s.D, -40, 90, 1.45))

    # he eats for five
    s = f.shot(2, 4, 5)
    s.add(*hall(560, a="#1f6f78", b="#c4382f"))
    s.add(rug())
    boy = Person(800, 836, "#d9762b", "#2f7a56", "none", None, s=.95, seated=True, front=(60, -70), back=(-50, -70), hair="#7a3a1c")
    plates = [(560, 0), (660, 1), (930, 2), (1040, 3), (740, 4), (870, 5)]
    s.add(boy)
    for x, i in plates:
        y = 846 + (i % 2) * 22
        art = [scenes.fruit(0, 0), P("M-46 0H46Q30 22 0 22Q-30 22 -46 0Z", "#1f6f78", INK, 1.5) + P(cr([(-34, 0), (-20, -26), (10, -32), (34, 0)], True), "#c47a35", INK, 1.4), scenes.ewer(0, 0, 1, "#fbf0dc")][i % 3]
        s.add(extra(art, x, y, 1.15).to(1 + i * .8, .25, s=.01))
    for k in range(6):
        t = .6 + k * .8
        if t + .7 < s.D:
            (boy.front if k % 2 else boy.back).hold(t, 90 if k % 2 else -80, -50, .3).hold(t + .32, 14, -148, .3)
    boy.head.talk((.8, s.D - .4))
    nurses = [s.add(lady(x, 810 + (i % 2) * 18, i, s=1, flip=1 if x < 800 else -1, front=(52, -120), back=(44, -110))) for i, x in enumerate((150, 270, 390, 1210, 1330, 1450))]
    for i, n in enumerate(nurses):
        n.front.hand.add(extra(scenes.ewer(0, 0, 1, "#fbf0dc"), 6, 20, .9))
        n.walk(.2 + i * .15, 1, x=n.at["x"] + (50 if i < 3 else -50), pace=.4)
    s.cam((0, 0, 60, 1.16), (s.D, 0, 90, 1.5))

    # Rostam on the elephant
    s = f.shot(2, 5)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 700, 12), far_hills(None, 420, .35, 25), meadow(650))
    s.add(trees(("blossom", 1480, 760, 400), ("cypress", 90, 750, 330)))
    big = s.add(elephant(-420, 836, 1.25))
    boy = Person(-20, -204, "#d9762b", "#2f7a56", "crown", None, seated=True, s=.68, front=(56, -110), back=(-40, -70), hair="#7a3a1c")
    mace = extra(P("M0 30V-90", "none", INK, 10) + P("M0 30V-90", "none", "#8a5a3c", 6) + C(0, -104, 24, "#8793a3", INK, 2), 0, 0, 1, r=12)
    boy.front.hand.add(mace)
    big.hold.add(seat(-20, -178, "#c98f28", s=.68), boy)
    big.walk(0, s.D * .5, x=520)
    man = s.add(young_zal(-120, 846, s=1.08))
    man.walk(0, s.D * .5, x=800)
    sam = s.add(Person(1700, 846, "#2b4fa0", "#8a2433", "helmet", "#8d8478", s=1.14, flip=-1, motif="#e6bf73"))
    sam.walk(.2, s.D * .45, x=1090)
    m = s.D * .52
    man.front.hold(m - .6, 100, -170, .6)
    boy.front.hold(m, 60, -190, .5)
    sam.head.to(m, .6, r=-12)
    sam.front.hold(m, 60, -222, .6).shake(m + .8, s.D, 10, .6)
    sam.back.hold(m, -50, -214, .6)
    s.cam((0, -60, 50, 1.12), (s.D, 0, 30, 1.24))

    # the white elephant
    s = f.shot(3, 0, 3)
    s.add(sky("night"), twinkle(), moonlight(300, 170))
    s.add(Node(more.house(-200, 700, 300, 250) + more.house(180, 690, 260, 200) + more.house(560, 690, 280, 230) + more.house(960, 690, 260, 200) + more.house(1330, 700, 330, 260), depth=.7, size=.9), Node(rect(L, 380, WIDE, 330, "#0d1a47"), o=.35, size=.3, depth=.7))
    s.add(meadow(670, "#8f8ab0", "#6a6590", step=120))
    a, b = s.at(1), s.at(2)
    folk = [s.add(noble(x, 806 + (i % 3) * 20, i, s=.98)) for i, x in enumerate((1000, 900, 780, 660))]
    big = s.add(elephant(-620, 846, 1.4, white=True, cl="#c4382f"))
    big.walk(a - .4, 2.6, x=520, pace=.55)
    for i, m in enumerate(folk):
        m.front.hold(a + i * .1, 50, -230, .3)
        m.back.hold(a + i * .1, -10, -230, .3)
        m.walk(a + .3 + i * .1, 2.4, x=m.at["x"] + 1100, pace=.26)
    boy = s.add(Person(1760, 850, "#d9762b", "#2f7a56", "none", None, s=1, flip=-1, hair="#7a3a1c"))
    club = extra(P("M0 40V-110", "none", INK, 12) + P("M0 40V-110", "none", "#8a5a3c", 8) + C(0, -130, 34, "#8793a3", INK, 2) + "".join(C(24 * math.cos(q), -130 + 24 * math.sin(q), 5, GOLD, INK, 1) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.25)), 0, 0, 1, r=165)
    boy.front.hand.add(club)
    boy.walk(b, 1.9, x=1010, pace=.36)
    boy.front.hold(b + .6, 36, -240, .6).hold(b + 2.5, 126, -170, .16, IN)
    s.add(flash(b + 2.66, .8))
    big.to(b + 2.7, .9, IN, r=-12, y=900).to(b + 3.6, .5, o=0) if s.D > b + 4.2 else big.to(b + 2.7, .7, IN, r=-14, y=905)
    s.add(dustcloud(600, 850, 700, "#c9c3e655", o=0).to(b + 2.8, .3, o=1))
    boy.front.hold(b + 3, 50, -110, .6)
    s.cam((0, 0, 50, 1.14), (a, -20, 40, 1.06), (b, 60, 40, 1.1), (s.D, 30, 50, 1.26))

    # the fortress
    s = f.shot(3, 3, 5)
    s.add(sky("gold"), sun(260, 180), drift(170, 1, 400, 10), drift(300, .8, 900, 12, -1))
    s.add(ridge([(-240, 640), (300, 620), (620, 470), (860, 330), (1200, 320), (1460, 480), (1860, 600)], .6, 620, 118, None, 7))
    s.add(Node(more.castle(860, 400, 340, 210, more.RD, more.TE), depth=.6, size=1.1))
    s.add(meadow(700, *SAND, step=96))
    old = s.add(young_zal(380, 836, s=1.1))
    hero = s.add(Person(600, 840, "#d9762b", "#2f7a56", "none", None, s=1.12, hair="#7a3a1c"))
    a = s.at(1)
    old.front.hold(.6, 104, -200, .7)
    old.talk((.6, a))
    hero.head.to(1, .6, r=-9)
    hero.back.hold(a, -44, -80, .5)
    hero.front.hold(a, 40, -226, .4).hold(a + 1.2, 30, -120, .6)
    s.cam((0, -140, 60, 1.25), (a, 60, -20, 1.2), (s.D, 100, -50, 1.34))

    # the salt merchant
    s = f.shot(3, 5, 7)
    s.add(sky("gold"), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 35))
    s.add(Node(more.castle(1060, 700, 420, 420, more.RD, more.TE, door=False), depth=.95, size=1))
    s.add(meadow(690, *SAND, step=96, depth=.95))
    gate = Node(P(archp(-80, 0, 160, 230), "#101f52", GOLD, 7), 1270, 704, depth=.95)
    doors = [Node(P(f"M0 0V-150Q{6 * q} -190 {74 * q} -224V0Z", "#7a3b22", INK, 2) + "".join(C(q * 40, -30 - k * 36, 4, GOLD, INK, .8) for k in range(4)), 1270 - 74 * q, 704, depth=.95) for q in (1, -1)]
    s.add(gate, *doors)
    a = s.at(1)
    for d in doors:
        d.to(a, 1.3, sx=.12)
    hero = s.add(Person(-60, 846, "#8a5a3c", "#d9b27a", "turban", None, s=1.12, hatc="#8d8478"))
    beasts = [s.add(camel(-360 - i * 330, 846, .95, 1, "#8a5a3c")) for i in range(2)]
    hero.walk(0, a, x=760)
    for i, c in enumerate(beasts):
        c.walk(0, a, x=430 - i * 330)
        c.walk(a + 1.4, s.D - a - 1.2, x=880 - i * 330)
    hero.walk(a + 1.4, s.D - a - 1.6, x=1230, y=800, s=1)
    man = s.add(soldier(1430, 806, 1, s=1, flip=-1, o=0))
    man.show(a + .6, .4)
    man.front.hold(a + 1, 90, -170, .5)
    s.cam((0, -100, 50, 1.14), (s.D, 150, 40, 1.3))

    # that night
    s = f.shot(3, 7)
    s.add(sky("night"), twinkle(), moonlight(1300, 170), far_hills(more.NIGHT, 430, .35, 35))
    s.add(Node(more.castle(180, 690, 1240, 330, more.RD, more.TE, door=False), depth=.8, size=.9), Node(rect(L, 200, WIDE, 520, "#0d1a47"), o=.3, size=.3, depth=.8))
    s.add(meadow(680, "#8f8ab0", "#6a6590", step=120))
    foes = [s.add(soldier(x, 810 + (i % 2) * 22, i, s=1.02, flip=-1)) for i, x in enumerate((900, 1020, 1160))]
    hero = s.add(Person(380, 836, "#2f7a56", None, s=1.18, kind="rostam", beard="#7a3a1c"))
    hero.front.hand.add(blade(160, 1.1))
    hero.front.hold(.1, 40, -240, .4)
    for i, m in enumerate(foes):
        t = .8 + i * .7
        hero.walk(t - .35, .4, x=700 + i * 130, pace=.25)
        hero.front.hold(t, 124, -140, .15, IN).hold(t + .2, 40, -236, .3)
        s.add(flash(t + .12, .35))
        m.to(t + .15, .5, IN, r=80, y=850, x=m.at["x"] + 140)
    s.add(extra(more.banner(0, 0, 250, "#2f7a56"), 1330, 420, 1, o=0).to(3, .5, o=1).swing("r", 2, 1.6))
    s.cam((0, -60, 50, 1.16), (s.D, 80, 20, 1.2))
    return f
