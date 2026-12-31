"""Yazdegerd, the last king, and the last words of the poet."""
from cast import *
from sets import *
from stage import Film
from ferdowsi_son import desk, pen, poet
from rostam_farrokhzad import armed, yazdegerd
from shirin import carry, priest, tears


def king_rides(x, y, **k):
    return Horse(x, y, **{"s": .8, "col": "#2b2630", "cloth": "#d9a93a", "robe": "#c98f28", "trousers": "#7a559c", "beard": "#4a3626", "motif": "#f0d078", **k})


def mahuy(x, y, crowned=False, **k):
    return Person(x, y, "#2f3f4a", "#a8562a", "crown" if crowned else "turban", "#1b1118", **{"s": 1.12, "motif": "#d9a93a", "hatc": "#5a1f2b", "front": (30, -110), "back": (-26, -106), **k})


def bizhan(x, y, **k):
    """The prince of the Turks, on horseback."""
    return Horse(x, y, **{"s": .78, "col": "#c9a27a", "cloth": "#1b3a3a", "mane": "#5a3a28", "robe": "#1b3a3a", "trousers": "#8a5a3c", "hat": "helmet", "beard": "#4a3626", **k})


def turk_rides(x, y, n=0, **k):
    return Horse(x, y, **{"s": .52, "col": ("#8a5a3c", "#c9a27a", "#5a3a28")[n % 3], "cloth": "#d9762b", "robe": ("#1b3a3a", "#8a5a3c", "#5d5580")[n % 3], "trousers": "#c98f28", "hat": "cap", "hatc": "#d9762b", "beard": "#241914" if n % 2 else None, **k})


def miller(x, y, **k):
    return Person(x, y, "#a69a8d", "#7d6a50", "cap", "#8d8478", **{"s": 1.08, "motif": "#5a4a40", "hatc": "#2a2233", "front": (30, -110), "back": (-26, -106), **k})


def monk(x, y, n=0, **k):
    return Person(x, y, ("#4a3a30", "#5a4a40", "#3f3a4a")[n % 3], None, "cap", ("#f7f3ea", "#4a3626", "#8d8478")[n % 3], **{"s": 1.04, "motif": "#6b5a4a", "hatc": "#2a2233", "front": (22, -124), "back": (8, -118), **k})


def bricks(x, y, w, h, c="#b98f5a"):
    return "".join(P(f"M{x + (r % 2) * 22 + k * 44} {y + r * 26}h44v26", "none", c, 1.1) for r in range(int(h / 26)) for k in range(int(w / 44)))


def mill(x=1080, y=760):
    """The mill by the stream, with its wheel."""
    d = f"M{x - 190} {y}V{y - 260}C{x - 170} {y - 340} {x + 170} {y - 340} {x + 190} {y - 260}V{y}Z"
    o = P(d, "#c9a27a", INK, 2.2) + clip(d, bricks(x - 200, y - 340, 420, 350)) + P(f"M{x - 206} {y - 244}C{x - 170} {y - 370} {x + 170} {y - 370} {x + 206} {y - 244}L{x + 184} {y - 238}C{x + 140} {y - 330} {x - 140} {y - 330} {x - 184} {y - 238}Z", "#8a5a3c", INK, 2) + P(archp(x - 56, y, 112, 180), "#33233f", GOLD, 4)
    turn = [k * math.pi / 6 for k in range(12)]
    spokes = "".join(P(f"M0 0L{math.cos(a) * 118:.1f} {math.sin(a) * 118:.1f}", "none", INK, 10) + P(f"M0 0L{math.cos(a) * 118:.1f} {math.sin(a) * 118:.1f}", "none", "#a8743f", 6) for a in turn)
    wheel = Node(C(0, 0, 100, "none", INK, 14) + C(0, 0, 100, "none", "#a8743f", 8) + spokes, x + 250, y - 60, size=1).to(0, 60, LINEAR, r=1500)
    return Node(None, kids=[Node(o, size=1), wheel])


