"""Kay Khosrow fights his uncle Shideh."""
import tales
from cast import *
from sets import *
from stage import Film
from afrasiab_end import EVIL, STAND
from arezu import play
from bahram_whip import fallen, lance, shield
from bizhan import khosrow
from houman import armour, sparkle
from manuchehr import aim, later
from seven_heroes import afrasiab_rides, cup, level
from shirin import tears
from shirin_end import pile
from siavash_turan import behzad
from twelve import PURPLE, RED, buckle, champion, foot

WHITE, GREEN, ORANGE, BLUE, GOLDEN, STEEL, HOAR = "#f3efe2", "#2f7a56", "#d9762b", "#2b4fa0", "#d9a93a", "#8793a3", "#e6e0d6"
BANNERS = (RED, "#f0c25a"), (PURPLE, "#2a2233")
DUNES = ("#f7e6c4", "#e2c288")


def ringed(p):
    """A crown round the helmet; it is p.ring."""
    p.ring = Node(crown(0, 0, 1.15), 3, -50 if isinstance(p, Person) else -42, size=1.5)
    p.head.add(p.ring)
    return p


def warrior(x, y, crowned=True, **k):
    """Kay Khosrow in his golden mail, as in the painting."""
    p = armour(Person(x, y, WHITE, None, "helmet" if crowned else "none", "#241914", **{"s": 1.14, "motif": RED, "sash": RED, **STAND, **k}), GOLDEN)
    if crowned:
        return ringed(p)
    p.head.add(Node(P(cr([(-21, -48), (2, -56), (25, -47)]), "none", GOLD, 5), size=1.4))
    return p


def warrior_rides(x, y, **k):
    return ringed(armour(behzad(x, y, True, **{"s": .8, "robe": WHITE, "trousers": BLUE, "hat": "helmet", "beard": "#241914", "motif": RED, **k}), GOLDEN))


def shideh(x, y, **k):
    return armour(Person(x, y, ORANGE, None, "helmet", "#1b1420", **{"s": 1.16, "motif": "#f6dc8b", "sash": GREEN, **STAND, **k}), STEEL)


def shideh_rides(x, y, rider=True, **k):
    coat = {"s": .8, "col": "#b8683a", "cloth": PURPLE, "mane": "#4a1f14"}
    if not rider:
        return Horse(x, y, **{**coat, **k})
    return armour(Horse(x, y, **{**coat, "robe": ORANGE, "trousers": PURPLE, "hat": "helmet", "beard": "#1b1420", "motif": "#f6dc8b", **k}), STEEL)


def rohham(x, y, **k):
    return Person(x, y, GREEN, None, "helmet", "#4a3626", **{"s": 1.1, "sash": RED, **STAND, **k})


def friend(x, y, hat="cap", **k):
    """The man who came with Shideh."""
    return Person(x, y, PURPLE, None, hat, "#8d8478", **{"s": 1.1, "hatc": "#2a2233", "hair": "#8d8478", **STAND, **k})


def jahn(x, y, **k):
    return Person(x, y, "#2f5a5a", "#c98f28", "helmet", "#1b1420", **{"s": 1.12, "motif": "#dfe7ee", **STAND, **k})


def afrasiab(x, y, hat="crown", **k):
    """Afrasiab, whose hair is white now."""
    return Person(x, y, "#1b3a3a", "#7c1f2c", hat, HOAR, **{"hair": HOAR, "s": 1.16, **STAND, **k})


class Fighter:
    """A man of the painting with his feet apart: .low is his body, .over the near arm. Hands are measured from the middle of his belt."""

    def __init__(self, x, y, robe, legs, s=.86, flip=1, lean=12, front=(120, -70), back=(110, -20), trousers=BLUE, hat="none", bend=(-1, 1), beard="#241914", skin="#f6d9bd", hc=RED, **look):
        Person.count += 1
        far = (-40, -60)
        art = tales.jz_man(robe, trousers, legs, (far, far), hat=hat, beard=beard, skin=skin, hc=hc, **look)[0]
        arm_ = tales.arm(-36, -190, *far, robe, 22, skin, -1)
        low, rest = art[len(arm_):].split('<g transform="rotate(0 0 -60)" >')
        top = rest.split('<g transform="rotate(0 4 -232)" >')[0]
        self.head = Head(G(face(6, -256, 1.45, skin=skin, beard=beard) + tales.jz_hat(hat, "#241914", hc), "translate(0 236)"), 0, -176, 1.45, skin, Person.count, face_at=(6, -20))
        self.shoulders = [(-34, -130), (34, -130)]
        self.arms = [Arm(0, 0, robe, 16, skin, (30, 60), b, size=1.6) for b in bend[::-1]]
        self.holds = [Node(None, 0, -60, r=lean, kids=k) for k in ([Node(None, *self.shoulders[0], s=1.55, kids=[self.arms[0]])], [Node(G(top, "translate(0 60)"), size=1), self.head], [Node(None, *self.shoulders[1], s=1.55, kids=[self.arms[1]])])]
        place = dict(x=x, y=y - 130 * s, s=s, sx=flip)
        self.legs = Node(low)
        self.low, self.over = Node(None, **place, kids=[self.holds[0], self.legs, self.holds[1]]), Node(None, **place, kids=[self.holds[2]])
        self.hands(0, front, back)

    def hands(self, t, front=None, back=None, dur=.6, ease=SOFT):
        for arm, (a, b), to in zip(self.arms, self.shoulders, (back, front)):
            if to:
                r, low = reach((to[0] - a) / 1.55, (to[1] - b) / 1.55, arm.bend)
                if t:
                    r += 360 * round((arm.now("r") - r) / 360)
                    arm.to(t, dur, ease, r=r)
                    arm.lower.to(t, dur, ease, r=low)
                else:
                    arm.at["r"], arm.lower.at["r"] = r, low
        return self

    def lean(self, t, deg, dur=.6, ease=SOFT):
        for h in self.holds:
            h.to(t, dur, ease, r=deg)
        return self

    def to(self, *a, **k):
        for n in (self.low, self.over):
            n.to(*a, **k)
        return self

    def struggle(self, t0, t1, phase=0, period=1.5):
        for h in self.holds:
            h.swing("r", 5, period, phase, t0, t1)
        for n in (self.low, self.over):
            n.swing("x", 20, period * 1.6, .1, t0, t1)


