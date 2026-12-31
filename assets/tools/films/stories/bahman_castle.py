"""Kay Khosrow and the castle of Bahman."""
from cast import *
from sets import *
from stage import Film
from forud import tus, tus_rides
from khosrow_child import giv, giv_rides, mother_rides, prince, prince_rides
from manuchehr import aim, later
from siavash_turan import city, farangis
from tahmuras import demon
from twelve import champion, gudarz, gudarz_rides
from zarir import kaveh_flag

STONE, DARK = "#4a4560", "#3b3650"
CHESTNUT = dict(col="#c76a3a", cloth="#d9762b", mane="#7a2f1c")


def fariborz(x, y, **k):
    """The son of King Kavus."""
    return Person(x, y, "#7a559c", "#1f6f78", "diadem", "#6b4a2a", **{"s": 1.12, "motif": "#dfe7ee", "front": (30, -108), "back": (-26, -104), **k})


def fariborz_rides(x, y, **k):
    return Horse(x, y, **{"s": .76, "col": "#8f8a96", "cloth": "#7a559c", "mane": "#4a4654", "robe": "#1f6f78", "trousers": "#7a559c", "hat": "diadem", "beard": "#6b4a2a", "motif": "#dfe7ee", **k})


def crowned(x, y, **k):
    """Kay Khosrow as king."""
    return Person(x, y, "#2b4fa0", "#f0c25a", "crown", None, **{"s": 1.12, "motif": "#fbf0dc", **k})


def golden(p):
    """Tus in his golden boots, on foot or on his horse."""
    for foot in getattr(p, "shoes", None) or p.rider.kids:
        if foot.art:
            foot.art = foot.art.replace("#7a3b22", "#f0c25a")
    return p


def with_flag(p, x=54):
    """The great banner in the hand of a person; its pole stands on the ground and it flies behind him."""
    p.hold.kids.insert(0, kaveh_flag(290, x=x, y=0, sx=-1))
    p.front.hold(0, x, -120, .01)
    return p


def rides_with_flag(h):
    h.rider.kids.insert(-1, kaveh_flag(290, x=100, y=30))
    h.front.hold(0, 100, -84, .01)
    return h


def boots(s=1):
    one = lambda x: P(cr([(x - 13, -40), (x + 13, -42), (x + 12, 0), (x + 34, 12), (x + 32, 22), (x - 14, 22), (x - 12, 0)], True), "#f0c25a", INK, 1.6) + P(f"M{x - 13} -31L{x + 13} -33M{x - 8} 14H{x + 24}", "none", "#c4382f", 3)
    return Node(one(-14) + one(12), s=s, size=1.6)


def lance(l=250, letter=False, hot=False):
    """A spear held in its middle; the letter hangs near its point. hot: the point can glow (.point)."""
    a = Node(more.spear(0, 70, l + 70, 0), size=1.2)
    a.letter = Node(more.scroll(0, 0), 0, -l + 46, s=.95, size=1.4)
    a.point = Node(None, 0, -l - 18, o=0, kids=[Node(None, glow=[70, "#ff9a3ccc"]).swing("s", .15, .5), Node(P("M-9 18L0 -18L9 18Z", "#ff7a2c", "#fff0b0", 2), size=1.4)])
    if letter:
        a.add(a.letter)
    if hot:
        a.add(a.point)
    return a


def imp():
    """A demon that looks out of a window."""
    o = P(cr([(-30, 0), (-28, -40), (0, -58), (28, -40), (30, 0)], True), "#8a6fa8", INK, 1.5)
    for q in (-1, 1):
        o += P(rib([(q * 16, -48), (q * 26, -68), (q * 18, -84)], [7, 5, 0]), "#f0c25a", INK, 1) + C(q * 11, -32, 7.5, "#f9d35c", INK, 1) + C(q * 11, -31, 3, "#111")
    return Node(o + P("M-14 -14Q0 -4 14 -14Z", "#c4382f", INK, 1), size=1.2)