def inside_mill(day=False):
    """A brick room with the millstone, dry grass and a door on the right."""
    o = rect(L, T, WIDE, HIGH, "#8a6a4a" if day else "#4a3a4a") + bricks(L, T, WIDE, HIGH, "#6f5236" if day else "#33283a")
    door = archp(1130, 650, 220, 390)
    o += P(door, lg("#8fb3e6", "#f9ecc4") if day else lg("#0d1a47", "#3a68b5"), "#5a3620", 12)
    if day:
        o += clip(door, rect(1120, 580, 240, 80, "#a9cb95") + field(1130, 585, 1350, 650, 44, .8))
    else:
        o += clip(door, C(1270, 350, 26, "#f6e7b0") + "".join(C(X, Y, 2, "#f0d078") for X, Y in ((1170, 400), (1200, 340), (1230, 460), (1310, 440), (1180, 500))))
    stone = P("M260 690L300 560H480L520 690Z", "#7a4a2a", INK, 2) + P("M250 560V520H530V560Z", "#b9bec9", INK, 2) + f'<ellipse cx="390" cy="520" rx="140" ry="26" fill="#d3d7df" stroke="{INK}" stroke-width="2"/><ellipse cx="390" cy="518" rx="22" ry="6" fill="#33233f"/>' + P("M390 516V330M330 330H450", "none", INK, 13) + P("M390 516V330M330 330H450", "none", "#a8743f", 8)
    ground = rect(L, 650, WIDE, 500, lg("#b08a5a", "#8a6a44") if day else lg("#5a4a55", "#3a3040"), INK, 2)
    return [Node(o, depth=.85, size=.65), Node(ground, depth=.95, size=.5), Node(stone, size=1)]


def straw(x, y, w=420):
    r = random.Random(8)
    o = P(cr([(-w / 2, 10), (-w * .36, -34), (0, -48), (w * .36, -30), (w / 2, 10), (0, 24)], True), "#d9b45a", INK, 1.8)
    return Node(o + "".join(P(f"M{r.uniform(-w * .48, w * .42):.0f} {r.uniform(-32, 14):.0f}l{r.uniform(20, 44):.0f} {r.uniform(-16, 10):.0f}", "none", ("#f0d78a", "#a8803a")[i % 2], 2.6) for i in range(70)), x, y, size=1.2)


def bread(x, y, **k):
    return Node(P("M-62 2Q0 26 62 2L52 -4H-52Z", "#8a5a3c", INK, 1.6) + P(cr([(-40, 0), (-32, -14), (0, -20), (32, -14), (40, 0), (0, 6)], True), "#c9a05f", INK, 1.6) + P("M-18 -13l8 9M-2 -16l8 11M14 -14l7 8", "none", "#8a5a2a", 2.2), x, y, size=1.5, **k)


