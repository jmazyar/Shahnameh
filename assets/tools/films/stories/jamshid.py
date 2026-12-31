"""Jamshid: his golden age, Nowruz, and his pride."""
from cast import *
from sets import *
from stage import Film
from akvan import sea
from ferdowsi_son import desk, pen, poet
from haftvad import spindle
from kalila import hoard
from kaveh import smith
from khosrow_snow import angel
from lonbak import bricks
from mani import Bird
from manuchehr import aim, later
from ruzbeh import PLOUGH, farmer, ox
from shirin import lute_for
from tahmuras import Loom, demon, farr, puff, sit

HAMMER = P("M0 20V-84", "none", INK, 9) + P("M0 20V-84", "none", "#a8743f", 6) + rect(-26, -108, 52, 30, "#6f7f97", INK, 1.8)
ANVIL = P("M-44 -52H52Q40 -36 18 -32V-14H34V0H-34V-14H-18V-32H-44Z", "#5d6880", INK, 2)
SEAT = dict(front=(60, -88), back=(-54, -76))


def jamshid(x, y, crowned=True, old=False, **k):
    return Person(x, y, "#fbf0dc", "#c98f28", "crown" if crowned else "none", "#d9d3cc" if old else "#241914", **{"motif": "#c4382f", "s": 1.16, "hair": "#d9d3cc" if old else "#241914", **k})


class Carried(Node):
    """The throne of jewels on the hands of four demons. .board rises when they lift it; x, y is the ground."""

    UP = -318

    def __init__(self, x, y, s=.86, up=True, king_=True, **k):
        super().__init__(None, x, y, s=s, **k)
        self.team = [demon(q, 6 * (i % 2), i, .52) for i, q in enumerate((-262, -88, 88, 262))]
        deck = rect(-340, -44, 680, 44, "#c98f28", INK, 2) + vine(-328, -22, 328, -22, 15, "#7a1f2a", 60, "#8a2433")
        self.gems = "".join(C(-318 + q * 49, -22, 7, ("#c4382f", "#2b4fa0", "#2f7a56")[q % 3], GOLD, 1.6) for q in range(14))
        self.board = Node(None, 0, self.UP if up else -14, kids=[Node(deck, size=1.1), Node(self.gems, size=1.1), Node(more.throne(250, 214, "#8a2433"), 0, -62, size=1.2)])
        self.king = None
        if king_:
            self.king = jamshid(0, -62 - 38 * 1.08, s=1.08, seated=True, **SEAT)
            self.board.add(self.king, *(Person(q, -56, c, "#f0c25a", "turban", b, s=.8, flip=fl, front=(44, -110)) for q, c, b, fl in ((-250, "#2f7a56", None, 1), (250, "#7a559c", "#8d8478", -1))))
        self.add(*self.team, self.board)
        for m in self.team:
            m.pose(0, *(((-166, 4), (166, -4)) if up else ((-20, -40), (20, 40))), .01)

    def lift(self, t, dur=1.6):
        for m in self.team:
            m.pose(t, (-60, -110), (60, 110), .7).pose(t + .7, (-166, 4), (166, -4), dur)
        self.board.to(t + .7, dur, y=self.UP)
        return self


def jewels(x, y, w, t0, t1, n=40, vy=90):
    return Node(None, x, y, o=0, dust=dict(n=n, box=[-w / 2, -30, w / 2, 20], vy=vy, sway=14, life=2.2, size=[3, 6.5], colors=["#e2382f", "#2f8a5a", "#3a68d0", "#f9d35c", "#ffffff"])).to(t0, .4, o=1).to(t1, .5, o=0)


def crowd(s, places, **k):
    """People of all kinds, looking where flip sends them."""
    out = []
    for i, (x, y, z) in enumerate(places):
        p = (farmer if i % 2 else noble)(x, y, i, s=z, flip=1 if x < 800 else -1, **k)
        out.append(s.add(p))
    return out


def dome(w=300, h=170):
    """A bathhouse with three domes."""
    o = "".join(P(f"M{x - r} {-h}C{x - r} {-h - r * 1.3} {x + r} {-h - r * 1.3} {x + r} {-h}Z", "#1f6f78" if r > 60 else "#c98f5a", INK, 1.8) + P(f"M{x} {-h - r * .97}v-20", "none", GOLD, 4) + "".join(C(x + q * r * .4, -h - r * .45, 5, "#f9e7a8", INK, 1) for q in (-1, 0, 1)) for x, r in ((-w * .34, 46), (w * .34, 46), (0, 72)))
    return o + bricks(-w / 2, -h, w, h) + P(archp(-34, 0, 68, 110), "#5a3620", GOLD, 5)


def earth():
    """The whole earth, as on an old map."""
    lands = [[(-60, -30), (-20, -62), (30, -50), (20, -16), (-30, -6)], [(-10, 14), (30, 0), (62, 20), (40, 56), (4, 48)], [(-66, 16), (-38, 12), (-30, 40), (-52, 48)]]
    return C(0, 0, 88, "#2b4fa0", GOLD, 6) + "".join(P(cr(q, True), c, INK, 1.4) for q, c in zip(lands, ("#8fb86a", "#e0c070", "#c98f5a"))) + "".join(P(f"M{a} {b}q8 -6 16 0t16 0", "none", "#8fb3e6", 2) for a, b in ((-20, 66), (40, -22), (-78, 0), (-54, 62)))


