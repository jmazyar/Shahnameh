"""Akvan the demon."""
from cast import *
from sets import *
from stage import Film


def ass(x, y, **k):
    """The golden wild ass."""
    return Horse(x, y, **{"s": .66, "col": "#e9b83a", "cloth": "#e9b83a", "mane": "#241914", **k})


def akvan(x, y, s=1, flip=1, **k):
    return Div(x, y, s, flip, "#d9a24a", "#8a5a2a", "#241914", "#3b2016", "#7d1f14", **k)


def monster(x, y, s=1, flip=1, c="#3f7f86", **k):
    o = P(cr([(-190, -20), (-120, -70), (0, -92), (110, -66), (170, -20), (120, 20), (60, 6), (110, 40), (20, 66), (-110, 50)], True), c, INK, 2) + P("M60 6L74 24L84 8L96 26L106 12L118 24L122 18", "none", "#fff", 3) + C(70, -44, 11, "#f9d35c", INK, 1.6) + C(73, -43, 4.6, "#111")
    o += P(cr([(-60, -84), (-30, -140), (30, -150), (20, -88)], True), "#c4382f", INK, 1.6) + "".join(P(f"M{-110 + (i % 6) * 26} {-44 + (i // 6) * 24}q10 14 22 0", "none", "#dfe7c8", 1.6) for i in range(18))
    o += P(cr([(-184, -20), (-250, -80), (-226, -14), (-256, 46), (-176, 14)], True), "#c4382f", INK, 1.6)
    return Node(o, x, y, s=s, sx=flip, wave=[10, .8, 1.4, 0, 0, 1], size=1, **k)


def sea(y=560):
    out = [Node(rect(L, y, WIDE, 800, lg("#5d8fb8", "#1f3f6a")), size=.4)]
    for k in range(3):
        crest = P(cr([(L - 100 + i * 60, 26 * (i % 2)) for i in range(40)] + [(L + WIDE + 200, 900), (L - 100, 900)], True), ("#6f9cc4", "#4d7ba8", "#33608f")[k], "#eef5fb", 3)
        out.append(Node(crest, 0, y + k * 95, size=.8).swing("x", 34, 5 - k * .7, k * .3).swing("y", 9, 3 + k * .4, k * .25))
    return out


