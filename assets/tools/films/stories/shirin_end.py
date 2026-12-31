"""The end of Khosrow and of Shirin."""
from cast import *
from sets import *
from stage import Film
from shirin import carry, cup, khosrow, shirin, table, tears

OLD = {"beard": "#f7f3ea", "s": 1.06}


def shiruyeh(x, y, **k):
    """The young king."""
    return Person(x, y, "#5a1f2b", "#5b7f8f", "crown", None, **{"s": 1.12, "motif": "#e6c36a", **k})


def pile(x, y, s=1):
    """A chest that runs over with gold."""
    o = more.box(0, 0, 130, 70, "#7a3b22") + "".join(C(-50 + (i * 23) % 100, -78 - (i * 7) % 26, 9, (GOLD, "#f0c25a", "#c4382f", GOLD)[i % 4], INK, 1.1) for i in range(16)) + "".join(C(-86 + (i * 37) % 180, 4 - (i % 3) * 5, 8, GOLD, INK, 1.1) for i in range(12))
    return extra(o, x, y, s)


def vault():
    """A burial room of dark stone, with a niche and a white tomb."""
    o = rect(L, T, WIDE, HIGH, lg("#26233f", "#4a4566")) + "".join(P(f"M{L + (r % 2) * 40 + c * 80} {T + r * 42}h80v42", "none", "#5d5878", 1.3) for r in range(18) for c in range(27))
    o += P(archp(560, 600, 480, 470), "#1b1836", GOLD, 5) + vine(590, 430, 1010, 430, 20, GOLD, 70, "#6f86b8")
    floor = rect(L, 590, WIDE, 500, lg("#6a6480", "#3f3a58"), INK, 2) + "".join(P(f"M{L} {620 + i * 44}H{L + WIDE}", "none", "#544e6e", 1.4) for i in range(8))
    return [Node(o, depth=.85, size=.7), Node(floor, depth=.95, size=.5), rug(830, 680, 1000, 160, "#1a3277", "#3a1420")]


def tomb(x, y):
    o = P("M-230 0H230V-96H-230Z", "#dfeaf3", INK, 2) + vine(-214, -48, 214, -48, 24, GOLD, 70, "#d9a93a") + cloth("M-240 -96L-206 -140H206L240 -96Z", "#8a2433")
    return Node(o, x, y, size=1.2, kids=[Node(crown(120, -140, 1.7), size=1.3)])


