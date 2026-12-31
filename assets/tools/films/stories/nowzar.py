"""King Nowzar, and wise Aghrirath."""
from cast import *
from sets import *
from stage import Film
from manuchehr import aim, later

RED, DUSK = "#c4382f", [ROCK[1], ROCK[3]]


def nowzar(x, y, **k):
    return Person(x, y, "#c98f28", "#8a2433", "crown", "#4a3626", **{"s": 1.16, "motif": "#f0d078", "front": (34, -108), "back": (-28, -102), **k})


def nowzar_rides(x, y, **k):
    return Horse(x, y, **{"s": .78, "col": "#e9e2d6", "cloth": "#1f6f78", "mane": "#b9ada0", "robe": "#8a2433", "trousers": "#c98f28", "hat": "crown", "beard": "#4a3626", "motif": "#f0d078", **k})


def afrasiab(x, y, hat="diadem", **k):
    return Person(x, y, "#7a559c", "#7a1f2a", hat, "#1b1420", **{"s": 1.2, "front": (34, -108), "back": (-28, -102), **k})


def afrasiab_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#2b2630", "cloth": "#d9762b", "robe": "#7a1f2a", "trousers": "#7a559c", "hat": "diadem", "beard": "#1b1420", **k})


def aghrirath(x, y, **k):
    return Person(x, y, "#fbf0dc", "#2f7a56", "diadem", "#4a3626", **{"s": 1.14, "front": (34, -108), "back": (-28, -102), **k})


def aghrirath_rides(x, y, **k):
    return Horse(x, y, **{"s": .74, "col": "#8a5a3c", "cloth": "#7a559c", "mane": "#3b2016", "robe": "#2f7a56", "trousers": "#fbf0dc", "hat": "diadem", "beard": "#4a3626", **k})


def turanian(x, y, **k):
    return Person(x, y, "#5b6b3a", "#2a2233", "helmet", "#1b1420", **{"s": 1.08, "front": (40, -112), "back": (-28, -102), **k})


def warrior(x, y, n=0, **k):
    """A rider of Turan, in dark clothes."""
    robe, trousers, col = [("#2a2233", "#5b6b3a", "#2b2630"), ("#5a2a52", "#2a2233", "#5a4238"), ("#3f5a5a", "#5a2a52", "#8f8a96")][n % 3]
    return Horse(x, y, **{"s": .62, "col": col, "cloth": "#33304a", "mane": mix(col, "#000000", .45), "robe": robe, "trousers": trousers, "hat": "helmet", "beard": "#1b1420", "front": (98, -160), **k})


CAPTIVES = [("#1f6f78", None, "#241914", "#4a3626"), ("#d9762b", None, "#8d8478", "#8d8478"), ("#2b4fa0", "#e6bf73", None, "#241914"), ("#a8396b", None, "#4a3626", "#241914")]


def bound(p):
    """Takes the shoes from someone and ties his arms. .rope can be hidden."""
    for foot in p.shoes:
        foot.art = foot.art.replace('fill="#7a3b22"', 'fill="#f6d9bd"')
    o = "".join(P(cr([(-35, k), (0, k + 8), (36, k)]), "none", c, w) for k in (-150, -138, -126) for c, w in ((INK, 6), ("#e6bf73", 3.6)))
    p.rope = Node(o + P(rib([(12, -96), (24, -88)], [9, 9], 4), "#e6bf73", INK, 1), size=1.3)
    p.hold.add(p.rope)
    return p


def captive(i, x, y, **k):
    robe, coat, beard, hair = CAPTIVES[i % 4]
    return bound(Person(x, y, robe, coat, "none", beard, hair=hair, **{"s": 1.02, "front": (26, -92), "back": (14, -88), **k}))


def chain(n, x, y, **k):
    return Node("".join(P(f"M{i * 17} {10 * math.sin(i * .6):.0f}m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", "#8793a3", 4) for i in range(n)), x, y, size=1.2, **k)


def lance(l=230):
    return extra(more.spear(0, 90, l, 0), 0, 0)


def charge(h, t, angle=88, l=230):
    """Lowers the spear of a rider."""
    tool = lance(l)
    h.front.hand.add(tool)
    h.front.hold(t, 100, -128, .4)
    aim(h.front, tool, t, angle, .4)
    return tool


