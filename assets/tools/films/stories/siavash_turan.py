"""Siavash in Turan."""
from cast import *
from sets import *
from stage import Film
from bizhan import afrasiab
from manuchehr import aim, later
from siavash_fire import folk, siavash


def farangis(x, y, **k):
    return Person(x, y, "#2b4fa0", "#f0c25a", "diadem", female=True, **{"motif": "#fbf0dc", "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def piran(x, y, **k):
    """Piran, old and kind."""
    return Person(x, y, "#1f6f78", "#fbf0dc", "helmet", "#f7f3ea", **{"s": 1.12, "motif": "#c98f28", "front": (30, -108), **k})


def garsivaz(x, y, **k):
    """The king's jealous brother."""
    return Person(x, y, "#7a559c", "#a9a03a", "turban", "#241914", **{"hatc": "#5a1f2b", "s": 1.12, "front": (30, -108), **k})


def behzad(x, y, rider=False, **k):
    """The black horse of Siavash."""
    k = {"s": .82, "col": "#1d1a24", "cloth": "#c4382f", "mane": "#0f0c14", **k}
    if rider:
        k = {"robe": "#fbf0dc", "trousers": "#2f7a56", "hat": "crown", "motif": "#c98f28", **k}
    return Horse(x, y, **k)


def city(x, y, s=1, **k):
    """Siavashgerd: three palaces with towers and domes."""
    o = more.castle(-330, 0, 220, 230, more.TE, more.OR, win=((-300, -90, 50, 80, ""), (-190, -90, 50, 80, ""))) + more.castle(120, 0, 220, 230, more.PU, more.YE, win=((150, -90, 50, 80, ""), (260, -90, 50, 80, "")))
    o += P(cr([(-100, -300), (-110, -350), (-60, -420), (0, -470), (60, -420), (110, -350), (100, -300)]) + "Z", "#2b9aa8", INK, 2) + P("M0 -466V-500", "none", GOLD, 6) + "".join(P(f"M{a} -302Q{a * 1.2} -380 0 -464", "none", GOLD, 2.4) for a in (-66, -30, 0, 30, 66))
    o += more.castle(-120, 0, 240, 300, more.BL, more.OR, win=((-96, -140, 60, 90, ""), (36, -140, 60, 90, "")))
    return Node(o, x, y, s=s, size=max(.9, s), **k)


def sapling(s=1):
    """The plant that grew for Siavash."""
    o = P(rib([(0, 0), (5, -50), (0, -110)], [7, 6, 2]), "#3f7a4a", INK, 1.3)
    for X, Y, d in ((2, -30, 1), (3, -50, -1), (3, -72, 1), (1, -90, -1)):
        o += P(f"M{X} {Y}q{d * 24} -26 {d * 46} -8q{-d * 14} 20 {-d * 46} 8Z", "#7fb04a", INK, 1.2)
    return Node(o + flower(0, -120, 19, "#c4382f", "#f0c25a", 6) + flower(-40, -66, 11, "#f3a9c0", "#f0c25a", 6) + flower(44, -88, 11, "#f3a9c0", "#f0c25a", 6), s=s, size=1.8)


def leopard(x, y, s=1, flip=1, **k):
    """A leopard that drinks."""
    c = "#e3ae55"
    o = P(rib([(-72, -66), (-104, -50), (-118, -84), (-140, -80)], [8, 7, 6, 3]), c, INK, 1.3)
    o += union([rib([(X, -50), (X + 3, -24), (X + 6, 0)], [15, 10, 8]) for X in (-62, -42, 22, 42)] + [cr([(-82, -66), (-66, -88), (-10, -84), (40, -86), (62, -66), (44, -40), (-20, -40), (-72, -42)], True), rib([(44, -70), (74, -48), (92, -30)], [30, 23, 18]), cr([(78, -44), (94, -50), (112, -30), (120, -12), (108, -6), (88, -18)], True)], c, 1.5)
    o += "".join(C(X, Y, 4.4, "none", "#5a3620", 2.6) for X, Y in ((-66, -72), (-48, -58), (-40, -76), (-22, -62), (-12, -76), (6, -58), (18, -74), (36, -60), (46, -74), (62, -56), (-60, -50)))
    o += P("M80 -44L76 -58L90 -50Z", c, INK, 1.1) + C(100, -30, 2.8, "#111") + P("M112 -8l6 2", "none", INK, 2)
    return extra(o, x, y, s, flip, **k)


def bound(p, t):
    """The hands of a prisoner, tied with a rope."""
    rope = "".join(P(f"M{a} {-100 + k * 5}Q20 {-92 + k * 5} 36 {-100 + k * 5}", "none", c, w) for k in range(3) for a in (6,) for c, w in ((INK, 6), ("#e6bf73", 3.6)))
    p.front.hold(t, 24, -92, .5)
    p.back.hold(t, 12, -88, .5)
    p.hold.add(Node(rope, size=1.6, o=0).to(t + .5, .3, o=1))
    return p


def coats_of_mail():
    """Five shirts of mail that hang one behind the other on a pole."""
    o = P("M-90 0V-250M90 0V-250M-104 -236H104", "none", INK, 13) + P("M-90 0V-250M90 0V-250M-104 -236H104", "none", "#7a4a2a", 9)
    shirt = [(-34, -70), (-22, -90), (0, -84), (22, -90), (34, -70), (66, -34), (50, -14), (32, -34), (34, 26), (0, 34), (-34, 26), (-32, -34), (-50, -14), (-66, -34)]
    for k in range(5):
        c = ("#5c6172", "#7a8294", "#66707f", "#8a93a3", "#9aa5b5")[k]
        o += G(cloth(cr(shirt, True), c, "#dfe7ee", 9, 1.6, "mail") + P("M-34 4Q0 14 34 4V16Q0 26 -34 16Z", GOLD, INK, 1.2), f"translate({28 - k * 14} {-128 + k * 5}) scale(1.05)")
    return o


def scaffold(x, y, s=1, **k):
    """A frame of poles for builders."""
    lines = "M-150 0V-300M-50 0V-300M50 0V-300M150 0V-300M-165 -110H165M-165 -215H165M-150 0L-50 -110M50 -110L150 -215"
    return Node(P(lines, "none", INK, 10) + P(lines, "none", "#a8743f", 6), x, y, s=s, size=1, **k)


def film():
    from rostam_born import bed, quilt
    from seven_heroes import deer, running_deer
    from shirin import tears
    from siavash_birth import astrolabe
    f = Film("siavash-turan", "#1f4f5a")
    note = lambda s=.5: extra(more.scroll(0, 0), 4, 0, s, size=1.2)

    # what comes back in several shots is drawn once
    TURAN = dict(a="#7a559c", b="#c98f28", bg="#f0e4d0")
    turan, turan_dark = hall(560, **TURAN), hall(560, night=True, **TURAN)
    home, home_dark = hall(560, a="#1f6f78", b="#d9762b"), hall(560, a="#1f6f78", b="#d9762b", night=True)
    day, dusk, night, storm_, gold = sky("day"), sky("dusk"), sky("night"), sky("storm"), sky("gold")
    green, rose, black = far_hills([ROCK[4], ROCK[2]], 430, .35, 5), far_hills([ROCK[1], ROCK[3]], 440, .35, 15), far_hills(more.NIGHT, 440, .35, 45)
    lawn, sand, gloom, moonlit = meadow(640), meadow(650, *SAND, step=92), meadow(650, "#b9bfa0", "#8a9278"), meadow(650, "#7fa58c", "#4f7d6c")
    carpet, blue = rug(800, 640, 1000, 210, "#1b3a3a", "#7c1f2c"), rug(800, 640, 900, 200, "#7c1f2c", "#1a3277")
    throne = lambda x: seat(x, 742, "#5a1f2b", s=1.16)
    golden = lambda x: seat(x, 742, "#c98f28", s=1.12)
    heavy = lambda x=300, y=170, n=1: drift(y, 1.2, x, 22, n, c="#dfe3ec", c2="#59657f")
    piran_rides = lambda x, y, **k: Horse(x, y, **{"s": .78, "col": "#d9ccba", "cloth": "#1f6f78", "mane": "#8d8478", "robe": "#fbf0dc", "trousers": "#1f6f78", "hat": "helmet", "beard": "#f7f3ea", "motif": "#c98f28", **k})
    king_rides = lambda x, y, **k: Horse(x, y, **{"s": .8, "col": "#6a3a2a", "cloth": "#1b3a3a", "mane": "#1b1118", "robe": "#7c1f2c", "trousers": "#1b3a3a", "hat": "crown", "beard": "#1b1118", **k})
    brother_rides = lambda x, y, **k: Horse(x, y, **{"s": .82, "col": "#5c6a80", "cloth": "#5a1f2b", "mane": "#2b3344", "robe": "#7a559c", "trousers": "#a9a03a", "hat": "turban", "beard": "#241914", **k})

    # the king asks for peace
    s = f.shot(0, 0, 2)
    s.add(day)
    s.add(green, meadow(650, "#d5d6a0", "#a3a56c"))
    a = s.at(1)
    b = a + 1.1
    army = [s.add(knight(-170 - i * 130, 800 + i % 2 * 20, i, s=.56)) for i in range(4)]
    lead = s.add(behzad(60, 850, True))
    for h in [*army, lead]:
        h.step(0, a, x=h.at["x"] + 740, period=.95)
        h.hide(a - .4, .5)
    lead.front.hold(.4, 100, -180, .5)
    s.add(later(extra(more.tent(0, 0, 1, "#3b2a4a", "#7c1f2c"), 1210, 800, 1.25), a - .5, .6))
    king_ = s.add(afrasiab(860, 832, seated=True, front=(20, -60), back=(-30, -56), o=0).show(a - .4, .6))
    king_.front.hold(b, 86, -120, .5)
    king_.head.talk((b, b + 2.4))
    post = s.add(noble(560, 830, 3, s=1.04, o=0).show(b - .9, .5))
    post.front.hold(b + .3, 74, -120, .5)
    post.lean(b + .8, 12, .4).lean(b + 1.5, 0, .4)
    post.turn(b + 1.8, -1)
    post.walk(b + 2, 3.6, x=-300, pace=.45)
    s.cam((0, -60, 40, 1.12), (a - .4, 0, 50, 1.14), (b, 40, 50, 1.3), (s.D, 0, 50, 1.2))

    # his word, and the father's letter
    robes = [("#5a1f2b", "none", "#241914", False, 1), ("#3b2a4a", "veil", None, True, .98), ("#d9762b", "none", None, False, .68), ("#1b3a3a", "cap", "#8d8478", False, 1), ("#a8396b", "veil", None, True, .96), ("#c98f28", "none", None, False, .74)]
    kin = lambda i, x, y, s=1, **k: Person(x, y, robes[i][0], None, robes[i][1], robes[i][2], female=robes[i][3], motif=None, hatc="#d9c3b0", s=robes[i][4] * s, **{"front": (24, -110), **k})
    s = f.shot(0, 2, 4)
    s.add(dusk, drift(170, 1, 300, 10), rose, sand)
    s.add(extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 340, 790, 1.2), flag(560, 770, 260, "#7a559c"))
    a, c = 1.2, s.at(1)
    hero = s.add(siavash(660, 830, s=1.14))
    host = [s.add(kin(i, 980 + i * 82, 806 + i % 2 * 26, flip=-1)) for i in range(6)]
    hero.front.hold(.1, 56, -232, .4).hold(a - .1, 40, -120, .5)
    hero.back.hold(.1, 12, -140, .5).hold(a, -28, -102, .5)
    post = s.add(noble(-20, 836, 2, s=1.06, front=(70, -140)))
    letter = post.front.hand.add(note())
    post.walk(a - .9, 1.4, x=470, pace=.4)
    hero.turn(a + .3, -1)
    letter.kids[-1].to(a + 1.2, .2, o=0)
    hero.front.hand.add(later(note(), a + 1.2))
    hero.front.hold(a + .7, 80, -130, .5).hold(a + 1.6, 60, -150, .5)
    hero.head.to(a + 1.7, .5, r=8)
    s.add(thought(640, 290, Node(G(looks(-190, "crown", "#8d8478"), "translate(0 255)"), -60, 0, s=1.1, size=1.2), Node(scenes.sword(0, 0, 0, 1), 80, 80, r=8, size=1.2), t=a + 1.1, s=.95, light="#c4483a77").to(c, .6, o=0))
    hero.front.hold(c, 40, -80, .4)
    hero.head.to(c, .3, r=-8).to(c + .4, .3, r=8).to(c + .8, .3, r=-7).to(c + 1.2, .3, r=0)
    hero.front.hand.kids[-1].to(c + .3, .3, o=0)
    hero.turn(c + 1.4, 1)
    for i, p in enumerate(host):
        p.front.hold(a + 1.4 + i * .1, 18, -142, .5)
        p.head.to(a + 1.6 + i * .1, .5, r=8)
    s.cam((0, 60, 50, 1.2), (a, 0, 50, 1.18), (c, -60, 60, 1.34), (s.D, -20, 60, 1.3))

    # over the river, into Turan
    s = f.shot(0, 4)
    s.add(dusk, sun(1290, 300, .9), rose, meadow(600, *SAND, step=92))
    for i in range(6):
        p = s.add(kin(i, 560 - i * 88, 676 + i % 2 * 12, .62, flip=1))
        p.walk(0, 3.4, x=p.at["x"] + 1200 if i < 0 else p.at["x"] - 420)
        p.at["sx"] = -1
    s.add(water(700, 250, "#7f9fc9", "#4f6f9f", depth=1))
    hero = s.add(behzad(330, 858, True, s=.86))
    hero.step(0, s.D, x=1010, period=1.3)
    hero.swing("y", 4, 1.3)
    hero.head.at["r"] = 9
    hero.head.to(1.6, .6, r=-5).to(3, .6, r=9)
    tears(hero, .4, s.D)
    front_ = P(cr([(L, 778), *[(L + i * 130, 772 + 9 * (-1) ** i) for i in range(1, 16)], (L + WIDE, 778), (L + WIDE, 1050), (L, 1050)], True), "#7b9cc8", "#dcebf7", 3, .8)
    s.add(Node(front_, size=.8).swing("x", 24, 3.1))
    for k in range(3):
        s.add(Node(P(f"M-90 0Q0 {16 + k * 6} 90 0", "none", "#eef5fb", 3), 330, 796 + k * 28, s=1 + k * .3, size=1).to(0, s.D, LINEAR, x=1010).swing("sx", .2, 1.3, k * .3))
    s.cam((0, -160, 40, 1.24), (s.D, 90, 70, 1.46))

    # white elephants and music
    s = f.shot(1, 0, 1)
    s.add(day, sun(1290, 170), drift(160, 1, 500, 12), green, lawn)
    s.add(Node(more.castle(1080, 690, 420, 330, "#7a559c", "#c98f28", win=((1130, 560, 80, 120, ""), (1370, 560, 80, 120, ""))), size=.95, depth=.85))
    s.add(*[flag(x, 730, 260, c, seed=i, depth=.9) for i, (x, c) in enumerate(((980, "#c4382f"), (1060, "#1f6f78"), (1540, "#c98f28")))])
    for i, (x, y, z) in enumerate(((1330, 790, .72), (1080, 806, .8))):
        e = s.add(elephant(x + 520, y, z, -1, ("#c4382f", "#1f6f78")[i], white=True))
        e.walk(0, 3.4, x=x)
    band = [s.add(noble(x + 480, 836 + i * 6, i + 1, s=1, flip=-1)) for i, x in enumerate((1220, 1360))]
    band[0].front.hand.add(extra(more.lute(0, 0, 40, .9), -14, 6, size=1.3))
    band[1].front.hand.add(extra(P("M-10 0L-6 -90H6L10 0Q0 10 -10 0Z", GOLD, INK, 1.5) + P("M-6 -90H6", "none", INK, 5), 0, 0, r=120, size=1.3))
    band[0].front.hold(0, 40, -112, .1).shake(0, s.D, 9, .3)
    band[1].front.hold(0, 60, -170, .1)
    old = s.add(piran(1340, 836, flip=-1))
    for p, x in ((band[0], 1220), (band[1], 1360), (old, 860)):
        p.walk(0, 3.2, x=x, pace=.5)
    hero = s.add(behzad(120, 850, True, s=.8))
    hero.step(0, 2.4, x=440)
    old.front.hold(3.2, 88, -170, .5)
    old.back.hold(3.3, 60, -140, .5)
    old.talk((3.4, s.D - .3))
    hero.front.hold(3.6, 94, -170, .5)
    s.add(petals(800, 180, 1500, 34))
    s.cam((0, 120, 40, 1.14), (s.D, -90, 50, 1.26))

    # the deer and the leopard
    s = f.shot(1, 1)
    s.add(day, sun(300, 170), drift(170, 1, 500, 12), green, lawn)
    gate = more.castle(1040, 700, 480, 400, "#7a559c", "#c98f28", win=((1090, 560, 90, 130, ""), (1380, 560, 90, 130, "")))
    s.add(Node(gate, size=1, depth=.9), rug(900, 760, 700, 110, "#1b3a3a", "#7c1f2c"))
    a = s.at(1)
    for i, x in enumerate((1240, 1370, 1490)):
        s.add(noble(x, 790 + i * 10, i + 2, s=.96, flip=-1)).lean(.8 + i * .2, 13, .6)
    king_, hero = s.add(afrasiab(1130, 830, flip=-1, front=(34, -108), back=(-28, -102))), s.add(siavash(330, 830, s=1.12))
    king_.walk(0, 1.7, x=802, pace=.36)
    hero.walk(0, 1.7, x=692, pace=.4)
    for p, d in ((hero, 12), (king_, 12)):
        p.front.hold(1.3, 84, -128, .5)
        p.back.hold(1.3, 70, -108, .5)
        p.head.to(1.9, .5, r=d).to(a - .5, .4, r=-3)
        p.front.hold(a - .5, 40, -120, .5)
        p.back.hold(a - .5, -28, -102, .5)
    king_.walk(a - .3, .6, x=860, pace=.4)
    king_.talk((a, s.D - .5))
    king_.front.hold(a + .2, 74, -200, .5)
    king_.back.hold(a + .2, -60, -130, .5)
    lake = Node(scenes.pool(0, 76, 170, 40), size=1.2)
    s.add(thought(560, 300, lake, leopard(-120, 96, .92), deer(140, 96, .9, -1), t=a - .2, s=1.1))
    hero.head.to(a + 1, .5, r=-9)
    s.cam((0, 0, 40, 1.14), (1.9, -40, 80, 1.42), (a - .3, -50, 60, 1.34), (s.D, -120, 20, 1.26))

    # hunting
    s = f.shot(2, 0, 1)
    s.add(day, drift(150, 1, 900, 16, -1), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 35), meadow(650, "#e6dca4", "#b9ad6c"))
    s.add(trees(("cypress", 300, 720, 250), ("cypress", 1250, 720, 280)))
    for i, x in enumerate((900, 1130, 760)):
        s.add(running_deer(x, (800, 780, 740)[i], (.95, .85, .7)[i])).to(0, 4.6, LINEAR, x=x + 1050)
    king_ = s.add(king_rides(-120, 800, s=.74))
    king_.gallop(0, 3.6, x=640)
    hero = s.add(behzad(-20, 856, True, s=.84))
    hero.gallop(0, 3.6, x=800)
    shot_ = bow(0, 0, 0, 1)
    hero.front.hand.add(shot_)
    hero.front.hold(0, 126, -170, .1)
    aim(hero.front, shot_, 0, 0, .1)
    hero.back.hold(0, 36, -170, .1).hold(2.1, 10, -190, .15)
    s.add(arrow(2.15, 640, 640, 1500, 640, .6, False))
    king_.head.talk((2.6, 4))
    king_.front.hold(2.5, 110, -190, .5)
    s.add(dustcloud(200, 850, 500, "#fff0c877", 26).to(0, 3.6, LINEAR, x=800))
    s.cam((0, -140, 40, 1.12), (s.D, 60, 50, 1.3))

    # the wedding
    s = f.shot(2, 1, 2)
    s.add(*turan)
    s.add(curtain(-60, 1, 640, "#1f6f78"), curtain(1660, -1, 640, "#1f6f78"), carpet)
    king_, old = s.add(afrasiab(1170, 800, flip=-1, front=(34, -108), back=(-28, -102))), s.add(piran(400, 806))
    hero, girl = s.add(siavash(560, 830, s=1.14)), s.add(farangis(1060, 830, flip=-1, s=1.12))
    hero.walk(0, 1.4, x=722, pace=.4)
    girl.walk(0, 1.4, x=880, pace=.4)
    for p in (hero, girl):
        p.front.hold(1.2, 74, -124, .5)
        p.head.to(1.8, .5, r=7)
    for p in (king_, old):
        p.front.hold(1.6, 56, -222, .5)
        p.back.hold(1.6, -56, -218, .5)
    for i, (x, fl) in enumerate(((250, 1), (1330, -1))):
        m = s.add(lady(x, 846, i + 2, s=1, flip=fl, front=(40, -112)))
        m.front.hand.add(extra(more.lute(0, 0, 40, .9), -14, 6, size=1.3))
        m.front.shake(0, s.D, 9, .3)
    s.add(petals(800, 180, 1400, 60))
    s.cam((0, 0, 40, 1.14), (s.D, 0, 80, 1.42))

    # Siavashgerd
    s = f.shot(2, 2)
    s.add(day, sun(320, 170), drift(170, 1, 900, 12), far_hills(None, 430, .3, 25), lawn)
    town = city(830, 700, 1.02, depth=.9)
    s.add(town)
    garden = trees(("cypress", 420, 740, 260), ("blossom", 300, 760, 300), ("cypress", 1240, 740, 260), ("blossom", 1370, 760, 300), depth=.92)
    basin = Node(scenes.pool(830, 770, 300, 90), size=1.1)
    s.add(garden, basin)
    hero, girl = s.add(siavash(360, 836, s=1.1)), s.add(farangis(230, 836, s=1.04))
    hero.walk(0, 2.6, x=600)
    girl.walk(0, 2.6, x=470)
    hero.front.hold(.6, 86, -190, .6)
    girl.front.hold(2.6, 60, -200, .6)
    for i, (x, c) in enumerate(((1130, "#c98f28"), (1300, "#8a5a3c"))):
        p = s.add(Person(x, 820, c, None, "cap", None, s=.84, flip=-1, motif=None, hatc="#5a3620"))
        p.lean(.8 + i * .3, 18, .6).lean(2.2 + i * .3, 0, .6)
        p.front.hold(.8 + i * .3, 70, -30, .6).hold(2.2 + i * .3, 40, -110, .6)
    s.add(petals(900, 240, 1300, 24))
    s.cam((0, 0, -20, 1.08), (s.D, -60, 50, 1.24))

    # envy
    s = f.shot(3, 0, 1)
    s.add(*home)
    s.add(blue, golden(1060))
    a = 3.7
    girl = s.add(farangis(1060, 700, s=1.12, seated=True, flip=-1, front=(56, -70), back=(-50, -70)))
    s.add(Node(None, 1060, 560, glow=[330, "#ffe9a077"]).swing("s", .05, 2))
    hero = s.add(siavash(1290, 812, s=1.12, flip=-1))
    hero.front.hold(1.2, 84, -150, .6).hold(3, 30, -108, .6)
    hero.talk((1, 2.8))
    guest = s.add(garsivaz(-60, 826))
    guest.walk(0, 2.6, x=560, pace=.45)
    for i in range(2):
        g = s.add(noble(-220 - i * 130, 806, i + 3, s=.96, motif=None, front=(66, -112), back=(54, -102)))
        g.front.hand.add(extra(more.box(0, 0, 80, 46, ("#7a3b22", "#1f6f78")[i]), 0, 6, size=1.2))
        g.walk(0, 2.8, x=330 - i * 140, pace=.45)
    guest.lean(2.7, 16, .4).lean(a - .5, 0, .4)
    guest.head.to(a, .5, r=-7).to(a + 2.2, .7, r=9)
    guest.front.hold(a + .8, 20, -140, .6)
    guest.back.hold(a + 1.2, 8, -126, .6)
    guest.hold.swing("x", 1.6, .2, 0, a + 1.4, s.D)
    worm = s.add(Snake(520, 690, .1, 1, 4))
    worm.at["o"] = 0
    worm.to(a + 1.4, .3, o=1).to(a + 1.4, 1.2, BACK, s=.95)
    s.add(Node(None, 560, 660, glow=[250, "#6fae3a88"], o=0).to(a + 1, 1.2, o=1).swing("s", .1, .7))
    girl.nod(2.8, 10)
    s.cam((0, -40, 40, 1.12), (a - .4, 60, 50, 1.2), (a + .8, -40, 60, 1.24), (s.D, -240, 80, 1.6))

    # five coats of mail
    s = f.shot(3, 1, 2)
    s.add(gold, drift(170, 1, 300, 12), green, lawn, Node(town.art, 1200, 676, s=.7, depth=.85, size=.9))
    guest = s.add(garsivaz(1390, 812, s=1, flip=-1, front=(30, -108)))
    s.add(noble(1500, 806, 4, s=.94, flip=-1), noble(230, 760, 1, s=.84), noble(340, 764, 3, s=.84))
    rack = s.add(Node(coats_of_mail(), 960, 846, size=1.3))
    hero = s.add(behzad(-120, 860, True, s=.86))
    pike = spear(300)
    pike.at["y"] = 60
    hero.front.hand.add(pike)
    hero.front.hold(0, 84, -120, .1)
    aim(hero.front, pike, 0, 88, .1)
    hero.gallop(0, 2.2, x=700, ease=IN)
    hero.step(2.2, .8, x=760, ease=OUT)
    hit = 2.12
    s.add(flash(hit, .4))
    rack.to(hit, .3, OUT, r=9).to(hit + .3, .6, r=3)
    for i in range(7):
        s.add(Node(C(0, 0, 6, "none", "#dfe7ee", 3), 980, 700, o=0, size=1.6).to(hit, .04, o=1).to(hit + .02, .9, OUT, x=1080 + i * 34, y=600 + (i * 67) % 230, r=200).to(hit + 1, .3, o=0))
    guest.front.hold(hit + .4, 18, -150, .4)
    guest.lean(hit + .3, -8, .3)
    for p in s.nodes[-14:]:
        if isinstance(p, Person) and p is not guest:
            cheer_ = p.front.hold(hit + .5, 56, -226, .4).shake(hit + 1, s.D, 10, .5)
    s.cam((0, -120, 50, 1.16), (hit, 40, 60, 1.24), (s.D, 90, 80, 1.44))

    # home, full of hate
    s = f.shot(3, 2)
    s.add(sky("red"), heavy(700), black, meadow(650, "#c9a98a", "#8d6a5a", step=92))
    s.add(Node(town.art, 220, 670, s=.5, depth=.8, size=.9))
    guest = s.add(brother_rides(420, 856))
    guest.gallop(0, s.D, x=1080)
    guest.head.to(.6, .6, r=11)
    guest.front.hold(.6, 96, -190, .5).shake(1.2, s.D, 11, .3)
    for i in range(2):
        s.add(knight(120 - i * 170, 800, i + 1, s=.6)).gallop(0, s.D, x=760 - i * 170)
    s.add(thought(800, 330, Snake(-30, 100, 1.1, 1, 1), Snake(50, 104, .9, -1, 2), t=.3, s=.9, light="#6fae3a88").to(.3, s.D - .3, LINEAR, x=1180))
    s.cam((0, -140, 50, 1.2), (s.D, 160, 60, 1.42))

    # a lie to one
    s = f.shot(4, 0, 1)
    s.add(*turan_dark)
    s.add(carpet, throne(980), candle(1230, 660, 1))
    king_ = s.add(afrasiab(980, 698, seated=True, flip=-1))
    guest = s.add(garsivaz(640, 826))
    guest.walk(0, .9, x=790, pace=.4)
    guest.lean(.9, 9, .4)
    guest.front.hold(.6, 60, -170, .4)
    guest.talk((.4, s.D - .4))
    s.add(thought(560, 300, portrait("crown", None, s=1.05, x=-70), Node(more.scroll(0, 0), 80, 30, size=1.2), t=.5, s=.85, light="#c4483a66"))
    king_.front.hold(1.2, 30, -140, .5)
    king_.head.to(1.4, .5, r=11)
    s.cam((0, 60, 50, 1.2), (s.D, 80, 60, 1.42))

    # a lie to the other
    s = f.shot(4, 1, 4)
    s.add(*home)
    s.add(blue)
    b, c = s.at(1), s.at(2)
    hero = s.add(siavash(1000, 830, s=1.14, flip=-1))
    guest = s.add(garsivaz(610, 838, seated=True, s=1.14, front=(20, -116), back=(6, -110)))
    tears(guest, .4, b + 1.4)
    guest.hold.swing("r", 2.4, .7, 0, .2, b)
    guest.head.to(.2, .4, r=13).to(b - .2, .4, r=-5)
    hero.walk(.6, .9, x=860, pace=.4)
    hero.front.hold(1.3, 84, -100, .5).hold(b + .8, 24, -132, .6)
    hero.lean(1.4, 7, .5).lean(b + .4, 0, .5)
    guest.talk((b, s.D - .4))
    guest.front.hold(b - .1, 80, -130, .4).hold(c, 92, -120, .3).shake(c + .3, s.D - .2, 14, .4)
    hero.head.to(b + .6, .6, r=11)
    s.add(thought(740, 290, portrait("crown", "#1b1118", s=1.1, x=-50), Node(scenes.sword(0, 0, 0, 1), 90, 80, r=12, size=1.2), t=b, s=.95, light="#c4483a77"))
    s.cam((0, -120, 80, 1.44), (b, -40, 50, 1.24), (s.D, 0, 60, 1.4))

    # the king calls his army
    s = f.shot(4, 4)
    s.add(*turan_dark)
    s.add(carpet, throne(960), candle(1230, 660, 1))
    king_ = s.add(afrasiab(960, 698, seated=True, flip=-1))
    guest = s.add(garsivaz(500, 830, back=(-30, -102)))
    guest.walk(0, 1, x=690, pace=.36)
    guest.front.hold(.6, 86, -170, .4).hold(1.6, 60, -120, .4)
    guest.talk((.2, 1.2))
    up = s.add(later(afrasiab(840, 818, flip=-1, front=(34, -108), back=(-30, -102)), 1.2, .25))
    king_.head.to(.5, .4, r=-5)
    king_.hide(1.25, .25)
    up.front.hold(1.4, 76, -224, .4).shake(1.8, s.D, 10, .4)
    up.talk((1.4, s.D - .3))
    guest.walk(1.3, .8, x=560, pace=.4)
    for i in range(5):
        pike = spear(230)
        m = s.add(soldier(1500 + i * 110, 836 + i % 2 * 16, i, s=1.02, flip=-1, front=(44, -130)))
        m.front.hand.add(pike)
        aim(m.front, pike, 0, 0, .1)
        m.walk(1 + i * .08, 1.8, x=1060 + i * 116, pace=.42)
    s.add(Node(wash="#5a0d1e", o=0).to(1.2, 1, o=.2))
    s.cam((0, -40, 60, 1.3), (1, -20, 60, 1.3), (s.D, 90, 40, 1.14))

    # the burning city
    s = f.shot(5, 0, 1)
    s.add(sky("red"), drift(170, 1.2, 700, 20, c="#5a3a4a", c2="#2b1420"), Node(rect(L, 560, WIDE, 260, "#5a2a34"), depth=.8, size=.5))
    s.add(Node(None, 560, 420, glow=[620, "#f9803c88"], depth=.85).swing("s", .05, .7), Node(town.art, 560, 660, s=.86, depth=.85, size=.9))
    burn = fire(560, 670, 900, 460, 16, 17, 42, depth=.85)
    s.add(burn, sparks(560, 560, 900, 480, 60, depth=.85))
    s.add(water(680, 290, "#a8564a", "#5a1a24", depth=.95))
    guest = s.add(garsivaz(1330, 800, s=1.5, flip=-1, front=(66, -178), back=(58, -160)))
    guest.lean(.4, 9, .6).lean(1.6, 0, .4).lean(2.2, 11, .6)
    s.add(Node(None, 1180, 520, dust=dict(n=60, box=[-120, -40, 60, 40], vx=-460, vy=10, sway=16, life=1.1, size=[1.6, 3], colors=["#fff3e0cc", "#f9d9a0aa"], shape="line")))
    burn.to(.6, 2.4, sy=1.45)
    for i, (x, y, d) in enumerate(((60, 110, 1), (1540, 120, -1), (40, 870, 1), (1560, 880, -1), (800, 910, 1))):
        s.add(Node(cloud(0, 0, 1, 1, "#f7f3ea", "#c98f8f"), x, y, s=2, sx=d, size=1.6, depth=1.05).swing("x", 14, 5, i * .2))
    s.cam((0, 60, 0, 1.1), (s.D, -40, 0, 1.22))

    # call him Kay Khosrow
    s = f.shot(5, 1, 6)
    s.add(*home_dark)
    s.add(blue, candle(330, 690, 1), candle(1270, 690, 1))
    a, b, c = s.at(1), s.at(2), s.at(3)
    girl, hero = s.add(farangis(620, 830, s=1.14)), s.add(siavash(880, 830, s=1.18, flip=-1))
    girl.talk((.1, b - .3))
    girl.front.hold(.1, 86, -130, .4).shake(.5, b - .4, 9, .35)
    girl.lean(.2, 6, .4).lean(b, 0, .5)
    hero.talk((b, s.D - .2))
    hero.front.hold(b, 12, -138, .5).hold(c, 84, -120, .6).hold(s.at(4), 74, -200, .5)
    hero.head.to(b, .5, r=9).to(c, .5, r=0)
    girl.back.hold(c + .2, 16, -96, .6)
    girl.front.hold(c + .2, 26, -90, .6)
    girl.head.to(c + .3, .6, r=10).to(s.at(4), .5, r=-6)
    small = Node(None, kids=[extra(more.baby(0, 0, 1), -8, 60).to(s.at(4) - .1, .5, o=0), later(Person(0, 100, "#f0c25a", "#2b4fa0", "crown", None, s=.8, front=(56, -200)), s.at(4) - .1, .5)])
    s.add(thought(750, 270, small, t=c, s=1))
    s.cam((0, 0, 50, 1.24), (b, 0, 60, 1.34), (s.D, 0, 40, 1.24))

    # wait for my son
    s = f.shot(5, 6)
    s.add(night, twinkle(36), moonlight(300, 170), black, moonlit)
    s.add(trees(("cypress", 120, 750, 340), ("blossom", 1480, 750, 320)))
    b = s.at(1)
    hero = s.add(siavash(620, 830, s=1.18))
    horse = s.add(behzad(1130, 850, flip=-1, s=.86))
    hero.walk(0, 1, x=764, pace=.4)
    horse.hold.to(.9, .6, r=-5).to(b - .5, .4, r=0)
    hero.front.hold(.9, 90, -170, .5)
    hero.back.hold(1.1, 78, -140, .5)
    hero.lean(1.2, 9, .5).lean(b - .4, 0, .5)
    hero.talk((1.8, b - .5))
    tears(hero, 2, b)
    girl = s.add(farangis(400, 826, front=(18, -142), back=(6, -130)))
    girl.head.to(.6, .6, r=9)
    horse.to(b, .3, sx=1)
    horse.rear(b + .2, -18, .35, .1)
    horse.gallop(b + 1, 2, x=2060, ease=IN)
    hero.front.hold(b, 70, -214, .5)
    hero.back.hold(b, -28, -102, .5)
    s.cam((0, 60, 60, 1.28), (b - .4, 90, 80, 1.5), (s.D, 80, 40, 1.14))

    # Afrasiab comes
    s = f.shot(6, 0, 2)
    s.add(storm_, heavy(), heavy(900, 250, -1), black, gloom)
    a = s.at(1)
    foes = [s.add(knight(1500 + i * 120, 770 + i % 3 * 26, i, s=.54, flip=-1)) for i in range(6)]
    for h in foes:
        pike = spear(210)
        h.front.hand.add(pike)
        h.front.hold(0, 90, -108, .1)
        aim(h.front, pike, 0, 8, .1)
    king_ = s.add(king_rides(1560, 850, flip=-1))
    side = s.add(brother_rides(1750, 838, flip=-1, s=.76))
    for h, x in (*((h, 960 + i * 110) for i, h in enumerate(foes)), (king_, 1010), (side, 1260)):
        h.step(0, a, x=x, period=.9)
    hero = s.add(siavash(520, 830, s=1.14))
    men = [s.add(soldier(x, 806 + i * 12, i + 2, s=1)) for i, x in enumerate((330, 200))]
    for m in men:
        m.front.hand.add(blade(165, 1).to(a + .9, .4, o=0))
        m.front.hold(.4, 40, -230, .5).hold(a + .8, 30, -108, .6)
    hero.turn(a - .4, -1)
    hero.front.hold(a - .3, 80, -170, .5).hold(a + 1.2, 30, -110, .5)
    hero.talk((a - .2, a + 1.2))
    hero.turn(a + 1.4, 1)
    s.cam((0, 100, 50, 1.14), (a, 0, 50, 1.18), (s.D, -120, 50, 1.3))

    # he keeps his word
    s = f.shot(6, 2, 3)
    s.add(storm_, heavy(700), black, gloom)
    b = 3.4
    for i, x in enumerate((1240, 1360, 1480)):
        s.add(knight(x, 760 + i % 2 * 14, i, s=.5, flip=-1))
    king_, side = s.add(afrasiab(1010, 826, flip=-1, front=(30, -108), back=(-28, -102))), s.add(garsivaz(1210, 820, flip=-1))
    hero = s.add(siavash(560, 830, s=1.18))
    hero.front.hold(.1, 12, -138, .4)
    hero.talk((.1, 2.4))
    s.add(Node(scenes.sword(0, 0, 98, 1), 650, 700, o=0, size=1.3).to(.5, .1, o=1).to(.6, .5, IN, y=846, x=690))
    guards = [s.add(soldier(x, 822, i, s=1.04, flip=fl)) for i, (x, fl) in enumerate(((150, 1), (330, 1)))]
    guards[1].walk(1, 1.4, x=452, pace=.36)
    guards[0].walk(1, 1.6, x=300, pace=.36)
    guards[1].front.hold(2.3, 78, -100, .4).hold(b, 30, -108, .5)
    bound(hero, 2.2)
    s.cam((0, -140, 60, 1.34), (s.D, -60, 70, 1.4))

    # she comes on foot and begs her father
    s = f.shot(6, 3, 4)
    s.add(dusk, heavy(500), black, meadow(650, "#c0ab8a", "#8d7a66", step=92))
    king_ = s.add(afrasiab(960, 830, flip=-1, front=(34, -108), back=(-28, -102)))
    s.add(garsivaz(1170, 812, flip=-1, s=1.06))
    hero = s.add(siavash(330, 806, s=1.04, front=(24, -92), back=(12, -88)))
    bound(hero, 0)
    for i, x in enumerate((220, 440)):
        s.add(soldier(x, 806, i, s=1, flip=1 if i == 0 else -1))
    girl = s.add(farangis(-140, 836, front=(20, -140), back=(8, -132), s=1.12))
    girl.walk(0, 2, x=700, pace=.3)
    s.add(Node(None, 0, -276, dust=dict(n=14, box=[-24, -10, 24, 10], vy=30, sway=6, life=1.5, size=[1.6, 3.4], colors=["#c9a97a", "#a8875a"])))
    girl.hold.add(s.nodes.pop())
    hero.head.to(1, .5, r=-6)
    knee = s.add(later(farangis(740, 838, seated=True, s=1.14, front=(80, -130), back=(64, -120)), 2.4, .25))
    girl.hide(2.45, .25)
    knee.talk((2.5, s.D - .6))
    knee.front.shake(2.7, s.D, 9, .6)
    tears(knee, 2.5, s.D)
    king_.front.hold(3.4, 80, -190, .4).hold(4.4, 40, -100, .4)
    king_.turn(4.5, 1)
    king_.head.to(4.6, .5, r=10)
    s.cam((0, -140, 50, 1.22), (2.2, -20, 60, 1.28), (s.D, 40, 90, 1.5))

    # a dark room
    s = f.shot(6, 4)
    wall = rect(L, T, WIDE, HIGH, "#2b2833")
    for r in range(28):
        for c in range(17):
            wall += rect(L + c * 128 - (r % 2) * 64, T + r * 42, 126, 40, mix("#3f3b4a", "#2b2833", (r * 7 + c * 5) % 6 / 6), "#17151d", 1.6)
    s.add(Node(wall, depth=.95, size=.6))
    way = archp(620, 780, 360, 560)
    s.add(Node(P(way, lg("#4a4560", "#1b1a2c"), "#0f0d15", 8) + clip(way, P("M700 230L900 230L1040 780L560 780Z", "#8fa3d6", "none", 0, .22) + rect(L, 740, WIDE, 60, "#17151d")), size=1))
    girl = s.add(farangis(800, 772, seated=True, s=1.22, front=(20, -118), back=(6, -112)))
    girl.head.at["r"] = 13
    tears(girl, 0, s.D)
    girl.hold.swing("r", 1.6, 1.4)
    for d, x in ((1, 612), (-1, 988)):
        leaf = rect(0, 0, 190, 580, "#5a3620", INK, 3) + "".join(rect(0, y, 190, 22, "#8793a3", INK, 1.6) + "".join(C(X, y + 11, 5, "#dfe7ee", INK, 1) for X in (24, 70, 118, 166)) for y in (70, 280, 490)) + C(166, 330, 13, GOLD, INK, 3)
        s.add(Node(leaf, x, 212, sx=.06 * d, size=1).to(.8, 1.5, IN, sx=d))
    s.add(Node(wash="#0b0914", o=0).to(1.8, 1, o=.5))
    s.cam((0, 0, 60, 1.28), (s.D, 0, 40, 1.14))

    # led away
    s = f.shot(7, 0, 1)
    s.add(sky("red"), heavy(500), black, meadow(650, "#a8897a", "#6a5560", step=92))
    hero = s.add(siavash(720, 830, s=1.1, front=(24, -92), back=(12, -88)))
    bound(hero, 0)
    guards = [s.add(soldier(x, y, i, s=1.02)) for i, (x, y) in enumerate(((590, 822), (860, 836)))]
    lead_ = s.add(Person(1000, 822, "#5b6b3a", None, "helmet", "#241914", s=1.04))
    for p in (hero, *guards, lead_):
        p.walk(0, s.D, x=p.at["x"] * .62 + 640, y=700, s=.36, pace=.66)
    fallen_ = s.add(Node(crown(0, 0, 1.4), 520, 852, r=-16, size=1.8))
    s.add(Node(None, 520, 840, glow=[120, "#ffe9a088"]).swing("s", .1, 2))
    s.wash("#100c20", (0, 0), (1.4, .06), (s.D, .82))
    s.cam((0, 0, 60, 1.26), (s.D, 60, 40, 1.4))

    # the storm, and the plant
    s = f.shot(7, 1, 2)
    b = 1.5
    s.add(sky("dawn"), sun(800, 210, 1.2).to(.3, 1.6, o=.12).to(b + 1.4, 2, o=.85))
    s.add(Node(rect(L, T, WIDE, HIGH, lg("#1b1a2c", "#4a4560")), depth=.15, o=0, size=.3).to(0, 1.4, o=.95).to(b + 1, 2.4, o=.3))
    s.add(far_hills([ROCK[0], ROCK[4]], 480, .35, 75), meadow(670, "#cdbf9c", "#9a8b6c", step=110))
    for i, (x, y, z) in enumerate(((300, 230, 2.3), (1300, 250, 2.4), (820, 190, 2.7))):
        way_ = 700 * (1 if i % 2 else -1)
        s.add(Node(cloud(0, 0, 1, 1, "#4a4560", "#2a2140"), x + way_, y, s=z, size=1.4).to(i * .15, 1.5, x=x).to(b + 1, 3, x=x + way_ * .8))
    for i, (x, fl) in enumerate(((150, 1), (270, 1), (1340, -1), (1450, -1))):
        p = s.add(folk(x, 800 + i % 2 * 14, i + 2, s=.94, flip=fl))
        p.front.hold(.8 + i * .1, 26, -186, .4).hold(b + 1.4, 20, -140, .7)
        p.lean(.8 + i * .1, 9, .4).lean(b + 1.4, 14, .7)
    s.add(Node(None, dust=dict(n=120, box=[-300, 200, 1500, 860], vx=620, vy=30, life=1.4, size=[1.2, 2.4], colors=["#e6d3b477"], shape="line"), o=0).to(.3, .8, o=1).to(b + .8, 1.4, o=0))
    s.wash("#0d0b1a", (0, .25), (1.4, .52), (b + .6, .46), (b + 2.6, .06))
    s.add(Node(crown(0, 0, 1.4), 650, 800, r=-14, size=1.8), Node(None, 800, 800, glow=[300, "#ffe9a0aa"], o=0).to(b, 1.4, o=1).swing("s", .08, 2))
    s.add(Node(sapling().art, 800, 832, s=.03, size=2.2).to(b + .1, 2.8, OUT, s=1.8).swing("r", 2, 2.6).swing("k", 5, 1.3))
    s.cam((0, 0, 30, 1.12), (b, 0, 60, 1.3), (s.D, 0, 80, 1.46))

    # will you hurt your own daughter?
    s = f.shot(7, 2, 4)
    s.add(*turan_dark)
    s.add(carpet, throne(1020), candle(1290, 660, 1))
    king_ = s.add(afrasiab(1020, 698, seated=True, flip=-1, front=(40, -72)))
    old = s.add(piran(560, 832, s=1.18))
    old.walk(0, .8, x=740, pace=.32)
    old.talk((.1, s.D - .6))
    old.front.hold(.3, 92, -168, .4).shake(.8, 2.6, 11, .4).hold(2.8, 84, -110, .5)
    old.back.hold(.5, -56, -130, .4)
    king_.head.to(1.4, .7, r=14)
    king_.front.hold(1.8, 14, -120, .7)
    s.cam((0, 0, 50, 1.26), (s.D, 60, 70, 1.5))

    # home
    s = f.shot(7, 4)
    s.add(sky("dawn"), sun(330, 240, 1.1), drift(150, 1, 600, 10), rose, meadow(640, "#d9dfb4", "#a9bd8c"))
    s.add(Node(gate, 0, 0, size=1, depth=.9), trees(("blossom", 960, 750, 330), ("cypress", 160, 740, 330)))
    s.add(Node(sapling().art, 330, 812, s=.8, size=1.4).swing("r", 2, 2.6))
    s.add(Node(None, 890, 720, glow=[270, "#fff0b088"], o=0).to(3, 1.4, o=1).swing("s", .06, 2.2))
    wife = s.add(lady(1330, 816, 2, s=1.08, flip=-1))
    wife.walk(.4, 2, x=1050, pace=.42)
    wife.front.hold(2.2, 88, -130, .6)
    wife.back.hold(2.3, 74, -118, .6)
    old = s.add(piran(270, 826))
    girl = s.add(farangis(420, 836, s=1.12, front=(24, -92), back=(10, -88)))
    girl.head.at["r"] = 10
    old.walk(0, 3.2, x=700, pace=.5)
    girl.walk(0, 3.2, x=850, pace=.5)
    old.front.hold(.4, 66, -140, .6)
    girl.head.to(3.2, .7, r=-3)
    girl.front.hold(3.4, 80, -120, .6)
    wife.head.to(3.2, .5, r=9)
    s.add(petals(900, 200, 1500, 30))
    s.cam((0, -120, 50, 1.16), (3.2, 40, 60, 1.28), (s.D, 90, 90, 1.6))
    return f
