"""Alexander and Queen Qaydafeh."""
from cast import *
from sets import *
from stage import Film
from alexander_wonders import alexander, rides


def qaydafeh(x, y, **k):
    return Person(x, y, "#a8396b", "#f0c25a", "crown", female=True, **{"motif": "#fbf0dc", "step": 14, "s": 1.14, "front": (30, -108), "back": (-26, -104), **k})


def messenger(x, y, **k):
    """Alexander without his crown, in a messenger's clothes."""
    return Person(x, y, "#2b4fa0", None, "turban", None, **{"hatc": "#c4382f", "motif": "#e6bf73", "s": 1.16, "front": (34, -106), **k})


def minister(x, y, crowned=True, **k):
    return Person(x, y, "#2f5a3a", "#d9b27a", "crown" if crowned else "none", "#4a3626", **{"s": 1.14, "front": (34, -106), **k})


def son(x, y, **k):
    """The prince who was a captive."""
    return Person(x, y, "#2f7a56", "#d9762b", "diadem", None, **{"motif": "#f0d078", "s": 1.12, "front": (34, -106), **k})


def other_son(x, y, **k):
    return Person(x, y, "#2a2233", "#8a2433", "diadem", "#1b1118", **{"motif": "#c98f28", "s": 1.14, "front": (34, -106), **k})


def silk(s=1):
    """The portrait on silk; its upper edge is at y = 0, so that it can be unrolled."""
    head = looks(-190, "crown", None, False, "#f6d9bd", "#c4382f", 1.4)
    o = rect(-62, 0, 124, 158, "#1f6f78", INK, 1.6) + rect(-55, 7, 110, 144, "none", GOLD, 2.4) + clip("M-54 8H54V150H-54Z", G(cloth(cr([(-46, 160), (-42, 122), (-16, 104), (16, 104), (42, 122), (46, 160)], True), "#c4382f") + P(rib([(0, 112), (0, 92)], [10, 9], 4), "#f6d9bd", INK, 1.1), "") + G(head, "translate(-2 310)"))
    return Node(o + rect(-72, 152, 144, 11, GOLD, INK, 1.4), s=s, size=1.8, kids=[Node(rect(-72, -7, 144, 12, GOLD, INK, 1.4), size=1.8)])


def crystal(night=False, arch=(800, 330, 420)):
    """Walls of crystal over a floor of sandalwood."""
    wall, _ = hall(560, a="#7fb0d0", b="#b9a9dd", bg="#eaf4fa", night=night, arch=arch)
    shine = Node(None, dust=dict(n=34, box=[60, 130, 1540, 520], life=2.8, size=[1.6, 4], colors=["#ffffff", "#dff2ff"]), depth=.8)
    boards = "".join(P(f"M{L} {y}H{L + WIDE}", "none", "#8a4f2c", 1.6) + "".join(P(f"M{x + (i % 3) * 110} {y}v40", "none", "#8a4f2c", 1.4) + P(f"M{x + (i % 3) * 110 + 40} {y + 18}q50 -9 110 2", "none", "#a8633a", 1.4) for x in range(L, L + WIDE, 330)) for i, y in enumerate(range(560, 1040, 40)))
    return [wall, shine, Node(rect(L, 560, WIDE, 500, lg("#cf8f5a", "#b06f40"), INK, 2) + boards, depth=.95, size=.75)]


