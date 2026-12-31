"""Shapur, king in the cradle, and Malekeh."""
import random
from cast import *
from sets import *
from stage import Film
from ctesiphon import hanging_crown
from houman import armour
from manuchehr import aim, later
from shapur_birth import shapur as old_shapur
from shirin import cup

RED, GREEN, BLUE, TEAL, YELLOW, WHITE = "#c4382f", "#2f7a56", "#2b4fa0", "#1f6f78", "#f0c25a", "#fbf0dc"
TAN, BLACK = "#dcaa80", "#2b2a36"
NOBLES = [(BLUE, "#d9762b", RED, "#241914"), ("#7a559c", YELLOW, GREEN, "#8d8478"), (GREEN, RED, YELLOW, "#4a3626"), ("#c98f28", BLUE, "#d9762b", "#1b1420")]


def great(x, y, n=0, **k):
    """The nobles of the painting."""
    robe, coat, hatc, beard = NOBLES[n % 4]
    return Person(x, y, robe, coat, "turban", beard, **{"hatc": hatc, "sash": GOLD, "s": 1.06, "front": (30, -108), "back": (-26, -104), **k})


def shahru(x, y, **k):
    """The old priest who rules for the child."""
    return Person(x, y, WHITE, TEAL, "turban", "#f7f3ea", **{"hatc": GOLD, "sash": GOLD, "s": 1.12, "front": (34, -108), "back": (-28, -104), **k})


def mother(x, y, **k):
    return Person(x, y, BLUE, WHITE, "veil", female=True, **{"hatc": "#d9762b", "step": 14, "s": 1.12, "front": (28, -108), "back": (-24, -104), **k})


def shapur(x, y, **k):
    return Person(x, y, "#8a2433", GREEN, "crown", **{"beard": "#241914", "motif": "#f0d078", "s": 1.14, **k})


def little(x, y, **k):
    """Shapur when he is five."""
    return shapur(x, y, **{"beard": None, "s": .72, **k})


def black(p):
    """A shirt of black mail."""
    armour(p, BLACK)
    p.mail.art = p.mail.art.replace("#dfe7ee", "#6d7086")
    return p


def dark_shapur(x, y, **k):
    """Shapur in black armour."""
    return black(Person(x, y, BLACK, None, "crown", "#241914", **{"motif": "#8793a3", "s": 1.16, "front": (34, -108), "back": (-28, -102), **k}))


def dark_rides(x, y, **k):
    return black(Horse(x, y, **{"s": .8, "col": "#e9e2d6", "cloth": "#8a2433", "mane": "#b9ada0", "robe": BLACK, "trousers": "#4a4a58", "hat": "crown", "beard": "#241914", "motif": "#8793a3", **k}))


def bearer_rides(x, y, h=250, **k):
    """The rider with the black flag."""
    a = Horse(x, y, **{"s": .7, "col": "#8a5a3c", "cloth": GREEN, "mane": "#3b2016", "robe": "#4a4a58", "trousers": "#8a2433", "hat": "helmet", "beard": "#241914", "front": (98, -160), **k})
    a.front.hand.add(extra(more.banner(0, 0, h, BLACK), 0, 70))
    return a


def tayer(x, y, **k):
    return Person(x, y, "#5a3a5a", "#c47a35", "crown", "#241914", **{"skin": TAN, "s": 1.14, **k})


def nusheh(x, y, **k):
    return Person(x, y, "#a8396b", None, "veil", female=True, **{"hatc": "#f3e2c2", "motif": WHITE, "step": 14, "s": 1.06, "front": (28, -108), "back": (-24, -104), **k})


def malekeh(x, y, hat="veil", **k):
    return Person(x, y, "#d9a93a", "#c4382f", hat, female=True, **{"hatc": "#fbf6ea", "motif": WHITE, "step": 14, "s": 1.1, "front": (28, -108), "back": (-24, -104), **k})


def nurse(x, y, **k):
    return Person(x, y, "#5d5a8a", None, "veil", female=True, **{"hatc": "#8d8478", "hair": "#d9d2c6", "motif": "#c9b0a0", "s": 1.04, "front": (34, -108), "back": (-24, -104), **k})


def babe(x, y, s=1, **k):
    """The baby of the painting, bound in silk."""
    d = cr([(-104, 4), (-84, -20), (-30, -34), (26, -36), (48, -22), (52, 6), (44, 30), (0, 34), (-60, 26), (-98, 20)], True)
    bands = "".join(P(cr([(q, -44), (q + 18, -4), (q - 2, 40)]), "none", c, w) for q in (-88, -58, -28, 2) for c, w in ((INK, 12), (GOLD, 9), (RED, 2)))
    o = cloth(d, "#fff3dc", RED, 17) + clip(d, bands) + P(d, "none", INK, 1.8) + C(76, -4, 31, "#fff3dc", INK, 1.7) + C(78, -4, 24, "#f6d9bd", INK, 1.3)
    look = "".join(C(a, 3, 3.6, "#eb9a86") for a in (-13, 13)) + P("M-14 -5q5 -4 9 0q-4 3 -9 0ZM5 -5q5 -4 9 0q-4 3 -9 0Z", "#fff", INK, 1.1) + C(-9, -5, 2.2, "#111") + C(10, -5, 2.2, "#111")
    look += P("M-15 -11q5 -4 10 -1M5 -12q5 -3 10 1", "none", INK, 1.4) + P("M0 -2q3 4 -1 5", "none", INK, 1.1) + P("M-5 9q5 5 10 0", "none", RED, 2.2) + P("M-3 -23q7 3 4 9q-3 3 -5 0", "none", INK, 1.6)
    return Node(o + G(look, "translate(78 -4) rotate(8)"), x, y, s=s, size=max(1.1, 1.2 * s), **k)


def cradled(p, s=.62):
    """The baby in someone's arms."""
    b = babe(16, p.top + 84, s, r=-10)
    p.hold.kids.insert(3, b)
    p.front.hold(0, 62, p.top + 98, .01)
    p.back.hold(0, 4, p.top + 102, .01)
    return b


