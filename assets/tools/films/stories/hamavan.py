"""On the rocks of Mount Hamavan, until Rostam comes."""
import random
import tales
from cast import *
from sets import *
from stage import Film
from forud import tus, tus_rides
from houman import bizhan_rides
from kamus import kamus_rides, white_elephant
from kaveh import ox_mace
from khosrow_child import giv, giv_rides
from manuchehr import aim, later
from nowzar import lance, turanian, warrior
from puladvand import kettle, stick
from shirin import tears
from siavash_birth import gudarz
from siavash_fire import siavash
from twelve import foot, piran
from zarir import kaveh_flag

PALE, SNOWY = ("#a9b4d6", "#7f8fb0"), ("#e6edf5", "#b9cbd9")
CRAGS = {"day": tales.CORAL, "night": tales.NCORAL}


def gudarz_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#e9e2d6", "cloth": "#8a2433", "mane": "#b9ada0", "robe": "#fbf0dc", "trousers": "#c4382f", "hat": "helmet", "beard": "#fffdf6", "motif": "#c98f28", **k})


def lookout(x, y, **k):
    return Person(x, y, "#2b4fa0", "#d9762b", "helmet", "#1b1420", **{"s": .74, "front": (34, -108), "back": (-28, -102), **k})


def sorcerer(x, y, **k):
    p = Person(x, y, "#2f3f4a", "#1b1830", "turban", "#8f88b5", **{"s": .9, "motif": "#8f88b5", "skin": "#cbb9a0", **k})
    p.head.art = p.head.art.replace("#fbf6ea", "#3a3352")
    return p


def crags(points, size=90, rows=3, light="day", **k):
    """Rocks along a line, like those of the painting."""
    return Node(tales.crest(points, size, rows, CRAGS[light]), size=.85, **k)


def mountain(x, y, w, light="day"):
    """A mountain that stands alone: x, y is its top."""
    line = lambda a, h: [(x - w * a, y + h + 250), (x - w * a * .55, y + h + 105), (x, y + h), (x + w * a * .5, y + h + 90), (x + w * a, y + h + 250)]
    return Node(tales.crest(line(1, 0), 110, 4, CRAGS[light]) + tales.crest(line(.8, 150), 100, 4, CRAGS[light]) + tales.crest(line(.75, 300)[1:4], 90, 2, CRAGS[light]), size=.85)


def dragon_flag(x, y, s=1, h=470):
    """Rostam's banner; its pole stands on x, y."""
    return Node(tales.hm_banner(0, -h, h), x, y, s=s, wave=[9, .7, 2.1, 0, 0, 0], size=max(.8, 1.15 * s))


def tents(x=560, y0=490, y1=720, s=1.15, **k):
    """The enemy's camp: tents of every colour, small and far."""
    return Node(tales.hm_tents(y0, y1), x, 0, sx=s, size=1, **k)


def big_tent(x, y, s, c, c2, **k):
    return Node(tales.hm_tent(0, 0, 1, c, c2), x, y, s=s, size=max(.6, 1.2 * s), **k)


def ledge(light="day"):
    """High on the mountain: people stand on the left, at y 760 to 830; on the right it goes down to the plain."""
    c1, c2 = PALE if light == "night" else ("#cfe2b4", "#9dc08c")
    top = P(cr([(L, 660), (200, 648), (560, 664), (820, 690), (900, 780), (920, 1040), (L, 1040)], True), lg(c1, c2), INK, 1.8) + field(L + 10, 690, 800, 840, 62, .85)
    return [Node(top, size=.8), crags([(850, 700), (930, 770), (1010, 860), (1090, 960)], 92, 3, light), crags([(L, 612), (-60, 560), (90, 600), (190, 640)], 92, 2, light)]


def slope(light="day", up=1):
    """The side of the mountain. The way goes through (0, 830) and rises 24 in 100; up=-1: it goes down to the right."""
    c1, c2 = PALE if light == "night" else ("#dcd9b0", "#b3b884")
    y = lambda x: 830 - .24 * x if up > 0 else 830 - .24 * (1600 - x)
    way = P(cr([(L, y(L) - 60), (400, y(400) - 70), (1000, y(1000) - 58), (1860, y(1860) - 66), (1860, 1300), (L, 1300)], True), lg(c1, c2), INK, 1.6)
    behind = crags([(x, y(x) - 120 - q) for x, q in ((L, 20), (100, 70), (420, 10), (760, 80), (1120, 20), (1500, 70), (1860, 10))], 118, 3, light)
    front = crags([(x, y(x) + 130) for x in range(L, 1900, 260)], 96, 4, light)
    return [behind, Node(way, size=.6)], front


def torch(x, y, s=1, **k):
    return Node(P("M0 0V-60", "none", INK, 9) + P("M0 0V-60", "none", "#7a4a2a", 6), x, y, s=s, size=1.2, kids=[Node(None, 0, -78, glow=[80, "#f9b84c77"]), Node(flame([(0, 0), (4, -18), (-3, -34), (3, -50)], 11), 0, -58, wave=[4, .6, .6, x * .013 % 1, 1, 1], size=1.6)], **k)


