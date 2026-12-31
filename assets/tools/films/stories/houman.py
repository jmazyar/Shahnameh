"""Houman and Bizhan."""
from cast import *
from sets import *
from stage import Film
from ashkabus import mace
from bahram_whip import fallen, lance, shield, tear
from khosrow_child import giv, giv_rides
from manuchehr import aim, later
from twelve import PURPLE, RED, champion, foot, gudarz, piran

OLIVE, BLACK, LIGHT, DARK = "#5b6b3a", "#2a2233", "#8793a3", "#5c6172"


def armour(p, c=LIGHT, **k):
    """A shirt of mail for a person or a rider; it is p.mail."""
    if isinstance(p, Horse):
        o = cloth(cr([(-46, -130), (0, -142), (44, -126), (48, -70), (40, -18), (-32, -18), (-46, -70)], True), c, "#dfe7ee", 9, 1.5, "mail") + P("M-36 -32C-10 -22 20 -22 42 -30L41 -18C20 -10 -10 -10 -34 -20Z", GOLD, INK, 1.2)
        group, place = p.rider, 2
    else:
        d = 48 if p.seated else 0
        o = cloth(cr([(-34, -168 + d), (-22, -185 + d), (0, -189 + d), (22, -185 + d), (34, -168 + d), (31, -110 + d), (37, -76 + d), (0, -68 + d), (-36, -76 + d), (-30, -110 + d)], True), c, "#dfe7ee", 9, 1.5, "mail") + P(cr([(-31, -106 + d), (0, -100 + d), (31, -106 + d), (31, -95 + d), (0, -89 + d), (-31, -95 + d)], True), GOLD, INK, 1.2)
        group, place = p.hold, 2
    p.mail = Node(o, size=1.3, **k)
    group.kids.insert(place, p.mail)
    return p


def bizhan(x, y, mail=None, **k):
    """Young Bizhan, in red; mail is the colour of his armour."""
    p = Person(x, y, RED, None, "helmet" if mail else "diadem", "#241914", **{"s": 1.12, "motif": "#f0d078", "sash": "#2b4fa0", "front": (34, -108), "back": (-28, -102), **k})
    return armour(p, mail) if mail else p


def bizhan_rides(x, y, mail=LIGHT, **k):
    h = Horse(x, y, **{"s": .78, "col": "#2b2630", "cloth": "#1f6f78", "robe": RED, "trousers": "#2b4fa0", "hat": "helmet" if mail else "diadem", "beard": "#241914", "motif": "#f0d078", **k})
    return armour(h, mail) if mail else h


def houman_rides(x, y, **k):
    return armour(Horse(x, y, **{"s": .82, "col": "#a8502f", "cloth": PURPLE, "mane": "#3b1d10", "robe": OLIVE, "trousers": "#d9762b", "hat": "helmet", "beard": "#4a3a34", "skin": "#e9c39a", **k}), DARK)


def interpreter(side, x, y, **k):
    if side > 0:
        return Person(x, y, "#2f7a56", None, "turban", "#4a3626", **{"front": (50, -118), "back": (-28, -100), **k})
    return Person(x, y, PURPLE, None, "cap", "#1b1420", flip=-1, **{"hatc": RED, "front": (50, -118), "back": (-28, -100), **k})


class Wrestler:
    """One of the two wrestlers of the painting: .low is his body, .over the arm that lies on the other man."""

    def __init__(self, x, y, robe, mail, trousers, beard, skin="#f6d9bd", s=.86, flip=1):
        Person.count += 1
        boot = lambda a: P(cr([(a - 18, 92), (a + 14, 92), (a + 18, 114), (a + 50, 126), (a + 46, 138), (a - 16, 136)], True), "#7a3b22", INK, 1.5)
        legs = P(rib([(-20, -50), (-74, 14), (-112, 96)], [33, 25, 15]), trousers, INK, 1.6) + boot(-112) + P(rib([(22, -50), (74, 8), (60, 96)], [34, 26, 15]), trousers, INK, 1.6) + boot(60)
        top = cloth(cr([(-52, -216), (0, -226), (52, -214), (56, -150), (48, -86), (78, -10), (20, 4), (-30, 0), (-78, -10), (-46, -86), (-56, -150)], True), robe, GOLD, 18)
        top += cloth(cr([(-52, -216), (0, -226), (52, -214), (56, -150), (48, -88), (0, -82), (-46, -88), (-56, -150)], True), mail, "#dfe7ee", 9, 1.5, "mail") + P("M-48 -100C-16 -88 20 -88 50 -100L50 -82C20 -70 -16 -70 -47 -82Z", GOLD, INK, 1.4) + P(rib([(0, -218), (4, -240)], [13, 12], 4), skin, INK, 1.2)
        self.head = Head(G(face(6, -256, 1.45, skin=skin, beard=beard) + helmet(6, -274, 1.4), "translate(0 236)"), 0, -176, 1.45, skin, Person.count, face_at=(6, -20))
        self.front, self.back = (Arm(0, 0, robe, 16, skin, hand, b, size=1.4) for hand, b in (((81, 54), 1), ((92, -20), -1)))
        self.holds = [Node(None, 0, -60, r=12, kids=[Node(None, -34, -132, s=1.4, kids=[self.back])]), Node(None, 0, -60, r=12, kids=[Node(G(top, "translate(0 60)")), self.head]), Node(None, 0, -60, r=12, kids=[Node(None, 30, -130, s=1.4, kids=[self.front])])]
        place = dict(x=x, y=y - 138 * s, s=s, sx=flip)
        self.low = Node(None, **place, kids=[self.holds[0], Node(legs), self.holds[1]])
        self.over = Node(None, **place, kids=[self.holds[2]])
        self.sign = flip

    def lean(self, t, deg, dur=.6):
        for h in self.holds:
            h.to(t, dur, r=deg)

    def to(self, *a, **k):
        for n in (self.low, self.over):
            n.to(*a, **k)
        return self

    def struggle(self, t0, t1, phase=0, period=1.5):
        for h in self.holds:
            h.swing("r", 5, period, phase, t0, t1)
        for n in (self.low, self.over):
            n.swing("x", 20, period * 1.6, .1, t0, t1)