def film():
    f = Film("yazdegerd", "#1c2350")
    court, court_night = hall(560, a="#2f7a56", b="#d9762b"), hall(560, a="#2f7a56", b="#d9762b", night=True)
    hills, sand = far_hills([ROCK[1], ROCK[3], ROCK[0]], 440, .35, 19), meadow(660, *SAND, step=110)
    night_hills, night_green = far_hills(more.NIGHT, 470, .35, 28), meadow(650, "#7fa58c", "#4f7d6c")
    room_night, room_day = inside_mill(), inside_mill(True)

    # to the east
    s = f.shot(0, 0, 1)
    s.add(sky("dusk"), sun(180, 330, 1.1).to(0, 8, LINEAR, y=430), drift(170, 1, 700, 12), hills, sand)
    ride = s.add(king_rides(200, 850))
    men = [s.add(knight(-60 - i * 150, 776 + (i % 2) * 34, i, s=.52)) for i in range(4)]
    men[0].rider.add(flag(20, -90, 230, "#7a559c", -1, w=80))
    for k in [*men, ride]:
        k.gallop(0, s.D, x=k.at["x"] + 900, period=.6)
    ride.head.to(1.6, .5, r=8)
    s.add(dustcloud(100, 846, 600).to(0, s.D, LINEAR, x=1000))
    s.cam((0, -90, 40, 1.16), (s.D, 100, 50, 1.2))

    # raised from nothing
    s = f.shot(0, 1, 2)
    s.add(*court)
    s.add(rug(), seat(1040, 742, "#5a2a52", s=1.18))
    man = s.add(yazdegerd(1040, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    low = s.add(mahuy(540, 828))
    low.lean(.3, 26, .6).lean(2.2, 0, .6)
    low.front.hold(.3, 24, -124, .5)
    low.talk((2.4, s.D - .5))
    man.front.hold(1, 100, -118, .6)
    man.talk((.5, 2))
    s.add(thought(770, 270, Person(0, 150, "#8a7a5a", None, "none", "#1b1118", s=.95, motif="#6b5a3a"), t=1.4, s=.8))
    for i, (x, n) in enumerate(((310, 2), (420, 1), (1310, 5))):
        s.add(noble(x, 800 + (i % 2) * 20, n, flip=1 if x < 800 else -1))
    s.cam((0, -20, 50, 1.18), (s.D, 0, 50, 1.3))

    # the secret letter
    s = f.shot(0, 2)
    s.add(*court_night)
    s.add(rug(800, 660, 900, 190, "#1f3f4a", "#a8562a"), candle(1040, 690, 1.05))
    a = s.at(1)
    low = s.add(mahuy(700, 836, s=1.24, seated=True, front=(60, -84)))
    s.add(Node(rect(-110, -50, 220, 14, "#7a3b22", INK, 1.6) + P("M-96 -36V8M96 -36V8", "none", INK, 10) + P("M-92 -56L-20 -60L70 -56L60 -50H-86Z", "#fffaf0", INK, 1.4), 880, 830, size=1.3))
    s.add(thought(520, 280, Node(crown(0, 0, 3), 0, 50, size=1.6), t=.1, s=.85).to(a + .4, .7, o=0))
    low.head.to(.3, .6, r=-9).to(a, .5, r=8)
    low.front.hold(.4, 60, -170, .6)
    low.front.hand.add(pen(o=0).to(a - .1, .2, o=1))
    low.front.hold(a - .1, 92, -76, .5).shake(a + .5, a + 3, 7, .4)
    s.add(thought(540, 312, bizhan(0, 96, s=.5), t=a + 1, s=.78))
    post = s.add(Person(1700, 816, "#3a3a4a", None, "cap", None, flip=-1, s=1.04, hatc="#2a2233"))
    post.walk(a + 1, 1.6, x=1090, pace=.4)
    post.front.hold(a + 2.8, 84, -96, .4)
    low.front.hold(a + 3, 104, -100, .5)
    s.cam((0, -60, 50, 1.2), (s.D, 20, 60, 1.34))

    # alone in the battle
    s = f.shot(1, 0, 2)
    s.add(sky("red"), hills, sand)
    a = s.at(1)
    foes = [s.add(turk_rides(1500 + i * 130, 770 + (i % 3) * 26, i, flip=-1)) for i in range(6)]
    for k in foes:
        armed(k, 200, 96, -150, 60)
        k.gallop(0, a + 1, x=k.at["x"] - 480)
    ride = s.add(king_rides(700, 850))
    ride.front.hand.add(blade(165, 1.2))
    ride.front.hold(.2, 92, -222, .4)
    mates = [s.add(knight(420 - i * 125, 776 + (i % 2) * 30, i, s=.52)) for i in range(4)]
    chief = s.add(Horse(520, 842, .68, 1, "#5a3a28", "#5a1f2b", robe="#a8562a", trousers="#2f3f4a", hat="turban", beard="#1b1118"))
    for i, k in enumerate([chief, *mates]):
        k.to(1.4 + i * .15, .3, sx=-1)
        k.gallop(1.8 + i * .15, 2.8, x=k.at["x"] - 1100)
    ride.head.to(2.4, .5, r=9).to(a - .3, .4, r=0)
    ride.gallop(a - .2, 1, x=900)
    ride.front.hold(a + .6, 126, -140, .25, IN).hold(a + 1.1, 92, -222, .3).hold(a + 1.6, 126, -140, .25, IN).hold(a + 2.1, 92, -222, .3)
    s.add(flash(a + .85, .4), flash(a + 1.85, .4))
    ride.rear(a + 1.2, -18, .3, .2)
    s.add(dustcloud(900, 846, 800, n=44))
    s.cam((0, -80, 40, 1.16), (a, 40, 40, 1.18), (s.D, 110, 50, 1.34))

    # by the stream
    s = f.shot(1, 2, 3)
    s.add(sky("night"), twinkle(), moonlight(300, 170), night_hills, night_green, mill(1120, 740))
    s.add(water(790, 110, "#6f93b8", "#3f5f86", speed=20))
    s.add(Horse(330, 790, .66, -1, "#2b2630", "#2b2630"))
    saddle = Node(P("M-60 0C-50 -30 -36 -24 0 -16C36 -24 48 -42 64 -8L54 26H-54Z", GOLD, INK, 2) + vine(-46, 8, 46, 8, 7, "#7d1f14", 34) + P("M-34 24V48M34 24V48", "none", "#7d1f14", 5), 520, 770, s=1.1, size=1.5, kids=[Node(None, 0, 0, glow=[110, "#ffe9a066"])])
    s.add(saddle)
    man = s.add(yazdegerd(640, 792, s=1.06, flip=-1))
    sword_ = blade(170, 1.05)
    man.front.hand.add(sword_.to(1.4, .05, o=0))
    man.front.hold(0, 50, -120, .01)
    man.lean(.5, 22, .6).lean(1.7, 0, .5)
    man.front.hold(.6, 66, -50, .7).hold(1.8, 34, -106, .5)
    s.add(Node(G(blade(0).art), 460, 790, r=96, size=1.3, o=0).to(1.4, .1, o=1))
    man.turn(2, 1)
    man.walk(2.3, s.D - 2.6, x=1110, y=752, s=.9, pace=.45)
    s.cam((0, -120, 60, 1.24), (s.D, 160, 40, 1.24))

    # all night
    s = f.shot(1, 3)
    s.add(*room_night)
    s.add(straw(780, 812))
    man = s.add(tears(yazdegerd(780, 812, s=1.2, seated=True, front=(20, -122), back=(-40, -60)), .3, s.D))
    man.head.at["r"] = 12
    man.hold.swing("r", 1.6, 2.3)
    s.add(Node(None, 1240, 520, glow=[360, "#8fb3e633"]))
    s.cam((0, 40, 40, 1.16), (s.D, 0, 70, 1.5))

    # the miller opens
    s = f.shot(2, 0, 3)
    s.add(*room_day)
    a = s.at(1)
    s.add(Node(None, 1240, 520, glow=[520, "#fff0b077"], o=0).to(.5, .8, o=1), straw(700, 812))
    leaf = Node(P(archp(-110, 0, 220, 390), "#7a4a2a", INK, 3) + "".join(P(f"M{x} -10V-{h}", "none", "#4a2c1a", 3) for x, h in ((-55, 330), (0, 360), (55, 330))) + rect(-104, -120, 208, 16, "#4a2c1a") + rect(-104, -270, 208, 16, "#4a2c1a"), 110, 0, size=1)
    s.add(Node(None, 1130, 650, depth=.85, kids=[leaf]).to(.4, 1, sx=.06))
    man = s.add(yazdegerd(700, 812, s=1.18, seated=True, front=(40, -72), back=(-40, -60)))
    up = s.add(yazdegerd(720, 828, s=1.24, o=0))
    man.head.to(.8, .5, r=-6)
    man.hide(3.2, .25)
    up.show(3.15, .25)
    old = s.add(miller(1270, 690, flip=-1, s=.9, o=0))
    old.show(.7, .4)
    old.walk(1.3, 1.8, x=1050, y=828, s=1.08, pace=.5)
    old.front.hold(3.4, 60, -170, .4).hold(4.6, 26, -122, .6)
    old.lean(3.4, -8, .4).lean(4.6, 12, .6).lean(a, 0, .5)
    s.add(Node(None, 720, 640, o=0, dust=dict(n=18, box=[-90, -170, 90, 160], vy=-8, sway=10, life=1.4, size=[1.6, 4], colors=["#fff6da", "#ffe9a0"])).to(3.4, .8, o=1).to(a, 1, o=0))
    old.talk((a, s.D - .3))
    old.front.hold(a, 92, -132, .5)
    s.cam((0, 200, 20, 1.24), (3, 80, 40, 1.2), (6, -60, 50, 1.5), (a, 40, 50, 1.24), (s.D, 60, 50, 1.3))

    # barley bread
    s = f.shot(2, 3, 6)
    s.add(*room_day)
    s.add(Node(None, 1240, 520, glow=[520, "#fff0b077"]), straw(640, 806))
    a, b, c = s.at(1), s.at(2), s.at(2, .45)
    man = s.add(yazdegerd(640, 812, s=1.2, seated=True, front=(50, -76), back=(-40, -60)))
    old = s.add(miller(1000, 828, flip=-1))
    man.talk((.1, a - .3), (b, s.D - .6))
    man.front.hold(.2, 84, -132, .5).shake(.8, a - .4, 9, .6).hold(a, 44, -80, .5)
    old.turn(a - .8, 1)
    old.walk(a - .5, .9, x=1100, pace=.4)
    old.turn(a + .8, -1)
    loaf = bread(0, 0, o=0)
    old.front.hand.add(loaf.to(a + .6, .1, o=1).to(b + .6, .1, o=0))
    carry(old, loaf, a + .5, 70, -116, .4)
    old.walk(a + 1.2, 1.4, x=905, pace=.45)
    old.lean(b, 20, .5).lean(b + .9, 0, .4)
    s.add(bread(800, 836, o=0).to(b + .6, .1, o=1))
    twigs = "".join(P(f"M{k * 5} 60Q{k * 7} 0 {k * 13} -64", "none", ("#7a5a34", "#8fa04a")[k % 2], 5) for k in range(-4, 5)) + P("M-22 20H22", "none", "#c4382f", 7)
    s.add(thought(900, 290, Node(twigs, 0, 20, size=1.5), t=b + .5, s=.85))
    man.front.hold(b + .2, 60, -140, .6).hold(c + .6, 26, -124, .6)
    man.back.hold(c + .6, 8, -118, .6)
    old.nod(c + .8, 12, .4)
    old.turn(s.D - 1.9, 1)
    old.walk(s.D - 1.6, 2, x=1230, y=720, s=.95, pace=.45)
    s.cam((0, 0, 50, 1.2), (b, -20, 60, 1.32), (s.D, 70, 50, 1.26))

    # so Mahuy learns it
    s = f.shot(2, 6)
    s.add(sky("day"), drift(170, 1, 300, 12), hills, sand)
    s.add(Node(more.castle(1010, 700, 430, 360, more.GR, more.OR, win=((1060, 590, 90, 140, ""), (1300, 590, 90, 140, ""))), size=.95))
    sage = s.add(priest(620, 822))
    sage.at["sx"] = -1
    old = s.add(miller(200, 830))
    old.walk(0, 1, x=400)
    old.talk((1, s.D - 1))
    old.front.hold(1, 88, -130, .5)
    sage.front.hold(1.8, 24, -126, .5)
    sage.head.to(1.8, .5, r=7)
    low = s.add(mahuy(1460, 812, flip=-1))
    low.walk(.8, 1.8, x=920)
    low.front.hold(2.8, 60, -176, .4)
    low.head.to(2.8, .4, r=9)
    s.add(thought(740, 270, portrait("crown", "#4a3626", s=1.4), t=1.6, s=.8))
    s.cam((0, -140, 50, 1.2), (s.D, 0, 50, 1.3))

    # do not do it
    s = f.shot(3, 0, 4)
    s.add(*court)
    s.add(rug(), seat(1130, 742, "#5a1f2b", s=1.18))
    a, b, c = s.at(1), s.at(2), s.at(3)
    low = s.add(mahuy(1130, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    old = s.add(miller(780, 830, front=(24, -124)))
    low.talk((.1, a - .3))
    low.front.hold(.1, 104, -122, .4).shake(.6, a - .3, 15, .4)
    low.lean(.1, 8, .4).lean(a, 0, .4)
    old.lean(.5, -9, .4).lean(1.6, 18, .5)
    old.head.to(1.6, .5, r=10)
    old.turn(a - .6, -1)
    old.walk(a - .3, 2.4, x=-200)
    wise = [s.add(p) for p in (noble(180, 806, 2), priest(320, 822), noble(460, 806, 1), Person(600, 826, "#fbf6ea", "#2b4fa0", "turban", "#8d8478", s=1.08, hatc="#c98f28", motif="#d9c08a"))]
    for i, p in enumerate(wise):
        t = a + .3 + (3 - i) * 1.15
        p.walk(a + 1.2, .9, x=p.at["x"] + 130, pace=.4)
        p.talk((t, t + 1.5))
        p.front.hold(t, 94, -146, .4).shake(t + .5, t + 1.4, 11, .5).hold(b + .6 + i * .2, 24, -124, .5)
    fruit_ = P(rib([(0, 110), (-6, 40), (4, -20)], [18, 13, 8]), "#3b2016", INK, 1.6) + "".join(P(rib([(0, y), (x * .6, y - 26), (x, y - 34)], [8, 6, 3]), "#3b2016", INK, 1.2) for x, y in ((-80, 40), (84, 30), (-60, 0), (62, -10), (6, -26))) + "".join(P(f"M{x} {y}q-16 14 0 34q16 -20 0 -34Z", "#5a1a2a", INK, 1.3) for x, y in ((-80, 8), (84, -2), (-60, -32), (62, -42), (10, -58), (-34, 18), (36, 8)))
    s.add(thought(840, 306, Node(fruit_, 0, -20, size=1.3), t=b - .2, s=.8, light="#5a1a2a66"))
    low.head.to(a + 1.6, .5, r=8)
    low.front.hold(a + .6, 56, -80, .6)
    low.front.hold(c - .3, 90, -166, .4).shake(c + .1, s.D, 14, .4)
    low.head.to(c - .3, .4, r=-8)
    s.cam((0, 100, 50, 1.3), (a, 60, 50, 1.24), (b, 0, 40, 1.16), (s.D, 90, 50, 1.4))

    # beside his bread
    s = f.shot(3, 4)
    s.add(*room_day)
    s.add(Node(None, 1240, 520, glow=[520, "#f0b06a66"]), straw(640, 806))
    a = s.at(1)
    man = s.add(yazdegerd(640, 812, s=1.2, seated=True, front=(40, -112), back=(16, -108)))
    man.head.at["r"] = 7
    s.add(bread(780, 838))
    old = s.add(tears(miller(1230, 720, flip=-1, s=.95), 0, a + 2))
    old.head.at["r"] = 10
    old.walk(.3, 3, x=880, y=828, s=1.08, pace=.75)
    old.front.hold(3.6, 24, -124, .5)
    man.head.to(3.4, .5, r=-3)
    man.front.hold(3.4, 60, -90, .5)
    old.walk(4.6, 1, x=800, pace=.5)
    old.lean(5.4, 17, .7)
    old.talk((5.8, 6.8))
    man.head.to(5.8, .5, r=4)
    s.add(Node(wash="#120c1c", o=0).to(a - .9, .7, o=.93))
    drop = Node(crown(0, 0, 1.4), 700, 610, size=1.6, o=0, kids=[Node(None, 0, -8, glow=[130, "#ffe9a066"])])
    s.add(drop.to(a, .1, o=1).to(a + .1, .7, IN, x=720, y=764, r=70), bread(840, 772, o=0).to(a + .4, 1, o=.9))
    s.cam((0, 60, 40, 1.18), (a - 1, -60, 60, 1.46), (s.D, -40, 90, 1.56))

    # the stream
    s = f.shot(4, 0, 1)
    s.add(sky("night"), twinkle(), moonlight(300, 170), night_hills, night_green, mill(1120, 740))
    body = P(cr([(-120, 6), (-108, -22), (-60, -32), (20, -36), (90, -26), (124, -4), (90, 12), (-60, 16)], True), "#f7f3ea", INK, 1.8) + "".join(P(f"M{x} -30q10 20 2 42", "none", "#cfc4b0", 2) for x in (-70, -20, 34, 82))
    s.add(water(770, 130, "#6f93b8", "#3f5f86", speed=20))
    s.add(Node(body, 1040, 798, size=1.2, kids=[Node(None, 0, -10, glow=[170, "#fff0b066"])]).to(0, s.D + 1, LINEAR, x=560).swing("y", 5, 2.2).swing("r", 2, 2.7))
    s.wash("#0b1433", (0, .2), (s.D, .2))
    s.cam((0, 80, 50, 1.2), (s.D, -40, 60, 1.3))

    # a tomb in a garden
    s = f.shot(4, 1, 2)
    s.add(sky("dawn"), hills, meadow(650), trees(("cypress", 560, 750, 380), ("blossom", 240, 760, 420), ("cypress", 1080, 750, 380), ("blossom", 1370, 760, 420)))
    x = 820
    dome = rect(x - 150, 480, 300, 250, "#f3e2c2", INK, 2) + tiles(x - 140, 490, 280, 230, "#1f6f78", "#7a559c", "#f3e2c2", 26) + P(cr([(x - 160, 482), (x - 124, 380), (x, 300), (x + 124, 380), (x + 160, 482)], True), "#2f7f8f", INK, 2) + P(f"M{x} 304V270", "none", GOLD, 5) + rect(x - 158, 476, 316, 30, "#1a3277", GOLD, 2) + P(archp(x - 56, 730, 112, 180), "#33233f", GOLD, 5)
    s.add(Node(dome, size=1), Node(None, x, 670, glow=[130, "#f0c25a88"]))
    for i, (X, g) in enumerate(((330, 1), (460, 1), (600, 1), (1040, -1), (1170, -1), (1300, -1))):
        m = s.add(monk(X, 822 + (i % 2) * 12, i, flip=g))
        m.head.at["r"] = 9
        m.lean(.6 + i * .15, 16, .7).lean(2.6 + i * .1, 6, .6)
        tears(m, .3, s.D)
    s.add(*[Node(flower(0, 0, 13, c, "#f9d35c", 6), 730 + i * 60, 800 + (i % 2) * 8, size=1.3) for i, c in enumerate(("#c4382f", "#fbf6ea", "#f0c25a", "#e58aa0"))])
    s.cam((0, 0, 30, 1.14), (s.D, 10, 50, 1.34))

    # a crown, but not for long
    s = f.shot(4, 2)
    s.add(*court)
    s.add(rug(), seat(800, 742, "#5a1f2b", s=1.24))
    a = s.at(1)
    low = s.add(mahuy(800, 695, seated=True, s=1.2, front=(50, -84), back=(-50, -76)))
    high = s.add(mahuy(800, 695, True, seated=True, s=1.2, front=(60, -150), back=(-50, -76), o=0))
    ring = Node(crown(0, 0, 1.45), 800, 330, size=1.6)
    s.add(ring.to(.3, 1.2, y=481).to(1.5, .2, o=0))
    low.hide(1.5, .2)
    high.show(1.4, .2)
    high.front.hold(1.6, 56, -80, .6)
    sons = [s.add(Person(x, 812, c, "#a8562a", "turban", None, s=1.04, flip=g, hatc="#5a1f2b")) for x, c, g in ((560, "#5d5580", 1), (1040, "#3a5a4a", -1))]
    s.wash("#1a1024", (0, 0), (a, 0), (a + 2, .42), (s.D - 1, .5), (s.D, .85))
    host = Node(None, 0, 0, kids=[bizhan(0, 100, s=.52, flip=-1), turk_rides(140, 90, 0, s=.4, flip=-1), turk_rides(-120, 92, 2, s=.4, flip=-1)])
    s.add(thought(800, 312, host, t=a + .2, s=.76, light="#f08a2c77"))
    for k in host.kids:
        k.gallop(0, s.D, period=.55)
    high.head.to(a + .6, .4, r=-9)
    high.front.hold(a + 1, 30, -128, .5)
    high.hold.swing("x", 2, .2, 0, a + 1.2, s.D)
    for i, p in enumerate(sons):
        p.lean(a + 1 + i * .2, -9, .4)
        p.front.hold(a + 1 + i * .2, 26, -130, .5)
    s.cam((0, 0, 50, 1.2), (a, 0, 40, 1.2), (s.D, 0, 40, 1.3))

    # the age of the kings is over
    s = f.shot(5, 0, 1)
    s.add(sky("dusk"), sun(1050, 250, 1.2).to(0, 5, LINEAR, y=400), hills, sand)
    s.add(seat(700, 800, "#5a2a52", s=1.3), Node(crown(0, 0, 1.7), 700, 742, size=1.7, kids=[Node(None, 0, -10, glow=[120, "#ffe9a077"])]))
    s.add(petals(800, 260, 1500, 24))
    s.wash("#241a3a", (0, 0), (s.D, .3))
    s.cam((0, -40, 40, 1.3), (s.D, 0, 10, 1.1))

    # the seed of words
    s = f.shot(5, 1)
    s.add(sky("night"), Node(rect(L, T, WIDE, HIGH, lg("#7fa3d6", "#f0c9b0", "#f9ecc4")), depth=.15, size=.3, o=0).to(s.at(1), 5, o=1))
    s.add(far_hills(None, 440, .35, 14), meadow(650), rug(560, 726, 560, 120, "#7c1f2c", "#1a3277"))
    a, b = s.at(1), s.at(2)
    s.add(Node(None, 560, 640, glow=[420, "#fff0b055"], o=0).to(b, 1.6, o=1))
    s.add(desk(710, 830, 1.1))
    man = s.add(poet(530, 830, seated=True, s=1.26, front=(70, -96)))
    man.front.hand.add(pen().to(a - .3, .3, o=0))
    man.front.hold(.1, 88, -104, .4).shake(.6, a - .5, 7, .4)
    man.talk((.4, a - .4), (a, s.D - 2.6))
    man.head.at["r"] = 6
    man.head.to(a, .6, r=-4)
    man.front.hold(a, 60, -210, .5).hold(a + .7, 104, -140, .5).hold(a + 1.7, 60, -210, .5).hold(a + 2.4, 104, -140, .5).hold(b + .8, 56, -78, .8)
    seeds = Node(None, 690, 610, o=0, dust=dict(n=46, box=[-10, -50, 60, 10], vx=270, vy=110, sway=20, life=1.9, size=[3, 6], colors=["#ffe9a0", "#f0c25a", "#fff6da"]))
    s.add(seeds.to(a + .4, .3, o=1).to(b, 1, o=0))
    grown = [Node(blossom(0, 0, 330, seed=5), 1230, 780, size=1), Node(cypress(0, 0, 300), 1060, 740, size=1), Node(cypress(0, 0, 260), 1400, 750, size=1)]
    for i, g in enumerate(grown):
        g.at.update(s=.02, o=0)
        s.add(g.to(a + 1.6 + i * .5, .1, o=1).to(a + 1.6 + i * .5, 2.6, OUT, s=1))
    for i in range(9):
        t = a + 1.3 + i * .3
        c = ("#c4382f", "#f0c25a", "#e58aa0", "#7a559c", "#2b4fa0")[i % 5]
        bud = Node(P("M0 0q4 -24 0 -46M0 -16q-16 -2 -20 -14M1 -22q16 -2 18 -14", "none", "#2f6239", 4) + flower(0, -56, 17, c, "#f9d35c", 6), 900 + i * 66, 800 + (i * 37) % 44, size=1.5, s=.02, o=0)
        s.add(bud.to(t, .1, o=1).to(t, 1.4, OUT, s=1).swing("r", 4, 2.4, i * .2))
    folk = [s.add(p) for p in (Person(1700, 816, "#2f7a86", None, "none", None, s=.72, flip=-1), lady(1790, 824, 3, flip=-1), noble(1900, 816, 1, flip=-1))]
    for i, p in enumerate(folk):
        p.walk(b - .6 + i * .1, 2.4, x=(1010, 1130, 1260)[i])
        p.front.hold(b + 2.2 + i * .2, 24, -124, .5)
        p.lean(b + 2.6 + i * .2, 10, .6)
    s.cam((0, -170, 60, 1.4), (a, -130, 50, 1.3), (b + 1, 0, 40, 1.12), (s.D, 0, 30, 1.08))
    return f
