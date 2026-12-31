"""King Dara and Alexander."""
from cast import *
from sets import *
from stage import Film
from alexander_qaydafeh import messenger
from alexander_wonders import alexander, coffin, rides
from manuchehr import aim, later
from shirin import carry, cup, tears
from twelve import champion

IRAN, ROME = "#7a559c", "#2b4fa0"  # the colours of the two banners
MEN = {"mahyar": ("#1f6f78", "#d9762b", "#d8d2c8"), "janushyar": ("#8a5a3c", "#7a559c", "#8d8478")}


def dara(x, y, hat="crown", **k):
    return Person(x, y, "#e0b040", "#7a559c", hat, "#6f675f", **{"s": 1.16, "motif": "#8a2433", "hair": "#5f5750", "front": (34, -106), **k})


def dara_rides(x, y, **k):
    return Horse(x, y, **{"s": .82, "col": "#8a5a3c", "cloth": "#8a2433", "mane": "#3b2016", "robe": "#7a559c", "trousers": "#e0b040", "hat": "crown", "beard": "#6f675f", "motif": "#e6bf73", **k})


def minister(who, x, y, **k):
    robe, hat, beard = MEN[who]
    return Person(x, y, robe, None, "turban", beard, **{"s": 1.1, "hatc": hat, "front": (32, -106), **k})


def minister_rides(who, x, y, **k):
    robe, _, beard = MEN[who]
    col, mane = ("#8793a3", "#4a4560") if who == "mahyar" else ("#2b2630", "#0f0c14")
    return Horse(x, y, **{"s": .78, "col": col, "cloth": "#d9762b" if who == "mahyar" else "#5b6b3a", "mane": mane, "robe": robe, "trousers": "#c98f28", "hat": "turban", "beard": beard, **k})


def bound(p):
    """Ropes around the arms and the hands."""
    line = lambda y: P(cr([(-35, y), (0, y + 8), (36, y)]), "none", INK, 6) + P(cr([(-35, y), (0, y + 8), (36, y)]), "none", "#e6bf73", 3.6)
    p.hold.add(Node(line(-150) + line(-138) + line(-126) + rect(8, -106, 14, 16, "#e6bf73", INK, 1.2), size=1.4))
    return p


def fallen(x, y, crowned=False, **k):
    """Dara on the ground, his head to the right, looking up. .man is he himself."""
    man = dara(0, 0, "crown" if crowned else "none", s=1.14, flip=-1, front=(34, -84), back=(-34, -96))
    a = lying(man, x, y, 87, **k)
    a.man = man
    return a


def over(p):
    """Takes the front arm of a figure, so that it can lie over what is in front of him."""
    p.hold.kids.remove(p.front)
    return Node(None, p.at["x"], p.at["y"], s=p.at["s"], sx=p.at["sx"], o=p.at["o"], kids=[p.front])


def face_of_alexander(x=0, s=1.1):
    """His head for a thought picture, high enough above the cloud."""
    head = portrait("crown", None, s=s, x=x)
    head.at["y"] = -50
    return head


def blanket(x, y, w=700):
    """The red cloth of the painting."""
    return Node(cloth(cr([(-w / 2, 6), (-w * .3, -40), (0, -48), (w * .3, -42), (w / 2, 0), (w * .3, 44), (-w * .1, 46), (-w * .42, 34)], True), "#7c1f2c", GOLD, 26), x, y, size=1.1)


def canvas(night=False):
    """Within a tent; the door is open on the right."""
    door = cr([(1120, 640), (1160, 380), (1250, 230), (1350, 380), (1390, 640)], True)
    o = rect(L, T, WIDE, HIGH, "#d9b48c" if night else "#e9c9a0") + "".join(P(f"M{x} {T}L{x + (x - 800) * .22:.0f} 640", "none", ("#7a559c", "#c98f28")[i % 2], 26) for i, x in enumerate(range(-200, 1900, 130))) + rect(L, 560, WIDE, 40, "#7a559c", GOLD, 3)
    o += P(door, lg("#0d1a47", "#3a68b5") if night else lg("#5a3a78", "#f6dfa4"), GOLD, 8) + clip(door, rect(1100, 580, 300, 70, "#4f7d6c"))
    return [Node(o, depth=.8, size=.6), Node(rect(L, 600, WIDE, 500, "#d9b27a", INK, 2), depth=.95, size=.5)]


def wind(n=60, **k):
    """Leaves and dust that the wind drives over the stage."""
    return Node(None, dust=dict(n=n, box=[-500, 200, 1500, 860], vx=430, vy=20, sway=40, life=2.4, size=[3, 8], colors=["#c98f28aa", "#8aa04aaa", "#e8cfae99"], shape="petal"), **k)


