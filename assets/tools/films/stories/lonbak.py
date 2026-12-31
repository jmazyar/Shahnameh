"""Lonbak the water carrier, and Baraham the miser."""
from cast import *
from sets import *
from stage import Film


def bahram(x, y, hat="crown", **k):
    """King Bahram Gur."""
    return Person(x, y, "#c4382f", "#2b4fa0", hat, "#241914", **{"s": 1.14, **k})


def guest(x, y, **k):
    """Bahram dressed as a simple soldier."""
    return Person(x, y, "#2f7a56", "#c4382f", "turban", "#241914", **{"s": 1.12, **k})


def white_horse(x, y, **k):
    """Bahram's horse; with rider=True the king rides, with rider="guest" the soldier."""
    who = k.pop("rider", None)
    if who:
        k = {"robe": "#2f7a56" if who == "guest" else "#c4382f", "trousers": "#c4382f" if who == "guest" else "#2b4fa0", "hat": "turban" if who == "guest" else "crown", "beard": "#241914", **k}
    return Horse(x, y, **{"s": .76, "col": "#e9e2d6", "cloth": "#2b4fa0", "mane": "#b9ada0", **k})


def lonbak(x, y, bag=True, **k):
    p = Person(x, y, "#c98f28", "#8a5a3c", "cap", "#8d8478", **{"s": 1.06, **k})
    if bag:
        p.hold.kids.insert(0, water_bag(-44, -84, r=8))
    return p


def miser(x, y, **k):
    """Baraham."""
    return Person(x, y, "#7a559c", "#f0c25a", "turban", "#4a3626", **{"hatc": "#2f7a56", "s": 1.08, **k})


def water_bag(x=0, y=0, **k):
    return Node(P(cr([(-24, 0), (-36, -40), (-9, -82), (12, -82), (37, -38), (23, 0)], True), "#7a4a2a", INK, 1.8) + P("M-9 -80q10 -22 21 0", "none", INK, 5) + P("M-16 -14Q-24 -36 -8 -62", "none", "#a8743f", 3), x, y, size=1.3, **k)


def bricks(x, y, w, h, c="#e2bf8c", line="#b98f5a", a=44, b=24):
    o = rect(x, y, w, h, c, INK, 1.7)
    for r in range(int(h / b)):
        o += "".join(P(f"M{x + (r % 2) * a / 2 + i * a:.0f} {y + r * b:.0f}h{a}v{b}", "none", line, .9) for i in range(int((w - a / 2) / a)))
    return o


def front(x, y, w=520, h=390, rich=False, door="#7a3b22", roof="#c98f5a", **k):
    """A house with a door as high as a person; .open(t) and .close(t) move the door."""
    if rich:
        o = tiles(-w / 2, -h, w, h, "#7a559c", "#1f6f78", "#f3e2c2", 28) + merlons(-w / 2, -h, w, "#2b4fa0") + rect(-w / 2 - 6, -h + 16, w + 12, 32, "#1a3277", GOLD, 2) + vine(-w / 2, -h + 32, w / 2, -h + 32, 11, GOLD, 60, "#e6c36a")
    else:
        o = P(f"M{-w / 2 - 12} {-h}C{-w * .3} {-h - w * .3} {w * .3} {-h - w * .3} {w / 2 + 12} {-h}Z", roof, INK, 1.8) + bricks(-w / 2, -h, w, h)
    for X in (-w * .33, w * .33):
        o += P(archp(X - 34, -150, 68, 110), "#5a3620", GOLD if rich else "#a8743f", 5) + P(f"M{X} -154V-250M{X - 32} -196H{X + 32}", "none", GOLD if rich else "#a8743f", 3)
    o += P(archp(-76, 0, 152, 300), lg("#f0c878", "#c98f4a"), GOLD if rich else "#5a3620", 9) + rect(-96, -3, 192, 15, "#cdb18a", INK, 1.5)
    leaf = P(archp(0, 0, 144, 290), door, INK, 2) + "".join(P(f"M{q} -8V-226", "none", mix(door, "#000000", .35), 2.4) for q in (36, 72, 108)) + "".join(rect(6, q, 132, 12, GOLD if rich else "#8793a3", INK, 1) for q in (-70, -200)) + C(120, -134, 8, GOLD, INK, 1.6)
    house = Node(o, x, y, size=1, **k)
    house.door = Node(leaf, -72, 0, size=1.1)
    house.open = lambda t: house.door.to(t, .6, sx=.14)
    house.close = lambda t: house.door.to(t, .5, sx=1)
    return house.add(house.door)


