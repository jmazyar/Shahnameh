"""How Giv found Kay Khosrow."""
from cast import *
from sets import *
from stage import Film
from bizhan import afrasiab
from khosrow_snow import angel, spring
from manuchehr import aim, later
from siavash_turan import behzad, farangis, piran


def boy(x, y, **k):
    """Kay Khosrow among the shepherds."""
    return Person(x, y, "#d9b27a", None, "none", None, **{"motif": "#7a3b22", "sash": "#7a3b22", "front": (30, -108), "back": (-26, -104), **k})


def prince(x, y, **k):
    return Person(x, y, "#2b4fa0", "#f0c25a", "diadem", None, **{"s": 1.12, "motif": "#fbf0dc", "front": (30, -108), "back": (-26, -104), **k})


def fur(points):
    d = cr(points, True)
    r = random.Random(2)
    return P(d, "#c9a06f", INK, 1.6) + clip(d, "".join(P(f"M{x} {y}q3 7 -1 13", "none", ("#7a5230", "#f3e2c2")[r.random() < .4], 2.2) for x, y in ((r.uniform(-50, 50), r.uniform(-196, -50)) for _ in range(150))))


def giv(x, y, **k):
    """Giv, with animal skins over his coat."""
    p = Person(x, y, "#8a5a3c", "#2f7a56", "helmet", "#4a3626", **{"s": 1.14, "front": (34, -108), "back": (-28, -102), **k})
    dy = 48 if p.seated else 0
    p.hold.kids.insert(2, Node(fur([(-34, -170 + dy), (-14, -184 + dy), (16, -184 + dy), (34, -170 + dy), (32, -106 + dy), (42, -64 + dy), (4, -52 + dy), (-40, -64 + dy), (-32, -106 + dy)]), size=1.3))
    return p


def giv_rides(x, y, **k):
    h = Horse(x, y, **{"s": .8, "col": "#8a5a3c", "cloth": "#2f7a56", "mane": "#3b2016", "robe": "#2f7a56", "trousers": "#5a3620", "hat": "helmet", "beard": "#4a3626", **k})
    vest = fur([(-44, -186), (0, -198), (42, -182), (44, -130), (38, -98), (-32, -96), (-44, -130)])
    h.rider.kids.insert(2, Node(G(vest, "translate(0 60)"), size=1))
    return h


def prince_rides(x, y, **k):
    return behzad(x, y, **{"robe": "#f0c25a", "trousers": "#2b4fa0", "hat": "diadem", "motif": "#2b4fa0", **k})


