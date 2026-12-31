"""Zarir in golden armour, and his son Bastur."""
from cast import *
from sets import *
from stage import Film
from episodes import _flag, _mace
from alexander_wonders import coffin
from esfandiar import prince, rides, shah
from esfandiar_labours import arjasp
from manuchehr import aim, later
from rostam_born import quilt
from shirin import tears
from twelve import champion, foot, flying_spear

GOLDEN = {"col": "#b5532a", "cloth": "#2b4fa0", "mane": "#4a1f14"}  # Zarir's horse


def zarir(x, y, **k):
    return Person(x, y, "#dba93a", None, "crown", "#5a3a22", **{"s": 1.14, "motif": "#8a5a1c", "front": (34, -106), **k})


def zarir_rides(x, y, **k):
    return Horse(x, y, **{"s": .84, **GOLDEN, "robe": "#dba93a", "trousers": "#7c1f2c", "hat": "crown", "beard": "#5a3a22", "motif": "#8a5a1c", **k})


def dark_turban(p):
    p.head.art = p.head.art.replace("#fbf6ea", "#2a2233")
    return p


def sorcerer(x, y, **k):
    """Bidarafsh."""
    return dark_turban(Person(x, y, "#33304a", None, "turban", "#4a4a52", **{"s": 1.12, "skin": "#cbb9a0", "motif": "#8f88b5", "front": (34, -106), **k}))


def sorcerer_rides(x, y, **k):
    return dark_turban(Horse(x, y, **{"s": .82, "col": "#6f7788", "cloth": "#2a2233", "mane": "#2b3344", "robe": "#33304a", "trousers": "#5b6b3a", "hat": "turban", "beard": "#4a4a52", "motif": "#8f88b5", "skin": "#cbb9a0", **k}))


def bastur(x, y, **k):
    return Person(x, y, "#1f6f78", None, "diadem", None, **{"s": .94, "motif": "#f0d078", "sash": "#c4382f", "front": (32, -106), **k})


def bastur_rides(x, y, black=False, **k):
    coat = {"col": "#1d1a24", "cloth": "#d9762b", "mane": "#0f0c14"} if black else {"col": "#e9e2d6", "cloth": "#c4382f", "mane": "#b9ada0"}
    return Horse(x, y, **{"s": .74, **coat, "robe": "#1f6f78", "trousers": "#c4382f", "hat": "diadem", "motif": "#f0d078", **k})


def jamasp(x, y, **k):
    return Person(x, y, "#5d5580", "#8fa3b5", "turban", "#f7f3ea", **{"s": 1.1, "hatc": "#c98f28", **k})


def garami(x, y, **k):
    return Person(x, y, "#d9762b", "#1f6f78", "helmet", None, **{"s": 1.16, "front": (34, -106), **k})


def kaveh_flag(h=300, s=1, **k):
    """The banner of Kaveh; its pole stands on x, y."""
    return Node(_flag(0, 0, h), s=s, wave=[13, .9, 1.7, 0, 0, 0], size=1.2, **k)


def golden_mace(s=.8):
    return Node(_mace(0, 0, 0), s=s, size=1.3)


def lost(s, places, seed=0):
    """The fallen under their cloaks, with their helmets."""
    for i, (x, y) in enumerate(places):
        s.add(quilt(x, y, 210, 46, ("#8a5a3c", "#3f5a8a", "#7a559c", "#2f5a5a")[(i + seed) % 4]), Node(helmet(0, 0, 1), x + 138, y - 4, r=74 if i % 2 else 104, size=1.2))


