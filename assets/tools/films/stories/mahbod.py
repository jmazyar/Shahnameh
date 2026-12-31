"""Mahbod, the honest minister, and the poisoned milk."""
import episodes
from bozorgmehr import anushirvan
from cast import *
from sets import *
from stage import Film

HANDS = {"front": (30, -108), "back": (-26, -104)}


def bare(x, y, **k):
    """Anushirvan without his crown."""
    return Person(x, y, "#2b4fa0", "#c98f28", "none", "#4a3626", **{"s": 1.16, "motif": "#f0d078", **k})


def mahbod(x, y, **k):
    return Person(x, y, "#fbf0dc", "#1f6f78", "turban", "#8d8478", **{"s": 1.14, "hatc": "#c98f28", "motif": "#c98f28", "sash": "#a8396b", **HANDS, **k})


def wife(x, y, **k):
    return Person(x, y, "#2f7a56", "#e6bf73", "veil", female=True, **{"s": 1.08, "hatc": "#f7f3ea", "motif": "#fbf0dc", "step": 14, **HANDS, **k})


def son(x, y, n=0, **k):
    robe, coat, hat = (("#2f7a56", "#f0c25a", "#c4382f"), ("#a8396b", "#fbf6ea", "#1f6f78"))[n]
    return Person(x, y, robe, coat, "cap", None, **{"s": 1.1, "hatc": hat, "motif": "#c98f28", **HANDS, **k})


def zarvan(x, y, **k):
    return Person(x, y, "#5b6b3a", "#7a1f2a", "turban", "#f7f3ea", **{"s": 1.12, **HANDS, **k})


def sorcerer(x, y, **k):
    return Person(x, y, "#33304a", "#6b5a7a", "cap", "#4a3a34", **{"s": 1.12, "hatc": more.DK, "motif": "#a99bc0", "skin": "#d8c3a5", **HANDS, **k})


def kin(x, y, n=0, **k):
    """The girl (0) and the three men who are left of Mahbod's family."""
    if n == 0:
        return Person(x, y, "#e39f8f", None, "veil", female=True, **{"s": .9, "hatc": "#9cc7a6", "motif": "#fbf0dc", "step": 14, **HANDS, **k})
    robe, hat, beard = (("#8a7a5a", "turban", "#8d8478"), ("#5d8a78", "cap", "#4a3626"), ("#a86f4a", "cap", None))[n - 1]
    return Person(x, y, robe, None, hat, beard, **{"s": 1.08, "hatc": "#e6bf73", "motif": "#e6cfa6", **HANDS, **k})


def bowl(c="#fffdf6", s=1, **k):
    """A bowl with jewels; c is the colour of what is in it."""
    o = P("M-30 -24Q-26 8 0 10Q26 8 30 -24Z", "#d9a93a", INK, 1.5) + f'<ellipse cx="0" cy="-24" rx="30" ry="8" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
    return Node(o + "".join(C(x, -7 - abs(x) * .2, 3.4, j, INK, .8) for x, j in ((-15, "#c4382f"), (0, "#2b4fa0"), (15, "#c4382f"))), s=s, size=2 * s, **k)


class Tray(Node):
    """The golden tray with honey, milk and rose water; .cloth covers it."""

    def __init__(self, x, y, s=.8, covered=True, **k):
        super().__init__(P("M-112 0H112Q100 22 0 24Q-100 22 -112 0Z", GOLD, INK, 1.8) + "".join(C(-84 + i * 24, 9, 3.4, ("#c4382f", "#2b4fa0", "#2f7a56")[i % 3], INK, .8) for i in range(8)), x, y, s=s, size=2, **k)
        side = [bowl("#d98a1f", .9), bowl("#f3a9c0", .9)]
        for b, X in zip(side, (-66, 66)):
            b.at.update(x=X, y=-5)
        self.milk = bowl(s=1.15)
        self.milk.at.update(x=0, y=-5)
        self.cloth = Node(G(cover(), ""), size=2, o=1 if covered else 0)
        self.add(*side, self.milk, self.cloth)


def cover():
    d = "M-100 2C-98 -34 -82 -50 -62 -50C-44 -50 -36 -36 -30 -32C-26 -58 -14 -68 0 -68C14 -68 26 -58 30 -32C36 -36 44 -50 62 -50C82 -50 98 -34 100 2C84 10 74 -2 58 4C40 12 28 0 0 6C-28 0 -40 12 -58 4C-74 -2 -84 10 -100 2Z"
    return cloth(d, "#f3cf62", "#a8562a", 20) + P("M-30 -30Q-34 -14 -40 2M30 -30Q34 -14 40 2", "none", "#a8562a", 2) + C(0, -70, 6, "#c4382f", INK, 1)


