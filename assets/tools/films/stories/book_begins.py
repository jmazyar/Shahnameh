"""How the Book of Kings began."""
from cast import *
from sets import *
from stage import Film
from ferdowsi_son import desk, pen
from keyumars import SPOTS, folk
from seven_heroes import running_deer

STUDY = dict(a="#1f6f78", b="#2b4fa0", bg="#f3e2c2")
LEATHER = "#7c1f2c"


def poet(x, y, **k):
    """Ferdowsi, still young, in the clothes that he wears in his old age too."""
    return Person(x, y, "#fbf6ea", "#2b4fa0", "turban", "#4a3020", **{"hatc": "#d9a93a", "motif": GOLD, "s": 1.14, "front": (30, -108), "back": (-26, -104), **k})


def friend(x, y, **k):
    return Person(x, y, "#c4382f", "#f0c25a", "cap", "#6b4020", **{"hatc": "#2f7a56", "s": 1.12, "front": (30, -108), "back": (-26, -104), **k})


def daqiqi(x, y, **k):
    return Person(x, y, "#2f7a56", "#e58a5a", "turban", None, **{"hatc": "#7a559c", "s": 1.12, "front": (30, -108), "back": (-26, -104), **k})


def prince(x, y, **k):
    """The young nobleman who helps the poet."""
    return Person(x, y, "#7a559c", "#e6bf73", "diadem", None, **{"motif": "#fff0c0", "s": 1.14, "front": (30, -108), "back": (-26, -104), **k})


def lord(x, y, **k):
    """The nobleman who has the old stories gathered."""
    return Person(x, y, "#c98f28", "#1f6f78", "turban", "#5a3620", **{"hatc": "#c4382f", "s": 1.16, "front": (30, -108), "back": (-26, -104), **k})


def priest(x, y, n=0, **k):
    """Old priests from every land."""
    robe, coat, cap = (("#fbf6ea", "#8fa7b5", "#c4382f"), ("#fbf0dc", None, "#2b4fa0"), ("#f3efe2", "#c9a96f", "#2f7a56"), ("#fbf6ea", "#a88fb8", "#8a5a3c"))[n % 4]
    return Person(x, y, robe, coat, "cap", "#f7f3ea", **{"hatc": cap, "hair": "#f7f3ea", "s": 1.06, "front": (30, -108), "back": (-26, -104), **k})


def slave(x, y, **k):
    return Person(x, y, "#a08a6a", None, "none", "#241914", **{"motif": None, "sash": "#6b5636", "s": 1.06, "front": (26, -106), "back": (-26, -104), **k})


def tome(c=LEATHER):
    """The old book, closed."""
    o = P("M-62 -40H58L66 -34V46H-54L-62 40Z", "#efe0bd", INK, 1.6) + "".join(P(f"M-52 {43 - k * 1.9}H65", "none", "#b99762", .8) for k in range(4))
    o += P("M-62 -40H58V38H-62Z", c, INK, 1.9) + rect(-55, -33, 106, 64, "none", GOLD, 2.4) + shamseh(-2, -1, 18, 12)
    return o + "".join(P(f"M{a * 46 - 2} {b * 24 - 1}q{-a * 16} 0 {-a * 18} {-b * 14}", "none", GOLD, 1.8) for a in (-1, 1) for b in (-1, 1)) + P("M58 -14L78 0L58 14Z", c, INK, 1.5)


def book_(x, y, s=1, c=LEATHER, **k):
    return Node(tome(c), x, y, s=s, size=max(1.2, 1.4 * s), **k)


def leaf(x=0, y=0, s=.7, **k):
    return Node(more.scroll(0, 0), x, y, s=s, size=1.2, **k)