def film():
    f = Film("alexander-qaydafeh", "#7a2a4a")
    canvas = lambda: [Node(rect(L, T, WIDE, HIGH, "#e6cfa4") + "".join(P(f"M{x} {T}L{x + (x - 800) * .22:.0f} 640", "none", ("#c4382f", "#2b4fa0")[i % 2], 26) for i, x in enumerate(range(-200, 1900, 130))) + rect(L, 560, WIDE, 40, "#c4382f", GOLD, 3), depth=.8, size=.6), Node(rect(L, 600, WIDE, 500, "#d9b27a", INK, 2), depth=.95, size=.5), rug(800, 660, 1000, 190, "#1f3f4a", "#8a2433")]
    palace = lambda x=1000: Node(more.castle(x, 640, 520, 380, "#7fb0d0", "#a8396b", win=((x + 70, 520, 80, 120, ""), (x + 370, 520, 80, 120, ""))), depth=.8, size=.9)

    # a wise queen
    s = f.shot(0, 0, 2)
    s.add(*crystal(), rug(800, 640, 900, 200, "#1a3277", "#7a2a4a"), seat(860, 742, "#2b4fa0", s=1.2))
    a = s.at(1)
    queen = s.add(qaydafeh(860, 697, s=1.18, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    poor = [s.add(Person(x, 832, c, None, h, b, female=h == "veil", s=1.04, hatc="#d9c3b0", motif="#d9c08a")) for x, c, h, b in ((60, "#a8703f", "cap", "#f7f3ea"), (-70, "#6f8a6a", "veil", None))]
    for i, p in enumerate(poor):
        p.walk(0, 1.6, x=600 - i * 130, pace=.4)
        p.lean(1.7 + i * .2, 16, .5).lean(3.6 + i * .2, 0, .5)
        p.front.hold(2 + i * .2, 74, -112, .5)
        p.turn(a + .4 + i * .15, -1)
        p.walk(a + .7 + i * .15, 2.6, x=-60 - i * 130, pace=.4)
    queen.front.hold(1.8, 100, -110, .6).hold(a, 50, -120, .6)
    gold_ = Node("".join(C(X, Y, 9, GOLD, INK, 1.3) for X, Y in ((-10, 4), (10, 4), (0, -8))), 740, 640, o=0, size=1.5)
    s.add(gold_.to(2.2, .1, o=1).to(2.3, .7, x=684, y=704).to(3.1, .2, o=0))
    queen.talk((1.2, 3), (a + 1.6, a + 3.4))
    for i, x in enumerate((1180, 1320)):
        s.add(lady(x, 806 + i * 20, i + 2, s=1.03, flip=-1))
    s.add(thought(500, 280, Horse(-10, 86, .4, 1, "#e9e2d6", "#2b4fa0", "#b9ada0", robe="#c4382f", trousers="#dfe7ee", hat="crown", motif="#f0d078", front=(120, -210)), t=a + .4, s=.95))
    queen.head.to(a + .6, .6, r=-6)
    s.cam((0, -30, 50, 1.16), (s.D, 0, 40, 1.2))

    # the secret painter
    s = f.shot(0, 2)
    s.add(sky("gold"), drift(160, 1, 200, 12), far_hills([ROCK[4], ROCK[2]], 420, .35, 8), meadow(640, *SAND, step=92))
    s.add(Node(more.tent(1330, 760, 1.15, "#c4382f", "#2b4fa0") + more.tent(130, 740, .9, "#2b4fa0", "#f0c25a"), size=1))
    lord = s.add(alexander(980, 832))
    men = [s.add(soldier(x, 826 + i * 8, i, s=1.02, flip=-1)) for i, x in enumerate((1160, 1290))]
    lord.talk((.4, 3.6))
    lord.front.hold(.4, 86, -150, .5).hold(2.6, 60, -190, .5)
    lord.turn(3.8, -1)
    lord.front.hold(3.8, 34, -106, .5)
    for i, m in enumerate(men):
        m.nod(1 + i, 9, .4)
    bush = "".join(P(cr([(X - 60, 0), (X - 66, -50), (X - 30, -92), (X + 16, -96), (X + 56, -60), (X + 62, 0)], True), c, INK, 1.6) for X, c in ((-70, "#4f8a5a"), (60, "#5f9a5a"), (0, "#3f7a4a"))) + field(-110, -70, 120, -4, 36, .7)
    artist = s.add(Person(430, 832, "#7a559c", "#e6bf73", "turban", "#8d8478", s=1.1, hatc="#2f7a56", front=(74, -140), back=(56, -98)))
    sheet = silk(.62)
    sheet.at.update(x=536, y=600, sx=.92)
    s.add(sheet)
    brush = extra(P("M0 10L-3 -44L3 -44Z", "#7a4a2a", INK, 1.2) + P("M-4 -44Q0 -66 4 -44Z", "#c4382f", INK, 1), 0, 0, 1, r=60)
    artist.front.hand.add(brush)
    artist.front.shake(.2, 3.6, 12, .5)
    artist.head.to(1, .3, r=-6).to(1.8, .3, r=7).to(2.6, .3, r=-6).to(3.3, .3, r=6)
    s.add(Node(bush, 640, 846, s=1.1, size=1.2))
    artist.lean(3.8, 24, .4)
    artist.to(3.8, .5, y=870)
    sheet.to(3.8, .5, y=690)
    s.cam((0, -80, 50, 1.2), (s.D, -120, 70, 1.42))

    # pay me tribute
    s = f.shot(1, 0, 1)
    s.add(*canvas(), seat(620, 740, "#2b4fa0", s=1.12))
    lord = s.add(alexander(620, 698, s=1.14, seated=True, front=(60, -100), back=(-54, -70)))
    scribe = s.add(Person(960, 832, "#d9b27a", "#1f6f78", "turban", "#f7f3ea", s=1.1, flip=-1, seated=True, hatc="#d9762b", front=(60, -84), back=(50, -60)))
    s.add(Node(more.scroll(0, 0), 880, 760, s=.8, r=-70, size=1.4))
    scribe.front.shake(.4, s.D - 1.2, 9, .4)
    lord.talk((.3, s.D - .8))
    lord.front.hold(.4, 96, -160, .4).shake(.9, 3, 14, .5).hold(3.2, 60, -210, .4)
    for i, x in enumerate((1170, 1300)):
        g = s.add(soldier(x, 806 + i * 16, i, s=1.04, flip=-1))
        g.front.hand.add(spear(220))
        g.front.hold(3.3 + i * .1, 40, -150, .3)
    s.cam((0, 0, 50, 1.18), (s.D, -40, 50, 1.32))

    # no weak king
    s = f.shot(1, 1)
    s.add(*crystal(), rug(800, 640, 900, 200, "#1a3277", "#7a2a4a"), seat(800, 720, "#2b4fa0", s=1.14))
    queen = s.add(qaydafeh(800, 832, s=1.22))
    page = Node(more.scroll(0, 0), 0, 6, s=.7, size=1.3)
    queen.front.hand.add(page.to(2.2, .7, y=130, r=140).to(2.7, .3, o=0))
    queen.front.hold(0, 62, -132, .01).hold(1.6, 96, -150, .4).hold(2.9, 60, -200, .5)
    queen.head.to(.2, .4, r=8).to(1.5, .4, r=-7)
    queen.talk((1.8, s.D - .4))
    post = s.add(noble(1180, 832, 0, s=1.08, flip=-1))
    post.lean(2, 16, .5)
    for i, x in enumerate((330, 470)):
        m = s.add((lady, noble)[i](x, 806 + i * 18, i + 2, s=1.04))
        m.nod(2.6 + i * .3, 9, .4)
    s.cam((0, 40, 50, 1.18), (s.D, 0, 50, 1.38))

    # the captive
    s = f.shot(2, 0, 2)
    s.add(sky("dusk"), drift(170, 1, 300, 12), far_hills([ROCK[1], ROCK[3]], 430, .35, 18), meadow(650, "#d5c69a", "#b09a68"))
    s.add(Node(more.tent(1370, 760, 1.2, "#c4382f", "#2b4fa0"), size=1))
    a = s.at(1)
    for i in range(3):
        k = s.add(knight(-300 - i * 150, 750 + i * 14, i, s=.56))
        k.step(0, 3.6, x=440 - i * 150)
    lord = s.add(alexander(1060, 836, flip=-1, front=(16, -146)))
    lord.head.to(.2, .5, r=7).to(a, .4, r=0)
    boy = s.add(son(150, 832, front=(22, -112), back=(12, -108)))
    boy.head.at["r"] = 12
    boy.add(Node(C(0, 0, 13, "none", "#5a3620", 5), 20, -112, size=1.4))
    boy.walk(0, 3.4, x=800, pace=.46)
    boy.head.to(3.6, .5, r=-4)
    guard = s.add(soldier(20, 836, 0, s=1.08))
    guard.walk(0, 3.4, x=660, pace=.46)
    lord.front.hold(a + 1.4, 74, -150, .5)
    lord.nod(s.D - 1.6, 8, .4)
    s.cam((0, -60, 50, 1.16), (s.D, 100, 60, 1.32))

    # the king plays a messenger
    s = f.shot(2, 2, 4)
    s.add(*canvas(), seat(1160, 742, "#2b4fa0", s=1.16))
    a = s.at(1)
    lord = s.add(alexander(700, 832))
    bare = s.add(Person(700, 832, "#dfe7ee", "#c4382f", "none", None, s=1.16, motif="#f0d078", front=(34, -106), o=0))
    plain = messenger(700, 832, o=0)
    judge = s.add(minister(900, 832, False, flip=-1))
    judge.lean(.5, 13, .5).lean(2.4, 0, .5)
    for p in (lord, bare):
        p.front.hold(.4, 50, -230, .4).hold(1.2, 92, -190, .7)
        p.back.hold(.4, 36, -224, .4).hold(1.2, 76, -186, .7)
    s.add(Node(crown(0, 0, 1.4), 700, 566, o=0, size=1.8)).to(.9, .1, o=1).to(1.2, .8, x=868, y=584).to(2.3, .1, o=0)
    judge.head.add(Node(crown(1, -54, 1.2), o=0, size=1.8).to(2.25, .1, o=1))
    plain.show(2.1, .3)
    bare.show(.95, .15).hide(2.15, .35)
    lord.hide(1, .15)
    judge.turn(2.5, 1)
    judge.walk(2.6, 1, x=1140, y=780, pace=.35)
    sat = s.add(minister(1160, 698, True, flip=-1, seated=True, s=1.12, front=(56, -80), back=(-54, -70), o=0))
    judge.hide(3.5, .25)
    sat.show(3.45, .25)
    plain.turn(2.5, -1)
    plain.walk(2.7, 1.3, x=60, pace=.35)
    boy = s.add(son(720, 836, seated=True, front=(40, -70), back=(30, -66), o=0))
    walkin = s.add(son(-140, 832, front=(22, -112), back=(12, -108)))
    guard = s.add(soldier(-280, 826, 0, s=1.08))
    s.add(plain)
    walkin.walk(4, 1.5, x=720, pace=.3)
    guard.walk(4, 1.5, x=560, pace=.3)
    walkin.hide(5.6, .2)
    boy.show(5.55, .2)
    boy.head.to(5.8, .4, r=14)
    sat.talk((5.2, a - .4), (a + 3, a + 4.4))
    sat.front.hold(5.2, 96, -160, .4).shake(5.7, a - .5, 12, .4)
    guard.front.hand.add(blade(165, 1.1).to(6, .2, o=1).to(a + 3.4, .3, o=0))
    guard.front.hold(0, 14, -112, .01).hold(6.2, 44, -240, .5).hold(a + 3.4, 34, -106, .5)
    plain.turn(4.4, 1)
    plain.walk(a - .4, .9, x=390, pace=.24)
    pleading = s.add(messenger(910, 836, seated=True, front=(50, -80), o=0))
    plain.walk(a + .55, .6, x=880, pace=.2)
    plain.hide(a + 1.2, .2)
    pleading.show(a + 1.15, .2)
    pleading.front.hold(a + 1.5, 70, -160, .5)
    pleading.back.hold(a + 1.5, 52, -150, .5)
    pleading.talk((a + 1.4, a + 3))
    sat.front.hold(a + 3, 80, -110, .5)
    sat.head.to(a + 3.2, .3, r=9).to(a + 3.8, .3, r=0)
    boy.head.to(a + 3.6, .5, r=-6)
    boy.front.hold(a + 4, 60, -146, .5)
    boy.back.hold(a + 4, 46, -140, .5)
    s.cam((0, 0, 50, 1.18), (3, 0, 50, 1.18), (6, 60, 50, 1.2), (s.D, 100, 60, 1.32))

    # home to his mother
    s = f.shot(2, 4)
    s.add(sky("day"), sun(300, 170), drift(160, 1, 600, 12))
    s.add(Node(rect(L, 440, WIDE, 240, lg("#5d8fb8", "#8fb0cf"), "#eef5fb", 2) + "".join(P(f"M{R.uniform(L, L + WIDE):.0f} {R.uniform(456, 580):.0f}q20 -9 40 0", "none", "#eef5fb", 2) for _ in range(60)), depth=.4, size=.6), palace(1050), meadow(610), trees(("cypress", 930, 690, 260), ("cypress", 1640, 690, 280)))
    prince = s.add(Horse(330, 780, .72, 1, "#8a5a3c", "#7a559c", "#3b2016", robe="#d9762b", trousers="#2f7a56", hat="diadem", motif="#f0d078"))
    guest = s.add(Horse(40, 850, .8, 1, "#e9e2d6", "#d9b27a", "#b9ada0", robe="#2b4fa0", trousers="#c4382f", hat="turban", motif="#e6bf73"))
    prince.step(0, s.D, x=960, period=.95)
    guest.step(0, s.D, x=640, period=.95)
    prince.head.talk((.8, 3))
    prince.front.hold(.8, 130, -200, .6).hold(3.4, 108, -110, .6)
    guest.head.to(1.4, .5, r=-6)
    s.cam((0, -140, 50, 1.2), (s.D, 90, 40, 1.18))

    # the feast in the crystal palace
    s = f.shot(3, 0, 3)
    s.add(*crystal(), seat(1080, 730, "#2b4fa0", s=1.18), rug(680, 690, 760, 140, "#1a3277", "#7a2a4a"))
    a, b = s.at(1), s.at(2)
    queen = s.add(qaydafeh(1080, 686, s=1.16, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    boy = s.add(son(820, 800, s=1.04, seated=True, flip=-1, front=(40, -70)))
    guest = s.add(messenger(560, 820, s=1.12, seated=True, front=(40, -70)))
    cup = lambda: extra(P("M-13 -20H13Q11 2 3 6V16H10V20H-10V16H-3V6Q-11 2 -13 -20Z", GOLD, INK, 1.4), 0, 0, 1)
    guest.front.hand.add(cup())
    guest.front.hold(1.4, 28, -146, .6).hold(2.8, 60, -110, .6).hold(a + 1.4, 28, -146, .6).hold(a + 2.6, 60, -110, .6)
    s.add(extra(scenes.fruit(0, 0), 690, 822, 1.2), extra(scenes.ewer(0, 0, 1, GOLD), 770, 836, 1))
    player = s.add(lady(330, 816, 2, s=1.02, seated=True, front=(20, -70), back=(48, -108)))
    player.hold.kids.insert(3, extra(more.lute(0, 0, 0, 1), 16, -72, .95, r=48))
    player.front.shake(0, b, 12, .42)
    boy.talk((.6, 3))
    boy.front.hold(.6, 80, -140, .5).hold(3.2, 40, -70, .5)
    queen.lean(a, 11, .7).lean(b, 0, .6)
    queen.head.to(a, .5, r=6)
    queen.front.hold(a + .6, 26, -140, .6).hold(b, 90, -160, .4)
    queen.talk((b, b + 1))
    maid = s.add(lady(1560, 836, 4, s=1.06, flip=-1))
    roll = Node(rect(-46, -11, 92, 22, "#1f6f78", INK, 1.8) + rect(-54, -13, 9, 26, GOLD, INK, 1.3) + rect(45, -13, 9, 26, GOLD, INK, 1.3), 10, 4, r=20, size=1.5)
    maid.front.hand.add(roll)
    maid.front.hold(0, 60, -120, .01)
    maid.walk(b - 1.4, 2.4, x=1260, pace=.4)
    s.cam((0, -120, 50, 1.2), (a, 0, 50, 1.16), (s.D, 110, 40, 1.26))

    # alone with her
    s = f.shot(3, 3, 5)
    s.add(*crystal(True), rug(800, 660, 900, 180, "#1a3277", "#7a2a4a"), candle(420, 700, 1.1), candle(1180, 700, 1.1))
    a = s.at(1)
    queen = s.add(qaydafeh(980, 832, s=1.2, flip=-1))
    guest = s.add(messenger(620, 836, s=1.2))
    queen.back.hand.add(Node(roll.art, 0, 4, r=80, size=1.5))
    queen.back.hold(0, -40, -96, .01)
    queen.talk((.3, a - .4))
    queen.front.hold(.4, 84, -146, .6).hold(a - .6, 34, -108, .6)
    guest.front.hold(a - .3, 14, -140, .5)
    guest.lean(a, 14, .5).lean(a + 1.8, 0, .5)
    guest.talk((a, s.D - .5))
    s.cam((0, 0, 50, 1.2), (s.D, 0, 60, 1.38))

    # the portrait
    s = f.shot(3, 5)
    s.add(*crystal(True, None), rug(800, 660, 900, 180, "#1a3277", "#7a2a4a"), candle(330, 700, 1.1), candle(1270, 700, 1.1))
    a, b = s.at(1), s.at(2)
    queen = s.add(qaydafeh(1060, 832, s=1.24, flip=-1, front=(86, -196), back=(70, -190)))
    guest = s.add(messenger(610, 836, s=1.24))
    sheet = silk(1.12)
    sheet.at.update(x=880, y=520, sy=.05)
    s.add(Node(None, 880, 610, glow=[250, "#fff0b066"], o=0).to(1, .8, o=1), sheet.to(.9, 1, OUT, sy=1))
    queen.talk((.1, 1.8))
    guest.lean(1.8, -9, .4)
    guest.back.hold(1.8, -60, -120, .4)
    guest.front.hold(1.8, 70, -170, .4).hold(a + .6, 18, -146, .5).hold(b, 26, -92, .4).hold(b + 2, 90, -140, .4)
    pale = Node(G(looks(-190, "turban", None, False, "#eef0e6", "#c4382f"), "translate(-1 196)"), o=0, size=1.8)
    guest.head.kids.insert(0, pale.to(a - .6, 1, o=1))
    guest.head.to(a + .6, .5, r=11).to(b, .4, r=0)
    guest.lean(b, 4, .4)
    guest.talk((b, s.D - .3))
    queen.head.to(b + 1, .5, r=-5)
    s.cam((0, 20, 40, 1.24), (a, -20, 40, 1.34), (s.D, -30, 40, 1.44))

    # she laughs
    s = f.shot(4, 0, 4)
    s.add(sky("night"), twinkle(36), moonlight(1190, 180), far_hills(more.NIGHT, 460, .3, 28), Node(rect(L, 470, WIDE, 130, lg("#2f4f86", "#5d7da3")), depth=.4, size=.4), trees(("cypress", 250, 720, 380), ("blossom", 430, 720, 330), ("cypress", 1420, 720, 360)))
    pillars = "".join(rect(x - 26, T, 52, 780, "#cfe4f0", INK, 2) + rect(x - 36, 118, 72, 24, GOLD, INK, 1.6) + rect(x - 36, 636, 72, 30, GOLD, INK, 1.6) for x in (120, 800, 1480))
    s.add(Node(rect(L, 640, WIDE, 500, "#c17f4c", INK, 2) + "".join(P(f"M{L} {y}H{L + WIDE}", "none", "#8a4f2c", 1.6) for y in range(680, 1080, 40)) + rect(L, 610, WIDE, 40, "#7fb0d0", INK, 1.8) + vine(L, 630, L + WIDE, 630, 11, GOLD, 60) + pillars + rect(L, 60, WIDE, 60, "#1a3277", GOLD, 2.4) + vine(L, 90, L + WIDE, 90, 20, GOLD, 82, "#e6c36a"), size=.8))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(candle(760, 836, .9))
    queen = s.add(qaydafeh(970, 832, s=1.22, flip=-1))
    guest = s.add(messenger(590, 836, s=1.2))
    guest.head.at["r"] = 11
    queen.hold.swing("y", -5, .32, 0, .1, a - .2)
    queen.head.to(.1, .3, r=-9).to(a - .2, .4, r=0)
    queen.front.hold(.1, 30, -150, .3).hold(a, 80, -140, .5).hold(b, 90, -180, .5).hold(c, 50, -112, .6)
    queen.talk((.1, a - .2), (a, b - .2), (b, c - .3), (c, s.D - .3))
    queen.walk(b, .8, x=900, pace=.35)
    guest.head.to(b + 1, .6, r=0)
    guest.front.hold(c, 14, -140, .6)
    guest.lean(c + .4, 10, .5)
    s.cam((0, 0, 50, 1.2), (s.D, -20, 50, 1.36))

    # a promise and a warning
    s = f.shot(4, 4)
    s.add(*crystal(True), rug(800, 660, 900, 180, "#1a3277", "#7a2a4a"), candle(1230, 700, 1.1))
    a = s.at(1)
    queen = s.add(qaydafeh(930, 832, s=1.2, flip=-1))
    guest = s.add(messenger(640, 836, s=1.2))
    foe = s.add(other_son(-120, 790, s=1.04))
    queen.talk((.2, a - .4), (a + .1, s.D - .8))
    queen.front.hold(.4, 86, -150, .6).hold(a, 24, -146, .5)
    queen.head.to(a, .3, r=-4)
    family = Node(None, kids=[Person(-54, 92, "#2f7a56", "#d9762b", "diadem", None, s=.62, motif="#f0d078"), Person(8, 92, "#2a2233", "#8a2433", "diadem", "#1b1118", s=.64, motif="#c98f28", flip=-1), Node(more.castle(50, 92, 90, 90, "#7fb0d0", "#a8396b"), size=1.2)])
    s.add(thought(800, 280, family, t=.6, s=.95).to(a - .4, .6, o=0))
    foe.front.hand.add(blade(165, 1.1))
    foe.front.hold(0, 44, -150, .01)
    foe.walk(a - .2, 2, x=330, pace=.45)
    foe.head.swing("r", 5, 1.2, 0, a + 2, s.D)
    foe.turn(a + 3.6, -1)
    foe.walk(a + 3.9, 2, x=-60, pace=.42)
    guest.head.to(a + 1, .4, r=8)
    guest.front.hold(1.4, 40, -120, .5).hold(a + 1, 14, -140, .5)
    s.cam((0, 0, 40, 1.18), (a, -40, 40, 1.18), (s.D, -90, 50, 1.26))

    # his word
    s = f.shot(5, 0, 1)
    s.add(*crystal(), rug(800, 640, 900, 200, "#1a3277", "#7a2a4a"), seat(1040, 742, "#2b4fa0", s=1.18))
    queen = s.add(qaydafeh(1040, 698, s=1.16, seated=True, flip=-1, front=(56, -80), back=(-54, -70)))
    guest = s.add(messenger(620, 836, s=1.22))
    guest.front.hold(.1, 50, -230, .5)
    guest.back.hold(.1, 12, -130, .5)
    guest.talk((.5, 2.4))
    queen.head.to(1.6, .4, r=8).to(2.2, .4, r=0)
    s.add(son(330, 816, s=1.06))
    s.cam((0, 20, 50, 1.2), (s.D, 0, 50, 1.3))

    # a message on the way home
    s = f.shot(5, 1)
    s.add(sky("dawn"), sun(330, 200, 1.2), drift(160, 1, 500, 12), far_hills(None, 520, .35, 38), meadow(620))
    queen = s.add(qaydafeh(1220, 440, s=.62, flip=-1, depth=.9))
    queen.front.hold(.6, 50, -230, .5).shake(1.2, s.D, 13, .6)
    s.add(Node(more.castle(960, 700, 520, 330, "#7fb0d0", "#a8396b", win=((1030, 590, 80, 120, ""), (1330, 590, 80, 120, ""))), depth=.9, size=.9))
    for i in range(3):
        k = s.add(knight(560 - i * 130, 760 + (i % 2) * 14, i, s=.54, flip=-1))
        k.step(1, s.D - 1, x=60 - i * 130)
    lord = s.add(rides(1000, 850, flip=-1))
    lord.step(0, 2.6, x=760)
    lord.head.to(2.6, .5, r=-9)
    lord.front.hold(2.6, 60, -230, .6).shake(3.3, 4.8, 12, .5).hold(5, 108, -104, .5)
    lord.head.to(4.9, .5, r=5)
    lord.step(5, s.D - 5, x=440)
    s.add(petals(800, 200, 1500, 30))
    s.cam((0, 120, 0, 1.1), (2.6, 60, 20, 1.12), (s.D, -120, 40, 1.24))
    return f
