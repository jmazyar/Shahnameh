"""The boy who understood the king's dream."""
from cast import *
from sets import *
from stage import Film


def anushirvan(x, y, **k):
    return Person(x, y, "#2b4fa0", "#c98f28", "crown", "#4a3626", **{"s": 1.16, "motif": "#f0d078", **k})


def boy(x, y, man=False, **k):
    """Bozorgmehr; with man=True some years older."""
    k = {"s": 1.1 if man else .92, "hatc": "#c4382f", "motif": "#c98f28", "front": (30, -108), "back": (-26, -104), **k}
    return Person(x, y, "#fbf0dc", "#1f6f78", "cap", "#241914" if man else None, **k)


def envoy(x, y, **k):
    return Person(x, y, "#d9762b", None, "turban", "#241914", **{"s": 1.12, "hatc": "#2b4fa0", "sash": "#2b4fa0", **k})


def teacher(x, y, **k):
    return Person(x, y, "#2f7a56", "#d9762b", "turban", "#b9b0a4", **{"s": 1.14, **k})


def sage(x, y, n=0, **k):
    robe, coat, beard, hat = [("#7a559c", "#f0c25a", "#f7f3ea", "#c4382f"), ("#c4382f", "#2b4fa0", "#8d8478", "#c98f28"), ("#8a5a3c", "#9cc7a6", "#b9b0a4", "#2f7a56"), ("#a8396b", None, "#f7f3ea", "#1f6f78")][n % 4]
    return Person(x, y, robe, coat, "turban", beard, **{"s": 1.08, "hatc": hat, "front": (30, -108), "back": (-26, -104), **k})


ROBES = [("#a8396b", "#f0c25a", "#f7f3ea"), ("#2b4fa0", None, "#f3a9c0"), ("#2f7a56", None, "#e6bf73"), ("#d9762b", None, "#f7f3ea"), ("#7a559c", None, "#9cc7a6"), ("#1f6f78", "#f3a9c0", "#f0c25a")]


def woman(x, y, n=0, veil=True, **k):
    robe, coat, cloth_ = ROBES[n % 6]
    return Person(x, y, robe, coat, "veil" if veil else "diadem" if n % 3 == 0 else "none", female=True, **{"hatc": cloth_, "motif": "#fbf0dc", "step": 14, "s": 1.04, "front": (20, -112), "back": (-24, -104), **k})


def hidden_man(x, y, veil=True, **k):
    """The tall young man in a woman's clothes."""
    return Person(x, y, "#c98f28", "#a8396b", "veil" if veil else "none", female=veil, **{"hatc": "#c9b8e0", "motif": "#fbf0dc", "step": 14, "s": 1.26, "front": (20, -112), "back": (-24, -104), **k})


def boar(x, y, s=1, flip=1, **k):
    c, c2 = "#5a4a4a", "#2e2428"
    o = union([rib([(X, -60), (X + 3, -26), (X, 0)], [22, 13, 10]) for X in (-84, -62, 52, 74)] + [cr([(-108, -80), (-90, -128), (-10, -146), (70, -134), (100, -96), (70, -48), (-70, -46)], True)], c, 1.8)
    o += P("M-96 -124" + "".join(f"L{-88 + i * 17} {-158 - (i % 2) * 8 - 8 * math.sin(i / 3):.0f}L{-80 + i * 17} {-136 - 7 * math.sin(i / 3):.0f}" for i in range(9)) + "Z", c2, INK, 1.4)
    o += "".join(P(f"M{-80 + (i * 41) % 150} {-70 - (i * 29) % 56}q6 5 2 13", "none", c2, 2) for i in range(22)) + P(cr([(-106, -96), (-126, -106), (-118, -84), (-132, -74)]), "none", INK, 4)
    b = Beast(o, x, y, s, flip, **k)
    h = P(cr([(-30, -30), (6, -44), (40, -30), (92, 2), (98, 24), (84, 32), (30, 32), (-24, 30)], True), c, INK, 1.8) + P(cr([(-14, -34), (-22, -68), (12, -44)], True), c, INK, 1.6) + P(cr([(86, 0), (102, 8), (100, 28), (84, 30)], True), "#c98f8a", INK, 1.4) + C(95, 14, 2.6, INK)
    h += C(30, -14, 6, "#f9d35c", INK, 1.4) + C(32, -13, 2.8, "#c4382f") + P("M44 26Q66 30 84 24", "none", INK, 2.2)
    for X in (56, 72):
        h += P(rib([(X, 26), (X + 12, 6), (X + 6, -18)], [9, 7, 0], 10), "#fffaf0", INK, 1.3)
    b.head = Node(h, 84, -96, size=max(1, s * 1.1))
    b.hold.kids.append(b.head)
    return b


