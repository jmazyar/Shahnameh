"""Bahram Gur in India."""
from cast import *
from sets import *
from stage import Film

BROWN = "#d9a87c"


def bahram(x, y, **k):
    return Person(x, y, "#c4382f", "#2b4fa0", "diadem", "#241914", **{"s": 1.14, "motif": "#f0d078", **k})


def messenger(x, y, **k):
    """Bahram when he does not say who he is."""
    return Person(x, y, "#c4382f", None, "turban", "#241914", **{"s": 1.14, "sash": "#2b4fa0", **k})


def bahram_rides(x, y, hat="diadem", **k):
    return Horse(x, y, **{"s": .8, "col": "#e9e2d6", "cloth": "#2b4fa0", "mane": "#b9ada0", "robe": "#c4382f", "trousers": "#2b4fa0", "hat": hat, "beard": "#241914", **k})


def shangol(x, y, hat="crown", **k):
    return Person(x, y, "#7a559c", "#d9762b", hat, "#5a4a40", **{"s": 1.16, "motif": "#f0d078", "skin": BROWN, **k})


def indian(x, y, n=0, **k):
    robe, sash, hat, beard = [("#fbf0dc", "#c4382f", "#2f7a56", "#241914"), ("#f0c25a", "#7a559c", "#c4382f", None), ("#9cc7a6", "#d9762b", "#7a559c", "#8d8478"), ("#e39f8f", "#1f6f78", "#2b4fa0", "#241914")][n % 4]
    return Person(x, y, robe, None, "turban", beard, **{"sash": sash, "hatc": hat, "skin": BROWN, "motif": "#c98f28", "front": (30, -108), "back": (-26, -104), **k})


