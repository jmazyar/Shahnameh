"""The war with the King of Mazandaran, who turned into a rock."""
from bahram_dragon import axe, hidden
from cast import *
from manuchehr import later
from mazandaran import DARK, GREEN, demon, hold_spear, kings_tent, lord, tents, turned
from puladvand import down, kettle
from sets import *
from siavash_turan import city
from stage import Film
import pages

SILK = "#fbf6ea"


def farhad(x, y, **k):
    return Person(x, y, "#2b4fa0", "#d9762b", "helmet", "#5a3620", **{"s": 1.12, "motif": "#f0d078", "front": (36, -110), "back": (-30, -104), **k})


def olad(x, y, **k):
    return Person(x, y, "#7a559c", "#f0c25a", "cap", None, **{"s": 1.06, "hatc": "#c4382f", **k})


def foe(x, y, n=0, big=False, **k):
    """A rider of Mazandaran."""
    robe, trousers, col, cl = (("#4a3a5a", "#2f5a4a", "#3b3540", "#7c1f2c"), ("#3f5a5a", "#5a2a52", "#6a5a4a", "#2f5a4a"), ("#5a2f2a", "#33304a", "#8a8078", "#3b2a4a"))[n % 3]
    return Horse(x, y, col=col, cloth=cl, robe=robe, trousers=trousers, **{"hat": "turban", "beard": "#1b1420", "motif": "#d9a93a", "skin": "#d9ab84", "s": .9 if big else .74, "front": (98, -150), "mane": mix(col, "#000000", .5), **k})


def letter(s=.5):
    return Node(more.scroll(0, 0), 4, 0, s=s, size=1.2)


def tree():
    """A great tree with its roots; its foot is at 0, 0."""
    r = random.Random(9)
    o = "".join(P(rib([(0, -14), (a * .5, 14 + b * .3), (a, b)], [15, 9, 1], 12), "#5a3a2a", INK, 1.4) for a, b in ((-84, 34), (-50, 62), (-12, 76), (30, 70), (66, 50), (92, 22)))
    o += P(rib([(0, 10), (8, -110), (-4, -230), (4, -330)], [27, 21, 19, 12], 24), "#7a4f36", INK, 1.8) + "".join(P(rib([(2, -200 - i * 26), (q * 60, -270 - i * 30), (q * 110, -300 - i * 40)], [12, 9, 3], 14), "#7a4f36", INK, 1.4) for i, q in enumerate((1, -1, 1, -1)))
    balls = [(-100, -300, 74), (96, -290, 72), (-60, -390, 80), (66, -400, 82), (0, -460, 78), (0, -330, 80), (-128, -370, 54), (132, -372, 56)]
    o += union([f"M{x - R_} {y}a{R_} {R_} 0 1 0 {2 * R_} 0a{R_} {R_} 0 1 0 {-2 * R_} 0Z" for x, y, R_ in balls], "#5f8f4e", 2)
    for x, y, z in balls:
        for i in range(26):
            a, d = r.uniform(0, 6.28), z * r.uniform(.1, .92)
            o += P(f"M{x + math.cos(a) * d:.0f} {y + math.sin(a) * d:.0f}q-9 -6 -5 -17q13 4 5 17Z", r.choice(("#7fae5a", "#4f7d42", "#93bd66", "#3f6a3a")), "none", 0)
    return Node(o, size=1.1)


def boulder(s=1, **k):
    """The king as a rock, as in the painting."""
    return Node(pages.mw_rock(0, 0, 1), s=s, size=1.1, **k)


def bird(t, x, y, d=1):
    return Node(P("M-22 -6Q-10 -16 0 0Q10 -16 22 -6Q10 -8 0 6Q-10 -8 -22 -6Z", "#2b2630", "none", 0), x, y, size=1.4).to(t, 4, LINEAR, x=x + 700 * d, y=y - 200).swing("sy", .5, .4)


