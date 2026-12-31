"""Purandokht and Azarmdokht, the two queens of Iran."""
import zlib
from cast import *
from ferdowsi_son import desk, pen, poet
from lonbak import CUP, coins, feast
from rostam_born import bed, quilt
from rostam_farrokhzad import yazdegerd
from sets import *
from shirin import lute_for
from shirin_end import pile
from stage import Film

WAVES, PLAITS, PLAIT, SMOOTH, CURLS = range(5)
BROWN = "#4a2c1c"


def woman(x, y, robe, coat=None, style=WAVES, hat="none", c="#c4382f", wear=5, **k):
    """A woman with the hair she shall have. wear, with hat="veil": what is in her hair (0 a band, 1 flowers, 2 a small cap, 3 a gold band, 4 a light cloth)."""
    base = int(c[1:], 16)
    for i in range(512):
        hatc = f"#{(base & 0xf8f8f8) | (i & 7) | (i >> 3 & 7) << 8 | (i >> 6 & 7) << 16:06x}"
        kind = zlib.crc32((robe + hatc).encode()) % 30
        if kind % 5 == style and (hat != "veil" or kind // 5 == wear):
            break
    return Person(x, y, robe, coat, hat, None, True, **{"hatc": hatc, "motif": "#fbf0dc", "step": 14, "s": 1.04, "front": (28, -108), "back": (-24, -104), **k})


def puran(x, y, crowned=True, **k):
    """Purandokht, with long smooth brown hair."""
    return woman(x, y, "#8f2a66", "#f0c25a", SMOOTH, "crown" if crowned else "none", **{"hair": BROWN, "s": 1.12, "front": (30, -110), "back": (-26, -106), "sash": "#6f86b8", **k})


def azarm(x, y, crowned=True, **k):
    """Azarmdokht, with dark curls."""
    return woman(x, y, "#2f7a56", "#c4382f", CURLS, "crown" if crowned else "none", **{"motif": "#f6dc8b", "s": 1.12, "front": (30, -110), "back": (-26, -106), "sash": "#fbf0dc", **k})


def ardashir(x, y, crowned=True, **k):
    """The young king."""
    return Person(x, y, "#3f8a9a", "#fbf0dc", "crown" if crowned else "none", None, **{"motif": "#c98f28", "s": .98, "front": (30, -108), "back": (-26, -104), **k})


def piruz(x, y, hat="helmet", **k):
    return Person(x, y, "#4a2436", "#5a5a34", hat, "#1b1118", **{"motif": "#b98f4a", "s": 1.14, "front": (32, -110), "back": (-28, -104), **k})


def goraz(x, y, hat="crown", **k):
    return Person(x, y, "#a8562a", "#3b2f3a", hat, "#7a3a1c", **{"hair": "#7a3a1c", "motif": "#e6bf73", "s": 1.18, **k})


def poor(x, y, n=0, **k):
    """Simple people in undyed clothes."""
    robe, hat, beard, cap = [("#8a7a5a", "cap", "#4a3626", "#a88a5a"), ("#a88a6a", "cap", "#d9d0c4", "#6a5a4a"), ("#7a6a55", "none", None, "#c9a06f")][n % 3]
    return Person(x, y, robe, None, hat, beard, **{"hatc": cap, "motif": None, "sash": "#5a4a3a", "front": (28, -108), "back": (-24, -104), **k})


def mother(x, y, **k):
    return woman(x, y, "#8a7458", "#a08a6a", WAVES, **{"motif": None, "sash": "#6f5f4a", "s": 1.06, **k})


def child(x, y, **k):
    return Person(x, y, "#7f8a6a", None, "none", None, **{"motif": None, "sash": "#6f5f4a", "s": .72, "front": (24, -108), "back": (-22, -104), **k})


def girl(x, y, **k):
    return woman(x, y, "#b07a5a", None, PLAITS, **{"motif": None, "sash": "#7a5a44", "s": .7, **k})


def loose_crown(x, y, s=1.2, **k):
    return Node(crown(0, 0, 1), x, y, s=s, size=2, **k)


def top_of(p):
    """Where a crown sits on a standing person."""
    return p.at["x"] + 3 * p.at["s"] * p.at["sx"], p.at["y"] + (p.top - 54) * p.at["s"]


def hop(c, t, x, y, dur=.8, high=90):
    """The crown jumps in an arc."""
    c.to(t, dur, LINEAR, x=x).to(t, dur / 2, OUT, y=min(c.now("y"), y) - high).to(t + dur / 2, dur / 2, IN, y=y)
    return c


def houses(*places):
    return Node("".join(more.house(*p) for p in places), depth=.8, size=.95)


def gold_rain(s, n, x, w, t0, t1, top=180, low=830):
    """Coins and jewels that fall and stay."""
    r = random.Random(n)
    kinds = [C(0, 0, 10, GOLD, INK, 1.4) + C(0, 0, 5, "none", "#a87a1c", 1.2)] + [P("M0 -12L10 0L0 12L-10 0Z", c, INK, 1.2) for c in ("#c4382f", "#2f7a56", "#2b4fa0")]
    for i in range(n):
        t, X = t0 + (t1 - t0) * i / n, x + r.uniform(-w, w)
        s.add(Node(kinds[i % 4], X, top + r.uniform(-30, 30), o=0, size=1.5).to(t, .05, o=1).to(t + .05, .75, IN, y=low + r.uniform(-14, 14), r=r.uniform(90, 300)))


def view(s, *views, floor=850):
    """The camera: x moves the view to the right. It goes down as far as needed to show the feet."""
    s.cam(*((t, x, max(y, floor - 450 - 397 / z), z) for t, x, y, z in views))


def memory(s=.72):
    """The young king in a thought."""
    return Node(None, 0, 112, kids=[ardashir(0, 0, s=s)])


def film():
    f = Film("queens", "#5a1f45")
    court = hall(560, a="#1f6f78", b="#c98f28", bg="#f3e2c2")
    court_night = hall(560, a="#1f6f78", b="#c98f28", bg="#f3e2c2", night=True)
    rose = hall(560, a="#a8396b", b="#2f7a56", bg="#f6e7cc")
    throne_ = lambda x=1080, c="#8a2433": seat(x, 742, c, s=1.16)

    # the crown goes from head to head
    s = f.shot(0, 0, 1)
    s.add(*court, rug(800, 660, 1100, 190))
    kings = [s.add(p) for p in (Person(470, 826, "#2b4fa0", "#c98f28", "none", "#b9ada0", hair="#b9ada0", motif="#f0d078", s=1.14), Person(800, 826, "#5a1f2b", "#5b7f8f", "none", None, s=1.1, motif="#e6c36a"), ardashir(1130, 826, False))]
    c = s.add(loose_crown(*top_of(kings[0])))
    for i, t in ((1, 1.9), (2, 3.7)):
        hop(c, t, *top_of(kings[i]))
        kings[i - 1].to(t + .5, 1, o=.0)
        kings[i].head.to(t, .4, r=-6).to(t + .8, .4, r=0)
    kings[2].front.hold(4.4, 24, -134, .6)
    view(s, (0, -150, 30, 1.26), (1.7, -80, 30, 1.26), (s.D, 150, 40, 1.32))

    # a young king who wants justice
    s = f.shot(0, 1, 2)
    s.add(*court, rug(), throne_())
    boy = s.add(ardashir(1080, 698, seated=True, flip=-1, front=(56, -80), back=(-44, -70)))
    man = s.add(piruz(1290, 812, flip=-1))
    men = [s.add(noble(x, 806 + (i % 2) * 22, n)) for i, (x, n) in enumerate(((330, 2), (470, 5), (620, 1)))]
    boy.talk((.2, s.D - .6))
    boy.front.hold(.3, 92, -124, .6)
    for i, m in enumerate(men):
        m.lean(1.6 + i * .2, 13, .5).lean(2.8 + i * .2, 0, .5)
    man.front.hold(1, 20, -136, .6)
    man.head.to(2.4, .6, r=8)
    view(s, (0, 0, 40, 1.14), (s.D, 90, 60, 1.32))

    # the feast
    s = f.shot(0, 2)
    s.add(*court_night, rug(), throne_(900))
    light = candle(1160, 720, 1.2)
    s.add(light, candle(560, 710, 1.1))
    boy = s.add(ardashir(900, 698, seated=True, flip=-1, front=(56, -96), back=(-44, -70)))
    boy.front.hand.add(Node(CUP, 0, 2, size=1.7).to(2.4, .3, o=0))
    s.add(feast(790, 836, True))
    m = s.D * .42
    player = s.add(lute_for(woman(330, 830, "#2b4fa0", None, PLAIT, "veil", "#e6bf73", 1, s=1)))
    player.front.shake(0, m, 13, .42)
    guest = s.add(noble(480, 836, 0))
    guest.front.hold(.2, 80, -140, .5)
    for i, p in enumerate((player, guest)):
        p.turn(m, -1)
        p.walk(m + .2, 2.2, x=-160 - i * 40)
    man = s.add(piruz(1400, 830, flip=-1))
    man.front.hold(m - .9, 100, -150, .5).hold(m + .5, 30, -108, .5)
    boy.head.to(m, .6, r=7)
    man.walk(m + .8, 1.7, x=1120)
    dark = m + 2
    light.kids[1].to(dark, .4, o=0)
    light.kids[0].to(dark, .4, o=0)
    s.wash("#080716", (0, .08), (m, .15), (dark, .35), (dark + 1, .93))
    fallen = s.add(loose_crown(860, 700, 1.3, o=0))
    fallen.to(dark + .3, .05, o=1).to(dark + .35, .7, IN, x=720, y=846, r=-105)
    s.add(Node(None, 720, 830, glow=[130, "#f9d98a55"], o=0).to(dark + .8, .5, o=1))
    view(s, (0, -50, 40, 1.14), (m, 30, 50, 1.2), (s.D, 0, 80, 1.42), floor=870)

    # a general from the border
    s = f.shot(1, 0, 1)
    s.add(sky("storm"), drift(170, 1.1, 300, 14, c="#c9cfdc", c2="#5d6478"), far_hills([ROCK[4], ROCK[2]], 430, .35, 5), meadow(650, "#d9d2a0", "#a9a870"))
    s.add(extra(more.castle(1090, 740, 460, 390, more.TE, more.YE, win=((1140, 590, 90, 140, ""), (1400, 590, 90, 140, ""))), size=.9, depth=.9))
    army = [s.add(knight(-200 - i * 135, 790 + i % 2 * 24, i, s=.56)) for i in range(4)]
    lead = s.add(Horse(20, 850, .8, col="#2b2630", cloth="#a8562a", robe="#3b2f3a", trousers="#a8562a", hat="helmet", beard="#7a3a1c", motif="#e6bf73"))
    for h in [*army, lead]:
        h.step(0, s.D, x=h.at["x"] + 800, period=.85)
    lead.front.hold(.6, 90, -170, .5)
    s.add(dustcloud(300, 850, 900))
    view(s, (0, -120, 50, 1.16), (s.D, 0, 50, 1.2), floor=870)

    # better a king for a little while
    s = f.shot(1, 1, 2)
    s.add(*court, rug(), throne_(860))
    man = s.add(goraz(860, 698, "none", seated=True, front=(40, -80), back=(-50, -70)))
    c = Node(crown(0, 0, 1.2), 2, -110, o=0, size=1.6)
    man.head.add(c)
    man.front.hold(.1, 30, -236, .6).hold(1.4, 84, -124, .6)
    man.back.hold(.1, -26, -236, .6).hold(1.4, -60, -80, .6)
    c.to(0, .1, o=1).to(.5, .7, IN, y=-48)
    man.talk((1.3, s.D - .3))
    man.front.shake(2.2, s.D - .4, 10, .8)
    men = [s.add(noble(x, 812 + (i % 2) * 20, n, flip=g)) for i, (x, n, g) in enumerate(((370, 2, 1), (510, 3, 1), (1190, 4, -1), (1330, 0, -1)))]
    for i, m in enumerate(men):
        m.head.to(2 + i * .3, .5, r=10)
    view(s, (0, 50, 40, 1.22), (s.D, 50, 90, 1.52), floor=800)

    # the treasure is thrown away
    s = f.shot(1, 2, 3)
    s.add(*court_night, rug(), candle(200, 700, 1.1), candle(1420, 700, 1.1))
    man = s.add(goraz(800, 806))
    heaps = [s.add(pile(x, 850, z)) for x, z in ((640, 1.15), (960, 1.15))]
    for i, h in enumerate(heaps):
        h.to(.6 + i * .5, s.D - 1.2, IN, sy=.16)
    folk = [s.add(noble(x, 826 + (i % 2) * 14, n, flip=g)) for i, (x, n, g) in enumerate(((330, 1, 1), (470, 5, 1), (1130, 3, -1), (1280, 2, -1)))]
    for i, p in enumerate(folk):
        p.front.hold(.2 + i * .1, 70, -190, .5)
        p.back.hold(.2 + i * .1, 40, -170, .5)
    k = 0
    t = .3
    while t < s.D - .7:
        g = 1 if k % 2 else -1
        (man.front if g > 0 else man.back).hold(t - .2, 60 * g, -220, .2).hold(t + .15, 90 * g, -160, .25)
        for j in range(3):
            s.add(coins(800 + 90 * g, 590, 3 + j % 2, o=0).to(t, .05, o=1).to(t + .02, .8, LINEAR, x=800 + g * (330 + 85 * j), r=200 * g).to(t + .02, .35, OUT, y=470 - 30 * j).to(t + .4, .5, IN, y=690 + 20 * j).to(t + .95, .15, o=0))
        t += .62
        k += 1
    view(s, (0, 0, 40, 1.14), (s.D, 0, 60, 1.26), floor=865)

    # the arrow
    s = f.shot(1, 3)
    s.add(sky("red"), drift(170, 1, 400, 10, c="#f0c0a0", c2="#8a3a3a"), far_hills([ROCK[4], ROCK[2]], 440, .35, 15), meadow(650, "#d9c890", "#a89a60"))
    back = [s.add(knight(x, 744 + (i % 2) * 12, i + 1, s=.4, flip=-1)) for i, x in enumerate((790, 920, 660))]
    a = s.D * .52
    man = s.add(Horse(1230, 850, .78, -1, col="#c9a27a", cloth="#8a2433", mane="#5a3a28", robe="#3b2f3a", trousers="#a8562a", hat="none", beard="#7a3a1c", motif="#e6bf73"))
    man.head.add(Node(crown(0, 0, 1.2), 3, -44, size=1.4).to(a + .36, .04, o=0))
    man.step(0, a, x=1160, period=1)
    archer = s.add(Horse(250, 850, .78, 1, col="#17131c", cloth="#2f7a56", robe="#2f7a86", trousers="#fbf0dc", hat="helmet", beard="#241914", motif="#f0d078"))
    archer.step(0, a - .6, x=420, period=1)
    b_ = bow(0, 0, 90, 1.05)
    archer.front.hand.add(b_)
    archer.front.hold(.2, 104, -150, .5)
    archer.back.hold(.4, 40, -150, .6).hold(a - .9, -6, -152, .6)
    b_.to(a, .05, o=0)
    s.add(arrow(a, 520, 560, 1700, 420, .55, stay=False))
    man.rear(a + .35, -20, .4, .4)
    man.head.to(a + .3, .3, r=-9)
    man.gallop(a + 1.5, max(.6, s.D - a - 1.5), x=1900)
    man.at["sx"] = -1
    man.to(a + 1.35, .15, sx=1)
    c = s.add(loose_crown(1157, 489, .94, o=0))
    c.to(a + .36, .04, o=1).to(a + .4, .4, OUT, y=400, x=1100, s=1.3).to(a + .8, .6, IN, y=812, x=990, r=-170)
    for i, h in enumerate(back):
        h.head.to(a + .5 + i * .1, .4, r=9)
    view(s, (0, -30, 50, 1.14), (a, 0, 50, 1.2), (s.D, 130, 70, 1.28), floor=870)

    # nobody finds a king's son
    s = f.shot(2, 0, 1)
    s.add(sky("day"), drift(160, 1, 300, 12), far_hills(None, 420, .35, 25), meadow(640, *SAND, step=92))
    s.add(houses((-60, 700, 230, 190), (1180, 700, 260, 210)), trees(("cypress", 1090, 720, 280), ("cypress", 260, 720, 250)))
    m = s.D * .42
    ride = s.add(Horse(-150, 850, .76, col="#8a5a3c", cloth="#2b4fa0", mane="#3b2016", robe="#d9762b", trousers="#1f6f78", hat="turban", beard="#241914"))
    ride.step(0, m, x=560, period=.85)
    ride.front.hold(m, 100, -160, .5).hold(s.D - 1.5, 80, -96, .6)
    ride.head.talk((m, m + 1.3))
    far = s.add(knight(1700, 740, 2, s=.42, flip=-1))
    far.step(0, s.D, x=1250, period=.8)
    old, small = s.add(poor(920, 836, 1, flip=-1, s=1.06)), s.add(child(1040, 846, flip=-1))
    n = m + 1.3
    for p, d in ((old, 0), (small, .25)):
        p.head.to(n + d, .25, r=-8).to(n + d + .25, .3, r=8).to(n + d + .55, .3, r=-8).to(n + d + .85, .3, r=0)
    old.front.hold(n, 66, -110, .5)
    old.back.hold(n, -62, -110, .5)
    s.add(thought(740, 335, memory(), t=m, s=.8).to(n + .8, .7, o=0))
    view(s, (0, -40, 40, 1.12), (s.D, -20, 60, 1.22), floor=870)

    # a king's daughter
    s = f.shot(2, 1, 2)
    s.add(sky("day"), sun(300, 170), far_hills(None, 420, .35, 35), meadow(640))
    s.add(trees(("blossom", 1150, 770, 460), ("cypress", 1420, 750, 360), ("cypress", 170, 750, 330)))
    lady_ = s.add(puran(1010, 826, False, flip=-1))
    maid = s.add(woman(1200, 820, "#1f6f78", None, PLAITS, "veil", "#f3a9c0", 1, flip=-1, s=1))
    lady_.front.hand.add(extra(flower(0, -8, 11, "#c4382f", "#f9d35c", 6) + P("M0 2V20", "none", "#3f7a4a", 2.6), 0, 0))
    lady_.front.hold(0, 40, -124, .01)
    men = [s.add(noble(-60 - i * 130, 812 + i * 14, n)) for i, n in enumerate((2, 0, 3))]
    for i, m in enumerate(men):
        m.walk(0, 1.7, x=700 - i * 130)
        m.lean(1.8 + i * .12, 17, .5).lean(3.3 + i * .1, 0, .5)
    lady_.head.to(1.6, .5, r=7)
    lady_.front.hold(2.2, 66, -120, .6)
    s.add(petals(800, 260, 1400, 22))
    view(s, (0, 0, 50, 1.22), (s.D, 80, 70, 1.4))

    # on the throne
    s = f.shot(2, 2)
    s.add(*court, rug(), throne_(800, "#1a3277"))
    s.add(Node(None, 800, 560, glow=[330, "#ffe9a055"]).swing("s", .05, 2.4))
    queen = s.add(puran(800, 698, False, seated=True, front=(44, -78), back=(-40, -70)))
    c = Node(crown(0, 0, 1.18), 2, -130, o=0, size=1.6)
    queen.head.add(c)
    c.to(.1, .3, o=1).to(.5, .9, IN, y=-48)
    men = [s.add(noble(x, 816 + (i % 2) * 18, n, flip=g)) for i, (x, n, g) in enumerate(((330, 2, 1), (480, 0, 1), (1120, 3, -1), (1270, 1, -1)))]
    for i, m in enumerate(men):
        m.front.hold(1.2 + i * .15, 70, -190, .4).shake(1.6, s.D, 16, .7)
        m.head.to(1.2 + i * .1, .4, r=-5)
    gold_rain(s, 60, 800, 330, 1, s.D - .8, 330, 838)
    queen.front.hold(1.9, 80, -112, .7)
    queen.back.hold(1.9, -72, -112, .7)
    view(s, (0, 0, 70, 1.46), (1.6, 0, 70, 1.4), (s.D, 0, 50, 1.2))

    # whoever is poor
    s = f.shot(3, 0, 1)
    s.add(*court, rug(560, 660, 860, 190, "#1a3277", "#7c1f2c"), throne_(330, "#1a3277"))
    queen = s.add(puran(640, 812, s=1.18))
    s.add(woman(170, 822, "#d9762b", None, PLAIT, "veil", "#e6bf73", 0, s=1))
    mum, kid = s.add(mother(1010, 836, flip=-1)), s.add(child(1120, 846, flip=-1))
    more_ = [s.add(p) for p in (poor(1250, 822, 1, flip=-1), woman(1380, 832, "#9a8468", None, PLAITS, flip=-1, motif=None, sash="#6f5f4a"))]
    queen.talk((.2, s.D - .4))
    queen.lean(.6, 7, .7)
    queen.front.hold(.3, 104, -128, .6)
    mum.front.hold(.6, 86, -118, .6)
    mum.back.hold(.8, 66, -108, .6)
    mum.head.to(1, .5, r=-6)
    kid.front.hold(1.6, 60, -190, .5)
    kid.head.to(1.4, .5, r=-10)
    for i in range(int((s.D - 1.2) / .22)):
        t = .9 + i * .22
        s.add(Node(C(0, 0, 10, GOLD, INK, 1.4) + C(0, 0, 5, "none", "#a87a1c", 1.2), 770 + (i % 3) * 9, 664, o=0, size=1.5).to(t, .04, o=1).to(t + .04, .5, IN, x=900 + i % 3 * 10, y=706).to(t + .56, .1, o=0))
    for i, p in enumerate(more_):
        p.front.hold(1.4 + i * .3, 34, -130, .5)
    view(s, (0, -80, 50, 1.2), (s.D, 60, 80, 1.42), floor=865)

    # may nobody be unhappy
    s = f.shot(3, 1, 2)
    s.add(sky("gold"), drift(170, 1, 300, 10), far_hills(None, 430, .35, 45), meadow(640, *SAND, step=80))
    s.add(houses((-160, 700, 260, 210), (190, 690, 220, 180), (1130, 690, 240, 190), (1430, 700, 260, 220)), trees(("blossom", 1080, 740, 330), ("cypress", 470, 720, 260)))
    queen = s.add(puran(640, 826))
    queen.walk(0, 1.4, x=740, pace=.5)
    queen.talk((.4, s.D - .3))
    sad = s.add(poor(1010, 830, 1, flip=-1, seated=True, s=1.1, front=(30, -110), back=(-36, -60)))
    sad.head.at["r"] = 14
    sad.head.to(2.6, .7, r=-6)
    queen.lean(1.7, 13, .7)
    queen.front.hold(1.7, 98, -112, .7)
    sad.front.hold(2.6, 86, -104, .7)
    small = s.add(girl(1150, 838, flip=-1))
    small.front.hold(1, 50, -120, .5)
    people = [s.add(p) for p in (mother(330, 822), child(440, 838), poor(210, 832, 0))]
    for i, p in enumerate(people):
        p.front.hold(1 + i * .3, 34, -136, .6)
    view(s, (0, -40, 50, 1.18), (s.D, 80, 80, 1.42))

    # justice for the young king
    s = f.shot(3, 2)
    s.add(*court, rug(), throne_(1080, "#1a3277"))
    queen = s.add(puran(1080, 698, seated=True, flip=-1, front=(56, -80), back=(-44, -70)))
    m = s.D * .5
    man = s.add(piruz(-60, 826, "none", front=(20, -92), back=(8, -90)))
    guards = [s.add(soldier(x, 818 + i * 18, i + 1, s=1.08)) for i, x in enumerate((-190, 70))]
    for p in (man, *guards):
        p.walk(0, 2, x=p.at["x"] + 640)
    for g in guards:
        g.front.hand.add(spear(230))
        g.front.hold(0, 44, -120, .01)
    man.head.to(2.1, .6, r=15)
    queen.talk((1.8, m + 1.2))
    queen.front.hold(1.8, 100, -120, .6).hold(m + 1.3, 40, -76, .7)
    s.add(thought(800, 335, memory(), t=1.6, s=.85))
    for i, p in enumerate((guards[0], man, guards[1])):
        p.turn(m + 1.2 + i * .1, -1)
        p.walk(m + 1.6 + i * .1, s.D - m - 1.6, x=-240 + i * 130)
    s.add(noble(1330, 822, 2, flip=-1), noble(1450, 830, 0, flip=-1))
    view(s, (0, -70, 50, 1.14), (m, 0, 50, 1.2), (s.D, 40, 70, 1.32))

    # no wind over the earth
    s = f.shot(4, 0, 1)
    s.add(sky("day"), sun(1230, 180), drift(170, 1, 300, 3), drift(230, .7, 1000, 3), far_hills(None, 420, .35, 55), meadow(560, "#d5e6b8", "#a9c894"))
    s.add(houses((880, 650, 200, 150), (1140, 660, 230, 170)), trees(("cypress", 820, 670, 230), ("blossom", 1420, 690, 280)))
    s.add(water(668, 74, speed=9), meadow(744, "#cfe2b4", "#9dc08c", 46))
    for i, (x, y, z, g) in enumerate(((250, 826, .95, 1), (400, 852, .9, -1), (1190, 836, .95, -1))):
        s.add(extra(more.goat(0, 0, 1, 1, "#c9a27a" if i == 1 else "#fbf6ea"), x, y, z, g).swing("r", 3, 2.3 + i * .3, i * .3))
    queen = s.add(puran(470, 830))
    queen.walk(0, s.D - 1.4, x=690, pace=.75)
    kids = [s.add(girl(590, 842)), s.add(child(350, 846))]
    for k in kids:
        k.walk(0, s.D - 1.4, x=k.at["x"] + 220, pace=.5)
    kids[0].front.hand.add(extra(flower(0, -8, 12, "#e58aa0", "#f9d35c", 6), 0, 0))
    kids[0].turn(s.D - 1.3, -1)
    kids[0].front.hold(s.D - 1.2, 50, -150, .5)
    mum = s.add(mother(1040, 830, flip=-1))
    mum.front.hold(.8, 74, -190, .6).shake(1.4, s.D, 14, .7)
    view(s, (0, -40, 40, 1.12), (s.D, 0, 60, 1.34), floor=865)

    # the queen is ill
    s = f.shot(4, 1, 1.68)
    s.add(*court_night, rug(800, 690, 1100, 170, "#1a3277", "#7a2a4a"))
    lamp = candle(1180, 730, 1.2)
    s.add(lamp)
    s.add(Node(P(cr([(-70, 26), (-74, -30), (-20, -50), (46, -40), (56, 26)], True), "#f0c25a", INK, 1.8), 640, 740, size=1.3), bed(860, 806, 560))
    ill = puran(0, 0, False, s=1.06, front=(30, -68), back=(-28, -68))
    ill.head.shut(2.4)
    s.add(lying(ill, 900, 752, -84), quilt(884, 780, 300, 104, "#1f6f78"))
    maid = s.add(woman(1170, 838, "#d9762b", None, PLAIT, "veil", "#e6bf73", 0, flip=-1, s=1.04))
    maid.front.hold(.4, 66, -110, .7).hold(2.6, 18, -138, .7)
    maid.head.to(.4, .7, r=12)
    doc = s.add(Person(420, 834, "#fbf0dc", "#2f7a86", "turban", "#f7f3ea", s=1.08))
    doc.front.hold(.2, 80, -120, .6).hold(2.4, 26, -110, .7)
    doc.head.to(2, .35, r=-6).to(2.35, .35, r=7).to(2.7, .35, r=-4).to(3.05, .5, r=12)
    lamp.kids[1].to(s.D - 1.6, 1.2, sy=.25)
    s.wash("#0b0a1e", (0, .06), (s.D - 1.8, .14), (s.D, .6))
    view(s, (0, 0, 60, 1.24), (s.D, 0, 90, 1.5))

    # a good name
    s = f.shot(4, 1.68)
    s.add(*court, rug(), throne_(800, "#1a3277"))
    s.add(Node(None, 800, 610, glow=[300, "#ffe9a077"]).swing("s", .06, 2.4))
    s.add(Node(P(cr([(-62, 6), (-54, -20), (0, -28), (54, -20), (62, 6), (0, 14)], True), "#8f2a66", INK, 1.6), 800, 706, size=1.4), loose_crown(800, 684, 1.7))
    blooms = ["#c4382f", "#e58aa0", "#f0c25a", "#fbf6ea", "#7a559c"]
    s.add(*[Node(flower(0, 0, 14, blooms[i % 5], "#f9d35c", 6), 640 + i * 46, 792 + (i % 3) * 14, size=1.4) for i in range(8)])
    folk = [s.add(p) for p in (mother(450, 830), poor(330, 818, 1), poor(1180, 826, 0, flip=-1), woman(1310, 832, "#9a8468", None, PLAITS, flip=-1, motif=None, sash="#6f5f4a"))]
    for i, p in enumerate(folk):
        p.head.at["r"] = 10
        p.front.hold(0, 22, -138, .01)
    kid = s.add(child(520, 846))
    kid.front.hand.add(extra(flower(0, -8, 13, "#c4382f", "#f9d35c", 6), 0, 0))
    kid.walk(0, 1.1, x=620, pace=.4)
    kid.lean(1.2, 16, .5)
    kid.front.hold(1.2, 76, -74, .5)
    view(s, (0, 0, 60, 1.24), (s.D, 0, 70, 1.4))

    # another princess
    s = f.shot(5, 0, 1)
    s.add(*rose, rug(800, 640, 900, 200, "#14504f", "#7c1f2c"), throne_(1120, "#14504f"))
    old = s.add(Person(1290, 816, "#2b4fa0", "#d9b27a", "turban", "#f7f3ea", s=1.1, flip=-1, hatc="#1f6f78"))
    queen = s.add(azarm(880, 822, False))
    queen.walk(0, 1.1, x=1010, pace=.5)
    queen.lean(1.2, 10, .4)
    old.walk(0, 1, x=1170, pace=.5)
    c = s.add(loose_crown(1090, 590, 1.3))
    old.front.hold(0, 72, -170, .01).hold(1.3, 88, -212, .7)
    old.back.hold(0, 58, -160, .01).hold(1.3, 80, -206, .7)
    c.at["x"] = 1210
    c.to(0, 1, LINEAR, x=1092).to(1.3, .8, x=1056, y=554)
    s.add(*[woman(x, 826 + i * 6, r_, None, h, "veil", c_, w, s=1) for i, (x, r_, h, c_, w) in enumerate(((560, "#a8396b", WAVES, "#f0c25a", 3), (690, "#d9a24a", PLAITS, "#1f6f78", 1)))])
    view(s, (0, 150, 60, 1.3), (s.D, 250, 70, 1.5))

    # a brick for a pillow
    s = f.shot(5, 1, 2)
    s.add(*rose, rug(800, 640, 900, 200, "#14504f", "#7c1f2c"), throne_(1120, "#14504f"))
    queen = s.add(azarm(1120, 698, seated=True, flip=-1, front=(56, -80), back=(-44, -70)))
    m = s.D * .45
    queen.talk((.2, m - .8), (m + .6, s.D - .3))
    queen.front.hold(.3, 96, -124, .6).hold(m - .4, 44, -84, .6).hold(m + .5, 90, -150, .6)
    sages = [s.add(Person(x, y, r_, c_, "turban", b_, s=1.1, hatc=h, seated=sit, front=(40, -80) if sit else (30, -110), back=(-36, -60) if sit else (-26, -104))) for x, y, r_, c_, b_, h, sit in ((300, 812, "#2b4fa0", "#d9b27a", "#f7f3ea", "#1f6f78", False), (440, 838, "#7a559c", None, "#8d8478", "#c4382f", True), (640, 846, "#8a5a3c", "#fbf0dc", "#241914", "#2f7a56", True))]
    sages[1].front.hold(1.4, 24, -92, .6)
    for i, p in enumerate(sages):
        p.nod(m + 1.6 + i * .3, 11)
    brick = rect(-74, 18, 104, 36, "#d79a5c", INK, 2) + P("M-74 18L-52 -2H52L30 18Z", "#e8b87c", INK, 2) + P("M30 18L52 -2V34L30 54Z", "#b0743c", INK, 2)
    s.add(thought(840, 270, Node(brick + G(crown(0, 0, 1.6), "translate(-2 2) rotate(-14)"), size=1.6), t=m, s=.95))
    view(s, (0, 60, 50, 1.24), (m, -60, 50, 1.16), (s.D, -30, 50, 1.24), floor=870)

    # four moons
    s = f.shot(5, 2, 3.4)
    s.add(sky("night"), twinkle(34), far_hills(more.NIGHT, 450, .35, 65), meadow(650, "#7fa58c", "#4f7d6c"))
    s.add(trees(("cypress", 240, 760, 380), ("blossom", 1220, 780, 440), ("cypress", 1450, 760, 340)))
    n = s.at(1)
    for i in range(4):
        t = .2 + i * (n - .3) / 4
        s.add(Node(None, 440 + i * 230, 250 - (30 if i in (1, 2) else 0), o=0, depth=.6, kids=[Node(None, glow=[110, "#c9d8ff55"]), Node(C(0, 0, 34, "#f6e7b0", GOLD, 2), size=1.4)]).to(t, .5, o=1))
    queen = s.add(azarm(760, 830))
    queen.head.at["r"] = -8
    old = s.add(poor(980, 836, 1, flip=-1))
    small = s.add(girl(1090, 846, flip=-1))
    queen.front.hold(n - .6, 86, -112, .7)
    old.front.hold(n - .4, 82, -112, .7)
    queen.head.to(n - .6, .6, r=5)
    queen.lean(n, 9, .7)
    small.front.hold(n, 50, -150, .5)
    s.add(petals(800, 260, 1400, 24))
    view(s, (0, 0, -10, 1.06), (n, 0, 20, 1.12), (s.D, 80, 90, 1.42), floor=865)

    # says the poet
    s = f.shot(5, 3.4)
    s.add(*hall(560, a="#1f6f78", b="#2b4fa0", bg="#f3e2c2", night=True))
    s.add(rug(800, 660, 1100, 210, "#1a3277", "#5a2a52"), candle(1050, 720, 1.1))
    man = s.add(poet(560, 830, s=1.26, seated=True, front=(104, -80), back=(-40, -60)))
    man.front.hand.add(pen())
    man.front.shake(0, s.D * .5, 8, .4).hold(s.D * .55, 70, -66, .7)
    man.head.at["r"] = 9
    man.head.to(s.D * .5, .8, r=-7)
    s.add(desk(760))
    vision = s.add(Node(None, 1130, 560, o=.95, kids=[Node(None, 0, -170, glow=[260, "#ffe9a066"]).swing("s", .06, 2.6), azarm(0, 0, s=1, flip=-1)]).swing("y", 6, 4))
    vision.to(s.D * .5, s.D * .45, o=0)
    s.add(Node(None, 1130, 440, dust=dict(n=26, box=[-110, -120, 110, 120], vy=-24, sway=20, life=2.6, size=[2, 5], colors=["#f3b6c2", "#fff3f0", "#ffe9a0"], shape="petal"), o=0).to(s.D * .4, 1, o=1))
    view(s, (0, 20, 30, 1.16), (s.D, 10, 60, 1.32), floor=870)

    # one month, and enemies on every side
    s = f.shot(6, 0, 1)
    s.add(sky("dusk"), drift(160, 1.1, 300, 12, c="#e8c0b0", c2="#7a4a6a"), far_hills([ROCK[4], ROCK[2]], 440, .35, 75), meadow(650, "#c9b98a", "#94885c"))
    king_ = s.add(Person(800, 412, "#5a5580", "#c9a24a", "crown", "#4a3626", s=.86, motif="#f0d078"))
    s.add(Node(more.castle(610, 740, 380, 330, more.TE, more.YE, win=((640, 610, 80, 120, ""), (880, 610, 80, 120, ""))), size=1.1))
    king_.turn(1.5, -1)
    king_.turn(2.9, 1)
    king_.front.hold(1.6, 20, -138, .6)
    king_.head.to(2.2, .6, r=9)
    for g in (1, -1):
        for i in range(3):
            x = 800 - g * (600 + i * 150)
            h = s.add(knight(x, 812 + (i % 2) * 34, i + (g < 0), s=.56, flip=g))
            h.front.hand.add(spear(200))
            h.front.hold(0, 90, -150, .01)
            h.step(0, s.D, x=x + g * 250, period=1)
        fl = s.add(flag(800 - g * 520, 800, 430, "#1b1836" if g > 0 else "#5a1a24", g, 120, g))
        fl.to(0, s.D, LINEAR, x=800 - g * 270)
    s.add(dustcloud(330, 850, 500), dustcloud(1270, 850, 500))
    s.wash("#1a0f2a", (0, 0), (s.D, .28))
    view(s, (0, 0, 20, 1.16), (s.D, 0, 30, 1.08))

    # the last crown
    s = f.shot(6, 1, 2.12)
    s.add(*court, rug(), throne_(800))
    man = s.add(yazdegerd(800, 698, True, seated=True, front=(50, -80), back=(-46, -70)))
    man.front.hold(.6, 86, -124, .6).hold(2.2, 50, -80, .7)
    for x, n, g in ((420, 1, 1), (560, 4, 1), (1060, 2, -1), (1200, 3, -1)):
        m = s.add(noble(x, 818, n, flip=g))
        m.lean(.7, 14, .5).lean(2, 0, .5)
    s.wash("#1a0f2a", (0, .05), (s.D, .3))
    view(s, (0, 0, 60, 1.3), (s.D, 0, 80, 1.5))

    # her wish
    s = f.shot(6, 2.12)
    s.add(sky("gold"), sun(1330, 210), drift(170, 1, 250, 8), far_hills(None, 430, .35, 85), meadow(640))
    s.add(houses((-160, 700, 260, 210), (120, 690, 220, 180), (1260, 690, 240, 190), (1520, 700, 260, 220)), trees(("blossom", 420, 740, 330), ("cypress", 1210, 730, 290)))
    vision = Node(None, 800, 500, o=0, kids=[Node(None, 0, -110, glow=[330, "#fff3b0aa"]).swing("s", .05, 2.6), puran(0, 0, s=1.16, front=(84, -120), back=(-80, -120)), Node(cloud(-90, 14, 1.2)), Node(cloud(100, 20, 1, -1))])
    s.add(vision.to(1, 1.6, o=.96).swing("y", 6, 4))
    folk = [s.add(p) for p in (poor(330, 806, 1, seated=True, front=(56, -78), back=(-36, -60)), mother(600, 800, seated=True, front=(60, -84), back=(-36, -60)), woman(1010, 802, "#9a8468", None, PLAITS, flip=-1, seated=True, motif=None, sash="#6f5f4a", front=(60, -84), back=(-36, -60)), poor(1290, 808, 0, flip=-1, seated=True, front=(56, -78), back=(-36, -60)))]
    for i, x in enumerate((700, 900)):
        s.add(feast(x, 838))
    kids = [s.add(child(190, 850)), s.add(girl(1440, 850, flip=-1))]
    kids[0].walk(.3, 1.6, x=450, pace=.4)
    kids[1].walk(.5, 1.6, x=1160, pace=.4)
    loaf = lambda: Node(P(cr([(-30, 0), (-16, -13), (16, -13), (30, 0), (0, 8)], True), "#e8b565", INK, 1.3) + P("M-14 -7l8 7M0 -9l8 9", "none", "#b0762f", 1.4), 0, 0, size=1.4)
    for i, k in enumerate(kids):
        k.front.hand.add(loaf())
        k.front.hold(2 + i * .2, 74, -112, .5)
    for i, p in enumerate(folk):
        p.front.hold(1.6 + i * .3, 78, -120, .6)
        p.head.to(3 + i * .2, .8, r=-9)
        p.talk((.4 + i * .5, 1.4 + i * .5))
    s.add(petals(800, 220, 1500, 40))
    view(s, (0, 0, 40, 1.15), (s.D, 0, 20, 1.08), floor=870)
    return f
