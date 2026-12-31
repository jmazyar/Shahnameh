"""The crown between two lions."""
from cast import *
from sets import *
from stage import Film
from kaveh import ox_mace
from lonbak import bahram, white_horse

TAN = "#dcaa80"


def prince(x, y, **k):
    """Bahram before he is king."""
    return bahram(x, y, "diadem", **k)


def yazdegerd(x, y, **k):
    return Person(x, y, "#3b2a4a", "#7c1f2c", "crown", "#4a3626", **{"s": 1.16, **k})


def khosrow(x, y, hat="turban", **k):
    """The old man whom the nobles chose."""
    return Person(x, y, "#5d5a8a", "#c98f28", hat, "#f7f3ea", **{"hatc": "#7a559c", "s": 1.08, **k})


def monzer(x, y, **k):
    """The king of the Arabs."""
    return Person(x, y, "#f3efe2", "#2f7a56", "turban", "#8d8478", **{"motif": "#c98f28", "hatc": "#1f6f78", "skin": TAN, "s": 1.12, **k})


def arab(x, y, n=0, **k):
    return knight(x, y, n, **{"hat": "turban", "skin": TAN, "beard": "#241914", **k})


def priest(x, y, **k):
    return Person(x, y, "#fbf6ea", None, "turban", "#f7f3ea", **{"hatc": "#d9a93a", "motif": "#d9c08a", "s": 1.1, **k})


def palm(x, y, h=380, lean=20):
    o = P(rib([(x, y), (x + lean * .3, y - h * .5), (x + lean, y - h)], [15, 10, 8]), "#a8743f", INK, 1.5) + "".join(P(f"M{x + lean * .6 * u * u - 11:.0f} {y - h * u:.0f}q11 9 22 0", "none", "#5a3620", 1.5) for u in (k / 14 for k in range(1, 14)))
    for a in range(9):
        w = math.radians(-190 + a * 25)
        X, Y = x + lean, y - h
        o += feather([(X, Y), (X + math.cos(w) * 70, Y + math.sin(w) * 60 - 16), (X + math.cos(w) * 132, Y + math.sin(w) * 84 + 34)], [6, 17, 1], "#3f7a4a", "#2f6239", 7, "#7fb04a", 1.1)
    return o + "".join(C(x + lean + q, y - h + 12, 8, "#b0643a", INK, 1.1) for q in (-13, 2, 15))


def chain(length, drop=16):
    n = max(2, int(length / 17))
    return "".join(P(f"M{i * 17:.0f} {drop * math.sin(math.pi * i / n):.0f}m-9 0a9 6 0 1 0 18 0a9 6 0 1 0 -18 0", "none", INK if q else "#aab6c4", 6 if q else 3) for q in (1, 0) for i in range(n + 1))


class Lion(Beast):
    """A lion that can roar: .roar(t0, t1)."""

    def __init__(self, x, y, s=1, flip=1, **k):
        super().__init__(more.lion(0, 0, 1, 1), x, y, s, flip, **k)
        self.shut = self.hold
        self.wide = Node(more.lion(0, 0, 1, 1, True), size=self.hold.size, o=0)
        self.hold = Node(None, kids=[self.shut, self.wide])
        self.kids = [self.hold]
        self.shut.swing("sy", .012, 2.3)

    def roar(self, t0, t1):
        self.wide.to(t0, .1, o=1).to(t1, .1, o=0)
        self.shut.to(t0, .1, o=0).to(t1, .1, o=1)
        self.hold.swing("x", 5, .24, 0, t0, t1).swing("r", 2, .5, 0, t0, t1)
        return self


def ivory(x, y, crown_=True, s=1.2, **k):
    """The ivory throne with the crown on a cushion."""
    top = Node(rect(-62, -64, 124, 34, "#c4382f", INK, 1.6) + rect(-55, -58, 110, 22, "none", GOLD, 2) + crown(0, -72, 2), size=1.5)
    a = seat(x, y, "#e9dcc0", s=s, kids=[top] if crown_ else [], **k)
    a.top = top
    return a


