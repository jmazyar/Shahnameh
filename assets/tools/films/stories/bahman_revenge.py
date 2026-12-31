"""Bahman's revenge, and how he was sorry for it."""
import tales
from cast import *
from sets import *
from stage import Film
from dara import canvas
from houman import armour
from manuchehr import aim, later
from puladvand import kettle
from rostam_born import bed, quilt
from shirin import tears

WHITE, PLUM, BROWN = "#fbf6ea", "#7a559c", "#1b1420"
OLD = {"beard": "#b9ada0"}
PLAIN = ("#e3ecd6", "#b9d0b4")


def bahman(x, y, hat="crown", **k):
    return Person(x, y, PLUM, None, hat, BROWN, **{"s": 1.18, "motif": "#f0d078", "sash": "#2b4fa0", "front": (34, -106), "back": (-28, -102), **k})


def boy(x, y, **k):
    """Bahman when he was young."""
    return Person(x, y, PLUM, None, "diadem", None, **{"s": .8, "motif": "#f0d078", "sash": "#2b4fa0", "front": (34, -106), **k})


def bahman_rides(x, y, **k):
    return Horse(x, y, **{"s": .84, "col": "#8a5a3c", "cloth": "#c4382f", "mane": "#3b1d10", "robe": PLUM, "trousers": "#7a1f2a", "hat": "crown", "beard": BROWN, "motif": "#f0d078", **k})


def esfandiar(x, y, **k):
    return Person(x, y, "#c9a24a", "#7c1f2c", "crown", "#241914", **{"motif": "#7c1f2c", "s": 1.16, **k})


def old_zal(x, y, **k):
    """Zal in white and gold; .waist bends him, .stick is in his front hand."""
    p = waist(Person(x, y, WHITE, "#c98f28", "turban", "#fffdf6", **{"s": 1.16, "hair": "#fffdf6", "hatc": WHITE, "motif": "#8a5a1c", "sash": "#c4382f", "front": (58, -120), "back": (-24, -100), **k}))
    p.stick = Node(P("M0 -34V112", "none", INK, 9) + P("M0 -34V112", "none", "#a8743f", 6), size=1.4)
    p.front.hand.add(p.stick)
    aim(p.front, p.stick, 0, 0, .01)
    return p


def waist(p):
    """Lets a standing figure bend at the belt: p.waist."""
    art = p.body.art
    p.body.art = clip("M-200 -400H200V-86H-200Z", art)
    p.waist = Node(None, 0, -98, kids=[p.back, p.body, p.head, p.front])
    for n in p.waist.kids:
        n.at["y"] += 98
    p.hold.kids = [Node(clip("M-200 -100H200V60H-200Z", art), size=p.body.size), p.waist]
    return p


def bow_down(p, t, deg, dur=.8):
    """Bends at the belt; the stick stays upright."""
    p.waist.to(t, dur, r=deg)
    if hasattr(p, "stick"):
        aim(p.front, p.stick, t, -deg, dur)
    return p


def rudabeh(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "veil", female=True, **{"hair": "#8d8478", "hatc": WHITE, "motif": "#fbf0dc", "step": 14, "s": 1.1, "front": (28, -108), "back": (-24, -104), **k})


def maid(x, y, **k):
    return Person(x, y, "#1f6f78", "#f3a9c0", "veil", female=True, **{"hatc": "#c4382f", "motif": "#fbf0dc", "step": 14, "s": 1.02, "front": (28, -108), "back": (-24, -104), **k})


def servant(n, x, y, **k):
    robe, hatc, beard = (("#5d6fb0", "#1f6f78", None), ("#2f7a56", "#c4382f", "#241914"))[n]
    return Person(x, y, robe, None, "turban", beard, **{"s": 1.02, "hatc": hatc, "sash": "#c4382f" if n else "#1f6f78", "front": (22, -138), "back": (10, -126), **k})


def faramarz(x, y, hat="helmet", **k):
    return Person(x, y, "#2f7a56", "#d9762b", hat, "#4a3626", **{"s": 1.16, "front": (34, -106), "back": (-28, -102), **k})


def faramarz_rides(x, y, **k):
    return armour(Horse(x, y, **{"s": .84, "col": "#e9e2d6", "cloth": "#2f7a56", "mane": "#8f8a96", "robe": "#d9762b", "trousers": "#2f7a56", "hat": "helmet", "beard": "#4a3626", **k}))


def pashutan(x, y, **k):
    return Person(x, y, "#1f6f78", "#d9b27a", "diadem", "#8d8478", **{"s": 1.16, "hair": "#6f675f", "motif": "#8a2433", "front": (34, -106), "back": (-28, -102), **k})


def pashutan_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#8793a3", "cloth": "#d9762b", "mane": "#4a4560", "robe": "#d9b27a", "trousers": "#1f6f78", "hat": "diadem", "beard": "#8d8478", "motif": "#8a2433", **k})


def homay(x, y, hat="diadem", **k):
    return Person(x, y, "#a8396b", "#f0c25a", hat, female=True, **{"motif": "#fbf0dc", "step": 14, "s": 1.12, "front": (30, -108), "back": (-26, -104), **k})


def links(*way, n=5, s=.8):
    return tales.ec_chain(list(way), n, s, "#a9b4c4")


def gate():
    """Zal's palace: a gate with a balcony above it. Its foot is y = 0, the balcony's floor y = -304."""
    o = tales.br_gate(0, -540, 330, 0)
    d = archp(86, -304, 158, 172)
    return Node(o + P(d, GOLD, INK, 2) + P(archp(96, -304, 138, 160), "#1a2550", INK, 1.4), size=1.1)