def room(floor=570, night=False, wall="#e8c999", niches=(330, 1270)):
    """A simple room: brick walls, a window, niches with jugs, a floor of clay with a reed mat."""
    o = bricks(L, T, WIDE, floor - T, wall, mix(wall, "#8a5a3c", .3), 64, 32)
    o += rect(L, 96, WIDE, 26, "#8a5a3c", INK, 1.6) + "".join(C(L + 40 + i * 116, 136, 17, "#a8743f", INK, 1.6) + C(L + 40 + i * 116, 136, 8, "none", "#7a4a2a", 1.4) for i in range(18))
    d = archp(710, 470, 180, 270)
    view = rect(700, 180, 200, 300, lg("#101f52", "#3a68b5") if night else lg("#4a7cc0", "#cfe2ee")) + rect(700, 420, 200, 60, "#5f8f78" if night else "#a9cb95") + cypress(745, 440, 150) + (C(840, 280, 17, "#f6e7b0", GOLD, 2) if night else cloud(815, 290, .4))
    o += P(d, "#a8743f", INK, 9) + clip(d, view) + P(d, "none", "#7a4a2a", 7) + rect(696, 468, 208, 14, "#8a5a3c", INK, 1.5)
    for i, x in enumerate(niches):
        o += P(archp(x - 70, 450, 140, 200), mix(wall, "#7a4a2a", .45), INK, 1.8) + scenes.ewer(x - 24, 448, 1.15, ("#1f6f78", "#c4382f")[i]) + P(f"M{x + 8} 448q-4 -40 14 -44q30 0 34 6q14 20 2 38Z", ("#c47a35", "#2b4fa0")[i], INK, 1.4)
    ground = rect(L, floor, WIDE, T + HIGH - floor, "#d3ab74", INK, 2) + "".join(P(f"M{L} {floor + 34 * i}H{L + WIDE}", "none", "#b98f5a", 1.2) for i in range(1, 14)) + "".join(P(f"M{L + i * 90 + (r % 2) * 45} {floor + 34 * r}v34", "none", "#b98f5a", 1.2) for r in range(13) for i in range(24))
    return [Node(o, depth=.8, size=.75), Node(ground, depth=.95, size=.75)]


def feast(x, y, rich=False, **k):
    """A cloth on the ground with food."""
    w = 330 if rich else 230
    o = more.carpet(-w / 2, -30, w, 62, "#f7f3ea" if rich else "#d9b27a", "#a8396b" if rich else "#8a5a3c")
    o += "".join(P(cr([(X - 28, 0), (X - 16, -14), (X + 16, -14), (X + 28, 0), (X, 7)], True), "#e8b565", INK, 1.3) + P(f"M{X - 14} -8l8 8M{X - 2} -10l8 10M{X + 10} -9l6 8", "none", "#b0762f", 1.4) for X in ((-120, 118) if rich else (72,)))
    o += scenes.fruit(-50 if rich else -56, 4, .95) + scenes.ewer(4, 6, .95)
    if rich:
        o += P("M36 -6H98Q92 12 67 14Q42 12 36 -6Z", GOLD, INK, 1.4) + P(cr([(40, -8), (52, -26), (80, -28), (95, -10)], True), "#b0643a", INK, 1.4) + P("M88 -20L108 -34", "none", "#f7f3ea", 6)
    return Node(o, x, y, size=1.4, **k)


