"""The three princesses of Yemen."""
from cast import *
from sets import *
from stage import Film

GIRLS = [("#a8396b", "#f0c25a", "#fbf0dc"), ("#e39f8f", "#2b4fa0", "#c4382f"), ("#f0c25a", "#2f7a56", "#dfeaf3")]
SONS = [("#1f6f78", "#d9762b"), ("#c4382f", "#2b4fa0"), ("#7a559c", "#2f7a56")]


def girl(i, x, y, **k):
    robe, coat, veil = GIRLS[i]
    return Person(x, y, robe, coat, "veil", female=True, **{"hatc": veil, "motif": "#fbf0dc", "step": 14, "s": 1.02, "front": (30, -108), "back": (-24, -104), **k})


def prince(i, x, y, **k):
    robe, coat = SONS[i]
    return Person(x, y, robe, coat, "diadem", **{"s": 1.08, "front": (30, -106), "back": (-28, -102), **k})


def father(x, y, **k):
    return Person(x, y, "#2f7a56", "#c98f28", "crown", "#8d8478", **{"motif": "#f0d078", "s": 1.16, **k})


def sarv(x, y, **k):
    return Person(x, y, "#2b4fa0", "#8a2433", "crown", "#9b8f82", **{"s": 1.14, **k})


def film():
    f = Film("yemen", "#5a2a52")

    # three sons
    s = f.shot(0, 0, 2)
    s.add(*hall(560, a="#1f6f78", b="#c98f28"))
    s.add(rug(), seat(980, 742, "#2f7a56", s=1.15))
    a = s.at(1)
    king_ = s.add(father(980, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    boys = [s.add(prince(i, 260 + i * 140, 806 + (i % 2) * 20)) for i in range(3)]
    for i, b in enumerate(boys):
        b.nod(.6 + i * .5, 13, .45)
    vision = Node(None, kids=[portrait("veil", None, True, v, x=(i - 1) * 105, s=.95) for i, (_, _, v) in enumerate(GIRLS)])
    s.add(thought(700, 250, vision, t=a - .3))
    king_.front.hold(a, 96, -160, .7)
    king_.talk((a, s.D - .5))
    for i, b in enumerate(boys):
        b.head.to(a + .8 + i * .2, .5, r=-9)
    s.cam((0, -40, 60, 1.16), (s.D, 20, 30, 1.24))

    # Jandal finds them
    s = f.shot(0, 2)
    s.add(sky("gold"), sun(260, 180), drift(170, 1, 700, 12))
    s.add(far_hills([ROCK[1], ROCK[3]], 430, .3, 5), Node(more.castle(1010, 690, 420, 330, more.TE, more.PR, win=((1080, 560, 96, 150, ""), (1270, 560, 96, 150, ""))), depth=.75, size=.9))
    s.add(meadow(660, *SAND, step=96), trees(("cypress", 930, 750, 260), ("blossom", 1500, 760, 330)))
    rider = s.add(Horse(-260, 850, .76, 1, "#8a5a3c", "#1f6f78", "#4a2f1c", robe="#c98f28", trousers="#7a559c", hat="turban", beard="#4a3626"))
    rider.gallop(0, 2.6, x=520, ease=OUT)
    trio = [s.add(girl(i, 960 + i * 130, 822 + (i % 2) * 18, flip=-1, o=0)) for i in range(3)]
    for i, g in enumerate(trio):
        g.show(2.2 + i * .35, .6)
        g.front.hold(3 + i * .35, 44, -140, .6)
    rider.front.hold(3.4, 70, -210, .5)
    s.cam((0, -160, 50, 1.2), (3, 60, 50, 1.16), (s.D, 130, 70, 1.4))

    # the King of Yemen
    s = f.shot(1, 0, 3)
    s.add(*hall(560, a="#1f6f78", b="#a8396b", bg="#f6e7cc"))
    s.add(rug(800, 610, 1000, 230, "#8a2433", "#1a3277"), seat(560, 742, "#1f6f78", s=1.15))
    a, b = s.at(1), s.at(2)
    host = s.add(sarv(560, 698, seated=True, front=(56, -80), back=(-54, -70)))
    trio = [s.add(girl(i, 230 + i * 115 + (330 if i == 2 else 0), 816 + (i % 2) * 14, flip=1 if i < 2 else -1)) for i in range(3)]
    trio[1].front.hold(.6, 60, -140, .7)
    trio[2].front.hold(1, 64, -150, .7)
    host.head.to(.8, .7, r=8)
    guest = s.add(Person(1800, 816, "#c98f28", "#7a559c", "turban", "#4a3626", s=1.1, flip=-1, hatc="#d9762b"))
    guest.walk(a - 1.6, 2, x=1080)
    guest.lean(a + .6, 14, .5).lean(a + 1.3, 0, .5)
    host.head.to(a + .4, .5, r=-6)
    host.front.hold(a + .6, 20, -148, .7).hold(b, 98, -160, .6)
    host.talk((b, s.D - .4))
    guest.nod(s.D - 1.4, 10, .4)
    s.cam((0, -150, 60, 1.35), (a - .6, -20, 50, 1.18), (s.D, 0, 60, 1.34))

    # the test explained
    s = f.shot(1, 3)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills(None, 430, .35, 9), meadow(640))
    s.add(trees(("blossom", 1400, 760, 420), ("cypress", 160, 750, 330)))
    a, b = s.at(1), s.at(2)
    s.add(rug(800, 740, 900, 130))
    old = s.add(father(560, 826))
    boys = [s.add(prince(i, 880 + i * 140, 816 + (i % 2) * 20, flip=-1)) for i in range(3)]
    old.head.to(.4, .5, r=9).to(1.4, .5, r=0)
    old.front.hold(a, 96, -170, .6).hold(b, 70, -220, .5)
    old.talk((a, s.D - .5))
    small = Node(None, kids=[girl(n, (k - 1) * 110, 90, s=.62 + k * .1) for k, n in enumerate((2, 1, 0))])
    s.add(thought(800, 270, small, t=a + .8, s=1.05))
    for i, p in enumerate(boys):
        p.nod(b + 1.2 + i * .3, 10, .4)
    s.cam((0, -40, 60, 1.16), (s.D, 10, 20, 1.3))

    # they answer well
    s = f.shot(2, 0, 2)
    s.add(*hall(560, a="#1f6f78", b="#a8396b", bg="#f6e7cc"))
    s.add(rug(800, 610, 1100, 240, "#8a2433", "#1a3277"), seat(800, 730, "#1f6f78", s=1.08))
    a = s.at(1)
    host = s.add(sarv(800, 690, s=1.08, seated=True, front=(56, -80), back=(-54, -70)))
    trio = [s.add(girl(n, 250 + k * 135, 846 + (k % 2) * 10, seated=True, s=.94 + k * .05)) for k, n in enumerate((2, 1, 0))]
    boys = [s.add(prince(i, 1080 + i * 130, 830 + (i % 2) * 16, flip=-1)) for i in range(3)]
    for i, p in enumerate(boys):
        p.front.hold(.5 + i * .5, 104, -150, .5)
        p.talk((.6 + i * .5, 1.4 + i * .5))
    host.front.hold(a - .4, 40, -190, .5).hold(a + 1.4, 90, -110, .8)
    host.head.to(a - .4, .4, r=-9).to(a + 1.4, .7, r=9)
    for i, g in enumerate(trio):
        g.head.to(a + i * .2, .5, r=-8)
    s.cam((0, 60, 50, 1.14), (s.D, 0, 60, 1.28))

    # the cold wind
    s = f.shot(2, 2, 4)
    s.add(sky("night"), twinkle(), moonlight(1250, 170), far_hills(more.NIGHT, 450, .35, 19), meadow(640, "#5f8a80", "#3f6a64"))
    s.add(trees(("blossom", 160, 760, 440), ("cypress", 1440, 750, 360), ("cypress", 1330, 740, 270)))
    s.add(extra(scenes.pool(0, 0, 420, 130), 800, 740, 1.1, depth=.95))
    a, b = s.at(0, .45), s.at(1)
    boys = []
    for i, (x, y, r) in enumerate(((260, 800, 90), (1010, 838, 90), (520, 846, 90))):
        p = prince(i, 0, 0, s=.98, front=(20, -112), back=(-20, -106))
        p.head.shut(0, b - .4)
        boys.append((s.add(lying(p, x, y, r)), p))
    wizard = s.add(sarv(1240, 700, s=.8, flip=-1, front=(40, -120)))
    wizard.front.hold(a - .8, 80, -230, .6).shake(a, b - .3, 14, .5)
    wizard.back.hold(a - .8, -50, -230, .6)
    s.add(snow(220, o=0).to(a - .3, .8, o=1).to(b + 1.5, 1.2, o=0))
    wind = "".join(P(cr([(0, k * 46), (180, k * 46 - 26), (380, k * 46 + 14), (560, k * 46 - 10), (610, k * 46 - 44), (570, k * 46 - 62), (540, k * 46 - 40)]), "none", "#e6f1fa", 4 - k * .4, .8) for k in range(5))
    for k in range(3):
        g = Node(wind, 1500, 420 + k * 110, o=0, s=1, size=1).to(a + k * .5, .3, o=.8).to(a + .3 + k * .5, 2.4, LINEAR, x=-500)
        s.add(g.to(a + 2.8 + k * .5, .3, o=0))
    s.wash("#8fc3ea", (0, 0), (a, 0), (a + 1, .3), (b + .6, .3), (b + 1.8, .05))
    light = Node(None, 700, 800, glow=[560, "#ffe9a088"], o=0)
    s.add(light.to(b + .2, .9, o=1).swing("s", .05, 1.4))
    for i, (bed, p) in enumerate(boys):
        bed.to(b + .3 + i * .25, .8, BACK, r=0)
        p.front.hold(b + .8 + i * .25, 60, -222, .5)
    wizard.lean(b + 1.4, -10, .5)
    wizard.front.hold(b + 1.4, 30, -190, .4)
    s.cam((0, 0, 60, 1.18), (a, 40, 40, 1.12), (s.D, -40, 70, 1.3))

    # the morning
    s = f.shot(2, 4)
    s.add(sky("dawn"), sun(1220, 200, 1.2), drift(160, 1, 300, 12), far_hills(None, 440, .35, 19), meadow(640))
    s.add(trees(("blossom", 160, 760, 440), ("cypress", 1470, 750, 360)))
    a = s.at(1)
    beasts = [s.add(camel(1950 + i * 330, 800 - (i % 2) * 14, .95, -1, c)) for i, c in enumerate(("#c4382f", "#2b4fa0", "#2f7a56"))]
    for i, c in enumerate(beasts):
        c.walk(a - 1.2, 4.6, x=930 + i * 270)
    boys = [s.add(prince(i, 250 + i * 190, 840, front=(24, -110))) for i in range(3)]
    trio = [s.add(girl(i, 1720 + i * 100, 850, flip=-1)) for i in range(3)]
    host = s.add(sarv(-140, 806, front=(30, -110)))
    host.walk(0, 1.4, x=110)
    host.front.hold(1.4, 50, -200, .4).hold(a, 98, -140, .6)
    host.head.to(1.4, .3, r=-10).to(a, .5, r=4)
    for i, g in enumerate(trio):
        g.walk(a, 2.4 + i * .2, x=346 + i * 190)
        g.front.hold(a + 2.8 + i * .2, 48, -120, .5)
        boys[i].front.hold(a + 2.8 + i * .2, 50, -120, .5)
    s.add(petals(800, 220, 1500, 40))
    s.cam((0, -120, 60, 1.26), (a, -40, 50, 1.14), (s.D, 0, 50, 1.16))

    # 3 the dragon
    s = f.shot(3, 0, 3)
    s.add(sky("storm"), drift(170, 1, 300, 12), far_hills([ROCK[4], ROCK[2]], 420, .35, 29), meadow(650, "#d5e6a8", "#9dbb74"))
    a, b = s.at(1), s.at(2)
    beast = Dragon(2700, 560, 1, 1, "#2f7f86", "#e6d79a", w=50)
    beast.sx = -1
    beast.at["sx"] = -1
    s.add(beast)
    beast.to(a - .4, 1.6, OUT, x=1130)
    beast.blow(a + 1, b + .6)
    boys = [s.add(prince(i, -200 - i * 150, 836 - i * 12)) for i in range(3)]
    for i, p in enumerate(boys):
        p.walk(0, 1.9, x=640 - i * 170, pace=.45)
        p.front.hold(a + .8 + i * .1, 50, -200, .3)
    boys[0].talk((b, b + 2.4))
    boys[0].front.hold(b, 80, -190, .5)
    boys[0].walk(b + 1.8, 1.4, x=170, pace=.4)
    s.wash("#7d1f14", (0, 0), (a + .8, 0), (a + 1.2, .14), (s.D, .06))
    s.cam((0, -80, 50, 1.2), (a, 0, 30, 1.08), (s.D, 0, 40, 1.16))

    # the bow, and the words
    s = f.shot(3, 3, 6)
    s.add(sky("storm"), drift(170, 1, 400, 12), far_hills([ROCK[4], ROCK[2]], 420, .35, 29), meadow(650, "#d5e6a8", "#9dbb74"))
    a = s.at(1)
    beast = Dragon(1150, 540, 1, -1, "#2f7f86", "#e6d79a", w=50)
    s.add(beast)
    beast.blow(.3, a)
    second = s.add(prince(1, 560, 836))
    weapon = bow(0, 6, 82, .95)
    second.front.hand.add(weapon)
    second.front.hold(.1, 100, -190, .5)
    second.back.hold(.1, 30, -186, .5)
    second.walk(a - .3, 1, x=300, pace=.35)
    third = s.add(prince(2, 160, 846))
    first = s.add(prince(0, 60, 820))
    third.walk(a - .6, 1.6, x=720, pace=.36)
    third.front.hold(a + .9, 100, -196, .5)
    third.talk((a + .4, s.D - .3))
    beast.head.to(s.at(2), .9, r=16)
    beast.to(s.at(2), 1.8, x=1230, y=590)
    s.cam((0, -40, 50, 1.2), (a, 0, 50, 1.16), (s.D, 40, 50, 1.34))

    # their names
    s = f.shot(3, 6)
    s.add(sky("day"), sun(260, 180), drift(170, 1, 500, 12), far_hills(None, 420, .35, 29), meadow(650))
    s.add(trees(("blossom", 1450, 760, 420), ("cypress", 110, 750, 330)))
    a = s.at(1)
    ghost = Dragon(1150, 560, 1, -1, "#2f7f86", "#e6d79a", w=50)
    s.add(ghost.to(.2, 1.3, o=0))
    s.add(Node(None, 1100, 640, dust=dict(n=60, box=[-300, -160, 420, 160], vy=-40, sway=24, life=1.6, size=[8, 26], colors=["#ffffff99", "#cfe39a88", "#f0d07888"])).to(1.4, 1.4, o=0))
    s.add(flash(.5, .6))
    old = s.add(father(1080, 826, flip=-1, o=0, front=(40, -120)))
    old.show(.7, 1)
    boys = [s.add(prince(i, 300 + i * 180, 836 + (i % 2) * 14)) for i in range(3)]
    old.front.hold(a, 100, -170, .7)
    old.talk((a, s.D - 1.5))
    words = (s.D - a - 2) / 3
    for i, p in enumerate(boys):
        p.lean(1.6 + i * .2, 14, .5).lean(2.6 + i * .2, 0, .5)
        t = a + 1.4 + i * words * .8
        s.add(Node(None, p.at["x"], 640, glow=[190, "#ffe9a0aa"], o=0).to(t, .4, o=1).to(t + .9, .6, o=.35))
        p.front.hold(t, 60, -222, .5)
    s.add(petals(800, 200, 1500, 40))
    s.cam((0, 40, 50, 1.16), (s.D, -40, 60, 1.3))
    return f
