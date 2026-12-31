"""Bandui, who wore the king's crown for his king."""
from bahram_chubin import bahram
from cast import *
from gordieh import gostaham
from mazdak import bread
from miller import bonfire
from sets import *
from shapur_rome import cell, column
from shirin import carry, cup
from stage import Film
from sudabeh import chain

RED = dict(motif="#f9e08a", sash=GOLD)
STEP = dict(front=(30, -110), back=(-26, -106))


def in_red(x, y, **k):
    """The king's red robe with the gold: first Khosrow wears it, then Bandui."""
    p = Person(x, y, "#c4382f", "#e8733f", "crown", "#4a3626", **{"s": 1.14, **RED, **STEP, **k})
    p.head.add(Node("".join(C(q, -22, 3.6, GOLD, INK, .8) for q in (-21, 25)), size=1.5))
    return p


def plain(x, y, **k):
    """Khosrow without crown and robe."""
    return Person(x, y, "#8a6a4a", None, "turban", "#4a3626", **{"s": 1.14, "motif": "#7d6a50", "hatc": "#8a6a4a", **STEP, **k})


def bandui(x, y, **k):
    return Person(x, y, "#2f5a6a", "#c9a06f", "turban", "#4a3626", **{"s": 1.14, "motif": "#f0d9a8", "hatc": "#1f6f78", **STEP, **k})


def bishop(x, y, **k):
    return Person(x, y, "#3f3a5a", "#e9e2d6", "cap", "#f7f3ea", **{"s": 1.08, "motif": "#8d86a8", "hatc": "#2a2233", **STEP, **k})


def monk(x, y, n=0, **k):
    return Person(x, y, ("#4a3a30", "#5a4a40", "#3f3a4a")[n % 3], None, "cap", ("#4a3626", None, "#8d8478")[n % 3], **{"motif": "#6b5a4a", "hatc": "#2a2233", **STEP, **k})


def officer(x, y, **k):
    """The son of Siavash, who leads the riders and later guards Bandui."""
    return Person(x, y, "#2f7a56", None, "helmet", "#241914", **{"s": 1.12, "motif": "#f0d078", "sash": "#2b4fa0", **STEP, **k})


def rides(x, y, who="king", **k):
    look = {"king": ("#c4382f", "#e8733f", "crown", "#f9e08a", "#5a3424", "#2b4fa0"), "plain": ("#8a6a4a", "#5a4a40", "turban", "#7d6a50", "#5a3424", "#2b4fa0"), "bandui": ("#c9a06f", "#2f5a6a", "turban", "#2f5a6a", "#e9e2d6", "#1f6f78"), "gostaham": ("#d9762b", "#5a3620", "turban", "#f0c25a", "#c9a27a", "#2f7a56"), "officer": ("#2f7a56", "#2b4fa0", "helmet", "#f0d078", "#8a5a3c", "#d9762b")}
    robe, trousers, hat, motif, col, cloth_ = look[who]
    beard = {"gostaham": "#6b6156", "officer": "#241914"}.get(who, "#4a3626")
    return Horse(x, y, **{"s": .72, "col": col, "cloth": cloth_, "mane": mix(col, "#000000", .55), "robe": robe, "trousers": trousers, "hat": hat, "motif": motif, "beard": beard, **k})


FOOT, ROOF, HIDDEN = 730, 392, 660  # the ground, the roof, and where someone stands inside, behind the wall


