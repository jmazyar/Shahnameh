"""Barbad, who sang from a tree."""
from cast import *
from sets import *
from stage import Film
from shirin import carry, cup, khosrow, lute_for, shirin

GREEN = "#2f7a56"


def barbad(x, y, green=False, **k):
    """The young singer in orange and white, or in green from head to foot."""
    robe, coat, hat = (GREEN, "#1f5a3a", "#a9c95a") if green else ("#d9762b", "#fbf0dc", "#1f6f78")
    p = Person(x, y, robe, coat, "turban", None, **{"s": 1.08, "hatc": hat, "motif": "#8fc06a" if green else "#f0d078", "sash": "#5f9a4a" if green else "#1f6f78", "front": (30, -110), "back": (-26, -106), **k})
    if green:
        p.head.add(Node(G(turban(3, 0, 1.12, "#6fa85a", "#a9c95a"), "translate(-1 -44)"), size=1.4))
    return p


def sargash(x, y, pale=False, **k):
    return Person(x, y, "#5a2a52", "#8a8f9d", "turban", "#241914", **{"s": 1.1, "hatc": "#5a1f2b", "motif": "#c9a24a", "skin": "#f3f0e6" if pale else "#f6d9bd", "front": (30, -110), "back": (-26, -106), **k})


def mardui(x, y, **k):
    """The gardener."""
    return Person(x, y, "#a8854a", None, "cap", "#f7f3ea", **{"s": 1.04, "hatc": GREEN, "motif": "#6b4f2a", "front": (30, -110), "back": (-26, -106), **k})


def green_lute(p):
    lute_for(p)
    p.hold.kids[3].art = more.lute(0, 0, 0, 1).replace("#c47a35", "#5f9a4a").replace("#5a3620", "#2f6239")
    return p


def song(x, y, t0, t1, way=1, reach=560, dy=60):
    """A tune that winds through the air, with golden flowers."""
    a = Node(None, x, y, sx=way, o=0)
    for i in range(3):
        d = cr([(0, i * 12), (reach * .25, -44 + i * 13), (reach * .5, 20 + i * 14 + dy * .4), (reach * .75, -30 + i * 14 + dy * .7), (reach, i * 12 + dy)])
        a.add(Node(P(d, "none", ("#e6b43a", "#fbf6ea", "#d8506a")[i], 3.6) + "".join(flower(reach * (k + .5 + i * .3) / 5, -12 + i * 14 + dy * (k + .5) / 5 + (-1) ** k * 14, 8, ("#e58aa0", "#f0d078", "#fbf6ea")[(i + k) % 3], "#f9d35c", 5) for k in range(4)), wave=[20, 1.1, 2.4, i * .3, 0, 0], size=1))
    a.add(Node(None, 0, 0, dust=dict(n=24, box=[0, -40, reach, 60], vx=60, vy=-10, sway=24, life=2.2, size=[2, 5], colors=["#ffe9a0", "#f3b6c2"], shape="petal")))
    return a.to(t0, 1, o=.95).to(t1, .7, o=0)


class Tree(Node):
    """The thick cypress. .hole opens the leaves for us, .singer sits in them."""

    def __init__(self, x, y, **k):
        super().__init__(cypress(0, 0, 660, 270), x, y, size=1, **k)
        rim = "".join(P(rib([(math.cos(a) * 92, math.sin(a) * 92), (math.cos(a + .2) * 74, math.sin(a + .2) * 74), (math.cos(a + .5) * 62, math.sin(a + .5) * 62)], [20, 15, 0], 8), ("#1f5a40", "#2c6d4b")[i % 2], INK, 1.1) for i, a in ((i, i * math.pi / 9) for i in range(18)))
        self.singer = green_lute(barbad(0, 74, True, s=.68, flip=-1, seated=True))
        self.hole = Node(None, 0, -290, o=0, kids=[Node(C(0, 0, 90, "#0f2f28", INK, 1.6), size=1.1), self.singer, Node(rim, size=1.1)])
        self.add(self.hole)

    def play(self, t0, t1):
        self.singer.front.shake(t0, t1, 12, .42)
        self.singer.head.talk((t0, t1))
        self.singer.hold.swing("r", 2.5, 1.7, 0, t0, t1)
        return self