def wide_throne(x=800, y=790, s=1):
    """His father's throne. Whoever sits on it has the feet at y - 132 * s."""
    o = P("M-150 -120L-164 -238C-164 -270 -128 -262 -120 -292C-104 -270 -70 -272 -54 -300C-40 -318 -14 -318 0 -348C14 -318 40 -318 54 -300C70 -272 104 -270 120 -292C128 -262 164 -270 164 -238L150 -120Z", GOLD, INK, 2.2)
    o += P("M-134 -124L-146 -232C-112 -240 -96 -252 -60 -260C-36 -276 -16 -284 0 -304C16 -284 36 -276 60 -260C96 -252 112 -240 146 -232L134 -124Z", BLUE, "#7d5312", 2) + vine(-134, -222, 134, -222, 15, GOLD, 54, "#e6c36a")
    o += rect(-176, -126, 352, 96, GOLD, INK, 2.2) + rect(-164, -104, 328, 62, "#8a2433", INK, 1.4) + vine(-160, -73, 160, -73, 19, GOLD, 60, "#e6c36a") + "".join(P(f"M{a} -30L{a - 6} 4H{a + 22}L{a + 16} -30Z", GOLD, INK, 1.6) for a in (-170, 154))
    o += cloth(cr([(-160, -142), (-60, -154), (90, -156), (166, -142), (170, -118), (0, -110), (-166, -116)], True), RED, GOLD, 18)
    return Node(o, x, y, s=s, size=1.2 * s)


def court():
    """The hall of the painting: a cream niche in dark blue, windows to the garden, a floor of six-sided tiles."""
    o = tiles(L, T, WIDE, 560 - T, RED, TEAL, "#f3cdb8", 30) + rect(L, 58, WIDE, 56, "#1a3277", GOLD, 2.4) + vine(L + 8, 86, L + WIDE - 8, 86, 20, GOLD, 82, "#e6c36a")
    o += rect(500, 114, 600, 446, "#1a3277", GOLD, 5) + "".join(vine(508, y, 1092, y, 17, GOLD, 64, "#8fb3e6", ("#d8432f", "#f3efe2", "#e58aa0")) for y in range(146, 560, 44))
    o += P(archp(540, 560, 520, 420), GOLD, INK, 2) + P(archp(554, 560, 492, 402), "#fbf4e4", INK, 1.6)
    for x in (180, 1420):
        d = archp(x - 92, 516, 184, 360)
        view = rect(x - 100, 100, 200, 420, lg("#1c2f7c", "#4a72c4", "#cfe2ee")) + rect(x - 100, 420, 200, 100, "#e2bd62") + cypress(x - 40, 500, 250) + blossom(x + 34, 508, 230, seed=x % 9)
        o += P(archp(x - 104, 522, 208, 384), GOLD, INK, 2) + clip(d, view) + P(d, "none", INK, 1.6)
    floor = rect(L, 560, WIDE, 520, "#a9cfcb") + "".join(P("M" + "L".join(f"{L + X * 45 + (j % 2) * 22.5 + math.sin(t * math.pi / 3) * 26:.1f} {560 + j * 39 + math.cos(t * math.pi / 3) * 26:.1f}" for t in range(6)) + "Z", "none", "#5f9f9f", 1.4) for j in range(14) for X in range(47))
    return [Node(o, depth=.8, size=.75), Node(clip(f"M{L} 560h{WIDE}v520h{-WIDE}Z", floor) + rect(L, 546, WIDE, 16, "#7c1f2c", GOLD, 2), depth=.95, size=.75)]


def gems(x, y, w=120, vy=170, n=26, **k):
    """Gold and jewels that rain down."""
    return Node(None, x, y, dust=dict(n=n, box=[-w / 2, -10, w / 2, 10], vy=vy, sway=6, life=1, size=[4, 7], colors=[GOLD, "#f0d078", "#dfe7ee", RED, BLUE, "#2f7a56"]), **k)


def bridge(seed=0):
    """A stone bridge over the whole stage; people walk on y = 0. Returns the bridge and its near railing."""
    o = "".join(P(f"M{x} 26V210H{x + 60}V26Z", "#d8bf97", INK, 1.8) for x in range(L, L + WIDE, 260))
    o += clip("".join(f"M{x} 20H{x + 260}V210H{x + 230}V150A100 92 0 0 0 {x + 30} 150V210H{x}Z" for x in range(L + 30, L + WIDE, 260)), brick(L, 20, WIDE, 200))
    o += "".join(P(f"M{x + 60} 214V150A100 92 0 0 1 {x + 260} 150V214", "none", INK, 2) for x in range(L, L + WIDE, 260)) + rect(L, 8, WIDE, 20, "#f3e2c2", INK, 1.8)
    rail = rect(L, -34, WIDE, 9, "#c98f5a", INK, 1.6) + "".join(rect(x, -36, 9, 46, "#a8653a", INK, 1.3) for x in range(L, L + WIDE, 52))
    return Node(o, size=1), Node(rail, size=1)


def brick(x, y, w, h):
    return rect(x, y, w, h, "#e2c79a") + "".join(P(f"M{x} {y + r * 24}H{x + w}", "none", "#b98f5a", 1.1) + "".join(P(f"M{x + (r % 2) * 25 + i * 50} {y + r * 24}v24", "none", "#b98f5a", 1.1) for i in range(int(w / 50) + 1)) for r in range(int(h / 24) + 1))


def walker(n, x, y, s=.62, **k):
    """Traders and workmen on their way home."""
    robe, hat, hatc, beard = [("#8a5a3c", "cap", "#d9762b", "#4a3626"), (RED, "turban", GREEN, "#241914"), (TEAL, "veil", "#f7f3ea", None), ("#d9762b", "cap", BLUE, None), ("#5d5a8a", "turban", YELLOW, "#8d8478"), (GREEN, "veil", "#f3a9c0", None)][n % 6]
    p = Person(x, y, robe, None, hat, beard, hat == "veil", hatc=hatc, s=s, front=(34, -116), back=(-26, -108), **k)
    if n % 3 == 0:
        p.hold.kids.insert(0, Node(P(cr([(-30, 0), (-34, -44), (-10, -64), (14, -60), (30, -34), (26, 0)], True), "#d9b27a", INK, 1.8) + P("M-14 -62L-4 -52L10 -60", "none", "#7a4a2a", 3), -34, -128, size=.9))
    return p