def film():
    f = Film("dara", "#3a1420")
    hills = far_hills([ROCK[1], ROCK[3], ROCK[0]], 430, .35, 4)
    gold, green, pale = sky("gold"), meadow(640), far_hills([ROCK[4], ROCK[2]], 430, .35, 5)
    plain = meadow(630, "#d0c68f", "#a19a67")
    night = [sky("night"), twinkle(40), far_hills(more.NIGHT, 440, .35, 28), meadow(650, "#7fa58c", "#4f7d6c")]
    painted = [sky("dusk"), drift(170, 1, 300, 8), far_hills(None, 420, .35, 14), meadow(630, "#dcd3a6", "#b3b583"), trees(("cypress", 260, 740, 330))]
    court = hall(560, a="#7a559c", b="#c98f28")

    # the tribute
    s = f.shot(0, 0, .5)
    s.add(*court)
    s.add(rug(), seat(980, 742, "#8a2433", s=1.18))
    ruler = s.add(dara(980, 698, flip=-1, seated=True, front=(56, -80), back=(-54, -70)))
    ruler.talk((.2, s.D))
    ruler.front.hold(.3, 104, -140, .5).shake(1, s.D, 12, .6)
    man = s.add(noble(560, 830, 5, s=1.08))
    man.lean(.9, 16, .5).lean(2, 0, .5)
    man.turn(2.4, -1)
    man.walk(2.6, s.D - 2.4, x=330, pace=.36)
    s.add(minister("mahyar", 1220, 806, flip=-1), minister("janushyar", 1340, 830, flip=-1))
    s.add(thought(660, 262, Node(more.box(0, 70, 150, 74) + "".join(C(-56 + i * 16 + j * 8, -14 - j * 14, 13, GOLD, INK, 1.4) for j in range(3) for i in range(8 - j)), size=1.2), t=.7, s=.8))
    s.cam((0, 0, 50, 1.14), (s.D, 40, 50, 1.24))

    # Alexander comes with an army
    s = f.shot(0, .5, 1)
    s.add(sky("day"), sun(300, 180), drift(170, 1, 700, 12), far_hills(None, 420, .35, 25), green)
    for i in range(3):
        s.add(flag(60 + i * 200, 720, 260, (ROME, "#c4382f", "#f0c25a")[i], -1, seed=i).to(0, s.D, LINEAR, x=330 + i * 200))
    for i in range(6):
        h = s.add(knight(-60 + i % 3 * 210 - i // 3 * 90, 740 + i // 3 * 36, i, s=.52))
        h.front.hand.add(spear(200))
        h.step(0, s.D, x=h.at["x"] + 300, period=.9)
    lord = s.add(rides(420, 850))
    lord.step(0, s.D, x=960, period=.95)
    lord.front.hold(.4, 108, -190, .6)
    s.cam((0, -120, 40, 1.14), (s.D, 40, 40, 1.18))

    # the fine robe
    s = f.shot(0, 1, 1.45)
    s.add(*canvas(), rug(700, 660, 900, 190, "#1f3f4a", "#8a2433"))
    lord = s.add(alexander(760, 830))
    man = s.add(soldier(470, 826, 1, s=1.06, front=(80, -150)))
    robe = Node(cloth(cr([(-46, -6), (0, -14), (46, -6), (56, 60), (40, 70), (44, 170), (-44, 170), (-40, 70), (-56, 60)], True), "#2b4fa0", "#e6bf73", 16), 556, 640, wave=[7, .7, 1.7, 0, 1, 0], size=1.3)
    m = s.D * .55
    man.walk(.2, .8, x=590, pace=.36)
    s.add(robe.to(.2, .8, LINEAR, x=676).to(m - .3, .3, x=740).to(m, .2, o=0))
    lord.turn(.3, -1)
    lord.hide(m, .2)
    s.add(later(messenger(760, 830, flip=-1), m, .2)).turn(m + .7, 1)
    s.cam((0, -120, 60, 1.34), (s.D, -90, 60, 1.44))

    # into Dara's camp
    s = f.shot(0, 1.45, 2)
    s.add(gold, drift(170, 1, 900, 12), hills, meadow(630, *SAND, step=110))
    s.add(Node(more.tent(1330, 750, 1.2, "#7a559c", "#e0b040") + more.tent(980, 720, .8, "#c98f28", "#8a2433"), size=1), flag(1130, 740, 300, IRAN, -1))
    for i in range(2):
        s.add(knight(-520 - i * 170, 790 + i * 20, i + 1, s=.6)).gallop(0, s.D, x=330 - i * 170)
    s.add(Horse(-280, 850, .82, 1, "#e9e2d6", "#2b4fa0", "#b9ada0", robe="#2b4fa0", trousers="#dfe7ee", hat="turban", motif="#e6bf73")).gallop(0, s.D, x=740)
    for i in range(2):
        g = s.add(soldier(1090 + i * 140, 806 + i * 20, 3, s=1.04, flip=-1))
        pike = spear(220)
        g.front.hand.add(pike)
        aim(g.front, pike, 0, 0, .01)
        g.lean(1.2 + i * .2, 10, .4).lean(2.2, 0, .4)
    s.cam((0, -120, 50, 1.16), (s.D, 60, 50, 1.2))

    # the golden cups
    s = f.shot(0, 2, 4)
    s.add(*canvas(True), rug(760, 650, 1000, 200, "#7c1f2c", "#1a3277"), seat(1010, 736, "#8a2433", s=1.12), candle(280, 700, 1.1))
    a = s.at(1)
    ruler = s.add(dara(1010, 694, flip=-1, seated=True, s=1.14, front=(56, -80), back=(-54, -70)))
    guest = s.add(messenger(600, 822, seated=True, front=(60, -80)))
    page = s.add(noble(400, 806, 4, s=1.02))
    ruler.talk((.3, 1.8))
    ruler.front.hold(.3, 96, -130, .4)
    step = (a - .3) / 2
    in_hand = cup(s=1.5)
    guest.front.hand.add(in_hand)
    jug = Node(scenes.ewer(0, 0), size=1.4)
    page.front.hand.add(jug)
    carry(page, jug, 0, 50, -110, .01)
    for i in range(2):
        t = .2 + i * step
        in_hand.to(t, .1, o=1)
        carry(page, jug, t, 92, -120, .3, 50)
        carry(page, jug, t + .45, 50, -110, .3)
        carry(guest, in_hand, t + .4, 38, -146, .35, -20)
        guest.head.to(t + .5, .25, r=-9).to(t + 1.05, .25, r=0)
        carry(guest, in_hand, t + 1.1, 84, -40, .3)
        in_hand.to(t + 1.4, .05, o=0)
        s.add(later(cup(712 + i * 46, 808, 1.5), t + 1.4, .05))
    guest.front.hold(a - .1, 56, -80, .4)
    spy = s.add(minister("janushyar", 1500, 800, flip=-1))
    spy.walk(a - .9, 1.1, x=1150, pace=.36)
    spy.lean(a + .2, 13, .4)
    spy.front.hold(a + .2, 34, -140, .4)
    spy.talk((a + .4, s.D - .8))
    ruler.head.to(a + .4, .4, r=-7).to(s.D - 1.6, .4, r=7)
    ruler.front.hold(s.D - 1.6, 100, -150, .4)
    guest.head.to(s.D - 1.3, .3, r=-6)
    s.add(thought(690, 330, face_of_alexander(), t=a + .8, s=.85))
    s.cam((0, -120, 60, 1.24), (a, -30, 50, 1.22), (s.D, 60, 50, 1.34))

    # gone like the wind
    s = f.shot(0, 4)
    s.add(*night, moonlight(1200, 170))
    s.add(Node(more.tent(200, 750, 1.2, "#7a559c", "#e0b040") + more.tent(560, 720, .8, "#c98f28", "#8a2433"), size=1))
    m = 1.7
    horse = s.add(Horse(760, 846, .82, 1, "#e9e2d6", "#2b4fa0", "#b9ada0", robe="#2b4fa0", trousers="#dfe7ee", hat="turban", motif="#e6bf73"))
    horse.rider.at.update(o=0, y=-120)
    horse.rider.to(m - .3, .05, o=1).to(m - .3, .35, IN, y=-60)
    man = s.add(messenger(330, 836))
    man.walk(0, m - .5, x=690, pace=.26)
    man.to(m - .5, .25, y=770).hide(m - .35, .1)
    horse.rear(m + .1, -22, .3, .15)
    prize = cup(s=1.7)
    horse.front.hand.add(prize)
    horse.front.hold(0, 100, -150, .01)
    aim(horse.front, prize, 0, 0, .01)
    horse.front.hold(m + .7, 70, -226, .4)
    aim(horse.front, prize, m + .7, 0, .4)
    horse.gallop(m + .6, 2.2, x=2050)
    for i in range(3):
        k = s.add(knight(-300 - i * 170, 800 + i * 22, 3, s=.6, front=(70, -230)))
        k.front.hand.add(Node(P("M0 26V-34", "none", INK, 9) + P("M0 26V-34", "none", "#8a5a3c", 6), r=0, size=1.4, kids=[Node(flame([(0, 0), (4, -16), (-3, -32), (3, -50)], 11), 0, -30, wave=[5, .6, .8, i * .3, 1, 1], size=1.6), Node(None, 0, -50, glow=[130, "#f9a03c66"])]))
        aim(k.front, k.front.hand.kids[0], 0, 6, .01)
        k.gallop(m + .8 + i * .15, max(2, s.D - m - 1), x=1240 - i * 230)
    s.cam((0, -120, 50, 1.2), (m, -20, 50, 1.22), (s.D, 150, 40, 1.12))

    # three battles
    s = f.shot(1, 0, 2)
    s.add(sky("storm"), Node(gold.art, depth=.15, size=.6).to(1.4, .5, o=0), drift(170, 1.1, 300, 14), hills, plain, dustcloud(800, 780, 1400, n=36))
    a = s.at(1)
    s.add(later(Node(sky("red").art, depth=.15, size=.3), 2.9, .5))
    s.nodes.insert(2, s.nodes.pop())
    s.add(flag(300, 720, 270, ROME))
    down = s.add(flag(1240, 730, 280, IRAN, -1))
    down.to(a - 1, .9, IN, r=70)
    shove = a / 3
    for side in (1, -1):
        for i in range(8):
            h = s.add(champion(side, i, 800 - side * (640 - i % 4 * 124), 730 + i // 4 * 60, s=.5, cloth=ROME if side > 0 else IRAN))
            h.front.hand.add(spear(200) if i % 3 else blade(160))
            for k in range(3):
                h.gallop(.1 + k * shove, .5, x=h.at["x"] + 60 + k * 55 if side > 0 else h.at["x"] - 40 + k * 65, period=.5)
                if k == i % 3:
                    h.rear(.62 + k * shove, -16, .25, .1)
            if side < 0:
                h.to(a - .3 + i * .05, .25, sx=1)
                h.gallop(a + i * .05, 2.4, x=2100)
    run = s.add(dara_rides(1130, 850, flip=-1))
    run.front.hold(0, 96, -190, .01)
    run.rear(1, -14, .3, .2)
    run.head.to(a - .8, .4, r=10)
    run.to(a - .1, .3, sx=1)
    run.gallop(a + .2, 2.2, x=2200)
    s.cam((0, 0, 40, 1.14), (a, 90, 50, 1.2), (s.D, 190, 40, 1.16))

    # the letter
    s = f.shot(1, 2, 5)
    s.add(*hall(560, a="#c98f28", b="#8a5a3c", night=True, arch=None))
    s.add(rug(800, 640, 900, 200, "#5a2a52", "#14504f"), candle(330, 690, 1.1), seat(960, 736, "#8a2433", s=1.14))
    a, b = s.at(1), s.at(2)
    post = s.add(soldier(-60, 830, 1, s=1.08))
    post.walk(0, .9, x=640, pace=.26)
    post.lean(.9, 14, .3).lean(1.8, 0, .4)
    ruler = s.add(dara(960, 694, flip=-1, seated=True, s=1.16, front=(56, -80), back=(-54, -70)))
    s.add(minister("mahyar", 1210, 806, flip=-1), minister("janushyar", 1330, 830, flip=-1))
    page = Node(more.scroll(0, 0), s=.62, size=1.3)
    ruler.front.hand.add(later(page, 1.2, .1))
    ruler.front.hold(.9, 92, -110, .3)
    aim(ruler.front, page, .9, 0, .3)
    ruler.front.hold(1.4, 62, -120, .4)
    aim(ruler.front, page, 1.4, -8, .4)
    ruler.head.to(1.5, .4, r=9)
    wish = Node(None, kids=[face_of_alexander(-70, 1), Node(crown(0, 0, 2.1), 80, 24, size=1.6)])
    s.add(thought(560, 320, wish, t=1.5, s=.95).to(b, .8, o=0))
    ruler.head.to(b, .3, r=-7).to(b + .5, .25, r=6).to(b + .9, .25, r=-5).to(b + 1.3, .3, r=0)
    ruler.talk((b, s.D - .3))
    page.to(b + .4, .05, o=0)
    ruler.front.hold(b, 100, -150, .4)
    s.add(later(Node(more.scroll(0, 0), 850, 560, s=.7, size=1.3), b + .4, .05).to(b + .45, .7, IN, x=770, y=790, r=-100))
    post.lean(b + .6, -7, .3)
    s.cam((0, -60, 50, 1.18), (a, 0, 50, 1.26), (s.D, 60, 50, 1.4))

    # tired soldiers
    s = f.shot(1, 5)
    s.add(sky("dusk"), drift(170, 1, 900, 8), hills, plain)
    s.add(flag(1360, 740, 280, IRAN, -1).to(1, 2, r=10))
    for i in range(4):
        s.add(knight(-200 + i * 116, 716 + i % 2 * 12, i, s=.44, depth=.85)).step(0, s.D, x=110 + i * 116)
    ruler = s.add(dara_rides(1180, 806, flip=-1, s=.78))
    sword = blade(0, 1)
    ruler.front.hand.add(sword)
    ruler.front.hold(0, 60, -236, .01)
    aim(ruler.front, sword, 0, 20, .01)
    ruler.step(0, 1.6, x=1010)
    ruler.head.talk((.4, 2.4))
    ruler.to(3, .3, sx=1)
    ruler.front.hold(3.2, 60, -110, .6)
    aim(ruler.front, sword, 3.2, 110, .6)
    ruler.head.to(3.4, .5, r=13)
    ruler.gallop(4.2, 2.4, x=2100)
    for i in range(5):
        p = s.add(soldier(560 + i * 128 + (i > 2) * 200, 816 + i % 2 * 20, i, s=1.02, flip=-1, front=(30, -108)))
        pike = spear(210)
        p.front.hand.add(pike)
        aim(p.front, pike, 0, 0, .01)
        t = 1 + i * .35
        p.head.to(t - .6, .6, r=14)
        p.lean(t, 9, .6)
        pike.to(t + .5, .05, o=0)
        s.add(later(Node(more.spear(0, 0, 210, 0), p.at["x"] - 40, 830 + i % 2 * 6, r=0, size=1.3), t + .5, .05).to(t + .55, .7, IN, r=-86, y=800))
        p.front.hold(t + .8, 24, -96, .5)
    s.cam((0, 60, 40, 1.12), (s.D, 90, 50, 1.2))

    def road(s, way=-280):
        """The riders stay in the picture, and the land passes by."""
        s.add(*night[:2], moonlight(1220, 170))
        for y, d, k in ((430, .35, .25), (560, .6, .6)):
            s.add(Node(far_hills(more.NIGHT, y, d, int(y)).art, depth=d, size=.75).to(0, s.D, LINEAR, x=way * k))
        s.add(night[3])

    # into the night
    s = f.shot(2, 0, 2)
    road(s)
    a = s.at(1)
    for i in range(8):
        k = s.add(knight(-60 + i % 4 * 190 - i // 4 * 80 - 700, 706 + i // 4 * 30, i, s=.44))
        k.gallop(0, 2.4, x=k.at["x"] + 860, ease=OUT)
        k.gallop(2.4, s.D - 2.4, x=k.at["x"] + 1000)
    mah, ruler, jan = minister_rides("mahyar", 160, 770, s=.72), dara_rides(-40, 806, s=.8), minister_rides("janushyar", -420, 846, s=.8)
    for h, x in ((mah, 1130), (ruler, 830), (jan, 480)):
        s.add(h)
        h.gallop(0, 2.6, x=x - 100, ease=OUT)
        h.gallop(2.6, s.D - 2.6, x=x)
    ruler.head.to(a, .5, r=9)
    s.add(dustcloud(760, 840, 1200, n=30))
    s.cam((0, -60, 50, 1.12), (a, 0, 50, 1.16), (s.D, 20, 50, 1.3))

    # two men whisper
    s = f.shot(2, 2, 4)
    road(s, -160)
    a = s.at(1)
    far = s.add(dara_rides(1240, 746, s=.5))
    far.step(0, s.D, x=1330)
    far.head.at["r"] = 10
    mah, jan = s.add(minister_rides("mahyar", 860, 820, s=.86)), s.add(minister_rides("janushyar", 470, 850, s=.88))
    for h in (mah, jan):
        h.step(0, s.D, x=h.at["x"] + 50)
    mah.head.to(.3, .3, sx=-1)
    mah.rider.to(.3, .5, r=-7)
    jan.rider.to(.3, .5, r=9)
    mah.head.talk((.5, a - .2))
    jan.head.talk((a, s.D - .3))
    mah.back.hold(.5, -40, -130, .5)
    jan.front.hold(a, 100, -170, .4)
    s.add(thought(820, 310, Node(more.castle(-90, 90, 180, 130, more.TE, more.OR), size=1), Node(crown(0, 0, 1.4), 0, -70, size=1.6), t=a + .5, s=.9))
    s.cam((0, -60, 50, 1.26), (s.D, -40, 30, 1.32))

    # the dagger
    s = f.shot(2, 4)
    road(s, -240)
    a = s.at(1)
    t = a + 1.5
    s.add(wind())
    for i in range(4):
        k = s.add(knight(120 + i * 130, 706, i, s=.42))
        k.gallop(0, t, x=k.at["x"] + 60)
        k.gallop(t + 1 + i * .15, 2.4, x=1900)
    mah = s.add(minister_rides("mahyar", 1090, 766, s=.74))
    ruler = s.add(dara_rides(810, 800, s=.8))
    jan = s.add(minister_rides("janushyar", 420, 846, s=.82))
    for h, x in ((mah, 1120), (ruler, 830), (jan, 590)):
        h.gallop(0, t, x=x)
    mah.head.to(a, .3, sx=-1)
    dagger = Node(P("M-5 0L-3 -52L4 -68L7 0Z", "#dfe7ee", INK, 1.4) + rect(-11, -2, 24, 7, GOLD, INK, 1.1), size=1.6, kids=[Node(None, 0, -40, glow=[70, "#dfe9ff88"])])
    jan.front.hand.add(later(dagger, a + .2, .2))
    jan.front.hold(a + .2, 60, -240, .5)
    aim(jan.front, dagger, a + .2, 30, .5)
    s.add(flash(t, .9, "#1a0a14", .8))
    dagger.to(t, .05, o=0)
    jan.front.hold(t + .1, 90, -110, .3)
    ruler.rear(t, -14, .3, .2)
    ruler.rider.to(t + .1, .8, IN, r=58, y=70, x=90).to(t + .92, .02, o=0)
    s.add(Node(crown(0, 0, 1.2), 850, 440, o=0, size=1.6).to(t + .3, .05, o=1).to(t + .3, .8, IN, x=1130, y=796, r=150))
    s.add(later(fallen(720, 768), t + .88, .06))
    for h, d in ((mah, .5), (ruler, 1.1), (jan, 1.2)):
        h.gallop(t + d, 1.9, x=2150)
    s.wash("#0d0b1a", (0, 0), (a, .1), (t, .3), (t + 1.6, .3), (s.D, .55))
    s.cam((0, 0, 40, 1.16), (t, 0, 50, 1.26), (s.D, 80, 60, 1.34))

    # the news
    s = f.shot(3, 0, 3)
    s.add(sky("dawn"), sun(330, 230), drift(170, 1, 700, 10), pale, green)
    s.add(Node(more.tent(1350, 760, 1.25, "#2b4fa0", "#c4382f"), size=1), flag(1120, 740, 290, ROME, -1))
    a, b = s.at(1), s.at(2)
    lord = s.add(alexander(980, 832, flip=-1, s=1.18))
    pair = [s.add(minister(w, -60 - i * 130, 832 - i * 14)) for i, w in enumerate(("janushyar", "mahyar"))]
    for i, p in enumerate(pair):
        p.walk(0, a - 1.4, x=690 - i * 130, pace=.4)
        p.lean(a - 1.3, 20, .4).lean(a + .4, 0, .4)
        p.front.hold(a - 1.3, 70, -110, .4).hold(a + 1, 26, -100, .4)
    pair[0].talk((a - 1.1, a))
    lord.head.to(a, .3, r=-6)
    lord.lean(a + .1, 9, .3)
    lord.front.hold(a, 60, -230, .3).hold(b, 104, -160, .3)
    lord.back.hold(a, -50, -90, .3)
    lord.talk((a + .5, s.D - .8))
    for i, p in enumerate(pair):
        p.walk(a + .4, .4, x=p.now("x") - 30, pace=.2)
    for i, x in enumerate((410, 800)):
        g = s.add(soldier(-200 - i * 80 if not i else 1290, 836, i + 1, s=1.08, flip=1 if not i else -1))
        g.walk(b - .4, 1.1, x=x, pace=.3)
        g.front.hold(b + .8, 78, -136, .3)
    ropes = [bound(p).hold.kids[-1] for p in pair]
    for r_ in ropes:
        later(r_, b + 1.2, .2)
    for p in pair:
        p.head.to(b + 1, .4, r=13)
    s.cam((0, -100, 50, 1.16), (a, 20, 50, 1.26), (s.D, -40, 50, 1.3))

    def meeting(s, crowd_=True):
        """As in the painting: Dara lies on a red cloth with his head on Alexander's lap."""
        s.add(*painted)
        if crowd_:
            guard = soldier(150, 760, 0, s=.8)
            s.add(guard, bound(minister("janushyar", 250, 756, s=.8)), bound(minister("mahyar", 340, 744, s=.8)))
            s.add(Horse(1240, 760, .52, 1, "#e9e2d6", "#2b4fa0", "#b9ada0"), soldier(1400, 760, 2, s=.8, flip=-1))

    # one branch from one root
    s = f.shot(3, 3)
    meeting(s, crowd_=False)
    s.add(soldier(150, 760, 0, s=.8), bound(minister("janushyar", 250, 756, s=.8)), bound(minister("mahyar", 340, 744, s=.8)))
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(blanket(760, 774, 760).to(0, .01, o=0).to(a - 1.4, .6, o=1))
    s.add(Node(crown(0, 0, 1.3), 455, 800, r=-14, size=1.6))
    horse = s.add(rides(1900, 790, flip=-1, s=.72))
    horse.gallop(0, 1.1, x=1240, ease=OUT)
    horse.rider.to(1.2, .35, y=-20, x=-60).to(1.45, .15, o=0)
    walker = s.add(later(alexander(1130, 812, flip=-1), 1.4, .15))
    walker.walk(1.5, .8, x=960, pace=.24)
    walker.hide(2.3, .2)
    lord = later(alexander(930, 790, s=1.24, flip=-1, seated=True, front=(60, -40), back=(-54, -60)), 2.3, .2)
    s.add(lord)
    man = s.add(fallen(560, 764))
    man.man.head.shut(0, a + .4)
    arm_ = s.add(later(over(lord), 2.35, .2))
    lord.front.hold(2.6, 74, -52, .4)
    lord.front.shake(2.9, a + .4, 11, 1)
    lord.head.to(2.6, .5, r=11)
    tears(lord, 2.8, s.D)
    lord.talk((a, a + 1), (b, s.D - .4))
    lord.back.hold(b, -78, -140, .6).hold(c + 1.2, -54, -70, .7)
    s.add(thought(620, 350, Node(more.throne(130, 130, "#8a2433"), 0, 70, s=.9, size=1.2), t=b + .5, s=.8).to(c - .3, .6, o=0))
    twin = P(rib([(0, 96), (4, 50), (0, 10)], [15, 13, 11]), "#8a5a3c", INK, 1.6) + "".join(P(rib([(0, 20), (d * 34, -14), (d * 50, -62)], [10, 7, 3]), "#8a5a3c", INK, 1.5) + "".join(P(f"M{d * X} {Y}q{q * 16} -18 {q * 32} -4q{-q * 12} 16 {-q * 32} 4Z", "#7fb04a", INK, 1.2) for X, Y, q in ((38, -20, 1), (44, -40, -1), (50, -60, 1), (48, -62, -1))) + flower(d * 50, -70, 15, ("#c4382f", "#7a559c")[d > 0], "#f9d35c", 6) for d in (-1, 1))
    s.add(thought(620, 350, Node(twin, size=1.4), t=c, s=.95))
    s.cam((0, 60, 50, 1.14), (a, 0, 60, 1.26), (s.D, -10, 60, 1.32))

    # his last wishes
    s = f.shot(4, 0, 4)
    meeting(s)
    a, b, c = s.at(1), s.at(2), s.at(3)
    s.add(blanket(760, 774, 760), Node(crown(0, 0, 1.3), 455, 800, r=-14, size=1.6))
    lord = s.add(alexander(930, 790, s=1.24, flip=-1, seated=True, front=(74, -52), back=(-54, -60)))
    lord.head.at["r"] = 11
    man = s.add(fallen(560, 764))
    s.add(over(lord))
    man.man.talk((.1, s.D - .2))
    man.man.front.hold(a, 72, -150, .6).hold(b, 44, -90, .7)
    tears(lord, 0, s.D)
    lord.front.shake(.3, a, 9, 1.1)
    lord.nod(b + 1, 7, .4, back=False)
    small = Node(None, 0, 40, s=.52, kids=[lady(-60, 60, 2, s=1), Person(50, 60, "#2f7a56", "#e6bf73", "diadem", None, s=.72)])
    s.add(thought(560, 350, small, t=b, s=.95).to(c - .4, .5, o=0))
    bride = Person(0, 100, "#e39f8f", "#7a559c", "diadem", female=True, s=.84, motif="#fbf0dc", step=14, front=(28, -108), back=(-24, -104))
    s.add(thought(560, 350, bride, t=c, s=.86))
    s.cam((0, 20, 60, 1.34), (b, 0, 55, 1.28), (s.D, -20, 60, 1.32))

    # the promise
    s = f.shot(4, 4)
    meeting(s, crowd_=False)
    s.add(later(Node(rect(L, T, WIDE, HIGH, lg("#0d1a47", "#3a5fa0")), depth=.15, size=.3), .2, 3))
    s.nodes.insert(1, s.nodes.pop())
    s.add(later(twinkle(40), 1.5, 2))
    s.nodes.insert(2, s.nodes.pop())
    a, b = s.at(1), s.at(2)
    s.add(blanket(760, 774, 760), Node(crown(0, 0, 1.3), 455, 800, r=-14, size=1.6))
    lord = s.add(alexander(930, 790, s=1.24, flip=-1, seated=True, front=(74, -52), back=(-54, -60)))
    lord.head.at["r"] = 11
    man = s.add(fallen(560, 764))
    s.add(over(lord))
    lord.talk((.1, a - .2))
    lord.back.hold(.1, 10, -92, .4)
    lord.head.to(a - .3, .3, r=16)
    # his hand brings Alexander's palm to his lips
    man.man.front.hold(a, 40, -178, .7)
    lord.front.hold(a + .2, 80, -62, .6)
    man.man.head.shut(a + .8, b - .1)
    man.man.talk((b, b + 1.8))
    m = b + 2.1
    man.man.head.shut(m)
    man.man.front.hold(m, 40, -90, .9)
    lord.front.hold(m + .2, 66, -60, .8)
    lord.head.to(m + .3, .8, r=21)
    tears(lord, 0, s.D)
    s.add(later(Node(None, 840, 730, glow=[230, "#fff0b088"]), b, 1.2).to(m + .3, 2, y=250, o=0))
    s.wash("#120c22", (0, 0), (1, .1), (m, .2), (s.D, .45))
    s.cam((0, 40, 70, 1.36), (b, 20, 86, 1.5), (s.D, 20, 40, 1.2))

    # the way to the tomb
    s = f.shot(5, 0, 1)
    s.add(sky("dawn"), drift(170, 1, 300, 8), pale, meadow(640, "#d5d6a0", "#a3a56c"))
    s.add(trees(("cypress", 210, 740, 340), ("cypress", 820, 740, 320)))
    tomb = tiles(1130, 440, 330, 310, "#7a559c", "#c98f28", "#f3e2c2", 26) + rect(1122, 430, 346, 24, "#1a3277", GOLD, 2) + P("M1140 430Q1150 290 1295 250Q1440 290 1450 430Z", "#1f6f78", INK, 2) + P("M1295 250V214", "none", GOLD, 5) + C(1295, 210, 8, GOLD, INK, 1.2) + P(archp(1235, 750, 120, 210), "#2a2233", GOLD, 6)
    s.add(Node(tomb, depth=.92, size=1))
    go = s.D + .3
    for i in range(3):
        p = s.add((lady, noble, noble)[i](-40 - i * 100, 800, i + 1, s=.98, front=(18, -140)))
        p.head.at["r"] = 12
        p.walk(0, go, x=p.at["x"] + 420, pace=.7)
    bier = Node(None, 260, 836)
    for x in (-130, 130):
        p = soldier(x, -26, 1, s=.96, front=(34, -190))
        p.walk(0, go, pace=.7)
        bier.add(p)
    bier.add(Node(rect(-200, -196, 400, 13, "#7a4a2a", INK, 1.8), size=1.1), Node(coffin().art, 0, -196, size=1.4), Node(crown(0, 0, 1.2), 0, -300, size=1.6))
    for x in (-150, 150):
        p = soldier(x, 0, 2, s=1, front=(34, -190))
        p.walk(0, go, pace=.7)
        bier.add(p)
    s.add(bier.to(0, go, LINEAR, x=690))
    lord = s.add(alexander(590, 836, front=(20, -138), back=(6, -132)))
    lord.head.at["r"] = 13
    lord.walk(0, go, x=1030, pace=.7)
    tears(lord, 0, s.D)
    s.cam((0, -120, 40, 1.12), (s.D, 60, 40, 1.18))

    # the two murderers
    s = f.shot(5, 1, 2)
    s.add(Node(tiles(L, T, WIDE, 700, "#4d5f80", "#5a2a52", "#8f8a96", 40) + P(archp(1010, 640, 250, 400), "#0d0b1a", GOLD, 8), depth=.9, size=.6), Node(rect(L, 640, WIDE, 500, "#8f7f6a", INK, 2), depth=.95, size=.5))
    for i, w in enumerate(("mahyar", "janushyar")):
        p = s.add(bound(minister(w, 700 - i * 170, 826)))
        p.head.at["r"] = 15
        p.walk(0, s.D + .2, x=p.at["x"] + 330, pace=.6)
    for i, x in enumerate((350, 860)):
        g = s.add(soldier(x, 832, i + 1, s=1.08))
        pike = spear(220)
        g.front.hand.add(pike)
        aim(g.front, pike, 0, 0, .01)
        g.walk(0, s.D + .2, x=x + 330, pace=.6)
    s.wash("#0d0b1a", (0, .1), (s.D, .4))
    s.cam((0, 0, 50, 1.2), (s.D, 60, 50, 1.3))

    # they bless him
    s = f.shot(5, 2)
    s.add(gold, sun(330, 190), drift(170, 1, 600, 10), pale, green)
    s.add(Node(tomb, depth=.92, size=1), trees(("cypress", 1060, 740, 330)))
    lord = s.add(alexander(980, 826, s=1.18, front=(18, -138), back=(4, -132)))
    lord.head.at["r"] = 13
    m = s.D * .32
    lord.turn(m, -1)
    lord.head.to(m, .5, r=0)
    lord.front.hold(m + .2, 34, -106, .6)
    lord.back.hold(m + .2, -30, -104, .6)
    folk = [(noble, 0), (lady, 1), (noble, 3), (lady, 3), (noble, 2), (noble, 4)]
    for i, (who, n) in enumerate(folk):
        p = s.add(who(760 - i * 118, 806 + i % 2 * 24, n, s=1.02))
        p.lean(m + .5 + i * .12, 17, .6).lean(m + 2 + i * .12, 0, .6)
        p.front.hold(m + 2.1 + i * .15, 82, -146, .6)
        p.back.hold(m + 2.1 + i * .15, 62, -138, .6)
    for i in (0, 2, 4):
        s.nodes[-6 + i].talk((m + 2.2, s.D - 1))
    lord.front.hold(m + 3, 22, -130, .6)
    lord.lean(m + 3.1, 9, .6)
    s.add(later(petals(700, 330, 1500, 30), m + 1.5, 1.2))
    s.cam((0, 60, 50, 1.26), (s.D, 0, 40, 1.12))
    return f
