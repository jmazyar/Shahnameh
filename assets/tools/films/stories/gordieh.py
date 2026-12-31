"""Gordieh, who asked for a city with a kitten."""
from cast import *
from sets import *
from stage import Film
from rostam_born import bed, quilt
from shirin import carry, khosrow, shirin


def gordieh(x, y, look="own", **k):
    """In rose and green, in mourning, as a queen, or in the armour of her brother."""
    robe, coat, hat, veil = {"own": ("#a8396b", "#2f7a56", "none", None), "mourning": ("#2b2f4a", None, "veil", "#1d2136"), "queen": ("#a8396b", "#2f7a56", "diadem", None), "armour": ("#a8396b", "#c4382f", "helmet", None)}[look]
    return Person(x, y, robe, coat, hat, None, True, **{"s": 1.12, "motif": "#f0d078" if look != "mourning" else "#6f86b8", "step": 14, "hatc": veil, "front": (30, -110), "back": (-26, -106), **k})


def rides(x, y, armour=True, **k):
    """On her white horse, in her brother's armour or in her own colours, with her hair flying under the helmet."""
    h = Horse(x, y, **{"s": .8, "col": "#2b2630", "cloth": "#c4382f", "mane": "#0f0c14", "robe": "#c4382f" if armour else "#a8396b", "trousers": "#a8396b" if armour else "#2f7a56", "hat": "helmet", "motif": "#f0c25a", **k})
    hair = P(rib([(0, 0), (-40, 4), (-84, -14), (-140, 12)], [12, 17, 13, 0], 24), "#17101a", INK, 1.3)
    h.head.add(Node(hair, -12, -22, behind=True, wave=[10, 1, 1, 0, 0, 1], size=1))
    return h


def bahram(x, y, **k):
    return Person(x, y, "#a8396b", "#c4382f", "helmet", "#1b1420", **{"motif": "#f0c25a", "s": 1.24, **k})


