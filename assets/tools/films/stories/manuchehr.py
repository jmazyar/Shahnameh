"""Manuchehr avenges Iraj."""
from cast import *
from sets import *
from stage import Film
from iraj import brother, father


def hero(x, y, **k):
    """Manuchehr, as in the film of Rudabeh."""
    return Person(x, y, "#2f7a56", "#d9762b", "crown", "#4a3626", **{"motif": "#f0d078", "s": 1.14, "front": (34, -108), "back": (-28, -102), **k})


def rides(x, y, **k):
    """Manuchehr on his white horse, in armour."""
    return Horse(x, y, **{"s": .82, "col": "#e9e2d6", "cloth": "#c4382f", "mane": "#b9ada0", "robe": "#2f7a56", "trousers": "#2b4fa0", "hat": "crown", "beard": "#4a3626", "motif": "#f0d078", **k})


def tur(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#2b2630", "cloth": "#d9762b", "robe": "#2b4fa0", "trousers": "#c4382f", "hat": "crown", "beard": "#1b1118", "motif": "#f0d078", **k})


def salm(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#8a5a3c", "cloth": "#2b4fa0", "mane": "#3b2016", "robe": "#d9762b", "trousers": "#1f6f78", "hat": "crown", "beard": "#4a3626", "motif": "#f0d078", **k})


def qaren(x, y, **k):
    return Person(x, y, "#c98f28", "#5a3620", "helmet", "#241914", **{"s": 1.1, "front": (34, -108), **k})


def mother(x, y, **k):
    return Person(x, y, "#d9762b", "#1f6f78", "veil", female=True, **{"hatc": "#fbf0dc", "motif": "#fbf0dc", "step": 14, "s": 1.06, "front": (28, -108), "back": (-24, -104), **k})


def later(node, t, dur=.2):
    """Something that appears only at t."""
    node.at["o"] = 0
    return node.show(t, dur)


def aim(arm, tool, t, angle=0, dur=.3):
    """Turns what a hand holds: 0 upright, 90 forward, wherever the arm goes."""
    tool.to(t, dur, r=angle - arm.now("r") - arm.lower.now("r"))


def waves(y, c1="#3f6a9c", c2="#1f3f6a", crest="#9dbcd2"):
    """The sea."""
    out = [Node(rect(L, y, WIDE, 600, lg(c1, c2)), depth=.8, size=.4)]
    line = P(cr([(L - 100 + i * 60, 18 * (i % 2)) for i in range(40)]), "none", crest, 3)
    return out + [Node(line, 0, y + 14 + k * 34, depth=.8, size=.8).swing("x", 30, 5 - k * .6, k * .3) for k in range(4)]


def film():
    f = Film("manuchehr", "#6b1f2c")

    # a daughter, and her son
    s = f.shot(0, 0, 2)
    s.add(*hall(560, a="#a8396b", b="#1f6f78", bg="#f6e7cc"))
    s.add(curtain(-60, 1), rug(800, 640, 1000, 200, "#14504f", "#7a2a4a"))
    a, b = s.at(1), s.at(1, .5)
    nurse = s.add(lady(560, 826, 1, s=1.08, front=(54, -118), back=(46, -100)))
    child = extra(more.baby(0, 0), 4, 6, .62, size=1.3)
    nurse.front.hand.add(child)
    nurse.swing("r", 1.6, 2.2).nod(.6, 14, .8)
    s.add(thought(1000, 262, portrait("diadem", None, s=1.15), t=.5, s=.9).to(a - .5, .6, o=0))
    nurse.hide(a - .2, .5)
    girl = s.add(mother(560, 826, s=.7, o=0).show(a - .1, .5))
    girl.walk(a + .3, 1.3, x=780, s=1.06, pace=.4)
    man = s.add(Person(1260, 826, "#2b4fa0", "#f0c25a", "turban", None, s=1.12, flip=-1, hatc="#c4382f", o=0).show(a, .5))
    man.walk(a + .5, 1.2, x=985, pace=.4)
    girl.front.hold(a + 1.8, 84, -110, .5)
    man.front.hold(a + 1.8, 84, -110, .5)
    s.add(petals(860, 260, 900, 26, o=0).to(a + 1.6, .5, o=1).to(b + 1, .6, o=0))
    small = extra(more.baby(0, 0), 892, 690, .72, size=1.3, o=0)
    s.add(Node(None, 892, 690, glow=[170, "#fff0b0aa"], o=0).to(b + .6, .8, o=1), small.show(b + .5, .6).swing("r", 3, 1.4))
    girl.front.hold(b + .3, 74, -112, .5)
    girl.head.to(b + .6, .6, r=11)
    man.head.to(b + .8, .6, r=10)
    s.cam((0, -100, 50, 1.18), (a, -60, 50, 1.2), (s.D, 60, 70, 1.44))

    # the king's eyes grow bright
    s = f.shot(0, 2)
    s.add(*hall(560, a="#2f7a56", b="#c98f28"))
    s.add(rug(), seat(1000, 742, "#2f7a56", s=1.2))
    a = s.at(1)
    old = s.add(father(1000, 697, s=1.18, flip=-1, seated=True, front=(18, -138), back=(-54, -70)))
    old.head.shut(0, a * .62)
    old.head.at["r"] = 14
    girl = s.add(mother(240, 826, front=(56, -120), back=(48, -102)))
    babe = extra(more.baby(0, 0), 4, 6, .62, size=1.3)
    girl.front.hand.add(babe.to(a * .42, .3, o=0))
    girl.walk(0, a * .36, x=800)
    girl.lean(a * .36, 9, .4).lean(a * .55, 0, .5)
    old.front.hold(a * .3, 80, -110, .5).hold(a * .5, 62, -90, .5)
    old.front.hand.add(extra(more.baby(0, 0), 0, -4, .62, size=1.3, o=0).show(a * .42, .3).to(a - .5, .3, o=0))
    girl.front.hold(a * .5, 30, -108, .5)
    girl.back.hold(a * .5, -24, -104, .5)
    old.head.to(a * .6, .7, r=4)
    s.add(Node(None, 1000, 560, glow=[330, "#ffe9a0aa"], o=0).to(a * .6, .9, o=1).to(a, .8, o=0))
    girl.walk(a - .6, 1.2, x=560, pace=.4)
    girl.to(a + .5, .01, sx=1)
    boy = s.add(Person(800, 832, "#2f7a56", "#d9762b", "diadem", None, s=.76, motif="#f0d078", o=0, front=(40, -130)).show(a - .1, .5))
    boy.front.hand.add(extra(more.book(0, 0, .5), 14, 0, o=0).show(a, .3).hide(a + 2.2, .3))
    old.front.hold(a, 100, -150, .6).shake(a + .6, s.D, 10, .8)
    old.talk((a, s.D - .4))
    boy.nod(a + 1, 10)
    boy.front.hand.add(later(blade(165, .85), a + 2.4))
    boy.front.hold(a + 2.3, 44, -230, .5)
    s.cam((0, -60, 50, 1.16), (a, 110, 60, 1.36), (s.D, 80, 70, 1.4))

    # gold from Salm and Tur
    s = f.shot(1, 0, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[2]], 440, .35, 5), meadow(650, "#c9c68c", "#94955f"))
    s.add(extra(more.tent(0, 0, 1, "#c4382f", "#1f6f78"), 300, 800, 1.15))
    a = s.at(1)
    one, two = s.add(brother("salm", 520, 830)), s.add(brother("tur", 760, 830, flip=-1))
    one.talk((.3, 1.8))
    one.front.hold(.3, 20, -142, .5)
    two.front.hold(.5, 14, -140, .5)
    two.head.to(.7, .5, r=8)
    vision = portrait("crown", "#4a3626", s=1.1)
    s.add(thought(640, 262, vision, t=.3, s=.9).to(a - .3, .6, o=0))
    porters = [camel(1010, 822, 1, 1), s.add(noble(890, 836, 0, s=1.04))]
    s.nodes.insert(-1, porters[0])
    gold = Node(more.box(0, 0, 90, 54, "#7a3b22"), 6, 26, size=1.2)
    porters[1].front.hand.add(gold)
    porters[1].front.hold(0, 60, -110, .1)
    porters[1].back.hold(0, 52, -96, .1)
    two.turn(a - .2, 1)
    one.front.hold(a - .1, 90, -130, .5)
    two.front.hold(a, 96, -160, .5).shake(a + .6, s.D - 1, 10, .7)
    two.talk((a + .2, s.D - 2))
    porters[1].walk(a + 1.6, s.D, x=890 + 170 * (s.D - a - 1.6))
    porters[0].walk(a + 1.6, s.D, x=1010 + 200 * (s.D - a - 1.6))
    s.cam((0, -140, 50, 1.2), (a, -60, 50, 1.18), (s.D, 60, 40, 1.24))

    # not for gold
    s = f.shot(1, 2)
    s.add(*hall(560, a="#2f7a56", b="#c98f28", arch=(620, 330, 420)))
    s.add(rug(), seat(1000, 742, "#2f7a56", s=1.2))
    a = s.at(1)
    old = s.add(father(1000, 697, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    young = s.add(hero(1240, 830, flip=-1))
    post = s.add(noble(520, 830, 0, s=1.04))
    chest = Node(more.box(0, 0, 150, 90, "#7a3b22"), 690, 836, size=1.3, kids=[Node("".join(C(x, y, 8, GOLD, INK, 1.2) for x, y in ((-44, -120), (-24, -128), (-4, -122), (16, -130), (36, -120), (-14, -138), (8, -140))) + C(26, -134, 8, "#c4382f", INK, 1.2) + C(-34, -132, 8, "#2fa58a", INK, 1.2), size=1.6)])
    s.add(chest)
    post.lean(.2, 14, .4).lean(1, 0, .4)
    old.talk((.2, a - .2), (a + .2, s.D - .5))
    old.front.hold(.2, 96, -160, .4).hold(1.4, 104, -110, .25, IN)
    chest.to(1.6, .5, x=600)
    post.walk(1.6, .5, x=440, pace=.3)
    old.front.hold(a, 70, -210, .6).shake(a + .7, s.D, 9, .6)
    young.front.hand.add(later(blade(165, 1.05), a))
    young.front.hold(a, 44, -232, .6)
    young.head.to(a, .5, r=-5)
    s.add(thought(690, 262, *[knight(x, 88, i, s=.29) for i, x in enumerate((-110, -20, 70))], t=a + .3, s=1))
    post.head.to(a + 1, .5, r=14)
    s.cam((0, 0, 50, 1.16), (s.D, 90, 40, 1.26))

    # the army marches
    s = f.shot(2, 0, 2)
    s.add(sky("gold"), sun(300, 170), drift(170, 1, 700, 12), far_hills(None, 430, .35, 15), meadow(650))
    a = s.at(1)
    marks = [s.add(flag(x, 720, 250, c, seed=i, depth=.9)) for i, (x, c) in enumerate(((190, "#c4382f"), (420, "#2f7a56"), (1150, "#7a559c"), (1360, "#2b4fa0")))]
    for m in marks[2:]:
        later(m, a - .3, .5)
    mine = [s.add(knight(-700 + i * 130, 760 + i % 2 * 22, i, s=.5)) for i in range(5)]
    lead = s.add(rides(-240, 850))
    smith = s.add(Horse(-480, 836, .74, 1, "#5c6a80", "#5a3620", "#2b3344", robe="#c98f28", trousers="#5a3620", hat="helmet", beard="#241914"))
    for h, x in [*zip(mine, (100, 220, 340, 460, 580)), (lead, 640), (smith, 330)]:
        h.step(0, a - .5, x=x, period=.95)
    lead.front.hold(.6, 60, -240, .5).shake(1.2, a - .6, 10, .6)
    foes = [s.add(knight(1720 + i * 130, 760 + i % 2 * 22, i + 2, s=.5, flip=-1)) for i in range(5)]
    for i, h in enumerate(mine + foes):
        lance = spear(200)
        h.front.hand.add(lance)
        h.front.hold(0, 90, -110, .1)
        aim(h.front, lance, 0, 6, .1)
        aim(h.front, lance, a + .2 + i % 3 * .1, 80)
    for i, h in enumerate(mine):
        h.gallop(a, 1.6, x=[380, 490, 560, 650, 720][i])
    for i, h in enumerate(foes):
        h.gallop(a, 1.6, x=[850, 930, 1020, 1120, 1230][i])
        h.hold.swing("r", 4, .8, i * .2, a + 1.6, s.D)
        mine[i].hold.swing("r", 4, .8, i * .3, a + 1.6, s.D)
    lead.front.hand.add(later(blade(150, 1.1), a - .2))
    lead.gallop(a, 1.3, x=700)
    t = a + 1.2
    while t < s.D - .6:
        lead.front.hold(t, 40, -260, .3, OUT).hold(t + .4, 130, -190, .2, IN)
        t += .9
    s.add(dustcloud(800, 830, 900, "#e8cfae66", 40, o=0).to(a + .8, .6, o=1))
    s.cam((0, -120, 50, 1.16), (a, 0, 40, 1.12), (s.D, 20, 50, 1.26))

    # the ambush
    s = f.shot(2, 2)
    s.add(sky("night"), twinkle(30), moonlight(1260, 170), far_hills(more.NIGHT, 440, .35, 25), meadow(640, "#5f8a80", "#3f6a64"))
    s.add(*[extra(more.tent(0, 0, 1, c, d), x, y, z) for x, y, z, c, d in ((880, 740, .76, "#2f7a56", "#f0c25a"), (1130, 730, .7, "#c4382f", "#e6bf73"), (1370, 750, .8, "#2b4fa0", "#f0c25a"))])
    a, b = s.at(1), s.at(2)
    bush = Node(rocks([(-170, 20), (-60, -50), (60, -40), (170, 20)], 130, 90, more.NIGHT, 3), size=1)
    wait = [s.add(soldier(x, 770, i + 2, s=.96, flip=-1)) for i, x in enumerate((1010, 1240))]
    young = s.add(rides(1180, 850, flip=-1, s=.84, o=0))
    hidden = s.add(hero(1130, 806, flip=-1, front=(40, -120)))
    s.add(Node(bush.art, 1130, 800, s=1.05, size=1))
    for i, p in enumerate((hidden, *wait)):
        p.hold.swing("y", 10, 2.4, i * .3, .4, a)
    foe = s.add(tur(-240, 846))
    band = [s.add(knight(x, 800, i + 1, s=.54)) for i, x in enumerate((-430, -560))]
    foe.step(.4, a - .2, x=560, period=1.1)
    for i, h in enumerate(band):
        h.step(.4, a - .2, x=300 - i * 130, period=1.1)
    foe.front.hand.add(blade(150, 1))
    foe.front.hold(1, 60, -230, .5)
    foe.head.to(a, .3, r=-10)
    foe.front.hold(a + .3, 70, -150, .4)
    s.add(Node(None, 1120, 640, glow=[520, "#f9c04c66"], o=0).to(a, .3, o=1).to(b, 1, o=0))
    hidden.hide(a + .1, .3)
    young.show(a + .1, .3)
    lance = spear(230)
    young.front.hand.add(lance)
    young.front.hold(0, 90, -110, .1)
    aim(young.front, lance, 0, 6, .1)
    for i, p in enumerate(wait):
        pike = later(spear(210), a)
        p.front.hand.add(pike)
        p.front.hold(a, 60, -130, .3)
        aim(p.front, pike, a, 10)
    young.head.talk((a + .4, b - .2))
    foe.rear(a + .5, -22, .35, .3)
    foe.to(b, .3, sx=-1)
    for h in band:
        h.to(b - .3, .3, sx=-1)
        h.gallop(b, 2.4, x=-500)
    foe.gallop(b + .3, 1.7, x=330)
    young.gallop(b, 1.8, x=640)
    aim(young.front, lance, b + .4, 84, .4)
    young.front.hold(b + .9, 50, -100, .4)
    aim(young.front, lance, b + .9, 84, .4)
    young.front.hold(b + 1.6, 126, -118, .15, IN)
    aim(young.front, lance, b + 1.6, 86, .15)
    s.add(flash(b + 1.75, .7))
    foe.rider.to(b + 1.8, .8, IN, r=-70, x=-70, y=90)
    foe.rider.to(b + 2.4, .3, o=0)
    foe.gallop(b + 2, 2, x=-400)
    s.add(Node(crown(0, 0, 1.2), 420, 560, o=0, size=1.6).to(b + 1.9, .1, o=1).to(b + 1.9, .8, IN, y=796, x=470, r=80))
    s.cam((0, 60, 50, 1.14), (a, 40, 50, 1.2), (b, 0, 50, 1.2), (s.D, -110, 60, 1.32))

    # the ring at the gate
    s = f.shot(3, 0, 3)
    s.add(sky("night"), twinkle(30), moonlight(260, 170), *waves(560))
    s.add(Node(rocks([(850, 770), (1000, 750), (1300, 750), (1470, 775)], 70, 60, more.NIGHT, 3), size=.9))
    s.add(Node(more.castle(900, 740, 520, 360, more.BL, more.TE, top="#5d5580"), size=1))
    s.add(*(Node(P(cr([(L - 100 + i * 60, 14 * (i % 2)) for i in range(40)]), "none", "#9dbcd2", 3), 0, y, size=.8).swing("x", 24, 4.4, k * .4) for k, y in enumerate((752, 776))))
    s.add(Node(P("M1106 738H1214L1300 850H1020Z", "#4f7a70", INK, 1.6), size=.8), meadow(800, "#5f8a80", "#3f6a64", 50, depth=1))
    a, b = s.at(1), s.at(2)
    man = s.add(qaren(-120, 832))
    man.walk(a - 1.2, 2.4, x=900)
    far = s.add(salm(-300, 800, s=.56))
    far.gallop(0, a - .6, x=430)
    far.to(a - .6, .4, o=0)
    s.add(thought(620, 262, Node(more.castle(-80, 84, 160, 130, more.BL, more.TE), size=1), t=.3, s=.85).to(a - .8, .6, o=0))
    guard = s.add(soldier(1090, 826, 3, s=1.04, flip=-1))
    ring = Node(P("M0 -13a13 13 0 1 0 .1 0Z", "none", INK, 8) + P("M0 -13a13 13 0 1 0 .1 0Z", "none", GOLD, 5) + P("M-8 -14L0 -26L8 -14L0 -7Z", "#c4382f", INK, 1.2), 4, 6, size=2, kids=[Node(None, glow=[60, "#ffe9a0cc"])])
    man.front.hand.add(ring)
    man.front.hold(a + 1.3, 76, -150, .5)
    man.talk((a + 1.4, a + 3.4))
    guard.front.hold(a + 1.8, 20, -140, .5)
    guard.nod(a + 2.8, 14)
    guard.front.hold(a + 3.2, -50, -150, .4)
    guard.walk(a + 3.5, .8, x=1290, pace=.35)
    dark = Node(P(archp(1116, 740, 88, 130), "#0d0b1a", GOLD, 5), o=0, size=1)
    s.nodes.insert(-3, dark.show(a + 3.4, .5))
    man.walk(a + 4, 1.2, x=1160, y=760, s=.9, pace=.4)
    man.hide(a + 5, .3)
    crew = [s.add(soldier(-100 - i * 100, 826 + i % 2 * 10, i, s=1)) for i in range(3)]
    for i, m in enumerate(crew):
        m.walk(a + 3.4 + i * .1, 2.4, x=1100 - i * 70, y=790, pace=.36)
        m.hide(a + 5.7 + i * .15, .3)
    s.add(Node(None, 1160, 420, glow=[430, "#f9a03c88"], o=0).to(b - 1.4, .8, o=1))
    mark = s.add(flag(1160, 384, 170, "#2f7a56", o=0).show(b - 1, .5))
    lost = s.add(salm(-260, 846, s=.76))
    lost.gallop(b - .6, 1.3, x=420, ease=OUT)
    lost.head.to(b + .8, .5, r=-10)
    lost.front.hold(b + .8, 70, -76, .5)
    lost.to(b + 1.8, .3, sx=-1)
    s.cam((0, -100, 30, 1.12), (a, -40, 40, 1.14), (a + 1.4, 160, 60, 1.34), (b - 1.2, 120, 30, 1.16), (s.D, 0, 30, 1.1))

    # the tree you planted
    s = f.shot(3, 3, 6)
    s.add(sky("red"), drift(170, 1, 300, 12, c="#f0c9b0", c2="#8a2433"), *waves(500, "#b06a70", "#5a3a5f", "#f0c9b0"), meadow(690, *ROSE, step=92))
    a, b = s.at(1), s.at(2)
    lost = s.add(salm(700, 850))
    lost.gallop(0, 1.4, x=1080)
    lead = s.add(rides(-260, 850))
    lead.gallop(0, 1.5, x=520, ease=OUT)
    lost.to(1.5, .3, sx=-1)
    lead.front.hand.add(blade(150, 1.15))
    lead.front.hold(.4, 80, -210, .5).hold(1.8, 110, -190, .5)
    lead.head.talk((1.2, b - .3))
    crown_ = Node(crown(0, 0, 1.6), -70, 66, size=1.8)
    tree = Node(P(rib([(60, 90), (66, 30), (60, -10)], [13, 9, 7]), "#7a4a2a", INK, 1.6) + "".join(C(x, y, 34, c, INK, 1.4) for x, y, c in ((30, -20, "#6f9a5a"), (92, -16, "#7fb04a"), (60, -52, "#8fb05a"))) + "".join(C(x, y, 9, "#c4382f", INK, 1.2) for x, y in ((24, -10), (52, -44), (74, -8), (100, -26), (48, -6), (80, -58))), size=1.3)
    s.add(thought(800, 320, crown_, later(tree, a, .6), t=1.9, s=.95).to(b - .2, .5, o=0))
    lost.front.hold(2, 80, -84, .5)
    lost.head.to(a, .8, r=13)
    lead.gallop(b - .1, .5, x=760)
    lead.front.hold(b - .1, 40, -260, .3).hold(b + .35, 134, -180, .15, IN)
    s.add(flash(b + .48, .9, "#fff3c4", .7))
    s.wash("#1a1030", (0, 0), (b + .5, 0), (min(s.D, b + 1.3), .62), (s.D, .62))
    lost.rider.to(b + .55, .7, IN, r=-60, x=-70, y=80).to(b + .9, .3, o=0)
    s.add(Node(crown(0, 0, 1.3), 1060, 540, o=0, size=1.6).to(b + .6, .05, o=1).to(b + .6, .8, IN, y=796, x=960, r=-70))
    s.cam((0, -40, 50, 1.14), (a, 0, 50, 1.2), (s.D, 80, 70, 1.36))

    # home in peace
    s = f.shot(3, 6)
    s.add(sky("dawn"), sun(1250, 190), drift(170, 1, 300, 10), far_hills(None, 430, .35, 55), meadow(650))
    s.add(trees(("blossom", 130, 760, 380), ("cypress", 1470, 750, 330)))
    lead = s.add(rides(430, 850, s=.84))
    lead.front.hold(.3, 80, -200, .6).shake(.9, s.D, 12, .9)
    lead.head.talk((.2, 2))
    s.add(Node(P("M0 0l60 -12M20 14l64 -4M4 26l70 6", "none", "#8793a3", 6) + P("M-20 20q30 -34 60 0", "#8a2433", INK, 2), 660, 822, size=1.2))
    for i in range(4):
        p = s.add(soldier(730 + i * 130, 812 + i % 2 * 18, i + 1, s=1, front=(24, -112)))
        p.lean(.2 + i * .15, 13, .4).lean(1 + i * .15, 0, .4)
        p.front.hold(1 + i * .15, 50, -210, .4).hold(2 + i * .15, 30, -108, .4)
        p.walk(1.7 + i * .15, 5, x=1500 + i * 130)
    s.add(petals(800, 200, 1500, 30))
    s.cam((0, -40, 50, 1.16), (s.D, 60, 50, 1.2))

    # the crown, and three sons
    s = f.shot(4, 0, 1)
    s.add(*hall(560, a="#2f7a56", b="#c98f28"))
    s.add(rug(), seat(800, 742, "#2f7a56", s=1.2))
    young = s.add(hero(800, 698, s=1.16, seated=True, front=(56, -80), back=(-54, -70)))
    old = s.add(Person(560, 826, "#2f7a56", "#c98f28", "cap", "#f7f3ea", s=1.14, hatc="#fbf6ea", motif="#f0d078"))
    old.front.hold(.1, 96, -210, .4).hold(1.8, 34, -108, .7)
    s.add(Node(None, 800, 470, glow=[230, "#ffe9a0bb"], o=0).to(.5, .5, o=1).to(1.8, .8, o=.4))
    for i, x in enumerate((250, 380, 1200, 1340)):
        m = s.add((qaren if i == 2 else noble)(x, 816, **({} if i == 2 else {"n": i}), flip=1 if x < 800 else -1))
        m.lean(1 + i * .1, 14, .5).lean(2 + i * .1, 0, .5)
    s.cam((0, 0, 40, 1.14), (s.D, 0, 50, 1.3))

    s = f.shot(4, 1)
    s.add(*hall(560, a="#1f4f5a", b="#7a559c", bg="#d9d3ee", night=True))
    s.add(rug(800, 660, 900, 190, "#1f3f4a", "#d9b27a"))
    old = s.add(Person(800, 836, "#2f7a56", "#c98f28", "cap", "#f7f3ea", s=1.2, seated=True, hatc="#fbf6ea", motif="#f0d078", front=(18, -140), back=(-30, -56)))
    old.head.at["r"] = 12
    old.hold.swing("r", 1.6, 2.6)
    m = s.D * .55
    for i, (x, beard) in enumerate(((540, "#4a3626"), (800, "#1b1118"), (1060, None))):
        s.add(thought(x, 262 - (i == 1) * 10, portrait("diadem", beard, s=1.05), t=.4 + i * .7, s=.7).to(m + 1.2, 2, o=.35))
    lights = [s.add(candle(x, 800, 1)) for x in (540, 1060)]
    for i, c in enumerate(lights):
        for kid in c.kids:
            kid.to(m + 1 + i * .8, .6, o=0)
    old.head.to(m, 1.5, r=20)
    old.head.shut(m + .4)
    old.front.hold(m + .5, 34, -60, 1.6)
    s.wash("#0b1433", (0, 0), (m, .05), (s.D, .55))
    s.cam((0, 0, 40, 1.14), (s.D, 0, 70, 1.36))
    return f