def cup():
    return Node(P("M-16 -26H16L10 4H-10Z", GOLD, INK, 1.5) + P("M0 4V14M-10 16H10", "none", INK, 4), 0, 6, size=1.6)


def black_snake():
    """It creeps to the right."""
    way = [(-250 + i * 42, 11 * (-1) ** i) for i in range(6)] + [(0, 0)]
    head_ = P(cr([(-8, -10), (12, -13), (34, -4), (34, 5), (12, 13), (-8, 10)], True), "#23202b", INK, 1.5) + C(14, -5, 3.2, "#f9d35c") + C(15, -5, 1.4, "#111") + P("M34 0H48M48 0L56 -5M48 0L56 5", "none", "#c4382f", 2.2)
    a = Node(None, kids=[Node(P(rib(way, [2, 8, 11, 12, 12, 11, 9], 60), "#23202b", INK, 1.6) + "".join(C(x, y, 2.6, "#d9a93a") for x, y in sample(way, 26)[2:-1]), wave=[12, 1, 1, 0, 1, 1], size=1.5)])
    a.head = Node(head_, 0, 0, size=1.6)
    return a.add(a.head)


def film():
    f = Film("bozorgmehr", "#1a3277")
    hall_ = hall(560, a="#1f6f78", b="#d9762b")
    carpet_ = lambda: rug(800, 640, 1040, 220)
    throne = lambda x, y=742, s=1.2: seat(x, y, "#14504f", s=s)

    # the king asleep
    s = f.shot(0, 0, .6)
    s.add(*hall(560, a="#1f6f78", b="#d9762b", night=True), carpet_())
    bed = extra(rect(-190, -46, 380, 46, "#8a5a3c", INK, 2) + vine(-180, -23, 180, -23, 12, GOLD, 50) + rect(-196, -72, 392, 28, "#c4382f", INK, 1.8) + rect(-212, -140, 20, 150, "#8a5a3c", INK, 1.8) + rect(192, -100, 20, 110, "#8a5a3c", INK, 1.8), 800, 826, 1.15)
    asleep = anushirvan(0, 0, s=1.04, front=(20, -112), back=(-20, -106))
    asleep.head.shut(0)
    s.add(bed, lying(asleep, 890, 702, -84), Node(cloth(cr([(-60, -48), (60, -56), (180, -36), (186, 26), (-70, 26)], True), "#2f7a56", GOLD, 18), 830, 722, size=1.2).swing("sy", .03, 3), candle(1130, 680, 1.1))
    s.add(Node(None, 660, 500, o=0, dust=dict(n=20, box=[-40, -10, 40, 40], vx=14, vy=-56, sway=24, life=2.4, size=[6, 18], colors=["#fff6da55", "#c9d8ff55"])).to(.4, .6, o=1))
    s.cam((0, -60, 60, 1.24), (s.D, -120, 40, 1.5))

    # the dream
    s = f.shot(0, .6)
    s.add(sky("night"), twinkle(50), drift(170, 1.2, 200, 14, c="#c9b8e0", c2="#5a3a78"), drift(300, 1, 1000, 12, -1, c="#c9b8e0", c2="#5a3a78"), far_hills(more.NIGHT, 460, .35, 8), meadow(650, "#8fa3c9", "#5d6fa3"))
    a = s.at(1)
    s.add(throne(900, 700, 1.1))
    tree = Node(blossom(0, 0, 640, seed=14, lean=.06), 660, 742, s=.02, size=1)
    s.add(tree.to(.3, 2.6, OUT, s=1), Node(None, 660, 460, glow=[420, "#fff0b044"], o=0).to(1, 2, o=1))
    player = s.add(lady(340, 830, 2, s=1.12, seated=True, front=(20, -70), back=(48, -108)))
    player.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
    player.front.shake(.2, a + 2, 13, .42)
    ruler = s.add(anushirvan(900, 660, s=1.12, seated=True, flip=-1, front=(30, -80), back=(-54, -70)))
    glass = cup()
    ruler.front.hand.add(glass)
    ruler.front.hold(.8, 22, -126, .5).hold(1.8, 60, -90, .5)
    wild = s.add(boar(1900, 826, 1.06, -1))
    wild.walk(a, 2.2, x=1130, pace=.5)
    wild.hold.to(a + 2.3, .6, r=-13, y=12)
    ruler.head.to(a + 1.6, .4, r=-7)
    ruler.lean(a + 2, -4, .5)
    ruler.turn(a + 1.4, 1)
    player.front.hold(a + 2, 14, -118, .5)
    player.head.to(a + 2, .4, r=-9)
    grab = s.D - 3.4
    ruler.front.hold(a + 2, 84, -96, .6)
    glass.to(grab, .1, o=0)
    other = cup()
    other.at.update(x=962, y=626, s=1.12, o=0)
    s.add(other.to(grab, .05, o=1).to(grab + .05, .6, x=950, y=700, r=-20))
    wild.head.to(grab, .6, r=14).swing("r", 5, .5, 0, grab + .7, s.D)
    s.add(Node(wash="#1a1040", o=0).to(a + .5, 2, o=.2))
    s.cam((0, -20, 40, 1.12), (a, 40, 50, 1.14), (s.D, 170, 80, 1.44))

    # nobody can tell
    s = f.shot(1, 0, 2)
    s.add(*hall_, carpet_(), throne(800))
    a = s.at(1)
    ruler = s.add(anushirvan(800, 697, s=1.18, seated=True, front=(20, -140), back=(-54, -70)))
    ruler.head.at["r"] = 7
    beast = boar(0, 84, .52)
    s.add(thought(800, 250, Node(None, kids=[Node(blossom(-110, 96, 190, seed=14), size=1)]), beast, t=.2, s=.95).to(a, .6, o=0))
    group = [s.add(sage(x, 822 + i % 2 * 14, i, flip=1 if x < 800 else -1)) for i, x in enumerate((420, 290, 1180, 1310))]
    for i, p in enumerate(group):
        t = .5 + i * .45
        p.head.to(t, .3, r=8).to(t + .35, .3, r=-8).to(t + .7, .3, r=6).to(t + 1.1, .3, r=0)
        p.front.hold(t, 70, -140, .4).hold(a, 30, -108, .5)
        p.back.hold(t, -64, -140, .4).hold(a, -26, -104, .5)
    ruler.head.to(a, .4, r=0)
    ruler.talk((a, s.D - .6))
    ruler.front.hold(a, 100, -140, .4)
    ruler.back.hold(a + .4, -96, -140, .4)
    riders = [s.add(envoy(620, 836, s=1.16, flip=1)), s.add(Person(990, 836, "#2b4fa0", None, "turban", None, s=1.12, flip=-1))]
    for i, p in enumerate(riders):
        p.at["o"] = 0
        purse = Node(P(cr([(-20, 6), (-24, -14), (-8, -30), (8, -30), (24, -14), (20, 6)], True), "#7a3b22", INK, 1.6) + P("M-9 -28h18", "none", GOLD, 5) + C(0, -10, 6, GOLD, INK, 1), 0, 20, size=1.6)
        p.front.hand.add(purse)
        p.show(a - .5, .4)
        p.front.hold(a + .6, 60, -130, .4)
        p.lean(a + .8, 12, .4).lean(a + 1.5, 0, .3)
        p.turn(a + 1.7, 1 if i else -1)
        p.walk(a + 2, 2.6, x=1900 if i else -300, pace=.36)
    s.cam((0, 0, 40, 1.24), (a, 0, 50, 1.16), (s.D, 0, 50, 1.2))

    # the school of Marv
    s = f.shot(1, 2)
    s.add(*hall(560, wall="plain", bg="#ecd8b0", arch=(420, 330, 400), windows=(1240,)), rug(860, 670, 1000, 200, "#8a5a3c", "#2f5a3a"))
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    master = s.add(teacher(1130, 780, seated=True, s=1.18, flip=-1, front=(50, -60), back=(-40, -60)))
    stick = extra(P("M0 30V-120", "none", INK, 6) + P("M0 30V-120", "none", "#a8743f", 3.6), 0, 0, 1, r=150)
    master.front.hand.add(stick)
    kids = []
    for i, (x, y, robe, h) in enumerate(((640, 768, "#c4382f", "none"), (780, 790, "#2b4fa0", "cap"), (560, 836, "#7a559c", "cap"), (900, 836, None, "cap"), (1290, 836, "#d9762b", "none"))):
        q = -1 if x > 1100 else 1
        p = boy(x, y, seated=True, s=1.0, front=(50, -48), back=(40, -44)) if robe is None else Person(x, y, robe, None, h, None, s=.88, seated=True, flip=q, hatc="#1f6f78", front=(50, -48), back=(40, -44))
        s.add(p)
        s.add(Node(more.book(0, 0, .5), x + 56 * q, y - 14, size=1))
        p.head.at["r"] = 11
        p.head.swing("r", 3, 1.4, i * .3, 0, c + .6)
        kids.append(p)
    lad = kids[3]
    guest = s.add(envoy(-120, 830, s=1.2))
    guest.walk(0, 1.8, x=390, pace=.42)
    guest.front.hold(1.8, 70, -150, .5)
    guest.talk((1.8, a - .2))
    master.talk((a, b - .2), (b, c - .1))
    master.front.hold(a, 60, -130, .5).hold(b, 40, -100, .4).shake(b + .3, c, 9, .5)
    master.head.swing("r", 5, .8, 0, b, c)
    lad.head.to(c + .6, .5, r=-9)
    lad.talk((e, s.D - .4))
    lad.front.hold(d + .5, 60, -150, .6).hold(e + 1.4, 24, -110, .5)
    lad.lean(d, -4, .5)
    s.add(Node(None, 900, 700, glow=[230, "#ffe9a088"], o=0).to(d, .8, o=1))
    guest.head.to(e, .4, r=7)
    guest.walk(e + .4, .7, x=440, pace=.35)
    s.cam((0, -120, 40, 1.14), (b, 40, 50, 1.2), (d, 40, 60, 1.3), (s.D, 20, 90, 1.56))

    # they ride off
    s = f.shot(2, 0, 1)
    s.add(sky("gold"), sun(300, 180), drift(170, 1, 700, 12), far_hills([ROCK[1], ROCK[3], ROCK[4]], 430, .35, 18), Node(more.castle(-160, 690, 420, 300, more.TE, more.OR), depth=.8, size=.8), meadow(660, "#e8dfae", "#c9c68c"))
    one = s.add(Horse(160, 836, .76, 1, "#8a5a3c", "#2b4fa0", "#3b2016", robe="#d9762b", trousers="#2b4fa0", hat="turban", beard="#241914"))
    two = s.add(Horse(520, 856, .68, 1, "#e9e2d6", "#c4382f", "#b9ada0", robe="#1f6f78", trousers="#fbf0dc", hat="cap"))
    one.step(0, s.D, x=560, period=.9)
    two.step(0, s.D, x=960, period=.85)
    two.back.hold(.8, -40, -170, .5)
    s.cam((0, -140, 50, 1.2), (s.D, 60, 60, 1.24))

    # the snake
    s = f.shot(2, 1)
    s.add(sky("day"), sun(260, 170), drift(160, 1, 500, 12), far_hills(None, 440, .35, 28), meadow(640))
    a, b = s.at(1), s.at(2)
    s.add(Node(blossom(1080, 770, 660, seed=5, lean=.02), size=1))
    s.add(Horse(110, 790, .7, 1, "#8a5a3c", "#2b4fa0", "#3b2016"))
    s.add(Node(P(cr([(-170, 0), (-80, -20), (120, -20), (220, 0), (120, 18), (-90, 18)], True), "#7c1f2c", GOLD, 2.4), 690, 822, size=1.2))
    laid = boy(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
    laid.head.shut(0)
    s.add(lying(laid, 590, 806, 88).swing("sy", .014, 3))
    cover = Node(cloth(cr([(-120, 24), (-126, -26), (-40, -44), (70, -40), (110, -20), (112, 26)], True), "#f0c25a", "#c4382f", 18), 690, 800, size=1.2)
    s.add(cover)
    man = s.add(envoy(370, 832, s=1.14, seated=True, front=(40, -60), back=(-40, -60)))
    man.head.to(.4, .8, r=12).to(a + .6, .3, r=-4)
    man.front.hold(a + 1, 18, -124, .5)
    man.lean(a + 1, -8, .5)
    creep = black_snake()
    creep.at.update(x=1080, y=440, r=90, o=0, s=.9)
    n = (b - a - 1) / 8
    s.add(creep.show(a - .3, .3).to(a - .2, 1.4, LINEAR, y=700))
    creep.to(a + 1.3, n, LINEAR, x=1010, y=752, r=172).to(a + 1.3 + n, n, LINEAR, x=800, y=744, r=180)
    t = a + 1.3 + 2 * n
    creep.head.swing("y", 7, .5, 0, t, t + 3 * n)
    cover.to(t, n, x=640, y=836, sx=.8, sy=.5, r=-6)
    creep.to(t + n, 2 * n, LINEAR, x=590, y=742, r=182)
    back_ = t + 3 * n + .3
    creep.to(back_, .5, r=358).to(back_ + .5, 1.6 * n, LINEAR, x=1000, y=748).to(back_ + .5 + 1.6 * n, .5, LINEAR, x=1076, y=700, r=270).to(back_ + 1 + 1.6 * n, 1.2, LINEAR, y=330).to(back_ + 1.6 + 1.6 * n, .5, o=0)
    man.talk((b + .3, s.D - .3))
    man.front.hold(b, 84, -120, .6)
    man.lean(b, 4, .5)
    s.add(Node(None, 730, 760, glow=[260, "#ffe9a077"], o=0).to(b, 1, o=1))
    s.cam((0, -40, 40, 1.12), (a, 0, 50, 1.18), (b, -40, 60, 1.24), (s.D, -90, 100, 1.42))

    # before the king
    s = f.shot(3, 0, 3)
    s.add(*hall_, carpet_(), throne(1060))
    a, b = s.at(1), s.at(2)
    ruler = s.add(anushirvan(1060, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    lad = s.add(boy(100, 830, s=1.0))
    man = s.add(envoy(-60, 826, s=1.12))
    lad.walk(0, 1.5, x=620, pace=.36)
    man.walk(0, 1.5, x=430, pace=.42)
    lad.lean(1.6, 14, .4).lean(2.3, 0, .4)
    lad.talk((a, b - .2), (b, s.D - .5))
    lad.front.hold(a, 60, -180, .5).hold(b, 90, -140, .5)
    lad.back.hold(b + .5, -70, -140, .5)
    row = Node(None, kids=[woman(-96, 92, 1, s=.52), woman(-30, 92, 2, s=.52), hidden_man(38, 92, s=.6), woman(104, 92, 4, s=.52)])
    s.add(thought(720, 262, row, Node(None, 38, 14, glow=[90, "#fff0b0aa"], o=0).to(a + 1.6, .6, o=1), t=a + .3, s=1.05))
    ruler.head.to(a + 1.4, .4, r=-6)
    ruler.front.hold(a + 1.4, 30, -120, .5).hold(b + 1.4, 100, -150, .5)
    for i, x in enumerate((1310, 1420)):
        p = s.add(sage(x, 822 + i * 10, i + 1, s=1.04, flip=-1))
        p.turn(b + 1.4 + i * .2, 1)
        p.walk(b + 1.7 + i * .2, 2, x=x + 600, pace=.4)
    s.cam((0, -60, 50, 1.2), (a, 0, 40, 1.24), (s.D, 0, 50, 1.22))

    # seventy women
    def court():
        s.add(*hall(560, a="#a8396b", b="#1f6f78", arch=None, windows=(230, 1370)), rug(800, 700, 1500, 150, "#1a3277", "#c98f28"), throne(800, 690, 1.05))
        s.add(anushirvan(800, 650, s=1.04, seated=True, front=(20, -140), back=(-54, -70))).head.swing("r", 5, 2.6)
        s.add(boy(1010, 706, s=.9, flip=-1))

    s = f.shot(3, 3, 4)
    court()
    for i in range(9):
        x = 1180 - i * 150
        p = hidden_man(x, 838) if i == 5 else woman(x, 832 + i % 2 * 10, i)
        s.add(p)
        p.walk(0, s.D, x=x + s.D * 150, pace=.5)
        p.head.at["r"] = 7
    s.cam((0, 0, 40, 1.1), (s.D, 0, 50, 1.2))

    # once more
    s = f.shot(3, 4, 6)
    court()
    s.nodes[-1].talk((.1, 1.6))
    s.nodes[-1].front.hold(.1, 60, -200, .4)
    a = s.at(1)
    way = a * 150
    for i in range(7):
        x = 1200 - i * 150 - way + 150
        if i == 3:
            found = s.add(hidden_man(840 - way, 838, veil=False))
            found.walk(0, a, x=840, pace=.5)
            continue
        p = s.add(woman(x, 832 + i % 2 * 10, i, veil=False))
        p.walk(0, a, x=x + way, pace=.5)
        p.walk(a + .4, 1.2, x=x + way + (110 if i < 3 else -110), pace=.35)
        p.turn(a + .5 + i * .05, -1 if i < 3 else 1)
        p.front.hold(a + .8, 20, -138, .4)
    found.hold.swing("x", 3, .16, 0, a, s.D)
    found.head.to(a, .5, r=9)
    found.front.hold(a + .2, 14, -140, .4)
    found.back.hold(a + .2, -4, -136, .4)
    s.add(Node(None, 840, 640, glow=[260, "#fff0b088"], o=0).to(a, .6, o=1))
    s.cam((0, 0, 50, 1.14), (a, 20, 50, 1.2), (s.D, 40, 60, 1.46))

    # the girl from Chach
    s = f.shot(3, 6)
    s.add(*hall_, carpet_(), throne(1120))
    ruler = s.add(anushirvan(1120, 697, s=1.18, flip=-1, seated=True, front=(90, -140), back=(-54, -70)))
    found = s.add(hidden_man(560, 832, veil=False))
    found.head.at["r"] = 8
    girl = s.add(Person(100, 836, "#7a559c", "#e39f8f", "diadem", female=True, s=1.12, motif="#fbf0dc", step=14))
    girl.walk(0, 1.4, x=690, pace=.36)
    girl.front.hold(1.4, 80, -150, .5).hold(s.D * .62, 30, -130, .6)
    girl.back.hold(1.6, -80, -130, .6)
    girl.talk((1.5, s.D - 1))
    found.front.hold(1.8, 70, -112, .6)
    ruler.head.to(2.4, .5, r=7)
    m = s.D * .5
    trip = Node(None, kids=[camel(-50, 82, .62, load=False), woman(80, 82, 4, s=.54), hidden_man(142, 82, s=.6)])
    trip.kids[0].walk(1, m, x=-20)
    heart = Node(P("M0 46C-60 6 -56 -44 -24 -44C-8 -44 0 -32 0 -22C0 -32 8 -44 24 -44C56 -44 60 6 0 46Z", "#c4382f", GOLD, 4), 0, 20, o=0, size=1.4).to(m, .5, o=1).swing("s", .08, 1)
    s.add(thought(850, 256, trip.to(m - .3, .5, o=0), heart, t=.6, s=1.05))
    s.cam((0, -20, 50, 1.22), (s.D, -40, 60, 1.36))

    # the punishment
    s = f.shot(4, 0, 1)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#2a2f5a")), depth=.15, size=.3, o=0).to(.5, s.D - 1, o=1), far_hills([ROCK[0], ROCK[2]], 440, .35, 33))
    s.add(Node(more.castle(1000, 700, 520, 400, more.PU, more.TE, door=False) + P(archp(1180, 704, 160, 230), "#0d0b1a", GOLD, 7), depth=1, size=.9), meadow(690, "#a39c86", "#7a7768"))
    for i, (p, x) in enumerate(((soldier(320, 832, 1, s=1.08), 1010), (Person(480, 836, "#7a559c", "#e39f8f", "diadem", female=True, s=1.08, motif="#fbf0dc", step=14, front=(18, -130)), 1160), (hidden_man(610, 832, veil=False, s=1.2, front=(18, -130)), 1260))):
        s.add(p)
        p.head.at["r"] = 12
        p.walk(0, s.D - .3, x=x - 60, y=770 if i else 800, s=.96, pace=.6)
        if i:
            p.hide(s.D - 1.1, .8)
        else:
            p.front.hand.add(spear(220))
            p.head.at["r"] = 0
    s.wash("#0d0b1a", (0, .1), (s.D - 1.4, .3), (s.D, .75))
    s.cam((0, -40, 50, 1.16), (s.D, 150, 40, 1.26))

    # a horse and rich gifts
    s = f.shot(4, 1, 2)
    s.add(sky("day"), sun(1260, 170), drift(160, 1, 300, 12), Node(more.castle(-180, 700, 560, 400, more.TE, more.OR, win=((-100, 590, 110, 160, ""), (190, 590, 110, 160, ""))), depth=.9, size=.9), meadow(650), trees(("cypress", 1480, 750, 380)))
    m = s.D * .5
    ruler = s.add(anushirvan(480, 830, s=1.2))
    lad = s.add(boy(700, 836, s=1.0, flip=-1))
    lad.lean(.8, 14, .5).lean(1.7, 0, .4)
    ruler.front.hold(.4, 96, -150, .5).hold(m, 70, -180, .5)
    ruler.talk((.3, m - .3))
    pony = s.add(Horse(1620, 850, .74, -1, "#e9e2d6", "#c4382f", "#b9ada0"))
    pony.step(0, 1.8, x=1010)
    groom = s.add(envoy(1460, 800, s=1.06, flip=-1))
    groom.walk(0, 1.8, x=1230, pace=.4)
    for i, (x, c) in enumerate(((800, "#7a3b22"), (600, "#1f6f78"))):
        s.add(extra(more.box(0, 0, 110, 62, c), x, 858, 1, o=0).show(.9 + i * .4, .3))
    lad.turn(1.9, 1)
    lad.front.hold(2, 90, -140, .5)
    lad.turn(m - .2, -1)
    roll = Node(G(more.scroll(0, 0), "scale(1.35)") + P(rib([(-34, -48), (-14, -58), (6, -46), (34, -54)], [2, 6, 6, 2], 14), "#c4382f", "none", 0) + flower(0, -78, 10, "#c98f28", "#c4382f", 8), size=1.6)
    s.add(thought(800, 250, roll, t=m, s=1))
    s.add(petals(800, 200, 1300, 26, o=0).to(m, .5, o=1))
    s.cam((0, 0, 50, 1.18), (s.D, -40, 40, 1.26))

    # they learn from him
    s = f.shot(4, 2)
    s.add(*hall_, carpet_(), throne(800, 690, 1.1))
    a = s.at(1)
    ruler = s.add(anushirvan(800, 648, s=1.08, seated=True, front=(40, -80), back=(-54, -70)))
    young, grown = boy(600, 836, seated=True, s=1.08, front=(50, -60), back=(40, -56)), boy(600, 836, man=True, seated=True, s=1.2, o=0, front=(50, -60), back=(40, -56))
    s.add(young, grown)
    s.add(extra(more.book(0, 0, .8), 690, 812, 1), extra(rect(-34, -12, 68, 12, "#c4382f", INK, 1.4) + rect(-30, -24, 60, 12, "#1f6f78", INK, 1.4) + rect(-26, -36, 56, 12, "#c98f28", INK, 1.4), 500, 838, 1.1))
    young.head.at["r"] = 9
    young.hide(a - .9, .7)
    grown.show(a - 1, .6)
    group = [s.add(sage(1700 + i * 130, 836 - i % 2 * 24, i, s=1.1, flip=-1)) for i in range(4)]
    for i, p in enumerate(group):
        x, y = (900, 1030, 1160, 1290)[i], 836 - i % 2 * 24
        p.walk(a - 1, 2.4, x=x, pace=.38)
        p.hide(a + 1.7 + i * .15, .25)
        robe = sage(x, y, i, s=1.1, flip=-1, seated=True, front=(40, -60), back=(-36, -56), o=0)
        s.add(robe.show(a + 1.65 + i * .15, .25))
        robe.nod(a + 3 + i * .5, 9, .4)
    ruler.talk((a, a + 2.4))
    ruler.front.hold(a, 80, -130, .5).hold(a + 2.4, 30, -110, .5)
    ruler.head.to(a, .4, r=6)
    grown.talk((a + 2.5, s.D - 1.6))
    grown.front.hold(a + 2.4, 80, -150, .5).hold(a + 4.2, 60, -190, .6)
    grown.head.to(a + 2, .4, r=-5)
    s.add(Node(None, 600, 690, glow=[260, "#ffe9a077"], o=0).to(a + 2, 1, o=1))
    s.cam((0, -140, 60, 1.34), (a, -60, 50, 1.2), (s.D, 20, 50, 1.24))
    return f