def pair(s, x, y, struggle=None):
    """Both men, holding each other; x, y is the ground between them."""
    a, b = Wrestler(x - 96, y, RED, LIGHT, "#2b4fa0", "#241914"), Wrestler(x + 96, y, OLIVE, DARK, "#d9762b", "#4a3a34", "#e9c39a", flip=-1)
    s.add(b.low, a.low, b.over, a.over)
    if struggle:
        a.struggle(*struggle)
        b.struggle(*struggle, .5)
    return a, b


def cheer(p, t, up=9):
    p.front.hold(t, 50, -236, .4)
    p.swing("y", -up, .55, p.seed * .23 % 1, t + .3, t + 30)


def valley(s, light="day", grass=("#f3e0b8", "#dcc68e"), y=650):
    """The empty valley of the painting."""
    s.add(sky(light))
    s.add(ridge([(-240, 230), (0, 210), (220, 290), (420, 420), (580, 590)], .6, 440, 120, [ROCK[1], ROCK[3], ROCK[0]], 6), ridge([(1020, 590), (1180, 420), (1380, 290), (1600, 210), (1860, 230)], .6, 440, 120, [ROCK[2], ROCK[0], ROCK[4]], 6))
    s.add(meadow(y, *grass, step=88))


def sparkle(s, t, x, y):
    s.add(Node(None, x, y, o=0, dust=dict(n=18, box=[-8, -8, 8, 8], vy=-30, sway=60, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t, .05, o=1).to(t + .25, .2, o=0))


def film():
    f = Film("houman", "#6b2a1c")
    camp = lambda: Node(more.tent(150, 720, .8, RED, "#f0c25a") + more.tent(420, 704, .6, "#2f7a56", "#e6bf73"), depth=.85, size=.9)

    # two armies between two mountains
    s = f.shot(0, 0, 1)
    valley(s, "dawn", ("#d9dca8", "#a9b070"))
    s.nodes.insert(1, sun(800, 250, 1.1))
    for side, c in ((1, RED), (-1, PURPLE)):
        s.add(flag(800 - side * 640, 730, 280, c, side), flag(800 - side * 330, 716, 230, c, side, seed=3))
        for row in range(2):
            for i in range(4):
                p = s.add(foot(side, i + row, 800 - side * (700 - i * 118 - row * 40), 750 + row * 74, s=.84 + row * .12))
                p.front.hand.add(spear(220))
                p.head.to(1 + i * .5, .5, r=9).to(3 + i * .4, .5, r=0)
                p.hold.swing("x", 3, 2.6, i * .2)
    one, two = s.add(gudarz(300, 838, s=1.12)), s.add(piran(1300, 838, s=1.12, flip=-1))
    for p, side in ((one, 1), (two, -1)):
        p.walk(.3, 2, x=800 - side * 250, pace=.5)
        p.front.hold(2.6, 44, -200, .6)
        p.front.hold(4.2, 24, -112, .7)
    s.cam((0, 0, 10, 1.04), (s.D, 0, 46, 1.14))

    # Houman cannot wait
    s = f.shot(0, 1, 3)
    s.add(sky("dawn"), sun(240, 210), drift(160, 1, 900, 9), far_hills([ROCK[2], ROCK[0]], 430, .35, 4), meadow(650, "#c9cfa0", "#97a271"))
    s.add(Node(more.tent(1330, 730, .9, PURPLE, "#a8b0c4") + more.tent(1050, 706, .56, "#3f5a8a", "#e39f8f"), depth=.85, size=.9), flag(1160, 740, 270, BLACK, -1))
    a = s.at(1)
    hero = s.add(houman_rides(800, 846, flip=-1))
    hero.front.hand.add(spear(230))
    hero.front.hold(0, 60, -190, .1)
    old = s.add(piran(1230, 836, flip=-1, front=(60, -130)))
    hero.head.talk((1.8, a - .4))
    old.talk((.3, 1.8))
    old.front.hold(.2, 92, -150, .5).shake(.8, a - .5, 10, .6)
    for q in range(3):
        hero.head.to(1 + q * .5, .25, r=8).to(1.25 + q * .5, .25, r=-5)
    hero.rear(a - 1.3, -20, .4, .3)
    hero.gallop(a, 2.6, x=-420, ease=IN)
    old.walk(a + .2, 1.1, x=1060, pace=.4)
    old.front.hold(a + 1.8, 18, -136, .6)
    old.head.to(a + 1.8, .6, r=14)
    s.cam((0, 0, 46, 1.14), (a, 0, 46, 1.14), (s.D, -60, 63, 1.2))

    # who will fight me?
    s = f.shot(0, 3, 6)
    s.add(sky("day"), drift(170, 1, 700, 12), far_hills(None, 430, .35, 4), meadow(650), camp(), flag(560, 730, 270, RED))
    a, b = s.at(1), s.at(2)
    men = [s.add(foot(1, i, 90 + i * 105, 764 + i % 2 * 18, s=.92)) for i in range(4)]
    old = s.add(gudarz(610, 836))
    hero = s.add(houman_rides(1850, 846, flip=-1))
    pike = spear(230)
    hero.front.hand.add(pike)
    hero.front.hold(0, 60, -190, .1)
    hero.gallop(0, 1, x=1130)
    hero.front.hold(.9, 90, -240, .4).shake(1.4, b, 14, .5)
    hero.head.talk((.8, b - .2))
    men[3].walk(b - .6, .6, x=480, pace=.3)
    men[3].front.hold(b - .6, 60, -220, .4).hold(b + 1, 30, -106, .5)
    old.turn(b + .1, -1)
    old.front.hold(b + .2, 96, -160, .4)
    men[3].walk(b + 1, .6, x=405, pace=.3)
    for q in range(2):
        old.head.to(b + .5 + q * .5, .25, r=7).to(b + .75 + q * .5, .25, r=-7)
    old.head.to(b + 1.6, .3, r=0)
    for m in men[:3]:
        m.head.to(b + 1.2, .6, r=12)
    s.cam((0, 60, 33, 1.1), (b, -20, 39, 1.12), (s.D, -90, 63, 1.2))

    # on the hill
    s = f.shot(0, 6)
    s.add(sky("gold"), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 470, .3, 24))
    s.add(meadow(720, "#dcd59a", "#b3ab6c", depth=.95))
    hill = P(cr([(300, 900), (500, 760), (760, 610), (960, 560), (1200, 580), (1420, 700), (1600, 900)], True), lg("#cfe2b4", "#94bb86"), INK, 1.8)
    s.add(Node(hill + field(720, 640, 1300, 880, 66, .95), size=.9))
    for i in range(4):
        m = s.add(foot(1, i, 40 + i * 112, 822 + i % 2 * 10, s=.86))
        m.head.at["r"] = -10
    hero = s.add(houman_rides(300, 850, s=.66))
    hero.gallop(0, 1.9, x=960, y=584)
    pike = Node(more.spear(0, 120, 270, 0), size=1.1)
    hero.front.hand.add(pike)
    hero.front.hold(0, 60, -200, .1).hold(1.7, 34, -250, .4)
    hero.head.talk((.2, 1.8), (2.6, s.D - .5))
    pike.to(2.2, s.D - 2.2, LINEAR, r=360 * 4)
    hero.rear(2.6, -16, .4, .4)
    s.cam((0, -100, 39, 1.12), (2.2, 60, -20, 1.14), (s.D, 100, -50, 1.24))

    # let me fight him
    s = f.shot(1, 0, 4)
    s.add(sky("day"), sun(1270, 170), drift(170, 1, 300, 10), far_hills(None, 430, .35, 4), meadow(650), camp(), flag(1330, 740, 270, RED, -1))
    a, b, c = s.at(1), s.at(2), s.at(3)
    old = s.add(gudarz(960, 836, flip=-1, s=1.18))
    guards = [s.add(foot(1, i, 1200 + i * 120, 780, s=.92, flip=-1)) for i in range(2)]
    boy = s.add(bizhan(180, 836))
    boy.head.to(.2, .4, r=14)
    boy.walk(.6, a - .6, x=690, pace=.4)
    boy.head.to(a - .4, .3, r=0)
    knee = s.add(later(bizhan(690, 836, seated=True, front=(84, -120), back=(64, -108)), a + .1))
    boy.hide(a + .15, .2)
    knee.talk((a, c - .2))
    knee.front.hold(a + .3, 92, -140, .4).shake(a + .8, c - .2, 12, .5)
    old.front.hold(c - .3, 30, -108, .3)
    old.talk((c, s.D - .3))
    old.head.to(c, .3, r=-8).to(c + 1.4, .4, r=4)
    old.hold.swing("y", -4, .34, 0, c, c + 1.5)
    old.front.hold(c + 1.3, 92, -150, .5)
    knee.head.to(c + 1.4, .4, r=-8)
    s.cam((0, -100, 48, 1.15), (a, 0, 54, 1.17), (s.D, 20, 82, 1.28))

    def mail_shirt(s=1, **k):
        """The armour of Siavash, with its helmet."""
        o = cloth(cr([(-34, -70), (-22, -90), (0, -84), (22, -90), (34, -70), (66, -34), (50, -14), (32, -34), (34, 26), (0, 34), (-34, 26), (-32, -34), (-50, -14), (-66, -34)], True), LIGHT, "#dfe7ee", 9, 1.6, "mail") + P("M-34 4Q0 14 34 4V16Q0 26 -34 16Z", GOLD, INK, 1.3) + shamseh(0, -44, 15, 10)
        return Node(o, s=s, size=max(1.3, 1.3 * s), **k)
    # not the armour of Siavash
    s = f.shot(1, 4, 6)
    inside = rect(L, T, WIDE, HIGH, "#e9c9a0") + "".join(P(f"M{x} {T}L{x + (x - 800) * .22:.0f} 640", "none", ("#2f7a56", RED)[i % 2], 26) for i, x in enumerate(range(-200, 1900, 130))) + rect(L, 560, WIDE, 40, "#2f7a56", GOLD, 3)
    s.add(Node(inside, depth=.8, size=.6), Node(rect(L, 600, WIDE, 500, "#d9b27a", INK, 2), depth=.95, size=.5), rug(800, 660, 1000, 190, "#7c1f2c", "#1a3277"))
    a = s.at(1)
    s.add(Node(None, 1130, 560, glow=[240, "#fff0b088"]).swing("s", .07, 1.8))
    s.add(Node(P("M0 170V-60M-60 170H60M-40 -20H40", "none", INK, 11) + P("M0 170V-60M-60 170H60M-40 -20H40", "none", "#7a4a2a", 7), 1130, 600, size=1.1), mail_shirt(1.3, x=1130, y=620), Node(helmet(0, 0, 1.3), 1130, 494, size=1.6))
    dad = s.add(giv(930, 832, flip=-1))
    boy = s.add(bizhan(560, 836))
    boy.front.hold(.2, 96, -160, .4)
    boy.talk((.2, 1.8))
    dad.front.hold(.8, 90, -170, .4)
    dad.back.hold(1, -70, -150, .5)
    for q in range(3):
        dad.head.to(1 + q * .5, .25, r=8).to(1.25 + q * .5, .25, r=-7)
    dad.head.to(a - .2, .3, r=0)
    dad.talk((a, s.D - .3))
    dad.front.hold(a, 14, -136, .5)
    dad.back.hold(a, -28, -102, .5)
    tear(dad, a + .4)
    boy.front.hold(a - .4, 30, -106, .5)
    boy.head.to(a + .3, .4, r=10)
    boy.turn(a + 1, -1)
    boy.walk(a + 1.3, 1.2, x=280, pace=.35)
    s.cam((0, 20, 63, 1.2), (s.D, 40, 82, 1.28))

    # the father rides after him
    s = f.shot(1, 6)
    s.add(sky("gold"), sun(300, 190), drift(170, 1, 900, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 44), meadow(650, "#dcd59a", "#b3ab6c"))
    s.add(trees(("cypress", 120, 750, 340), ("cypress", 1480, 750, 300)))
    a = s.at(1)
    ride = s.add(bizhan_rides(300, 836, None, col="#c98f5a", cloth="#d9762b", mane="#5a3620"))
    ride.gallop(0, a + 1.2, x=1090)
    dad = s.add(giv_rides(-420, 850, col="#2b2630", cloth="#1f6f78", mane="#0f0c14"))
    dad.gallop(a, 2, x=440)
    dad.front.hold(a, 90, -220, .5)
    c = a + 2.2
    ride.to(c - .7, .3, sx=-1)
    ride.rider.to(c, .2, o=0)
    dad.rider.to(c, .2, o=0)
    man, boy = s.add(later(giv(700, 832), c - .05)), s.add(later(bizhan(960, 836, flip=-1), c - .05))
    gift = mail_shirt(.8, x=0, y=20)
    man.front.hand.add(gift)
    man.front.hold(c + .1, 90, -130, .5)
    man.back.hold(c + .2, 60, -120, .5)
    man.talk((c + .2, c + 1.8))
    tear(man, c)
    boy.front.hold(c + .8, 88, -130, .5)
    ready = s.add(later(bizhan(960, 836, LIGHT, flip=-1), c + 1.9, .3))
    boy.hide(c + 1.95, .3)
    gift.to(c + 1.8, .3, o=0)
    s.add(Node(None, 960, 660, glow=[260, "#fff6c0cc"], o=0).to(c + 1.7, .3, o=1).to(c + 2.1, .8, o=0))
    man.front.hold(c + 2, 96, -150, .5)
    ready.front.hold(c + 2, 88, -140, .5)
    s.cam((0, 20, 26, 1.08), (c, 20, 63, 1.2), (s.D, 30, 80, 1.27))

    # far out, where no bird flew
    s = f.shot(2, 0, 3)
    valley(s)
    s.nodes.insert(1, sun(800, 220, 1.1))
    a, b = s.at(1), s.at(2)
    one, two = s.add(bizhan_rides(-200, 800, s=.6)), s.add(houman_rides(1800, 800, s=.62, flip=-1))
    left, right = s.add(interpreter(1, -420, 770, s=.8)), s.add(interpreter(-1, 2020, 770, s=.8))
    one.step(0, a, x=560, period=1)
    two.step(0, a, x=1040, period=1)
    left.walk(0, b - .2, x=260, pace=.45)
    right.walk(0, b - .2, x=1340, pace=.45)
    for h in (one, two):
        h.front.hand.add(spear(220))
        h.front.hold(0, 60, -180, .1)
        h.head.to(a + .2, .6, r=-9).to(b, .5, r=0)
    left.front.hold(b, 80, -160, .5)
    right.front.hold(b, 80, -160, .5)
    s.cam((0, 0, 14, 1.05), (a, 0, 0, 1.06), (s.D, 0, 46, 1.14))

    # arrows and lances, swords and maces
    s = f.shot(2, 3, 4)
    valley(s)
    s.nodes.insert(1, sun(800, 220, 1.1))
    s.add(interpreter(1, 150, 740, s=.7), interpreter(-1, 1450, 740, s=.7))
    one, two = s.add(bizhan_rides(330, 846, s=.8)), s.add(houman_rides(1270, 846, flip=-1))
    q = s.D / 4
    for h, side in ((one, 1), (two, -1)):
        tools = [bow(0, 0, 0, 1), lance(), blade(165, 1.15), Node(None, s=.62, r=170, kids=[mace()])]
        for i, w in enumerate(tools):
            if i:
                w.at["o"] = 0
                w.to(i * q - .15, .1, o=1)
            if i < 3:
                w.to((i + 1) * q - .15, .1, o=0)
        h.front.hand.add(*tools)
        h.front.hold(0, 132, -168, .1)
        h.back.hold(0, 36, -160, .1)
        aim(h.front, tools[1], q - .15, 88, .1)
        h.front.hold(q - .2, 96, -120, .3)
        aim(h.front, tools[1], q - .15, 88, .3)
        h.gallop(q - .3, .8, x=800 - side * 330)
        h.gallop(2 * q - .4, .5, x=800 - side * 225)
        for i in (2, 3):
            h.front.hold(i * q - .1, 50, -250, .25).hold(i * q + .45, 134, -156, .15, IN).hold(i * q + .65, 50, -250, .3).hold(i * q + 1.2, 134, -156, .15, IN).hold(i * q + 1.4, 70, -230, .3)
        h.hold.swing("r", 2.5, .8, .2 * (side > 0), 2 * q, s.D)
    s.add(arrow(.4, 450, 560, 1190, 590, .35, False), arrow(.7, 1140, 570, 410, 590, .35, False), arrow(1.1, 450, 560, 1190, 560, .35, False))
    for t in (q + .55, 2 * q + .58, 2 * q + 1.33, 3 * q + .58, 3 * q + 1.33):
        sparkle(s, t, 800, 560)
    s.add(Node(None, 800, 846, dust=dict(n=28, box=[-380, -10, 380, 10], vy=-26, sway=24, life=1.6, size=[5, 14], colors=["#e8cfae66"])))
    s.cam((0, 0, 26, 1.08), (q, 0, 39, 1.12), (s.D, 0, 63, 1.2))

    # until the shadows were long
    s = f.shot(2, 4)
    valley(s)
    s.nodes.insert(1, Node(rect(L, T, WIDE, HIGH, lg(*SKIES["red"])), depth=.15, size=.3, o=0).to(.8, s.D - 1.2, o=.9))
    s.nodes.insert(2, sun(620, 200, 1.1).to(.4, s.D - .6, LINEAR, x=720, y=560))
    s.add(Horse(300, 760, .5, 1, "#2b2630", "#1f6f78"), Horse(1300, 760, .5, -1, "#a8502f", PURPLE, "#3b1d10"), interpreter(1, 190, 768, s=.76), interpreter(-1, 1410, 768, s=.76))
    shade = P(cr([(-150, 0), (0, -20), (170, -10), (180, 10), (0, 20)], True), "#5a3a4a", "none", 0, .4)
    s.add(Node(shade, 820, 822, size=.8).to(.4, s.D - .6, LINEAR, sx=3, x=1010))
    s.add(shield("#8a2433", 1, x=420, y=800), shield("#1f6f78", 1, x=1190, y=806))
    pair(s, 800, 836, (0, s.D))
    s.wash("#7d1f14", (0, 0), (1, 0), (s.D, .16))
    s.cam((0, 0, 33, 1.1), (s.D, 0, 95, 1.33))

    # like a willow
    s = f.shot(3, 0, 3)
    a, b = s.at(1), s.at(2)
    s.add(sky("dusk"))
    s.add(ridge([(-240, 230), (0, 210), (220, 290), (420, 420), (580, 590)], .6, 440, 120, [ROCK[1], ROCK[3], ROCK[0]], 6), ridge([(1020, 590), (1180, 420), (1380, 290), (1600, 210), (1860, 230)], .6, 440, 120, [ROCK[2], ROCK[0], ROCK[4]], 6))
    s.add(meadow(640, "#dcc9a0", "#a9966c"), water(690, 80, depth=1))
    s.add(Node(P(rib([(0, 0), (-8, -120), (14, -250)], [24, 17, 9]), "#7a4a2a", INK, 1.6), 1290, 690, size=1))
    for i in range(9):
        d = -120 + i * 30
        s.add(Node(P(cr([(0, 0), (d * .6, -40), (d, 20), (d * 1.15, 150 + i % 3 * 24)]), "none", "#5f8a4a", 5) + "".join(P(f"M{d * (.95 + .02 * k):.0f} {24 + k * 24}l-9 17M{d * (.95 + .02 * k):.0f} {24 + k * 24}l9 17", "none", "#7fb04a", 4) for k in range(5)), 1302, 440, size=1, wave=[14, .3, 1.5, i * .1, 1, 0]))
    foe = s.add(Person(1080, 836, OLIVE, None, "helmet", "#4a3a34", s=1.14, seated=True, skin="#e9c39a", front=(60, -60), back=(-40, -70)))
    armour(foe, DARK)
    foe.front.hold(.4, 40, -128, .6).hold(1.6, 60, -60, .6)
    boy = s.add(bizhan(560, 836, LIGHT, s=1.16, seated=True, front=(76, -50), back=(56, -50)))
    boy.lean(.1, 13, .4)
    boy.front.hold(.6, 40, -128, .5).hold(a, 30, -80, .5)
    boy.back.hold(.7, 30, -122, .5).hold(a, 14, -78, .5)
    boy.lean(a, 3, .5)
    boy.hold.swing("x", 3, .16, 0, a, b + .5).swing("r", 1.2, .22, 0, a, b + .5)
    boy.front.hold(b - .2, 56, -174, .6)
    boy.back.hold(b - .2, 40, -170, .6)
    boy.head.to(b - .2, .6, r=-9)
    boy.talk((b, s.D - .4))
    s.add(Node(None, 580, 640, glow=[380, "#fff0b077"], o=0).to(b, 1.2, o=1))
    s.cam((0, 40, 63, 1.2), (a, -40, 72, 1.24), (s.D, -140, 100, 1.36))

    # not my own strength
    s = f.shot(3, 3)
    valley(s, "red", ("#e0c08c", "#b38a5a"))
    a, b = s.at(1), s.at(2)
    s.add(Horse(230, 756, .48, 1, "#2b2630", "#1f6f78"), interpreter(1, 130, 764, s=.74), interpreter(-1, 1470, 764, s=.74))
    m = a + (b - a) * .3
    one, two = pair(s, 760, 836, (0, m - .3))
    one.lean(a, -6, .8)
    two.lean(a, 20, .8)
    one.lean(m - .3, 0, .5)
    for h, hand in ((one.front, (40, -84)), (one.back, (34, -88))):
        h.hold(m - .2, *hand, .6)
    for h in (two.front, two.back):
        h.hold(m, 60, 60, .5)
    two.lean(m, 0, .5)
    two.to(m - .1, .8, OUT, x=860, y=450, r=-84)
    two.to(m + 1.2, .75, IN, x=1010, y=800, r=86)
    one.lean(m + 1.1, 26, .4)
    one.lean(m + 2.2, 4, .8)
    for h, hand in ((one.front, (60, 70)), (one.back, (40, 80))):
        h.hold(m + 1.2, 88, 10, .4).hold(m + 2.4, *hand, .8)
    s.add(dustcloud(1130, 826, 420, n=30, o=0).to(m + 1.9, .1, o=1).to(m + 3, .9, o=0), flash(m + 1.93, .5))
    dark = Node(wash="#120e22", o=0).to(m + 2, .5, o=.6).to(m + 3, .9, o=.1)
    s.add(dark)
    two.to(m + 2.4, .4, o=0)
    s.nodes.insert(s.nodes.index(dark), later(fallen(1140, 806, OLIVE, -1, 1.1), m + 2.4, .4))
    boy = s.add(later(bizhan(664, 836, LIGHT, s=1.2, front=(60, -80)), b - .5, .4))
    one.to(b - .45, .4, o=0)
    boy.head.at["r"] = 10
    boy.front.hold(b, 56, -186, .7)
    boy.back.hold(b, -50, -180, .7)
    boy.head.to(b, .6, r=-9)
    boy.talk((b + .2, s.D - .3))
    s.add(Node(None, 680, 600, glow=[380, "#fff0b066"], o=0).to(b, 1, o=1))
    s.cam((0, 0, 63, 1.2), (a, 0, 48, 1.15), (m + 2.4, 60, 48, 1.15), (s.D, -40, 82, 1.28))

    def banner_of(h, t=0, flip=1):
        """The black banner of Houman, in the hand of a rider; it stays upright."""
        b = flag(0, 70, 270, BLACK, flip, 96)
        pole = Node(None, kids=[b])
        h.front.hand.add(pole)
        h.front.hold(t, 60, -236, .1)
        aim(h.front, pole, t, 0, .1)
        return pole

    # past the army of the enemy
    s = f.shot(4, 0, 3)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[2], ROCK[0]], 430, .35, 14), meadow(640, "#c9bf8c", "#9a9464"))
    a, b = s.at(1), s.at(2)
    s.add(flag(700, 716, 230, PURPLE), flag(1500, 716, 230, PURPLE, -1))
    army = [s.add(foot(-1, i, 690 + i * 118, 730 + i % 2 * 16, s=.78, flip=-1 if i > 3 else 1)) for i in range(8)]
    for i, p in enumerate(army):
        p.at["o"] = 0
        p.show(a + .8, .5)
        p.front.hold(b - .2, 60, -110, .1)
        cheer(p, b + i * .08)
    boy = s.add(bizhan(330, 836, LIGHT, s=1.14))
    horse = s.add(Horse(620, 846, .8, 1, "#a8502f", PURPLE, "#3b1d10"))
    dark_mail = mail_shirt(.85, x=0, y=26)
    dark_mail.art = dark_mail.art.replace(LIGHT, DARK)
    boy.front.hand.add(dark_mail)
    boy.front.hold(.2, 80, -150, .5)
    boy.mail.to(1.3, .3, o=0)
    changed = s.add(later(bizhan(330, 836, DARK, s=1.14), 1.5, .3))
    boy.hide(1.6, .3)
    changed.walk(2, a - 2.2, x=520, pace=.35)
    changed.hide(a - .2, .2)
    ride = s.add(later(bizhan_rides(620, 846, DARK, s=.8, col="#a8502f", cloth=PURPLE, mane="#3b1d10"), a - .25))
    horse.hide(a - .2, .2)
    banner_of(ride)
    ride.step(a + .4, s.D - a - .2, x=1210, period=.9)
    s.cam((0, -200, 48, 1.15), (a, -110, 39, 1.12), (b, 60, 20, 1.07), (s.D, 90, 26, 1.08))

    # upside down
    s = f.shot(4, 3)
    valley(s, "gold", ("#dcd59a", "#b3ab6c"))
    m = s.D * .4
    for side, c in ((1, RED), (-1, PURPLE)):
        s.add(flag(800 - side * 640, 726, 270, c, side))
        for i in range(8):
            p = s.add(foot(side, i, 800 - side * (700 - i % 4 * 100 - i // 4 * 40), 748 + i // 4 * 74, s=.84 + i // 4 * .1))
            if side > 0:
                cheer(p, m + .9 + i * .07, 13)
            else:
                cheer(p, .1)
                p.swings.clear()
                p.front.hold(m + .7 + i * .05, 26, -140, .4)
                p.head.to(m + 1.2 + i * .06, .5, r=14)
    ride = s.add(bizhan_rides(1100, 850, DARK, s=.86, flip=-1, col="#a8502f", cloth=PURPLE, mane="#3b1d10"))
    pole = banner_of(ride, flip=-1)
    ride.step(0, m - .3, x=800, period=.9)
    ride.front.hold(m, 90, -240, .5)
    aim(ride.front, pole, m, 180, .7)
    pole.kids[0].to(m, .7, y=255)  # the cloth comes down to his hand, clear of the horse
    ride.rear(m + .9, -16, .4, .4)
    s.cam((0, 40, 20, 1.07), (m, 0, 33, 1.1), (s.D, -30, 48, 1.15))

    # a robe like the sun
    s = f.shot(5, 0, 2)
    s.add(sky("day"), sun(1270, 170), drift(170, 1, 300, 10), far_hills(None, 430, .35, 4), meadow(650), camp(), flag(1430, 740, 270, RED, -1))
    a = s.at(1)
    men = [s.add(foot(1, i, 1220 + i * 105, 770 + i % 2 * 14, s=.9, flip=-1)) for i in range(3)]
    boy = s.add(bizhan(1000, 836, DARK, flip=-1))
    s.add(Horse(1190, 800, .6, -1, "#a8502f", PURPLE, "#3b1d10"))
    s.nodes.remove(boy)
    s.add(boy)
    boy.walk(0, 1.2, x=860, pace=.4)
    dad = s.add(giv(-60, 832))
    dad.walk(0, 1.5, x=560, pace=.26)
    dad.front.hold(0, 90, -170, .3)
    low = s.add(later(giv(560, 832, seated=True, front=(70, -20), back=(50, -20)), 1.6))
    dad.hide(1.65, .2)
    low.lean(1.8, 44, .6).lean(3.4, 0, .6)
    low.front.hold(3.4, 56, -174, .6)
    low.back.hold(3.4, 42, -170, .6)
    low.head.to(3.5, .5, r=-8)
    old = s.add(gudarz(-320, 836, s=1.18))
    old.walk(1.6, a - 1.7, x=690, pace=.4)
    gold = lambda **k: Person(860, 836, "#f0c25a", RED, "crown", "#241914", s=1.14, flip=-1, motif="#fff6da", front=(34, -108), **k)
    ring = Node(crown(0, 0, 1.2), 4, 6, size=1.5)
    silk = Node(cloth(cr([(-40, -4), (0, -14), (40, -4), (46, 70), (20, 80), (-10, 72), (-44, 80)], True), "#f0c25a", "#fff6da", 16), 0, 8, size=1.4)
    old.front.hand.add(ring)
    old.back.hand.add(silk)
    old.front.hold(a - .2, 78, -190, .6)
    old.back.hold(a - .2, 60, -120, .6)
    old.talk((a, s.D - .5))
    new = s.add(later(gold(), a + 1.2, .4))
    boy.hide(a + 1.3, .4)
    for n in (ring, silk):
        n.to(a + 1.1, .3, o=0)
    s.nodes.insert(s.nodes.index(boy), Node(None, 860, 640, glow=[330, "#ffe27acc"], o=0).to(a + 1.1, .4, o=1).swing("s", .07, 1.5))
    old.front.hold(a + 1.6, 40, -110, .6)
    old.back.hold(a + 1.6, -26, -100, .6)
    new.lean(a + 1.9, 12, .5).lean(a + 2.9, 0, .5)
    for m_ in men:
        cheer(m_, a + 1.5)
    s.cam((0, -60, 39, 1.12), (a, -20, 63, 1.2), (s.D, 0, 72, 1.24))

    # the hasty man
    s = f.shot(5, 2)
    s.add(sky("night"), twinkle(), moonlight(1300, 170), far_hills(more.NIGHT, 430, .35, 14), meadow(650, "#7fa58c", "#4f7d6c"))
    s.add(Node(more.tent(260, 740, .95, PURPLE, "#a8b0c4") + more.tent(1390, 730, .7, "#3f5a8a", "#e39f8f"), depth=.85, size=.9))
    a, b = s.at(1), s.at(2)
    s.add(flag(1130, 780, 250, BLACK, 1).swing("r", 1, 3), candle(560, 826, .85), candle(1080, 826, .8))
    old = s.add(piran(760, 836, s=1.2, seated=True, front=(16, -142), back=(0, -136)))
    old.head.at["r"] = 14
    old.hold.swing("r", 2.4, 1.3, 0, 0, a)
    for q in range(4):
        tear(old, .3 + q * 1.5)
    dad = Person(-10, 100, "#8d8478", "#5b3a5a", "turban", "#f7f3ea", s=.72, motif="#dfe7ee", front=(54, -150))
    dad.talk((a, b - .2))
    s.add(thought(1010, 270, dad, t=a - .4, s=.95).to(b - .3, .5, o=0))
    haste = houman_rides(-20, 92, s=.36)
    haste.gallop(b - .3, s.D)
    s.add(thought(1010, 270, haste, t=b, s=.95).to(s.D - 1.6, 1.2, o=.25))
    old.head.to(a, .6, r=-6).to(s.D - 1.8, .8, r=15)
    old.front.hold(a, 40, -80, .6).hold(s.D - 1.8, 16, -142, .7)
    old.back.hold(a, -34, -70, .6)
    s.cam((0, -40, 72, 1.24), (a, 30, 39, 1.12), (s.D, 30, 46, 1.14))
    return f