def mother_rides(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#e9e2d6", "cloth": "#7a559c", "mane": "#b9ada0", "robe": "#f0c25a", "trousers": "#2b4fa0", "hat": "diadem", "female": True, "motif": "#fbf0dc", **k})


def shepherd(x, y, n=0, **k):
    robe, hat, beard = (("#8a7a5a", "#5a3620", "#f7f3ea"), ("#a88a5a", "#2f7a56", "#4a3626"))[n]
    return Person(x, y, robe, None, "cap", beard, **{"hatc": hat, "motif": None, "s": 1.04, "front": (30, -108), **k})


def goats(s, *places):
    """Sheep that graze and nod."""
    return [s.add(extra(more.goat(0, 0, 1, 1, "#fbf6ea" if i % 3 else "#c9a27a"), x, y, z, (-1) ** i).swing("r", 3, 2.3 + i * .3, i * .3)) for i, (x, y, z) in enumerate(places)]


def film():
    f = Film("khosrow-child", "#2a4f35")
    hills = [("cypress", 120, 750, 330), ("blossom", 1470, 760, 380)]

    # the child of Siavash
    s = f.shot(0, 0, 1)
    s.add(*hall(560, a="#2b4fa0", b="#7a559c", bg="#d9d3ee", night=True))
    s.add(rug(800, 640, 900, 200, "#1f3f4a", "#7c1f2c"), candle(420, 680, 1.1), candle(1180, 680, 1.1))
    girl = s.add(farangis(720, 832, s=1.14, seated=True, front=(40, -70), back=(24, -60)))
    babe = extra(more.baby(0, 0), 4, 6, .62, size=1.3)
    girl.front.hand.add(babe)
    girl.head.at["r"] = 12
    girl.hold.swing("r", 1.8, 2.4)
    s.add(Node(None, 780, 740, glow=[230, "#ffe9a099"]).swing("s", .07, 2.2))
    old = s.add(piran(1500, 830, flip=-1))
    old.walk(0, s.D * .6, x=960)
    old.front.hold(s.D * .6, 70, -110, .6)
    old.lean(s.D * .65, 8, .5)
    s.add(thought(800, 300, portrait("crown", None, s=1.05), t=.4, s=.8).to(s.D * .6, .8, o=.3))
    s.cam((0, 0, 60, 1.2), (s.D, 10, 80, 1.42))

    # to the shepherds
    s = f.shot(0, 1, 2)
    s.add(sky("dawn"), sun(300, 190), drift(170, 1, 700, 10), ridge([(-240, 420), (200, 330), (560, 400), (900, 280), (1300, 230), (1860, 300)], .5, 520, 120), meadow(650))
    s.add(Node(more.house(1230, 760, 210, 150), size=1, depth=.95))
    goats(s, (1080, 740, .9), (960, 716, .8), (1120, 800, 1.05))
    ride = s.add(Horse(-240, 850, .8, 1, "#d9ccba", "#1f6f78", "#8d8478", robe="#fbf0dc", trousers="#1f6f78", hat="helmet", beard="#f7f3ea", motif="#c98f28"))
    babe = extra(more.baby(0, 0), 4, 6, .62, size=1.3)
    ride.front.hand.add(babe)
    ride.front.hold(0, 80, -80, .1)
    m = s.D * .45
    ride.step(0, m, x=560, period=1)
    man = s.add(shepherd(1240, 830, 0, flip=-1))
    man.walk(m - 1.3, 1.4, x=800, pace=.4)
    wife = s.add(Person(1330, 822, "#a8604a", None, "veil", female=True, hatc="#e6d3b4", motif="#f3e2c2", step=14, s=1, flip=-1, front=(28, -108)))
    wife.walk(m - .8, 1.4, x=960, pace=.4)
    man.front.hold(m + .2, 80, -176, .5)
    man.back.hold(m + .2, 70, -160, .5)
    babe.to(m + .8, .25, o=0)
    man.front.hand.add(later(extra(more.baby(0, 0), 4, 6, .62, size=1.3), m + .8, .25))
    man.front.hold(m + 1.2, 54, -116, .6)
    man.back.hold(m + 1.2, 44, -100, .6)
    man.nod(m + 1.5, 13)
    ride.front.hold(m + 1.1, 60, -210, .5)
    s.cam((0, -60, 40, 1.12), (s.D, 30, 60, 1.36))

    # the bow and the lion
    s = f.shot(0, 2, 4)
    s.add(sky("day"), drift(170, 1, 300, 12), ridge([(-240, 380), (200, 460), (560, 360), (900, 420), (1300, 330), (1860, 420)], .5, 480, 120), meadow(640), trees(*hills))
    a, b = s.at(1), s.at(1, .5)
    herd = goats(s, (1080, 730, .9), (1240, 760, 1), (900, 716, .8), (1180, 806, 1.05))
    man = s.add(shepherd(380, 826, 0))
    kid = s.add(boy(640, 830, s=.74))
    s.add(Node(None, 640, 720, glow=[230, "#ffe9a0aa"], o=0).to(.4, .8, o=1).to(a, .8, o=0))
    s.add(Node(crown(0, 0, 1.1), 640, 560, o=0, size=1.4).to(.6, .6, o=.9).to(a - .3, .5, o=0).swing("y", 5, 2))
    man.front.hold(.6, 18, -142, .6)
    man.head.to(.6, .5, r=8)
    wood = extra(scenes.bow(0, 0, 1, 0, 26, 70), 0, 0, .95, o=0)
    kid.front.hand.add(wood.show(a, .3))
    kid.front.hold(a, 78, -140, .5)
    aim(kid.front, wood, a, 0, .5)
    kid.hide(b - .2, .4)
    big = s.add(boy(620, 830, s=.92, o=0).show(b - .2, .4))
    arms = later(bow(0, 0, 0, .9), b, .2)
    big.front.hand.add(arms)
    big.front.hold(b, 90, -150, .3)
    aim(big.front, arms, b, 0, .3)
    big.back.hold(b, 10, -150, .3)
    beast = s.add(lion(1750, 836, .95, -1))
    roar = s.add(lion(1130, 836, .95, -1, True, o=0))
    beast.to(b - .8, .9, x=1130).hide(b + .1, .1)
    roar.to(b + .1, .1, o=1)
    roar.swing("r", 4, .4, 0, b + .1, b + .8)
    for i, g in enumerate(herd):
        g.to(b - .8, 1, x=g.at["x"] + 900)
    man.lean(b - .3, -10, .4)
    s.add(arrow(b + .9, 730, 690, 1050, 730, .25).hide(b + 1.3, .3))
    arms.to(b + .95, .2, o=0)
    roar.to(b + 1.2, .6, IN, r=-70, y=860)
    big.front.hold(b + 1.6, 40, -210, .4)
    man.front.hold(b + 1.8, 50, -200, .4)
    man.lean(b + 1.4, 0, .5)
    s.cam((0, -120, 60, 1.24), (a, -100, 60, 1.36), (b, 40, 50, 1.16), (s.D, 0, 50, 1.2))

    # pretend to be foolish
    s = f.shot(0, 4)
    s.add(*hall(560, a="#1b3a3a", b="#c4382f", bg="#e6d3b4"))
    s.add(rug(800, 640, 900, 200, "#1b3a3a", "#7c1f2c"), seat(1080, 742, "#5a1f2b", s=1.16))
    a, b, c, d = s.at(1), s.at(2), s.at(3), s.at(4)
    ruler = s.add(afrasiab(1080, 698, seated=True, flip=-1))
    old, kid = s.add(piran(330, 826)), s.add(boy(500, 830, s=.92))
    ruler.front.hold(.4, 96, -150, .5).hold(1.8, 50, -80, .5)
    kid.turn(a - .3, -1)
    old.lean(a - .2, 13, .4)
    old.front.hold(a - .1, 70, -170, .4).hold(b - .3, 30, -108, .5)
    old.talk((a, b - .4))
    kid.nod(a + .6, 9)
    kid.turn(b - .5, 1)
    old.lean(b - .4, 0, .4)
    kid.walk(b - .3, .9, x=720, pace=.35)
    ruler.talk((b, b + 1.3), (c, c + 1.3))
    ruler.front.hold(b, 90, -150, .4).hold(b + 1.4, 50, -80, .5).hold(c, 40, -160, .4).hold(c + 1.4, 50, -80, .5)
    kid.talk((b + 1.5, c - .2), (c + 1.5, d - .2))
    kid.front.hold(b + 1.4, 70, -170, .4).shake(b + 1.8, c - .2, 14, .5).hold(c + 1.4, 44, -50, .4).shake(c + 1.7, d - .2, 14, .5)
    kid.head.swing("r", 7, .9, 0, b + 1.5, d)
    asks = [Node(None, 0, 40, kids=[extra(more.goat(0, 0), 0, 50, 1.5, -1)]), Node(None, 0, 10, kids=[portrait("cap", "#4a3626", s=1.1)])]
    says = [Node(C(0, 0, 88, "#fbf0dc", GOLD, 5) + scenes.bow(-10, 0, 1, 0, 26, 74), 0, -4, size=1.3), Node(P("M-60 -50L-50 30Q-10 34 26 60H-66L-86 40L-84 -50Z", "#8a5a3c", INK, 2) + P("M20 -60L30 20Q70 24 106 50H14L-4 30L-4 -60Z", "#8a5a3c", INK, 2), 0, 10, size=1.4)]
    for t, u, ask, say in ((b, c, asks[0], says[0]), (c, d, asks[1], says[1])):
        s.add(thought(990, 285, ask, t=t + .1, s=.75).to(u - .5, .4, o=0), thought(640, 285, say, t=t + 1.4, s=.75).to(u - .1 if u == d else u - .5, .4, o=0))
    ruler.talk((d, d + 1.6))
    ruler.hold.swing("y", 5, .35, 0, d, d + 1.6)
    ruler.head.to(d, .3, r=-10)
    ruler.front.hold(d, 84, -160, .4)
    kid.turn(d + .6, -1)
    kid.walk(d + .9, 2, x=440, pace=.4)
    old.front.hold(d + .8, 6, -112, .5)
    s.cam((0, 40, 50, 1.14), (a, -160, 60, 1.34), (b, 60, 40, 1.2), (s.D, 0, 40, 1.24))

    # Rostam's war
    s = f.shot(1, 0, 1)
    s.add(sky("red"), drift(170, 1, 300, 14, c="#f0c9b0", c2="#8a2433"), far_hills([ROCK[1], ROCK[3]], 440, .35, 5), meadow(650, *ROSE, step=92))
    lead = s.add(rakhsh(-220, 850, True, s=.86))
    back = [s.add(knight(-300 - i * 130, 790 + i % 2 * 22, i, s=.54)) for i in range(5)]
    s.nodes.remove(lead)
    s.add(lead)
    foes = [s.add(knight(1240 + i * 120, 790 + i % 2 * 22, i + 1, s=.54, flip=-1)) for i in range(3)]
    for i, h in enumerate(back):
        h.gallop(0, s.D * .7, x=560 - i * 120, ease=OUT)
    for i, h in enumerate(foes):
        h.to(s.D * .4, .3, sx=1)
        h.gallop(s.D * .45, 3, x=2300)
    lead.front.hand.add(blade(150, 1.15))
    lead.front.hold(.2, 40, -250, .4).hold(1.6, 130, -180, .2, IN).hold(2.2, 40, -250, .4)
    lead.gallop(0, s.D * .7, x=760, ease=OUT)
    lead.head.talk((.6, 2.4))
    s.add(dustcloud(500, 830, 900, "#e8cfae66", 36))
    s.add(thought(1130, 300, portrait("crown", None, s=1.1), t=.6, s=.85))
    s.cam((0, -60, 50, 1.14), (s.D, 80, 40, 1.24))

    # the dream of Gudarz
    s = f.shot(1, 1)
    s.add(sky("night"), twinkle(44), moonlight(260, 170), far_hills(more.NIGHT, 460, .35, 15), meadow(660, "#6f8fa8", "#4a6a8a"))
    s.add(extra(more.tent(0, 0, 1, "#d9762b", "#1f6f78"), 330, 800, 1.2))
    a, b = s.at(0, .5), s.at(1)
    old = s.add(Person(620, 832, "#a8396b", "#d9b27a", "turban", "#f7f3ea", s=1.16, seated=True, hatc="#d9762b", front=(20, -60), back=(-30, -56)))
    old.head.at["r"] = 15
    old.head.shut(0)
    messenger = angel(1050, 200, o=0, s=.95)
    messenger.kids.append(Node(cloud(-60, 60, 1.5), size=1.4))
    messenger.kids.append(Node(cloud(90, 72, 1.2, -1), size=1.4))
    s.add(messenger.to(.4, 1.6, o=1, y=400).swing("y", 8, 3))
    messenger.figure.talk((a, s.D - .4))
    old.head.to(1.6, .8, r=-8)
    vision = Node(None, kids=[portrait("diadem", None, s=1.1).to(b - .2, .5, o=0), later(portrait("helmet", "#4a3626", s=1.1), b, .5)])
    s.add(thought(720, 330, vision, t=a + .3, s=.85))
    old.front.hold(b + .3, 60, -130, .7)
    s.cam((0, 0, 50, 1.14), (s.D, 30, 30, 1.24))

    # seven years
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(sky("gold"), Node(rect(L, T, WIDE, HIGH, lg("#8f9fb8", "#e6edf5")), depth=.15, o=0, size=.3).to(a - .8, 1, o=1), drift(170, 1, 300, 10))
    s.add(ridge([(-240, 480), (200, 380), (560, 460), (900, 340), (1300, 420), (1860, 380)], .45, 500, 122, [ROCK[1], ROCK[4], ROCK[0]]), meadow(660, *SAND, step=92))
    white = Node(meadow(660, "#ffffff", "#d5e2ef", flowers=False).art, depth=.85, size=.75, o=0)
    s.add(white.to(a - .8, 1, o=1))
    lone = s.add(giv_rides(-200, 850, s=.82))
    lone.step(0, a, x=760, period=1.1)
    lone.front.hold(.8, 20, -196, .6).hold(a - 1, 40, -104, .6)
    lone.head.swing("r", 6, 2.4, 0, .6, a)
    lone.hide(a - .5, .4)
    man = s.add(giv(700, 832, seated=True, front=(60, -70), o=0).show(a - .5, .4))
    s.add(later(fire(900, 826, 100, 100, 6, 4, 24), a - .4, .4), later(Node(None, 900, 780, glow=[300, "#f9a03c66"]), a - .4, .4))
    s.add(later(Node(P("M820 830V740M980 830V740M812 748H988", "none", INK, 8) + P("M820 830V740M980 830V740M812 748H988", "none", "#7a4a2a", 5) + P(cr([(860, 748), (880, 724), (930, 724), (946, 748), (920, 770), (880, 768)], True), "#a8562a", INK, 1.6), size=1.2), a - .4, .4))
    man.front.hold(a + 1, 78, -110, .6).hold(a + 1.9, 26, -110, .5)
    man.head.talk((a + 2.3, s.D))
    s.add(snow(120, o=0).to(a - .6, .8, o=1))
    s.cam((0, -60, 50, 1.16), (a - .5, 0, 50, 1.14), (s.D, 0, 80, 1.42))

    # by a clear spring
    s = f.shot(2, 2)
    s.add(sky("day"), sun(1240, 170), drift(170, 1, 300, 12), far_hills(None, 430, .35, 25), meadow(650, "#cfe8b4", "#8fc08c"), trees(("blossom", 1150, 750, 420), ("cypress", 1420, 750, 330), ("blossom", 160, 760, 340)))
    s.add(spring(980, 806, .95))
    a, b, c = s.at(1), s.at(2), s.at(2, .45)
    man = s.add(giv(-80, 832))
    youth = s.add(prince(1010, 772, flip=-1))
    cup = extra(P("M-12 -10H12L8 12H-8Z", GOLD, INK, 1.3), 2, 8, size=1.8)
    youth.front.hand.add(cup)
    youth.front.hold(.1, 66, -120, .5)
    s.add(Node(None, 1010, 620, glow=[330, "#ffe9a077"]).swing("s", .06, 2.2))
    man.walk(0, 2.6, x=560)
    man.front.hold(2.6, 18, -140, .5)
    youth.walk(a - .5, .9, x=860, y=826, pace=.4)
    youth.talk((a, a + 1.8))
    youth.front.hold(a, 88, -140, .5).hold(b - .2, 60, -120, .4)
    man.front.hold(a + .8, 40, -120, .4).hold(b - .2, 84, -150, .5)
    man.head.to(a + .6, .4, r=-6)
    man.talk((b - .1, c + .4))
    mark = Node(C(0, 0, 8, "#241914"), 0, 22, size=2.4, o=0, kids=[Node(None, glow=[60, "#ffe9a0ff"])])
    youth.front.add(mark.show(c, .4))
    youth.front.hold(c - .2, 90, -160, .5)
    kneel = s.add(giv(600, 834, seated=True, front=(50, -120), back=(36, -110), o=0).show(c + 1.6, .3))
    man.walk(c + .6, .6, x=600, pace=.3)
    man.hide(c + 1.65, .3)
    kneel.lean(c + 1.9, 12, .6)
    s.cam((0, 40, 50, 1.16), (a, 20, 50, 1.22), (s.D, -40, 70, 1.5))

    # the black horse
    s = f.shot(3, 0, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[0], ROCK[4]], 430, .35, 35), meadow(640, "#bcd0a0", "#86a880"), trees(("cypress", 1400, 750, 340), ("blossom", 1240, 750, 330)))
    a = s.at(1)
    m = a * .5
    horse = s.add(behzad(1700, 850, flip=-1))
    mother = s.add(farangis(290, 830))
    man = s.add(giv(150, 836))
    youth = s.add(prince(480, 830))
    youth.front.hold(.4, 60, -120, .5)
    mother.front.hold(.8, 80, -160, .5)
    mother.talk((.6, m))
    saddle = extra(P(cr([(-52, 10), (-44, -18), (-20, -12), (16, -12), (40, -26), (52, 8), (30, 24), (-34, 26)], True), "#7a3b22", INK, 1.8) + P("M-34 4Q0 -4 38 2", "none", GOLD, 4) + P("M-10 22V52M-18 52H-2", "none", GOLD, 4), 4, 16, size=1.4)
    youth.front.hand.add(saddle)
    youth.back.hold(.4, 50, -100, .5)
    horse.step(m - 1.2, 2.4, x=1010, period=.9)
    youth.walk(m, 1.6, x=680, pace=.45)
    horse.hold.to(a, .8, r=7)
    tear = lambda t: Node(P("M0 -9Q8 4 0 8Q-8 4 0 -9Z", "#cfe8fa", "#4b7fa8", 1.4), 846, 640, o=0, size=2).to(t, .1, o=1).to(t + .1, 1.2, IN, y=790).to(t + 1.2, .2, o=0)
    for i in range(3):
        s.add(tear(a + .9 + i * .9))
    youth.front.hold(a + .2, 110, -170, .6)
    saddle.to(a + .2, .3, o=0)
    youth.head.to(a + .6, .6, r=9)
    mother.front.hold(a + .8, 16, -142, .6)
    s.cam((0, -60, 50, 1.14), (a, 0, 50, 1.2), (s.D, 0, 60, 1.52))

    # three against an army
    s = f.shot(3, 2)
    s.add(sky("gold"), sun(1260, 170), drift(170, 1, 300, 14), far_hills([ROCK[4], ROCK[2]], 430, .35, 45), meadow(650, *SAND, step=92))
    a = s.at(1)
    three = [s.add(h) for h in (mother_rides(-60, 836), prince_rides(-330, 850), giv_rides(-620, 850))]
    for h, x in zip(three, (900, 620, 330)):
        h.gallop(0, a - .4, x=x)
    three[0].gallop(a - .3, 2.2, x=1800)
    three[1].gallop(a - .3, 2.6, x=1800)
    man = three[2]
    man.gallop(a - .4, .8, x=820)
    man.to(a + .5, .3, sx=-1)
    foes = [s.add(knight(-260 - i * 150, 800 + i % 2 * 30, i, s=.6)) for i in range(4)]
    chief = s.add(Horse(-420, 852, .76, 1, "#d9ccba", "#1f6f78", "#8d8478", robe="#fbf0dc", trousers="#1f6f78", hat="helmet", beard="#f7f3ea", motif="#c98f28"))
    for i, h in enumerate(foes):
        h.gallop(a - .2, 1.6, x=530 - i * 140, ease=OUT)
        pike = spear(210)
        h.front.hand.add(pike)
        h.front.hold(0, 104, -112, .1)
        aim(h.front, pike, 0, 76, .1)
    chief.gallop(a, 1.6, x=170, ease=OUT)
    man.front.hand.add(later(blade(150, 1.15), a))
    man.front.hold(a + .3, 40, -250, .4)
    t = a + 1.5
    for i, h in enumerate(foes):
        man.front.hold(t, 130, -180, .18, IN).hold(t + .25, 40, -250, .3)
        s.add(Node(None, 660, 640, o=0, dust=dict(n=14, box=[-6, -6, 6, 6], vy=-40, sway=46, life=.5, size=[1.5, 3.6], colors=["#fff6c0", "#f9d35c"])).to(t + .16, .05, o=1).to(t + .4, .2, o=0))
        h.to(t + .2, .25, sx=-1)
        h.gallop(t + .3, 1.8, x=-500)
        t += .6
    chief.to(t, .3, sx=-1)
    chief.gallop(t + .1, 1.8, x=-500)
    man.gallop(a + 1.2, 2.4, x=700)
    s.add(dustcloud(520, 836, 700, "#e8cfae77", 40, o=0).to(a, .6, o=1))
    s.cam((0, -40, 50, 1.14), (a, 20, 50, 1.2), (s.D, 0, 50, 1.26))

    # the boatman
    s = f.shot(4, 0, 3)
    s.add(sky("dawn"), drift(170, 1, 300, 10), far_hills(None, 420, .35, 55), water(560, 330, depth=.95))
    shore = Node(P(cr([(L, 660), (300, 668), (720, 700), (900, 760), (960, 960), (L, 960)], True), lg("#cfe2b4", "#9dc08c"), INK, 1.8) + field(L, 710, 740, 860, 62, .95), size=.8)
    skiff = Node(P(cr([(-170, -40), (-110, 6), (0, 16), (110, 6), (170, -44), (128, 40), (-120, 42)], True), "#8a5a3c", INK, 2) + P(cr([(-160, -24), (-100, 18), (0, 28), (100, 18), (160, -28)]), "none", GOLD, 4), 1110, 770, size=1.1).swing("r", 2, 3).swing("y", 5, 2.6)
    man_ = Person(1080, 760, "#5a6a4a", None, "cap", "#4a3626", s=1.04, flip=-1, hatc="#c4382f", front=(40, -110))
    s.add(man_, skiff, shore)
    a, b = s.at(1), s.at(2)
    man_.swing("y", 5, 2.6)
    s.add(behzad(200, 820, s=.72))
    mother, hero, youth = s.add(farangis(420, 806, s=1.04)), s.add(giv(790, 832)), s.add(prince(600, 836))
    man_.talk((.2, a - .4))
    man_.front.hold(.3, 90, -150, .5).shake(1, a - .6, 12, .6).hold(a, 34, -110, .6)
    wants = [Node(None, kids=[Horse(0, 86, .4, 1, "#1d1a24", "#c4382f", "#0f0c14")]), Node(helmet(0, 0, 1.9), 0, 40, size=1.6), Node(None, 0, 10, kids=[portrait("diadem", None, True, s=1.15)]), Node(None, 0, 10, kids=[portrait("diadem", None, s=1.15)])]
    step = (a - 1.4) / 4
    for i, w in enumerate(wants):
        s.add(thought(970, 320, w, t=.6 + i * step, s=.85).to(.6 + (i + 1) * step - .1, .3, o=0))
    hero.front.hold(.9, 70, -90, .5)
    hero.head.to(1.4, .4, r=-6)
    hero.turn(a - .3, -1)
    hero.talk((a, s.D - .4))
    hero.front.hold(a, 84, -170, .5).hold(b, 90, -130, .6)
    youth.head.to(a + .6, .6, r=-5)
    youth.nod(b + 1.4, 9)
    s.add(thought(740, 345, Node(None, kids=[Horse(0, 78, .36, 1, "#e9e2d6", "#c98f28", "#b9ada0", robe="#2f7a56", trousers="#c98f28", hat="crown", beard="#241914"), Node(P(cr([(-120, 70), (-70, 58), (-20, 70), (30, 58), (80, 70), (124, 60), (124, 104), (-120, 104)], True), "#8fb0cf", "#4b5f74", 2), size=1.2)]), t=a + .2, s=.95))
    s.cam((0, 60, 40, 1.14), (a, 40, 50, 1.2), (s.D, -40, 60, 1.34))

    # into the flood
    s = f.shot(4, 3)
    s.add(sky("dawn"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["day"])), depth=.15, o=0, size=.3).to(s.at(1), 1.4, o=1), sun(1100, 180), drift(170, 1, 300, 12), far_hills(None, 420, .3, 65))
    s.add(water(540, 420, depth=.95, speed=40))
    a, b = s.at(1), s.at(2)
    riders = [prince_rides(300, 800, s=.76), mother_rides(60, 790, s=.7), giv_rides(-170, 800, s=.74)]
    front = P(cr([(L - 100 + i * 110, 14 * (-1) ** i) for i in range(22)] + [(L + WIDE + 300, 420), (L - 100, 420)], True), lg("#9fc0dc", "#5d7da3"), "#eef5fb", 3)
    ripples = "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(30, 180):.0f}q30 -12 60 0", "none", "#eef5fb", 2) for _ in range(50))
    s.add(*riders)
    s.add(Node(front + ripples, 0, 764, size=.8).swing("x", 40, 3.6).swing("y", 6, 2.2))
    left = Node(P(cr([(L, 640), (100, 650), (330, 700), (400, 790), (420, 960), (L, 960)], True), lg("#dfe0b0", "#a9a870"), INK, 1.8) + field(L, 700, 330, 860, 62, .9), size=.8)
    right = Node(P(cr([(L + WIDE, 620), (1320, 640), (1090, 690), (1010, 790), (980, 960), (L + WIDE, 960)], True), lg("#cfe8b4", "#8fc08c"), INK, 1.8) + field(1110, 700, L + WIDE, 860, 56, 1), size=.8)
    s.add(left, right)
    lead = riders[0]
    lead.front.hold(0, 40, -190, .1)
    lead.back.hold(0, 26, -186, .1)
    lead.head.to(0, .1, r=-10)
    s.add(Node(None, 300, 560, glow=[340, "#fff0b088"]).to(1.6, 1, o=0))
    lead.front.hold(1.4, 108, -80, .5)
    lead.back.hold(1.4, 30, -60, .5)
    lead.head.to(1.4, .5, r=0)
    for i, (h, x) in enumerate(zip(riders, (1000, 800, 600))):
        h.step(1.5 + i * .3, a + 1 - 1.5 - i * .3, x=x, period=1)
        h.hold.swing("r", 4, 1.7, i * .3, 1.8, a + .6)
        h.hide(a + .8, .3)
    out = [prince_rides(1320, 836, s=.74), mother_rides(1200, 800, s=.62), giv_rides(1440, 796, s=.66)]
    order = [out[1], out[2], out[0]]
    for h in order:
        s.add(h)
        later(h, a + .8, .3)
    out[0].front.hold(a + 1.4, 60, -230, .5).shake(a + 2, s.D, 12, .6)
    out[2].front.hold(a + 1.6, 60, -230, .5).shake(a + 2.2, s.D, 12, .7)
    late = [knight(-300, 770, 1, s=.54), knight(-440, 790, 2, s=.54), Horse(-240, 836, .76, 1, "#6a3a2a", "#1b3a3a", "#1b1118", robe="#7c1f2c", trousers="#1b3a3a", hat="crown", beard="#1b1118")]
    for h, x in zip(late, (180, 20, 250)):
        s.add(h)
        h.gallop(b - .8, 1.4, x=x, ease=OUT)
    late[2].rear(b + .8, -22, .4, .4)
    late[2].front.hold(b + .6, 60, -240, .4).shake(b + 1, s.D, 20, .3)
    s.cam((0, -140, 30, 1.18), (1.6, -100, 30, 1.14), (a, 60, 40, 1.12), (s.D, 90, 30, 1.09))
    return f
