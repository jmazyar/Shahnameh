"""Bahram Gur and the Khaqan of China."""
import episodes
from cast import *
from sets import *
from stage import Film
from arezu import play
from azadeh import Gazelle
from bahram_chubin import turk
from chess import board
from ferdowsi_son import desk, pen
from gav_talhand import war_elephant
from lonbak import bahram, coins, white_horse
from manuchehr import aim, later
from shirin import cup, tears

RED, GREEN, BLUE, TEAL, YELLOW, PURPLE, ORANGE = "#c4382f", "#2f7a56", "#2b4fa0", "#1f6f78", "#f0c25a", "#7a559c", "#d9762b"
STEPPE = ("#d5e3ce", "#a9c4a0")


def khaqan(x, y, **k):
    return Person(x, y, PURPLE, None, "cap", "#241914", **{"hatc": ORANGE, "motif": YELLOW, "sash": ORANGE, "s": 1.16, "front": (34, -108), "back": (-28, -102), **k})


def narsi(x, y, hat="diadem", **k):
    """Bahram's brother."""
    return Person(x, y, TEAL, YELLOW, hat, "#5a3620", **{"s": 1.1, "front": (32, -108), "back": (-26, -104), **k})


def armed(p):
    """The helmet with the crown, which Bahram wears to battle."""
    y = -46 if isinstance(p, Horse) else -48
    p.head.add(Node(crown(4, y, 1.24), size=1.4))
    return p


def rides(x, y, helmet_=True, **k):
    """Bahram on his white horse."""
    h = white_horse(x, y, rider=True, **{"hat": "helmet" if helmet_ else "crown", "s": .8, **k})
    return armed(h) if helmet_ else h


def walks(x, y, **k):
    return armed(bahram(x, y, "helmet", **k))


def sentry(x, y, **k):
    """A watchman of the Khaqan, in the painting's orange and green."""
    return Person(x, y, ORANGE, TEAL, "cap", None, **{"hatc": RED, "s": 1.04, **k})


def harper(x, y, n=0, **k):
    p = Person(x, y, ("#a8396b", GREEN)[n], None, "veil", female=True, hatc=("#fbf0dc", "#f3a9c0")[n], motif="#fbf0dc", step=14, seated=True, front=(92, -66), back=(60, -54), **k)
    p.hold.kids.insert(3, Node(more.harp(0, 0, .93), 82, -62, size=1.5))
    return p


def horn(l=250):
    """A long war horn; it is blown at 0, 0."""
    o = P(f"M0 -4L{l - 50} -8Q{l - 14} -10 {l} -34Q{l + 10} 0 {l} 34Q{l - 14} 10 {l - 50} 8L0 4Z", lg("#f6dc8b", "#c98f28"), INK, 1.6) + "".join(rect(q, -10, 7, 20, RED, INK, 1) for q in range(30, l - 60, 56))
    return o + C(-2, 0, 6, GOLD, INK, 1.2) + P(cr([(l + 1, -30), (l + 7, 0), (l + 1, 30)]), "none", "#7d5312", 2)


def great_sun(r=64):
    """The sun of the painting, with its flames."""
    o = "".join(P(rib([(math.cos(a) * r * .95, math.sin(a) * r * .95), (math.cos(a + .06) * r * 1.35, math.sin(a + .06) * r * 1.35), (math.cos(a) * r * (1.95 if i % 2 else 1.6), math.sin(a) * r * (1.95 if i % 2 else 1.6))], [9, 8, 0], 10), (ORANGE, "#f6dc8b")[i % 2], INK, 1.1) for i, a in enumerate(q * math.pi / 14 for q in range(28)))
    return o + C(0, 0, r, lg("#fbe9a0", "#f0b43c"), INK, 2) + C(0, 0, r * .86, "none", ORANGE, 2)


def pillar(h=306, w=104):
    """The boundary pillar of cut stone, with a band of tiles and a small dome."""
    o = P(f"M{-w * .9} 0L{-w * .72} -34H{w * .72}L{w * .9} 0Z", "#c9b394", INK, 2) + P(f"M{-w * .66} -34V-62H{w * .66}V-34Z", "#e2cfae", INK, 1.8)
    d = f"M{-w / 2} -62L{-w * .42} {-h}H{w * .42}L{w / 2} -62Z"
    o += P(d, lg("#f3e6cb", "#d8bf97", x2=1, y2=0), INK, 2) + clip(d, "".join(P(f"M{-w + (r % 2) * 22 + q * 44} {-62 - r * 26}h44v-26", "none", "#a98a5f", 1.3) for r in range(int(h / 26) + 1) for q in range(6)) + rect(-w, -h * .62, w * 2, h * .2, "#1f3a8a", GOLD, 3) + vine(-w, -h * .52, w, -h * .52, 24, GOLD, 70, "#e6c36a")) + P(d, "none", INK, 2)
    o += tiles(-w * .52, -h - 30, w * 1.04, 30, TEAL, RED, "#f3e2c2", 22) + P(f"M{-w * .6} {-h - 30}H{w * .6}V{-h - 42}H{-w * .6}Z", GOLD, INK, 1.6)
    o += P(cr([(-w * .42, -h - 42), (-w * .44, -h - 76), (0, -h - 124), (w * .44, -h - 76), (w * .42, -h - 42)]), "#1f8a94", INK, 2) + "".join(P(cr([(q * w * .2, -h - 42), (q * w * .22, -h - 76), (0, -h - 122)]), "none", "#dff0ea", 1.4) for q in (-1, 0, 1))
    return o + P(f"M0 {-h - 122}V{-h - 150}", "none", GOLD, 4) + C(0, -h - 140, 6, GOLD, INK, 1.2)


def pillow(c, w=130, h=90):
    return cloth(cr([(-w / 2, -h * .42), (0, -h * .52), (w / 2, -h * .42), (w * .46, 0), (w / 2, h * .42), (0, h * .5), (-w / 2, h * .42), (-w * .46, 0)], True), c, GOLD, 18) + "".join(C(a * w * .51, e * h * .44, 5, GOLD, INK, 1.1) for a in (-1, 1) for e in (-1, 1))


def skins():
    """Ox skins full of silver, for the back of an elephant."""
    bag = lambda x, y, c: G(P(cr([(-46, 0), (-52, -34), (-20, -58), (-8, -70), (10, -70), (22, -58), (52, -32), (46, 0)], True), c, INK, 1.8) + P("M-12 -62H16", "none", GOLD, 5) + P("M-30 -14Q-34 -34 -16 -46", "none", "#c89a6a", 3) + "".join(C(q, -73 - (q % 3) * 3, 7, "#e6ebf2", INK, 1) for q in (-9, 1, 11)), f"translate({x} {y})")
    return bag(-66, -200, "#8a5a3c") + bag(44, -204, "#a8743f") + bag(-10, -218, "#7a4a2a")