def field_of_tents(kind="gold", seed=0):
    return [sky(kind), drift(170, 1, 300, 9), far_hills([ROCK[4], ROCK[1], ROCK[3]], 420, .35, 30 + seed), meadow(640, "#dbe6b0", "#a9bf7c"), Node(more.tent(160, 720, 1.15, more.BL, more.YE) + more.tent(1440, 720, 1.15, more.GR, more.PK), depth=.85, size=.9), flag(420, 730, 270, "#c4382f", seed=1, depth=.85), flag(1200, 730, 270, "#7a559c", -1, seed=2, depth=.85)]


def film():
    f = Film("bahram-crown", "#6b2a1c")

    # Yazdegerd the Sinner
    s = f.shot(0, 0, 1)
    s.add(*hall(560, a="#5a3a5a", b="#8a2433", bg="#e3d0b0", night=True))
    s.add(rug(800, 640, 900, 200, "#3b2a4a", "#7c1f2c"), seat(1000, 742, "#3b2a4a", s=1.24))
    old = s.add(yazdegerd(1000, 695, s=1.2, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    old.front.hold(.4, 104, -160, .4).shake(.9, s.D, 12, .4)
    old.talk((.5, s.D - .6))
    poor = s.add(Person(620, 830, "#a88a5a", None, "none", "#8d8478", s=1.06, seated=True, front=(50, -120), back=(40, -110), motif="#b99762"))
    poor.head.to(.8, .5, r=14)
    for i, x in enumerate((480, 300)):
        g = s.add(soldier(x, 820 + i * 14, i, s=1.06))
        g.back.hand.add(spear())
        g.front.hold(1.6, 84, -120, .4)
    s.wash("#1a1030", (0, .22), (s.D, .3))
    s.cam((0, 0, 70, 1.2), (s.D, 20, 120, 1.4))

    # a boy among the Arabs
    s = f.shot(0, 1, 2)
    s.add(sky("day"), sun(300, 170), drift(170, 1, 700, 10), meadow(520, "#f6deb0", "#e6c08a", flowers=False, depth=.6, wavy=36))
    s.add(Node(palm(1330, 720, 400, 40) + palm(1470, 740, 330, -20) + more.tent(180, 710, 1.05, "#2f7a56", "#f0c25a"), depth=.85, size=.9), meadow(690, *SAND, step=130))
    a = s.D
    aim = rect(-6, 0, 12, 130, "#7a4a2a", INK, 1.5) + "".join(C(0, -30, q, c, INK, 1.5) for q, c in ((54, "#f7f3ea"), (38, "#c4382f"), (21, "#f7f3ea"), (9, "#c4382f")))
    s.add(Node(aim, 1330, 700, size=1.2))
    teacher = s.add(monzer(420, 826))
    boy = s.add(Horse(-200, 850, .68, 1, "#8a5a3c", "#d9762b", "#3b2016", robe="#c4382f", trousers="#2b4fa0", hat="diadem", front=(104, -190), back=(30, -170)))
    boy.gallop(0, 2.2, x=760, ease=OUT)
    boy.front.hand.add(bow(0, 0, 0, .9).to(3.1, .05, o=0), extra(scenes.bow(0, 0, 1, 0, 8), o=0).to(3.1, .05, o=1))
    boy.back.hold(2.2, 56, -188, .5).hold(3.1, 10, -180, .2)
    s.add(arrow(3.1, 880, 690, 1310, 672, .45))
    teacher.talk((.6, 2.4))
    teacher.front.hold(.6, 90, -160, .5).hold(3.6, 60, -220, .3).shake(4, a, 12, .4)
    teacher.back.hold(3.6, -60, -210, .3)
    boy.front.hold(4, 60, -260, .5)
    s.cam((0, -120, 70, 1.2), (2.4, 60, 70, 1.2), (s.D, 80, 105, 1.34))

    # the nobles choose another
    s = f.shot(0, 2)
    s.add(*hall(560, a="#2f7a56", b="#c98f28"))
    s.add(rug(), seat(800, 742, "#3b2a4a", s=1.2))
    a = s.at(1)
    s.add(Node(crown(0, 0, 1.8), 800, 640, size=1.6).to(a - .2, .05, o=0))
    men = [s.add(noble(x, 800 + (i % 2) * 24, i, s=1.04, flip=1 if x < 800 else -1)) for i, x in enumerate((330, 460, 1250, 1380))]
    for i, p in enumerate(men):
        p.talk((.4 + i * .5, 1.8 + i * .5))
        p.front.hold(.5 + i * .4, 80, -190, .3).shake(.9 + i * .4, a - .5, 18, .35)
        p.front.hold(a - .2 + i * .1, 40, -110, .5)
        p.lean(a + 2.2 + i * .1, 14, .5)
    lead = s.add(noble(620, 832, 3, s=1.1))
    lead.front.hold(a - 1, 100, -150, .5)
    gift = Node(crown(0, 0, 1.6), 0, -8, size=1.6, o=0).to(a - .2, .05, o=1).to(a + 2.1, .1, o=0)
    lead.front.hand.add(gift)
    old = s.add(khosrow(1090, 832, flip=-1))
    lead.turn(a - .3, 1)
    lead.walk(a, 1, x=880, pace=.4)
    lead.front.hold(a + 1.1, 96, -220, .7)
    old.head.to(a + 1, .5, r=8)
    crowned = s.add(khosrow(1090, 832, "crown", flip=-1, o=0).to(a + 2.1, .15, o=1))
    old.hide(a + 2.12, .15)
    crowned.front.hold(a + 2.4, 50, -130, .5)
    lead.front.hold(a + 2.4, 40, -110, .5)
    lead.lean(a + 2.5, 14, .5)
    s.cam((0, 0, 45, 1.12), (a, 60, 70, 1.2), (s.D, 160, 115, 1.38))

    # an army that does not want war
    s = f.shot(1, 0, 1)
    s.add(sky("gold"), sun(1240, 180), drift(170, 1, 300, 10), far_hills([ROCK[1], ROCK[3]], 420, .35, 34), meadow(650, *SAND, step=110))
    for i, (x, y) in enumerate(((-560, 760), (-420, 790), (-280, 760), (-660, 806))):
        r = s.add(arab(x, y, i, s=.56))
        r.front.hand.add(spear(220))
        r.front.hold(.1, 60, -250, .1)
        r.step(0, 2.4, x=x + 660, period=.75)
        r.front.hold(3.2 + i * .1, 96, -110, .6)
    s.add(dustcloud(-160, 800, 700).to(0, 2.4, LINEAR, x=400))
    hero = s.add(white_horse(-120, 852, rider=True, hat="diadem"))
    hero.step(0, 2.4, x=700, period=.75)
    hero.front.hold(2.2, 70, -260, .5)
    hero.head.talk((2.8, s.D - .3))
    men = [s.add(noble(x, 800 + (i % 2) * 24, i, s=1.02, flip=-1)) for i, x in enumerate((1130, 1250, 1370))]
    for i, p in enumerate(men):
        p.lean(.6 + i * .1, -7, .5).lean(3.4 + i * .1, 6, .6)
        p.front.hold(.6, 60, -170, .4).hold(3.4, 36, -110, .6)
    s.cam((0, -100, 50, 1.14), (s.D, 60, 100, 1.32))

    # those whom his father had hurt
    s = f.shot(1, 1, 3)
    s.add(*field_of_tents("dusk", 1))
    a = s.at(1)
    hero = s.add(prince(1150, 826, flip=-1))
    lead = s.add(noble(960, 820, 3, s=1.08, flip=-1))
    lead.front.hold(.4, 96, -140, .5)
    lead.talk((.3, a - .5))
    wrap = P(rib([(0, -12), (0, 6), (1, 15)], [9, 9, 5], 8), "#f7f3ea", INK, 1.2) + P("M-8 -4L8 0M-8 4L8 8", "none", "#b9a98a", 1.3)
    band = P(cr([(-21, -34), (0, -38), (21, -34), (21, -23), (0, -25), (-21, -22)], True), "#f7f3ea", INK, 1.2)
    ears = P(cr([(-24, -12), (-20, -46), (0, -56), (22, -46), (24, -34), (0, -42), (-13, -30), (-14, -8)], True), "#f7f3ea", INK, 1.2)
    hurt = [s.add(Person(x, 828 - i % 2 * 12, c, None, "none", b, s=1.05, motif="#b99762", sash="#8a7a5a", front=(40, -130), back=(20, -120))) for i, (x, c, b) in enumerate(((330, "#a88a5a", "#8d8478"), (520, "#8a7a6a", "#f7f3ea"), (710, "#9a8a6a", "#4a3626")))]
    for q in (hurt[0].front, hurt[0].back):
        q.hand.add(Node(wrap, 0, 0, size=1.5))
    hurt[1].head.add(Node(band, 0, 0, size=1.6))
    hurt[2].head.add(Node(ears, 0, 0, size=1.6))
    hurt[1].front.hand.add(Node(P("M0 -30V124", "none", INK, 7) + P("M0 -30V124", "none", "#a8743f", 4), size=1.2))
    for i, p in enumerate(hurt):
        t = a * (i + .6) / 3.4
        p.walk(t, .9, x=p.at["x"] + 60, pace=.45)
        p.lean(t + .9, 9, .5)
        lead.front.hold(t, 96, -120 - i * 14, .4)
    hurt[0].front.hold(a * .3, 70, -150, .6)
    hurt[0].back.hold(a * .3, 50, -160, .6)
    hurt[1].front.hold(a * .5, 56, -110, .5)
    hurt[2].back.hold(a * .75, -26, -200, .6)
    hero.lean(a - .2, -10, .3)
    hero.front.hold(a - .2, 60, -190, .3).hold(a + 1.2, 22, -150, .5)
    hero.back.hold(a - .2, -50, -180, .3)
    hero.head.to(a + 1.2, .5, r=14)
    s.cam((0, -240, 105, 1.34), (a - .4, -20, 105, 1.34), (s.D, 50, 105, 1.34))

    # his house was a prison to me
    s = f.shot(1, 3)
    s.add(*field_of_tents("dusk", 1))
    a, b = s.at(0, .5), s.at(1)
    hero = s.add(prince(800, 828, s=1.2))
    for i, x in enumerate((330, 470, 1130, 1270)):
        p = s.add(noble(x, 810 + (i % 2) * 20, i, s=1.02, flip=1 if x < 800 else -1))
        p.front.hold(.6 + i * .2, 24, -140, .6)
        p.head.to(a + i * .2, .5, r=10)
    hero.talk((.2, b - .3))
    hero.front.hold(.4, 80, -130, .5).hold(a, 20, -146, .6)
    jail = P(archp(-105, 100, 210, 250), "#1b1730", "#8793a3", 9)
    bars = "".join(P(f"M{x} 98V-100", "none", INK, 11) + P(f"M{x} 98V-100", "none", "#8793a3", 6) for x in (-62, -21, 21, 62)) + P("M-104 0H104", "none", "#8793a3", 6)
    child = Person(0, 96, "#c4382f", "#2b4fa0", "diadem", None, s=.62, front=(30, -130), back=(-26, -130))
    child.head.at["r"] = 10
    s.add(thought(1080, 312, Node(jail, size=1), child, Node(bars, size=1), t=a - .8, s=.72).to(b - .2, 1, o=0))
    hero.head.to(b, .6, r=-10)
    hero.front.hold(b, 60, -194, .8)
    hero.back.hold(b, 40, -190, .8)
    hero.talk((b + .5, s.D - .5))
    s.add(Node(None, 800, 640, glow=[400, "#fff0b077"], o=0).to(b, 1.4, o=1))
    s.cam((0, 40, 60, 1.16), (b, 60, 70, 1.2), (s.D, 0, 130, 1.46))

    # the offer
    s = f.shot(2)
    s.add(sky("day"), sun(260, 170), drift(170, 1, 900, 10), far_hills(None, 420, .35, 31), meadow(640))
    s.add(Node(more.tent(1440, 720, 1.15, more.GR, more.PK), depth=.85, size=.9), trees(("cypress", 90, 750, 380)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    hero = s.add(prince(480, 828, s=1.18))
    men = [s.add(noble(x, 806 + (i % 2) * 24, i, s=1.04, flip=-1)) for i, x in enumerate((960, 1090, 1220))]
    old = s.add(khosrow(800, 830, "crown", flip=-1))
    hero.talk((.3, b - .2))
    hero.front.hold(.3, 90, -140, .5).hold(1.8, 70, -226, .5).hold(a, 100, -180, .4).shake(a + .4, b - .3, 12, .5)
    picture = Node(None, kids=[Node(G(more.throne(200, 214, "#e9dcc0"), "translate(0 100) scale(.6)") + crown(0, 22, 1.5), size=1.3), Node(more.lion(-128, 100, .55, 1, True), size=1.3, o=0).to(2.4, .4, o=1), Node(more.lion(128, 100, .55, -1, True), size=1.3, o=0).to(3, .4, o=1)])
    s.add(thought(790, 262, picture, t=1, s=1).to(c - .3, .8, o=.0))
    for i, p in enumerate((*men, old)):
        p.lean(2.6 + i * .1, -8, .3).lean(3.8 + i * .1, 0, .5)
        p.talk((b - .9 + i * .3, b + .6 + i * .2)) if i < 3 else None
        p.nod(b + i * .15, 14, .4)
        p.front.hold(b + i * .1, 84, -140, .4).hold(c + .4, 20, -140, .5)
    hero.front.hold(c - .2, 22, -148, .6)
    hero.back.hold(c - .2, 6, -140, .6)
    hero.head.to(c, .6, r=-8)
    s.add(Node(None, 480, 600, glow=[360, "#fff0b088"], o=0).to(c, 1, o=1))
    s.cam((0, -60, 50, 1.14), (b, 40, 50, 1.14), (s.D, -120, 120, 1.4))

    # let him go first
    s = f.shot(3, 0, 4)
    s.add(*field_of_tents())
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(ivory(800, 740))
    for q in (-1, 1):
        cat = s.add(Lion(800 + 900 * q, 800, .96, -q))
        cat.walk(0, 1.9, x=800 + 270 * q)
        cat.to(2, .3, sx=q)
        cat.roar(2.4 - q * .2, a - .1)
        cat.roar(b + 1 + q * .3, b + 2.2)
        s.add(Node(chain(250, 30), 800 + 110 * q, 716, sx=q, size=1.2, o=0).to(2.3, .2, o=1))
        keep = s.add(Person(800 + 1080 * q, 760, "#8a5a3c", None, "cap", None, s=.96, flip=-q, hatc="#2f7a56"))
        keep.front.hold(.1, 80, -120, .1)
        keep.walk(0, 1.9, x=800 + 470 * q).turn(2.1, q)
        keep.walk(2.2, 1.4, x=800 + 1080 * q, pace=.36)
    old = s.add(khosrow(60, 832, "crown"))
    hero = s.add(prince(1390, 832, flip=-1))
    old.walk(.6, 1.4, x=240)
    old.lean(a + .1, -10, .3).lean(b, 0, .5)
    old.front.hold(a + .1, 60, -180, .3).hold(b, 24, -140, .5).hold(c, 100, -150, .4)
    old.back.hold(a + .1, -50, -170, .3).hold(b, -36, -104, .5)
    old.head.to(b, .4, r=8).to(b + 1.4, .4, r=0)
    old.talk((b, s.D - .2))
    old.walk(c + .3, 1, x=190)
    hero.nod(c + .5)
    s.cam((0, 0, 45, 1.12), (a, -110, 70, 1.2), (c, -120, 80, 1.24), (s.D, 0, 40, 1.1))

    # the mace and the prayer
    s = f.shot(3, 4)
    s.add(*field_of_tents("dawn", 2))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(ivory(1500, 740, s=1))
    s.add(Lion(1290, 790, .8, -1))
    squire = s.add(soldier(330, 820, 2, s=1.02, beard=None))
    club = ox_mace(1.05, 20)
    hero = s.add(prince(560, 830, s=1.18))
    squire.front.hand.add(ox_mace(.95, 20).to(.9, .1, o=0))
    squire.front.hold(.1, 80, -140, .5).hold(1.1, 40, -110, .4)
    hero.turn(.01, -1)
    hero.front.hand.add(club.to(.01, .01, o=0).to(.9, .1, o=1).to(c - .3, .3, o=0))
    hero.front.hold(.3, 90, -150, .5).hold(1.4, 66, -132, .5)
    hero.turn(1.5, 1)
    good = s.add(priest(1080, 828, flip=-1))
    good.walk(.6, 1.6, x=830)
    good.talk((a, c - .3))
    good.front.hold(a, 80, -190, .5).shake(a + .6, b - .2, 9, .5).hold(b, 60, -130, .5)
    down = prince(570, 834, s=1.18, seated=True, front=(56, -178), back=(40, -172), o=0)
    hero.hide(c - .1, .25)
    s.add(down.show(c - .1, .25))
    s.add(extra(ox_mace(1.05).art, 480, 832, 1.05, r=-88, o=0).to(c - .1, .25, o=1))
    down.head.to(c, .5, r=-9)
    down.head.shut(c + .4, s.D - 1)
    down.talk((c + .5, s.D - .8))
    good.front.hold(c, 24, -146, .6)
    good.back.hold(c, 6, -140, .6)
    good.head.to(c, .5, r=10)
    s.add(Node(None, 580, 640, glow=[380, "#fff0b099"], o=0).to(c, 1.2, o=1))
    s.cam((0, -140, 80, 1.24), (a, -90, 80, 1.24), (c, -90, 105, 1.34), (s.D, -180, 140, 1.5))

    # two lions
    s = f.shot(4, 0, 3)
    s.add(*field_of_tents())
    a, b = s.at(1), s.at(2)
    for i, x in enumerate((1250, 1360, 1470)):
        p = s.add(noble(x, 740 + (i % 2) * 14, i, s=.86, flip=-1))
        for t in (a + .8, b + .8):
            p.front.hold(t + i * .1, 50, -210, .3).hold(t + 1.2 + i * .1, 30, -120, .5)
            p.lean(t, -7, .3).lean(t + 1.2, 0, .5)
    s.add(ivory(960, 740))
    one, two = Lion(660, 806, 1, -1), Lion(1240, 806, 1, -1)
    rope1, rope2 = Node(chain(150), 730, 730, size=1.2), Node(chain(130), 1050, 720, size=1.2)
    s.add(rope1, rope2, two, one)
    hero = s.add(prince(-40, 832, s=1.18))
    club = ox_mace(1.05, 20)
    hero.front.hand.add(club)
    hero.front.hold(.1, 66, -132, .1)
    hero.walk(0, a - .1, x=250, pace=.7)
    one.roar(.6, a + .7)
    two.roar(1.4, 2.4)
    rope1.to(a - .1, .5, IN, y=812, x=770, r=6)
    hero.front.hold(a - .5, 20, -240, .4)
    club.to(a - .5, .4, r=160).to(a + 1.6, .5, r=20).to(b, .4, r=160).to(b + 2, .5, r=20)
    t = a + .6
    one.to(a, .5, IN, x=560, y=806).to(a + .1, .5, OUT, y=690, r=14, x=500).to(t, .3, IN, y=740, x=440)
    hero.front.hold(t - .05, 112, -150, .16, IN)
    s.add(flash(t + .1, .7))
    one.to(t + .15, .35, OUT, y=600, sy=0).to(t + .5, .35, IN, y=640, sy=-1, r=-12, x=600).to(t + 1.6, .8, o=0)
    hero.front.hold(t + 1, 66, -132, .5)
    hero.walk(t + 1.1, max(.8, b - t - 1.2), x=470, pace=.5)
    rope2.to(b - .1, .5, IN, y=812, r=6)
    two.roar(b - .4, b + 1)
    two.to(b - .1, .6, LINEAR, x=1080, y=800).to(b + .5, .4, OUT, y=660, r=12, x=860).to(b + .9, .25, IN, y=740, x=680)
    hero.front.hold(b, 20, -240, .4).hold(b + .95, 112, -150, .16, IN)
    s.add(flash(b + 1.1, .7))
    two.to(b + 1.15, .35, OUT, y=600, sy=0).to(b + 1.5, .35, IN, y=640, sy=-1, r=-12, x=850).to(b + 2.6, .8, o=0)
    hero.front.hold(b + 2, 66, -132, .5)
    s.cam((0, -60, 50, 1.14), (a, -160, 80, 1.24), (b, -60, 70, 1.2), (s.D, 0, 80, 1.24))

    # King Bahram
    s = f.shot(4, 3)
    s.add(*field_of_tents("day", 3))
    a, b = s.at(1), s.at(2)
    chair = s.add(ivory(800, 742, s=1.24))
    chair.top.to(.7, .2, o=0)
    crowd_ = [s.add((lady if i % 3 == 2 else noble)(x, 786 + (i % 2) * 14, i, s=.98, flip=1 if x < 800 else -1)) for i, x in enumerate((180, 300, 420, 1200, 1320, 1440))]
    hero = s.add(prince(560, 800, s=1.18))
    hero.walk(0, .7, x=790, y=770, pace=.35)
    hero.hide(.8, .2)
    sat = s.add(prince(800, 695, s=1.2, seated=True, front=(56, -80), back=(-54, -70), o=0).to(.75, .2, o=1))
    held = Node(crown(0, 0, 1.4), 0, -12, size=1.6, o=0).to(.9, .1, o=1).to(2.35, .1, o=0)
    sat.front.hand.add(held)
    sat.front.hold(1.1, 40, -262, .8)
    sat.back.hold(1.1, -34, -262, .8)
    king_ = s.add(bahram(800, 695, s=1.2, seated=True, front=(40, -200), back=(-34, -200), o=0).to(2.3, .15, o=1))
    sat.hide(2.32, .15)
    king_.front.hold(2.6, 56, -80, .7)
    king_.back.hold(2.6, -54, -70, .7)
    s.add(Node(None, 800, 420, glow=[320, "#ffe9a088"], o=0).to(2.3, .5, o=1).to(4, 1, o=.4))
    old = s.add(khosrow(1080, 834, flip=-1))
    kneel = s.add(khosrow(1060, 836, flip=-1, seated=True, front=(60, -100), back=(46, -96), o=0).to(a + .7, .25, o=1))
    old.lean(a, 16, .6)
    old.hide(a + .72, .25)
    kneel.lean(a + 1, 26, .6)
    king_.front.hold(a + 1.2, 96, -120, .5)
    kneel.lean(b, 0, .6)
    king_.front.hold(b, 100, -170, .5)
    king_.back.hold(b, -100, -170, .5)
    king_.talk((b, b + 2.4))
    for i, p in enumerate(crowd_):
        p.lean(a + .8 + i * .12, 14, .5).lean(b + .6, 0, .4)
        p.front.hold(b + .7 + i * .1, 60, -226, .4).shake(b + 1.2, s.D, 14, .45)
        p.back.hold(b + .7 + i * .1, -56, -222, .4)
    s.add(petals(800, 200, 1500, 44, o=0).to(b, 1, o=1))
    s.cam((0, -20, 95, 1.3), (a, 60, 95, 1.3), (b + 1, 0, 70, 1.2), (s.D, 0, 45, 1.12))
    return f
