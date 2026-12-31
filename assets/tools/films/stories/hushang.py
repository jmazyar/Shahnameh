"""Hushang and the fire inside the stone."""
from cast import *
from sets import *
from stage import Film
from bahram_dragon import axe, hidden
from keyumars import heights, rock_seat
from khosrow_child import fur
from mazdak import bread
from ruzbeh import PLOUGH, farmer, ox
from shirin import cup

SKIN = "#f6d9bd"


def hushang(x, y, **k):
    """The king; old=True: after forty years."""
    hair = "#d9d3cc" if k.pop("old", False) else "#241914"
    return Person(x, y, "#8a2433", "#c98f28", k.pop("hat", "crown"), hair, **{"hair": hair, "motif": "#f0d078", "s": 1.16, "front": (34, -108), "back": (-28, -102), **k})


def leaves(seated=False):
    """Clothes made of leaves."""
    o, high = "", 138 if seated else 184
    for r in range(int(high / 17)):
        y = -high + 6 + r * 17
        w = 27 + max(0, y + (70 if seated else 110)) * (.42 if seated else .2)
        for i in range(5):
            x = (i - 2 + (r % 2) * .5 - .25) * w / 2.1
            o += P(f"M{x:.1f} {y}q-13 13 0 {29 + (i * 7 + r) % 6}q13 -16 0 -{29 + (i * 7 + r) % 6}Z", ("#7fae4f", "#5f9440", "#a3bf5c", "#c2a24a")[(i * 3 + r * 5) % 4], "#2f5a2a", 1.1) + P(f"M{x:.1f} {y + 4}v18", "none", "#2f5a2a", .8)
    return o


