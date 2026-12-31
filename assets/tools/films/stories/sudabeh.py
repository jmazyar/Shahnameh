"""Sudabeh and King Kavus."""
from cast import *
from sets import *
from stage import Film
from akvan import sea
from manuchehr import aim, later
from siavash_fire import sudabeh


def kavus(x, y, **k):
    return king(x, y, **{"beard": "#4a3626", "s": 1.14, "front": (34, -108), "back": (-28, -102), **k})


def lord(x, y, **k):
    """The King of Hamavaran."""
    return Person(x, y, "#5b6b3a", "#c98f28", "crown", "#8d8478", **{"s": 1.14, "motif": "#f0d078", "front": (34, -108), "back": (-28, -102), **k})


def litter(x, y, s=1, flip=1, **k):
    """A camel with a covered litter, closed by curtains."""
    a = camel(x, y, s, flip, "#7a2a4a", load=False, **k)
    art = P(cr([(-62, -96), (-40, -132), (0, -152), (40, -132), (62, -96)], True), "#c98f28", INK, 1.8) + cloth("M-58 -98H58L50 0H-50Z", "#a8396b", GOLD, 17) + P("M0 -98V0", "none", GOLD, 4) + P("M-62 -96H62M-54 0H54", "none", GOLD, 6) + C(0, -156, 7, GOLD, INK, 1.2)
    a.hold.add(Node(art, 0, -186, size=1.4))
    return a


def cell():
    """A room of stone, with a small barred window."""
    o = rect(L, T, WIDE, HIGH, lg("#4b5160", "#2b2f3c"))
    for r in range(18):
        for c in range(17):
            o += rect(L + c * 128 - (r % 2) * 64, T + r * 42, 126, 40, mix("#5d6474", "#3a3f4e", (r * 7 + c * 5) % 6 / 6), "#23262f", 1.6)
    o += rect(L, 626, WIDE, 500, lg("#5a5348", "#3a352e"), INK, 2) + P(archp(1050, 440, 150, 210), lg("#1f3f8c", "#8fb3e6"), INK, 8) + P("M1088 238V440M1125 232V440M1162 238V440", "none", INK, 9)
    straw = "".join(P(f"M{R.uniform(420, 1160):.0f} {R.uniform(700, 850):.0f}q30 {R.uniform(-14, 10):.0f} 64 {R.uniform(-8, 8):.0f}", "none", R.choice(["#d9b27a", "#c99a5f", "#a8743f"]), 3) for _ in range(120))
    return [Node(o, depth=.9, size=.7), Node(straw, size=.9), Node(P("M1088 250L700 860H1060L1162 250Z", "#cfe2ee", "none", 0, .16), size=.5)]


def chain(n=9, step=16):
    return Node("".join(P(f"M{i * step} {12 * math.sin(i * .7):.0f}m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", "#8793a3", 4) for i in range(n)), size=1.2)


def fortress(x, y, s=1, **k):
    """The prison on its mountain."""
    rock = rocks([(-420, 330), (-250, 160), (-120, 30), (120, 20), (250, 150), (420, 330)], 460, 110, [ROCK[0], ROCK[2], ROCK[4]], 6)
    return Node(None, x, y, s=s, kids=[Node(more.castle(-120, 5, 240, 180, "#6f7788", "#3a3f4e", top="#4b5160"), size=1), Node(rock, size=.8)], **k)