def film():
    f = Film("hamavan", "#5b4a1f")
    night_hills, dawn_hills, day_hills = far_hills(more.NIGHT, 440, .35, 28), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 18), far_hills(None, 430, .35, 8)
    dark, sand = meadow(650, *PALE), meadow(650, *SAND, step=92)
    camp = tents()
    high, high_night = ledge(), ledge("night")

    # a lost battle
    s = f.shot(0, 0, 1)
    s.add(sky("dusk"), drift(170, 1, 300, 10), dawn_hills, sand)
    s.add(flag(1240, 780, 250, "#c4382f", seed=1))
    for i in range(5):
        h = s.add(knight(1540 - i * 190, 780 + i % 2 * 50, i, s=.62, flip=-1))
        h.rider.at["r"] = 12
        h.head.at["r"] = 14
        h.step(0, s.D, x=h.at["x"] - 330, period=1.3)
    for i in range(3):
        m = s.add(soldier(1320 + i * 150, 832 - i % 2 * 14, i + 1, s=.98, flip=-1, front=(16, -96)))
        m.head.at["r"] = 14
        m.lean(0, 9, .01)
        m.walk(0, s.D, x=m.at["x"] - 230, pace=.85)
    s.cam((0, 60, 60, 1.16), (s.D, -60, 71, 1.2))

    # snow from the mountain top
    s = f.shot(0, 1, 3)
    s.add(sky("storm"), far_hills([("#eef2fa", "#a9b9d6", "#59657f"), ("#dfe3ec", "#8f9fc4", "#3b4568")], 470, .35, 38), meadow(650, *SNOWY, flowers=False))
    a = s.at(1)
    peak = mountain(1240, 560, 300, "night")
    wizard = s.add(sorcerer(1230, 496, flip=-1))
    s.add(peak)
    wizard.front.hold(.3, 76, -236, .8).shake(1.1, a, 14, .8)
    wizard.back.hold(.3, -64, -236, .8).shake(1.1, a, 14, .9)
    wizard.talk((.6, a))
    s.add(Node(None, 1170, 280, o=0, glow=[190, "#8f88f555"]).to(.8, .8, o=1))
    for i in range(4):
        s.add(Node(cloud(0, 0, 1.6, (-1) ** i, "#4a5068", "#8f9fc4"), 1500 - i * 60, 120 + i % 2 * 40, size=1, o=0).to(.4 + i * .25, .8, o=1).to(1 + i * .2, 5, OUT, x=1180 - i * 380))
    men = [s.add(soldier(x, 790 + i % 2 * 40, i, s=1.02, front=(44, -112))) for i, x in enumerate((170, 330, 490, 650, 800))]
    for i, m in enumerate(men):
        pike = lance(230)
        m.front.hand.add(pike)
        aim(m.front, pike, 0, 0, .01)
        m.hold.swing("x", 1.8, .17, i * .2, 1.2, s.D)
        m.back.hold(1.8 + i * .1, 40, -118, .5)
        m.lean(1.8 + i * .1, 8, .6)
        m.head.to(2 + i * .1, .5, r=9)
        ice = Node(P(cr([(-13, -12), (0, -17), (14, -10), (12, 12), (-2, 16), (-14, 9)], True), "#dfeef8", "#7fa3c4", 1.6, .92), size=1.7)
        m.front.hand.add(later(ice, 2.4 + i * .15, .8))
        if i % 2 == 0:
            m.to(a - .1 + i * .15, .4, o=0)
            low = s.add(later(soldier(m.at["x"], m.at["y"], i, s=1.02, seated=True, front=(40, -40), back=(-34, -40)), a - .15 + i * .15, .35))
            low.lean(a + .4 + i * .15, 26, 1).head.to(a + .4 + i * .15, .8, r=16)
            low.head.shut(a + .9 + i * .15)
    s.add(snow(260, o=0).to(1, .8, o=1))
    s.add(Node(None, dust=dict(n=170, box=[-300, -300, 2000, 700], vx=-460, vy=260, life=2.2, size=[2, 6], colors=["#ffffff", "#eef4fb"]), o=0).to(1.3, .8, o=1))
    s.wash("#1b2440", (0, 0), (a - .2, .08), (s.D, .5))
    s.cam((0, 100, 47, 1.12), (a * .6, -60, 60, 1.16), (s.D, -130, 82, 1.24))

    # up the rocks
    s = f.shot(0, 3)
    s.add(sky("dawn"))
    back, front = slope()
    s.add(*back)
    a = s.at(1)
    y = lambda x: 818 - .24 * x
    lead, old = s.add(tus_rides(400, y(400), s=.72)), s.add(gudarz_rides(20, y(20), s=.74))
    lead.front.hand.add(spear(240))
    lead.front.hold(0, 60, -200, .01)
    lead.front.hold(1, 84, -240, .6).hold(2.4, 60, -200, .6)
    for i in range(4):
        m = s.add(soldier((235, -130, -220, -310)[i], 0, i, s=.86, front=(30, -100)))
        m.at["y"] = y(m.at["x"]) + 22
        x = m.at["x"] + 640
        m.lean(0, 9, .01)
        m.walk(0, s.D, x=x, y=y(x) + 22, pace=.75)
    for h, x in ((lead, 1090), (old, 660)):
        h.at["r"] = -13
        h.step(0, s.D, x=x, y=y(x), period=1.2)
    old.head.to(a, .8, r=14)
    old.back.hold(a, 14, -150, .8)
    tears(old, a + .6, s.D)
    gone = Node(None, kids=[portrait("helmet", b, x=x, s=.8) for x, b in ((-130, None), (0, "#4a3626"), (130, None))])
    s.add(front)
    s.add(thought(330, 262, gone, t=a + .3, s=.9))
    s.cam((0, -130, 60, 1.16), (s.D, 0, 47, 1.12))

    # every road is closed
    s = f.shot(1, 0, 2)
    s.add(sky("dusk"), drift(150, 1, 200, 10), dawn_hills, sand)
    a = s.at(1)
    s.add(kaveh_flag(110, .8).to(0, .01, x=830, y=356))
    s.add(*[soldier(x, 350 + d, i, s=.34, flip=fl, front=(40, -120), size=1) for i, (x, d, fl) in enumerate(((690, 60, -1), (755, 14, -1), (900, 20, 1), (960, 70, 1)))])
    s.add(mountain(830, 420, 370))
    for i, x in enumerate((90, 270, 440, 1170, 1350, 1530)):
        s.add(big_tent(x, 716 + i % 2 * 26, .34, ("#7a559c", "#2b4fa0", "#5a1f2b")[i % 3], "#f0c25a"))
        s.add(fire(x + 92, 740 + i % 2 * 26, 40, 46, 4, i + 1, 24))
    for i in range(8):
        side = 1 if i < 4 else -1
        x = 800 - side * (980 - i % 4 * 130)
        g = s.add(turanian(x, 790 + i % 2 * 20, s=.72, flip=side))
        pike = lance(240)
        g.front.hand.add(pike)
        aim(g.front, pike, 0, 0, .01)
        g.walk(0, a * .7, x=800 - side * (610 - i % 4 * 122), pace=.45)
    lord, mate = s.add(piran(560, 838, s=1.22)), s.add(turanian(1010, 838, s=1.16, flip=-1))
    lord.front.hold(.6, 86, -160, .6).hold(a, 92, -140, .5).hold(a + 2, 60, -112, .5)
    lord.talk((a, s.D - .4))
    mate.front.hold(a, 30, -108, .5)
    mate.nod(a + 2)
    hungry = Node(None, kids=[Node(P("M-46 -30Q-40 8 0 10Q40 8 46 -30Z", "#1f6f78", INK, 1.8) + P("M-50 -34H50V-26H-50Z", GOLD, INK, 1.4), 80, 90, size=1.3), soldier(-50, 100, 1, s=.84, seated=True, front=(12, -44), back=(-8, -44))])
    hungry.kids[1].head.at["r"] = 14
    s.add(thought(330, 285, hungry, t=a + .1, s=.9))
    s.cam((0, 0, 27, 1.06), (a, -40, 54, 1.14), (s.D, -90, 66, 1.18))

    # like fire in the night
    s = f.shot(1, 2, 3)
    s.add(sky("night"), twinkle(24), night_hills, dark)
    for i, (x, c, c2) in enumerate(((90, "#c4382f", "#f0c25a"), (420, "#2b4fa0", "#f0c25a"), (760, "#7a559c", "#e6bf73"), (1100, "#2f7a56", "#d9762b"), (1440, "#d9762b", "#7a559c"))):
        s.add(big_tent(x, 720, .72, c, c2))
        if i in (1, 3):
            s.add(fire(x, 716, 190, 200, 9, i, o=0).to(1.6 + i * .4, .7, o=1), Node(None, x, 600, o=0, glow=[250, "#f9843c66"]).to(1.6 + i * .4, .7, o=1), sparks(x, 620, 180, 280, 24, o=0).to(1.8 + i * .4, .7, o=1))
    for i in range(6):
        g = s.add(turanian(560 + i * 170, 790 + i % 3 * 18, s=.9))
        g.front.hold(.8 + i * .2, 40, -230, .3)
        g.back.hold(.8 + i * .2, -40, -230, .3)
        g.lean(1 + i * .2, 10, .3)
        g.walk(1 + i * .2, 3.4, x=1500 + i * 170, pace=.3)
    one, two = s.add(tus_rides(-160, 836, s=.8)), s.add(giv_rides(-440, 850, s=.82))
    for h, x in ((one, 1090), (two, 700)):
        h.front.hand.add(blade(165, 1.15))
        h.front.hold(0, 60, -225, .01).shake(0, s.D, 16, .5)
        h.gallop(.2, s.D - .2, x=x, ease=OUT)
    two.back.hand.add(torch(0, 14, .9))
    two.back.hold(0, -50, -190, .01)
    aim(two.back, two.back.hand.kids[-1], 0, 0, .01)
    s.cam((0, -120, 54, 1.14), (s.D, 80, 71, 1.2))

    # a ring of swords
    s = f.shot(1, 3)
    s.add(sky("night"), twinkle(24), moonlight(1200, 180), night_hills, dark, crags([(L, 640), (-60, 600), (120, 560), (280, 640)], 100, 4, "night"))
    m = s.D * .46

    def ringman(x, y, side, z):
        g = s.add(turanian(x - side * 240, y, s=z, flip=side))
        g.front.hand.add(blade(170, 1))
        g.front.hold(0, 84, -140, .01).shake(.8, m - .5, 12, .5)
        g.walk(0, 1.1, x=x, pace=.35)
        return g
    ring = [ringman(x, y, sd, z) for x, y, sd, z in ((500, 720, 1, .8), (640, 696, 1, .76), (980, 696, -1, .76), (1120, 720, -1, .8))]
    one, two = s.add(tus_rides(660, 820, s=.72, flip=-1)), s.add(giv_rides(960, 820, s=.72))
    for h in (one, two):
        h.front.hand.add(blade(165, 1.1))
        h.front.hold(0, 60, -225, .01).shake(0, s.D, 14, .6)
    ring += [ringman(x, y, sd, z) for x, y, sd, z in ((300, 800, 1, .98), (420, 838, 1, 1), (1220, 800, -1, .98), (1320, 838, -1, 1))]
    one.rear(m * .45, -14, .3, .2)
    two.rear(m * .7, -14, .3, .2)
    for i, g in enumerate(ring):
        way = 1 if i in (2, 3, 6, 7) else -1
        g.turn(m - .4 + i * .05, 1 if i in (0, 1, 4, 5) else 1)
        g.lean(m - .4, 9, .3)
        g.walk(m - .3 + i * .05, 2.6, x=g.now("x") + (1100 if way > 0 else 1500), pace=.28)
    help_ = [s.add(bizhan_rides(-200, 846, s=.8)), s.add(knight(-480, 840, 2, s=.7)), s.add(knight(-700, 846, 0, s=.7))]
    for i, h in enumerate(help_):
        h.front.hand.add(blade(165, 1.1))
        h.front.hold(0, 60, -225, .01)
        h.gallop(m - .9 + i * .1, 1.5, x=(330, 100, -80)[i], ease=OUT)
    t = m + 1.9
    for i, h in enumerate((*help_, one, two)):
        h.to(t + i * .06, .25, sx=-1)
        h.gallop(t + .3 + i * .06, 3.2, x=h.now("x") - 1500)
    s.cam((0, 0, 82, 1.24), (m, -40, 54, 1.14), (s.D, -120, 54, 1.14))

    # the dream
    s = f.shot(2)
    a, b = s.at(1), s.at(2)
    s.add(Node(rect(L, T, WIDE, HIGH, lg("#1a1440", "#5a3a78", "#d98a6f")), depth=.15, size=.3), twinkle(40), Node(None, 1000, 480, glow=[520, "#fff0b033"], o=0).to(.6, 2, o=1))
    s.add(water(640, 420, "#7f8fc4", "#3f4f8c", .95))
    light = Node(None, 700, 1010, kids=[Node(None, 0, -250, glow=[330, "#ffe9a088"]).swing("s", .05, 2.4), candle(0, 0, 2.6)])
    s.add(light.to(.4, a * .8, OUT, y=770))
    s.add(Node(P(cr([(-120, 0), (-60, -9), (0, 0), (60, -9), (120, 0)]), "none", "#eef5fb", 3) + P(cr([(-90, 16), (-40, 8), (20, 16), (80, 8)]), "none", "#eef5fb", 2.4), 700, 776, size=1).swing("sx", .16, 1.8))
    chair = s.add(Node(None, 1080, 0, o=0, kids=[Node(None, 0, 600, glow=[330, "#fff3c466"]), Node(more.throne(210, 230, "#fbf0dc"), 0, 750, s=1.2, size=1.4), siavash(0, 704, s=1.2, seated=True, flip=-1)]))
    chair.to(a - .3, 1.2, o=1).swing("y", 5, 4)
    prince = chair.kids[2]
    prince.front.hold(a + 1, 50, -80, .5).hold(b, 90, -150, .6)
    prince.hold.swing("y", -4, .4, 0, a + 1, b - .3)
    prince.head.to(a + 1, .4, r=-7).to(b, .4, r=0)
    prince.talk((a + 1.2, b - .4), (b, s.D - .4))
    s.add(crags([(L, 800), (-40, 700), (120, 680), (250, 770), (330, 860)], 110, 3, "night"))
    s.add(Node(P(cr([(L, 800), (100, 786), (400, 800), (520, 860), (540, 1040), (L, 1040)], True), lg(*PALE), INK, 1.6), size=.6))
    man = s.add(tus(330, 834, s=1.16, seated=True, front=(30, -60), back=(-34, -56)))
    man.head.shut(0)
    man.head.to(0, .01, r=15)
    man.lean(0, -6, .01)
    man.head.to(b + .8, .8, r=4)
    s.add(petals(1080, 300, 900, 18, o=0).to(a, 1, o=1))
    s.cam((0, -120, 71, 1.2), (a, 20, 54, 1.14), (s.D, 60, 77, 1.22))

    # the plain is full of tents
    s = f.shot(3, 0, 1)
    s.add(sky("dawn"), sun(1230, 190, 1.1), dawn_hills, meadow(470, "#c9d3b0", "#9db08c", flowers=False), camp, *high)
    watch, friend = s.add(giv(390, 826)), s.add(gudarz(610, 820))
    watch.front.hold(.4, 94, -170, .5)
    friend.front.hold(1, 40, -210, .5)
    friend.head.to(1.6, .6, r=8)
    s.cam((0, 240, 139, 1.5), (s.D, 20, 41, 1.1))

    # the Khaqan and Kamus
    s = f.shot(3, 1, 2)
    s.add(sky("day"), drift(150, 1, 200, 12), day_hills, meadow(630))
    for i, (x, c, c2) in enumerate(((60, "#c4382f", "#f0c25a"), (330, "#f0c25a", "#c4382f"), (560, "#2b4fa0", "#f0c25a"), (1010, "#c4382f", "#2b4fa0"), (1270, "#f0c25a", "#2f7a56"), (1530, "#2b4fa0", "#d9762b"))):
        s.add(big_tent(x, 690 + i % 2 * 12, .5, c, c2, depth=.9))
    s.add(elephant(1900, 770, .9, -1, "#1f6f78").walk(0, s.D, x=1290))
    big = s.add(white_elephant(1640, 810, 1.2))
    big.walk(0, s.D * .6, x=940)
    big.lord.front.hold(s.D * .5, 74, -130, .6)
    man = s.add(kamus_rides(1420, 850, s=.86))
    club = ox_mace(.92)
    man.front.hand.add(club)
    man.front.hold(0, 84, -96, .01)
    aim(man.front, club, 0, 14, .01)
    man.step(0, s.D * .6, x=430)
    m = s.D * .6
    man.front.hold(m, 60, -220, .6)
    aim(man.front, club, m, 0, .6)
    man.rear(m + .7, -14, .4, .3)
    s.add(dustcloud(900, 850, 1200, n=20))
    s.cam((0, 140, 66, 1.18), (s.D, -90, 60, 1.16))

    # saddle my horse
    s = f.shot(3, 2, 4)
    s.add(sky("dawn"), drift(160, 1, 300, 10), dawn_hills, meadow(470, "#c9d3b0", "#9db08c", flowers=False), camp, high[0], high[2])
    a = s.at(1)
    mount = s.add(gudarz_rides(300, 806, s=.72, robe=None))
    lad = s.add(soldier(60, 830, 1, s=1, front=(70, -150), back=(50, -140)))
    lad.walk(0, 1.4, x=170, pace=.4)
    saddle = Node(P(cr([(-52, 8), (-44, -20), (-10, -14), (30, -18), (48, -34), (54, 6), (0, 16)], True), "#8a2433", INK, 2) + P(cr([(-46, 2), (0, 8), (48, 0)]), "none", GOLD, 4), 10, -6, size=1.5)
    lad.front.hand.add(saddle)
    aim(lad.front, saddle, 0, 0, .01)
    lad.front.hold(1.3, 84, -190, .6)
    aim(lad.front, saddle, 1.3, 0, .6)
    old = s.add(gudarz(660, 826, s=1.22, flip=-1))
    old.talk((.1, a - .2), (a, s.D - .3))
    old.front.hold(.1, 88, -150, .4).hold(a, 20, -126, .6)
    old.back.hold(a, 2, -118, .6)
    old.head.to(a, .6, r=11)
    s.add(thought(1010, 285, Node(None, kids=[portrait("helmet", b, x=x, s=.85) for x, b in ((-140, "#241914"), (0, "#4a3626"), (140, None))]), t=a, s=.95))
    s.add(high[1])
    s.cam((0, -140, 82, 1.24), (s.D, -90, 63, 1.17))

    # a banner with a dragon
    s = f.shot(3, 4)
    s.add(sky("gold"), sun(1330, 170), dawn_hills, meadow(560, *SAND, step=92), Node(P(rib([(1700, 520), (1450, 600), (1180, 640), (1040, 740), (1000, 900)], [10, 22, 40, 66, 110], 30), "#f6e6c8", "#c9a06f", 2), size=.7))
    a = s.at(1)
    crowd = Node(None, 1450, 610, s=.32, kids=[dragon_flag(40, 0, .9)] + [knight(-240 + i * 150, 10 + i % 2 * 30, i, s=.6, flip=-1) for i in range(5)] + [rakhsh(-420, 40, True, s=.72, flip=-1)])
    for h in crowd.kids[1:]:
        h.step(0, s.D, period=1)
    s.add(crowd.to(0, s.D, LINEAR, x=1190, y=700, s=.72))
    s.add(Node(None, 1450, 610, dust=dict(n=50, box=[-150, -20, 150, 14], vx=30, vy=-34, sway=16, life=1.8, size=[6, 20], colors=["#e8cfae88", "#d9b88a77"])).to(0, s.D, LINEAR, x=1190, y=706))
    man = s.add(lookout(250, 500))
    s.add(*high[:2], crags([(L, 590), (-20, 520), (160, 486), (330, 510), (440, 610)], 104, 3))
    man.front.hold(0, 96, -190, .3).shake(.4, s.D, 9, .5)
    man.back.hold(0, -40, -230, .3)
    man.talk((0, a - .2), (a, s.D - .3))
    old = s.add(gudarz(560, 830, s=1.18, flip=-1))
    old.head.to(.2, .4, r=-10)
    old.turn(a - .2, 1)
    old.head.to(a - .1, .4, r=0)
    old.front.hold(a + .3, 60, -224, .5)
    old.back.hold(a + .3, -56, -220, .5)
    old.swing("y", -7, .6, 0, a + .8, s.D)
    s.cam((0, -130, 60, 1.16), (a, -20, 47, 1.12), (s.D, 130, 82, 1.24))

    # Kamus charges
    s = f.shot(4, 0, 2)
    foot_ = crags([(L, 560), (-60, 430), (120, 400), (260, 520), (380, 660)], 120, 5)
    field_ = [sky("red"), drift(160, 1.1, 800, 14), dawn_hills, sand]
    s.add(*field_, foot_)
    for i in range(3):
        m = s.add(soldier(150 + i * 120, 740 + i % 2 * 10, i, s=.76, front=(44, -116)))
        m.front.hand.add(spear(200))
    man = s.add(kamus_rides(1900, 846, s=1))
    club = ox_mace(.95)
    man.front.hand.add(club)
    man.front.hold(0, 60, -220, .01)
    aim(man.front, club, 0, -10, .01)
    a = s.at(1)
    man.gallop(0, s.D - .8, x=690, ease=OUT)
    for k in range(4):
        aim(man.front, club, .4 + k * .7, 40 if k % 2 == 0 else -20, .6)
    man.talk = man.head.talk
    man.talk((a, s.D - .4))
    s.add(Node(None, 1900, 850, dust=dict(n=26, box=[-60, -10, 200, 8], vx=60, vy=-26, life=1.3, size=[6, 18], colors=["#e8cfae88"])).to(0, s.D - .8, OUT, x=690))
    s.cam((0, 180, 54, 1.14), (s.D, -40, 66, 1.18))

    # until it was dark
    s = f.shot(4, 2)
    s.add(*field_, Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c", "#4a76b4")), depth=.15, o=0, size=.3).to(s.at(1) + .8, 2.4, o=1), twinkle(26, o=0).to(s.at(1) + 1.6, 1.4, o=1))
    s.add(dawn_hills, sand, foot_)
    a = s.at(1)
    one, two = s.add(giv_rides(-100, 800, s=.8)), s.add(tus_rides(-360, 848, s=.8))
    for h, x in ((one, 540), (two, 290)):
        h.front.hand.add(blade(165, 1.15))
        h.front.hold(0, 60, -225, .01)
        h.gallop(0, 1.5, x=x, ease=OUT)
    man = s.add(kamus_rides(1290, 846, s=.96))
    pole = lance(330)
    man.front.hand.add(pole)
    man.front.hold(0, 100, -128, .01)
    aim(man.front, pole, 0, 84, .01)
    man.gallop(.2, a - .5, x=1140)
    t = a + .5
    one.front.hold(t - .2, 122, -130, .2, IN)
    s.add(flash(t, .55, "#fff3c4", .4))
    pole.to(t, .02, o=0)
    stump = lance(130)
    stump.art = P("M0 90V-60", "none", INK, 6) + P("M0 90V-60", "none", "#a8743f", 3.6)
    man.front.hand.add(later(stump, t, .02))
    aim(man.front, stump, 0, 84, .01)
    s.add(Node(G(more.spear(0, 60, 150, 0), ""), 800, 560, r=-84, o=0, size=1.4).to(t, .02, o=1).to(t, .8, IN, x=600, y=822, r=-275))
    man.rear(t + .1, -12, .3, .1)
    one.front.hold(t + .4, 60, -220, .4)
    two.hide(t + .5, .3)
    walker = s.add(later(tus(360, 838, s=1.14), t + .5, .3))
    walker.front.hand.add(blade(165, 1.1))
    walker.front.hold(t + .6, 60, -222, .3)
    walker.walk(t + .8, 1.2, x=800, pace=.34)
    for k in range(4):
        q = t + 1.7 + k * 1.1
        if q < s.D - 1:
            walker.front.hold(q, 104, -140, .18, IN).hold(q + .3, 56, -222, .4)
            s.add(Node(None, 940, 640, o=0, glow=[80, "#ffffffdd"]).to(q + .18, .05, o=1).to(q + .25, .25, o=0))
    man.front.hold(t + 1, 70, -190, .4).shake(t + 1.6, s.D, 26, .8)
    aim(man.front, stump, t + 1, 60, .4)
    s.wash("#0d1a47", (0, 0), (a + 1, 0), (s.D, .4))
    s.cam((0, 0, 47, 1.12), (a, 40, 71, 1.2), (s.D, 20, 60, 1.16))

    # Rostam in the night
    s = f.shot(5, 0, 3)
    s.add(sky("night"), twinkle(36), moonlight(1250, 170), night_hills, dark)
    a, b = s.at(1), s.at(2)
    for i in range(11):
        x = 760 + i * 173 % 900
        s.add(torch(x + 420, 690 + i % 3 * 16, .42).to(0, a + 1, LINEAR, x=x + 60))
    s.add(crags([(L, 600), (-80, 440), (90, 380), (250, 500), (340, 640)], 120, 5, "night"))
    hold_ = s.add(noble(1310, 822, 4, s=1.06, flip=-1, hat="helmet", front=(34, -130)))
    s.nodes.insert(-1, dragon_flag(1276, 822, 1.05))
    s.add(rakhsh(1100, 826, s=.76, flip=-1)).hold.swing("sy", .012, 1.4)
    hero = s.add(rostam(1000, 836, s=1.26, flip=-1, front=(34, -106)))
    old_ride = s.add(gudarz_rides(-150, 760, s=.76))
    old_ride.at["r"] = 6
    old_ride.step(.3, b - a + .8 if a < 1 else a, x=380, y=836, period=.8)
    t = .3 + (b - a + .8 if a < 1 else a)
    old_ride.to(t - .3, .3, r=0)
    bare_ = later(gudarz_rides(380, 836, s=.76, robe=None), t + .1, .25)
    s.nodes.insert(s.nodes.index(old_ride), bare_)
    old_ride.hide(t + .1, .25)
    old = later(gudarz(400, 834, s=1.24), t + .1, .25)
    s.nodes.insert(s.nodes.index(hero), old)
    old.walk(t + .4, 1.2, x=770, pace=.36)
    hero.walk(t + .5, 1.1, x=862, pace=.4)
    m = t + 1.5
    old.front.hold(m - .7, 90, -160, .4).hold(m, 114, -140, .5)
    hero.front.hold(m - .7, 90, -160, .4).hold(m, 114, -140, .5)
    hero.back.hold(m, 40, -120, .5)
    old.head.to(m + .2, .6, r=9)
    hero.head.to(m + .2, .6, r=9)
    tears(old, m + .3, s.D)
    tears(hero, m + .5, s.D)
    s.cam((0, -60, 47, 1.12), (m, 20, 66, 1.18), (s.D, 60, 97, 1.3))

    # like fish on dry land
    s = f.shot(5, 3, 4)
    s.add(sky("night"), twinkle(36), night_hills, dark, dragon_flag(1190, 800, 1.05))
    old, hero = s.add(gudarz(600, 834, s=1.26)), s.add(rostam(960, 836, s=1.28, flip=-1, front=(34, -106)))
    old.talk((.1, s.D - .5))
    old.front.hold(.2, 86, -140, .5)
    hero.front.hold(1, 92, -124, .6)
    hero.head.to(.8, .5, r=8)
    fish = Node(P(cr([(-52, 0), (-20, -22), (24, -18), (50, 0), (24, 17), (-20, 20)], True), "#d9864a", INK, 1.8) + P("M-46 0L-82 -24L-74 0L-82 24Z", "#c4562a", INK, 1.6) + "".join(P(f"M{x} -13q9 13 0 26", "none", "#8a3a1c", 1.8) for x in (-22, -6, 10)) + C(32, -5, 4.6, "#fff", INK, 1) + C(33, -5, 2.2, "#111"), size=1.4)
    dry = Node(P(cr([(-190, 90), (-120, 38), (0, 26), (130, 40), (190, 90)], True), "#e2bd8c", INK, 1.6) + "".join(P(f"M{x} {y}l16 9l12 -7M{x + 16} {y + 9}l-3 14", "none", "#a8743f", 2) for x, y in ((-100, 74), (-20, 66), (60, 74))), size=1.2)
    school = [dry]
    for i, (x, y, z) in enumerate(((-90, 22, .72), (15, 4, .8), (100, 26, .66))):
        school.append(Node(fish.art, x, y, s=z, size=1.3).swing("r", 24, .7, i * .3).swing("y", -13, .7, i * .3 + .2))
    s.add(thought(770, 275, *school, t=.3, s=.95))
    s.cam((0, 0, 60, 1.16), (s.D, 0, 77, 1.22))

    # round a candle
    s = f.shot(5, 4, 5)
    s.add(sky("night"), twinkle(30), moonlight(330, 170), night_hills, dark, extra(more.tent(0, 0, 1, "#2f7a56", "#f0c25a"), 1300, 770, 1.35), dragon_flag(1080, 770, .95))
    s.add(rug(800, 690, 1120, 160, "#7c1f2c", "#1a3277"))
    ring = [s.add(rostam(800, 744, s=1.16, seated=True)), s.add(gudarz(560, 770, s=1.1, seated=True, front=(40, -70))), s.add(giv(1040, 770, s=1.1, seated=True, flip=-1, front=(40, -70)))]
    s.add(candle(800, 836, 1.25))
    ring += [s.add(tus(390, 834, s=1.14, seated=True, front=(40, -70))), s.add(foot(1, 1, 1210, 834, s=1.12, seated=True, flip=-1, front=(40, -70)))]
    step = (s.D - .4) / 4
    for i, p in enumerate((ring[1], ring[3], ring[2], ring[4])):
        p.talk((.2 + i * step, .1 + (i + 1) * step))
        p.front.hold(.2 + i * step, 84, -118, .4).hold(.1 + (i + 1) * step, 40, -76, .4)
    ring[0].head.to(.8, .5, r=9)
    ring[0].front.hold(1, 16, -118, .6)
    s.cam((0, 0, 60, 1.16), (s.D, 0, 102, 1.32))

    # an army like the sea
    s = f.shot(5, 5, 7)
    s.add(sky("dawn"), sun(1180, 330, 1.3).to(0, 3, OUT, y=190), dawn_hills, meadow(470, "#c9d3b0", "#9db08c", flowers=False), camp)
    a = s.at(1)
    for row in range(3):
        band = Node(None, kids=[Node(None, 640 + i * 118 + row * 40, 640 + row * 54, kids=[warrior(0, 0, i + row, s=.2 + row * .04, flip=-1)]) for i in range(9)])
        s.add(band.swing("y", 7, 2.4, row * .3))
    r = random.Random(6)
    s.add(Node("".join(more.spear(r.uniform(620, 1800), r.uniform(600, 760), r.uniform(60, 90), r.uniform(-6, 6)) for _ in range(90)), size=1).swing("x", 9, 3))
    for i in range(3):
        wave = P(cr([(560 + k * 70, 8 * (-1) ** k) for k in range(20)]), "none", "#eef5fb", 5)
        s.add(Node(wave, 0, 610 + i * 56, o=0, size=1).swing("x", 26, 3, i * .3).to(1.6 + i * .3, .9, o=.75).to(a + .6, 1, o=0))
    s.add(*high)
    hero = s.add(rostam(60, 832, s=1.24, front=(34, -106)))
    hero.walk(0, min(2.4, a * .6), x=560, y=812, pace=.55)
    m = min(2.4, a * .6)
    hero.front.hold(m, 40, -216, .5).hold(a, 34, -106, .6)
    hero.head.to(m + .3, .6, r=7).to(a, .5, r=-6)
    friend = s.add(gudarz(330, 830, s=1.12, o=0).show(m - .4, .4))
    friend.front.hold(m + .4, 20, -126, .6)
    s.cam((0, -60, 41, 1.1), (m + 1, 80, 47, 1.12), (s.D, -120, 111, 1.36))

    # down from the mountain
    s = f.shot(5, 7)
    s.add(sky("day"), sun(1250, 160), drift(150, 1, 300, 14))
    back, front = slope(up=-1)
    s.add(*back)
    y = lambda x: 818 - .24 * (1600 - x)
    s.nodes.pop()
    ground = s.add(back[1])
    pole = kaveh_flag(300, .9)
    march = [tus_rides(520, 0, s=.62), giv_rides(300, 0, s=.62), bizhan_rides(80, 0, s=.6), gudarz_rides(-150, 0, s=.62)] + [knight(-360 - i * 170, 0, i, s=.56) for i in range(5)]
    for i, h in enumerate(march):
        x0 = h.at["x"]
        h.at.update(y=y(x0) + 8, r=12)
        h.front.hand.add(spear(210) if i > 3 else blade(165, 1))
        h.front.hold(0, 60, -215, .01).shake(.5, s.D, 9, .7)
        s.add(h.step(0, s.D, x=x0 + 760, y=y(x0 + 760) + 8, period=.9))
    x0 = 610
    pole.at.update(x=x0, y=y(x0) - 60, r=4)
    s.add(pole.to(0, s.D, LINEAR, x=x0 + 760, y=y(x0 + 760) - 60))
    bearer = s.add(knight(x0 - 30, y(x0) + 14, 1, s=.62, r=12))
    bearer.step(0, s.D, x=x0 + 730, y=y(x0 + 760) + 14, period=.9)
    s.add(front)
    s.add(Node(P(cr([(L, 760), (100, 740), (420, 752), (640, 800), (700, 1040), (L, 1040)], True), lg("#cfe2b4", "#9dc08c"), INK, 1.8), size=.6))
    hero = s.add(rostam(470, 838, s=1.18, front=(34, -106)))
    hero.front.hold(.4, 90, -210, .5).shake(1, s.D - 1, 12, .8)
    for i, x in enumerate((90, 300)):
        beater = s.add(soldier(x - 62, 834, i, s=1.02, front=(70, -150), back=(50, -130)))
        drum = s.add(kettle(x + 30, 838, .86))
        for arm in (beater.front, beater.back):
            rod = stick()
            arm.hand.add(rod)
            aim(arm, rod, 0, 60, .01)
        q, k = .2 + i * .2, 0
        while q < s.D - .6:
            arm = (beater.front, beater.back)[k % 2]
            arm.hold(q, 72, -106, .14, IN).hold(q + .16, 66, -160, .24)
            drum.to(q + .13, .05, sy=.94 * .86 / .86).to(q + .2, .12, sy=1)
            q, k = q + .45, k + 1
    s.cam((0, -130, 54, 1.14), (s.D, 40, 34, 1.08))
    return f