def khaqan(x, y, **k):
    return Person(x, y, "#c98f28", "#1b3a3a", "cap", "#4a3626", **{"hatc": "#d9762b", "motif": "#f0d078", "s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def gostaham(x, y, **k):
    return Person(x, y, "#5a3620", "#d9762b", "turban", "#6b6156", **{"hatc": "#2f7a56", "motif": "#f0c25a", "s": 1.14, **k})


def governor(x, y, **k):
    """The worst governor, all in the colours of mud."""
    return Person(x, y, "#5a5a2a", "#3b2f22", "cap", "#8a4a24", **{"hatc": "#6b6a3a", "skin": "#c9b87a", "motif": "#8a7a3a", "s": 1.06, **k})


def cat(c="#c9a27a", jewels=False):
    """A sitting cat; with jewels it has earrings, a collar and painted claws."""
    o = P(rib([(-30, -8), (-56, -14), (-62, -44), (-50, -64)], [7, 7, 6, 5]), c, INK, 1.4)
    o += P(cr([(-34, 0), (-36, -34), (-14, -58), (12, -56), (26, -30), (28, 0)], True), c, INK, 1.6) + P("M10 0V-26M24 0V-22", "none", INK, 1.2)
    o += P("M-14 -70L-14 -100L2 -88H18L34 -100L34 -68Q30 -48 10 -48Q-10 -48 -14 -70Z", c, INK, 1.6)
    o += "".join(P(f"M{x - 5} -71Q{x} -78 {x + 5} -71Q{x} -66 {x - 5} -71Z", "#c9dd6a", INK, 1) + P(f"M{x} -75v7", "none", "#111", 2) for x in (1, 20))
    o += P("M8 -62h6l-3 4Z", "#e58aa0", INK, .8) + P("M11 -58q-4 5 -8 2M11 -58q4 5 8 2M-2 -60l-16 -3M-2 -57l-15 3M24 -60l16 -3M24 -57l15 3", "none", INK, 1)
    o += "".join(P(f"M{x} -38l8 -6", "none", "#7a5a3a", 2) for x in (-30, -26, -20))
    if jewels:
        o += P("M-6 -50Q10 -42 26 -50", "none", "#c4382f", 6) + C(10, -44, 5, GOLD, INK, 1) + "".join(C(x, -88, 5.5, "none", GOLD, 2.6) + C(x, -81, 3.4, "#c4382f", INK, .8) for x in (-15, 35)) + "".join(C(x, -1, 3.2, "#c4382f", INK, .7) for x in (4, 10, 16, 22, 28))
    return o


def running_cat(c):
    return union([rib([(X, -26), (X + d, -14), (X + 1.6 * d, 0)], [9, 6, 5]) for X, d in ((-34, -9), (-26, 6), (22, -6), (30, 11))] + [cr([(-44, -28), (-34, -42), (10, -42), (36, -38), (34, -24), (-30, -20)], True)], c, 1.4) + P(rib([(-40, -34), (-64, -52), (-58, -78)], [6, 6, 4]), c, INK, 1.2) + P("M28 -40L28 -62L37 -54H46L55 -62L54 -40Q48 -28 38 -30Q28 -32 28 -40Z", c, INK, 1.4) + C(38, -44, 2, "#111") + C(48, -44, 2, "#111")


def mouse():
    return P(rib([(-20, -6), (-38, -4), (-52, -12)], [3, 2, 1]), "#c98f8a", INK, .8) + P(cr([(-22, 0), (-18, -16), (0, -20), (18, -12), (28, -4), (16, 0)], True), "#8d8794", INK, 1.2) + C(10, -17, 6, "#a9a3b0", INK, 1) + C(18, -9, 1.7, "#111") + C(28, -4, 2, "#e58aa0")


def scurry(x, y, x1, t, dur, s=1.3):
    return Node(mouse(), x, y, s=s, sx=1 if x1 > x else -1, size=1.8).to(t, dur, LINEAR, x=x1).swing("y", -5, .22)


def town(gutters=True):
    """The houses of Rey, and their rain gutters as pieces of their own."""
    o, pipes = "", []
    for x, w, h in ((-160, 230, 250), (130, 250, 290), (450, 210, 240), (960, 230, 270), (1250, 250, 300), (1560, 240, 250)):
        o += more.house(x, 690, w, h)
        art = P(f"M-8 0H{w + 16}V12H-8Z", "#8fa3b5", INK, 1.5) + P(f"M{w + 2} 8V{h - 24}L{w + 18} {h - 10}", "none", INK, 13) + P(f"M{w + 2} 8V{h - 24}L{w + 18} {h - 10}", "none", "#8fa3b5", 9)
        pipes.append(Node(art, x, 690 - h - 2, size=1))
    return Node(o, size=.95), pipes


def rain(t0, t1):
    r = random.Random(4)
    o = "".join(P(f"M{x:.0f} {y + d:.0f}l-9 46", "none", "#dbe8f6", 3.2, .9) for x, y in ((r.uniform(-100, 1800), r.uniform(0, 900)) for _ in range(120)) for d in (0, 900))
    a = Node(o, 0, -1000, size=.8, o=0).to(t0, .5, o=1)
    t = 0
    while t < t1:
        a.to(t, .62, LINEAR, y=-100).to(t + .62, .01, y=-1000)
        t += .64
    return a


def ring(x, y):
    """A target: a ring on a post."""
    return Node(P("M0 0V-250", "none", INK, 11) + P("M0 0V-250", "none", "#a8743f", 7), x, y, size=1, kids=[Node(C(0, 0, 26, "none", INK, 10) + C(0, 0, 26, "none", "#f0c25a", 6), 0, -276, size=1.3)])


def film():
    f = Film("gordieh", "#14504f")
    court, chamber = hall(560, a="#1f6f78", b="#c4382f"), hall(560, a="#d9762b", b="#2f7a56", night=True)
    hills, green = far_hills(None, 430, .35, 14), meadow(650)
    dusk_hills, dry = far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 19), meadow(660, *SAND, step=96)
    night_hills, night_green = far_hills(more.NIGHT, 440, .35, 28), meadow(640, "#7fa58c", "#4f7d6c")

    # do not reach for the crown
    s = f.shot(0, 0, 2)
    s.add(sky("gold"), sun(280, 180), drift(170, 1, 1000, 10, -1), dusk_hills, dry)
    s.add(Node(more.tent(1330, 760, 1.2, "#c4382f", "#1f6f78"), size=1), flag(180, 800, 330, "#7a559c"))
    a = s.at(1)
    man = s.add(bahram(980, 830, flip=-1))
    girl = s.add(gordieh(330, 828))
    girl.walk(.2, 1.8, x=700)
    girl.talk((2.4, a - .3), (a + .8, s.D - .3))
    girl.front.hold(2.2, 80, -140, .6)
    s.add(thought(840, 262, Node(crown(0, 0, 3.2), 0, 60, size=1.6), t=a - .8, s=.9))
    man.front.hold(a - .4, 76, -236, .7)
    man.head.to(a - .4, .6, r=-9)
    girl.front.hold(a + .8, 100, -156, .5).shake(a + 1.4, s.D - .8, 13, .6)
    girl.lean(a + .8, 6, .5)
    man.front.hold(a + 3.6, 40, -120, .7)
    man.head.to(a + 3.6, .5, r=6)
    s.cam((0, 0, 40, 1.14), (s.D, 30, 50, 1.36))

    # the Khaqan asks
    s = f.shot(0, 2, 4)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[2]], 440, .35, 5), meadow(650, "#c9c68c", "#94955f"))
    s.add(Node(more.tent(1120, 740, 1.7, "#d9762b", "#1b3a3a", False), size=.95), rug(1060, 720, 700, 120, "#1b3a3a", "#d9762b"), seat(1130, 770, "#1b3a3a", s=1.08))
    a = s.at(1)
    ruler = s.add(khaqan(1130, 729, flip=-1, seated=True))
    for i, x in enumerate((860, 1360)):
        t = s.add(Person(x, 800, ("#8a5a3c", "#5d5580")[i], None, "cap", "#241914", s=1.02, flip=-1, hatc="#c98f28", front=(44, -118)))
        lance = t.front.hand.add(spear(220)).kids[0]
        carry(t, lance, 0, 44, -118, .01)
    s.add(Node(P("M-150 0L-130 -44H130L150 0Z", "#7a3b22", INK, 2) + cloth("M-140 -40L-110 -76H110L140 -40Z", "#7a559c"), 330, 800, size=1.1, kids=[Node(helmet(0, 0, 1.2), 0, -78, size=1.4)]))
    girl = s.add(gordieh(560, 830, "mourning"))
    girl.head.at["r"] = 9
    ruler.talk((1.6, a - .4))
    ruler.front.hold(1.6, 104, -112, .6).hold(3.4, 44, -110, .6).hold(5, 100, -110, .6)
    s.add(thought(850, 280, extra(flower(0, 20, 34, "#c4382f", "#f9d35c", 6) + P("M0 56q6 24 0 50", "none", "#2f6239", 5), 0, 0, 1.2), t=3, s=.75).to(a, .7, o=0))
    girl.talk((a, a + 2.6))
    girl.head.to(a - .3, .5, r=0)
    girl.front.hold(a, 24, -124, .5)
    girl.lean(a + 1.4, 15, .6).lean(a + 2.7, 0, .6)
    ruler.nod(a + 2.4, 9, .4)
    s.cam((0, -120, 50, 1.2), (3, 60, 40, 1.14), (s.D, 0, 50, 1.26))

    # by night to Iran
    s = f.shot(0, 4)
    s.add(sky("night"), twinkle(), moonlight(1180, 170), night_hills, night_green)
    men = []
    for i in range(6):
        k = s.add(knight(-420 - i * 150, 766 + (i % 3) * 20, i, s=.5))
        carry(k, k.front.hand.add(spear(200)).kids[0], 0, 80, -150, .01, 12)
        men.append(k)
    first = s.add(rides(-60, 846))
    lance = first.front.hand.add(spear(230)).kids[0]
    carry(first, lance, 0, 96, -140, .01, 10)
    for k in [*men, first]:
        k.gallop(0, s.D, x=k.at["x"] + 1500, period=.56)
    s.add(dustcloud(-100, 846, 500, "#a9bccf44").to(0, s.D, LINEAR, x=1360))
    s.wash("#0b1433", (0, .12), (s.D, .12))
    s.cam((0, -140, 50, 1.2), (s.D, 90, 50, 1.2))

    # I am here
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), sun(300, 200), dusk_hills, dry)
    a = s.at(1)
    for row in range(2):
        for i in range(6):
            k = s.add(knight(-280 - i * 125 + row * 60, 742 + row * 46, i + row, s=.42 + row * .05, hat="turban"))
            k.gallop(0, a + .3, x=k.at["x"] + 760)
    chief = s.add(Horse(-160, 850, .74, 1, "#8a5a3c", "#c98f28", robe="#1b3a3a", trousers="#d9762b", hat="turban", beard="#241914"))
    chief.gallop(0, a + .3, x=480)
    s.add(dustcloud(200, 840, 900, n=40))
    girl = s.add(rides(1560, 846, flip=-1))
    lance = girl.front.hand.add(spear(230)).kids[0]
    carry(girl, lance, 0, 96, -140, .01, 10)
    girl.step(0, a, x=1120)
    girl.head.talk((a, a + 1.8))
    carry(girl, lance, a, 70, -250, .5, 6)
    girl.rear(a + 1.7, -16, .4, .3)
    s.cam((0, -60, 40, 1.14), (a, 60, 40, 1.14), (s.D, 170, 40, 1.4))

    # she fights
    s = f.shot(1, 2)
    s.add(sky("dawn"), sun(300, 200), dusk_hills, dry)
    back = [s.add(knight(120 + i * 130, 752 + (i % 2) * 30, i, s=.44, hat="turban")) for i in range(5)]
    s.add(dustcloud(760, 846, 700, n=46))
    chief = s.add(Horse(200, 850, .76, 1, "#8a5a3c", "#c98f28", robe="#1b3a3a", trousers="#d9762b", hat="turban", beard="#241914"))
    his = chief.front.hand.add(spear(220)).kids[0]
    carry(chief, his, 0, 90, -150, .01, 40)
    girl = s.add(rides(1500, 846, flip=-1))
    lance = girl.front.hand.add(spear(240)).kids[0]
    carry(girl, lance, 0, 90, -140, .01, 30)
    chief.gallop(0, 1.6, x=600)
    girl.gallop(0, 1.6, x=1060)
    carry(chief, his, .6, 110, -150, .6, 84)
    carry(girl, lance, .6, 120, -150, .7, 84)
    s.add(flash(1.6, .7))
    chief.rear(1.6, -26, .3, .5)
    his.to(1.65, .3, o=0)
    chief.rider.to(1.75, .7, IN, x=-190, y=105, r=-88)
    chief.rider.to(3, .4, o=0)
    girl.rear(2.6, -26, .5, .5)
    carry(girl, lance, 2.2, 60, -250, .5, 0)
    chief.gallop(3.3, 2.6, x=-500)
    chief.to(3.1, .2, sx=-1)
    for i, k in enumerate(back):
        k.to(2.5 + i * .1, .3, sx=-1)
        k.gallop(2.9 + i * .1, 2.6, x=k.at["x"] - 1000)
    s.cam((0, 40, 40, 1.14), (1.7, 30, 50, 1.34), (s.D, 60, 40, 1.2))

    # Gostaham
    s = f.shot(2, 0, 1)
    s.add(*court)
    s.add(rug(), curtain(-20, 1, 640), curtain(1620, -1, 640))
    man = s.add(gostaham(690, 828))
    girl = s.add(gordieh(920, 826, flip=-1))
    man.front.hold(.2, 104, -112, .5)
    girl.front.hold(.2, 104, -112, .5)
    for i, x in enumerate((340, 470, 1140, 1270)):
        p = s.add((noble, lady)[i % 2](x, 800 + (i % 2) * 20, (1, 3, 5, 4)[i], flip=1 if x < 800 else -1))
        p.front.hold(.4 + i * .2, 94, -160, .5).shake(1, s.D, 10, .5)
    s.add(petals(800, 200, 1200, 36))
    s.cam((0, 0, 50, 1.2), (s.D, 0, 60, 1.36))

    # the secret letter
    s = f.shot(2, 1, 2)
    s.add(*chamber)
    s.add(rug(800, 660, 900, 190, "#1f3f3a", "#d9762b"), candle(1010, 690, 1.1))
    m = s.D * .42
    man = s.add(gostaham(380, 816, flip=-1))
    man.front.hand.add(blade(165, 1.05).to(m * .8, .2, o=0))
    man.front.hold(.2, 46, -236, .5).shake(.9, m * .7, 14, .5)
    man.talk((.3, m * .75))
    man.walk(m * .8, 1.6, x=-160, pace=.4)
    girl = s.add(gordieh(820, 828, flip=-1))
    girl.turn(m, 1)
    letter = extra(more.scroll(0, 0), 0, 16, .8, o=0)
    girl.front.hand.add(letter.to(m + .4, .3, o=1))
    carry(girl, letter, m + .3, 74, -132, .6)
    girl.head.to(m + .8, .5, r=6)
    s.add(thought(760, 278, khosrow(-50, 170, s=.88), Node(crown(0, 0, 2.2), 84, 20, size=1.6), t=m + .9, s=.75))
    girl.back.hold(s.D - 2.2, 14, -128, .7)
    s.cam((0, -140, 50, 1.2), (m, 0, 40, 1.2), (s.D, 40, 40, 1.32))

    # a dark deed
    s = f.shot(2, 2, 4)
    s.add(*chamber)
    s.add(rug(800, 660, 900, 190, "#1f3f3a", "#d9762b"), bed(1000, 800, 500))
    a = s.at(1)
    man = gostaham(0, 0, s=1.0, flip=-1, front=(20, -112), back=(-20, -106))
    man.head.shut(0)
    s.add(lying(man, 880, 728, 88).swing("sy", .014, 3))
    s.add(quilt(930, 764, 300, 66, "#2b4fa0"))
    light = s.add(candle(700, 730, .9))
    girl = s.add(gordieh(-60, 832, front=(16, -136)))
    crew = [s.add(Person(-190 - i * 120, 836 - i * 12, c, None, "cap", "#241914", s=1.04, hatc="#2a2233", front=(24, -124))) for i, c in enumerate(("#3a3a4a", "#4a3a2a"))]
    girl.walk(.2, 3.2, x=560, pace=.8)
    for i, p in enumerate(crew):
        p.walk(.5, 3.2, x=400 - i * 130, pace=.8)
    girl.front.hold(3.3, 96, -126, .6)
    light.to(a - .9, .5, o=0)
    s.wash("#0b0f2a", (0, .3), (a - 1, .4), (a - .3, .84), (s.D, .96))
    s.cam((0, 40, 50, 1.16), (a, 20, 60, 1.34), (s.D, 20, 60, 1.38))

    # she shows the court
    s = f.shot(2, 4, 5)
    s.add(sky("day"), sun(1290, 170), drift(170, 1, 500, 12), hills, green)
    s.add(Node(more.castle(980, 690, 440, 330, more.TE, more.OR, win=((1030, 600, 80, 130, ""), (1290, 600, 80, 130, ""))), depth=.9, size=.95))
    man = s.add(khosrow(1170, 756, s=.94, flip=-1))
    s.add(*[noble(x, 760, n, s=.88, flip=-1) for x, n in ((1060, 1), (1290, 2), (1390, 5))])
    man.front.hold(2.6, 60, -210, .5).shake(3.1, s.D, 10, .4)
    posts = [s.add(ring(x, 800)) for x in (400, 640, 880)]
    girl = s.add(rides(-240, 850, False))
    lance = girl.front.hand.add(spear(250)).kids[0]
    carry(girl, lance, 0, 100, -150, .01, 70)
    go = s.D - .4
    girl.gallop(.2, go, x=1420)
    for p, x in zip(posts, (400, 640, 880)):
        t = .2 + go * (x - 290 + 240) / 1660
        p.kids[0].to(t, .7, OUT, x=130, y=-520, r=260).to(t + .4, .4, o=0)
    s.add(dustcloud(-260, 850, 200).to(.2, go, LINEAR, x=1400))
    s.cam((0, -120, 40, 1.16), (s.D, 80, 40, 1.16))

    # weapons for an enemy?
    s = f.shot(2, 5)
    s.add(*court)
    s.add(rug(), seat(960, 742, "#1f6f78", s=1.18))
    a, b = s.at(1), s.at(2)
    man = s.add(khosrow(960, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    girl = s.add(gordieh(560, 828, "queen"))
    girl.front.hand.add(spear(230))
    girl.front.hold(.01, 66, -130, .01)
    friend = s.add(shirin(1130, 826, "rose", flip=-1))
    friend.lean(.1, 9, .4).lean(a, 0, .5)
    friend.talk((.1, a - .2))
    friend.front.hold(.1, 96, -156, .4).shake(.6, a - .3, 11, .5).hold(a, 40, -110, .5)
    man.head.to(.3, .4, r=-6).to(a, .4, r=0)
    man.hold.swing("y", -5, .3, 0, a, b + .4)
    man.talk((a, s.D - .3))
    man.front.hold(b, 104, -120, .6)
    girl.lean(b + .8, 13, .6).lean(b + 2.2, 0, .6)
    for i, (x, n) in enumerate(((330, 1), (450, 2), (1230, 5), (1350, 1))):
        p = s.add(noble(x, 800 + (i % 2) * 20, n, flip=1 if x < 800 else -1))
        p.head.to(.4 + i * .2, .5, r=6)
    s.cam((0, 0, 50, 1.18), (s.D, -20, 60, 1.46))

    # the worst governor
    s = f.shot(3, 0, 2)
    s.add(*court)
    s.add(rug(), seat(1010, 742, "#1f6f78", s=1.18))
    a = s.at(1)
    man = s.add(khosrow(1010, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    man.talk((.4, a - .5), (a + 2, a + 4.4))
    man.front.hold(.4, 60, -210, .5).shake(1, a - .4, 14, .45).hold(a - .2, 50, -80, .5).hold(a + 2, 104, -112, .5).shake(a + 2.6, a + 4.4, 10, .5)
    rey = Node(more.house(-120, 90, 110, 110) + more.house(0, 90, 120, 130), size=1)
    s.add(thought(620, 292, rey, bahram(150, 96, s=.7, flip=-1), t=.7, s=.8))
    bad = s.add(governor(-120, 832))
    bad.walk(a, 2, x=620, pace=.5)
    bad.lean(a + 2.2, 24, .4).lean(a + 3.2, 0, .4)
    bad.front.hold(a + 2.2, 16, -120, .4).hold(a + 3.6, 70, -130, .5)
    bad.head.to(a + 3.4, .4, r=-6)
    for i, (x, n) in enumerate(((1290, 5), (1400, 2))):
        p = s.add(noble(x, 800 + (i % 2) * 20, n, flip=-1))
        p.lean(a + 1.2 + i * .2, -7, .5)
        p.front.hold(a + 1.4 + i * .2, 26, -134, .5)
    s.cam((0, 60, 50, 1.2), (a, 0, 40, 1.14), (s.D, -40, 50, 1.3))

    # gutters and cats
    s = f.shot(3, 2, 3)
    rows, pipes = town()
    s.add(sky("dusk"), drift(170, 1, 300, 10), hills, rows, *pipes, meadow(676, *SAND, step=130))
    bad = s.add(governor(700, 826))
    bad.talk((.1, s.D - .4))
    bad.front.hold(.1, 96, -160, .4).shake(.6, s.D * .5, 16, .45)
    bad.turn(s.D * .5, -1)
    bad.front.shake(s.D * .5 + .4, s.D, 16, .45)
    for i, p in enumerate(pipes):
        t = .9 + (3, 0, 4, 1, 2, 5)[i] * .45
        p.to(t, .3, r=(-1) ** i * 7).to(t + .3, .6, IN, y=720 + i * 6, r=(-1) ** i * 78, x=p.at["x"] + 60).to(t + 1.1, .4, o=0)
    for i, x in enumerate((220, 1060, 1350)):
        w = s.add(Person(x, 800 + i * 6, "#6b5a3a", None, "cap", (None, "#241914")[i % 2], s=.94, flip=1 if i % 2 else -1, hatc="#4a3a2a"))
        carry(w, w.front.hand.add(spear(190)).kids[0], .1 + i * .2, 92, -168, .4, 8)
        w.front.shake(.6 + i * .2, s.D, 9, .5)
    for i, c in enumerate(("#d9a05a", "#f3efe6", "#5a5560", "#c9a27a")):
        s.add(Node(running_cat(c), 480 + i * 150, 838 - (i % 2) * 14, sx=-1, s=1.15, size=1.6).to(1 + i * .5, 2.6, LINEAR, x=-260).swing("y", -8, .3, i * .2))
    s.cam((0, 100, 40, 1.14), (s.D, -40, 50, 1.24))

    # rain and mice
    s = f.shot(3, 3)
    s.add(sky("storm"), hills, rows, *[drift(150 + (i % 2) * 30, 1.5, 100 + i * 520, 14, (-1) ** i, c="#8a94a8", c2="#3b4568") for i in range(3)], meadow(676, "#c9b48c", "#a08a62", step=130))
    folk = [s.add(p) for p in (Person(620, 818, "#8a7a5a", None, "cap", "#f7f3ea", hatc="#5a4a40"), lady(760, 826, 3), Person(860, 836, "#2f7a86", None, "none", None, s=.7), Person(1000, 818, "#7a6a55", None, "turban", "#4a3626", hatc="#5a4a40"), lady(1140, 826, 1))]
    for i, p in enumerate(folk):
        p.head.at["r"] = 10
        p.walk(.4 + i * .2, s.D, x=p.at["x"] + 760, pace=.7)
        if i in (0, 3):
            p.back.hold(0, -20, -160, .01)
            p.hold.kids.insert(0, Node(P(cr([(-34, 10), (-40, -26), (-12, -48), (20, -40), (30, -6), (16, 16)], True), "#a8562a", INK, 1.6) + P("M-14 -46L-4 -60L10 -44", "none", INK, 3), -44, -150, size=1.3))
    for i in range(9):
        x = 60 + i * 170
        s.add(scurry(x, 800 + (i * 17) % 46, x + (-1) ** i * 420, .2 + i * .35, 2.4))
    s.add(rain(0, s.D))
    s.wash("#26304a", (0, .16), (s.D, .26))
    s.cam((0, -80, 40, 1.14), (s.D, 80, 50, 1.26))

    def garden(s):
        s.add(sky("day"), sun(1300, 170), drift(170, 1, 400, 12), hills, green, trees(("cypress", 150, 740, 340), ("blossom", 1180, 770, 470), ("blossom", 340, 750, 360)))
        s.add(rug(1090, 712, 720, 130), extra(scenes.fruit(0, 0), 930, 838, 1.1))
        s.add(petals(800, 260, 1400, 24))
        return s.add(shirin(1240, 806, "queen", flip=-1, seated=True, front=(56, -70)), khosrow(1060, 816, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))

    def pony(x, y):
        """The kitten on its golden saddle."""
        h = Horse(x, y, .5, 1, "#f1eee8", "#d9a93a", "#d9c8a0")
        h.hold.add(Node(P("M-50 0C-40 -26 -30 -20 0 -14C30 -20 40 -34 54 -6L46 14H-46Z", GOLD, INK, 2), 0, -56, size=.9))
        h.cat = Node(cat("#e6a85a", True), 0, -66, s=1.9, size=1.6)
        h.hold.add(h.cat)
        return h

    # the kitten
    s = f.shot(4, 0, 3)
    a, b = s.at(1), s.at(2)
    love, man = garden(s)
    girl = s.add(gordieh(330, 828, "queen", flip=1, front=(30, -110)))
    girl.head.to(.2, .5, r=8)
    s.add(thought(560, 262, Node(cat("#e6a85a"), 0, 70, s=1.3, size=1.6), t=.4, s=.7).to(a - .1, .5, o=0))
    girl.turn(a - .3, -1)
    girl.walk(a, 1.6, x=-240, pace=.45)
    girl.turn(a + 1.8, 1)
    girl.walk(a + 2.2, 3.2, x=700)
    small = s.add(pony(-400, 832))
    small.step(a + 2.2, 3.2, x=490)
    girl.back.hold(a + 2, -70, -110, .4)
    man.head.to(a + 3.6, .5, r=6)
    man.front.hold(a + 4.4, 96, -122, .6)
    love.front.hold(a + 4.8, 90, -118, .6)
    girl.front.hold(b + .4, 90, -130, .5)
    girl.back.hold(b + .6, -90, -130, .6)
    small.cat.swing("r", 4, 1.6)
    s.cam((0, -60, 40, 1.14), (a + 2, -60, 40, 1.14), (b + 1, -120, 40, 1.36), (b + 3, -250, 50, 1.9), (s.D, -250, 50, 1.94))

    # ask me for anything
    s = f.shot(4, 3, 6.4)
    a, b = s.at(1), s.at(3)
    love, man = garden(s)
    girl = s.add(gordieh(760, 828, "queen"))
    small = s.add(pony(500, 836))
    small.cat.swing("r", 4, 1.6)
    man.hold.swing("y", -7, .3, 0, 0, a).swing("r", 4, .6, 0, 0, a)
    man.head.to(0, .3, r=-10).to(a - .3, .4, r=0)
    man.head.talk((0, a - .2), (a, b - .3))
    man.front.hold(0, 30, -92, .3).hold(a, 104, -118, .4)
    man.back.hold(a, -90, -120, .5)
    love.hold.swing("y", -4, .34, .2, .4, a)
    love.talk((.4, a - .4))
    girl.front.hold(b, 84, -138, .5).shake(b + .6, s.D, 10, .6)
    girl.talk((b, s.D))
    s.add(thought(800, 250, Node(rey.art, size=1), t=b + .2, s=.85))
    s.cam((0, 110, 50, 1.4), (a, 60, 50, 1.3), (s.D, 0, 30, 1.16))

    # Rey is saved
    s = f.shot(4, 6.4)
    rows, pipes = town()
    s.add(sky("day"), sun(760, 170, 1.1), drift(170, 1, 200, 12), hills, rows, *pipes, green)
    bad = s.add(governor(500, 806, flip=-1))
    bad.head.at["r"] = 12
    bad.walk(0, 3.4, x=-260, pace=.45)
    folk = [s.add(p) for p in (Person(1500, 818, "#8a7a5a", None, "cap", "#f7f3ea", flip=-1, hatc="#5a4a40"), lady(1620, 826, 3, flip=-1), Person(1700, 836, "#2f7a86", None, "none", None, s=.7, flip=-1), lady(1810, 820, 1, flip=-1))]
    for i, p in enumerate(folk):
        p.walk(.2 + i * .1, 2.6, x=p.at["x"] - 580)
        p.front.hold(2.6 + i * .2, 94, -160, .4).shake(3.1 + i * .1, s.D, 12, .45)
    girl = s.add(rides(-420, 850, False, s=.74))
    girl.step(.4, 2.6, x=430)
    for i, c in enumerate(("#d9a05a", "#f3efe6", "#5a5560")):
        s.add(Node(cat(c), 690 + i * 90, 838 - (i % 2) * 10, s=1.15, size=1.6, o=0).to(1 + i * .4, .4, o=1).swing("r", 3, 1.4, i * .3))
    s.add(petals(800, 200, 1500, 30))
    s.cam((0, 0, 40, 1.1), (s.D, 0, 50, 1.28))
    return f