def guard(p, l=220):
    """Gives someone a spear that stands upright."""
    tool = p.front.hand.add(lance(l)).kids[-1]
    p.front.hold(0, 48, -116, .01)
    aim(p.front, tool, 0, 0, .01)
    return p


def horn():
    """A long trumpet, to be blown."""
    return Node(P(rib([(0, 0), (60, -14), (130, -30), (176, -42)], [4, 5, 8, 24], 20), GOLD, INK, 1.4), size=1.3)


def camp():
    return [far_hills(None, 430, .35, 12), meadow(650), extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 210, 740, 1), extra(more.tent(0, 0, 1, "#5a2a52", "#d9762b"), 1110, 780, 1.6), flag(820, 770, 290, "#33304a"), flag(1390, 770, 290, "#33304a", seed=2)]


def film():
    f = Film("nowzar", "#6b2a1c")
    # places that are seen twice
    palace, ground = hall(560, a="#c98f28", b="#8a2433"), camp()
    dusk_hills, dawn_hills = far_hills(DUSK, 430, .35, 45), far_hills([ROCK[4], ROCK[0]], 430, .35, 5)
    sand, evening, green = meadow(655, *SAND, step=92), meadow(650, "#cfc08c", "#9f9560"), meadow(640)
    dahestan = Node(more.castle(-90, 690, 440, 360, "#c98f28", "#1f6f78"), depth=.85, size=.8)
    sari = lambda x: extra(more.castle(0, 0, 380, 310, "#1f6f78", "#d9762b"), x, 700, size=.85, depth=.9)

    # the young king
    s = f.shot(0, 0, 1)
    s.add(*palace, rug(), seat(800, 742, "#1f6f78", s=1.2))
    king_ = s.add(nowzar(800, 697, s=1.18, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(thought(520, 262, portrait("crown", "#f7f3ea", s=1.1), t=.4, s=.9).to(s.D * .62, 1, o=0))
    king_.head.to(.6, .6, r=-7).to(s.D * .6, .6, r=0)
    king_.front.hold(1, 20, -120, .6).hold(s.D * .6, 60, -84, .6)
    for i, x in enumerate((230, 370, 510, 1090, 1230, 1370)):
        p = s.add(noble(x, 806 + i % 2 * 22, i, s=1.02, flip=1 if x < 800 else -1))
        p.front.hold(.4 + i * .1, 18, -130, .5)
        p.lean(s.D * .55 + i * .1, 16, .6).lean(s.D * .8 + i * .1, 0, .5)
    s.cam((0, 0, 40, 1.12), (s.D, 0, 50, 1.3))

    # Afrasiab stands up before his father
    s = f.shot(0, 1, 5)
    s.add(*hall(560, a="#5a2a52", b="#1f6f78", bg="#e6d3b4", arch=(560, 330, 420), windows=(60, 1500)))
    s.add(rug(800, 640, 1100, 210, "#1b3a3a", "#7c1f2c"), seat(1160, 742, "#5a1f2b", s=1.16))
    a, b, c = s.at(1), s.at(2), s.at(3)
    old = s.add(Person(1160, 698, "#3f5a5a", "#d9762b", "crown", "#f7f3ea", s=1.14, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    for i, x in enumerate((180, 300)):
        s.add(guard(turanian(x, 800 + i * 20, s=1)))
    wise = s.add(aghrirath(430, 836, seated=True, front=(40, -66), back=(-30, -60)).hide(c - .2, .3))
    sat = s.add(afrasiab(700, 836, seated=True, front=(40, -66), back=(-30, -60)).hide(.9, .3))
    man = s.add(later(afrasiab(700, 830), .8, .3))
    man.lean(1.2, 10, .5).lean(a - .3, 0, .4)
    man.front.hold(1.1, 60, -130, .5).hold(a, 40, -104, .4)
    s.add(thought(860, 262, extra(cypress(0, 90, 200), -100, 0), Node(more.elephant(0, 90, .5, 1), 60, 0, size=1), t=a - .2, s=.85).to(b - .3, .6, o=0))
    sword_ = blade(160, 1.1)
    man.front.hand.add(later(sword_, b))
    man.front.hold(b, 44, -240, .4).shake(b + .5, c - .2, 9, .5)
    man.talk((b, c - .2))
    old.front.hold(b + .4, 80, -140, .5).hold(c + .5, 30, -140, .5)
    up = s.add(later(aghrirath(430, 836), c - .2, .3))
    up.walk(c + .1, .8, x=540, pace=.4)
    up.front.hold(c + .3, 78, -140, .5).shake(c + .9, s.D, 8, .6)
    up.back.hold(c + .3, 60, -118, .5)
    up.talk((c + .2, s.D - .2))
    man.turn(c + .6, -1)
    man.front.hold(c + .5, 30, -110, .5)
    sword_.to(c + .5, .3, o=0)
    old.head.to(c + 1, .6, r=8)
    s.cam((0, 60, 50, 1.14), (b, 20, 50, 1.2), (c, 0, 50, 1.2), (s.D, -60, 60, 1.36))

    # like ants and locusts
    s = f.shot(0, 5)
    s.add(sky("dawn"), sun(330, 180), drift(170, 1, 800, 12), dawn_hills, green)
    s.add(trees(("blossom", 150, 720, 330), ("blossom", 1430, 720, 340), ("cypress", 1300, 710, 260)))
    for row, (y, z, n, dx) in enumerate(((672, .24, 13, 150), (724, .33, 10, 205))):
        for i in range(n):
            h = s.add(warrior(-960 + i * dx, y + i % 2 * 8, i, s=z))
            h.front.hand.add(spear(200))
            h.step(0, s.D, x=h.at["x"] + 760, period=.9)
    s.add(dustcloud(800, 770, 1500, n=34))
    for i, x in enumerate((-300, -470)):
        s.add(warrior(x, 836, i, s=.6)).step(0, s.D, x=x + 760, period=1)
    lead, wise = s.add(afrasiab_rides(420, 846)), s.add(aghrirath_rides(110, 850))
    lead.step(0, s.D, x=1190, period=1)
    wise.step(0, s.D, x=790, period=1.05)
    lead.front.hand.add(blade(165, 1.1))
    lead.front.hold(.5, 60, -250, .5).shake(1.2, s.D, 8, .6)
    wise.head.to(1, .8, r=13)
    s.cam((0, -120, 60, 1.18), (s.D, 90, 60, 1.18))

    # before the fortress
    s = f.shot(1, 0, 3)
    s.add(sky("day"), sun(1000, 170), drift(170, 1, 500, 12), dusk_hills, dahestan, sand)
    a, b = s.at(1), s.at(2)
    ours = [s.add(knight(40 + i * 120, 752 + i % 2 * 26, i, s=.42)) for i in range(4)]
    theirs = [s.add(warrior(1160 + i * 120, 752 + i % 2 * 26, i, s=.42, flip=-1)) for i in range(5)]
    for i, h in enumerate(ours + theirs):
        h.front.hand.add(spear(210))
        h.front.hold(.6 + i * .08, 60, -245, .4).hold(1.8 + i * .08, 98, -160, .4)
    for i, h in enumerate(theirs):
        h.gallop(b + .2 + i * .1, s.D - b, x=h.at["x"] - 640)
    for i, h in enumerate(ours):
        h.to(b + .1 + i * .08, .25, sx=-1)
        h.gallop(b + .3 + i * .08, s.D - b, x=h.at["x"] - 520)
    man, foe = s.add(nowzar_rides(150, 846)), s.add(afrasiab_rides(1450, 846, flip=-1))
    one, two = charge(man, a - .5, l=320), charge(foe, a - .5, l=320)
    man.gallop(a - .4, 1.4, x=575)
    foe.gallop(a - .4, 1.4, x=1025)
    m = a + 1.1
    for k, (h, tool) in enumerate(((man, one), (foe, two))):
        for j in range(3):  # the spears wind round each other
            aim(h.front, tool, m + j * .8, (76, 100, 82)[(j + k) % 3], .7)
    s.add(Node(None, 800, 610, o=0, dust=dict(n=16, box=[-10, -10, 10, 10], vy=-30, sway=60, life=.6, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(m, .1, o=1).to(b, .3, o=0))
    man.to(b, .3, sx=-1)
    aim(man.front, one, b, 20, .4)
    aim(foe.front, two, b, 60, .4)
    man.gallop(b + .3, s.D - b, x=-260)
    foe.gallop(b + .6, s.D - b, x=640)
    s.add(dustcloud(800, 846, 1300, n=30))
    s.cam((0, -40, 50, 1.12), (m, 0, 92, 1.4), (b, 0, 92, 1.4), (b + 1, 0, 60, 1.2), (s.D, -90, 50, 1.16))

    # the king and his two sons
    s = f.shot(1, 3)
    s.add(sky("dusk"), drift(180, 1, 300, 8), ridge([(-240, 520), (300, 470), (800, 440), (1200, 330), (1860, 240)], .45, 460, 118, DUSK, 6), evening)
    a, b = s.at(1), s.at(2)
    s.add(extra(more.tent(0, 0, 1, "#8a2433", "#c98f28"), 330, 780, 1.35), flag(560, 770, 270, "#c98f28"), candle(480, 790, .8))
    folk = [s.add(p) for p in (lady(1230, 806, 1, s=.98, flip=-1), Person(1310, 826, "#d9762b", None, "none", s=.62, flip=-1), lady(1390, 812, 3, s=.98, flip=-1), Person(1465, 830, "#2f7a56", None, "none", s=.7, flip=-1))]
    man = s.add(nowzar(690, 830))
    boys = [s.add(Person(x, y, robe, coat, "diadem", None, s=z, flip=fl, front=(60, -130), back=(-20, -104))) for x, y, robe, coat, z, fl in ((610, 838, "#7c1f2c", "#c98f28", 1, 1), (780, 838, "#1f6f78", "#e6bf73", .92, -1))]
    man.front.hold(.2, 74, -132, .7)
    man.back.hold(.2, -66, -128, .7)
    man.head.to(.8, .7, r=12)
    man.head.shut(1.3, a - .3)
    man.hold.swing("y", 2, 1.1, 0, .8, a)
    for i, p in enumerate(boys):
        p.head.to(.7, .6, r=10)
        p.lean(.4, 6, .5).lean(a, 0, .5)
        p.front.hold(a + .2, 30, -108, .5)
    man.head.to(a, .4, r=0)
    man.front.hold(a, 96, -170, .5).hold(b, 40, -120, .5).hold(b + 1.6, 60, -210, .6).shake(b + 2.1, s.D, 10, .6)
    man.back.hold(a, -30, -104, .5)
    man.talk((a, b - .2), (b, s.D - .6))
    boys[0].turn(b, 1)
    boys[1].turn(b + .1, 1)
    for i, p in enumerate((boys[1], boys[0], *folk)):
        t = b + .5 + i * .1
        if i > 1:
            p.turn(t - .2, 1)
        p.walk(t, s.D - t, x=p.at["x"] + (430 if i < 2 else 300), y=p.at["y"] - 14)
    s.cam((0, -60, 70, 1.36), (a, 0, 60, 1.24), (s.D, 130, 50, 1.14))

    # out into the night
    s = f.shot(2, 0, 1.55)
    s.add(sky("night"), twinkle(), moonlight(420, 170), far_hills(more.NIGHT, 430, .35, 35), dahestan, meadow(650, "#7f9a88", "#4f7468"))
    a = s.at(1)
    for i, x in enumerate((40, 170, 1060, 1210, 1360, 1500)):
        s.add(extra(more.tent(0, 0, 1, "#33304a", "#5a2a52"), x, 720 + i % 2 * 14, .34), fire(x + 60, 742 + i % 2 * 14, 26, 34, 4, i, 40))
    man = s.add(nowzar_rides(260, 840, s=.7))
    pals = [s.add(knight(120 - i * 150, 836 + i % 2 * 14, i, s=.6)) for i in range(3)]
    for h in (*pals, man):
        h.gallop(0, s.D, x=h.at["x"] + 1700)
    foe = s.add(afrasiab_rides(-420, 850))
    foe.front.hand.add(blade(165, 1.1))
    foe.front.hold(0, 90, -230, .1)
    foe.gallop(a - .9, s.D - a + .9, x=1000)
    for i in range(3):
        s.add(warrior(-640 - i * 170, 846 + i % 2 * 10, i)).gallop(a - .9, s.D - a + .9, x=760 - i * 170)
    s.add(dustcloud(800, 850, 1500, "#9fb0c444", n=26))
    s.cam((0, -120, 50, 1.2), (a, 60, 50, 1.14), (s.D, 80, 60, 1.2))

    # caught in the dust
    s = f.shot(2, 1.55)
    s.add(sky("gold"), sun(560, 250).to(0, s.D, OUT, y=185), dusk_hills, sand)
    a = s.at(1)
    man = s.add(nowzar_rides(-160, 836))
    man.gallop(0, a, x=790, ease=OUT)
    for i, (x, to, y, fl) in enumerate(((-500, 440, 772, 1), (-700, 260, 800, 1), (1800, 1120, 772, -1), (2000, 1320, 800, -1), (1900, 960, 742, -1), (-600, 620, 742, 1))):
        h = s.add(warrior(x, y, i, s=.58, flip=fl))
        t = lance(200)
        h.front.hand.add(t)
        h.gallop(.3 + i * .08, a, x=to, ease=OUT)
        h.front.hold(a - .2 + i * .06, 104, -150, .4)
        aim(h.front, t, a - .2 + i * .06, 70, .4)
    s.nodes.remove(man)
    s.add(man)
    man.rear(a, -22, .4, .4)
    man.front.hold(a + 1.6, 40, -112, .6)
    man.head.to(a + 1.6, .7, r=14)
    foe = s.add(afrasiab_rides(1900, 852, flip=-1))
    foe.gallop(a - .5, 1.7, x=1190, ease=OUT)
    foe.front.hold(a + 1.3, 110, -200, .5)
    s.add(dustcloud(800, 850, 1500, "#e8cfaeaa", n=70), dustcloud(800, 700, 1300, "#e8cfae66", n=40))
    s.cam((0, -60, 50, 1.12), (a, 0, 60, 1.2), (s.D, 30, 60, 1.34))

    # the rage of Afrasiab
    s = f.shot(3, 0, 2)
    s.add(sky("storm"), drift(170, 1, 300, 14, c="#c9cfda", c2="#5d6a88"), *ground)
    a, b = s.at(1), s.at(1, .5)
    s.add(rug(1110, 700, 560, 130, "#1a3277", "#7c1f2c"), seat(1110, 780, "#5a1f2b", s=1.1).to(a + .4, .01, o=1))
    sat = s.add(afrasiab(1110, 738, s=1.12, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    post = s.add(turanian(-40, 830))
    post.walk(0, 1.4, x=780, pace=.34)
    post.lean(1.4, 14, .4)
    post.talk((1.4, a - .3))
    post.front.hold(1.4, 70, -130, .4)
    white = Horse(-20, 96, .3, 1, "#e9e2d6", "#c4382f", "#b9ada0", robe="#f0c25a", trousers="#2b4fa0", hat="turban", beard="#f7f3ea", front=(60, -250))
    white.front.hand.add(blade(165, 1.2))
    white.step(1, a, period=.8)
    s.add(thought(600, 262, white, t=1, s=1.05).to(a - .2, .5, o=0))
    sat.front.hold(a - .5, 30, -150, .3)
    sat.hold.swing("x", 3, .25, 0, a - .4, a + .4)
    sat.hide(a + .3, .25)
    man = s.add(later(afrasiab(960, 832, flip=-1), a + .3, .25))
    post.turn(a, -1)
    post.walk(a + .2, 2.4, x=-200, pace=.4)
    lost = s.add(bound(Person(250, 806, "#c98f28", "#8a2433", "none", "#4a3626", hair="#4a3626", s=1.14, motif="#f0d078", front=(26, -92), back=(14, -88), o=0)))
    lost.show(a + .2, .4).walk(a + .5, b - a, x=640, y=834, pace=.5)
    man_ = s.add(guard(turanian(130, 806, o=0))).show(a + .2, .4)
    man_.walk(a + .5, b - a, x=490, y=826, pace=.5)
    lost.head.to(b + .3, .6, r=-5)
    sword_ = blade(160, 1.15)
    man.front.hand.add(later(sword_, a + .9))
    man.talk((a + .6, b))
    man.front.hold(a + .9, 80, -150, .4).hold(b + .4, 44, -240, .5)
    lost.head.shut(b + 1)
    veil = max(b + 1.1, s.D - 1.8)
    s.wash("#120a1c", (0, 0), (veil, 0), (veil + .7, .97), (s.D, .97))
    s.add(later(Node(crown(0, 0, 1.6), 730, 560, size=2, kids=[Node(None, glow=[150, "#ffe9a066"])]), veil + .3, .3).to(veil + .5, .8, IN, y=770, r=-16))
    s.cam((0, 60, 50, 1.14), (a, 60, 50, 1.16), (b, 0, 60, 1.3), (s.D, -20, 70, 1.4))

    # give them to me
    s = f.shot(3, 2, 5)
    s.add(sky("day"), drift(170, 1, 300, 12), *ground)
    a, b = s.at(1), s.at(2)
    wise = s.add(aghrirath(-420, 800))
    wise.walk(.2, a + .4, x=680, y=834, pace=.32)
    men = [s.add(captive(i, 110 + i * 125, 796 + i % 2 * 34)) for i in range(4)]
    for i, p in enumerate(men):
        p.head.to(.2 + i * .15, .5, r=12).to(b + .5 + i * .1, .5, r=-3)
    man = s.add(afrasiab(1120, 832, flip=-1))
    sword_ = blade(160, 1.15)
    man.front.hand.add(sword_)
    man.front.hold(0, 60, -236, .01)
    man.walk(0, 1.2, x=940, pace=.4)
    wise.front.hold(a + .8, 78, -160, .3).shake(a + 1.2, b, 12, .4).hold(b, 84, -130, .5)
    wise.back.hold(a + .8, -76, -150, .4).hold(b, 64, -112, .5)
    wise.talk((a, b - .2), (b, s.D - .3))
    man.front.hold(b + .2, 50, -90, .7)
    man.head.to(b + .2, .6, r=8)
    sword_.to(b + .8, .3, o=0)
    s.cam((0, 0, 50, 1.16), (a, -60, 50, 1.16), (s.D, -10, 60, 1.34))

    # to Sari
    s = f.shot(3, 5, 5.55)
    s.add(sky("dusk"), dusk_hills, evening, sari(1080), trees(("cypress", 1000, 740, 250), ("cypress", 1540, 740, 270), depth=.9))
    for i in range(4):
        x = 160 + i * 170
        s.add(captive(i, x, 826)).walk(0, s.D, x=x + 330, pace=.75)
        if i < 3:
            s.add(chain(9, x + 26, 728)).to(0, s.D, LINEAR, x=x + 356)
    s.add(guard(turanian(10, 834))).walk(0, s.D, x=340, pace=.75)
    s.cam((0, -60, 60, 1.2), (s.D, 60, 60, 1.24))

    # the crown of Iran
    s = f.shot(3, 5.55)
    s.add(*hall(560, a="#c98f28", b="#8a2433", night=True), rug(), seat(800, 742, "#1f6f78", s=1.2), candle(520, 680, 1.1), candle(1080, 680, 1.1))
    man = s.add(afrasiab(800, 697, "none", seated=True, front=(60, -150), back=(-54, -70)))
    top = 697 - 200 * 1.2
    gold = s.add(Node(crown(0, 0, 1.3), 880, top + 30, size=1.8, kids=[Node(None, glow=[130, "#ffe9a066"])]))
    man.front.hold(.1, 50, -212, .8).hold(1.3, 60, -84, .6)
    gold.to(.1, 1, x=804, y=top)
    for i, x in enumerate((330, 470, 1130, 1270)):
        s.add(turanian(x, 816, flip=1 if x < 800 else -1)).lean(1.2 + i * .1, 14, .5)
    s.cam((0, 0, 40, 1.24), (s.D, 0, 30, 1.44))

    # a secret message
    s = f.shot(4, 0, 1)
    s.add(sky("night"), twinkle(), moonlight(1280, 170), Node(tiles(L, 230, 1000, 440, "#1f6f78", "#d9762b", "#8f9cb4", 32) + merlons(L, 230, 1000, "#1a3277", 34) + P(archp(330, 670, 260, 330), "#15111f", GOLD, 6), depth=.9, size=.8), meadow(660, "#7f9a88", "#4f7468"))
    men = [s.add(captive(i, 120 + i * 135, 806 + i % 2 * 26)) for i in range(3)]
    for p in men:
        p.rope.at["o"] = 0
    s.add(chain(16, 140, 826), candle(60, 800, .9))
    wise = s.add(aghrirath(850, 826, flip=-1))
    post = s.add(Horse(1180, 850, .7, 1, "#8a5a3c", "#d9762b", "#3b2016", robe="#5d5580", trousers="#c98f28", hat="turban"))
    boy = s.add(Person(600, 834, "#5d5580", None, "turban", s=1, flip=-1))
    post.at["o"] = 0
    note = extra(more.scroll(0, 0), 4, 0, .45, size=1.2)
    men[2].front.hand.add(note.to(1.3, .15, o=0))
    men[2].front.hold(.2, 84, -128, .6).hold(1.6, 26, -92, .5)
    boy.front.hold(.3, 76, -128, .6).hold(1.6, 30, -120, .4)
    boy.front.hand.add(later(extra(more.scroll(0, 0), 4, 0, .45, size=1.2), 1.25, .15))
    wise.front.hold(.4, 18, -150, .5)  # hush
    wise.lean(.4, 7, .5)
    wise.turn(2.4, 1)
    wise.front.hold(2.4, 90, -160, .5)
    boy.turn(1.8, 1)
    boy.walk(1.9, 1.3, x=1110, pace=.32)
    boy.hide(3.1, .25)
    post.show(3.1, .25)
    post.gallop(3.4, 1.8, x=2200)
    s.cam((0, -140, 60, 1.3), (1.8, -80, 60, 1.26), (s.D, 100, 50, 1.18))

    # free
    s = f.shot(4, 1)
    s.add(sky("dawn"), sun(1000, 180), dawn_hills, green, sari(-110))
    a = s.at(1)
    wise = s.add(aghrirath_rides(560, 760, s=.5))
    aside = [s.add(warrior(400 - i * 110, 756 + i % 2 * 8, i, s=.42)) for i in range(3)]
    for h in (wise, *aside):
        h.step(0, a, x=h.at["x"] + 1500, period=.8)
    wise.front.hold(.3, 30, -240, .4)
    men = [s.add(captive(i, 330 + i * 165, 812 + i % 2 * 20)) for i in range(4)]
    links = [s.add(chain(8, 354 + i * 165, 716 + i % 2 * 14)) for i in range(3)]
    save = [s.add(knight(-260 - i * 210, 836, n, s=.6)) for i, n in enumerate((3, 1))]
    zals = s.add(Person(-140, 838, "#d9762b", "#2b4fa0", "helmet", "#241914", s=1.1))
    zals.walk(a - 1.8, 1.7, x=235, pace=.32)
    for h in save:
        h.step(a - 1.8, 2, x=h.at["x"] + 330)
    zals.front.hold(a - .1, 90, -110, .3)
    for i, k in enumerate(links):
        k.to(a + .1 + i * .12, .45, IN, y=836, r=(-1) ** i * 5)
    for i, p in enumerate(men):
        p.rope.to(a + .1 + i * .12, .3, o=0)
        p.front.hold(a + .5 + i * .1, 50, -214, .4).shake(a + 1, s.D, 11, .5)
        p.back.hold(a + .5 + i * .1, -48, -206, .4)
    for i in range(2):
        n = Horse(1900 + i * 260, 842, .66, -1, ("#c76a3a", "#e9e2d6")[i], ("#1f6f78", "#c4382f")[i], ("#7a2f1c", "#b9ada0")[i])
        s.add(n).step(a - .2, 1.6, x=1040 + i * 240)
    s.cam((0, 0, 50, 1.12), (a, -80, 60, 1.24), (s.D, 0, 50, 1.14))

    # the two brothers
    s = f.shot(5, 0, 5)
    s.add(*palace, rug(800, 640, 1000, 210, "#5a1f2b", "#1b3a3a"))
    a, b, c = s.at(1), s.at(3), s.at(4)
    man = s.add(afrasiab(1000, 830, "crown", flip=-1, front=(30, -100)))
    man.walk(0, .8, x=1100, pace=.4)
    man.turn(1, 1).turn(1.8, -1)
    wise = s.add(aghrirath(-60, 832))
    wise.walk(.2, a, x=660, pace=.4)
    man.talk((a, b - .2))
    man.walk(a, .5, x=1010, pace=.3)
    man.front.hold(a, 90, -190, .3).shake(a + .3, b - .3, 16, .35).hold(b, 36, -100, .5)
    man.lean(a, 8, .3).lean(b, 0, .4)
    wise.talk((b, c - .3))
    wise.front.hold(b, 60, -218, .5).hold(b + 2.2, 80, -130, .5)
    wise.back.hold(b + 2.2, -20, -128, .5)
    man.head.to(b + 1, .5, r=7).to(c, .3, r=-4)
    sword_ = blade(160, 1.15)
    man.front.hand.add(later(sword_, c))
    man.front.hold(c, 40, -240, .4)
    wise.front.hold(c + .2, 30, -108, .5)
    wise.head.shut(c + .5)
    s.wash("#120a1c", (0, 0), (c + .7, 0), (c + 1.3, .97), (s.D, .97))
    s.add(later(Node(crown(0, 0, 1.3), 660, 580, size=2, kids=[Node(None, glow=[150, "#ffe9a066"])]), c + .9, .3).to(c + 1.1, .7, IN, y=780, r=16))
    s.cam((0, 0, 50, 1.16), (b, 10, 60, 1.3), (s.D, -20, 70, 1.44))

    # the world grows narrow
    s = f.shot(5, 5)
    s.add(sky("red"), drift(170, 1, 300, 12, c="#e8b09a", c2="#7d1f14"), ridge([(-240, 520), (200, 500), (560, 540), (900, 470), (1300, 520), (1860, 500)], .5, 300, 112, DUSK, 4), meadow(650, "#cfae84", "#9a7a5a"))
    a = s.at(1)
    for i in range(9):
        h = s.add(knight(-820 + i * 116, 712 + i % 3 * 16, i, s=.36))
        h.front.hand.add(spear(220))
        h.step(0, s.D, x=h.at["x"] + 480, period=.8)
    for i in range(2):
        t = s.add(Person(-250 + i * 160, 800 + i * 20, ("#2f7a56", "#c4382f")[i], None, "turban", None, s=1, front=(34, -160)))
        t.front.hand.add(horn())
        aim(t.front, t.front.hand.kids[0], 0, 0, .1)
        t.front.hold(0, 20, -166, .01)
        aim(t.front, t.front.hand.kids[0], .1, 0, .1)
        t.walk(0, a, x=t.at["x"] + 420, pace=.5)
    lead = s.add(Horse(-420, 850, .8, 1, "#e9e2d6", "#c4382f", "#b9ada0", robe="#f0c25a", trousers="#2b4fa0", hat="turban", beard="#f7f3ea", hatc="#1f6f78"))
    lead.front.hand.add(blade(165, 1.1))
    lead.step(a - 1.6, 3.6, x=520)
    lead.front.hold(a, 60, -250, .5)
    man = s.add(afrasiab(1290, 832, "crown", flip=-1))
    man.head.to(.4, .4, r=-6)
    man.front.hold(.5, 24, -196, .4).hold(a + .6, 20, -130, .5)
    man.back.hold(a + .6, 0, -124, .5)
    man.walk(a + .8, 1.4, x=1370, pace=.5)
    for side, edge in ((-1, 1215), (1, 1535)):  # darkness closes in from both sides
        for k in range(4):
            s.add(Node(rect(-800, -300, 1600, 1500, "#120a1c"), edge + side * (2300 if side < 0 else 1500), 0, size=.1, o=.5).to(a + 2.2, s.D - a - 2.2, x=edge + side * (800 + k * 45)))
    s.cam((0, -60, 50, 1.14), (a, 40, 50, 1.16), (a + 2.4, 60, 50, 1.16), (s.D, 440, 50, 1.4))
    return f
