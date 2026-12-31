"""The four wonders of Kayd of India."""
import random
from cast import *
from sets import *
from stage import Film
from alexander_wonders import alexander, rides, hoard
from gav_talhand import war_elephant
from kaveh import smith
from sudabeh import litter

INDIA = "#d9a87c"
IRON = "#4a4f5c"


def kayd(x, y, **k):
    return Person(x, y, "#c4382f", "#f0c25a", "crown", "#3b2016", **{"skin": INDIA, "motif": "#8a2433", "s": 1.16, "front": (34, -106), **k})


def princess(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "diadem", female=True, **{"motif": "#fbf0dc", "step": 14, "s": 1.12, "front": (28, -108), "back": (-24, -104), **k})


def doctor(x, y, **k):
    return Person(x, y, "#2f7a56", "#fbf0dc", "turban", None, **{"skin": INDIA, "hatc": "#2f7a56", "s": 1.12, "front": (34, -106), **k})


def philosopher(x, y, **k):
    return Person(x, y, "#c98f28", "#22305e", "turban", "#ffffff", **{"skin": "#c98f62", "s": 1.14, "front": (34, -106), **k})


def sage(i, x, y, **k):
    """One of the nine old men; i = 0 … 8."""
    robe, coat = (("#2b4fa0", "#dfe7ee"), ("#1f6f78", "#fbf0dc"), ("#5b6b3a", "#e39f8f"), ("#fbf0dc", "#22305e"), ("#2f7a56", "#f0c25a"), ("#dfe7ee", "#7a559c"), ("#7a559c", "#fbf0dc"), ("#c98f28", "#2b4fa0"), ("#fbf0dc", "#1f6f78"))[i]
    return Person(x, y, robe, coat, "cap", ("#ffffff", "#e6e0d6", "#d5cdc2")[i % 3], **{"hatc": ("#c4382f", "#22305e", "#2f7a56", "#a8396b")[i % 4], "s": 1.04, "front": (34, -108), **k})


def guard(x, y, i=0, **k):
    g = Person(x, y, ("#2f7a56", "#d9762b")[i % 2], None, "turban", "#241914", **{"skin": INDIA, "hatc": "#c98f28", "s": 1.06, "front": (50, -112), **k})
    g.hold.kids.insert(3, extra(more.spear(0, 0, 250, 0), 52, 0))
    return g


def servant(x, y, **k):
    return Person(x, y, "#7a559c", None, "cap", None, **{"hatc": "#f0c25a", "s": 1.06, "front": (54, -112), "back": (46, -108), **k})


def hidden(node):
    """Not seen until it is shown."""
    node.at["o"] = 0
    return node


def goblet():
    return extra(P("M-13 -20H13Q11 2 3 6V16H10V20H-10V16H-3V6Q-11 2 -13 -20Z", GOLD, INK, 1.4))


FLASK = P(cr([(-6, -40), (-6, -18), (-22, 6), (-14, 26), (14, 26), (22, 6), (6, -18), (6, -40)], True), "#dfeaf3", INK, 1.6) + P(cr([(-18, 4), (-14, 24), (14, 24), (18, 4), (0, 8)], True), "#e8a33b", INK, .8) + rect(-9, -46, 18, 8, "#c4382f", INK, 1)


def astrolabe():
    return C(0, 0, 30, GOLD, INK, 1.8) + C(0, 0, 22, "none", "#7d5312", 1.6) + shamseh(0, 0, 9, 8) + P("M-20 8L20 -8", "none", INK, 3) + C(0, -36, 6, "none", INK, 2)


def cup(x, y, s=1, table=True, **k):
    """The golden cup with its living water; y is the floor under its little table."""
    foot = -46 if table else 0
    a = Node(None, x, y, s=s, **k)
    if table:
        a.add(Node(rect(-95, -46, 190, 20, "#8a2433", GOLD, 2.4) + "".join(rect(q, -26, 14, 26, "#7a3b22", INK, 1.4) for q in (-85, 71)), size=1.3))
    art = P(cr([(-52, -104), (-46, -62), (-14, -40), (-8, -18), (-30, 0), (30, 0), (8, -18), (14, -40), (46, -62), (52, -104)]), GOLD, INK, 2) + P("M-52 -104A52 13 0 1 0 52 -104A52 13 0 1 0 -52 -104Z", "#8fb3d6", INK, 1.8) + vine(-40, -76, 40, -76, 11, "#8a2433", 26, "#8a2433")
    a.add(Node(art, 0, foot, size=1.6))
    for i, q in enumerate((-2, -1, 1, 2)):
        way = cr([(0, 0), (q * 13, -36 - (3 - abs(q)) * 7), (q * 26, -2)])
        a.add(Node(P(way, "none", "#5d8bc4", 5) + P(way, "none", "#eef5fb", 2.6), 0, foot - 104, size=1.6).swing("sy", .13, .9, i * .27))
    return a.add(Node(None, 0, foot - 120, dust=dict(n=14, box=[-34, -20, 34, 4], vy=-24, sway=10, life=1, size=[1.4, 3.4], colors=["#ffffff", "#bfe0f0"])))


def needles(seed, n=26):
    """Some of the thousand needles, standing in the butter."""
    r, o = random.Random(seed), ""
    for _ in range(n):
        x = r.uniform(-50, 50)
        y, a = -56 - 22 * (1 - (x / 56)**2) * r.uniform(.3, 1), x * .5 + r.uniform(-9, 9)
        o += G(P("M0 0V-32", "none", INK, 2.6) + P("M0 0V-32", "none", "#e6eef5", 1.5) + C(0, -32, 2, "#ffffff", INK, .6), f"translate({x:.1f} {y:.1f}) rotate({a:.1f})")
    return o


def bowl(x=0, y=0, s=1, full=False, **k):
    """A bowl of butter; .pins are the needles, in five parts."""
    art = P(cr([(-60, -50), (-40, -76), (0, -86), (40, -76), (60, -50)], True), "#f9e08a", INK, 1.6) + P(cr([(-34, -68), (-8, -76), (14, -68), (32, -72)]), "none", "#fff6cf", 5)
    art += P(cr([(-66, -56), (-56, -22), (-24, -4), (24, -4), (56, -22), (66, -56)]) + "Z", "#1f6f78", INK, 2) + rect(-70, -62, 140, 10, GOLD, INK, 1.6) + vine(-46, -34, 46, -34, 9, GOLD, 34) + rect(-24, -6, 48, 8, GOLD, INK, 1.4)
    a = Node(art, x, y, s=s, size=max(1.2, 1.2 * s), **k)
    a.pins = [Node(needles(i), o=int(full), size=max(1.2, 1.2 * s)) for i in range(5)]
    return a.add(*a.pins)