def leafy(x, y, n=0, **k):
    """People of that time, in clothes of leaves."""
    hat, beard, hair = (("none", "#241914", "#241914"), ("veil", None, "#241914"), ("none", None, "#4a3626"), ("veil", None, "#4a3626"), ("none", "#d9d3cc", "#d9d3cc"))[n % 5]
    p = Person(x, y, SKIN, None, hat, beard, hat == "veil", **{"hair": hair, "hatc": ("#8fae5c", "#c2a24a")[n // 3 % 2], "motif": "#e8c4a4", "front": (28, -108), "back": (-24, -104), "s": 1.02, **k})
    p.hold.kids.insert(2, Node(leaves(p.seated), size=1.2))
    return p


def warm(x, y, n=0, **k):
    """A farmer in a coat of fur."""
    p = farmer(x, y, n, **k)
    p.hold.kids.insert(2, coat(n))
    return p


def coat(n=0, **k):
    """A fur coat: fox, squirrel or sable."""
    c, dark, light = (("#d9833f", "#8a4a1e", "#f6d9b0"), ("#a9a3a0", "#6d6762", "#efeae4"), ("#6b4a34", "#3b2618", "#a98a6a"))[n % 3]
    art = fur([(-36, -170), (-14, -186), (16, -186), (36, -170), (33, -106), (44, -40), (4, -26), (-42, -40), (-33, -106)])
    return Node(art.replace("#c9a06f", c).replace("#7a5230", dark).replace("#f3e2c2", light), size=1.3, **k)


def black_snake(x, y, s=1, flip=-1, **k):
    d = Dragon(x, y, s, flip, "#2a2233", "#6b5f78", w=52, **k)
    d.head.art = d.head.art.replace("#f9d35c", "#e2382f")
    d.head.add(Node(None, 22, -18, glow=[24, "#ff3a2ecc"]).swing("s", .12, .7))
    return d


def smoke(x, y, w=60, vx=-120, n=60, **k):
    return Node(None, x, y, dust=dict(n=n, box=[-w, -30, w, 30], vx=vx, vy=-70, sway=44, life=2.6, size=[16, 54], colors=["#2a223388", "#4a406077", "#1b182299"]), **k)


def stone(s=1, **k):
    return Node(lump(0, 14, 46, 36, ROCK[3]), s=s, size=1.5, **k)


def wheat(w, ripe=False):
    """A strip of wheat, standing on y = 0."""
    r, o = random.Random(4), ""
    for i in range(int(w / 9)):
        x, h, d = i * 9 - w / 2 + r.uniform(-4, 4), r.uniform(70, 96), r.uniform(-8, 8)
        o += P(f"M{x:.0f} 0Q{x:.0f} {-h * .6:.0f} {x + d:.0f} {-h:.0f}", "none", "#b98f3a" if ripe else "#5f9a3f", 2.6)
        o += P(f"M{x + d:.0f} {-h + 6:.0f}q-8 -14 0 -30q8 16 0 30Z", "#f0c25a" if ripe else "#9cc75a", "#a8743f" if ripe else "#3f7a2f", 1)
    return o


def saw():
    teeth = "".join(f"L{61 - i * 9} 30L{56 - i * 9} 20" for i in range(12))
    return P(f"M-52 -8H65V20{teeth}V-8Z", "#c9d3de", INK, 1.7) + P("M-52 -14C-84 -18 -96 0 -88 24L-70 24C-74 10 -66 6 -52 8Z", "#8a5a3c", INK, 1.7)


def hammer():
    return Node(P("M0 20V-84", "none", INK, 9) + P("M0 20V-84", "none", "#a8743f", 6) + rect(-26, -108, 52, 30, "#6f7f97", INK, 1.8), r=100, size=1.2)


def spade():
    return Node(P("M0 60V-90", "none", INK, 10) + P("M0 60V-90", "none", "#8a5a3c", 6.5) + P("M-20 -84H20V-122Q0 -146 -20 -122Z", "#9aa8b8", INK, 1.8), r=0, size=1.2)


def small_goat(x, y, s=1.15, flip=1, c="#fbf6ea"):
    return Beast(more.goat(0, 0, 1, 1, c), x, y, s, flip)


def blaze(x, y, w, h, n=9, seed=5, wide=30, light=360, **k):
    """A fire with its light, as one piece."""
    return Node(None, x, y, kids=[Node(None, 0, -h * .4, glow=[light, "#f9a84c66"]).swing("s", .06, .9), fire(0, 0, w, h, n, seed, wide), sparks(0, -h * .4, w * .7, h * 1.4, 24)], **k)


def stick():
    """A walking stick for a hand."""
    return Node(P("M0 -80V108", "none", INK, 9) + P("M0 -80V108", "none", "#8a5a3c", 5.5), r=14, size=1.2)


def film():
    f = Film("hushang", "#1f3f5a")

    # the crown of Keyumars
    s = f.shot(0, 0, 2)
    s.add(*heights("dawn"), sun(1290, 190), meadow(650), trees(("cypress", 150, 750, 340), ("blossom", 1450, 760, 370)))
    a = s.at(1)
    s.add(rock_seat(800, 790, 1.05), Node(None, 800, 610, glow=[220, "#fff0b0aa"]).to(3.4, .8, o=.3))
    people = [s.add(leafy(x, 806 + (i % 2) * 24, i, flip=1 if x < 800 else -1)) for i, x in enumerate((200, 320, 1130, 1250, 1370))]
    gold = s.add(Node(crown(0, 0, 1.4), 800, 622, size=1.7))
    bare_, ruler = s.add(hushang(300, 836, hat="none")), hidden(hushang(560, 836))
    bare_.walk(0, 1.5, x=560)
    bare_.front.hold(1.3, 180, -190, .6).hold(2.2, 40, -236, .8)
    s.nodes.remove(gold)
    s.add(gold.to(1.95, .25, x=690, y=600).to(2.25, .8, x=563, y=553).to(3.15, .05, o=0))
    ruler.front.at["r"], ruler.front.lower.at["r"] = bare_.front.now("r"), bare_.front.lower.now("r")
    s.add(ruler.show(3.05, .08))
    bare_.hide(3.15, .05)
    ruler.front.hold(3.3, 34, -108, .6)
    for i, p in enumerate(people):
        p.lean(3.5 + i * .1, 16, .5).lean(4.9 + i * .1, 0, .5)
    ruler.front.hold(a - .2, 88, -170, .6)
    ruler.back.hold(a - .2, -84, -168, .6)
    s.add(petals(o=.7))
    s.cam((0, -40, 49, 1.24), (3, -90, 76, 1.34), (s.D, -20, 55, 1.26))

    # clothes of leaves
    s = f.shot(0, 2)
    a, b = s.at(1), s.at(2)
    s.add(sky("storm"), drift(150, 1.1, 200, 26, c="#aeb8c8", c2="#5d6b88"), far_hills([ROCK[2], ROCK[0]], 440, .35, 12), meadow(645, "#c3cfa4", "#92a37a"))
    s.add(Node(blossom(380, 770, 500, "#8fbf6a", seed=14, lean=.05) + "".join(C(x, y, 12, "#c4382f", INK, 1.3) + P(f"M{x} {y - 11}l3 -7", "none", "#2f6239", 2) for x, y in ((250, 420), (330, 350), (430, 330), (500, 430), (410, 470), (300, 500), (540, 500))), size=1))
    man, wife, child = s.add(leafy(500, 830, 0)), s.add(leafy(800, 834, 1, flip=-1)), s.add(leafy(690, 838, 2, s=.7))
    old = s.add(leafy(960, 830, 4, seated=True, flip=-1, front=(20, -90), back=(-6, -84)))
    apple = lambda: Node(C(0, 0, 11, "#c4382f", INK, 1.3), 0, 8, size=1.5)
    for p, t, x in ((man, .3, 40), (wife, .8, 44), (child, 1.2, 40)):
        p.hold.swing("x", 1.7, .16, 0, 0, s.D)
        p.front.hold(t, x, -224 if p is man else -140, .7)
        p.front.hand.add(hidden(apple()).show(t + .7, .1))
        q = max(a, t + 1)
        p.front.hold(q, 26, -150, .6).hold(q + 1.2, 46, -110, .5).hold(q + 2.2, 26, -150, .5).hold(b, 14, -128, .7)
        p.back.hold(b, 8, -118, .7)
    old.hold.swing("x", 1.9, .15, 0, 0, s.D)
    old.lean(1, 10, 1)
    s.add(Node(None, dust=dict(n=34, box=[-300, 200, 1500, 800], vx=300, vy=30, sway=40, life=4, size=[5, 9], colors=["#a3bf5c", "#c2a24a", "#7fae4f"], shape="petal")))
    s.add(Node(lump(-110, 10, 170, 130, ROCK[2]) + lump(0, 14, 260, 230, ROCK[0]), 1260, 820, size=1.2))
    heart = Node(None, 1262, 760, o=0, kids=[Node(None, 0, -20, glow=[170, "#ff9a3caa"]).swing("s", .12, 1.1), fire(0, 20, 60, 110, 4, 3, 22)])
    s.add(heart.to(b + .4, 1.2, o=.85))
    s.cam((0, -130, 60, 1.28), (a, -90, 55, 1.26), (b, -20, 49, 1.24), (s.D, 160, 86, 1.38))

    # something black
    s = f.shot(1, 0, 2)
    a = s.at(1)
    s.add(sky("day"), drift(150, 1, 200, 10), ridge([(-240, 330), (200, 300), (560, 400), (900, 430), (1240, 330), (1860, 250)], .45, 460, 118, None, 5))
    far = black_snake(1560, 600, .16, depth=.6)
    far.to(a - .8, s.D - a + .8, LINEAR, x=960, y=640, s=.34)
    s.add(meadow(610, "#d5e2ae", "#a5bd80", depth=.6, flowers=False), far, meadow(690, "#cfd9a0", "#98ad70"), Node(lump(0, 10, 220, 190, ROCK[4]) + lump(110, 14, 130, 100, ROCK[1]), 1430, 830, size=1))
    far.head.swing("y", 14, .7)
    ruler = s.add(hushang(-60, 836))
    crew = [s.add(leafy(-190 - i * 115, 826 + (i % 2) * 16, (0, 4, 2)[i], s=1.06)) for i in range(3)]
    ruler.walk(0, a - .6, x=640, pace=.55)
    for i, p in enumerate(crew):
        p.walk(0, a - .5, x=500 - i * 125, pace=.52)
        p.front.hand.add(stick())
        p.front.hold(0, 46, -120, .05)
        p.lean(a + 1.2 + i * .2, -8, .4)
        p.back.hold(a + 1.2 + i * .2, -40, -200, .4)
    ruler.front.hold(a - .4, 56, -206, .5).hold(a + 1.4, 100, -160, .5)
    ruler.head.to(a - .2, .4, r=-5)
    ruler.talk((a + 1.4, a + 3))
    s.cam((0, -120, 43, 1.22), (a, 60, 43, 1.22), (s.D, 90, 86, 1.38))

    # the huge snake
    s = f.shot(1, 2)
    a, b = s.at(1), s.at(2)
    s.add(sky("day"), Node(rect(L, T, WIDE, HIGH, lg("#1f1a2c", "#5d4a5a")), depth=.15, size=.3, o=0).to(a, 3, o=1))
    s.add(ridge([(-240, 330), (200, 300), (560, 400), (900, 430), (1240, 330), (1860, 250)], .45, 460, 118, None, 5), meadow(660, "#cfd9a0", "#98ad70"))
    beast = s.add(black_snake(2100, 560, 1.12))
    beast.to(0, 1.5, OUT, x=1130).to(1.6, s.D - 1.6, SOFT, x=1060)
    beast.swing("y", 14, 2.1)
    crew = [s.add(leafy(360 - i * 115, 806 + (i % 2) * 22, (0, 4, 2)[i], s=1.06)) for i in range(3)]
    for i, p in enumerate(crew):
        p.lean(.8 + i * .1, -10, .4)
        p.walk(1.2 + i * .1, 1.2, x=300 - i * 125, pace=.35)
        p.front.hold(1 + i * .1, 40, -200, .4).hold(a + 1.6 + i * .2, 20, -150, .5)
        p.back.hold(1 + i * .1, -40, -196, .4).hold(a + 1.6 + i * .2, 0, -140, .5)
    ruler = s.add(hushang(520, 836))
    ruler.back.hold(.8, -80, -150, .5).hold(a + 2, -28, -102, .5)
    s.add(smoke(930, 540, o=0).to(a - .3, .6, o=1), smoke(860, 380, 300, -90, 70, o=0).to(a + 1, 1.4, o=1))
    s.wash("#17121f", (0, 0), (a, 0), (a + 3, .3), (s.D, .26))
    pebble = s.add(stone().to(0, .01))
    pebble.at.update(x=640, y=826)
    ruler.lean(b - .1, 34, .5).lean(b + .7, 0, .5)
    ruler.front.hold(b - .1, 74, -52, .5).hold(b + .7, 30, -120, .5)
    pebble.to(b + .45, .05, o=0)
    rock_ = hidden(stone(.9, y=10)).show(b + .42, .08)
    ruler.front.hand.add(rock_)
    ruler.walk(b + 1.4, .9, x=650, pace=.3)
    go = b + 3.4
    ruler.front.hold(b + 2, -50, -236, .7).hold(go, 96, -200, .2, IN).hold(go + .7, 60, -120, .6)
    ruler.lean(b + 2, -11, .7).lean(go, 14, .2, IN).lean(go + .7, 0, .5)
    rock_.to(go + .14, .02, o=0)
    s.add(stone(x=765, y=590, o=0).to(go + .14, .02, o=1).to(go + .16, .9, LINEAR, x=1700, y=430, r=500))
    beast.to(go + .35, .5, y=690)
    s.cam((0, 60, 20, 1.12), (a, 130, 66, 1.3), (b, 20, 20, 1.14), (s.D, -10, 40, 1.2))

    # fire comes out of the stone
    s = f.shot(2, 0, 4)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(sky("dusk"), far_hills([ROCK[1], ROCK[0], ROCK[3]], 420, .4, 32), meadow(650, "#c9cf9a", "#96a572"))
    beast = s.add(black_snake(760, 740, .5, 1, depth=.9))
    beast.to(0, a + .8, IN, x=2150)
    s.add(Node(lump(90, 0, 230, 290, ROCK[2]) + lump(170, 20, 230, 180, ROCK[1]), 1200, 800, size=1.1))
    glow_ = s.add(Node(None, 1060, 640, glow=[420, "#ff9a3caa"], o=0))
    hit = a + .9
    heart = s.add(Node(lump(0, 6, 210, 200, ("#ffe9a0", "#f98a3c", "#c4382f")), 1050, 800, size=1.2, o=0).to(hit + .1, .4, o=.55).to(b, .4, o=1))
    heart.swing("s", .02, .8)
    half = [s.add(Node(clip(f"M{x0} -400H{x1}L{k1} -140L{k2} -70L{x2} 120H{x3}Z", lump(0, 10, 280, 230, ROCK[0])) + P(f"M{x1} -260L{k1} -140L{k2} -70L{x2} 30", "none", "#f9b84c", 6), 1050, 800, size=1.2)) for x0, x1, k1, k2, x2, x3 in ((-300, 0, 14, -10, 6, -300), (300, 0, 14, -10, 6, 300))]
    for h, way in zip(half, (-1, 1)):
        h.at["o"] = 0
        h.show(hit, .03).to(hit + .05, .7, OUT, x=1050 + way * 46, r=way * 9)
    whole = s.add(Node(lump(0, 10, 280, 230, ROCK[0]), 1050, 800, size=1.2).to(hit + .02, .03, o=0))
    s.nodes.remove(whole)
    s.nodes.insert(s.nodes.index(half[0]), whole)
    s.add(stone(x=-60, y=470, o=0).to(a - .1, .02, o=1).to(a - .05, .95, LINEAR, x=965, y=640, r=700).to(hit + .02, .5, OUT, x=880, y=812, r=560))
    s.add(stone(.7, x=965, y=640, o=0).to(hit, .02, o=1).to(hit + .02, .6, OUT, x=800, y=826, r=-300))
    s.add(Node(None, 1050, 640, o=0, dust=dict(n=50, box=[-10, -10, 10, 10], vy=-240, sway=140, life=.8, size=[2, 5], colors=["#fff6c0", "#f9d35c", "#f08a2c"])).to(hit, .03, o=1).to(b + 1.6, .8, o=0))
    r = random.Random(3)
    rays = "".join(P(f"M{math.cos(q) * 90:.0f} {math.sin(q) * 90:.0f}L{math.cos(q) * l:.0f} {math.sin(q) * l:.0f}", "none", ("#f9d35c", "#f08a2c", "#fff3c4")[i % 3], 5) for i, (q, l) in enumerate((math.radians(-205 + i * 9.2), r.uniform(150, 330)) for i in range(26)))
    s.add(Node(rays, 1050, 650, s=.2, o=0, size=1.2).to(b - .1, .5, OUT, s=1, o=1).to(b + 1.6, 1.4, o=.35).swing("s", .05, .7), flash(hit, .75, "#fff6c0", .7), flash(b, .85, "#fff0b0", 1.1))
    glow_.to(hit, .1, o=.5).to(b, .4, o=1)
    flame_ = s.add(blaze(1052, 770, 120, 260, 8, 5, 28, 300, s=.1, o=0))
    flame_.to(b + .3, .2, o=1).to(b + .3, 1.6, OUT, s=.62).to(c, 1.4, OUT, s=1.12)
    ruler = s.add(hushang(420, 836))
    crew = [s.add(leafy(270 - i * 115, 820 + (i % 2) * 16, (0, 4, 2)[i], s=1.06)) for i in range(3)]
    ruler.front.hold(b, 40, -210, .25).hold(b + 2, 34, -108, .8)
    ruler.lean(b, -9, .25).lean(b + 1.6, 0, .8)
    for i, p in enumerate(crew):
        p.lean(b + .05 * i, -10, .25).lean(b + 2 + i * .2, 0, .7)
        p.front.hold(b + .05 * i, 36, -206, .25).hold(b + 2.4 + i * .2, 30, -108, .7)
        p.walk(c + .3, 1.6, x=440 - i * 120, pace=.4)
    ruler.walk(b + 2.8, 1.8, x=700, pace=.45)
    ruler.front.hold(c + .4, 90, -160, .7)
    s.cam((0, 0, 20, 1.12), (hit, 60, 37, 1.2), (b + 1, 180, 81, 1.36), (s.D, 80, 55, 1.26))

    # a gift of God
    s = f.shot(2, 4)
    a, b = s.at(1), s.at(2)
    s.add(sky("night"), twinkle(), far_hills(more.NIGHT, 430, .35, 42), meadow(650, "#7f9f84", "#4f7566"))
    s.add(Node(lump(-56, 4, 170, 150, ROCK[0]) + lump(60, 4, 170, 160, ROCK[0]) + lump(130, 16, 150, 100, ROCK[1]), 1080, 810, size=1.2), blaze(1082, 740, 170, 330, 10, 6, 32, 480))
    kneel = s.add(hushang(700, 836, seated=True, s=1.22, front=(34, -78), back=(16, -74)))
    kneel.front.hold(.2, 70, -196, .8)
    kneel.back.hold(.2, 40, -200, .8)
    kneel.head.to(.3, .6, r=-9)
    stand = s.add(hidden(hushang(700, 836, s=1.22, flip=-1)))
    kneel.hide(a - .1, .15)
    stand.show(a - .15, .15)
    stand.talk((a, b + 2))
    stand.back.hold(a + .2, -96, -160, .6)
    stand.front.hold(b, 84, -170, .5).hold(b + 1.4, 16, -138, .6)
    for i in range(3):
        p = s.add(leafy(470 - i * 140, 830 + (i % 2) * 14, (0, 4, 2)[i], s=1.08, seated=True, front=(24, -86), back=(-10, -80)))
        p.lean(.6 + i * .2, 20, .8).lean(a + i * .1, 0, .6)
        p.front.hold(b + .4 + i * .15, 20, -138, .6)
        p.back.hold(b + .4 + i * .15, -4, -130, .6)
        p.head.to(b + .8 + i * .15, .5, r=10)
    s.cam((0, 40, 50, 1.24), (a, 20, 76, 1.34), (s.D, -40, 100, 1.44))

    # Sadeh
    s = f.shot(3)
    a, b = s.at(1), s.at(2)
    s.add(sky("night"), twinkle(44), moonlight(1360, 170), ridge([(-240, 420), (200, 360), (560, 470), (900, 500), (1240, 400), (1860, 330)], .5, 420, 118, more.NIGHT, 5))
    for i, (x, y) in enumerate(((150, 380), (420, 440), (1180, 430), (1420, 380), (-20, 400), (1620, 360))):
        s.add(hidden(Node(None, x, y, depth=.5, kids=[Node(None, 0, -24, glow=[130, "#f9a84cbb"]).swing("s", .1, .8), fire(0, 0, 46, 100, 4, i, 24)])).show(b + .1 + i * .3, .5))
    s.add(meadow(640, "#6f8f78", "#42685c"))
    back_ = [s.add(leafy(x, 716, i, s=.8, flip=1 if x < 800 else -1)) for i, x in enumerate((420, 540, 1060, 1180))]
    s.add(Node("".join(P(rib([(q, 6), (-q * .7, -40 - abs(q) * .1)], [15, 12], 5), "#7a4a2a", INK, 1.6) for q in (-170, 170, -110, 110, -50, 50)), 800, 790, size=1.2))
    big = s.add(Node(None, 800, 776, s=.05, o=0, kids=[Node(None, 0, -220, glow=[640, "#f9a03c66"]).swing("s", .05, .8), fire(0, 0, 330, 590, 17, 6, 40), sparks(0, -260, 260, 560, 60)]))
    big.to(1.7, .2, o=1).to(1.7, 2.6, OUT, s=1)
    ruler = s.add(hushang(180, 834, s=1.12))
    torch = Node(P("M0 26V-50", "none", INK, 10) + P("M0 26V-50", "none", "#8a5a3c", 6), size=1.3, kids=[fire(0, -46, 20, 60, 3, 2, 18)])
    ruler.front.hand.add(torch)
    ruler.front.hold(0, 66, -130, .05)
    torch.at["r"] = -(ruler.front.now("r") + ruler.front.lower.now("r"))
    ruler.walk(0, 1.3, x=520, pace=.4)
    ruler.front.hold(1.3, 96, -96, .4)
    torch.to(2.2, .4, o=0)
    ruler.front.hold(2.5, 40, -110, .5)
    ruler.walk(2.7, 1, x=400, pace=.4)
    front_ = [s.add(leafy(x0, y, n, s=1.08, flip=fl)) for x0, y, n, fl in ((-120, 836, 1, 1), (1720, 836, 0, -1), (1840, 826, 3, -1), (-240, 826, 4, 1), (1950, 838, 2, -1))]
    for i, (p, x) in enumerate(zip(front_, (270, 1120, 1250, 140, 1380))):
        p.walk(1.6 + i * .12, 2.2, x=x, pace=.42)
    for i, p in enumerate((ruler, front_[1], front_[0], front_[3])):
        glass = hidden(Node(None, kids=[cup(0, 0, 1.1)])).show(a - .2, .2)
        p.front.hand.add(glass)
        t = a + .2 + i * .15
        for x, y in ((70, -160), (30, -146), (66, -150), (30, -146), (60, -130)):
            p.front.hold(t, x, y, .45)
            glass.to(t, .45, r=-(p.front.now("r") + p.front.lower.now("r")) + (28 if x < 50 else 0))
            t += 1.05
    for i, p in enumerate((front_[2], front_[4], *back_)):
        for arm, w in ((p.front, 1), (p.back, -1)):
            arm.hold(a - .4 + i * .1, 50 * w, -214, .5).shake(a + .2, s.D, 16, .9)
        p.hold.swing("r", 6, 1.1, i * .3, a, s.D).swing("y", -9, .55, i * .3, a, s.D)
    ruler.talk((b, b + 2.4))
    s.cam((0, -120, 37, 1.2), (a, 0, 10, 1.1), (b, 0, 10, 1.12), (s.D, 0, -10, 1.02))

    # the smith
    s = f.shot(4, 0, 2)
    a = s.at(1)
    s.add(sky("gold"), far_hills([ROCK[1], ROCK[3]], 400, .4, 52), meadow(650, *SAND, step=96))
    s.add(Node(lump(-150, 10, 260, 330, ROCK[2]) + lump(150, 10, 230, 260, ROCK[0]) + lump(0, 14, 330, 400, ROCK[2]) + P(archp(-80, 4, 160, 190), "#2a1420", "#8a5a3c", 8), 480, 790, size=1.2))
    s.add(Node(None, 480, 730, glow=[300, "#f9803caa"]).swing("s", .06, .7), fire(480, 788, 120, 150, 7, 4, 26), sparks(480, 700, 90, 300, 22))
    anvil = P("M-44 -52H52Q40 -36 18 -32V-14H34V0H-34V-14H-18V-32H-44Z", "#5d6880", INK, 2)
    s.add(Node(anvil, 930, 836, s=1.25, size=1.5))
    rack = P("M-150 0V-250M150 0V-250M-168 -236H168", "none", INK, 13) + P("M-150 0V-250M150 0V-250M-168 -236H168", "none", "#8a5a3c", 8)
    s.add(Node(rack, 1290, 780, size=1.1))
    ruler = s.add(hushang(700, 836, s=1.18, flip=-1))
    bar = Node(P(cr([(-9, 0), (9, 0), (11, -84), (0, -98), (-11, -84)], True), "#8d96a5", INK, 1.6), size=1.4, kids=[Node(P(cr([(-9, 0), (9, 0), (11, -84), (0, -98), (-11, -84)], True), "#ff9a3c", "#c4382f", 1.6), size=1.4), Node(None, 0, -50, glow=[80, "#ffb04caa"])])
    ruler.front.hand.add(bar)
    ruler.front.hold(0, 90, -90, .05)
    ruler.front.hold(1, 70, -190, .7)
    bar.at["r"] = 150
    ruler.turn(2.2, 1)
    ruler.front.hold(2.3, 94, -108, .5)
    bar.to(2.3, .5, r=230)
    ruler.walk(2.2, .8, x=800, pace=.35)
    bar.to(3.3, .1, o=0)
    laid = Node(P(cr([(-50, -10), (40, -10), (52, 0), (40, 8), (-50, 8)], True), "#ff9a3c", "#c4382f", 1.6), 930, 760, o=0, size=1.4, kids=[Node(None, glow=[90, "#ffb04c99"])])
    s.add(laid.to(3.2, .1, o=1))
    ham = hidden(hammer()).show(3.3, .1)
    ruler.front.hand.add(ham)
    t = 3.4
    while t + 1 < s.D:
        ruler.front.hold(t, 52, -230, .34).hold(t + .42, 96, -128, .15, IN)
        s.add(Node(None, 930, 756, o=0, dust=dict(n=14, box=[-8, -4, 8, 4], vy=-120, sway=60, life=.5, size=[2, 5], colors=["#fff6c0", "#f9d35c"])).to(t + .55, .04, o=1).to(t + .75, .2, o=0))
        t += .85
    for i, (art, x, y, z, turn) in enumerate(((saw(), 1230, 600, 1, 0), (axe().art, 1375, 700, .9, 0), (saw(), 1230, 680, .85, 0), (axe().art, 1180, 805, .8, 0))):
        if i < 3:
            s.add(Node(art, x, y, s=.2, r=turn, o=0, size=1.3, kids=[]).to(a + .1 + i * .8, .1, o=1).to(a + .1 + i * .8, .45, BACK, s=z))
    man = s.add(leafy(1720, 832, 0, s=1.08, flip=-1))
    man.walk(a - .4, 1.4, x=1130, pace=.4)
    tool = axe()
    tool.at.update(o=0, s=.9)
    man.front.hand.add(tool.to(a + 1.4, .1, o=1))
    man.front.hold(a + 1.2, 60, -232, .5)
    s.cam((0, -190, 86, 1.38), (2.4, -100, 82, 1.38), (a, 60, 49, 1.24), (s.D, 140, 37, 1.2))

    # water for the dry land
    s = f.shot(4, 2, 3)
    s.add(sky("day"), sun(1290, 180), drift(160, 1, 300, 12), far_hills([ROCK[4], ROCK[2]], 400, .35, 62))
    s.add(water(560, 90, depth=.7), meadow(630, "#ecd9ac", "#cfae78", flowers=False))
    s.add(Node(field(L + 20, 690, L + WIDE, 1000, 60, .95), depth=.85, size=.75, o=0).to(2.6, 2, o=1))
    way = [(210, 610), (330, 690), (560, 712), (800, 700), (1030, 716), (1240, 760), (1480, 770), (1800, 800)]
    q = sample(way, 24)
    s.add(Node(P(rib(way, [30, 32, 34, 34, 36, 38, 40, 42], 40), "#8a6238", "#5a3e22", 2.4), size=1))
    for i in range(12):
        s.add(hidden(Node(P(rib(q[i * 2:i * 2 + 3], [22 + i * .8] * 3, 8), "#7fb0d6", "none", 0) + P(cr([(X, Y - 5) for X, Y in q[i * 2:i * 2 + 3]]), "none", "#eef5fb", 3), size=1)).show(.7 + i * .28, .3))
    ruler = s.add(hushang(960, 842, s=1.12))
    workers = [s.add(leafy(x, y, n, s=1.02, flip=fl)) for x, y, n, fl in ((420, 838, 0, 1), (670, 846, 2, 1), (1240, 850, 4, 1))]
    for i, p in enumerate((ruler, *workers)):
        tool = spade()
        p.front.hand.add(tool)
        t = i * .22
        p.front.hold(0, 66, -110, .05)
        tool.at["r"] = 170 - p.front.now("r") - p.front.lower.now("r")
        while t + 1 < s.D - (1.5 if p is ruler else .4):
            for y, turn, x in ((-88, 165, 66), (-150, 95, 72)):
                p.front.hold(t, x, y, .45)
                tool.to(t, .45, r=turn - p.front.now("r") - p.front.lower.now("r"))
                p.lean(t, 13 if y > -100 else 0, .45)
                t += .5
    s.cam((0, -140, 43, 1.22), (s.D, 80, 37, 1.18))

    # seed and bread
    s = f.shot(4, 3)
    s.add(sky("gold"), sun(330, 180), drift(160, 1, 800, 12), far_hills([ROCK[4], ROCK[3]], 420, .35, 72), meadow(620, "#d9c48a", "#b8935a", flowers=False))
    d = s.D
    for k, (y, x0) in enumerate(((690, 780), (724, 830), (758, 800))):
        for ripe in (False, True):
            strip = Node(wheat(1900, ripe), x0, y, sy=.04, o=0, wave=[7, .5, 2.6, k * .3, 1, 1], size=.9, depth=.95)
            if ripe:
                strip.at["sy"] = 1
                strip.to(2.9 + k * .15, .8, o=1)
            else:
                strip.to(.9 + k * .2, .1, o=1).to(.9 + k * .2, 1.7, OUT, sy=1).to(3.8 + k * .15, .3, o=0)
            s.add(strip)
    sower = s.add(farmer(520, 836, 0, s=1.06))
    sower.walk(0, 2.6, x=1180, pace=.5)
    for i in range(3):
        sower.front.hold(.1 + i * .8, 20, -110, .3).hold(.45 + i * .8, 92, -150, .3)
        s.add(Node(None, 640 + i * 200, 690, o=0, dust=dict(n=20, box=[-30, -10, 60, 10], vx=70, vy=130, life=.8, size=[2, 4], colors=["#fff0b0", "#c98f28"])).to(.55 + i * .8, .05, o=1).to(1.1 + i * .8, .3, o=0))
    sower.turn(3, -1)
    sheaf = Node(P("M-10 40L-26 -40H26L10 40Z", "#d9a34a", INK, 1.5) + "".join(P(f"M{i * 7} -36q-8 -14 0 -30q8 16 0 30Z", "#f0c25a", "#a8743f", 1) for i in range(-4, 5)) + P("M-14 6H14", "none", "#c4382f", 6), 0, 6, o=0, size=1.4)
    sower.front.hand.add(sheaf.to(3.6, .2, o=1))
    sower.front.hold(3.4, 60, -150, .5)
    sheaf.at["r"] = -(sower.front.now("r") + sower.front.lower.now("r"))
    eaters = [s.add(farmer(x0, 838, n, s=z, flip=fl)) for x0, n, z, fl in ((-160, 1, 1.06, 1), (-290, 2, .72, 1), (-420, 4, 1.06, 1))]
    for i, (p, x) in enumerate(zip(eaters, (640, 520, 400))):
        p.walk(2.2, 1.6, x=x, pace=.4)
        loaf = bread()
        loaf.at["y"] = 8
        p.front.hand.add(loaf)
        p.front.hold(0, 56, -120, .05)
        for j in range(3):
            t = 4 + j * 1.1 + i * .15
            if t + 1 < d:
                p.front.hold(t, 26, -140, .4).hold(t + .55, 52, -112, .4)
    s.cam((0, 0, 30, 1.14), (3, 0, 49, 1.24), (d, -110, 76, 1.34))

    # ox, donkey and sheep
    s = f.shot(5, 0, 1)
    s.add(sky("dawn"), drift(150, 1, 900, 10), far_hills(None, 430, .35, 82), meadow(640), trees(("cypress", 140, 740, 340), ("blossom", 1470, 760, 380)))
    s.add(elephant(1390, 740, .5, -1, "#c98f28"), lion(1190, 742, .62, -1).to(3.4, 3, x=1500).swing("y", -4, .5, 0, 3.4, 6.4))
    bull, ass_ = ox(1010, 760, .95, -1), donkey(1500, 844, .5, -1, None)
    sheep = [small_goat(1060 + i * 100, 838 - (i % 2) * 24, 1.1, -1, c) for i, c in enumerate(("#fbf6ea", "#fbf6ea"))]
    ruler = s.add(hushang(330, 836, s=1.2))
    s.add(bull, *sheep, ass_)
    ruler.front.hold(.2, 100, -170, .5).hold(1.3, 104, -140, .4).hold(2.3, 100, -190, .4).hold(3.6, 40, -110, .6)
    ruler.talk((.3, 3))
    bull.walk(.8, 2.2, x=860)
    ass_.step(1.6, 2, x=1310)
    for i, p in enumerate(sheep):
        p.walk(2.2 + i * .2, 1.6, x=560 + i * 105, pace=.5)
    man = s.add(farmer(1780, 800, 0, s=1.04, flip=-1))
    man.walk(2.4, 1.6, x=1120, pace=.4)
    tool = s.add(Node(PLOUGH, 1010, 796, sx=-1, o=0, size=1.2))
    yoke = Node(P(rib([(66, -164), (94, -146), (110, -112)], [8, 10, 7]), "#8a5a3c", INK, 1.6), o=0, size=1.3)
    bull.hold.add(yoke.to(3.7, .3, o=1))
    tool.to(3.7, .3, o=1)
    ass_.hold.add(Node(more.box(0, 0, 190, 100, "#7a3b22"), 0, -66, o=0, size=.8).to(4, .3, o=1))
    m = 4.6
    bull.walk(m, s.D - m, x=620)
    tool.to(m, s.D - m, LINEAR, x=770)
    man.walk(m, s.D - m, x=880, pace=.4)
    man.front.hold(3.9, 70, -110, .5)
    ass_.step(m, s.D - m, x=1130)
    for i, p in enumerate(sheep):
        p.walk(m, s.D - m, x=420 + i * 95, pace=.5)
    ruler.walk(m - .3, s.D - m, x=170, pace=.5)
    s.cam((0, 0, 30, 1.16), (3.4, 0, 43, 1.22), (s.D, -60, 37, 1.2))

    # warm clothes
    s = f.shot(5, 1, 2)
    s.add(sky("storm"), far_hills(more.SNOW, 430, .35, 92), meadow(645, "#ffffff", "#d5e2ef", flowers=False))
    s.add(Node(P("M0 0V-300M520 0V-300", "none", INK, 13) + P("M0 0V-300M520 0V-300", "none", "#8a5a3c", 8) + P("M0 -284Q260 -250 520 -284", "none", "#5a3620", 4), 1000, 780, size=1))
    hung = [s.add(Node(coat(i).art, 1090 + i * 110, 712, s=.95, size=1.3).swing("r", 2, 2.2, i * .3)) for i in range(4)]
    s.add(Node(None, 200, 790, kids=[blaze(0, 0, 110, 170, 8, 3, 28, 300)]))
    ruler = s.add(hushang(900, 836, s=1.18, flip=-1))
    cold = [s.add(leafy(x, y, n, s=z)) for x, y, n, z in ((730, 836, 1, 1.06), (590, 832, 0, 1.08), (460, 840, 2, .74), (330, 830, 4, 1.06))]
    for i, p in enumerate(cold):
        t = .7 + i * 1.05
        p.hold.swing("x", 2, .16, 0, 0, t)
        p.front.hold(0, 14, -130, .05).hold(t + .2, 40, -112, .5)
        p.back.hold(0, 4, -122, .05).hold(t + .2, -30, -106, .5)
        warm_ = coat(i, o=0)
        p.hold.kids.insert(3, warm_.to(t + .1, .3, o=1))
        hung[i].to(t - .5, .2, o=0)
        x0, x1 = 830, p.at["x"]
        s.add(Node(coat(i).art, x0, 780, s=.95, o=0, size=1.3).to(t - .45, .1, o=1).to(t - .4, .5, x=x1, y=p.at["y"], s=p.at["s"]).to(t + .15, .25, o=0))
        ruler.front.hold(t - .5, 60, -150, .25).hold(t - .2, 96, -140, .35)
        p.lean(t + .5, 11, .35).lean(t + 1.1, 0, .4)
    s.add(snow(180))
    s.cam((0, 60, 37, 1.2), (s.D, -60, 55, 1.26))

    # a good name
    s = f.shot(5, 2)
    a = s.at(1)
    s.add(*heights("gold"), sun(1190, 210, 1.2), meadow(650), trees(("blossom", 170, 750, 380), ("cypress", 1470, 750, 320)))
    s.add(Node(None, 1290, 600, glow=[520, "#fff6d0cc"], o=0).to(a + 2.4, 2, o=1))
    s.add(rock_seat(520, 790, 1))
    s.add(Node(P("M-46 -20H46L30 14H-30Z", "#8793a3", INK, 1.8), 250, 836, size=1.3), blaze(250, 822, 74, 130, 6, 4, 24, 220))
    people = [s.add(warm(x, 826 + (i % 2) * 14, i, s=1.02 if i != 2 else .74, flip=fl)) for i, (x, fl) in enumerate(((760, -1), (880, -1), (985, -1), (380, 1), (1090, -1)))]
    seat_, ruler = s.add(hushang(520, 640, old=True, seated=True, s=1.18, front=(60, -78), back=(-54, -70))), s.add(hidden(hushang(600, 838, old=True, s=1.18)))
    seat_.front.hold(.3, 92, -120, .6)
    seat_.talk((.4, a - .3))
    seat_.hide(a - .1, .15)
    ruler.show(a - .15, .15)
    for i in range(2):  # he gives away what he has
        t = a + .3 + i * .7
        ruler.front.hold(t, 96, -140, .3).hold(t + .4, 60, -112, .25)
        s.add(Node(C(-12, 5, 9, GOLD, INK, 1.3) + C(12, 5, 9, GOLD, INK, 1.3) + C(0, -6, 9, "#c4382f", INK, 1.3), 712, 670, o=0, size=1.6).to(t + .25, .05, o=1).to(t + .25, .5, x=(740, 860)[i], y=700).to(t + .8, .2, o=0))
        people[i].front.hold(t, 40, -136, .4)
        people[i].lean(t + .6, 12, .4).lean(t + 1.3, 0, .4)
    m = a + 2.2
    plain = s.add(hidden(hushang(600, 838, old=True, hat="none", s=1.18)))
    plain.show(m, .1)
    ruler.hide(m + .06, .08)
    s.add(Node(crown(0, 0, 1.45), 604, 838 - 244 * 1.18, size=1.8, o=0).to(m, .05, o=1).to(m + .1, 1, x=520, y=628))
    plain.back.hold(m, -60, -200, .4).hold(m + 1.1, -44, -110, .5)
    plain.front.hold(m + 1.1, 50, -120, .5)
    n = m + 1.3
    for i, p in enumerate(people):
        p.front.hold(n + i * .1, 14, -140, .6)
        p.lean(n + .2 + i * .1, 13, .7)
        if p.at["x"] > 700:
            p.turn(n + 1.6 + i * .15, 1)
    plain.walk(n, s.D - n - .3, x=1300, y=790, s=.95, pace=.5)
    plain.to(s.D - 1.7, 1.3, o=0)
    s.add(petals())
    s.cam((0, -230, 76, 1.34), (a, -120, 61, 1.28), (s.D, 60, 20, 1.14))
    return f