def dark_castle(x, y, s=1, h=500, **k):
    """The castle of the demons, without a gate. .imps look out; .crack opens from the top; .entrance is its hidden gate."""
    a, w = Node(None, x, y, s=s, **k), 520
    big = max(.8, s)
    o = "".join(rect(X, -h - 70, 100, h + 70, DARK, INK, 1.8) + merlons(X - 1, -h - 70, 100, "#6b6488", 20) for X in (-w / 2 - 50, w / 2 - 50))
    d = f"M{-w / 2 + 30} 0V{-h}H{w / 2 - 30}V0Z"
    o += P(d, STONE, INK, 2) + clip(d, "".join(P(f"M{-w / 2 - 20 + (r % 2) * 26 + c * 52} {-h + r * 30}h52v30", "none", "#2b2740", 1.5) for r in range(int(h / 30) + 1) for c in range(12))) + merlons(-w / 2 + 50, -h, w - 100, "#6b6488", 30)
    a.add(Node(o, size=big))
    a.imps = []
    for i, (X, Y) in enumerate(((-150, -330), (150, -330), (-150, -150), (150, -150))):
        a.add(Node(P(archp(X - 36, Y, 72, 110), "#15111f", "#7a7398", 4), size=big))
        a.imps.append(imp())
        a.imps[-1].at.update(x=X, y=Y - 2)
        a.imps[-1].swing("y", 5, 1.7 + i * .2, i * .3).swing("r", 4, 2.1, i * .2)
        a.add(a.imps[-1])
    left = [(-10, 0), (-36, 74), (-2, 147), (-40, 225), (-10, 307), (-50, 388), (-36, h + 2)]
    right = [(80, h + 2), (38, 388), (54, 307), (18, 225), (46, 147), (18, 74), (38, 0)]
    zig = lambda e: "M" + "L".join(f"{X + (e if i < 7 else -e)} {Y}" for i, (X, Y) in enumerate(left + right)) + "Z"
    a.crack = Node(P(zig(0), lg("#fff6cf", "#fbe08a", "#f6c65a"), INK, 2.4) + P(zig(10), "#fffdf0", "none", 0), 0, -h, o=0, sx=.12, sy=.02, size=big)
    view = rect(-110, -300, 220, 300, lg("#8fc3ea", "#e8f3ee")) + rect(-110, -70, 220, 70, "#a9cb95") + cypress(-58, -30, 170) + blossom(44, -26, 170, seed=5) + field(-100, -40, 100, 0, 34, .7)
    door = archp(-88, 0, 176, 270)
    a.entrance = Node(P(archp(-104, 0, 208, 300), "#2b9aa8", GOLD, 6) + clip(door, view) + P(door, "none", GOLD, 6), o=0, size=max(1, s))
    return a.add(a.crack, a.entrance)


def rays(x, y, **k):
    a = [i * math.pi / 11 + .1 for i in range(22)]
    o = "".join(P("M0 0" + "".join(f"L{math.cos(b + e) * 1500:.0f} {math.sin(b + e) * 1500:.0f}" for e in (-.045, .045)) + "Z", "#fbe08a", "none", 0, .34) for b in a)
    return Node(o, x, y, size=.4, **k).to(0, 60, LINEAR, r=60)


def fire_temple():
    """The high dome, with arches round it; the fire burns in the middle one."""
    o = more.castle(-250, 0, 500, 170, more.TE, more.OR, door=False) + tiles(-120, -270, 240, 100, more.BL, more.OR, "#f3e2c2", 24) + rect(-128, -282, 256, 18, "#1a3277", GOLD, 2)
    o += P(cr([(-118, -282), (-134, -340), (-80, -430), (0, -500), (80, -430), (134, -340), (118, -282)]) + "Z", "#2b9aa8", INK, 2) + "".join(P(f"M{q} -284Q{q * 1.3:.0f} -370 0 -494", "none", GOLD, 2.6) for q in (-88, -44, 0, 44, 88)) + P("M0 -498V-540", "none", GOLD, 7) + C(0, -520, 9, GOLD, INK, 1.2)
    for X in (-205, -120, 120, 205):
        o += P(archp(X - 28, 0, 56, 110), "#5a1f2b", GOLD, 4)
    return Node(o + P(archp(-68, 0, 136, 165), "#2a1420", GOLD, 6), size=1.1)


def tear(p, t, x=9):
    """A tear on the cheek of a person."""
    p.head.add(Node(P("M0 -7Q6 3 0 6Q-6 3 0 -7Z", "#cfe8fa", "#4b7fa8", 1), x, -26, o=0, size=2).to(t, .1, o=1).to(t + .2, .9, IN, y=-6).to(t + 1, .2, o=0))