def ball(r=34):
    return C(0, 0, r, lg("#8d95a6", IRON, "#23262f"), INK, 2) + P(f"M{-r * .55:.0f} {-r * .3:.0f}Q{-r * .3:.0f} {-r * .75:.0f} {r * .15:.0f} {-r * .72:.0f}", "none", "#c9d2de", 3)


def mirror(r, face_, x=0, y=0, s=1, handle=True, rust=0, **k):
    """A round mirror that shows a face; .rust is what makes it dark."""
    big = max(1.2, 1.2 * s)
    art = (P(rib([(0, r), (0, r + 40), (0, r + 74)], [9, 11, 14]), GOLD, INK, 1.8) if handle else "") + C(0, 0, r * 1.13, GOLD, INK, 2) + C(0, 0, r, lg("#f4fbff", "#a9cfe8"), INK, 1.4)
    art += clip(more.C2(0, 0, r), G(face_, f"translate(0 {r * .1:.1f}) scale({r / 62:.3f})")) + P(f"M{-r * .72:.0f} {-r * .1:.0f}Q{-r * .62:.0f} {-r * .56:.0f} {-r * .22:.0f} {-r * .74:.0f}", "none", "#ffffff", r * .08)
    q, spots = random.Random(4), C(0, 0, r, "#453229")
    for _ in range(46):
        d, a = r * .9 * math.sqrt(q.random()), q.uniform(0, 6.28)
        spots += C(math.cos(a) * d, math.sin(a) * d, r * q.uniform(.03, .1), q.choice(["#7a4526", "#93552c", "#2a1f1c"]))
    m = Node(art, x, y, s=s, size=big, **k)
    m.rust = Node(spots, o=rust, size=big)
    return m.add(m.rust)


def bust_(robe, coat, hat, beard, skin, hatc="#c4382f"):
    """Head and shoulders for a mirror, about 120 high around 0, 0."""
    o = cloth(cr([(-52, 80), (-46, 42), (-18, 28), (18, 28), (46, 42), (52, 80)], True), coat, GOLD, 15) + P("M-12 28L0 60L12 28Z", robe, INK, 1.2) + P(rib([(0, 34), (0, 16)], [9, 8], 4), skin, INK, 1)
    return o + G(looks(-190, hat, beard, False, skin, hatc), "translate(-1 210)")


KING = lambda: bust_("#dfe7ee", "#c4382f", "crown", None, "#f6d9bd")
WISE = lambda: bust_("#c98f28", "#22305e", "turban", "#ffffff", "#c98f62")


def camp():
    """Alexander's great tent from inside."""
    stripes = "".join(P(f"M{x} {T}L{x + (x - 800) * .22:.0f} 640", "none", ("#c4382f", "#2b4fa0")[i % 2], 26) for i, x in enumerate(range(-200, 1900, 130)))
    return [Node(rect(L, T, WIDE, HIGH, "#e6cfa4") + stripes + rect(L, 560, WIDE, 40, "#8a2433", GOLD, 3) + vine(L + 6, 580, L + WIDE - 6, 580, 13, GOLD, 74, "#e6c36a") + rect(L, 600, WIDE, 500, "#d9b27a", INK, 2) + cloth("M" + f"{L} {T}V190" + "".join("q52 70 104 0" for _ in range(20)) + f"V{T}Z", "#1f3f4a", GOLD, 24), size=.6)]


def study():
    """The philosopher's room, 1500 wide from x = 0: books, a window and his instruments."""
    o = rect(0, T, 1700, 730, "#efe0c4", INK, 2) + rect(0, 540, 1700, 60, "#14504f", INK, 1.6) + vine(6, 570, 1690, 570, 17, GOLD, 80, "#e6c36a") + rect(0, 600, 1700, 440, "#c99a6a", INK, 2)
    o += "".join(P(f"M0 {y}H1700", "none", "#a8743f", 1.6) for y in range(650, 1040, 50))
    r = random.Random(9)
    for x0 in (70, 1010):
        for y in (300, 400, 500):
            x = x0 + 8
            while x < x0 + 270:
                w, h = r.randint(15, 28), r.randint(50, 76)
                o += rect(x, y - h, w, h, r.choice(["#8a2433", "#1f6f78", "#c98f28", "#2b4fa0", "#7a559c", "#2f7a56"]), INK, 1.2) + P(f"M{x + 3} {y - h + 12}h{w - 6}M{x + 3} {y - 12}h{w - 6}", "none", GOLD, 2)
                x += w + 2
            o += rect(x0 - 8, y, 310, 12, "#7a4a2a", INK, 1.6)
    for x in (560, 1480):
        d = archp(x - 80, 500, 160, 260)
        o += P(d, GOLD, INK, 2) + clip(archp(x - 68, 492, 136, 238), rect(x - 90, 200, 190, 320, lg("#6d9bd6", "#f6e6b4")) + cypress(x - 26, 500, 170) + blossom(x + 36, 500, 150, seed=5)) + P(archp(x - 68, 492, 136, 238), "none", INK, 1.6)
    return o + G(astrolabe(), "translate(800 330) scale(1.7)") + P("M800 268V120", "none", "#7d5312", 3)


def desk(x, y, w=200):
    return Node(rect(-w / 2, -70, w, 18, "#8a5a3c", GOLD, 2) + "".join(P(f"M{q} -52l{d} 52h16V-52Z", "#7a4a2a", INK, 1.5) for q, d in ((-w / 2 + 12, 0), (w / 2 - 30, 0))), x, y, size=1.3)


def city(x, y, w=460, h=300):
    return more.castle(x, y, w, h, "#d9762b", "#1f6f78", win=((x + 60, y - 100, 74, 110, ""), (x + w - 134, y - 100, 74, 110, "")))


