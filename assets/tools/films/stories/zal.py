"""Zal and the Simurgh."""
from sets import *
from puppets import *
from stage import Film
from cast import knight, lady, noble, soldier, spear

KEPT = {}


def once(make):
    """The same place in several shots is drawn only once."""
    def again(*a, **k):
        key = repr((make.__name__, a, k))
        if key not in KEPT:
            KEPT[key] = make(*a, **k)
        return KEPT[key]
    return again


def sam(x, y, **k):
    return Person(x, y, "#2b4fa0", "#8a2433", "helmet", k.pop("beard", "#4a3626"), motif="#e6bf73", **k)


def zal(x, y, **k):
    return Person(x, y, "#fbf0dc", None, "cap", None, motif="#c98f28", hatc="#fffdf6", hair="#fffdf6", **k)


def white_haired(x, y, **k):
    """The young man of the mountain: long white hair, a plain coat."""
    n = Person(x, y, "#c98f28", None, "none", None, female=True, hair="#fbfaf4", motif=None, **k)
    return n


def chick(x, y, c, seed):
    body = P(cr([(-24, 14), (-21, -22), (0, -40), (21, -24), (23, 14)], True), c, INK, 1.4) + "".join(P(f"M{-14 + i * 9} {-4 + (i % 2) * 7}q4 6 8 0", "none", "#5a3620", 1.1) for i in range(4))
    head = C(0, -10, 17, c, INK, 1.4) + C(5, -13, 3.6, "#fff", INK, 1) + C(6, -13, 1.7, "#111") + flame([(-4, -24), (-10, -38), (-22, -42)], 5)
    n = Node(body, x, y, size=1.5)
    h = Node(head, 2, -34, size=1.5).swing("r", 9, 1.9 + seed * .3, seed * .4)
    up = P("M10 -16L38 -26L16 -7Z", "#f6dc8b", INK, 1.2)
    low = P("M12 -8L32 -6L14 0Z", "#d9a93a", INK, 1.1)
    h.add(Node(low, r=0, size=1.5).swing("r", 9, .8 + seed * .1, seed * .3), Node(up, size=1.5).swing("r", -7, .8 + seed * .1, seed * .3))
    return n.add(h)


def nest(x, y, s=1, **k):
    import random
    r, o = random.Random(4), ""
    for i in range(110):
        o += P(f"M{r.uniform(-150, 110):.0f} {r.uniform(-6, 40):.0f}q34 {r.uniform(-16, 16):.0f} 72 {r.uniform(-14, 6):.0f}", "none", r.choice(["#7a4a2a", "#a8743f", "#5a3620"]), 3.6)
    chicks = [chick(-84, -22, "#e8923a", 1), chick(-28, -28, "#3f8a9a", 2), chick(30, -24, "#d8532f", 3)]
    n = Node(None, x, y, s=s, kids=chicks, **k)
    n.inside = Node(None)
    return n.add(n.inside, Node(o, size=1.3))


def infant(x, y, s=1, r=0, **k):
    n = Node(more.baby(0, 0), x, y, s=s, r=r, size=1.6, **k)
    return n.swing("r", 2.4, 1.3)


def peak(x=1000, y=250):
    """The high rock of the nest, on the right."""
    return ridge([(x - 330, 900), (x - 210, y + 330), (x - 90, y + 90), (x + 60, y), (x + 240, y + 40), (x + 420, y - 60), (x + 760, y - 120)], .9, 760, 120, [ROCK[0], ROCK[2], ROCK[1], ROCK[3]], 8)


def prince(x, y, **k):
    """Zal in the clothes of a hero, as in the film of Rudabeh."""
    return Person(x, y, "#fbf0dc", "#2f7a56", "diadem", None, **{"hair": "#fffdf6", "motif": "#c98f28", "s": 1.12, "front": (30, -108), "back": (-28, -102), **k})


def shah(x, y, **k):
    """King Manuchehr."""
    return Person(x, y, "#2f7a56", "#d9762b", "crown", "#6a5a4a", **{"motif": "#f0d078", "s": 1.12, "front": (56, -70), "back": (-54, -70), **k})


def nanny(x, y, **k):
    return Person(x, y, "#a8396b", None, "veil", female=True, **{"hatc": "#f7f3ea", "s": 1.12, "front": (54, -118), "back": (46, -100), "motif": None, "step": 14, **k})


def wise(x, y, n=0, **k):
    robe, coat, beard, hatc = [("#1a3277", None, "#f7f3ea", "#d9a93a"), ("#7a559c", "#e6bf73", "#8d8478", "#2f7a56"), ("#2f7a56", None, "#eceae2", "#f7f3ea")][n % 3]
    return Person(x, y, robe, coat, "turban", beard, **{"hatc": hatc, "motif": "#f6e7b0", "s": 1.06, "front": (34, -108), "back": (-28, -102), **k})


def tear(p, t, x=9, y=-18):
    drop = P("M0 -6Q5 2 0 6Q-5 2 0 -6Z", "#bfe0f0", "#4b7fa0", .8)
    p.head.add(Node(drop, x, y, o=0, size=2).to(t, .3, o=1).to(t + .3, 1.3, IN, y=y + 28).to(t + 1.5, .3, o=0))


def speaks(bird, *times):
    """The beak of the Simurgh moves."""
    beak = P("M284 -92C296 -92 304 -86 306 -76C296 -78 288 -82 280 -84Z", "#d9a93a", INK, 1.2)
    n = Node(G(beak, "translate(-282 90)"), 282, -90, size=1)
    for a, b in times:
        n.swing("r", 9, .5, 0, a, b)
    bird.hold.add(n)


def quill_(**k):
    return Node(G(feather([(0, 0), (40, -60), (30, -130), (70, -190)], [3, 11, 9, 0], "#d9762b", "#f6dc8b", 6), "rotate(20)"), wave=[7, .6, 2, 0, 1, 1], **k)