def daughter(x, y, n=0, **k):
    """n=0 is Sepinud."""
    robe, coat, veil = [("#1f6f78", "#f3a9c0", "#f0c25a"), ("#d9762b", None, "#9cc7a6"), ("#a8396b", None, "#fbf0dc")][n]
    return Person(x, y, robe, coat, "veil", female=True, **{"hatc": veil, "skin": BROWN, "motif": "#fbf0dc", "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def palm(x, y, h, **k):
    o = P(rib([(0, 0), (h * .05, -h * .4), (0, -h * .8)], [15, 11, 9], 16), "#a8794a", INK, 1.6) + "".join(P(f"M{h * .045 - 11:.0f} {-h * u:.0f}q11 7 22 0", "none", "#5a3620", 1.6) for u in (.1, .2, .3, .4, .5, .6, .7))
    for a in (-168, -140, -112, -66, -38, -10, 8, 172):
        c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
        o += feather([(0, -h * .8), (c * h * .2, -h * .8 + d * h * .17), (c * h * .4, -h * .8 + d * h * .16 + h * .1)], [5, 17, 1], "#5f9a5a", "#3f7a4a", 7, "#d9c86a", 1.2)
    return Node(o + "".join(C(dx, -h * .8 + 8, 7, "#c98f28", INK, 1) for dx in (-10, 2, 13)), x, y, size=1, **k)


def karg(x, y, s=1, flip=1, **k):
    """The beast with the horn."""
    c, c2 = "#8a7f96", "#5d5570"
    o = union([rib([(X, -90), (X + 4, -40), (X, 0)], [34, 24, 22]) for X in (-120, -84, 74, 110)] + [cr([(-160, -110), (-140, -190), (-40, -210), (60, -206), (130, -180), (150, -120), (90, -70), (-90, -66)], True), cr([(110, -190), (160, -190), (222, -140), (262, -100), (250, -72), (196, -70), (130, -90)], True)], c, 2)
    o += P(cr([(-60, -206), (-40, -150), (-64, -80)]), "none", c2, 5) + P(cr([(72, -204), (86, -150), (66, -84)]), "none", c2, 5) + "".join(C(-130 + (i * 37) % 210, -100 - (i * 53) % 84, 4, c2) for i in range(26))
    o += P(rib([(236, -106), (262, -160), (252, -226)], [24, 15, 0], 16), "#f3ead8", INK, 1.8) + P(rib([(200, -136), (212, -164), (208, -186)], [15, 9, 0], 10), "#f3ead8", INK, 1.5)
    o += C(180, -136, 9, "#f9d35c", INK, 1.6) + C(183, -135, 4, "#c4382f") + P("M168 -150q14 -8 26 4", "none", INK, 4) + P("M206 -80Q232 -76 252 -84", "none", INK, 2.4) + P(cr([(130, -186), (112, -222), (146, -206)], True), c, INK, 1.8) + P(rib([(-158, -150), (-186, -120), (-180, -80)], [6, 5, 9]), c, INK, 1.4)
    return Beast(o, x, y, s, flip, **k)


def stuck(t, x, y, r):
    """An arrow in a beast, from t on."""
    return Node(P("M-52 0H20", "none", INK, 5) + P("M-52 0H20", "none", "#a8743f", 3) + P("M-52 0l-12 -8h18l8 8l-8 8h-18Z", "#f7f3ea", INK, .9), x, y, r=r, o=0, size=1.2).to(t, .03, o=1)


def axe():
    return extra(P("M0 34V-120", "none", INK, 11) + P("M0 34V-120", "none", "#8a5a3c", 7) + P(cr([(2, -116), (44, -138), (58, -100), (44, -62), (2, -84)], True), "#c9d3de", INK, 1.8) + P(cr([(46, -136), (56, -100), (46, -64)]), "none", "#fff", 3), 0, 0, r=170)


def hidden(node):
    """The same piece, not to be seen before show()."""
    node.at["o"] = 0
    return node


def jungle(kind="day", ground=("#a9cf8c", "#6f9a5a")):
    pal = [("#cfe6c0", "#7fb07a", "#3f7a4a"), ("#e2e6b0", "#a9bd6a", "#6f8a3a"), ("#c0e0d0", "#6fae98", "#2f6f60")]
    return [sky(kind), far_hills(pal, 430, .35, 9), meadow(640, *ground)]




def film():
    f = Film("bahram-dragon", "#1f5a6a")
    court = hall(560, a="#d9762b", b="#7a559c", arch=(800, 330, 420))
    green = jungle()
    evening = jungle("dusk", ("#c9c68c", "#94955f"))
    fronds = [palm(110, 770, 520, depth=.8), palm(1500, 780, 560, depth=.8)]

    # the proud king of India
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), sun(300, 180), drift(170, 1, 700, 14), green[1], green[2], palm(180, 760, 480, depth=.8), palm(1380, 760, 540, depth=.8))
    big = s.add(elephant(420, 836, 1.2, cl="#7c1f2c"))
    lord = shangol(-20, -196, s=.95, seated=True, front=(60, -110), back=(-46, -70))
    big.hold.add(lord)
    big.walk(0, s.D, x=800)
    lord.front.hold(.8, 90, -170, .6).shake(1.4, s.D, 14, .7)
    lord.talk((1, s.D))
    for i in range(4):
        p = s.add(indian((60, 180, 1000, 1120)[i], 826 + i % 2 * 14, i, front=(40, -120)))
        p.front.hand.add(spear(220))
        p.walk(0, s.D, x=p.at["x"] + 380, pace=.7)
    s.cam((0, -60, 50, 1.16), (s.D, 60, 60, 1.24))

    # Bahram writes, and leaves his crown behind
    s = f.shot(0, 1, 2)
    s.add(*hall(560, a="#1f6f78", b="#c4382f"), rug(), seat(560, 742, "#5a1f2b", s=1.2))
    mid = s.D * .55
    ruler = s.add(bahram(560, 697, seated=True, s=1.18, front=(50, -84), back=(48, -70)))
    page = Node(more.scroll(0, 0, .8), 640, 580, r=8, size=1.2)
    s.add(page.to(mid - .5, .5, o=0))
    ruler.head.to(.1, .4, r=10)
    ruler.front.hand.add(extra(P("M0 8L-7 -56L4 -62L6 6Z", "#fbf6ea", INK, 1.2), 0, 0, 1, r=150).to(mid - .5, .3, o=0))
    ruler.front.shake(.2, mid - .8, 10, .4)
    ruler.head.to(mid - .6, .4, r=0)
    ruler.hide(mid, .3)
    s.add(Node(crown(0, 0, 1), 560, 690, o=0, size=1.6).to(mid + .1, .3, o=1))
    man = s.add(messenger(700, 826, s=1.2, o=0, front=(50, -120)))
    man.front.hand.add(Node(more.scroll(0, 0, .5), 0, 0, r=-60, size=1.2))
    man.show(mid, .3)
    man.walk(mid + 1, s.D - mid - .9, x=1160, pace=.5)
    s.cam((0, -140, 50, 1.3), (mid, -120, 50, 1.26), (s.D, 80, 50, 1.2))

    # to India
    s = f.shot(0, 2)
    s.add(sky("day"), sun(1240, 170), drift(160, 1, 300, 14), green[1], Node(more.castle(980, 690, 480, 300, more.OR, more.PU, win=((1050, 580, 90, 130, ""), (1300, 580, 90, 130, ""))) + "".join(P(cr([(X - 60, 392), (X - 70, 350), (X, 270), (X + 70, 350), (X + 60, 392)], True), GOLD, INK, 2) + P(f"M{X} 276V236", "none", INK, 4) for X in (1100, 1350)), depth=.8, size=.9), green[2], *fronds)
    ride = s.add(bahram_rides(-200, 846, "turban"))
    ride.step(0, s.D, x=880, period=.95)
    for i in range(2):
        s.add(knight(-430 - i * 220, 820, i + 1, s=.68)).step(0, s.D, x=640 - i * 240, period=.95)
    guard = s.add(indian(1130, 826, 0, flip=-1))
    guard.front.hand.add(spear(220))
    guard.front.hold(s.D * .55, 60, -140, .5)
    guard.talk((s.D * .55, s.D))
    s.cam((0, -120, 40, 1.14), (s.D, 110, 50, 1.26))

    # better than anyone
    s = f.shot(1, 0, 2)
    s.add(*green, *fronds, seat(1240, 700, "#7a559c", s=1))
    lord = s.add(shangol(1240, 662, s=1.02, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    for i, x in enumerate((1050, 1410, 250, 130)):
        p = s.add(indian(x, 740, i, s=.92, flip=-1 if x > 700 else 1))
        p.front.hold(s.at(1) + 1.6 + i * .1, 60, -200, .4).shake(s.at(1) + 2.1, s.D, 12, .4)
    a = s.at(1)
    man = s.add(messenger(-100, 836, s=1.2, front=(60, -130)))
    man.walk(0, 1.3, x=560, pace=.4)
    foe = s.add(Person(960, 836, "#d9762b", None, "none", "#241914", s=1.26, flip=-1, skin="#c98f62", sash="#2f7a56"))
    foe.walk(a - 1.3, .9, x=690, pace=.3)
    foe.front.hold(a - .6, 70, -150, .4)
    foe.back.hold(a - .6, 50, -110, .4)
    man.front.hold(a - .6, 80, -130, .4)
    man.back.hold(a - .6, 60, -100, .4)
    for p in (man, foe):
        p.hold.swing("x", 7, .7, 0, a - .3, a + .5)
    foe.to(a + .5, .5, OUT, y=690, r=-60, x=640).to(a + 1, .5, IN, y=850, r=-88, x=900)
    man.front.hold(a + .5, 60, -240, .4)
    man.back.hold(a + .5, 40, -236, .4)
    s.add(dustcloud(960, 846, 240, o=0).to(a + 1.4, .1, o=1).to(a + 2, .4, o=0))
    foe.hide(a + 1.9, .3)
    board = Node(P("M-30 60L0 -40L30 60", "none", "#7a4a2a", 9) + C(0, -40, 62, "#fbf6ea", INK, 2) + C(0, -40, 42, "#c4382f", INK, 1.4) + C(0, -40, 22, "#f0c25a", INK, 1.4) + C(0, -40, 7, INK), 1010, 780, o=0, size=1.2)
    s.add(board.show(a + 1.9, .3))
    shoot = a + 2.8
    man.front.hand.add(hidden(bow(0, 0, 90, 1)).show(a + 1.9, .2))
    man.front.hold(a + 1.9, 98, -112, .5)
    man.back.hold(a + 1.9, 40, -116, .5)
    s.add(arrow(shoot, 690, 706, 985, 740, .25))
    man.back.hold(shoot, 4, -120, .2)
    lord.head.to(a + 1, .4, r=9)
    lord.front.hold(shoot + .3, 60, -150, .4)
    s.cam((0, -40, 50, 1.16), (a, 0, 50, 1.2), (s.D, 80, 50, 1.26))

    # afraid
    s = f.shot(1, 2, 7)
    s.add(*court, rug(), seat(1060, 742, "#7a559c", s=1.2))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    lord = s.add(shangol(1060, 697, s=1.18, flip=-1, seated=True, front=(18, -142), back=(-54, -70)))
    wise = s.add(indian(1330, 826, 2, s=1.06, flip=-1))
    guess = Node(None, kids=[portrait("turban", s=1.1).to(1.7, .5, o=0), portrait("crown", s=1.1, x=0)])
    guess.kids[1].at["o"] = 0
    guess.kids[1].to(1.7, .5, o=1)
    s.add(thought(800, 262, guess, t=.5).to(a, .7, o=0))
    lord.talk((.6, a - .3))
    lord.head.to(a, .5, r=10).to(b - .5, .5, r=-2)
    lord.front.hold(a + .3, 20, -100, .5)
    lord.hold.swing("x", 1.5, .25, 0, a, b - .6)
    man = s.add(messenger(-80, 830, s=1.2))
    man.walk(b - 2, 2, x=520, pace=.45)
    man.lean(b, 14, .4).lean(b + .7, 0, .4)
    lord.talk((b, s.D - .4))
    lord.front.hold(b, 90, -150, .6).hold(c, 70, -190, .6).hold(d, 96, -130, .6)
    wild, cat = karg(60, 84, .5, -1), lion(-150, 84, .42, -1)
    s.add(thought(780, 262, wild, cat, t=b + .5, s=1.15))
    cat.to(c + .6, 1.8, x=-300).to(c + 1.8, .5, o=0).swing("y", -8, .4, 0, c + .6, c + 2.4)
    wild.walk(c, d - c, x=10)
    man.front.hold(d + .2, 30, -130, .4)
    man.nod(d + .3, 10, .4)
    s.cam((0, 160, 60, 1.36), (b - .6, 120, 50, 1.3), (s.D, 0, 50, 1.2))

    # the beast in the forest
    s = f.shot(1, 7)
    s.add(sky("dawn"), *jungle("dawn", ("#8fbf80", "#4f8350"))[1:])
    s.add(*[palm(x, 750 + i % 2 * 24, h, depth=.8) for i, (x, h) in enumerate(((-60, 560), (130, 480), (330, 420), (640, 400), (1010, 430), (1260, 540), (1460, 470), (1640, 560)))])
    a = s.at(1)
    man = s.add(messenger(-140, 836, s=1.2))
    man.walk(0, a - .4, x=420, pace=.45)
    beast = s.add(karg(1700, 836, 1.25, -1))
    beast.walk(0, a, x=1180, pace=.5)
    s.add(dustcloud(1300, 846, 500, "#d9d3a066", o=0).to(a, .3, o=1).to(a + 3, .5, o=0))
    weapon = hidden(bow(0, 0, 90, 1)).show(a - .6, .2)
    man.front.hand.add(weapon)
    man.front.hold(a - .6, 98, -128, .4)
    man.back.hold(a - .6, 40, -130, .4)
    places = [(60, -190, 160), (120, -170, 172), (-20, -180, 150), (30, -120, 184), (90, -140, 176)]
    for i, (x, y, r) in enumerate(places):
        t = a - .1 + i * .36
        s.add(arrow(t, 560, 690, 1180 - x * 1.25 - 40, 836 + y * 1.25, .25, stay=False))
        beast.hold.add(stuck(t + .25, x, y, r))
        beast.hold.to(t + .25, .08, x=-10).to(t + .35, .2, x=0)
        man.back.hold(t, 10, -130, .12).hold(t + .16, 40, -130, .2)
    e = a + 1.8
    weapon.hide(e - .1, .2)
    man.front.hand.add(hidden(blade(165, 1.1)).show(e, .2))
    man.front.hold(e, 40, -240, .4)
    man.walk(e, .8, x=790, pace=.3)
    man.front.hold(e + .85, 126, -110, .16, IN)
    s.add(flash(e + .98, .8))
    beast.to(e + 1, .9, IN, r=16, sy=.72, y=884, x=1200)
    man.front.hold(e + 2, 60, -60, .6)
    s.cam((0, -120, 50, 1.2), (a, 0, 50, 1.14), (s.D, 30, 60, 1.28))

    # his men beg him
    s = f.shot(2, 0, 2)
    s.add(*evening[:2], sun(260, 220), evening[2], *fronds)
    a = s.at(1)
    lord = s.add(shangol(1080, 826, s=1.2, flip=-1))
    lord.talk((.2, a - .2))
    lord.front.hold(.3, 90, -180, .5).shake(1, a, 9, .8).hold(a, 20, -110, .5)
    drake = Dragon(-60, 10, .34, -1, "#2f7f86", "#e6d79a")
    s.add(thought(880, 262, drake, t=.7, s=1.1))
    man = s.add(messenger(680, 826, s=1.2))
    men = [s.add(noble(x, 830 + i * 8, n, s=1.04)) for i, (x, n) in enumerate(((330, 0), (190, 3)))]
    beg = [s.add(noble(x, 834, n, s=1.06, seated=True, front=(76, -130), back=(60, -124), o=0)) for x, n in ((530, 0), (390, 3))]
    for i, (p, q) in enumerate(zip(men, beg)):
        p.walk(a - .5, .7, x=q.at["x"], pace=.3)
        p.hide(a + .3, .2)
        q.show(a + .25, .2)
        q.talk((a + .5 + i, s.D - 1.2 + i))
        q.front.shake(a + .6, s.D, 9, .5)
        q.head.at["r"] = -8
    man.turn(a + .3, -1)
    man.front.hold(a + 1, 50, -190, .5)
    man.head.to(a + 1.4, .3, r=-7).to(a + 1.8, .3, r=7).to(a + 2.2, .3, r=0)
    s.cam((0, 100, 40, 1.24), (a, 0, 50, 1.2), (s.D, -120, 60, 1.34))

    # the dragon in the river
    s = f.shot(2, 2, 3)
    s.add(sky("storm"), drift(150, 1.2, 300, 16, c="#dfe7ee", c2="#5d7da3"), evening[1], evening[2])
    drake = Dragon(1080, 470, 1.05, -1, "#2f7f86", "#e6d79a", points=((-560, 330), (-470, 210), (-350, 300), (-230, 220), (-250, 90), (-120, 20), (0, 0)), w=48)
    bank_ = P(cr([(940, 1040), (880, 800), (1010, 720), (1200, 690), (1500, 676), (1880, 670), (1880, 1040)], True), lg("#9fc0da", "#4d7ba8"), "#4b5f74", 2.4)
    ripple = "".join(P(f"M{x} {y}q22 -9 44 0t44 0", "none", "#eef5fb", 2) for x, y in ((1260, 712), (1480, 716), (1130, 750), (1360, 752), (1600, 756), (1000, 800), (1220, 800), (1440, 806)))
    s.add(Node(bank_, size=1), drake)
    front_ = P(cr([(940, 1040), (900, 830), (1060, 776), (1240, 760), (1500, 756), (1880, 750), (1880, 1040)], True), lg("#7fa8cc", "#3f6a98"), "none", 0)
    s.add(Node(front_, size=.9), Node(ripple, size=1).swing("x", 20, 4))
    s.add(Node(None, 1400, 770, dust=dict(n=24, box=[-200, -8, 260, 10], vy=-60, sway=20, life=.9, size=[3, 8], colors=["#ffffffbb"])))
    man = s.add(messenger(380, 836, s=1.2))
    weapon = bow(0, 0, 90, 1)
    man.front.hand.add(weapon)
    man.front.hold(.1, 98, -150, .3)
    man.back.hold(.1, 42, -148, .3)
    man.lean(.1, -5, .3)
    drake.blow(.6, 1.6)
    n = 5
    for i in range(n):
        t = .5 + i * (s.D * .34 - .5) / n
        x, y = ((-120, 24), (-236, 100), (-214, 200), (-60, 8), (-330, 270))[i]
        s.add(arrow(t, 520, 660, 1080 - x * 1.05 - 30, 470 + y * 1.05, .3, stay=False))
        drake.add(stuck(t + .3, x + 24, y, 176))
        drake.head.to(t + .3, .1, r=-14).to(t + .42, .25, r=0)
        man.back.hold(t, 10, -140, .12).hold(t + .16, 42, -148, .22)
        s.add(Node(C(0, 0, 9, "#8fd05a"), 520, 660, o=0, size=1.3).to(max(.02, t - .15), .1, o=.8).to(t, .1, o=0))
    e = s.D * .39
    weapon.to(e - .2, .2, o=0)
    steel, chop = hidden(blade(165, 1.15)), hidden(axe())
    man.front.hand.add(steel.show(e - .1, .1).hide(e + 1.2, .1))
    man.back.hand.add(chop.show(e + 1.2, .1))
    man.lean(e - .2, 0, .3)
    man.walk(e - .2, .9, x=760, pace=.3)
    drake.to(e - .1, .8, x=1010, y=520)
    man.front.hold(e, 40, -240, .4).hold(e + .85, 110, -170, .16, IN)
    man.back.hold(e + .2, -40, -120, .4).hold(e + 1.2, 20, -236, .35).hold(e + 1.75, 100, -170, .16, IN).hold(e + 2.5, -40, -90, .5)
    man.front.hold(e + 1.2, 40, -110, .4)
    s.add(flash(e + .98, .6), flash(e + 1.88, .8))
    drake.head.to(e + 1, .2, r=-18).to(e + 1.3, .3, r=0).to(e + 1.9, .9, IN, y=250, r=60)
    drake.to(e + 1.9, 1, IN, y=640, x=1060)
    s.cam((0, 0, 30, 1.1), (e, 20, 40, 1.14), (s.D, 0, 60, 1.26))

    # cheers, and fear
    s = f.shot(2, 3)
    s.add(*court, rug(), seat(800, 742, "#7a559c", s=1.2))
    a, b = s.at(1), s.at(2)
    man = s.add(messenger(330, 826, s=1.2))
    folk = [s.add(indian(x, 820 + i % 2 * 18, i, s=1.02, flip=1 if x < 330 else -1)) for i, x in enumerate((80, 200, 460, 570))]
    for i, p in enumerate(folk):
        p.front.hold(.2 + i * .12, 60, -226, .4).shake(.6, a - .3, 18, .4)
        p.swing("y", -9, .42, i * .3, .3, a - .3)
        p.talk((.3, a - .4))
        p.walk(a - .1, 1.4, x=p.at["x"] - 800, pace=.3)
        p.turn(a - .3, -1)
    man.front.hold(.3, 60, -190, .5)
    man.turn(a - .3, -1)
    man.walk(a - .1, 1.4, x=-470, pace=.3)
    lord = s.add(shangol(800, 697, s=1.18, seated=True, flip=-1, front=(20, -110), back=(-54, -70)))
    lord.hold.swing("x", 1.5, .25, 0, 1, a)
    lord.turn(a, 1)
    lord.talk((a, b - .2))
    lord.front.hold(a, 70, -170, .5).hold(b, 40, -90, .6)
    wise = [s.add(indian(x, 826 + i * 8, n, s=1.1, flip=-1)) for i, (x, n) in enumerate(((1080, 2), (1210, 0), (1340, 1)))]
    for i, p in enumerate(wise):
        p.head.to(b + i * .15, .3, r=-8).to(b + .4 + i * .15, .3, r=8).to(b + .8 + i * .15, .3, r=-6).to(b + 1.2, .3, r=0)
        p.front.hold(b + i * .1, 66, -184, .4)
    wise[0].talk((b, s.D - .6))
    s.cam((0, -140, 50, 1.2), (a, -60, 50, 1.2), (s.D, 150, 60, 1.34))

    # three daughters
    s = f.shot(3, 0, 3)
    s.add(*hall(560, a="#c4382f", b="#1f6f78"), rug(800, 640, 1000, 200, "#14504f", "#d9762b"))
    a, b = s.at(1), s.at(2)
    lord = s.add(shangol(420, 820, s=1.2))
    man = s.add(messenger(620, 830, s=1.2))
    lord.front.hold(.2, 80, -170, .5).hold(a, 110, -160, .5).hold(a + 2.4, 20, -110, .5)
    lord.talk((.3, a + 1.4))
    girls = [s.add(daughter(1660 + i * 130, 826, n, flip=-1)) for i, n in enumerate((1, 0, 2))]
    for i, g in enumerate(girls):
        g.walk(a - .9, 1.5, x=(930, 1080, 1230)[i], pace=.35)
        g.nod(a + 1 + i * .2, 10, .35)
    pick = (a + b) / 2 + .5
    man.front.hold(pick - .3, 90, -160, .5)
    girls[1].walk(pick, .9, x=800, y=836, pace=.35)
    man.front.hold(pick + .9, 74, -110, .5)
    girls[1].front.hold(pick + .9, 74, -112, .5)
    for q, g in ((1, girls[0]), (-1, girls[2])):
        g.front.hold(b, 40, -140, .4)
    man.lean(b + .2, 5, .5)
    girls[1].lean(b + .2, 5, .5)
    s.add(petals(720, 200, 900, 40, o=0).to(b - .3, .5, o=1))
    s.cam((0, -60, 50, 1.14), (a, 40, 50, 1.16), (s.D, -90, 60, 1.46))

    # he wants to go home
    s = f.shot(3, 3, 4)
    night = [sky("night"), twinkle(), moonlight(1240, 170), far_hills(more.NIGHT, 440, .35, 28), meadow(640, "#6f9a88", "#4a7468")]
    s.add(*night, palm(250, 760, 460, depth=.8), palm(1370, 760, 500, depth=.8), rug(800, 740, 620, 110, "#7a559c", "#1a3277"))
    man = s.add(messenger(690, 826, s=1.24, seated=True, front=(50, -90), back=(-40, -70)))
    wife = s.add(daughter(920, 826, s=1.2, seated=True, flip=-1, front=(40, -80), back=(-40, -70)))
    m = s.D * .55
    man.talk((.3, m))
    man.front.hold(.3, 60, -130, .5).hold(m, 86, -90, .5)
    s.add(thought(690, 255, Node(more.castle(-110, 80, 220, 130, more.TE, more.RD), size=1), t=.7))
    wife.head.to(1.2, .4, r=-7).to(m, .4, r=4)
    wife.front.hold(1.2, 20, -124, .4).hold(m, 96, -90, .5)
    wife.talk((m + .2, s.D - .3))
    wife.nod(m + .4, 10, .4)
    s.add(candle(480, 836, .8))
    s.cam((0, 0, 40, 1.2), (s.D, 0, 50, 1.4))

    # the court leaves, and he stays in bed
    s = f.shot(3, 4, 5)
    s.add(*hall(560, a="#1f6f78", b="#7a559c", arch=(1100, 440, 440), windows=()))
    m = s.D * .5
    bed = extra(rect(-170, -46, 340, 46, "#8a5a3c", INK, 2) + vine(-160, -23, 160, -23, 12, GOLD, 50) + rect(-176, -72, 352, 28, "#c4382f", INK, 1.8) + rect(-190, -130, 18, 140, "#8a5a3c", INK, 1.8) + rect(172, -96, 18, 106, "#8a5a3c", INK, 1.8), 560, 830, 1.15)
    s.add(rug(700, 700, 1000, 150, "#7c1f2c", "#1f6f78"), bed)
    ill = messenger(0, 0, s=1, front=(20, -112), back=(-20, -106))
    s.add(lying(ill, 720, 706, -84))
    blanket = Node(cloth(cr([(-60, -46), (60, -54), (170, -34), (176, 26), (-70, 26)], True), "#f0c25a", "#c4382f", 18), 600, 724, size=1.2)
    s.add(blanket)
    ill.front.hold(.4, 16, -160, .8)
    ill.head.swing("r", 4, 1.6, 0, .5, s.D)
    wife = s.add(daughter(310, 826, s=1.12))
    wife.front.hold(.6, 90, -130, .6)
    lord = s.add(shangol(900, 826, s=1.16, flip=-1))
    lord.lean(.6, 8, .5).lean(m, 0, .4)
    lord.talk((.3, m - .5))
    lord.turn(m, 1)
    lord.walk(m + .2, 2.6, x=1720, pace=.45)
    for i in range(3):
        p = s.add(indian(1080 + i * 130, 820 + i % 2 * 16, i, s=1.02, flip=-1))
        p.turn(m - .3 + i * .1, 1)
        p.walk(m + i * .1, 2.4, x=p.at["x"] + 800, pace=.45)
    ill.head.to(s.D - 1, .5, r=14)
    s.cam((0, 0, 50, 1.16), (m, 0, 50, 1.16), (s.D, -170, 90, 1.5))

    # the ride to the sea
    s = f.shot(3, 5)
    s.add(*night[:3], Node(rect(L, 500, WIDE, 300, lg("#2f5a8c", "#6a93bd")) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(520, 690):.0f}q20 -9 40 0", "none", "#c9d8ff", 2) for _ in range(70)), depth=.5, size=.6))
    ship = s.add(Boat(1330, 640, .72, depth=.8, sail="#c4382f"))
    for i, x in enumerate((-90, 60)):
        ship.deck.add(noble(x, -40, i, s=.8, flip=-1))
    s.add(meadow(700, "#b9c0a0", "#7f9a88"), palm(60, 790, 460))
    one = s.add(bahram_rides(-120, 850, "turban", s=.78))
    two = s.add(Horse(-480, 836, .72, 1, "#8a5a3c", "#f3a9c0", "#3b2016", robe="#1f6f78", trousers="#d9762b", hat="veil", female=True, hatc="#f0c25a", skin=BROWN))
    one.gallop(0, s.D * .7, x=900, ease=OUT)
    two.gallop(0, s.D * .7, x=560, ease=OUT)
    ship.deck.kids[0].front.hold(s.D * .4, 60, -230, .5).shake(s.D * .5, s.D, 16, .5)
    s.cam((0, -120, 40, 1.12), (s.D, 100, 60, 1.24))

    # on the other side of the water
    s = f.shot(4, 0, 3)
    sea_ = Node(rect(L, 500, WIDE, 560, lg("#6f9cc4", "#a9cde0")) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(520, 850):.0f}q20 -9 40 0", "none", "#eef5fb", 2) for _ in range(90)), depth=.6, size=.6)
    s.add(sky("dawn"), sun(860, 260), drift(160, 1, 200, 12), sea_)
    a, b = s.at(1), s.at(2)
    ship = s.add(Boat(1700, 700, .98, flip=-1, sail="#d9762b"))
    rower = indian(-70, -46, 1, s=.95)
    lord = shangol(130, -46, s=1, hat="turban", hatc="#f0c25a")
    ship.deck.add(rower, lord)
    shore = P(cr([(L - 40, 760), (120, 740), (420, 760), (640, 810), (760, 900), (780, 1060), (L - 40, 1060)], True), lg("#f3dcb8", "#e2bd8c"), INK, 1.8) + field(L, 800, 560, 1000, 90, .8)
    s.add(Node(shore, size=.9), palm(50, 800, 500))
    wife = s.add(daughter(200, 822, s=1.1))
    man = s.add(messenger(350, 826, s=1.2))
    known = s.add(bahram(350, 826, s=1.2, o=0))
    ship.to(0, a, OUT, x=1010)
    lord.front.hold(.6, 70, -230, .4).shake(1, a, 18, .4)
    lord.talk((.8, a - .2))
    man.hide(a + .3, .4)
    known.show(a + .2, .4)
    s.add(flash(a + .2, .25, "#ffe9a0"))
    known.talk((a + .5, b - .4))
    known.front.hold(a + .5, 60, -200, .5).hold(b + .8, 70, -130, .5)
    lord.head.to(a + .8, .4, r=-9).to(b - .2, .4, r=0)
    lord.front.hold(a + .8, 30, -120, .5)
    lord.hide(b - .5, .3)
    ashore = s.add(shangol(580, 830, s=1.16, flip=-1, hat="turban", hatc="#f0c25a", o=0))
    ashore.show(b - .5, .3)
    ashore.front.hold(b - .1, 34, -240, .4)
    bare = s.add(shangol(580, 830, s=1.16, flip=-1, hat="none", o=0))
    ashore.hide(b + .5, .2)
    bare.show(b + .4, .2)
    cloth_ = P(cr([(-30, 6), (-34, -10), (-14, -26), (16, -26), (34, -8), (28, 8), (0, 12)], True), "#f0c25a", INK, 1.6) + P("M-30 -2Q0 -26 30 -12M-24 6Q4 -12 32 -2", "none", "#c98f28", 2.4)
    bare.back.hand.add(Node(cloth_, 0, 14, size=1.5))
    bare.front.hold(b + .9, 80, -130, .5)
    bare.walk(b + 1, .8, x=480, pace=.4)
    bare.lean(b + 1.6, 8, .4)
    known.lean(b + 1.6, 8, .4)
    s.cam((0, -40, 50, 1.14), (b, -60, 50, 1.2), (s.D, -300, 70, 1.6))

    # a visit
    s = f.shot(4, 3)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 600, 10), Node(more.castle(900, 700, 560, 380, more.TE, more.RD, win=((980, 580, 110, 160, ""), (1270, 580, 110, 160, ""))), depth=.8, size=.9), meadow(650), trees(("blossom", 120, 760, 420), ("cypress", 760, 740, 360)))
    big = s.add(elephant(-260, 830, 1.05, cl="#7c1f2c"))
    big.walk(0, s.D * .42, x=130)
    lord = s.add(shangol(300, 832, s=1.18, o=0))
    lord.show(s.D * .2, .3).walk(s.D * .2, s.D * .25, x=640, pace=.4)
    man = s.add(bahram(1060, 826, s=1.2, flip=-1))
    wife = s.add(daughter(930, 832, s=1.12, flip=-1))
    wife.walk(s.D * .3, s.D * .2, x=790, pace=.35)
    wife.front.hold(s.D * .42, 80, -130, .5)
    lord.front.hold(s.D * .45, 80, -130, .5)
    lord.lean(s.D * .55, 6, .5)
    wife.lean(s.D * .55, 6, .5)
    man.front.hold(s.D * .3, 70, -190, .5).shake(s.D * .4, s.D, 9, .6)
    man.talk((s.D * .5, s.D - 1.5))
    s.add(petals(800, 200, 1500, 34))
    s.cam((0, -40, 50, 1.12), (s.D, 40, 50, 1.34))
    return f
