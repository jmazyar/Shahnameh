"""Iraj and his brothers."""
from cast import *
from sets import *
from stage import Film

ROBES = {"salm": ("#1f6f78", "#d9762b", "#4a3626"), "tur": ("#c4382f", "#2b4fa0", "#1b1118"), "iraj": ("#7a559c", "#2f7a56", None)}
TURQUOISE = "#3fa9a5"


def brother(name, x, y, **k):
    robe, coat, beard = ROBES[name]
    return Person(x, y, robe, coat, k.pop("hat", "diadem"), beard, **{"s": 1.12, "motif": "#f0d078", **k})


def rides(name, x, y, **k):
    robe, coat, beard = ROBES[name]
    col, cloth_, mane = {"salm": ("#5c6a80", "#1f6f78", "#2b3344"), "tur": ("#2b2630", "#c4382f", "#0f0c14"), "iraj": ("#e9e2d6", "#c98f28", "#b9ada0")}[name]
    return Horse(x, y, **{"s": .8, "col": col, "cloth": cloth_, "mane": mane, "robe": coat, "trousers": robe, "hat": "diadem", "beard": beard, "motif": "#f0d078", **k})


def father(x, y, **k):
    return Person(x, y, "#2f7a56", "#c98f28", "crown", "#f7f3ea", **{"motif": "#f0d078", "s": 1.16, **k})


def priest(x, y, **k):
    return Person(x, y, "#fbf0dc", "#8793a3", "turban", "#8d8478", **{"hatc": "#2b4fa0", "motif": "#c98f28", "s": 1.06, "front": (30, -112), "back": (-26, -104), **k})


def grass(h, seed):
    r = random.Random(seed)
    o = ""
    for i in range(9):
        x, d = r.uniform(-34, 34), r.uniform(-26, 26)
        o += P(rib([(x, 0), (x + d * .3, -h * .5), (x + d, -h * r.uniform(.7, 1))], [7, 5, 0], 8), r.choice(["#5f9a5a", "#7fb04a", "#3f7a4a"]), INK, .9)
    return o + (flower(r.uniform(-20, 20), -h * .8, 9, "#f3a9c0", "#f9d35c", 6) if seed % 3 == 0 else "")


def thorns():
    """The tree of hatred."""
    way = [[(0, 60), (-6, 0), (8, -60)], [(4, -20), (40, -50), (76, -56)], [(0, 0), (-44, -30), (-72, -64)], [(8, -58), (30, -96), (24, -124)], [(6, -50), (-24, -88), (-30, -118)]]
    o = ""
    for w, p in zip((17, 9, 9, 8, 8), way):
        o += P(rib(p, [w, w * .7, 1], 10), "#3b2a30", INK, 1.2)
        for a, b in sample(p, 16)[1:]:
            o += P(f"M{a:.0f} {b:.0f}l-12 -9l6 12ZM{a:.0f} {b:.0f}l12 -7l-7 11Z", "#7d1f14", INK, .7)
    return Node(o, size=1.3)


ANT = P("M-9 0a5 4 0 1 0 .1 0M0 -1a4 3.4 0 1 0 .1 0M8 -1a4 4 0 1 0 .1 0", INK, INK, 2) + P("M11 -4l5 -6M12 -3l7 -3", "none", INK, 1.1)
GRAIN = P("M14 -8q8 -8 16 -2q-6 8 -16 2Z", "#f0d078", INK, 1)
COFFIN = P("M-92 0L-80 -46H80L92 0Z", GOLD, INK, 2) + P("M-80 -46L-60 -70H60L80 -46Z", "#e6bd5a", INK, 2)


