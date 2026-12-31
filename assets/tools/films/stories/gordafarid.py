"""Gordafarid, the girl in armour."""
from cast import *
from sets import *
from stage import Film


def sohrab(x, y, **k):
    """Sohrab on his horse."""
    return Horse(x, y, **{"s": .84, "col": "#8a5a3c", "cloth": "#1f6f78", "mane": "#3b2016", "robe": "#c4382f", "trousers": "#2b4fa0", "hat": "helmet", "motif": "#f0d078", **k})


def rider(x, y, **k):
    """Gordafarid on horseback, her hair under a helmet; .free is her hair without it."""
    look = {"s": .82, "col": "#e9e2d6", "cloth": "#a8396b", "mane": "#b9ada0", "robe": "#7a559c", "trousers": "#d9762b", "motif": "#f0d078", **k}
    h = Horse(x, y, hat="helmet", **look)
    h.free = Horse(0, 0, hat="none", female=True, **look).head
    h.free.at["o"] = 0
    h.rider.kids.insert(-1, h.free)
    return h


def maiden(x, y, **k):
    return Person(x, y, "#7a559c", "#f0c25a", "none", female=True, **{"motif": "#f0d078", "s": 1.12, **k})


def old_man(x, y, **k):
    return Person(x, y, "#2b4fa0", "#d9b27a", "turban", "#f7f3ea", **{"hatc": "#1f6f78", "s": 1.1, **k})


def fortress(x=800, y=690, w=700, h=430, night=False, **k):
    return Node(more.castle(x, y, w, h, "#d5e2ef", "#8fb0cf", door=False, top="#fbf6ea"), depth=.9, size=.9, **k)


def shield(s=1):
    return Node(C(0, 0, 50, "#8a2433", INK, 2) + C(0, 0, 40, "none", GOLD, 4) + shamseh(0, 0, 24, 12) + "".join(C(33 * math.cos(q), 33 * math.sin(q), 4, GOLD, INK, .8) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.25)), s=s, size=1.3)


