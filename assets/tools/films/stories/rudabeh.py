"""Zal and Rudabeh."""
from cast import *
from sets import *
from stage import Film
from bahram_whip import tear
from esfandiar import loose_bow, tears
from manuchehr import aim, later
from zal import infant, nest


def lover(x, y, **k):
    """Zal, young and white-haired."""
    return Person(x, y, "#fbf0dc", "#2f7a56", "diadem", None, **{"hair": "#fffdf6", "motif": "#c98f28", "s": 1.12, "front": (30, -108), "back": (-28, -102), **k})


def rudabeh(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "diadem", female=True, **{"hatc": "#c43000", "motif": "#fbf0dc", "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def mehrab(x, y, **k):
    return Person(x, y, "#7a559c", "#1f6f78", "crown", "#241914", **{"s": 1.14, "motif": "#f0d078", **k})


def sindokht(x, y, **k):
    return Person(x, y, "#1f6f78", "#d9762b", "veil", female=True, **{"hatc": "#fbf0dc", "motif": "#fbf0dc", "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def sam(x, y, **k):
    return Person(x, y, "#2b4fa0", "#8a2433", "helmet", "#8d8478", **{"motif": "#e6bf73", "s": 1.16, **k})


def shah(x, y, **k):
    """King Manuchehr."""
    return Person(x, y, "#2f7a56", "#d9762b", "crown", "#6a5a4a", **{"motif": "#f0d078", "s": 1.16, "front": (56, -80), "back": (-54, -70), **k})


def posy(s=1, **k):
    return extra("".join(P(f"M0 10Q{x / 2} -10 {x} {y}", "none", "#3f7a4a", 2.4) + flower(x, y, 9, c, "#f9d35c", 6) for x, y, c in ((-16, -26, "#c4382f"), (0, -36, "#f3a9c0"), (15, -26, "#7a559c"), (-6, -18, "#fff3f0"), (8, -16, "#e8923a"))), 0, 0, s, **k)


def long_hair():
    way = [(0, 0), (-30, 26), (-74, 60), (-92, 130), (-84, 210), (-94, 290), (-90, 350)]
    o = P(rib(way, [12, 14, 15, 14, 13, 11, 5], 50), "#17101a", INK, 1.4) + "".join(P(f"M{a - 11:.0f} {b - 5:.0f}q11 12 22 0", "none", "#6b5360", 1.6) for a, b in sample(way, 24)[2:-1])
    return o + C(-90, 350, 6, GOLD, INK, 1)


def plain_maid(x, y, n=0, **k):
    """A servant, in plain clothes."""
    return lady(x, y, n, **{"motif": None, **k})


def zal_rides(x, y, **k):
    """Zal on his white horse."""
    ride = Horse(x, y, **{"s": .78, "col": "#e9e2d6", "cloth": "#c4382f", "mane": "#b9ada0", "robe": "#2f7a56", "trousers": "#fbf0dc", "hat": "none", "motif": "#c98f28", **k})
    ride.rider.kids.remove(ride.head)
    ride.head = Head(G(looks(-200, "diadem", None, False, "#f6d9bd", "#c4382f", 1.22, "#fffdf6"), "translate(-3 212)"), 3, -152, 1.22, "#f6d9bd", 3, size=1.2, face_at=(1, -24))
    ride.rider.kids.insert(-1, ride.head)
    return ride


def page_boy(x, y, **k):
    return Person(x, y, "#d9762b", None, "cap", None, **{"s": .98, "hatc": "#2f7a56", "motif": None, "front": (30, -108), "back": (-26, -104), **k})


def her_face(s=1.1, x=0):
    """Rudabeh in the thoughts of others."""
    return Node(clip("M-150 -90H150V112H-150Z", G(looks(-190, "diadem", None, True, "#f6d9bd", "#c4382f", 1.12), "translate(0 255)")), x, 0, s=s, size=1.2)


def blush(p, t, size=1):
    """The face turns red."""
    p.head.add(Node("".join(P(cr([(x - 5.5, y), (x, y - 4), (x + 5.5, y), (x, y + 4)], True), "#e03c4c88", "none", 0) for x, y in ((-7, 5), (12, 5))), 1, -30, s=1.12, o=0, size=1.6).to(t, 1, o=1))


class WaterBird(Node):
    """A white bird that beats its wings until fall(t)."""

    def __init__(self, x, y, s=1, flip=1, **k):
        super().__init__(None, x, y, s=s, sx=flip, **k)
        wing = P(cr([(0, 6), (-26, -50), (-74, -92), (-66, -54), (-58, -24), (-34, 8)], True), "#f7f3ea", INK, 1.6) + P("M-10 -8L-58 -66M-18 0L-56 -40M-24 4L-50 -18", "none", "#8fa3b5", 1.6)
        body_ = P(cr([(-62, 6), (-20, -12), (22, -8), (40, 0), (22, 14), (-20, 18)], True), "#f7f3ea", INK, 1.6) + P(rib([(30, 0), (58, -8), (82, -4)], [13, 8, 8], 10), "#2f7a56", INK, 1.4) + C(86, -5, 9, "#2f7a56", INK, 1.4) + C(88, -7, 2, "#fff") + P("M94 -8L112 -3L94 1Z", "#e8923a", INK, 1)
        self.wings = [Node(wing, 6, -4, size=1.4), Node(wing, 0, 0, size=1.4)]
        self.add(self.wings[0], Node(body_, size=1.4), self.wings[1])

    def fly(self, t0, t1):
        for w in self.wings:
            w.swing("r", 34, .5, 0, t0, t1).swing("sy", .3, .5, .25, t0, t1)
        return self


def signet(s=1, **k):
    return Node(C(0, 0, 10, "none", INK, 6) + C(0, 0, 10, "none", GOLD, 4) + C(0, -13, 6.5, "#c4382f", INK, 1.2), 0, 0, s=s, size=2, **k)


def goblet(jewels=True, s=1, **k):
    """A golden cup full of jewels."""
    o = "".join(C(-13 + i * 9, -24 - (i % 2) * 6, 6, c, INK, .9) for i, c in enumerate(("#c4382f", "#2b4fa0", "#2f7a56", "#f7f3ea"))) if jewels else ""
    return Node(o + P("M-20 -22H20Q18 2 4 6V18H14V23H-14V18H-4V6Q-18 2 -20 -22Z", GOLD, INK, 1.4), 0, -4, s=s, size=1.5, **k)


def scythe():
    return Node(P(rib([(0, 44), (4, -50), (0, -134)], [8, 8, 7], 16), "#7a4a2a", INK, 1.6) + P(cr([(-8, -122), (-8, -178), (18, -230), (92, -262), (52, -214), (22, -176), (12, -122)], True), "#dfe7ee", INK, 1.8), size=1.4)


def armed_sindokht(x, y, **k):
    """Sindokht with the helmet on her head."""
    return Person(x, y, "#1f6f78", "#d9762b", "helmet", female=True, **{"hatc": "#c43004", "motif": "#fbf0dc", "step": 14, "s": 1.08, "front": (28, -108), "back": (-24, -104), **k})


def cr_ground():
    """The road of night and day: dark on the left, bright on the right."""
    o = ""
    for x0, w, a, b in ((L, 1040, "#4f7d6c", "#2f5a5a"), (800, 1040, "#e2d79a", "#b9ad62")):
        o += P(f"M{x0} 690H{x0 + w}V{T + HIGH}H{x0}Z", lg(a, b), "none", 0) + field(x0 + 10, 730, x0 + w - 10, T + HIGH - 20, 64, .95)
    return o + P(f"M{L} 690H{L + WIDE}", "none", INK, 1.6)


def film():
    f = Film("rudabeh", "#4a2247")
    green_hills, river_hills, night_hills = far_hills(None, 420, .35, 4), far_hills([ROCK[4], ROCK[2]], 420, .35, 24), far_hills(more.NIGHT, 440, .35, 34)
    night_grass = meadow(650, "#7fa58c", "#4f7d6c")
    throne_room = [*hall(560, a="#2f7a56", b="#c98f28"), rug(), seat(1290, 742, "#1f6f78", s=1.1)]

    # the road to Kabul
    s = f.shot(0, 0, 1)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 600, 12), green_hills)
    s.add(Node(more.castle(1130, 610, 230, 190, more.OR, more.TE), depth=.5, size=1), meadow(620))
    s.add(trees(("blossom", 160, 730, 330), ("cypress", 1350, 730, 300), ("cypress", 1420, 750, 340)))
    mates = [s.add(knight(x, 790 + i * 14, i, s=.6)) for i, x in enumerate((-160, 20, -330))]
    for m in mates:
        m.step(0, s.D, x=m.at["x"] + 620, period=.9)
    ride = s.add(zal_rides(230, 850, s=.84))
    ride.step(0, s.D, x=900, period=.95)
    ride.front.hold(2.4, 70, -210, .7)
    ride.head.to(2.4, .6, r=-6)
    s.cam((0, -160, 40, 1.14), (s.D, 110, 40, 1.26))

    # the friendly host
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 500, 12), green_hills, meadow(645))
    s.add(extra(more.castle(1010, 740, 480, 400, more.OR, more.TE, win=((1060, 590, 100, 150, ""), (1340, 590, 100, 150, ""))), size=.9, depth=.9))
    s.add(trees(("cypress", 930, 760, 300), ("blossom", 130, 750, 360)))
    ride = s.add(zal_rides(160, 850))
    ride.step(0, 1.6, x=470, period=.95)
    host = s.add(mehrab(1180, 826, flip=-1))
    court = [s.add(noble(x, 806, n, flip=-1)) for x, n in ((1330, 2), (1430, 4))]
    host.walk(0, 1.6, x=820)
    host.front.hold(1.2, 90, -160, .6)
    host.back.hold(1.2, -76, -160, .6)
    host.lean(1.6, 12, .5).lean(2.6, 0, .5)
    m = s.D * .46
    host.talk((1.5, m))
    ride.front.hold(1.8, 70, -190, .6)
    old = Node(None, kids=[portrait("crown", "#241914", s=1.15), Snake(-36, -2, .8, -1, 1), Snake(36, -2, .8, 1, 2)])
    s.add(thought(820, 330, old, t=m, s=.9, light="#c46a8a66"))
    host.front.hold(m + .2, 30, -108, .8)
    host.back.hold(m + .2, -28, -104, .8)
    host.head.to(m + 1, .8, r=13)
    ride.head.to(m + .4, .5, r=-7)
    for i, q in enumerate(court):
        q.nod(1.8 + i * .3, 10)
    s.cam((0, -60, 50, 1.16), (m, 0, 50, 1.2), (s.D, 30, 40, 1.34))

    # what Mehrab says at home
    s = f.shot(0, 2)
    s.add(*hall(560, a="#a8396b", b="#1f6f78", bg="#f6e7cc", night=True))
    s.add(rug(700, 640, 900, 200, "#14504f", "#7a2a4a"), candle(300, 680, 1.1))
    m = s.at(1)
    pa, ma = s.add(mehrab(480, 820)), s.add(sindokht(740, 826, flip=-1))
    pa.talk((.3, m - .3))
    pa.front.hold(.3, 90, -160, .5).hold(1.8, 60, -210, .5).hold(3.6, 90, -150, .5).hold(m, 40, -110, .6)
    ma.nod(1.4, 9)
    ma.talk((m, s.D))
    girl = s.add(rudabeh(1150, 830, flip=-1, front=(16, -140)))
    s.add(curtain(1590, -1, 730, "#7a559c"))
    girl.lean(.4, 9, .8).lean(m, 0, .6)
    blush(girl, m + .1)
    girl.front.hold(m + .3, 20, -152, .5)
    girl.back.hold(m + .3, 24, -146, .5)
    girl.head.to(m + .8, .7, r=10)
    s.add(thought(1010, 270, portrait("diadem", None, hair="#fffdf6", s=1.1), t=2.2, s=.82).to(m, .4, o=0))
    s.cam((0, -60, 50, 1.2), (m - .8, 60, 50, 1.2), (m + .8, 270, 70, 1.6), (s.D, 280, 70, 1.66))

    # the page and the maids
    shore = [sky("gold"), sun(1300, 180), drift(170, 1, 300, 10), river_hills, meadow(560, "#d5e6b8", "#a9c894"), Node(None, depth=.85, kids=[extra(more.tent(0, 0, 1, c, d), x, 640, z) for x, z, c, d in ((980, .6, "#c4382f", "#f0c25a"), (1360, .56, "#2b4fa0", "#f0c25a"), (1170, .76, "#2f7a56", "#f0c25a"))])]
    river = [water(655, 80), meadow(735, "#cfe2b4", "#9dc08c", 46)]
    s = f.shot(1, 0, 1)
    s.add(*shore, *river)
    maids = [s.add(plain_maid(x, 812 + i * 12, n, s=1.04)) for i, (x, n) in enumerate(((330, 1), (480, 4), (640, 3)))]
    servant = s.add(page_boy(1180, 836, s=1.02, flip=-1))
    servant.walk(0, .9, x=880, pace=.36)
    dead = WaterBird(0, 34, .6, r=80)
    servant.back.hand.add(dead)
    servant.talk((.9, 2.2))
    servant.lean(.9, 9, .4)
    servant.front.hold(1, 60, -170, .4).hold(2.1, 88, -128, .4)
    note = extra(more.scroll(0, 0), 0, 0, .46, size=1.4)
    servant.front.hand.add(later(note, 2, .2).to(2.9, .05, o=0))
    maids[2].front.hold(2.2, 104, -124, .5).hold(3.1, 24, -140, .5)
    got = extra(more.scroll(0, 0), 0, 0, .46, size=1.4, o=0)
    maids[2].front.hand.add(later(got, 2.9, .05))
    maids[2].talk((3.1, s.D))
    for i in (0, 1):
        maids[i].front.hold(.6 + i * .3, 20, -146, .4)
        maids[i].front.hand.add(posy(.8))
        maids[i].head.to(1 + i * .4, .4, r=9).to(2.6, .4, r=-4)
        maids[i].hold.swing("y", 3, .5, i * .4, 1.4, 3)
    s.cam((0, 0, 60, 1.3), (s.D, -40, 60, 1.56))

    # the wall of the palace
    wall = Node(more.castle(930, 760, 560, 390, more.TE, more.RD), depth=1, size=.95)
    night = [sky("night"), twinkle(36), moonlight(250, 180), drift(160, 1, 420, 7, c="#8fa3d6", c2="#2b4fa0"), night_hills, night_grass, trees(("cypress", 150, 760, 360), ("blossom", 420, 770, 300))]
    s = f.shot(1, 1, 4)
    s.add(*night)
    a, b = s.at(1), s.at(2)
    girl = s.add(rudabeh(1080, 505, flip=-1, o=0).show(a - .8, .5))
    s.add(wall)
    man = s.add(lover(-80, 836))
    man.walk(0, a, x=760)
    man.head.to(a, .6, r=-13)
    hair = s.add(Node(long_hair(), 1074, 322, sy=.05, sx=.3, o=0, wave=[5, .7, 2.8, 0, 1, 0], size=1.3))
    hair.to(a + .7, .1, o=1).to(a + .8, 1.9, BACK, sy=1, sx=1)
    girl.front.hold(a + .3, 50, -170, .6).hold(b, 78, -130, .7)
    girl.back.hold(a + .3, 40, -160, .6)
    girl.lean(a + .8, 6, .7)
    girl.talk((b, s.D - .3))
    man.front.hold(b, 60, -200, .7)
    s.cam((0, -180, 20, 1.08), (a, 60, 0, 1.06), (b, 140, -10, 1.3), (s.D, 170, 10, 1.42))

    # he kisses her hair, and climbs
    s = f.shot(1, 4, 6)
    s.add(*night)
    a, b = 1.3, s.at(1)
    girl = s.add(rudabeh(1080, 505, flip=-1, front=(40, -140), back=(30, -128)))
    girl.hold.at["r"] = 5
    up = s.add(lover(930, 640, o=0))
    s.add(wall)
    hair = s.add(Node(long_hair(), 1074, 322, wave=[5, .7, 2.8, 0, 1, 0], size=1.3))
    man = s.add(lover(872, 836, front=(66, -170), back=(-28, -102)))
    man.front.hold(.2, 78, -186, .6).hold(a + .2, 60, -110, .7)
    man.back.hold(.2, 74, -176, .6).hold(a + .2, 10, -130, .7)
    man.lean(.3, 8, .6).lean(a, 0, .5)
    man.head.to(a, .5, r=-13)
    man.talk((a, b - .3))
    hair.to(b - .5, .9, sy=.05, sx=.3).to(b + .4, .1, o=0)
    rope = s.add(Node(P(cr([(0, 0), (5, -160), (-4, -330), (0, -500)]), "none", INK, 7) + P(cr([(0, 0), (5, -160), (-4, -330), (0, -500)]), "none", "#d9a24a", 4), 920, 840, sy=.03, o=0, size=1.1))
    man.front.hold(b, 50, -240, .3)
    rope.to(b + .1, .1, o=1).to(b + .2, .6, OUT, sy=1)
    man.to(b + .9, .3, x=900)
    man.front.hold(b + .9, 36, -238, .3)
    man.back.hold(b + .9, 26, -200, .3)
    climb = s.D - b - 2
    man.to(b + 1.2, climb, LINEAR, y=560)
    man.front.shake(b + 1.2, b + 1.2 + climb, 20, .7)
    man.back.shake(b + 1.2, b + 1.2 + climb, 20, .7)
    for i, foot in enumerate(man.shoes):
        foot.swing("y", -8, .7, i * .5, b + 1.2, b + 1.2 + climb)
    man.hide(s.D - .75, .15)
    up.show(s.D - .8, .1).to(s.D - .7, .5, y=505, x=950)
    girl.lean(b, 0).walk(b + .3, .8, x=1120, pace=.3)
    girl.front.hold(s.D - 1.4, 70, -150, .5)
    s.cam((0, 100, 110, 1.5), (a, 110, 80, 1.4), (b, 120, 20, 1.12), (s.D, 130, 0, 1.2))

    # until dawn
    s = f.shot(1, 6)
    s.add(sky("night"), twinkle(30), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["dawn"])), depth=.15, o=0, size=.3).to(.4, s.D * .7, o=1))
    s.add(sun(1080, 560, 1.1, depth=.25).to(1.2, s.D - 1.4, y=300))
    s.add(ridge([(L + i * 230, 560 + 50 * math.sin(i * 2.1)) for i in range(11)], .4, 330, 116, None, 5))
    roof = tiles(L, 640, WIDE, 40, "#1f6f78", "#c4382f", "#f3e2c2", 26) + merlons(L, 640, WIDE, "#2b4fa0") + rect(L, 676, WIDE, 500, "#e9d3b0", INK, 2) + "".join(P(f"M{L} {y}H{L + WIDE}", "none", "#c9ab7c", 1.6) for y in range(712, 960, 38))
    s.add(Node(roof, size=.9), rug(800, 740, 760, 110, "#7c1f2c", "#1a3277"), candle(1160, 800, .9))
    man, girl = s.add(lover(660, 822, seated=True, front=(60, -70), back=(-36, -56))), s.add(rudabeh(930, 822, s=1.12, flip=-1, seated=True, front=(60, -70), back=(-36, -56)))
    man.talk((.4, 1.8))
    girl.talk((2, 3.4))
    man.front.hold(s.D * .5, 96, -84, .8)
    girl.front.hold(s.D * .5, 96, -84, .8)
    girl.head.to(s.D * .55, .7, r=8)
    s.add(petals(800, 260, 1400, 24))
    s.cam((0, 0, 50, 1.2), (s.D, 0, 80, 1.46))

    # the secret ring
    room = [*hall(560, a="#a8396b", b="#1f6f78", bg="#f6e7cc"), rug(800, 640, 940, 210, "#14504f", "#7a2a4a")]
    s = f.shot(2, 0, 1)
    s.add(*room)
    s.add(curtain(-60, 1, 730, "#7a559c"), Node(more.box(0, 0, 150, 84), 1180, 760, size=1.2))
    girl = s.add(rudabeh(960, 826, flip=-1, front=(26, -112)))
    ma = s.add(sindokht(300, 826))
    ma.walk(0, 1.4, x=700, pace=.45)
    ma.front.hold(1, 60, -190, .6)
    ma.front.hand.add(signet(1.5))
    s.add(Node(None, 770, 610, glow=[120, "#ffe9a088"], o=0).to(1.5, .5, o=1).to(3.6, .6, o=0))
    ma.talk((1.6, 3.2))
    girl.lean(1.6, -5, .5)
    girl.front.hold(2, 20, -150, .5)
    girl.back.hold(3.2, 22, -146, .6)
    girl.head.to(3, .6, r=14)
    tears(girl, 3, s.D)
    girl.talk((4, s.D - .3))
    girl.front.hold(4.4, 70, -120, .6)
    ma.front.hold(4, 40, -120, .7)
    ma.walk(4.6, .7, x=810, pace=.35)
    ma.back.hold(5.2, 84, -140, .6)
    ma.front.hold(5.2, 90, -120, .6)
    ma.head.to(5.4, .6, r=8)
    s.cam((0, -60, 50, 1.2), (3, 20, 60, 1.34), (s.D, 90, 60, 1.6))

    # the king is afraid
    s = f.shot(2, 1, 2)
    s.add(*throne_room[:3])
    s.add(seat(1040, 742, "#1f6f78", s=1.16))
    a, b = .6, s.D * .5
    ruler = s.add(shah(1040, 698, flip=-1, seated=True))
    men = [s.add(noble(x, 806 + i * 14, n, s=1.02)) for i, (x, n) in enumerate(((250, 3), (370, 2)))]
    old = s.add(sam(640, 826))
    men[0].front.hold(.4, 20, -146, .5)
    men[1].front.hold(.5, 90, -160, .5)
    ruler.lean(.3, 6, .5)
    ruler.talk((a, s.D - 1))
    fear = Node(None, kids=[portrait("helmet", None, s=1.05, x=30), Snake(-60, 84, .9, -1, 1), Snake(110, 84, .9, 1, 2)])
    s.add(thought(740, 290, fear, t=a + .4, s=.9, light="#c46a6a66").to(b + .4, .6, o=0))
    burning = Node(None, kids=[Node(more.castle(-90, 84, 180, 130, more.OR, more.TE), size=1), fire(0, 92, 230, 180, 8, 3, 30)])
    s.add(thought(740, 310, burning, t=b + .6, s=.9, light="#f9803c66"))
    ruler.front.hold(b, 100, -160, .5).shake(b + .6, s.D - .6, 8, .6)
    old.head.to(b + 1, .7, r=15)
    old.front.hold(b + 1.6, 20, -140, .7)
    s.cam((0, -40, 50, 1.14), (a, 0, 40, 1.2), (s.D, 30, 50, 1.3))

    # father and son
    camp = [sky("dusk"), drift(170, 1, 300, 10), river_hills, meadow(650, "#d9d2a0", "#a9a870"), extra(more.tent(0, 0, 1, "#2b4fa0", "#8a2433"), 1220, 800, 1.2)]
    s = f.shot(2, 2, 3)
    s.add(*camp)
    b = s.D * .6
    old = s.add(sam(1010, 830, flip=-1))
    boy = s.add(lover(200, 830))
    boy.walk(0, 1.2, x=640, pace=.4)
    boy.talk((.9, s.D - .3))
    boy.front.hold(1.1, 86, -170, .5).hold(b, 20, -138, .6)
    boy.back.hold(1.3, -70, -150, .6).hold(b, -28, -102, .6)
    perch = nest(0, 72, .8)
    perch.inside.add(infant(0, -20, .8))
    s.add(thought(810, 260, Node(rocks([(-150, 60), (0, 30), (150, 60)], 80, 70, [ROCK[0], ROCK[2]], 2), size=1), perch, t=1.2, s=.92))
    old.head.to(2, .7, r=14)
    old.front.hold(b, 22, -142, .7)
    old.back.hold(b + .6, 14, -132, .7)
    s.cam((0, -40, 50, 1.2), (s.D, 30, 40, 1.4))

    # the letter
    s = f.shot(2, 3)
    s.add(*camp)
    m = s.D * .46
    old = s.add(sam(560, 826))
    s.add(Node(rect(-90, -50, 180, 12, "#7a3b22", INK, 1.6) + P("M-76 -38V0M76 -38V0", "none", INK, 9), 690, 838, size=1.3))
    paper = s.add(Node(P("M-60 -54L0 -58L54 -54L46 -48H-52Z", "#fffaf0", INK, 1.4), 690, 838, size=1.3))
    pen = extra(P("M0 8L-7 -56L4 -62L6 6Z", "#d9762b", INK, 1.2), 0, 0, 1, r=30)
    old.front.hand.add(pen)
    old.front.hold(0, 92, -70, .1).shake(.2, m - .7, 8, .4)
    old.lean(0, 9, .1).lean(m - .6, 0, .5)
    old.head.to(.01, .1, r=10).to(m - .6, .5, r=0)
    paper.to(m - .7, .2, o=0)
    pen.to(m - .7, .1, o=0)
    note = extra(more.scroll(0, 0), 0, 0, .5, size=1.4, o=0)
    old.front.hand.add(later(note, m - .6, .15).to(m + .5, .05, o=0))
    old.front.hold(m - .5, 104, -170, .5)
    ride = s.add(zal_rides(930, 850, s=.8, flip=-1))
    ride.head.to(.6, .5, r=8)
    ride.front.hold(m - .3, 98, -104, .5)
    got = extra(more.scroll(0, 0), 0, 0, .5, size=1.4, o=0)
    ride.front.hand.add(later(got, m + .5, .05))
    ride.to(m + .9, .35, sx=1)
    ride.front.hold(m + 1, 70, -200, .5)
    ride.gallop(m + 1.2, s.D - m - 1.2, x=2300, ease=IN)
    old.front.hold(m + 1.2, 50, -210, .5)
    s.add(later(dustcloud(1050, 850, 400), m + 1.4, .3))
    s.cam((0, -110, 60, 1.4), (m + .8, -10, 50, 1.26), (s.D, 90, 40, 1.16))

    # she rides out
    s = f.shot(3, 0, 1)
    s.add(sky("day"), sun(1260, 170), drift(170, 1, 300, 12), green_hills, meadow(650, *SAND, step=92))
    s.add(extra(more.tent(0, 0, 1, "#2b4fa0", "#8a2433"), 1370, 780, 1.15))
    m = s.D * .5
    mother = s.add(Horse(-160, 850, .78, 1, "#8a5a3c", "#7a559c", "#3b2016", robe="#d9762b", trousers="#1f6f78", hat="helmet", female=True, hatc="#f5ede1", motif="#fbf0dc"))
    train = [s.add(elephant(-900, 800, 1.1)), s.add(camel(-520, 822, 1, 1, "#1f6f78"))]
    for i, n in enumerate((1, 3, 4)):
        maid = s.add(plain_maid(-330 - i * 125, 852 + (i % 2) * 14, n, s=1, front=(56, -128), back=(46, -118)))
        maid.front.hand.add(extra(scenes.ewer(0, 0, 1, GOLD), 6, 20, .9))
        maid.walk(0, m - .4, x=590 - i * 125)
    mother.step(0, m - .4, x=760, period=.95)
    train[0].walk(0, m - .4, x=20)
    train[1].walk(0, m - .4, x=400)
    old = s.add(sam(1200, 830, flip=-1))
    old.head.to(.6, .5, r=-4)
    old.walk(m - 1, .8, x=1090, pace=.35)
    mother.front.hold(m, 110, -150, .6)
    mother.head.talk((m, s.D - 1.2))
    old.front.hold(m + 1, 18, -140, .7)
    old.lean(m + 1.8, 14, .6)
    s.cam((0, -140, 50, 1.14), (m, 60, 40, 1.16), (s.D, 130, 40, 1.32))

    # what have they done
    def before_sam():
        s.add(*camp[:-1], extra(more.tent(0, 0, 1, "#2b4fa0", "#8a2433"), 1370, 780, 1.15))
        s.add(camel(150, 780, 1, 1, "#1f6f78"), plain_maid(420, 800, 1, front=(56, -128)), plain_maid(300, 816, 4, front=(56, -128)))
        for q in s.nodes[-2:]:
            q.front.hand.add(goblet())
        s.add(soldier(1330, 800, 1, flip=-1))
        s.nodes[-1].front.hand.add(spear(220))
        return s.add(sam(990, 830, flip=-1))
    s = f.shot(3, 1, 3)
    old = before_sam()
    ma = s.add(armed_sindokht(520, 832))
    ma.walk(0, .9, x=680, pace=.4)
    ma.talk((.5, s.D - .8))
    ma.front.hold(.7, 90, -160, .5)
    ma.back.hold(.9, -66, -160, .5)
    town = Node(None, kids=[Node(more.castle(-90, 84, 180, 130, more.OR, more.TE), size=1)])
    s.add(thought(840, 300, town, t=.6, s=.86))
    old.head.to(1.6, .6, r=12)
    s.cam((0, -40, 50, 1.2), (s.D, 0, 40, 1.34))

    # who she is
    s = f.shot(3, 3, 4)
    old = before_sam()
    m = s.D * .55
    ma = s.add(armed_sindokht(700, 832))
    old.front.hold(.2, 14, -140, .5)
    old.back.hold(.2, -20, -240, .5).hold(m, -34, -100, .6)
    old.talk((.4, m - .8))
    ma.nod(1.6, 9)
    ma.front.hold(m - .8, 22, -206, .5)
    ma.back.hold(m - .8, -20, -206, .5)
    bare = s.add(later(sindokht(700, 832, front=(22, -206), back=(-20, -206)), m - .15, .1))
    ma.to(m - .1, .1, o=0)
    iron = Node(helmet(0, 0, 1.1), 0, 8, size=1.5)
    bare.front.hand.add(iron)
    aim(bare.front, iron, .01, 0, .01)
    bare.front.hold(m, 54, -96, .7)
    aim(bare.front, iron, m, 10, .7)
    bare.back.hold(m, 12, -138, .7)
    bare.talk((m + .4, s.D - .2))
    bare.head.to(m + .2, .5, r=-5)
    old.head.to(m + .7, .5, r=-8)
    old.lean(m + .7, -5, .4)
    s.cam((0, 30, 50, 1.34), (m, -40, 60, 1.5), (s.D, -40, 50, 1.66))

    # Sam keeps his word
    s = f.shot(3, 4)
    old = before_sam()
    c, d = s.at(1) + .8, s.at(1) + 1
    ma = s.add(sindokht(700, 832))
    old.talk((.2, s.D - .5))
    old.front.hold(.2, 14, -140, .5).hold(s.at(1), 84, -160, .5).hold(c, 60, -210, .5)
    pair = Node(None, kids=[portrait("diadem", None, hair="#fffdf6", s=1.05, x=-74), her_face(1.05, x=82)])
    s.add(thought(850, 262, pair, t=s.at(1), s=.94))
    old.head.to(c, .4, r=8)
    ma.head.to(c + .3, .5, r=-9)
    ma.hold.swing("y", 3, .4, 0, d, d + 1.2)
    ma.front.hold(d + .3, -64, -170, .6)
    ma.back.hold(d - .2, 14, -136, .5)
    ma.lean(d + 1, 9, .5)
    old.hold.swing("y", 3, .42, 0, d + .3, d + 1.6)
    s.cam((0, 60, 40, 1.24), (c, 40, 40, 1.3), (s.D, 0, 50, 1.4))

    # the wise men ask
    SAGES = (230, 806, "#7a559c", None, "#c4382f"), (360, 826, "#2b4fa0", "#d9b27a", "#1f6f78"), (500, 816, "#8a5a3c", "#fbf0dc", "#2f7a56")
    old_men = lambda: [s.add(Person(x, y, r_, c_, "turban", "#f7f3ea", s=1.08, hatc=h, front=(30, -110))) for x, y, r_, c_, h in SAGES]
    s = f.shot(4, 0, 1)
    s.add(*throne_room)
    a, b = 1.8, 3.4
    ruler = s.add(shah(1290, 700, s=1.1, flip=-1, seated=True))
    sages = old_men()
    boy = s.add(lover(1130, 826, flip=-1))
    boy.walk(0, 1.4, x=930, pace=.5)
    boy.lean(1.6, 10, .4).lean(2.4, 0, .4)
    sages[1].talk((a, s.D - .3))
    sages[1].front.hold(a, 80, -170, .5)
    boy.front.hold(a + 1, 18, -142, .6)
    s.cam((0, 0, 50, 1.08), (s.D, 40, 50, 1.2))

    # night and day
    s = f.shot(4, 1, 3)
    b = s.at(1)
    s.add(sky("night"), twinkle(40))
    s.add(Node(P(f"M800 {T}" + "".join(f"q{-46 if k % 2 else 46} 60 0 120" for k in range(10)) + f"H{L + WIDE + 40}V{T}Z", lg(*SKIES["gold"]), GOLD, 3), size=.6))
    s.add(far_hills(more.NIGHT, 520, .35, 34))
    s.nodes.insert(3, moonlight(420, 210)), s.nodes.insert(4, sun(1200, 210, 1.2))
    s.add(Node(cr_ground(), size=.75))
    black, white = Horse(260, 830, .92, 1, "#17131c", "#2b4fa0", "#0f0c14"), Horse(1030, 830, .92, 1, "#f7f3ea", "#d9a93a", "#d9ccba")
    for h, to in ((black, 400), (white, 1170)):
        s.add(h)
        h.gallop(0, s.D, x=to)
    for x, to in ((140, 280), (910, 1050)):
        s.add(dustcloud(x, 830, 200, "#e8cfae88").to(0, s.D, LINEAR, x=to))
    s.nodes[4].to(b, .5, s=1.6).to(b + .6, .5, s=1.2)
    s.nodes[3].to(b, .5, s=1.4).to(b + .6, .5, s=1)
    s.cam((0, 0, 20, 1.22), (b, 0, 0, 1.12), (s.D, 0, 0, 1.08))

    # the man with the scythe
    s = f.shot(4, 3, 4)
    s.add(sky("dusk"), sun(1180, 330, 1.5), drift(170, 1, 300, 8), far_hills([ROCK[3], ROCK[1]], 440, .35, 74), meadow(650, "#d9c98c", "#a99a5c"))
    old = Person(420, 838, "#5d5580", "#3b2a4a", "turban", "#f7f3ea", s=1.3, motif=None, hatc="#8d8478", front=(70, -120), back=(40, -100))
    blade_ = scythe()
    old.front.hand.add(blade_)
    aim(old.front, blade_, .01, 106, .01)
    old.walk(0, s.D, x=940, pace=.95)
    s.add(old)
    n = int(s.D / 1.1)
    for i in range(n):
        old.front.hold(.1 + i * 1.1, 40, -130, .5).hold(.65 + i * 1.1, 100, -90, .4)
        aim(old.front, blade_, .1 + i * 1.1, 84, .5)
        aim(old.front, blade_, .65 + i * 1.1, 112, .4)
    tuft = lambda c, d: P("".join(f"M{k * 7} 0Q{k * 9} -50 {k * 13} {-92 + abs(k) * 9}" for k in range(-4, 5)), "none", c, 4.5) + "".join(flower(k * 13, -92 + abs(k) * 9, 5, d, "#f9d35c", 5) for k in (-3, -1, 2, 4))
    fresh, dry = tuft("#4f8a4a", "#c4382f"), tuft("#b98f3a", "#e6d5a0")
    for row in (0, 1):
        for i in range(15):
            x = 330 + i * 72 + row * 34
            q = Node(fresh if (i + row) % 2 else dry, x, 806 + row * 58, s=1.45, size=1.6, wave=[7, .7, 2.2, i * .13, 1, 1])
            t = (x - 420 - 130) / 520 * s.D
            if .1 < t < s.D - .3:
                q.to(t, .4, IN, r=80, sy=.8)
            elif t <= .1:
                q.at["r"], q.at["sy"] = 80, .8
            if row:
                s.add(q)
            else:
                s.nodes.insert(5, q)
    s.cam((0, -60, 50, 1.2), (s.D, 90, 50, 1.34))

    # Time
    s = f.shot(4, 4, 6)
    s.add(*throne_room)
    b = s.at(1)
    ruler = s.add(shah(1290, 700, s=1.1, flip=-1, seated=True))
    sages = old_men()
    boy = s.add(lover(900, 826, flip=-1))
    boy.talk((.2, s.D - .5))
    boy.front.hold(.1, 84, -196, .5).hold(b, 88, -140, .5).hold(b + 1.4, 16, -140, .6)
    boy.back.hold(b, -70, -140, .5).hold(b + 1.4, -28, -102, .6)
    for i, m in enumerate(sages):
        m.head.to(.6 + i * .2, .5, r=12)
        m.front.hold(b + .8 + i * .2, 14, -138, .6)
        m.lean(b + 1.4 + i * .2, 12, .6)
    ruler.front.hold(b + 1, 60, -160, .5)
    ruler.nod(b + 1.2, 9)
    s.cam((0, 60, 60, 1.6), (b, 40, 50, 1.4), (s.D, 0, 40, 1.16))

    # the stars
    s = f.shot(4, 6)
    a = .2
    s.add(sky("night"), twinkle(40), night_hills, night_grass)
    boy = s.add(lover(420, 830))
    boy.walk(0, 1, x=560, pace=.4)
    boy.head.to(1, .6, r=-12)
    boy.front.hold(2.4, 14, -140, .7)
    sages = [s.add(Person(x, 826 + i * 6, r_, c_, "turban", "#f7f3ea", s=1.08, flip=-1, hatc=h, front=(30, -110))) for i, (x, r_, c_, h) in enumerate(((1010, "#2b4fa0", "#d9b27a", "#1f6f78"), (1180, "#7a559c", None, "#c4382f")))]
    sages[0].front.hold(a + .5, 60, -230, .6)
    sages[0].talk((a + .5, s.D - .5))
    sages[1].front.hold(a + 1, 50, -226, .6)
    star = [(-120, -40), (-70, -84), (0, -66), (52, -100), (110, -46), (84, 24), (20, 50), (-46, 30)]
    figure = Node(P("M" + "L".join(f"{x} {y}" for x, y in star) + "Z", "none", "#f0d078", 1.6) + "".join(flower(x, y, 8, "#f0d078", "#fff", 5) for x, y in star), size=1.3)
    vision = Node(None, 790, 300, o=0, kids=[Node(None, glow=[300, "#ffe9a077"]).swing("s", .06, 2.4), figure, rakhsh(0, 100, True, s=.42)])
    s.add(vision.to(a + .6, 1.2, o=1).swing("y", 5, 4))
    s.cam((0, -40, 40, 1.12), (a, 0, 40, 1.14), (s.D, 0, 20, 1.26))

    # the king gives his blessing
    s = f.shot(5, 0, 1)
    s.add(*throne_room)
    b = .7
    ruler = s.add(shah(1290, 700, s=1.1, flip=-1, seated=True))
    s.add(noble(330, 800, 3), noble(470, 812, 2))
    boy = s.add(lover(760, 826))
    boy.walk(0, .6, x=880, pace=.45)
    ruler.talk((.4, s.D - 2))
    ruler.front.hold(b, 70, -190, .5).shake(b + .2, b + 1.6, 9, .5)
    s.add(thought(930, 256, her_face(1.15), t=b + .4, s=.86))
    blush(boy, b + .8)
    boy.back.hold(b + 1, 26, -150, .5)
    boy.head.to(b + 1, .5, r=12)
    ruler.front.hold(b + 2.4, 104, -140, .6)
    ruler.hold.swing("y", 3, .42, 0, b + 1.6, s.D)
    s.cam((0, 40, 50, 1.18), (b, 130, 30, 1.24), (s.D, 160, 40, 1.4))

    # Kabul full of music
    street = [sky("day"), sun(300, 170), drift(170, 1, 500, 12), green_hills, Node(more.castle(300, 690, 1000, 330, more.OR, more.TE, win=tuple((x, 600, 90, 140, "") for x in (370, 520, 990, 1140))), depth=.9, size=.9), meadow(690)]
    s = f.shot(5, 1, 2)
    s.add(*street)
    s.add(flag(250, 790, 330, "#c4382f"), flag(1350, 790, 330, "#2b4fa0", -1, seed=2))
    band = [plain_maid(560, 800, 3, front=(20, -100), back=(48, -112)), noble(720, 806, 4, motif=None), plain_maid(890, 806, 1), noble(1050, 800, 5, motif=None, flip=-1, front=(20, -100), back=(48, -112))]
    for i, q in enumerate(band):
        s.add(q)
        if i % 3 == 0:
            q.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -106, .9, r=48))
            q.front.shake(0, s.D, 13, .42)
        elif i == 1:
            drum = Node(C(0, 0, 30, "#c4382f", INK, 2) + C(0, 0, 24, "#fbf0dc", INK, 1.2), 30, -100, size=1.4)
            q.hold.kids.insert(3, drum)
            q.front.hold(0, 40, -120, .01).shake(0, s.D, 18, .36)
        else:
            q.front.hold(0, 50, -230, .01).shake(0, s.D, 14, .5)
            q.back.hold(0, -50, -220, .01).shake(0, s.D, 14, .5)
        q.hold.swing("y", 5, .42, i * .3).swing("r", 3, .84, i * .3)
    ride, old = zal_rides(-60, 862, s=.76), Horse(-330, 846, .76, 1, "#8a5a3c", "#8a2433", "#3b2016", robe="#2b4fa0", trousers="#8a2433", hat="helmet", beard="#8d8478", motif="#e6bf73")
    s.add(old, ride)
    ride.step(0, s.D, x=430, period=.8)
    old.step(0, s.D, x=170, period=.8)
    ride.front.hold(.4, 70, -220, .5)
    s.add(petals(800, 160, 1500, 60))
    s.cam((0, 60, 30, 1.24), (s.D, -40, 40, 1.12))

    # Sam sees Rudabeh
    s = f.shot(5, 2, 3)
    s.add(*room)
    girl = s.add(rudabeh(980, 822, s=1.14, flip=-1, front=(16, -110), back=(24, -104)))
    s.nodes.insert(3, Node(None, 980, 660, glow=[320, "#ffe9a0aa"], o=0).to(.9, .9, o=1))
    girl.at["x"] = 1190
    girl.walk(.3, 1.2, x=980, pace=.4)
    frame = "".join(rect(x, 110, 26, 650, GOLD, INK, 1.8) + rect(x + 5, 130, 16, 610, "#7c1f2c", INK, 1) + vine(x + 13, 734, x + 13, 140, 7, GOLD, 40, "#e6c36a") for x in (640, 1294)) + rect(610, 92, 740, 30, "#1a3277", GOLD, 2.6) + vine(616, 107, 1344, 107, 11, GOLD, 52, "#e6c36a")
    s.nodes[3:3] = [curtain(666, 1, 630, "#7a559c"), curtain(1294, -1, 630, "#7a559c"), Node(frame, size=1)]
    old, ma = sam(480, 830), sindokht(1320, 830, flip=-1)
    s.add(old, ma)
    ma.front.hold(.4, 70, -160, .5)
    old.front.hold(1.5, 80, -170, .5).hold(2.6, 18, -150, .5)
    old.back.hold(1.5, -60, -160, .5)
    old.lean(1.5, -6, .4)
    old.head.to(1.6, .4, r=-9).to(3.4, .4, r=6).to(4, .4, r=-5)
    girl.head.to(1.8, .6, r=10)
    blush(girl, 1.8)
    s.add(petals(900, 260, 1100, 20))
    s.cam((0, -40, 50, 1.16), (1.4, 0, 50, 1.2), (s.D, 90, 60, 1.46))

    # the wedding
    s = f.shot(5, 3)
    s.add(*room[:2])
    s.add(curtain(-60, 1), curtain(1660, -1), rug(800, 640, 1000, 210))
    s.add(Node(more.throne(330, 226, "#5a1f2b"), 800, 742, size=1.1))
    s.add(lover(705, 700, seated=True, front=(70, -76), back=(-40, -60)), rudabeh(895, 700, s=1.12, flip=-1, seated=True, front=(70, -76), back=(-40, -60)))
    guests = [mehrab(330, 816), sindokht(470, 830), sam(1270, 816, flip=-1), noble(1140, 830, 3, flip=-1)]
    for i, p in enumerate(guests):
        s.add(p)
        p.front.hold(.4 + i * .15, 56, -200, .5).shake(1, s.D, 14, .6)
    girl = s.add(plain_maid(200, 836, 3, front=(20, -100), back=(48, -112)))
    girl.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -106, .9, r=48))
    girl.front.shake(0, s.D, 13, .42)
    s.add(Node(None, 800, 200, dust=dict(n=46, box=[-330, -120, 330, 40], vy=150, sway=14, life=3.4, size=[3, 6], colors=["#f9d35c", "#c4382f", "#2b7a56", "#fff6da"])))
    s.add(petals(800, 160, 1500, 60))
    s.cam((0, 0, 50, 1.14), (s.D, 0, 70, 1.36))
    return f