def film():
    f = Film("kayd", "#2f5a3a")
    india = hall(560, a="#d9762b", b="#1f6f78", bg="#fbf0dc", windows=None)
    pavilion, room_ = camp(), study()
    hills, plain = far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 18), meadow(640)
    drapes = lambda: (curtain(40), curtain(1560, -1))
    carpet_ = lambda: rug(800, 640, 1000, 210, "#5a2a52", "#14504f")

    # the king of the world writes to India
    s = f.shot(0, 0, 1)
    s.add(sky("dawn"), sun(1180, 200, 1.1), drift(160, 1, 200, 12), hills, Node(city(1080, 640), depth=.7, size=.9), plain)
    for i in range(5):
        k = s.add(knight(-330 - i * 125, 740 + (i % 2) * 16, i, s=.5))
        k.front.hand.add(spear(220))
        k.step(0, 2.4, x=430 - i * 125)
    lord = s.add(rides(120, 838))
    lord.step(0, 2.2, x=600)
    letter = Node(more.scroll(0, 0), 0, 4, s=.62, size=1.2)
    lord.front.hand.add(letter.hide(3.9, .1))
    lord.front.hold(2.3, 128, -190, .6).hold(4.3, 120, -230, .5)
    lord.head.talk((2.2, 3.8), (4.4, s.D - .3))
    post = s.add(noble(1000, 850, 1, s=1.04, flip=-1))
    post.walk(2.2, 1, x=815, pace=.32)
    post.front.hold(3.2, 60, -205, .5).hold(4, 40, -120, .5)
    post.front.hand.add(Node(letter.art, 0, 4, s=.62, o=0, size=1.2).show(3.9, .1))
    post.turn(4.3, 1)
    post.walk(4.6, s.D - 4.6, x=1180, y=720, s=.62, pace=.3)
    s.cam((0, -130, 50, 1.16), (2.4, 0, 50, 1.2), (s.D, 120, 40, 1.24))

    # four things that no one else has
    s = f.shot(0, 1, 4)
    a, b = s.at(1), s.at(2)
    s.add(*india, *drapes(), carpet_(), seat(1000, 740, "#14504f", s=1.2))
    king_ = s.add(kayd(1000, 695, seated=True, flip=-1, front=(66, -96), back=(-54, -70)))
    page = Node(more.scroll(0, 0), 4, 6, s=.6, size=1.2)
    king_.front.hand.add(page.to(a - .3, .4, o=0))
    king_.head.to(.1, .4, r=8).to(1.2, .4, r=0)
    men = [s.add(guard(x, 812 + i * 18, i, flip=-1)) for i, x in enumerate((1270, 1390))]
    for i, m in enumerate(men):
        m.lean(.2 + i * .1, 11, .3).lean(1.7 + i * .1, 0, .6)
    king_.back.hold(1, -84, -150, .5).hold(2.4, -54, -70, .6)
    king_.front.hold(a, 90, -140, .6).hold(b, 96, -112, .6).hold(s.D - 1.2, 56, -76, .6)
    king_.talk((a, b - .3), (b, s.D - .7))
    post = s.add(noble(600, 832, 1, s=1.08))
    post.head.to(a + .6, .5, r=-7).to(b, .4, r=0)
    post.lean(b + 1, 17, .6).lean(b + 2.2, 0, .5)
    four = [portrait("diadem", None, True, s=.95, x=-175), cup(-58, 62, .85, table=False), Node(FLASK, 68, 24, s=1.3, size=1.8), Node(astrolabe(), 165, 24, s=1.25, size=1.8)]
    four[0].at["y"] = -22
    for i, one in enumerate(four):
        one.at["o"] = 0
        one.to(a + .6 + i * (b - a - 1.2) / 4, .5, o=1)
    s.add(thought(680, 272, *four, t=a, s=.95))
    s.cam((0, 160, 50, 1.26), (a, 30, 40, 1.18), (s.D, 0, 40, 1.18))

    # nine wise old men set out
    s = f.shot(0, 4)
    s.add(sky("gold"), drift(170, 1, 400, 12), hills, Node(city(1500, 640, 380, 240), depth=.7, size=.8), plain)
    s.add(Node(more.tent(110, 740, 1.1, "#c4382f", "#2b4fa0"), size=1))
    lord = s.add(alexander(260, 800))
    lord.front.hold(.2, 100, -180, .5)
    lord.talk((.2, 2))
    old = []
    for i in range(9):
        p = Node(P("M0 20V-150", "none", INK, 8) + P("M0 20V-150", "none", "#a8743f", 5), 0, 0, r=0, size=1.1)
        w = sage(i, 430 + (i // 2) * 165 + (i % 2) * 80, 768 + (i % 2) * 62, s=1)
        if i % 3 == 0:
            w.hold.add(Node(p.art, 48, -20, size=1.1))
            w.front.hold(0, 46, -120, .01)
        elif i % 3 == 1:
            w.front.hand.add(Node(more.scroll(0, 0), 0, 4, s=.45, size=1.1))
        old.append(w)
    for i, w in sorted(enumerate(old), key=lambda q: q[1].at["y"]):
        s.add(w)
        w.walk(0, s.D, x=w.at["x"] + 270, pace=.44 + i % 3 * .04)
    s.cam((0, -110, 60, 1.16), (s.D, 90, 60, 1.2))

    # the daughter of Kayd
    s = f.shot(1, 0, 2)
    a = s.at(1)
    s.add(*india, *drapes())
    s.wash("#0d1a47", (0, 0), (a + 1.6, 0), (a + 3.4, .55))
    s.add(carpet_(), seat(1010, 742, "#8a2433", s=1.28))
    s.add(Node(None, 1010, 560, glow=[330, "#fff0b066"], o=0).to(1.2, .9, o=1))
    girl = s.add(princess(1010, 693, s=1.24, seated=True, flip=-1, front=(52, -72), back=(-50, -66)))
    veil = cloth("M0 0H200V500Q170 486 134 500T66 500T0 500Z", "#e39f8f", GOLD, 22)
    for fl in (1, -1):
        s.add(Node(veil, 1010 - 200 * fl, 268, sx=fl, size=1).to(.8, 1.2, sx=.16 * fl))
    s.add(Node(rect(-225, -10, 450, 15, GOLD, INK, 1.8) + C(-228, -2, 12, GOLD, INK, 1.6) + C(228, -2, 12, GOLD, INK, 1.6), 1010, 266, size=1.1))
    s.add(candle(1270, 760, 1.1, o=0).to(a + 1.8, .6, o=1), candle(740, 740, 1.1, o=0).to(a + 1.8, .6, o=1))
    girl.head.to(2.4, .6, r=5).to(a + 2, .7, r=-3)
    girl.front.hold(2.6, 66, -108, .7).hold(a + 1, 52, -72, .7)
    for i in range(9):
        r, c = divmod(i, 3)
        w = s.add(sage(i, 290 + c * 130 + (r % 2) * 34, 736 + r * 46, s=.96))
        t = 1.5 + (i * 5 % 9) * .13
        w.lean(t, -7, .3).lean(t + 1.6, 0, .8)
        w.front.hold(t, *((56, -196), (20, -138), (70, -150))[i % 3], .4)
        w.back.hold(t, *((-60, -140), (-34, -100), (52, -140))[i % 3], .4)
        w.head.to(a + .5 + i * .1, .6, r=(-6, 5, -3)[i % 3]).swing("r", 2, 3, i * .2, a + 1.4, s.D)
    s.cam((0, 60, 40, 1.16), (a, 0, 50, 1.18), (s.D, 20, 50, 1.24))

    # the paper grows black
    s = f.shot(1, 2, 3)
    s.add(Node(rect(L, T, WIDE, 760, lg("#1d2a55", "#3d4f86")) + tiles(L, 420, WIDE, 160, "#2b4fa0", "#7a559c", "#8f9cc4", 32) + rect(L, 580, WIDE, 500, "#6f5a6a", INK, 2), size=.5), rug(800, 640, 1300, 220, "#5a2a52", "#14504f"))
    face_ = portrait("diadem", None, True, s=1.15)
    face_.at["y"] = -28
    s.add(thought(800, 262, face_, t=.3, s=1))
    strokes = [P(cr([(-52 + q * 8, 0 if q % 2 else -6 - (q * n) % 5) for q in range(14)]), "none", "#241914", 2.6) for n in (3, 4, 7)]
    for n, x in enumerate((400, 800, 1200)):
        w = s.add(sage((1, 7, 6)[n], x - 70, 812, s=1.34, seated=True, front=(76, -92), back=(50, -50)))
        s.add(desk(x + 66, 836, 190), candle(x + 190, 836, .85))
        sheet = s.add(Node(P("M-70 0L-58 -104H70L80 0Z", "#fffaf0", INK, 1.8), x + 62, 768, size=1.4))
        for k in range(8):
            sheet.add(Node(strokes[k % 3], 6, -92 + k * 12, o=0, size=1.4).to(.3 + n * .15 + k * .36, .3, o=1))
        blot = P(cr([(-62, -4), (-54, -60), (-48, -98), (10, -101), (62, -98), (70, -50), (72, -5), (10, -7)], True), "#1b1720")
        sheet.add(Node(blot, o=0, size=1.4).to(2.9 + n * .2, 1.4, o=.9))
        pen = P("M0 8L-5 -46L4 -52L5 6Z", "#f7f3ea", INK, 1.2)
        w.front.hand.add(extra(pen, r=150))
        w.front.shake(.2, 4.4, 12, .42)
        w.head.to(.2, .3, r=9).to(4.3 + n * .2, .5, r=-9)
        w.head.swing("r", 6, .8, 0, 5 + n * .15, s.D)
    s.cam((0, -130, 40, 1.24), (s.D, 90, 40, 1.24))

    # the cup, the doctor and the philosopher
    s = f.shot(1, 3, 5)
    a = s.at(1)
    m = (a + s.D) / 2
    s.add(*india, *drapes(), carpet_())
    for i, x in ((2, 300), (4, 420), (0, 690)):
        w = s.add(sage(i, x, 800, flip=1 if x < 600 else -1))
        w.front.hand.add(goblet())
        t = .5 + (i * .55) % 1.6
        w.front.hold(0, 60, -112, .01).hold(t, 26, -190, .5).hold(t + 1.2, 60, -112, .5)
        w.turn(a + .2, 1)
    s.add(Node(None, 560, 720, glow=[210, "#fff0b066"]), cup(560, 836, 1.25))
    king_ = s.add(kayd(860, 836, s=1.2, flip=-1))
    king_.front.hold(.1, 96, -150, .5).hold(a - .4, 34, -106, .5)
    king_.talk((.2, a - .5), (a, s.D - .6))
    king_.turn(a - .3, 1)
    king_.front.hold(a + .2, 92, -140, .5).hold(m, 100, -168, .5)
    healer = s.add(doctor(1640, 836, flip=-1, front=(62, -128)))
    healer.front.hand.add(Node(FLASK, 0, -10, size=1.4, r=60))
    healer.walk(a - .9, 1.9, x=1090, pace=.4)
    healer.lean(a + 1.2, 14, .4).lean(a + 1.9, 0, .4)
    wise = s.add(philosopher(1840, 812, flip=-1, front=(62, -128)))
    wise.front.hand.add(Node(astrolabe(), 0, 18, r=50, size=1.4))
    wise.walk(m - 1.3, 1.9, x=1290, pace=.42)
    wise.lean(m + .8, 13, .4).lean(m + 1.4, 0, .4)
    s.cam((0, -190, 60, 1.26), (a - .7, -160, 60, 1.26), (a + 1, 120, 60, 1.24), (s.D, 210, 60, 1.26))

    # camels and elephants
    s = f.shot(1, 5, 5.55)
    s.add(sky("dusk"), sun(420, 210), hills, meadow(650, *SAND, step=92))
    riders = Node(None, kids=[doctor(-46, -200, s=.8, seated=True), philosopher(40, -200, s=.8, seated=True)])
    train = [(litter(1160, 800, 1.02), 1160), (war_elephant(760, 806, cl="#1f6f78", s=.86, king=riders), 760), (camel(410, 800, .9, cl="#2b4fa0"), 410), (war_elephant(40, 806, cl="#c4382f", s=.86, king=cup(-10, -238, .8, table=False)), 40), (camel(-300, 800, .9), -300)]
    for i, (z, x) in enumerate(train):
        s.add(z)
        z.walk(0, s.D, x=x + 330, pace=.95 + i * .04)
    s.add(dustcloud(800, 830, 1500))
    s.cam((0, 40, 30, 1.1), (s.D, 60, 40, 1.16))

    # the wedding
    s = f.shot(1, 5.55)
    s.add(*pavilion, rug(800, 660, 1000, 190, "#1f3f4a", "#8a2433"), Node(None, 800, 560, glow=[380, "#fff0b088"]))
    for i, x in enumerate((330, 470, 1130, 1270)):
        g = s.add((soldier(x, 806, i, s=1.02) if i < 2 else lady(x, 806, i, s=1.02, flip=-1)))
        g.front.hold(.4 + i * .15, 50, -230, .5).shake(1, s.D, 14, .5)
    lord = s.add(alexander(710, 832, s=1.2))
    girl = s.add(princess(900, 832, s=1.16, flip=-1))
    lord.front.hold(.2, 80, -120, .7)
    girl.front.hold(.2, 80, -122, .7)
    girl.head.to(.8, .5, r=7)
    s.add(Node(None, 800, 260, dust=dict(n=60, box=[-330, -170, 330, 0], vx=0, vy=190, sway=20, life=2.4, size=[4, 8], colors=[GOLD, "#f9d35c", "#ffe9a0"])), petals(800, 260, 1300, 24))
    s.cam((0, 0, 40, 1.2), (s.D, 0, 40, 1.36))

    # a bowl full of butter
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(*pavilion, Node(room_, 820, 0, size=.8), Node(rect(-22, T, 44, HIGH, "#8a2433", INK, 2) + vine(0, T + 20, 0, 1000, 11, GOLD, 60), 820, size=.8))
    s.add(seat(330, 746, "#2b4fa0", s=1.14))
    lord = s.add(alexander(330, 703, s=1.14, seated=True, front=(56, -80), back=(-54, -70)))
    lord.head.to(.3, .4, r=6).to(1.2, .4, r=0)
    lord.front.hold(.2, 22, -128, .5).hold(1.5, 100, -130, .5)
    lord.talk((1.5, a + .8))
    wise = s.add(philosopher(1240, 806, seated=True, flip=-1, front=(50, -76), back=(40, -70)))
    s.add(extra(more.book(0, 0), 1165, 812, 1))
    man = s.add(servant(530, 836))
    man.hold.add(bowl(66, -98, .92))
    man.lean(1.4, 9, .3).lean(1.9, 0, .3)
    man.walk(a - .4, 2.4, x=970, pace=.38)
    man.lean(a + 2.1, 10, .4)
    wise.head.to(a + 1.6, .4, r=-6)
    wise.front.hold(a + 2, 84, -112, .5)
    s.cam((0, -190, 60, 1.24), (a - .3, -120, 60, 1.2), (s.D, 170, 60, 1.24))

    # a thousand needles
    s = f.shot(2, 2, 3)
    s.add(Node(room_, -100, 0, size=.8), rug(800, 690, 900, 170, "#1a3277", "#c98f28"))
    wise = s.add(philosopher(650, 820, s=1.5, seated=True, front=(96, -120), back=(60, -60)))
    s.add(desk(880, 836, 260))
    dish = s.add(bowl(880, 768, 1.35))
    wise.head.at["r"] = 7
    beats = [.15 + i * (s.D - .9) / 5 for i in range(5)]
    for i, t in enumerate(beats):
        wise.front.hold(t, 104, -140, .28).hold(t + .3, 100 + (i % 3) * 9, -112, .2, IN)
        dish.pins[i].to(t + .46, .1, o=1)
    wise.front.hand.add(extra(P("M0 0V40", "none", INK, 3) + P("M0 0V40", "none", "#e6eef5", 1.8), r=-30, y=4))
    s.add(Node(None, 880, 630, dust=dict(n=16, box=[-80, -40, 80, 20], life=.9, size=[2, 5], colors=["#ffffff", "#dff2ff"]), o=0).to(beats[2], .5, o=1))
    s.cam((0, 0, 110, 1.42), (s.D, 20, 130, 1.62))

    # a ball of iron
    s = f.shot(2, 3, 4)
    s.add(sky("night"), hills, meadow(640, "#8f9a78", "#5f7560", flowers=False), Node(None, 960, 620, glow=[430, "#f9a03c66"]).swing("s", .05, .7))
    bricks = rect(-120, -250, 240, 250, "#a8563a", INK, 2.4) + "".join(rect(-120 + c * 48 - (24 if r % 2 else 0) * (c > 0), -250 + r * 25, 48, 25, "none", "#6f3423", 1.4) for r in range(10) for c in range(5)) + rect(-134, -262, 268, 20, "#7a3b22", INK, 2) + P(archp(-62, -20, 124, 140), "#2a1210", INK, 2.4)
    s.add(Node(bricks, 980, 790, size=1.1), fire(980, 770, 100, 110, 8, 3, 30), sparks(980, 690, 100, 420, 34))
    melt = s.add(Node(None, 980, 560, kids=[Node(needles(1, 60), 0, 2, s=1.2, size=1.6), Node(P("M-66 -26H66L48 24H-48Z", "#5d6880", INK, 2.2) + rect(-72, -34, 144, 12, "#8793a3", INK, 1.6), size=1.3)]))
    melt.kids[0].to(.9, .5, IN, y=70, sy=.6).hide(1.3, .15)
    s.add(Node(None, 980, 525, glow=[120, "#ffb84cbb"], o=0).to(.4, .6, o=1))
    s.add(Node(P("M-44 -52H52Q40 -36 18 -32V-14H34V0H-34V-14H-18V-32H-44Z", "#5d6880", INK, 2), 740, 840, s=1.2, size=1.4))
    maker = s.add(smith(590, 836, s=1.14))
    maker.front.hand.add(Node(P("M0 20V-84", "none", INK, 9) + P("M0 20V-84", "none", "#a8743f", 6) + rect(-26, -108, 52, 30, "#6f7f97", INK, 1.8), r=100, size=1.2))
    lump_ = s.add(Node(ball(30), 960, 520, o=0, size=1.5))
    hot = Node(C(0, 0, 31, lg("#fff0a0", "#f9a03c", "#e2552c")), kids=[Node(None, glow=[90, "#f9a03c99"])], size=1.5)
    lump_.add(hot)
    lump_.to(1.3, .1, o=1).to(1.35, .3, OUT, x=850, y=470).to(1.65, .3, IN, x=742, y=748)
    for t in (2, 2.6, 3.2):
        maker.front.hold(t - .4, 46, -236, .38).hold(t, 90, -146, .13, IN)
        lump_.to(t + .13, .05, sy=.86).to(t + .19, .12, sy=1)
        s.add(Node(None, 742, 730, o=0, dust=dict(n=16, box=[-14, -8, 14, 4], vy=-120, sway=70, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t + .12, .04, o=1).to(t + .3, .25, o=0))
    hot.to(2.3, 1.4, o=0)
    lord = s.add(alexander(1240, 836, flip=-1))
    lord.front.hold(.1, 90, -160, .4).hold(2.4, 40, -112, .5)
    lord.talk((.1, 1.3))
    s.cam((0, 120, 60, 1.24), (s.D, 0, 80, 1.36))

    # a shining mirror
    s = f.shot(2, 4, 5)
    s.add(Node(room_, 120, 0, size=.8), rug(800, 690, 900, 170, "#1a3277", "#c98f28"))
    wise = s.add(philosopher(960, 820, s=1.5, seated=True, flip=-1, front=(98, -92), back=(76, -70)))
    s.add(desk(730, 836, 260))
    iron = s.add(Node(ball(46), 740, 722, size=1.4))
    wise.head.at["r"] = 7
    rag = P(cr([(-24, -8), (0, -18), (24, -8), (20, 12), (-4, 18), (-24, 10)], True), "#e39f8f", INK, 1.6)
    wise.front.hand.add(extra(rag, y=6))
    for i in range(5):
        wise.front.hold(.1 + i * .3, 112 - (i % 2) * 22, -96 + (i % 2) * 14, .28)
    iron.to(.8, .9, sx=1.4, sy=1.4).to(1.6, .3, o=0)
    glass = s.add(mirror(62, WISE(), 740, 700, 1, rust=1, o=0))
    glass.to(1.55, .3, o=1).to(2, .8, y=600, s=1.2)
    glass.rust.to(1.7, .8, o=0)
    wise.front.hold(2, 118, -118, .7)
    wise.head.to(2.2, .5, r=-3)
    s.add(Node(None, 740, 600, glow=[260, "#fffbe099"], o=0).to(2.4, .4, o=1), Node(None, 740, 600, dust=dict(n=18, box=[-100, -90, 100, 90], life=1, size=[2, 6], colors=["#ffffff", "#fff0b0"]), o=0).to(2.4, .3, o=1))
    s.cam((0, 0, 130, 1.6), (s.D, -10, 90, 1.5))

    # rust, and light again
    s = f.shot(2, 5)
    s.add(sky("storm"), hidden(sky("day")).to(2.7, .8, o=1), hidden(sun(1180, 190)).to(2.8, .8, o=1), hills, plain, trees(("cypress", 330, 700, 330), ("blossom", 1330, 700, 330)))
    s.add(Node(P(cr([(-300, 0), (-160, -44), (120, -48), (300, -6), (180, 44), (-170, 46)], True), "#8fb0cf", "#4b5f74", 2.4) + "".join(P(f"M{x} {y}q24 -9 50 0", "none", "#eef5fb", 2) for x, y in ((-190, 6), (-60, -20), (60, 14), (150, -14))), 800, 740, size=1))
    s.wash("#1b2540", (0, .34), (2.7, .34), (3.4, 0))
    s.add(Node(lump(-46, -30, 60, 44, ROCK[2]) + lump(40, -30, 60, 44, ROCK[0]) + lump(0, -44, 74, 48, ROCK[2]), 800, 836, size=1.2))
    glass = s.add(mirror(66, KING(), 800, 640, 1.15))
    glass.rust.to(.6, 2, o=1).to(3.7, 1.2, o=0)
    drops = "".join(P(f"M{x:.0f} {y:.0f}l-9 46", "none", "#e6f1f8", 2.4, .75) for x, y in ((R.uniform(L, L + WIDE), R.uniform(-1500, 860)) for _ in range(330)))
    s.add(Node(drops, 100, size=.6).to(0, 3, LINEAR, x=-140, y=1250).to(2.4, .6, o=0))
    lord = s.add(alexander(560, 836))
    lord.front.hold(0, 96, -140, .01).hold(.3, 34, -106, .5)
    lord.walk(.6, .6, x=510, pace=.3)
    lord.front.hold(4.7, 40, -196, .5)
    wise = s.add(philosopher(1500, 836, flip=-1))
    wise.front.hand.add(extra(rag, y=6))
    wise.walk(2, 1.5, x=1000, pace=.34)
    for i in range(5):
        wise.front.hold(3.5 + i * .27, 104 + (i % 2) * 14, -168 + (i % 2) * 26, .25)
    wise.front.hold(4.95, 40, -108, .5)
    s.add(Node(None, 800, 640, glow=[300, "#fffbe0aa"], o=0).to(4.6, .5, o=1))
    s.cam((0, -40, 60, 1.24), (s.D, 0, 60, 1.38))

    # what did it mean?
    s = f.shot(3, 0, 4)
    a, b = s.at(2), s.at(3)
    s.add(sky("day"), drift(150, 1, 100, 12), far_hills([ROCK[4], ROCK[2]], 470, .35, 8), plain, trees(("blossom", 250, 700, 360), ("cypress", 1230, 700, 380), ("blossom", 1400, 710, 330)), carpet_(), seat(470, 744, "#2b4fa0", s=1.16))
    lord = s.add(alexander(470, 700, s=1.16, seated=True, front=(56, -80), back=(-54, -70)))
    lord.hold.kids.insert(3, mirror(40, KING(), 100, -146, .85))
    lord.front.hold(0, 100, -82, .01)
    lord.talk((.6, a - .3))
    lord.head.to(.3, .5, r=5).to(1.6, .4, r=0)
    wise = s.add(philosopher(1080, 836, s=1.2, flip=-1))
    wise.talk((a, b - .4), (b, s.D - .4))
    wise.front.hold(a - .2, 88, -140, .6).hold(b - .3, 60, -186, .5).hold(b + .6, 98, -150, .5)
    dish = bowl(0, 100, 1.4)
    for i, q in enumerate(dish.pins):
        q.to(b + .4 + i * .35, .2, o=1)
    s.add(thought(790, 270, dish, t=a, s=.95))
    for i in range(9):  # wise words, as fine as needles
        t = b + 1.2 + i * .28
        s.add(Node(P("M-34 0H34", "none", INK, 7) + P("M-34 0H34", "none", "#fff0a0", 4), 1010, 590, r=-4, o=0, size=1.3).to(t, .08, o=1).to(t, .8, LINEAR, x=520, y=620 + (i % 3) * 14).to(t + .75, .15, o=0))
    s.add(Node(None, 490, 620, glow=[130, "#fff0a0aa"], o=0).to(b + 2, 1.4, o=1))
    lord.head.to(b + 1.8, .6, r=8)
    s.cam((0, -110, 60, 1.24), (a, 0, 40, 1.18), (s.D, -40, 40, 1.24))

    # a heart as dark as iron
    s = f.shot(3, 4, 6)
    a = s.at(1)
    s.add(sky("red"), hidden(sky("dawn")).to(a + 1.4, 2, o=1), far_hills(more.NIGHT, 470, .3, 28))
    war = Node(None, depth=.7)
    for i in range(6):
        k = Horse(-160 + i * 240, 700 + (i % 2) * 20, .5, 1, "#1b1720", "#3a2438", robe="#2a2233", trousers="#1b1730", hat="helmet", skin="#4a3a44", front=(98, -160))
        k.front.hand.add(spear(220))
        k.gallop(0, a + 3, x=260 + i * 240)
        war.add(k)
    s.add(war.to(a + 1.2, 1.4, o=0), meadow(690, "#8a7a78", "#5d5560", flowers=False), Node(plain.art, 0, 50, o=0, size=.75).to(a + 1.4, 2, o=1))
    s.add(Node(None, 800, 400, glow=[430, "#fffbe0cc"], o=0).to(a + 2, 1.6, o=1))
    heart = s.add(mirror(66, KING(), 800, 400, 2.5, handle=False))
    dark = Node(C(0, 0, 66, lg("#7c8496", IRON, "#1f222b")) + P("M-46 -18Q-34 -48 0 -50", "none", "#9aa3b3", 4), size=3)
    heart.add(dark.to(a + .7, 3, o=0))
    heart.swing("y", 6, 3)
    lord = s.add(alexander(440, 836, s=1.24))
    lord.front.hold(.2, 20, -136, .7).hold(a + 3, 60, -190, .8)
    lord.head.to(.2, .7, r=12).to(a + 2.4, .8, r=-7)
    wise = s.add(philosopher(1105, 836, s=1.2, flip=-1))
    wise.talk((.2, a - .4), (a, a + 1.4))
    wise.front.hold(.4, 96, -160, .6)
    wise.front.hand.add(extra(rag, y=6, o=0).to(a, .3, o=1))
    for i in range(int((s.D - a - 1.4) / .4)):
        wise.front.hold(a + .5 + i * .4, 92 + (i % 2) * 22, -236 + (i % 2) * 44, .38)
    s.add(petals(800, 200, 1500, 34, o=0).to(a + 2.6, 1, o=1))
    s.cam((0, 0, 30, 1.12), (a, 0, 30, 1.18), (s.D, 0, 30, 1.24))

    # he takes no gold
    s = f.shot(3, 6, 7)
    s.add(*pavilion, rug(800, 660, 1000, 190, "#1f3f4a", "#8a2433"))
    s.add(Node(hoard(), 450, 780, s=1.1, size=1.4), Node(None, 450, 690, glow=[230, "#ffe9a088"]))
    lord = s.add(alexander(640, 832, s=1.2))
    lord.front.hold(.1, 96, -130, .5).hold(2.6, 60, -106, .5)
    lord.back.hold(.1, -84, -110, .5)
    lord.talk((.1, 2))
    man = s.add(servant(780, 846, s=1.02))
    tray = P("M-62 0Q0 20 62 0L50 -10H-50Z", GOLD, INK, 1.8) + "".join(C(x, -16 - (i % 2) * 12, 9, c, INK, 1.2) for i, (x, c) in enumerate(((-38, "#c4382f"), (-24, "#2b4fa0"), (-10, GOLD), (4, "#2f7a56"), (18, "#c4382f"), (32, GOLD))))
    man.hold.add(Node(tray, 70, -108, size=1.4))
    man.walk(.8, .8, x=880, pace=.32)
    man.lean(1.8, 10, .4)
    wise = s.add(philosopher(1140, 832, s=1.2, flip=-1))
    wise.front.hold(1.9, 78, -168, .5).hold(s.D - 1, 14, -138, .5)
    wise.head.swing("r", 7, .7, 0, 2, 3.4)
    wise.talk((2.2, s.D - .5))
    s.cam((0, -110, 60, 1.24), (s.D, 90, 60, 1.34))

    # knowledge keeps watch
    s = f.shot(3, 7)
    s.add(sky("night"), twinkle(34), hills, meadow(640, "#7fa58c", "#4f7d6c"), Node(more.house(0, 0, 180, 130), 850, 710, s=1.9, size=1.8), trees(("cypress", 1330, 740, 380), depth=1))
    s.wash("#0d1a47", (0, .35))
    s.add(moonlight(420, 180))
    s.add(rug(880, 740, 420, 80, "#7c1f2c", "#1a3277"))
    shield_ = s.add(Node(None, 880, 690, kids=[Node(None, glow=[330, "#f9d98c88"]).swing("s", .06, 2.2), Node("".join(shamseh(math.cos(i * .63) * 235, math.sin(i * .63) * 200, 9, 8) for i in range(10))).to(0, 60, LINEAR, r=0)]))
    wise = s.add(philosopher(880, 812, s=1.24, seated=True, flip=-1, front=(44, -62), back=(36, -58)))
    s.add(extra(more.book(0, 0), 826, 792, 1), candle(1010, 822, .8))
    wise.head.shut(.8)
    wise.head.to(.8, .8, r=13)
    thief = s.add(Person(110, 836, "#2a2233", None, "cap", "#1b1118", s=1.08, hatc="#3a3f4e", motif="#4b5160", front=(56, -130), back=(44, -116)))
    thief.hold.at["r"] = 9
    thief.walk(0, 2.1, x=560, pace=.6)
    shield_.to(2, .3, s=1.12).to(2.4, .6, s=1)
    thief.lean(2.1, -12, .3)
    thief.front.hold(2.1, 60, -210, .3)
    thief.turn(3, -1)
    thief.lean(3, 8, .3)
    thief.walk(3.2, s.D - 3.2, x=60, pace=.3)
    s.cam((0, -80, 60, 1.2), (s.D, -20, 60, 1.28))

    # do not eat too much
    s = f.shot(4, 0, 1)
    s.add(*pavilion, rug(760, 690, 1000, 160, "#5a2a52", "#14504f"))
    lord = s.add(alexander(560, 800, s=1.24, seated=True, front=(70, -84), back=(-50, -64)))
    s.add(*[extra(scenes.fruit(0, 0), x, y, z) for x, y, z in ((420, 836, 1.2), (690, 838, 1.4), (820, 812, 1.2), (920, 840, 1.3))], extra(scenes.ewer(0, 0), 780, 846, 1.1))
    leg_ = P(rib([(0, 12), (0, -22)], [6, 7]), "#fbf0dc", INK, 1.3) + C(-6, 13, 6, "#fbf0dc", INK, 1.2) + C(6, 13, 6, "#fbf0dc", INK, 1.2) + P(cr([(-7, -14), (-20, -44), (-14, -70), (4, -78), (20, -64), (22, -40), (8, -14)], True), "#b9682f", INK, 1.8) + P("M-9 -40Q-10 -58 2 -66", "none", "#e8a868", 4)
    lord.front.hand.add(extra(leg_, y=4, r=110))
    lord.front.hold(.1, 40, -132, .5).hold(1.7, 74, -72, .7)
    lord.head.to(1.3, .4, r=-8)
    healer = s.add(doctor(1330, 832, s=1.18, flip=-1))
    healer.walk(0, .9, x=1020, pace=.3)
    healer.front.hold(.8, 92, -176, .4).shake(1.3, 2.7, 13, .5)
    healer.talk((.7, s.D - .5))
    s.cam((0, 0, 70, 1.28), (s.D, 0, 80, 1.4))

    # herbs from the mountain
    s = f.shot(4, 1, 2)
    s.add(sky("dawn"), drift(150, 1, 700, 14), far_hills(None, 470, .3, 31), plain, ridge([(-240, 240), (60, 300), (260, 440), (460, 590), (620, 720)], .95, 560, 116, [ROCK[0], ROCK[2]], 7), Node(more.tent(1330, 780, 1.1, "#c4382f", "#2b4fa0"), size=1))
    herb = "".join(P(rib([(0, 0), (d * 8, -24), (d * 18, -46)], [3, 4, 0]), "#4f8a5a", INK, 1) for d in (-1.4, -.6, .3, 1.2)) + flower(-8, -46, 7, "#c4382f") + flower(10, -52, 7, "#f0c25a")
    for i, x in enumerate((640, 700, 770)):
        s.add(Node(herb, x, 836 - (i % 2) * 10, s=1.2, size=1.4).to(.55 + i * .1, .15, o=0) if i < 2 else Node(herb, x, 830, s=1.2, size=1.4))
    lord = s.add(alexander(1180, 832, flip=-1))
    healer = s.add(doctor(570, 836, s=1.16))
    healer.lean(0, 26, .01).lean(.8, 0, .5)
    healer.front.hold(0, 84, -46, .01).hold(.8, 62, -124, .5)
    healer.front.hand.add(Node(herb, 0, 10, r=150, s=1.1, o=0, size=1.4).to(.6, .1, o=1).to(2.6, .3, o=0), hidden(goblet()).to(2.55, .2, o=1).to(3.05, .1, o=0))
    healer.walk(1.1, 1.5, x=1000, pace=.34)
    lord.front.hand.add(hidden(goblet()).to(3.05, .1, o=1))
    lord.front.hold(2.5, 78, -124, .5).hold(3.2, 26, -184, .4)
    s.add(Node(None, 1180, 650, glow=[220, "#fff0a0aa"], o=0).to(3.5, .5, o=1))
    s.cam((0, -110, 60, 1.24), (1.1, -90, 60, 1.24), (2.7, 150, 60, 1.3), (s.D, 190, 60, 1.34))

    # from morning until night
    s = f.shot(4, 2)
    D = s.D
    s.add(sky("dawn"), hidden(sky("day")).to(D * .2, D * .15, o=1), hidden(sky("night")).to(D * .55, D * .16, o=1), twinkle(36, o=0).to(D * .68, .8, o=1))
    s.add(sun(260, 330).to(0, D * .32, OUT, x=800, y=170).to(D * .32, D * .3, IN, x=1380, y=460).to(D * .58, .5, o=0), hills, plain, trees(("cypress", 200, 710, 330), ("blossom", 1420, 710, 330)))
    s.wash("#0d1a47", (0, 0), (D * .55, 0), (D * .72, .42))
    s.add(rug(800, 690, 1050, 150, "#5a2a52", "#14504f"))
    folk = [soldier(250, 800, 1, s=1.02), lady(370, 816, 2, s=1.02), doctor(490, 832, s=1.1), alexander(625, 838, s=1.16), princess(985, 838, flip=-1), philosopher(1120, 832, s=1.1, flip=-1), lady(1240, 816, 3, s=1.02, flip=-1), soldier(1360, 800, 2, s=1.02, flip=-1)]
    for i, p in enumerate(folk):
        s.add(p)
        p.front.hand.add(goblet())
        p.front.hold(0, 58, -112, .01)
        t = .3 + (i * 3 % 8) * .28
        while t < D - 1.6:
            p.front.hold(t, 26, -190, .5).hold(t + 1.2, 58, -112, .5)
            t += 2.6
    stream = cr([(-5, 0), (8, 140), (-7, 290), (4, 440), (0, 520)])
    s.add(Node(None, 800, 620, glow=[230, "#dff2ff88"], o=0).to(D * .6, 1, o=1), cup(800, 842, 1.4))
    s.add(Node(P(stream, "none", "#8fc4ea", 12, .55) + P(stream, "none", "#ffffff", 4), 800, 60, sy=0, o=0, wave=[8, .8, 1.6, 0, 1, 0], size=1.1).to(D * .6, .2, o=.9).to(D * .6, 1.2, IN, sy=1))
    s.add(Node(None, 800, 100, o=0, dust=dict(n=30, box=[-24, -20, 24, 40], vy=260, sway=8, life=1.7, size=[2, 5], colors=["#ffffff", "#bfe0f0", "#fff0b0"])).to(D * .66, .6, o=1))
    s.cam((0, 0, 40, 1.18), (D * .55, 0, 40, 1.2), (D, 0, 20, 1.14))

    # his word to Kayd
    s = f.shot(5)
    s.add(sky("gold"), drift(170, 1, 200, 12), hills, Node(city(1090, 670, 480, 330), depth=.9, size=1), plain)
    for i in range(6):
        k = s.add(knight(560 - i * 130, 742 + (i % 2) * 16, i, s=.5, flip=-1))
        k.front.hand.add(spear(220))
        k.step(2.6 - i * .2, s.D - 2.6 + i * .2, x=-60 - i * 130)
    host = s.add(kayd(1150, 832, flip=-1))
    for i, x in ((3, 1270), (5, 1380)):
        g = s.add(Person(x, 816, ("#2f7a56", "#7a559c")[i // 4], "#fbf0dc", "turban", "#f7f3ea", s=1.04, flip=-1, skin=INDIA, hatc="#d9762b", front=(34, -106)))
        g.lean(1.6 + i * .1, 13, .5).lean(2.8 + i * .1, 0, .5)
        g.front.hold(5 + i * .1, 60, -226, .5).shake(5.6, s.D, 13, .6)
    lord = s.add(rides(710, 846))
    lord.front.hold(.3, 60, -250, .5).hold(3.2, 108, -104, .6)
    lord.head.talk((.4, 3))
    host.front.hold(1.2, 14, -138, .6).hold(4.6, 62, -226, .6).shake(5.4, s.D, 13, .6)
    host.lean(1.6, 12, .5).lean(2.8, 0, .5)
    lord.to(3.9, .4, sx=-1)
    lord.step(4.2, s.D - 4.2, x=230)
    s.add(petals(800, 200, 1500, 24))
    s.cam((0, 130, 60, 1.22), (3.8, 90, 50, 1.2), (s.D, -110, 40, 1.14))
    return f