def poor(x, y, n=0, **k):
    """A widow, an old man, a traveller, two orphans."""
    robe, hat, beard, z = [("#5d5a6a", "veil", None, 1.02), ("#9a8a6a", "turban", "#f7f3ea", 1.02), ("#8a5a3c", "cap", "#4a3626", 1.04), ("#c9a06f", "none", None, .64), ("#a88a5a", "none", None, .56)][n % 5]
    return Person(x, y, robe, None, hat, beard, hat == "veil", **{"hatc": "#cfc6b8", "motif": None, "s": z, "front": (30, -106), "back": (-26, -102), **k})


def merry(x, y, n=0, **k):
    """Happy people of Iran."""
    robe, hat, hatc, beard, z = [(ORANGE, "cap", TEAL, "#4a3626", 1.04), ("#a8396b", "veil", "#fbf0dc", None, 1.02), (BLUE, "none", RED, None, .66), (GREEN, "turban", ORANGE, "#8d8478", 1.05), (YELLOW, "veil", "#9cc7a6", None, 1.02), (RED, "none", BLUE, None, .6)][n % 6]
    return Person(x, y, robe, None, hat, beard, hat == "veil", **{"hatc": hatc, "s": z, "front": (32, -106), "back": (-26, -102), **k})


def dance(p, t0, t1, n=0):
    p.front.hold(t0, 50, -226, .5).shake(t0 + .5, t1, 22, .9)
    p.back.hold(t0, -50, -222, .5).shake(t0 + .5, t1, 22, .9)
    p.hold.swing("r", 6, 1.1, n * .27 % 1, t0, t1).swing("y", -9, .55, n * .27 % 1, t0, t1)
    return p


def camp():
    """The Khaqan's camp in the green plain near Marv."""
    return [drift(160, 1, 400, 10), far_hills([ROCK[0], ROCK[2], ROCK[4]], 430, .35, 40), Node(more.castle(1130, 560, 260, 130, more.TE, more.OR) + more.castle(1330, 560, 180, 90, more.BL, more.YE), depth=.6, size=.8), meadow(560, "#f3dfb0", "#e6c98f", depth=.7), Node(more.tent(150, 700, 1, RED, YELLOW) + more.tent(1480, 700, .95, PURPLE, ORANGE), depth=.85, size=.9), meadow(680, *STEPPE)]


def desert(kind="day"):
    return [sky(kind), ridge([(-240, 430), (200, 330), (560, 440), (900, 350), (1300, 290), (1860, 380)], .4, 420, 120, None, 5)]