def coins(x=0, y=0, n=4, **k):
    return Node("".join(C((i % 2) * 17 - 8, -(i // 2) * 14, 8.5, GOLD, INK, 1.4) + C((i % 2) * 17 - 8, -(i // 2) * 14, 4.5, "none", "#a87a1c", 1.2) for i in range(n)), x, y, size=1.8, **k)


CUP = P("M-11 -26H11Q10 -8 3 -6V2H9V6H-9V2H-3V-6Q-10 -8 -11 -26Z", GOLD, INK, 1.3)
SILK = P(cr([(-24, -18), (0, -22), (26, -16), (22, 4), (28, 24), (2, 18), (-22, 24), (-18, 2)], True), "#e58aa0", INK, 1.4) + P(cr([(-17, -12), (0, -15), (19, -11), (16, 4), (20, 17), (2, 12), (-15, 17), (-12, 2)], True), "none", GOLD, 2)
MUCK = P(cr([(-40, 4), (-34, -12), (-14, -20), (0, -34), (16, -18), (34, -12), (42, 4), (0, 10)], True), "#7a5a30", INK, 1.6) + P("M-24 -6q12 -10 24 0t24 0", "none", "#a8843f", 2)


def street(kind="day", seed=0):
    return [sky(kind), drift(160, 1, 400, 9), far_hills(None, 400, .35, 70 + seed), Node(more.house(-200, 660, 300, 220) + more.house(190, 650, 240, 180) + more.house(1120, 650, 250, 190) + more.house(1440, 660, 300, 230), depth=.7, size=.9), meadow(640, "#ecdcb4", "#cbb685", step=110)]


def film():
    f = Film("lonbak", "#2f5a3a")

    # a king whom nobody knows
    s = f.shot(0, 0, 2)
    s.add(*street())
    a = s.at(1)
    folk = [s.add((lady if i % 2 else noble)(x, 790 + (i % 2) * 14, i, s=.96, flip=q)) for i, (x, q) in enumerate(((330, 1), (450, -1), (1290, 1), (1410, -1)))]
    for i, p in enumerate(folk):
        p.talk((.5 + i * .8, 2 + i * .8), (4 + i * .5, 6 + i * .5))
        p.front.hold(1 + i * .6, 70, -130, .5)
    hero = s.add(guest(-60, 830))
    hero.walk(0, 2.4, x=700)
    s.add(thought(700, 262, portrait("crown", s=1.1), t=1.9, s=.9).to(a, .7, o=0))
    old = s.add(Person(1180, 830, "#6a8f9a", None, "turban", "#f7f3ea", s=1.06, flip=-1, front=(46, -96), hatc="#d9762b"))
    old.front.hand.add(Node(P("M0 -40V104", "none", INK, 7) + P("M0 -40V104", "none", "#a8743f", 4), size=1.2))
    old.walk(a - 1.6, 1.8, x=930, pace=.7)
    old.talk((a + .2, s.D - .3))
    old.back.hold(a + 1, -70, -170, .6).shake(a + 1.6, s.D, 10, .6)
    hero.nod(a + 1.5)
    s.cam((0, -120, 60, 1.16), (a, 0, 70, 1.2), (s.D, 30, 110, 1.36))

    # Lonbak shares what he has
    s = f.shot(0, 2, 4)
    a, b = s.at(1), s.at(1, .42)
    s.add(sky("day"), Node(rect(L, T, WIDE, HIGH, lg(*SKIES["dusk"])), depth=.15, size=.3, o=0).to(a + .6, 2, o=1))
    s.add(far_hills(None, 400, .35, 71), meadow(640, "#ecdcb4", "#cbb685", step=110), front(420, 700), trees(("blossom", 1340, 760, 400), ("cypress", 1500, 740, 340)))
    s.add(rug(980, 760, 900, 80, "#8a5a3c", "#5a3620", o=0).to(b - .6, .5, o=1))
    man = s.add(lonbak(150, 826))
    man.walk(0, 1.4, x=620, pace=.5)
    man.front.hand.add(Node(CUP, 0, 6, size=1.4).to(b - .8, .2, o=0))
    buyers = [s.add((noble, lady, noble)[i](x, 822 + i % 2 * 10, i + 1, s=1.02, flip=-1)) for i, x in enumerate((830, 980, 1130))]
    for i, p in enumerate(buyers):
        t = 1.7 + i * .8
        man.front.hold(t, 104, -130, .3).hold(t + .5, 50, -110, .25)
        p.front.hold(t, 90, -120, .3).hold(t + .5, 14, -150, .3).hold(t + 1.2, 50, -100, .4)
        p.hide(b - .7 + i * .1, .4)
    man.hide(b - .1, .3)
    s.add(feast(980, 822, o=0).to(b, .4, o=1))
    host = s.add(lonbak(610, 836, False, seated=True, front=(60, -76), o=0).to(b, .3, o=1))
    host.talk((b + .5, s.D))
    for i, x in enumerate((800, 1180, 1340)):
        p = s.add((noble, lady, noble)[i](x, 800 if i < 2 else 830, i + 1, s=1.0, seated=True, flip=1 if x < 900 else -1, o=0).to(b + .1 + i * .15, .3, o=1))
        p.front.hold(b + .7 + i * .3, 64, -60, .5).hold(b + 1.4 + i * .3, 16, -100, .5)
    host.front.hold(b + .5, 96, -80, .5)
    s.cam((0, -100, 70, 1.2), (a, 20, 70, 1.2), (s.D, 90, 105, 1.34))

    # Baraham shares nothing
    s = f.shot(0, 4)
    s.add(*hall(560, a="#7a559c", b="#1f6f78", bg="#f6e7cc", night=True))
    s.add(rug(800, 650, 1000, 190, "#7c1f2c", "#1a3277"), *[extra(more.box(0, 0, 150, 84, c), x, y, 1.1) for x, y, c in ((1130, 730, "#7a3b22"), (1290, 760, "#1f6f78"), (1190, 640, "#a8396b"))], candle(480, 720, 1.1))
    s.add(feast(960, 836, True))
    man = s.add(miser(720, 836, s=1.2, seated=True, front=(60, -70)))
    s.add(coins(1130, 636, 4), coins(1300, 666, 4))
    beggar = s.add(Person(180, 806, "#a88a5a", None, "cap", "#f7f3ea", s=1, hatc="#8a7a5a", motif="#b99762"))
    beggar.walk(.1, 1, x=400)
    beggar.front.hold(1, 80, -130, .5)
    man.front.hold(.4, 100, -60, .4).hold(1, 18, -106, .4)
    man.turn(2, -1)
    man.back.hold(2.2, -96, -90, .5)
    man.front.hold(2.2, 90, -150, .4).shake(2.6, s.D - 1, 16, .4)
    man.talk((2.3, s.D - 1))
    beggar.head.to(3.2, .5, r=16)
    beggar.turn(3.6, -1)
    beggar.walk(3.9, 1.6, x=120)
    s.cam((0, 0, 70, 1.2), (s.D, 0, 105, 1.34))

    # a knock at the door
    s = f.shot(1, 0, 6)
    s.add(sky("dusk"), drift(170, 1, 900, 8), far_hills(None, 400, .35, 71), meadow(640, "#dccfa0", "#b5a878", step=80))
    house = s.add(front(980, 700, 560, 400))
    s.add(trees(("cypress", 1440, 760, 380), ("blossom", 80, 740, 380)))
    s.add(Node(P("M0 0V-120", "none", INK, 14) + P("M0 0V-120", "none", "#7a4a2a", 10) + C(0, -104, 13, "none", "#8793a3", 5), 1290, 790, size=1.1))
    a, b, c, d = s.at(1), s.at(3), s.at(4), s.at(5)
    horse = s.add(white_horse(-200, 846))
    hero = s.add(guest(-20, 826))
    horse.step(0, 1.9, x=480, period=.8)
    hero.walk(0, 1.9, x=760)
    hero.front.hold(1.9, 84, -170, .3).shake(2.2, a - .4, 20, .3)
    house.open(a - .3)
    man = s.add(lonbak(960, 712, False, s=.98, flip=-1, o=0).to(a - .1, .3, o=1))
    man.walk(a + .2, .8, x=990, y=822, s=1.06)
    hero.front.hold(a, 50, -110, .4).hold(a + 1.2, 26, -146, .5)
    hero.talk((a, b - .3))
    hero.lean(s.at(2), 8, .5).lean(b, 0, .5)
    man.front.hold(b, 90, -190, .4)
    man.back.hold(b, -80, -190, .4)
    man.talk((b, c), (d, s.D - .2))
    man.front.hold(d, 70, -120, .4).shake(d + .3, s.D, 14, .5)
    man.back.hold(d, -50, -110, .5)
    s.cam((0, -140, 60, 1.16), (a, 60, 85, 1.26), (s.D, 80, 130, 1.46))

    # chess, supper and wine
    s = f.shot(1, 6, 7)
    s.add(*room(570, True))
    h = s.D * .5
    s.add(Node(rect(-100, 0, 200, 14, "#8a5a3c", INK, 1.6), 1280, 742, size=1), fire(1280, 742, 120, 100, 7, 4, 28))
    pot = P("M-54 -56Q-62 0 0 4Q62 0 54 -56Z", "#4a4552", INK, 2) + P("M-62 -58H62", "none", "#8793a3", 8)
    s.add(Node(pot, 1280, 660, size=1.2), Node(None, 1280, 600, dust=dict(n=18, box=[-36, -10, 36, 0], vy=-46, sway=14, life=2, size=[8, 20], colors=["#ffffff44"])))
    s.add(Node(P("M1190 760L1226 610M1370 760L1334 610", "none", INK, 7), size=1))
    s.add(rug(720, 690, 1000, 150, "#8a5a3c", "#5a3620"), candle(300, 720, 1.1))
    hero = s.add(guest(470, 826, seated=True, s=1.18, front=(70, -70)))
    man = s.add(lonbak(970, 826, False, seated=True, s=1.14, flip=-1, front=(70, -70)))
    s.add(Node(chessboard(), 720, 812, s=.96, size=1.5).to(h + .1, .4, o=0))
    s.add(feast(720, 832, o=0).to(h + .3, .4, o=1))
    for i, p in enumerate((hero, man)):
        p.front.hold(.4 + i, 116, -66, .4).hold(1 + i, 60, -64, .5)
        p.head.to(.1, .4, r=9).to(h, .4, r=0)
    man.front.hand.add(extra(scenes.ewer(0, 40), 0, 0, .9, r=0, o=0).to(h + .4, .3, o=1))
    man.front.hold(h + .5, 110, -120, .6)
    hero.front.hand.add(Node(CUP, 0, 4, size=1.5, o=0).to(h + .4, .3, o=1))
    hero.front.hold(h + .5, 104, -92, .5).hold(h + 1.9, 16, -110, .5)
    man.talk((h + .3, h + 1.5))
    s.cam((0, 0, 80, 1.24), (h, -60, 125, 1.42), (s.D, -40, 125, 1.42))

    # the shirt, meat, and the leather bag
    s = f.shot(1, 7, 9)
    s.add(*street(seed=1))
    a = s.at(1)
    stall = rect(-150, -96, 300, 96, "#8a5a3c", INK, 1.8) + rect(-162, -110, 324, 18, "#a8743f", INK, 1.6) + P("M-150 -96V-330M150 -96V-330", "none", INK, 9) + cloth("M-190 -340H190L170 -270L128 -290L86 -268L43 -290L0 -268L-43 -290L-86 -268L-128 -290L-170 -270Z", "#c4382f", GOLD, 22) + P("M-150 -262H150", "none", INK, 4)
    ham = P(cr([(-13, 0), (-21, 34), (0, 56), (21, 34), (12, 0)], True), "#c4574a", INK, 1.5) + P("M0 0V-18", "none", "#f7f3ea", 6)
    butcher = s.add(noble(420, 750, 5, s=.98))
    s.add(Node(stall + G(ham, "translate(-100 -240)") + G(ham, "translate(-50 -240)") + G(ham, "translate(110 -240)"), 420, 790, size=1.1))
    for i, x in enumerate((620, 1500)):
        p = s.add((noble, lady)[i](x - 760 if x < 800 else x + 160, 792, i + 3, s=.96, flip=1 if x < 800 else -1))
        p.walk(a - .2, 3.4, x=1800 if x < 800 else -200, pace=.5)
        p.head.to(a + .6, .4, r=-6)
    broker = s.add(noble(1390, 826, 2, s=1.06, flip=-1))
    s.add(extra(more.box(0, 0, 150, 84), 1510, 800, .9))
    man = s.add(lonbak(860, 830, False))
    bag = water_bag(-44, -84, r=8)
    man.hold.kids.insert(0, bag)
    one = s.add(lady(1060, 826, 1, s=1.02, flip=-1))
    man.front.hand.add(Node(CUP, 0, 6, size=1.4).to(1.8, .2, o=0))
    man.front.hold(.2, 90, -130, .4).hold(1.6, 50, -100, .3)
    one.front.hold(.5, 60, -170, .3).shake(.8, 1.5, 16, .3)
    one.turn(1.3, 1)
    one.walk(1.5, 2.2, x=1900)
    shirt = P(cr([(-30, 0), (-12, -8), (12, -8), (30, 0), (44, 34), (28, 42), (22, 28), (22, 74), (-22, 74), (-22, 28), (-28, 42), (-44, 34)], True), "#8a5a3c", INK, 1.6) + P("M0 -6V70", "none", GOLD, 2)
    man.front.hand.add(Node(shirt, 0, 4, size=1.5, o=0).to(1.9, .2, o=1).to(2.9, .2, o=0))
    butcher.front.hand.add(Node(shirt, 0, 4, size=1.5, o=0).to(2.9, .2, o=1))
    man.turn(1.4, -1)
    man.walk(1.6, .8, x=650, pace=.4)
    meat = Node(ham, 0, 6, size=1.6, o=0)
    man.front.hand.add(meat.to(2.9, .2, o=1).to(a - .1, .3, o=0))
    man.front.hold(2.3, 96, -140, .4).hold(3.2, 50, -100, .4)
    butcher.front.hold(2.3, 100, -140, .4).hold(3.1, 40, -104, .4)
    s.wash("#3a2a50", (0, 0), (a - .6, 0), (a - .1, .5), (a + .4, 0), (s.D, 0))
    man.turn(a - .2, 1)
    man.walk(a, .9, x=860, pace=.4)
    c = a + (s.D - a) * .5
    man.front.hold(a + .6, 90, -140, .4).hold(a + 1.6, 40, -100, .5)
    man.head.to(a + 1.6, .5, r=12)
    man.walk(c - .7, .8, x=1130, pace=.4)
    bag.hide(c + .1, .2)
    man.front.hand.add(water_bag(0, 78, o=0).to(c + .1, .2, o=1).to(c + 1, .2, o=0))
    man.front.hold(c, 96, -130, .5).hold(c + 1.3, 70, -110, .4)
    broker.front.hand.add(water_bag(0, 78, o=0).to(c + 1, .2, o=1))
    broker.front.hold(c + .4, 90, -130, .5).hold(c + 1.2, 54, -100, .4)
    broker.back.hold(c + 1.3, 60, -140, .4)
    man.front.hand.add(coins(0, 0, 2, o=0).to(c + 1.7, .2, o=1))
    s.cam((0, 40, 50, 1.14), (2.6, -180, 95, 1.3), (a, -40, 70, 1.2), (c, 240, 95, 1.3), (s.D, 260, 120, 1.4))

    # goodbye
    s = f.shot(1, 9)
    s.add(sky("dawn"), sun(300, 220), far_hills(None, 400, .35, 71), meadow(640, step=80), front(1020, 700, 560, 400), trees(("cypress", 1440, 760, 380), ("blossom", 80, 740, 380)))
    man = s.add(lonbak(900, 822, False, flip=-1))
    horse = s.add(white_horse(560, 846, rider="guest", flip=1))
    horse.front.hold(.1, 80, -190, .4)
    horse.head.talk((.1, 1.5))
    man.lean(.4, 14, .5).lean(1.4, 0, .4)
    horse.to(1.6, .3, sx=-1)
    horse.step(1.8, s.D - 1.6, x=-260, period=.8)
    man.front.hold(1.7, 70, -230, .5).shake(2.1, s.D, 16, .5)
    s.cam((0, -20, 85, 1.26), (s.D, -40, 50, 1.14))

    # the rich man's door
    s = f.shot(2, 0, 4)
    s.add(sky("dusk"), Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#1f3f8c")), depth=.15, o=0, size=.3).to(3, 5, o=1), twinkle(26, o=0).to(5, 2, o=1), far_hills([ROCK[4], ROCK[2]], 400, .35, 90), meadow(640, "#c9c79a", "#9a9c70", step=80))
    house = s.add(front(1030, 700, 760, 520, True, "#5a1f2b"))
    s.add(trees(("cypress", 1530, 770, 430)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    horse = s.add(white_horse(-240, 846))
    hero = s.add(guest(-40, 826))
    horse.step(0, 1.7, x=420, period=.8)
    hero.walk(0, 1.7, x=780)
    hero.front.hold(1.6, 84, -170, .3).shake(1.9, a - .2, 20, .3)
    house.open(a - .2)
    man = s.add(miser(1010, 712, s=.98, flip=-1, o=0).to(a, .3, o=1))
    man.walk(a + .1, .6, x=1040, y=822, s=1.08, pace=.3)
    man.talk((a, b - .2), (c, s.D - .3))
    man.front.hold(a + .4, 90, -160, .3).shake(a + .7, b - .2, 20, .35)
    hero.front.hold(a, 50, -100, .4)
    hero.talk((b, c - .2))
    hero.front.hold(b + .2, 76, -50, .5)
    hero.back.hold(b + .2, -50, -90, .5)
    man.front.hold(b, 40, -108, .4)
    man.lean(c, 9, .5)
    man.front.hold(c + .4, 100, -176, .4).shake(c + .8, s.D, 10, .35)
    hero.head.to(c + 1.4, .4, r=-5)
    horse.hold.swing("r", 1.2, 1.6, 0, 2, s.D)
    hero.nod(s.D - 1.4, 12)
    s.cam((0, -140, 60, 1.16), (a, 60, 80, 1.24), (s.D, 90, 130, 1.46))

    # one eats, one watches
    s = f.shot(2, 4)
    s.add(sky("night"), twinkle(30), moonlight(260, 180), far_hills(more.NIGHT, 400, .35, 90), meadow(640, "#8ba58c", "#5f7f70", step=80))
    house = s.add(front(1100, 700, 760, 520, True, "#5a1f2b"))
    house.door.at["sx"] = .14
    a, b, c = s.at(1), s.at(2), s.at(3)
    horse = s.add(white_horse(170, 790, s=.7))
    horse.hold.swing("r", 1.2, 2.2)
    s.add(Node(cloth(cr([(-210, 0), (-190, -22), (200, -26), (230, 2), (190, 18), (-190, 18)], True), "#2b4fa0", GOLD, 18), 470, 826, size=1.2))
    hero = guest(0, 0, s=1.06, front=(20, -100), back=(-30, -196))
    hero.head.at["r"] = 8
    s.add(lying(hero, 610, 812, -86).swing("sy", .012, 3))
    s.add(rug(1120, 752, 700, 90, "#7c1f2c", "#1a3277"), candle(1390, 800, 1))
    man = s.add(miser(1130, 830, s=1.18, seated=True, flip=-1, front=(70, -70)))
    s.add(feast(960, 838, True, s=.8))
    t = .8
    while t < b - 1:
        man.front.hold(t, 116, -52, .4).hold(t + .5, 20, -104, .4)
        t += 1.3
    man.front.hand.add(Node(P(cr([(-13, 0), (-19, 26), (0, 40), (18, 26), (12, 0)], True), "#b0643a", INK, 1.5) + P("M0 0V-16", "none", "#f7f3ea", 6), 0, 4, r=170, size=1.6).to(.1, .1, o=1))
    man.talk((b, c - .1), (c + .1, s.D - .6))
    man.front.hold(b, 70, -150, .4).hold(c, 110, -110, .4)
    s.cam((0, -140, 70, 1.2), (a, 0, 70, 1.2), (s.D, 80, 130, 1.44))

    # the silk handkerchief
    s = f.shot(3)
    s.add(sky("dawn"), sun(330, 210), far_hills([ROCK[4], ROCK[2]], 400, .35, 90), meadow(640, "#dfe0ae", "#aeb985", step=80))
    s.add(front(1100, 700, 760, 520, True, "#5a1f2b"))
    a, b = s.at(1), s.at(2)
    m = a + (b - a) * .55
    horse = s.add(white_horse(170, 800, s=.7))
    horse.hold.swing("r", 1.2, 2.2)
    s.add(Node(MUCK, 640, 836, size=1.5).to(a + .8, m - a - 1, o=0))
    hero = s.add(guest(470, 826))
    down = guest(500, 832, seated=True, front=(70, -60), o=0)
    man = s.add(miser(860, 822, flip=-1))
    man.talk((.2, a - .2))
    man.front.hold(.2, 90, -40, .4).shake(.6, a - .3, 12, .4)
    man.lean(.2, 8, .4).lean(a, 0, .5)
    hero.nod(1.4, 12)
    hero.hide(a, .25)
    s.add(down.show(a, .25))
    down.front.hand.add(Node(SILK, 0, 6, size=1.6).to(m, .05, o=0))
    down.lean(a + .2, 16, .5).lean(m - .7, 0, .4)
    down.front.hold(a + .3, 112, -14, .4).shake(a + .8, m - .8, 16, .4)
    down.front.hold(m - .6, 30, -200, .4).hold(m - .1, 104, -160, .16, IN)
    fly = s.add(Node(SILK, 640, 630, o=0, size=1.6).to(m, .05, o=1).to(m, 1.1, LINEAR, x=1210, r=300))
    fly.to(m, .5, OUT, y=470).to(m + .5, .6, IN, y=824)
    man.turn(m + .2, 1)
    man.walk(b - .4, .9, x=1120, pace=.24)
    man.front.hold(b - .3, 100, -170, .3)
    man.lean(b + .6, 24, .4).lean(b + 1.3, 0, .4)
    man.front.hold(b + .6, 96, -8, .4).hold(b + 1.3, 70, -170, .5)
    fly.hide(b + 1.1, .1)
    man.front.hand.add(Node(SILK, 0, 8, size=1.6, o=0).to(b + 1.1, .1, o=1))
    man.back.hold(b + 1.6, 40, -140, .5)
    man.head.to(b + 1.7, .4, r=-5)
    s.cam((0, -120, 85, 1.26), (m, -110, 110, 1.36), (b + .5, 160, 85, 1.26), (s.D, 200, 120, 1.4))

    # the guest is the king
    s = f.shot(4, 0, 2)
    s.add(*hall(560, a="#1f6f78", b="#c4382f"))
    s.add(rug(), seat(800, 742, "#5a1f2b", s=1.22))
    a = s.at(1)
    king_ = s.add(bahram(800, 695, s=1.2, seated=True, front=(56, -80), back=(-54, -70)))
    for x, i in ((180, 0), (1420, 1)):
        s.add(soldier(x, 760, i, s=1.02, flip=1 if x < 800 else -1)).front.hand.add(spear())
    good = s.add(lonbak(-80, 830, False))
    bad = s.add(miser(1690, 830, flip=-1))
    good.walk(0, 1.8, x=450)
    bad.walk(0, 1.8, x=1130)
    for i, p in enumerate((good, bad)):
        p.lean(2, -9, .3).lean(3.2, 16, .6).lean(4.4, 0, .5)
        p.front.hold(1.9, 66, -190, .3).hold(3.2, 40, -110, .5)
        p.back.hold(1.9, -60, -180, .3).hold(3.2, 10, -110, .5)
    bad.head.to(2.6, .4, r=14)
    s.add(thought(800, 262, portrait("turban", s=1.1), t=1.6, s=.8).to(a - .4, .6, o=0))
    king_.front.hold(a, 96, -130, .5)
    king_.back.hold(a + .6, -100, -120, .5)
    king_.talk((a, a + 3))
    good.lean(a + 3, 12, .6)
    good.front.hold(a + 1.5, 26, -146, .5)
    for i, c in enumerate(("#7a3b22", "#1f6f78", "#a8396b")):
        p = s.add(noble(1720 + i * 170, 846, i + 1, s=.98, flip=-1, beard=None))
        p.front.hold(a - .2, 40, -120, .1)
        p.back.hold(a - .2, 10, -110, .1)
        p.walk(a - .6, 2.8, x=(620, 320, 200)[i] - 44, pace=.4)
        load = Node(more.box(0, 0, 120, 66, c), 44, -86, size=1.2)
        p.hold.kids.insert(3, load.to(a + 2.6, .2, o=0))
        s.add(Node(more.box(0, 0, 120, 66, c), (620, 320, 200)[i], (858, 862, 846)[i], size=1.2, o=0).to(a + 2.6, .2, o=1))
        p.walk(a + 3.2 + i * .15, 2.4, x=-300 - i * 80, pace=.45)
    s.cam((0, 0, 45, 1.12), (a, 0, 65, 1.18), (s.D, -120, 105, 1.34))

    # now it is your turn to watch
    s = f.shot(4, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 9), far_hills(None, 400, .35, 71), meadow(640, "#cfe2b4", "#9dc08c"), front(330, 700), trees(("blossom", 1380, 750, 420)))
    a, b = s.at(1), s.at(2)
    s.add(rug(700, 730, 1000, 110, "#8a2433", "#1a3277"))
    eaters = [s.add(q) for q in (noble(200, 776, 0, s=1, seated=True), lady(460, 770, 0, s=.98, seated=True), Person(780, 770, "#a88a5a", None, "cap", "#f7f3ea", s=1, seated=True, flip=-1, hatc="#8a7a5a", motif="#b99762"), lonbak(330, 838, False, s=1.12, seated=True), noble(905, 838, 5, s=1.02, seated=True, flip=-1))]
    s.add(feast(620, 800, True), feast(620, 846, True, s=.9))
    for i, p in enumerate(eaters):
        t = .5 + i * .27
        while t < s.D - 1.4:
            p.front.hold(t, 100, -56, .5).hold(t + .8, 18, -104, .5)
            t += 2.1
    eaters[3].talk((1, 3), (b, s.D - 1.4))
    king_ = s.add(bahram(1080, 830))
    bad = s.add(miser(1290, 830, flip=-1))
    king_.front.hand.add(coins(0, -4, 4).to(1.2, .1, o=0))
    king_.front.hold(.2, 96, -120, .6).hold(1.6, 50, -100, .5)
    bad.front.hold(.4, 88, -110, .5).hold(1.8, 40, -130, .5)
    bad.front.hand.add(coins(0, -4, 4, o=0).to(1.2, .1, o=1))
    bad.head.to(2, .5, r=14)
    king_.talk((a, s.D - 2))
    king_.front.hold(a, 70, -160, .5)
    king_.back.hold(b, -96, -120, .5).shake(b + .5, s.D, 8, .6)
    bad.head.to(b + .4, .5, r=0)
    s.cam((0, 240, 120, 1.4), (b, 200, 95, 1.3), (s.D, 30, 50, 1.14))
    return f