def fortress(gate=True, night=False):
    """The wall of the fortress with its gate; .leaf is the door."""
    o = brick(-900, -330, 2100, 520) + rect(-906, -330, 2112, 34, "#1a3277", GOLD, 2) + vine(-900, -313, 1200, -313, 11, GOLD, 60, "#e6c36a") + merlons(-900, -330, 2100, TEAL, 50)
    for x in (-250, 170):
        o += brick(x, -460, 110, 480) + rect(x - 8, -462, 126, 26, "#1a3277", GOLD, 2) + merlons(x - 6, -462, 122, TEAL, 40) + P(archp(x + 32, -330, 46, 80), "#3a2a20", GOLD, 4)
    o += P(archp(-118, 4, 236, 290), GOLD, INK, 2.4) + P(archp(-104, 4, 208, 272), "#ffdf94" if gate == "light" else "#241a20", INK, 1.8)
    leaf = clip(archp(0, 0, 208, 272), rect(0, -280, 208, 290, "#7a3b22") + "".join(P(f"M{q} 0V-270", "none", "#4a2414", 3) for q in range(26, 208, 26)) + "".join(rect(0, q, 208, 13, "#8793a3", INK, 1.2) for q in (-60, -150))) + P(archp(0, 0, 208, 272), "none", INK, 2)
    a = Node(o, size=1)
    a.leaf = Node(leaf, -104, 4, size=1.05)
    return a.add(a.leaf)


def tent_lamp(x, y):
    return Node(P("M0 -60V0", "none", INK, 4) + P("M-16 0H16L22 34Q0 46 -22 34Z", GOLD, INK, 1.6) + P("M-13 6H13L17 30Q0 38 -17 30Z", "#ffe9a0"), x, y, size=1.3, kids=[Node(None, 0, 18, glow=[190, "#f9b84c55"]).swing("s", .06, .9)])