def cradle(x, y, **k):
    """A golden cradle that rocks, with the white-haired child."""
    legs = P("M-86 0Q0 26 86 0L80 -10Q0 14 -80 -10Z", GOLD, INK, 1.4) + P("M-70 -4L-78 -96M70 -4L78 -96", "none", INK, 10) + P("M-70 -4L-78 -96M70 -4L78 -96", "none", "#a8743f", 7)
    side = cloth(cr([(-84, -78), (84, -78), (70, -22), (0, -14), (-70, -22)], True), "#1f6f78", GOLD, 20)
    n = Node(legs, x, y, size=1.5, kids=[infant(-6, -84, .84, -4), Node(side, size=1.5)], **k)
    return n.swing("r", 2.4, 2.6)


def astrolabe():
    return Node(C(0, -8, 5, "none", GOLD, 3) + C(0, 20, 24, GOLD, INK, 1.6) + C(0, 20, 16, "#fbf0dc", INK, 1.1) + P("M-14 30L14 10M0 4V36", "none", "#7c1f2c", 2.4), size=1.8)


def hero_of_stars():
    """A rider with a sword, drawn with stars."""
    ways = [[(-150, 60), (-90, 10), (60, 6), (110, -50), (150, -74), (176, -46)], [(-90, 10), (-110, 80), (-90, 140)], [(-60, 12), (-54, 90), (-76, 150)], [(60, 6), (74, 84), (50, 146)], [(74, 0), (110, 70), (134, 130)], [(-10, 6), (-4, -90), (-4, -128)], [(-4, -84), (52, -112), (96, -178)]]
    o = "".join(P("M" + "L".join(f"{a} {b}" for a, b in w), "none", "#c9d8ff", 1.6, .7) for w in ways)
    return o + "".join(flower(a, b, 9, "#f6e7b0", "#fff", 5) for w in ways for a, b in w) + C(-4, -148, 15, "none", "#c9d8ff", 1.6)


sky, far_hills, meadow, trees, hall, ridge, peak = map(once, (sky, far_hills, meadow, trees, hall, ridge, peak))
RANGE = [ROCK[2], ROCK[4], ROCK[0]]