def film():
    from bahram_whip import tear  # here, for these films take the brothers from this one
    from manuchehr import aim, later
    from puladvand import kettle
    f = Film("iraj", "#3a1f4a")
    coffin = lambda **k: Node(COFFIN + VINE, **k)
    VINE = vine(-78, -22, 78, -22, 9, "#7c1f2c", 40)
    room = hall(560, a="#2f7a56", b="#c98f28")
    dark = hall(560, a="#1f6f78", b="#d9762b", night=True)
    carpet_ = rug()
    hills, grey = far_hills(None, 440, .35, 25), far_hills([ROCK[4], ROCK[2]], 440, .35, 5)
    green, dry = meadow(650), meadow(650, "#d5d6a0", "#a3a56c")
    mouth = [(660, 640), (700, 380), (800, 220), (900, 380), (940, 640)]
    tentin = [Node(rect(L, T, WIDE, HIGH, "#e9c9a0") + "".join(P(f"M{x} {T}L{x + (x - 800) * .22:.0f} 640", "none", ("#c4382f", "#1f6f78")[i % 2], 26) for i, x in enumerate(range(-200, 1900, 130))) + rect(L, 560, WIDE, 40, "#c4382f", GOLD, 3), depth=.8, size=.6), Node(P(cr(mouth, True), lg("#f0c9b0", "#f9ecc4"), GOLD, 8) + clip(cr(mouth, True), field(640, 560, 960, 650, 40, .7)), depth=.85, size=.9), Node(rect(L, 600, WIDE, 500, "#d9b27a", INK, 2), depth=.95, size=.5), rug(800, 660, 1000, 200, "#7c1f2c", "#1a3277")]
    his_tent = Node(more.tent(1180, 760, 1.25, "#c4382f", "#1f6f78"), size=1)

    # the world in three
    s = f.shot(0, 0, 3)
    s.add(*room)
    s.add(carpet_, seat(800, 742, "#2f7a56", s=1.2))
    old = s.add(father(800, 697, s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    three = [("salm", 330), ("tur", 480), ("iraj", 1160)]
    ps = [s.add(brother(n, x, 820 + i % 2 * 16, flip=1 if x < 800 else -1, hat="none" if n == "iraj" else "diadem")) for i, (n, x) in enumerate(three)]
    old.talk((.8, s.D - .6))
    for i, land in enumerate((Node(more.castle(-70, 80, 140, 110, more.TE, more.OR), size=1), Node(more.tent(0, 86, .52, "#c4382f", "#f0c25a"), size=1))):
        t = s.at(i + 1)
        s.add(thought((330, 590)[i], 262, land, t=t - .3, s=.8))
        old.back.hold(t - .3, -80, -150, .4)
        old.back.hold(t + 1, -54, -80, .4)
        ps[i].lean(t + .3, 14, .4)
        ps[i].lean(t + 1.2, 0, .4)
    old.front.hold(.8, 60, -150, .6).hold(2.6, 56, -80, .6)
    for i, p in enumerate(ps):
        p.head.to(1 + i * .4, .5, r=-6).to(2.4 + i * .4, .5, r=0)
    s.cam((0, 0, 50, 1.12), (s.D, -40, 30, 1.2))

    # Iran for the youngest
    s = f.shot(0, 3)
    s.add(*room)
    s.add(carpet_, seat(640, 742, "#2f7a56", s=1.2))
    one, two = s.add(brother("salm", 330, 800)), s.add(brother("tur", 1290, 800, flip=-1))
    old = s.add(father(750, 822, front=(84, -214), back=(-28, -100)))
    boy, new = [s.add(brother("iraj", 890, 838, flip=-1, seated=True, front=(20, -112), back=(6, -106), hat=h)) for h in ("none", "diadem")]
    m = s.D * .5
    gold_ = s.add(Node(crown(0, 0, 1.35), 860, 556, size=1.9, kids=[Node(None, glow=[120, "#ffe9a0aa"])]))
    gold_.to(m - 1, 1, x=886, y=600)
    old.front.hold(m - 1, 100, -190, 1).hold(m + .3, 80, -150, .7)
    later(new, m, .1)
    boy.hide(m + .05, .1)
    gold_.hide(m + .1, .3)
    for p in (boy, new):
        p.head.to(.2, .6, r=12)
    new.head.to(m + .8, .6, r=-5)
    old.talk((.4, m - .8))
    one.head.to(m + .4, .5, r=12)
    one.back.hold(m + .6, -34, -96, .5)
    one.turn(m + 1.4, -1)
    two.lean(m + .3, 7, .5)
    two.front.hold(m + .5, 14, -118, .5)
    s.add(petals(860, 200, 900, 20, o=0).to(m, .6, o=1))
    s.cam((0, 40, 50, 1.2), (s.D, 30, 40, 1.42))

    # the jealous brother
    s = f.shot(1, 0, 1)
    s.add(*dark)
    s.add(rug(800, 660, 900, 190, "#1f3f4a", "#d9762b"), candle(1070, 690, 1.1))
    a = 2.5
    man = s.add(brother("salm", 760, 836, s=1.2, front=(16, -140)))
    man.walk(.3, 1.6, x=610, pace=.55)
    man.head.to(.5, .7, r=11).to(a - .2, .4, r=0)
    s.add(thought(440, 275, portrait("diadem", None, s=1.1), t=.5, s=.95))
    man.front.hold(a - .2, 88, -140, .5).shake(a + .5, s.D, 10, .5)
    man.talk((a + .6, s.D - .2))
    post = s.add(noble(1720, 836, 2, flip=-1, s=1.04, motif=None))
    post.walk(.6, a - .8, x=880, pace=.4)
    post.lean(a, 14, .5).lean(a + 1, 0, .5)
    s.cam((0, -60, 60, 1.2), (s.D, -40, 60, 1.36))

    # Tur springs up
    s = f.shot(1, 1, 2)
    s.add(*hall(560, a="#c4382f", b="#2b4fa0", bg="#f1dcc0"))
    s.add(rug(800, 640, 900, 200, "#1a3277", "#c4382f"), seat(1060, 742, "#7c1f2c", s=1.18))
    a = 1
    sit = s.add(brother("tur", 1060, 698, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    up = s.add(later(brother("tur", 1060, 712, flip=-1, s=1.16), a - .1, .12))
    sit.hide(a, .12)
    up.to(a, .35, OUT, x=960, y=826)
    post = s.add(noble(520, 830, 2, s=1.04, front=(60, -140), motif=None))
    post.talk((.1, a - .5))
    post.front.shake(.2, a - .4, 9, .6)
    sit.head.to(.1, .4, r=9)
    up.front.hold(a, 78, -236, .3).shake(a + .5, s.D - .6, 18, .35)
    up.back.hold(a, -60, -130, .4)
    up.talk((a + .5, s.D - .2))
    up.lean(a + .4, 9, .4)
    up.walk(a + 1.6, 1.2, x=850, pace=.45)
    post.lean(a + .2, -9, .3)
    post.front.hold(a + .1, 24, -120, .3)
    post.walk(a + .3, .6, x=440, pace=.4)
    s.cam((0, 20, 40, 1.14), (a, 60, 40, 1.2), (a + .5, 40, 50, 1.28), (s.D, 0, 50, 1.34))

    # the hard message
    s = f.shot(1, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 10), grey, dry)
    army_ = [s.add(knight(120 + i * 130, 790 + (i % 2) * 24, i, s=.52)) for i in range(4)] + [s.add(knight(1130 + i * 130, 790 + (i % 2) * 24, i + 1, s=.52, flip=-1)) for i in range(4)]
    for k in army_:
        k.front.hand.add(spear(220))
        k.front.hold(1.2, 60, -250, .5).shake(2, s.D, 9, .5)
    one, two = s.add(brother("salm", 690, 836)), s.add(brother("tur", 1010, 836, flip=-1))
    m = s.D * .5
    old = s.add(priest(850, 816, flip=-1))
    old.lean(.4, 16, .5).lean(1.3, 0, .5)
    one.front.hold(.3, 74, -140, .5)
    one.talk((.4, m - .4))
    two.front.hold(m - .5, 60, -240, .4).shake(m, s.D, 16, .4)
    two.talk((m - .4, s.D - .3))
    old.hide(m + .2, .25)
    post = s.add(later(Horse(850, 846, .74, 1, "#8a5a3c", "#d9762b", "#3b2016", robe="#8793a3", trousers="#fbf0dc", hat="turban", beard="#8d8478"), m + .2, .25))
    post.gallop(m + .6, s.D - m - .5, x=1950)
    s.cam((0, 0, 50, 1.16), (m, 20, 46, 1.2), (s.D, 90, 40, 1.24))

    # his blood boils
    s = f.shot(2, 0, 3)
    s.add(*room)
    s.add(carpet_, seat(980, 742, "#2f7a56", s=1.18))
    s.wash("#c4382f", (0, 0), (1.4, .22), (s.D, .1))
    a = s.at(1)
    sit = s.add(father(980, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    up = s.add(later(father(960, 806, flip=-1, front=(40, -120)), a - .5, .25))
    sit.head.to(.2, .8, r=10)
    sit.front.shake(.4, a - .5, 7, .3)
    sit.lean(.3, 9, .8)
    sit.hide(a - .35, .25)
    up.walk(a, 1, x=880, y=830, pace=.5)
    up.talk((a, s.D - .3))
    up.front.hold(a, 96, -170, .5).shake(a + .8, s.D - .4, 12, .55)
    up.back.hold(a + .2, -40, -96, .5)
    man = s.add(priest(500, 836, front=(20, -128)))
    man.head.to(.8, .6, r=14)
    man.lean(a, 10, .5)
    s.cam((0, 100, 50, 1.3), (a, 60, 50, 1.26), (s.D, 40, 56, 1.44))

    # open the treasury
    s = f.shot(2, 3)
    s.add(*hall(560, a="#7a559c", b="#c98f28", bg="#f0dfc6", windows=(), arch=(1230, 260, 400)))
    for i in range(5):
        s.add(extra(more.spear(0, 0, 330, 0), 170 + i * 46, 640, 1))
        if i % 2 == 0:
            s.add(Node(G(C(0, 0, 46, ("#c4382f", 0, "#1f6f78", 0, "#7a559c")[i], INK, 2) + C(0, 0, 36, "none", GOLD, 3) + shamseh(0, 0, 17, 10)), 186 + i * 50, 420, size=1.1))
    s.add(extra(more.box(0, 0, 150, 84), 200, 710, 1), extra(more.box(0, 0, 130, 76, "#1f6f78"), 1470, 760, 1), rug(820, 670, 760, 180, "#7c1f2c", "#1a3277"))
    chest = s.add(extra(more.box(0, 0, 170, 96, "#8a2433"), 360, 770, 1))
    b = .9
    boy = s.add(brother("iraj", 1420, 830, flip=-1))
    boy.walk(0, 1.3, x=960, pace=.5)
    old = s.add(father(640, 830, front=(20, -108)))
    old.talk((.2, s.D - .4))
    old.front.hold(.1, 80, -150, .4)
    old.head.to(b, .4, r=6)
    old.turn(b - .2, -1)
    old.front.hold(b, 92, -110, .5)
    light = s.add(Node(None, 360, 650, o=0, kids=[Node(None, glow=[210, "#ffe08acc"]), *[Node(more.spear(0, 60, 160, 0) if k % 2 else scenes.sword(0, 40, 0, 1), -48 + k * 32, 10, r=-22 + k * 15, size=1.2) for k in range(4)]]))
    s.nodes.remove(light)
    s.nodes.insert(s.nodes.index(chest), light)
    light.to(b + .2, .4, o=1).to(b + .2, .9, BACK, y=622)
    boy.head.to(b + .4, .6, r=8)
    boy.front.hold(b + .8, 70, -150, .6)
    s.cam((0, 60, 50, 1.16), (b, 0, 50, 1.2), (s.D, -180, 40, 1.26))

    # life is like the wind
    s = f.shot(3, 0, 2)
    s.add(sky("day"), sun(1300, 170), drift(160, 1, 200, 40), drift(230, .7, 900, 34), hills, green)
    bloom = [Node(blossom(0, 0, 420, seed=5, lean=.05), 330, 760, depth=.8, size=1), Node(blossom(0, 0, 360, seed=9, lean=-.05), 1330, 740, depth=.8, size=1)]
    for i, t in enumerate(bloom):
        s.add(t).swing("k", 3, 2.6, i * .3).swing("r", 1.2, 2.6, i * .3)
    a = s.at(1)
    old = s.add(father(690, 822, front=(24, -106)))
    boy = s.add(brother("iraj", 880, 832, s=1.16, flip=-1))
    boy.turn(.2, 1)
    boy.walk(.3, 1.6, x=960, pace=.6)
    old.walk(.4, 1.8, x=790, pace=.6)
    boy.front.hold(.4, 60, -230, .8).hold(1.8, 96, -170, .8)
    boy.back.hold(.8, -80, -160, .8).hold(a - .3, -30, -106, .6)
    boy.talk((.5, s.D - .3))
    boy.turn(a - .3, -1)
    boy.front.hold(a, 74, -160, .6).shake(a + .6, s.D - .3, 8, .7)
    s.add(thought(1180, 340, thorns(), t=a, s=.85, light="#c4483a55"))
    old.head.to(a + .5, .6, r=9)
    s.add(Node(None, 0, 0, dust=dict(n=54, box=[-300, 200, 1500, 820], vx=190, vy=24, sway=34, life=4, size=[4, 8], colors=["#f3b6c2", "#fff3f0", "#8aa04a"], shape="petal")))
    s.cam((0, 0, 40, 1.14), (s.D, 110, 40, 1.26))

    # to win their hearts
    s = f.shot(3, 2)
    s.add(sky("day"), drift(190, .9, 900, 14), hills, green, bloom[0])
    a = .7
    boy = s.add(brother("iraj", 760, 836, s=1.24))
    old = s.add(father(1120, 836, flip=-1, front=(20, -112)))
    boy.talk((.1, s.D - .4))
    boy.front.hold(.1, 14, -136, .6).hold(a + 1.6, 96, -164, .7)
    boy.back.hold(.1, -4, -130, .6).hold(a + 1.6, -70, -164, .7)
    pair = [portrait("diadem", ROBES[n][2], s=1, x=x) for n, x in (("salm", -120), ("tur", 120))]
    pair[1].at["sx"] = -1
    for k, p in enumerate(pair):
        p.to(a + 1.6, 1.4, x=(-46, 46)[k])
    rose = Node(flower(0, 0, 30, "#e58aa0", "#f9d35c", 7), 0, 26, s=.1, o=0, size=1.4).to(a + 2.6, .1, o=1).to(a + 2.6, .9, BACK, s=.8)
    s.add(thought(980, 270, *pair, rose, t=a + .5, s=.95))
    old.head.to(a + 1, .8, r=12)
    tear(old, a + 2)
    s.add(petals(800, 260, 1400, 18))
    s.cam((0, 40, 50, 1.24), (s.D, 90, 40, 1.4))

    # the letter
    s = f.shot(4, 0)
    s.add(sky("dawn"), drift(170, 1, 900, 10), hills, green)
    gate = Node(more.castle(60, 730, 460, 420, more.GR, more.OR), size=1)
    s.add(gate, extra(P(archp(246, 730, 88, 130), "#0d0b1a", GOLD, 5), size=1), trees(("cypress", 640, 726, 260), ("cypress", 1400, 740, 330)))
    b = s.at(1)
    for i in range(2):
        k = s.add(knight(1240 + i * 150, 780 + i * 20, i + 1, s=.6, hat="turban", beard="#8d8478" if i else None))
        k.step(s.D - 2.2, 2.4, x=k.at["x"] + 420, period=.9)
    boy = s.add(rides("iraj", 930, 846))
    old = s.add(father(400, 836))
    old.walk(0, 1.6, x=720, pace=.5)
    letter = extra(more.scroll(0, 0), 0, -2, .62, size=1.3)
    old.front.hand.add(letter)
    old.front.hold(0, 40, -130, .1).hold(1.7, 98, -170, .6)
    aim(old.front, letter, 0, 0, .1)
    aim(old.front, letter, 1.7, 0, .6)
    old.talk((1.6, b - .3), (b, s.D - 1.4))
    boy.head.to(1.4, .5, r=6)
    c = s.D * .56
    boy.back.hold(1.8, -60, -90, .6).hold(c + .1, 20, -110, .6)
    letter.to(c, .2, o=0)
    boy.back.hand.add(later(extra(more.scroll(0, 0), 0, 0, .5, size=1.3), c, .2))
    old.front.hold(c + .3, 60, -190, .6)
    boy.step(s.D - 2.6, 2.8, x=1500, period=.9)
    old.front.shake(s.D - 2.6, s.D, 16, .7)
    tear(old, s.D - 2.4)
    s.cam((0, -40, 50, 1.16), (c, 20, 50, 1.3), (s.D, 60, 50, 1.22))

    # love and cold questions
    s = f.shot(5, 0, 1)
    s.add(sky("gold"), sun(270, 200), drift(170, 1, 700, 12), grey, dry)
    a = 2.6
    for i in range(4):
        s.add(knight(1330 + i * 120, 770 + i % 2 * 24, i, s=.52, flip=-1))
    s.add(flag(1240, 740, 300, "#d9762b", -1), flag(1450, 740, 300, "#2b4fa0", -1, seed=3))
    pals = [s.add(knight(-330 - i * 150, 790 + i * 24, i + 1, s=.6, hat="turban", beard="#8d8478" if i else None)) for i in range(2)]
    boy = s.add(rides("iraj", -120, 846))
    for h, x in ((boy, 520), (pals[0], 290), (pals[1], 150)):
        h.step(0, a - .2, x=x, period=.8)
    one, two = s.add(rides("salm", 1240, 826, flip=-1)), s.add(rides("tur", 1080, 850, flip=-1))
    boy.front.hold(a - .4, 110, -170, .6)
    boy.back.hold(a - .2, -60, -160, .6)
    boy.head.talk((a, a + 1.7))
    two.step(.4, a - .6, x=930, period=1)
    for p, t in ((two, a + 1.8), (one, a + 2.6)):
        p.head.talk((t, t + 1.4))
        p.head.to(t - .3, .4, r=-8)
    two.front.hold(a + 1.6, 96, -150, .5)
    boy.front.hold(a + 2.6, 80, -110, .8)
    boy.head.to(a + 2.6, .7, r=10)
    s.wash("#2b4fa0", (0, 0), (a + 1.4, 0), (s.D, .16))
    s.cam((0, -120, 40, 1.12), (a, -40, 40, 1.16), (s.D, 30, 40, 1.3))

    # only he is worthy
    s = f.shot(5, 1, 3)
    s.add(sky("gold"), drift(200, .8, 200, 14), grey, dry, his_tent)
    b = s.at(1)
    men = [s.add(soldier(x, 790 + (i % 2) * 16, i, s=.98, flip=fl, front=(30, -110))) for i, (x, fl) in enumerate(((330, 1), (470, -1), (700, 1), (830, -1)))]
    boy = s.add(rides("iraj", -200, 852, s=.76))
    boy.step(0, b * .8, x=560, period=.85)
    boy.step(b * .8, s.D - b * .8, x=900, period=1.05)
    boy.front.hold(1, 70, -190, .6).hold(3, 98, -104, .6)
    for i, m in enumerate(men):
        q = .9 + i * .45
        m.front.hold(q, 26, -158, .4)
        m.lean(q, 9, .4)
        m.talk((q + .2, q + 1.4))
        m.front.hold(q + 1.8, 60, -190, .4)
        m.lean(q + 1.8, 14, .4)
    one = s.add(brother("salm", 1560, 836, flip=-1, front=(20, -112)))
    one.walk(b - 2, 1.6, x=1150, pace=.45)
    one.head.to(b, .5, r=13)
    one.front.hold(b, 16, -140, .5)
    one.front.shake(b + .6, s.D, 6, .3)
    s.wash("#1a1030", (0, 0), (b, 0), (s.D, .32))
    s.cam((0, -80, 50, 1.12), (b - .4, 60, 50, 1.16), (s.D, 240, 60, 1.6))

    # at dawn
    s = f.shot(6, 0, 3)
    s.add(sky("dawn"), sun(420, 420, 1.2), drift(150, 1, 500, 10), grey, dry, his_tent)
    a, c = s.at(1), s.at(1) + 2
    boy = s.add(brother("iraj", 1180, 770, flip=-1, o=0, s=1.04).show(.4, .4))
    boy.walk(.6, 1.5, x=900, y=834, pace=.32, s=1.14)
    boy.front.hold(.7, 90, -170, .5).hold(a + .4, 40, -110, .5)
    boy.back.hold(.7, -70, -160, .5).hold(a + .5, -30, -100, .5)
    one, two = s.add(brother("salm", -60, 812)), s.add(brother("tur", 90, 836))
    two.walk(0, a - .3, x=640, pace=.42)
    one.walk(0, a - .2, x=430, pace=.42)
    two.talk((a, c - .4), (c, s.D - .2))
    two.front.hold(a - .3, 100, -180, .3).shake(a + .1, c - .3, 16, .35).hold(c, -60, -190, .35).hold(c + .9, 96, -150, .3)
    two.lean(a - .2, 9, .3)
    boy.lean(a + .3, -7, .3).lean(a + 1.4, 0, .5)
    one.front.hold(a, 14, -118, .5)
    one.head.to(c, .5, r=8)
    s.cam((0, 0, 40, 1.12), (a, 0, 50, 1.22), (s.D, -10, 54, 1.4))

    # take the crown and the ring
    s = f.shot(6, 3)
    s.add(*tentin)
    a, b = .5, s.at(1)
    boy, bare = [s.add(brother("iraj", 1000, 830, flip=-1, s=1.18, hat=h, front=(34, -108))) for h in ("diadem", "none")]
    bare.at["o"] = 0
    one, two = s.add(brother("salm", 380, 816, front=(14, -120))), s.add(brother("tur", 620, 836, s=1.16, front=(-10, -112)))
    boy.front.hold(.1, 34, -236, .5)
    boy.back.hold(.1, -34, -100, .3)
    boy.hide(a + .5, .1)
    bare.show(a + .45, .1)
    bare.front.hold(0, 34, -236, .1).hold(a + .7, 96, -140, .9)
    gold_ = Node(crown(0, 0, 1.25), 960, 566, o=0, size=1.9, kids=[Node(None, glow=[120, "#ffe9a099"])])
    s.add(gold_.to(a + .45, .1, o=1).to(a + .7, .9, x=878, y=650))
    ring = Node(P("M0 -7a8 8 0 1 0 .1 0", "none", GOLD, 4) + C(0, -8, 5, TURQUOISE, INK, .8), 868, 690, o=0, size=2.6)
    s.add(ring.to(a + 1.8, .3, o=1).swing("y", 3, 1.4))
    bare.talk((a + .8, s.D - .5))
    bare.lean(b, 10, .7)
    bare.head.to(b, .7, r=5)
    two.front.hold(a + 1.2, 14, -116, .5)
    two.head.to(a + .8, .4, r=10).to(b + 1, .4, r=-6)
    two.back.hold(b + .5, -44, -96, .4)
    one.head.to(b, .5, r=12)
    m = b + (s.D - b) * .55
    bare.front.hold(m, 80, -60, .9)
    gold_.to(m, .9, x=890, y=762)
    ring.to(m, .9, x=860, y=780)
    s.cam((0, 40, 50, 1.2), (a, 60, 50, 1.3), (s.D, 20, 70, 1.44))

    # the golden chair
    fallen_crown = lambda: Node(crown(0, 0, 1.25), 820, 806, r=-16, size=1.9)
    s = f.shot(7, 0, 1)
    s.add(*tentin)
    a = 3.4
    boy = s.add(brother("iraj", 1000, 830, flip=-1, s=1.16, hat="none"))
    two = s.add(brother("tur", 660, 836, s=1.16))
    one = s.add(brother("salm", 330, 816, front=(16, -146)))
    chair = Node(more.throne(130, 130, "#d9a93a"), 0, 30, r=190, s=.9, size=1.4)
    two.front.hand.add(chair.to(2.3, .4, o=0))
    two.lean(.2, -6, .4).lean(1.3, 9, .2)
    two.front.hold(.1, 40, -250, .5).hold(1.45, 124, -170, .16, IN)
    s.add(flash(1.6, .6))
    down = brother("iraj", 1010, 836, flip=-1, s=1.16, hat="none", seated=True, front=(70, -130), back=(-40, -60), o=0)
    boy.lean(1, -9, .4)
    boy.hide(1.65, .15)
    s.add(down.show(1.63, .15))
    down.hold.at["r"] = 0
    down.lean(1.7, -12, .4).lean(a, 4, .8)
    down.front.hold(a - .2, 84, -140, .6).shake(a + .5, s.D - .3, 8, .7)
    down.back.hold(a, 40, -120, .6)
    two.front.hold(2.6, 34, -108, .5)
    one.head.to(1.8, .4, r=14)
    one.turn(a + .6, -1)
    s.add(fallen_crown())
    s.cam((0, 0, 50, 1.2), (1.6, 40, 60, 1.24), (s.D, 80, 92, 1.42))

    # even an ant
    s = f.shot(7, 1, 2)
    s.add(sky("dawn"), Node(None, 1180, 300, depth=.3, glow=[640, "#fff0b0aa"]))
    s.add(Node(P(cr([(L, 560), (200, 530), (700, 552), (1200, 528), (L + WIDE, 556), (L + WIDE, 1040), (L, 1040)], True), lg("#dfe6b0", "#a9c07c"), INK, 2), size=.6))
    blades = [Node(grass(130 + i % 3 * 50, i + 1), 60 + i * 148, 580 + i % 2 * 16, s=1.6, size=1.6).swing("r", 5, 2.4, i * .17) for i in range(11)]
    s.nodes[-1:-1] = blades
    b = s.D * .65
    boy = s.add(brother("iraj", 470, 1010, s=2.3, hat="none", seated=True, front=(80, -84), back=(-20, -70)))
    boy.head.at["r"] = 12
    boy.talk((.2, s.D - .4))
    s.add(Node(P(cr([(L, 800), (300, 770), (800, 782), (1300, 764), (L + WIDE, 790), (L + WIDE, 1040), (L, 1040)], True), lg("#cfdc9a", "#8fae66"), INK, 2) + field(560, 840, L + WIDE, 1000, 150, 2.2), size=.7))
    ant = Node(None, 760, 768, s=4.2, kids=[Node(None, 0, -6, glow=[26, "#ffe9a099"]), Node(ANT + G(GRAIN, 'translate(-1 9)'), size=4.4).swing("y", -.8, .3).swing("r", 3, .6)])
    legs = [Node(P("M0 0l-4 5l-2 6M0 0l4 5l2 6", "none", INK, 1.6), x, 2, size=4.4).swing("r", 16, .3, k * .33) for k, x in enumerate((-6, 0, 6))]
    ant.kids[1:1] = legs
    s.add(ant.to(0, s.D, LINEAR, x=1270, y=762))
    boy.front.hold(.4, 104, -112, .8).hold(b, 16, -112, .8)
    boy.head.to(b, .6, r=3)
    s.cam((0, 60, 60, 1.2), (b, 110, 60, 1.3), (s.D, 90, 20, 1.18))

    # a tall cypress falls
    s = f.shot(7, 2)
    s.add(sky("red"), drift(170, 1, 300, 8, c="#f0c9b0", c2="#8a2433"), grey, dry, his_tent, trees(("cypress", 300, 740, 300)))
    b = 1.3
    one = s.add(brother("salm", 940, 822, flip=-1, front=(16, -146), back=(4, -140)))
    one.head.at["r"] = 14
    one.walk(.4, 1.6, x=820, pace=.8)
    tree = s.add(Node(cypress(0, 0, 470), 640, 806, size=1.1).swing("r", 1.4, 1.2, 0, 0, b + .6))
    tree.to(b + .9, 1.5, IN, r=-86).to(b + 2.4, .18, OUT, r=-82).to(b + 2.6, .2, IN, r=-86)
    s.add(dustcloud(380, 806, 460, "#e8cfaeaa", 30, o=0).to(b + 2.3, .15, o=1).to(b + 3.4, .8, o=0))
    for i in range(3):
        s.add(Eagle(430 + i * 90, 420 + i * 40, .2 + i * .03, 1, .45, i, o=0).show(b + 1, .2).to(b + 1, 3.4, OUT, x=900 + i * 200, y=110 + i * 50))
    s.wash("#1a1030", (0, .05), (b + 1, .1), (s.D, .55))
    s.cam((0, 40, 50, 1.14), (b, -40, 40, 1.14), (s.D, -110, 60, 1.34))

    # watching the road
    s = f.shot(8, 0, 1)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 500, 12), hills, green, trees(("blossom", 1480, 760, 400)))
    a = 2.4
    s.add(seat(1290, 750, TURQUOISE, s=1.2), Node(None, 1290, 600, glow=[260, "#fff0b088"]).swing("s", .06, 2))
    s.add(flag(1090, 740, 290, "#7a559c", -1), flag(960, 726, 260, "#2f7a56", -1, seed=2))
    band = [s.add(lady(x, 806, n, s=.98, flip=-1, seated=True, front=(20, -70), back=(48, -108))) for x, n in ((1010, 0), (1140, 2))]
    for m in band:
        m.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
        m.front.shake(0, s.D, 12, .42)
        m.head.swing("r", 5, 1.7, m.seed * .3)
    drum = s.add(kettle(430, 836, .95))
    man = s.add(soldier(300, 836, 2, s=1.02, front=(60, -180), motif=None))
    man.front.hand.add(Node(P("M0 0L0 -56", "none", INK, 8) + P("M0 0L0 -56", "none", "#a8743f", 5) + C(0, -58, 9, "#c4382f", INK, 1.2), 0, 0, r=120, size=1.2))
    q = .5
    while q < s.D - .6:
        man.front.hold(q, 78, -128, .15, IN).hold(q + .2, 60, -190, .3)
        drum.to(q + .13, .05, sy=.93).to(q + .2, .12, sy=1)
        q += .75
    old = s.add(father(760, 826, flip=-1))
    old.front.hold(.4, 34, -206, .6)
    old.head.to(.6, .6, r=-6)
    old.walk(1, 1.4, x=690, pace=.6)
    old.turn(a + .2, 1)
    old.front.hold(a + .2, 94, -160, .6)
    old.walk(a + .8, 1.6, x=800, pace=.6)
    old.talk((a + .8, a + 2.6))
    old.turn(s.D - 1.4, -1)
    old.front.hold(s.D - 1.3, 34, -206, .6)
    s.cam((0, -100, 40, 1.16), (a + 1, 120, 40, 1.16), (s.D, 40, 40, 1.24))

    # the golden coffin
    s = f.shot(8, 1, 3)
    s.add(sky("day"), drift(170, 1, 300, 12), hills, green)
    a = s.at(1)
    s.wash("#3a3f5a", (0, 0), (a - 1, .22), (s.D, .4))
    s.add(Node(None, 60, 790, dust=dict(n=46, box=[-240, -120, 200, 20], vx=60, vy=-34, sway=24, life=1.8, size=[16, 44], colors=["#5d5560aa", "#6d6570aa"])).to(0, a, x=380))
    old = s.add(Horse(1500, 846, .8, -1, "#e9e2d6", "#c98f28", "#b9ada0", robe="#c98f28", trousers="#2f7a56", hat="crown", beard="#f7f3ea", motif="#f0d078"))
    old.gallop(.2, 1.8, x=1010, ease=OUT)
    old.front.hold(.4, 60, -210, .5)
    bringer = s.add(camel(-560, 836, 1.05, 1, "#1b3a3a", load=False))
    bringer.hold.add(coffin(y=-196, size=1.5))
    bringer.walk(0, a, x=270)
    guide = s.add(Horse(-250, 850, .74, 1, "#4a3a34", "#2b3a66", "#1b1118", robe="#2b3a66", trousers="#2b2630", hat="turban", beard="#241914", motif="#5c6a80"))
    guide.step(0, a, x=590, period=.75)
    guide.back.hold(.2, 24, -190, .5)
    guide.head.to(.4, .6, r=15)
    tear(guide, 1.2)
    tear(guide, 2.6)
    old.rider.to(a, .6, IN, r=62, y=60).to(a + .62, .02, o=0)
    down = father(900, 838, flip=-1, seated=True, o=0, front=(70, -60), back=(40, -56))
    s.add(down.show(a + .6, .1))
    down.lean(a + .6, 26, .3)
    down.front.hold(a + 1.3, 22, -128, .6)
    s.cam((0, -60, 46, 1.12), (a, -60, 50, 1.2), (s.D, -110, 66, 1.32))

    # his one prayer
    s = f.shot(9, 0, 2)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(1, 3, o=1), twinkle(30, o=0).to(3, 1.5, o=1))
    s.add(far_hills(more.NIGHT, 440, .35, 25), meadow(650, "#7fa58c", "#4f7d6c"), trees(("cypress", 180, 750, 420), ("cypress", 420, 730, 340), ("cypress", 1230, 730, 340), ("cypress", 1450, 750, 420)))
    s.add(coffin(x=1010, y=790, s=1.5, size=2), candle(845, 812, .8), candle(1180, 812, .8))
    b = s.at(1)
    old = s.add(father(640, 826, s=1.22, seated=True, front=(60, -190), back=(44, -186)))
    old.head.to(.1, .6, r=-9)
    old.talk((.4, b - .5))
    s.add(Node(None, 640, 640, glow=[420, "#fff0b066"], o=0).to(.2, 1.2, o=1).to(b, 1.4, o=.3))
    old.front.hold(b - .2, 18, -150, .8)
    old.back.hold(b - .2, 2, -144, .8)
    old.head.to(b - .2, .8, r=15)
    old.hold.swing("r", 2, 1.2, 0, b, s.D)
    tear(old, b + .3)
    old.head.shut(b + 1.6)
    for i, x in enumerate((455, 520, 575, 635, 700, 760, 830, 905, 1110, 1190)):
        g = s.add(Node(grass(120, i + 20), x, 850 + i % 3 * 8, sy=.02, sx=.7, o=0, size=1.4))
        g.to(b + .6 + i * .16, .1, o=1).to(b + .6 + i * .16, 2.8, OUT, sy=.8 + i % 3 * .2, sx=1).swing("r", 3, 2.6, i * .21)
    s.cam((0, 40, 50, 1.2), (s.D, -20, 92, 1.4))

    # the eyes grow bright
    s = f.shot(9, 2)
    s.add(sky("dawn"), sun(1190, 230, 1.3), drift(170, 1, 300, 14), hills, green, *bloom, seat(700, 760, TURQUOISE, s=1.2))
    old = s.add(father(700, 714, s=1.2, seated=True, front=(40, -84), back=(-50, -70)))
    m = s.D * .42
    old.head.shut(0, m + .4)
    old.head.at["r"] = 10
    girl = s.add(lady(1250, 832, 3, flip=-1, s=1.06, front=(50, -112), back=(44, -96)))
    girl.walk(0, m - .8, x=900, pace=.6)
    child = Node(more.baby(0, 0), 1196, 716, s=.7, sx=-1, size=1.3)
    s.add(child.to(0, m - .8, LINEAR, x=846).to(m - .6, 1, x=772, y=612))
    child.swing("r", 3, 2.2, 0, m + 1, s.D)
    girl.front.hold(m - .6, 86, -150, .9).hold(m + .8, 24, -112, .7)
    girl.back.hold(m - .6, 74, -140, .9).hold(m + .8, 6, -108, .7)
    old.front.hold(m - .8, 78, -86, .7)
    old.back.hold(m - .8, 40, -76, .7)
    old.head.to(m + .5, .8, r=16)
    girl.nod(m + 1.6, 10)
    s.add(Node(None, 740, 560, glow=[460, "#ffe9a055"], o=0).to(m + .3, 1.2, o=1).swing("s", .05, 2.2))
    guests = [s.add(noble(x, 800, n, s=.98, flip=fl)) for x, n, fl in ((400, 1, 1), (1330, 4, -1))]
    for i, p in enumerate(guests):
        p.front.hold(m + 1 + i * .3, 50, -230, .5).shake(m + 1.6, s.D, 10, .7)
    s.add(petals(800, 220, 1500, 36))
    s.cam((0, 60, 50, 1.16), (m, 0, 50, 1.28), (s.D, -40, 30, 1.5))
    return f
