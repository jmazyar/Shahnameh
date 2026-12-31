"""Esfandiar between the four iron pillars."""
import tales
from cast import *
from sets import *
from stage import Film
from afrasiab_end import EVIL, STAND
from esfandiar import prince, rides, shah
from esfandiar_labours import arjasp, sister
from hushang import smoke
from kamus import line, noose, whirl
from manuchehr import aim, later
from shideh import Fighter
from shirin import tears
from twelve import PURPLE, RED, champion, foot
from zarir import golden_mace, jamasp, kaveh_flag, lost

IRON, STEEL, WINE, YELLOW = "#c3cbd6", "#8793a3", "#8a2433", "#dba93a"
FLOOR = 590
PILLARS = ((570, 650, 400, 28), (1030, 650, 400, 28), (330, 826, 500, 38), (1270, 826, 500, 38))  # x, foot, height, width


def bare_head(p):
    """No crown any more, only his long hair."""
    p.head.add(Node(G(tales.jz_hat("none", "#241914", RED), "translate(-3.6 167.6) scale(.772)"), size=1.6))
    return p


def captive(x, y, **k):
    """Esfandiar in the fortress, as in the painting: in his yellow shirt, without a crown."""
    p = bare_head(Person(x, y, YELLOW, None, "none", "#241914", **{"s": 1.24, "motif": WINE, "sash": RED, **STAND, **k}))
    d = 48 if p.seated else 0
    p.hold.kids.insert(2, Node(P(cr([(-15, -188 + d), (17, -188 + d), (3, -146 + d)], True), "#f6d9bd", INK, 1.1), size=1.5))
    return p


def cuffs(p):
    """Irons on both wrists; they are p.irons."""
    p.irons = [Node(rect(-9, -13, 18, 13, STEEL, INK, 1.6), size=1.5) for _ in range(2)]
    p.front.hand.add(p.irons[0])
    p.back.hand.add(p.irons[1])
    return p