def wheel(r=430):
    """The turning sky: rings with the twelve houses and the seven wandering lights."""
    o = C(0, 0, r, "#8fb3e6", x_='opacity=".14"') + C(0, 0, r * .8, "#cfe0f5", x_='opacity=".10"')
    for q, w in ((1, 3), (.975, 1.2), (.8, 2.4), (.64, 1.6), (.5, 1.6), (.36, 1.6)):
        o += C(0, 0, r * q, "none", GOLD, w)
    p = lambda a, q: (math.cos(math.radians(a)) * r * q, math.sin(math.radians(a)) * r * q)
    for k in range(12):
        (a, b), (c, d) = p(k * 30, .8), p(k * 30, .975)
        o += P(f"M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}", "none", GOLD, 1.8)
        m = [p(k * 30 + 15 + x, .888 + y) for x, y in (((-8, .03), (-3, -.04), (3, .03), (8, -.03)), ((-8, -.03), (-1, -.04), (3, .01), (8, .045)), ((-6, .04), (-6, -.03), (2, .01), (8, -.03)))[k % 3]]
        o += P("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in m), "none", "#f0d078", 1.6) + "".join(flower(a, b, 7, "#f6dc8b", "#fff", 6) for a, b in m)
    for a, q, z, c in ((20, .72, 12, "#e07a4a"), (95, .72, 11, "#e8dcc0"), (160, .57, 13, "#f3c9cf"), (230, .57, 10, "#7fc4bd"), (300, .43, 11, "#c98f28")):
        x, y = p(a, q)
        o += C(x, y, z * 1.9, "#fbeeb0", x_='opacity=".2"') + C(x, y, z, c, GOLD, 1.8)
    x, y = p(265, .72)
    o += shamseh(x, y, 26, 16)
    x, y = p(60, .43)
    return o + C(x, y, 15, "#f6e7b0", GOLD, 1.8)


def phase(p, r=50):
    """The moon: p goes from 0 (new) to .5 (full) to 1."""
    flip, q = (1, p * 2) if p <= .5 else (-1, 2 - p * 2)
    rx = abs(1 - 2 * q) * r
    lit = P(f"M0 {-r}A{r} {r} 0 0 1 0 {r}A{rx:.1f} {r} 0 0 {1 if q > .5 else 0} 0 {-r}Z", "#f6e7b0", GOLD, 2)
    return C(0, 0, r, "#22346e", "#5a76b4", 1.4) + G(lit, f"scale({flip} 1)")


def lamp(x, y, l=60, c="#c4382f", seed=0, **k):
    """A lantern that hangs and sways, with its light."""
    art = P(f"M0 0V{l}", "none", INK, 2.4) + P(f"M-13 {l + 12}L0 {l}L13 {l + 12}L16 {l + 42}L0 {l + 56}L-16 {l + 42}Z", c, INK, 1.5) + P(f"M-7 {l + 16}H7L9 {l + 40}H-9Z", "#fbe9a4", GOLD, 1.4)
    return Node(art, x, y, size=1.3, kids=[Node(None, 0, l + 28, glow=[80, "#f9c85c55"]).swing("s", .1, 1.3, seed * .27 % 1)], **k).swing("r", 4, 2.6, seed * .21 % 1)


def apple():
    return Node(P(cr([(0, -20), (16, -26), (27, -8), (18, 18), (0, 22), (-18, 18), (-27, -8), (-16, -26)], True), "#d8432f", INK, 1.6) + P("M0 -20Q2 -34 10 -40", "none", "#7a4a2a", 4) + P("M4 -30Q18 -44 30 -32Q18 -22 4 -30Z", "#5f9a5a", INK, 1.2) + P("M-16 -8Q-14 -18 -6 -19", "none", "#ffe3d0", 3.4), size=1.8)


def stream_(d, w=20):
    return Node(P(rib(d, [w * (.5 + i / len(d)) for i in range(len(d))], 40), lg("#cfe2f0", "#7fa5c6"), "#4b5f74", 2) + "".join(P(cr([(x + k * w * .35, y + 5 * math.sin(i * 2 + k)) for i, (x, y) in enumerate(sample(d, 26))]), "none", "#eef5fb" if k else "#5d7da3", 1.7) for k in (-1, 0, 1)), size=1.1)


def grow(node, t, dur=1.6):
    """Lets something rise out of the ground."""
    node.at.update(sy=.02, sx=.4 * node.at["sx"], o=0)
    return node.to(t, .1, o=1).to(t + .05, dur, OUT, sy=1, sx=node.at["sx"] / .4)


def film():
    f = Film("book-begins", "#1f4a7a")
    carpet_ = lambda: rug_(800, 660, 1100, 210, LEATHER, "#1a3277")
    known = {}

    def once(draw):
        """A place looks the same in every shot, and is drawn only once."""
        def again(*a, **k):
            key = draw.__name__ + str(a) + str(sorted(k.items()))
            if key not in known:
                made = draw(*a, **k)
                known[key] = [(n.art, n.size, n.depth) for n in (made if isinstance(made, list) else [made])]
            layers = [Node(art, size=size, depth=depth) for art, size, depth in known[key]]
            return layers if len(layers) > 1 else layers[0]
        return again
    hall_, sky_, hills, ground = once(hall), once(sky), once(far_hills), once(meadow)
    night_garden = lambda moon_=True: [sky_("night"), twinkle(36), *([moonlight(1240, 180)] if moon_ else []), hills(more.NIGHT, 440, .35, 5), ground(640, "#7fa58c", "#4f7d6c")]
    def rug_(x, y, w, h, c, c2):
        art = known.setdefault((w, h, c, c2), rug(0, 0, w, h, c, c2).art)
        return Node(art, x, y, size=.9)
    writes = dict(seated=True, front=(104, -80), back=(-40, -60))

    # the old book is scattered
    s = f.shot(0, 0, 1)
    s.add(sky_("dusk"), hills([ROCK[0], ROCK[2]], 440, .35, 18), ground(640, "#b9c48c", "#8a9c68"))
    s.add(Node(more.castle(-60, 700, 330, 260, more.TE, more.OR), depth=.8, size=.8), Node(more.castle(1330, 700, 330, 260, more.PU, more.TE), depth=.8, size=.8), trees(("cypress", 1200, 730, 300), ("cypress", 420, 730, 300)))
    s.add(Node(None, 800, 560, glow=[300, "#fff0b099"]).to(1, 2.6, o=.3))
    old = s.add(book_(800, 600, 1.5))
    old.to(1.2, 1.4, o=.0)
    men = [s.add(priest(x, 830, i, s=1.08, flip=fl)) for i, (x, fl) in enumerate(((250, 1), (530, 1), (1070, -1), (1350, -1)))]
    for i in range(8):
        p = men[i % 4]
        fl = p.at["sx"]
        x = p.at["x"] + 66 * fl
        l = s.add(leaf(800, 600, .62, o=0))
        t = .9 + i * .26
        l.to(t, .15, o=1).to(t, 1.7, OUT, x=x + (i // 4) * 8 * fl, y=700 - (i // 4) * 10, r=(-1) ** i * 9 + 360 * (i % 2)).swing("y", 5, .9, i * .2, t, t + 1.7)
        p.front.hold(t + .8, 66, -112, .6)
    for i, p in enumerate(men):
        p.head.to(2.9 + i * .1, .5, r=9)
    for i, p in enumerate((men[0], men[3])):
        p.turn(s.D - 1.5, -p.at["sx"])
    s.cam((0, 0, 40, 1.34), (s.D, 0, 40, 1.1))

    # old priests come from every land
    s = f.shot(0, 1, 1.5)
    s.add(sky_("day"), sun(1300, 170), drift(160, 1, 300, 12), hills(None, 440, .35, 21), ground(640))
    s.add(Node(more.castle(1100, 690, 420, 320, more.TE, more.OR), depth=.85, size=.9))
    beast = s.add(camel(120, 800, .8))
    beast.walk(0, s.D, x=480)
    for i, x in enumerate((560, 720)):
        p = s.add(priest(x - 300, 822 + i * 12, i, s=1))
        p.back.hand.add(extra(P("M0 110V-110", "none", INK, 8) + P("M0 110V-110", "none", "#a8743f", 5), 0, 0))
        p.walk(0, s.D, x=x + 60, pace=.8)
    s.cam((0, -140, 50, 1.2), (s.D, 20, 50, 1.2))

    # they tell of the kings
    s = f.shot(0, 1.5, 2)
    s.add(*hall_(560, a="#2f7a56", b="#d9762b", arch=(800, 330, 420)))
    s.add(rug_(800, 660, 1040, 210, "#1a3277", "#14504f"))
    chief = s.add(lord(420, 820, s=1.16, seated=True, front=(60, -70), back=(-40, -60)))
    chief.head.at["r"] = 6
    three = [s.add(priest(x, y, i, s=1.1, seated=True, flip=-1, front=(40, -70), back=(-34, -60))) for i, (x, y) in enumerate(((760, 800), (980, 828), (1200, 806)))]
    part = s.D / 3
    for i, p in enumerate(three):
        p.talk((i * part + .1, (i + 1) * part))
        p.front.hold(i * part, 72, -150, .5).hold((i + 1) * part, 40, -70, .5)
    for i, (hat, beard) in enumerate((("leopard", "#241914"), ("crown", "#8d8478"), ("crown", "#241914"))):
        s.add(thought(620 + i * 260, 250, portrait(hat, beard, s=.92), t=.1 + i * part, s=.68))
    s.cam((0, -10, 40, 1.14), (s.D, 30, 40, 1.2))

    # one famous book
    s = f.shot(0, 2)
    s.add(*hall_(560, a="#2f7a56", b="#d9762b", arch=(800, 330, 420)))
    s.add(rug_(800, 660, 1040, 210, "#1a3277", "#14504f"))
    chief = s.add(lord(590, 830, s=1.28, front=(80, -120), back=(60, -106)))
    s.add(priest(330, 822, 0, s=1.06), priest(1090, 822, 2, s=1.06, flip=-1), priest(1270, 830, 3, s=1.06, flip=-1))
    s.add(Node(None, 760, 640, glow=[330, "#fff0b0aa"], o=0).to(1.6, 1, o=1))
    for i in range(8):
        s.add(leaf(330 + (i % 2) * 780, 640, .5, o=0).to(.1 + i * .16, .1, o=1).to(.15 + i * .16, .9, x=720, y=690, r=(-1) ** i * 200).to(1 + i * .16, .15, o=0))
    s.add(book_(724, 676, 1.1, o=0).to(1.5, .6, o=1).to(2.5, .9, OUT, y=590))
    chief.front.hold(2.5, 104, -176, .9)
    chief.back.hold(2.5, 88, -160, .9)
    chief.head.to(2.5, .8, r=-6)
    s.cam((0, -30, 60, 1.3), (s.D, -40, 40, 1.38))

    # read aloud
    s = f.shot(1, 0, 1)
    listeners = ((220, 836, 0), (380, 850, 1), (1010, 836, 2), (1180, 852, 3), (1350, 838, 4))

    def party(s, reader=True):
        s.add(sky_("day"), sun(250, 170), drift(160, 1, 600, 10), hills([ROCK[4], ROCK[0], ROCK[2]], 440, .35, 9), ground(640))
        s.add(trees(("blossom", 1120, 750, 480), ("cypress", 400, 740, 380), ("cypress", 1430, 740, 360)), rug_(790, 730, 560, 110, LEATHER, "#1a3277"))
        r = s.add(Person(780, 806, "#fbf0dc", "#8a5a3c", "turban", "#8d8478", s=1.12, hatc="#2b4fa0", seated=True, front=(72, -84), back=(44, -72)))
        s.add(Node(more.book(0, 0), 846, 726, s=.72, size=1.4))
        ears = []
        for x, y, n in listeners:
            fl = 1 if x < 780 else -1
            ears.append(s.add((lady if n % 2 else noble)(x, y, n, s=1.02, flip=fl, seated=True, front=(40, -70), back=(-34, -60))))
        return r, ears
    r, ears = party(s)
    r.head.at["r"] = 6
    r.talk((0, s.D))
    r.front.hold(1.2, 80, -160, .5).hold(2.8, 72, -84, .5)
    for i, p in enumerate(ears):
        p.nod(.6 + i * .4, 8)
    s.cam((0, 0, 40, 1.12), (s.D, 0, 60, 1.24))

    # Daqiqi stands up
    s = f.shot(1, 1, 3)
    r, ears = party(s)
    a = s.at(1)
    up = s.add(daqiqi(580, 852, s=1.14, seated=True, front=(40, -70), back=(-34, -60)))
    up.hide(.8, .2)
    man = s.add(daqiqi(580, 852, s=1.14, o=0))
    man.show(.8, .2)
    man.hold.at["y"] = 60
    man.hold.to(.8, .6, OUT, y=0)
    man.front.hold(1.6, 84, -156, .6).hold(a, 96, -176, .5)
    man.back.hold(a + .4, -70, -160, .5)
    man.talk((a, a + 3))
    r.head.to(1.2, .5, r=-6)
    for i, p in enumerate(ears):
        fl = p.at["sx"]
        p.front.hold(a + 2.4 + i * .15, 52, -196, .4).shake(a + 2.8, s.D, 12, .5)
        p.back.hold(a + 2.5 + i * .15, 20, -190, .4)
    s.cam((0, -60, 50, 1.24), (a, -130, 60, 1.42), (s.D, -20, 50, 1.16))

    # the book is left untold
    s = f.shot(1, 3)
    s.add(*hall_(560, a="#7a3b4a", b="#c98f28", bg="#e8d2b4", night=True))
    s.add(rug_(780, 660, 1000, 210, "#3a2a5a", "#5a1f2b"))
    light = s.add(candle(1080, 720, 1))
    light.kids[0].to(s.D * .45, .5, o=0)
    light.kids[1].to(s.D * .45, .5, o=0)
    man = s.add(daqiqi(560, 830, s=1.2, flip=-1, seated=True, front=(30, -90), back=(-40, -60)))
    man.head.at["r"] = 14
    s.add(desk(800, 836, 1.1)).kids[0].to(s.D * .64, .8, o=0)
    dark = s.add(slave(1400, 826, flip=-1))
    dark.walk(.2, s.D * .45, x=1010, pace=.8)
    man.head.to(s.D * .3, .4, r=0)
    s.add(Node(wash="#070918", o=0).to(s.D * .42, .8, o=.9).to(s.D * .62, 1, o=.45))
    man.hide(s.D * .56, .1)
    dark.hide(s.D * .56, .1)
    s.add(Node(None, 800, 720, glow=[260, "#c9d8ff66"], o=0).to(s.D * .64, 1, o=1))
    s.add(Node(G(tome(), "scale(.9)"), 800, 736, o=0, size=1.4).to(s.D * .64, 1, o=1))
    s.cam((0, 60, 60, 1.2), (s.D * .5, 0, 60, 1.24), (s.D, 0, 100, 1.6))

    # Ferdowsi asks everyone
    s = f.shot(2, 0, 1)
    s.add(sky_("day"), sun(1290, 160), drift(150, 1, 300, 12), hills(None, 440, .35, 21))
    s.add(Node(more.castle(-120, 700, 380, 330, more.TE, more.RD), depth=.8, size=.8), Node(more.castle(1230, 700, 420, 330, more.OR, more.TE), depth=.8, size=.8), ground(660, *SAND, flowers=False))
    a = s.D / 3
    folks = [s.add(noble(520, 822, 3, s=1.06, flip=-1)), s.add(priest(880, 826, 2, s=1.06, flip=-1)), s.add(noble(1210, 824, 5, s=1.06, flip=-1))]
    man = s.add(poet(260, 836))
    man.front.hold(0, 78, -150, .4)
    for i, p in enumerate(folks):
        t = i * a
        man.talk((t + .1, t + a * .4))
        p.head.swing("r", 8, .7, 0, t + a * .45, t + a * .85)
        p.front.hold(t + a * .4, 66, -140, .4)
        if i < 2:
            man.walk(t + a * .72, a * .4, x=(620, 960)[i], pace=.5)
    s.cam((0, -230, 60, 1.34), (s.D, 180, 60, 1.34))

    # two friends in one skin
    s = f.shot(2, 1, 2)
    s.add(sky_("dawn"), sun(260, 190), drift(160, 1, 600, 10), hills([ROCK[4], ROCK[0], ROCK[2]], 440, .35, 9), ground(640))
    s.add(trees(("blossom", 1180, 760, 500), ("cypress", 360, 750, 400), ("cypress", 220, 760, 340)), water(850, 130, depth=1))
    man, pal = poet(330, 816, back=(-20, -104), front=(30, -108)), friend(450, 822, front=(34, -110), back=(-70, -150))
    s.add(man, pal)
    for p, x in ((man, 780), (pal, 900)):
        p.walk(0, s.D - 1.6, x=x, pace=.7)
    man.talk((.5, 2.2))
    pal.talk((2.5, s.D - 1.8))
    pal.turn(s.D - 1.5, -1)
    pal.front.hold(s.D - 1.3, 66, -150, .5)
    pal.back.hold(s.D - 1.4, -26, -104, .3)
    man.front.hold(s.D - 1.3, 60, -140, .5)
    s.cam((0, -180, 60, 1.34), (s.D, 40, 60, 1.44))

    # a good plan
    s = f.shot(2, 2, 5)
    s.add(sky_("dusk"), hills([ROCK[0], ROCK[2]], 440, .35, 18), ground(640, "#b9c48c", "#8a9c68"))
    s.add(trees(("blossom", 800, 740, 540), ("cypress", 250, 750, 400), ("cypress", 1380, 750, 400)), rug_(800, 730, 620, 120, "#1a3277", LEATHER))
    man = s.add(poet(610, 826, s=1.2, seated=True, front=(40, -70), back=(-34, -60)))
    pal = s.add(friend(990, 826, s=1.2, seated=True, flip=-1, front=(40, -70), back=(-34, -60)))
    s.add(extra(scenes.fruit(0, 0), 800, 812, 1.1))
    a, b = s.at(1), s.at(2)
    pal.talk((.2, s.D - .5))
    pal.nod(.3, 9)
    pal.front.hold(.4, 74, -140, .6).hold(a, 50, -170, .5).hold(b, 96, -176, .5)
    pal.back.hold(b + .2, -60, -160, .5)
    man.head.to(a, .5, r=-6)
    man.front.hold(a + .6, 30, -118, .6).hold(b + .8, 70, -150, .6)
    man.lean(b, 6, .6)
    s.add(thought(800, 250, book_(0, 0, 1.4), t=a, s=.74))
    s.cam((0, 40, 50, 1.24), (a, 70, 60, 1.36), (s.D, 0, 40, 1.24))

    # he brings the book
    s = f.shot(2, 5)
    s.add(*hall_(560, night=True, **STUDY))
    s.add(carpet_(), candle(1180, 720, .9))
    s.add(Node(rect(L, T, WIDE, HIGH, "#0b1238"), o=.42, size=.3).to(1.6, 1.8, o=0))
    man = s.add(poet(560, 830, s=1.24, front=(30, -108)))
    pal = s.add(friend(1240, 830, s=1.24, flip=-1, front=(66, -120), back=(48, -106)))
    tome_ = Node(tome(), 60, -124, s=.86, sx=-1, size=1.5)
    pal.hold.kids.insert(3, tome_)
    pal.walk(0, 1.5, x=760, pace=.5)
    pal.front.hold(1.5, 96, -128, .6)
    pal.back.hold(1.5, 80, -112, .6)
    tome_.to(1.5, .6, x=98, y=-134)
    man.front.hold(1.3, 78, -122, .7)
    man.back.hold(1.5, 62, -108, .7)
    man.head.to(2, .7, r=9)
    s.add(Node(None, 650, 660, glow=[360, "#fff0b0aa"], s=.3, o=0).to(1.7, 1.7, s=1.2, o=1))
    s.cam((0, 30, 50, 1.2), (s.D, 0, 70, 1.5))

    # the first line of a great book
    s = f.shot(3, 0, 1)
    s.add(*hall_(560, night=True, **STUDY))
    s.add(carpet_(), candle(1130, 720, 1.1))
    a = s.D * .45
    man = s.add(poet(620, 830, s=1.3, **{**writes, "front": (40, -130)}))
    s.add(desk(840))
    man.front.hand.add(pen())
    man.head.at["r"] = -5
    man.head.to(1.4, .7, r=10)
    man.front.hold(1.6, 104, -80, .7).shake(2.3, s.D, 8, .42)
    man.talk((a + .2, s.D - .5))
    s.add(Node(None, 840, 730, glow=[240, "#fff0b088"], o=0).to(a, 1.2, o=1))
    s.cam((0, 0, 30, 1.1), (s.D, -40, 90, 1.46))

    # an old heart grows young
    s = f.shot(3, 1)
    s.add(sky_("dawn"), sun(1240, 200), drift(170, 1, 300, 12), hills([ROCK[4], ROCK[0], ROCK[2]], 440, .35, 9), ground(640))
    s.add(trees(("blossom", 1010, 770, 520), ("cypress", 250, 750, 380)))
    old = s.add(priest(620, 826, 1, s=1.26, seated=True, front=(84, -84), back=(56, -70)))
    old.hold.at["r"] = 9
    old.lean(1.6, 0, 1).head.to(1.6, .8, r=-7)
    s.add(Node(more.book(0, 0), 738, 748, s=.86, size=1.5))
    for i, (x, n) in enumerate(((900, 0), (1040, 3))):
        kid = s.add(Person(x, 834, ("#c4382f", "#1f6f78")[i], None, ("cap", "none")[i], None, i == 1, s=.8, flip=-1, seated=True, front=(40, -70), back=(-30, -60), hatc="#e6bf73"))
        kid.front.hold(1.8 + i * .5, 44, -170, .5).hold(3 + i * .5, 40, -70, .6)
    old.front.hold(1.8, 70, -160, .7)
    old.talk((.2, s.D - .5))
    s.add(petals(900, 260, 1100, 34))
    s.cam((0, 0, 60, 1.24), (s.D, -10, 60, 1.38))

    # out of nothing: fire, air, water, earth
    s = f.shot(4, 0, 2)
    s.add(Node(rect(L, T, WIDE, HIGH, lg("#070918", "#141a3c")), size=.3))
    a = s.at(1) - 1.4
    s.add(Node(None, 800, 440, glow=[700, "#9fc0ff44"], s=.1, o=0).to(.3, 3, OUT, s=1, o=1), twinkle(46, o=0).to(.9, 1.6, o=1))
    s.add(sparks(800, 860, 1500, 760, 110, o=0).to(.1, 1, o=1).to(a + .2, 1.2, o=0))
    step = (s.D - a) / 5
    s.add(Node(None, 800, 200, glow=[420, "#f9a03c88"], o=0).to(a, .8, o=1), fire(800, 300, 620, 210, 15, 4, 30, o=0).to(a, .8, o=1))
    for i, (x, y, z, fl) in enumerate(((430, 440, 1.1, 1), (800, 410, 1.3, -1), (1190, 450, 1.1, 1))):
        s.add(Node(cloud(0, 0, z, fl, "#eef4fb", "#6d8fc4"), x, y, size=1.2, o=0).to(a + step, .8, o=1).swing("x", 40 * fl, 5 + i))
    s.add(Node(None, o=0, kids=[water(560, 190, "#6f9fcb", "#3f6f9f", depth=1)]).to(a + step * 2, .8, o=1))
    s.add(Node(rocks([(L, 740), (100, 720), (420, 750), (800, 716), (1180, 748), (1500, 720), (L + WIDE, 742)], 330, 120, [("#8a7a6a", "#5a4a40", "#33281f"), ("#9a8262", "#6a5238", "#3b2c1c")], 4), y=260, size=.9, depth=1).to(a + step * 3, 1.4, OUT, y=0))
    s.cam((0, 0, 0, 1.3), (s.D, 0, 0, 1.06))

    # the dome begins to turn
    s = f.shot(4, 2, 3)
    s.add(sky_("night"), twinkle(30))
    s.add(Node(wheel(), 800, 560, size=1.5, depth=.5).to(0, s.D + 2, LINEAR, r=64))
    s.add(Node(rocks([(L, 800), (100, 770), (420, 810), (800, 780), (1180, 812), (1500, 772), (L + WIDE, 800)], 260, 110, more.NIGHT, 3), size=.9))
    s.cam((0, 0, 40, 1.24), (s.D, 0, 0, 1.06))

    # mountains, streams and plants
    s = f.shot(4, 3, 4)
    s.add(sky_("dawn"), sun(1230, 210), drift(170, 1, 500, 12))
    s.add(Node(None, y=330, kids=[ridge([(L, 520), (140, 380), (380, 280), (620, 400), (860, 300), (1120, 420), (1380, 300), (L + WIDE, 500)], .4, 460, 124)]).to(0, 2.6, OUT, y=0))
    s.add(ground(650, flowers=False))
    s.add(Node(None, o=0, kids=[stream_([(860, 640), (800, 690), (900, 750), (780, 820), (840, 960)], 34)]).to(1.6, 1, o=1))
    s.add(Node(field(-200, 700, 1800, 980, 60, 1), o=0, size=.8).to(2.4, 1.2, o=1))
    for i, (kind, x, y, h) in enumerate((("cypress", 300, 780, 440), ("blossom", 540, 770, 400), ("cypress", 1120, 780, 400), ("blossom", 1330, 790, 460))):
        art = cypress(0, 0, h) if kind == "cypress" else blossom(0, 0, h, seed=i + 5)
        s.add(grow(Node(art, x, y, size=1.1), 2.2 + i * .45, 1.8))
    s.cam((0, 0, 0, 1.06), (s.D, 0, 50, 1.2))

    # the animals
    s = f.shot(4, 4, 5)
    s.add(sky_("day"), sun(260, 180), drift(170, 1, 700, 12), hills(None, 440, .35, 21), ground(640))
    s.add(trees(("blossom", 210, 760, 430), ("cypress", 1420, 760, 380)), water(840, 150, depth=1))
    big = s.add(elephant(1500, 742, .9, -1, more.TE))
    big.walk(0, s.D, x=1190, pace=1.1)
    for i in range(2):
        s.add(running_deer(-60 - i * 170, 760 + i * 30, .84).to(i * .2, s.D, LINEAR, x=760 - i * 190))
    s.add(lion(820, 800, .8, -1).swing("sy", .012, 2.4))
    s.add(extra(more.goat(0, 0), 1040, 820, .9, -1).swing("r", 3, 1.6))
    s.cam((0, -60, 50, 1.16), (s.D, 40, 60, 1.24))

    # human beings
    s = f.shot(4, 5)
    s.add(sky_("gold"), sun(800, 200, 1.4), hills([ROCK[4], ROCK[0], ROCK[2]], 440, .35, 9), ground(640))
    s.add(trees(("cypress", 420, 770, 520), ("cypress", 1190, 770, 520), ("cypress", 180, 760, 380), ("cypress", 1430, 760, 380)))
    a = s.D * .35
    s.add(Node(None, 800, 600, glow=[420, "#fff6c0aa"], o=.2).to(.2, 1.6, o=1))
    people = [folk(660, 822, 0), Person(930, 822, "#e9c98a", None, "none", None, True, motif=SPOTS, skin=more.SK2, s=1, flip=-1, front=(28, -108), back=(-24, -104)), folk(800, 834, 2, s=.64)]
    for i, p in enumerate(people):
        s.add(p)
        p.hold.at["r"] = 34
        p.head.at["r"] = 14
        p.lean(.2 + i * .25, 0, 1.1).head.to(.3 + i * .25, 1.1, r=-4)
    people[0].front.hold(a, 74, -156, .7)
    people[0].talk((a, s.D - .3))
    people[1].front.hold(a + 1.2, 70, -150, .7)
    people[2].front.hold(a + 1, 60, -180, .5)
    s.add(extra(more.goat(0, 0), 480, 832, .8).to(a + 1, .8, r=9), lion(1130, 838, .66, -1).to(a + 1.6, .8, r=-7))
    s.cam((0, 0, 60, 1.34), (s.D, 0, 40, 1.14))

    # back to the beginning
    s = f.shot(5, 0)
    s.add(*hall_(560, arch=(800, 460, 460), windows=(), **STUDY))
    s.add(carpet_(), Node(None, 800, 300, glow=[420, "#fff6c099"]))
    man = s.add(poet(540, 830, s=1.28, seated=True, front=(70, -96), back=(-40, -60)))
    s.add(desk(790)).kids.clear()
    a = s.D * .4
    s.add(Node(tome(), 790, 716, s=1.12, size=1.6).to(a, .4, o=0))
    s.add(Node(None, 790, 730, glow=[300, "#fff0b0bb"], o=0).to(a, 1, o=1))
    s.add(Node(more.book(0, 0), 790, 728, s=1.22, size=1.8, o=0).to(a - .1, .4, o=1))
    man.front.hold(a - .9, 120, -96, .6).hold(a + .2, 96, -110, .5).hold(a + 1.8, 88, -80, .7)
    man.head.to(.6, .5, r=8)
    man.talk((.3, s.D - 2.4))
    mountain = Node(lump(-60, 90, 130, 90, ROCK[2]) + lump(66, 92, 140, 84, ROCK[0]) + lump(0, 96, 170, 120, ROCK[3]), size=1.3)
    first = Person(0, 40, "#e9c98a", "#f3e3b8", "crown", "#4a3626", motif="#6b3a1c", s=.66, seated=True, front=(40, -70), back=(-40, -66))
    s.add(thought(830, 300, mountain, first, t=a + .8, s=.95))
    s.add(petals(800, 240, 1200, 28))
    s.cam((0, -40, 90, 1.5), (a, -20, 80, 1.36), (a + 2, 0, 14, 1.1), (s.D, 0, 10, 1.06))
    return f