def film():
    f = Film("zarir", "#1f5a6a")
    gold_hills = far_hills(None, 420, .35, 14)
    dust_land = lambda: [far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 4), meadow(640, "#d9cf9c", "#aaa06a")]

    # no more tribute
    s = f.shot(0, 0, .55)
    s.add(*hall(560, a="#2b4fa0", b="#c98f28"))
    s.add(rug(800, 620, 1000, 230), seat(1060, 742, "#2b4fa0", s=1.18))
    ruler = s.add(shah(1060, 698, flip=-1, seated=True))
    s.add(jamasp(1250, 806, flip=-1), zarir(1370, 830, flip=-1), prince(330, 812))
    envoy = s.add(Person(640, 832, "#7a559c", "#2a2233", "cap", "#1b1420", s=1.08, hatc="#5a2a52", front=(80, -130)))
    page = Node(more.scroll(0, 0), 0, 6, s=.6, size=1.3)
    envoy.front.hand.add(page)
    aim(envoy.front, page, 0, 0, .01)
    envoy.talk((.2, 1.5))
    ruler.talk((1.5, s.D))
    ruler.front.hold(1.4, 104, -140, .3).shake(1.7, 2.9, 20, .4)
    envoy.lean(1.8, -8, .4)
    envoy.front.hold(1.9, 30, -100, .4)
    envoy.turn(2.4, -1)
    envoy.walk(2.7, s.D - 2.6, x=470, pace=.36)
    s.cam((0, 40, 50, 1.16), (s.D, 80, 50, 1.26))

    # Arjasp marches
    s = f.shot(0, .55, 1)
    s.add(sky("red"), drift(170, 1, 300, 14), *dust_land())
    for i, x in enumerate((1080, 1290, 1500)):
        s.add(flag(x, 720, 260, ("#2a2233", "#d9762b", "#5a2a52")[i], -1, seed=i).to(0, s.D, LINEAR, x=x - 200))
    for i in range(6):
        h = s.add(champion(-1, i, 1000 + (i % 3) * 230 + i // 3 * 90, 742 + i // 3 * 36, s=.52))
        h.front.hand.add(spear(200))
        h.step(0, s.D, x=h.at["x"] - 260, period=.9)
    foe = s.add(Horse(1150, 850, .84, -1, "#2b2630", "#5a2a52", robe="#5a2a52", trousers="#2f5a3a", hat="crown", beard="#1b1420", motif="#d9a93a"))
    foe.step(0, s.D, x=640, period=.95)
    foe.front.hold(.3, 104, -210, .6)
    s.add(dustcloud(900, 830, 1300, n=30))
    s.cam((0, 120, 40, 1.14), (s.D, -40, 40, 1.2))

    # the man who reads the stars
    s = f.shot(0, 1)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#3a5fa0")), depth=.15, size=.3, o=0).to(1, 3, o=1), twinkle(44, o=0).to(2.5, 1.5, o=1), moonlight(1240, 170))
    s.add(far_hills(more.NIGHT, 400, .35, 25), water(560, 170), meadow(690, "#9dbb94", "#6b9678"))
    s.add(Node(more.tent(1420, 740, 1.05, "#c98f28", "#2b4fa0"), size=1))
    a, b, c, d = (s.at(i) for i in range(1, 5))
    s.add(seat(1010, 742, "#2b4fa0", s=1.12))
    ruler = s.add(shah(1010, 700, flip=-1, seated=True, s=1.14, front=(62, -96)))
    mace = golden_mace(.72)
    ruler.front.hand.add(mace)
    aim(ruler.front, mace, 0, 8, .01)
    wise = s.add(jamasp(180, 830))
    wise.walk(0, a - .6, x=690, pace=.5)
    wise.lean(a - .5, 14, .4).lean(a + .4, 0, .4)
    ruler.talk((.3, 2.4), (a, c - .2))
    ruler.back.hold(a, 40, -120, .5)
    wise.turn(b + .2, -1)
    wise.head.to(b + .3, .5, r=-10)
    wise.front.hold(b + .3, 60, -220, .5)
    wise.turn(c - .1, 1)
    wise.head.to(c, .6, r=11)
    wise.front.hold(c, 50, -130, .5)
    wise.talk((c, d - .3))
    m = c + (d - c) * .55
    brother = Node(None, 0, 60, s=.36, kids=[zarir_rides(0, 40)])
    s.add(thought(440, 270, brother, t=c + .3, s=.95))
    brother.to(m, 1, o=.12)
    ruler.head.to(m, .5, r=8)
    mace.to(d, .01, o=0)
    fall = later(Node(golden_mace(.82).art, 930, 660, s=.82, r=-10, size=1.3), d, .01)
    s.add(fall.to(d, .55, IN, y=800, r=-96).to(d + .55, .18, OUT, y=786).to(d + .73, .2, IN, y=802))
    ruler.front.hold(d + .3, 22, -120, .6)
    ruler.back.hold(d + .4, 2, -122, .6)
    ruler.head.to(d + .4, .6, r=17)
    ruler.head.shut(d + .6)
    ruler.lean(d + .5, 9, .7)
    tears(ruler, d + .8, s.D)
    wise.walk(d + 1, .9, x=790, pace=.4)
    wise.front.hold(d + 1.8, 74, -120, .5)
    s.cam((0, -40, 50, 1.14), (b, -20, 40, 1.18), (d, 30, 50, 1.24), (s.D, 100, 80, 1.5))

    # arrows like hail
    s = f.shot(1, 0, 2)
    s.add(sky("dawn"), sun(1260, 200), drift(170, 1, 500, 10), gold_hills, meadow(560, "#dcd59a", "#b3ab6c"))
    a = s.at(1)
    for side in (1, -1):
        for i, c in enumerate((("#c4382f", "#f0c25a"), ("#2a2233", "#d9762b"))[side < 0]):
            s.add(flag(1010 - side * (330 + i * 110), 640 + i * 20, 170, c, side, 80, i))
        for i in range(12):
            h = s.add(champion(side, i, 1010 - side * (460 - i % 4 * 96), 652 + i // 4 * 62, s=.34 + i // 4 * .04))
            h.front.hand.add(spear(200))
            h.step(.3, a - .3, x=h.at["x"] + side * 60, period=.8)
            h.rear(a + .9 + i * .17, -14, .3, .2)
    r = random.Random(4)
    for i in range(80):
        side, t = (1, -1)[i % 2], a - .5 + i * .05
        x = 1010 - side * r.uniform(120, 420)
        s.add(arrow(t, x, r.uniform(380, 520), x + side * r.uniform(330, 520), r.uniform(650, 800), .9, True, 34, .8))
    hill = P(cr([(-280, 520), (0, 500), (260, 512), (440, 560), (540, 680), (640, 800), (760, 1060), (-280, 1060)], True), lg("#cfe2b4", "#8fb47c"), INK, 1.8) + field(-240, 640, 470, 1000, 70, .95) + rocks([(420, 640), (520, 720), (610, 830), (700, 940)], 170, 84, None, 3)
    s.add(Node(hill, size=.9), seat(210, 640, "#2b4fa0", s=1))
    ruler = s.add(shah(210, 602, seated=True, s=1.02))
    wise = s.add(jamasp(390, 600, s=.94))
    guard = s.add(soldier(60, 610, 1, s=.94))
    guard.front.hand.add(spear(220))
    ruler.front.hold(1, 104, -130, .6).hold(a + .6, 44, -118, .5)
    ruler.head.to(a, .5, r=8)
    wise.head.to(.6, .5, r=8)
    wise.front.hold(a + .5, 18, -146, .5)
    s.cam((0, -150, 20, 1.2), (a, -20, 30, 1.1), (s.D, 0, 40, 1.14))

    # the banner of Kaveh
    s = f.shot(1, 2)
    s.add(sky("storm"), drift(170, 1.1, 300, 14, c="#c9ced9"), *dust_land())
    a = s.at(1)
    q = (s.D - a) / 3
    for side in (1, -1):
        for i in range(4):
            h = s.add(champion(side, i, 800 - side * (690 - i * 120), 712 + i % 2 * 16, s=.46))
            h.front.hand.add(blade(160))
            h.front.hold(.2 + i * .1, 70, -230, .3).shake(.6, s.D, 22, .7)
            h.step(0, s.D, x=h.at["x"] + side * 70)
    s.add(dustcloud(800, 780, 1300, n=40))
    carrier = s.add(foot(1, 1, 760, 826, s=1.06))
    down = s.add(kaveh_flag(300, x=810, y=812))
    carrier.lean(.3, -20, .5).hide(.7, .4)
    down.to(.4, .9, IN, r=84, y=796).to(1.3, .15, y=786).to(1.45, .15, IN, y=796)
    s.add(Node(None, 960, 820, o=0, dust=dict(n=26, box=[-190, -20, 190, 10], vy=-50, sway=24, life=1.2, size=[7, 20], colors=["#e8cfae99"])).to(1.2, .1, o=1).to(2.3, .5, o=0))
    man = s.add(garami(200, 830))
    man.walk(a - 1.6, 1.8, x=740, pace=.34)
    down.hide(a + .75, .1)
    man.lean(a + .2, 24, .4).lean(a + .8, 0, .5)
    man.front.hold(a + .2, 80, -40, .4).hold(a + .8, 62, -150, .5)
    held = kaveh_flag(300, .92, o=0)
    man.front.hand.add(held.to(a + .7, .08, o=1))
    aim(man.front, held, a + .2, 70, .4)
    aim(man.front, held, a + .8, 4, .6)
    foes = [s.add(foot(-1, i, 1500 + i * 130, 806 + i % 2 * 24, s=1.04)) for i in range(3)]
    for i, p in enumerate(foes):
        p.front.hand.add(blade(165))
        p.walk(a + .6 + i * .1, q, x=1010 + i * 130, pace=.34)
        p.front.hold(a + q + .3, 50, -230, .3)
    foes[0].front.hold(a + q + .9, 104, -150, .14, IN)
    # he loses his hand: it stays behind him, and the banner hangs from his teeth
    hit = a + q + 1
    s.add(flash(hit, .8))
    held.to(hit, .08, o=0)
    man.front.to(hit + .05, .1, o=0)
    man.hold.kids.insert(0, later(Arm(16, man.top + 26, "#1f6f78", hand=(-16, -92)), hit + .05, .1))
    teeth = kaveh_flag(300, .92, x=14, y=70, r=6)
    man.head.add(later(teeth, hit + .1, .1))
    man.lean(hit, -8, .2).lean(hit + .8, 5, .5)
    man.back.hold(hit + .5, -60, -190, .4)
    man.walk(hit + 1, max(.8, s.D - hit - 2.4), x=830, pace=.5)
    s.wash("#120c22", (0, 0), (s.D - 1.7, 0), (s.D - .3, .82), (s.D, .82))
    s.cam((0, 0, 50, 1.16), (a, -20, 60, 1.24), (hit, 20, 50, 1.26), (s.D, 40, 20, 1.42))

    # like fire in dry grass
    s = f.shot(2, 0, 1)
    s.add(sky("gold"), sun(1280, 180), drift(170, 1, 400, 14), gold_hills, meadow(640))
    grass = lambda n: "".join(P(cr([(x, 0), (x + 4, -50), (x + (x * 7) % 34 - 14, -96 - (x * 13) % 50)]), "none", ("#d9b24a", "#c98f28", "#e6c86a")[x % 3], 5) for x in range(0, n * 13, 13))
    s.add(Node(grass(140), L, 770, wave=[8, .4, 2, 0, 1, 1], size=.9))
    for i in range(5):
        h = s.add(champion(-1, i, 1000 + i * 150, 740 + i % 2 * 24, s=.54))
        h.to(.5 + i * .3, .3, sx=1)
        h.gallop(.8 + i * .3, 2.6, x=2100 + i * 60)
    hero = s.add(zarir_rides(-250, 850, s=.92))
    mace = golden_mace(.9)
    hero.front.hand.add(mace)
    hero.front.hold(0, 90, -236, .01)
    aim(hero.front, mace, 0, 30, .01)
    hero.gallop(0, s.D + .3, x=1250)
    hero.front.shake(.4, s.D, 26, .8)
    s.add(Node(None, -250, 700, dust=dict(n=50, box=[-190, -140, 60, 130], vx=-130, vy=-40, sway=18, life=1.2, size=[2, 6], colors=["#f9d35c", "#f08a2c", "#fff0b0"])).to(0, s.D + .3, LINEAR, x=1250))
    s.add(Node(None, -250, 700, glow=[330, "#ffe08a66"]).to(0, s.D + .3, LINEAR, x=1250))
    s.cam((0, -190, 60, 1.24), (s.D, 170, 50, 1.2))

    # who will go against him?
    s = f.shot(2, 1, 5)
    s.add(sky("dusk"), drift(170, 1, 900, 10), *dust_land())
    s.add(Node(more.tent(300, 770, 1.2, "#5a2a52", "#2f5a3a"), size=1), flag(560, 750, 300, "#2a2233"))
    a, b, c = (s.at(i) for i in range(1, 4))
    lord = s.add(arjasp(600, 832, s=1.18))
    men = [s.add(foot(-1, i, 1010 + i * 118, 808 + i % 2 * 20, s=1.02)) for i in range(4)]
    lord.talk((.1, a + .6), (b, b + 1.2), (b + 1.5, c - .5))
    lord.front.hold(.1, 96, -170, .4).hold(a, 60, -230, .4).hold(b, 100, -150, .35).hold(b + 1.4, 70, -224, .4).hold(c + .2, 40, -110, .5)
    for i, p in enumerate(men):
        t = .7 + i * .45
        p.head.to(t, .4, r=15)
        p.walk(t + .7, .6, x=p.at["x"] + 40, pace=.3)
        if i % 2:
            p.turn(b + .4 + i * .2, 1)
    old = s.add(sorcerer(1640, 846, flip=-1, front=(24, -120), back=(14, -116)))
    old.walk(c - .7, 3, x=820, pace=.46)
    old.lean(c + 2.4, 18, .5).lean(c + 3.6, 6, .5)
    lance = spear(230)
    lord.back.hand.add(later(lance, c + .6, .2))
    s.nodes.remove(old)
    s.add(old)
    given = spear(230)
    old.front.hand.add(later(given, c + 3.1, .1))
    lance.to(c + 3.1, .1, o=0)
    lord.back.hold(c + 2.4, 66, -130, .5)
    aim(lord.back, lance, c + 2.4, 0, .5)
    old.front.hold(c + 2.5, 72, -126, .5)
    aim(old.front, given, c + 2.5, 0, .5)
    s.cam((0, -60, 50, 1.18), (c, 0, 50, 1.18), (s.D, -60, 60, 1.38))

    # from behind the rocks
    s = f.shot(2, 5)
    s.add(sky("day"), sun(1300, 180), drift(170, 1, 500, 12), far_hills(None, 420, .35, 25), meadow(620))
    s.add(trees(("cypress", 1430, 740, 330)))
    a = s.at(1)
    low = sorcerer_rides(330, 850, s=.8)
    s.add(low)
    lance = spear(260)
    low.front.hand.add(lance)
    low.front.hold(0, 80, -140, .01)
    aim(low.front, lance, 0, 72, .01)
    low.rider.to(.3, .8, r=9)
    low.rider.to(1.4, .6, r=0)
    low.step(.2, 1.6, x=300)
    low.rider.to(a, .6, y=-10)
    r = random.Random(8)
    s.add(Node(rocks([(L, 690), (60, 650), (260, 700), (420, 690), (560, 760), (640, 830)], 280, 116, None, 4), size=1))
    hero = s.add(zarir_rides(1720, 800, flip=-1, s=.78))
    mace = golden_mace(.9)
    hero.front.hand.add(mace)
    hero.front.hold(0, 90, -220, .01)
    aim(hero.front, mace, 0, 24, .01)
    t = a + (s.D - a) * .38
    hero.gallop(0, t - .1, x=1130)
    low.rider.to(t - 1, .4, r=-12)
    low.front.hold(t - 1, 30, -226, .4)
    aim(low.front, lance, t - 1, 86, .4)
    low.rider.to(t - .42, .16, IN, r=12)
    low.front.hold(t - .42, 108, -190, .16, IN)
    lance.to(t - .36, .03, o=0)
    s.add(flying_spear(t - .36, 420, 510, 1090, 520, .4))
    s.add(flash(t + .05, .5, "#d9a6ff"))
    mace.to(t + .1, .1, o=0)
    hero.rear(t, -16, .3, .3)
    hero.rider.to(t + .1, .75, IN, r=-66, y=70, x=-90).to(t + .84, .02, o=0)
    s.add(later(lying(zarir(0, 0, s=1.06, front=(56, -70), back=(-52, -80)), 1130, 778, 88), t + .82, .06))
    s.add(Node(crown(0, 0, 1.2), 1300, 560, o=0, size=1.6).to(t + .5, .05, o=1).to(t + .5, .6, IN, y=800, x=1060, r=-160))
    hero.to(t + 1.4, .3, sx=1)
    hero.gallop(t + 1.6, 2.6, x=2200)
    s.wash("#120c22", (0, 0), (t + 1.2, 0), (t + 2.4, .5), (s.D, .5))
    s.cam((0, -130, 60, 1.22), (a, -90, 60, 1.22), (t, 60, 50, 1.14), (s.D, 130, 70, 1.3))

    # my shining moon
    s = f.shot(3, 0, 3)
    s.add(sky("dusk"), moonlight(1230, 170), far_hills([ROCK[4], ROCK[2]], 430, .35, 5), meadow(630, "#c9c68c", "#94955f"))
    s.add(Node(more.banner(0, 0, 230, "#2a2233"), 1420, 760, r=12, size=1.2))
    lost(s, ((180, 716), (560, 700), (1330, 712)))
    s.add(Node(more.spear(0, 0, 170, 0), 400, 720, r=-14, size=1.2), Node(more.spear(0, 0, 170, 0), 1230, 720, r=20, size=1.2))
    a, b = s.at(1), s.at(2)
    dead = zarir(0, 0, s=1.1, front=(30, -80), back=(-30, -84))
    dead.head.shut(0)
    s.add(Node(None, 1050, 800, glow=[260, "#ffe9a066"]), lying(dead, 1200, 776, -88), Node(crown(0, 0, 1.2), 1290, 784, r=20, size=1.6))
    horse = s.add(bastur_rides(-280, 846))
    m = b - 2
    horse.gallop(0, a + .4, x=300)
    horse.step(a + .4, m - a - .5, x=640)
    horse.head.to(a + .4, .3, r=-8).to(a + 1.2, .3, r=9).to(a + 2, .3, r=-6).to(m - .4, .3, r=7)
    horse.front.hold(a + .5, 60, -200, .4).hold(a + 1.6, 100, -104, .5)
    horse.rider.to(m, .15, o=0)
    boy = s.add(later(bastur(740, 832), m, .15))
    boy.walk(m + .1, .7, x=800, pace=.24)
    kneel = s.add(later(bastur(860, 812, seated=True, front=(70, -60), back=(54, -56)), b - .9, .2))
    boy.hide(b - .85, .2)
    kneel.lean(b - .6, 22, .6)
    kneel.talk((b, s.D - .6))
    kneel.head.to(b, .5, r=8)
    kneel.front.hold(b + .4, 100, -46, .6).hold(b + 3, 20, -146, .7)
    kneel.head.to(b + 3.4, .6, r=17)
    tears(kneel, b - .2, s.D)
    s.cam((0, -150, 50, 1.16), (m, -40, 50, 1.2), (s.D, 120, 70, 1.5))

    # the black horse
    s = f.shot(3, 3)
    s.add(sky("gold"), drift(170, 1, 900, 10), far_hills([ROCK[4], ROCK[2]], 440, .35, 25), meadow(640))
    s.add(Node(more.tent(1400, 760, 1.2, "#c98f28", "#2b4fa0"), size=1), kaveh_flag(330, x=1130, y=750, sx=-1))
    m = s.D * .42
    dark = s.add(Horse(1560, 846, .8, -1, "#1d1a24", "#d9762b"))
    groom = s.add(jamasp(1420, 836, flip=-1, front=(40, -120)))
    ruler = s.add(shah(1010, 832, flip=-1, front=(34, -106), back=(-30, -104)))
    boy = s.add(bastur(120, 836))
    boy.walk(0, 1.4, x=600, pace=.32)
    boy.talk((1.4, m))
    boy.front.hold(1.4, 70, -150, .4)
    tears(boy, 1, m)
    ruler.walk(m - .8, .7, x=850, pace=.34)
    ruler.front.hold(m - .3, 92, -160, .5)
    ruler.talk((m, m + 1.8))
    ruler.head.to(m, .5, r=8)
    groom.walk(m - 1.2, 2, x=1040, pace=.4)
    dark.step(m - 1.2, 2, x=1230)
    ruler.back.hold(m + 1, -78, -140, .5)
    boy.lean(m + 1.6, 14, .4).lean(m + 2.4, 0, .4)
    boy.front.hold(m + 1.4, 34, -118, .5)
    s.cam((0, -80, 50, 1.18), (s.D, 70, 60, 1.3))

    # where is Bidarafsh?
    s = f.shot(4, 0, 3)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 700, 12), gold_hills, meadow(640, "#dcd59a", "#b3ab6c"))
    s.add(flag(1400, 740, 280, "#2a2233", -1), flag(1250, 720, 260, "#5a2a52", -1, seed=2))
    line = [s.add(foot(-1, i, 1040 + i * 112, 786 + i % 2 * 20, s=.94)) for i in range(4)]
    boy = s.add(bastur_rides(-260, 850, True, s=.82))
    sword = blade(0, 1)
    boy.front.hand.add(sword)
    boy.front.hold(0, 90, -210, .01)
    aim(boy.front, sword, 0, 30, .01)
    boy.gallop(0, 1.4, x=620, ease=OUT)
    boy.rear(1.5, -22, .4, .5)
    boy.head.talk((.3, 2.4), (s.at(2), s.D - .1))
    boy.front.hold(s.at(2), 104, -180, .4)
    aim(boy.front, sword, s.at(2), 80, .4)
    for i, p in enumerate(line):
        p.lean(1.6 + i * .1, -10, .4)
        p.walk(2.4 + i * .1, .8, x=p.at["x"] + 90, pace=.3)
    s.cam((0, -110, 50, 1.18), (s.D, 20, 30, 1.3))

    # Esfandiar
    s = f.shot(4, 3, 6)
    s.add(sky("storm"), drift(170, 1.1, 300, 14, c="#c9ced9"), *dust_land(), dustcloud(800, 760, 1400, n=30))
    a, b = s.at(1), s.at(2)
    boy = s.add(bastur_rides(560, 836, True, s=.8))
    old = s.add(sorcerer_rides(1800, 836, flip=-1, s=.82, **GOLDEN))
    knife = Node(scenes.sword(0, 0, 0, .8).replace("#dfe7ee", "#a9d06a"), size=1.4, kids=[Node(None, 0, -60, glow=[60, "#a9e05a66"])])
    old.front.hand.add(knife)
    old.front.hold(0, 90, -190, .01)
    aim(old.front, knife, 0, 26, .01)
    old.step(0, a - .4, x=1010, period=.9)
    sword = blade(0, 1)
    boy.front.hand.add(sword)
    boy.front.hold(0, 84, -170, .01)
    aim(boy.front, sword, 0, 40, .01)
    for i in range(3):
        t = a - .2 + i * .8
        up, dn = (boy, old) if i % 2 else (old, boy)
        up.front.hold(t, 70, -236, .3).hold(t + .35, 104, -170, .15, IN)
        dn.front.hold(t + .1, 88, -220, .3)
        s.add(Node(None, 785, 470, o=0, dust=dict(n=16, box=[-6, -6, 6, 6], vy=-50, sway=60, life=.4, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t + .45, .04, o=1).to(t + .62, .2, o=0))
        up.rear(t, -9, .3, .05)
    hero = s.add(rides(-420, 850, s=.86))
    sword = blade(0, 1.1)
    hero.front.hand.add(sword)
    hero.front.hold(0, 84, -220, .01)
    aim(hero.front, sword, 0, 24, .01)
    hero.gallop(a + .8, b - a - .4, x=520, ease=OUT)
    boy.step(a + 2.3, 1, x=300, y=800)
    old.step(a + 2.5, .8, x=1060)
    t = b + .4
    old.front.hold(t - .3, 60, -240, .25).hold(t, 108, -190, .12, IN)
    knife.to(t + .06, .03, o=0)
    s.add(later(Node(knife.art, 860, 470, size=1.4), t + .06, .03).to(t + .1, .6, LINEAR, x=330, y=330, r=-620).to(t + .7, .1, o=0))
    hero.rider.to(t + .05, .2, r=16).to(t + .8, .4, r=0)
    hit = t + 1.6
    hero.gallop(t + .9, .7, x=690)
    hero.front.hold(hit - .3, 60, -244, .25).hold(hit, 106, -160, .14, IN)
    aim(hero.front, sword, hit, 78, .14)
    s.add(flash(hit + .1, .8))
    old.rider.to(hit + .15, .7, IN, r=-60, y=60, x=-80).to(hit + .8, .05, o=0)
    s.add(later(quilt(1250, 806, 230, 52, "#33304a"), hit + .8, .15))
    old.rear(hit + .1, -14, .3, .2)
    hero.front.hold(hit + 1, 50, -100, .5)
    aim(hero.front, sword, hit + 1, 120, .5)
    s.cam((0, 60, 50, 1.16), (a, 0, 40, 1.2), (b, -60, 40, 1.14), (s.D, 0, 40, 1.24))

    # it is enough
    s = f.shot(4, 6)
    s.add(sky("dusk"), sun(1250, 230, .9), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 440, .35, 18), meadow(620, *SAND, step=120))
    a, b = s.at(1), s.at(2)
    foe = s.add(Horse(980, 720, .5, 1, "#2b2630", "#5a2a52", robe="#5a2a52", trousers="#2f5a3a", hat="crown", beard="#1b1420", motif="#d9a93a", depth=.8))
    foe.gallop(0, a + 2.6, x=1800, y=640, s=.24)
    for i in range(3):
        h = s.add(champion(1, i, 830 - i * 110, 716, s=.42, depth=.8, robe=("#7a559c", "#3f5a8a", "#2f5a5a")[i], cloth="#5a2a52"))
        h.gallop(0, a + 3, x=1700 - i * 70, y=650, s=.22)
    s.add(Node(None, 940, 720, depth=.8, dust=dict(n=30, box=[-190, -10, 100, 8], vx=-50, vy=-26, sway=14, life=1.4, size=[6, 16], colors=["#e8cfae88"])).to(0, a + 2.6, LINEAR, x=1700, y=650).to(a + 2, 1, o=0))
    hero = s.add(rides(280, 850, s=.86))
    hero.step(.1, a - .2, x=520)
    hero.head.talk((a, s.D - 1))
    hero.front.hold(a, 108, -214, .5).hold(b, 96, -176, .6)
    men = [s.add(foot(1, i, 40 + i * 104, 806 + i % 2 * 22, s=.98)) for i in range(3)]
    for i, p in enumerate(men):
        p.front.hand.add(blade(0))
        aim(p.front, p.front.hand.kids[0], 0, 20, .01)
        p.front.hold(a + 1 + i * .3, 30, -76, .6)
        aim(p.front, p.front.hand.kids[0], a + 1 + i * .3, 160, .6)
    for i in range(3):
        x, t = 1010 + i * 145, a + .4 + i * .3
        p = s.add(foot(-1, i, x + 520, 812 + i % 2 * 20, s=1))
        p.walk(t - 1.6, 1.6, x=x, pace=.4)
        low = s.add(later(foot(-1, i, x, 826 + i % 2 * 12, s=1, seated=True, front=(44, -130), back=(34, -126)), t + .1, .25))
        p.hide(t + .1, .25)
        low.lean(t + .4, 16, .6).lean(b + 1 + i * .3, 0, .8)
        s.add(Node(scenes.bow(0, 0, 1, 0, 24, 80), x - 66, 700, r=80, s=.8, size=1.2, o=0).to(t, .05, o=1).to(t, .5, IN, y=812))
    s.cam((0, 40, 40, 1.12), (a, 0, 40, 1.16), (s.D, -20, 40, 1.34))

    # lamp of the world
    s = f.shot(5)
    s.add(sky("dawn"), sun(330, 250, .9).to(0, 10, y=190), drift(170, 1, 800, 8), far_hills([ROCK[4], ROCK[0]], 440, .35, 5), meadow(630, "#d5d6a0", "#a3a56c"))
    s.add(kaveh_flag(320, x=1330, y=750, sx=-1))
    a, b = s.at(1), s.at(2)
    lost(s, ((150, 712), (1130, 706)), 1)
    m = a + (b - a) * .55
    dead = zarir(0, 0, s=1.1, front=(30, -80), back=(-30, -84))
    dead.head.shut(0)
    body_ = s.add(lying(dead, 930, 776, -88).hide(m, .6))
    ruler = s.add(shah(-60, 826, s=1.14, front=(34, -106), back=(-30, -104)))
    ruler.walk(0, a - 1.2, x=470, pace=.56)
    ruler.head.to(.6, .5, r=8)
    ruler.hide(a - .9, .25)
    kneel = s.add(later(shah(530, 814, s=1.14, seated=True, front=(60, -70), back=(40, -60)), a - .95, .2))
    kneel.lean(a - .7, 22, .5)
    kneel.front.hold(a - .2, 92, -46, .4).shake(a + .3, m - .2, 14, .9)
    kneel.back.hold(a - .2, 70, -40, .4)
    tears(kneel, a, s.D)
    box = s.add(later(coffin(1.35), m + .2, .8))
    box.at.update(x=840, y=794)
    s.add(later(candle(620, 832, .7), m + .5), later(candle(1050, 832, .7), m + .5))
    s.add(later(Node(None, 830, 730, glow=[320, "#ffe9a077"]), m + .3, 1))
    s.add(later(Node(crown(0, 0, 1.3), 830, 678, size=1.7), m + .9, .5))
    kneel.lean(m, 8, .6)
    kneel.front.hold(m + .3, 96, -96, .7)
    kneel.back.hold(m + .3, 40, -80, .6)
    kneel.head.to(b, .5, r=9)
    kneel.talk((b, s.D - 2))
    boy = s.add(bastur(1560, 836, flip=-1, front=(18, -128), back=(10, -122)))
    boy.walk(m - .6, 2.4, x=1160, pace=.5)
    boy.head.to(m + 1.8, .6, r=14)
    s.add(petals(800, 330, 1400, 24, o=0).to(b, 1.4, o=1))
    s.cam((0, -140, 50, 1.2), (a, -90, 60, 1.38), (m, -40, 60, 1.36), (s.D, 20, 60, 1.28))
    return f