def gate_house(x=960, y=700):
    """The palace gate with two closed wings."""
    wing = P(archp(-78, 0, 156, 250), "#7a3b22", GOLD, 7) + P("M0 -246V0", "none", GOLD, 4) + "".join(C(q * 48, -46 - i * 48, 5.5, GOLD, INK, 1) for q in (-1, 1) for i in range(3)) + C(-13, -100, 7, GOLD, INK, 1) + C(13, -100, 7, GOLD, INK, 1)
    return Node(more.castle(x - 330, y, 660, 420, more.TE, more.RD, win=((x - 270, y - 170, 100, 150, ""), (x + 170, y - 170, 100, 150, "")), door=False) + G(wing, f"translate({x} {y})"), size=.95)


def film():
    f = Film("barbad", "#1f5a6a")
    court = hall(560, a="#1f6f78", b="#c98f28")
    day, green = far_hills(None, 430, .35, 14), meadow(650)
    night = [sky("night"), twinkle(), moonlight(330, 170), far_hills(more.NIGHT, 440, .35, 28), meadow(640, "#7fa58c", "#4f7d6c"), trees(("cypress", 90, 740, 340), ("blossom", 1440, 750, 380))]
    house = gate_house()

    # the first among the musicians
    s = f.shot(0, 0, 1)
    s.add(*court)
    s.add(rug(), seat(1000, 742, "#1f6f78", s=1.18))
    man = s.add(khosrow(1000, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    first = s.add(lute_for(sargash(610, 826, seated=True, s=1.16)))
    first.front.shake(.2, s.D, 12, .42)
    first.head.talk((.8, s.D - .5))
    first.hold.swing("r", 2, 1.7)
    for i, (x, n) in enumerate(((260, 1), (390, 2), (1290, 5))):
        m = s.add(noble(x, 800 + (i % 2) * 20, n, s=1.04, flip=1 if x < 800 else -1))
        m.head.swing("r", 4, 1.7, i * .2)
    man.front.shake(1, s.D, 8, .85)
    s.cam((0, -40, 50, 1.16), (s.D, 0, 60, 1.34))

    # far away
    s = f.shot(0, 1)
    s.add(sky("day"), sun(260, 180), drift(170, 1, 500, 12), day)
    s.add(Node(more.house(150, 690, 170, 170) + more.house(1240, 700, 190, 180), depth=.8, size=.9), green, trees(("blossom", 620, 770, 470)))
    a, b = s.at(1), s.at(2)
    boy = s.add(lute_for(barbad(720, 826, seated=True, s=1.14)))
    boy.front.shake(0, a, 12, .42)
    boy.head.talk((.2, a - .3))
    boy.hold.swing("r", 2.4, 1.7, 0, 0, a)
    s.add(song(790, 640, .2, a, 1, 420, -20))
    folk = [s.add(p) for p in (lady(1240, 816, 1, flip=-1), Person(1120, 832, "#7a559c", None, "cap", "#f7f3ea", s=1.04, flip=-1, hatc="#c4382f"), lady(330, 806, 3), Person(450, 830, "#2f7a56", None, "none", None, s=.72))]
    for i, p in enumerate(folk):
        p.head.swing("r", 5, 1.7, i * .2, 0, a)
    folk[1].walk(a - .5, .8, x=990)
    folk[1].talk((a, s.D - .3))
    folk[1].front.hold(a + .2, 94, -160, .5).shake(a + .8, b, 12, .5).hold(b, 80, -150, .5)
    folk[0].front.hold(b, 94, -160, .5)
    s.add(thought(1230, 255, portrait("crown", "#4a3626", s=1.45), t=a + .4, s=.85))
    boy.head.to(a + .6, .5, r=-9)
    s.cam((0, -40, 40, 1.14), (a, -20, 50, 1.2), (s.D, 120, 40, 1.24))

    # the rival hears him
    s = f.shot(1, 0, 2)
    s.add(sky("gold"), sun(260, 170), drift(170, 1, 500, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 5), house, meadow(690, *SAND, step=96))
    a = s.at(1)
    boy = s.add(lute_for(barbad(-60, 830)))
    boy.walk(0, a + .4, x=430)
    boy.front.shake(.2, s.D, 12, .42)
    boy.head.talk((.4, s.D - .2))
    s.add(song(490, 640, a - .4, s.D - .2, 1, 420, -30))
    for i in range(3):
        p = s.add((lady, noble, lady)[i](170 - i * 120, 806 + i * 10, (0, 2, 2)[i], s=.96))
        p.walk(.4, a + .6, x=p.at["x"] + 110)
        p.head.swing("r", 5, 1.7, i * .2, a, s.D)
    first = s.add(sargash(1560, 830, flip=-1))
    pale = s.add(sargash(1080, 830, True, flip=-1, o=0, front=(34, -146), back=(28, -140)))
    first.walk(0, a, x=1080)
    first.front.hold(a + .2, 34, -146, .5)
    first.back.hold(a + .2, 28, -140, .5)
    pale.show(a + .8, .4)
    first.hide(a + 1.2, .2)
    pale.lean(a + .8, -7, .6)
    pale.hold.swing("x", 1.4, .22, 0, a + 1, s.D)
    s.cam((0, -140, 50, 1.2), (a, 0, 50, 1.16), (s.D, 140, 60, 1.4))

    # gold for the doorkeeper
    s = f.shot(1, 2, 6)
    s.add(sky("gold"), drift(170, 1, 700, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 5), Node(house.art, -100, 0, size=.95), meadow(690, *SAND, step=96))
    a, b, c = s.at(1), s.at(2), s.at(3)
    guard = s.add(Person(960, 826, "#2b4fa0", "#c4382f", "helmet", "#5a3620", s=1.14, flip=-1, front=(40, -112)))
    lance = guard.back.hand.add(spear(230)).kids[0]
    guard.back.hold(0, -40, -100, .01)
    lance.at["r"] = -(guard.back.now("r") + guard.back.lower.now("r"))
    man = s.add(sargash(1700, 830, True, flip=-1))
    man.at["x"], man.at["sx"] = -60, 1
    purse = Node(P(cr([(-16, 0), (-20, 22), (0, 32), (20, 22), (16, 0), (8, -8), (-8, -8)], True), "#d9a93a", INK, 1.4) + P("M-11 -4H11", "none", "#7a3b22", 3) + C(-8, -14, 6, GOLD, INK, 1) + C(5, -15, 6, GOLD, INK, 1), size=1.6)
    man.front.hand.add(purse)
    man.walk(0, 1.4, x=720, pace=.36)
    carry(man, purse, .1, 64, -120, .3)
    carry(man, purse, 1.4, 100, -118, .4)
    guard.front.hold(a - .1, 84, -118, .4).hold(a + .7, 36, -96, .5)
    purse.to(a + .35, .05, o=0)
    kept = Node(purse.art, 0, 0, size=1.6, o=0)
    guard.front.hand.add(kept.to(a + .35, .05, o=1).to(a + 1.6, .2, o=0))
    man.talk((a, s.D - .2))
    man.front.hold(a + .5, -10, -150, .5).hold(b, 84, -160, .5).shake(b + .5, c, 11, .5).hold(c, 100, -120, .3).shake(c + .4, s.D, 16, .4)
    s.add(thought(450, 292, portrait("turban", None, hatc="#1f6f78", s=1.35), t=a + .3, s=.85))
    guard.nod(b, 9, .4)
    guard.nod(c + .8, 12, .4)
    s.cam((0, -100, 50, 1.2), (a, -20, 50, 1.26), (s.D, -10, 40, 1.36))

    # the door stays closed
    s = f.shot(1, 6)
    dark = Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#3a5fa0")), depth=.15, size=.3, o=0)
    disc = sun(-200, 220)
    s.add(sky("day"), dark, disc, far_hills([ROCK[1], ROCK[3]], 440, .35, 5), Node(house.art, -100, 0, size=.95), meadow(690, *SAND, step=96))
    guard = s.add(Person(990, 826, "#2b4fa0", "#c4382f", "helmet", "#5a3620", s=1.14, flip=-1))
    guard.back.hand.add(lance)
    guard.back.hold(0, -40, -100, .01)
    guard.front.hold(.3, 96, -150, .4).shake(.8, 2.4, 14, .5)
    guard.head.talk((.4, 1.8))
    boy = s.add(barbad(680, 830, front=(84, -120)))
    boy.head.to(1, .5, r=12)
    boy.turn(1.8, -1)
    boy.walk(2.1, s.D - 2.1, x=380, pace=.8)
    for i in range(2):
        t = .1 + i * s.D / 2
        disc.to(t, s.D * .34, LINEAR, x=1700).to(t + s.D * .36, .02, x=-200)
        dark.to(t + s.D * .28, s.D * .08, o=.8)
        if i == 0:
            dark.to(s.D * .47, s.D * .08, o=0)
    s.wash("#0d1a47", (0, 0), (s.D * .28, 0), (s.D * .36, .3), (s.D * .47, .3), (s.D * .55, 0), (s.D * .78, 0), (s.D * .86, .35), (s.D, .35))
    s.cam((0, 0, 50, 1.2), (s.D, -60, 40, 1.14))

    # the gardener
    s = f.shot(2, 0, 4)
    s.add(sky("dawn"), drift(170, 1, 300, 12), day, green)
    s.add(trees(("blossom", 260, 760, 440), ("cypress", 470, 740, 300), ("cypress", 1090, 740, 300), ("blossom", 1330, 760, 420)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    bed = "".join(P(f"M{i * 52} 0q3 -20 0 -38", "none", "#2f6239", 4) + flower(i * 52, -46, 15, ("#c4382f", "#f0c25a", "#e58aa0", "#7a559c")[i % 4], "#f9d35c", 6) for i in range(9))
    old = s.add(mardui(980, 830, flip=-1))
    can = extra(scenes.ewer(0, 0, 1, "#8a5a3c"), 0, 6, 1)
    old.front.hand.add(can)
    old.front.hold(0, 90, -110, .01)
    can.at["r"] = 20 - (old.front.now("r") + old.front.lower.now("r"))
    can.to(1.3, .4, o=0)
    s.add(Node(None, 860, 736, dust=dict(n=14, box=[-3, 0, 3, 3], vy=130, vx=-20, life=.6, size=[2, 4], colors=["#8fc0e6", "#cfe6f6"])).to(1, .2, o=0))
    s.add(Node(bed, 660, 842, size=1.1))
    boy = s.add(barbad(-60, 830))
    boy.walk(0, 1.5, x=640)
    boy.lean(1.6, 14, .4).lean(2.1, 0, .4)
    old.front.hold(1.6, 70, -120, .5)
    old.talk((1.8, a), (c, s.D - .2))
    boy.talk((a, c - .2))
    boy.front.hold(a, 80, -150, .5).shake(a + .6, b, 10, .6).hold(b, 40, -230, .5).hold(b + 1.6, 70, -130, .5)
    feast = Node(None, 0, 66, s=.6, kids=[Node(more.carpet(-150, -20, 300, 60), size=.7), khosrow(-50, 14, seated=True, front=(60, -80)), Node(cypress(120, 0, 210), size=.7)])
    s.add(thought(810, 290, feast, t=a + .3, s=.95))
    old.nod(c, 12, .4)
    old.front.hold(c + .2, 100, -122, .5)
    boy.front.hold(c + .2, 104, -122, .5)
    s.cam((0, -40, 40, 1.14), (a, 0, 40, 1.2), (s.D, 10, 30, 1.24))

    # green from head to foot
    s = f.shot(2, 4, 5)
    s.add(Node(rect(L, T, WIDE, HIGH, "#d9b98c") + "".join(P(f"M{L + (r % 2) * 30 + c * 60} {T + r * 34}h60v34", "none", "#b98f5a", 1.1) for r in range(24) for c in range(36)), depth=.85, size=.6))
    s.add(Node(P(archp(330, 640, 200, 330), "#7a3b22", INK, 2) + clip(archp(344, 640, 172, 306), rect(330, 300, 200, 340, lg("#6d9bd6", "#cfe2ee")) + rect(330, 560, 200, 90, "#a9cb95") + cypress(390, 610, 200) + blossom(470, 620, 170, seed=5)), depth=.85, size=1), Node(rect(L, 640, WIDE, 500, "#c79a68", INK, 2), depth=.95, size=.5), rug(800, 690, 760, 140, "#2f7a56", "#1f3f3a"))
    s.add(Node(more.box(1130, 830, 150, 84, "#2f6239"), size=1.1))
    old = s.add(mardui(560, 816))
    old.front.hold(.2, 100, -150, .5)
    boy = s.add(barbad(830, 830, s=1.14))
    new = s.add(green_lute(barbad(830, 830, True, s=1.14, o=0)))
    m = s.D * .42
    boy.hide(m, .4)
    new.show(m - .3, .5)
    s.add(Node(None, 830, 700, dust=dict(n=44, box=[-90, -170, 90, 120], vy=-50, sway=26, life=1.4, size=[3, 8], colors=["#8fc06a", "#5f9a4a", "#cfe39a"], shape="petal"), o=0).to(m - .9, .5, o=1).to(m + .8, .8, o=0))
    new.front.shake(m + 1, s.D, 12, .42)
    old.nod(m + .9, 9, .4)
    new.head.to(m + .6, .5, r=6)
    s.cam((0, -20, 50, 1.24), (s.D, 20, 70, 1.5))

    # into the cypress
    s = f.shot(2, 5)
    s.add(sky("gold"), sun(300, 180), drift(170, 1, 500, 10), day, green, trees(("cypress", 90, 740, 340), ("blossom", 1440, 750, 380)))
    s.add(rug(520, 700, 640, 130))
    a = s.at(1)
    tree = s.add(Tree(1040, 806))
    old = s.add(mardui(760, 830))
    old.front.hold(.3, 70, -200, .5)
    old.head.to(.4, .5, r=-8)
    boy = s.add(barbad(300, 834, True, s=1))
    boy.walk(0, a - .1, x=1040)
    n = max(3, int((s.D - a - 1.6) / .5))
    for i in range(n):
        t = a + .1 + i * .5
        boy.to(t, .4, y=834 - (i + 1) * 250 / n)
        boy.front.hold(t, 26, -300 if i % 2 else -220, .3)
        boy.back.hold(t, -26, -220 if i % 2 else -300, .3)
    e = a + .1 + n * .5
    boy.to(e - .3, .5, o=0)
    tree.hole.to(e - .5, .5, o=1).to(s.D - .7, .6, o=.12)
    s.cam((0, -60, 40, 1.14), (a, 80, 20, 1.14), (s.D, 170, -10, 1.36))

    def feast(s):
        """The garden at night with the king, Shirin, Sargash and the tree."""
        s.add(*night)
        s.add(rug(520, 690, 760, 145), extra(scenes.fruit(0, 0), 600, 826, 1.1), candle(170, 770, .9), candle(830, 790, .9))
        tree = s.add(Tree(1120, 806))
        love = s.add(shirin(340, 800, "queen", seated=True, front=(40, -80), s=1.06))
        man = s.add(khosrow(510, 812, seated=True, front=(60, -84), back=(-50, -66)))
        return tree, love, man

    # the first song
    s = f.shot(3, 0, 3)
    tree, love, man = feast(s)
    a, b = s.at(1), s.at(2)
    first = s.add(sargash(1400, 826, flip=-1))
    boy = s.add(Person(960, 826, "#7a559c", "#f3d9c4", "cap", None, s=1.04, flip=-1, hatc="#c4382f"))
    glass, his = cup(), cup(o=0)
    boy.front.hand.add(glass)
    man.front.hand.add(his)
    carry(boy, glass, 0, 60, -116, .01)
    boy.walk(0, a + .8, x=664)
    carry(boy, glass, a + .8, 74, -88, .4)
    boy.lean(a + .8, 10, .4).lean(b - .5, 0, .4)
    carry(man, his, 0, 60, -84, .01)
    carry(man, his, a + .8, 82, -112, .4)
    glass.to(a + 1.25, .05, o=0)
    his.to(a + 1.25, .05, o=1)
    carry(man, his, a + 1.6, 44, -128, .5)
    boy.front.hold(a + 1.5, 30, -108, .5)
    tree.hole.to(b - .2, .8, o=1)
    tree.play(b, s.D)
    s.add(song(1050, 500, b, s.D - .3, -1, 600, 0))
    man.head.to(b + .3, .5, r=-9)
    love.head.to(b + .4, .5, r=-8)
    carry(man, his, b + .6, 66, -90, .6)
    boy.turn(b + .5, 1)
    boy.head.to(b + .6, .5, r=-9)
    first.front.hold(b + .8, 34, -146, .5)
    s.cam((0, -120, 50, 1.2), (b, -60, 40, 1.2), (s.D, 0, 20, 1.12))

    # with lamps
    s = f.shot(3, 3, 6)
    s.add(*night)
    a = s.at(2)
    tree = s.add(Tree(900, 790))
    tree.hole.at["o"] = .3
    s.add(Node(cypress(420, 790, 420) + blossom(1240, 800, 400, seed=6), size=1))
    man = s.add(khosrow(210, 836))
    man.talk((.1, a - .2))
    man.front.hold(.1, 96, -170, .4)
    for i, (x0, stops) in enumerate(((330, (560, 420)), (1300, (1080, 1000)), (1420, (1330, 1200)), (430, (760, 640)))):
        p = s.add(Person(x0, 816 + i * 7, ("#d9762b", "#7a559c", "#2f7a86", "#c4382f")[i], None, ("cap", "turban")[i % 2], (None, "#241914")[i % 2], s=1, flip=1 if x0 < 800 else -1, hatc="#f0c25a"))
        lamp = Node(P("M0 -14V6", "none", INK, 3) + P("M-13 6H13L17 40H-17Z", "#f9d35c", INK, 1.6) + P("M-15 6L0 -8L15 6Z", GOLD, INK, 1.2) + rect(-19, 40, 38, 6, GOLD, INK, 1), size=1.5, kids=[Node(None, 0, 24, glow=[130, "#f9d35c66"]).swing("s", .07, .9, i * .2)])
        p.front.hand.add(lamp)
        carry(p, lamp, 0, 80, -150, .01)
        t = .5 + i * .2
        for x in stops:
            p.turn(t, 1 if x > p.now("x") else -1)
            p.walk(t + .2, 1.3, x=x, pace=.45)
            carry(p, lamp, t + 1.5, 74, -206, .5)
            p.head.to(t + 1.5, .4, r=-10).to(t + 2.6, .4, r=0)
            carry(p, lamp, t + 2.6, 80, -150, .4)
            t += 3
    s.cam((0, -100, 40, 1.16), (a, 0, 30, 1.12), (s.D, 50, 10, 1.24))

    # the second and the third
    s = f.shot(3, 6, 10)
    tree, love, man = feast(s)
    a, b = s.at(1), s.at(3)
    his = cup()
    man.front.hand.add(his)
    carry(man, his, 0, 60, -84, .01)
    carry(man, his, .2, 38, -134, .5)
    carry(man, his, 1.4, 66, -90, .5)
    carry(man, his, b, 38, -134, .5)
    carry(man, his, b + 1.4, 66, -90, .5)
    tree.hole.at["o"] = .3
    tree.hole.to(1, .6, o=1)
    tree.play(1.4, a)
    tree.play(b + .5, s.D)
    s.add(song(1050, 500, 1.3, a + .4, -1, 600, 0), song(1050, 480, b + .4, s.D - .2, -1, 640, 20))
    men = [s.add(noble(x, 826, n, s=1.04, flip=g)) for x, n, g in ((760, 1, 1), (900, 5, -1), (1400, 2, -1))]
    men[0].talk((a, a + 1.4))
    men[1].talk((a + 1.2, b))
    for i, m in enumerate(men):
        m.front.hold(a + i * .3, 74, -186 - i * 6, .5).hold(b, 24, -112, .6)
        m.turn(a + .2, 1 if m.at["x"] < 1120 else -1)
        m.head.to(a + .4, .5, r=-9)
    love.front.hold(1.8, 20, -116, .6)
    for p in (man, love):
        p.head.to(1.7, .6, r=-8)
        p.hold.swing("r", 1.8, 2.4, 0, 1.6, s.D)
    s.cam((0, 0, 30, 1.16), (b, 110, -10, 1.3), (s.D, 160, 0, 1.4))

    # is it an angel?
    s = f.shot(3, 10)
    s.add(*night)
    s.add(rug(520, 690, 760, 145), candle(170, 770, .9), candle(830, 790, .9))
    tree = s.add(Tree(1180, 806))
    tree.hole.at["o"] = 1
    tree.play(0, s.D)
    love = s.add(shirin(300, 806, "queen", seated=True, front=(24, -116), s=1.06))
    love.head.at["r"] = -7
    a, b = s.at(1), s.at(3)
    man = s.add(khosrow(500, 812, seated=True, front=(60, -84), back=(-50, -66)))
    up = s.add(khosrow(500, 818, o=0, s=1.18))
    man.hide(.35, .2)
    up.show(.3, .2)
    up.walk(.6, .9, x=700, y=826)
    up.head.to(.8, .5, r=-9)
    up.talk((a, s.D - .3))
    up.front.hold(a, 80, -190, .5).hold(b, 90, -150, .5).shake(b + .6, s.D, 11, .6)
    up.back.hold(b, -80, -150, .5)
    treasure = Node(more.box(0, 90, 150, 84, "#7a3b22") + "".join(C(-58 + i * 13, 4 - (i % 3) * 13, 9, ("#c4382f", GOLD, "#2b4fa0", "#fbf6ea", "#2f7a56")[i % 5], INK, 1.2) for i in range(10)), size=1.2)
    gems = Node(None, 0, -10, dust=dict(n=20, box=[-60, -90, 60, -60], vy=70, life=1.1, size=[3, 6], colors=["#f0d078", "#e2552c", "#6f9be6", "#ffffff"]))
    s.add(thought(800, 250, treasure, gems, t=b, s=.95))
    s.add(song(1100, 500, .1, b, -1, 420, -20))
    s.cam((0, -20, 40, 1.14), (s.D, 20, 30, 1.3))

    # green as the garden
    s = f.shot(4, 0, 2)
    s.add(*night)
    s.add(rug(520, 690, 760, 145), candle(170, 770, .9), candle(830, 790, .9))
    tree = s.add(Tree(1120, 806))
    a = s.at(1)
    tree.hole.at["o"] = 1
    tree.hole.to(.3, .4, o=.3)
    love = s.add(shirin(290, 812, "queen", s=1.06))
    man = s.add(khosrow(450, 830, s=1.16))
    boy = s.add(barbad(1120, 590, True, s=1, flip=-1, o=0))
    boy.show(.2, .3)
    boy.front.hold(.2, 26, -290, .2).hold(.8, 30, -200, .4).hold(1.3, 26, -290, .4).hold(1.9, 30, -110, .4)
    boy.back.hold(.2, -26, -210, .2).hold(.8, -26, -290, .4).hold(1.3, -26, -210, .4).hold(1.9, -26, -106, .4)
    boy.to(.4, .7, y=700).to(1.2, .6, y=832)
    boy.walk(2, 1.2, x=760)
    bent = s.add(barbad(740, 832, True, s=1.08, flip=-1, seated=True, front=(78, -20), back=(58, -18), o=0))
    boy.hide(3.3, .2)
    bent.show(3.25, .2)
    bent.lean(3.4, 46, .6).lean(a + .2, 0, .7)
    bent.front.hold(a + .3, 30, -126, .6)
    bent.back.hold(a + .3, 10, -110, .6)
    bent.talk((a + .3, s.D - .3))
    man.front.hold(.4, 96, -156, .5).hold(3.6, 80, -120, .7)
    man.nod(a + 1.5, 8, .5)
    s.cam((0, 60, 20, 1.12), (3, 0, 40, 1.2), (s.D, -60, 70, 1.5))

    # why did you keep him from me?
    s = f.shot(4, 2, 5)
    s.add(*night)
    s.add(rug(700, 690, 860, 145), candle(230, 770, .9), candle(1180, 790, .9))
    a, b = s.at(1), s.at(2)
    boy = s.add(barbad(440, 826, True, front=(70, -130)))
    man = s.add(khosrow(700, 830, flip=-1, s=1.16))
    first = s.add(sargash(1080, 830, True, flip=-1))
    boy.talk((.1, s.D * .24))
    man.turn(a - .9, 1)
    man.talk((a, s.D - .3))
    man.front.hold(a - .3, 104, -150, .5).hold(a + 1.6, 60, -120, .5).hold(b, 90, -168, .5).shake(b + .5, s.D, 10, .5)
    man.back.hold(a + 1.5, -84, -140, .5).hold(b, -34, -100, .5)
    first.lean(a, 12, .6)
    first.head.to(a, .6, r=12)
    first.front.hold(a + .2, 18, -128, .5)
    first.back.hold(a + .2, 8, -118, .5)
    first.walk(b, s.D - b, x=1210, pace=.7)
    s.cam((0, -120, 50, 1.24), (a, 40, 50, 1.26), (s.D, 80, 60, 1.44))

    # the king of all singers
    s = f.shot(4, 5)
    s.add(*court)
    s.add(rug(), seat(1040, 742, "#1f6f78", s=1.18))
    man = s.add(khosrow(1040, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    s.add(Node(None, 700, 700, glow=[340, "#ffe9a088"]).swing("s", .06, 2.4))
    boy = s.add(green_lute(barbad(700, 826, True, s=1.26, seated=True)))
    boy.front.shake(.1, s.D, 12, .42)
    boy.head.talk((.4, s.D - 1))
    boy.hold.swing("r", 2.4, 1.7)
    for x, c in ((560, "#7a3b22"), (870, "#2b4fa0")):
        s.add(Node(more.box(0, 0, 110, 60, c) + "".join(C(-38 + i * 11, -68 - (i % 3) * 8, 8, ("#c4382f", GOLD, "#2b4fa0", "#fbf6ea")[i % 4], INK, 1.1) for i in range(8)), x, 846, size=1.2))
    for i, (x, n) in enumerate(((250, 1), (380, 2), (1290, 5))):
        m = s.add(noble(x, 800 + (i % 2) * 20, n, s=1.04, flip=1 if x < 800 else -1))
        m.head.swing("r", 5, 1.7, i * .2)
    s.add(song(760, 560, .3, s.D - 1, 1, 560, -190), song(640, 560, .5, s.D - 1, -1, 500, -170), petals(800, 200, 1300, 36))
    s.cam((0, 0, 40, 1.12), (s.D, -40, 60, 1.4))
    return f
