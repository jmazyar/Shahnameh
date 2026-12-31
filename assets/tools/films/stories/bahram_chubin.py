"""Bahram Chubin, who saved a crown and then wanted it."""
from akvan import ass
from cast import *
from gav_talhand import war_elephant
from haftvad import spindle
from kalila import hoard
from sets import *
from stage import Film


def bahram(x, y, **k):
    """A tall man with a lean, dry face."""
    return Person(x, y, "#a8396b", "#c4382f", k.pop("hat", "helmet"), "#1b1420", **{"motif": "#f0c25a", "s": 1.24, **k})


def dressed(x, y, **k):
    """Bahram in the woman's dress."""
    return Person(x, y, "#fbf0dc", "#f3a9c0", "helmet", "#1b1420", **{"motif": "#d9762b", "s": 1.24, "step": 14, **k})


def rides(x, y, **k):
    return Horse(x, y, **{"s": .84, "col": "#2b2630", "cloth": "#1a3277", "mane": "#0f0c14", "robe": "#c4382f", "trousers": "#a8396b", "hat": "helmet", "beard": "#1b1420", "motif": "#f0c25a", **k})


def hormozd(x, y, **k):
    return Person(x, y, "#1f3f4a", "#7a559c", "crown", "#4a3626", **{"motif": "#e6bf73", "s": 1.14, "front": (56, -80), "back": (-54, -70), **k})


def saveh(x, y, **k):
    return Person(x, y, "#c98f28", "#1b3a3a", "crown", "#241914", **{"motif": "#f0d078", "s": 1.12, "front": (56, -80), "back": (-54, -70), **k})


def heir(x, y, **k):
    """Saveh's son."""
    return Person(x, y, "#c98f28", "#2f7a56", "diadem", None, **{"motif": "#f0d078", "s": 1.06, **k})


def turk(x, y, n=0, **k):
    return Person(x, y, ("#1b3a3a", "#8a5a3c", "#5d5580")[n % 3], None, "cap", "#241914" if n % 2 else None, **{"hatc": ("#d9762b", "#c4382f", "#c98f28")[n % 3], "front": (40, -120), **k})


def queen(x, y, **k):
    """The woman on the golden throne."""
    return Person(x, y, "#2f7a56", "#f3a9c0", "crown", female=True, **{"motif": "#fbf0dc", "step": 14, "s": 1.12, "front": (56, -80), "back": (-54, -70), **k})


def dress(s=1, **k):
    return Node(cloth(cr([(-26, -80), (26, -80), (62, -34), (48, -10), (28, -30), (58, 84), (-58, 84), (-28, -30), (-48, -10), (-62, -34)], True), "#f3a9c0", "#d9762b", 15) + P("M0 -78V82", "none", GOLD, 4), s=s, size=1.4, **k)


def cotton(**k):
    return Node("".join(C(X, Y, r, "#ffffff", "#9db8d0", 1.4) for X, Y, r in ((-22, 0, 17), (20, 2, 17), (0, -14, 19), (0, 8, 17))) + P("M-30 14Q0 34 30 14L0 26Z", "#7a5a34", INK, 1.2), size=1.5, **k)


def flies(s, t0, t1, x0, y0, x1, y1, n):
    """A rain of arrows."""
    for i in range(n):
        t = t0 + (t1 - t0) * i / n
        s.add(arrow(t, x0 + (i * 53) % 130, y0 - (i * 31) % 70, x1 + (i * 71) % 260, y1 + (i * 43) % 90, .45, stay=False))