def film():
    f = Film("akvan", "#5a3a1c")

    # the herdsman
    s = f.shot(0, 0, 3)
    s.add(*hall(560, a="#1f6f78", b="#d9762b"))
    s.add(rug(), seat(1040, 742, "#1f6f78", s=1.15))
    a = s.at(1)
    ruler = s.add(Person(1040, 698, "#f0c25a", "#2b4fa0", "crown", "#241914", s=1.14, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    man = s.add(Person(120, 820, "#8a5a3c", None, "cap", "#8d8478", s=1.08, hatc="#c98f28"))
    man.walk(0, 1.8, x=560)
    man.lean(1.9, 16, .5).lean(2.7, 0, .4)
    man.talk((a, s.D - .4))
    man.front.hold(a, 90, -170, .6).shake(a + 1, s.D - .4, 9, .9)
    hero = s.add(rostam(1330, 836, s=1.12, flip=-1, seated=True))
    small = Node(None, kids=[ass(0, 84, s=.36)])
    s.add(thought(740, 262, small, t=a + .6, s=1.1))
    small.kids[0].gallop(a, s.D - a)
    s.cam((0, -40, 50, 1.16), (s.D, 0, 30, 1.24))

    # the king knows
    s = f.shot(0, 3)
    s.add(*hall(560, a="#1f6f78", b="#d9762b"))
    s.add(rug(), seat(800, 742, "#1f6f78", s=1.2))
    a, b = s.at(1), s.at(2)
    ruler = s.add(Person(800, 698, "#f0c25a", "#2b4fa0", "crown", "#241914", s=1.2, seated=True, front=(18, -142), back=(-54, -70)))
    ruler.front.hold(a, 80, -180, .5)
    ruler.talk((a, s.D - 1.2))
    d = akvan(0, 100, .33, 1, club=False)
    d.pose(0, (-30, -40), (30, -50), .01)
    s.add(thought(1060, 268, d, t=a - .3, s=1.05, light="#7d1f1488"))
    sits = s.add(rostam(400, 836, s=1.16, seated=True))
    hero = s.add(rostam(400, 830, s=1.16, o=0).show(b + 1.2, .3))
    sits.hide(b + 1.25, .3)
    hero.walk(b + 1.7, .8, x=490, pace=.4)
    hero.nod(b + 2.6)
    s.cam((0, 30, 50, 1.26), (s.D, 0, 50, 1.2))

    # the hunt
    s = f.shot(1, 0, 3)
    s.add(sky("gold"), sun(1250, 180), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 430, .35, 5), meadow(650, *SAND, step=92))
    a, b = s.at(1), s.at(2)
    hero = s.add(rakhsh(-300, 850, True, s=.82))
    hero.gallop(.2, a - .2, x=330)
    gold = s.add(ass(1800, 836, flip=-1, o=1))
    gold.gallop(a - .8, 1.2, x=1050)
    gold.to(a + .5, .2, sx=1)
    gold.gallop(a + .8, 1.4, x=1260)
    hero.gallop(a + .3, 1.6, x=600)
    hero.front.hold(a + .3, 60, -250, .4).hold(a + 1.4, 126, -190, .3, IN)
    loop = P(cr([(0, 0), (170, -80), (380, -60), (520, 10)]), "none", "#5a3620", 5) + P(cr([(520, -10), (590, -34), (640, 10), (590, 54), (524, 34)], True), "none", "#5a3620", 5)
    s.add(Node(loop, 720, 560, sx=.05, o=0, size=1.1).to(a + 1.5, .05, o=1).to(a + 1.55, .5, OUT, sx=1).to(a + 2.4, .4, o=0))
    puff = lambda t, x: Node(None, x, 700, o=0, dust=dict(n=50, box=[-130, -110, 130, 110], vx=-60, vy=-40, sway=30, life=1.1, size=[5, 18], colors=["#f9d35cbb", "#fff3b0aa", "#e8b93a99"])).to(t, .1, o=1).to(t + .6, .8, o=0)
    gold.to(a + 2.2, .3, o=0)
    s.add(puff(a + 2.1, 1260))
    if s.D > b + 1.4:
        again = s.add(ass(420, 780, s=.56, o=0))
        again.to(b, .2, o=1).gallop(b, 1.4, x=900)
        again.to(b + 1.2, .3, o=0)
        s.add(puff(b + 1.1, 860))
        hero.front.hold(b, 50, -120, .5)
        hero.head.to(b + .4, .4, r=-9)
    s.cam((0, -100, 50, 1.16), (a, 40, 40, 1.12), (s.D, 40, 50, 1.2))

    # tired
    s = f.shot(1, 3)
    s.add(sky("night"), twinkle(), moonlight(300, 170), far_hills(more.NIGHT, 440, .35, 15), meadow(640, "#7fa58c", "#4f7d6c"))
    s.add(trees(("blossom", 1420, 760, 420), ("cypress", 1240, 740, 300)))
    a = s.at(1)
    s.add(Node(P(cr([(-170, 0), (-90, -22), (60, -26), (180, -4), (110, 26), (-90, 28)], True), "#8fb0cf", "#4b5f74", 2) + "".join(P(f"M{-100 + i * 46} {-4 + (i % 2) * 14}q14 -7 30 0", "none", "#eef5fb", 2) for i in range(5)), 1080, 790, size=1.2))
    ride = s.add(rakhsh(-200, 850, True, s=.82))
    ride.step(0, a - .4, x=520, period=1.7)
    ride.head.to(.5, 1.5, r=16)
    ride.hide(a - .1, .5)
    alone = s.add(rakhsh(520, 850, s=.82, o=0))
    alone.show(a - .1, .4)
    hero = rostam(0, 0, s=1.04, front=(20, -112), back=(-20, -106))
    hero.head.shut(0)
    bed = lying(hero, 860, 846, -30, o=0)
    s.add(bed.show(a, .5).to(a + .4, 1, r=-88))
    alone.hold.to(a + 1, .8, r=2)
    s.cam((0, -60, 50, 1.16), (s.D, 40, 90, 1.4))

    # lifted to the sky
    s = f.shot(2, 0, 2)
    s.add(sky("night"), twinkle(), moonlight(300, 170), drift(200, 1.2, 900, 10, c="#8fa3d6", c2="#2b4fa0"), far_hills(more.NIGHT, 460, .35, 15), meadow(660, "#7fa58c", "#4f7d6c"))
    a = s.at(1)
    hole = Node(P(cr([(-260, 0), (-120, -26), (120, -28), (260, 0), (120, 30), (-130, 30)], True), "#2a1c12", INK, 2), 820, 800, o=0, size=1.1)
    s.add(hole.to(a + 1, .3, o=1))
    clod = Node(P(cr([(-250, -10), (-120, -30), (120, -30), (250, -8), (190, 50), (60, 96), (-60, 90), (-190, 56)], True), lg("#8a5a3c", "#4a2f1c"), INK, 2) + P(cr([(-250, -10), (-120, -30), (120, -30), (250, -8), (120, 14), (-130, 14)], True), "#7fa58c", INK, 1.6) + field(-190, -14, 200, 8, 44, .7), size=1.2)
    hero = rostam(0, 0, s=1.0, front=(20, -112), back=(-20, -106))
    hero.head.shut(0)
    lift = Node(None, 820, 806, kids=[clod, lying(hero, 120, -16, -88)])
    beast = akvan(1200, 800, 1.1, -1, o=0, club=False)
    s.add(beast.to(.3, .9, o=1))
    beast.pose(.1, (-20, -20), (30, -30), .1).pose(a - .6, (-72, -10), (-76, -10), .8)
    s.add(Node(None, 820, 820, o=0, dust=dict(n=50, box=[-260, -20, 260, 20], vy=-70, sway=30, life=1.1, size=[4, 14], colors=["#8a5a3c99", "#4a2f1c88"])).to(a, .3, o=1).to(a + 1.6, .8, o=0))
    s.add(lift)
    lift.swing("x", 3, .2, 0, a, a + 1)
    lift.to(a + 1, 1.6, y=262)
    beast.to(a + .2, .5, x=1090)
    beast.pose(a + 1, (-172, -12), (150, 20), 1.6)
    beast.to(a + 1, 1.6, x=850)
    lift.to(a + 3, s.D - a - 3, IN, y=60) if s.D > a + 3.6 else None
    beast.to(a + 3, s.D - a - 3, IN, y=620) if s.D > a + 3.6 else None
    s.cam((0, 0, 50, 1.16), (a, 10, 40, 1.12), (a + 1, 5, 30, 1.1), (s.D, 0, -118, 1.0))

    # choose
    s = f.shot(2, 2)
    s.add(sky("dawn"), drift(150, 1.4, 200, 20), drift(640, 1.8, 1100, 16, -1), Node(rocks([(L + i * 260, 900 - (i % 2) * 60) for i in range(10)], 160, 90, None, 2), depth=.3, size=.75))
    beast = akvan(900, 1050, 1.25, -1, club=False)
    s.add(beast)
    beast.pose(0, (-172, -12), (165, 10), .01)
    hero = rostam(0, 0, s=1.02, front=(20, -112), back=(-20, -106))
    hero.head.shut(0, .8)
    bed = lying(hero, 110, -16, -88)
    lift = Node(None, 830, 404, kids=[clod, bed]).swing("y", 7, 2.4)
    s.add(lift)
    bed.to(1, .7, r=-40)
    hero.front.hold(1.2, 60, -200, .5)
    beast.head.swing("y", 5, .4, 0, s.at(1), s.D - .4)
    s.cam((0, 0, 0, 1.1), (s.D, 10, -20, 1.24))

    # the clever answer
    s = f.shot(3)
    s.add(sky("dawn"), drift(150, 1.4, 300, 20))
    s.add(ridge([(-240, 640), (0, 520), (240, 600), (470, 700), (560, 900)], .8, 420, 110, None, 5))
    water_ = Node(None, kids=sea(720))
    s.add(water_)
    a, b, c = s.at(1), s.at(2), s.at(3)
    beast = akvan(830, 1080, 1.1, -1, club=False)
    beast.pose(0, (-172, -12), (165, 10), .01)
    s.nodes.insert(-1, beast)
    hero = rostam(0, 0, s=1.0, front=(20, -146), back=(-20, -106), seated=False)
    bed = lying(hero, 60, -16, -34)
    lift = Node(None, 770, 505, s=.9, kids=[clod, bed]).swing("y", 6, 2.4, 0, 0, c)
    s.add(lift)
    hero.talk((a, c - .3))
    hero.front.hold(a, 60, -190, .6).hold(b, 90, -130, .6)
    beast.head.swing("y", 9, .3, 0, c, c + 1.2)
    beast.pose(c + .5, (-200, 10), (190, 10), .5).pose(c + 1.1, (-70, 0), (60, 0), .25, IN)
    lift.to(c + 1.1, .9, IN, x=1240, y=900, r=80)
    s.add(Node(None, 1240, 760, o=0, dust=dict(n=70, box=[-60, -10, 60, 20], vy=-260, vx=0, sway=70, life=.9, size=[4, 12], colors=["#ffffffdd", "#bcd8ec"])).to(c + 1.8, .1, o=1).to(c + 2.5, .6, o=0))
    lift.to(c + 2.1, .3, o=0)
    s.cam((0, 0, 0, 1.12), (c, 0, 0, 1.2), (s.D, 90, 40, 1.12))

    # the sea
    s = f.shot(4, 0, 1)
    s.add(sky("storm"), drift(150, 1.2, 400, 14, c="#dfe7ee", c2="#5d7da3"))
    waves = sea(520)
    s.add(waves[0], waves[1])
    fish = [monster(1330, 640, .8, -1), monster(130, 690, .7, 1, "#7a559c")]
    s.add(fish[0].to(.6, 1.6, x=1020).to(2.6, 1.2, x=1500, y=820), waves[2])
    hero = s.add(rostam(620, 850, s=1.14))
    hero.front.hand.add(blade(165, 1.1))
    hero.swing("y", 14, 1.7).swing("r", 5, 1.7, .3)
    hero.back.hold(.1, -76, -150, .3).shake(.6, s.D, 26, .8)
    for k in range(int((s.D - 1) / 1.3)):
        hero.front.hold(.8 + k * 1.3, 44, -240, .35).hold(1.3 + k * 1.3, 122, -170, .16, IN)
    s.add(fish[1].to(s.D * .45, 1.5, x=400).to(s.D * .45 + 1.8, 1.2, x=-200, y=860))
    s.add(flash(2.46, .35), waves[3])
    s.add(Node(None, 620, 720, dust=dict(n=40, box=[-150, -10, 150, 20], vy=-120, sway=40, life=.8, size=[3, 9], colors=["#ffffffcc", "#bcd8ec"])))
    s.cam((0, -60, 40, 1.14), (s.D, 30, 40, 1.24))

    # the herd
    s = f.shot(4, 1)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 700, 12), far_hills(None, 430, .35, 25), meadow(650))
    herd = [Horse(560 + i * 230, 800 + (i % 3) * 26, .62, 1, c, c, m) for i, (c, m) in enumerate((("#8a5a3c", "#3b2016"), ("#e9e2d6", "#b9ada0"), ("#2b2630", "#0f0c14"), ("#a8794a", "#5a3620"), ("#c9b8a0", "#8d8478")))]
    ride = rakhsh(-260, 856, True, s=.84)
    s.add(*herd, ride)
    for i, h in enumerate(herd):
        h.gallop(1.2 + i * .1, s.D - 1.3 - i * .1, x=h.at["x"] + 1300, period=.5 + i * .02)
    ride.gallop(0, s.D, x=1050)
    ride.front.hold(1, 60, -250, .5).shake(1.6, s.D, 16, .5)
    s.add(dustcloud(700, 860, 1300, "#e8dfbe66", 40))
    s.cam((0, -80, 50, 1.12), (s.D, 100, 40, 1.18))

    # the last fight
    s = f.shot(5)
    s.add(sky("dusk"), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[2], ROCK[0]], 430, .35, 35), meadow(650, "#c9c68c", "#94955f"))
    s.add(Node(P(cr([(-170, 0), (-90, -22), (60, -26), (180, -4), (110, 26), (-90, 28)], True), "#8fb0cf", "#4b5f74", 2), 800, 770, size=1.2))
    b = s.at(3)
    beast = s.add(akvan(1150, 850, 1.14, -1))
    beast.pose(0, (-20, -20), (30, -30), .01).pose(s.at(1), (-140, 20), (34, -60), .6)
    beast.head.swing("y", 5, .4, 0, s.at(1), b)
    hero = s.add(rakhsh(-260, 856, True, s=.86))
    hero.step(0, b - .6, x=400)
    hero.front.hold(b - .5, 60, -250, .4).hold(b + .2, 126, -200, .2, IN)
    s.add(Node(loop, 520, 560, sx=.05, o=0, size=1.1).to(b + .3, .05, o=1).to(b + .35, .3, OUT, sx=1.02).to(b + 1.6, .3, o=0))
    beast.pose(b + .6, (10, -10), (20, -20), .3)
    hero.gallop(b + 1, .8, x=640)
    hero.front.hand.add(extra(P("M0 40V-110", "none", INK, 12) + P("M0 40V-110", "none", "#8a5a3c", 8) + C(0, -130, 34, "#8793a3", INK, 2) + "".join(C(24 * math.cos(q), -130 + 24 * math.sin(q), 5, GOLD, INK, 1) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.25)), 0, 0, 1, r=165, o=0).to(b + .9, .2, o=1))
    hero.front.hold(b + 1, 50, -260, .3).hold(b + 1.7, 126, -170, .16, IN)
    s.add(flash(b + 1.84, .8))
    beast.to(b + 1.9, .8, IN, r=80, x=1260, y=880).to(b + 2.9, .7, o=0)
    s.add(dustcloud(1180, 850, 600, "#8a5a3c66", o=0).to(b + 2.5, .2, o=1))
    s.cam((0, 40, 20, 1.08), (b, 20, 30, 1.14), (s.D, 0, 50, 1.26))

    # what Ferdowsi says
    s = f.shot(6)
    s.add(sky("gold"), sun(1240, 180), far_hills(None, 440, .35, 45), meadow(650))
    s.add(trees(("blossom", 180, 760, 440), ("cypress", 1470, 750, 360), ("cypress", 1350, 740, 260)))
    a = s.at(1)
    s.add(rug(720, 730, 640, 130, "#14504f", "#7c1f2c"))
    poet = s.add(Person(640, 830, "#fbf0dc", "#2b4fa0", "turban", "#f7f3ea", s=1.24, seated=True, hatc="#c98f28", front=(84, -76), back=(-50, -70)))
    s.add(extra(more.book(0, 0, 1), 760, 800, 1.1))
    poet.front.hand.add(extra(P("M0 10L-8 -60L4 -66L6 8Z", "#d9762b", INK, 1.2), 0, 0, 1, r=30))
    poet.front.shake(.4, a - .3, 6, .5)
    poet.talk((.5, s.D - 1.6))
    poet.front.hold(a, 80, -170, .7)
    shade = Node(None, kids=[Node(None, kids=[akvan(0, 110, .42, -1, club=False)]).to(a + 1, 1.2, o=0), portrait("turban", "#241914", hatc="#c4382f", s=1.25).to(0, .01, o=0).to(a + 1, 1.2, o=1)])
    s.add(thought(1080, 260, shade, t=.6, s=1.1))
    s.add(petals(800, 220, 1500, 30))
    s.cam((0, 20, 40, 1.14), (s.D, 0, 40, 1.24))
    return f