def film():
    f = Film("gordafarid", "#4a2a5a")
    plain = lambda seed, gate=0: [sky("day"), drift(160, 1, 300, 12), drift(280, .8, 1000, 10, -1), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .3, seed)]

    # the White Fortress
    s = f.shot(0)
    s.add(*plain(4), fortress(1060, 640, 420, 330), meadow(630, *SAND, step=92))
    a, b = s.at(1), s.at(2)
    lead = s.add(sohrab(-250, 836))
    men = [s.add(knight(-560 - i * 200, 820 + (i % 2) * 24, i, s=.68)) for i in range(4)]
    lead.gallop(0, a, x=420)
    for i, k in enumerate(men):
        k.front.hand.add(spear(200))
        k.gallop(0, a, x=230 - i * 160)
    foe = s.add(Horse(1900, 846, .8, -1, "#2b2630", "#d9762b", "#0f0c14", robe="#1f6f78", trousers="#8a2433", hat="helmet", beard="#241914"))
    foe.front.hand.add(spear(220))
    foe.gallop(b - .8, 2, x=900)
    lead.front.hand.add(lance := spear(240))
    lead.front.hold(b, 120, -120, .4)
    lead.gallop(b + .5, .8, x=600)
    s.add(flash(b + 1.25, .5))
    foe.rider.to(b + 1.3, .7, IN, r=-74, y=120, x=-150)
    foe.rider.to(b + 2.3, .4, o=0)
    foe.gallop(b + 2, 1.6, x=2100)
    down = Person(0, 0, "#1f6f78", None, "helmet", "#241914", s=1)
    s.add(lying(down, 1060, 846, 84, o=0).to(b + 2.2, .3, o=1))
    s.cam((0, -40, 40, 1.12), (b, 40, 40, 1.16), (s.D, 20, 50, 1.26))

    # she arms herself
    s = f.shot(1, 0, 2.5)
    s.add(*hall(560, a="#8fb0cf", b="#a8396b", bg="#f3efe2"))
    s.add(rug(800, 620, 1000, 220, "#4a2a5a", "#1f6f78"))
    a, b = s.at(1), s.at(2)
    dad = s.add(old_man(1130, 820, flip=-1))
    girl = s.add(maiden(640, 826, s=1.2, front=(30, -108)))
    girl.head.to(.6, .7, r=-6)
    girl.front.hold(a, 20, -150, .6).hold(a + 1.4, 60, -190, .5)
    girl.head.to(a, .6, r=8).to(a + 1.4, .4, r=-4)
    girl.talk((a + .4, b - .3))
    hat = Node(helmet(0, 0, 1.12 * 1.2), 1500, 500, o=0, size=1.4)
    s.add(hat.to(b - .2, .3, o=1).to(b, 1.3, x=640 + 4, y=826 - 240 * 1.2).to(b + 1.32, .05, o=0))
    girl.front.hold(b + .5, 34, -250, .8).hold(b + 1.6, 40, -108, .6)
    girl.back.hold(b + .5, -24, -250, .8).hold(b + 1.6, -34, -100, .6)
    armed = Person(640, 826, "#7a559c", None, "helmet", s=1.2, motif="#f0d078", front=(40, -108), back=(-34, -100), o=0)
    s.add(armed.to(b + 1.3, .15, o=1))
    girl.hide(b + 1.4, .2)
    s.add(flash(b + 1.3, .35))
    s.cam((0, 40, 50, 1.16), (b, -60, 50, 1.3), (s.D, -110, 40, 1.5))

    # like a thunderstorm
    s = f.shot(1, 2.5)
    s.add(sky("storm"), drift(160, 1.2, 300, 20, c="#dfe7ee", c2="#5d7da3"), far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .3, 4), fortress(-140, 660, 420, 380), meadow(640, *SAND, step=92))
    a, c = s.at(1), s.at(3)
    girl = s.add(rider(-250, 846))
    girl.gallop(0, a - .2, x=560, ease=OUT)
    girl.rear(a, -24, .4, .5)
    girl.front.hand.add(spear(220))
    girl.front.hold(a, 60, -250, .4)
    girl.head.talk((a, c - .2))
    s.add(dustcloud(300, 850, 500, "#e8cfae88", 30))
    lead = s.add(sohrab(1330, 850, flip=-1))
    men = [s.add(knight(1560 + i * 150, 820, i, s=.66, flip=-1)) for i in range(2)]
    lead.head.talk((c + .5, s.D - .3))
    lead.front.hold(c, 80, -230, .6)
    s.add(flash(.7, .6), flash(1, .35))
    s.cam((0, -120, 40, 1.2), (a, -40, 40, 1.2), (c, 60, 40, 1.16), (s.D, 160, 50, 1.4))

    # arrows
    s = f.shot(2, 0, 2)
    s.add(*plain(4), fortress(-140, 640, 420, 330), meadow(630, *SAND, step=92))
    a = s.at(1)
    girl = s.add(rider(300, 820))
    girl.front.hand.add(bow(0, 0, 90))
    girl.front.hold(.1, 120, -200, .4)
    girl.back.hold(.1, 60, -196, .4)
    girl.gallop(0, a * .33, x=700, y=790)
    girl.gallop(a * .36, a * .3, x=420, y=846)
    girl.gallop(a * .68, a * .32, x=640, y=800)
    lead = s.add(sohrab(1230, 850, flip=-1))
    guard = shield(1.15)
    lead.front.hand.add(guard)
    lead.front.hold(.3, 104, -150, .4)
    for i in range(int((a - .8) / .42)):
        t = .6 + i * .42
        s.add(arrow(t, 780, 560, 1100 + (i % 3) * 14, 650 + (i * 37) % 90, .3, stay=False))
    lead.gallop(a, .9, x=860)
    lead.back.hand.add(spear(250))
    lead.back.hold(a - .1, 110, -150, .3)
    s.add(flash(a + .85, .5))
    girl.hold.to(a + .9, .3, r=-9).to(a + 1.6, .4, r=0)
    girl.rider.to(a + .9, .35, r=-26).to(a + 1.8, .5, r=0)
    s.cam((0, 0, 40, 1.1), (s.D, 0, 50, 1.28))

    # she cuts the spear and rides
    s = f.shot(2, 2, 4)
    s.add(*plain(4), fortress(-140, 640, 420, 330), meadow(630, *SAND, step=92))
    a = s.at(1)
    girl = s.add(rider(480, 840))
    lead = s.add(sohrab(1060, 850, flip=-1))
    whole = Node(P("M0 0H-300", "none", INK, 9) + P("M0 0H-300", "none", "#a8743f", 6) + P("M-296 -10L-340 0L-296 10Z", "#dfe7ee", INK, 1.4), 1000, 600, size=1.2)
    half1 = Node(P("M0 0H-150", "none", INK, 9) + P("M0 0H-150", "none", "#a8743f", 6), 1000, 600, size=1.2, o=0)
    half2 = Node(P("M0 0H-150", "none", INK, 9) + P("M0 0H-150", "none", "#a8743f", 6) + P("M-146 -10L-190 0L-146 10Z", "#dfe7ee", INK, 1.4), 850, 600, size=1.2, o=0)
    s.add(whole.to(1.35, .02, o=0), half1.to(1.35, .02, o=1).to(a, .5, o=0), half2.to(1.35, .02, o=1).to(1.4, .8, IN, y=850, r=-130).to(a + 1, .4, o=0))
    girl.front.hand.add(blade(165, 1.1))
    girl.front.hold(.3, 60, -250, .5).hold(1.2, 126, -150, .16, IN)
    s.add(flash(1.33, .5))
    lead.front.hold(.05, 90, -140, .1)
    girl.head.to(a - .4, .4, r=-7)
    girl.to(a + .6, .3, sx=-1)
    girl.gallop(a + .9, s.D - a - .8, x=-120)
    lead.gallop(a + 1.4, s.D - a - 1.3, x=420)
    s.cam((0, -20, 50, 1.3), (a, -40, 50, 1.26), (s.D, -120, 40, 1.12))

    # her hair falls free
    s = f.shot(2, 4)
    s.add(*plain(4), fortress(-200, 640, 420, 330), meadow(630, *SAND, step=92))
    a, b = s.at(1), s.at(2)
    girl = s.add(rider(860, 830, flip=-1))
    lead = s.add(sohrab(1480, 850, flip=-1))
    girl.gallop(0, 2, x=640)
    lead.gallop(0, 1.9, x=960)
    lead.front.hold(1.1, 150, -230, .5)
    hat = Node(helmet(0, 0, 1.0), 640 - 4, 830 - (206 + 60 + 152 + 70) * .82 + 70, o=0, size=1.4)
    girl.head.to(1.9, .05, o=0)
    girl.free.to(1.9, .05, o=1).swing("r", 5, 2.2, 0, 2, s.D)
    s.add(hat.to(1.88, .04, o=1).to(1.95, .7, OUT, x=790, y=480, r=50).to(2.7, .9, IN, x=850, y=850, r=200))
    lead.front.hold(2.8, 60, -130, .7)
    girl.to(a - .2, .3, sx=1)
    lead.head.talk((a, b - .2))
    lead.front.hold(a, 80, -200, .6)
    rope = P(cr([(0, 0), (-90, -60), (-190, -50), (-260, 0)]), "none", "#5a3620", 5) + P(cr([(-250, 0), (-300, -20), (-340, 6), (-300, 34), (-254, 20)], True), "none", "#5a3620", 5)
    s.add(Node(rope, 900, 560, sx=.05, o=0, size=1.1).to(b + .4, .05, o=1).to(b + .45, .4, OUT, sx=1))
    lead.front.hold(b, 60, -250, .3).hold(b + .35, 110, -160, .3)
    girl.front.hold(b + .8, 30, -140, .4)
    s.add(petals(700, 300, 900, 20, o=0).to(2, .8, o=1))
    s.cam((0, -40, 40, 1.2), (a, -20, 30, 1.34), (s.D, -40, 30, 1.5))

    # the clever words
    s = f.shot(3, 0, 6)
    s.add(*plain(4), fortress(-240, 640, 420, 330), meadow(630, *SAND, step=92))
    a, b, c = s.at(1), s.at(3), s.at(5)
    crowd = [s.add(knight(1330 + i * 120, 790 + (i % 2) * 20, i, s=.5, flip=-1)) for i in range(4)] + [s.add(soldier(100 + i * 90, 780, i, s=.8)) for i in range(4)]
    girl = s.add(rider(560, 840))
    girl.head.at["o"], girl.free.at["o"] = 0, 1
    lead = s.add(sohrab(1050, 850, flip=-1))
    girl.free.to(.5, .8, r=-6).swing("r", 3, 2.6)
    girl.free.talk((a, s.D - .3))
    girl.front.hold(a, 100, -190, .7).hold(b, 90, -130, .7).hold(s.at(4), -20, -230, .7).hold(c, 90, -160, .7)
    lead.head.to(1, .8, r=8)
    lead.head.to(b, .7, r=-3)
    lead.front.hold(a, 60, -130, .7)
    for i, k in enumerate(crowd[:4]):
        k.head.swing("r", 5, .8, i * .2, s.at(2), b)
    s.cam((0, 0, 40, 1.14), (s.D, 0, 20, 1.44))

    # the gate closes
    s = f.shot(3, 6)
    s.add(sky("dusk"), drift(170, 1, 1000, 10), far_hills([ROCK[4], ROCK[2]], 430, .3, 4), fortress(160, 690, 760, 460), meadow(680, *SAND, step=92, depth=.9))
    gx = 540
    s.add(Node(P(archp(-110, 0, 220, 330), "#17122b", GOLD, 8), gx, 694, depth=.9))
    girl = s.add(rider(1700, 846, flip=-1))
    girl.head.at["o"], girl.free.at["o"] = 0, 1
    a = s.at(1)
    doors = [Node(P(f"M0 0V-210Q{8 * q} -280 {104 * q} -322V0Z", "#7a3b22", INK, 2) + "".join(C(q * 56, -40 - k * 44, 5, GOLD, INK, .8) for k in range(5)), gx - 104 * q, 694, sx=.1, depth=.9) for q in (1, -1)]
    lead = s.add(sohrab(2000, 856, flip=-1))
    girl.step(0, a, x=760)
    girl.gallop(a, .8, x=gx, y=730, s=.6)
    girl.to(a + .55, .25, o=0)
    lead.step(0, a + .4, x=1010)
    s.nodes += doors
    for d in doors:
        d.to(a + .9, .35, IN, sx=1)
    s.nodes.remove(lead)
    s.add(lead)
    lead.rear(a + 1.3, -20, .3, .3)
    s.cam((0, 100, 40, 1.12), (s.D, -90, 40, 1.3))

    # from the wall
    s = f.shot(4)
    s.add(sky("dusk"), drift(150, 1, 200, 10), twinkle(16))
    girl = maiden(560, 520, s=1.2)
    s.add(girl, Node(more.castle(-160, 1300, 1300, 860, "#d5e2ef", "#8fb0cf", door=False, top="#fbf6ea"), size=.8), meadow(860, *SAND, step=92))
    a, b = s.at(1), s.at(3)
    girl.head.talk((.5, s.D - 1))
    girl.hold.swing("y", -5, .4, 0, .3, a - .2)
    girl.head.to(0, .6, r=9)
    girl.front.hold(a, 90, -210, .6).hold(b, 84, -150, .6)
    girl.front.shake(a + .8, b - .2, 14, .6)
    lead = s.add(sohrab(1330, 906, flip=-1, s=.62))
    lead.head.at["r"] = -14
    lead.front.hold(a + 1, 40, -140, .7)
    s.cam((0, -60, -40, 1.24), (b, 60, 0, 1.16), (s.D, 60, 10, 1.22))

    # the secret way
    s = f.shot(5, 0, 2)
    s.add(*hall(560, a="#8fb0cf", b="#a8396b", bg="#d9d3c2", night=True))
    a = s.at(1)
    dad = s.add(old_man(560, 836, seated=True, s=1.2, front=(76, -76)))
    s.add(Node(rect(-110, -50, 220, 14, "#7a3b22", INK, 1.6) + P("M-96 -36V8M96 -36V8", "none", INK, 10) + P("M-92 -56L-20 -60L70 -56L60 -50H-86Z", "#fffaf0", INK, 1.4), 690, 836, size=1.3), candle(780, 780, .8))
    pen = extra(P("M0 8L-7 -56L4 -62L6 6Z", "#d9762b", INK, 1.2), 0, 0, 1, r=30)
    dad.front.hand.add(pen)
    dad.front.shake(.2, a - .3, 7, .4)
    way = Node(P(archp(-100, 0, 200, 270), "#0d0b1a", GOLD, 7) + "".join(P(f"M{-86 + k * 10} {-k * 16}H{86 - k * 10}", "none", "#4d477f", 3) for k in range(6)), 1240, 730)
    s.add(way)
    folk = [maiden(900, 830, s=1.06)] + [lady(1000 - i * 260, 836 - (i % 2) * 16, i, s=1) if i % 2 else noble(1000 - i * 260, 836, i, s=1) for i in range(1, 6)]
    for i, p in enumerate(folk):
        p.at["x"] = 300 - i * 170 - 500
        s.add(p)
        p.walk(a - 1.8 + i * .15, 3.4 + i * .5, x=1240, y=760, s=.8, pace=.42)
        p.to(a + 1.2 + i * .62, .4, o=0) if a + 1.6 + i * .62 < s.D else None
    folk[0].front.hand.add(Node(flame([(0, 0), (4, -16), (-3, -32), (3, -50)], 12), 0, 0, size=1.6, kids=[Node(None, glow=[200, "#f9b84c66"])]))
    folk[0].front.hold(0, 70, -170, .1)
    s.wash("#0d1a47", (0, .2), (s.D, .25))
    s.cam((0, -140, 70, 1.34), (a, 0, 50, 1.16), (s.D, 160, 50, 1.3))

    # those who are left
    s = f.shot(5, 2)
    s.add(sky("dawn"), sun(1250, 170, 1.1), drift(170, 1, 300, 12), fortress(-240, 660, 2100, 420), meadow(660, *SAND, step=92))
    s.add(Node(P(archp(-120, 0, 240, 330), "#fbe3b0", GOLD, 8), 800, 664, depth=.9))
    for q in (1, -1):
        d = Node(P(f"M0 0V-210Q{8 * q} -280 {114 * q} -322V0Z", "#7a3b22", INK, 2), 800 - 114 * q, 664, depth=.9)
        s.add(d.to(.6, 1.4, sx=.1))
    for i, x in enumerate((1020, 1140, 1260)):
        p = s.add((lady if i == 1 else noble)(800 + i * 10, 720, i + 1, s=.72, o=0, flip=1))
        p.show(1.7 + i * .3, .3)
        p.walk(1.8 + i * .3, 1.5, x=x, y=812 + (i % 2) * 22, s=1.02, pace=.36)
        p.turn(3.3 + i * .3, -1)
        p.front.hold(3.5 + i * .3, 40, -168, .5)
        p.back.hold(3.5 + i * .3, 30, -160, .5)
        p.lean(3.9 + i * .3, 9, .7)
    lead = s.add(sohrab(-260, 850))
    lead.gallop(0, 1.9, x=600, ease=OUT)
    lead.head.to(2.1, .5, r=-8).to(3.6, .6, r=9)
    lead.front.hold(3.8, 80, -170, .7)
    s.add(Node(None, 0, 0, dust=dict(n=14, box=[500, 600, 1400, 860], vx=60, vy=-8, sway=16, life=5, size=[4, 8], colors=["#c98f28", "#8aa04a"], shape="petal")))
    s.cam((0, 0, 50, 1.12), (s.D, -40, 60, 1.4))
    return f