def film():
    f = Film("zal", "#1a3277")
    KEPT.clear()
    room = lambda: hall(560, night=False)

    def bedroom(s, shut=True):
        """Sam asleep in his chamber at night."""
        s.add(*hall(560, a="#2b4fa0", b="#7a559c", bg="#c9c3e6", night=True, windows=(150, 1450)))
        bed = P("M-300 0V-70H300V0Z", "#7a3b22", INK, 1.8) + cloth("M-310 -70H310V-30H-310Z", "#c4382f", GOLD, 20) + P(cr([(-300, -72), (-292, -118), (-210, -124), (-196, -76)], True), "#fbf6ea", INK, 1.5)
        cover = lambda x: Node(cloth(cr([(-176, 30), (-160, -46), (-40, -58), (120, -52), (258, -30), (262, 40), (0, 48)], True), "#1f6f78", "#e6bf73", 20), x, 744).swing("sy", .025, 3)
        s.add(Node(bed, 640, 790))
        if shut:
            sleeper = Person(0, 0, "#2b4fa0", None, "turban", "#eceae2", s=1.04, front=(20, -110), back=(-10, -110), hatc="#1f6f78")
            sleeper.head.shut(0)
            s.add(Node(None, 668, 716, r=-90, kids=[sleeper]).swing("sy", .012, 3))
        else:
            sleeper = s.add(Person(520, 740, "#2b4fa0", None, "turban", "#eceae2", s=1.12, seated=True, front=(50, -70), back=(-40, -70), hatc="#1f6f78"))
        s.add(cover(676 if shut else 700), candle(270, 800, .95))
        return sleeper

    def mist(t):
        """Where a dream appears."""
        return Node(None, 1120, 470, o=0, kids=[Node(None, glow=[430, "#a9c8ff66"]).swing("s", .06, 3), Node(cloud(-60, 250, 1.6, 1, "#eef0fb", "#8f9fd0"), size=1.4).swing("x", 16, 8), Node(cloud(150, 290, 1.3, -1, "#eef0fb", "#8f9fd0"), size=1.4).swing("x", -14, 7)]).to(t, 1.4 if t else .01, o=1)

    # 1 a hero without a child
    s = f.shot(0, 0, 1)
    s.add(*room())
    s.add(rug(800, 610, 1000, 230))
    s.add(seat(800, 742, "#1f6f78", s=1.1))
    hero = s.add(sam(800, 700, seated=True, s=1.12, front=(56, -70), back=(-54, -70)))
    s.add(Person(330, 772, "#2f7a56", "#e6bf73", "turban", "#241914", s=1.02, front=(30, -108), back=(-26, -104)))
    dad = s.add(Person(1330, 800, "#7a559c", "#f0c25a", "turban", "#241914", s=1.06, flip=-1, front=(40, -100), back=(30, -90)))
    child = s.add(Person(930, 812, "#d9762b", None, "cap", None, s=.62, hatc="#c4382f"))
    child.walk(.3, 1.7, x=1235, pace=.3)
    child.front.hold(1, 60, -200, .4)
    child.back.hold(1, -40, -200, .4)
    dad.lean(1, 16, .7)
    dad.front.hold(1, 84, -80, .6)
    hero.head.to(.6, .6, r=6)
    hero.nod(2.4, 15, .8, back=False)
    hero.front.hold(2.6, 30, -140, .8)
    s.cam((0, 60, 40, 1.08), (s.D, 20, 70, 1.32))

    # the white-haired baby
    s = f.shot(0, 1, 2)
    s.add(*hall(560, a="#a8396b", b="#1f6f78", bg="#f6e7cc"))
    s.add(curtain(-60, 1), curtain(1660, -1), rug(800, 610, 1000, 230, "#14504f", "#7a2a4a"))
    a = 3
    s.add(extra(P(cr([(-150, 0), (-160, -40), (-100, -60), (100, -60), (160, -40), (150, 0)], True), "#c4382f", INK, 1.8) + P("M-150 -20Q0 4 150 -20", "none", GOLD, 4), 800, 800, 1.1))
    mother = s.add(Person(800, 778, "#d9762b", "#f0c25a", "diadem", female=True, s=1.14, seated=True, front=(50, -92), back=(40, -72), motif="#fbf0dc", step=14))
    child = infant(4, 2, .8)
    mother.front.hand.add(child)
    mother.nod(.6, 13, .8)
    mother.hold.swing("r", 1.6, 2.6)
    women = [s.add(lady(x, 806, n, s=1.02, flip=fl)) for x, n, fl in ((480, 1, 1), (1120, 2, -1), (1250, 4, -1))]
    nurse = s.add(nanny(380, 822, s=1.08, front=(30, -108), back=(-26, -102)))
    women[0].front.hold(.6, 60, -190, .6).hold(a + .2, 16, -148, .5)
    nurse.walk(.3, 1.2, x=600)
    nurse.lean(a, 9, .7)
    nurse.front.hold(a + .3, 92, -130, .7)
    women[1].walk(a - .6, .8, x=1030)
    women[1].lean(a + .3, 9, .6)
    women[1].front.hold(a + .8, 14, -150, .5)
    women[2].head.to(a + .6, .5, r=8)
    women[2].front.hold(a + 1, 14, -146, .6)
    mother.head.to(a + 1.2, .8, r=16)
    s.add(Node(None, 905, 660, o=0, glow=[170, "#fffbe088"]).to(a, 1, o=1).swing("s", .06, 2))
    s.cam((0, 0, 40, 1.1), (a, 20, 90, 1.4), (s.D, 60, 150, 1.9))

    # nobody dares; the nurse does
    s = f.shot(0, 2, 4)
    s.add(*hall(560, a="#7a559c", b="#d9762b", night=True))
    s.add(rug(800, 610, 1000, 230, "#14504f", "#7c1f2c"))
    s.add(seat(1040, 742, "#1f6f78", s=1.1), candle(760, 640, .9), candle(1310, 640, .9))
    hero = s.add(sam(1040, 700, seated=True, s=1.12, flip=-1, front=(60, -76), back=(-50, -70)))
    folk = [s.add(Person(x, 780 + (i % 2) * 22, c, d, h, b, s=1.04, front=(34, -106), back=(-26, -100), female=h == "veil", hatc=q)) for i, (x, c, d, h, b, q) in enumerate(((300, "#2f7a56", None, "turban", "#8d8478", "#c4382f"), (420, "#d9762b", "#1f6f78", "turban", None, "#2b4fa0"), (540, "#2b4fa0", None, "veil", None, "#f7f3ea")))]
    a = s.at(1)
    folk[1].turn(.2, -1)
    folk[0].talk((.5, a - .6))
    folk[1].front.hold(.6, 20, -142, .5)
    folk[2].nod(1, 10, .5, back=False)
    hero.head.to(.8, .5, r=-6)
    hero.front.hold(1, 90, -130, .6).hold(a, 60, -76, .7)
    for m in folk:
        m.nod(1.7, 14, .4, back=False)
    nurse = s.add(nanny(-20, 826, front=(30, -108), back=(-26, -102)))
    nurse.walk(a - .5, s.D - a + .2, x=720, pace=.5)
    for i, m in enumerate(folk):
        m.head.to(a + .8 + i * .5, .4, r=-5)
        m.turn(a + 1 + i * .5, 1)
    s.cam((0, -120, 40, 1.12), (a, -60, 50, 1.14), (s.D, 40, 70, 1.3))

    # you have a son
    s = f.shot(0, 4)
    s.add(*hall(560, a="#7a559c", b="#d9762b", night=True))
    s.add(rug(800, 610, 1000, 230, "#14504f", "#7c1f2c"))
    s.add(seat(1000, 742, "#1f6f78", s=1.1), candle(1310, 640, .9), candle(540, 640, .9))
    a = s.at(1)
    hero = s.add(sam(1000, 700, seated=True, s=1.12, flip=-1, front=(60, -76), back=(-50, -70)))
    up = s.add(sam(920, 806, s=1.12, flip=-1, front=(60, -130), o=0))
    nurse = s.add(nanny(690, 812, front=(40, -112), back=(-26, -102)))
    nurse.lean(0, 8, .4).lean(.8, 0, .5)
    nurse.talk((.3, a - .2), (a + .2, s.D - .5))
    nurse.front.hold(.6, 80, -160, .6).hold(a, 22, -230, .6).hold(s.D - 1.2, 40, -112, .6)  # her own head: his hair
    hero.head.to(.8, .4, r=-7)
    hero.hide(a - .5, .2)
    up.show(a - .6, .2)
    up.front.hold(a - .3, 92, -160, .5).hold(a + 1.4, 34, -106, .9)
    up.back.hold(a - .3, -60, -160, .5).hold(a + 1.4, -28, -100, .9)
    up.nod(a + 1.6, 14, .8, back=False)
    s.cam((0, 20, 60, 1.3), (s.D, 20, 90, 1.62))

    # 2 the shame
    s = f.shot(1, 0, 1)
    s.add(*hall(560, a="#a8396b", b="#1f6f78", bg="#f6e7cc"))
    s.add(curtain(1660, -1), rug(800, 610, 1000, 230, "#14504f", "#7a2a4a"))
    q = s.D
    s.add(lady(1180, 790, 2, s=1.02, flip=-1), lady(1310, 800, 4, s=1.02, flip=-1))
    nurse = s.add(nanny(1050, 806, flip=-1, front=(30, -108), back=(-26, -102)))
    hero = s.add(sam(120, 812, s=1.14, front=(34, -108), back=(-28, -102)))
    s.add(cradle(850, 826))
    hero.walk(0, 2, x=680, pace=.5)
    hero.lean(2, 13, .7).lean(3.6, -7, .4)
    hero.front.hold(2.2, 90, -110, .6).hold(3.6, 76, -170, .4).hold(4.6, 20, -168, .7)
    hero.back.hold(4.7, 6, -164, .7)
    hero.walk(3.7, .8, x=590, pace=.4)
    hero.nod(4.8, 16, .7, back=False)
    laugh = [Node(G(looks(-190, h, b, False, "#f6d9bd", c, 1.12), "translate(0 255)"), x * 1.25, y - 26, s=1.02, size=1.2).swing("y", 5, .5, i * .3).swing("r", 7, .7, i * .4) for i, (x, y, h, b, c) in enumerate(((-86, 10, "turban", "#241914", "#c4382f"), (0, -14, "cap", None, "#2f7a56"), (88, 10, "turban", "#8d8478", "#2b4fa0")))]
    s.add(thought(400, 330, *laugh, t=q - 3.2, s=1, light="#c46a8a66"))
    nurse.front.hold(3.8, 16, -146, .6)
    s.cam((0, -40, 40, 1.12), (3, 0, 60, 1.28), (q, -100, 50, 1.34))

    # left on the mountain
    s = f.shot(1, 1)
    s.add(sky("gold"), sun(330, 200), drift(180, 1.1, 560, 9), drift(130, .8, 60, 11), far_hills(RANGE, 470, .4, 3))
    s.add(ridge([(-240, 720), (100, 640), (420, 690), (760, 640), (1080, 690), (1500, 600), (1860, 650)], .95, 420, 120, [ROCK[1], ROCK[3], ROCK[0], ROCK[2]], 6))
    c = s.D * .4
    b = infant(690, 640, .9)
    s.add(b)
    man = s.add(soldier(560, 706, 4, s=1, front=(76, -40), back=(60, -40), hat="cap", hatc="#7a4a2a", motif=None))
    man.lean(0, 22, .1).lean(c, 0, .7)
    man.front.hold(c, 34, -106, .7)
    man.back.hold(c, -28, -100, .7)
    man.nod(.2, 12, .3, back=False)
    man.turn(c + .7, -1)
    man.walk(c + 1, s.D - c, x=300, y=720, pace=.5)
    s.add(Node(None, 690, 600, dust=dict(n=5, box=[50, -10, 80, 10], vy=34, life=1.7, size=[2, 3.2], colors=["#9cc6ea"])))
    s.cam((0, -100, 110, 1.4), (s.D, -120, 100, 1.2))

    # 3 alone on the rocks; the Simurgh comes
    s = f.shot(2, 0, 1.5)
    s.add(sky("gold"), sun(330, 200))
    s.add(drift(180, 1.1, 560, 9), drift(300, .7, 1000, 14, -1), drift(130, .8, 60, 11))
    s.add(far_hills(RANGE, 470, .4, 3))
    s.add(ridge([(-240, 720), (100, 640), (420, 690), (760, 640), (1080, 690), (1500, 600), (1860, 650)], .95, 420, 120, [ROCK[1], ROCK[3], ROCK[0], ROCK[2]], 6))
    b = infant(690, 640, .9)
    b.swing("y", 2.5, .55, 0)
    s.add(b)
    s.add(Node(None, 690, 600, dust=dict(n=5, box=[50, -10, 80, 10], vy=34, life=1.7, size=[2, 3.2], colors=["#9cc6ea"])))
    bird = s.add(Simurgh(1900, 60, .34, -1, over=True))
    bird.fly(0, s.D + 1)
    a = s.at(1) - 1
    c = a + 2.2
    bird.to(a, 2.4, SOFT, x=1230, y=250, s=.5).to(c, 3, SOFT, x=1010, y=400, s=.66, r=-6)
    bird.hold.to(c + .6, 1.4, r=9)
    s.cam((0, -140, 170, 1.7), (a, -100, 130, 1.45), (a + 2.4, 20, 10, 1.02), (s.D, 20, 30, 1.08))

    # she carries him to the nest
    s = f.shot(2, 1.5, 3)
    s.add(sky("gold"), drift(260, 1.2, 200, 26), drift(420, .8, 900, 34, -1), drift(120, .9, 1200, 20))
    s.add(far_hills(RANGE, 700, .5, 9))
    s.add(peak(1190, 330))
    s.add(nest(1250, 330, 1.05))
    bird = s.add(Simurgh(200, 760, .66, 1, r=-14, over=True))
    bird.fly(0, s.D + 1, 1.25, 20)
    bird.claws.add(infant(0, 32, 1, -6))
    bird.to(0, s.D + .4, SOFT, x=860, y=300, r=-5)
    s.cam((0, -120, 80, 1.1), (s.D, 80, -40, 1.12))

    # love in her heart
    s = f.shot(2, 3, 4)
    s.add(sky("dusk"), drift(190, 1, 240, 7), drift(320, .7, 640, 9, -1))
    s.add(far_hills(RANGE, 700, .5, 9))
    s.add(peak(820, 520))
    n = nest(980, 560, 1.5)
    n.inside.add(infant(-34, -10, .8, -4))
    s.add(n)
    bird = s.add(Simurgh(520, 520, .8, 1))
    bird.fold(0, .01)
    bird.hold.to(.3, 1.4, r=11)
    for k in range(2):
        s.add(Node(None, 800, 470, dust=dict(n=3, box=[-6, 0, 12, 10], vy=60, life=2.3, size=[3, 5], colors=["#9cc6ea", "#cfe6f7"], **{"from": .8, "to": 4})))
    s.add(Node(None, 930, 500, o=0, glow=[330, "#f9c46055"]).to(s.at(0), 2.2, o=1).swing("s", .05, 2.6))
    s.add(petals(900, 300, 1400, 22))
    s.cam((0, 60, 60, 1.16), (s.D, 120, 100, 1.42))

    # he grows, and learns to speak
    s = f.shot(2, 4)
    s.add(sky("dawn"), sun(330, 230), drift(190, 1, 540, 9), drift(320, .7, 100, 9, -1), far_hills(RANGE, 700, .5, 9))
    s.add(peak(620, 600))
    s.add(nest(1290, 560, 1.05))
    bird = s.add(Simurgh(430, 510, .74, 1))
    bird.fold(0, .01)
    boy = s.add(white_haired(900, 764, s=.82, flip=-1, front=(30, -108), back=(-28, -100)))
    speaks(bird, (.2, s.D * .42))
    bird.hold.to(.2, .7, r=8).to(s.D * .45, .6, r=3)
    c = s.D * .45
    boy.head.to(.2, .5, r=-8)
    boy.talk((c, s.D - .4))
    boy.front.hold(c, 58, -214, .5)
    boy.back.hold(c + .5, -58, -190, .5)
    boy.swing("y", -10, .7, 0, c + .6, s.D)
    s.cam((0, -60, 70, 1.24), (s.D, -40, 90, 1.5))

    # 4 travellers
    s = f.shot(3, 0, 1)
    s.add(sky("day"), sun(1330, 170), drift(160, 1, 300, 12), drift(250, .8, 900, 9, -1))
    s.add(far_hills(None, 400, .35, 21))
    s.add(ridge([(560, 900), (680, 560), (820, 400), (960, 360), (1130, 380), (1330, 300), (1860, 260)], .7, 620, 118, [ROCK[0], ROCK[2], ROCK[4]], 7))
    young = s.add(white_haired(1010, 372, s=.62, flip=-1, front=(36, -96), back=(-30, -90), depth=.7))
    young.front.hold(3.4, 84, -190, .7).shake(4.1, 6.4, 11, .6)
    s.add(meadow(700, *SAND, step=88))
    men = []
    for i, (x, c, d) in enumerate(((-60, "#2f7a56", "#e6bf73"), (-210, "#d9762b", None))):
        h = s.add(Horse(x, 850 - i * 26, .56, 1, "#8a5a3c" if i == 0 else "#c9b9a0", "#2b4fa0" if i else "#c4382f", "#3b2016" if i == 0 else "#8d7d68", robe=c, hat="turban", beard="#241914", front=(92, -120), motif=None))
        h.step(0, 4.4, x=x + 560)
        men.append(h)
    men[0].front.hold(4.2, 104, -210, .6)
    men[0].head.to(4.2, .5, r=-12)
    men[1].head.to(4.7, .5, r=-14)
    men[0].head.talk((4.6, s.D))
    s.cam((0, -140, 60, 1.12), (3.4, -60, 20, 1.06), (s.D, 40, -10, 1.18))

    # the first dream: a rider from India
    s = f.shot(3, 1)
    bedroom(s)
    s.wash("#101f52", (0, .1), (.8, .36))
    m = mist(.5)
    ride = Horse(260, 232, .74, -1, "#f3efe2", "#8fa3d6", "#c9d3ee", robe="#c9d3ee", trousers="#8fa3d6", hat="turban", beard="#f7f3ea", hatc="#8fa3d6", motif="#8fa3d6", front=(98, -150))
    ride.gallop(.5, 2, x=10)
    ride.front.hold(2.4, 96, -200, .5).shake(2.8, s.D - .6, 9, .6)
    ride.head.talk((s.D * .5, s.D - .4))
    s.add(m.add(ride))
    s.cam((0, -40, 80, 1.24), (s.D, 110, 40, 1.24))

    # 5 the second dream
    def dream(s, t):
        m = mist(t)
        heights = Node(rocks([(-330, 210), (-230, 60), (-120, 120), (0, -10), (130, 90), (250, 20), (340, 200)], 150, 90, more.NIGHT, 3), size=1)
        man = Person(-10, 270, "#f3efe2", "#c9d3ee", "turban", "#f7f3ea", s=1.32, flip=-1, hatc="#8fa3d6", front=(44, -106), back=(-32, -100), motif="#8fa3d6")
        man.swing("y", 5, 4)
        m.kids[1:1] = [heights, flag(170, 120, 300, "#8fa3d6", 1, 90)]
        s.add(m.add(man))
        return m, man
    s = f.shot(4, 0, 1)
    bedroom(s)
    a = 2.4
    s.wash("#101f52", (0, .2), (a - 1, .3), (a + .6, .42))
    _, man = dream(s, a - 1.5)
    man.talk((a + .7, s.D - .2))
    man.front.hold(a + .8, 96, -150, .7)
    s.cam((0, -80, 90, 1.3), (a, 0, 60, 1.12), (s.D, 70, 40, 1.2))

    # a better parent than you
    s = f.shot(4, 1)
    bedroom(s)
    b = s.at(1)
    s.wash("#101f52", (0, .42), (s.D, .5))
    m, man = dream(s, 0)
    man.talk((0, s.D - .3))
    man.front.hold(.2, 22, -156, .5).hold(b, 90, -200, .6)
    man.to(b - .2, .8, x=130)
    bird = Simurgh(-170, 60, .36)
    bird.fold(0, .01)
    bird.hold.to(b + .6, 1, r=10)
    m.add(Node(None, 0, 0, o=0, kids=[Node(None, -150, 70, glow=[210, "#ffd97a77"]), bird, infant(-20, 130, .5)]).to(b, .8, o=1))
    s.cam((0, 250, -10, 1.45), (s.D, 210, 10, 1.62))

    # 6 the father at the foot of the mountain
    s = f.shot(5, 0, 1)
    s.add(sky("dawn"), drift(170, 1, 500, 9), drift(90, .7, 1000, 12, -1))
    s.add(far_hills(RANGE, 470, .4, 3))
    s.add(peak(960, 160))
    s.add(nest(1130, 150, .55, depth=.9))
    s.add(meadow(700))
    s.add(trees(("cypress", 120, 760, 300), ("blossom", 330, 770, 260)))
    father = sam(-80, 830, s=1.05, beard="#e9e6de")
    s.add(father)
    a = 2.5
    father.walk(0, a - .8, x=520)
    father.head.to(.7, .7, r=-16).to(a - .7, .4, r=0)
    kneel = sam(530, 836, s=1.05, beard="#e9e6de", seated=True, front=(40, -120), back=(30, -110), o=0)
    s.add(kneel)
    father.hide(a - .2, .14)
    kneel.show(a - .3, .14)
    kneel.nod(a + .2, 16, .9, back=False)
    kneel.lean(a + .2, 9, .9)
    kneel.talk((a + .8, s.D))
    s.cam((0, -60, 80, 1.1), (a - .5, -60, 0, 1.02), (s.D, -190, 130, 1.42))

    # your father has come
    s = f.shot(5, 1, 4)
    s.add(sky("gold"), sun(260, 180), drift(150, .9, 420, 8), drift(290, .7, 120, 10, -1))
    s.add(far_hills(RANGE, 700, .5, 9))
    s.add(peak(760, 560))
    s.add(nest(1310, 520, 1.05))
    bird = s.add(Simurgh(520, 480, .74, 1))
    bird.fold(0, .01)
    young = s.add(white_haired(1180, 726, s=1.12, front=(30, -110), back=(-30, -96)))
    a, b, c = s.at(1), s.at(1) + 1.2, s.at(2)
    bird.hold.to(.1, .8, r=15).to(a - .4, .7, r=5).to(c, .8, r=2)  # she looks down, and up again
    speaks(bird, (a, c - .2))
    young.turn(a - .5, -1)
    young.walk(a, 1, x=1020, y=742)
    young.front.hold(b, 40, -140, .6).hold(c, 16, -168, .7).hold(c + 1.6, 92, -170, .7)
    young.nod(c, 14, .7)
    young.talk((c + .4, s.D - .3))
    young.back.hold(c + 1.8, -60, -170, .7)
    tear(young, c + .3)
    tear(young, c + 2.2)
    s.cam((0, -60, 90, 1.2), (a, 20, 40, 1.12), (c, 60, 50, 1.26), (s.D, 100, 70, 1.5))

    # the feather
    s = f.shot(5, 4)
    s.add(sky("dusk"), twinkle(16), drift(190, 1, 240, 7), drift(320, .7, 900, 9, -1))
    s.add(far_hills(RANGE, 700, .5, 9))
    s.add(peak(620, 600))
    bird = s.add(Simurgh(1240, 520, .86, -1))
    bird.fold(0, .01)
    a, b = s.at(1), s.at(1) + 3
    young = s.add(white_haired(690, 768, s=1.18, front=(60, -140), back=(-30, -96)))
    quill = quill_(x=960, y=520, s=.95, r=70, o=0)
    quill.to(.1, .3, o=1).to(.5, 1.5, x=752, y=608, r=0)
    s.add(Node(None, 960, 490, o=0, glow=[190, "#ffd97a99"]).to(.1, .3, o=1).to(.5, 1.5, x=790, y=520).swing("s", .12, 1.1), quill)
    speaks(bird, (a, s.D - .5))
    bird.hold.to(.1, .6, r=9).to(a, .8, r=4).to(b, .8, r=11)
    young.head.to(a, .5, r=-6).to(b + .5, .6, r=12)
    young.back.hold(b + .3, 40, -128, .7)
    burning = [quill_(x=-6, y=64, s=.62), fire(14, 84, 74, 170, 7, 3, 40), sparks(10, 10, 60, 180, 16)]
    s.add(thought(440, 330, *burning, t=a, s=.95, light="#f9a84c77").to(b + .3, .7, o=0))
    s.add(petals(800, 260, 1500, 12))
    s.cam((0, 40, 60, 1.16), (a, 0, 60, 1.22), (s.D, 10, 100, 1.5))

    # 7 through the clouds
    s = f.shot(6, 0, 1)
    s.add(sky("dawn"), sun(1220, 230, 1.2), drift(150, 1, 200, -30), drift(260, .8, 1000, -40, -1))
    s.add(far_hills(RANGE, 700, .5, 9))
    s.add(drift(560, 1.5, 1500, -120, depth=.9), drift(690, 1.9, 700, -150, -1, depth=1))
    bird = s.add(Simurgh(330, 250, .86, 1, over=True))
    young = white_haired(6, 292, s=1.22, front=(18, -286), back=(-8, -286))
    for i, foot in enumerate(young.shoes):
        foot.swing("x", 5, 1.3, i * .5)
    young.swing("r", 5, 1.7)
    bird.claws.add(young)
    bird.fly(0, s.D + 1, 1.3, 19)
    bird.to(0, s.D + .6, SOFT, x=1010, y=330)
    s.add(drift(820, 2, 1300, -170, depth=1.1), drift(850, 1.7, 300, -190, -1, depth=1.1))
    s.cam((0, -80, 20, 1.06), (s.D, 60, 50, 1.12))

    # queen of the birds
    s = f.shot(6, 1, 2)
    s.add(sky("dawn"), drift(170, 1, 300, 9), drift(260, .8, 1000, 9, -1))
    s.add(far_hills(None, 400, .35, 21), meadow(660))
    s.add(trees(("cypress", 160, 730, 320), ("blossom", 1380, 730, 330), ("cypress", 1530, 730, 260)))
    a, c = 1, 2
    men = [s.add(soldier(130 + i * 105, 770 + i % 2 * 16, i, s=.88)) for i in range(3)]
    father = s.add(sam(560, 830, s=1.12, beard="#e9e6de", front=(36, -104)))
    young = white_haired(1010, 580, s=1.12, flip=-1, front=(14, -240), back=(-8, -240))
    bird = s.add(Simurgh(1090, 170, .7, -1, over=True))
    s.add(young)
    bird.fly(0, s.D + 3, 1.4, 19)
    young.to(0, 1.2, OUT, y=830)
    young.front.hold(1, 34, -104, .6)
    young.back.hold(1, -30, -98, .6)
    bird.to(0, 1.2, OUT, y=330).to(1.3, 1, x=1150, y=290).to(c, s.D - c + 1.5, IN, x=1500, y=-420, s=.36)
    father.lean(.9, 24, .7).lean(a + 1, 6, .7)
    father.front.hold(.9, 30, -130, .6).hold(a + .8, 80, -180, .7)
    father.nod(1, 14, .5, back=False)
    father.head.to(a + .8, .6, r=-12)
    for i, m in enumerate(men):
        m.lean(1 + i * .1, 12, .6).lean(a + 1.2, 0, .6)
        m.head.to(c + .3 + i * .2, .5, r=-13)
    young.turn(c - .3, 1)
    young.head.to(c, .6, r=-15)
    young.front.hold(c + .3, 60, -230, .6).shake(c + 1, s.D, 9, .7)
    tear(young, c + .4)
    s.cam((0, 40, -30, 1.04), (a, 20, 20, 1.12), (c, 60, 20, 1.12), (s.D, 110, -40, 1.12))

    # father and son
    s = f.shot(6, 2)
    s.add(sky("dawn"), sun(330, 200), drift(170, 1, 800, 9))
    s.add(far_hills(None, 400, .35, 21), meadow(660))
    s.add(trees(("cypress", 160, 730, 320), ("blossom", 1380, 730, 330), ("cypress", 1530, 730, 260)))
    b = s.at(1)
    men = [s.add(soldier(x, 772, i, s=.88, flip=fl)) for i, (x, fl) in enumerate(((330, 1), (440, 1), (1190, -1), (1300, -1)))]
    father = s.add(sam(680, 830, s=1.12, beard="#e9e6de", front=(36, -104)))
    young = s.add(white_haired(960, 830, s=1.12, flip=-1, front=(34, -104), back=(-30, -98)))
    father.lean(.2, 10).nod(.3, 14, .7)
    father.talk((.4, b - 1.2))
    father.front.hold(.4, 20, -150, .7).hold(2, 90, -140, .7)
    young.walk(1.6, 1, x=880, pace=.4)
    young.front.hold(2.4, 78, -138, .7)
    father.lean(2.6, 0)
    tear(father, 1)
    new = s.add(prince(880, 830, flip=-1, front=(78, -138), o=0))
    q = b - .7
    s.add(Node(None, 880, 660, glow=[260, "#fff6c0cc"], o=0).to(q - .3, .3, o=1).to(q + .3, .8, o=0))
    young.hide(q + .05, .25)
    new.show(q, .25)
    new.front.hold(q + .8, 60, -200, .5)
    for i, m in enumerate(men):
        m.front.hold(q + .5 + i * .1, 50, -236, .4)
        m.swing("y", -9, .55, i * .23, q + .8, s.D)
    s.add(petals(800, 260, 1700, 40, over=True))
    s.cam((0, -40, 40, 1.15), (q, 0, 90, 1.5), (s.D, 0, 60, 1.24))

    # 8 before King Manuchehr
    s = f.shot(7, 0, .42)
    s.add(*hall(560, a="#2f7a56", b="#d9762b", bg="#fbf0dc"))
    s.add(rug(800, 610, 1100, 230, "#1a3277", "#7c1f2c"), seat(1080, 742, "#8a2433", s=1.16))
    a, b = 1.5, 2.3
    lord = s.add(shah(1080, 698, seated=True, flip=-1))
    for x, n, fl in ((330, 3, 1), (450, 0, 1), (1300, 4, -1), (1410, 1, -1)):
        m = s.add(noble(x, 768, n, s=.98, flip=fl))
        m.head.to(1.4 + n * .2, .4, r=6)
        m.front.hold(a + n * .15, 20 if n % 2 else 60, -150, .6)
    father, young = s.add(sam(150, 806, s=1.12, beard="#e9e6de")), s.add(prince(330, 822))
    father.walk(0, a - .3, x=600, pace=.5)
    young.walk(0, a - .3, x=790, pace=.5)
    father.lean(a - .2, 12, .5).lean(a + 1.2, 0, .6)
    young.lean(a - .1, 14, .5).lean(a + 1.2, 0, .6)
    lord.lean(a, 9, .7)
    lord.front.hold(a + .2, 92, -160, .7).hold(b + .2, 98, -120, .5)
    lord.head.to(a + .2, .5, r=-5)
    lord.talk((b, s.D - .4))
    father.front.hold(b + .7, 22, -140, .6)
    father.nod(b + .8, 12, .5)
    s.cam((0, -60, 40, 1.1), (a, 20, 50, 1.2), (s.D, 90, 80, 1.5))

    # the stars
    s = f.shot(7, .42, 1)
    s.add(sky("night"), twinkle(40), drift(330, .9, 200, 7, c="#8fa3d6", c2="#2b4fa0"))
    s.add(far_hills(more.NIGHT, 520, .4, 21))
    wall = rect(L, 640, WIDE, 80, "#d9d3ee", INK, 1.8) + tiles(L, 640, WIDE, 80, "#2b4fa0", "#7a559c", "#e9e2f3", 32) + rect(L, 628, WIDE, 18, GOLD, INK, 1.4)
    s.add(Node(wall, depth=.95, size=.8), Node(rect(L, 718, WIDE, 400, "#b9a9c9", INK, 1.4) + "".join(P(f"M{x} 718L{(x - 800) * 1.6 + 800:.0f} 1000", "none", "#8f7fa8", 1.6) for x in range(-200, 1900, 100)), size=.6))
    s.add(Node(None, 1060, 290, o=0, depth=.5, kids=[Node(None, glow=[300, "#c9d8ff44"]).swing("s", .06, 2.4), Node(hero_of_stars(), size=1.3)]).to(.8, 1.8, o=1))
    one, two = s.add(wise(430, 826, 0, s=1.14)), s.add(wise(640, 832, 1, s=1.12))
    lord = s.add(shah(1230, 826, flip=-1, front=(34, -108), back=(-28, -102)))
    one.front.hand.add(astrolabe())
    one.front.hold(.2, 70, -230, .6)
    two.front.hold(.9, 84, -216, .6)
    two.talk((1, s.D - .5))
    for m in (one, two, lord):
        m.head.to(.5, .6, r=-13)
    lord.front.hold(2.2, 20, -140, .7)
    s.cam((0, -60, 20, 1.1), (s.D, 20, 0, 1.22))

    # the farewell
    s = f.shot(7, 1, 3)
    s.add(sky("gold"), sun(1300, 200), drift(170, 1, 300, 10))
    s.add(far_hills(None, 400, .35, 21), meadow(660))
    s.add(extra(more.castle(-60, 730, 460, 430, more.TE, more.OR, win=((10, 570, 100, 150, ""), (240, 570, 100, 150, ""))), size=1, depth=.9))
    a = s.at(1)
    for i in range(4):
        h = s.add(knight(1010 + i * 150, 770 - i % 2 * 24, i, s=.56))
        h.front.hand.add(spear(220))
        h.step(a + 1.6, 6, x=h.at["x"] + 420, period=1)
        h.head.to(.5 + i * .3, .4, r=-6)
    s.add(flag(1390, 790, 340, "#c4382f", seed=2))
    horse = s.add(Horse(1080, 846, .78, 1, "#e9e2d6", "#2b4fa0", "#b9ada0"))
    father = s.add(sam(930, 832, s=1.14, flip=-1, beard="#e9e6de", front=(34, -108), back=(-28, -102)))
    young = s.add(prince(560, 832))
    young.walk(0, 1.3, x=690, pace=.45)
    father.front.hold(.4, 84, -180, .6)
    father.talk((.3, a + 1.2))
    father.back.hold(a - .2, -70, -170, .6).hold(a + 1.5, 60, -150, .6)
    father.walk(a + 1.3, .8, x=800, pace=.4)
    father.front.hold(a + 1.5, 88, -160, .6)
    young.front.hold(a + 1.6, 86, -128, .6)
    young.back.hold(a + 1.7, 70, -140, .6)
    father.lean(a + 2, 7, .5)
    young.lean(a + 2, 7, .5)
    father.nod(a + 2.1, 15, .6, back=False)
    tear(father, a + 2.3)
    tear(father, a + 3.8)
    tear(young, a + 2.9)
    s.cam((0, 60, 30, 1.08), (a, 0, 50, 1.2), (s.D, -50, 90, 1.72))

    # like a star
    s = f.shot(7, 3)
    s.add(sky("night"), twinkle(40), moonlight(330, 210), drift(300, .9, 900, 7, c="#8fa3d6", c2="#2b4fa0"))
    s.add(far_hills(more.NIGHT, 520, .4, 21), meadow(660, "#5f7f86", "#3f6070"))
    s.add(trees(("cypress", 160, 730, 320), ("blossom", 1380, 730, 330), ("cypress", 1530, 730, 260)))
    s.add(rug(800, 690, 900, 190, "#7c1f2c", "#1a3277"))
    far = s.add(Simurgh(-60, 330, .2, 1, depth=.3))
    far.fly(0, s.D + 1, 1.2, 18)
    far.to(0, s.D + 1, LINEAR, x=720, y=130)
    men = [s.add(wise(x, y, i, seated=True, flip=fl, front=(56, -70), back=(-44, -66))) for i, (x, y, fl) in enumerate(((500, 800, 1), (610, 768, 1), (1100, 800, -1)))]
    s.add(Node(None, 830, 640, o=0, glow=[330, "#fff0b0aa"]).to(1.6, 1.6, o=1).swing("s", .06, 1.8))
    young = s.add(prince(830, 812, seated=True, s=1.2, flip=-1, front=(50, -84), back=(40, -80)))
    young.front.hand.add(extra(more.book(0, 0, .62), 8, 6, size=1.6))
    men[0].talk((.2, 2))
    men[0].front.hold(.2, 84, -160, .6)
    young.nod(.8, 9)
    men[2].talk((2.4, 4.4))
    men[2].front.hold(2.2, 80, -170, .6)
    young.head.to(4, .8, r=-7)
    star = Node(None, 830, 700, s=.3, o=0, kids=[Node(None, glow=[150, "#fff6c0"]).swing("s", .12, 1.1), Node(flower(0, 0, 34, "#f9e27a", "#fff", 8), size=2).to(0, 12, LINEAR, r=60)])
    s.add(star.to(2.8, .4, o=1).to(2.8, 1.9, SOFT, y=430, s=1))
    s.cam((0, 0, 100, 1.46), (s.D, 0, 20, 1.1))
    return f