def film():
    f = Film("bahman-castle", "#7c1f2c")
    palace, gloom = hall(560, a="#8a2433", b="#2b4fa0"), far_hills(more.NIGHT, 430, .35, 15)

    # home from Turan
    s = f.shot(0, 0, 1)
    s.add(sky("day"), sun(330, 170), drift(170, 1, 500, 12), far_hills(None, 430, .35, 5), city(1230, 640, .8, depth=.7), meadow(640))
    for i, x in enumerate((960, 1420)):
        s.add(flag(x, 720, 250, ("#c4382f", "#f0c25a")[i], seed=i))
    for i, x in enumerate((1090, 1200, 1310)):
        p = s.add(noble(x, 776 + i % 2 * 16, i + 1, s=.86, flip=-1))
        p.front.hold(.8 + i * .3, 60, -230, .5).shake(1.2 + i * .3, s.D, 14, .6)
    for h, x, d in ((giv_rides(-330, 806, s=.72, **CHESTNUT), 230, 0), (mother_rides(-130, 796, s=.68), 470, 0), (prince_rides(40, 850), 760, 0)):
        s.add(h).step(0, s.D, x=x, period=1)
    s.add(petals(800, 240, 1500, 34))
    s.cam((0, -60, 50, 1.14), (s.D, 60, 50, 1.28))

    # his grandfather weeps for joy
    s = f.shot(0, 1, 2)
    s.add(*palace)
    s.add(rug(800, 620, 1000, 230), seat(1140, 742, "#1f6f78", s=1.18))
    for i, x in enumerate((1330, 1440)):
        s.add(noble(x, 800 + i * 20, i, flip=-1)).nod(1 + i * .3, 10)
    old = s.add(king(1140, 698, seated=True, s=1.12, flip=-1, front=(56, -70), back=(-54, -70)))
    old.hide(.7, .25)
    s.add(farangis(250, 806), giv(120, 830))
    youth = s.add(prince(330, 830))
    youth.walk(0, 1.9, x=660)
    kavus = later(s.add(king(1080, 800, s=1.12, flip=-1)), .65)
    kavus.walk(.9, 1.7, x=800, y=830, pace=.5)
    kavus.front.hold(1, 100, -170, .6).hold(2.6, 96, -150, .5)
    kavus.back.hold(1, 60, -170, .6).hold(2.6, 70, -120, .5)
    kavus.lean(2.7, 6, .6)
    youth.front.hold(2.2, 70, -120, .5)
    youth.lean(2.7, 5, .6)
    kavus.head.shut(2.9)
    for t in (2.6, 3.5, 4.3):
        tear(kavus, t)
    s.cam((0, 100, 50, 1.14), (1.6, 20, 50, 1.2), (s.D, -70, 60, 1.6))

    # Gudarz seats him on a golden throne; Tus turns away
    s = f.shot(0, 2)
    s.add(*hall(560, a="#c98f28", b="#2f7a56", bg="#f6e6c4", arch=(560, 330, 420), windows=(1120, 1460)))
    s.add(rug(560, 630, 800, 210, "#1f6f78", "#7c1f2c"), Node(None, 540, 600, glow=[300, "#ffe9a077"]), seat(540, 742, "#d9a93a", s=1.18))
    a, b = s.at(1), s.at(2)
    for i, x in enumerate((100, 220)):
        p = s.add(soldier(x, 806 + i * 20, i + 1, s=1.02))
        p.lean(2.4 + i * .2, 14, .5).lean(a + .4, 0, .6)
    youth = s.add(prince(600, 786))
    youth.walk(.2, 1, x=540, y=760, pace=.45)
    youth.hide(1.5, .25)
    later(s.add(prince(540, 698, seated=True, front=(56, -80), back=(-54, -70))), 1.5, .25)
    old = s.add(gudarz(800, 826, flip=-1))
    old.front.hold(.3, 110, -140, .5).hold(1.9, 20, -130, .5)
    old.lean(2.2, 16, .6).lean(a, 0, .6)
    man = s.add(giv(960, 820, flip=-1))
    man.lean(2.5, 14, .5).lean(a, 0, .5)
    proud = golden(s.add(with_flag(tus(1290, 830, flip=-1))))
    proud.turn(a + 1.2, 1)
    proud.head.to(a + 1.6, .6, r=-9)
    proud.walk(a + 2.2, 1, x=1370, pace=.5)
    old.turn(a + 1, 1)
    man.turn(a + 1.3, 1)
    proud.turn(b - .6, -1)
    proud.head.to(b - .5, .4, r=0)
    proud.back.hold(b - .1, 84, -170, .5).shake(b + .6, s.D - .8, 12, .6)
    proud.talk((b, s.D - 1.2))
    s.add(thought(1060, 285, portrait("crown", "#6b4a2a", s=1.2), t=b + .3, s=.95))
    man.front.hold(b + 1.2, 60, -130, .5)
    old.head.to(b + 1.2, .5, r=8)
    s.cam((0, -200, 50, 1.28), (a, -120, 50, 1.26), (a + 2.4, 330, 60, 1.34), (b, 300, 50, 1.24), (s.D, 300, 40, 1.3))

    # two armies
    s = f.shot(1, 0, 1)
    s.add(sky("dusk"), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 430, .35, 25), meadow(640, "#d9cf9c", "#a9a06c"))
    s.add(flag(180, 700, 260, "#c4382f"), flag(420, 690, 240, "#f0c25a", seed=1))
    for row in range(2):
        for i in range(3):
            for side in (1, -1):
                h = s.add(champion(1, i + row + (side < 0), 800 - side * (1000 - i * 170 - row * 60), 740 + row * 50, s=.5 + row * .06, flip=side))
                h.step(0, 1.8, x=h.at["x"] + side * 230, period=.9)
                pike = lance(200)
                h.front.hand.add(pike)
                aim(h.front, pike, 0, 14, .01)
                aim(h.front, pike, 1.9 + i * .1, 66, .4)
    big = s.add(elephant(1790, 790, .95, -1, "#7c1f2c"))
    big.walk(0, 1.9, x=1430)
    old = s.add(gudarz_rides(-60, 846, s=.76))
    lord = golden(s.add(rides_with_flag(tus_rides(1660, 850, flip=-1))))
    old.step(0, 1.9, x=400)
    lord.step(0, 1.9, x=1190)
    old.rear(2.2, -16, .4, .3)
    s.add(dustcloud(800, 840, 1500, "#e8cfae88", 50))
    s.cam((0, 0, 40, 1.08), (s.D, 0, 50, 1.2))

    # the king calls them
    s = f.shot(1, 1)
    s.add(*palace)
    s.add(rug(800, 620, 1000, 230), seat(800, 742, "#1f6f78", s=1.18))
    a, b, c = s.at(1), s.at(2), s.at(3)
    kavus = s.add(king(800, 698, seated=True, s=1.12, front=(56, -70), back=(-54, -70)))
    crew = [gudarz(-160, 816), prince(0, 832), golden(tus(1760, 816, flip=-1)), fariborz(1600, 832, flip=-1)]
    for p, x in zip(crew, (270, 460, 1330, 1140)):
        s.add(p).walk(0, 2.2, x=x, pace=.5)
        p.lean(2.3, 14, .4).lean(a + .6, 0, .5)
    kavus.front.hold(.2, 90, -160, .5).hold(a, 100, -110, .6).hold(b, 84, -170, .6).hold(c, 40, -60, .6)
    kavus.back.hold(.2, -90, -160, .5).hold(a, -100, -110, .6).hold(b + .6, -54, -70, .6).hold(c, -70, -30, .5)
    kavus.talk((a, s.D - .5))
    kavus.head.to(a, .4, r=-6).to(a + 1.2, .5, r=6).to(b, .5, r=0)
    vision = Node(None, kids=[Node(C(0, 0, 150, lg("#3b2a5a", "#8a4a5a"), GOLD, 5), size=1), dark_castle(0, 118, .4), demon(-96, 122, 0, .2), demon(98, 122, 3, .2, -1)])
    s.add(thought(1010, 270, vision, t=b + .2, s=.95).to(c + 1.8, .8, o=0))
    for i, p in enumerate(crew[1::2]):
        p.head.to(b + .8, .5, r=-8).to(c + 1, .4, r=0)
        p.front.hold(c + 1.6 + i * .3, 14, -128, .5)
        p.lean(c + 1.9 + i * .3, 12, .5)
    s.add(Node(None, 800, 610, glow=[330, "#ffe9a088"], o=0).to(c, .8, o=1))
    s.cam((0, 0, 50, 1.12), (b, 0, 50, 1.16), (c, 60, 20, 1.22), (s.D, 0, 50, 1.34))

    # the earth breathes fire
    s = f.shot(2, 0, 3)
    s.add(sky("red"), drift(170, 1, 200, 12, c="#6b3a4a", c2="#c98f7a"), gloom, meadow(660, "#a58a6a", "#6f5a4a", step=130), dark_castle(1260, 730, .92))
    a, b = s.at(1), s.at(2)
    for i, (x, y, w, h) in enumerate(((1250, 770, 620, 170), (860, 800, 170, 210))):
        s.add(fire(x, y, w, h, 13 - i * 7, 3 + i, o=0).to(a + .2 + i * .5, .6, o=1))
    s.add(Node(None, 1150, 740, glow=[560, "#f9803c66"], o=0).to(a + .3, .8, o=1).swing("s", .05, .7), sparks(1100, 760, 800, 480, 60, o=0).to(a + .5, .5, o=1))
    host = [knight(-520, 780, 2, s=.62), knight(-330, 812, 1, s=.64), fariborz_rides(-160, 800), golden(rides_with_flag(tus_rides(20, 850)))]
    for i, (h, x) in enumerate(zip(host, (-20, 130, 350, 590))):
        s.add(h).step(0, a, x=x, period=.95)
        h.rear(a + .5 + i * .1, -20, .4, .4)
        h.add(Node(None, 10, -250, glow=[120, "#ff6a2c99"], o=0).to(b + 1.6 + i * .2, .8, o=1).swing("s", .1, .6, i * .3))
        h.head.to(b + 1.8 + i * .2, .4, r=12)
        h.rider.swing("x", 3, .25, i * .3, b + 1.8, s.D)
        h.back.hold(b + 2 + i * .2, 24, -186, .4).shake(b + 2.4, s.D, 16, .35)
        if i < 3:
            pike = lance(230, hot=True)
            h.front.hand.add(pike)
            h.front.hold(0, 96, -100, .01)
            aim(h.front, pike, 0, 8, .01)
            pike.point.to(b + .1 + i * .3, .5, o=1)
    s.add(fire(160, 880, 300, 110, 7, 6, o=0).to(b + 1, .7, o=1))
    s.cam((0, 60, 40, 1.12), (a, 120, 50, 1.14), (b, -60, 50, 1.18), (s.D, -240, 50, 1.4))

    # no gate anywhere
    s = f.shot(2, 3)
    s.add(sky("dusk"), Node(None, o=0, kids=[sky("night"), moonlight(1300, 170)]).to(.8, .5, o=1).to(1.9, .5, o=0).to(2.9, .5, o=1).to(3.9, .6, o=0), gloom, meadow(600, "#a99a72", "#7a6a52", step=110))
    a = s.at(1)
    far = [fariborz_rides(1560, 668, s=.36, flip=-1), golden(rides_with_flag(tus_rides(1700, 668, s=.36, flip=-1)))]
    for h in far:
        s.add(h).gallop(1.3, 2.3, x=h.at["x"] - 1750)
    s.add(dark_castle(800, 720, .92))
    near = [knight(-520, 800, 2, s=.6), fariborz_rides(-330, 816, s=.7), golden(rides_with_flag(tus_rides(-120, 850, s=.72)))]
    for h, x in zip(near, (430, 640, 900)):
        x0 = h.at["x"]
        s.add(h).gallop(0, 2, x=x0 + 2300)
        h.to(2.1, .01, x=x0)
        h.gallop(2.7, a - 2.7, x=x, ease=OUT)
        h.head.to(a - 1, .4, r=-9).to(a - .1, .5, r=14)
        h.to(a + .4, .3, sx=-1)
        h.step(a + .7, s.D - a - .6, x=x - 420, period=1)
    s.cam((0, 0, 0, 1.06), (a, 0, 30, 1.12), (s.D, -120, 50, 1.26))

    # the letter
    s = f.shot(3, 0, 3)
    s.add(sky("gold"), drift(170, 1, 300, 10), far_hills([ROCK[4], ROCK[2]], 430, .35, 45), dark_castle(1330, 620, .42, depth=.6), meadow(620))
    a, b = s.at(1), s.at(2)
    mount = s.add(Horse(1330, 800, .74, -1, **CHESTNUT))
    old = s.add(gudarz_rides(-330, 806, s=.74))
    man = s.add(giv(1190, 822, flip=-1))
    scribe = s.add(Person(960, 806, "#8fa3b5", "#2b4fa0", "turban", "#241914", s=1.06, flip=-1, hatc="#c98f28", front=(56, -112), back=(44, -96)))
    hero = s.add(prince_rides(-60, 850))
    old.step(0, 3.2, x=210)
    hero.step(0, 3.2, x=560)
    mount.body.swing("r", .8, 2.8)
    man.lean(3.3, 12, .5).lean(4.4, 0, .5)
    paper = Node(more.scroll(0, 0), 896, 688, s=.72, size=1.5)
    pen = extra(P("M0 0L22 -40", "none", "#3b2016", 4) + P("M0 0L22 -40L30 -34Z", "#fbf6ea", INK, 1), 0, 6)
    scribe.front.hand.add(pen)
    scribe.front.shake(a, b - 1.4, 9, .34)
    scribe.head.to(a, .5, r=10)
    hero.head.talk((a, b - 1.4))
    hero.front.hold(a, 112, -150, .6).shake(a + .8, b - 1.6, 9, .8)
    hero.head.to(a + 2.6, .5, r=-6).to(b - 1, .4, r=0)
    s.add(Node(None, 1115, 500, glow=[150, "#8a3a5a88"], o=0, depth=.6).to(a + 1.5, .8, o=1).to(b - 1, .6, o=0))
    s.add(paper.to(b - 1, .8, x=664, y=560).to(b - .1, .2, o=0))
    pen.hide(b - 1.1, .1)
    scribe.front.hold(b - 1, 100, -160, .5).hold(b + .1, 30, -110, .5)
    scribe.walk(b - .1, .9, x=1110, y=790, pace=.4)
    hero.front.hold(b - .8, 118, -110, .5)
    tied = lance(230, letter=True)
    s.add(later(tied, b - .15, .15))
    tied.at.update(x=652, y=553)
    man.walk(b - .2, 1, x=875, y=832, pace=.45)
    tied.to(b + 1, 1, x=776, y=640)
    hero.front.hold(b + 1, 126, -90, .6).hold(b + 2.2, 108, -80, .6)
    man.front.hold(b + .7, 88, -168, .6)
    man.back.hold(b + 1.4, 70, -130, .6)
    man.nod(b + 2.2, 9, .4)
    s.cam((0, -40, 40, 1.1), (a, 0, 50, 1.2), (b, -20, 40, 1.26), (s.D, 10, 30, 1.36))

    # Giv sets the letter against the wall
    s = f.shot(3, 3, 6)
    s.add(sky("storm"), drift(150, 1.1, 200, 14, c="#6b7490", c2="#c9d0de"), drift(260, .9, 900, 9, -1, c="#6b7490", c2="#c9d0de"), gloom, meadow(650, "#b9c49c", "#87a07a"))
    a, b = s.at(1), s.at(2)
    s.add(gudarz_rides(90, 740, s=.42), prince_rides(250, 752, s=.46))
    wall = s.add(dark_castle(1180, 760, 1))
    beam = rays(1180, 480, o=0)
    s.add(beam)
    man = s.add(giv_rides(-260, 836, s=.78, **CHESTNUT))
    man.gallop(0, 2, x=770, ease=OUT)
    pike = lance(270, letter=True)
    man.front.hand.add(pike)
    man.front.hold(0, 92, -110, .01).hold(1.9, 112, -122, .6)
    aim(man.front, pike, 0, 12, .01)
    aim(man.front, pike, 1.9, 62, .6)
    man.back.hold(2.8, 60, -230, .6).hold(a + .6, 40, -60, .4)
    man.head.to(2.7, .5, r=-10).to(a + .6, .4, r=0)
    man.head.talk((2.9, a - .2))
    light = Node(None, 1011, 452, glow=[170, "#fff3b0cc"], o=0)
    s.add(light.to(3.2, 1.6, o=.8).to(a + .1, .3, o=1).to(a + .7, .6, o=0).swing("s", .08, 1))
    pike.letter.to(a, .5, o=0, s=.3)
    s.add(Node(None, 1011, 462, o=0, dust=dict(n=40, box=[-40, -60, 40, 60], vy=-50, sway=30, life=1.2, size=[2, 5], colors=["#fff6c0", "#f9d35c", "#ffffff"])).to(a, .2, o=1).to(a + 1.1, .5, o=0))
    aim(man.front, pike, a + .7, 10, .4)
    man.to(a + .9, .25, sx=-1)
    man.gallop(a + 1.1, 1.8, x=-420, ease=IN)
    s.add(flash(b, .8), flash(b + .5, .5))
    wall.crack.to(b, .05, o=1).to(b, .8, IN, sy=1).to(b + .7, 1.2, OUT, sx=1)
    wall.swing("x", 6, .13, 0, b, b + 2.4)
    for i, i_ in enumerate(wall.imps):
        i_.swing("r", 16, .3, i * .3, b, s.D)
    for i in range(9):
        o = P(cr([(-26, 10), (-20, -14), (4, -22), (26, -6), (18, 16)], True), "#5a5472", INK, 1.6)
        t = b + .3 + i * .17
        s.add(Node(o, 1090 + i * 53 % 200, 300 + i * 37 % 160, s=.6 + i % 3 * .3, o=0, size=1.2).to(t, .05, o=1).to(t + .05, .8, IN, y=782 + i % 3 * 16, x=1030 + i * 91 % 330, r=200 - i * 60))
    s.add(dustcloud(1190, 790, 560, "#c9c3e688", 40, o=0).to(b + .5, .4, o=1))
    beam.to(b + .8, .6, o=.8).to(b + 2.4, 1.2, o=0)
    s.wash("#0b0a1c", (0, 0), (b + 1.6, 0), (b + 3.4, .82), (s.D, .86))
    s.cam((0, -40, 40, 1.08), (2, 60, 30, 1.14), (a, 130, 0, 1.34), (b, 140, 10, 1.2), (b + 1.6, 160, 10, 1.14), (s.D, 160, 10, 1.1))

    # arrows in the dark, and the light
    s = f.shot(3, 6)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(sky("storm"), Node(None, o=0, kids=[sky("dawn"), drift(170, 1, 300, 14), drift(240, .8, 900, 12, -1)]).to(b, 1.4, o=1), far_hills(None, 430, .35, 55), meadow(650, "#c9dcae", "#93b884"))
    wall = s.add(dark_castle(1150, 760, 1))
    wall.crack.at.update(o=1, sx=1, sy=1)
    s.wash("#0b0a1c", (0, .84), (b, .8), (b + 1.2, 0))
    s.add(rays(1150, 480, o=.12).to(b - .1, .9, o=1).to(c, 1.4, o=.25), Node(None, 1150, 500, glow=[420, "#fff3b0bb"], o=.25).to(b, .7, o=1).to(c, 1, o=.35))
    wall2 = Node(None, 1150, 760, kids=[wall.entrance])
    wall.kids.remove(wall.entrance)
    wall.crack.to(c - .7, .6, o=0)
    wall.entrance.to(c - .8, .7, o=1)
    s.add(wall2)
    for i, i_ in enumerate(wall.imps):
        i_.to(a + 1.4 + i * .3, .5, o=0, y=i_.at["y"] + 30)
    foes = [s.add(demon(x, 800 + i % 2 * 26, i, .52, -1)) for i, x in enumerate((940, 1100, 1260, 1420))]
    for i, d in enumerate(foes):
        t = a + .5 + i * .6
        d.stamp(0, t, .8)
        d.pose(.2 + i * .1, (-160, 40), (-60, -40), .5)
        d.to(t, .6, IN, r=76, y=d.at["y"] + 6).to(t + .8, .5, o=0)
        s.add(Node(None, d.at["x"] + 60, 780, o=0, dust=dict(n=26, box=[-110, -40, 110, 20], vy=-60, sway=26, life=1.1, size=[8, 24], colors=["#4d3a5a99", "#2a223399"])).to(t + .5, .2, o=1).to(t + 1.3, .6, o=0))
    r = random.Random(4)
    for i in range(34):
        d = foes[i % 4].at
        s.add(arrow(1 + i * .11, r.uniform(180, 520), r.uniform(40, 200), d["x"] + r.uniform(-90, 90), d["y"] - r.uniform(20, 190), .5, False, 10, .9))
    for i, x in enumerate((90, 210, 330)):
        p = s.add(soldier(x, 800 + i * 16, i, s=1.02))
        w = bow()
        p.front.hand.add(w)
        p.front.hold(.1, 96, -190, .4)
        p.back.hold(.1, 40, -170, .4)
        aim(p.front, w, .1, -30, .4)
        p.back.shake(.8, a + 2.8, 18, .44)
        p.front.hold(b + .4, 50, -90, .6)
        aim(p.front, w, b + .4, 40, .6)
        p.head.to(b + .3, .6, r=-6)
    hero = s.add(prince_rides(560, 850, s=.84))
    hero.gallop(0, .8, x=640, ease=OUT)
    hero.front.hold(.1, 126, -170, .4).hold(b + .8, 108, -60, .7).hold(c, 122, -140, .6)
    hero.head.talk((.1, a + .7))
    s.add(petals(700, 260, 1700, 50, o=0).to(b + .8, 1, o=1))
    s.wash("#0b0a1c", (0, .22), (b, .2), (b + 1, 0))
    s.add(flash(b + .1, .6, "#fff6cf", 1.2))
    s.cam((0, -60, 40, 1.12), (a, 60, 40, 1.12), (b, 60, 30, 1.1), (c, 120, 40, 1.16), (s.D, 200, 70, 1.34))

    # the city, and the house of the fire
    s = f.shot(4)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 500, 12), far_hills([ROCK[0], ROCK[2]], 420, .35, 65))
    a, b = s.at(1), s.at(2)
    s.add(city(260, 610, .62, depth=.7), city(1400, 600, .62, depth=.7), city(830, 590, .5, depth=.6), meadow(600, "#d5e8b8", "#9dc08c"))
    s.add(trees(("cypress", 60, 700, 300), ("blossom", 1330, 710, 300), ("cypress", 1500, 720, 330), ("blossom", 420, 690, 260), ("cypress", 1230, 690, 260), ("blossom", 560, 680, 220), ("blossom", 1110, 680, 230), depth=.95))
    s.add(Node(None, 830, 520, glow=[380, "#fff3b0aa"], o=0).to(a - .4, .8, o=1).to(b, 1, o=.5))
    dome = Node(None, 830, 742, sy=.02, o=0, kids=[fire_temple()])
    s.add(dome.to(a + .3, .2, o=1).to(a + .4, 2.6, OUT, sy=1), dustcloud(830, 748, 560, o=0).to(a + .4, .2, o=1).to(a + 2.6, .6, o=0))
    s.add(fire(830, 738, 74, 110, 5, 2, 30, o=0).to(a + 3.3, .6, o=1), Node(None, 830, 690, glow=[150, "#f9a03c88"], o=0).to(a + 3.3, .6, o=1).swing("s", .08, .8))
    for i, x in enumerate((640, 1020)):
        p = later(s.add(Person(x, 790, "#fbf6ea", None, "turban", ("#f7f3ea", "#4a3626")[i], s=.8, flip=1 if x < 800 else -1, motif="#d9c08a", hatc="#d9a93a", front=(40, -150), back=(30, -140))), a + 3.2, .5)
        p.lean(a + 4.2 + i * .2, 14, .7)
    hero, old = s.add(prince(-40, 836)), s.add(gudarz(-200, 826))
    hero.walk(0, a, x=430)
    old.walk(0, a, x=270)
    hero.front.hold(a - .2, 80, -190, .6).hold(a + 3.4, 16, -140, .6)
    hero.head.to(a + 2, .6, r=-7)
    old.head.to(a + 2.2, .6, r=-7)
    hero.hide(b - .5, .4)
    old.hide(b - .5, .4)
    for h, x in ((giv_rides(-420, 846, s=.74, **CHESTNUT), 700), (gudarz_rides(-170, 846, s=.74), 960), (prince_rides(80, 856, s=.8), 1240)):
        later(s.add(h), b - .5, .3).step(b - .5, s.D - b + .5, x=x, period=.9)
    s.add(petals(800, 220, 1600, 40, o=0).to(b - .8, .8, o=1))
    s.cam((0, -140, 30, 1.24), (a, -60, 30, 1.12), (b, 0, 20, 1.12), (s.D, 40, 50, 1.2))

    # Tus asks to be forgiven
    s = f.shot(5, 0, 3)
    s.add(sky("dawn"), sun(1300, 180), drift(170, 1, 300, 10), far_hills(None, 430, .35, 75), city(1300, 640, .5, depth=.6), meadow(640))
    s.add(Node(more.tent(330, 770, 1.3, "#2b4fa0", "#f0c25a"), size=1))
    a, b = s.at(1), s.at(2)
    old, man = s.add(gudarz(130, 806)), s.add(giv(300, 812))
    hero = s.add(prince(500, 832))
    up = s.add(with_flag(tus(1700, 832, flip=-1)))
    pair = boots(.9)
    pair.at.update(y=14)
    up.back.hand.add(pair)
    up.back.hold(0, 40, -90, .01)
    up.walk(0, 2.3, x=880, pace=.5)
    up.hide(2.9, .2)
    pole = later(s.add(kaveh_flag(290, 1.16, x=817, y=832)), 2.9, .2)
    kneel = later(s.add(tus(900, 836, flip=-1, seated=True, front=(76, -90), back=(66, -84))), 2.9, .2)
    pair2 = boots(.9)
    pair2.at.update(y=6)
    kneel.front.hand.add(pair2)
    kneel.lean(3.1, 14, .5)
    kneel.head.to(3.2, .5, r=14).to(b, .5, r=-8)
    kneel.talk((3.4, a - .3))
    hero.walk(a - 1.1, .8, x=600, pace=.4)
    hero.head.to(a, .3, r=-12).to(b - .2, .4, r=0)
    hero.head.talk((a, b - .3), (b, s.D - .6))
    hero.hold.swing("y", 5, .32, 0, a, b - .3)
    hero.front.hold(a, 40, -120, .4).hold(b, 104, -140, .5)
    man.head.to(a + .2, .4, r=-6)
    again = later(golden(s.add(with_flag(tus(880, 832, flip=-1)))), b + 1.3, .2)
    kneel.hide(b + 1.3, .2)
    pole.hide(b + 1.3, .2)
    again.back.hold(b + 1.6, 14, -130, .5)
    again.lean(b + 1.9, 10, .5)
    s.cam((0, 40, 50, 1.14), (2.6, -40, 50, 1.22), (s.D, -90, 50, 1.44))

    # the crown
    s = f.shot(5, 3)
    s.add(*palace)
    s.add(rug(800, 620, 1000, 230), Node(None, 1000, 560, glow=[340, "#ffe9a099"], o=0).to(s.at(1) + 2.6, 1, o=1), seat(1000, 742, "#d9a93a", s=1.18))
    a = s.at(1)
    crowd = [(gudarz, 150, 800, 1), (golden, 280, 826, 1), (giv, 1330, 800, -1), (fariborz, 1460, 826, -1)]
    lords = [s.add(golden(with_flag(tus(x, y, flip=d))) if make is golden else make(x, y, flip=d)) for make, x, y, d in crowd]
    youth = s.add(prince(330, 800))
    youth.front.hold(0, 60, -110, .01)
    youth.walk(.2, 3.6, x=1000, y=760)
    youth.to(4, .3, sx=-1)
    youth.hide(4.5, .25)
    throned = later(s.add(prince(1000, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70))), 4.5, .25)
    king_ = later(s.add(crowned(1000, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70))), a + 3, .15)
    throned.hide(a + 3.05, .15)
    kavus = s.add(king(480, 810, s=1.12))
    kavus.back.hold(0, -50, -110, .01).hold(4, -26, -104, .5)
    kavus.walk(.2, 3.6, x=870, y=790)
    kavus.front.hold(1.6, 90, -150, .6).hold(a - .6, 60, -110, .5)
    top = later(Node(lib.crown(0, 0, 1.35), 0, 6, size=2), a - .2)
    kavus.front.hand.add(top)
    aim(kavus.front, top, a - .4, 0, .2)
    kavus.front.hold(a + .3, 36, -196, .7)
    aim(kavus.front, top, a + .3, 0, .7)
    kavus.head.to(a + .5, .5, r=7).to(a + 1.6, .4, r=0)
    kavus.head.shut(a + .8, a + 1.6)
    kavus.walk(a + 1.6, .6, x=862, y=742, pace=.3)
    kavus.front.hold(a + 1.8, 88, -231, .7)
    aim(kavus.front, top, a + 1.8, 0, .7)
    throned.head.to(a + 1.4, .5, r=10)
    top.hide(a + 2.6, .05)
    s.add(later(Node(lib.crown(0, 0, 1.45), 960, 486, size=2), a + 2.55, .05).to(a + 2.6, .4, x=998, y=452).to(a + 3.05, .1, o=0))
    kavus.front.hold(a + 3.4, 40, -120, .7)
    kavus.walk(a + 3.6, .8, x=800, y=816, pace=.4)
    kavus.back.hold(a + 4.4, -60, -170, .6)
    king_.front.hold(a + 4.2, 80, -140, .7)
    for i, p in enumerate(lords):
        if i != 1:
            p.front.hold(a + 3.4 + i * .1, 70, -230, .4).shake(a + 3.8, s.D, 22, .5)
        p.head.to(a + 3.2 + i * .1, .4, r=-6)
    for shape, colors, n in (("petal", ["#f0c25a", "#f9e08a", "#fff0b0"], 150), (None, ["#c4382f", "#2b4fa0", "#2f9a7a", "#7a3b8a"], 80)):
        s.add(Node(None, 800, 150, o=0, dust=dict(n=n, box=[-800, -200, 800, 100], vy=230, sway=8, life=3.2, size=[9, 14] if shape else [6, 9], colors=colors, **({"shape": shape} if shape else {}))).to(a + 3.3, .8, o=1))
    s.cam((0, -140, 50, 1.16), (4, 60, 50, 1.22), (a + 1, 120, 30, 1.4), (a + 3.2, 130, 20, 1.46), (s.D, 40, 40, 1.14))
    return f