def bearers(s, x, y):
    """The two sons with the tray between them; x is the middle of it."""
    a, b = son(x - 128, y, front=(42, -112), back=(24, -108)), son(x + 128, y, 1, front=(34, -110), back=(-42, -112))
    t = Tray(x, y - 124)
    s.add(b, a, t)
    return a, b, t


def carry(three, t, dur, x):
    a, b, tray = three
    a.walk(t, dur, x=x - 128)
    b.walk(t, dur, x=x + 128)
    tray.to(t, dur, LINEAR, x=x)
    tray.swing("y", 2.5, .62, 0, t, t + dur)


def tamgha(c="#6b2a1c", **k):
    """The brand of Mahbod's house."""
    o = C(0, 0, 22, "none", c, 6) + P("M0 22V46M-18 46H18M-20 -34Q0 -14 20 -34", "none", c, 6) + C(0, 0, 5, c)
    return Node(o, size=2, **k)


def eye(**k):
    d = "M-70 0Q0 -58 70 0Q0 50 -70 0Z"
    return Node(P(d, "#fbf6ea", INK, 3) + clip(d, C(0, -4, 27, "#6fa03a", INK, 2) + C(0, -4, 12, "#111") + C(8, -12, 5, "#fff")) + P("M-78 -26Q0 -84 78 -26", "none", INK, 7), size=1.5, **k)


def spell(t, s=1, x=0, y=0):
    """A look that turns white milk into green poison."""
    white, green = bowl(s=1.7), bowl("#7fb03a", 1.7, o=0)
    for b in (white, green):
        b.at.update(y=84)
    look = Node(P("M-14 0H14L46 56H-46Z", "#9fd04a66", "none", 0), 0, 8, o=0, size=1)
    white.to(t + .7, .6, o=0)
    return Node(None, x, y, s=s, kids=[white, green.to(t + .7, .6, o=1), look.to(t, .4, o=1), eye(y=-34, s=.9).swing("sy", .06, 1.7)])


def mansion(ruin=False):
    """Mahbod's house, 520 wide, with his brand over the door."""
    o = more.castle(0, 0, 520, 330, "#2f7a56", "#d9762b", win=((50, -90, 90, 130, ""), (380, -90, 90, 130, "")), door=False, top="#1f6f78")
    o += P(archp(200, 0, 120, 200), "#7a3b22", GOLD, 6) + C(260, -245, 34, "#f6e7cc", GOLD, 4) + G(tamgha().art, "translate(260 -249) scale(.62)")
    if ruin:
        o = clip("M-30 4V-150L10 -190L50 -120L110 -160L150 -80L215 -110L250 -60L330 -96L372 -170L430 -130L470 -230L520 -210L546 -140V4Z", o)
        o += "".join(lump(x, y, w, w * .55, ("#e2bf8c", "#c98f5a", "#7a4a2a")) for x, y, w in ((-10, 8, 90), (80, 14, 120), (190, 10, 100), (290, 18, 130), (400, 10, 110), (500, 12, 90)))
    return o


def tear(p, t):
    drop = P("M0 -6Q5 2 0 6Q-5 2 0 -6Z", "#bfe0f0", "#4b7fa0", .8)
    p.head.add(Node(drop, 9, -20, o=0, size=2).to(t, .3, o=1).to(t + .3, 1.2, IN, y=8).to(t + 1.4, .3, o=0))