def balcony(*people):
    """The women who look out, behind the red railing."""
    return Node(None, kids=[*people, Node(rect(64, -314, 202, 34, "#c4382f", INK, 1.6) + vine(70, -297, 260, -297, 12, GOLD, 48, "#f0d078"), size=1.2)])


def half(p):
    """Only the upper part of a figure, for the balcony."""
    p.body.art = clip("M-200 -400H200V-90H-200Z", p.body.art)
    p.kids = [p.hold]
    return p


def hail(s, t0, t1, n, left=True, seed=0):
    """Many arrows that fly over the field and stick in the ground."""
    r = random.Random(seed)
    for i in range(n):
        t = t0 + (t1 - t0) * i / n
        x = r.uniform(620, 1500) if i % 2 == left else r.uniform(80, 900)
        d = 1 if i % 2 == left else -1
        s.add(arrow(t, x - d * r.uniform(560, 760), r.uniform(200, 330), x, r.uniform(730, 836), r.uniform(.5, .7), drop=-14).to(t + 1.5, .4, o=0))


def film():
    f = Film("bahman-revenge", "#2f5a3a")
    gold, dusk, day = sky("gold"), sky("dusk"), sky("day")
    crags = ridge([(-240, 430), (120, 350), (420, 400), (760, 340), (1120, 410), (1480, 350), (1860, 400)], .55, 330, 118)
    hills, plain, sand = far_hills(None, 430, .35, 12), meadow(640, *PLAIN), meadow(640, *SAND, step=92)
    evening = meadow(640, "#c9c68c", "#94955f")
    throne_hall = hall(560, a="#7a559c", b="#c98f28")
    home = gate().art
    king_at = 742 - 41 * 1.18

    # the dying father
    s = f.shot(0, 0, .52)
    s.add(dusk, sun(1260, 250), far_hills([ROCK[4], ROCK[2]], 480, .35, 3), evening, trees(("cypress", 190, 760, 330), ("cypress", 330, 740, 270)))
    m = s.D * .5
    dad = s.add(esfandiar(560, 830, seated=True, front=(60, -70), back=(-46, -40)))
    dad.lean(0, -10, .01)
    dad.head.at["r"] = 9
    dad.talk((.4, m + .4))
    kid = s.add(boy(730, 836, flip=-1, s=.86, front=(50, -120)))
    big = s.add(rostam(1130, 836, s=1.2, flip=-1, **OLD))
    big.head.at["r"] = 10
    big.walk(.2, 1.2, x=930, pace=.4)
    dad.front.hold(m - 1, 96, -110, .6)
    kid.turn(m, 1)
    big.front.hold(m, 84, -120, .6)
    kid.front.hold(m + .2, 70, -150, .5)
    big.lean(m, 9, .6)
    s.cam((0, -20, 60, 1.24), (s.D, -10, 70, 1.42))

    # in Rostam's house
    s = f.shot(0, .52, 2)
    a = s.at(1)
    s.add(day, sun(300, 180), drift(170, 1, 800, 12), hills, Node(home, 1130, 690, depth=.85, size=1.05), plain, trees(("cypress", 60, 740, 340), ("blossom", 260, 750, 380)))
    target = "".join(C(0, 0, r, c, INK, 1.4) for r, c in ((62, "#fbf0dc"), (46, "#2b4fa0"), (30, "#f0c25a"), (14, "#c4382f")))
    s.add(Node(P("M-30 50L-50 150M30 50L50 150", "none", INK, 9) + target, 1160, 680, size=1.2))
    big = s.add(rostam(470, 836, s=1.2, **OLD))
    kid, youth = s.add(boy(650, 836)), s.add(boy(650, 836, s=1.12, o=0))
    for p in (kid, youth):
        tool = bow(0, 0, 0, .8)
        p.front.hand.add(tool)
        p.front.hold(0, 100, -160, .01)
        p.back.hold(0, 20, -156, .01)
        aim(p.front, tool, 0, 0, .01)
    big.talk((.3, a - .8))
    big.front.hold(.2, 100, -130, .5).hold(a, 40, -190, .5)
    for t, y, p in ((1.3, 706, kid), (a + .5, 680, youth)):
        s.add(arrow(t, 750, y - 10 if p is kid else 654, 1108, y, .3))
        p.back.hold(t - .1, -40, -156, .12).hold(t + .4, 20, -156, .4)
    kid.hide(a - .4, .5)
    youth.show(a - .4, .5)
    big.nod(a + .9, 8, .4)
    s.add(petals(800, 200, 1500, 34))
    s.cam((0, -60, 50, 1.2), (s.D, 30, 50, 1.26))

    # he cannot forget
    s = f.shot(0, 2, 5)
    s.add(*throne_hall, rug(800, 640, 1000, 210), seat(860, 742, "#7a559c", s=1.18))
    a, b = s.at(1), s.at(2)
    lord = s.add(bahman(860, king_at, seated=True, front=(56, -80), back=(-54, -70)))
    men = [s.add(noble(x, 812 + i % 2 * 20, n, s=1.05, flip=1 if x < 800 else -1)) for i, (x, n) in enumerate(((330, 0), (470, 2), (1230, 3), (1370, 5)))]
    for i, p in enumerate(men):
        p.lean(.6 + i * .12, 16, .5).lean(a - .6 + i * .1, 0, .5)
    lord.head.to(a, .7, r=13)
    lord.front.hold(a, 18, -90, .7)
    face_ = portrait("crown", "#241914", s=1.05)
    face_.at["y"] = -22
    s.add(thought(560, 262, face_, Node(arrow(0, 0, 0, 1, 0).art, 100, -20, r=150, s=1.1, size=1.4), t=a + .1, s=.92))
    up = s.add(bahman(860, 826, o=0))
    lord.hide(b - .1, .25)
    up.show(b - .15, .25)
    tool = blade(165, 1.15)
    up.front.hand.add(tool)
    up.front.hold(b + .2, 60, -250, .5).shake(b + .8, s.D, 9, .5)
    up.talk((b, s.D - .2))
    for i, p in enumerate(men):
        p.front.hold(b + .7 + i * .12, 16, -140, .5)
        p.nod(b + .8 + i * .12, 12, .5, back=False)
    s.cam((0, 0, 40, 1.12), (a, -60, 40, 1.24), (b, -20, 50, 1.26), (s.D, 30, 40, 1.34))

    # a hundred thousand riders
    s = f.shot(0, 5)
    s.add(gold, drift(150, 1, 200, 10), drift(190, .7, 1100, 8, -1))
    for i in range(9):
        h = s.add(knight(-330 + i * 190, 412 + i % 2 * 14, i, s=.36, depth=.6))
        h.front.hand.add(spear(230))
        h.step(0, s.D, x=h.at["x"] + 190, period=.9)
    s.add(crags, sand)
    for row in range(2):
        for i in range(6):
            h = s.add(knight(-620 + i * 250 + row * 110, 720 + row * 50, i + row, s=.48 + row * .08))
            h.front.hand.add(spear(220))
            h.step(0, s.D, x=h.at["x"] + 480, period=.95)
    for i, c in enumerate(("#c4382f", PLUM, "#2b4fa0")):
        s.add(flag(60 + i * 230, 790, 430, c, seed=i).to(0, s.D, LINEAR, x=430 + i * 230))
    lord = s.add(bahman_rides(420, 852, s=.9))
    lord.step(0, s.D, x=960, period=1)
    lord.front.hold(.6, 128, -200, .6)
    s.add(dustcloud(500, 860, 1400, n=30))
    s.cam((0, -110, 30, 1.12), (s.D, 90, 40, 1.2))

    # the old man bows
    front_ = lambda: [gold, drift(150, 1, 200, 10)]
    women = lambda: balcony(half(rudabeh(130, -246, s=.68, flip=-1)), half(maid(205, -246, s=.62, flip=-1)))
    s = f.shot(1, 0, 4)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(*front_())
    for i in range(4):
        h = s.add(knight(60 + i * 190, 408, i, s=.4, depth=.6))
        h.front.hand.add(spear(230))
        s.add(flag(150 + i * 190, 408, 200, ("#c4382f", PLUM, "#2b4fa0")[i % 3], depth=.6, seed=i))
    s.add(crags, plain)
    s.add(Node(home, 1180, 700, size=1.05), women())
    s.nodes[-1].at.update(x=1180, y=700)
    lord = s.add(bahman_rides(-260, 846, s=.88))
    lord.step(0, 1.9, x=330)
    grey = s.add(Horse(1640, 846, .76, -1, "#8a5a3c", "#fbf0dc", "#3b2016", robe="#c98f28", trousers="#fbf0dc", hat="turban", beard="#fffdf6", motif="#8a5a1c"))
    grey.step(0, 1.9, x=1010)
    crew = [s.add(servant(i, 1760 + i * 110, 800 + i * 26, flip=-1)) for i in range(2)]
    for i, p in enumerate(crew):
        p.walk(.2, 2, x=1270 + i * 110, pace=.4)
        p.nod(a + 1 + i * .2, 12, .6, back=False)
    old = s.add(old_zal(900, 836, flip=-1, o=0, s=1.2))
    grey.rider.to(a - .1, .35, o=0)
    old.show(a - .1, .35)
    grey.to(a + .3, .1, sx=1)
    grey.step(a + .4, 2.4, x=1900)
    old.walk(a + .3, .9, x=760, pace=.45)
    bow_down(old, a + 1.3, 32)
    old.front.hold(a + 1.3, 56, -150, .8)
    aim(old.front, old.stick, a + 1.3, -32, .8)
    old.waist.to(b, .8, r=12)
    old.front.hold(b, 58, -134, .8)
    aim(old.front, old.stick, b, -12, .8)
    old.head.to(b, .8, r=-10)
    old.talk((b + .3, c - .2), (c, s.D - .3))
    small = boy(80, 100, s=.56, flip=-1)
    guide = rostam(-40, 100, s=.8, **OLD)
    guide.front.hold(b + 1, 90, -130, .6)
    s.add(thought(850, 262, guide, small, t=b + .2, s=.86))
    old.back.hold(c, 40, -180, .7)
    lord.head.to(c, .5, r=-5)
    s.cam((0, -30, 30, 1.1), (a, -20, 40, 1.14), (b, -40, 20, 1.14), (s.D, -80, 24, 1.2))

    # chains
    s = f.shot(1, 4, 5)
    s.add(*front_(), crags, plain, Node(home, 1090, 700, size=1.05), women())
    s.nodes[-1].at.update(x=1090, y=700)
    lord = s.add(bahman_rides(330, 846, s=.88))
    lord.front.hold(.1, 140, -170, .4)
    lord.head.talk((.1, 1.6))
    crew = [s.add(servant(i, 1200 + i * 120, 800 + i * 26, flip=-1)) for i in range(2)]
    for p in crew:
        p.head.at["r"] = 14
    old = s.add(old_zal(820, 796, flip=-1, s=1.2))
    old.head.to(.8, .8, r=16)
    guard = s.add(soldier(1130, 802, 0, s=1.1, flip=-1))
    guard.walk(0, .8, x=960, pace=.35)
    kneel = s.add(soldier(960, 804, 0, s=1.1, flip=-1, seated=True, front=(80, -40), back=(56, -36), o=0))
    guard.hide(.8, .2)
    kneel.show(.8, .2)
    kneel.lean(1, 14, .5)
    s.add(later(Node(links((-34, -14), (0, 0), (34, -14), n=7, s=.8), 820, 798, size=1.6), 1.3, .3), later(Node(links((0, 0), (40, 10), (90, 2), n=6, s=.8), 856, 788, size=1.6), 1.3, .3), flash(1.35, .25))
    s.cam((0, -60, 60, 1.24), (s.D, -40, 80, 1.44))

    # the treasure goes away
    s = f.shot(1, 5)
    s.add(dusk, far_hills([ROCK[1], ROCK[3]], 500, .35, 7), Node(home, 60, 700, size=1.05), evening)
    for i in range(5):
        beast = s.add(camel(330 + i * 300, 806, .94, -1, ("#c4382f", "#2b4fa0", "#7a559c", "#c98f28", "#2f7a56")[i]))
        beast.walk(0, s.D, x=beast.at["x"] - 420)
    s.nodes[2], s.nodes[3] = s.nodes[3], s.nodes[2]
    for i in range(2):
        p = s.add(soldier(760 + i * 420, 836, i * 2, s=1, flip=-1, front=(58, -130), back=(44, -124)))
        p.hold.add(extra(more.box(0, 0, 84, 50, ("#7a3b22", "#1f6f78")[i]), 54, -120))
        p.walk(0, s.D, x=p.at["x"] - 520, pace=.42)
    old = s.add(old_zal(1160, 800, flip=-1, s=1.2))
    old.head.at["r"] = 13
    s.add(Node(links((-34, -14), (0, 0), (34, -14), n=7, s=.8), 1160, 802, size=1.6))
    s.cam((0, 60, 50, 1.16), (s.D, 90, 60, 1.28))

    # Faramarz puts on his armour
    s = f.shot(2, 0, 1)
    s.add(sky("dawn"), sun(1260, 210), far_hills([ROCK[1], ROCK[4]], 510, .35, 17), sand)
    s.add(extra(more.tent(0, 0, 1, "#2f7a56", "#d9762b"), 210, 760, 1.15), flag(1290, 740, 300, "#2f7a56", -1), flag(1480, 760, 280, "#d9762b", -1, seed=2))
    men = [s.add(soldier(x, 800 + i % 2 * 24, (1, 4, 2, 0)[i], s=1, flip=-1)) for i, x in enumerate((1080, 1190, 1320, 1440))]
    for p in men:
        p.front.hand.add(spear(220))
        aim(p.front, p.front.hand.kids[-1], 0, 0, .01)
    m = s.D * .5
    lad = s.add(soldier(420, 830, 3, s=1.04, front=(60, -130)))
    cap = Node(helmet(0, 0, 1.2), 0, 0, size=1.6)
    lad.front.hand.add(cap)
    aim(lad.front, cap, 0, 0, .01)
    lad.walk(.2, .8, x=540, pace=.36)
    lad.front.hold(1, 88, -190, .5)
    aim(lad.front, cap, 1, 0, .5)
    hero = s.add(armour(faramarz(700, 836, "none", flip=-1, s=1.24)))
    later(hero.mail, .5, .5)
    hero.front.hold(1.1, 60, -190, .5)
    cap.to(1.6, .1, o=0)
    hero.front.hold(1.6, 30, -250, .4).hold(2.1, 34, -106, .5)
    hero.head.add(later(Node(helmet(2, -50, 1.12), size=1.8), 1.9, .2))
    hero.turn(m, 1)
    hero.front.hand.add(later(blade(165, 1.15), m, .2))
    hero.front.hold(m + .1, 60, -250, .5).shake(m + .7, s.D, 9, .5)
    hero.talk((m + .3, s.D - .3))
    for i, p in enumerate(men):
        p.front.hold(m + .7 + i * .1, 60, -220, .4)
        aim(p.front, p.front.hand.kids[-1], m + .7 + i * .1, 0, .4)
        p.talk((m + 1, s.D - .2))
    s.cam((0, -110, 60, 1.34), (m, -40, 60, 1.3), (s.D, 60, 40, 1.24))

    # three days and three nights
    s = f.shot(2, 1, 2)
    s.add(day, Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3))
    stars_, moon, light = twinkle(36, o=0), moonlight(1160, 190), sun(420, 190)
    moon.at["o"] = 0
    s.add(stars_, moon, light)
    dark = [(0, 0)]
    for k in range(3):
        t = (k + .42) * s.D / 3
        for n in (s.nodes[1], stars_, moon):
            n.to(t, .35, o=1).to(t + s.D / 6, .35, o=0)
        light.to(t, .35, o=0).to(t + s.D / 6, .35, o=1)
        dark += [(t, 0), (t + .35, .34), (t + s.D / 6, .34), (min(s.D, t + s.D / 6 + .35), 0)]
    s.add(far_hills([ROCK[1], ROCK[3], ROCK[0]], 500, .35, 21), sand)
    s.add(flag(170, 720, 260, PLUM, seed=1), flag(60, 740, 250, "#c4382f"), flag(1430, 720, 260, "#2f7a56", -1, seed=2), flag(1540, 740, 240, "#d9762b", -1))
    for q in (1, -1):
        for i in range(5):
            h = s.add(knight(800 - q * (300 + i * 130), 730 + i * 53 % 100, i + (q < 0), s=.56, flip=q))
            tool = blade(165, 1.1) if i % 2 else spear(200)
            h.front.hand.add(tool)
            h.front.hold(0, 60, -250, .01)
            h.gallop(0, 1, x=h.at["x"] + q * 170)
            for j in range(4):
                t = 1 + j * 1.2 + i * .17
                h.front.hold(t, 126, -160, .22, IN).hold(t + .35, 60, -250, .4)
            h.swing("x", 16, 1.3, i * .2, 1.1, s.D)
    s.add(dustcloud(800, 850, 1500, n=34))
    hail(s, .4, s.D - 1, 26, seed=4)
    s.wash("#0d1433", *dark)
    s.cam((0, 0, 30, 1.1), (s.D, 0, 50, 1.26))

    # the storm
    s = f.shot(2, 2, 4)
    a = s.at(1)
    s.add(sky("storm"), Node(rect(L, T, WIDE, HIGH, "#2a2436"), o=.3, depth=.15, size=.3))
    for i, (x, y, z) in enumerate(((100, 170, 2.2), (900, 150, 1.9), (1500, 220, 2))):
        s.add(Node(cloud(0, 0, 1, 1, "#6a6474", "#2a2436"), x, y, s=z, size=1.3).to(0, 20, LINEAR, x=x + 900))
    s.add(far_hills(more.NIGHT, 440, .35, 14), meadow(650, "#b3a27a", "#83765a"))
    s.add(flag(1240, 730, 260, "#2f7a56").to(a - 1.6, .7, IN, r=78))
    for i in range(6):
        h = s.add(knight(880 + i * 120, 726 + i * 47 % 100, i + 1, s=.56, flip=-1))
        h.rider.to(.5, .6, r=-10)
        h.front.hold(.5 + i * .1, 60, -230, .5)
        h.gallop(1.7 + i * .14, 2.4, x=1950 + i * 60)
        h.to(1.65 + i * .14, .25, sx=1)
    foes = [s.add(knight(-420 - i * 150, 750 + i * 37 % 90, i, s=.6)) for i in range(5)]
    for i, h in enumerate(foes):
        h.front.hand.add(spear(210) if i % 2 else blade(165, 1.1))
        h.front.hold(0, 70, -220, .01)
        h.gallop(a - 1.8, 2, x=460 - i * 150, ease=OUT)
        h.front.shake(a + .3, s.D, 14, .6)
    lord = s.add(bahman_rides(-760, 790, s=.62))
    lord.gallop(a - 1.6, 2, x=130, ease=OUT)
    friends = [s.add(knight(1010 + i * 170, 800 - i * 50, 2 - i, s=.62, flip=-1)) for i in range(2)]
    for i, h in enumerate(friends):
        h.front.hand.add(blade(165, 1.1))
        h.front.hold(a - .4, 60, -250, .4).shake(a, s.D, 16, .5)
    hero = s.add(faramarz_rides(840, 850, flip=-1, s=.9))
    hero.front.hand.add(blade(165, 1.2))
    hero.front.hold(.4, 60, -230, .5)
    hero.rear(a - .6, -18, .4, .3)
    for k in range(3):
        t = a + .8 + k * .95
        if t + .6 < s.D:
            hero.front.hold(t, 134, -150, .2, IN).hold(t + .35, 60, -250, .35)
            s.add(flash(t + .2, .18))
    s.add(Node(None, dust=dict(n=130, box=[-700, 60, 1500, 880], vx=620, vy=40, sway=30, life=2, size=[3, 11], colors=["#d9c08a99", "#8a765588", "#e8cfae77"])))
    s.add(Node(None, dust=dict(n=60, box=[-700, 60, 1500, 880], vx=900, vy=30, life=1.4, size=[1.6, 3], colors=["#f3e6cb99"], shape="line")))
    s.cam((0, 120, 40, 1.14), (a - .6, 30, 50, 1.16), (s.D, 10, 70, 1.38))

    # an empty saddle
    s = f.shot(2, 4)
    s.add(sky("red"), far_hills(more.NIGHT, 440, .35, 14), meadow(650, "#a8906c", "#6f6250"))
    m = s.D * .42
    steed = s.add(Horse(1080, 820, .8, 1, "#e9e2d6", "#2f7a56", "#8f8a96"))
    steed.hold.swing("r", 1.2, 2.4)
    hero = s.add(armour(faramarz(760, 832, s=1.22)))
    hero.front.hand.add(blade(165, 1.15).to(m - .5, .3, o=0))
    hero.front.hold(0, 60, -240, .01).hold(m - .9, 36, -100, .7)
    hero.head.to(m - .9, .6, r=-5)
    ring = [s.add(soldier(x, 816 + i % 2 * 20, i, s=1.02, flip=1 if x < 760 else -1)) for i, x in enumerate((330, 440, 1260, 1370))]
    for i, p in enumerate(ring):
        tool = spear(190)
        p.front.hand.add(tool)
        p.front.hold(0, 60, -130, .01)
        aim(p.front, tool, 0, 20, .01)
        aim(p.front, tool, .3, 48, .5)
        p.walk(.1, .8, x=p.at["x"] + (60 if i < 2 else -110), pace=.3)
        p.hide(m, .6)
    hero.hide(m, .6)
    s.add(Node(wash="#0d0a18", o=0).to(m - .1, .8, o=.62))
    s.add(Node(None, 780, 730, glow=[260, "#f0c25a55"], o=0).to(m + .5, .8, o=1))
    s.add(later(Node(helmet(0, 0, 1.5), 760, 640, s=1.3, size=2), m + .2, .2).to(m + .3, .5, IN, y=742, r=96).to(m + .8, .5, OUT, r=78, x=790))
    steed.step(m + .8, 1.4, x=1010, period=1.3)
    s.cam((0, -10, 60, 1.24), (m, -10, 70, 1.3), (s.D, 90, 80, 1.55))

    # Pashutan speaks
    s = f.shot(3, 0, 5)
    s.add(*canvas(), rug(720, 650, 1000, 200, "#1f3f4a", "#8a2433"), seat(500, 742, "#7a559c", s=1.18))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    lord = s.add(bahman(500, king_at, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(soldier(230, 800, 1, s=1.05), soldier(110, 826, 0, s=1.05), candle(330, 700, 1.05))
    for i, (x, n) in enumerate(((1180, 0), (1310, 2), (1440, 3))):
        p = s.add(noble(x, 790 + i * 16, n, s=1.04, flip=-1))
        p.nod(s.at(2) + 1 + i * .2, 11, .6, back=False)
    man = s.add(pashutan(1260, 826, flip=-1, s=1.22))
    man.walk(.2, max(1, a - 1), x=800, pace=.45)
    man.lean(a - .7, 10, .4).lean(a - .1, 0, .4)
    man.talk((a, b - .2), (b, c - .2), (c, d - .2), (d, s.D - .2))
    man.front.hold(a, 84, -140, .5).hold(b, 50, -240, .5).shake(b + .5, c - .3, 10, .6).hold(c, 90, -180, .5).hold(d, 80, -130, .6)
    man.back.hold(d, 60, -120, .6)
    man.lean(d, 10, .7)
    lord.head.to(b + .3, .5, r=9)
    lord.front.hold(b + .3, 40, -84, .6)
    giver = rostam(-70, 100, s=.86, front=(90, -140))
    taker = Person(90, 100, "#d9762b", "#1f6f78", "none", "#241914", s=.8, flip=-1, motif="#f0d078")
    gem = Node(crown(0, 0, 1.25), 20, -70, size=1.6, kids=[Node(None, glow=[80, "#fff3b088"])])
    gem.to(c + .7, .9, x=88, y=-104)
    s.add(thought(1090, 262, giver, taker, gem, t=c - .1, s=.86).to(d - .4, .4, o=0))
    bound = old_zal(0, 100, s=.9, flip=-1)
    bound.head.at["r"] = 12
    s.add(thought(1090, 262, bound, Node(links((-34, -14), (0, 0), (34, -14), n=7), 0, 100, size=1.4), t=d, s=.86, light="#c9d8ff66"))
    lord.head.to(d + .5, .7, r=15)
    s.cam((0, 0, 50, 1.14), (a, -60, 50, 1.22), (c, 20, 20, 1.14), (s.D, 0, 20, 1.18))

    # no more plunder
    s = f.shot(3, 5)
    a, c = s.at(1), s.at(3)
    s.add(dusk, drift(170, 1, 900, 8), far_hills([ROCK[4], ROCK[1]], 500, .35, 31), evening)
    s.add(extra(more.tent(0, 0, 1.15, PLUM, "#c98f28"), 330, 770, 1.2), flag(560, 740, 300, "#c4382f"))
    lord = s.add(bahman(420, 826, s=1.24))
    lord.head.at["r"] = 14
    lord.front.hold(0, 18, -140, .01)
    lord.walk(a - .5, 1, x=600, pace=.4)
    lord.head.to(a - .5, .5, r=-5)
    lord.front.hold(a - .2, 70, -230, .5).shake(a + .4, c - .3, 9, .6).hold(c, 96, -160, .4).hold(c + 1.6, 80, -110, .7)
    lord.talk((a, a + 1.6), (c, s.D - .4))
    lord.back.hold(c, -76, -150, .5)
    for i in range(2):
        p = s.add(soldier(1700 + i * 130, 780 + i * 22, i * 2, s=1.06, flip=-1, front=(58, -130), back=(44, -124)))
        p.walk(0, a, x=920 + i * 130, pace=.4)
        load = Node(more.box(0, 0, 84, 50, ("#7a3b22", "#1f6f78")[i]), 54, -120, size=1.3)
        p.hold.add(load)
        load.to(c + .4 + i * .2, .6, IN, y=8, x=76)
        p.lean(c + .3 + i * .2, 18, .5).lean(c + 1.2 + i * .2, 0, .5)
        p.front.hold(c + .4 + i * .2, 76, -70, .5).hold(c + 1.3 + i * .2, 16, -138, .6)
        p.back.hold(c + 1.3 + i * .2, -30, -100, .6)
    old = s.add(old_zal(1270, 798, flip=-1, s=1.2))
    old.head.at["r"] = 13
    cuffs = s.add(Node(links((-34, -14), (0, 0), (34, -14), n=7, s=.8), 1270, 800, size=1.6))
    guard = s.add(soldier(1400, 806, 4, s=1.06, flip=-1, seated=True, front=(80, -40), back=(56, -36)))
    guard.lean(a, 14, .5).lean(c + .3, 0, .6)
    cuffs.to(c + .1, .5, IN, x=1330, r=30).to(c + .7, .4, o=0)
    old.head.to(c + .8, .8, r=-6)
    s.cam((0, -170, 60, 1.4), (a, -110, 50, 1.24), (c, 40, 50, 1.16), (s.D, 60, 50, 1.22))

    # Rudabeh weeps
    s = f.shot(4, 0, 1)
    s.add(*hall(560, a="#1f6f78", b="#a8396b", bg="#ecd6bc", night=True), rug(800, 640, 1000, 210, "#1f3f4a", "#8a2433"))
    table_ = P("M-80 0L-70 -46H70L80 0H64L56 -30H-56L-64 0Z", "#7a3b22", INK, 1.8) + cloth("M-92 -46H92L84 -66H-84Z", "#7c1f2c")
    s.add(Node(table_, 1090, 790, s=1.15, size=1.4), Node(leopard(0, 0, 1.6), 1052, 712, size=1.6), Node(helmet(0, 0, 1.4), 1130, 716, size=1.6), candle(1230, 790, 1), candle(960, 790, .9))
    her = s.add(rudabeh(900, 834, s=1.18))
    her.head.at["r"] = 12
    her.front.hold(0, 18, -146, .01)
    her.hold.swing("r", 1.5, 1.4)
    tears(her, .3, s.D)
    girl = s.add(maid(1340, 816, flip=-1))
    girl.head.at["r"] = 13
    girl.front.hold(0, 16, -140, .01)
    old = s.add(old_zal(230, 834))
    old.head.at["r"] = 10
    old.walk(0, 2.6, x=700, pace=.62)
    her.turn(2.1, -1)
    her.front.hold(2.4, 70, -130, .6)
    old.back.hold(2.8, 62, -130, .6)
    tears(old, 3, s.D)
    ghosts = [rostam(-60, 100, s=.86, **OLD), faramarz(70, 100, s=.8)]
    s.add(thought(840, 262, *ghosts, t=3.2, s=.84))
    s.cam((0, 80, 60, 1.24), (3, 30, 12, 1.12), (s.D, 30, 12, 1.12))

    # it is not right to stay
    s = f.shot(4, 1, 3)
    a = s.at(1)
    s.add(sky("night"), twinkle(40), moonlight(330, 180), far_hills(more.NIGHT, 440, .35, 12), meadow(645, "#7fa58c", "#4f7d6c"))
    s.add(Node(home, 1090, 700, size=1.05))
    weep = half(rudabeh(165, -246, s=.7, flip=-1))
    weep.head.at["r"] = 14
    weep.front.hold(0, 18, -146, .01)
    s.add(balcony(weep))
    s.nodes[-1].at.update(x=1090, y=700)
    girl = s.add(maid(1240, 826, flip=-1))
    man = s.add(pashutan(850, 830, s=1.2))
    girl.walk(0, .9, x=1020, pace=.36)
    girl.talk((.6, a - .6))
    girl.front.hold(.6, 40, -200, .5)
    pale = Node(G(looks(man.top, "diadem", "#8d8478", False, "#ece7e6", "#c4382f", 1.12, "#6f675f"), f"translate(-1 {6 - man.top})"), size=man.body.size * 1.1, o=0)
    man.head.kids.insert(0, pale.to(1.4, .8, o=1))
    man.front.hold(1.4, 18, -138, .6)
    man.head.to(1.5, .6, r=9)
    lord = s.add(bahman(250, 834, s=1.2))
    lord.walk(a - 1.4, 1.2, x=560, pace=.4)
    man.turn(a - .2, -1)
    man.talk((a, s.D - .3))
    man.head.to(a - .2, .4, r=0)
    man.front.hold(a, 84, -150, .5).hold(a + 1.6, 40, -190, .5)
    lord.nod(s.D - 1.4, 14, .6, back=False)
    s.wash("#0d1a47", (0, .1), (s.D, .1))
    s.cam((0, 170, 40, 1.24), (a - .5, 20, 50, 1.24), (s.D, -70, 60, 1.4))

    # home at dawn
    s = f.shot(4, 3)
    s.add(sky("dawn"), sun(1160, 230, 1.2))
    s.add(ridge([(-240, 420), (160, 330), (520, 410), (860, 330), (1240, 420), (1560, 340), (1860, 390)], .4, 380, 120, [ROCK[1], ("#f6dfa4", "#e3b548", "#c98f28", "#f0c9b0", "#f9ecc4")], 5))
    s.add(Node(home, 60, 640, s=.8, depth=.8, size=.9), meadow(610, "#f0dca0", "#c9b86a"))
    m = s.D * .3
    drum = s.add(kettle(330, 820, 1.2))
    beater = s.add(soldier(210, 834, 1, s=1.1))
    for k in range(int(s.D / .55)):
        t = .1 + k * .55
        beater.front.hold(t, 84, -110, .16, IN).hold(t + .2, 60, -190, .28)
        drum.to(t + .16, .05, sy=.94).to(t + .22, .12, sy=1)
    beater.front.hand.add(extra(P("M0 10V56", "none", INK, 8) + P("M0 10V56", "none", "#c98f4a", 5) + C(0, 62, 10, "#c4382f", INK, 1.5)))
    for i in range(7):
        h = s.add(knight(640 + i * 140, 700 + i % 2 * 24, i, s=.44))
        h.step(0, s.D, x=h.at["x"] + 420, period=.95)
        if i % 2:
            h.front.hand.add(spear(220))
    for i, c in enumerate(("#c4382f", "#2b4fa0")):
        s.add(flag(820 + i * 260, 740, 270, c, seed=i).to(0, s.D, LINEAR, x=1240 + i * 260))
    friend = s.add(pashutan_rides(600, 806, s=.72))
    lord = s.add(bahman_rides(780, 850, s=.84))
    friend.step(0, s.D, x=940, period=1.05)
    lord.step(0, s.D, x=1150, period=1.05)
    lord.head.at["r"] = 7
    s.cam((0, -110, 50, 1.16), (s.D, 70, 40, 1.12))

    # a just king
    s = f.shot(5, 0, 1)
    s.add(*throne_hall, rug(800, 640, 1000, 210), seat(1010, 742, "#7a559c", s=1.18))
    lord = s.add(bahman(1010, king_at, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(pashutan(1240, 816, flip=-1), noble(1370, 832, 0, s=1.04, flip=-1))
    poor = s.add(Person(180, 832, "#a8703f", None, "cap", "#b9ada0", s=1.1, hatc="#8a5a3c", motif="#d9c08a", front=(60, -120)))
    child = s.add(Person(70, 836, "#5b6b3a", None, "cap", None, s=.72, hatc="#a8703f", motif="#d9c08a"))
    poor.walk(0, 1.5, x=720, pace=.36)
    child.walk(0, 1.5, x=590, pace=.32)
    poor.lean(1.6, 16, .5)
    bag = Node(P(cr([(-20, 20), (-24, 0), (-8, -14), (8, -14), (24, 0), (20, 20)], True), "#c98f28", INK, 1.6) + P("M-9 -14q9 -10 18 0", "none", INK, 2), 0, 8, size=1.7)
    hers = Node(bag.art, 0, 8, size=1.7)
    lord.front.hand.add(later(bag, 1.2, .2).to(2.9, .2, o=0))
    poor.front.hand.add(later(hers, 2.9, .2))
    lord.front.hold(1.6, 104, -110, .7).hold(3.1, 56, -80, .6)
    poor.front.hold(1.9, 92, -130, .6).hold(3.2, 30, -130, .6)
    lord.talk((.4, 2.4))
    s.cam((0, 20, 50, 1.16), (s.D, 70, 60, 1.34))

    # Homay takes the crown
    s = f.shot(5, 1, 4)
    a, b = s.at(1), s.at(2)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28", night=True), rug(800, 660, 1000, 190, "#7c1f2c", "#1a3277"), candle(420, 740, 1), candle(1230, 740, 1))
    s.add(Node(P(cr([(-60, 26), (-64, -30), (-20, -46), (36, -36), (46, 26)], True), "#f0c25a", INK, 1.8), 560, 742, size=1.3), bed(760, 800, 520))
    ill = bahman(0, 0, s=1.1, hat="none", front=(40, -60), back=(-20, -90))
    s.add(lying(ill, 900, 742, -82), quilt(860, 772, 300, 96, "#1f6f78"))
    girl = s.add(homay(1080, 806, flip=-1, s=1.16))
    men = [s.add(noble(-120 - i * 130, 812 + i % 2 * 20, (3, 0, 2)[i], s=1.04)) for i in range(3)]
    for i, p in enumerate(men):
        p.walk(.1 + i * .15, 1.8, x=430 - i * 120, pace=.45)
        p.nod(b + 1.4 + i * .15, 14, .5, back=False)
        p.front.hold(b + 1.4 + i * .15, 16, -140, .5)
    girl.front.hold(.4, 60, -100, .6)
    girl.head.at["r"] = 9
    gem = s.add(Node(crown(0, 0, 1.4), 800, 706, size=1.8, kids=[Node(None, glow=[100, "#fff3b077"])]))
    s.add(thought(1330, 262, Node(more.book(0, 20, 1.1), size=1.3), t=a + .3, s=.72).to(b - .3, .5, o=0))
    ill.talk((.8, a - .3), (b, s.D - 1))
    ill.front.hold(b, 90, -150, .8)
    gem.to(b + .4, 1.2, x=990, y=640)
    girl.front.hold(b + .6, 80, -150, .7)
    girl.back.hold(b + .6, 66, -140, .7)
    girl.lean(b + 1.6, 9, .6)
    s.cam((0, -60, 60, 1.18), (a, 60, 50, 1.24), (s.D, 60, 80, 1.4))

    # Homay on the throne
    s = f.shot(5, 4)
    s.add(*throne_hall, rug(800, 640, 1000, 210), seat(800, 742, "#7a559c", s=1.22))
    queen = s.add(homay(800, 742 - 40 * 1.2, "crown", s=1.2, seated=True, front=(56, -80), back=(-54, -70)))
    queen.head.to(1.2, .8, r=8).to(3, .8, r=0)
    s.add(Node(None, 800, 560, glow=[330, "#fff0b04d"]))
    wise = s.add(pashutan(1060, 812, flip=-1, s=1.12))
    folk = [s.add((lady if n == 3 else noble)(x, 822 + i % 2 * 18, n, s=1.04, flip=1 if x < 800 else -1)) for i, (x, n) in enumerate(((300, 3), (430, 0), (560, 2), (1190, 5), (1320, 3)))]
    for i, p in enumerate((*folk, wise)):
        p.lean(1.6 + i * .15, 17, .7).lean(4 + i * .15, 0, .7)
        p.front.hold(1.6 + i * .15, 18, -140, .6)
    queen.front.hold(4, 84, -130, .7)
    s.add(petals(800, 220, 1500, 30))
    s.wash("#0d0a18", (0, .6), (1.4, 0), (s.D, 0))
    s.cam((0, 0, 40, 1.4), (s.D, 0, 40, 1.12))
    return f