def chain(x0, y0, x1, y1, sag=20, **k):
    """A chain between two places; it hangs from the first one."""
    dx, dy = x1 - x0, y1 - y0
    n = max(4, int((math.hypot(dx, dy) + sag * .6) / 21) // 2 * 2)
    return Node(tales.ec_chain([(0, 0), (dx * .5, dy * .5 + sag), (dx, dy)], n, .95, IRON), x0, y0, size=1.3, **k)


def pillars(s, which=(0, 1, 2, 3)):
    out = []
    for i in which:
        x, y, h, w = PILLARS[i]
        out.append(s.add(Node(tales.ec_pillar(0, 0, h, w), x, y, size=1.1)))
    return out


def ring_of(i):
    """Where the ring of a pillar is."""
    x, y, h, _ = PILLARS[i]
    return x, y - h * .52


def fortress(s, walls, light="dusk"):
    """The court of the castle in the mountains, with the two pillars at the back."""
    s.add(sky(light), drift(120, 1, 300, 8), *walls)
    return pillars(s, (0, 1))


def court():
    """The mountains, the wall and the paving; drawn once for all shots."""
    o = tiles(L, 250, WIDE, FLOOR - 250, "#1f6f78", "#c4382f", "#e9b98f", 26) + rect(L, 250, WIDE, 46, "#1f3a8a", GOLD, 2.4) + vine(L + 6, 273, L + WIDE - 6, 273, 16, GOLD, 72, "#e6c36a") + merlons(L, 250, WIDE, more.TE, 32)
    o += rect(676, 306, 248, FLOOR - 306, "#1f3a8a", GOLD, 3) + P(archp(696, FLOOR, 208, 264), GOLD, INK, 2) + P(archp(708, FLOOR, 184, 246), "#5a1f2b", INK, 1.4) + P(f"M800 350V{FLOOR}", "none", GOLD, 4) + "".join(vine(X, FLOOR - 10, X, 430, 15, GOLD, 50, "#e6c36a") for X in (756, 844))
    for X in (150, 1360):
        o += P(archp(X, 510, 92, 160), GOLD, INK, 2) + P(archp(X + 10, 510, 72, 142), "#1a3277", INK, 1.2) + "".join(P(f"M{X + j} 370V510", "none", "#a9b4c4", 4) for j in (28, 46, 64))
    return [ridge([(-240, 210), (100, 130), (420, 60), (800, 40), (1180, 70), (1500, 140), (1860, 220)], .7, 320, 116, None, 5), Node(o, size=.8), Node(tales.ec_court(L, FLOOR, WIDE, T + HIGH - FLOOR), size=.8)]


def smith(n, x, y, **k):
    robe, hat, beard, motif = (("#a8743f", "#fbf6ea", "#4a3626", "#8a5a3c"), ("#6b7f8f", RED, "#1b1420", "#4f6070"))[n]
    p = Person(x, y, robe, None, "cap", beard, **{"s": 1.08, "skin": more.SK2, "sash": "#5a3620", "motif": motif, "hatc": hat, **STAND, **k})
    p.hammer = Node(tales.ec_hammer(0, 0, 0, .8), size=1.4)
    p.front.hand.add(p.hammer)
    p.front.hold(0, 60, -130, .01)
    aim(p.front, p.hammer, 0, 10, .01)
    return p


def strike(p, *times):
    """The hammer comes down at these times."""
    for t in times:
        p.front.hold(t - .5, 76, -214, .32).hold(t - .12, 92, -112, .12, IN).hold(t + .12, 70, -140, .2)
        aim(p.front, p.hammer, t - .5, 12, .32)
        aim(p.front, p.hammer, t - .12, 84, .12)
        aim(p.front, p.hammer, t + .12, 40, .2)


def spark(s, t, x, y, n=16, big=1):
    s.add(Node(None, x, y, o=0, dust=dict(n=n, box=[-5, -5, 5, 5], vy=-40 * big, sway=60 * big, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c", "#f08a2c"])).to(t, .04, o=1).to(t + .26, .2, o=0))


def feathers(p, s=1):
    """Two feathers on the Turanian hat."""
    p.head.add(Node(P(rib([(-8, -72), (-26, -110), (-18, -144)], [4, 8, 1], 12), "#fbf6ea", INK, 1.2) + P(rib([(12, -72), (28, -110), (44, -136)], [4, 8, 1], 12), RED, INK, 1.2), s=s, size=1.5, behind=True))
    return p


def messenger(x, y, **k):
    """Jamasp in the clothes of Turan."""
    return feathers(Person(x, y, "#d9762b", "#2f6f6a", "cap", "#f7f3ea", **{"s": 1.12, "hatc": "#2a2233", "sash": RED, "hair": "#8d8478", **STAND, **k}))


def messenger_rides(x, y, **k):
    return feathers(Horse(x, y, **{"s": .78, "col": "#8f8a96", "cloth": "#d9762b", "mane": "#4a4560", "robe": "#2f6f6a", "trousers": "#d9762b", "hat": "cap", "hatc": "#2a2233", "beard": "#f7f3ea", **k}), 1.08)


def farshidvard(x, y, hat="none", **k):
    return Person(x, y, "#3a7a9a", None, hat, "#4a3626", **{"s": 1.1, "motif": "#dfe7ee", "sash": "#c98f28", **STAND, **k})


def son_rides(i, x, y, **k):
    """Bahman, Nushazar and Mehrnush."""
    robe, trousers, col, cl = (("#2b4fa0", "#8a2433", "#8a5a3c", "#c98f28"), ("#f0c25a", "#2b4fa0", "#e9e2d6", "#2b4fa0"), ("#2f7a56", "#d9762b", "#6a3a2a", "#2f7a56"))[i]
    return Horse(x, y, **{"s": .68, "col": col, "cloth": cl, "mane": mix(col, "#000000", .45), "robe": robe, "trousers": trousers, "hat": "helmet", **k})


def gorgsar_rides(x, y, **k):
    return Horse(x, y, **{"s": .82, "flip": -1, "col": "#5a4238", "cloth": PURPLE, "mane": "#1b1118", "robe": "#3f5a5a", "trousers": "#2a2233", "hat": "cap", "hatc": "#8a2433", "beard": "#7a3a1c", "motif": "#dfe7ee", **k})


def shirtless(x, y, **k):
    """Esfandiar after he has given his red coat away."""
    return Person(x, y, "#c9a24a", None, "crown", "#241914", **{"motif": "#7c1f2c", "s": 1.16, "sash": RED, **STAND, **k})


def shroud(x, y, w=300, **k):
    """His brother, wrapped in the red coat."""
    return Node(cloth(cr([(-w / 2, 6), (-w / 2 + 8, -34), (-w * .36, -52), (-w * .2, -40), (0, -56), (w * .3, -38), (w / 2 - 8, -30), (w / 2, 6)], True), "#7c1f2c", GOLD, 20), x, y, size=1.3, **k)


def film():
    f = Film("esfandiar-chains", "#1c2350")
    palace = hall(560, a="#2b4fa0", b="#c98f28")
    walls, dark_hills, war_hills, war_ground = court(), far_hills(more.NIGHT, 440, .35, 25), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 4), meadow(630, "#dcd09c", "#aea069")

    # a whisper
    s = f.shot(0, 0, 3)
    s.add(*palace, rug(800, 620, 1000, 230), seat(1090, 742, "#2b4fa0", s=1.18))
    a, b = s.at(1), s.at(2)
    ruler = s.add(shah(1090, 698, flip=-1, seated=True))
    son = s.add(prince(-60, 826, **STAND))
    s.add(noble(210, 800, 1, s=1.02), noble(330, 790, 0, s=1.02))
    son.walk(0, 1.7, x=600, pace=.42)
    son.lean(1.9, 14, .4).lean(2.8, 0, .4)
    ruler.front.hold(1.8, 96, -140, .5).hold(a, 56, -80, .5)
    son.turn(a - .5, -1)
    son.walk(a - .3, 1.7, x=60, pace=.42)
    liar = s.add(Person(1500, 806, "#5b6b3a", "#2a2233", "turban", "#3b2a22", s=1.1, flip=-1, hatc="#5b6b3a", front=(24, -130), back=(10, -120)))
    liar.walk(a - .6, 1.6, x=1225, pace=.5)
    liar.lean(a + 1, 11, .4).lean(b + .6, 0, .5)
    liar.front.hold(a + 1, 40, -172, .4)
    liar.talk((a + 1.1, b - .1))
    ruler.head.to(a + 1.2, .5, r=-9).to(b, .5, r=9)
    ruler.front.hold(b, 20, -132, .6)
    vision = Node(None, 0, 92, s=.68, kids=[seat(0, 44, "#2b4fa0", s=1), prince(0, 6, seated=True, s=1.1, front=(56, -80), back=(-54, -70))])
    s.add(thought(800, 320, vision, t=a + 1.6, s=.95, light=EVIL))
    s.cam((0, -60, 40, 1.12), (a, 40, 50, 1.16), (s.D, 170, 60, 1.4))

    # in chains
    s = f.shot(0, 3, 5)
    s.add(*palace, rug(800, 660, 900, 180), seat(1240, 742, "#2b4fa0", s=1.12))
    a = s.at(1)
    ruler = s.add(shah(1240, 700, flip=-1, seated=True))
    for i, x in enumerate((130, 250, 370)):
        p = s.add(noble(x, 796, i, s=1.02))
        p.head.to(2 + i * .3, .6, r=13)
        p.front.hold(a - 1 + i * .3, 20, -138, .6)
    man = s.add(prince(740, 832, front=(34, -112), back=(20, -108), s=1.2))
    bare = s.add(later(bare_head(Person(740, 832, "#c9a24a", "#7c1f2c", "none", "#241914", motif="#7c1f2c", s=1.2, front=(34, -112), back=(20, -108))), .95, .1))
    man.hide(1, .1)
    s.add(later(Node(crown(0, 0, 1.3), 741, 564, size=1.7), .95, .05).to(1.05, .8, x=530, y=700).to(2, .4, o=0))
    ruler.front.hold(.1, 104, -170, .4).hold(2.6, 56, -80, .6)
    ruler.talk((.1, 1.1))
    men = [s.add(smith(i, x, 836, flip=flip)) for i, (x, flip) in enumerate(((-60, 1), (1660, -1)))]
    men[0].walk(0, 1.4, x=590, pace=.24)
    men[1].walk(0, 1.4, x=905, pace=.24)
    strike(men[0], 2.2, 3.4)
    strike(men[1], 2.8, 4)
    for i, t in enumerate((2.2, 2.8, 3.4, 4)):
        spark(s, t, 740 + (-30, 60)[i % 2], 705)
    cuffs(bare)
    for n in bare.irons:
        later(n, 2.2 if n is bare.irons[0] else 2.8, .1)
    irons = [chain(26, -112, 22, -6, 0), chain(-26, -108, -18, -6, 0), chain(-22, -4, 26, -4, 14)]
    for i, n in enumerate(irons):
        bare.hold.add(later(n, 2.3 + i * .5, .15))
    for m, x in zip(men, (440, 1010)):
        m.walk(a - .3, .7, x=x, pace=.3)
    bare.head.to(a, .5, r=-5)
    bare.talk((a, s.D - .4))
    ruler.head.to(a + 2, .7, r=12)
    s.cam((0, 0, 50, 1.16), (a, -20, 60, 1.28), (s.D, -10, 80, 1.44))

    # an elephant carries him
    s = f.shot(0, 5, 5.42)
    s.add(sky("gold"), sun(300, 190), drift(170, 1, 800, 12), far_hills([ROCK[1], ROCK[3]], 400, .3, 5))
    s.add(ridge([(560, 560), (760, 430), (980, 330), (1240, 290), (1500, 330), (1860, 420)], .6, 360, 118, None, 6), Node(more.castle(1080, 330, 260, 130, "#1f6f78", RED), depth=.6, size=1), meadow(660, "#dcd59a", "#b3ab6c"))
    big = s.add(elephant(420, 836, 1.16, cl="#7c1f2c"))
    him = cuffs(bare_head(Person(0, -160, "#c9a24a", "#7c1f2c", "none", "#241914", motif="#7c1f2c", s=.94, seated=True, front=(30, -70), back=(12, -66))))
    him.hold.add(chain(28, -66, 14, -66, 24))
    him.head.at["r"] = 10
    big.hold.add(him)
    big.walk(0, s.D + .3, x=760)
    for i, x in enumerate((100, 800)):
        g = s.add(soldier(x, 838, i, s=1))
        g.front.hand.add(spear(220))
        g.walk(0, s.D + .3, x=x + 340, pace=.5)
    s.cam((0, -120, 30, 1.12), (s.D, 80, 10, 1.1))

    # four iron pillars
    s = f.shot(0, 5.42)
    fortress(s, walls, "dusk")
    him = cuffs(captive(800, 786, seated=True, front=(78, -124), back=(-78, -124)))
    links = [chain(*ring_of(1), 897, 632, 26), chain(*ring_of(0), 703, 632, 26)]
    s.add(*links, him)
    low = [chain(PILLARS[2][0], 760, 740, 790, 40), chain(PILLARS[3][0], 760, 860, 790, 40)]
    s.add(*low)
    pillars(s, (2, 3))
    men = [s.add(smith(0, 200, 838)), s.add(smith(1, 1400, 838, flip=-1))]
    strike(men[0], .9, 2.1, 3.3)
    strike(men[1], 1.5, 2.7)
    for i, t in enumerate((.9, 1.5, 2.1, 2.7, 3.3)):
        spark(s, t, (300, 1300)[i % 2], 716)
    him.head.to(.6, 1, r=-8).to(2.4, .9, r=13)
    s.cam((0, 0, 70, 1.4), (s.D, 0, 10, 1.06))

    # the King of Turan
    s = f.shot(1, 0, 2)
    s.add(sky("red"), drift(170, 1, 300, 14, c="#e8b79a", c2="#8a4a3a"), far_hills([ROCK[1], ROCK[3]], 420, .35, 8), Node(more.castle(130, 680, 420, 300, "#c98f28", "#2b4fa0"), depth=.85, size=.9), smoke(320, 400, 90, -60, 40), meadow(650, *SAND, step=100))
    a = s.at(1)
    foe = s.add(Horse(1800, 846, .84, -1, "#2b2630", "#5a2a52", robe="#5a2a52", trousers="#2f5a3a", hat="crown", beard="#1b1420", motif="#d9a93a"))
    men = [s.add(champion(-1, i, 1500 + i * 190, 744 + i % 2 * 26, s=.56)) for i in range(5)]
    for i, h in enumerate(men):
        s.nodes.remove(h)
        s.nodes.insert(s.nodes.index(foe), h)
        h.front.hand.add(blade(165))
        h.front.hold(0, 60, -236, .01).shake(.2, a, 22, .6)
        h.gallop(0, a - .2, x=500 + i * 170)
        h.hide(a - .1, .4)
    foe.gallop(0, a - .4, x=800)
    foe.front.hold(.3, 104, -200, .4)
    foe.head.talk((.6, a - .6))
    foe.to(a - .3, .3, sx=1)
    foe.gallop(a, s.D - a + .2, x=1900)
    for i in range(2):
        robe, trousers = (("#a8396b", "#f0c25a"), ("#2b4fa0", "#f7f3ea"))[i]
        h = s.add(Horse(300 - i * 330, 850 - i * 24, .74, 1, ("#8a5a3c", "#e9e2d6")[i], "#d9762b", ("#3b2016", "#b9ada0")[i], robe=robe, trousers=trousers, hat="none", female=True, motif="#fbf0dc", o=0).show(a - .2, .4))
        h.gallop(a - .2, s.D - a + .4, x=1240 - i * 330)
        h.back.hold(a, -90, -170, .4).shake(a + .5, s.D, 18, .5)
        h.head.to(a, .4, r=-12)
        h.head.talk((a + .3, s.D - .5))
    s.add(dustcloud(800, 846, 1500))
    s.cam((0, 60, 40, 1.12), (a, 0, 40, 1.14), (s.D, 60, 50, 1.2))

    def peak(s, light, y=0):
        """The mountain on which the king sits, with the enemy all round."""
        s.add(sky(light), dark_hills, meadow(620, "#8fa083", "#5f7566", step=110))
        for i, (x, y, z) in enumerate(((90, 690, .5), (330, 676, .4), (1290, 676, .4), (1520, 690, .5), (-60, 740, .6), (1660, 740, .6))):
            s.add(Node(more.tent(0, 0, 1, (PURPLE, "#3f5a8a", "#5a2a52")[i % 3], "#a8b0c4"), x, y, s=z, size=.8))
        hill = P(cr([(330, 1060), (430, 790), (560, 610), (690, 520), (920, 516), (1050, 610), (1180, 790), (1280, 1060)], True), lg("#b5c79a", "#6f8f6c"), INK, 1.8)
        s.add(Node(hill + rocks([(420, 830), (520, 690), (610, 590)], 150, 84, None, 3) + rocks([(1000, 590), (1090, 690), (1190, 830)], 150, 84, None, 3), size=.9))

    # surrounded
    s = f.shot(1, 2, 3)
    peak(s, "dusk")
    m = s.D * .42
    for i in range(3):
        p = s.add(foot(1, i, 90 + i * 110, 826, s=.7, flip=1))
        p.walk(0, m, x=640 + (i - 1) * 76, y=560 + i % 2 * 14, s=.56, pace=.24)
        p.to(m, .3, sx=(-1, 1, 1)[i])
    ruler = s.add(shah(360, 850, s=.9, front=(34, -108), back=(-28, -102)))
    ruler.walk(0, m, x=810, y=556, s=.72, pace=.24)
    ruler.head.swing("r", 10, 1.6, 0, m, s.D)
    ruler.front.hold(m, 22, -138, .6)
    for i in range(12):
        side = 1 if i < 6 else -1
        k = i % 6
        x = 800 - side * (770 - k * 92)
        p = s.add(foot(-1, i, x - side * 520, 742 + k * 19, s=.72 + k * .04, flip=side))
        p.front.hand.add(spear(220))
        p.walk(m - .7 + k * .08, 1.7, x=x, pace=.3)
        p.front.hold(m + 1.2, 80, -140, .4)
        aim(p.front, p.front.hand.kids[0], m + 1.2, 62, .4)
    s.cam((0, -60, 40, 1.14), (m, 0, 0, 1.06), (s.D, 0, 10, 1.1))

    # only Esfandiar can help
    s = f.shot(1, 3, 4.4)
    s.add(sky("night"), twinkle(), moonlight(300, 170), dark_hills)
    s.add(Node("".join(C(x, y, 3.4, "#f9b84c") + P(f"M{x - 16} {y + 8}L{x} {y - 14}L{x + 16} {y + 8}Z", "#33304a", INK, 1) for x, y in ((R.uniform(L, L + WIDE), R.uniform(560, 640)) for _ in range(60))), depth=.5, size=.9), meadow(670, "#7fa58c", "#4f7d6c", depth=1))
    a = s.at(1)
    s.add(ridge([(1300, 640), (1460, 560), (1640, 500), (1860, 460)], .95, 420, 110, more.NIGHT, 5), candle(960, 812, .9))
    ruler = s.add(shah(1140, 832, flip=-1, front=(24, -136), back=(8, -130)))
    old = s.add(jamasp(700, 836, s=1.16, **STAND))
    ruler.head.at["r"] = 13
    old.talk((.3, a - .4))
    old.front.hold(.3, 92, -150, .5).hold(a - .5, 34, -108, .4)
    s.add(thought(930, 262, portrait("crown", s=1.25), t=.6, s=.95).to(a, .5, o=0))
    ruler.head.to(1.2, .5, r=-4)
    ruler.front.hold(1.4, 60, -150, .5)
    new = s.add(later(messenger(700, 836, s=1.16), a + .75, .3))
    old.hide(a + .85, .3)
    s.add(Node(None, 700, 690, glow=[260, "#fff0b066"], o=0).to(a + .5, .3, o=1).to(a + 1.1, .7, o=0))
    new.front.hold(a + 1.1, 40, -232, .4).hold(a + 1.9, 34, -108, .5)
    new.lean(a + 2, 12, .4)
    s.cam((0, 60, 60, 1.28), (a, 0, 60, 1.26), (s.D, -70, 60, 1.38))

    # through the enemy's camp
    s = f.shot(1, 4.4)
    s.add(sky("night"), twinkle(), moonlight(1240, 160), dark_hills, meadow(630, "#6f8f8c", "#47665f"))
    s.add(Node("".join(more.tent(x, y, z, c, "#a8b0c4") for x, y, z, c in ((60, 710, .8, PURPLE), (420, 700, .7, "#3f5a8a"), (820, 706, .75, "#5a2a52"), (1200, 700, .7, "#2f5a5a"), (1540, 712, .8, PURPLE))), depth=.9, size=.95))
    for i, x in enumerate((250, 640, 1010, 1380)):
        s.add(fire(x, 742, 50, 60, 4, i, 26), Node(None, x, 710, glow=[150, "#f9a03c55"]).swing("s", .08, .7, i * .2))
        g = s.add(foot(-1, i, x + 84, 756, s=.72))
        g.front.hand.add(spear(220))
        g.head.to(.4 + i * .8, .4, r=-5)
    ride = s.add(messenger_rides(180, 850, s=.8))
    ride.step(0, s.D + .3, x=1200, period=.9)
    ride.front.hold(1, 84, -190, .5).hold(2.2, 100, -120, .5)
    ride.head.talk((1.1, 2.1))
    guard = s.add(foot(-1, 1, 900, 846, s=1, flip=-1))
    s.nodes.remove(guard)
    s.nodes.insert(-1, guard)
    guard.front.hold(.6, 90, -170, .4).hold(2.2, 34, -108, .4)
    guard.walk(2.1, .8, x=1000, y=790, s=.9, pace=.3)
    s.cam((0, -90, 40, 1.16), (s.D, 80, 40, 1.18))

    def bound(s, light, **k):
        """The prince on the ground between the pillars; his chains are s.links."""
        fortress(s, walls, light)
        him = cuffs(captive(800, 800, seated=True, front=(76, -96), back=(-76, -96), **k))
        s.links = [chain(*ring_of(1), 894, 681, 34), chain(*ring_of(0), 706, 681, 34), chain(PILLARS[2][0], 764, 738, 802, 44), chain(PILLARS[3][0], 764, 862, 802, 44)]
        s.add(*s.links[:2], him, *s.links[2:])
        return him

    # nobody thought of me
    s = f.shot(2, 0, 3)
    him = bound(s, "dawn")
    pillars(s, (2, 3))
    a, b = s.at(1), s.at(2)
    old = s.add(messenger(1560, 834, flip=-1))
    old.walk(0, 1.5, x=1090, pace=.38)
    old.lean(1.6, 24, .4).lean(2.3, 0, .4)
    old.talk((.4, a - .3))
    old.front.hold(2.3, 90, -140, .5).hold(b, 30, -120, .6)
    him.head.to(.8, .5, r=-5)
    for i in range(4):
        him.head.to(a - .1 + i * .5, .25, r=9).to(a + .15 + i * .5, .25, r=-8)
    him.head.to(a + 2, .3, r=0)
    him.talk((b, s.D - .3))
    him.lean(b, -5, .5)
    s.add(thought(400, 340, Node(None, kids=[Node(more.throne(110, 120, "#2b4fa0"), 0, 84), Node(scenes.fruit(0, 0), -86, 84), Node(scenes.fruit(0, 0), 86, 84), Node(crown(0, 0, 1.4), 0, 0)]), t=b + .3, s=.8))
    s.cam((0, 60, 30, 1.12), (a, 0, 60, 1.3), (s.D, -40, 50, 1.24))

    # his brother
    s = f.shot(2, 3, 4)
    him = bound(s, "dawn")
    pillars(s, (2, 3))
    old = s.add(messenger(1050, 834, flip=-1))
    m = s.D * .55
    old.talk((.2, s.D - .3))
    old.front.hold(.2, 88, -150, .5).hold(m, 20, -138, .7)
    old.head.to(m, .6, r=12)
    tears(old, m - 1, s.D)
    weeps = farshidvard(0, 104, "diadem", s=.74, front=(18, -146), back=(6, -140))
    weeps.head.at["r"] = 12
    tears(weeps, 0, m)
    s.add(thought(500, 350, weeps, t=.3).to(m - .3, .5, o=0))
    dying = farshidvard(0, 0, s=.62, front=(20, -90), back=(-20, -90))
    dying.head.shut(0)
    s.add(thought(500, 330, lying(dying, 74, 62, -86), Node(helmet(0, 0, .9), 100, 60, r=80, size=1.4), t=m + .2))
    him.head.to(.6, .5, r=-6).to(m + .5, .5, r=-10)
    him.lean(m + .5, 9, .35)
    him.front.hold(m + .5, 84, -120, .3)
    tears(him, m + 1, s.D)
    s.cam((0, 60, 50, 1.24), (m, -10, 60, 1.28), (s.D, -20, 70, 1.4))

    # the smiths are too slow
    s = f.shot(2, 4, 4.5)
    him = bound(s, "dusk")
    pillars(s, (2, 3))
    s.add(messenger(1440, 806, flip=-1, front=(20, -138), back=(6, -130)))
    men = [s.add(smith(0, -60, 838)), s.add(smith(1, 1660, 838, flip=-1))]
    men[0].walk(0, .7, x=566, pace=.16)
    men[1].walk(0, .7, x=1034, pace=.16)
    strike(men[0], 1.3, 2.3)
    strike(men[1], 1.8)
    for t, x in ((1.3, 672), (2.3, 672), (1.8, 928)):
        spark(s, t, x, 716)
    him.talk((.1, .8))
    him.head.to(1.3, .3, r=9).to(1.7, .3, r=-9)
    s.cam((0, 0, 40, 1.14), (s.D, 0, 70, 1.36))

    # the chains burst
    s = f.shot(2, 4.5)
    a = s.at(1)
    up, burst = a - 1, a + 1.45
    back = fortress(s, walls, "dusk")
    s.add(Node(None, 800, 560, glow=[620, "#ffe27a99"], o=0).to(up + .4, burst - up - .4, IN, o=.6).to(burst, .1, o=1).to(burst + 1.2, 1.2, o=.5))
    low = s.add(cuffs(captive(800, 800, seated=True, front=(76, -96), back=(-76, -96))))
    low.hide(up + .1, .15)
    old_links = [chain(*ring_of(1), 894, 681, 34), chain(*ring_of(0), 706, 681, 34), chain(PILLARS[2][0], 764, 738, 802, 44), chain(PILLARS[3][0], 764, 862, 802, 44)]
    s.add(*[n.to(up, .12, o=0) for n in old_links])
    hero = Fighter(800, 826, YELLOW, (((-78, 10), (-104, 92), 6), ((84, 6), (108, 92), -6)), 1.06, lean=0, front=(110, -50), back=(-110, -50), trousers=WINE, bend=(-1, 1), open_=True, motif=WINE, sash=RED, step=24)
    # wrists and ankles on the stage
    wrist = lambda q, x, y: (800 + q * 1.06 * x, 826 - 1.06 * (190 - y))
    feet = ((690, 772), (914, 772))
    tight = [chain(*ring_of(i), *wrist(q, 128, -96), 4) for i, q in ((1, 1), (0, -1))] + [chain(PILLARS[2][0], 764, *feet[0], 8), chain(PILLARS[3][0], 764, *feet[1], 8)]
    for n in tight:
        n.swing("y", 3, .11, 0, up + .5, burst)
        s.add(later(n, up + .35, .1).to(burst, .03, o=0))
    for n in (hero.low, hero.over):
        later(n, up, .12)
    for arm in hero.arms:
        arm.hand.add(Node(rect(-10, -14, 20, 15, STEEL, INK, 1.6), size=1.8))
    hero.legs.add(*[Node(rect(-21, -9, 42, 18, STEEL, INK, 1.8), x, 57, size=1.3) for x in (-103, 105)])
    hero.low.at["y"] += 60
    hero.over.at["y"] += 60
    hero.to(up, .35, OUT, y=826 - 130 * 1.06)
    hero.hands(up + .05, (128, -96), (-128, -96), .3)
    for n in hero.holds:
        n.swing("r", 1.6, .16, 0, up + .5, burst)
    hero.lean(up + .5, 7, .5).lean(up + 1.1, -7, .5).lean(burst - .3, 0, .25)
    hero.head.to(up + .5, .5, r=11).to(burst - .1, .12, r=-9)
    hero.hands(burst - .35, (92, -70), (-92, -70), .3).hands(burst - .03, (170, -190), (-170, -190), .16, OUT)
    for arm in hero.arms:  # a piece still hangs from each wrist
        arm.hand.add(later(Node(None, r=-arm.now("r") - arm.lower.now("r"), kids=[chain(0, 0, 4, 62, 0).swing("r", 14, .9, 0, burst, s.D)]), burst, .03))
    hero.head.talk((burst - .1, burst + 1))
    s.add(hero.low, hero.over)
    front_ = pillars(s, (2, 3))
    for i, n in enumerate((*back, *front_)):
        n.swing("r", .7, .13, i * .3, up + .5, burst).swing("r", 1.6, .19, i * .2, burst, burst + .7)
    # what is left hangs from the pillars and swings
    for i, x in enumerate(PILLARS):
        hang = later(chain(ring_of(i)[0], ring_of(i)[1] if i < 2 else 764, ring_of(i)[0] + 6, (ring_of(i)[1] if i < 2 else 764) + (110, 96, 60, 66)[i], 0), burst, .03)
        hang.at["r"] = (-1, 1, -1, 1)[i] * 70
        s.add(hang.to(burst + .05, .55, IN, r=0).swing("r", 13, .9, .5, burst + .6, s.D))
    r = random.Random(6)
    for i in range(34):
        q, dx, up_ = (-1) ** i, r.uniform(90, 640), r.uniform(60, 420)
        x, y = 800 + q * r.uniform(60, 180), r.uniform(560, 760)
        t = burst + r.uniform(0, .08)
        piece = P("M-12 0a12 8 0 1 0 24 0" if i % 3 else "M-12 0a12 8 0 1 0 24 0a12 8 0 1 0 -24 0Z", "none", INK, 8.6) + P("M-12 0a12 8 0 1 0 24 0" if i % 3 else "M-12 0a12 8 0 1 0 24 0a12 8 0 1 0 -24 0Z", "none", IRON, 4.8)
        s.add(Node(piece, x, y, o=0, s=r.uniform(.9, 1.5), size=1.7).to(t, .02, o=1).to(t, .5, OUT, y=y - up_).to(t + .5, .6 + up_ / 900, IN, y=r.uniform(740, 850)).to(t, 1.1 + up_ / 900, LINEAR, x=x + q * dx, r=q * r.uniform(300, 900)))
    for x, y in ((666, 610), (934, 610), (690, 772), (914, 772)):
        spark(s, burst, x, y, 40, 3)
    s.add(dustcloud(800, 840, 760, n=40, o=0).to(burst, .1, o=1).to(burst + 1.6, .8, o=0))
    old = s.add(messenger(1440, 806, flip=-1, front=(20, -138), back=(6, -130)))
    men = [s.add(smith(0, 566, 838)), s.add(smith(1, 1034, 838, flip=-1))]
    strike(men[0], .7)
    spark(s, .7, 672, 716)
    for m, x in zip(men, (430, 1170)):
        m.walk(up, .6, x=x, pace=.2)
        m.lean(burst, -24, .2).lean(burst + 1.2, -6, .6)
        m.walk(burst, .6, x=x + (-90 if x < 800 else 90), pace=.2)
        m.back.hold(burst, 60, -210, .2).hold(burst + 1.4, -28, -102, .6)
        m.front.hold(burst + 1.2, 40, -90, .5)
        aim(m.front, m.hammer, burst + 1.2, 130, .5)
    old.front.hold(burst + .1, 60, -210, .3)
    old.back.hold(burst + .1, 40, -200, .3)
    s.add(flash(burst - .02, .9, "#fff6d0", .5))
    s.cam((0, 0, 70, 1.36), (up, 0, 60, 1.3), (burst - .05, 0, 90, 1.6), (burst + .2, 0, 30, 1.12), (s.D, 0, 30, 1.18))
    s.camera.swing("x", 9, .09, 0, burst, burst + .5).swing("y", 7, .11, 0, burst, burst + .5)

    # by night to his brother
    s = f.shot(3, 0, 3)
    s.add(sky("night"), twinkle(), moonlight(1180, 170), dark_hills, meadow(630, "#7f9a84", "#4f7566", step=90))
    lost(s, ((190, 708), (1420, 716)))
    s.add(Node(more.spear(0, 0, 170, 0), 520, 700, r=-16, size=1.2), Node(more.banner(0, 0, 210, RED), 1330, 730, r=14, size=1.2))
    a, b = s.at(1), s.at(2)
    m = a - 2.6
    dying = farshidvard(0, 0, s=1.12, front=(30, -90), back=(-24, -92))
    s.add(Node(None, 960, 780, glow=[320, "#dfe9ff55"]), lying(dying, 1140, 786, -84), Node(helmet(0, 0, 1.1), 1230, 806, r=70, size=1.4))
    horse = s.add(rides(-180, 850, s=.82))
    boys = [s.add(son_rides(i, -420 - i * 170, 764 + i * 10, s=.56)) for i in range(3)]
    for h in boys:
        s.nodes.remove(h)
        s.nodes.insert(s.nodes.index(horse), h)
    horse.gallop(0, m, x=380, ease=OUT)
    for i, h in enumerate(boys):
        h.gallop(0, m + .3, x=440 - i * 150, ease=OUT)
        h.head.to(a, .6, r=12)
    horse.rider.to(m + .1, .15, o=0)
    man = s.add(later(prince(470, 832, **STAND), m + .1, .15))
    man.walk(m + .2, 1, x=720, pace=.25)
    kneel = s.add(later(prince(730, 818, seated=True, front=(70, -60), back=(50, -50)), m + 1.25, .2))
    man.hide(m + 1.3, .2)
    kneel.lean(m + 1.5, 20, .5)
    kneel.front.hold(m + 1.6, 98, -46, .5)
    kneel.head.to(m + 1.6, .5, r=8)
    tears(kneel, m + 1.6, s.D)
    dying.front.hold(m + 1.8, 60, -190, .6).hold(b - .2, 30, -90, .9)
    dying.head.talk((a, b - .3))
    dying.head.shut(b)
    dying.head.to(b, .7, r=-8)
    tree = Node(tales.chenar(0, 96, 170, 5, .05), size=1.4)
    s.add(thought(880, 310, tree, t=a + .3, s=.95).to(b - .4, .6, o=0))
    kneel.head.to(b + .2, .5, r=18)
    s.wash("#0d0b1a", (0, 0), (b, 0), (s.D, .45))
    s.cam((0, -120, 40, 1.14), (m, -60, 40, 1.14), (a, 60, 50, 1.2), (b - .2, 60, 50, 1.2), (s.D, 90, 90, 1.44))

    # his own shirt
    s = f.shot(3, 3, 4)
    s.add(sky("night"), Node(rect(L, T, WIDE, HIGH, lg("#3a4a86", "#c98f9a")), depth=.15, size=.3, o=0).to(1, s.D - 1, o=.7), twinkle(16), dark_hills, meadow(640, "#8fae8c", "#5f8a70", step=80))
    s.add(Node(tales.chenar(860, 720, 560, 5, .06), size=1), Node(None, 860, 780, glow=[340, "#ffe9a044"]))
    m = s.D * .36
    dead = farshidvard(0, 0, s=1.06, front=(20, -92), back=(-14, -94))
    dead.head.shut(0)
    s.add(lying(dead, 970, 794, -87).to(m + .5, .4, o=0))
    wrap = s.add(shroud(850, 800, sy=.3, o=0))
    wrap.to(m, .15, o=1).to(m, .7, sy=1)
    man = s.add(prince(560, 830, front=(20, -140), back=(-6, -140)))
    bare = s.add(later(shirtless(560, 830, front=(60, -140), back=(40, -130)), .9, .2))
    man.hide(1, .2)
    coat = later(Node(cloth(cr([(-40, -6), (0, -14), (40, -6), (48, 74), (18, 84), (-12, 76), (-46, 84)], True), "#7c1f2c", GOLD, 16), 4, 0, size=1.5), .9, .15)
    bare.hold.kids.insert(-1, coat)
    coat.at.update(x=60, y=-140)
    bare.walk(1.4, .7, x=640, pace=.3)
    bare.lean(m - .3, 26, .4).lean(m + .9, 0, .6)
    coat.to(m - .2, .3, x=80, y=-90).to(m + .1, .2, o=0)
    bare.front.hold(m, 96, -50, .3).hold(m + 1.2, 24, -134, .6)
    bare.back.hold(m, 80, -50, .3).hold(m + 1.2, 6, -130, .6)
    bare.head.to(m + 1.2, .6, r=14)
    tears(bare, .4, s.D)
    for i in range(3):
        q = s.add(Person(1200 + i * 120, 806 + i % 2 * 18, ("#2b4fa0", "#f0c25a", "#2f7a56")[i], None, "helmet", None, s=.98, flip=-1, front=(18, -136), back=(4, -130)))
        q.head.at["r"] = 13
    s.add(Node(None, 860, 420, dust=dict(n=14, box=[-240, -100, 240, 100], vx=-14, vy=52, sway=34, life=6, size=[5, 9], colors=["#d9a23a", "#c9702f", "#8fb05a"], shape="petal")))
    s.cam((0, -60, 60, 1.26), (m, 20, 70, 1.34), (s.D, 40, 20, 1.1))

    # what is past is wind
    s = f.shot(3, 4)
    s.add(sky("dawn"), sun(1230, 300), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[2]], 520, .3, 5))
    s.add(ridge([(-240, 900), (60, 860), (300, 800), (520, 740), (700, 700)], 1, 300, 110, None, 4), Node(P(cr([(300, 1080), (460, 800), (640, 716), (1000, 700), (1500, 690), (1900, 690), (1900, 1080)], True), lg("#cfe2b4", "#94bb86"), INK, 1.8) + field(640, 750, 1860, 1040, 66, .95), size=.9))
    a, b = s.at(1), s.at(2)
    s.add(flag(1390, 730, 290, RED, -1), foot(1, 1, 1330, 770, s=.9, flip=-1), foot(1, 2, 1230, 756, s=.9, flip=-1))
    ruler = s.add(shah(1090, 832, flip=-1, front=(34, -108), back=(-28, -102)))
    son = s.add(shirtless(180, 1060))
    son.walk(0, a - 1, x=690, y=836, pace=.3)
    ruler.walk(a - 1.4, 1.1, x=850, pace=.3)
    ruler.front.hold(a - .5, 92, -150, .4).hold(b, 80, -130, .6)
    ruler.back.hold(a - .4, 76, -120, .4)
    son.front.hold(a - .4, 84, -124, .5)
    ruler.lean(a - .3, 10, .5)
    ruler.talk((a, b - .3))
    ruler.head.to(a, .5, r=11)
    tears(ruler, a - .3, s.D)
    son.talk((b, s.D - .4))
    son.head.to(b, .4, r=-5)
    son.back.hold(b + .2, -84, -170, .6).shake(b + .9, s.D - .3, 14, .9)
    s.add(Node(None, 640, 520, o=0, dust=dict(n=26, box=[-300, -120, 300, 160], vx=-150, vy=-24, sway=30, life=2.6, size=[4, 8], colors=["#d9a23a", "#c9702f", "#f3b6c2"], shape="petal")).to(b + .3, .5, o=1))
    s.cam((0, -210, 60, 1.26), (a - .8, -40, 60, 1.28), (s.D, -20, 70, 1.42))

    war = lambda light: [sky(light), drift(170, 1.1, 300, 14), war_hills, war_ground]
    # with his mace
    s = f.shot(4, 0, 2)
    s.add(*war("day"))
    s.nodes.insert(1, sun(300, 190))
    a = s.at(1)
    s.add(kaveh_flag(300, x=170, y=720), flag(1430, 730, 270, "#2a2233", -1))
    for i in range(5):
        h = s.add(champion(-1, i, 860 + i * 150, 736 + i % 2 * 24, s=.54))
        h.rear(1 + i * .15, -16, .3, .3)
        h.to(1.9 + i * .15, .3, sx=1)
        h.gallop(2.1 + i * .15, 2.4, x=1900 + i * 80)
    foe = s.add(gorgsar_rides(1960, 846))
    foe.gallop(a - 1.6, 1.6, x=1210)
    weapon = bow(0, 0, 90, 1)
    foe.front.hand.add(weapon)
    foe.front.hold(a - .4, 120, -190, .4)
    foe.back.hold(a - .4, 50, -186, .4)
    hero = s.add(rides(-220, 850))
    mace = golden_mace(.95)
    hero.front.hand.add(mace)
    hero.front.hold(0, 90, -236, .01).shake(.4, a - .6, 26, .7)
    aim(hero.front, mace, 0, 24, .01)
    hero.gallop(0, a - .3, x=560)
    hit = a + 1.35
    s.add(arrow(hit - .45, 1090, 540, 636, 580, .4, False))
    stuck = Node(P("M-52 0H20", "none", INK, 5) + P("M-52 0H20", "none", "#a8743f", 3) + P("M-52 0l-12 -8h18l8 8l-8 8h-18Z", RED, INK, .9), 76, -96, r=176, s=1.1, o=0, size=1.4)
    hero.rider.add(stuck.to(hit, .03, o=1))
    spark(s, hit, 630, 575)
    hero.rider.to(hit, .2, r=-10).to(hit + .5, .8, r=20)
    hero.front.hold(hit + .1, 104, -110, .5)
    aim(hero.front, mace, hit + .1, 130, .5)
    s.add(dustcloud(800, 850, 1500, n=30))
    s.cam((0, -120, 50, 1.2), (a, 60, 50, 1.16), (s.D, 0, 60, 1.28))

    # the rope
    s = f.shot(4, 2, 3)
    s.add(*war("day"), dustcloud(800, 850, 1500, n=24))
    m = s.D * .46
    hero = s.add(rides(500, 850, s=.88))
    stuck2 = Node(stuck.art, 76, -96, r=176, s=1.1, size=1.4)
    hero.rider.add(stuck2.to(m - .3, .2, o=0))
    hero.step(0, m, x=560, period=1.4)
    hero.rider.at.update(r=46, x=22, y=-34)
    hero.head.at["r"] = 16
    hero.front.hold(0, 100, -30, .01)
    hero.back.hold(0, 60, -30, .01)
    hero.rider.swing("r", 3, 1.2, 0, 0, m - .6)
    foe = s.add(gorgsar_rides(1640, 846))
    sword = blade(0, 1.1)
    foe.front.hand.add(sword)
    foe.front.hold(0, 70, -230, .01)
    aim(foe.front, sword, 0, 10, .01)
    foe.gallop(0, m - .3, x=1060)
    foe.head.talk((.4, 1.6))
    hero.rider.to(m - .5, .35, OUT, r=0, x=0, y=-60)
    hero.head.to(m - .5, .3, r=-4)
    turning = later(whirl(), m - .4, .1)
    hero.front.hand.add(turning)
    hero.front.hold(m - .5, 40, -250, .35).shake(m - .1, m + .6, 30, .4).hold(m + .7, 126, -180, .2, IN)
    aim(hero.front, turning, m - .5, 0, .35)
    turning.to(m + .75, .08, o=0)
    catch = m + 1.1
    s.add(line((m + .78, 668, 560, 700, 555), (catch, 668, 560, 1040, 575), (catch + .7, 652, 560, 1000, 580), (s.D, 640, 565, 900, 600)).to(m + .78, .04, o=1))
    ring = noose(-96, 1, o=0)
    foe.rider.add(ring.to(catch, .06, o=1))
    foe.front.hold(catch, 40, -110, .3)
    sword.to(catch + .1, .05, o=0)
    s.add(later(Node(sword.art, 990, 560, r=30, size=1.4), catch + .1, .03).to(catch + .15, .7, IN, y=816, r=250))
    foe.rider.to(catch + .1, .6, r=16)
    foe.rear(catch, -14, .3, .2)
    foe.step(catch + .9, s.D - catch - .8, x=930, period=1)
    hero.step(catch + .9, s.D - catch - .8, x=520, period=1)
    hero.front.hold(catch + .6, 100, -150, .5)
    s.cam((0, -100, 60, 1.34), (m, 0, 60, 1.24), (s.D, 0, 60, 1.3))

    # on a camel
    s = f.shot(4, 3, 4)
    s.add(sky("gold"), sun(1230, 220, 1.2), far_hills([ROCK[1], ROCK[3]], 480, .3, 5), meadow(600, *SAND, step=130))
    s.add(*[Node(tales.jz_thorn(0, 0), x, y, s=z, size=1.2) for x, y, z in ((260, 700, 1), (1360, 690, .8))])
    beast = s.add(camel(330, 826, 1.1, cl="#5a2a52", load=False))
    foe = arjasp(0, -150, s=.98, seated=True, front=(76, -96), back=(20, -80))
    beast.hold.add(foe)
    foe.head.swing("r", 10, 1.4)
    beast.walk(0, s.D + .3, x=1160, y=790, pace=.4)
    s.add(Node(None, 200, 830, dust=dict(n=34, box=[-160, -10, 60, 8], vx=-60, vy=-30, sway=14, life=1.3, size=[7, 20], colors=["#e8cfae99"])).to(0, s.D + .3, LINEAR, x=1030, y=794))
    s.add(Node(flag(0, 0, 230, "#2a2233").art, 170, 812, r=80, size=1.1), Node(helmet(0, 0, 1.1), 330, 838, r=-80, size=1.3))
    s.cam((0, -120, 40, 1.16), (s.D, 110, 30, 1.16))

    # he spares them
    s = f.shot(4, 4)
    s.add(*war("dusk"))
    s.add(kaveh_flag(300, x=130, y=740))
    hero = s.add(rides(330, 850, s=.86))
    mace = golden_mace(.95)
    hero.front.hand.add(mace)
    hero.front.hold(0, 90, -220, .01)
    aim(hero.front, mace, 0, 20, .01)
    m = s.D * .5
    for i in (3, 4, 5, 0, 1, 2):
        x, y = 800 + (i % 3) * 190 + i // 3 * 90, 838 - i // 3 * 80
        p = s.add(foot(-1, i, x, y, s=1.02 - i // 3 * .14, seated=True, front=(60, -160), back=(46, -152)))
        s.nodes.remove(p)
        s.nodes.insert(s.nodes.index(hero), p)
        p.talk((.2 + i * .2, m))
        p.lean(.3 + i * .1, 14, .5).lean(m + .5 + i * .1, 0, .6)
        p.front.shake(.3, m, 12, .6)
        tears(p, 0, m + 1)
        s.nodes.insert(s.nodes.index(hero), Node(blade(0).art, x - 90, y + 4, r=80 + i * 5, s=.8, size=1.1))
    hero.front.hold(m - .4, 104, -110, .6)
    aim(hero.front, mace, m - .4, 140, .6)
    mace.to(m + .4, .3, o=0)
    hero.front.hold(m + .5, 104, -160, .5)
    hero.head.to(m, .5, r=9)
    hero.head.talk((m + .2, s.D - .3))
    s.cam((0, 60, 40, 1.14), (s.D, 0, 50, 1.26))

    # your sisters
    s = f.shot(5, 0, 3)
    s.add(*palace, rug(), seat(1070, 742, "#2b4fa0", s=1.18))
    a, b = s.at(1), s.at(2)
    ruler = s.add(shah(1070, 698, flip=-1, seated=True))
    s.add(jamasp(1290, 806, flip=-1), noble(1410, 820, 0, flip=-1))
    son = s.add(prince(560, 832, s=1.2, **STAND))
    ruler.talk((.3, b - .3))
    ruler.front.hold(.3, 96, -140, .5).hold(a, 40, -230, .5).hold(a + 1.2, 110, -140, .7).hold(b + 2.2, 56, -80, .6)
    pair = [sister(i, x, 100, s=.66, flip=(1, -1)[i], front=(24, -112), back=(8, -108)) for i, x in enumerate((-52, 52))]
    for p in pair:
        p.head.at["r"] = 12
        p.hold.add(chain(20, -108, 10, -20, 0))
    s.add(thought(800, 262, *pair, t=.7, s=.95).to(a, .5, o=0))
    s.add(thought(780, 320, *[sister(i, x, 100, s=.66, flip=(1, -1)[i], front=(40, -140)) for i, x in enumerate((-52, 52))], t=b + 2.4, s=.9))
    gift = later(Node(crown(0, 0, 1.3), 1076, 480, size=1.7), a + .3, .15)
    s.add(gift.to(a + 1.2, .8, x=930, y=560).to(b + 2.4, .8, x=1076, y=480).to(b + 3.2, .2, o=0))
    son.front.hold(b, 92, -150, .4).shake(b + .4, b + 2, 22, .7).hold(b + 2.4, 40, -128, .6)
    son.head.to(b, .25, r=8).to(b + .4, .25, r=-7).to(b + .8, .25, r=6).to(b + 1.2, .3, r=0)
    son.talk((b, s.D - .3))
    s.cam((0, 60, 50, 1.2), (b, 0, 60, 1.22), (s.D, -40, 60, 1.34))

    # twelve thousand riders
    s = f.shot(5, 3)
    s.add(sky("dawn"), sun(1220, 260, 1.1), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[0]], 430, .35, 15), meadow(620, "#d5d6a0", "#a3a56c"))
    for row in range(3):
        for i in range(8):
            h = s.add(knight(-700 + i * 200 + row * 60, 700 + row * 40, i + row, s=.4 + row * .06))
            h.front.hand.add(spear(210))
            h.step(0, s.D + .2, x=h.at["x"] + 760, period=.9)
        s.add(flag(-200 + row * 420, 720 + row * 34, 250, (RED, "#f0c25a", "#2b4fa0")[row], seed=row).to(0, s.D + .2, LINEAR, x=480 + row * 420))
    s.add(kaveh_flag(300, x=60, y=830).to(0, s.D + .2, LINEAR, x=660))
    hero = s.add(rides(280, 850))
    hero.step(0, s.D + .2, x=940)
    hero.front.hold(.5, 96, -230, .6)
    hero.head.to(2, .5, r=-6)
    s.add(dustcloud(700, 850, 1500, n=34))
    s.cam((0, -100, 50, 1.22), (s.D, 60, 20, 1.08))
    return f