def film():
    f = Film("mahbod", "#5a2a52")
    court, dark = hall(560, a="#d9762b", b="#2f7a56"), hall(560, a="#d9762b", b="#2f7a56", night=True)
    carpet_ = rug(800, 640, 1080, 220, "#1a3277", "#5a2a52")
    throne = lambda x, s=1.2: seat(x, 742, "#14504f", s=s)
    hills = far_hills([ROCK[4], ROCK[0], ROCK[2]], 440, .35, 12)

    # an honest minister
    s = f.shot(0, 0, 1)
    s.add(*court, carpet_, throne(1010))
    ruler = s.add(anushirvan(1010, 697, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(mahbod(330, 830))
    man.walk(0, 1.3, x=680, pace=.42)
    man.lean(1.4, 14, .5).lean(2.3, 0, .5)
    ruler.front.hold(1.2, 96, -136, .6)
    ruler.talk((1.3, s.D - .2))
    s.cam((0, -40, 50, 1.2), (s.D, 40, 50, 1.34))

    # the king's food is cooked in his house
    s = f.shot(0, 1, 2)
    s.add(*hall(560, wall="plain", bg="#ecd8b0", arch=None, windows=(1130,)), rug(760, 670, 1000, 180, "#8a5a3c", "#2f5a3a"))
    stove = rect(-90, -110, 180, 110, "#c98f5a", INK, 2) + P(archp(-44, 0, 88, 84), "#2a1a16", INK, 2) + rect(-100, -122, 200, 16, "#e2bf8c", INK, 1.6)
    s.add(Node(stove, 330, 800, size=1.2), fire(330, 794, 54, 66, 5, 3, 26), Node(P("M-56 -60H56Q60 0 30 6H-30Q-60 0 -56 -60Z", "#a8562a", INK, 2) + P("M-62 -62H62", "none", GOLD, 7), 330, 676, size=1.3))
    s.add(Node(None, 330, 600, dust=dict(n=16, box=[-30, -6, 30, 10], vx=8, vy=-46, sway=16, life=2.4, size=[8, 20], colors=["#ffffff66"])))
    mother = s.add(wife(620, 806, front=(58, -104), back=(44, -96)))
    boys = [s.add(son(1010, 822, 0, flip=-1)), s.add(son(1150, 830, 1, flip=-1))]
    s.add(Node(rect(-150, -18, 300, 20, "#a8562a", INK, 1.8) + P("M-128 2V74M128 2V74", "none", INK, 13) + P("M-128 2V74M128 2V74", "none", "#7a4a2a", 9), 780, 764, size=1.2))
    food = s.add(Tray(780, 728, .92))
    food.cloth.at.update(y=-150, o=0)
    food.milk.at.update(y=-90, o=0)
    food.milk.to(.5, .2, o=1).to(.7, .6, y=-5)
    mother.front.hold(.4, 86, -140, .3).hold(.8, 84, -108, .5).hold(s.D * .42, 90, -170, .5).hold(s.D * .62, 84, -110, .6)
    mother.back.hold(s.D * .42, 60, -165, .5).hold(s.D * .62, 50, -104, .6)
    mother.head.at["r"] = 8
    food.cloth.to(s.D * .5, .3, o=1).to(s.D * .62, .7, y=0)
    for i, p in enumerate(boys):
        p.front.hold(s.D * .7 + i * .2, 66, -122, .6)
        p.nod(1 + i * .5, 8, .4)
    s.cam((0, -130, 60, 1.24), (s.D, 0, 70, 1.4))

    # a golden tray, and envy
    s = f.shot(0, 2)
    a = s.at(1)
    s.add(*court, carpet_, throne(1270))
    ruler = s.add(anushirvan(1270, 697, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    ruler.front.hold(a - 1.4, 96, -130, .6)
    envy = [s.add(noble(x, 768, n, s=1.02)) for x, n in ((470, 1), (600, 3), (730, 5))]
    three = bearers(s, -130, 836)
    carry(three, 0, a, 960)
    old = s.add(zarvan(300, 826))
    s.add(curtain(50, h=690))
    for i, p in enumerate(envy):
        p.at["sx"] = -1
        p.turn(a * (.42 + i * .1), 1)
        p.front.hold(a + i * .25, 34, -144, .5)
        p.head.swing("r", 5, 1.1, i * .3, a, s.D)
    envy[1].turn(a + .3, -1)
    envy[1].talk((a + .5, s.D - .3))
    old.head.to(a * .5, .5, r=5)
    old.front.hold(a, 56, -118, .4).shake(a + .3, s.D, 12, .4)
    old.back.hold(a, 40, -112, .4)
    s.cam((0, -130, 50, 1.16), (a, 60, 50, 1.16), (s.D, -300, 60, 1.52))

    # the plan
    s = f.shot(1, 0, 4)
    a, b, c = (s.at(i) for i in range(1, 4))
    s.add(*hall(560, a="#5a2a52", b="#1f6f78", bg="#cdbb9a", arch=None, windows=(800,), night=True), rug(800, 660, 900, 190, "#5a1f2b", "#33304a"), candle(800, 760, 1.25))
    s.add(Node(wash="#0d0b2a", o=.16))
    old = s.add(zarvan(540, 830))
    mage = s.add(sorcerer(1500, 830, flip=-1))
    mage.walk(0, 1.8, x=1040, pace=.45)
    old.front.hold(.8, 84, -130, .5).hold(1.8, 34, -108, .5)
    old.talk((a, b - .2))
    old.front.hold(a, 76, -146, .5)
    old.lean(a, 7, .5)
    s.add(thought(560, 262, Node(None, kids=[portrait("turban", "#8d8478", hatc="#c98f28", s=1.05), Node(P(rib([(-22, 70), (0, 76), (24, 70)], [15, 17, 15]), "#1f6f78", GOLD, 2), size=1.2)]), t=a + .3, s=.9).to(b, .5, o=0))
    mage.talk((b, s.D - .3))
    mage.front.hold(b, 60, -130, .5).hold(c + 1.6, 86, -150, .5)
    mage.back.hold(b + .2, -64, -134, .5)
    s.add(thought(1040, 256, spell(c + 2.4, .86), t=c + .1, s=.95))
    old.nod(c + 2.2, 9, .4)
    old.front.hold(c + 3, 40, -140, .5)
    old.back.hold(c + 3, 26, -136, .5)
    s.cam((0, 40, 40, 1.16), (b, 0, 40, 1.22), (s.D, 60, 30, 1.3))

    # one look
    s = f.shot(1, 4)
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    s.add(*court, carpet_)
    old = s.add(zarvan(1040, 780, flip=-1, s=1.08))
    three = bearers(s, 0, 836)
    elder, younger, food = three
    carry(three, 0, a - .1, 700)
    beam = s.add(Node(P("M1218 588L640 664V712L1218 596Z", lg("#b6e05a88", "#7fb03a66"), "none", 0), o=0, size=.8))
    mage = s.add(sorcerer(1270, 836, flip=-1, front=(20, -110)))
    s.add(curtain(1560, -1, h=690))
    old.talk((a, d - .2))
    old.front.hold(a, 40, -146, .4).hold(c, 88, -130, .5)
    old.head.swing("r", 5, .5, 0, b, c)
    old.hold.swing("y", -3, .4, 0, b, c)
    old.walk(d + .9, .9, x=900, pace=.45)
    old.lean(d + 1.5, 9, .5)
    younger.front.hold(c + .2, -30, -140, .5)
    food.cloth.to(d, .5, y=-86).to(d + .5, .9, x=-270, y=-64).to(d + 1.1, .4, o=0)
    younger.turn(d + .45, -1)
    younger.front.hold(d, -16, -170, .4).hold(d + .6, 56, -140, .5)
    younger.walk(d + .5, 1.1, x=400, y=800, pace=.4)
    younger.turn(d + 1.7, 1)
    younger.front.hold(d + 1.7, 30, -108, .5)
    mage.walk(d + .2, .9, x=1205, pace=.45)
    mage.front.hold(e, 62, -146, .4)
    mage.lean(e, 5, .5)
    s.add(Node(None, 1190, 585, glow=[70, "#b6e05aaa"], o=0).to(e + .2, .4, o=1).to(e + 2.8, .6, o=0))
    beam.to(e + .3, .4, o=1).to(e + 2.8, .6, o=0)
    food.milk.add(bowl("#7fb03a", o=0).to(e + .9, 1.1, o=1), Node(None, 0, -26, glow=[70, "#a6e04aaa"], o=0).to(e + .8, .8, o=1).swing("s", .15, .8), Node(None, 0, -28, o=0, dust=dict(n=14, box=[-20, -6, 20, 4], vx=4, vy=-40, sway=14, life=1.5, size=[3, 9], colors=["#8fc04a77"])).to(e + 1.2, .6, o=1))
    s.cam((0, -130, 50, 1.16), (a, 0, 50, 1.2), (e, 60, 90, 1.36), (e + 1.2, 20, 130, 1.6), (s.D, -90, 180, 2))

    # they drink without fear
    s = f.shot(2, 0, 6)
    a, b, c, d, e = (s.at(i) for i in range(1, 6))
    s.add(*court, carpet_, throne(1210))
    ruler = s.add(anushirvan(1210, 697, flip=-1, seated=True, front=(80, -96), back=(-54, -70)))
    elder, younger = s.add(son(560, 806)), s.add(son(740, 830, 1))
    s.add(Node(rect(-120, -16, 240, 18, "#a8562a", INK, 1.8) + P("M-100 2V52M100 2V52", "none", INK, 12) + P("M-100 2V52M100 2V52", "none", "#7a4a2a", 8), 940, 766, size=1.2))
    food = s.add(Tray(940, 730, .86, covered=False))
    food.milk.add(bowl("#a9c86a"))
    old = s.add(zarvan(-160, 836))
    old.walk(0, a + .1, x=370, pace=.3)
    old.lean(0, 9, .3)
    old.talk((a, d - .2))
    old.front.hold(.4, 92, -150, .4).shake(a, d - .3, 10, .4).hold(d, 34, -108, .5)
    old.back.hold(a, 60, -176, .4).hold(d, -26, -104, .5)
    ruler.front.hold(a, 40, -130, .3)
    ruler.head.to(a, .3, r=-7).to(d, .5, r=4)
    for i, p in enumerate((elder, younger)):
        p.turn(a + .2 + i * .15, -1)
        p.turn(d + .1 + i * .15, 1)
        p.head.to(d + .3, .5, r=-4)
        p.front.hold(d + .7, 58, -124, .4).hold(d + 1.8, 34, -112, .4)  # the sleeves
        p.back.hold(d + .7, 34, -132, .4).hold(d + 1.1, 52, -126, .5).hold(d + 1.8, -26, -104, .4)
    drink = e - .9
    food.milk.to(drink, .05, o=0)
    younger.front.hold(drink - .4, 94, -90, .4).hold(drink, 34, -204, .6).hold(drink + 1.5, 40, -120, .5)
    cup = bowl("#a9c86a", .8, o=0)
    cup.at.update(x=94, y=-86)
    younger.hold.add(cup.to(drink, .05, o=1).to(drink + .02, .6, x=38, y=-196, r=-24).to(drink + 1.4, .3, r=0, y=-120, x=20).to(drink + 1.75, .05, o=0))
    younger.head.to(drink + .5, .4, r=-9).to(drink + 1.5, .3, r=0)
    other = bowl("#a9c86a", .8, o=0)
    other.at.update(x=170, y=-126)
    t = drink + 1.7
    elder.front.hold(t - .5, 92, -124, .4).hold(t + .1, 34, -204, .5).hold(t + 1.2, 40, -120, .4)
    elder.hold.add(other.to(t, .05, o=1).to(t + .1, .5, x=38, y=-196, r=-24).to(t + 1.2, .4, x=70, y=-90, r=30).to(t + 1.5, .3, o=0))
    elder.head.to(t + .4, .4, r=-9).to(t + 1.2, .3, r=8)
    old.walk(t, .8, x=190, pace=.4)
    fall = s.D - 1.9
    for p, r in ((elder, -86), (younger, -86)):
        p.head.shut(fall + .1)
        p.head.to(fall, .4, r=10)
        p.to(fall + (.25 if p is elder else 0), 1.1, IN, r=r)
    younger.to(fall, 1, y=812)
    elder.to(fall, 1, y=770)
    ruler.front.hold(fall + .5, 30, -190, .5)
    ruler.back.hold(fall + .5, -60, -130, .5)
    s.wash("#120a24", (0, 0), (fall + .2, 0), (s.D, .72))
    s.cam((0, -140, 50, 1.16), (a, -30, 50, 1.14), (d, 60, 50, 1.2), (fall, 60, 50, 1.26), (s.D, 210, 40, 1.4))

    # the house of Mahbod
    s = f.shot(2, 6)
    a = s.at(1)
    s.add(sky("red"), drift(170, 1, 300, 12, c="#e9b89a", c2="#8a3a2c"), hills, meadow(660, "#c9b98a", "#a08a5a"), trees(("cypress", 1450, 740, 380)))
    whole, ruin = Node(mansion(), 640, 750, size=1), Node(mansion(True), 640, 750, size=1, o=0)
    crash = a * .5
    s.add(ruin.to(crash + .5, .4, o=1), whole.swing("x", 4, .16, 0, crash - 1, crash + .9).to(crash, 1.1, IN, sy=.3).to(crash + .5, .5, o=0))
    man, lady_ = s.add(mahbod(850, 822, s=1.06, flip=-1)), s.add(wife(960, 822, s=1.02, flip=-1))
    man.back.hold(.4, -52, -104, .5)
    lady_.front.hold(.4, 44, -108, .5)
    man.head.to(1, .5, r=9)
    lady_.head.to(1, .5, r=12)
    for i, x in enumerate((-60, -190, -320)):
        p = s.add(soldier(x, 830 - i * 12, 0, s=1.08))
        p.front.hand.add(spear(210))
        p.walk(0, crash - .6, x=x + 600, pace=.4)
    s.add(dustcloud(880, 760, 760, "#cdb08c", 90, o=0).to(crash - .3, .5, o=1).to(crash + 2.4, 1, o=.25))
    s.add(Node(None, 890, 720, o=0, dust=dict(n=130, box=[-330, -160, 330, 110], vx=12, vy=-20, sway=20, life=1.6, size=[26, 60], colors=["#c9ab86cc", "#b3946fcc"])).to(crash - .4, .5, o=1).to(crash + 1.3, 1.1, o=0))
    for p in (man, lady_):
        p.hide(crash + .3, .3)
    left = Node(G(turban(0, 0, 1.2, c2="#c98f28"), "rotate(-24)"), 850, 818, o=0, size=1.6)
    s.add(left.show(crash + .5, .3), Node(cloth(cr([(-60, 8), (-40, -14), (0, -8), (40, -18), (66, 6), (10, 14)], True), "#f7f3ea", "#e6bf73", 16), 950, 814, o=0, size=1.4).show(crash + .5, .3))
    old = s.add(zarvan(1660, 836, flip=-1, s=1.2))
    old.walk(a - 1.6, 1.4, x=1230, pace=.45)
    old.front.hold(a - .2, 44, -128, .3).shake(a, s.D, 10, .3)
    old.back.hold(a - .2, 30, -122, .3).shake(a, s.D, 10, .3)
    old.talk((a, s.D - .1))
    old.hold.swing("y", -4, .36, 0, a, s.D)
    s.cam((0, -60, 50, 1.14), (crash, 40, 50, 1.2), (a - .8, 70, 60, 1.24), (s.D, 230, 50, 1.44))

    # the brand
    s = f.shot(3, 0, 5)
    a, b, c, d = (s.at(i) for i in range(1, 5))
    s.add(sky("dawn"), sun(330, 180), drift(170, 1, 700, 10), hills, meadow(650), trees(("blossom", 1430, 770, 470), ("cypress", 110, 750, 360)))
    steeds = [Horse(1560, 800, .74, -1, "#8a5a3c", "#2b4fa0", "#3b2016"), Horse(2060, 800, .78, -1, "#f3ece0", "#1f6f78", "#b9ada0"), Horse(2560, 800, .74, -1, "#2b2630", "#c4382f")]
    stop = a + 1.5
    for i, h in enumerate(steeds):
        s.add(h)
        h.step(0, stop, x=(60, 920, 1440)[i], period=.9)
    brand = steeds[1].hold.add(tamgha(x=-122, y=0, s=.72)).kids[-1]
    brand.add(Node(None, glow=[70, "#ffd96a"], o=0).to(stop, .5, o=.9).swing("s", .14, 1.2))
    ruler = s.add(anushirvan(560, 832, s=1.16))
    ruler.front.hold(stop, 108, -118, .6).hold(b, 24, -196, .7).hold(c, 60, -130, .6)
    ruler.lean(stop, 7, .5).lean(b, 0, .6)
    ruler.head.to(b, .6, r=13).to(c, .6, r=3)
    for t in (b + .2, c + .4, d + .6):
        tear(ruler, t)
    ruler.talk((c, s.D - .4))
    s.add(thought(560, 256, Node(None, kids=[portrait("cap", None, hatc="#c4382f", s=.84, x=-104), portrait("cap", None, hatc="#1f6f78", s=.84, x=104), portrait("turban", "#8d8478", hatc="#c98f28", s=1.05)]), t=c - .3, s=.95))
    ruler.front.hold(d, 84, -150, .5)
    s.cam((0, 60, 50, 1.14), (stop, 40, 50, 1.2), (b, 40, 70, 1.4), (c, -60, 30, 1.26), (s.D, -90, 30, 1.34))

    # on the road
    s = f.shot(3, 5)
    a, b = s.at(1), s.at(2)
    s.add(sky("day"), sun(1300, 170), drift(160, 1, 300, 14), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 22).to(0, s.D, LINEAR, x=-60), meadow(650, *SAND, step=88))
    s.add(trees(("cypress", 1000, 740, 330), ("blossom", 1560, 750, 400), ("cypress", 120, 740, 330)).to(0, s.D, LINEAR, x=-260))
    men = [Horse(x, 770, .62, 1, col, c, mane, robe=r, trousers="#2b4fa0", hat="turban", beard=q, hatc="#c98f28") for x, col, c, mane, r, q in ((170, "#8a5a3c", "#2f7a56", "#3b2016", "#d9762b", None), (690, "#c76a3a", "#7a559c", "#5a2416", "#1f6f78", "#241914"))]
    mounts = [*men, Horse(420, 850, .76, 1, "#5a4a44", "#5a2a52", "#1b1118", robe="#7a1f2a", trousers="#5b6b3a", hat="turban", beard="#f7f3ea"), Horse(960, 850, .8, 1, "#2b2630", "#c4382f", robe="#c98f28", trousers="#2b4fa0", hat="crown", beard="#4a3626", motif="#f0d078")]
    for i, h in enumerate(mounts):
        s.add(h)
        h.step(0, s.D, x=h.at["x"] + 110, period=.95 + i * .05)
    old, ruler = mounts[2:]
    men[0].head.talk((.3, a * .5))
    men[1].head.talk((a * .5, a - .1))
    men[1].head.to(.2, .3, sx=-1)
    old.head.talk((a, b - .2))
    old.front.hold(a, 100, -110, .5).hold(b, 90, -60, .5)
    s.add(thought(560, 240, spell(a + 1.8, .8), t=a + .2, s=.88).to(b + .3, .6, o=0))
    ruler.head.to(b, .4, sx=-1).to(b + .9, .5, r=-5)
    old.head.to(b + 1, .5, r=12)
    s.cam((0, -40, 40, 1.14), (a, 0, 20, 1.16), (b, 60, 30, 1.24), (s.D, 110, 0, 1.46))

    # the tent by the stream
    s = f.shot(4, 0, 2)
    a = s.at(1)
    s.add(sky("dusk"), twinkle(16), drift(180, 1, 300, 8, c="#f0c9b0", c2="#7a559c"), far_hills(more.NIGHT, 440, .35, 9), meadow(650, "#a9b98c", "#7a9470"), water(664, 66, depth=.9))
    s.add(Node(more.tent(0, 0, 2.05, "#8a2433", "#e6bf73"), 1130, 800, size=.8), rug(960, 772, 900, 74, "#1a3277", "#5a2a52"), candle(1370, 800, 1))
    s.add(Node(rect(-90, -44, 180, 46, "#8a5a3c", INK, 2) + vine(-80, -20, 80, -20, 11, GOLD, 44) + rect(-94, -62, 188, 22, "#c4382f", INK, 1.6), 1130, 810, size=1.2))
    ruler = s.add(anushirvan(1130, 756, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    old, knees = zarvan(250, 832), zarvan(720, 832, seated=True, front=(56, -96), back=(44, -92), o=0)
    s.add(old, knees)
    old.walk(0, 2, x=720, pace=.5)
    ruler.talk((.8, a - .5))
    ruler.front.hold(2.2, 100, -130, .6)
    ruler.lean(2.2, 5, .6)
    s.add(thought(770, 250, Node(None, kids=[portrait("cap", None, hatc="#c4382f", s=.95, x=-62), portrait("cap", None, hatc="#1f6f78", s=.95, x=62)]), t=2.6, s=.88).to(a + .2, .7, o=0))
    old.head.to(3.4, .6, r=9)
    old.hold.swing("x", 2.6, .15, 0, a - .3, a + 1.2)
    old.front.hold(a - .2, 24, -136, .4)
    old.back.hold(a - .2, 8, -130, .4)
    old.hide(a + 1.1, .25)
    knees.show(a + 1.05, .25)
    knees.hold.swing("x", 2.2, .15, 0, a + 1, s.D)
    knees.lean(a + 1.3, 12, .5)
    knees.talk((a + 1.3, s.D - .2))
    s.cam((0, -40, 40, 1.12), (a, 70, 40, 1.24), (s.D, 60, 50, 1.4))

    # before all the nobles
    s = f.shot(4, 2)
    a = s.at(1)
    s.add(*court, carpet_, throne(800))
    ruler = s.add(anushirvan(800, 697, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    for i, (x, y) in enumerate(((150, 796), (270, 776), (390, 796), (1210, 796), (1330, 776), (1450, 796))):
        p = s.add(noble(x, y, i, s=1.04, flip=1 if x < 800 else -1))
        p.front.hold(1 + i * .25, 26, -146, .5)
        p.head.swing("r", 5, 1.3, i * .2, 1.4, a + .6)
    mage, old = s.add(sorcerer(540, 836)), s.add(zarvan(1060, 836, flip=-1))
    guards = [s.add(soldier(x, 846, 1, s=1.1, flip=q)) for x, q in ((365, 1), (1235, -1))]
    for p in guards:
        p.front.hand.add(spear(200))
    mage.talk((.3, a - .3))
    mage.front.hold(.3, 74, -140, .5).hold(1.8, 92, -120, .5).hold(a, 18, -100, .5)
    mage.back.hold(a, 6, -98, .5)
    old.front.hold(0, 18, -100, .1)
    old.back.hold(0, 6, -98, .1)
    old.head.to(.2, .6, r=14)
    mage.head.to(a - .2, .6, r=14)
    ruler.front.hold(a - .2, 60, -170, .4).hold(a + .9, 30, -90, .5)
    ruler.head.to(a + .9, .6, r=9)
    for p, q, way in ((mage, guards[0], -1), (old, guards[1], 1)):
        p.turn(a + .5, way)
        q.turn(a + .4, way)
        p.walk(a + .8, 3, x=p.at["x"] + way * 620, pace=.55)
        q.walk(a + .8, 3, x=q.at["x"] + way * 620, pace=.55)
    s.wash("#0d0b1a", (0, 0), (a + .8, 0), (s.D, .55))
    s.cam((0, -50, 50, 1.2), (a, 0, 50, 1.18), (s.D, 0, 30, 1.3))

    # what is left of the family
    s = f.shot(5, 0, 2)
    a = s.at(1)
    s.add(sky("day"), sun(1290, 170), drift(160, 1, 400, 10), hills, Node(more.castle(-190, 700, 520, 400, more.TE, more.OR, win=((-110, 590, 110, 160, ""), (150, 590, 110, 160, ""))), depth=.9, size=.9), meadow(650), trees(("blossom", 1380, 760, 460)))
    ruler = s.add(anushirvan(420, 830))
    family = [s.add(kin(x + 760, y, n, flip=-1)) for x, y, n in ((1130, 806, 1), (1260, 830, 2), (1010, 826, 3), (860, 836, 0))]
    for i, p in enumerate(family):
        p.walk(.1 + i * .08, a - .5, x=p.at["x"] - 760, pace=.45)
        p.lean(a + .2 + i * .15, 12, .5).lean(a + 1.3 + i * .15, 0, .5)
        p.front.hold(a + 2 + i * .2, 60, -128, .5)
    ruler.front.hold(.3, 34, -204, .4).hold(a - .6, 84, -140, .6)
    ruler.walk(.8, a - 1, x=500, pace=.6)
    for i, (x, c) in enumerate(((590, "#7a3b22"), (715, "#5a2a52"))):
        s.add(Node(more.box(0, 0, 116, 64, c), x, 850, s=1, o=0, size=1.5, kids=[Node("".join(C(-40 + k * 13, -92 - (k % 3) * 7, 8, "#c4382f" if k % 4 == 3 else GOLD, INK, 1) for k in range(7)), size=2), Node(None, 0, -90, glow=[90, "#ffe9a0aa"]).swing("s", .1, 1.3)]).show(a + .1 + i * .4, .3))
    ruler.talk((a + .3, s.D - 1.4))
    ruler.front.hold(a + .2, 92, -110, .5)
    ruler.head.to(s.D - 1.8, .7, r=12)
    s.cam((0, 60, 50, 1.14), (a, 0, 50, 1.2), (s.D, -40, 60, 1.38))

    # he wept until dawn
    s = f.shot(5, 2, 4)
    a = s.at(1)
    s.add(*dark, Node(None, o=0, kids=court).to(s.D - 2.4, 2.2, o=1), carpet_)
    s.wash("#0d1a47", (0, .42), (s.D - 2.4, .42), (s.D - .2, 0))
    s.add(candle(560, 740, 1.1), Node(crown(0, 0, 1.3), 1010, 806, size=1.6))
    ruler = s.add(bare(800, 832, seated=True, s=1.22, front=(50, -66), back=(-40, -60)))
    ruler.head.to(.3, .8, r=-6).to(1.8, .8, r=14)
    ruler.front.hold(.4, 76, -170, .8).hold(1.7, 22, -148, .8)
    lost = Node(None, kids=[portrait("turban", "#8d8478", hatc="#c98f28", s=.9, x=-128), portrait("veil", None, True, "#f7f3ea", s=.86, x=-44), portrait("cap", None, hatc="#c4382f", s=.84, x=44), portrait("cap", None, hatc="#1f6f78", s=.84, x=128)])
    s.add(thought(860, 262, lost, t=.1, s=1).to(a - .5, 1.4, o=0))
    for t in (1.6, a + .1, a + 1.6):
        tear(ruler, t)
    ruler.lean(a, 8, .8)
    pray = a + 1.7
    ruler.head.to(pray, .7, r=-8)
    ruler.lean(pray, 0, .7)
    ruler.front.hold(pray, 58, -150, .7)
    ruler.back.hold(pray, 42, -146, .7)
    s.add(Node(None, 830, 680, glow=[330, "#fff0b066"], o=0).to(pray, 1.6, o=1))
    s.cam((0, 0, 40, 1.2), (a, 20, 60, 1.36), (s.D, 20, 60, 1.5))

    # the heart of a stone
    s = f.shot(5, 4)
    a = s.at(1)
    s.add(sky("dawn"), sun(1230, 190), drift(170, 1, 400, 10), hills, meadow(650))
    crack = 2.2
    tree = Node(blossom(0, 0, 520, seed=9, lean=.04), 800, 770, s=.02, o=0, size=1)
    s.add(tree.to(a - 1, .2, o=1).to(a - 1, 2.4, OUT, s=1))
    way = [(0, -262), (-22, -200), (16, -150), (-14, -90), (10, -40), (0, 6)]
    line = "L".join(f"{x} {y}" for x, y in way)
    rock = lump(0, 0, 400, 262, ("#b9a898", "#8d7c74", "#4f4348"))
    for q in (-1, 1):
        side = clip(f"M{line}L{q * 260} 6V-320H0Z", rock) + P(f"M{line}", "none", INK, 2.4)
        s.add(Node(side, 800, 800, size=1.2).to(crack, 1.1, x=800 + q * 74, r=q * 9, y=806).to(a - .8, 1.8, x=800 + q * 290, r=q * 24, y=822))
    smoke = Node(None, 800, 740, o=0, dust=dict(n=70, box=[-40, -110, 40, 40], vx=20, vy=-120, sway=30, life=2, size=[12, 40], colors=["#1d1826aa", "#3a3346aa"]))
    s.add(smoke.to(crack + .2, .5, o=1).to(a - 1.3, 1, o=0))
    ruler = s.add(anushirvan(330, 830))
    ruler.front.hold(1, 84, -150, .6).hold(crack + .6, 40, -120, .6)
    ruler.head.to(crack, .5, r=-6)
    girl, *men = [s.add(kin(x, y, n, flip=-1)) for x, y, n in ((1150, 836, 0), (1270, 812, 1), (1390, 832, 2), (1490, 812, 3))]
    for p in (girl, *men):
        p.head.to(crack + .2, .5, r=-6)
    girl.walk(a, 1.8, x=960, pace=.45)
    ruler.walk(a, 1.8, x=650, pace=.5)
    ruler.front.hold(a + .6, 86, -124, .6)
    girl.front.hold(a + .8, 76, -150, .6)
    s.add(petals(800, 260, 1200, 30, o=0).to(a, .8, o=1))
    s.cam((0, 0, 60, 1.24), (a - 1, 0, 50, 1.2), (s.D, -10, 40, 1.2))
    return f