def monastery(x=800, w=450):
    """The House of God: the wall with its dark doorway, the iron door as two wings, and the parapet in front of the roof."""
    a, h = x - w / 2, FOOT - ROOF
    o = rect(a, ROOF, w, h, "#e6cfa6", INK, 2) + clip(f"M{a} {ROOF}h{w}v{h}h{-w}Z", "".join(P(f"M{a - (r % 2) * 22 + c * 44} {ROOF + r * 28}h44v28", "none", "#b98f5a", 1) for r in range(13) for c in range(12)))
    o += rect(a - 10, ROOF + 56, w + 20, 30, "#1a3277", GOLD, 2) + vine(a, ROOF + 71, a + w, ROOF + 71, 11, GOLD, 54, "#e6c36a")
    for X in (a + 38, a + w - 102):
        o += P(archp(X, FOOT - 110, 64, 110), "#5a1f2b", GOLD, 4) + P(f"M{X + 32} {FOOT - 214}V{FOOT - 110}M{X} {FOOT - 148}H{X + 64}", "none", "#a8743f", 3)
    o += P(archp(x - 62, FOOT, 124, 196), "#2a1a22", GOLD, 6)
    wings = []
    for q in (-1, 1):
        half = clip(f"M{0 if q > 0 else -62} -220h62v220h-62Z", P(archp(-62, 0, 124, 196), "#5c6472", INK, 2)) + P("M0 -190V0", "none", INK, 3) + "".join(C(q * b, -c, 4.6, "#c3cad6", INK, 1) for b in (18, 43) for c in (24, 60, 96, 130))
        wings.append(Node(G(half, f"translate({-62 * q} 0)"), x + 62 * q, FOOT, size=1.1))
    top = rect(a - 8, ROOF - 4, w + 16, 40, "#e6cfa6", INK, 1.8) + merlons(a - 8, ROOF - 2, w + 16, "#1f6f78", 32)
    return Node(o, size=1.1), wings, Node(top, size=1.1)


def spears(k, x=70, y=-215, l=200):
    """Gives a rider an upright spear."""
    lance = k.front.hand.add(spear(l)).kids[0]
    carry(k, lance, 0, x, y, .01)
    return lance