def film():
    f = Film("bahram-khaqan", "#1f4a7a")
    palace = hall(560, a="#c4382f", b="#2b4fa0", bg="#f6e3cf")
    tents, spring, brown = camp(), far_hills(None, 430, .35, 3), far_hills([ROCK[1], ROCK[3]], 430, .35, 44)

    # he loves hunting
    s = f.shot(0, 0, 1)
    s.add(sky("gold"), sun(300, 170), spring, meadow(640, step=80), trees(("cypress", 1440, 740, 340)))
    game = [s.add(Gazelle(1020 + i * 190, 760 + i * 34, i < 1, 1.05)) for i in range(2)]
    for i, g in enumerate(game):
        g.to(0, s.D, LINEAR, x=1420 + i * 190)
        g.swing("y", -26, .62, i * .4)
        for up, low, hind in g.legs:
            up.swing("r", 32, .62, (.5 if hind else 0) + i * .4)
    hero = s.add(rides(160, 846, False, s=.84, front=(112, -190), back=(34, -176)))
    hero.gallop(0, s.D, x=620)
    hero.front.hand.add(bow())
    s.add(dustcloud(240, 820, 420).to(0, s.D, LINEAR, x=640))
    s.cam((0, -60, 60, 1.16), (s.D, 60, 70, 1.24))

    # they say in China: he has no watchmen
    s = f.shot(0, 1, 2)
    s.add(*hall(560, a="#7a559c", b="#d9762b", bg="#f0e0c8", arch=None, windows=(260, 1340)))
    s.add(rug(800, 640, 1000, 210, "#1f3a8a", "#7c1f2c"), seat(1040, 746, "#d9762b", s=1.24))
    lord = s.add(khaqan(1040, 699, s=1.2, seated=True, flip=-1, front=(56, -80), back=(-54, -72)))
    spy = s.add(turk(-60, 826, 1, s=1.08))
    spy.walk(0, 1.2, x=640, pace=.32)
    spy.lean(1.2, 18, .4).lean(2, 0, .4)
    spy.talk((1.5, s.D - 1.2))
    spy.front.hold(2, 90, -160, .5).hold(3.4, 70, -130, .5)
    pic = Node(None, kids=[Node(portrait("crown", s=.9).art, -96, -16, size=1.3), Node(more.harp(0, 0, .8), 10, 40, size=1.4), cup(-30, 60, 1.5), Node(P("M60 82V-40H150V82Z", "#e2c79a", INK, 1.8) + merlons(60, -40, 90, TEAL, 30) + P(archp(82, 82, 46, 84), "#1b1730", GOLD, 3), size=1.4)])
    s.add(thought(740, 262, pic, t=1.9, s=1))
    lord.head.to(2, .5, r=-6)
    lord.front.hold(3.9, 20, -146, .5).hold(4.9, 70, -150, .4)
    for i, x in enumerate((300, 1290, 1420)):
        g = s.add(turk(x, 812 + i * 10, i, s=1.04, flip=1 if x < 800 else -1))
        g.front.hand.add(spear(230))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
    s.cam((0, 0, 60, 1.16), (s.D, 40, 30, 1.22))

    # a great army on the way to Iran
    s = f.shot(0, 2, 3)
    s.add(sky("storm"), drift(140, 1, 900, -16), ridge([(-240, 470), (300, 400), (700, 470), (1200, 360), (1860, 440)], .4, 420, 118, [ROCK[0], ROCK[2]], 5), meadow(560, "#c9c68c", "#94955f", depth=.7))
    for i in range(9):
        t_ = s.add(turk(260 + i * 170, 640 + (i % 2) * 14, i, s=.5, flip=-1, depth=.8))
        t_.walk(0, s.D, x=t_.at["x"] - 230, pace=.5)
        t_.front.hand.add(spear(240))
    s.add(meadow(680, "#dfe0a8", "#a9b070"))
    for i in range(4):
        r = s.add(Horse(1010 + i * 250, 780 + (i % 2) * 40, .62, -1, ("#8a5a3c", "#2b2630", "#c98f5a", "#5c6a80")[i], (YELLOW, RED, TEAL, ORANGE)[i], "#1b1420", robe=("#1b3a3a", "#8a5a3c", "#5d5580", GREEN)[i], trousers=RED, hat="cap", hatc=(ORANGE, RED, YELLOW, PURPLE)[i], beard="#241914" if i % 2 else None, front=(98, -160)))
        r.front.hand.add(extra(more.banner(0, 0, 250, (ORANGE, PURPLE, YELLOW, RED)[i]), 0, 60))
        r.step(0, s.D, x=r.at["x"] - 330, period=.95)
    lord = s.add(Horse(760, 850, .82, -1, "#e0b56a", PURPLE, "#6a4320", robe=PURPLE, trousers=GREEN, hat="cap", hatc=ORANGE, beard="#241914", motif=YELLOW))
    lord.step(0, s.D, x=430, period=1)
    lord.front.hold(1, 130, -190, .6)
    s.add(dustcloud(900, 800, 1300, n=36))
    s.cam((0, 60, 50, 1.14), (s.D, -90, 60, 1.2))

    # you think only of play
    s = f.shot(0, 3, 5)
    a = s.at(1)
    s.add(*palace, rug(), Node(pillow(BLUE), 720, 770, size=1.2), Node(pillow(TEAL), 560, 770, size=1.2))
    girl = play(s.add(harper(330, 812, s=1.08)), 0, s.D)
    hero = s.add(bahram(640, 806, seated=True, s=1.22, front=(70, -96), back=(-40, -40)))
    table_ = s.add(board(830, 838, .95))
    hero.front.hold(.2, 90, -56, .5).hold(1.1, 60, -96, .4)
    men = [s.add(noble(1500 + i * 120, 812 + i * 10, (0, 3, 2)[i], s=1.08, flip=-1)) for i in range(3)]
    for i, p in enumerate(men):
        p.walk(.1, 1.2, x=1060 + i * 130, pace=.36)
        p.front.hold(1.2 + i * .15, 90, -186, .3).shake(1.6, a - .1, 20, .35).hold(a + .6 + i * .1, 34, -106, .6)
        p.lean(1.3, 8, .3).lean(a + .4, 0, .5)
        p.talk((1.2 + i * .3, a - .2))
        p.nod(s.D - 1.4 + i * .1, 14, .4)
    hero.head.to(1.4, .4, r=-6)
    hero.talk((a, a + 1.7))
    hero.front.hold(a - .1, 56, -196, .5).hold(a + 2, 92, -56, .6).hold(s.D - .8, 66, -90, .5)
    hero.head.to(a + 1.9, .5, r=8)
    s.cam((0, -40, 60, 1.18), (a, -20, 70, 1.24), (s.D, -90, 90, 1.42))

    # but in secret
    s = f.shot(0, 5)
    s.add(sky("night"), twinkle(), moonlight(300, 170), Node(more.castle(900, 620, 560, 330, more.TE, more.RD, win=((950, 520, 90, 130, ""), (1320, 520, 90, 130, ""))), depth=.8, size=.9), meadow(640, "#7f97a0", "#4f6a70"))
    s.wash("#0d1a47", (0, .22), (s.D, .22))
    s.add(Node(None, 560, 640, glow=[330, "#f9b84c66"]).swing("s", .07, .9))
    hero = s.add(walks(560, 830, front=(30, -190)))
    hero.head.swing("r", 7, 1.8, 0, 0, 1.6)
    hero.front.hold(1.2, 96, -150, .5).hold(2.3, 80, -190, .5)
    for i in range(3):
        m = s.add(soldier(800 + i * 170, 806 + (i % 2) * 22, i, flip=-1, s=1.04))
        m.front.hold(.8 + i * .5, 76, -140, .4)
        sword = later(blade(170), 1.1 + i * .5, .1)
        m.front.hand.add(sword)
        m.front.hold(1.3 + i * .5, 50, -200, .4)
        aim(m.front, sword, 1.3 + i * .5, 6, .4)
        m.nod(2.3 + i * .2)
    page = s.add(soldier(360, 822, 3, s=1.02))
    page.front.hand.add(Node(P("M-5 70V-20H5V70Z", "#7a4a2a", INK, 1.6), kids=[fire(0, -14, 26, 70, 4, 6, 24)], size=1.2))
    page.front.hold(0, 44, -170, .01)
    aim(page.front, page.front.hand.kids[-1], .01, 0, .01)
    s.add(Horse(200, 812, .7, 1, "#8a5a3c", GREEN, "#3b2016"))
    s.cam((0, -120, 60, 1.24), (s.D, 0, 70, 1.34))

    # Narsi gets the crown
    s = f.shot(1, 0, 1)
    s.add(sky("dawn"), drift(160, 1, 400, 10), spring, Node(more.castle(-60, 690, 620, 400, more.TE, more.OR, win=((-10, 570, 100, 150, ""), (400, 570, 100, 150, ""))), depth=.9, size=.95), meadow(660))
    for i in range(3):
        r = s.add(knight(1290 + i * 140, 770 + (i % 2) * 24, i, s=.6))
        r.front.hand.add(spear(220))
        r.step(3.4, s.D - 3.4, x=1650 + i * 200, period=.8)
    bare_, crowned = s.add(narsi(520, 826), later(narsi(520, 826, "crown"), 1.9, .12))
    bare_.hide(1.92, .1)
    bare_.lean(.5, 16, .4)
    crowned.lean(0, 16, .01).lean(2.3, 0, .5)
    king_, hero = s.add(bahram(740, 826, flip=-1), later(walks(740, 826, flip=-1), .75, .2))
    king_.hide(.8, .2)
    gold = later(Node(crown(0, 0, 1.5), 0, -8, size=1.8), .75, .1)
    king_.front.hold(.1, 40, -210, .5)
    hero.front.hand.add(gold.to(1.9, .1, o=0))
    hero.front.hold(0, 40, -226, .01).hold(1, 104, -246, .7).hold(2, 76, -140, .5)
    aim(hero.front, gold, .01, 0, .01)
    aim(hero.front, gold, 1, 0, .7)
    crowned.front.hold(2.4, 76, -150, .5)
    hero.turn(2.9, 1)
    hero.walk(3, .8, x=940, pace=.35)
    mount = s.add(white_horse(1080, 842, s=.8))
    up = later(rides(1080, 842), 3.8, .15)
    s.add(up)
    hero.hide(3.8, .15)
    mount.hide(3.85, .12)
    up.gallop(4.3, s.D - 4.3, x=1900)
    crowned.front.hold(4.4, 60, -230, .4).shake(4.8, s.D, 16, .5)
    s.cam((0, -150, 60, 1.28), (2.8, -120, 60, 1.28), (s.D, 60, 50, 1.14))

    # the king has run away
    s = f.shot(1, 1, 3)
    s.add(sky("day"), drift(160, 1, 300, 10), brown, Node(more.house(-160, 660, 280, 210) + more.house(180, 640, 220, 170) + more.house(1000, 650, 240, 190) + more.house(1300, 660, 300, 220), depth=.8, size=.9), meadow(640, "#ecdcb4", "#cbb685", step=110))
    for i, x in enumerate((330, 480, 640, 820, 980, 1160)):
        p = s.add(merry(x, 822 + (i % 2) * 14, i, flip=(-1) ** i))
        p.talk((.2 + i * .15, s.D - .2))
        p.front.hold(.2 + i * .1, 70, (-196, -150)[i % 2], .4).shake(.7, s.D, 14, .5)
        p.head.swing("r", 7, .9, i * .2, .4, s.D)
        p.turn(1.7 + i * .06, 1)
        p.front.hold(1.8 + i * .06, 90, -200, .4)
    s.cam((0, -60, 70, 1.2), (s.D, 60, 70, 1.3))

    # a letter to the enemy
    s = f.shot(1, 3)
    a = s.at(1)
    s.add(*hall(560, a="#1f6f78", b="#c98f28", arch=None, windows=(260, 1340)), rug(), seat(1090, 746, "#2b4fa0", s=1.22))
    brother = s.add(narsi(1090, 700, "crown", s=1.16, seated=True, flip=-1, front=(56, -80), back=(-54, -72)))
    writer = s.add(noble(400, 806, 2, s=1.16, seated=True, front=(76, -96), back=(40, -50)))
    s.add(desk(530, 836))
    quill = pen()
    writer.front.hand.add(quill)
    writer.front.shake(.3, a - .6, 11, .4)
    writer.head.to(.3, .4, r=11).to(a, .4, r=0)
    men = [s.add(noble(x, 822, i, s=1.08, flip=q)) for i, x, q in ((3, 690, -1), (0, 230, 1))]
    men[0].talk((.2, a - .6))
    men[0].front.hold(.3, 84, -140, .5).hold(a - .3, 30, -106, .5)
    brother.lean(a - .2, 9, .4)
    brother.front.hold(a - .2, 90, -180, .4).shake(a + .3, s.D - .6, 14, .5)
    brother.talk((a, s.D - .7))
    roll = Node(more.scroll(0, 0), 0, 0, s=.7, size=1.2)
    men[0].turn(a + .4, 1)
    men[0].head.swing("r", 10, .7, 0, a + .8, a + 2.1)
    men[0].turn(a + 2.2, -1)
    men[1].front.hand.add(later(roll, a + .6, .2))
    men[1].front.hold(a + .2, 90, -90, .4).hold(a + .8, 60, -150, .4)
    aim(men[1].front, roll, a + .8, 0, .4)
    men[1].turn(a + 1.5, -1)
    men[1].walk(a + 1.6, s.D - a - 1.4, x=-120, pace=.4)
    s.cam((0, -140, 70, 1.24), (a, 20, 50, 1.16), (s.D, 20, 60, 1.24))

    # his heart opens like a rose
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(sky("day"), *tents)
    s.add(rug(860, 690, 620, 150, "#1f3a8a", "#7c1f2c"), Node(pillow(ORANGE), 1010, 760, size=1.2), Node(pillow(TEAL), 1030, 800, size=1.2))
    post = s.add(noble(560, 822, 0, s=1.08))
    post.lean(.1, 20, .4).lean(1.4, 0, .5)
    roll = Node(more.scroll(0, 0), 0, 0, s=.7, size=1.2)
    lord = s.add(khaqan(880, 806, s=1.2, seated=True, flip=-1, front=(84, -110), back=(-44, -60)))
    lord.front.hand.add(roll)
    aim(lord.front, roll, .01, 0, .01)
    lord.head.to(.2, .4, r=9).to(1.3, .5, r=-7)
    rose = Node(None, 866, 742, s=.1, o=0, kids=[Node(None, glow=[84, "#f7b5c0aa"])])
    for q, (r_, c) in enumerate(((44, "#d8432f"), (34, "#e2657a"), (24, "#f08aa0"), (13, "#f7c0c8"))):
        rose.add(Node(flower(0, 0, r_, c, "#8a2433", 6, q * .5), size=1.8))
    s.add(rose.to(1.3, .2, o=1).to(1.4, 1.2, OUT, s=1, r=60).to(a + .6, .6, o=0))
    lord.front.hold(a, 100, -90, .5).hold(a + 1.2, 40, -60, .6)
    aim(lord.front, roll, a, 40, .5)
    roll.to(a + .4, .3, o=0)
    lord.back.hold(a + 1, -76, -26, .6)
    lord.lean(a + 1.1, -13, .8)
    lord.talk((a, a + 2))
    s.add(thought(880, 270, Node(None, kids=[coins(q * 34, 70 - abs(q) * 9, 8) for q in (-2, -1, 0, 1, 2)]), t=a + 1.4, s=.8))
    for i in range(2):
        g = s.add(sentry(1240 + i * 140, 806 + i * 16, flip=-1))
        g.front.hand.add(spear(220))
        aim(g.front, g.front.hand.kids[-1], .01, 0, .01)
    s.cam((0, -40, 70, 1.26), (s.D, 70, 60, 1.28))

    # harps, wine, and no guards
    s = f.shot(2, 2)
    a = s.at(1)
    s.add(sky("dusk"), *tents)
    for i, (x, y, q) in enumerate(((560, 700, 1), (1130, 690, -1), (1320, 726, 1))):
        h = s.add(Horse(x, y, .5, q, ("#c98f5a", "#2b2630", "#e9e2d6")[i], (RED, YELLOW, PURPLE)[i], "#4a3020"))
        h.step(.3 + i, 3.6, x=x + q * 210, period=1.1)
    s.add(rug(760, 716, 720, 130, "#1f3a8a", "#7c1f2c"))
    for i, x in enumerate((420, 560)):
        play(s.add(harper(x, 800 + i * 18, i, s=1.02)), 0, s.D)
    lord = s.add(khaqan(820, 812, s=1.2, seated=True, flip=-1, front=(60, -100), back=(-70, -30)))
    c = cup(0, 6, 1.2)
    lord.front.hand.add(c)
    for t in range(3):
        lord.front.hold(.2 + t * 2.2, 26, -134, .5).hold(1.2 + t * 2.2, 66, -96, .6)
        aim(lord.front, c, .2 + t * 2.2, -20, .5)
        aim(lord.front, c, 1.2 + t * 2.2, 0, .6)
    lord.hold.swing("r", 4, 2.2, 0, 1, s.D)
    doze = s.add(sentry(1150, 822, seated=True, flip=-1, front=(24, -132), back=(-40, -60)))
    doze.lean(a + .6, 13, 1.2)
    doze.head.to(a + .6, 1.2, r=17).shut(a + .8)
    lance_ = s.add(Node(spear(230).art, 1230, 830, r=0, size=1.2))
    lance_.to(a + 1.6, .6, IN, r=82)
    s.cam((0, -140, 80, 1.26), (a, 0, 70, 1.22), (s.D, 140, 90, 1.36))

    # by day and by night
    s = f.shot(3, 0, 2)
    s.add(*desert("day"))
    dark = Node(rect(L, T, WIDE, 760, lg("#0d1a47", "#1f3f8c", "#4a76b4")) + "".join(C(L + (i * 173) % WIDE, T + (i * 97) % 560, 1.8, "#f0d078") for i in range(90)), depth=.15, size=.4, o=0)
    s.nodes.insert(1, dark)
    for t in (2.3, 7):
        dark.to(t, .9, o=1).to(t + 2.2, .9, o=0)
    disc, moon_ = sun(200, 420, .9), moonlight(200, 420)
    moon_.at["o"] = 0
    disc.to(0, 2.6, x=1250, y=170).to(2.6, .4, o=0).to(5.2, .1, x=200, y=420).to(5.3, .3, o=1).to(5.4, 2, x=1250, y=170).to(7.4, .4, o=0)
    moon_.to(2.7, .3, o=1).to(2.7, 2.4, x=1100, y=170).to(5, .3, o=0).to(5.4, .1, x=200, y=420).to(7.5, .3, o=1).to(7.5, 2, x=1100, y=170).to(9.4, .4, o=0)
    s.nodes[2:2] = [disc, moon_]
    s.add(Node(ridge([(L + i * 200, 560 + (i * 67) % 90) for i in range(26)], 1, 260, 110, [ROCK[1], ROCK[3], ROCK[4]], 4).art, 0, 0, depth=.7, size=.7).to(0, s.D, LINEAR, x=-1700))
    s.add(meadow(690, *SAND, step=110))
    s.add(Node("".join(tuft(L + i * 118, 760 + (i * 43) % 130, 1.3) + (lump(L + i * 118 + 50, 850 - (i * 31) % 90, 46, 26, ROCK[i % 5]) if i % 4 == 0 else "") for i in range(46)), size=1).to(0, s.D, LINEAR, x=-3000))
    s.add(dustcloud(560, 810, 1300, n=36))
    for i in range(4):
        x, y = 640 - i * 250, 790 + (i % 2) * 34
        spare = s.add(Horse(x - 90, y - 24, .6, 1, ("#5c6a80", "#c98f5a", "#8a5a3c", "#2b2630")[i], (YELLOW, GREEN, RED, TEAL)[i], "#241914"))
        r = s.add(knight(x, y, i, s=.62))
        for h in (spare, r):
            h.gallop(0, s.D, x=h.at["x"] + 120, period=.5 + i * .025)
    hero = s.add(rides(900, 850))
    hero.gallop(0, s.D, x=1010)
    hero.head.swing("r", 3, 1.1)
    s.wash("#0d1a47", (0, 0), (2.3, 0), (3.2, .34), (4.5, .34), (5.4, 0), (7, 0), (7.9, .34), (9.2, .34), (10.1, 0), (s.D, 0))
    s.cam((0, -60, 50, 1.14), (s.D, 60, 60, 1.2))

    # sunrise in the hunting ground
    s = f.shot(3, 2, 3)
    s.add(Node(rect(L, T, WIDE, HIGH, lg("#7f86c4", "#f0a98c", "#fbe3a0")), depth=.15, size=.3))
    s.add(Node(None, 900, 420, depth=.25, kids=[Node(None, glow=[300, "#fff0b0aa"]), Node(great_sun(), size=1.4).to(0, 40, 0, r=60)]).to(0, 2.6, OUT, y=230))
    s.add(ridge([(-240, 460), (200, 430), (500, 470), (900, 440), (1300, 390), (1860, 430)], .45, 300, 104, None, 4))
    for i, x in enumerate((60, 420, 1180, 1500)):
        s.add(flag(x, 640, 280, (RED, GREEN, TEAL, YELLOW)[i], 1 if x < 800 else -1, seed=i, w=120, depth=.75, o=1).to(0, .01, y=900).to(.3 + i * .15, .9, OUT, y=620))
    s.add(meadow(560, "#f3dfb0", "#e6c98f", depth=.8))
    for i, x in enumerate((230, 330)):
        m = s.add(Person(x, 720 + i * 12, (GREEN, PURPLE)[i], (YELLOW, None)[i], "helmet", ("#241914", None)[i], s=1.02, front=(34, -190), back=(26, -170)))
        m.hold.add(Node(horn(), 14, -206, r=-52, s=.95, size=1.2).swing("r", 2, .3).swing("s", .03, .25))
    for i in range(4):
        r = s.add(knight(-140 - i * 190, 720 + (i % 2) * 22, i, s=.56))
        r.front.hand.add(spear(220))
        r.front.hold(0, 96, -170, .01)
        r.gallop(1.2 + i * .1, s.D - 1.2, x=1000 - i * 190)
    hero = s.add(rides(-240, 756, s=.78))
    hero.front.hand.add(blade(170, 1.05))
    hero.front.hold(0, 84, -236, .01)
    hero.gallop(.8, s.D - .8, x=1120, y=790)
    s.add(ridge([(-240, 850), (200, 830), (600, 850), (1000, 836), (1400, 850), (1860, 830)], 1.05, 120, 88, None, 2))
    s.cam((0, -100, 0, 1.12), (s.D, 90, 30, 1.2))

    # already a prisoner
    s = f.shot(3, 3)
    s.add(sky("dawn"), *tents)
    s.add(rug(640, 700, 660, 150, "#1f3a8a", "#7c1f2c"), Node(pillow(ORANGE), 450, 770, r=-8, size=1.2), Node(pillow(TEAL), 470, 806, r=6, size=1.2))
    lord = s.add(khaqan(620, 812, s=1.24, seated=True, front=(30, -130), back=(-40, -40)))
    lord.head.to(0, .01, r=16).to(.7, .15, r=-8)
    lord.head.shut(0, .7)
    lord.lean(0, -14, .01).lean(.7, 8, .15)
    lord.front.hold(.7, 60, -210, .2).hold(2.1, 46, -84, .4)
    lord.back.hold(.7, -60, -200, .2).hold(2.1, 24, -80, .4)
    lord.talk((.8, 1.8))
    doze = s.add(sentry(1000, 806, seated=True, flip=-1, front=(24, -132), back=(-40, -60)))
    doze.head.to(0, .01, r=17).to(.8, .15, r=-6)
    doze.head.shut(0, .8)
    doze.front.hold(.9, 50, -196, .2)
    doze.back.hold(.9, -50, -190, .2)
    for i, (x0, x, q) in enumerate(((-100, 440, 1), (1500, 820, -1))):
        m = s.add(soldier(x0, 836, i * 2, s=1.1, flip=q))
        m.walk(.7, 1.1, x=x, pace=.24)
        m.front.hold(1.8, 70, -120, .3)
    bond = P("M-26 -8Q0 8 26 -8M-26 2Q0 18 26 2", "none", INK, 9) + P("M-26 -8Q0 8 26 -8M-26 2Q0 18 26 2", "none", "#e6bf73", 5)
    lord.hold.add(later(Node(bond, 36, -84, size=1.4), 2.4, .2))
    lord.head.to(2.8, .7, r=13)
    hero = s.add(rides(1700, 770, s=.74, flip=-1))
    hero.gallop(.6, 1.7, x=1190, ease=OUT)
    hero.front.hold(2.4, 120, -170, .5)
    s.cam((0, -140, 80, 1.36), (2, -20, 70, 1.2), (s.D, 0, 80, 1.24))

    # over the Oxus
    s = f.shot(4, 0, 1)
    s.add(*desert("dusk"), meadow(520, *SAND, depth=.7, step=110), water(600, 420, "#8fb0cf", "#5d7da3"))
    riders = [rides(120, 800, s=.8)] + [knight(-120 - i * 210, 770 + (i % 2) * 40, i, s=.64) for i in range(4)]
    for r in riders[1:] + riders[:1]:
        s.add(r)
        r.step(0, s.D + .1, x=r.at["x"] + 620, period=.7)
    riders[0].front.hold(.2, 110, -190, .5)
    foam = Node(water(0, 300, "#8fb0cf", "#5d7da3").kids[0].art, 0, 742, size=.9, o=.88)
    s.add(foam, Node(None, 0, 748, dust=dict(n=50, box=[0, -8, 1100, 8], vy=-46, sway=20, life=.7, size=[3, 8], colors=["#eef5fb", "#ffffff"])))
    s.cam((0, -120, 60, 1.16), (s.D, 40, 60, 1.2))

    # the old men come weeping
    s = f.shot(4, 1, 4)
    a, b = s.at(1), s.at(2)
    s.add(sky("dawn"), drift(160, 1, 300, 9), brown, Node(more.tent(1380, 700, .9, "#8a5a3c", "#c98f5a") + more.tent(1130, 660, .66, PURPLE, ORANGE), depth=.8, size=.9), meadow(660, *SAND, step=120))
    army = [s.add(soldier(90 + i * 110, 780 + (i % 2) * 26, i, s=1)) for i in range(4)]
    for i, m in enumerate(army):
        m.front.hand.add(spear(240))
        m.front.hold(0, 84, -130, .01)
        aim(m.front, m.front.hand.kids[-1], .01, 62, .01)
        m.front.hold(b + .6 + i * .1, 46, -110, .6)
        aim(m.front, m.front.hand.kids[-1], b + .6 + i * .1, 0, .6)
    hero = s.add(walks(600, 830))
    hero.front.hand.add(blade(100))
    hero.front.hold(0, 60, -120, .01)
    hero.front.hand.kids[-1].to(b + .3, .4, o=0)
    old = []
    for i, x in enumerate((900, 1040, 1180, 1310)):
        c, h_, br = ((ORANGE, RED, "#f7f3ea"), ("#1b3a3a", ORANGE, "#d9d2c6"), (PURPLE, YELLOW, "#f7f3ea"), ("#8a5a3c", TEAL, "#8d8478"))[i]
        who = dict(hatc=h_, s=1.04, flip=-1)
        up = s.add(Person(x + 420, 820 + (i % 2) * 16, c, None, "cap", br, front=(40, -130), back=(20, -126), **who))
        up.walk(0, 2.6 + i * .15, x=x, pace=.55)
        up.lean(0, 11, .3)
        tears(up, .3, 2.8 + i * .15)
        down = later(Person(x, 830 + (i % 2) * 10, c, None, "cap", br, seated=True, front=(62, -100), back=(46, -96), **who), 2.7 + i * .15, .2)
        s.add(down)
        up.hide(2.75 + i * .15, .2)
        down.lean(3 + i * .15, 26, .6).lean(a + .1 + i * .1, 6, .5).lean(s.D - 1.6 + i * .1, 24, .6)
        tears(down, 3 + i * .15, s.D - 1)
        if i < 2:
            down.talk((a + i * .5, b - .3))
        down.front.hold(a + .2 + i * .15, 70, -150, .5)
        old.append(down)
    hero.head.to(b - .4, .6, r=9)
    hero.front.hold(b, 22, -140, .6).hold(b + 1.8, 100, -150, .6)
    s.add(Node(None, 600, 640, glow=[210, "#f9b84c99"], o=0).to(b + .1, .8, o=1).to(b + 2.4, .8, o=0))
    hero.turn(b + 1.3, -1)
    hero.turn(b + 2.9, 1)
    s.cam((0, 40, 50, 1.14), (a, 160, 80, 1.28), (b, -40, 80, 1.28), (s.D, 20, 60, 1.18))

    # a pillar on the border
    s = f.shot(4, 4)
    a = s.at(1)
    s.add(sky("day"), sun(300, 170), drift(160, 1, 800, 10), far_hills([ROCK[0], ROCK[4]], 430, .35, 45), water(520, 130, depth=.7), meadow(640, "#e3d3a8", "#cfd6a2"))
    s.add(extra(pillar(330), 800, 806, 1.05))
    sheet = Node(None, 800, 810, kids=[Node("".join(P(f"M{q * 118} 0V-540", "none", INK, 11) + P(f"M{q * 118} 0V-540", "none", "#a8743f", 7) for q in (-1, 1)) + "".join(P(f"M-140 {-y}H140", "none", INK, 10) + P(f"M-140 {-y}H140", "none", "#c98f5a", 6) for y in (150, 300, 450)), size=1)])
    s.add(sheet.to(a - .9, .8, o=0))
    s.add(extra(P("M-60 0H60V-34H-60ZM-44 -34H50V-66H-44Z", "#e2cfae", INK, 1.8), 560, 836, 1.05))
    crew = [s.add(Person(x, y, c, None, "cap", b_, s=1, flip=q, hatc=h_)) for x, y, c, h_, b_, q in ((640, 826, "#8a5a3c", YELLOW, "#4a3626", 1), (960, 830, TEAL, RED, None, -1))]
    hammer = P("M0 30V-50", "none", INK, 8) + P("M0 30V-50", "none", "#a8743f", 5) + rect(-22, -64, 44, 20, "#8793a3", INK, 1.6)
    for i, w in enumerate(crew):
        w.front.hand.add(extra(hammer, r=80))
        w.front.hold(0, 60, -170, .01).shake(0, a - 1, 30, .5)
        w.walk(a - .8, 1.2, x=w.at["x"] + (-130 if i == 0 else -20), pace=.4)
        w.front.hold(a - .8, 34, -100, .4)
    hero = s.add(walks(330, 832))
    hero.front.hold(.3, 90, -190, .5).hold(1.8, 40, -110, .5)
    for i in range(2):
        r = s.add(Horse(1700 + i * 190, 800 + i * 34, .66, -1, ("#8a5a3c", "#2b2630")[i], (YELLOW, RED)[i], "#1b1420", robe=("#1b3a3a", PURPLE)[i], trousers=ORANGE, hat="cap", hatc=(ORANGE, YELLOW)[i], beard="#241914" if i else None))
        r.step(a - 1.8, 2.2, x=1180 + i * 190, period=.8)
        r.front.hold(a + .5, 90, -200, .3)
        r.rider.to(a + .5, .4, r=-6)
    s.cam((0, -80, 20, 1.08), (s.D, 80, 10, 1.14))

    # skins full of silver, and a broken bridge
    s = f.shot(5, 0, 1.36)
    a = s.at(1)
    s.add(sky("gold"), drift(170, 1, 300, 10), brown, meadow(560, "#e6dba0", "#c9c07a", depth=.7), water(700, 300, "#8fb0cf", "#5d7da3", depth=1))
    bank = lambda x0, x1: P(cr([(x0, 640), ((x0 + x1) / 2, 634), (x1, 640), (x1 + (26 if x1 < 900 else 0), 740), (x1, 900), (x0, 900)], True), lg("#cfe2b4", "#9dc08c"), INK, 1.8)
    s.add(Node(bank(-260, 560) + field(-200, 700, 520, 880, 80, .9), size=1), Node(P(cr([(1080, 640), (1400, 632), (1860, 640), (1860, 900), (1080, 900), (1056, 740)], True), lg("#cfe2b4", "#9dc08c"), INK, 1.8) + field(1120, 700, 1840, 880, 80, .9), size=1))
    stone = P("M520 660H780V690Q700 700 690 900H600Q590 760 520 740Z", "#e2c79a", INK, 2) + P("M1110 660H880V690Q950 700 960 900H1050Q1060 760 1110 740Z", "#e2c79a", INK, 2) + "".join(P(f"M{x} {y}h40", "none", "#b98f5a", 1.6) for x, y in ((560, 690), (610, 720), (620, 770), (980, 690), (990, 740), (1000, 800)))
    s.add(Node(stone, size=1))
    gap = [Node(P(f"M{778 + i * 35} 660H{814 + i * 35}V694H{778 + i * 35}Z", ("#f3e2c2", "#e2cfae")[i % 2], INK, 1.8), 0, -90, o=0, size=1.2) for i in range(3)]
    for i, g in enumerate(gap):
        s.add(g.to(.9 + i * .7, .1, o=1).to(1 + i * .7, .5, IN, y=0))
    for i, (x, q) in enumerate(((700, 1), (960, -1))):
        w = s.add(Person(x, 662, ("#8a5a3c", TEAL)[i], None, "cap", None, s=.8, flip=q, hatc=(YELLOW, RED)[i]))
        w.lean(.5, 16, .4)
        w.front.hold(.4, 76, -90, .4).shake(.9, 3.2, 22, .5).hold(3.3, 50, -220, .4)
        w.lean(3.2, 0, .4)
        w.walk(3.4, .9, x=1190 + i * 90, pace=.35)
    hero = s.add(rides(330, 740, False, s=.7))
    hero.front.hold(.3, 120, -170, .5)
    hero.step(a - .2, s.D - a + .2, x=900, y=666, period=.8)
    for i in range(2):
        e = s.add(war_elephant(-260 - i * 420, 690, cl=(RED, BLUE)[i], s=.84))
        e.hold.add(Node(skins(), 0, -24, size=1.2))
        e.walk(0, 3.2, x=60 - i * 400)
        e.walk(a, s.D - a, x=520 - i * 400, y=668)
    s.cam((0, -110, 40, 1.12), (s.D, 0, 30, 1.18))

    # widows, orphans and travellers
    s = f.shot(5, 1.36, 2)
    s.add(sky("day"), sun(1260, 180), spring, Node(more.house(-150, 650, 280, 210) + more.house(1130, 650, 250, 200), depth=.8, size=.9), meadow(640))
    hero = s.add(bahram(640, 828, s=1.18))
    bag = P(cr([(-22, 0), (-28, -30), (-10, -52), (12, -52), (28, -28), (22, 0)], True), "#8a2433", INK, 1.8) + P("M-14 -44H16", "none", GOLD, 5)
    hero.back.hand.add(Node(bag, 0, 34, size=1.5))
    for i, (n, x, y) in enumerate(((0, 850, 826), (3, 950, 830), (4, 1030, 836), (1, 1140, 822), (2, 1270, 828))):
        p = s.add(poor(x, y, n, flip=-1))
        p.front.hold(.2 + i * .3, 60, -126, .4)
        t = .5 + i * .6
        p.lean(t + .6, 12, .4)
        hero.front.hold(t, 100, -140, .25).hold(t + .3, 60, -112, .25)
        s.add(Node(coins(0, 0, 3).art, 770, 700, o=0, s=.9, size=1.6).to(t + .2, .05, o=1).to(t + .25, .45, x=x - 50, y=y - 130 * p.at["s"]).to(t + .9, .3, o=0))
    s.cam((0, 40, 70, 1.22), (s.D, 140, 80, 1.32))

    # forgiven, and seven years without taxes
    s = f.shot(5, 2, 4)
    a = s.at(1)
    s.add(*palace, rug(), seat(560, 746, "#1f6f78", s=1.26))
    hero = s.add(bahram(560, 698, s=1.22, seated=True, front=(56, -80), back=(-54, -72)))
    s.add(narsi(330, 806))
    for i, x in enumerate((960, 1100, 1240)):
        k = dict(s=1.06, flip=-1)
        down = s.add(noble(x, 822 + (i % 2) * 14, (0, 3, 2)[i], seated=True, front=(56, -90), back=(40, -86), **k))
        down.lean(0, 24, .01)
        up = later(noble(x, 816 + (i % 2) * 14, (0, 3, 2)[i], **k), 1.6 + i * .1, .25)
        s.add(up)
        down.hide(1.65 + i * .1, .25)
        up.front.hold(2 + i * .1, 20, -142, .5)
        up.nod(a + 1.6 + i * .1, 11, .4)
    hero.front.hold(.4, 100, -110, .5).hold(1.2, 96, -170, .5).hold(a, 80, -130, .5).shake(a + .5, s.D, 10, .6)
    hero.talk((a, s.D - .2))
    writer = s.add(Person(760, 836, "#fbf0dc", GREEN, "turban", "#4a3626", s=.98, seated=True, flip=-1, front=(66, -92), back=(40, -50), hatc=ORANGE))
    s.add(desk(650, 850, .92))
    writer.front.hand.add(pen())
    writer.front.shake(a, s.D, 11, .4)
    writer.head.to(a, .4, r=10)
    s.cam((0, 0, 60, 1.16), (a, -60, 60, 1.2), (s.D, -90, 80, 1.36))

    # to the teachers
    s = f.shot(5, 4, 5)
    s.add(*hall(560, a="#2f7a56", b="#c98f28", bg="#f7f0e2", arch=(800, 330, 420), windows=(250, 1350)), rug(860, 690, 860, 150, "#2b4fa0", "#7c1f2c"))
    wise = s.add(Person(520, 812, "#fbf0dc", TEAL, "turban", "#f7f3ea", s=1.16, seated=True, hatc=YELLOW, front=(70, -120)))
    s.add(desk(630, 842, 1))
    wise.front.shake(.2, s.D, 18, .7)
    wise.talk((.1, s.D - .3))
    for i in range(5):
        kid = s.add(Person(880 + (i % 3) * 130 + (i // 3) * 60, 790 + (i // 3) * 46, (RED, BLUE, YELLOW, GREEN, "#a8396b")[i], None, ("none", "cap", "none", "veil", "none")[i], None, i == 3, s=.72, seated=True, flip=-1, hatc=("#fbf0dc", ORANGE)[i % 2], front=(48, -80)))
        kid.front.hand.add(Node(P("M-24 -30H24V24H-24Z", "#a8743f", INK, 1.8) + P("M-14 -16q6 -6 12 0t12 0M-14 0q6 -6 12 0t12 0", "none", "#fffaf0", 2.4), 0, -8, size=1.6))
        aim(kid.front, kid.front.hand.kids[-1], .01, 0, .01)
        kid.head.swing("r", 5, 1, i * .3)
        kid.talk((.5 + i * .3, s.D - .2))
    s.cam((0, 40, 90, 1.24), (s.D, 60, 100, 1.34))

    # a silver coin for a narcissus
    s = f.shot(5, 5)
    m = s.D * .5
    s.add(sky("day"), sun(1280, 170, 1.1), drift(160, 1, 300, 12), spring, trees(("blossom", 120, 740, 380), ("cypress", 1500, 740, 360), ("blossom", 1360, 730, 330)), meadow(620, "#d5e6a8", "#9dbb74", step=66))
    s.add(Node("".join(episodes.narcissus(x, y, z) for x, y, z in ((250, 720, 1), (420, 700, .9), (1180, 716, 1), (1330, 760, 1.1), (980, 690, .8), (620, 694, .8))), size=1.3))
    hero = s.add(rides(-300, 760, False, s=.7))
    hero.step(0, m, x=520, period=.95)
    hero.step(m, s.D - m, x=1080, period=1.05)
    hero.front.hold(1.5, 60, -240, .5).shake(2, m, 12, .7)
    for i, x in enumerate((180, 330, 460, 1110, 1250, 1390)):
        p = s.add(merry(x + (-420 if x < 800 else 420), 812 + (i % 2) * 18, i, flip=1 if x < 800 else -1))
        p.walk(0, 1.8 + i * .08, x=x, pace=.32)
        dance(p, 2 + i * .1, s.D, i)
    buyer = s.add(merry(700, 836, 3, s=1.12))
    girl = s.add(merry(910, 836, 4, s=1.08, flip=-1))
    bloom = Node(episodes.narcissus(0, 12, 1.25), 0, 0, size=1.7)
    girl.front.hand.add(bloom)
    girl.front.hold(0, 40, -120, .01)
    aim(girl.front, bloom, .01, 0, .01)
    silver = Node(C(0, 0, 15, "#e6ebf2", INK, 1.8) + C(0, 0, 9, "none", "#8793a3", 2), 0, 2, size=1.8)
    buyer.front.hand.add(later(silver, m - 1, .2))
    buyer.front.hold(m - 1, 60, -190, .5).hold(m + .2, 92, -130, .6)
    buyer.talk((m - .8, m + .4))
    girl.front.hold(m + .3, 88, -132, .6)
    aim(girl.front, bloom, m + .3, 0, .6)
    silver.to(m + 1.1, .1, o=0)
    bloom.to(m + 1.1, .1, o=0)
    mine, hers = later(Node(bloom.art, 0, 0, size=1.7), m + 1.1, .1), later(Node(silver.art, 0, 2, size=1.8), m + 1.1, .1)
    buyer.front.hand.add(mine)
    girl.front.hand.add(hers)
    aim(buyer.front, mine, m + .2, 0, .1)
    buyer.front.hold(m + 1.5, 34, -176, .7)
    aim(buyer.front, mine, m + 1.5, 0, .7)
    buyer.head.to(m + 2, .5, r=9)
    girl.front.hold(m + 1.5, 50, -210, .6)
    s.add(petals(800, 200, 1500, 40))
    s.cam((0, 0, 40, 1.08), (m - 1, 0, 60, 1.2), (m + 3, 0, 100, 1.5), (s.D, 0, 50, 1.16))
    return f