def film():
    f = Film("jamshid", "#1a3277")
    court = hall(560, a="#1f6f78", b="#c98f28")
    # hills, meadows and gardens are drawn once and seen in several shots
    green, warm, lawn, sand = far_hills([ROCK[4], ROCK[2], ROCK[0]], 430, .35, 4), far_hills([ROCK[1], ROCK[3]], 450, .35, 74), meadow(640), meadow(650, *SAND, step=96)
    garden = trees(("cypress", 90, 750, 360), ("cypress", 1510, 750, 360), ("blossom", 330, 740, 340), ("blossom", 1290, 740, 340))

    # the golden crown; everybody obeys
    s = f.shot(0, 0, 2)
    b, d = s.at(1), s.D
    s.add(sky("gold"), drift(170, 1, 260, 10), green, lawn)
    s.add(garden)
    s.add(rug(800, 700, 640, 130), seat(800, 742, "#8a2433", s=1.24))
    bare, lord = jamshid(800, 697, False, s=1.2, seated=True, **SEAT), jamshid(800, 697, s=1.2, seated=True, **SEAT)
    s.add(bare.hide(2.35, .1), later(lord, 2.3, .1))
    light = farr(lord, 0)
    light.to(b + .4, 1.6, o=1)
    priest = s.add(Person(1010, 806, "#fbf6ea", "#2f7a56", "turban", "#f7f3ea", s=1.12, flip=-1, hatc="#c98f28", front=(84, -170), back=(50, -140)))
    gold = Node(crown(0, 0, 1.46), 916, 612, size=1.8)
    s.add(gold.to(.9, 1.3, x=803, y=430).hide(2.4, .1))
    priest.front.hold(1, 88, -230, .8).hold(2.5, 40, -120, .6)
    priest.walk(2.7, .8, x=1080, y=796, pace=.4)
    lord.front.hold(b, 70, -150, .7)
    for i, (x, n, fl) in enumerate(((250, 0, 1), (90, 1, 1), (1340, 2, -1), (1510, 3, -1))):
        m = s.add(demon(x + (-420 if fl > 0 else 420), 826 + 8 * (i % 2), n, .56, fl))
        m.pose(0, (-20, -40), (10, -30), .01).to(b - .8 + i * .1, 1.6, OUT, x=x).stamp(b - .8, b + .9, .8)
        m.hold.to(b + 1.3 + i * .15, .7, r=13).to(b + 3.6 + i * .1, .7, r=0)
    for i, (x, y, fl) in enumerate(((560, 470, 1), (1090, 470, -1))):
        a_ = s.add(angel(x + (-900 if fl > 0 else 900), 200, sx=fl, s=.92))
        a_.to(b, 2, OUT, x=x, y=y).swing("y", 10, 2.3, i * .4)
    for i in range(6):
        bird = s.add(Bird(-200 if i % 2 else 1800, 260, .8, 1 if i % 2 else -1).fly(0, d))
        bird.to(b + .3 + i * .15, 2.4, OUT, x=(700, 420, 900, 520, 1180, 610)[i], y=(210, 190, 200, 285, 215, 180)[i]).swing("y", 12, 1.3, i * .2)
    s.cam((0, 0, 40, 1.5), (2.4, 0, 30, 1.46), (b + 1, 0, 0, 1.12), (d, 0, 0, 1.08))

    # iron becomes soft
    s = f.shot(0, 2, 3)
    s.add(*hall(570, "plain", bg="#8a5a4a", arch=None, windows=None))
    s.add(Node("".join(bricks(L + i * 300, 118, 300, 396, "#9a6a50", "#6a3f30", 60, 30) for i in range(7)), depth=.8, size=.7))
    forge = P(archp(-130, 0, 260, 330), "#2a1512", "#5a3620", 12)
    s.add(Node(forge, 330, 640, size=1), fire(330, 636, 190, 190, 8, 3, 30), Node(None, 330, 560, glow=[520, "#f9a03c77"]).swing("s", .06, .7))
    d = s.D
    helm = Node(helmet(0, 0, 2), 700, 370, size=2.2)
    coat = Node(P(cr([(-60, -70), (-22, -84), (0, -70), (22, -84), (60, -70), (74, -30), (48, -22), (46, 70), (-46, 70), (-48, -22), (-74, -30)], True), "#8793a3", INK, 2) + "".join(P(f"M{-40 + (i % 5) * 18} {-50 + (i // 5) * 16}q8 10 16 0", "none", "#dfe7ee", 2) for i in range(35)) + P("M-46 44H46", "none", GOLD, 8), 930, 350, size=1.4)
    sword_ = extra(scenes.sword(0, 0, 0, 1), 1130, 430, 1.15)
    for i, thing in enumerate((helm, coat, sword_)):
        s.add(Node(None, thing.at["x"], 345, glow=[120, "#ffe08a88"], o=0).to(1 + i * .8, .4, o=1), thing.to(.8 + i * .8, .1))
        later(thing, 1 + i * .8, .4)
    s.add(Node(ANVIL, 800, 828, s=1.3, size=1.6))
    lord = s.add(jamshid(660, 834, front=(54, -200), back=(40, -100)))
    tool = Node(HAMMER, s=.95, r=100, size=1.3)
    lord.front.hand.add(tool)
    aide = s.add(smith(990, 834, s=1.1, flip=-1, front=(70, -96)))
    hot = P("M-60 -6H50L66 0L50 6H-60Z", "#f9b84c", "#e2552c", 3)
    s.add(Node(hot, 806, 752, size=1.4, kids=[Node(None, glow=[90, "#f9a03caa"])]).to(.7, d - 1, LINEAR, sx=1.35, sy=.7))
    for i in range(int((d - .3) / .9)):
        t = .1 + i * .9
        lord.front.hold(t, 44, -216, .36).hold(t + .46, 84, -128, .15, IN)
        s.add(Node(None, 806, 748, o=0, dust=dict(n=14, box=[-10, -4, 10, 4], vy=-120, sway=70, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t + .58, .04, o=1).to(t + .76, .2, o=0))
    s.cam((0, 0, 40, 1.14), (d, 40, 40, 1.24))

    # silk and linen: spun, woven, washed, sewn
    s = f.shot(0, 3)
    d = s.D
    s.add(sky("day"), drift(170, 1, 300, 12), green, lawn, water(662, 74, depth=1))
    teacher = s.add(jamshid(130, 834, front=(80, -140)))
    teacher.front.hold(.6, 92, -166, .5).hold(1.8, 40, -110, .6)
    teacher.talk((.3, 1.9))
    lass = s.add(farmer(330, 832, 3, s=1.08, flip=-1, front=(56, -160)))
    thread = Node(P("M0 0V70", "none", "#f3a9c0", 2.6), size=1.4, kids=[Node(spindle().art, 0, 88, size=1.5).swing("sx", .55, .4)])
    lass.front.hand.add(thread)
    aim(lass.front, thread, .01, 0, .01)
    s.add(Loom(610, 806, .4, d * .55, 1, "#a8396b", "#f3a9c0", 10))
    weaver = s.add(farmer(470, 838, 1, s=1.06, front=(76, -140), back=(62, -110)))
    weaver.front.swing("r", 14, .7)
    wash = s.add(farmer(900, 800, 0, s=1.06, front=(60, -80), back=(48, -72)))
    wash.lean(0, 20, .01)
    wash.hold.swing("r", 5, .8)
    sheet = cloth(cr([(-60, -10), (0, -18), (62, -8), (74, 26), (20, 34), (-52, 30)], True), "#fdf9f0", "#8fb3e6", 24)
    s.add(Node(sheet, 990, 726, size=1.2, wave=[9, 1, 1, 0, 0, 0]).swing("x", 12, .8), Node(None, 990, 730, dust=dict(n=14, box=[-70, -6, 70, 10], vy=-22, sway=10, life=1, size=[3, 8], colors=["#ffffffcc"])))
    line = P("M0 0Q150 26 300 0", "none", "#5a3620", 4) + "".join(cloth(f"M{x} 10L{x + 80} 12L{x + 78} 130Q{x + 40} 142 {x + 2} 128Z", c, m, 22) for x, c, m in ((18, "#f3a9c0", "#a8396b"), (110, "#8fd0b8", "#1f6f78"), (202, "#f0d078", "#c4382f")))
    s.add(Node(P("M0 0V230M300 0V230", "none", INK, 9) + P("M0 0V230M300 0V230", "none", "#8a5a3c", 6) + line, 1090, 566, size=1.1))
    tailor = s.add(noble(1290, 846, 1, s=1.14, seated=True, front=(50, -90), back=(30, -60)))
    tailor.head.at["r"] = 10
    s.add(Node(cloth(cr([(-60, -10), (0, -26), (60, -8), (96, 30), (30, 40), (-70, 34)], True), "#c4382f", GOLD, 22), 1320, 806, size=1.3))
    for t in range(int(d / .9)):
        tailor.front.hold(t * .9 + .1, 74, -140, .4).hold(t * .9 + .52, 46, -76, .35)
    tailor.front.hand.add(extra(P("M0 -6V26", "none", "#dfe7ee", 3.4) + P("M0 -6Q-14 20 -30 34", "none", "#fff", 1.4)))
    s.cam((0, -420, 60, 1.32), (d * .22, -380, 60, 1.32), (d * .85, 380, 60, 1.32), (d, 400, 60, 1.34))

    # a place for everyone
    s = f.shot(1, 0, 1)
    a, d = s.at(0), s.D
    s.add(Node(tiles(L, T, WIDE, HIGH, "#1f6f78", "#c98f28", "#f3e2c2", 32), size=.7), Node(rect(L, 770, WIDE, 400, "#e9d3b0", INK, 2) + rect(L, 752, WIDE, 22, "#14504f", GOLD, 2), size=.7))
    lord = s.add(jamshid(170, 836, s=1.2))
    rooms = [("#f3e6c0", "#e0c98a"), ("#e9b7a0", "#c98a7a"), ("#cfe2ee", "#a9cb95"), ("#d9c9e6", "#b9a3cc")]
    marks = [d * q for q in (.36, .52, .67, .81)]
    for i, (c1, c2) in enumerate(rooms):
        x = 450 + i * 292
        arch = archp(-126, 0, 252, 500)
        s.add(Node(P(archp(-140, 6, 280, 520), GOLD, INK, 2) + P(arch, lg(c1, c2), INK, 1.6) + clip(arch, rect(-140, -70, 280, 80, mix(c2, "#5a3620", .25), INK, 1)), x, 760, size=1))
        cell = s.add(Node(None, x, 752))
        if i == 0:
            p = Person(0, 0, "#fbf6ea", None, "turban", "#f7f3ea", s=1.06, seated=True, hatc="#c98f28", motif="#d9c08a", front=(40, -130), back=(22, -124))
            p.hold.swing("r", 5, 2.4)
            cell.add(Node(None, 0, -170, glow=[150, "#fff6da99"]), p, candle(-88, 0, .8), candle(92, 0, .8))
        elif i == 1:
            p = soldier(0, 0, 0, s=1.06, beard="#241914")
            blade_ = blade(0, 1)
            p.front.hand.add(blade_)
            for t, x_, y_, w in ((.01, 56, -150, 20), (marks[1], 30, -200, -10), (marks[1] + .6, 66, -150, 70), (marks[1] + 1.3, 56, -150, 20)):
                p.front.hold(t, x_, y_, .4 if t > 1 else .01)
                aim(p.front, blade_, t, w, .4 if t > 1 else .01)
            cell.add(flag(-80, 0, 330, "#c4382f", 1, 70), p)
        elif i == 2:
            beast = ox(26, -4, .72)
            beast.hold.swing("r", 1.8, .9)
            p = farmer(-74, -2, 0, s=.98, front=(48, -96), back=(30, -92))
            cell.add(beast, Node(PLOUGH, -46, 0, s=.5, size=1.2), p)
        else:
            p = smith(-46, -2, s=1.02, front=(50, -180))
            p.front.hand.add(Node(HAMMER, s=.8, r=100, size=1.2))
            for t in range(int(d / 1.1)):
                p.front.hold(t * 1.1 + .1, 44, -206, .45).hold(t * 1.1 + .6, 80, -118, .16, IN)
            cell.add(p, Node(ANVIL, 66, 0, size=1.2))
        s.add(Node(P(arch, "#141b3d", "none", 0), x, 760, o=.8, size=.8).to(marks[i] - .2, .7, o=0))
        lord.front.hold(marks[i] - .3, 86, -140 - i * 14, .4)
    lord.talk((.3, d - .5))
    s.cam((0, -60, 40, 1.16), (d * .4, -40, 40, 1.14), (d, 60, 40, 1.12))

    # earth, water and bricks
    s = f.shot(1, 1, 2)
    d = s.D
    s.add(sky("dawn"), sun(300, 200), drift(160, 1, 900, 10, -1), warm, sand)
    tall = Node(more.castle(-230, 0, 460, 330, more.TE, more.OR, win=((-190, -130, 90, 140, ""), (100, -130, 90, 140, ""))), 1180, 730, sy=.02, size=1)
    bath = Node(dome(), 720, 730, sy=.02, size=1)
    s.add(tall.to(d * .5, d * .38, OUT, sy=1), bath.to(d * .28, d * .32, OUT, sy=1))
    s.add(Node(None, 720, 500, o=0, dust=dict(n=18, box=[-110, -20, 110, 20], vy=-50, sway=18, life=2.4, size=[8, 22], colors=["#ffffff77"])).to(d * .62, .6, o=1))
    s.add(dustcloud(720, 730, 340), dustcloud(1180, 730, 460))
    mud = P(cr([(-150, 0), (-80, -24), (50, -26), (150, -4), (90, 24), (-80, 26)], True), "#7a4a2a", INK, 2) + P(cr([(-90, -2), (-20, -12), (60, -6)]), "none", "#a8743f", 4)
    s.add(Node(mud, 330, 822, size=1.2, wave=[4, .8, 1, 0, 0, 0]))
    one = demon(330, 822, 0, .62)
    one.pose(0, (-40, -50), (30, 30), .01).stamp(0, d, .7)
    s.add(one, Node(P(cr([(-120, 6), (-60, -10), (50, -10), (120, 4), (70, 24), (-70, 24)], True), "#8a5a34", INK, 1.6), 330, 830, size=1.2))
    jar = extra(scenes.ewer(0, 40), 0, 10, 1.1)
    two = demon(110, 838, 2, .6)
    two.pose(0, (-96, -24), (20, -20), .01)
    two.back.hand.add(jar.swing("r", 6, 1.4))
    s.add(two, Node(None, 246, 690, dust=dict(n=24, box=[-4, 0, 6, 4], vy=130, life=.8, size=[3, 6], colors=["#6f9fd0", "#cfe4f5"])))
    s.add(Node(bricks(-90, -72, 180, 72, "#d9915a", "#8a4a2a", 45, 24), 560, 836, size=1.2))
    for i, (x, n, t) in enumerate(((640, 1, 0), (930, 3, .7))):
        m = demon(x, 838, n, .58)
        m.pose(0, (-88, -20), (-70, -40), .01).to(t, d - t, LINEAR, x=x + 210).stamp(t, d, 1)
        m.back.hand.add(Node(rect(-54, -30, 108, 58, "#d9915a", INK, 2) + P("M-54 0H54M0 -30V0M-26 0V28M26 0V28", "none", "#8a4a2a", 2), 0, 24, r=100, size=1))
        s.add(m)
    lord = s.add(jamshid(1440, 832, flip=-1))
    lord.front.hold(.4, 92, -170, .5).shake(1, d - 1, 8, .9)
    lord.talk((.3, d * .5))
    s.cam((0, -150, 50, 1.2), (d * .3, -120, 50, 1.18), (d, 130, 20, 1.14))

    # gold and rubies
    s = f.shot(1, 2, 3)
    d = s.D
    back, low, high = cave()
    s.add(back, low)
    s.add(Node(rocks([(900, 560), (1060, 330), (1250, 260), (1500, 240), (1860, 260)], 560, 130, [("#8a7a9c", "#5d5580", "#332c52"), ("#7d8aa8", "#4d5f80", "#28344f")], 5), size=.9))
    crack = P(cr([(-24, -170), (40, -120), (18, -40), (80, 20), (50, 120), (-30, 170), (-70, 60), (-40, -20), (-84, -90)], True), "#4a1a14", "#f9d35c", 5)
    vein = crack + "".join(P(f"M{x} {y - r}L{x + r} {y}L{x} {y + r}L{x - r} {y}Z", c, "#fff3c4", 2) for x, y, r, c in ((-6, -120, 20, "#e2382f"), (-34, -70, 16, "#f0c25a"), (0, -40, 18, "#e2382f"), (-10, 20, 22, "#f0c25a"), (36, 30, 18, "#e2382f"), (-30, 80, 20, "#e2382f"), (16, 86, 17, "#f0c25a")))
    s.add(Node(None, 1130, 600, glow=[360, "#f9b84c88"], o=0).to(.8, .6, o=1).swing("s", .08, 1.1), Node(vein, 1130, 590, sx=.05, sy=.3, o=0, size=1.4).to(.7, .1, o=1).to(.75, .7, BACK, sx=1, sy=1))
    s.add(jewels(1090, 640, 120, .9, d, 34, 150), Node(hoard(), 1040, 838, s=1.1, size=1.4))
    lord = s.add(jamshid(780, 836))
    lord.front.hold(.1, 96, -190, .45)
    lamp = s.add(Person(560, 836, "#d9762b", None, "cap", "#4a3626", s=1.04, hatc="#2f7a56", front=(64, -170)))
    lamp.front.hand.add(extra(C(0, 10, 12, "#f9d35c", INK, 1.6) + P("M-9 0H9L5 -10H-5Z", GOLD, INK, 1.2), 0, 8), Node(None, 0, 18, glow=[210, "#f9b84c66"]))
    s.add(high)
    s.cam((0, 60, 60, 1.2), (d, 170, 60, 1.36))

    # from land to land
    s = f.shot(1, 3)
    d = s.D
    s.add(sky("day"), sun(1300, 180), drift(170, 1, 300, -16), drift(260, .8, 1000, -20, -1))
    s.add(Node(ridge([(-240, 500), (0, 430), (240, 540)], 1, 160, 100, None, 3).art + ridge([(1240, 520), (1480, 400), (1860, 420)], 1, 170, 100, None, 3).art + more.castle(1400, 470, 210, 140, more.TE, more.OR), depth=.4, size=.9).to(0, d, LINEAR, x=-70))
    back, *waves = sea(560)
    s.add(back, *waves[:2])
    ship = Boat(480, 726, 1.06, sail="#c4382f")
    ship.deck.add(jamshid(110, -40, s=.92, front=(70, -170)), noble(-70, -40, 3, s=.86, front=(60, -110)), noble(-160, -40, 1, s=.82))
    s.add(Boat(1080, 640, .46, sail="#f0c25a").to(0, d, LINEAR, x=1180), ship.to(0, d, LINEAR, x=830), waves[2])
    s.cam((0, -60, 10, 1.12), (d, 50, 0, 1.1))

    # the throne of jewels rises
    s = f.shot(2, 0, 2)
    b, d = s.at(1), s.D
    hills = Node(green.art, depth=.5, size=green.size)
    s.add(sky("day"), Node(None, kids=[sun(1290, 190)]))
    s.add(hills.to(b + 2.6, d - b - 2.6, IN, y=300))
    for n in (lawn, garden):
        s.add(Node(n.art, depth=.85, size=n.size).to(b + 2.6, d - b - 2.6, IN, y=720))
    for i, (x, y, z) in enumerate(((260, 100, 1.5), (1380, -120, 1.6), (180, -360, 1.4))):
        s.add(Node(cloud(0, 0, 1, 1 if i % 2 else -1), x, y - 300, s=z, size=1.4).to(b + 2.6, d - b - 2.6, IN, y=y + 620))
    lift = Carried(800, 832, .86, False)
    riders = lift.board.kids[3:]
    deck, gems = lift.board.kids[0], lift.board.kids[1]
    later(gems, 1.1, .6)
    for m, x0 in zip(lift.team, (-1100, -960, 960, 1100)):
        x1 = m.at["x"]
        m.at["x"] = x0
        m.to(b - .7, 1.5, OUT, x=x1).stamp(b - .7, b + .9, .7)
    s.add(lift)
    lift.lift(b + 1.1, 1.5)
    walker = s.add(jamshid(430, 836, s=1))
    walker.front.hold(.2, 88, -170, .4).hold(1.8, 40, -100, .5)
    walker.walk(2, 1.1, x=700, pace=.4).hide(3, .3)
    for r in riders:
        later(r, 3.1, .3)
    s.add(jewels(800, 480, 560, .3, 2.6, 60, 130))
    light = farr(lift.king, 0).to(b + 3, 1.4, o=.9)
    lift.king.front.hold(b + 2.6, 74, -170, .7)
    lift.to(b + 2.8, d - b - 2.8, y=800).swing("x", 9, 3.4, 0, b + 3, d)
    s.cam((0, 0, 60, 1.24), (b, 0, 50, 1.2), (b + 2.4, 0, 0, 1.06), (d, 0, 0, 1.06))

    # the people wonder and scatter jewels
    s = f.shot(2, 2, 3)
    d = s.D
    s.add(sky("day"), Node(None, 800, 330, glow=[560, "#ffe9a088"], depth=.4), drift(210, 1.1, 180, 12), drift(180, 1, 1330, -10, -1), Node(green.art, 0, 110, depth=.5, size=green.size), Node(lawn.art, 0, 40, depth=.85, size=lawn.size))
    fly = Carried(800, 560, .56)
    farr(fly.king, 1)
    s.add(fly.to(0, d, LINEAR, y=530).swing("x", 8, 3))
    folk = crowd(s, ((140, 826, 1), (290, 838, 1.04), (450, 830, 1), (610, 840, 1.02), (980, 838, 1.03), (1140, 828, 1), (1300, 840, 1.05), (1460, 828, 1)))
    for i, p in enumerate(folk):
        p.head.at["r"] = -9
        for k_ in range(3):
            t = .2 + (i % 4) * .25 + k_ * 1.6
            p.front.hold(t, 40, -130, .4).hold(t + .5, 56, -240, .3, OUT)
    s.add(jewels(800, 600, 1300, .4, d, 90, -150), jewels(800, 260, 900, .8, d, 60, 110))
    s.cam((0, 0, 40, 1.16), (d, 0, 10, 1.08))

    # Nowruz
    s = f.shot(2, 3)
    b, d = s.at(1), s.D
    s.add(*hall(560, a="#2f7a56", b="#c4382f", bg="#fbf0dc", arch=(800, 460, 430)))
    s.add(rug(800, 640, 1160, 210, "#8a2433", "#1f6f78"))
    s.add(Node(cloth("M-260 -30L-210 -90H210L260 -30Z", "#fdf9f0", GOLD, 30) + P("M-260 -30L-210 -90H210L260 -30Z", "none", "#c4382f", 4), 800, 846, size=1.2))
    grass = P("M-40 0H40L30 22H-30Z", "#1f6f78", INK, 1.5) + "".join(P(f"M{-34 + i * 4} 0q{(i % 3 - 1) * 4} -22 {(i % 5 - 2) * 3} -40", "none", ("#4f9a3f", "#7fb84a")[i % 2], 3.4) for i in range(18)) + P("M-38 -14Q0 -4 38 -14", "none", "#d8432f", 6)
    glass = P(archp(-34, 0, 68, 120), GOLD, INK, 1.8) + P(archp(-26, -7, 52, 102), lg("#eaf4fb", "#8fb3d6"), INK, 1.2) + P("M-12 -30L10 -84", "none", "#fff", 4)
    bowl_ = P(cr([(-38, -40), (-44, -14), (-22, 4), (22, 4), (44, -14), (38, -40)], True), "#cfe6f2", "#4b5f74", 2) + P(cr([(-16, -20), (0, -28), (14, -20), (24, -28), (22, -10), (14, -18), (0, -12)], True), "#e2552c", INK, 1.2)
    eggs = P("M-40 0Q0 26 40 0Z", GOLD, INK, 1.4) + "".join(f'<ellipse cx="{x}" cy="-6" rx="10" ry="13" fill="{c}" stroke="{INK}" stroke-width="1.3"/>' for x, c in ((-22, "#d8432f"), (0, "#5f9fdc"), (22, "#f0c25a")))
    for i, (thing, x, y) in enumerate(((glass, 800, 776), (grass, 680, 782), (eggs, 910, 790), (bowl_, 730, 814), (scenes.fruit(0, 0), 870, 812))):
        s.add(Node(thing, x, y - 40, o=0, size=1.4).to(.2 + i * .28, .3, o=1).to(.2 + i * .28, .5, OUT, y=y))
    s.add(candle(610, 800, .62), candle(990, 800, .62))
    old = s.add(farmer(330, 830, 5, s=1.14, seated=True), farmer(1270, 830, 1, s=1.12, seated=True, flip=-1, hair="#e9e4dd"))
    pair = s.add(noble(480, 810, 1, s=1.08, seated=True), farmer(1120, 812, 3, s=1.08, seated=True, flip=-1))
    boy = s.add(Person(-60, 838, "#c4382f", None, "cap", None, s=.78, hatc="#1f6f78", front=(56, -130)))
    girl = s.add(Person(1660, 838, "#f0c25a", None, "none", None, True, s=.76, flip=-1, motif="#a8396b", front=(56, -130)))
    bunch = "".join(P(f"M{x} {y}L0 40", "none", "#3f7a4a", 2.4) + flower(x, y, 13, c_, "#f0d078", 6) for x, y, c_ in ((-22, -20, "#c4382f"), (0, -36, "#e58aa0"), (24, -20, "#7a559c"), (4, -8, "#d9762b")))
    for i, (p, x, o) in enumerate(((boy, 236, old[0]), (girl, 1364, old[1]))):
        gift = extra(bunch, 4, -26)
        p.front.hand.add(gift)
        aim(p.front, gift, .01, 0, .01)
        p.walk(.4 + i * .3, 1.8, x=x, pace=.34)
        p.lean(2.6 + i * .3, 10, .4).lean(3.6, 0, .4)
        o.turn(1.4 + i * .3, -1 if i == 0 else 1)
        o.front.hold(2.7 + i * .3, 64, -130, .6)
        o.talk((3, 4.6))
    for i, p in enumerate(pair):
        p.talk((.4 + i, 1.8 + i), (b, b + 1.2))
        p.front.hold(1 + i * .5, 70, -120, .6).hold(3.4, 40, -90, .6)
    s.add(petals(800, 140, 1500, 34))
    s.cam((0, 0, 70, 1.34), (2.4, 0, 60, 1.2), (d, 0, 40, 1.12))

    # three hundred years of music
    s = f.shot(3, 0, 1)
    d = s.D
    s.add(sky("day"), Node(sky("night", depth=.15).art, o=0, size=.6, depth=.15).to(1.2, .8, o=1).to(3.2, .8, o=0))
    s.add(Node(None, 800, 760, r=-60, depth=.3, kids=[Node(sunny(0, 0, 50), 0, -560, size=1), Node(C(0, 0, 42, "#f6e7b0", GOLD, 2), 0, 560, size=1)]).to(0, d, LINEAR, r=500))
    s.add(green, lawn, garden)
    s.add(rug(800, 690, 900, 150, "#1a3277", "#7c1f2c"))
    band = [lute_for(Person(330, 846, "#2f7a56", "#f0c25a", "turban", None, s=1.08, seated=True)), lute_for(Person(1290, 846, "#7a559c", None, "cap", "#8d8478", s=1.08, seated=True, flip=-1))]
    for p in band:
        p.front.shake(0, d, 13, .4)
        p.head.talk((.2, d))
        s.add(p)
    harper = s.add(farmer(480, 842, 3, s=1.04, seated=True, front=(60, -96), back=(52, -74)))
    harper.front.hold(0, 60, -96, .01).shake(0, d, 12, .5)
    s.add(extra(more.harp(0, 0), 540, 800, .8))
    for i, x in enumerate((720, 900)):
        p = s.add(lady(x, 826, (3, 0)[i], s=1.06, flip=1 - 2 * i, front=(50, -190), back=(-50, -190)))
        p.swing("x", 24, 2.2, i * .5).hold.swing("r", 5, 1.1, i * .3)
        p.front.shake(0, d, 14, 1.1)
        p.back.shake(0, d, 14, 1.1)
    old = s.add(noble(1130, 836, 2, s=1.08, flip=-1, beard="#f7f3ea"))
    old.hold.swing("r", 4, 1.1)
    old.front.hold(.2, 40, -140, .3).shake(.5, d, 16, .55)
    old.back.hold(.2, 30, -134, .3)
    s.add(petals(800, 200, 1500, 24))
    s.cam((0, 0, 40, 1.12), (d, 0, 50, 1.22))

    # nobody in the world but himself
    s = f.shot(3, 1, 2)
    d = s.D
    s.add(*court)
    s.add(rug(800, 620, 1000, 220), seat(800, 742, "#8a2433", s=1.24))
    lord = s.add(jamshid(800, 697, s=1.2, seated=True, **SEAT))
    farr(lord, .9)
    for i, p in enumerate(crowd(s, ((250, 806, 1.02), (390, 824, 1.05), (530, 806, 1.02), (1070, 806, 1.02), (1210, 824, 1.05), (1350, 806, 1.02)))):
        p.lean(.3, 14, .5).lean(1.3, 0, .5)
        p.hide(2 + i * .16, .9)
    lord.head.to(.4, .7, r=12).to(1.8, .8, r=-10)
    lord.front.hold(2.2, 24, -140, .8)
    s.add(thought(800, 260, Node(C(0, -4, 126, "#f3d58a", GOLD, 5), size=1.1), portrait(s=1.2), t=2.4, s=.92))
    s.wash("#1b1730", (0, 0), (2, 0), (d, .26))
    s.cam((0, 0, 40, 1.12), (d, 0, 20, 1.3))

    # the maker of the world
    s = f.shot(3, 2)
    a, b, c, e = s.at(1), s.at(3), s.at(4), s.at(5)
    d = s.D
    s.add(*court)
    s.add(rug(800, 620, 1100, 220), seat(1130, 742, "#8a2433", s=1.2))
    lord = s.add(jamshid(1010, 822, flip=-1, s=1.22))
    light = farr(lord, .9)
    light.to(b, 3, o=.4)
    men = [Person(x, y, r_, c_, "turban", q, s=1.08, hatc=h_, front=(30, -110), back=(-26, -106)) for x, y, r_, c_, q, h_ in ((620, 826, "#fbf6ea", "#2f7a56", "#f7f3ea", "#c98f28"), (480, 804, "#7a559c", "#f0c25a", "#8d8478", "#1f6f78"), (340, 828, "#2b4fa0", None, "#241914", "#c4382f"), (210, 806, "#d9762b", "#1f6f78", "#4a3626", "#2b4fa0"))]
    for i, p in enumerate(reversed(men)):
        x = p.at["x"]
        p.at["x"] = x - 760
        s.add(p)
        p.walk(0, 2.3, x=x, pace=.42)
        t = e - .1 + (3 - i) * .22
        p.nod(t, 20, .8, back=False)
        p.lean(t + .2, 9, .8)
        p.front.hold(t, 14, -96, .8)
        p.back.hold(t, 0, -92, .8)
    men[1].head.to(e + 2, .5, r=6).to(e + 3, .6, r=20)
    lord.front.hold(.3, 90, -150, .5).hold(a, 20, -140, .5).hold(a + 1.6, 70, -190, .5).hold(b, 60, -236, .5).hold(e + .6, 90, -140, .7)
    lord.back.hold(b, -60, -230, .5).hold(e, -44, -100, .7)
    lord.talk((.3, 1.6), (a, c - 1 if c - 1 > a + 1 else c), (b, e - .3))
    lord.head.to(b, .5, r=-8)
    world = Node(earth(), size=1.2).to(0, 30, LINEAR, r=40)
    s.add(thought(740, 290, world, Node(crown(0, 0, 2.2), 0, -78, size=1.6), t=b, s=1.02).to(e + .8, 1, o=0))
    s.cam((0, 0, 50, 1.12), (a, 40, 50, 1.2), (e, 0, 40, 1.16), (d, -120, 60, 1.4))

    # the light leaves him
    s = f.shot(4, 0, 1)
    d = s.D
    s.add(*court)
    s.add(rug(800, 620, 1000, 220), seat(800, 742, "#8a2433", s=1.24))
    lord = s.add(jamshid(800, 697, s=1.2, seated=True, **SEAT))
    farr(lord, 1).to(.5, .8, o=0)
    men = [s.add(noble(x, 812, n, s=1.04, flip=fl)) for x, n, fl in ((420, 2, 1), (560, 0, 1), (1060, 3, -1), (1200, 5, -1))]
    for i, p in enumerate(men):
        w = -1 if i < 2 else 1
        p.turn(1.4 + i * .15, w).walk(1.7 + i * .15, 2.4, x=p.at["x"] + 800 * w, pace=.4)
    lord.head.to(.7, .7, r=-12).to(2.6, 1, r=15)
    lord.front.hold(.8, 56, -230, .6).hold(2.6, 20, -140, .9)
    lord.back.hold(2.8, 6, -128, .9)
    s.wash("#10142e", (0, 0), (.6, 0), (d * .7, .55), (d, .62))
    s.add(Node(None, 802, 440, o=0, kids=[Node(None, glow=[190, "#fff0b0ee"]), Bird(0, 20, 1.2).fly(0, d)]).to(.5, .4, o=1).to(1, d - 1.2, IN, x=1150, y=60).swing("y", 12, .8))
    s.cam((0, 0, 40, 1.24), (d, 0, 40, 1.4))

    # war on every side
    s = f.shot(4, 1, 2)
    d = s.D
    s.add(sky("red"), warm, sand)
    s.add(Node(more.castle(1180, 610, 300, 200, more.PR, more.OR), depth=.6, size=.8), fire(1330, 420, 240, 150, 8, 5, 26, depth=.6), Node(None, 1330, 380, depth=.6, dust=dict(n=22, box=[-80, -20, 80, 20], vy=-70, vx=-24, sway=20, life=3, size=[12, 38], colors=["#2a2233aa"])))
    s.wash("#5a1a24", (0, .34))
    for i in range(6):
        w = 1 if i < 3 else -1
        k_ = s.add(knight(400 - (i % 3) * 210 if w > 0 else 1200 + (i % 3) * 210, (760, 836, 800)[i % 3], i, flip=w, s=.62))
        k_.gallop(0, d, x=k_.at["x"] + w * 210)
        lance = extra(more.spear(0, 60, 260, 0))
        k_.front.hand.add(lance)
        aim(k_.front, lance, .01, 62, .01)
    for i in range(8):
        w = 1 if i % 2 else -1
        s.add(arrow(.1 + i * .25, 800 - w * 620, 330 + i * 12, 800 + w * 480, 470 + i * 18, .8, False, 12))
    s.add(dustcloud(800, 836, 1300, "#d9a88088", 40))
    s.cam((0, 0, 30, 1.1), (d, 0, 40, 1.24))

    # the horsemen ride to Zahhak
    s = f.shot(4, 2, 2.55)
    d = s.D
    s.add(sky("dusk"), drift(170, 1, 400, 10), warm, sand)
    s.add(Node(more.tent(1440, 740, 1.3, "#3b2a4a", "#7c1f2c"), depth=.9, size=1), flag(1210, 760, 300, "#3b2a4a"))
    dark = s.add(zahhak(1190, 832, s=1.2, flip=-1))
    with_snakes(dark)
    dark.front.hold(2.2, 88, -130, .7)
    dark.talk((2.4, d - .4))
    for i, x in enumerate((250, 480, 740)):
        k_ = s.add(knight(x - 900, (800, 836, 842)[i], i + 1, s=.68))
        k_.gallop(0, 1.9, x=x, ease=OUT)
        k_.head.to(2.2 + i * .1, .5, r=20)
        k_.rider.to(2.2 + i * .1, .5, r=12)
        k_.front.hold(2 + i * .1, 60, -140, .5)
    s.cam((0, -60, 40, 1.12), (d, 60, 50, 1.22))

    # and he puts on the crown
    s = f.shot(4, 2.55, 3)
    d = s.D
    s.add(*hall(560, a="#7a3f3f", b="#3b2a4a", bg="#d9c3b0", night=True))
    s.add(rug(800, 620, 1000, 220, "#3a1f3f", "#7c1f2c"), seat(800, 742, "#8a2433", s=1.24), candle(560, 680), candle(1040, 680))
    gold = Node(crown(0, 0, 1.6), 800, 692, size=1.8)
    s.add(gold)
    dark = s.add(zahhak(-260, 820, s=1.2))
    with_snakes(dark)
    dark.walk(0, 1.5, x=600, pace=.26)
    dark.walk(1.5, .5, x=700, y=770, pace=.26)
    lord = sit(s, dark, zahhak(800, 697, s=1.2, seated=True), 1.9)
    with_snakes(lord)
    gold.to(1.7, .7, y=440).hide(2.35, .15)
    lord.back.hold(2, -40, -210, .3).hold(2.9, -54, -70, .6)
    lord.front.hold(2, 44, -210, .3).hold(2.9, 60, -150, .6)
    s.add(flash(2.35, .35, "#ffe9a0"))
    s.add(Node(None, 200, 560, dust=dict(n=50, box=[-300, -260, 300, 260], vx=560, vy=-10, sway=20, life=1.2, size=[2, 5], colors=["#ffffff66", "#d9c3b088"])).to(1.3, .8, o=0))
    s.wash("#3f1420", (0, .05), (d, .24))
    s.cam((0, -120, 40, 1.14), (1.8, -20, 40, 1.24), (d, 0, 20, 1.42))

    # Jamshid flees
    s = f.shot(4, 3, 4)
    d = s.D
    s.add(sky("night"), twinkle(), moonlight(420, 180), far_hills(more.NIGHT, 480, .3, 84), Node(more.castle(180, 640, 420, 270, more.PU, more.OR), depth=.6, size=.8), meadow(640, "#4f7a72", "#2f5555"))
    s.add(trees(("cypress", 700, 740, 320), ("cypress", 1530, 760, 400)))
    s.add(Node(crown(0, 0, 1.7), 690, 800, r=24, size=2), Node(None, 690, 790, glow=[90, "#f9d35c66"]))
    lord = s.add(jamshid(800, 834, False, back=(-20, -110)))
    lord.walk(0, d * .42, x=980, pace=.34)
    lord.turn(d * .44, -1).head.to(d * .46, .4, r=6).to(d * .66, .4, r=0)
    lord.turn(d * .7, 1)
    lord.lean(d * .72, 7, .4)
    lord.walk(d * .72, d * .3, x=1240, pace=.28)
    s.wash("#0b1433", (0, .2))
    s.cam((0, 0, 50, 1.24), (d, 230, 50, 1.28))

    # by the Sea of China
    s = f.shot(4, 4, 5)
    b, d = s.at(0, .62), s.D
    s.add(sky("dusk"), drift(170, 1, 300, 10), drift(250, .8, 1050, 8, -1))
    s.add(Node(ridge([(700, 520), (900, 400), (1080, 520)], 1, 120, 90, [ROCK[2], ROCK[4]], 2).art, depth=.4, size=.9))
    roof = lambda w, y: P(f"M{-w} {y}Q{-w * .5} {y - 14} {-w * .36} {y - 44}H{w * .36}Q{w * .5} {y - 14} {w} {y}Q0 {y - 14} {-w} {y}Z", "#c4382f", INK, 1.6)
    s.add(Node("".join(rect(-34 + i * 5, -70 - i * 62, 68 - i * 10, 62, "#fbf0dc", INK, 1.4) + roof(74 - i * 11, -66 - i * 62) for i in range(4)), 880, 480, depth=.4, size=1.1))
    s.add(*sea(560)[:2], Boat(1040, 640, .42, sail="#f0c25a").to(0, d, LINEAR, x=1160))
    shore = P(cr([(L, 700), (200, 690), (560, 720), (900, 700), (1300, 730), (L + WIDE, 700), (L + WIDE + 40, 1100), (L - 40, 1100)], True), lg("#f3dcb8", "#d9b27a"), INK, 1.6)
    s.add(Node(shore, size=.8))
    lord = s.add(jamshid(330, 834, False, True, front=(30, -108), s=1.14))
    staff = extra(P("M0 -70V116", "none", INK, 9) + P("M0 -70V116", "none", "#8a5a3c", 6))
    lord.front.hand.add(staff)
    lord.front.hold(.01, 48, -116, .01)
    aim(lord.front, staff, .02, 0, .01)
    lord.walk(0, 2.6, x=620, pace=.8)
    lord.lean(0, 6, .1)
    dark = s.add(Horse(1960, 846, .82, -1, "#1b1822", "#7c1f2c", "#0f0c14", robe="#7c1f2c", trousers="#3b2a4a", hat="crown", beard="#241914", motif="#d9a93a", front=(98, -150)))
    for X, fl, n in ((-26, -1, 1), (27, 1, 2)):
        dark.rider.kids.insert(1, Snake(X, -132, .72, fl, n))
    men = [s.add(knight(2150 + i * 170, 830 - 26 * i, i, s=.66, flip=-1)) for i in range(2)]
    dark.gallop(b - 1.4, 1.7, x=1010, ease=OUT)
    for i, m in enumerate(men):
        m.gallop(b - 1.4, 1.8, x=1250 + i * 160, ease=OUT)
    lord.head.to(b - .6, .4, r=-6).to(b + 1, .6, r=12)
    dark.front.hold(b + .4, 110, -200, .5)
    end = d - 1.5
    s.wash("#0b0a18", (0, 0), (b - .4, 0), (end, .5), (end + 1, .97))
    s.cam((0, -120, 40, 1.14), (b, 0, 40, 1.14), (d, -20, 50, 1.3))

    # a servant of God
    s = f.shot(4, 5)
    d = s.D
    s.add(*hall(560, a="#2b4fa0", b="#c98f28", night=True))
    s.add(rug(800, 660, 900, 180, "#14504f", "#1a3277"), candle(420, 740, 1.1), candle(1180, 740, 1.1))
    man = s.add(poet(690, 836, s=1.24, seated=True, front=(60, -90)))
    man.front.hand.add(pen())
    man.front.hold(.1, 92, -88, .3).shake(.5, d * .3, 8, .4).hold(d * .34, 84, -150, .6)
    man.head.to(.1, .3, r=9).to(d * .3, .6, r=-4)
    man.talk((.6, d - 2.6))
    s.add(desk(880, 846))
    lad = s.add(Person(1230, 838, "#d9762b", None, "cap", None, s=.96, seated=True, flip=-1, hatc="#2f7a56"))
    lad.nod(d * .6, 10)
    small = Person(6, 112, "#1f6f78", "#8a2433", "crown", "#4a3626", s=.82, seated=True, motif="#f0d078", front=(36, -128), back=(20, -122))
    small.hold.to(d * .5, .9, r=17).to(d * .5 + 1.7, .9, r=0)
    s.add(thought(890, 320, Node(C(0, -10, 128, "#1f3f8c", GOLD, 4) + "".join(flower(x, y, 4, "#f0d078", "#fff", 5) for x, y in ((-80, -60), (-50, -96), (60, -90), (90, -30), (-96, 0), (20, -116))), size=1.1), Node(None, 0, -100, glow=[150, "#fff0b0cc"]).swing("s", .08, 2), small, t=.9, s=1.08))
    s.cam((0, 0, 40, 1.14), (d, 20, 30, 1.24))
    return f