def film():
    f = Film("bandui", "#6b2a1c")
    dunes = [far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 9), meadow(650, *SAND, step=92)]
    hills, green = far_hills(None, 420, .35, 11), meadow(660, "#d6e2b0", "#9dc08c")
    night_hills, night_green = far_hills(more.NIGHT, 420, .35, 11), meadow(660, "#7fa58c", "#4f7d6c")
    wall, _, parapet = monastery()
    court = dict(a="#7a559c", b="#c98f28", bg="#f0e4d0")
    throne_room = hall(560, **court)

    def house(shut=True):
        """The monastery; people on the roof belong between its two parts."""
        wings = monastery()[1]
        for q in wings:
            q.at["sx"] = 1 if shut else .16
        return wings

    # the crown taken by force
    s = f.shot(0, 0, .5)
    s.add(*throne_room, rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(880, 742, "#1f3f4a", s=1.2))
    man = s.add(bahram(880, 696, s=1.2, seated=True, front=(56, -80), back=(-54, -70)))
    prize = Node(crown(0, 0, 1.3), 880, 330, size=1.6, kids=[Node(None, glow=[110, "#fff0b0aa"])])
    s.add(prize.to(.3, 1.1, y=448).to(1.5, .1, o=0))
    ruler = s.add(bahram(880, 696, hat="crown", s=1.2, seated=True, front=(56, -80), back=(-54, -70), o=0))
    man.front.hold(.2, 30, -232, .5)
    man.back.hold(.2, -30, -232, .5)
    man.hide(1.4, .2)
    ruler.show(1.35, .2)
    ruler.front.hold(2, 90, -130, .6)
    for i, x in enumerate((290, 420, 550, 1210, 1340)):
        p = s.add(soldier(x, 812 + (i % 2) * 22, i, s=1.02, flip=1 if x < 800 else -1))
        p.lean(1.7 + i * .1, 15, .5)
    s.cam((0, 0, 50, 1.18), (s.D, 50, 40, 1.34))

    # across the desert
    s = f.shot(0, .5, 2)
    s.add(sky("dusk"), sun(1240, 210), drift(170, 1, 300, 12), *dunes)
    a = s.at(1)
    crew = [s.add(knight(-140 - i * 170, 770 + (i % 2) * 16, i, s=.5, hat="turban")) for i in range(3)]
    third = s.add(rides(0, 796, "gostaham", s=.62))
    boss = s.add(rides(620, 816))
    uncle = s.add(rides(130, 852, "bandui"))
    s.add(dustcloud(300, 850, 900, n=46))
    for k in (*crew, third, boss):
        k.gallop(0, s.D, x=k.at["x"] + 300, period=.54)
    uncle.gallop(0, s.D, x=575, period=.5)
    boss.head.to(1, .6, r=8)
    uncle.front.hold(a, 120, -190, .5)
    uncle.head.talk((a + .2, s.D - .3))
    s.cam((0, -40, 50, 1.14), (a, 10, 60, 1.2), (s.D, 20, 90, 1.5))

    # thirty thousand riders
    s = f.shot(0, 2, 3)
    s.add(sky("red"), *dunes)
    for row in range(3):
        for i in range(8):
            k = s.add(knight(-420 + i * 190 + row * 70, 690 + row * 52, i + row, s=.36 + row * .07))
            spears(k)
            k.gallop(0, s.D, x=k.at["x"] + 520, period=.54)
        s.add(dustcloud(600, 700 + row * 52, 1700, n=40))
    first = s.add(rides(260, 852, "officer"))
    spears(first)
    first.gallop(0, s.D, x=900, period=.52)
    s.cam((0, -60, 40, 1.12), (s.D, 60, 40, 1.16))

    # walls as high as the sky
    s = f.shot(0, 3)
    s.add(sky("gold"), drift(170, 1, 300, 12), hills, green, wall, *house(False), parapet)
    old = s.add(bishop(770, 744, s=.5, flip=-1))
    train = [s.add(rides(-60 - i * 150, 800 + (i % 2) * 14, w, s=.4)) for i, w in enumerate(("king", "bandui", "gostaham"))]
    for i, k in enumerate(train):
        k.step(0, s.D - .6, x=560 - i * 160, period=.9)
        k.head.to(1.4 + i * .2, .6, r=-12)
    old.front.hold(s.D - 2.2, 70, -160, .5)
    old.lean(s.D - 1.6, 14, .5)
    s.cam((0, -230, 150, 1.6), (s.D * .5, -100, 90, 1.4), (s.D, 0, 40, 1.16))

    # bread, cress and wine
    s = f.shot(1, 0, 1)
    s.add(sky("day"), drift(170, 1, 900, 10, -1), hills, green, wall, *house(False), parapet)
    s.add(rug(860, 740, 760, 116, "#8a5a3c", "#3f5a3a"))
    boss = s.add(in_red(800, 826, seated=True, flip=-1, front=(50, -70), back=(-46, -66)))
    uncle = s.add(bandui(1010, 830, seated=True, flip=-1, front=(50, -70), back=(-46, -66)))
    third = s.add(gostaham(1200, 830, seated=True, flip=-1, front=(50, -70), back=(-46, -66)))
    old = s.add(bishop(160, 826))
    loaf = Node(bread().art, size=1.5)
    old.front.hand.add(loaf)
    carry(old, loaf, 0, 74, -112, .01)
    old.walk(0, 1.8, x=560)
    old.lean(1.9, 14, .5)
    his = Node(loaf.art, size=1.5, o=0)
    boss.front.hand.add(his.to(2.9, .05, o=1))
    carry(boss, his, 2.2, 88, -96, .6)
    loaf.to(2.9, .05, o=0)
    carry(boss, his, 3.4, 44, -112, .7)
    old.lean(3.1, 0, .5)
    cress = "".join(P(f"M{q * 9} 0q{q * 3} -18 {q * 7} -26", "none", "#2f6239", 2.6) + C(q * 16 - 4, -28, 7, "#5f9f3a", INK, 1) + C(q * 12 + 4, -18, 6, "#7fb04a", INK, 1) for q in (-3, -2, -1, 0, 1, 2, 3)) + P("M-44 -4H44Q34 18 0 20Q-34 18 -44 -4Z", GOLD, INK, 1.5)
    s.add(Node(cress, 910, 830, size=1.5), cup(700, 838, 1.2))
    for i, p in enumerate((uncle, third)):
        p.front.hold(1.6 + i * .5, 92, -40, .6).hold(3 + i * .5, 24, -122, .7)
    s.cam((0, -40, 60, 1.24), (s.D, 0, 80, 1.42))

    # the bishop comes running
    s = f.shot(1, 1)
    s.add(sky("dusk"), drift(170, 1, 300, 10), hills, meadow(650, *SAND, step=92))
    a, b = s.at(1), s.at(2)
    s.add(dustcloud(1330, 640, 620, "#2a1f2a66", 120, o=0).to(a - .6, 1.4, o=1))
    host = Node("".join(P(f"M{i * 34} {(i % 3) * 5}l3 -40", "none", "#3a2a35", 3) for i in range(12)), 1140, 640, size=1.2, o=0)
    s.add(host.to(b, 1.2, o=1).swing("y", 3, .5))
    uncle = s.add(bandui(470, 812, seated=True, s=1.24, front=(66, -44), back=(-46, -60)))
    boss = in_red(0, 0, s=1.1, front=(20, -112), back=(-20, -106))
    boss.head.shut(.6, b + 1)
    s.add(lying(boss, 800, 772, -90).swing("sy", .014, 3))
    uncle.head.to(.5, .7, r=12)
    old = s.add(bishop(1640, 826, flip=-1))
    old.walk(a - .3, 1.7, x=1010, pace=.32)
    old.front.hold(a - .3, 50, -170, .3)
    uncle.head.to(a, .4, r=-4)
    old.talk((b, s.D - .2))
    old.front.hold(b - .3, 90, -130, .4)
    old.back.hold(b + .3, -84, -160, .5).shake(b + .9, s.D, 12, .5)
    uncle.back.hold(b + 1, -20, -100, .5)
    s.cam((0, -150, 80, 1.46), (a - .4, -150, 80, 1.5), (b, 40, 50, 1.2), (s.D, 80, 40, 1.24))

    # the crown and the robe
    s = f.shot(2, 0, 2)
    s.add(sky("dusk"), hills, green, wall, *house(False), parapet)
    a = s.at(1)
    uncle = s.add(bandui(600, 830))
    boss = s.add(in_red(960, 830, flip=-1))
    bare = s.add(plain(960, 830, flip=-1, o=0))
    horse = s.add(Horse(1330, 846, .72, 1, "#5a3424", "#2b4fa0", "#2a1a16"))
    horse.rear(a, -8, .4, .1)
    uncle.talk((.2, s.D - 1.2))
    uncle.front.hold(.3, 92, -140, .5)
    prize = Node(crown(0, 0, 1.25), 957, 580, size=1.6, o=0)
    robe = Node(cloth(cr([(-30, -46), (0, -54), (34, -44), (46, 0), (36, 50), (-34, 52), (-44, 2)], True), "#c4382f", "#f9e08a", 14) + P("M-4 -52L-10 50M8 -52L14 50", "none", GOLD, 3), 930, 720, size=1.5, o=0)
    c = 2.6
    boss.front.hold(c - 1, 30, -238, .6)
    boss.back.hold(c - 1, -18, -238, .6)
    boss.hide(c, .3)
    bare.show(c - .1, .3)
    s.add(robe.to(c, .2, o=1).to(c + 1.6, .9, x=720, y=726), prize.to(c, .1, o=1).to(c + .3, .9, x=722, y=690))
    bare.front.hold(c, 40, -230, .01).hold(c + .3, 100, -140, .8).hold(a, 40, -106, .5)
    uncle.front.hold(c + .4, 104, -128, .6)
    uncle.back.hold(c + 1.4, 78, -92, .8)
    bare.turn(a + 1.6, 1)
    bare.walk(a + 1.9, 1.4, x=1200, pace=.4)
    uncle.front.hold(a + 1, 120, -170, .5)
    prize.to(a + .9, .5, x=700, y=728)
    s.cam((0, -20, 60, 1.3), (a, -20, 60, 1.36), (s.D, 60, 50, 1.24))

    # like the wind, and up the mountain
    s = f.shot(2, 2, 4)
    crag = ridge([(-240, 330), (0, 300), (220, 380), (420, 560), (520, 690)], 1, 430, 116)
    s.add(sky("storm"), drift(170, 1, 900, 40), hills, green, crag)
    a = s.at(1)
    boss = s.add(rides(500, 846, "plain", s=.8))
    mates = [s.add(rides(330, 812, "gostaham", s=.68)), s.add(knight(170, 806, 1, s=.62, hat="turban"))]
    s.nodes.append(s.nodes.pop(s.nodes.index(boss)))
    for i, k in enumerate((boss, *mates)):
        k.gallop(0, a - .3, x=k.at["x"] + 1700, period=.46)
    s.add(dustcloud(500, 850, 500, n=40).to(0, a - .3, LINEAR, x=2000))
    s.add(Node(None, dust=dict(n=40, box=[-200, 300, 1500, 840], vx=420, vy=10, sway=20, life=2, size=[4, 8], colors=["#8aa04a", "#c98f28"], shape="petal")))
    for i in range(5):
        p = s.add((bishop if not i else monk)(760 + i * 78, 806 + (i % 2) * 18, *([] if not i else [i]), s=.72, flip=-1, o=0))
        p.show(a - 1.6, .4)
        p.walk(a - 1.4 + i * .05, s.D - a + 1.6, x=210 + i * 96, y=478 + i * 72, s=.56, pace=.36)
    s.cam((0, 0, 50, 1.16), (a - .8, 40, 50, 1.16), (s.D, -190, 40, 1.24))

    # the iron door
    s = f.shot(2, 4)
    wings = house(False)
    s.add(sky("dusk"), hills, green)
    up = s.add(in_red(800, HIDDEN, s=.86))
    uncle = bandui(640, 800, s=.86)
    uncle.hold.kids.insert(3, Node(None, 50, -112, s=.8, kids=[Node(robe.art, size=1.5), Node(crown(0, -40, 1.25), size=1.5)]))
    uncle.front.hold(0, 60, -96, .01)
    uncle.back.hold(0, 44, -90, .01)
    uncle.walk(0, 1.2, x=800, y=732, s=.68, pace=.3)
    uncle.turn(1.2, -1)
    uncle.to(2, .3, o=0)
    for w in wings:
        w.to(1.4, .6, IN, sx=1)
    s.add(wall, uncle, *wings, parapet)
    up.walk(3.4, 1.3, y=ROOF + 6, pace=.4)
    up.front.hold(4.7, 78, -160, .5)
    up.back.hold(4.7, -74, -156, .5)
    s.cam((0, 0, 120, 1.6), (2.4, 0, 120, 1.7), (s.D, 0, -10, 1.3))

    # that is Khosrow!
    s = f.shot(3, 0, 4)
    s.add(sky("gold"), drift(170, 1, 300, 10), hills, green)
    a, b = s.at(1), s.at(3)
    up = s.add(in_red(800, ROOF + 6, s=.86))
    s.add(wall, *house(), parapet)
    left = [s.add(knight(x - 700, y, i, s=z)) for i, (x, y, z) in enumerate(((240, 770, .5), (420, 800, .5), (130, 830, .56)))]
    right = [s.add(knight(x + 700, y, i + 1, s=z, flip=-1)) for i, (x, y, z) in enumerate(((1360, 770, .5), (1180, 800, .5), (1470, 830, .56)))]
    boss = s.add(rides(-300, 852, "officer", s=.66))
    for i, k in enumerate((*left, *right, boss)):
        spears(k)
        k.gallop(0, 2.2, x=(240, 420, 130, 1360, 1180, 1470, 330)[i], period=.5)
        t = (a if i % 2 else b) + i * .07
        carry(k, k.front.hand.kids[0], t, 110, -220, .4, 14)
        k.head.to(a + i * .05, .4, r=-10)
        k.head.talk((t, t + 1.4))
    s.add(dustcloud(800, 850, 1700, n=50).to(2.6, 1, o=0))
    up.front.hold(a - .8, 82, -164, .6).hold(b - .4, 60, -150, .5)
    up.back.hold(a - .8, -78, -160, .6)
    up.turn(b - .6, -1)
    s.cam((0, 0, 30, 1.14), (a, 0, 10, 1.14), (s.D, 0, -50, 1.4))

    # let him rest tonight
    s = f.shot(3, 4)
    s.add(sky("gold"), Node(rect(L, T, WIDE, HIGH, lg("#5a3a78", "#d98a6f", "#f6dfa4")), depth=.15, size=.3, o=0).to(s.at(4) - 1, 3, o=1), drift(170, 1, 300, 10), hills, green)
    a, b, c, d = (s.at(i) for i in range(1, 5))
    up = s.add(in_red(800, ROOF + 6, s=.86, front=(60, -150), back=(-78, -160)))
    up.walk(.4, 1.2, y=HIDDEN, pace=.4)
    uncle = s.add(bandui(800, HIDDEN, s=.86))
    uncle.walk(2.6, 1.3, y=ROOF + 6, pace=.4)
    s.add(wall, *house(), parapet)
    men = []
    for i, (x, y) in enumerate(((180, 800), (320, 830), (1250, 800), (1400, 830))):
        way = 1 if x < 800 else -1
        s.add(Horse(x - way * 60, y - 26, .5, way, *(("#8a5a3c", "#d9762b", "#3b2016"), ("#c76a3a", "#2f7a56", "#5a2416"))[i % 2]))
        men.append(s.add(soldier(x + way * 80, y, i, s=.9, flip=way)))
    boss = s.add(officer(540, 836, s=.96))
    uncle.talk((a, d - .3))
    uncle.front.hold(a, 78, -150, .5).hold(b, 30, -128, .5).hold(c, 84, -190, .5)
    uncle.back.hold(b, -10, -124, .5).hold(c, -30, -104, .5)
    tired = Node(None, 0, 30, s=.8, kids=[lying(in_red(0, 0, front=(20, -112), back=(-20, -106)), 120, 40, -90)])
    tired.kids[0].kids[0].head.shut(0)
    s.add(thought(1130, 262, tired, t=a + .4, s=.8).to(c, .8, o=0))
    for i, p in enumerate((*men, boss)):
        p.head.to(a + i * .08, .4, r=-12).to(d + i * .1, .5, r=10)
        p.front.hold(d + i * .1, 18, -138, .5)
        p.lean(d + 1.2 + i * .1, 8, .6)
    s.cam((0, 0, -10, 1.24), (a, 60, -30, 1.36), (d, 0, 10, 1.18), (s.D, -40, 25, 1.14))

    # one more day, and fires at night
    s = f.shot(4, 0, 4)
    a, b, c = s.at(1), s.at(2), s.at(3)
    dark = lambda node: Node(node.art, depth=node.depth, size=node.size, o=0).to(c - 1.2, 1.8, o=1)
    s.add(sky("dawn"), sun(300, 200), dark(sky("night")), twinkle(o=0).to(c - 1.2, 1.8, o=1), hills, dark(night_hills), green, dark(night_green))
    uncle = s.add(bandui(800, ROOF + 6, s=.86))
    s.add(wall, *house(), parapet)
    uncle.talk((a, c - 1.4))
    uncle.front.hold(a - .3, 40, -128, .5).hold(b, 84, -160, .5)
    uncle.to(c - .6, .6, y=HIDDEN)
    prays = in_red(0, 80, s=.62, seated=True, front=(56, -166), back=(42, -162))
    prays.head.at["r"] = -8
    s.add(thought(1120, 262, prays, t=a + .1, s=.95).to(c - 1.6, .6, o=0))
    men = [s.add(soldier(x, 806 + (i % 2) * 18, i, s=.94, seated=True, flip=1 if x < 800 else -1, front=(50, -80))) for i, x in enumerate((250, 540, 1010, 1330))]
    boss = s.add(officer(420, 836, s=1))
    for i, p in enumerate((*men, boss)):
        p.head.to(.6 + i * .1, .4, r=-10).to(b + 1 + i * .1, .5, r=4)
    boss.lean(b + 1.2, 12, .4).lean(b + 2.2, 0, .4)
    s.wash("#0b1433", (0, 0), (c - 1.2, 0), (c + .6, .26), (s.D, .26))
    for i, (x, y, z) in enumerate(((380, 796, .6), (1170, 796, .6), (110, 750, .4), (1480, 750, .4), (640, 836, .5), (960, 840, .5))):
        blaze = Node(None, o=0, kids=[Node(None, x, y - 30, glow=[170 * z + 40, "#f9a84c66"]), *bonfire(x, y, z)[1:]])
        s.add(blaze.to(c + .3 + i * .35, .5, o=1))
    s.cam((0, 40, -20, 1.34), (c - 1, 0, 20, 1.24), (s.D, 0, 50, 1.12))

    # only in Rome
    s = f.shot(4, 4)
    s.add(sky("night"), twinkle(), moonlight(300, 190), night_hills, night_green)
    a, b = s.at(1), s.at(2)
    uncle = s.add(bandui(800, HIDDEN, s=.86))
    uncle.walk(0, 1.3, y=ROOF + 6, pace=.4)
    s.add(wall, *house(), parapet)
    s.wash("#0b1433", (0, .22), (s.D, .22))
    torch = Node(P("M-5 0L-8 -44H8L5 0Z", "#7a4a2a", INK, 1.4), size=1.6, kids=[Node(None, 0, -60, glow=[170, "#f9b84c66"]), Node(flame([(0, 0), (4, -16), (-3, -34), (2, -52)], 11), 0, -42, wave=[4, .6, .7, 0, 1, 1], size=2)])
    uncle.back.hand.add(torch)
    carry(uncle, torch, 0, -72, -150, .01)
    uncle.talk((a, s.D - .4))
    uncle.front.hold(a, 90, -160, .5).hold(b, 84, -196, .5)
    away = rides(-60, 60, "plain", s=.3)
    away.gallop(a, b - a + .4, x=110, period=.5)
    s.add(thought(1130, 250, away, t=a + .2, s=1).to(b - .3, .4, o=0))
    city = Node(column(-70, 70, 150) + column(0, 70, 170) + column(70, 70, 150) + P("M-130 -84L0 -140L130 -84Z", "#f3e2c2", INK, 2), size=1.1)
    s.add(thought(1130, 250, city, plain(16, 86, s=.5), t=b + .1, s=1))
    s.add(*bonfire(170, 790, .5), *bonfire(1420, 800, .5))
    men = [s.add(soldier(x, 806 + (i % 2) * 22, i, s=.98, flip=1 if x < 800 else -1)) for i, x in enumerate((330, 640, 980, 1240))]
    boss = s.add(officer(490, 838, s=1.04))
    for i, p in enumerate((*men, boss)):
        p.head.to(.4 + i * .08, .5, r=-12)
        p.front.hold(b + .6 + i * .15, 22, -226, .4)
        p.back.hold(b + .6 + i * .15, -22, -224, .4)
        p.lean(b + .9 + i * .15, -7, .3)
        p.head.to(b + 1.8 + i * .1, .5, r=12)
    s.cam((0, 0, 20, 1.22), (a, 90, -20, 1.34), (b, 90, -10, 1.3), (s.D, 0, 20, 1.13))

    # you have tricked my army
    s = f.shot(5, 0, 5)
    s.add(*throne_room, rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(1080, 742, "#1f3f4a", s=1.2))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    ruler = s.add(bahram(1080, 696, hat="crown", s=1.2, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    guard = s.add(officer(-260, 820))
    other = s.add(soldier(60, 832, 1, s=1.06))
    uncle = s.add(bandui(-90, 836, front=(30, -88), back=(22, -84), s=1.18))
    uncle.hold.add(Node(rect(-13, -7, 26, 14, "#6b7686", INK, 1.6), 27, -86, size=1.5))
    for p, x in ((other, 800), (uncle, 640), (guard, 440)):
        p.walk(0, a, x=x, pace=.45)
    other.turn(a + .2, -1)
    ruler.talk((a, c - .2))
    ruler.front.hold(a - .2, 104, -170, .3).shake(a + .2, c - .3, 15, .35).hold(d, 56, -84, .6)
    ruler.back.hold(b, -80, -150, .4).hold(d, -54, -70, .5)
    ruler.lean(a, 9, .3).lean(c, 0, .6)
    guard.head.to(a + .5, .5, r=14)
    uncle.talk((c, s.D - .2))
    uncle.head.to(c - .2, .4, r=-6)
    uncle.lean(d + 1, 8, .6)
    s.add(thought(760, 268, portrait("crown", "#4a3626", s=1.15), t=c + .2, s=.9))
    s.cam((0, -120, 50, 1.18), (a, 60, 40, 1.24), (c, -30, 40, 1.26), (s.D, -70, 40, 1.3))

    # seventy days
    s = f.shot(5, 5, 7)
    a = s.at(1)
    room, door = cell(False)
    s.add(*room)
    night = Node(P(archp(520, 380, 130, 180), "#0d1a47"), depth=.95, size=1, o=0)
    for i in range(3):
        night.to(.2 + i * a / 3, .3, o=.7).to(.2 + i * a / 3 + a / 6, .3, o=0)
    s.add(night)
    uncle = s.add(bandui(640, 814, seated=True, s=1.2, front=(52, -62), back=(-44, -58)))
    links = chain(9)
    links.at.update(x=712, y=782, s=1.25)
    s.add(links.to(a + 3, .4, o=0))
    s.add(Node(P("M-24 12a24 14 0 1 0 48 0a24 14 0 1 0 -48 0", "none", "#6b7686", 7), 690, 780, size=1.4).to(a + 3, .3, y=806, r=30))
    for i, n in enumerate((28, 28, 14)):  # seventy marks on the wall
        days = "".join(P(f"M{k * 13 + k // 7 * 12} 0v26", "none", "#e6dcc8", 3) for k in range(n))
        s.add(Node(days, 700, 330 + i * 44, size=1, depth=.95, o=0).to(.3 + i * a / 3, .5, o=.8))
    guard = s.add(officer(1160, 826, flip=-1))
    uncle.talk((.6, a - .4))
    uncle.front.hold(.6, 78, -130, .5).hold(a, 40, -120, .5)
    guard.head.to(1, .5, r=8)
    guard.front.hold(a - .6, 22, -138, .5)
    guard.walk(a + .5, 1.2, x=850, pace=.45)
    key = Node(C(0, 0, 8, "none", GOLD, 4) + P("M0 8V34M0 32h9M0 24h8", "none", GOLD, 4), size=1.8, o=0)
    guard.front.hand.add(key.to(a + .5, .2, o=1))
    carry(guard, key, a + 1.7, 84, -60, .6)
    guard.lean(a + 1.7, 24, .6).lean(a + 3.2, 0, .5)
    s.wash("#14102a", (0, .22), (a, .22), (a + 2, .06), (s.D, 0))
    s.cam((0, -30, 40, 1.22), (s.D, -20, 70, 1.46))

    # news of the king
    s = f.shot(5, 7)
    s.add(sky("gold"), sun(300, 200), drift(170, 1, 900, 10, -1), *dunes)
    s.add(Node(more.tent(330, 700, .9, "#1f6f78", "#f0c25a") + more.tent(1390, 700, .9, "#7a559c", "#d9762b"), depth=.9, size=1), Node(more.tent(1060, 760, 1.35, "#8a2433", "#e6bf73"), size=1))
    host = s.add(Person(930, 826, "#2b4fa0", "#8a2433", "cap", "#241914", s=1.16, flip=-1, motif="#f0d078", hatc="#e6bf73", **STEP))
    uncle = s.add(bandui(260, 826))
    uncle.walk(0, 1.6, x=720)
    uncle.lean(1.7, 14, .4).lean(2.4, 0, .4)
    host.front.hold(1.5, 80, -140, .5).hold(3.2, 40, -106, .5)
    host.talk((1.9, 3.6))
    uncle.turn(3.9, -1)
    uncle.front.hold(4.1, 40, -226, .6)
    host.head.to(4, .5, r=-6)
    s.add(thought(520, 262, portrait("crown", "#4a3626", s=1.15), t=4.2, s=.95))
    s.cam((0, 20, 50, 1.16), (3.6, 20, 50, 1.24), (s.D, -70, 40, 1.32))
    return f