def film():
    f = Film("bahram-chubin", "#1c2350")
    court = dict(a="#7a559c", b="#c98f28", bg="#f0e4d0")
    desert = [far_hills([ROCK[1], ROCK[3]], 430, .35, 5), meadow(640, *SAND, step=92)]  # the same in several shots
    green = [far_hills([ROCK[4], ROCK[2]], 440, .35, 55), meadow(650)]
    woods = [far_hills(None, 430, .3, 65), meadow(640, "#b9d49c", "#7fa870")]

    # the hard king
    s = f.shot(0, 0, 1)
    s.add(*hall(560, night=True, **court))
    s.add(rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(900, 742, "#1f3f4a", s=1.18))
    ruler = s.add(hormozd(900, 698, seated=True, flip=-1, s=1.16))
    ruler.front.hold(.3, 98, -160, .4).shake(.8, s.D, 10, .4)
    ruler.talk((.3, s.D))
    for i, (x, fl) in enumerate(((300, 1), (430, 1), (1190, -1), (1320, -1))):
        p = s.add(noble(x, 812 + (i % 2) * 20, i, flip=fl))
        p.lean(.6 + i * .15, 14, .5)
        p.head.to(.6 + i * .15, .5, r=10)
        p.walk(1.4 + i * .1, 1.2, x=x - fl * 60, pace=.5)
    s.cam((0, 20, 50, 1.16), (s.D, 50, 30, 1.34))

    # Saveh's huge army
    s = f.shot(0, 1, 2)
    s.add(sky("red"), sun(1260, 200), *desert)
    for i in range(7):
        k = s.add(knight(1500 + i * 150, 690 + (i % 2) * 18, i, s=.44, flip=-1, hat="cap"))
        k.front.hand.add(spear(220))
        k.front.hold(.1, 60, -240, .1)
        k.step(0, s.D, x=300 + i * 150)
    big = [war_elephant(1500 + i * 420, 800 - (i % 2) * 20, saveh(-14, -200, s=.92, seated=True) if i == 1 else turk(-14, -200, i, s=.88, seated=True), ("#c4382f", "#c98f28", "#2b4fa0")[i], .82, -1) for i in range(3)]
    s.add(*big)
    for i, p in enumerate(big):
        p.walk(0, s.D, x=520 + i * 420)
    for i in range(8):
        p = s.add(turk(1460 + i * 130, 836 + (i % 2) * 14, i, s=.9, flip=-1))
        p.front.hand.add(spear(170))
        p.walk(0, s.D, x=260 + i * 130, pace=.5)
    s.cam((0, 120, 50, 1.2), (s.D, -40, 40, 1.12))

    # the old man's prophecy
    s = f.shot(0, 2)
    s.add(*hall(560, **court))
    s.add(rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(1100, 742, "#1f3f4a", s=1.16))
    a = s.at(1)
    ruler = s.add(hormozd(1100, 698, seated=True, flip=-1, front=(18, -140)))
    old = s.add(Person(560, 830, "#8a7a5a", "#5d5580", "turban", "#f7f3ea", hatc="#1f6f78", s=1.1, front=(66, -110)))
    old.hold.at["r"] = 8
    old.front.hand.add(Node(P("M0 -30V100", "none", INK, 8) + P("M0 -30V100", "none", "#7a4a2a", 5), size=1.3).to(.9, .4, o=0))
    old.talk((.3, s.D - .4))
    old.front.hold(.9, 90, -170, .6).hold(a, 74, -200, .5)
    s.add(thought(800, 280, portrait("helmet", "#1b1420", s=1.25), t=.9, s=1))
    ruler.head.to(1.2, .5, r=-7)
    ruler.front.hold(a, 90, -130, .6)
    s.cam((0, -50, 50, 1.2), (s.D, 0, 30, 1.28))

    # twelve thousand men, all of them forty
    s = f.shot(1, 0, 4)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 700, 12), far_hills(None, 440, .35, 15))
    s.add(Node(more.castle(1180, 680, 380, 330, more.PU, more.OR), depth=.8, size=.9), meadow(650))
    a, b, c = (s.at(i) for i in range(1, 4))
    ruler = s.add(hormozd(1230, 830, flip=-1, front=(40, -104), back=(-34, -100)))
    hero = s.add(bahram(420, 836))
    hero.walk(0, a - .6, x=1040, pace=.5)
    hero.lean(a - .5, 16, .4).lean(a + .4, 0, .4)
    ruler.front.hold(a - .8, 80, -140, .5).hold(a + .6, 40, -104, .5)
    hero.turn(a + .6, -1)
    row = []
    for i in range(7):
        young, grey = i in (1, 5), i in (3,)
        robe = ["#c4382f", "#2b4fa0", "#2f7a56", "#7a559c", "#d9762b"][i % 5]
        p = Person(190 + i * 104, 790 + (i % 2) * 34, robe, None, "helmet", "#f7f3ea" if grey else None if young else "#241914", s=.84 if young else 1, front=(40, -120))
        p.front.hand.add(spear(170))
        row.append(s.add(p))
        p.at["x"] -= 800
        p.walk(.2, a + .6, x=190 + i * 104, pace=.5)
    s.nodes.remove(hero)
    s.add(hero)
    hero.talk((b, s.D - .4))
    hero.front.hold(a + .9, 96, -150, .5).hold(b, 60, -190, .5).hold(c, 90, -140, .5)
    for i in (1, 5, 3):
        t = b + .3 + (1, 5, 3).index(i) * .5
        row[i].lean(t, 12, .3).lean(t + .4, 0, .3)
        row[i].turn(t + .7, -1)
        row[i].walk(t + 1, 2.4, x=-240, pace=.4)
    for i in (0, 2, 4, 6):
        row[i].front.hold(c + .5 + i * .05, 58, -146, .3).shake(c + 1, s.D, 9, .5)
    s.cam((0, 0, 50, 1.12), (a + .6, 0, 50, 1.14), (s.D, -60, 50, 1.22))

    # gold, and a daughter
    s = f.shot(1, 4, 6)
    s.add(sky("dawn"), drift(170, 1, 300, 12), *desert)
    s.add(Node(more.tent(1290, 750, 1.15, "#c98f28", "#1b3a3a"), depth=.95, size=1))
    a = s.at(1)
    back = [s.add(knight(140 + i * 130, 770 + (i % 2) * 20, i + 1, s=.54)) for i in range(3)]
    for k in back:
        k.front.hand.add(spear(220))
        k.front.hold(.1, 60, -240, .1)
    hero = s.add(bahram(560, 836))
    lord = s.add(saveh(1010, 830, flip=-1, front=(40, -104), back=(-34, -100)))
    girl = s.add(Person(1190, 830, "#f0c25a", "#1f6f78", "diadem", female=True, s=1.04, flip=-1, motif="#fbf0dc", step=14, front=(28, -108), back=(-24, -104)))
    s.add(Node(hoard("#7a3b22", 150, 70), 850, 846, size=1.3))
    lord.talk((.3, a - .3))
    lord.front.hold(.3, 80, -80, .5).hold(a * .5, 60, -130, .4)
    lord.back.hold(a * .5, -86, -140, .5)
    girl.head.to(a * .5, .5, r=9)
    hero.head.swing("r", 9, .8, 0, a, s.D)
    hero.front.hold(a - .2, 92, -160, .25).shake(a + .1, s.D, 18, .35)
    hero.talk((a, s.D))
    s.cam((0, 60, 50, 1.2), (s.D, -20, 50, 1.34))

    # arrows against the elephants
    s = f.shot(1, 6, 6.6)
    s.add(sky("day"), drift(160, 1, 400, 14), *desert)
    n = s.D
    foot = [turk(1210 + i * 74, 760 + (i % 3) * 14, i, s=.8, flip=-1) for i in range(5)]
    herd = [war_elephant(980 + i * 330, 806 + (i % 2) * 24, None, ("#c4382f", "#2b4fa0")[i], .92, -1) for i in range(2)]
    archers = [soldier(210 + i * 110, 790 + (i % 2) * 40, i, s=.98) for i in range(3)]
    s.add(*foot, *herd, *archers)
    hero = s.add(rides(560, 846))
    for p in archers:
        p.front.hand.add(bow(0, 0, 90, .8))
        p.front.hold(.05, 90, -164, .05)
    hero.front.hand.add(bow(0, 0, 90, 1))
    hero.front.hold(.05, 140, -170, .05)
    flies(s, .4, n * .55, 340, 640, 940, 600, 16)
    for i, p in enumerate(herd):
        p.walk(0, n * .35, x=p.at["x"] - 70)
        p.hold.to(n * .36, .3, r=9).to(n * .48, .3, r=0)
        p.to(n * .5, .4, sx=1)
        p.walk(n * .58, n * .42, x=p.at["x"] + 400, pace=.45)
    for i, p in enumerate(foot):
        p.front.hold(n * .5, 20, -230, .3)
        p.back.hold(n * .5, -30, -226, .3)
        p.turn(n * .55, 1)
        p.walk(n * .6, n * .45, x=p.at["x"] + 380, pace=.26)
    s.add(dustcloud(1000, 830, 700, n=46, o=0).to(n * .5, .5, o=1).to(n * .6, n * .4, LINEAR, x=1350))
    s.cam((0, 0, 50, 1.16), (n, 90, 50, 1.14))

    # a single arrow
    s = f.shot(1, 6.6)
    s.add(sky("dusk"), *desert)
    n = s.D
    s.add(Node(rocks([(980, 700), (1120, 640), (1280, 630), (1440, 700)], 150, 100, [ROCK[1], ROCK[3]], 2), size=1))
    s.add(seat(1230, 690, "#c98f28", s=.86))
    lord = s.add(saveh(1230, 658, seated=True, flip=-1, s=.86))
    guard = [s.add(turk(x, 790, i, s=.9, flip=-1)) for i, x in enumerate((1040, 1420))]
    hero = s.add(rides(380, 846, s=.92))
    hero.front.hand.add(bow(0, 0, 90, 1).to(n * .42, .05, o=0), extra(scenes.bow(0, 0, 1, 0, 8), 0, 0, 1, r=90, o=0).to(n * .42, .05, o=1))
    hero.front.hold(.05, 140, -176, .05)
    s.add(arrow(n * .42, 560, 610, 1200, 590, .35, stay=False, s=1.2))
    t = n * .42 + .36
    lord.lean(t, -14, .25)
    lord.head.to(t, .3, r=-10)
    s.add(Node(crown(0, 0, 1.0), 1230, 452, o=0, size=1.5).to(t + .5, .05, o=1).to(t + .5, .7, IN, x=1130, y=800, r=-150))
    lord.to(t + .3, .8, o=0)
    for p in guard:
        p.front.hold(t + .3, 20, -230, .3)
        p.turn(t + .7, 1)
        p.walk(t + 1, 1.4, x=p.at["x"] + 500, pace=.3)
    s.wash("#1a1030", (0, 0), (t, 0), (t + .6, .3), (n, .2))
    s.cam((0, -60, 50, 1.2), (n, 80, 40, 1.24))

    # the treasure, and what he kept
    s = f.shot(2, 0, 1.55)
    s.add(sky("gold"), sun(300, 170), *green)
    s.add(Node(more.tent(640, 750, 1.2, "#1a3277", "#f0c25a"), depth=.95, size=1), flag(420, 770, 250, "#c4382f", seed=1))
    a = s.at(1)
    hero = s.add(bahram(640, 830))
    boy = s.add(heir(890, 830, flip=-1, seated=True, front=(60, -100), back=(46, -92)))
    sword_ = Node(scenes.sword(0, 0, 90), 56, -104, size=1.3)
    boy.hold.add(sword_)
    boy.head.at["r"] = 13
    hero.front.hold(.5, 90, -130, .6)
    sword_.to(1.4, .6, o=0)
    boy.hide(a - 1.2, .6)
    train = [camel(850 + i * 300, 806, .92, 1, c, o=0) for i, c in enumerate(("#c4382f", "#c98f28"))]
    s.add(*train)
    for p in train:
        p.show(a - 1.6, .6)
        p.walk(a - 1, s.D - a + 1.2, x=p.at["x"] + 520)
    s.add(Node(hoard("#7a3b22", 130, 64), 480, 846, size=1.3))
    prize = Node(crown(0, 0, 1.2), 850, 560, size=1.6, o=0, kids=[Node(None, glow=[90, "#fff0b0aa"])])
    s.add(prize.to(a, .4, o=1).to(a + .5, .9, x=742, y=676).to(a + 1.8, .9, x=500, y=760))
    ear = Node(C(0, 0, 13, "none", GOLD, 5) + C(0, 20, 9, "#fbf6ea", INK, 1.2), 900, 600, size=2, o=0)
    s.add(ear.to(a + .3, .4, o=1).to(a + 1.2, .9, x=742, y=676).to(a + 2.4, .8, x=450, y=764))
    hero.front.hold(a, 88, -130, .4).hold(a + 1.8, 50, -110, .5)
    hero.turn(a + 1.7, -1)
    hero.front.hold(a + 2.2, 84, -80, .5)
    s.cam((0, 0, 50, 1.2), (s.D, -60, 60, 1.28))

    # whispers at court
    s = f.shot(2, 1.55, 3)
    s.add(*hall(560, night=True, **court))
    s.add(rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(980, 742, "#1f3f4a", s=1.18), candle(1270, 660, 1))
    a = s.at(1)
    ruler = s.add(hormozd(980, 698, seated=True, s=1.16, flip=-1, front=(18, -140)))
    sly = [s.add(noble(x, 826 + i * 8, n, flip=1)) for i, (x, n) in enumerate(((600, 3), (440, 5)))]
    s.add(Node(hoard("#7a3b22", 130, 64), 800, 846, size=1.3))
    for i, p in enumerate(sly):
        p.lean(.2 + i * .4, 13, .5)
        p.front.hold(.2 + i * .4, 60, -170, .5)
        p.talk((.3 + i * 1.2, 1.6 + i * 1.6))
    sly[0].front.hold(1.6, 84, -90, .5)
    ruler.head.to(.8, .5, r=8)
    s.add(thought(620, 270, portrait("helmet", "#1b1420", s=1.1), t=a - .4, s=.9).to(a + .7, 1.2, o=0))
    ruler.head.to(a, .5, r=-4)
    ruler.front.hold(a, 40, -84, .4).hold(a + .5, 96, -150, .4)
    ruler.talk((a, s.D))
    s.cam((0, -60, 60, 1.26), (s.D, 60, 40, 1.4))

    # a spindle, some cotton and a dress
    s = f.shot(2, 3)
    s.add(sky("day"), sun(1260, 170), drift(170, 1, 300, 12), *green)
    s.add(Node(more.tent(330, 750, 1.2, "#1a3277", "#f0c25a"), depth=.95, size=1), flag(120, 770, 250, "#c4382f", seed=1))
    a, b = s.at(1), s.at(2)
    hero = s.add(bahram(520, 836))
    post = s.add(Person(1500, 836, "#5d5580", "#c98f28", "turban", None, s=1.1, flip=-1, front=(66, -112), back=(48, -104)))
    gift = Node(more.box(0, 0, 110, 60, "#c4382f"), 66, -96, s=.8, size=1.4)
    post.hold.kids.insert(3, gift)
    post.walk(0, a - 1.1, x=960, pace=.42)
    gift.to(a - .8, .2, o=0)
    down = Node(rect(-70, -64, 140, 64, "#c4382f", INK, 2) + rect(-62, -56, 124, 48, "none", GOLD, 2.6), 750, 836, size=1.5, o=0)
    lid = Node(P("M-76 0L-58 -28H58L76 0Z", "#c4382f", INK, 2) + rect(-10, -8, 20, 18, GOLD, INK, 1.3), 750, 772, size=1.5, o=0)
    post.lean(a - 1, 12, .3).lean(a - .3, 0, .4)
    post.front.hold(a - .3, 40, -108, .4)
    post.back.hold(a - .3, -34, -100, .4)
    things = [spindle(), cotton(), dress()]
    s.add(lid.to(a - .8, .2, o=1).to(a - .1, .5, x=850, y=800, r=70))
    for i, p in enumerate(things):
        p.at.update(x=750, y=790, s=.4, o=0)
        s.add(p.to(a + .3 + i * .9, .15, o=1).to(a + .3 + i * .9, .8, OUT, x=(610, 720, 850)[i], y=(440, 400, 440)[i], s=(1.5, 1.3, 1.15)[i]).swing("y", 5, 2.4, i * .3))
    s.add(down.to(a - .8, .2, o=1))
    hero.front.hold(a - .4, 84, -96, .5).hold(a + 1, 50, -100, .6)
    hero.head.to(a + .8, .5, r=-7).to(b, .5, r=11)
    for p in things:
        p.to(b, .5, o=.25)
    s.add(Node(more.scroll(0, 0), 750, 780, s=.4, o=0, size=1.4).to(b, .2, o=1).to(b, .8, OUT, x=740, y=560, s=1.3))
    hero.back.hold(b + .4, 34, -112, .5)
    s.cam((0, 40, 50, 1.14), (a, -50, 30, 1.26), (s.D, -60, 40, 1.36))

    # look what the king has sent me
    s = f.shot(3)
    s.add(sky("dusk"), drift(170, 1, 300, 10), *green)
    s.add(Node(more.tent(800, 750, 1.5, "#1a3277", "#f0c25a"), depth=.95, size=1), flag(420, 760, 250, "#c4382f", seed=1), flag(1180, 760, 250, "#2f7a56", -1, seed=2))
    a, b, c = (s.at(i) for i in range(1, 4))
    hero = s.add(dressed(800, 816, back=(-34, -100)))
    thing = spindle()
    thing.at.update(x=870, y=690, s=1.1)
    s.add(thing.to(.6, 1, IN, x=850, y=822, r=80))
    hero.front.hold(.1, 60, -130, .1).hold(.7, 60, -70, .6).hold(1.8, 40, -104, .5)
    crew = [s.add(soldier(x, 806 + (i % 2) * 34, i, s=1.04, flip=1 if x < 800 else -1)) for i, x in enumerate((300, 440, 570, 1030, 1160, 1300))]
    for i, p in enumerate(crew):
        way = p.at["sx"]
        p.at["x"] -= way * 420
        p.walk(.2 + i * .08, 1.6, x=p.at["x"] + way * 420, pace=.4)
        p.front.hold(a + i * .1, 20, -146, .4)
        p.head.to(a + i * .1, .4, r=8).to(c - .2, .3, r=-4)
        steel = blade(165, 1)
        steel.at["o"] = 0
        p.front.hand.add(steel.to(c, .15, o=1))
        p.front.hold(c + i * .08, 44, -236, .3).shake(c + .5, s.D, 14, .4 + i * .03)
        p.talk((c + i * .1, s.D - .3))
    hero.talk((a, c - .2))
    hero.front.hold(a, 88, -150, .5).hold(b, 80, -120, .4)
    hero.back.hold(a, -84, -150, .5).hold(b, -78, -120, .4)
    hero.head.to(b, .5, r=-5)
    s.cam((0, 0, 50, 1.32), (a, 0, 50, 1.24), (s.D, 0, 40, 1.16))

    # after the wild ass
    s = f.shot(4, 0, 1)
    s.add(sky("dawn"), *woods)
    s.add(Node(more.castle(1180, 690, 380, 400, "#d9a93a", "#1f6f78", top="#d9a93a"), depth=.85, size=.9), Node(None, 1370, 480, depth=.85, glow=[420, "#fff0b0aa"]))
    s.add(trees(*[("cypress" if i % 3 else "blossom", -140 + i * 150, 740 + (i % 2) * 24, 400 - (i % 4) * 30) for i in range(8)]))
    n = s.D
    prey = s.add(ass(150, 830, s=.62))
    prey.gallop(0, n * .8, x=1250)
    prey.to(n * .62, .5, o=0)
    hero = s.add(rides(-330, 850))
    hero.gallop(0, n * .75, x=930)
    hero.front.hold(.3, 128, -160, .4).hold(n * .75, 90, -100, .5)
    hero.head.to(n * .75, .5, r=-9)
    s.add(Node("".join(cypress(x, 0, h) for x, h in ((0, 460), (90, 380), (1520, 430))), -60, 880, depth=1.2, size=1))
    s.cam((0, -200, 50, 1.26), (n * .8, 150, 40, 1.2), (n, 170, 30, 1.24))

    # the golden throne
    s = f.shot(4, 1, 3)
    s.add(*hall(560, a="#c98f28", b="#a8396b", bg="#fbf0dc"))
    s.add(rug(800, 620, 1000, 230, "#7a3b6a", "#c98f28"), Node(None, 1020, 520, glow=[460, "#fff0b0aa"]).swing("s", .05, 3), seat(1020, 742, "#d9a93a", s=1.25))
    a = s.at(1)
    lady_ = s.add(queen(1020, 696, seated=True, flip=-1, s=1.2))
    maids = [s.add(lady(x, 806, i + 2, s=.98, flip=-1)) for i, x in enumerate((1290, 1410))]
    hero = s.add(bahram(-60, 836))
    hero.walk(0, a * .6, x=690, pace=.48)
    hero.lean(a * .64, 13, .4).lean(a * .64 + 1, 0, .4)
    hero.lean(a + 2.6, 13, .6)  # they part
    lady_.front.hold(a - .5, 90, -140, .6).hold(a + 1.6, 60, -190, .6)
    lady_.talk((a + .3, s.D - .3))
    hero.front.hold(a + 1, 26, -120, .5)
    s.add(Node(crown(0, 20, 2), 850, 380, o=0, size=1.4, kids=[Node(None, glow=[150, "#fff0b0aa"])]).to(a + 1.6, .9, o=.9).swing("y", 5, 2.4))
    s.add(petals(900, 220, 1200, 26))
    s.cam((0, -60, 50, 1.18), (s.D, 70, 40, 1.36))

    # a changed man
    s = f.shot(4, 3, 5)
    s.add(sky("gold"), drift(170, 1, 300, 10), *woods)
    s.add(Node(more.castle(330, 690, 420, 420, "#d9a93a", "#1f6f78", top="#d9a93a"), depth=1, size=.9), trees(("cypress", 860, 740, 360), ("cypress", 1500, 750, 380)))
    a = s.at(1)
    hero = s.add(bahram(540, 720, s=.98, o=0))
    hero.to(.1, .4, o=1)
    hero.walk(.3, 1.9, x=700, y=830, s=1.24, pace=.55)
    hero.front.hold(2, 90, -180, .5).hold(a, 40, -104, .6)
    hero.back.hold(2, -60, -90, .5)
    hero.head.at["r"] = -7
    hero.talk((2, a - .2))
    crew = [s.add(soldier(x, 806 + (i % 2) * 34, i + 1, s=1.04, flip=-1)) for i, x in enumerate((1040, 1180, 1320))]
    for i, p in enumerate(crew):
        p.lean(2.4 + i * .1, 14, .4).lean(a - .3, 0, .4)
    crew[0].turn(a, 1)
    crew[0].talk((a, a + 2))
    crew[1].talk((a + 1.6, s.D - .3))
    crew[0].front.hold(a, 60, -160, .4)
    crew[1].front.hold(a + 1.6, 60, -160, .4)
    m = (a + s.D) / 2
    s.add(thought(1010, 262, portrait("crown", None, True, s=1.05), t=a, s=.85))
    s.add(thought(1300, 262, portrait("veil", None, True, "#2a2233", s=1.05), t=m, s=.85, light="#7a559c88"))
    s.cam((0, -60, 50, 1.22), (a, 60, 50, 1.2), (s.D, 170, 40, 1.22))

    # the crown
    s = f.shot(4, 5, 6.4)
    s.add(*hall(560, **court))
    s.add(rug(800, 620, 1000, 230, "#3a2a5a", "#7c1f2c"), seat(960, 742, "#1f3f4a", s=1.2))
    a = s.at(1)
    hero = s.add(bahram(420, 836))
    hero.front.hold(.4, 92, -170, .6)
    hero.walk(1.2, a - 1.6, x=780, pace=.6)
    prize = Node(crown(0, 0, 1.36), 960, 560, size=1.6, kids=[Node(None, glow=[120, "#fff0b0aa"])])
    s.add(prize)
    hero.hide(a - .3, .35)
    king_ = s.add(bahram(960, 696, hat="crown", seated=True, s=1.2, front=(56, -80), back=(-54, -70), o=0))
    king_.show(a - .3, .35)
    prize.to(a - .6, .5, y=700 - 245, o=0)
    crew = [s.add(soldier(x, 812 + (i % 2) * 24, i, s=1, flip=1 if x < 900 else -1)) for i, x in enumerate((190, 310, 1260, 1390))]
    for i, p in enumerate(crew):
        p.lean(a + .2 + i * .1, 15, .5)
    s.wash("#1a1030", (0, 0), (s.D - 1.6, 0), (s.D, .3))
    s.cam((0, -120, 50, 1.2), (s.D, 80, 40, 1.36))

    # far from home
    s = f.shot(4, 6.4)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(1, 3, o=1), twinkle(34, o=0).to(2, 2, o=1))
    s.add(meadow(520, "#c9a884", "#a98a6a", flowers=False, depth=.6, wavy=40), meadow(660, *SAND, flowers=False, wavy=24))
    n = s.D
    hero = s.add(rides(330, 836))
    hero.step(0, n * .62, x=1010, period=1.5)
    hero.head.at["r"] = 13
    hero.rider.at["r"] = 7
    s.wash("#0d1a47", (0, 0), (1.5, .05), (n * .8, .3), (n, .34))
    prize = Node(crown(0, 0, 1.3), 560, 560, size=1.8, o=0, r=-20)
    s.add(prize.to(.9, .1, o=1).to(.9, .9, IN, x=520, y=776, r=-20))
    s.add(Node(None, 520, 764, glow=[130, "#f0d07899"], o=0).to(2, .8, o=1))
    s.add(Node(None, dust=dict(n=70, box=[-300, 600, 1500, 860], vx=240, vy=-10, sway=18, life=2.6, size=[4, 16], colors=["#e2bd8c55", "#f3dcb844"])))
    hero.to(n * .5, n * .3, o=0)
    s.cam((0, -120, 50, 1.2), (n * .5, 0, 50, 1.2), (n, -170, 80, 1.5))
    return f