def wrestlers(s, x, y, **k):
    """Khosrow and Shideh, who hold each other; x, y is the ground between them."""
    a = Fighter(x - 112, y, WHITE, (((-84, 14), (-150, 94), 0), ((66, 0), (74, 98), 0)), front=(150, -60), back=(124, -4), mail=GOLDEN, hat="band", motif=RED, sash=RED, **k)
    b = Fighter(x + 112, y, ORANGE, (((-62, -4), (-116, 86), -16), ((40, 20), (16, 102), 20)), flip=-1, front=(140, -30), back=(150, -120), trousers=PURPLE, mail=STEEL, hat="helmet", beard="#1b1420", motif="#f6dc8b", sash=GREEN, **k)
    s.add(b.low, a.low, b.over, a.over)
    return a, b


def desert(light="day", c=DUNES, y=640, bushes=((180, 700, 1), (1440, 716, 1.1), (900, 680, .8)), hills=None):
    """The empty sands of Khwarazm."""
    o = [sky(light), far_hills(hills or [ROCK[1], ROCK[3], ROCK[0]], 450, .3, 4), meadow(y, *c, step=130)]
    return o + [Node(tales.jz_thorn(0, 0), x, y_, s=z, depth=.9, size=1.2) for x, y_, z in bushes]


def seen_in(hat, beard=None, x=0, **k):
    """A head for a thought, above the cloud."""
    p = portrait(hat, beard, s=1.35, x=x, **k)
    p.at["y"] = -34 if hat == "veil" else -8
    return p


def tray(thing):
    """A red tray with something on it, in front of whoever carries it."""
    return Node(P("M-34 0H34L28 14H-28Z", RED, INK, 1.4), 66, -112, size=1.5, kids=[thing])


def gang(x, y, s=1, gate=True, **k):
    """The city of Gang, as in the film of Afrasiab's end."""
    return Node(more.castle(-280, 0, 560, 330, "#1b3a3a", "#7c1f2c", door=gate, win=((-220, -110, 70, 100, ""), (150, -110, 70, 100, ""))), x, y, s=s, size=max(.9, s), **k)