def film():
    f = Film("mazandaran-war", "#7c1f2c")
    # places that are seen again
    green, dark, blue = far_hills(GREEN, 420, .35, 3), far_hills(DARK, 435, .35, 35), far_hills([ROCK[4], ROCK[2]], 430, .35, 33)
    rose = far_hills([ROCK[0], ROCK[1], ROCK[3]], 430, .33, 15)
    field_, dim, grim = meadow(650, "#d5dfa4", "#a3bd78"), meadow(650, "#a9b08c", "#737f68"), meadow(660, "#dccf9c", "#b3a874")
    camp = tents(700)
    home = kings_tent(400, 780, 1.6)
    court = [*hall(560, a="#3b2a4a", b="#2f7a56", bg="#cdbfa8", arch=(420, 300, 400), windows=(1440,)), rug(800, 700, 1060, 190, "#2f4a3a", "#3b2a4a")]
    chair = seat(1080, 742, "#3b2a4a", s=1.2)
    boss_ = lambda **k: lord(1080, 697, seated=True, flip=-1, **{"s": 1.18, "front": (56, -76), "back": (-54, -70), **k})

    # he can see again
    s = f.shot(0, 0, 1)
    s.add(sky("dawn"), sun(1130, 200, 1.2), drift(170, 1, 200, 12), rose)
    s.add(Node(P(cr([(-260, 760), (-240, 300), (-60, 210), (140, 260), (260, 470), (300, 760)], True), lg("#8d86a8", "#5d5580"), INK, 2) + P(cr([(-60, 740), (-50, 500), (40, 410), (140, 500), (160, 740)], True), "#17122a", INK, 2) + "".join(P(cr([(X, Y), (X + 36, Y - 16), (X + 70, Y + 4)]), "none", "#3a3358", 2) for X, Y in ((-190, 420), (-150, 560), (10, 320), (170, 420), (200, 580))), depth=.9, size=.9))
    s.add(field_)
    kavus = s.add(king(160, 770, s=1))
    kavus.walk(0, 2.2, x=620, y=830, s=1.16, pace=.55)
    kavus.head.to(2.3, .5, r=-9)
    kavus.front.hold(1.8, 60, -224, .6).hold(3.6, 84, -140, .7)
    kavus.back.hold(2.4, -60, -200, .7)
    hero = s.add(rostam(930, 836, s=1.18, flip=-1))
    hero.front.hold(2.6, 70, -170, .6)
    for i, x in enumerate((1160, 1290, 1420)):
        m = s.add(soldier(x, 806 + (i % 2) * 24, i, s=1, flip=-1))
        m.front.hold(1.4 + i * .2, 56, -226, .5).shake(2, s.D, 11, .5)
    s.cam((0, -220, 40, 1.3), (s.D, 20, 50, 1.14))

    # but the other king sits among his demons
    s = f.shot(0, 1, 2)
    s.add(*court, chair)
    boss = s.add(boss_())
    boss.front.hold(.6, 20, -140, .7).hold(2.6, 90, -110, .6)
    boss.head.to(.8, .6, r=8).to(2.6, .5, r=-6)
    for i, (x, fl) in enumerate(((180, 1), (440, 1), (690, 1), (1390, -1))):
        d = s.add(demon(x, 800 + (i % 2) * 30, i, .7, fl))
        d.pose(1 + i * .2, (-160, 20), (40, -50), .5)
        d.stamp(1.4, s.D, .9 + i * .07)
    s.cam((0, 140, 60, 1.4), (s.D, 0, 30, 1.1))

    # a letter on white silk
    s = f.shot(0, 2)
    s.add(sky("day"), drift(170, 1, 900, 9), blue, field_, Node(None, kids=[home]), flag(1330, 760, 300, "#2f7a56", -1), rug(800, 760, 900, 130))
    a = 2.8
    kavus = s.add(king(640, 822, s=1.18))
    kavus.talk((.5, a - .2), (a, s.D - .4))
    kavus.front.hold(.4, 92, -160, .5).hold(a, 96, -190, .5).shake(a + .6, s.D - 1, 9, .5)
    kavus.head.to(a, .5, r=-6)
    clerk = s.add(Person(960, 846, "#fbf0dc", "#1f6f78", "turban", "#8d8478", seated=True, s=1.1, flip=-1, front=(44, -76), back=(66, -56), hatc="#c98f28"))
    sheet = Node(P(cr([(-44, -30), (40, -34), (46, 24), (-40, 30)], True), SILK, INK, 1.4), 60, -58, size=1.6)
    for i in range(4):
        sheet.add(Node(P(f"M-30 {-20 + i * 12}q8 -5 16 0t16 0t16 0t14 0", "none", "#3b2016", 2), size=1.6, o=0).to(1.2 + i * 1.2, .8, o=1))
    clerk.hold.kids.insert(2, sheet)
    clerk.front.hand.add(extra(P("M-2 12L10 -34", "none", INK, 5) + P("M-2 12L10 -34", "none", "#c98f28", 3), 0, 0, 1, r=170))
    clerk.front.shake(.6, s.D - .6, 9, .35)
    clerk.head.to(.3, .4, r=13)
    man = s.add(farhad(1250, 832, flip=-1))
    man.nod(a + 1, 12, .4)
    s.cam((0, 0, 60, 1.24), (a, 60, 90, 1.4), (s.D, 20, 80, 1.3))

    # the hand of Farhad
    s = f.shot(1, 0, 2)
    s.add(sky("storm"), drift(140, 1.2, 300, 14, c="#8d93ad", c2="#3b4568"), dark, Node(more.castle(960, 690, 660, 400, "#3b2a4a", "#2f7a56", win=((1030, 530, 90, 130, ""), (1450, 530, 90, 130, ""))), depth=.92, size=.95), dim)
    a = s.at(1)
    for i, x in enumerate((1180, 1420)):
        d = s.add(demon(x, 800 + i * 30, i + 1, .72, -1))
        d.pose(0, (-150, 20), (30, -30))
        d.stamp(0, s.D, 1.1)
    man = s.add(farhad(-60, 836, s=1.18))
    note = letter()
    man.back.hand.add(note)
    man.walk(0, a - .7, x=560, pace=.5)
    brute = s.add(Person(1010, 836, "#5a2f2a", "#33304a", "turban", "#1b1420", s=1.28, flip=-1, skin="#d9ab84", hatc="#7c1f2c", motif="#d9a93a"))
    brute.walk(.6, a - 1.2, x=790, pace=.5)
    man.front.hold(a - .6, 98, -132, .5)
    brute.front.hold(a - .6, 90, -122, .5)
    brute.front.shake(a + .3, s.D - 1, 6, .22)
    man.front.shake(a + .3, s.D - 1, 6, .22)
    brute.hold.swing("x", 2.4, .18, 0, a + .3, s.D - 1)
    brute.lean(a, 7, .5)
    brute.head.to(a + .4, .5, r=9)
    man.head.to(a + 1, .6, r=-6)
    brute.head.to(s.D - 1.1, .5, r=-8)
    s.cam((0, -60, 50, 1.16), (a, -60, 70, 1.4), (s.D, -110, 110, 1.8))

    # twelve hundred elephants
    s = f.shot(1, 2)
    s.add(sky("gold"), drift(170, 1, 300, 12), rose, grim)
    a = s.at(1)
    herd = [s.add(elephant(1690 + i * 330, 700 + (i % 3) * 14, .66, -1, ("#c4382f", "#2b4fa0", "#7a559c")[i % 3], depth=.9)) for i in range(5)]
    for i, e in enumerate(herd):
        e.walk(0, s.D + .3, x=560 + i * 330, pace=1.1)
    s.add(dustcloud(900, 720, 1500, n=40))
    boss = s.add(lord(980, 846, s=1.3, flip=-1))
    man = s.add(farhad(420, 850, s=1.2))
    man.back.hand.add(letter())
    boss.talk((.2, a - .3), (a, s.D - .5))
    boss.front.hold(.3, 50, -200, .5).hold(1.6, -70, -170, .7).hold(a, 98, -170, .4).shake(a + .4, s.D - .8, 12, .4)
    boss.back.hold(.5, -80, -180, .6).hold(a, -40, -110, .6)
    boss.head.to(a, .4, r=6)
    man.head.to(1.4, .6, r=-5).to(a + .3, .5, r=3)
    s.cam((0, 0, 10, 1.08), (a, 0, 60, 1.2), (s.D, 100, 80, 1.4))

    # "Let me take the next letter"
    s = f.shot(2, 0, 1)
    s.add(sky("day"), sun(1240, 180), blue, field_, Node(None, kids=[home]), flag(1300, 760, 300, "#c4382f", -1))
    kavus = s.add(king(560, 826, s=1.16))
    hero = s.add(rostam(900, 836, s=1.22, flip=-1))
    page = letter(.6)
    kavus.front.hand.add(page.to(2.2, .05, o=0))
    kavus.front.hold(.2, 78, -130, .5)
    hero.front.hold(1.3, 98, -128, .7).hold(2.6, 40, -200, .6)
    hero.front.hand.add(hidden(letter(.6)).to(2.2, .05, o=1))
    hero.talk((.2, 2.2))
    s.cam((0, -60, 70, 1.3), (s.D, -30, 90, 1.5))

    # the tree
    s = f.shot(2, 1, 2)
    s.add(sky("dusk"), drift(170, 1, 500, 10), green, field_)
    for i in range(4):
        s.add(foe(1650 + i * 190, 740 + (i % 2) * 24, i, s=.5)).step(0, s.D, x=1080 + i * 150, period=1)
    horse = s.add(rakhsh(200, 850, s=.84))
    big = s.add(tree())
    big.at.update(x=690, y=800)
    hole = Node(P(cr([(-90, 6), (-40, -14), (40, -12), (96, 4), (40, 22), (-46, 20)], True), "#5a3a2a", INK, 1.4), 690, 814, o=0, size=1.4)
    s.nodes.insert(-1, hole)
    hero = s.add(rostam(570, 846, s=1.2, front=(60, -130)))
    pull = s.D * .5
    hero.front.hold(.4, 86, -170, .5).hold(pull + .2, 84, -196, .8)
    hero.back.hold(.5, 84, -110, .5).hold(pull + .2, 84, -140, .8)
    hero.lean(.8, 9, .5).lean(pull, -12, .7)
    hero.hold.swing("x", 2.4, .18, 0, .9, pull)
    big.swing("r", 2.6, .4, 0, .8, pull)
    big.to(pull, .9, OUT, y=690, r=-7).to(pull + 1.1, .8, y=700, r=6)
    hole.to(pull, .2, o=1)
    s.add(later(dustcloud(690, 812, 200, "#8a6a4a88", 26), pull, .1))
    for i in range(4):
        s.add(bird(pull + i * .15, 640 + i * 40, 380 - i * 20, 1 if i % 2 else -1).to(0, .01, o=0).to(pull + i * .15, .05, o=1))
    s.cam((0, -140, 60, 1.24), (s.D, -40, 20, 1.08))

    # like a light spear
    s = f.shot(2, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 10), green, field_)
    a = s.D * .52
    ride = s.add(rakhsh(170, 850, True, s=.94))
    ride.front.hold(0, 40, -196, .01)
    ride.back.hold(0, 20, -190, .01)
    big = tree()
    big.at.update(x=330, y=440, r=84, s=.86)
    foes = [s.add(foe(1030 + i * 180, 780 + (i % 2) * 40, i, s=.72, flip=-1)) for i in range(3)]
    s.add(big)
    ride.step(0, a - .5, x=330, period=.9)
    big.to(0, a - .5, LINEAR, x=490).swing("r", 2, .9, 0, 0, a - .4)
    ride.front.hold(a - .4, -40, -200, .3).hold(a, 118, -150, .22, IN)
    big.to(a - .4, .3, x=430, r=78).to(a, .7, LINEAR, x=1010, y=660, r=104).to(a + .7, .3, IN, y=800, r=93)
    big.to(a + 1, .2, OUT, y=780).to(a + 1.2, .2, IN, y=800)
    for i, h in enumerate(foes):
        h.rear(a + .1, -26, .35, .1)
        h.front.hold(a + .1, 60, -220, .3)
        h.hold.to(a + .95, .4, r=8 * (-1) ** i)
    s.add(later(dustcloud(1250, 830, 700, n=50), a + .8, .1))
    s.add(Node(None, 1240, 640, o=0, dust=dict(n=34, box=[-300, -160, 300, 60], vx=10, vy=60, sway=34, life=2.4, size=[4, 8], colors=["#7fae5a", "#4f7d42"], shape="petal")).to(a + .8, .1, o=1))
    s.cam((0, -120, 40, 1.16), (a, 0, 30, 1.1), (s.D, 170, 80, 1.3))

    # a handshake
    s = f.shot(3)
    s.add(sky("dusk"), drift(180, 1, 900, 10, -1), green, field_)
    a = s.at(1)
    for i, x in enumerate((1290, 1480)):
        s.add(foe(x, 770 + i * 30, i + 1, s=.66, flip=-1))
    two = s.add(foe(1500, 820, 0, s=.86, flip=-1))
    one = s.add(rakhsh(-200, 852, True, s=.9))
    one.step(0, 1.6, x=640)
    two.step(0, 1.6, x=845)
    one.front.hold(1.5, 116, -160, .5)
    two.front.hold(1.5, 116, -143, .5)
    two.rider.swing("x", 2.4, .18, 0, 2.2, a)
    two.head.to(2.2, .4, r=9)
    one.head.talk((a, a + 1.6))
    one.head.to(a, .4, r=-9)
    one.rider.swing("y", 3, .3, 0, a, a + 1.4)
    c = a + 1.8
    two.head.to(c - .2, .4, r=-20)
    two.rider.swing("x", 3, .14, 0, c - .4, c + .6)
    two.back.hold(c, 20, -230, .3)
    down(s, one, two, Person(1130, 846, "#4a3a5a", "#2f5a4a", "turban", "#1b1420", s=1.04, flip=-1, seated=True, motif="#d9a93a", skin="#d9ab84", front=(50, -40), back=(-46, -30)), c + .8, 1130, 846, away=2200)
    one.front.hold(c + .9, 70, -130, .5)
    s.cam((0, 0, 50, 1.16), (a, -30, 90, 1.5), (c + .5, -20, 80, 1.4), (s.D, 80, 60, 1.2))

    # "I am only his servant"
    s = f.shot(4, 0, 3)
    s.add(*court, chair)
    a, b, c = 1, s.at(1), s.at(2)
    boss = s.add(boss_())
    for i, x in enumerate((170, 1400)):
        d = s.add(demon(x, 800, i + 2, .72, 1 if i == 0 else -1))
        d.pose(0, (-150, 20), (30, -30))
        d.head.to(1, .6, r=10)
    hero = s.add(rostam(330, 836, s=1.24))
    page = letter(.6)
    hero.front.hand.add(page.to(2.5, .05, o=0))
    hero.walk(0, 1.5, x=780, pace=.5)
    hero.front.hold(1.3, 94, -150, .6).hold(3, 36, -120, .5)
    boss.front.hold(1.6, 104, -110, .7).hold(2.8, 50, -110, .5)
    boss.front.hand.add(hidden(letter(.6)).to(2.5, .05, o=1))
    boss.talk((a, b - .3))
    boss.back.hold(a, -70, -160, .5)
    boss.lean(a, 8, .5)
    hero.talk((b, c - .2), (c, s.D - .3))
    hero.front.hold(b, 10, -146, .5).hold(c, 70, -190, .5)
    hero.lean(b, 10, .4).lean(c - .2, 0, .4)
    hero.head.to(c, .4, r=-6)
    s.cam((0, 40, 40, 1.14), (a, 90, 60, 1.36), (b, 60, 70, 1.36), (s.D, 0, 100, 1.64))

    # he will not bow
    s = f.shot(4, 3)
    s.add(*court, chair)
    boss = s.add(boss_())
    boss.talk((.4, s.D - .5))
    boss.lean(.2, -5, .5)
    boss.head.to(.2, .3, r=-8).to(.8, .3, r=7).to(1.3, .3, r=-7).to(1.8, .3, r=5)
    boss.front.hold(.3, 104, -170, .4).shake(.8, s.D - .4, 14, .4)
    boss.back.hold(.4, -80, -170, .5)
    for i, (x, fl) in enumerate(((560, 1), (780, 1), (1390, -1))):
        d = s.add(demon(x, 800 + (i % 2) * 30, i, .7, fl))
        d.pose(.4 + i * .2, (-160, 20), (40, -50), .5)
        d.stamp(.6, s.D, .7 + i * .07)
    s.cam((0, 150, 60, 1.4), (s.D, 170, 80, 1.6))

    # like a bird on a spit
    s = f.shot(5, 0, 2)
    s.add(sky("red"), drift(170, 1, 900, 14, -1, c="#f6d9b0", c2="#a8452f"), dark, grim)
    big = s.add(Horse(1240, 806, .82, -1, "#2b2630", "#2f5a4a", "#0f0c14", robe="#8a3a2a", trousers="#3b2a4a", hat="helmet", beard="#c4582f", skin="#b98a6a"))
    one = s.add(rakhsh(-120, 850, True, s=.94))
    a = 2.6
    one.gallop(0, a, x=640, ease=OUT)
    big.step(0, a - .2, x=1080)
    lance = extra(P("M0 90V-300", "none", INK, 9) + P("M0 90V-300", "none", "#a8743f", 5) + P("M-9 -300L0 -342L9 -300Z", "#dfe7ee", INK, 1.3), 0, 0)
    one.front.hand.add(lance)
    one.front.hold(0, 96, -100, .01)
    lance.at["r"] = turned(one.front, 84)
    one.front.hold(a + .1, 90, -190, .8)
    lance.to(a + .1, .8, r=turned(one.front, 55))
    big.rider.to(a, .1, o=0)
    flying = Person(0, 60, "#8a3a2a", None, "helmet", "#c4582f", s=.98, flip=-1, seated=True, skin="#b98a6a", front=(60, -180), back=(-60, -170))
    up = s.add(Node(None, 1080, 600, o=0, kids=[flying]).to(a, .05, o=1).to(a + .1, .8, OUT, x=990, y=285).to(a + .9, 3, x=985, y=290))
    up.swing("r", 6, .6, 0, a + .8, s.D)
    flying.front.shake(a + .8, s.D, 26, .4)
    flying.back.shake(a + .8, s.D, 26, .44)
    big.gallop(a + .3, 2, x=1900)
    s.cam((0, 0, 40, 1.12), (s.D, 10, -40, 1.1))

    # a week of war
    s = f.shot(5, 2, 3)
    s.add(sky("red"), dark, grim)
    s.add(dustcloud(800, 720, 1600, n=60))
    for i in range(3):
        k = s.add(knight(300 - i * 230, 770 + (i % 2) * 40, i, s=.68))
        hold_spear(k.front, 40)
        k.gallop(0, s.D + .3, x=760 - i * 230)
        e = s.add(foe(1330 + i * 230, 790 + (i % 2) * 40, i, s=.68, flip=-1))
        hold_spear(e.front, 40)
        e.gallop(0, s.D + .3, x=930 + i * 230)
    big = s.add(elephant(1560, 730, .7, -1, "#7c1f2c", depth=.92))
    big.walk(0, s.D + .3, x=1250)
    for i in range(6):
        s.add(arrow(.3 + i * .5, 200 + i * 60, 420, 1240 - i * 90, 700, .9, False, 16))
    s.cam((0, 0, 40, 1.1), (s.D, 0, 70, 1.3))

    # the king prays
    s = f.shot(5, 3)
    s.add(sky("night"), twinkle(), moonlight(1180, 190), blue, Node(None, kids=[home]), dim)
    s.nodes.insert(-1, s.nodes.pop())
    s.add(candle(300, 800, 1.1), rug(800, 790, 560, 100))
    kavus = s.add(Person(800, 850, "#8a2433", "#c98f28", "none", "#8d8478", seated=True, s=1.3, motif="#fff0c0", front=(40, -76), back=(-40, -70)))
    top = Node(crown(3, -196, 1.12), size=1.6)
    kavus.hold.add(top)
    kavus.front.hold(.3, 44, -200, .7).hold(1.3, 74, -70, .8)
    top.to(1.3, .8, x=94, y=140)
    kavus.front.hold(2.6, 52, -196, .8)
    kavus.back.hold(2.6, -10, -196, .8)
    kavus.head.to(1.4, .6, r=13).to(2.7, .7, r=-10)
    kavus.talk((3.2, s.D - .5))
    for i in range(3):
        kavus.head.add(Node(P("M0 -6Q-5 2 0 6Q5 2 0 -6Z", "#9cc7e6", "#4b7da3", .8), 8, -22, o=0, size=1.6).to(1.8 + i * .8, .1, o=1).to(1.9 + i * .8, .7, IN, y=16).to(2.6 + i * .8, .05, o=0))
    s.cam((0, 0, 60, 1.3), (s.D, 0, 110, 1.7))

    # gone
    s = f.shot(6, 0, 2)
    s.add(sky("gold"), drift(170, 1, 300, 12), rose, grim)
    a = s.at(1)
    t = 3.4
    boss = s.add(lord(985, 830, hat="helmet", s=1.24, flip=-1, front=(60, -210)))
    one = s.add(rakhsh(60, 850, True, s=.94))
    lance = extra(P("M0 90V-260", "none", INK, 9) + P("M0 90V-260", "none", "#a8743f", 5) + P("M-9 -260L0 -302L9 -260Z", "#dfe7ee", INK, 1.3), 0, 0)
    one.front.hand.add(lance)
    one.front.hold(0, 90, -110, .01)
    lance.at["r"] = turned(one.front, 90)
    one.step(0, t, x=565, period=.7)
    boss.hide(t + .05, .12)
    rock = s.add(boulder(1.25, o=0))
    rock.at.update(x=1080, y=850)
    rock.to(t + .1, .15, o=1)
    rock.keys["sy"] = [(0, .3, SOFT), (t + .1, .3, LINEAR), (t + .7, 1, BACK)]
    s.add(flash(t, .7, "#efe6ff"))
    s.add(later(Node(None, 1080, 780, dust=dict(n=40, box=[-170, -190, 170, 70], vy=-40, sway=30, life=1.6, size=[10, 34], colors=["#b7a8d077", "#e4dcf088"])), t, .1).to(t + 1.6, .8, o=0))
    one.rear(t + .4, -20, .4, .4)
    one.front.hold(t + 1.6, 60, -150, .5)
    lance.to(t + 1.6, .5, r=turned(one.front, 12))
    one.head.to(t + 1.4, .5, r=9).to(a + 1.6, .5, r=-6)
    for i, x in enumerate((1400, 1520)):
        m = s.add(soldier(x, 820 + i * 20, i, s=1.02, flip=-1))
        m.front.hold(t + .9 + i * .2, 30, -210, .5)
        m.back.hold(t + .9 + i * .2, 10, -206, .5)
    s.cam((0, -100, 40, 1.1), (t + .6, 60, 70, 1.3), (s.D, 170, 80, 1.56))

    # nobody moves it
    s = f.shot(6, 2, 3)
    s.add(sky("gold"), rose, grim)
    rock = s.add(boulder(1.3))
    rock.at.update(x=820, y=850)
    rock.swing("r", .8, .3, 0, .5, s.D)
    ropes = Node(P("M930 700Q1060 690 1170 712M930 720Q1080 726 1330 716", "none", INK, 8) + P("M930 700Q1060 690 1170 712M930 720Q1080 726 1330 716", "none", "#c9a35c", 5), size=1.2)
    s.add(ropes)
    for i, x in enumerate((1230, 1400)):
        m = s.add(soldier(x, 846, i, s=1.12, flip=-1, front=(66, -112), back=(60, -116)))
        m.lean(.2, -17, .4)
        m.hold.swing("x", 7, .7, i * .2, .4, s.D)
        m.head.to(.3, .4, r=-8)
    for i, x in enumerate((420, 540)):
        m = s.add(soldier(x, 850, i + 2, s=1.12, front=(84, -140), back=(78, -110)))
        m.lean(.2, 17, .4)
        m.hold.swing("x", 6, .6, i * .3, .4, s.D)
    s.cam((0, 30, 60, 1.22), (s.D, 20, 90, 1.4))

    # he carries it alone
    s = f.shot(6, 3)
    s.add(sky("dusk"), drift(170, 1, 500, 10), blue, camp, field_)
    s.nodes[-1], s.nodes[-2] = s.nodes[-2], s.nodes[-1]
    crowd = [s.add(soldier(x, 780 + (i % 2) * 16, i, s=.96, flip=-1 if x > 700 else 1)) for i, x in enumerate((880, 1050, 1230, 1400))]
    for i, m in enumerate(crowd):
        m.front.hold(.4 + i * .2, 56, -226, .5).shake(1, s.D, 10, .4)
        m.head.to(.6 + i * .2, .4, r=-10)
    hero = s.add(rostam(170, 850, s=1.24, front=(72, -262), back=(-72, -262)))
    rock = boulder(.96)
    rock.at.update(x=0, y=-252)
    hero.hold.kids.insert(0, rock)
    hero.walk(0, s.D + .3, x=660, pace=.8)
    s.cam((0, -230, 10, 1.14), (s.D, -40, 0, 1.12))

    # "Come out!"
    s = f.shot(7, 0, 1)
    s.add(sky("day"), sun(1300, 170), drift(170, 1, 600, 10), blue, Node(None, kids=[home]), field_)
    s.nodes[-1], s.nodes[-2] = s.nodes[-2], s.nodes[-1]
    a = 1.8
    kavus = s.add(king(420, 816, s=1.1))
    kavus.back.hold(.9, -50, -170, .3)
    kavus.head.to(1, .3, r=-7)
    hero = s.add(rostam(1200, 846, s=1.22, flip=-1, front=(72, -262), back=(-72, -262)))
    rock = s.add(boulder(1.12))
    rock.at.update(x=1180, y=530)
    rock.to(.5, .6, IN, x=830, y=850).to(1.1, .12, OUT, y=836).to(1.22, .12, IN, y=850)
    s.add(later(dustcloud(830, 850, 460, n=34), 1.08, .08).to(2.6, .8, o=0))
    hero.front.hold(.5, 104, -150, .4)
    hero.back.hold(.5, 70, -150, .4).hold(1.6, -34, -106, .5)
    chop = hidden(axe())
    hero.front.hand.add(chop.to(a - .5, .15, o=1))
    hero.front.hold(a - .5, 40, -230, .5).hold(a + 1.6, 66, -250, .5).shake(a + 2.2, s.D - .4, 10, .4)
    hero.talk((a, s.D - .5))
    hero.lean(a + 1.4, 8, .5)
    for i, x in enumerate((1420, 1530)):
        m = s.add(soldier(x, 806 + i * 24, i, s=1, flip=-1))
        m.lean(1.1, -8, .2).lean(1.8, 0, .6)
    s.cam((0, 60, 30, 1.1), (1.1, 60, 40, 1.14), (a, 60, 60, 1.24), (s.D, 100, 80, 1.42))

    # a little cloud
    s = f.shot(7, 1, 3)
    s.add(sky("day"), drift(170, 1, 800, 10), blue, Node(None, kids=[home]), field_)
    s.nodes[-1], s.nodes[-2] = s.nodes[-2], s.nodes[-1]
    a = s.at(1)
    rock = s.add(boulder(1.12))
    rock.at.update(x=830, y=850)
    rock.to(.5, 1, o=0, s=.7)
    puff = s.add(Node(cloud(0, 0, 1.5, 1, "#efe6f3", "#8a7ab0"), 850, 700, s=.4, o=0, size=1.3).to(.4, .9, o=1, s=1.1).to(2, 1.3, y=430, s=.7, o=0))
    puff.swing("x", 12, 1.4)
    boss = s.add(lord(840, 846, hat="helmet", s=1.2, o=0))
    boss.show(1.9, .7)
    boss.head.to(2.8, .5, r=11)
    hero = s.add(rostam(1200, 846, s=1.22, flip=-1, front=(40, -230)))
    chop = axe()
    hero.front.hand.add(chop.to(a - .7, .25, o=0))
    hero.front.hold(a - .8, 70, -130, .5)
    hero.walk(a - .5, .7, x=1060, pace=.35)
    hero.front.hold(a + .2, 98, -118, .5)
    boss.front.hold(a + .2, 88, -118, .5)
    hero.talk((a + .6, s.D - .3))
    hero.head.to(a + .6, .4, r=-9)
    hero.hold.swing("y", 3, .3, 0, a + .6, s.D)
    s.cam((0, 40, 60, 1.24), (a, 60, 70, 1.3), (s.D, 130, 110, 1.7))

    # "my piece of mountain"
    s = f.shot(7, 3)
    s.add(sky("day"), sun(1300, 170), drift(170, 1, 300, 10), blue, Node(None, kids=[home]), field_)
    s.nodes[-1], s.nodes[-2] = s.nodes[-2], s.nodes[-1]
    a, b = s.at(1), s.at(2)
    kavus = s.add(king(450, 832, s=1.18))
    boss = s.add(lord(800, 846, hat="helmet", s=1.16, flip=-1, front=(20, -100), back=(4, -98)))
    boss.head.to(.2, .4, r=12)
    hero = s.add(rostam(1060, 846, s=1.22, flip=-1))
    hero.front.hold(.2, 98, -150, .5).hold(a, 40, -220, .5)
    hero.talk((.2, a - .2), (a, b - .2))
    hero.back.hold(a, -60, -130, .5)
    kavus.head.to(.8, .4, r=-8).to(a + .8, .3, r=5).to(a + 1.3, .3, r=-7).to(b, .5, r=3)
    kavus.front.hold(b, 100, -160, .5)
    for i, x in enumerate((1330, 1460)):
        m = s.add(soldier(x, 826 + i * 20, i, s=1.06, flip=-1))
        m.hold.swing("y", 3, .3, i * .1, a + .6, b)
        m.head.to(a + .6, .3, r=-9).to(b, .4, r=0)
        m.walk(b + .3, 1, x=960 + i * 150, y=840 + i * 14, pace=.4)
    boss.head.to(b + .3, .6, r=16)
    boss.turn(b + 1.5, 1)
    boss.walk(b + 1.8, s.D - b - 1.6, x=1500, pace=.7)
    for i, m in enumerate(s.nodes[-2:]):
        m.turn(b + 1.7, 1)
        m.walk(b + 1.9, s.D - b - 1.7, x=1580 + i * 150, pace=.7)
    s.cam((0, -40, 60, 1.24), (a, 20, 80, 1.4), (b, 0, 60, 1.2), (s.D, 60, 50, 1.16))

    # Olad's crown
    s = f.shot(8, 0, 1)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 700, 10), green, field_)
    s.add(trees(("cypress", 120, 740, 330), ("blossom", 1450, 750, 380), ("cypress", 1300, 740, 300)))
    kavus = s.add(king(560, 830, s=1.18))
    man = s.add(olad(900, 836, s=1.14, flip=-1))
    hero = s.add(rostam(1190, 846, s=1.2, flip=-1))
    hero.talk((.2, 3))
    hero.front.hold(.3, 90, -140, .5)
    ring = extra(crown(0, 0, 1.15), 0, 6, 1, r=180)
    kavus.front.hand.add(ring.to(5, .05, o=0))
    kavus.front.hold(2.6, 84, -200, .7)
    kavus.walk(3.2, 1.2, x=735, pace=.5)
    man.lean(3, 13, .7).lean(5.6, 0, .7)
    man.head.add(Node(crown(1, -46, 1.05), o=0, size=1.5).to(4.98, .05, o=1))
    kavus.front.hold(5.2, 60, -130, .6)
    man.front.hold(6, 14, -146, .5)
    for i, x in enumerate((250, 370)):
        m = s.add(soldier(x, 806 + i * 24, i, s=1))
        m.front.hold(5.4 + i * .2, 56, -226, .5).shake(6, s.D, 10, .4)
    s.add(petals(800, 180, 1500, 34, o=0).to(5, .8, o=1))
    s.cam((0, 60, 50, 1.16), (3, 20, 70, 1.3), (s.D, 10, 80, 1.42))

    # the earth is green like a garden
    s = f.shot(8, 1)
    s.add(sky("day"), sun(1200, 180, 1.2), drift(150, 1, 200, 12), drift(250, .7, 800, 9), green)
    s.add(Node(None, depth=.85, kids=[city(260, 660, .72)]), meadow(640, "#c3e6a0", "#7fba6c", 46))
    s.add(trees(("blossom", 640, 740, 330), ("cypress", 800, 720, 300), ("cypress", 1330, 740, 360), ("blossom", 1500, 760, 360), depth=.9))
    s.add(water(730, 70))
    kavus = s.add(king(560, 850, s=1.14))
    kavus.walk(0, 3.4, x=790, pace=.8)
    kavus.front.hold(3.4, 90, -170, .9)
    kavus.head.to(3.6, .6, r=-6)
    kids = [s.add(Person(1500 + i * 120, 836 - i * 14, r, None, h, None, female=w, s=.72, flip=-1, motif=None, hatc=hc)) for i, (r, h, w, hc) in enumerate((("#d9762b", "cap", False, "#2f7a56"), ("#a8396b", "veil", True, "#f7f3ea")))]
    for i, p in enumerate(kids):
        p.walk(.6, 3.6, x=1010 + i * 120, pace=.4)
        p.front.hold(4.4 + i * .2, 50, -220, .5).shake(5, s.D, 12, .5)
    s.add(petals(800, 180, 1600, 44))
    s.cam((0, 60, 70, 1.36), (s.D, 0, 20, 1.06))
    return f
