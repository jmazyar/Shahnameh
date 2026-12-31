"""How chess came to Iran, and what went back."""
from cast import *
from sets import *
from stage import Film


def shah(x, y, **k):
    return Person(x, y, "#8a2433", "#c98f28", "crown", "#8d8478", **{"motif": "#fff0c0", "s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def wise(x, y, **k):
    """Bozorgmehr."""
    return Person(x, y, "#f3efe2", "#2f7a56", "turban", "#f7f3ea", **{"hatc": "#d9a93a", "motif": "#c98f28", "s": 1.14, **k})


def envoy(x, y, n=0, **k):
    robe, coat, beard, hat = [("#d9762b", "#7a559c", "#1b1420", "#1f6f78"), ("#f3efe2", "#a8396b", "#f7f3ea", "#c4382f"), ("#1f6f78", None, "#8d8478", "#f0c25a"), ("#c98f28", "#2b4fa0", None, "#a8396b")][n % 4]
    return Person(x, y, robe, coat, "turban", beard, **{"skin": "#c98f62", "hatc": hat, "s": 1.1, **k})


def raja(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "crown", "#1b1420", **{"skin": "#c98f62", "s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def board(x, y, s=1, pieces=True, **k):
    return Node(chessboard(pieces), x, y, s=s, size=1.5, **k)


def die(x, y, n=1, **k):
    dots = {1: [(0, 0)], 2: [(-7, -7), (7, 7)], 3: [(-8, -8), (0, 0), (8, 8)], 5: [(-8, -8), (8, -8), (0, 0), (-8, 8), (8, 8)], 6: [(-7, -9), (7, -9), (-7, 0), (7, 0), (-7, 9), (7, 9)]}[n]
    return Node(rect(-17, -17, 34, 34, "#fffaf0", INK, 2) + "".join(C(a, b, 3.2, "#c4382f") for a, b in dots), x, y, size=1.6, **k)


def nard(s=1):
    o = P("M-170 40L-126 -60H126L170 40V58H-170Z", "#7a3b22", INK, 2) + P("M-152 32L-114 -52H114L152 32Z", "#e2bd8c", GOLD, 3)
    for i in range(12):
        u = (i + .5) / 12
        c = "#8a2433" if i % 2 else "#1f6f78"
        xa, xb = -114 + 228 * u, -152 + 304 * u
        o += P(f"M{xa - 8:.0f} -51H{xa + 8:.0f}L{(xa * .62 + xb * .38):.0f} -20Z", c) + P(f"M{xb - 11:.0f} 31H{xb + 11:.0f}L{(xa * .38 + xb * .62):.0f} -4Z", c)
    return o + P("M0 -52V32", "none", "#7a3b22", 5)


def film():
    f = Film("chess", "#1a3277")
    room = dict(a="#2b4fa0", b="#d9762b", bg="#f6e7cc")

    # elephants and gold
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), sun(260, 170), drift(170, 1, 500, 12), far_hills([ROCK[1], ROCK[3]], 440, .3, 5))
    s.add(Node(more.castle(1180, 680, 420, 380, more.BL, more.OR), depth=.8, size=.9), meadow(660, *SAND, step=96))
    lead = s.add(elephant(-300, 836, 1.2, cl="#2b4fa0"))
    man = envoy(-20, -196, s=.84, seated=True, front=(50, -90))
    lead.hold.add(man)
    second = s.add(elephant(-980, 830, 1.1, cl="#a8396b"))
    second.hold.add(Node(more.box(0, 0, 150, 90), -20, -196, size=1))
    lead.walk(0, s.D, x=860)
    second.walk(0, s.D, x=250)
    porters = [s.add(envoy(-560 - i * 90, 850, i + 1, s=.94)) for i in range(2)]
    for i, p in enumerate(porters):
        p.walk(0, s.D, x=600 - i * 90, pace=.5)
        p.front.hold(.1, 34, -240, .1)
        p.back.hold(.1, -20, -240, .1)
        p.hold.add(Node(more.box(0, 0, 90, 50, "#1f6f78"), 6, -262, size=1.1))
    s.cam((0, -80, 40, 1.12), (s.D, 90, 50, 1.2))

    # the board
    s = f.shot(0, 1)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#14504f", "#7c1f2c"), seat(1120, 742, "#2b4fa0", s=1.15))
    a, b, c = s.at(1), s.at(2), s.at(3)
    ruler = s.add(shah(1120, 698, flip=-1, seated=True))
    guest = s.add(envoy(420, 826, front=(66, -120), back=(50, -112)))
    boardn = board(620, 690, .1, o=0)
    s.add(Node(rect(-150, -46, 300, 16, "#7a3b22", INK, 1.6) + P("M-130 -30V20M130 -30V20", "none", INK, 12), 760, 846, size=1.2), boardn.to(.4, .3, o=1).to(.4, 1.2, x=760, y=762, s=1.05))
    guest.lean(.3, 10, .5).lean(1.6, 0, .5)
    s.add(Node(None, 760, 740, glow=[300, "#fff0b077"], o=0).to(1.4, .8, o=1).to(a + 1, 1, o=.3))
    paper = extra(more.scroll(0, 0), 4, 16, 1)
    guest.front.hand.add(Node(None, kids=[paper], o=0).to(a - .2, .3, o=1))
    guest.back.hold(a - .2, -30, -104, .5)
    guest.front.hold(a - .2, 86, -150, .5).hold(b + .3, 70, -190, .6).hold(c, 90, -140, .6)
    guest.talk((a, s.D - .4))
    ruler.head.to(1.2, .7, r=10).to(b, .6, r=0)
    ruler.front.hold(c, 18, -140, .7)
    nobles = [s.add(noble(x, 800, n, s=1, flip=-1)) for x, n in ((1370, 0), (1480, 4))]
    s.cam((0, -30, 60, 1.2), (a, -20, 70, 1.3), (s.D, 30, 60, 1.36))

    # nobody can
    s = f.shot(1, 0, 3)
    s.add(*hall(560, night=True, **room))
    s.add(rug(800, 660, 1000, 200, "#14504f", "#7c1f2c"), candle(420, 660, 1.1), candle(1180, 660, 1.1))
    a, b = s.at(1), s.at(2)
    crew = [noble(x, y, n, s=z, seated=True, flip=fl, front=(18, -140)) for x, y, n, z, fl in ((560, 780, 0, 1.02, 1), (720, 766, 2, 1, 1), (1040, 780, 3, 1.02, -1))]
    s.add(*crew, board(800, 806, 1.15))
    front_ = [s.add(noble(x, 868, n, s=1.12, seated=True, flip=fl, front=(60, -90))) for x, n, fl in ((430, 5, 1), (1190, 1, -1))]
    for i, p in enumerate(crew + front_):
        p.head.to(.4 + i * .4, .6, r=11 if i % 2 else -5)
        p.head.swing("r", 7, 1.1, i * .2, a + 1.5, b)
        p.front.hold(a + i * .5, 70 if i % 2 else 20, -120 if i % 2 else -190, .5)
        p.front.hold(a + 2 + i * .4, 16, -146, .6)
    ruler = s.add(shah(1420, 806, flip=-1, front=(20, -140)))
    ruler.head.to(b, .6, r=15)
    s.cam((0, 0, 60, 1.16), (b, 0, 80, 1.34), (s.D, 120, 60, 1.24))

    # Bozorgmehr
    s = f.shot(1, 3, 5)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#14504f", "#7c1f2c"), seat(1060, 742, "#2b4fa0", s=1.15))
    ruler = s.add(shah(1060, 698, flip=-1, seated=True, front=(16, -140)))
    ruler.head.at["r"] = 12
    hero = s.add(wise(-100, 826, s=1.2))
    nobles = [s.add(noble(x, 800, n, s=1)) for x, n in ((180, 0), (300, 3))]
    hero.walk(0, 1.7, x=640)
    a = s.at(1)
    hero.lean(1.8, 10, .4).lean(2.5, 0, .4)
    hero.front.hold(a, 40, -150, .5)
    hero.talk((a, s.D - .8))
    ruler.head.to(1.6, .5, r=-4)
    ruler.front.hold(a + .5, 90, -110, .7)
    s.cam((0, 0, 50, 1.14), (s.D, -10, 50, 1.36))

    # alone with the board
    s = f.shot(1, 5, 7)
    s.add(*hall(560, arch=(800, 380, 440), **room))
    s.add(Node(rect(L, T, WIDE, HIGH, "#0d1a47"), o=0, size=.3).to(.8, 2, o=.55).to(s.at(1) - .8, 1.6, o=.0))
    s.add(rug(800, 680, 900, 180, "#14504f", "#7c1f2c"))
    a = s.at(1)
    hero = s.add(wise(520, 806, s=1.26, seated=True, front=(18, -140)))
    hero.head.at["r"] = 8
    s.add(candle(1130, 700, 1.1))
    empty = board(800, 788, 1.35, False)
    s.add(empty)
    hero.head.to(1, .8, r=12).to(2.4, .8, r=4)
    order = [(r, c) for c in (1, 6, 0, 7) for r in range(8)]
    span = max(1, s.D - a - 1)
    for i, rc in enumerate(order):
        t = a + .2 + i * span / len(order)
        s.add(Node(chessboard(True, rc), 800, 738, s=1.35, o=0, size=1.6).to(t, .2, o=1).to(t, .3, IN, y=788))
    for k in range(int(span / 1.1)):
        hero.front.hold(a + k * 1.1, 104 + (k % 3) * 8, -96 + (k % 2) * 30, .45).hold(a + .55 + k * 1.1, 116 + (k % 2) * 10, -60, .4)
    s.cam((0, -40, 60, 1.24), (a, -20, 90, 1.4), (s.D, 10, 110, 1.6))

    # it is a battle
    s = f.shot(1, 7)
    s.add(*hall(560, **room))
    s.add(rug(800, 660, 1000, 200, "#14504f", "#7c1f2c"))
    ruler = s.add(shah(1130, 836, flip=-1, seated=True, s=1.2))
    hero = s.add(wise(460, 836, s=1.2, seated=True, front=(90, -80)))
    s.add(board(800, 802, 1.25))
    hero.talk((.3, s.D))
    hero.front.hold(.4, 110, -150, .5).hold(1.8, 116, -70, .5).hold(3, 80, -190, .5)
    war = Node(None, kids=[knight(-150 + i * 60, 80, i, s=.24) for i in range(2)] + [knight(90 + i * 62, 80, i + 2, s=.24, flip=-1) for i in range(2)])
    for i, k in enumerate(war.kids):
        k.gallop(.6, s.D - .6, x=(-60, 0, 20, 80)[i])
    s.add(thought(800, 280, war, t=.3, s=1.15))
    ruler.head.to(1, .5, r=-8)
    s.cam((0, 0, 40, 1.2), (s.D, 0, 30, 1.3))

    # a cup of jewels
    s = f.shot(2)
    s.add(*hall(560, **room))
    s.add(rug(800, 620, 1000, 230, "#14504f", "#7c1f2c"), seat(960, 742, "#2b4fa0", s=1.18))
    b = s.at(2)
    ruler = s.add(shah(960, 698, flip=-1, seated=True, s=1.18))
    guest = s.add(envoy(260, 826, s=1.14))
    guest.front.hold(.3, 40, -196, .4)
    guest.back.hold(.3, -20, -196, .4)
    guest.head.swing("r", 8, .9, 0, 1, b - .5)
    hero = s.add(wise(560, 836, s=1.18))
    hero.head.to(1, .6, r=6)
    cup = Node(P("M-30 -36H30Q26 4 6 12V28H22V36H-22V28H-6V12Q-26 4 -30 -36Z", GOLD, INK, 2) + "".join(C(x, y, 8, c, INK, 1.2) for x, y, c in ((-18, -42, "#c4382f"), (0, -46, "#2b4fa0"), (17, -42, "#2f7a56"), (-8, -54, "#a8396b"), (9, -56, "#f0d078"))), 880, 620, o=0, size=1.7)
    s.add(cup.to(b, .3, o=1).to(b + .4, 1.2, x=640, y=690))
    ruler.front.hold(b - .2, 104, -120, .6)
    hero.front.hold(b + .5, 78, -120, .7)
    s.add(Node(None, 640, 680, glow=[230, "#ffe9a099"], o=0).to(b + 1.4, .6, o=1).swing("s", .08, 1.1))
    s.cam((0, -60, 50, 1.16), (s.D, -40, 60, 1.4))

    # nard
    s = f.shot(3, 0, 4)
    s.add(*hall(560, night=True, arch=(800, 380, 440), **room))
    s.add(rug(800, 680, 900, 180, "#7c1f2c", "#1a3277"), candle(420, 690, 1.1), candle(1180, 690, 1.1))
    a, b, c = s.at(1), s.at(2), s.at(3)
    hero = s.add(wise(500, 796, s=1.26, seated=True, front=(18, -140)))
    game = Node(nard(), 830, 770, s=.2, o=0, size=1.6)
    s.add(game.to(1, .3, o=1).to(1, 1, BACK, s=1.35))
    men = []
    for i in range(12):
        red = i % 2
        x = 830 + (-1 if red else 1) * (60 + (i // 2 % 3) * 42)
        y = 768 + (i // 6) * 34 - 34
        men.append(s.add(Node(P("M-13 0a13 8 0 1 0 26 0a13 8 0 1 0 -26 0V-7a13 8 0 1 1 26 0V0", "#c4382f" if red else "#fbf0dc", INK, 1.4), x, y - 60, o=0, size=1.6).to(a + 1.6 + i * .18, .2, o=1).to(a + 1.6 + i * .18, .3, IN, y=y)))
    hero.front.hold(a, 80, -170, .6)
    dice = [die(620 + i * 30, 640, n, o=0) for i, n in enumerate((5, 6))]
    for i, d in enumerate(dice):
        s.add(d.to(a + .2, .2, o=1).swing("y", 12, .4, i * .4, a + .4, c - .3).to(c, .7, IN, x=800 + i * 70, y=762 + i * 12, r=540 + i * 180))
    hero.front.hold(c - .2, 118, -110, .5)
    hero.talk((b, c - .3))
    s.cam((0, -40, 70, 1.26), (b, 0, 90, 1.45), (s.D, 20, 110, 1.75))

    # to India
    s = f.shot(3, 4)
    s.add(sky("day"), sun(1250, 170), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3], ROCK[0]], 440, .3, 15))
    a = s.at(1)
    palace = Node(more.castle(1010, 690, 440, 400, more.PR, more.TE, win=((1080, 560, 96, 150, ""), (1290, 560, 96, 150, ""))), depth=.85, size=.9)
    s.add(palace, meadow(670), trees(("blossom", 1560, 780, 330), ("cypress", 960, 760, 250)))
    host = s.add(raja(1240, 830, flip=-1))
    hero = Person(-10, -200, "#f3efe2", "#2f7a56", "turban", "#f7f3ea", hatc="#d9a93a", motif="#c98f28", s=.84, seated=True, front=(40, -90))
    beasts = [camel(-200 - i * 330, 836 - (i % 2) * 12, 1, 1, c, load=i > 0) for i, c in enumerate(("#c98f28", "#c4382f", "#2b4fa0", "#2f7a56"))]
    beasts[0].hold.add(hero)
    s.add(*beasts)
    for i, c in enumerate(beasts):
        c.walk(0, a, x=820 - i * 330)
    hero.talk((a, s.D - .4))
    hero.front.hold(a, 90, -150, .6).hold(s.at(2), 60, -190, .6)
    host.front.hold(a + 1, 40, -150, .6)
    host.head.to(a + 1, .5, r=-6)
    s.cam((0, -80, 40, 1.1), (a, 60, 40, 1.14), (s.D, 170, 40, 1.4))

    # the Brahmans give up
    s = f.shot(4, 0, 2)
    s.add(*hall(560, a="#a8396b", b="#1f6f78", bg="#f6e7cc"))
    s.add(rug(800, 660, 1000, 200, "#8a2433", "#1f6f78"))
    a = s.at(1)
    crew = [s.add(envoy(x, y, n, s=1.06, seated=True, flip=fl, front=(18, -140))) for x, y, n, fl in ((480, 800, 1, 1), (640, 782, 2, 1), (980, 790, 0, -1), (1140, 806, 3, -1))]
    s.add(Node(nard(), 810, 806, s=1.2, size=1.4))
    for i, p in enumerate(crew):
        p.head.swing("r", 7, 1.2, i * .23, .5, a)
        p.front.hold(1 + i * .4, 80, -110, .5).hold(2.3 + i * .3, 14, -150, .5)
        p.front.hold(a + i * .15, 70, -90, .5)
        p.back.hold(a + i * .15, -66, -90, .5)
        p.head.to(a + i * .1, .5, r=11)
    crew[0].talk((a, s.D - .3))
    s.cam((0, 0, 60, 1.18), (s.D, 0, 80, 1.36))

    # home again
    s = f.shot(4, 2)
    s.add(sky("dawn"), sun(300, 180, 1.1), drift(170, 1, 700, 12), far_hills(None, 440, .3, 25), meadow(650))
    s.add(trees(("blossom", 180, 760, 420), ("cypress", 1470, 750, 350)))
    folk = [s.add((soldier if i % 2 else noble)(120 + i * 200, 770 + (i % 2) * 10, i, s=.94, flip=1 if i < 4 else -1)) for i in range(8)]
    for i, p in enumerate(folk):
        p.front.hold(.4 + i * .15, 60, -230, .4).shake(1 + i * .1, s.D, 14, .5 + i * .02)
    beasts = [camel(-160 - i * 360, 856, 1.06, 1, c, load=i > 0) for i, c in enumerate(("#c98f28", "#c4382f", "#2b4fa0"))]
    hero = Person(-10, -200, "#f3efe2", "#2f7a56", "turban", "#f7f3ea", hatc="#d9a93a", motif="#c98f28", s=.84, seated=True, front=(40, -90))
    beasts[0].hold.add(hero)
    s.add(*beasts)
    for i, c in enumerate(beasts):
        c.walk(0, s.D, x=1000 - i * 360)
    hero.front.hold(1.5, 60, -190, .6).shake(2.2, s.D, 9, .7)
    s.add(petals(800, 200, 1600, 60))
    s.cam((0, -60, 40, 1.14), (s.D, 90, 40, 1.24))
    return f