def film():
    f = Film("sudabeh", "#6a2440")

    # three countries
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), sun(300, 170), drift(170, 1, 800, 12), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 5), meadow(650, *SAND, step=92))
    men = [s.add(knight(-420 + i * 130, 780 + i % 2 * 20, i, s=.52)) for i in range(4)]
    lead = s.add(Horse(-240, 850, .82, 1, "#e9e2d6", "#c4382f", "#b9ada0", robe="#8a2433", trousers="#c98f28", hat="crown", beard="#4a3626", motif="#fff0c0"))
    lead.front.hand.add(blade(150, 1.1))
    lead.front.hold(0, 50, -240, .1)
    lead.gallop(0, 1.8, x=480, ease=OUT)
    for i, h in enumerate(men):
        h.gallop(0, 1.8, x=-20 + i * 130, ease=OUT)
        h.front.hold(2.6 + i * .1, 60, -230, .4).shake(3, s.D, 12, .6)
    lead.front.hold(2.4, 40, -110, .6)
    for i, (x, r_, c_, col) in enumerate(((940, "#2f7a56", "#d9762b", "#2f7a56"), (1110, "#7a559c", "#1f6f78", "#7a559c"), (1280, "#2b4fa0", "#c4382f", "#2b4fa0"))):
        mark = s.add(flag(x + 60, 770, 250, col, seed=i))
        mark.to(1.7 + i * .35, .8, IN, r=72)
        p = s.add(Person(x, 826, r_, c_, "crown", ("#241914", "#8d8478", "#4a3626")[i], s=1.06, flip=-1, motif="#f0d078"))
        p.lean(2 + i * .35, 26, .6)
        p.front.hold(2 + i * .35, 26, -120, .5)
    s.cam((0, -60, 40, 1.12), (s.D, 0, 50, 1.22))

    # someone tells of Sudabeh
    s = f.shot(0, 1)
    s.add(*hall(560, a="#1f6f9a", b="#c4382f"))
    s.add(rug(), seat(1040, 742, "#1f6f78", s=1.16))
    a = s.at(1)
    ruler = s.add(kavus(1040, 698, s=1.14, flip=-1, seated=True, front=(56, -76), back=(-54, -70)))
    man = s.add(noble(560, 826, 0, s=1.06))
    s.add(noble(1330, 816, 3, s=1.02, flip=-1), noble(290, 810, 4, s=1.02))
    man.lean(.1, 14, .4).lean(.8, 0, .4)
    man.talk((.8, a - .3))
    man.front.hold(.9, 84, -170, .5).shake(1.4, a - .6, 9, .9).hold(a - .2, 34, -110, .5)
    dream = Node(None, kids=[portrait("diadem", None, True, s=1.3), *[Node(P("M0 34V0", "none", "#3f7a4a", 3) + flower(0, 0, 17, "#fbf6ea", "#f0c25a", 6), x, 62, size=1.3).swing("r", 6, 2.2, i * .3) for i, x in enumerate((-110, 112))]])
    s.add(thought(770, 300, dream, t=1.2, s=.95))
    ruler.head.to(1.8, .7, r=-8)
    ruler.lean(3, 7, .8)
    ruler.talk((a + .1, s.D - .6))
    ruler.front.hand.add(later(extra(more.scroll(0, 0), 4, 0, .5, size=1.2), a - .2))
    ruler.front.hold(a - .1, 100, -130, .5)
    man.walk(a + .2, .9, x=790, pace=.4)
    man.front.hold(a + 1, 70, -190, .4)
    s.cam((0, 0, 50, 1.16), (a - .4, 60, 40, 1.26), (s.D, 80, 40, 1.3))

    # two dear things
    s = f.shot(1, 0, 6)
    room = [*hall(560, a="#d9762b", b="#2f7a56", bg="#f6e7cc", arch=(560, 330, 420), windows=(60, 1000, 1480)), rug(800, 640, 940, 210, "#14504f", "#7c1f2c")]
    s.add(*room, seat(940, 742, "#5b6b3a", s=1.16))
    a, b, c, d = s.at(1), s.at(2), s.at(3), s.at(4)
    old = s.add(lord(940, 698, seated=True, flip=-1, front=(56, -76), back=(-54, -70)))
    post = s.add(noble(520, 826, 0, s=1.06, front=(70, -140)))
    post.front.hand.add(extra(more.scroll(0, 0), 4, 0, .5, size=1.2))
    post.lean(.2, 14, .5)
    post.walk(c - .8, 2.5, x=-100, pace=.42)
    post.to(c - 1, .3, sx=-1)
    old.head.to(.6, .7, r=13)
    old.talk((a, c - .4))
    chest = Node(more.box(0, 0, 130, 74) + "".join(C(x, y, 7, GOLD, INK, 1.1) for x, y in ((-36, -102), (-18, -110), (0, -104), (18, -112), (34, -102))), -110, 86, size=1.3)
    s.add(thought(730, 300, chest, Node(None, 100, 0, kids=[portrait("diadem", None, True, s=1.15)]), t=a + .3, s=.95).to(c - .6, .6, o=0))
    old.front.hold(a, 84, -150, .5).hold(b, 20, -132, .6)
    old.head.to(b, .5, r=16)
    girl = s.add(sudabeh(1720, 826, s=1.1, flip=-1, front=(28, -108), back=(-24, -104)))
    girl.walk(c - 1, 1.6, x=1240, pace=.4)
    old.turn(c - .1, 1)
    old.front.hold(c - .1, 74, -110, .6)
    girl.talk((c + .5, s.D - .3))
    girl.front.hold(c + .5, 76, -140, .5).hold(d, 60, -200, .5).hold(s.at(5), 24, -124, .5)
    girl.back.hold(s.at(5), 14, -116, .5)
    old.head.to(c + .5, .6, r=2)
    old.head.to(s.at(5), .6, r=10)
    s.cam((0, -40, 40, 1.14), (b, 20, 40, 1.22), (c, 120, 50, 1.18), (s.D, 170, 60, 1.36))

    # the caravan
    s = f.shot(1, 6)
    s.add(sky("day"), sun(1260, 170), drift(170, 1, 300, 12), far_hills(None, 430, .35, 34), meadow(650))
    s.add(trees(("blossom", 1460, 760, 400), ("cypress", 1330, 740, 300)))
    m = s.D * .55
    donk = [s.add(camel(x, 806, .92, 1, c)) for x, c in ((-640, "#2b4fa0"), (-380, "#1f6f78"))]
    ride = s.add(litter(-60, 830, 1.12))
    maids = [s.add(lady(x, 836, n)) for x, n in ((-240, 1), (90, 4))]
    ruler = s.add(kavus(1120, 830, flip=-1))
    for p, x in ((donk[0], 60), (donk[1], 300), (ride, 640)):
        p.walk(0, m - .8, x=x)
    for i, p in enumerate(maids):
        p.walk(0, m - .8, x=450 + i * 330)
    wife = s.add(sudabeh(800, 830, s=1.1, o=0, front=(28, -108), back=(-24, -104)).show(m - .6, .5))
    maids[1].walk(m - .8, .8, x=560, pace=.4)
    wife.walk(m - .2, .8, x=930, pace=.4)
    ruler.front.hold(m - .2, 84, -120, .7)
    wife.front.hold(m + .3, 74, -118, .7)
    wife.head.to(m + .9, .6, r=7)
    ruler.nod(m + .8, 8)
    s.add(petals(900, 220, 1200, 40, o=0).to(m, .6, o=1))
    s.cam((0, -120, 50, 1.16), (m, 60, 50, 1.18), (s.D, 160, 60, 1.42))

    # do not go
    s = f.shot(2, 0, 5)
    s.add(*hall(560, a="#1f6f9a", b="#c4382f"))
    s.add(rug(), seat(560, 742, "#1f6f78", s=1.16))
    a, b, c, d = s.at(1), s.at(2), s.at(3), s.at(4)
    ruler = s.add(kavus(560, 698, seated=True, front=(56, -76), back=(-54, -70)))
    wife = s.add(sudabeh(330, 826, s=1.1, front=(28, -108), back=(-24, -104)))
    post = s.add(Person(1500, 826, "#2a2233", "#5b6b3a", "turban", "#241914", s=1.08, flip=-1, hatc="#c98f28", front=(70, -140)))
    post.front.hand.add(extra(more.scroll(0, 0), 4, 0, .5, size=1.2))
    s.add(thought(1050, 300, portrait("crown", "#8d8478", s=1.1), t=.2, s=.9, light="#c46a8a66").to(a, .6, o=0))
    post.walk(.6, a - .2, x=860, pace=.42)
    post.lean(a + .6, 14, .4).lean(a + 1.5, 0, .4)
    post.talk((a + .8, b - .3))
    ruler.front.hold(a + .8, 90, -150, .5)
    wife.walk(b - .5, .1, x=332)
    wife.front.hold(b, 84, -150, .4).shake(b + .5, d, 12, .5).hold(d, 30, -110, .6)
    wife.talk((b, d - .3))
    wife.lean(b, 8, .5).lean(d, 0, .6)
    ruler.turn(b + .4, -1)
    ruler.front.hold(b + .4, 60, -80, .5)
    trap = Node(P("M-110 -80H110V90H-110Z", "#2b2f3c", INK, 3) + "".join(P(f"M{x} -80V90", "none", "#8793a3", 9) for x in range(-90, 111, 36)) + P("M-110 -80H110M-110 90H110", "none", GOLD, 7), size=1.2)
    s.add(thought(700, 300, portrait("crown", "#4a3626", s=.9), trap, t=c, s=.85, light="#c46a6a66").to(d - .1, .5, o=0))
    ruler.front.hold(d, 70, -190, .3).hold(d + .5, 90, -110, .3)
    ruler.turn(d + .1, 1)
    ruler.head.to(d + .1, .4, r=-8)
    wife.head.to(d + .4, .7, r=14)
    s.cam((0, 60, 40, 1.14), (b, -60, 50, 1.22), (s.D, -150, 60, 1.4))

    # music, wine, and soldiers
    s = f.shot(2, 5, 6.62)
    s.add(*hall(560, a="#d9762b", b="#2f7a56", bg="#f6e7cc", arch=(560, 330, 420), windows=(60, 1000, 1480), night=True), room[-1], curtain(-60, 1), curtain(1660, -1))
    s.add(candle(360, 690, 1), candle(1230, 690, 1))
    a = s.at(1)
    guests = [s.add(kavus(700, 800, s=1.1, seated=True, front=(60, -110), back=(-40, -56))), s.add(soldier(500, 806, 1, seated=True, s=1.06, front=(60, -100))), s.add(soldier(960, 806, 2, seated=True, s=1.06, flip=-1, front=(60, -100)))]
    for i, p in enumerate(guests):
        p.front.hand.add(extra(P("M-11 -8H11L6 10H-6Z", GOLD, INK, 1.2), 0, 8, size=1.6))
        p.front.shake(.2 + i * .3, a, 12, 1)
    s.add(extra(scenes.fruit(0, 0), 830, 838, 1.2), extra(scenes.ewer(0, 0), 600, 842, 1.1))
    band = s.add(lady(1120, 820, 0, seated=True, s=1.04, flip=-1, front=(20, -70), back=(48, -108)))
    band.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
    band.front.shake(0, a - .3, 13, .42)
    dancer = s.add(lady(290, 826, 3, s=1.02, front=(50, -190), back=(-50, -190)))
    dancer.swing("x", 26, 2.2, 0, 0, a).front.shake(0, a, 14, 1.1)
    dancer.hold.swing("r", 5, 1.1, 0, 0, a)
    s.wash("#0b1433", (0, 0), (a - .6, 0), (a + .4, .34), (s.D, .34))
    band.walk(a + .2, 1.6, x=1700)
    dancer.walk(a + .2, 1.2, x=-160, pace=.35)
    guards = [s.add(Person(x, 826 + i % 2 * 10, "#5b6b3a", "#2a2233", "helmet", "#1b1420", s=1.08, flip=fl)) for i, (x, fl) in enumerate(((-260, 1), (-120, 1), (1720, -1), (1860, -1)))]
    for i, (g, x) in enumerate(zip(guards, (330, 590, 860, 1130))):
        g.walk(a, 1.2, x=x, pace=.3)
        pike = spear(240)
        g.front.hand.add(pike)
        g.front.hold(0, 60, -130, .1)
        aim(g.front, pike, 0, 0, .1)
        aim(g.front, pike, a + 1, 62)
    for i, p in enumerate(guests):
        p.front.hand.kids[-1].to(a + .8, .2, o=0)
        p.front.hold(a + 1.6, 20, -70, .4)
        p.back.hold(a + 1.6, 10, -66, .4)
        p.head.to(a + 1.8, .5, r=11)
        p.hold.add(later(Node(P("M-36 -92Q0 -80 36 -92M-37 -78Q0 -66 37 -78", "none", INK, 8) + P("M-36 -92Q0 -80 36 -92M-37 -78Q0 -66 37 -78", "none", "#d9b27a", 5), size=1.4), a + 1.7))
    s.cam((0, 0, 50, 1.16), (a, 0, 60, 1.26), (s.D, 0, 50, 1.18))

    # the fortress
    s = f.shot(2, 6.62)
    s.add(sky("storm"), drift(180, 1.2, 200, 26, c="#dfe3ec", c2="#59657f"), far_hills(more.NIGHT, 470, .35, 44), meadow(690, "#6f8a88", "#4a6468"))
    s.add(fortress(960, 380, 1.1))
    for i in range(5):
        tied = i % 2 == 1 or i == 2
        p = kavus(100 + i * 110, 836, s=.74, front=(20, -84), back=(10, -80)) if i == 2 else soldier(100 + i * 110, 836, i, s=.72, **({"front": (20, -84), "back": (10, -80)} if tied else {}))
        if tied:
            p.head.at["r"] = 12
        s.add(p)
        p.walk(0, s.D + .5, x=500 + i * 100, y=700 - i * 24, s=.5)
    s.cam((0, -120, 40, 1.12), (s.D, 90, -40, 1.36))

    # even if his house is a grave
    s = f.shot(3, 0, 3)
    s.add(*hall(560, a="#1f6f9a", b="#c4382f", night=True))
    s.add(rug(), candle(330, 690, 1.05), curtain(1650, -1, 720, "#7a2a4a"))
    a, b = s.at(1), s.at(2)
    wife = s.add(sudabeh(940, 826, s=1.14, flip=-1, front=(28, -108), back=(-24, -104)))
    women = [s.add(Person(x, 826 - i * 8, r_, None, "veil", female=True, hatc="#2a2233", motif="#fbf0dc", step=14, s=1.04, front=(30, -108))) for i, (x, r_) in enumerate(((-60, "#5b6b3a"), (-190, "#8a7a5a")))]
    ride = litter(-420, 800, .94)
    s.nodes.insert(-2, ride)
    ride.walk(0, 1.8, x=240)
    for i, w in enumerate(women):
        w.walk(0, 1.8, x=640 - i * 130, pace=.4)
    women[0].talk((1.8, a - .2))
    women[0].front.hold(1.7, 90, -140, .5)
    wife.lean(1.9, -7, .4)
    torn = later(Node(P("M-18 -158L-8 -128L-16 -104L-2 -76L8 -108L2 -132L14 -156Z", "#fbf0dc", INK, 1.2), size=1.3), a + .7, .1)
    wife.hold.add(torn)
    wife.front.hold(a, 8, -148, .3).hold(a + .6, 64, -120, .2, OUT)
    wife.back.hold(a, -6, -148, .3).hold(a + .6, -60, -118, .2, OUT)
    wife.lean(a, 0, .3)
    for i, w in enumerate(women):
        w.walk(a + .8, .8, x=580 - i * 130, pace=.35)
        w.front.hold(a + .8, 24, -128, .4)
        w.lean(a + .8, -6, .4)
    wife.talk((b, s.D - .3))
    wife.front.hold(b, 90, -160, .5).shake(b + .6, s.D - 1.6, 10, .6)
    wife.back.hold(b, 0, -124, .5)
    s.add(thought(770, 290, portrait("crown", "#4a3626", s=1.15), t=b + .3, s=.9))
    s.cam((0, -40, 40, 1.14), (a, 0, 50, 1.2), (s.D, 70, 50, 1.4))

    # in prison
    stone = cell()
    s = f.shot(3, 3)
    s.add(*stone)
    ruler = s.add(kavus(620, 826, s=1.16, seated=True, front=(20, -60), back=(-20, -56)))
    ruler.head.at["r"] = 13
    links = s.add(chain(8))
    links.at.update(x=700, y=826)
    man = s.add(soldier(330, 820, 1, s=1.05, seated=True, front=(30, -60)))
    man.head.at["r"] = 15
    wife = s.add(sudabeh(1700, 830, s=1.12, flip=-1, front=(66, -120), back=(54, -108)))
    bowl = extra(P("M-20 -8H20Q14 14 0 15Q-14 14 -20 -8Z", "#1f6f78", INK, 1.3) + P("M-20 -8H20", "none", "#cfe2ee", 4), 2, 10, size=1.6)
    wife.front.hand.add(bowl)
    wife.walk(0, s.D * .45, x=830)
    ruler.head.to(s.D * .4, .7, r=-4)
    kneel = s.add(sudabeh(830, 832, s=1.12, flip=-1, seated=True, front=(74, -100), back=(60, -90), o=0).show(s.D * .5, .3))
    kneel.front.hand.add(bowl)
    wife.hide(s.D * .5 + .05, .25)
    ruler.front.hold(s.D * .62, 74, -100, .6)
    kneel.lean(s.D * .62, 9, .6)
    s.add(Node(None, 720, 640, glow=[360, "#fff0b055"], o=0).to(s.D * .55, 1.2, o=1))
    s.cam((0, 60, 40, 1.12), (s.D, -70, 80, 1.44))

    # Iran without a king
    s = f.shot(4, 0, 2)
    s.add(sky("red"), drift(170, 1, 300, 14, c="#c98f8a", c2="#5a1a24"), far_hills([ROCK[1], ROCK[3]], 440, .35, 54), meadow(650, "#c9b48a", "#94835f", step=92))
    a = s.at(1)
    s.add(Node(more.house(590, 740, 190, 130) + more.house(820, 760, 170, 110), size=1), fire(700, 640, 150, 130, 7, 3, 28), fire(910, 660, 130, 110, 7, 5, 28), Node(None, 800, 620, glow=[480, "#f9803c55"]).swing("s", .05, .7))
    folk = [s.add(p) for p in (Person(700, 826, "#8a7a5a", None, "cap", "#f7f3ea", s=1.02, hatc="#5a3620"), lady(800, 836, 2, s=1), Person(890, 830, "#d9762b", None, "none", None, s=.64))]
    for i, p in enumerate(folk):
        p.front.hold(.3 + i * .2, 44, -200, .4)
        p.back.hold(.3 + i * .2, -40, -196, .4)
        p.swing("x", 12, 1.2, i * .3, .3, a)
    for k, (x0, fl) in enumerate(((-120, 1), (1720, -1))):
        for i in range(3):
            h = s.add(knight(x0 - fl * i * 130, 800 + i % 2 * 24, i + k, s=.58, flip=fl))
            pike = spear(210)
            h.front.hand.add(pike)
            h.front.hold(0, 100, -108, .1)
            aim(h.front, pike, 0, 60, .1)
            h.gallop(0, a, x=x0 + fl * (440 - i * 130), ease=OUT)
    folk[0].turn(a, -1)
    note = extra(more.scroll(0, 0), 0, 0, .5, size=1.2)
    post = s.add(Horse(1000, 852, .72, 1, "#e9e2d6", "#1f6f78", "#b9ada0", robe="#c98f28", trousers="#2b4fa0", hat="turban", o=0).show(a - .4, .4))
    post.front.hand.add(note)
    post.front.hold(a, 80, -210, .4)
    s.wash("#f6e6b4", (0, 0), (a - .3, 0), (a + .4, .12), (s.D, .12))
    post.gallop(a + .3, s.D - a, x=2100)
    s.add(thought(800, 300, Node(G(looks(-190, "leopard", "#7a3a1c", False, more.SK2, "#c4382f", 1.12), "translate(0 255)"), s=1.2, size=1.4), t=a, s=.95))
    s.cam((0, 0, 50, 1.14), (s.D, 40, 50, 1.22))

    # by sea
    s = f.shot(4, 2, 3)
    back, *fronts = sea(600)
    s.add(sky("dawn"), sun(1200, 190), drift(170, 1, 300, 14), back)
    small = [s.add(Boat(x, y, .5, sail=c)) for x, y, c in ((260, 640, "#f0c25a"), (900, 630, "#e39f8f"))]
    s.add(fronts[0])
    ship = s.add(Boat(-160, 740, .98, sail="#f3efe2"))
    ship.deck.add(rostam(-120, -30, s=.98), soldier(-200, -44, 1, s=.84), soldier(130, -36, 2, s=.84), soldier(195, -56, 3, s=.8))
    s.add(*fronts[1:])
    ship.to(0, s.D, LINEAR, x=760)
    for i, b in enumerate(small):
        b.to(0, s.D, LINEAR, x=b.at["x"] + 260)
    s.cam((0, -60, 0, 1.08), (s.D, 20, 30, 1.24))

    # three kings on elephants
    s = f.shot(4, 3, 5)
    s.add(sky("day"), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 64), meadow(650, *SAND, step=92))
    a = s.at(1)
    big, riders = [], []
    for i, (x, y, z, r_, c_, b_) in enumerate(((1130, 780, .86, "#7a559c", "#1f6f78", "#241914"), (1420, 800, .9, "#5b6b3a", "#c98f28", "#8d8478"), (930, 826, .95, "#2b4fa0", "#c4382f", "#4a3626"))):
        e = s.add(elephant(x + 500, y, z, -1, ("#c4382f", "#2b4fa0", "#d9762b")[i]))
        man = Person(-10, -172, r_, c_, "crown", b_, s=.92, seated=True, motif="#f0d078")
        e.hold.add(man)
        e.walk(0, 2, x=x)
        man.front.hold(1 + i * .2, 60, -170, .4).shake(1.6, a - 1, 12, .5)
        big.append(e)
        riders.append(man)
    hero = s.add(rakhsh(-260, 850, True, s=.84))
    hero.gallop(0, 2.6, x=400, ease=OUT)
    hero.front.hold(1, 60, -240, .5).shake(1.4, 2.6, 20, .4).hold(2.7, 126, -150, .2, IN)
    rope = P(cr([(0, 0), (90, -44), (200, -80), (330, -96)]), "none", "#5a3620", 5) + P(cr([(330, -110), (376, -122), (410, -96), (376, -74), (332, -82)], True), "none", "#5a3620", 5)
    line = s.add(Node(rope, 500, 595, sx=.05, o=0, size=1.1).to(2.75, .05, o=1).to(2.8, .35, OUT, sx=1))
    riders[2].front.hold(3.2, 30, -92, .2)
    riders[2].back.hold(3.2, 20, -88, .2)
    hero.gallop(3.7, .9, x=250)
    line.to(3.7, .25, x=450)
    riders[2].to(3.75, .02, o=0)
    falls = s.add(Person(935, 663, "#2b4fa0", "#c4382f", "crown", "#4a3626", s=.88, flip=-1, seated=True, motif="#f0d078", front=(30, -92), back=(20, -88), o=0))
    falls.to(3.72, .03, o=1).to(3.8, .8, IN, x=720, y=826)
    line.to(3.95, .25, o=0)
    s.add(later(dustcloud(720, 826, 200, n=26), 4.5))
    big[2].hold.to(3.8, .5, OUT, r=-8).to(4.6, .5, r=0)
    for e in (big[0], big[2]):
        e.to(a - .6, .3, sx=-e.now("sx"))
        e.walk(a - .3, 2.6, x=1900)
    riders[1].front.hold(a, 20, -96, .6)
    riders[1].head.to(a, .7, r=16)
    hero.front.hold(a - .5, 70, -200, .5)
    hero.gallop(a - .4, 1, x=420)
    falls.head.to(a - 1, .5, r=14)
    s.cam((0, 0, 50, 1.12), (2.6, 0, 50, 1.2), (a, 60, 40, 1.16), (s.D, 240, 20, 1.36))

    # free
    s = f.shot(4, 5, 5.45)
    s.add(*stone)
    s.nodes.insert(1, Node(P(archp(1240, 700, 240, 420), lg("#fff3c4", "#f0d078"), GOLD, 9), sx=1, o=0, depth=.9, size=.8).to(.3, .5, o=1))
    s.add(Node(None, 1360, 520, glow=[620, "#fff0b088"], o=0).to(.3, .6, o=1))
    ruler, wife = s.add(kavus(620, 826, front=(20, -100))), s.add(sudabeh(430, 830, s=1.1, front=(40, -120)))
    hero = s.add(rostam(1560, 836, s=1.18, flip=-1))
    hero.walk(.5, 1.3, x=950, pace=.4)
    ruler.front.hold(1, 40, -200, .4).hold(1.8, 86, -130, .5)
    ruler.back.hold(1, -40, -196, .4).hold(1.8, 60, -120, .5)
    hero.front.hold(1.8, 86, -130, .5)
    s.cam((0, 60, 40, 1.14), (s.D, 0, 60, 1.34))

    s = f.shot(4, 5.45)
    s.add(sky("dawn"), sun(1260, 180), drift(170, 1, 300, 12), far_hills(None, 430, .35, 74), meadow(650))
    s.add(extra(more.castle(1060, 740, 480, 380, more.BL, more.RD), size=.9, depth=.9), trees(("blossom", 140, 760, 380), ("cypress", 960, 750, 300)))
    line_ = [rakhsh(0, 852, True, s=.8), Horse(-290, 846, .76, 1, "#e9e2d6", "#c4382f", "#b9ada0", robe="#8a2433", trousers="#c98f28", hat="crown", beard="#4a3626", motif="#fff0c0"), Horse(-560, 846, .74, 1, "#8a5a3c", "#7a2a4a", "#3b2016", robe="#a8396b", trousers="#f0c25a", hat="diadem", female=True, motif="#fbf0dc")]
    foes = [s.add(knight(700 + i * 150, 780, i + 1, s=.44)) for i in range(4)]
    for h in foes:
        h.gallop(0, 3, x=h.at["x"] + 1300)
    for h in reversed(line_):
        s.add(h)
        h.gallop(0, 1.4, x=h.at["x"] + 560)
        h.step(1.5, s.D, x=h.at["x"] + 560 + 62 * s.D, period=1)
    line_[0].front.hand.add(later(blade(150, 1.1), 0, .01))
    line_[0].front.hold(0, 60, -240, .1).hold(2.4, 60, -100, .6)
    line_[0].front.hand.kids[-1].to(2.4, .3, o=0)
    line_[1].front.hold(2, 70, -210, .5).shake(2.6, s.D, 12, .7)
    folk = [s.add((lady if i % 2 else noble)(1130 + i * 100, 800 + i % 2 * 14, i, s=.94, flip=-1)) for i in range(4)]
    for i, p in enumerate(folk):
        p.front.hold(1 + i * .2, 46, -200, .5).shake(1.5, s.D, 13, .6)
    s.add(petals(800, 180, 1500, 50, o=0).to(2, .8, o=1))
    s.cam((0, 0, 50, 1.16), (s.D, -30, 50, 1.12))
    return f