def film():
    f = Film("shapur-child", "#7c1f2c")
    palace, carpet_ = court(), rug(800, 640, 1000, 230)
    seat_ = wide_throne()

    # a king without a son
    s = f.shot(0, 0, 2)
    a = s.at(1)
    s.add(*palace, carpet_, seat_)
    old = s.add(Person(800, 658, "#c98f28", "#8a2433", "crown", "#4a3626", s=1.16, seated=True, front=(56, -76), back=(-54, -70)))
    old.head.to(.4, 1.4, r=13).shut(1.5)
    old.lean(.6, 8, 1.4)
    s.wash("#120a20", (0, 0), (1.5, 0), (2.5, .92), (3, .92), (4, .25), (s.D, .25))
    old.hide(2.5, .2)
    s.add(later(Node(crown(0, 0, 1.7), 800, 640, size=2), 2.5))
    for i, x in enumerate((330, 470, 1130, 1270)):
        p = s.add(great(x, 806 + (i % 2) * 22, i, flip=1 if x < 800 else -1))
        p.head.to(2.6 + i * .15, .7, r=15)
        p.front.hold(a + i * .35, 22, -176, .6)
        p.back.hold(a + i * .35, -8, -150, .6)
        p.lean(a + .4 + i * .3, 9, .8)
        p.hold.swing("r", 1.6, 1.6, i * .2, a + 1, s.D)
    s.cam((0, 0, 60, 1.16), (s.D, 0, 80, 1.42))

    # as bright as the moon
    s = f.shot(0, 2, 3)
    s.add(sky("night"), twinkle(36), moonlight(1130, 190))
    s.add(trees(("cypress", 160, 700, 420), ("blossom", 420, 690, 330), ("cypress", 1440, 700, 440), ("blossom", 1290, 690, 300)), meadow(630, "#6f9f88", "#4b7a72"))
    s.add(Node(P(cr([(-200, 0), (-110, -30), (60, -34), (200, -8), (130, 30), (-110, 34)], True), "#4a72b4", "#dfeaf3", 5) + P("M-120 0q40 -9 80 0t80 0M-60 16q40 -9 80 0", "none", "#cfe0f6", 2.4), 800, 700, size=1.1))
    s.add(Node(None, 960, 650, glow=[330, "#e8ecff77"]).to(0, s.D, x=870))
    girl = s.add(mother(1120, 806, flip=-1, front=(34, -92), back=(14, -84)))
    girl.walk(0, 2.6, x=890, pace=.55)
    girl.head.to(2.6, .8, r=7)
    man = s.add(shahru(150, 820))
    man.walk(.4, 2.1, x=500, pace=.5)
    man.front.hold(2.9, 60, -186, .5).hold(4.6, 26, -140, .6)
    man.back.hold(2.9, -50, -170, .5).hold(4.6, 10, -132, .6)
    man.lean(4.6, 17, .8)
    s.cam((0, 80, 60, 1.2), (s.D, -40, 95, 1.42))

    # gold and silver over the crown
    s = f.shot(0, 3)
    s.add(*palace, carpet_, seat_)
    s.add(Node(None, 800, 470, glow=[300, "#fff0b099"]).swing("s", .06, 2.4))
    s.add(gems(800, 330, 230, 210, 70, o=0).to(3.4, .4, o=1))
    s.add(mother(800, 658, seated=True, s=1.14, front=(36, -56), back=(-30, -56)))
    crown_ = hanging_crown(800, -520, 500)
    s.add(crown_.to(.3, 2.2, y=-162))
    for i, (x, y) in enumerate(((560, 760), (1040, 760), (390, 826), (1210, 826))):
        p = s.add(great(x, y, i, flip=1 if x < 800 else -1))
        t = 2.6 + (i % 2) * .5 + i * .2
        dish = Node(P("M-30 -4H30Q22 12 0 12Q-22 12 -30 -4Z", GOLD, INK, 1.6) + "".join(C(q, -9, 6, (GOLD, "#dfe7ee")[q % 2], INK, 1) for q in (-17, -8, 1, 10, 19)), size=1.4)
        p.front.hand.add(dish)
        aim(p.front, dish, .01, 0, .01)
        if i < 2:
            p.walk(1.9 + i * .2, .8, x=x + (70 if x < 800 else -70), pace=.4)
            p.front.hold(t, 92, -262, .7)
            aim(p.front, dish, t, 55, .7)
        else:
            p.front.hold(1, 60, -140, .5)
            aim(p.front, dish, 1, 0, .5)
            p.lean(t + 1, 13, .6)
    s.cam((0, 0, 20, 1.08), (s.D, 0, 30, 1.34))

    # the child is born
    s = f.shot(1, 0, 2)
    a = s.at(1)
    s.add(*hall(560, a="#1f6f78", b="#c98f28", bg="#f6e3cf", windows=(180, 1420)), rug(800, 660, 1000, 210, "#2b4fa0", "#7c1f2c"))
    s.add(curtain(330, 1, c="#a8396b"), curtain(1270, -1, c="#a8396b"))
    s.add(Node(None, 780, 660, glow=[340, "#fff0b099"]).swing("s", .07, 2))
    lady_ = s.add(mother(760, 806, seated=True, s=1.26))
    small = cradled(lady_, .74)
    small.swing("r", 4, 2.4)
    lady_.head.to(.3, .6, r=11)
    help_ = s.add(nurse(520, 812, front=(50, -120)))
    help_.lean(.4, 9, .7)
    man = s.add(shahru(1480, 822, flip=-1))
    man.walk(0, 1.9, x=1040, pace=.42)
    man.front.hold(a - .3, 80, -196, .5)
    man.back.hold(a - .3, 60, -190, .5)
    man.talk((a, s.D - .2))
    s.add(petals(800, 260, 1300, 24))
    s.cam((0, 0, 60, 1.18), (s.D, 20, 90, 1.42))

    # another Shapur, much later
    s = f.shot(1, 2, 3)
    s.add(Node(rect(L, T, WIDE + 1200, HIGH, "#f3e2c2") + tiles(L, T, WIDE + 1200, 800, TEAL, RED, "#f3e2c2", 34) + rect(L, 100, WIDE + 1200, 50, "#1a3277", GOLD, 2) + vine(L, 125, L + WIDE + 1200, 125, 17, GOLD, 80, "#e6c36a") + rect(L, 660, WIDE + 1200, 500, "#cbb08a", INK, 2), size=.6))
    kings = [None, ("#7a559c", YELLOW, "#8d8478"), (GREEN, None, "#241914"), ("#d9762b", TEAL, "#7a3a1c"), (BLUE, WHITE, "#4a3626"), ("#c98f28", "#8a2433", "#4a3626")]
    for i, one in enumerate(kings):
        x = 330 + i * 250
        s.add(Node(P(archp(-96, 0, 192, 300), GOLD, INK, 2) + P(archp(-84, -8, 168, 278), ("#1a3277", "#5a2a52", "#14504f")[i % 3] if i else "#a9c4e0", INK, 1.6), x, 500, size=1))
        s.add(Person(x, 484, one[0], one[1], "crown", one[2], s=.92) if one else old_shapur(x, 484, s=.92))
    last = Node(P(archp(-130, 0, 260, 340), GOLD, INK, 2) + P(archp(-116, -8, 232, 316), "#8a2433", INK, 1.6), 1850, 500, size=1)
    s.add(last, Node(None, 1850, 400, glow=[230, "#fff0b0aa"]), babe(1846, 420, .92).swing("r", 3, 2.4), Node(crown(0, 0, 1.6), 1850, 330, size=1.6))
    man = s.add(shahru(180, 832, s=1.16))
    man.front.hold(.1, 60, -210, .5)
    man.talk((.2, 1.6), (4, s.D - .2))
    man.walk(1.3, 2.7, x=1640, pace=.36)
    man.front.hold(1.3, 60, -130, .4).hold(4, 84, -200, .5)
    s.cam((0, -240, 50, 1.3), (1.3, -240, 50, 1.3), (4, 910, 50, 1.3), (s.D, 960, 40, 1.4))

    # on his father's throne
    s = f.shot(1, 3)
    a, m = s.at(1), s.at(0, .45)
    s.add(*palace, carpet_, seat_, hanging_crown(800, -140, 500))
    baby = later(babe(790, 624, 1.1), m + 1.9, .15)
    s.add(baby)
    baby.swing("r", 2, 2.6)
    jar = Node(P(cr([(-12, 0), (-16, -18), (-6, -34), (6, -34), (16, -18), (12, 0)], True), "#fbf6ea", INK, 1.5) + P("M-8 -34H8L4 -46H-4Z", GOLD, INK, 1.2), 0, 8, size=1.5)
    lady_ = s.add(mother(520, 790, s=1.16))
    kid = cradled(lady_, .7)
    help_ = s.add(nurse(300, 812))
    help_.walk(0, .7, x=390, pace=.35)
    help_.turn(m + .4, -1)
    help_.walk(m + .7, 2, x=60, pace=.45)
    help_.front.hand.add(jar)
    help_.front.hold(.7, 96, -124, .5).hold(m - .9, 50, -106, .5)
    aim(help_.front, jar, .7, 60, .5)
    aim(help_.front, jar, m - .9, 0, .5)
    lady_.head.to(.4, .5, r=10)
    lady_.turn(.4, -1)
    lady_.turn(m - .5, 1)
    lady_.walk(m, 1.4, x=690, y=780, pace=.42)
    lady_.front.hold(m + 1.4, 96, -150, .5).hold(m + 2.2, 30, -108, .5)
    lady_.back.hold(m + 1.4, 60, -146, .5).hold(m + 2.2, -24, -104, .5)
    kid.to(m + 1.4, .5, x=76, y=-140).to(m + 1.9, .12, o=0)
    lady_.turn(m + 2.7, -1)
    lady_.walk(m + 2.9, 2.4, x=-120, pace=.42)
    keep = s.add(shahru(1050, 780, flip=-1))
    keep.front.hold(m + 2.2, 70, -140, .6)
    for i, x in enumerate((190, 480, 1190, 1430)):
        p = s.add(great(-160 - 140 * i if x < 800 else 2000 - 200 * i, 832, i, flip=1 if x < 800 else -1))
        p.walk(m + 1 + i * .1, a - m - 1.2, x=x, pace=.42)
        p.lean(a - .1 + i * .06, 30, .7)
        p.front.hold(a - .1, 60, -84, .6)
        p.head.to(a, .6, r=9)
    s.add(gems(800, 520, 260, 220, 34, o=0).to(a - .2, .4, o=1))
    s.cam((0, -230, 90, 1.4), (m, -200, 90, 1.36), (m + 2, 0, 40, 1.2), (s.D, 0, 50, 1.16))

    # an evening in Ctesiphon
    s = f.shot(2, 0, 2)
    a = s.at(1)
    s.add(sky("gold"))
    s.add(Node(rect(L, T, WIDE, HIGH, lg("#4a2f6a", "#c9627a", "#f6c88a")), depth=.15, size=.3, o=0).to(a - 1, 3, o=1))
    s.add(sun(1050, 230, 1.15).to(1, s.D - 1.6, IN, y=520))
    s.add(Node(rect(L, 470, WIDE, 260, lg("#d99a86", "#5b6fa8"), INK, 1.6) + "".join(P(f"M{L + (i * 137) % WIDE} {492 + (i * 53) % 170}q22 -8 48 0", "none", "#f9e0c0", 2) for i in range(70)), depth=.6, size=.7))
    far, rail = bridge()
    town = Node(None, 700, 540, s=.42, depth=.6, kids=[far, Node(None, -2080, 0, kids=[far])])
    small = [walker(i, -500 + i * 150, 2, 1, flip=1 if i % 2 else -1) for i in range(14)]
    for i, p in enumerate(small):
        p.walk(0, s.D, x=p.at["x"] + (300 if i % 2 else -300), pace=.5)
    s.add(town.add(*small, rail, Node(None, -2080, 0, kids=[rail])))
    s.add(Node(rect(L, 640, WIDE, 440, "#e9d3b0", INK, 2) + "".join(P(f"M{L + i * 90} 640l-60 440M{L} {640 + (i % 8) * 56}H{L + WIDE}", "none", "#c9a878", 1.4) for i in range(25)), size=.7))
    s.add(Node(rect(L, 580, WIDE, 14, RED, INK, 1.5) + "".join(rect(x, 566, 13, 92, RED, INK, 1.4) + P(f"M{x + 13} 594L{x + 74} 648M{x + 74} 594L{x + 13} 648", "none", "#7d1f14", 4) for x in range(L, L + WIDE, 76)) + rect(L, 648, WIDE, 14, RED, INK, 1.5), size=.9))
    s.add(rug(700, 690, 760, 150), seat(560, 806, "#e9dcc0", 130, 170))
    boy = s.add(little(560, 768, seated=True, s=.88))
    man = s.add(shahru(860, 822, seated=True, s=1.18, flip=-1, front=(54, -84), back=(-30, -60)))
    man.talk((.6, a - .6))
    man.front.hold(.6, 78, -130, .6)
    man.head.to(a + .8, .5, r=-6)
    boy.front.hold(a + .5, 76, -160, .4)
    boy.head.to(a + .3, .4, r=-8)
    boy.lean(a + .5, 8, .4)
    boy.head.talk((a + 1.2, s.D - .3))
    s.cam((0, -60, 70, 1.24), (a, -40, 60, 1.24), (s.D, 60, 20, 1.3))

    # the narrow bridge
    s = f.shot(2, 2, 4)
    dusk = [sky("dusk"), drift(150, 1, 300, 12), Node("".join(more.house(x, 520, 150, h) for x, h in ((-180, 120), (40, 160), (250, 110), (980, 130), (1200, 170), (1420, 120))), depth=.5, size=.8), water(520, 480, "#7d86b8", "#4a5590")]
    s.add(*dusk)
    deck, rail = bridge()
    s.add(Node(None, 0, 640, kids=[deck]))
    crowd_ = []
    for i in range(7):
        for q in (1, -1):
            x = 805 - q * (62 + i * 100)
            crowd_.append((s.add(walker(i + (q < 0) * 2, x - q * 230, 640 + (i % 2) * 8, .78, flip=q)), x, q, i))
    for p, x, q, i in crowd_:
        p.walk(0, 1.5, x=x, pace=.4)
        p.head.talk((1.2 + i % 3 * .3, s.D - .1))
        p.hold.swing("r", 6, .55, i * .23, 1.5, s.D)
        p.swing("x", 11, .7, i * .31, 1.5, s.D)
        p.front.hold(1.5, *((66, -176), (74, -140), (50, -220))[i % 3], .3).shake(1.8, s.D, 20, .4)
        if i % 2:
            p.back.hold(1.5, -60, -190, .3)
    s.add(Node(None, 0, 640, kids=[rail]))
    s.cam((0, 0, -10, 1.16), (s.D, 10, 60, 1.6))

    # one for going and one for coming back
    s = f.shot(2, 4, 6)
    a = s.at(1)
    s.add(*[n for n in palace], carpet_, seat(560, 806, "#e9dcc0", 130, 170, 1.3), candle(1240, 700, 1.2))
    s.wash("#1a1440", (0, .28), (s.D, .28))
    boy = s.add(little(560, 757, seated=True, s=1.14))
    man = s.add(shahru(1010, 828, flip=-1, s=1.18))
    boy.talk((.1, s.D - .3))
    boy.front.hold(.2, 70, -170, .4).hold(a, 40, -196, .5).hold(a + 1.7, 84, -170, .5)
    boy.back.hold(.2, -46, -80, .3)
    man.front.hold(.8, 24, -146, .6)
    man.head.to(a + .8, .5, r=8)
    man.lean(a + 1.6, 14, .6)
    way = P(cr([(-95, 20), (-60, -14), (0, -26), (60, -14), (95, 20)]), "none", INK, 20) + P(cr([(-95, 20), (-60, -14), (0, -26), (60, -14), (95, 20)]), "none", "#e2c79a", 15) + P("M-54 -10V26M54 -10V26", "none", INK, 12) + P("M-54 -10V24M54 -10V24", "none", "#e2c79a", 8)
    dart = P("M-40 -5H16V-18L46 0L16 18V5H-40Z", GOLD, INK, 1.8)
    pic = Node(None, 0, -48, kids=[Node(P(cr([(-150, 0), (-60, -10), (60, 8), (150, -4), (150, 74), (60, 88), (-60, 72), (-150, 82)], True), "#8fb0cf", "#4b5f74", 2), size=1.4), Node(way, 0, -4, size=1.5), Node(dart, -20, -64, size=1.5).to(.6, 1.4, x=30).to(2, .1, x=-20).to(2.1, 1.4, x=30)])
    second = Node(None, 0, 68, o=0, kids=[Node(way, size=1.5), Node(dart, 20, -44, sx=-1, size=1.5).to(a + 1.2, 1.4, x=-30)])
    s.add(thought(800, 318, pic.add(second.to(a, .5, o=1)), t=.2, s=1.1))
    s.cam((0, 0, 40, 1.14), (s.D, -10, 20, 1.2))

    # two bridges
    s = f.shot(2, 6)
    s.add(sky("day"), sun(1240, 180), *dusk[1:3], water(480, 520, "#8fb0cf", "#5d7da3"))
    for y, z, q in ((560, .62, -1), (770, .86, 1)):
        deck, rail = bridge()
        s.add(Node(None, 0, y, kids=[deck]))
        for i in range(8 if q < 0 else 6):
            x = -60 + i * (230 if q < 0 else 310)
            p = s.add(walker(i + (q > 0) * 3, x, y + (i % 2) * 6, z, flip=q))
            p.walk(0, s.D, x=x + q * 240, pace=.5)
            if i % 3 == 1:
                p.front.hold(.6, 60, -226, .4).shake(1, s.D, 14, .4)
        s.add(Node(None, 0, y, kids=[rail]))
    s.cam((0, -50, 60, 1.12), (s.D, 50, 60, 1.16))

    # Tayer robs the city
    s = f.shot(3, 0, 1)
    a = s.at(0, .5)
    s.add(sky("red"), Node(more.castle(980, 640, 420, 300, more.TE, more.RD, win=((1020, 530, 80, 110, ""), (1280, 530, 80, 110, ""))) + more.house(700, 640, 200, 140), depth=.75, size=.9))
    s.add(fire(1040, 360, 160, 170, 7, 3, 26, depth=.75), fire(1330, 330, 130, 150, 6, 8, 24, depth=.75), sparks(1180, 330, 460, 330, 40, depth=.75), meadow(640, "#cfa57c", "#a5744f", step=100))
    for i in range(4):
        r = s.add(knight(-140 - i * 190, 770 + (i % 2) * 24, i, s=.6, hat="turban", skin=TAN, beard="#241914"))
        r.front.hand.add(blade(165, .9))
        r.front.hold(.1, 70, -230, .1).shake(.4, a, 16, .5)
        r.gallop(0, a - .4, x=1500 - i * 200, period=.5 + i * .03)
        r.to(a - .3, .3, sx=-1)
        r.gallop(a, s.D - a, x=-400 - i * 100)
    s.add(dustcloud(500, 790, 900, n=40))
    lord = s.add(Horse(-600, 850, .8, 1, "#2b2630", "#c47a35", robe="#5a3a5a", trousers="#c47a35", hat="crown", beard="#241914", skin=TAN))
    lord.gallop(0, a - .8, x=560, ease=OUT)
    lord.front.hold(a - 1.2, 120, -190, .4).hold(a + .1, 108, -110, .5)
    girl = s.add(nusheh(1330, 826, flip=-1))
    for k, x in enumerate((1200, 1440)):
        g = s.add(Person(x, 832, ("#8a5a3c", "#1f6f78")[k], None, "turban", "#241914", s=1.04, flip=-1, skin=TAN, hatc=RED, front=(60, -120)))
        g.walk(.2, s.D, x=x - 820, pace=.46)
        if not k:
            g.back.hold(.1, -70, -130, .2)
    girl.walk(.2, s.D, x=510, pace=.5)
    girl.front.hold(.1, 70, -130, .3)
    girl.back.hold(1.2, -20, -186, .6)
    girl.head.to(.4, .6, r=13)
    girl.lean(.4, -5, .5)
    lord.to(a, .3, sx=-1)
    lord.step(a + .2, s.D - a, x=130, period=.9)
    s.cam((0, 80, 30, 1.1), (a, 60, 40, 1.18), (s.D, -140, 60, 1.34))

    # Malekeh grows up
    s = f.shot(3, 1, 2)
    s.add(sky("dawn"), meadow(520, "#f6deb0", "#e6c08a", flowers=False, depth=.6, wavy=36), meadow(690, *SAND, step=130), Node(more.tent(1130, 760, 1.35, "#5a3a5a", "#c47a35"), size=1))
    s.add(tayer(980, 826, flip=-1, front=(50, -120)))
    ma = s.add(nusheh(330, 828))
    ma.front.hold(.4, 22, -140, .6)
    ma.head.to(.5, .6, r=9)
    small, big = malekeh(540, 826, s=.56), later(malekeh(700, 826, s=1.08), 1.8, .4)
    s.add(small, big)
    small.walk(0, 1.8, x=700, pace=.34)
    small.to(1.8, .4, s=.95, o=0)
    big.front.hold(2.3, 50, -130, .4)
    s.cam((0, 0, 70, 1.3), (s.D, 0, 80, 1.42))

    # twelve thousand men
    s = f.shot(3, 2)
    a = s.at(0, .55)
    s.add(sky("day"), sun(1300, 170), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 430, .35, 7), Node(None, 1130, 690, s=.72, depth=.9, kids=[fortress()]), meadow(680, *SAND, step=120, depth=.95))
    gate_men = [s.add(Person(x, 696, c, None, "turban", "#241914", s=.56, flip=-1, skin=TAN, hatc=RED)) for x, c in ((1040, "#8a5a3c"), (950, "#1f6f78"))]
    lord = s.add(tayer(860, 700, s=.62))
    for i, p in enumerate((*gate_men, lord)):
        p.turn(.01, 1)
        p.walk(.2, 1.5 + i * .5, x=1130, pace=.3).hide(1.6 + i * .5, .15)
    for i in range(5):
        r = s.add(knight(-260 - i * 170, 780 + (i % 3) * 22, i, s=.62))
        r.front.hand.add(spear(220))
        r.front.hold(.1, 70, -190, .1)
        r.gallop(0, a, x=720 - i * 170, ease=OUT, period=.5 + i * .02)
    s.add(dustcloud(200, 800, 1000, n=44).to(a, 1, o=0))
    lead = s.add(dark_rides(-60, 852))
    lead.gallop(0, a, x=860, ease=OUT)
    lead.front.hold(a, 130, -210, .5)
    lead.head.talk((a + .3, s.D - .4))
    bearer = s.add(bearer_rides(-280, 846))
    bearer.gallop(0, a, x=600, ease=OUT)
    s.cam((0, -140, 50, 1.14), (a, 60, 30, 1.12), (s.D, 160, 10, 1.26))

    # she looks down from the wall
    s = f.shot(4, 0, 2)
    a = s.at(1)
    s.add(sky("dawn"), sun(280, 210, 1.1), drift(150, 1, 700, 10), far_hills([ROCK[1], ROCK[3]], 470, .35, 9))
    s.add(meadow(620, *SAND, step=120))
    lead = s.add(dark_rides(-260, 780, s=.72))
    lead.step(a - 1.9, s.D - a + 1.2, x=790, period=.95)
    mate = s.add(bearer_rides(-500, 770, 290, s=.62))
    mate.step(a - 1.9, s.D - a + 1.2, x=530, period=.95)
    tower = brick(960, 520, 900, 600) + rect(950, 500, 920, 34, "#1a3277", GOLD, 2) + vine(960, 517, 1860, 517, 11, GOLD, 60, "#e6c36a")
    girl = s.add(malekeh(1480, 640, flip=-1, s=1.16))
    help_ = s.add(nurse(1660, 640, flip=-1))
    help_.walk(1.2, 1.4, x=1340, pace=.45)
    girl.walk(0, 1.5, x=1120, pace=.45)
    girl.lean(1.7, 9, .6)
    girl.head.to(1.7, .6, r=10)
    girl.front.hold(1.6, 62, -118, .5).hold(a + 2.2, 22, -142, .7)
    girl.back.hold(a + 2.4, -2, -136, .7)
    s.add(Node(None, 1120, 440, glow=[230, "#f7b5c088"], o=0).to(a + 2.2, 1, o=1))
    girl.talk((a + 3.4, s.D - .3))
    girl.turn(a + 3.2, 1)
    help_.nod(a + 3.9)
    s.add(Node(tower + merlons(950, 502, 900, TEAL, 60), size=1))
    s.cam((0, 170, 20, 1.2), (a, 60, 20, 1.14), (s.D, 90, 20, 1.3))

    # the nurse goes out by night
    s = f.shot(4, 2, 3)
    s.add(sky("night"), twinkle(40), moonlight(330, 180))
    wall = fortress()
    s.add(Node(None, 1050, 690, kids=[wall]), meadow(684, "#b7a383", "#7d7168", step=120))
    wall.leaf.to(.1, .6, sx=.5)
    help_ = s.add(nurse(1130, 740, flip=-1, s=.98))
    light = tent_lamp(0, 58)
    help_.front.hand.add(light)
    help_.walk(.5, s.D - .5, x=640, y=810, pace=.4)
    help_.front.hold(.1, 60, -130, .3)
    aim(help_.front, light, .1, 0, .3)
    help_.head.swing("r", 7, 1.3, 0, .6, s.D)
    s.wash("#0d1a47", (0, .2), (s.D, .2))
    s.cam((0, 180, 40, 1.3), (s.D, 0, 70, 1.4))

    # in Shapur's tent
    s = f.shot(4, 3)
    a = s.at(1)
    drapery = "".join(cloth(f"M{x} -130L{x + 190} -130L{x + 170} 640L{x + 20} 640Z", ("#8a2433", "#2f7a56")[i % 2], GOLD, 30) for i, x in enumerate(range(L, L + WIDE, 180)))
    s.add(Node(drapery + P("M560 640C620 420 700 240 800 170C900 240 980 420 1040 640Z", lg("#101f52", "#3a68b5"), GOLD, 7) + "".join(C(700 + (i * 47) % 200, 330 + (i * 67) % 250, 2, "#f6e7b0") for i in range(14)) + rect(L, 640, WIDE, 460, "#c9a878", INK, 2), depth=.9, size=.75))
    s.add(rug(800, 690, 1000, 160), tent_lamp(330, 330), tent_lamp(1270, 330))
    hero = s.add(dark_shapur(1010, 828, flip=-1))
    help_ = s.add(nurse(560, 826, front=(46, -116)))
    help_.lean(.2, 13, .5).lean(1.2, 3, .5)
    help_.talk((.2, a - .3))
    help_.front.hold(1, 76, -150, .5).hold(a + .2, 26, -140, .6)
    face_ = portrait("veil", None, True, "#fbf6ea", s=.95, x=-80)
    fort = Node(more.castle(-70, 70, 140, 110, more.TE, more.RD), 90, 0, size=1.4)
    s.add(thought(790, 262, face_, later(fort, 1.8, .5), t=.4, s=.95).to(a - .1, .6, o=0))
    hero.front.hold(.8, 24, -140, .6).hold(a + .2, 66, -130, .5).hold(a + 2.4, 60, -230, .7)
    hero.head.to(a + .1, .4, r=-9).to(a + 2, .5, r=-3)
    hero.hold.swing("y", -5, .5, 0, a + .1, a + 1.9)
    hero.talk((a, s.D - .5))
    hero.back.hold(a + 2.4, -14, -142, .7)
    s.add(later(Node(None, 700, 300, kids=[Node(None, glow=[170, "#fbe08a99"]), Node(sunny(0, 0, 42), size=1.2)]), a + 2.6, .6), later(Node(None, 900, 300, kids=[Node(None, glow=[170, "#c9d8ff99"]), Node(P("M18 -40A42 42 0 1 0 18 40A33 33 0 1 1 18 -40Z", "#f6e7b0", GOLD, 2.4), size=1.2)]), a + 3.1, .6))
    s.cam((0, -20, 50, 1.2), (a, 0, 50, 1.2), (s.D, 60, 40, 1.28))

    # wine for the soldiers
    s = f.shot(5, 0, 1)
    s.add(*hall(560, a="#5a3a5a", b="#c47a35", bg="#d9c3a0", arch=None, windows=(330, 1270), night=True), rug(800, 660, 1200, 190, "#8a5a3c", "#5a3a5a"), candle(800, 690, 1.2))
    for i, x in enumerate((330, 530, 1070, 1280)):
        q = 1 if x < 800 else -1
        m = s.add(Person(x, 812 + (i % 2) * 22, ("#8a5a3c", TEAL, GREEN, "#7a559c")[i], None, "turban", "#241914", s=1.06, seated=True, flip=q, skin=TAN, hatc=RED))
        c = cup(0, 6, 1.1)
        m.front.hand.add(c)
        m.front.hold(0, 60, -100, .01).hold(.3 + i * .2, 32, -134, .4).hold(1.5 + i * .2, 64, -36, .8)
        aim(m.front, c, .3 + i * .2, 0, .3)
        aim(m.front, c, 1.5 + i * .2, 80, .8)
        m.head.to(1.9 + i * .25, .8, r=17).shut(2 + i * .25)
        m.lean(2.1 + i * .25, 15 if i % 2 else -11, 1)
    server = s.add(lady(640, 838, 2, s=1.06))
    jug = extra(scenes.ewer(0, 0, 1, RED), 4, 18)
    server.front.hand.add(jug)
    server.front.hold(.1, 66, -130, .2)
    server.walk(0, 2.2, x=900, pace=.42)
    server.turn(3, -1)
    server.walk(3.1, s.D - 3, x=800, pace=.5)
    server.back.hold(3, 20, -196, .5)
    s.cam((0, 0, 70, 1.16), (s.D, 0, 90, 1.3))

    # a light in the gate
    s = f.shot(5, 1, 3)
    a, m = s.at(1), s.at(0, .45)
    s.add(sky("night"), twinkle(40), moonlight(260, 170))
    wall = fortress("light")
    s.add(Node(None, 1000, 690, kids=[wall]), meadow(684, "#8c8474", "#5a5a60", step=120))
    s.wash("#0a1238", (0, .42), (m, .42), (m + 1.6, .24), (s.D, .24))
    s.add(Node(None, 1000, 560, glow=[340, "#ffd27aaa"], o=0).to(m, 1.2, o=1))
    s.add(Node(P("M900 694H1100L1000 900H330Z", "#ffe0a0", "none", 0, .4), size=.6, o=0).to(m, 1.2, o=1))
    wall.leaf.to(m - .1, 1.4, sx=.12)
    for i, x in enumerate((1150, 1230)):
        p = s.add(Person(x, 742 + i * 10, (GREEN, "#a8396b")[i], None, ("cap", "veil")[i], None, bool(i), s=.86, flip=-1, hatc=(RED, "#f7f3ea")[i], front=(60, -120)))
        p.front.hold(.3 + i, 24, -172, .4).hold(m - .3, 70, -130, .4)
        p.walk(m - .2, 1.1, x=x + 70, pace=.4)
        p.head.to(.4 + i, .4, r=6)
    lead = s.add(dark_rides(-180, 846, s=.76))
    lead.step(.2, m + .8, x=330, period=1)
    lead.head.to(m + 1, .5, r=-7)
    lead.gallop(m + 1.4, s.D - m - 1.4, x=1010, y=730, s=.54)
    for i in range(3):
        r = s.add(knight(-420 - i * 190, 836 - i * 8, i, s=.64))
        r.step(.3, m + .7, x=100 - i * 160, period=1)
        r.gallop(m + 1.5 + i * .1, s.D - m - 1.6, x=760 - i * 170, y=770, s=.54)
    s.cam((0, 0, 40, 1.12), (m, 60, 40, 1.16), (s.D, 170, 40, 1.4))

    # sunrise
    s = f.shot(5, 3)
    s.add(*hall(560, a="#1f6f78", b="#c98f28", bg="#f7f0e2", arch=(800, 520, 450), windows=(180, 1420)))
    s.add(Node(None, 800, 330, glow=[420, "#ffe08a88"]), sun(800, 420, .95, .8).to(0, 5, OUT, y=250))
    s.add(rug(800, 640, 1000, 220), seat(720, 752, "#2bb0b0", 200, 214, 1.3))
    hero = s.add(shapur(720, 703, s=1.22, seated=True, front=(56, -78), back=(-54, -70)))
    girl = s.add(malekeh(1330, 822, "crown", flip=-1, s=1.16))
    girl.head.add(Node("".join(C(q, -57 - (6 if q == 4 else 0), 4.6, "#d8213a", "#7d1f14", 1) for q in (-11, 4, 18)), size=1.6))
    girl.walk(.2, 2.3, x=960, pace=.5)
    girl.turn(2.7, 1)
    girl.turn(4.6, -1)
    hero.front.hold(1.8, 90, -124, .7)
    girl.front.hold(4.9, 62, -112, .6)
    hero.head.to(2.6, .5, r=-4)
    hero.talk((3, 5))
    for i, x in enumerate((230, 390, 1220, 1380)):
        p = s.add(soldier(x, 818 + (i % 2) * 18, i, flip=1 if x < 800 else -1, s=1.04))
        p.back.hand.add(spear(230))
        aim(p.back, p.back.hand.kids[-1], .01, 0, .01)
        p.lean(3.3 + i * .1, 14, .6).lean(5.2, 0, .6)
    s.nodes.remove(girl)
    s.add(girl, petals(800, 220, 1400, 30))
    s.cam((0, 0, 40, 1.12), (s.D, 30, 70, 1.4))
    return f