def film():
    f = Film("shideh", "#7a2a4a")
    camp = lambda x=1330: Node(more.tent(x, 740, 1.05, RED, "#f0c25a") + more.tent(x - 250, 712, .66, GREEN, "#e6bf73"), depth=.9, size=.95)

    # the king goes to war
    s = f.shot(0, 0, 2)
    s.add(sky("dawn"), sun(300, 200), drift(170, 1, 700, 12), far_hills(None, 430, .35, 4), meadow(640))
    a = s.at(1)
    for i in range(7):
        p = s.add(soldier(-640 + i * 118, 742 + i % 2 * 16, i, s=.86))
        p.front.hand.add(spear(220))
        p.walk(0, a, x=p.at["x"] + 560, pace=.5)
    for i in range(2):
        s.add(flag(-420 + i * 420, 730, 270, BANNERS[0][i], seed=i).to(0, a, LINEAR, x=140 + i * 420))
    lord = s.add(behzad(-240, 846, True, robe="#f0c25a", trousers=BLUE, beard="#241914", motif=BLUE, s=.84))
    lord.step(0, a - 1, x=640)
    lord.front.hold(.4, 118, -112, .6).hold(a, 74, -96, .6)
    s.add(thought(1010, 290, seen_in("crown", HOAR, hair=HOAR), t=2.4, light=EVIL).to(a - .1, .5, o=0))
    s.add(thought(1010, 290, seen_in("crown"), t=a + .4))
    lord.head.to(2.6, .6, r=-6).to(a + 1, .8, r=13)
    s.cam((0, -120, 40, 1.12), (a, 0, 40, 1.12), (s.D, 30, 40, 1.24))

    # nobody moves
    s = f.shot(0, 2)
    s.add(*desert())
    a = s.at(1)
    night = lambda t: Node(rect(L, T, WIDE, HIGH, lg(*SKIES["night"])), depth=.15, size=.3, o=0).to(t, .5, o=1).to(t + 1, .5, o=0)
    q = a / 2
    s.nodes[1:1] = [night(q - .9), sun(-60, 460, .9).to(0, q - .4, LINEAR, x=1660).to(q - .4, .1, x=-60).to(q + .3, q - .5, LINEAR, x=1660).to(a, .1, x=800, y=170), later(moonlight(500, 170), q - .8, .4).to(q + .1, .4, o=0)]
    for side in (1, -1):
        for i in range(2):
            s.add(flag(800 - side * (690 - i * 260), 716, 250, BANNERS[side < 0][i], side, seed=i))
        for row in range(2):
            for i in range(5):
                p = s.add(foot(side, i + row, 800 - side * (760 - i * 108 - row * 46), 744 + row * 66, s=.8 + row * .1))
                p.front.hand.add(spear(220))
                p.front.hold(0, 40, -124, .01)
    s.add(khosrow(480, 838, s=1.02, **STAND), afrasiab(1120, 838, s=1.02, flip=-1))
    s.wash("#0d1a47", (0, 0), (q - .9, 0), (q - .4, .34), (q + .1, .34), (q + .6, 0))
    ride = s.add(shideh_rides(1980, 846, flip=-1, s=.76))
    ride.gallop(a - .3, s.D - a - .6, x=800)
    ride.front.hold(a, 60, -230, .4)
    s.cam((0, 0, 20, 1.05), (a, 0, 34, 1.1), (s.D, 0, 50, 1.2))

    # gold, or a fight
    s = f.shot(1, 0, 2)
    s.add(*desert("gold"), camp(210), flag(520, 730, 270, RED))
    a = s.at(1)
    m = a + (s.D - a) * .55
    men = [s.add(foot(1, i, 60 + i * 112, 776 + i % 2 * 14, s=.92)) for i in range(3)]
    lord = s.add(khosrow(560, 836, **STAND))
    s.add(rohham(420, 826))
    ride = s.add(shideh_rides(1500, 846, flip=-1, s=.84))
    pike = lance()
    ride.front.hand.add(pike)
    ride.front.hold(0, 92, -124, .01)
    aim(ride.front, pike, 0, 0, .01)
    ride.gallop(0, 1.2, x=1060)
    ride.rear(1.3, -18, .35, .3)
    ride.head.talk((a, s.D - .2))
    s.add(thought(800, 262, pile(0, 74, .95), t=a + .5, s=.9).to(m - .1, .4, o=0))
    ride.back.hold(a + .3, 110, -180, .5).hold(m, 40, -120, .4)
    ride.front.hold(m, 104, -150, .3)
    aim(ride.front, pike, m, 84, .3)
    for p in men:
        p.lean(m + .1, -7, .3)
    lord.head.to(a + 1, .6, r=7).to(m + .3, .5, r=-5)
    s.cam((0, 0, 40, 1.12), (m, 10, 50, 1.2), (s.D, 0, 60, 1.28))

    # his mother's brother
    s = f.shot(1, 2, 5)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[2], ROCK[0]], 430, .35, 14), meadow(650, "#e6cfa6", "#c0a072", step=110), camp(300))
    a = s.at(1)
    lord = s.add(khosrow(640, 836, **{**STAND, "s": 1.2}))
    tears(lord, .4, s.D)
    lord.head.at["r"] = 12
    lord.front.hold(.8, 22, -142, .8).hold(a, 34, -108, .6)
    s.add(thought(930, 310, seen_in("veil", x=-62, female=True, hatc="#fbf0dc"), seen_in("helmet", "#1b1420", 62), t=.7).to(a - .4, .5, o=0))
    for i in range(4):
        p = s.add(foot(1, i, 1500 + i * 122, 800 + i % 2 * 26, s=1.02, flip=-1))
        p.walk(a - 1.6 + i * .12, 1.7, x=960 + i * 122, pace=.34)
        p.front.hold(a + .2 + i * .15, 84, -170, .4).shake(a + .7, s.D - .3, 16, .5 + i * .06)
        p.back.hold(a + .3 + i * .15, 50, -150, .4)
        p.talk((a + i * .2, s.D - .3))
    s.add(thought(1130, 262, pile(0, 74, .95), t=a + .8, s=.85))
    lord.turn(a + 1.6, -1)
    lord.head.to(a + 1.6, .5, r=4)
    s.cam((0, -80, 70, 1.3), (a - .4, -40, 60, 1.28), (a + 1, 60, 40, 1.14), (s.D, 40, 40, 1.18))

    # tomorrow at dawn
    s = f.shot(1, 5)
    s.add(sky("red"), sun(1190, 300, 1.1).to(0, s.D - 1.5, IN, y=640), far_hills(more.NIGHT, 460, .3, 24), meadow(660, "#d9b27a", "#9c7a58", step=120), flag(250, 740, 280, RED))
    a = s.at(1)
    s.add(rohham(390, 826))
    lord = s.add(khosrow(610, 836, **{**STAND, "s": 1.2}))
    ride = s.add(shideh_rides(1040, 846, flip=-1, s=.82))
    lord.talk((.5, s.D - 1))
    lord.front.hold(.4, 88, -140, .4).shake(.9, 2.6, 26, .7).hold(a, 96, -190, .5).hold(a + 2.2, 30, -112, .6)
    for i in range(3):
        lord.head.to(.7 + i * .6, .3, r=8).to(1 + i * .6, .3, r=-6)
    lord.head.to(a - .2, .4, r=0)
    ride.rider.to(a + .8, .5, r=9).to(a + 1.4, .4, r=0)
    ride.to(a + 1.7, .3, sx=1)
    ride.gallop(a + 1.9, 2.2, x=2100, ease=IN)
    s.wash("#120e2e", (0, 0), (a + 1, 0), (s.D, .4))
    s.cam((0, 0, 50, 1.2), (a, 10, 50, 1.2), (s.D, 90, 40, 1.22))

    # the golden helmet
    s = f.shot(2, 0, 2)
    s.add(sky("dawn"), sun(1290, 330, .9).to(0, s.D, y=220), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 44), meadow(650, *DUNES, step=110), camp(180), flag(1450, 740, 280, RED, -1))
    a = s.at(1)
    m = a - 2.4
    for i in range(6):
        p = s.add(foot(1 if i < 3 else -1, i, (60, 175, 290, 1230, 1345, 1460)[i], 772 + i % 2 * 16, s=.92))
        p.head.to(a - .6 + i * .1, .5, r=15)
        p.front.hold(a - .5 + i * .1, 20, -142, .5)
        tears(p, a - .2, s.D)
    horse = s.add(behzad(880, 846, s=.84))
    him = s.add(warrior(560, 836, False))
    done = s.add(later(warrior(560, 836), 1.75, .15))
    him.hide(1.8, .15)
    aide = s.add(rohham(330, 832, front=(60, -112), back=(48, -108)))
    hat = Node(helmet(0, -2, 1.1) + crown(0, -2, 1.1), size=1.5)
    aide.hold.add(tray(hat))
    aide.walk(0, .5, x=410, pace=.25)
    hat.to(.8, .9, x=106, y=-146)
    hat.hide(1.8, .1)
    him.turn(.05, -1)
    him.front.hold(.4, 60, -170, .4).hold(.9, 34, -226, .7)
    him.back.hold(.9, -10, -226, .7)
    done.front.hold(1.9, 34, -108, .4)
    done.walk(2.3, m - 2.4, x=800, pace=.36)
    done.hide(m, .2)
    ride = s.add(later(warrior_rides(880, 846, s=.84), m - .05))
    horse.hide(m + .05, .2)
    ride.front.hold(m + .6, 60, -226, .5)
    ride.rear(m + .5, -14, .4, .4)
    ride.step(a + .3, s.D - a, x=1010)
    s.cam((0, -200, 60, 1.34), (m, -60, 50, 1.2), (s.D, 20, 40, 1.16))

    # where no eagle flew
    s = f.shot(2, 2, 3)
    s.add(sky("day"), sun(820, 170, 1.2), *desert(y=560, bushes=((260, 620, .7), (1300, 640, .8), (760, 600, .5), (520, 800, 1.2)))[1:])
    s.add(Eagle(330, 330, .34).to(0, 1.4, OUT, x=520, y=290).to(1.4, .3, sx=-1).to(1.6, s.D - 1.2, IN, x=-260, y=170))
    for who, x, y, z in ((rohham, 120, 700, .5), (friend, 20, 716, .5)):
        p = s.add(who(x, y, s=z))
        p.walk(0, s.D + .5, x=x + 330, pace=.5)
    for who, x, y in ((warrior_rides, 330, 740), (shideh_rides, 470, 776)):
        h = s.add(who(x, y, s=.44))
        h.step(0, s.D + .5, x=x + 560, period=.95)
        h.front.hand.add(lance())
        h.front.hold(0, 60, -170, .01)
        aim(h.front, h.front.hand.kids[0], 0, 0, .01)
    s.cam((0, -70, 0, 1.04), (s.D, 60, 30, 1.14))

    # lances and swords
    s = f.shot(2, 3, 4)
    s.add(*desert())
    s.nodes.insert(1, sun(800, 200, 1.1))
    q = s.D * .46
    s.add(rohham(110, 730, s=.66), friend(1490, 730, s=.66, flip=-1))
    one, two = s.add(warrior_rides(200, 846)), s.add(shideh_rides(1400, 846, flip=-1))
    for h, side in ((one, 1), (two, -1)):
        pike, stump, sword = lance(), Node(P("M0 60V-60l6 -12l-9 -8", "none", INK, 7) + P("M0 60V-60", "none", "#a8743f", 4), size=1.2), blade(165, 1.15)
        h.front.hand.add(pike, later(stump, 1.85, .03).to(q - .3, .1, o=0), later(sword, q - .2, .1))
        h.front.hold(0, 96, -130, .01)
        for n in (pike, stump):
            aim(h.front, n, 0, 86, .01)
        pike.to(1.85, .03, o=0)
        h.gallop(.1, 1.8, x=800 - side * 240)
        h.rider.to(1.85, .15, r=-9).to(2.05, .5, r=0)
        s.add(later(Node(more.spear(0, 0, 100, 0), 800 - side * 30, 540, r=80 * side, size=1.2), 1.86, .02).to(1.88, .9, OUT, y=330, x=800 - side * 130, r=300 * side).to(2.5, .6, IN, y=816, r=450 * side))
        for t in (q, q + 1.15, q + 2.3):
            if t + .8 < s.D:
                h.front.hold(t, 50, -250, .3).hold(t + .4, 134, -156, .15, IN).hold(t + .62, 60, -230, .3)
        h.hold.swing("r", 2.5, .8, .2 * (side > 0), 2, s.D)
        h.head.to(q, .3, r=5)
    for t in (1.86, q + .52, q + 1.67, q + 2.82):
        sparkle(s, t, 800, 560)
    s.add(Node(None, 800, 850, o=.2, dust=dict(n=60, box=[-480, -30, 480, 10], vy=-40, sway=30, life=1.9, size=[8, 26], colors=["#8a6a4877", "#5a463577"])).to(1.8, s.D - 2.5, o=1))
    s.wash("#3a2a1c", (0, 0), (q, .05), (s.D, .42))
    s.cam((0, 0, 30, 1.1), (1.8, 0, 50, 1.2), (s.D, 0, 60, 1.28))

    # the thirsty horse
    s = f.shot(2, 4)
    s.add(*desert("gold"))
    s.nodes.insert(1, sun(1250, 180, 1.2))
    a = s.at(1)
    s.add(Node(more.spear(0, 0, 90, 0), 640, 800, r=78, size=1.1), Node(more.spear(0, 0, 90, 0), 960, 812, r=-70, size=1.1))
    lord = s.add(warrior_rides(330, 846))
    tired = s.add(shideh_rides(1190, 846, flip=-1))
    tired.step(0, .8, x=1120, period=1.5)
    buckle(tired, .9, .9)
    tired.rider.to(.9, .8, r=-10)
    tired.hold.swing("r", 1.4, .8, 0, 1.8, s.D)
    tired.rider.to(a - .6, .2, o=0)
    down = s.add(later(shideh(950, 836, flip=-1), a - .6))
    down.talk((a, s.D - .3))
    down.walk(a - .4, .8, x=860, pace=.3)
    down.front.hold(a + .3, 96, -180, .5).hold(a + 1.6, 16, -138, .3).hold(a + 2, 60, -160, .2).hold(a + 2.3, 16, -138, .2).hold(a + 2.9, 80, -190, .4)
    down.back.hold(a + .4, -70, -160, .5)
    lord.head.to(a, .5, r=7)
    lord.front.hold(a + 1.8, 116, -96, .5)
    s.cam((0, 120, 60, 1.3), (a - .4, 60, 60, 1.26), (s.D, 0, 60, 1.26))

    # like two elephants
    s = f.shot(3, 0, 2)
    s.add(*desert(hills=[ROCK[4], ROCK[2], ROCK[0]]))
    a = s.at(1)
    s.add(shideh_rides(1420, 780, False, s=.56, flip=-1), friend(1290, 772, s=.78, flip=-1), behzad(150, 780, s=.6))
    lord = s.add(warrior(600, 836))
    bare = s.add(later(warrior(600, 836, False), 1.1, .12))
    lord.hide(1.15, .12)
    aide = s.add(rohham(360, 822, front=(60, -112), back=(48, -108)))
    hat = Node(helmet(0, -2, 1.1) + crown(0, -2, 1.1), 170, -88, o=0, size=1.5)
    aide.hold.add(tray(hat))
    hat.show(1.1, .05).to(1.2, .8, x=0, y=0)
    lord.turn(.05, -1)
    bare.at["sx"] = -1
    lord.front.hold(.3, 26, -228, .5)
    lord.back.hold(.3, -14, -228, .5)
    bare.front.hold(1.2, 104, -150, .5).hold(2, 34, -110, .3)
    bare.turn(2, 1)
    foe = s.add(shideh(1090, 836, flip=-1, front=(50, -124), back=(30, -140)))
    bare.walk(2.3, a - 2.4, x=700, pace=.24)
    foe.walk(2.3, a - 2.4, x=930, pace=.24)
    for p in (bare, foe):
        p.front.hold(a - .7, 90, -140, .4)
        p.back.hold(a - .7, 80, -110, .4)
        p.hide(a - .05, .2)
    one, two = wrestlers(s, 815, 836)
    for w, p in ((one, 0), (two, .5)):
        for n in (w.low, w.over):
            later(n, a - .1, .15)
        w.struggle(a + .1, s.D, p)
    s.add(dustcloud(815, 840, 480, o=0).to(a, .3, o=1))
    s.cam((0, -140, 60, 1.3), (a - .6, 0, 50, 1.22), (s.D, 0, 80, 1.44))

    # lifted and thrown
    s = f.shot(3, 2, 3)
    s.add(*desert("dusk", ("#ecd0a4", "#c79f6c"), hills=[ROCK[4], ROCK[2], ROCK[0]]))
    m = s.D * .3
    one, two = wrestlers(s, 740, 836)
    one.struggle(0, m - .2)
    two.struggle(0, m - .2, .5)
    one.lean(m - .2, -4, .5).hands(m - .1, (70, -270), (10, -270), .7)
    two.to(m - .1, .8, OUT, x=700, y=392, r=-86).hands(m, (60, 20), (90, -60), .5)
    fly = m + 1.35
    two.to(fly, .7, IN, x=1090, y=770, r=70)
    one.lean(fly - .1, 24, .35).hands(fly, (150, -90), (130, -60), .35)
    one.lean(fly + 1, 6, .7).hands(fly + 1, (70, 40), (-60, 40), .8)
    s.add(dustcloud(1090, 826, 460, n=34, o=0).to(fly + .62, .1, o=1).to(fly + 1.5, .8, o=0))
    s.add(Node(wash="#0d0b1a", o=0).to(fly + .45, .3, o=.93).to(s.D - .5, .4, o=.97))
    s.add(Node(None, 1130, 790, glow=[190, "#ffe9a055"], o=0).to(fly + .8, .5, o=1))
    s.add(Node(helmet(0, 0, 1.3), 1010, 660, o=0, size=1.6).to(fly + .5, .1, o=1).to(fly + .6, .5, IN, x=1090, y=800, r=70).to(fly + 1.1, .7, OUT, x=1150, y=790, r=104))
    s.cam((0, -20, 70, 1.36), (m + .8, 0, 30, 1.14), (fly + .8, 90, 50, 1.2), (s.D, 240, 140, 1.44))

    # dust on his head
    s = f.shot(3, 3)
    s.add(*desert("dusk", ("#ecd0a4", "#c79f6c"), bushes=((180, 700, 1), (1440, 716, 1.1))))
    a, b = s.at(1), s.at(2)
    s.add(behzad(190, 776, s=.56), Node(None, 1010, 770, glow=[330, "#ffe9a055"]))
    s.add(fallen(1010, 800, ORANGE, -1, 1.15))
    kneel = s.add(warrior(700, 828, False, seated=True, front=(70, -20), back=(50, -20), s=1.2))
    kneel.lean(.1, 22, .5)
    for t in (.5, 2.1):
        kneel.front.hold(t, 78, -10, .4).hold(t + .5, 20, -210, .5)
        kneel.back.hold(t, 60, -10, .4).hold(t + .55, -6, -208, .5)
        kneel.lean(t, 26, .35).lean(t + .5, 4, .5)
        s.add(Node(None, 700, 575, o=0, dust=dict(n=26, box=[-30, -8, 34, 8], vy=95, sway=16, life=1.1, size=[2, 7], colors=["#a87c4a", "#c79f6c"])).to(t + .95, .1, o=1).to(t + 1.5, .5, o=0))
    kneel.front.hold(a - .3, 76, -80, .6).hold(b, 90, -120, .5)
    kneel.back.hold(a - .3, 24, -90, .6)
    kneel.lean(a - .3, 8, .5)
    kneel.head.to(.3, .5, r=10)
    tears(kneel, .6, s.D)
    kneel.talk((a, b - .3), (b, s.D - .4))
    aide = s.add(rohham(-60, 832, front=(50, -124)))
    aide.walk(b - 1.2, 1.6, x=480, pace=.36)
    aide.hold.add(Node(scenes.ewer(0, 0, 1.1, "#a8396b"), 60, -96, size=1.4))
    sad = s.add(friend(1370, 830, flip=-1, seated=True, front=(20, -140), back=(6, -136)))
    sad.head.at["r"] = 14
    tears(sad, 0, s.D)
    tomb = P("M-86 -84Q-80 -170 0 -200Q80 -170 86 -84Z", "#2b9aa8", INK, 2) + P("M0 -200V-222", "none", GOLD, 5) + tiles(-96, -84, 192, 130, PURPLE, "#c98f28", "#f3e2c2", 22) + rect(-102, -92, 204, 14, "#1a3277", GOLD, 2) + P(archp(-30, 46, 60, 100), "#2a2233", GOLD, 5)
    s.add(thought(1010, 300, Node(tomb, 0, 52, s=.86, size=1.3), t=b + 1.2))
    s.add(petals(1010, 420, 500, 20, o=0).to(b + .6, .8, o=1))
    s.cam((0, -80, 90, 1.5), (a, 20, 80, 1.4), (b, 30, 40, 1.14), (s.D, 40, 40, 1.16))

    # my cypress by the stream
    s = f.shot(4, 0, 3)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#33304a", "#7a4a6a")), depth=.15, size=.3, o=.5), far_hills(more.NIGHT, 430, .35, 25), meadow(650, "#c9b08c", "#8f7a66", step=110))
    s.add(Node(more.tent(1330, 770, 1.35, "#1b3a3a", "#7c1f2c") + more.tent(200, 730, .8, PURPLE, "#a8b0c4"), size=1), flag(1060, 740, 300, "#2a2233", -1))
    a = s.at(1)
    s.add(seat(1010, 742, "#5a1f2b", s=1.16))
    lord = s.add(afrasiab(1010, 698, s=1.18, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    bare = s.add(later(afrasiab(1010, 698, "none", s=1.18, flip=-1, seated=True, front=(54, -194), back=(-52, -194)), 1.6, .15))
    lord.hide(1.65, .15)
    lord.head.to(1.1, .4, r=9)
    s.add(later(Node(crown(0, 0, 1.3), 1006, 484, size=1.7), 1.6, .05).to(1.75, .7, IN, x=890, y=806, r=-110))
    bare.front.shake(1.8, a, 12, .35)
    bare.back.shake(1.8, a, 12, .3)
    bare.hold.swing("r", 4, .7, 0, 1.8, a)
    bare.head.at["r"] = 10
    tears(bare, 1.9, s.D)
    s.add(Node(None, 1005, 520, o=0, dust=dict(n=16, box=[-34, -10, 34, 10], vy=60, sway=30, life=1.6, size=[2, 4], colors=["#ffffff", HOAR])).to(2, .2, o=1).to(a, .5, o=0))
    man = s.add(friend(-120, 836, "none"))
    man.walk(0, .9, x=600, pace=.2)
    low = s.add(later(friend(600, 826, "none", seated=True, front=(60, -60), back=(40, -60)), .9, .15))
    man.hide(.95, .15)
    low.talk((1, 1.8))
    low.lean(1.8, 24, .7)
    tears(low, .5, s.D)
    bare.head.to(a, .5, r=-6)
    bare.talk((a, s.D - .3))
    bare.front.hold(a, 84, -150, .5)
    bare.back.hold(a, -26, -80, .5)
    vision = Node(P(cr([(-130, 84), (-60, 66), (10, 88), (80, 68), (140, 84), (140, 104), (-130, 104)], True), "#8fb0cf", "#4b5f74", 1.6) + cypress(0, 82, 170), size=1.2)
    s.add(thought(690, 300, vision, t=a, s=.95))
    s.cam((0, -40, 50, 1.16), (1.6, 60, 60, 1.28), (s.D, 20, 50, 1.2))

    # dark clouds
    s = f.shot(4, 3, 4)
    s.add(sky("storm"), *[drift(110 + i % 2 * 80, 1.5, i * 420 - 60, 34, (-1) ** i, c="#59657f", c2="#2b3448") for i in range(4)], far_hills(more.NIGHT, 440, .35, 15), meadow(620, "#a99a7c", "#7a6a55", step=120))
    for side in (1, -1):
        s.add(flag(800 - side * 560, 690, 230, BANNERS[side < 0][1], side), flag(800 - side * 380, 680, 220, BANNERS[side < 0][0], side, seed=2))
        for i in range(8):
            h = s.add(champion(side, i, 800 - side * (760 - i % 4 * 130 + i // 4 * 40), 700 + i // 4 * 120, s=.46 + i // 4 * .16))
            h.front.hand.add(blade(165))
            h.front.hold(0, 60, -236, .01).shake(.2, s.D, 24, .6 + i * .03)
            h.gallop(0, 1.3 + i * .08, x=h.at["x"] + side * (210 + i // 4 * 60))
            h.hold.swing("r", 3, .8, i * .2, 1.5, s.D)
    for i in range(16):
        x = 200 + i * 80
        s.add(arrow(.7 + i * .17, x, 380, x + (-1) ** i * 330, 700, .6, False, 24, .8))
    s.add(dustcloud(800, 850, 1400, "#c9b08c77", 50))
    s.wash("#1b2030", (0, .1), (s.D, .36))
    s.cam((0, 0, 30, 1.08), (s.D, 0, 50, 1.22))

    # over the river by night
    s = f.shot(4, 4, 4.55)
    s.add(sky("night"), twinkle(), moonlight(1200, 170), far_hills(more.NIGHT, 430, .35, 35), meadow(600, "#6f8f8c", "#47665f"))
    lord = afrasiab_rides(500, 836, beard=HOAR)
    lord.step(0, s.D + .3, x=1000, period=.8)
    lord.head.to(.6, .5, r=9)
    band = [champion(-1, i, 90 + i * 220, 756 + i % 2 * 20, s=.52, flip=1) for i in range(5)]
    for h in band:
        h.step(0, s.D + .3, x=h.at["x"] + 420, period=.85)
    s.add(water(640, 150, "#3f6a9c", "#24446f", depth=1), *band, water(728, 110, "#3a6294", "#1f3f6a", depth=1), lord, water(792, 260, "#34598a", "#1b365e", depth=1))
    s.cam((0, -60, 30, 1.12), (s.D, 60, 40, 1.2))

    # empty tents
    s = f.shot(4, 4.55)
    s.add(sky("dawn"), sun(1230, 280), far_hills([ROCK[2], ROCK[0]], 430, .35, 45), meadow(640, *DUNES, step=110))
    s.add(Node(more.tent(1240, 780, 1.4, "#1b3a3a", "#7c1f2c") + more.tent(860, 730, .9, PURPLE, "#a8b0c4") + more.tent(600, 700, .6, "#3f5a8a", "#e39f8f"), size=1))
    s.add(Node(P("M0 0V-250", "none", INK, 7) + P("M0 0V-250", "none", "#7a4a2a", 5), 1010, 800, r=24, size=1.1), Node(helmet(0, 0, 1.1), 1060, 816, r=100, size=1.3), shield("#7a559c", x=760, y=812))
    s.add(Node(None, 920, 806, dust=dict(n=16, box=[-12, -4, 12, 4], vx=20, vy=-60, sway=22, life=2.6, size=[6, 20], colors=["#8a879466"])))
    lord = s.add(warrior(120, 836))
    lord.walk(0, 1.3, x=480, pace=.34)
    lord.head.swing("r", 7, 1.1, 0, 1.2, s.D)
    lord.front.hold(1.4, 88, -160, .4)
    for i in range(2):
        s.add(foot(1, i, -20 - i * 120, 812, s=1)).walk(0, 1.4, x=330 - i * 120, pace=.34)
    s.cam((0, -60, 40, 1.12), (s.D, 30, 50, 1.2))

    garden = lambda: trees(("cypress", 640, 700, 260), ("blossom", 780, 706, 230), ("blossom", 1470, 716, 300), ("cypress", 1560, 700, 300), depth=.85)
    # a city like paradise
    s = f.shot(5, 0, 1)
    s.add(sky("day"), sun(260, 170), drift(160, 1, 900, 10), far_hills(None, 420, .3, 5), gang(1130, 640, .86, depth=.8), garden(), meadow(660), water(716, 66, depth=.95))
    s.add(petals(1100, 340, 1100, 22), extra(more.goat(0, 0), 1330, 706, .5))
    lord = s.add(behzad(-160, 846, True, robe="#f0c25a", trousers=BLUE, beard="#241914", motif=BLUE, s=.76))
    lord.step(0, 3.2, x=420)
    lord.head.to(3, .5, r=-7)
    for i in range(3):
        h = s.add(knight(-360 - i * 150, 830 - i % 2 * 14, i, s=.62))
        h.front.hand.add(spear(200))
        h.step(0, 3.4, x=h.at["x"] + 560)
    s.cam((0, 130, 0, 1.2), (s.D, 0, 20, 1.08))

    # wine and harps
    s = f.shot(5, 1, 2)
    s.add(*hall(560, a="#1b3a3a", b="#c4382f", bg="#e6d3b4", night=True), rug(800, 640, 1100, 210, "#1b3a3a", "#7c1f2c"), seat(800, 742, "#5a1f2b", s=1.18))
    lord = s.add(afrasiab(800, 698, s=1.18, seated=True, front=(60, -110)))
    glass = cup()
    lord.front.hand.add(glass)
    lord.front.hold(.4, 34, -156, .6).hold(1.9, 70, -110, .6).hold(3.4, 80, -190, .6)
    level(lord, glass, (0, .01), (.4, .6), (1.9, .6), (3.4, .6))
    lord.head.swing("r", 5, 1.6)
    for i, (x, flip) in enumerate(((430, 1), (1170, -1))):
        g = s.add(lady(x, 830, 1 + i * 3, s=1.12, flip=flip, seated=True, front=(92, -66), back=(60, -54)))
        g.hold.kids.insert(3, Node(more.harp(0, 0, .93), 82, -62, size=1.5))
        play(g, 0, s.D)
        g.hold.swing("r", 2, 1.8, i * .5)
    s.add(extra(scenes.fruit(0, 0), 990, 826, 1.2), extra(scenes.ewer(0, 0), 620, 830, 1.1), candle(250, 690), candle(1350, 690))
    s.cam((0, 0, 50, 1.16), (s.D, 0, 60, 1.36))

    # Jahn at the gate
    s = f.shot(5, 2, 5)
    s.add(sky("gold"), drift(160, 1, 300, 10), far_hills([ROCK[4], ROCK[2]], 420, .3, 15), gang(1190, 706, 1.05), meadow(700, "#d5d6a0", "#a3a56c", depth=1))
    a, b = s.at(1), s.at(2)
    s.add(Node(P(archp(-46, 0, 92, 136), lg("#120d1c", "#4a3552"), GOLD, 5), 1190, 706, size=1.2, o=0).to(.1, .3, o=1).to(s.D - 1.1, .5, o=0))
    s.add(flag(110, 760, 290, RED))
    for i in range(2):
        s.add(foot(1, i, 60 + i * 120, 806 + i * 16, s=1))
    lord = s.add(khosrow(470, 836, **STAND))
    son = s.add(jahn(1190, 716, s=.7, o=0).show(.2, .4))
    son.walk(.5, 1.6, x=820, y=836, s=1.12, pace=.36)
    son.at["sx"] = -1
    box = s.add(later(pile(1190, 716, .5), .5, .3))
    box.to(.8, 1.7, LINEAR, x=1010, y=820, s=.8)
    porter = foot(-1, 0, 1230, 716, s=.7, o=0).show(.4, .4)
    porter.walk(.8, 1.7, x=1130, y=826, s=1.04, pace=.36)
    s.nodes.insert(s.nodes.index(box), porter)
    porter.front.hold(.5, 90, -60, .3).hold(2.7, 34, -108, .5)
    son.talk((2.2, a - .4))
    son.lean(2, 12, .4).lean(2.7, 0, .4)
    son.front.hold(2.8, 80, -140, .5).hold(a, 34, -108, .5)
    son.back.hold(2.9, -90, -120, .5).hold(a, -28, -102, .5)
    lord.front.hold(a - .9, 88, -120, .4).shake(a - .5, a + .1, 20, .5)
    gift = Node(crown(0, 0, 1.25), 0, 4, size=1.6)
    lord.front.hand.add(later(gift, a, .2))
    lord.walk(a + .2, .8, x=650, pace=.36)
    lord.front.hold(a + .3, 70, -150, .4).hold(a + 1, 104, -212, .5)
    for t, d in ((a, .3), (a + .3, .4), (a + 1, .5)):
        aim(lord.front, gift, t, 0, d)
    son.lean(a + 1, 14, .4).lean(a + 1.9, 0, .4)
    gift.hide(a + 1.6, .1)
    worn = Node(crown(0, 0, 1.15), 3, -50, size=1.5)
    son.head.add(later(worn, a + 1.55, .1))
    lord.front.hold(a + 1.8, 96, -160, .4)
    son.turn(b - .8, 1)
    son.walk(b - .5, s.D - b - .5, x=1190, y=716, s=.7, pace=.36)
    son.hide(s.D - 1.2, .3)
    porter.turn(b - .7, 1)
    porter.walk(b - .4, s.D - b - 1, x=1200, y=716, s=.7, pace=.36)
    porter.hide(s.D - 1.7, .3)
    box.to(b - .4, s.D - b - 1, LINEAR, x=1190, y=716, s=.5)
    box.hide(s.D - 1.7, .3)
    lord.talk((b, s.D - .4))
    sword = blade(0, 1.15)
    lord.front.hand.add(later(sword, b + .6, .1))
    lord.front.hold(b + .3, 34, -96, .3).hold(b + .9, 60, -240, .5)
    aim(lord.front, sword, b + .3, 60, .3)
    aim(lord.front, sword, b + .9, 14, .5)
    s.cam((0, 180, 30, 1.2), (2.2, 20, 50, 1.2), (b, 0, 50, 1.22), (s.D, -40, 40, 1.2))

    # the army before the walls
    s = f.shot(5, 5)
    s.add(sky("red"), drift(150, 1.1, 300, 14, c="#e8b79a", c2="#8a4a3a"), far_hills(more.NIGHT, 430, .3, 25), gang(800, 640, .9, depth=.85), afrasiab(800, 372, s=.4, depth=.85), meadow(650, "#cf9f6c", "#8f6448", step=130))
    for i, x in enumerate((90, 300, 1300, 1510)):
        s.add(flag(x, 720, 300, BANNERS[0][i % 2], 1 if i < 2 else -1, seed=i))
    for row in range(3):
        for i in range(9 - row):
            x = 800 + (i - (8 - row) / 2) * (150 + row * 34)
            p = s.add(foot(1, i + row, x, 740 + row * 62 + 60, s=.66 + row * .16, flip=1 if x < 800 else -1))
            p.front.hand.add(spear(220))
            p.front.hold(0, 40, -124, .01)
            aim(p.front, p.front.hand.kids[0], 0, 0, .01)
            p.to(0, 1.4, OUT, y=740 + row * 62)
    ride = s.add(behzad(700, 930, True, robe="#f0c25a", trousers=BLUE, beard="#241914", motif=BLUE, s=.78))
    ride.to(0, 1.2, OUT, y=850)
    sword = blade(0, 1.15)
    ride.front.hand.add(sword)
    ride.front.hold(0, 60, -200, .01).hold(1.6, 60, -246, .4)
    aim(ride.front, sword, 0, 20, .01)
    aim(ride.front, sword, 1.6, 10, .4)
    ride.rear(1.9, -16, .4, .5)
    s.cam((0, 0, 60, 1.3), (s.D, 0, 20, 1.08))
    return f