def film():
    f = Film("shirin-end", "#3a1420")
    court = hall(560, a="#5b7f8f", b="#8a2433")
    house, house_night = hall(560, a="#7a559c", b="#1f6f78", bg="#efdcc8"), hall(560, a="#7a559c", b="#1f6f78", bg="#efdcc8", night=True)
    cave_ = vault()

    # old and greedy
    s = f.shot(0, 0, 1)
    s.add(*court)
    s.add(rug(), seat(1010, 742, "#8a2433", s=1.18))
    man = s.add(khosrow(1010, 698, "old", flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(pile(800, 846, 1.05), pile(1250, 846, 1.1), pile(1390, 836, .9))
    man.front.hold(.4, 100, -120, .6).hold(2.2, 40, -70, .7)
    man.head.to(.6, .6, r=9)
    crowd_ = [s.add(Person(x, 806 + (i % 2) * 22, c, None, h, b, h == "veil", s=1.02, hatc=v, motif="#8a7a5a")) for i, (x, c, h, b, v) in enumerate(((230, "#8a7a5a", "cap", "#f7f3ea", "#5a4a40"), (360, "#7a6a78", "veil", None, "#d9c3b0"), (490, "#9a7a5a", "turban", "#4a3626", "#7a6a55"), (610, "#6f7a6a", "cap", None, "#4a3a30")))]
    for i, p in enumerate(crowd_):
        p.front.hold(.5 + i * .2, 90, -120, .5).hold(2.6 + i * .2, 30, -108, .5)
        p.lean(.6 + i * .2, 9, .4).lean(2.4 + i * .2, 0, .4)
        p.turn(3 + i * .2, -1)
        p.walk(3.3 + i * .2, 2.6, x=p.at["x"] - 330)
    s.cam((0, 60, 50, 1.2), (s.D, 0, 50, 1.2))

    # the prison
    s = f.shot(0, 1, 2)
    s.add(*cave(True))
    s.add(Node(None, 150, 480, glow=[420, "#f0d07833"]))
    man = s.add(Person(960, 830, "#2b4fa0", "#c98f28", "none", "#b9ada0", hair="#b9ada0", motif="#f0d078", s=1.14, seated=True, flip=-1, front=(40, -70), back=(-40, -66)))
    man.head.to(.6, .8, r=13)
    bars = "".join(P(f"M{i * 62} 0V-860", "none", INK, 13) + P(f"M{i * 62} 0V-860", "none", "#6d7a8a", 8) for i in range(9)) + "".join(P(f"M-10 {y}H506", "none", INK, 15) + P(f"M-10 {y}H506", "none", "#6d7a8a", 10) for y in (-40, -300, -540))
    s.add(Node(bars, 710, 850, size=1))
    son = s.add(shiruyeh(470, 832))
    son.front.hold(.3, 84, -120, .5).hold(1.8, 20, -112, .6)
    son.turn(1.9, -1)
    son.walk(2.3, s.D - 2.3, x=170, pace=.7)
    son.head.to(2.2, .6, r=9)
    fallen = Node(crown(0, 0, 1.3), 860, 560, size=1.5)
    s.add(fallen.to(0, .8, IN, y=836, x=800, r=-100))
    s.wash("#0b0a16", (0, .05), (s.D - 2.4, .15), (s.D - .3, .9))
    s.cam((0, -20, 50, 1.16), (s.D, 70, 70, 1.36))

    # you are a witch
    s = f.shot(0, 2)
    s.add(*house)
    s.add(rug(800, 660, 900, 190, "#1a3277", "#3a1420"))
    a, b, c = s.at(1), s.at(1, .5), s.at(2)
    lady_ = s.add(shirin(1060, 822, "dark", flip=-1))
    maid = s.add(lady(1240, 812, 4, flip=-1))
    post = s.add(Person(-90, 830, "#5d5580", "#d9762b", "turban", "#241914", s=1.08, hatc="#5b7f8f"))
    letter = extra(more.scroll(0, 0), 0, 20, .72)
    post.front.hand.add(letter)
    post.walk(0, 2.2, x=640)
    carry(post, letter, 0, 60, -112, .01)
    post.lean(2.3, 16, .4).lean(3, 0, .4)
    carry(post, letter, 3.2, 84, -138, .6)
    post.talk((3.8, s.D - .2))
    s.add(thought(760, 262, portrait("crown", None, s=1.4), t=3, s=.8))
    lady_.head.to(b, .5, r=7)
    lady_.front.hold(b, 20, -124, .6)
    lady_.turn(c, 1)
    maid.front.hold(a, 34, -140, .5)
    s.cam((0, -100, 50, 1.2), (3, 0, 40, 1.18), (s.D, 70, 50, 1.3))

    # her answer and her will
    s = f.shot(1, 0, 1)
    s.add(*house_night)
    s.add(rug(800, 660, 900, 190, "#1a3277", "#3a1420"), candle(1090, 690, 1.1))
    lady_ = s.add(shirin(740, 836, "dark", s=1.24, seated=True, front=(70, -120)))
    s.add(Node(rect(-110, -50, 220, 14, "#7a3b22", INK, 1.6) + P("M-96 -36V8M96 -36V8", "none", INK, 10) + P("M-92 -56L-20 -60L70 -56L60 -50H-86Z", "#fffaf0", INK, 1.4), 900, 830, size=1.3))
    lady_.talk((.4, s.D * .45))
    lady_.front.shake(.6, s.D * .42, 11, .6)
    lady_.front.hand.add(extra(P("M0 8L-7 -56L4 -62L6 6Z", "#d9762b", INK, 1.2), 0, 0, 1, r=30, o=0).to(s.D * .46, .3, o=1))
    lady_.front.hold(s.D * .46, 92, -76, .6).shake(s.D * .55, s.D, 7, .4)
    lady_.head.to(s.D * .5, .6, r=9)
    post = s.add(Person(330, 816, "#5d5580", "#d9762b", "turban", "#241914", s=1.08, hatc="#5b7f8f"))
    post.lean(s.D * .4, 14, .4).lean(s.D * .4 + .8, 0, .3)
    post.turn(s.D * .4 + 1.1, -1)
    post.walk(s.D * .4 + 1.4, 2.2, x=-120)
    s.cam((0, -120, 50, 1.2), (s.D * .5, 0, 50, 1.24), (s.D, 40, 70, 1.44))

    def council(s, x=560):
        """The young king on the right, the old nobles, and the place where Shirin sits behind her curtain."""
        s.add(*court)
        s.add(rug(), seat(1230, 742, "#8a2433", s=1.16), seat(x, 760, "#2b2f5a", 150, 120, .9))
        man = s.add(shiruyeh(1230, 700, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
        return man, [s.add(noble(X, 806 + (i % 2) * 20, n, flip=g, **OLD)) for i, (X, n, g) in enumerate(((190, 2, 1), (320, 1, 1), (850, 5, -1), (980, 4, -1)))]

    def veil_(x=560, **k):
        """The curtain before her; one sees her through it."""
        drape = cloth(cr([(-150, -390), (0, -394), (150, -390), (156, -200), (146, 0), (70, 8), (0, 0), (-70, 8), (-146, 0), (-156, -200)], True), "#8a94c9", "#f0e6c8", 30)
        return [Node(P("M-170 -396H170", "none", INK, 12) + P("M-170 -396H170", "none", GOLD, 8), x, 850, size=1), Node(drape, x, 850, size=1, **{"o": .55, "wave": [8, .4, 3.4, 0, 1, 0], **k})]

    # behind the curtain
    s = f.shot(1, 1)
    man, men = council(s)
    m = s.D * .38
    lady_ = shirin(-140, 832, "dark")
    s.add(lady_)
    lady_.walk(m * .4, m + .6, x=520)
    sits = s.add(shirin(560, 762, "dark", seated=True, front=(50, -72), back=(-40, -66), o=0))
    lady_.hide(m * 1.4 + 1, .3)
    sits.show(m * 1.4 + .95, .3)
    rail, drape = s.add(*veil_(o=0))
    rail.at["o"] = 0
    rail.show(m * 1.4 + 1.2, .4)
    drape.to(m * 1.4 + 1.3, .7, o=.55)
    for i, p in enumerate(men):
        p.lean(m + i * .15, 12, .5).lean(m + 1.3 + i * .15, 0, .5)
        p.head.to(m * 1.4 + 1.5, .5, r=5)
    man.front.hold(m, 90, -120, .6).hold(m + 2.4, 56, -80, .6)
    s.cam((0, -140, 50, 1.16), (m * 1.4, -40, 50, 1.14), (s.D, -40, 60, 1.26))

    # be my wife
    s = f.shot(2)
    man, men = council(s)
    s.add(shirin(560, 762, "dark", seated=True, front=(50, -72), back=(-40, -66)), *veil_())
    man.talk((.2, s.D - .4))
    man.front.hold(.2, 104, -112, .6).hold(s.at(1), 40, -124, .6).hold(s.at(1) + 1.4, 96, -140, .6)
    man.lean(.3, 8, .6)
    s.cam((0, 200, 50, 1.44), (s.D, 90, 50, 1.24))

    # give me justice
    s = f.shot(3, 0, 5)
    man, men = council(s)
    lady_ = s.add(shirin(560, 762, "dark", seated=True, front=(50, -72), back=(-40, -66)))
    s.add(*veil_())
    a, b, c, d = (s.at(i) for i in range(1, 5))
    lady_.talk((.2, a - .1), (b, d - .3))
    lady_.front.hold(.2, 84, -130, .5)
    lady_.turn(a, -1)
    lady_.front.hold(b, 40, -118, .5).hold(c, 90, -120, .5)
    lady_.turn(c + .3, 1)
    man.head.to(.5, .5, r=8)
    for i, p in enumerate(men):
        p.head.to(d - .2 + i * .1, .22, r=8).to(d + .1 + i * .1, .25, r=-7).to(d + .45 + i * .1, .25, r=7).to(d + .8 + i * .1, .25, r=0)
        p.talk((d + i * .1, d + 1 + i * .1))
        p.front.hold(d - .1 + i * .1, 92, -140, .4)
    s.cam((0, -20, 60, 1.24), (d - .3, -150, 60, 1.5), (s.D, -40, 50, 1.22))

    # this hair was my only magic
    s = f.shot(3, 5)
    man, men = council(s)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(Node(None, 560, 610, glow=[300, "#fff3b088"], o=0).to(a - .9, .8, o=1).swing("s", .05, 2.2))
    lady_ = s.add(shirin(560, 762, "dark", seated=True, front=(50, -72), back=(-40, -66)))
    open_ = s.add(shirin(560, 762, "unveiled", seated=True, front=(20, -124), back=(-40, -66), o=0))
    rail, drape = s.add(*veil_())
    drape.to(.1, .9, x=430, sx=.14, o=.95)
    lady_.front.hold(.6, 20, -124, .7)
    lady_.hide(a - .7, .4)
    open_.show(a - 1, .4)
    open_.front.hold(a - .2, 60, -80, .7)
    open_.talk((a, b - .3))
    s.add(Node(None, 560, 640, dust=dict(n=26, box=[-110, -120, 110, 100], vy=-26, sway=20, life=2.2, size=[1.6, 4], colors=["#ffe9a0", "#fff6da"]), o=0).to(a - .9, .6, o=1))
    for i, p in enumerate(men):
        p.lean(a + .2 + i * .15, -8, .4)
        p.front.hold(b + i * .15, 26, -134, .5)
        p.lean(b + .3 + i * .15, 14, .7)
    man.lean(a + .4, 9, .7)
    man.talk((c, s.D - .2))
    man.front.hold(c, 104, -118, .6)
    man.back.hold(c + 1, 60, -100, .6)
    s.cam((0, -140, 60, 1.4), (a + 1, -150, 50, 1.7), (b, -40, 50, 1.24), (s.D, 60, 50, 1.28))

    # the first wish
    s = f.shot(4, 0, 3)
    man, men = council(s, 520)
    lady_ = s.add(shirin(560, 830, "dark"))
    a, b = s.at(1), s.at(2)
    lady_.talk((.2, b - .3))
    lady_.front.hold(.3, 84, -138, .5).hold(a, 96, -112, .5)
    man.nod(b - .4, 11, .35)
    man.front.hold(b - .5, 104, -100, .5)
    s.add(Node(more.scroll(0, 0), 720, 690, s=.4, o=0, size=1.2).to(b - .3, .2, o=1).to(b - .3, .8, OUT, x=690, y=600, s=1))
    for i, c in enumerate(("#7a3b22", "#2b4fa0")):
        x = 1620 + i * 190
        boy = s.add(Person(x, 830 + i * 8, ("#d9762b", "#2f7a86")[i], None, "cap", None, s=1.02, flip=-1, hatc="#f0c25a", front=(58, -96), back=(44, -92)))
        chest = Node(more.box(0, 0, 100, 56, c), x - 60, 756 + i * 8, size=1.2)
        go = 730 + i * 380
        boy.walk(b - 2.2, 2.6, x=go)
        s.add(chest.to(b - 2.2, 2.6, LINEAR, x=go - 60))
    s.cam((0, -120, 50, 1.3), (b - .6, 40, 50, 1.2), (s.D, -40, 50, 1.2))

    # she gives everything away
    s = f.shot(4, 3, 4)
    s.add(*house)
    s.add(rug(800, 660, 900, 190, "#1a3277", "#3a1420"), pile(1010, 836, 1.1), pile(1160, 846, 1.1))
    lady_ = s.add(shirin(870, 828, "dark", flip=-1, front=(60, -112)))
    folk = [s.add(p) for p in (lady(690, 830, 3), Person(560, 812, "#2f7a86", None, "cap", None, hatc="#f0c25a"), lady(430, 830, 4), Person(300, 812, "#8a7a5a", None, "cap", "#f7f3ea", hatc="#5a4a40"), Person(180, 836, "#a88a5a", None, "none", None, s=.72))]
    folk[4].turn(5.6, -1)
    folk[4].walk(5.8, 2, x=-60)
    for i, p in enumerate(folk):
        t = .3 + i * .9
        lady_.front.hold(t, 104, -122, .3).hold(t + .5, 56, -112, .4)
        s.add(Node(C(0, 0, 9, GOLD, INK, 1.4) + C(-14, 6, 9, GOLD, INK, 1.4) + C(12, 8, 9, "#c4382f", INK, 1.4), 770, 700, o=0, size=1.6).to(t + .2, .1, o=1).to(t + .2, .6, x=p.at["x"] + 74, y=712).to(t + 1, .3, o=0))
        p.front.hold(t, 74, -118, .4)
        p.lean(t + .9, 16, .4).lean(t + 1.7, 0, .4)
        if p.at["s"] > .9:
            p.turn(5.3 + i * .1, -1)
            p.walk(5.6 + i * .1, 2.4, x=p.at["x"] - 420)
    s.cam((0, 20, 60, 1.26), (s.D, -60, 50, 1.2))

    # the last time in the garden
    s = f.shot(4, 4)
    s.add(sky("dusk"), drift(170, 1, 400, 10), far_hills([ROCK[4], ROCK[2]], 440, .35, 7), meadow(650, "#c3d0a0", "#8fa87a"))
    s.add(trees(("cypress", 160, 750, 360), ("blossom", 800, 770, 500), ("cypress", 1440, 750, 360)), rug(800, 712, 980, 130, "#1a3277", "#3a1420"))
    a = s.at(1)
    lady_ = s.add(shirin(800, 822, "dark", seated=True, s=1.14, front=(60, -96), back=(-54, -76)))
    lady_.talk((.8, a - 1.6))
    lady_.front.hold(1, 90, -124, .6).hold(3.4, 50, -80, .6)
    lady_.turn(3.6, -1)
    lady_.front.hold(4, 88, -118, .6)
    for i, (x, n, g) in enumerate(((330, 0, 1), (450, 3, 1), (590, 1, 1), (1010, 4, -1), (1150, 2, -1), (1280, 0, -1))):
        p = s.add((lady if i % 5 else noble)(x, 812 + (i % 2) * 18, n if i % 5 else 2, flip=g, seated=True, front=(56, -78), back=(-40, -60), s=1.04))
        p.talk((a - 1.2 + i * .2, a + .4 + i * .15))
        p.front.hold(a - 1.2 + i * .15, 82, -120, .5).hold(a + .4 + i * .12, 22, -124, .5)
        p.head.to(a + .3 + i * .12, .6, r=11)
        tears(p, a, s.D)
    s.add(petals(800, 260, 1300, 30))
    s.cam((0, 0, 40, 1.12), (s.D, 0, 70, 1.36))

    # the tomb is opened
    s = f.shot(5, 0, 3)
    s.add(sky("dawn"), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[2]], 440, .35, 7), meadow(650, "#c3d0a0", "#8fa87a"))
    a, b = s.at(1), s.at(2)
    x = 1000
    body = tiles(x - 210, 330, 420, 390, "#5b7f8f", "#7a559c", "#f3e2c2", 28) + P(cr([(x - 220, 330), (x - 170, 220), (x, 130), (x + 170, 220), (x + 220, 330)], True), "#2f7f8f", INK, 2) + P(f"M{x} 134V92", "none", GOLD, 6) + C(x, 92, 9, GOLD, INK, 1.2) + rect(x - 220, 326, 440, 40, "#1a3277", GOLD, 2) + vine(x - 210, 346, x + 210, 346, 13, GOLD, 60, "#e6c36a") + P(archp(x - 90, 720, 180, 280), "#14112a", GOLD, 7)
    s.add(Node(body, size=1), trees(("cypress", 700, 750, 380), ("cypress", 1320, 750, 380)))
    s.add(Node(None, x, 640, glow=[150, "#f0c25a77"], o=0).to(b - .6, .8, o=1))
    for q in (-1, 1):
        door = P(f"M0 0V-174C0 -224 {42} -246 90 -280V0Z", "#7a3b22", GOLD, 4) + "".join(C(24, -40 - i * 50, 5, GOLD, INK, 1) for i in range(3))
        s.add(Node(door, x - 90 * q, 720, sx=q, size=1.1).to(b - 1, 1.3, sx=.12 * q))
    guard = s.add(Person(1230, 830, "#5b7f8f", None, "helmet", "#241914", s=1.08, flip=-1))
    lady_ = s.add(shirin(300, 830, "dark"))
    post = s.add(Person(470, 830, "#5d5580", "#d9762b", "turban", "#241914", s=1.06, flip=-1, hatc="#5b7f8f"))
    lady_.talk((.3, a + 1.6))
    lady_.front.hold(.3, 86, -124, .5).hold(a, 24, -118, .6)
    post.lean(a - .6, 14, .4).lean(a + .2, 0, .4)
    post.turn(a + .4, 1)
    post.walk(a + .7, b - a - .8, x=1080, pace=.4)
    post.front.hold(b - .9, 90, -140, .4)
    guard.turn(b - 1, 1)
    guard.turn(b - .2, -1)
    lady_.walk(b - .6, s.D - b + .6, x=640, pace=.5)
    s.cam((0, -130, 50, 1.22), (a, -60, 40, 1.16), (s.D, 90, 30, 1.24))

    # beside the king
    s = f.shot(5, 3)
    s.add(*cave_)
    a, b = s.at(1), s.at(2)
    s.add(candle(500, 700, 1), candle(1130, 700, 1), tomb(830, 806))
    s.add(Node(None, 700, 640, glow=[420, "#fff0b066"], o=0).to(b + .8, 1.6, o=1))
    s.add(*[Node(flower(0, 0, 13, c, "#f9d35c", 6), 640 + i * 95, 838 + (i % 2) * 8, size=1.3) for i, c in enumerate(("#c4382f", "#e58aa0", "#f0c25a", "#fbf6ea", "#c4382f"))])
    lady_ = s.add(shirin(230, 832, "unveiled", s=1.12))
    lady_.walk(0, 1.8, x=560)
    near = s.add(shirin(560, 836, "unveiled", s=1.12, seated=True, front=(84, -122), back=(60, -116), o=0))
    lady_.hide(2, .3)
    near.show(1.95, .3)
    near.lean(2.2, 24, .9)
    near.head.to(2.3, .9, r=22)
    near.talk((3.4, a - 1.2))
    tears(near, 3, a)
    near.lean(a - .6, 0, .7)
    near.head.to(a - .6, .7, r=0)
    glass = cup(o=0)
    near.front.hand.add(glass.to(a - .1, .2, o=1))
    carry(near, glass, a - .3, 50, -96, .4)
    carry(near, glass, a + .5, 36, -140, .7)
    carry(near, glass, a + 1.9, 60, -64, .6)
    glass.to(b - .3, .3, o=0)
    near.front.hold(b, 40, -50, .7)
    rest = near
    rest.lean(b + .3, -7, 1.2)
    rest.head.to(b + .5, 1.2, r=-9)
    rest.head.shut(b + 1.6)
    s.add(Node(None, 700, 560, dust=dict(n=26, box=[-240, -160, 240, 240], vy=-24, sway=18, life=3, size=[2, 6], colors=["#f3b6c2", "#fff3f0", "#ffe9a0"], shape="petal"), o=0).to(b + .8, 1.4, o=1))
    s.wash("#0b0a1e", (0, 0), (b + 1.4, 0), (s.D, .45))
    s.cam((0, -60, 50, 1.16), (a, -90, 60, 1.4), (s.D, -40, 50, 1.24))

    # the young king
    s = f.shot(6)
    s.add(*house_night)
    s.add(rug(800, 660, 900, 180, "#3a1420", "#5b7f8f"))
    a = s.at(1)
    man = s.add(shiruyeh(800, 826, seated=True, s=1.2, front=(20, -124), back=(-40, -66)))
    man.head.to(.3, .8, r=14)
    man.hold.swing("r", 1.8, 2.2)
    s.add(thought(560, 290, portrait("veil", None, True, "#1d2136", s=1.4), t=.4, s=.75).to(a, 1, o=.2))
    s.add(candle(1090, 690, 1.1), table(1000, 836, .8), cup(1000, 778, 1.1))
    doc = s.add(Person(1290, 816, "#fbf0dc", "#2f7a86", "turban", "#f7f3ea", s=1.06, flip=-1))
    doc.head.swing("r", 7, 1.2, 0, .6, 2.4)
    doc.front.hold(1, 20, -126, .6)
    fallen = Node(crown(0, 0, 1.4), 820, 590, size=1.5, o=0)
    s.add(fallen.to(a + 1, .05, o=1).to(a + 1, .6, IN, y=838, x=920, r=100))
    s.wash("#0b0a16", (0, 0), (a + 1, .1), (a + 3, .7), (s.D, .92))
    s.cam((0, 0, 50, 1.2), (s.D, 0, 80, 1.46))
    return f
