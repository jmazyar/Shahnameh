"""puppets.py — people, horses and birds with joints, made from the figures of the paintings."""
import math, zlib
import lib
from lib import *  # noqa: F403
import scenes, more
from stage import Node, LINEAR, SOFT, IN, OUT, JUMP, BACK

UPPER, LOWER = 46, 54  # length of the arm: shoulder to elbow, elbow to the palm


def reach(dx, dy, bend=1, upper=UPPER, lower=LOWER):
    """The turns of shoulder and elbow that bring the hand to dx, dy from the shoulder."""
    d = max(12, min(upper + lower - 1, math.hypot(dx, dy)))
    way = math.atan2(-dx, dy)
    a = math.acos((upper**2 + d**2 - lower**2) / (2 * upper * d))
    e = math.acos((upper**2 + lower**2 - d**2) / (2 * upper * lower))
    return math.degrees(way + bend * a), math.degrees(-bend * (math.pi - e))


def looks(top, hat, beard=None, female=False, skin="#f6d9bd", hatc="#c4382f", fs=1.12, hair="#241914", robe=""):
    """Head and hat; whoever wears none has short hair."""
    art = lib.bust(top, hat, beard, female, skin, hatc, fs, hair, zlib.crc32(((robe or "") + (hatc or "")).encode()) % 30)
    if hat == "none" and not female:
        art += P(cr([(-19, top - 34), (-23, top - 52), (-12, top - 70), (6, top - 75), (22, top - 64), (24, top - 46), (18, top - 52), (8, top - 58), (-6, top - 56), (-14, top - 48)], True), hair, INK, 1.1)
    return art


class Arm(Node):
    """Hangs from the shoulder. hold(x, y): the hand goes to a place measured like the figure itself."""

    def __init__(self, x, y, fill, w=16, skin="#f6d9bd", hand=(20, 70), bend=1, behind=False, size=1.1, cuff=GOLD):
        sleeve = P(rib([(0, -2), (1, 24), (0, UPPER + 3)], [w, w * .95, w * .8], 12), fill, INK, 1.6)
        fore = P(rib([(0, -3), (-1, 20), (0, 42)], [w * .8, w * .72, w * .52], 12), fill, INK, 1.6) + P(rib([(0, 33), (0, 43)], [w * .6, w * .58], 4), cuff, INK, 1.1)
        fore += P(rib([(0, 42), (0, 50), (1, 60)], [5, 6.4, 3], 8), skin, INK, 1.1)
        self.place, self.bend = (x, y), bend
        a, b = reach(hand[0] - x, hand[1] - y, bend)
        super().__init__(sleeve, x, y, r=a, behind=behind, size=size)
        self.lower = Node(fore, 0, UPPER, r=b, size=size)
        self.hand = Node(None, 0, LOWER - 4)
        self.lower.add(self.hand)
        self.add(self.lower)

    def hold(self, t, x, y, dur=.7, ease=SOFT, bend=None):
        self.bend = bend or self.bend
        dx, dy = x - self.place[0], y - self.place[1]
        if dy < -46 and 1 < math.hypot(dx, dy) < 93:  # raised hands stretch, or the arm would cross the face
            k = 93 / math.hypot(dx, dy)
            x, y = self.place[0] + dx * k, self.place[1] + dy * k
        a, b = reach(x - self.place[0], y - self.place[1], self.bend)
        now = self.now("r")
        a += 360 * round((now - a) / 360)  # the short way round
        self.to(t, dur, ease, r=a)
        self.lower.to(t, dur, ease, r=b)
        return self

    def shake(self, t0, t1, size=9, period=.7):
        self.lower.swing("r", size, period, 0, t0, t1)
        return self


class Head(Node):
    """Head on its neck: blinks by itself; talk(t0, t1) moves the mouth."""

    def __init__(self, art, x, y, scale, skin, seed=0, eyes=True, size=1.4, face_at=(2, -22)):
        super().__init__(art, x, y, size=size)
        self.scale, self.face_at, self.seed = scale, face_at, seed
        if eyes:
            lids = P("M-8 -2Q-2 -6 4 -2L4 2.4Q-2 4 -8 2.4Z", skin, "none", 0) + P("M6 -2Q11 -6 15.5 -2L15.5 2Q11 3.6 6 2.2Z", skin, "none", 0) + P("M-7 .6Q-2 3 3.6 .6M7 .6Q11 2.8 14.6 .4", "none", "#241914", 1.3)
            self.lids = Node(lids, *face_at, s=scale, gate=["blink", 3.1 + (seed * .37) % 1.9, .13, (seed * 1.3) % 3], size=size)
            self.add(self.lids)

    def talk(self, *times):
        for t0, t1 in times:
            mouth = P("M1.6 12Q5.4 9.4 9.2 11.8Q8.6 18.4 5.2 18.4Q2 18 1.6 12Z", "#7d1f14", INK, .8) + P("M3 12.4Q5.4 11.2 8 12.2", "none", "#fff", 1.2)
            self.add(Node(mouth, *self.face_at, s=self.scale, gate=["talk", round(t0, 2), round(t1, 2), self.seed + 1], size=self.size))
            self.swing("r", 2.2, 1.15, .1, t0, t1)
        return self

    def shut(self, t0, t1=None):
        """Closes the eyes from t0 (to t1)."""
        lids = Node(self.lids.art, *self.face_at, s=self.scale, o=0, size=self.size).to(t0, .15, o=1)
        if t1 is not None:
            lids.to(t1, .15, o=0)
        self.add(lids)
        return self


class Person(Node):
    """A person of the paintings with moving head, arms and feet. x, y: the floor under them; flip=-1 looks to the left.

    front, back: where the hands are, measured from the floor under the figure, x forward (as in lib.person).
    Parts: .hold the whole figure above the feet, .body, .head, .front and .back (arms), .front.hand to put things in.
    """

    count = 0

    def __init__(self, x, y, robe, coat=None, hat="turban", beard=None, female=False, s=1, flip=1, front=(40, -104), back=(-34, -100), seated=False, motif=lib.GOLD, skin="#f6d9bd", hatc="#c4382f", sash="#1f6f78", step=16, hair="#241914", kind=None, bend=(-1, -1), fs=1.12, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        Person.count += 1
        seed = self.seed = Person.count
        top = -142 if seated else -190
        self.top, self.seated = top, seated
        art = lib.body(robe, coat, seated, motif, skin, sash, step)
        hats, face_hair = hat, beard
        if kind == "rostam":  # the tiger coat and the leopard helmet
            art = lib.body("#2f7a56", None, seated, motif, more.SK2, sash, 15)
            t = cr([(-36, top + 20), (-20, top + 6), (20, top + 6), (36, top + 20), (32, top + 86), (44, top + 138), (-42, top + 138), (-32, top + 86)], True)
            art += lib.tiger(t) + P(cr([(-32, top + 84), (0, top + 90), (32, top + 84), (32, top + 97), (0, top + 103), (-32, top + 97)], True), "#1f6f78", GOLD, 1.4) + P(rib([(1, top + 6), (2, top - 12)], [9, 8], 4), more.SK2, INK, 1)
            robe, coat, skin, hats, face_hair = "#2f7a56", None, more.SK2, "leopard", beard or "#7a3a1c"
        big = max(1, 1.05 * s)
        sleeve = coat or robe
        cuff = GOLD if motif else lib.mix(sleeve, "#2a1a10", .25)  # motif=None: plain clothes
        self.hold = Node(None)
        self.body = Node(art, size=big).swing("sy", .007, 3.4 + seed * .13 % .8, seed * .29 % 1)
        self.shoes = []
        if not seated:
            for X in (18, -14):
                foot = Node(lib.shoe(0), X, 0, size=big)
                self.shoes.append(foot)
                self.add(foot)
        head = looks(top, hats, face_hair, female, skin, hatc, fs, hair, robe)
        if hair != "#241914" and female:  # the eyes stay dark
            head += clip(f"M-16 {top - 46}H22V{top - 17}H-16Z", face(2, top - 36, fs, skin=skin))
        elif hair != "#241914":
            eyes = "".join(P(d, "none", "#241914", 1.4) for d in ("M-6 0Q-2 -3.6 3 0", "M7.5 0Q11 -3.2 14 -.2")) + C(-1, -.4, 1.5, "#241914") + C(11, -.4, 1.4, "#241914")
            head += G(eyes, f"translate(2 {top - 36}) scale({fs})")
        self.head = Head(G(head, f"translate(-1 {-(top - 6)})"), 1, top - 6, fs, skin, seed, size=big * 1.1, face_at=(1, -30))
        self.back = Arm(-24, top + 26, sleeve, 16, skin, back, bend[1], size=big, cuff=cuff)
        self.front = Arm(24, top + 26, sleeve, 16, skin, front, bend[0], size=big, cuff=cuff)
        self.head.swing("y", -.9, 3.4 + seed * .13 % .8, seed * .29 % 1)
        self.hold.add(self.back, self.body, self.head, self.front)
        self.add(self.hold)

    def walk(self, t, dur, x=None, y=None, pace=.62, ease=LINEAR, s=None):
        """Steps to x (and y) in dur seconds. The feet and the robe move meanwhile."""
        goal = {k: v for k, v in dict(x=x, y=y, s=s).items() if v is not None}
        self.to(t, dur, ease, **goal)
        for k, foot in enumerate(self.shoes):
            foot.swing("x", 13, pace * 2, k * .5, t, t + dur).swing("y", -5, pace * 2, k * .5 + .25, t, t + dur)
        self.hold.swing("y", -3, pace, 0, t, t + dur).swing("r", 1.4, pace * 2, 0, t, t + dur)
        self.back.swing("r", 9, pace * 2, .5, t, t + dur)
        self.front.swing("r", 7, pace * 2, 0, t, t + dur)
        return self

    def lean(self, t, deg, dur=.7, ease=SOFT):
        self.hold.to(t, dur, ease, r=deg)
        return self

    def nod(self, t, deg=9, dur=.5, back=True):
        self.head.to(t, dur, r=deg)
        if back:
            self.head.to(t + dur + .3, dur, r=0)
        return self

    def turn(self, t, flip):
        """Turns round to look the other way (1 right, -1 left)."""
        self.to(t, .3, sx=flip)
        return self

    def talk(self, *times):
        self.head.talk(*times)
        return self


class Horse(Node):
    """A horse, with a rider when robe is given. In the horse's own units, facing right; the floor is y = 0."""

    FLOOR = 206

    def __init__(self, x, y, s=.8, flip=1, col="#2b2630", cloth="#c4382f", mane="#0f0c14", robe=None, trousers="#2b4fa0", hat="crown", beard=None, front=(108, -104), back=(30, -110), motif=lib.GOLD, skin="#f6d9bd", tiger=False, female=False, hatc="#c4382f", **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        Person.count += 1
        seed = Person.count
        big = max(.7, 1.15 * s)
        self.hold = Node(None, 0, -self.FLOOR)
        self.add(self.hold)
        self.legs = []
        far = lib.mix(col, "#000000", .22)

        def leg(x0, y0, colour, hind, behind):
            up = P(rib([(0, -8), (4 if hind else 0, 30), (0, 78)], [30 if hind else 27, 21, 12], 14), colour, INK, 1.5)
            low = P(rib([(0, -4), (-3 if hind else 0, 34), (0, 70)], [12, 8, 8.5], 12), colour, INK, 1.5) + P("M-10 66L10 66L15 82L-12 82Z", GOLD, INK, 1.2)
            a = Node(up, x0, y0, r=6 if hind else -3, behind=behind, size=big)
            b = Node(low, 0, 74, r=-8 if hind else 4, size=big)
            a.add(b)
            self.legs.append((a, b, hind))
            return a
        pieces, _ = scenes.horse(0, 0, 1, col, 1, cloth, mane, legs=False)
        self.tail = Node(feather([(0, 0), (-60, -26), (-104, 28), (-128, 88), (-160, 104)], [10, 24, 22, 13, 1], mane, mane, 8, "#6b5f78"), -162, -20, wave=[14, .8, 1.6, seed * .3 % 1, 0, 1], size=big)
        self.body = Node(pieces, size=big)
        self.hold.add(leg(150, 48, far, False, False), leg(-116, 46, far, True, False), self.tail, leg(118, 54, col, False, False), leg(-138, 50, col, True, False), self.body)
        self.rider = None
        if robe:
            r = scenes.rider(robe, trousers, motif=motif)
            if tiger:
                r += lib.tiger(cr([(-46, -190), (0, -202), (44, -186), (48, -130), (40, -78), (-32, -78), (-46, -130)], True)) + P("M-36 -92C-10 -82 20 -82 42 -90L41 -78C20 -70 -10 -70 -34 -80Z", "#1f6f78", GOLD, 1.6)
            r += P(rib([(2, -196), (3, -216)], [10, 9], 4), skin, INK, 1.1)
            if female or hat in ("cap", "none", "diadem"):
                h = looks(-200, hat, beard, female, skin, hatc, 1.22, robe=robe)
            else:
                h = face(4, -236, 1.22, skin=skin, beard=beard)
                h += {"crown": lambda: P(cr([(-18, -246), (-14, -262), (5, -269), (26, -260), (26, -246), (6, -253)], True), "#241914", INK, 1) + crown(6, -254, 1.2), "helmet": lambda: helmet(5, -250, 1.2), "leopard": lambda: leopard(5, -252, 1.15), "turban": lambda: turban(5, -250, 1.2)}[hat]()
            self.rider = Node(None, 0, -60)
            self.back = Arm(-30, -112, robe, 17, skin, (back[0], back[1] + 60), -1, size=big)
            self.front = Arm(32, -112, robe, 17, skin, (front[0], front[1] + 60), -1, size=big)
            self.head = Head(G(h, "translate(-3 212)"), 3, -152, 1.22, skin, seed, size=big * 1.1, face_at=(1, -24))
            self.rider.add(self.back, Node(G(r, "translate(0 60)"), size=big), self.head, self.front)
            self.hold.add(self.rider)

    def gallop(self, t, dur, x=None, y=None, period=.52, ease=LINEAR, s=None):
        goal = {k: v for k, v in dict(x=x, y=y, s=s).items() if v is not None}
        self.to(t, dur, ease, **goal)
        for k, (a, b, hind) in enumerate(self.legs):
            p = (.0 if hind else .42) + (.1 if k % 4 >= 2 else 0)
            a.swing("r", 34, period, p, t, t + dur)
            b.swing("r", 30, period, p + (.3 if hind else .22), t, t + dur)
            b.to(t, .3, r=22 if hind else 26).to(t + dur - .3, .3, r=-8 if hind else 4)
        self.hold.swing("y", 12, period, .1, t, t + dur).swing("r", 4.5, period, .3, t, t + dur)
        if self.rider:
            self.rider.swing("r", -4, period, .3, t, t + dur).swing("y", 4, period, .35, t, t + dur)
        return self

    def step(self, t, dur, x=None, y=None, period=1.15, ease=LINEAR, s=None):
        goal = {k: v for k, v in dict(x=x, y=y, s=s).items() if v is not None}
        self.to(t, dur, ease, **goal)
        for k, (a, b, hind) in enumerate(self.legs):
            p = (.25 if hind else 0) + (.5 if k % 4 >= 2 else 0)
            a.swing("r", 17, period, p, t, t + dur)
            b.swing("r", 11, period, p + .3, t, t + dur)
        self.hold.swing("y", 3, period / 2, .1, t, t + dur).swing("r", 1, period, .3, t, t + dur)
        return self

    def rear(self, t, deg=-24, dur=.6, stay=.6):
        """Rises on the hind legs, and comes down again."""
        self.hold.to(t, dur, OUT, r=deg, y=-self.FLOOR - 40).to(t + dur + stay, dur, r=0, y=-self.FLOOR)
        for a, b, hind in self.legs:
            if hind:
                a.to(t, dur, r=6 - deg).to(t + dur + stay, dur, r=6)
            else:
                a.to(t, dur, r=-48).to(t + dur + stay, dur, r=-3)
                b.to(t, dur, r=62).to(t + dur + stay, dur, r=4)
        return self


class Simurgh(Node):
    """The great bird. .near and .far are the wings, .claws holds what she carries."""

    def __init__(self, x, y, s=.6, flip=1, size=.75, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        *tails, far, body, near = scenes.simurgh_parts(False)
        self.hold = Node(None)
        self.tails = []
        for k, art in enumerate(tails):
            self.tails.append(Node(G(art, "translate(50 -30)"), -50, 30, wave=[26, .9, 3.4, k * .17, 0, 1], size=size))
        self.far = Node(G(far, "translate(-20 10)"), 20, -10, size=size)
        self.body = Node(body, size=size)
        self.near = Node(G(near, "translate(-30 0)"), 30, 0, size=size)
        self.claws = Node(None, 96, 150)
        lids = P("M250 -114Q264 -124 278 -110Q264 -102 250 -114Z", "#e8923a", INK, 1.4)
        self.hold.add(*self.tails, self.far, self.claws, self.body, Node(lids, gate=["blink", 3.7, .16, 0], size=size), self.near)
        self.add(self.hold)

    def fly(self, t0, t1, period=1.5, size=17):
        self.near.swing("r", size, period, 0, t0, t1)
        self.far.swing("r", -size * .9, period, .02, t0, t1)
        self.near.swing("sy", .16, period, .25, t0, t1)
        self.far.swing("sy", .16, period, .25, t0, t1)
        self.hold.swing("y", 14, period, .5, t0, t1).swing("r", 1.6, period, .3, t0, t1)
        return self

    def fold(self, t, dur=.9):
        """Folds the wings, to sit."""
        self.near.to(t, dur, r=-34, sx=.72, sy=.5)
        self.far.to(t, dur, r=-62, sx=.62, sy=.42)
        return self


def extra(art, x=0, y=0, s=1, flip=1, size=None, **k):
    """Anything drawn by the functions of the paintings, as one piece."""
    return Node(art, x, y, s=s, sx=flip, size=size or max(1.2, 1.2 * s), **k)


def fire(x, y, w, h, n=14, seed=1, wide=34, **k):
    """A row of flames that lick and flicker: x, y is the middle of its foot."""
    import random
    r = random.Random(seed)
    group = Node(None, x, y, **k)
    kinds = [flame([(0, 0), (d * 24, -110), (-d * 18, -210), (d * 26, -320)], wide) for d in (1, -1, .4)]
    row = sorted(range(n), key=lambda i: -(1 - abs(i / max(1, n - 1) - .5)) - r.random() * .4)
    for i in row:
        high = h / 320 * r.uniform(.6, 1.05) * (1 - .35 * abs(2 * i / max(1, n - 1) - 1))
        thick = max(.5, min(1.3, high * 1.1))
        a = Node(kinds[i % 3], -w / 2 + w * i / max(1, n - 1) + r.uniform(-8, 8), r.uniform(-4, 6), sx=thick, sy=high, wave=[22, .8, r.uniform(.8, 1.3), r.random(), 1, 1], size=1)
        a.swing("sy", high * .16, r.uniform(.5, .9), r.random()).swing("sx", thick * .08, r.uniform(.6, 1.1), r.random())
        group.add(a)
    return group


def sparks(x, y, w, h=300, n=40, **k):
    return Node(None, x, y, dust=dict(n=n, box=[-w / 2, -30, w / 2, 0], vx=14, vy=-h / 2.6, sway=16, life=2.6, size=[1.2, 3.4], colors=["#f9d35c", "#f08a2c", "#fff0b0", "#e2552c"]), **k)


def snow(n=140, **k):
    return Node(None, dust=dict(n=n, box=[-100, -160, 1700, 500], vx=-30, vy=95, sway=22, life=7, size=[1.6, 4.6], colors=["#ffffff", "#eef4fb"]), **k)


def petals(x=800, y=300, w=1500, n=26, **k):
    return Node(None, x, y, dust=dict(n=n, box=[-w / 2, -160, w / 2, 60], vx=-34, vy=46, sway=30, life=9, size=[4, 7], colors=["#f3b6c2", "#fff3f0", "#e58aa0"], shape="petal"), **k)


class Dragon(Node):
    """A dragon that winds: its tail is on the left, its head on the right. .head can turn, .breath is the fire."""

    def __init__(self, x, y, s=1, flip=1, c="#3f8a5a", c2="#cfe39a", points=((-900, 60), (-760, -70), (-600, 60), (-440, -60), (-290, 50), (-150, -30), (0, 0)), w=46, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        big = max(.8, s)
        self.body = Node(lib.dragon_body(list(points), w, c, c2), wave=[34, 1.4, 3.2, 0, 0, 1], size=big)
        self.head = Node(lib.dragon_head(c), *points[-1], size=big).swing("r", 5, 2.7)
        self.breath = Node(None, 92, 8, o=0)
        for k, a in enumerate((-10, 8, 26)):
            self.breath.add(Node(G(flame([(0, 0), (50, a), (100, a * 1.8), (160, a * 2.4)], 16), ""), wave=[16, .8, .5, k * .3, 0, 0], size=big).swing("sx", .16, .37, k * .3))
        self.breath.add(Node(None, 70, 10, glow=[170, "#f9a03c66"]))
        self.head.add(self.breath)
        self.add(self.body, self.head)

    def blow(self, t0, t1):
        self.breath.to(t0, .3, o=1).to(t1, .4, o=0)
        return self


class Div(Node):
    """A demon, big and strong. Arms: .front and .back with .hand; .club when club=True."""

    def __init__(self, x, y, s=1, flip=1, skin="#e9e4ea", dark="#8f7f9a", mane="#ffffff", face_="#1d1826", skirt="#d9762b", club=True, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        import random
        r, big = random.Random(3), max(.9, 1.05 * s)
        claw = "#b9a9bd"

        def leg(X):
            foot = "".join(P(rib([(k, 4), (k + 8, 22), (k + 20, 30)], [11, 9, 0], 8), claw, INK, 1.2) for k in (-20, 2, 24))
            return P(rib([(0, -20), (14, 60), (-6, 130), (0, 190)], [62, 46, 30, 25]), skin, INK, 1.8) + G(foot, "translate(0 180)")
        self.legs = [Node(leg(0), 54, -190, size=big), Node(leg(0), -48, -190, size=big)]
        chest = P(cr([(-100, -270), (-30, -310), (50, -306), (108, -262), (112, -160), (84, -50), (0, -20), (-82, -50), (-108, -160)], True), skin, INK, 1.8)
        for k in range(60):
            chest += P(f"M{r.uniform(-88, 92):.0f} {r.uniform(-290, -60):.0f}q4 8 -2 14", "none", dark, 1.6)
        chest += P(cr([(-60, -200), (-30, -180), (-6, -196)]), "none", dark, 2) + P(cr([(14, -196), (40, -180), (66, -200)]), "none", dark, 2)
        chest += cloth("M-94 -84C-40 -56 50 -56 98 -84L120 6C90 26 70 -4 46 26C20 0 -4 34 -30 8C-60 34 -90 14 -112 6Z", skirt, "#7d1f14", 24) + P("M-94 -88C-40 -60 50 -60 98 -88L98 -74C50 -46 -40 -46 -94 -74Z", GOLD, INK, 1.3)
        h = ""
        for X in (-1, 1):
            h += G(P(rib([(26, -50), (62, -84), (60, -130), (34, -150)], [14, 12, 8, 0], 16), "#d9a93a", INK, 1.6) + "".join(P(f"M{34 + k * 8} {-58 - k * 16}l16 -4", "none", INK, 1.1) for k in range(4)), f"scale({X} 1)")
        for k in range(15):
            a = math.radians(-205 + k * 17)
            X, Y = math.cos(a) * 52, math.sin(a) * 52
            h += P(rib([(X, Y), (X + math.cos(a) * 24, Y + math.sin(a) * 22 + 4), (X + math.cos(a + .6) * 46, Y + math.sin(a + .6) * 42 + 8)], [15, 12, 0], 8), mane, INK, 1.3)
        h += P(cr([(-54, -20), (-26, -54), (24, -56), (56, -22), (54, 24), (22, 56), (-24, 56), (-54, 22)], True), face_, INK, 1.8)
        for X in (-22, 26):
            h += C(X, -10, 14, "#f9d35c", INK, 1.4) + C(X + 3, -8, 6, "#c4382f") + C(X + 3, -8, 2.6, "#111") + P(f"M{X - 18} -30q18 -12 36 2", "none", "#fff", 5)
        h += P(cr([(-6, 0), (-14, 20), (4, 28), (18, 18)]), "none", dark, 2.4) + P("M-38 32C-20 48 20 48 40 30C34 54 -28 58 -38 32Z", "#c4382f", "#fff", 1.4)
        for X in (-28, 30):
            h += P(f"M{X - 7} 38l7 -20l8 20Z", "#fff", INK, 1)
        self.hold = Node(None)
        body = Node(chest, 0, -170 + 0, size=big)
        self.chest = body
        body.at["y"] = -150
        self.head = Node(h, 0, -350, size=big)

        def limb(X, behind):
            up = Node(P(rib([(0, -10), (4, 50), (0, 112)], [44, 38, 27], 14), skin, INK, 1.8) + P(rib([(-34, 66), (34, 62)], [8, 8], 4), "#8793a3", INK, 1.4), X, -410, size=big)
            low = Node(P(rib([(0, -4), (2, 50), (0, 104)], [28, 26, 17], 14), skin, INK, 1.8) + "".join(P(rib([(k, 104), (k * 1.3, 120), (k * 1.1 + 6, 136)], [9, 8, 0], 8), claw, INK, 1.2) for k in (-14, 0, 14)), 0, 106, size=big)
            hand = Node(None, 0, 112)
            low.add(hand)
            up.add(low)
            up.lower, up.hand = low, hand
            return up
        self.back, self.front = limb(76, True), limb(-84, False)
        self.club = None
        if club:
            self.club = Node(P(rib([(0, 60), (2, -60), (0, -190)], [12, 17, 27], 16), "#8a5a3c", INK, 1.8) + "".join(C(r.uniform(-14, 14), -170 + k * 24, 4, "#5a3620", INK, .8) for k in range(6)), 0, 4, r=90, size=big)
            self.back.hand.add(self.club)
        self.hold.add(self.back, *self.legs, body, self.head, self.front)
        self.add(self.hold)
        self.pose(0, (-150, 40), (30, -30), .01)
        self.chest.swing("sy", .012, 2.6)
        self.head.swing("r", 3, 3.1)

    def pose(self, t, back, front, dur=.6, ease=SOFT):
        """back, front: (shoulder, elbow) in degrees; 0 hangs down, negative swings forward (to the right). t=0: how it begins."""
        for arm, (a, b) in ((self.back, back), (self.front, front)):
            if t == 0:
                arm.at["r"], arm.lower.at["r"] = a, b
                continue
            arm.to(t, dur, ease, r=a)
            arm.lower.to(t, dur, ease, r=b)
        return self

    def stamp(self, t0, t1, period=.9):
        for k, leg in enumerate(self.legs):
            leg.swing("r", 11, period, k * .5, t0, t1)
        self.hold.swing("y", 7, period / 2, 0, t0, t1).swing("r", 2.5, period, 0, t0, t1)
        return self


class Snake(Node):
    """A black snake, growing up from its root; it sways and flicks its tongue."""

    def __init__(self, x, y, s=1, flip=1, seed=0, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        body = P(rib([(0, 0), (16, -30), (-4, -62), (14, -92), (6, -124)], [10, 10, 9, 8, 7], 40), "#23202b", INK, 1.5)
        body += "".join(C(a, b, 2.4, "#d9a93a") for a, b in sample([(0, 0), (16, -30), (-4, -62), (14, -92), (6, -124)], 18)[1:-1])
        body += G(P(cr([(-8, -9), (10, -12), (30, -4), (30, 4), (10, 12), (-8, 9)], True), "#23202b", INK, 1.4) + C(12, -5, 3, "#f9d35c") + C(13, -5, 1.3, "#111") + P("M30 0L44 0M44 0L51 -5M44 0L51 5", "none", "#c4382f", 2), "translate(8 -126) rotate(-14)")
        self.add(Node(body, wave=[17, .8, 2.1, seed * .37 % 1, 1, 1], size=1.5).swing("r", 5, 2.7, seed * .21))


def lion(x, y, s=1, flip=1, roar=False, **k):
    return extra(more.lion(0, 0, 1, 1, roar), x, y, s, flip, **k)


def lying(figure, x, y, r=-90, **k):
    """Lays a figure down with its feet at x, y: r=-90 the head to the left, 90 to the right."""
    return Node(None, x, y, r=r, kids=[figure], **k)


def arrow(t, x0, y0, x1, y1, dur=.4, stay=True, drop=0, s=1):
    """An arrow that flies from one place to another, and stays there. drop: how much it has turned down at the end."""
    art = P("M-52 0H30", "none", INK, 5) + P("M-52 0H30", "none", "#a8743f", 3) + P("M28 -6L52 0L28 6Z", "#dfe7ee", INK, 1) + P("M-52 0l-12 -8h18l8 8l-8 8h-18Z", "#f7f3ea", INK, .9)
    way = math.degrees(math.atan2(y1 - y0, x1 - x0))
    a = Node(art, x0, y0, s=s, r=way - drop, o=0, size=1.2).to(t, .03, o=1).to(t + .03, dur, LINEAR, x=x1, y=y1, r=way + drop)
    return a if stay else a.to(t + dur + .03, .05, o=0)


def flash(t, strength=.7, color="#ffffff", fade=.45):
    return Node(wash=color, o=0).to(t, .05, o=strength).to(t + .06, fade, o=0)


def thought(x, y, *kids, t=None, s=1, light="#fff0b066"):
    """What someone thinks of or tells about: pictures in a light on a cloud."""
    a = Node(None, x, y, s=s, o=0 if t is not None else 1, kids=[Node(None, glow=[270, light]).swing("s", .06, 2.6), *kids, Node(cloud(-70, 100, 1.1)), Node(cloud(80, 108, .9, -1))]).swing("y", 6, 4)
    return a.to(t, .9, o=1) if t is not None else a


def dustcloud(x, y, w=300, c="#e8cfae77", n=22, **k):
    return Node(None, x, y, dust=dict(n=n, box=[-w / 2, -14, w / 2, 8], vx=-30, vy=-24, sway=14, life=1.3, size=[6, 18], colors=[c]), **k)


class Eagle(Node):
    """An eagle that beats its wings all the time."""

    def __init__(self, x, y, s=1, flip=1, period=.7, seed=0, size=1, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        right, left, body = scenes.eagle_parts()
        for art, X, d in ((right, 14, 1), (left, -14, -1)):
            self.add(Node(G(art, f"translate({-X} 8)"), X, -8, size=size).swing("r", 24 * d, period, seed * .23 % 1).swing("sy", .15, period, seed * .23 % 1 + .25))
        self.add(Node(body, size=size))
        self.swing("y", 9, period, seed * .23 % 1 + .5)


class Beast(Node):
    """An elephant, camel, cow or donkey: it rocks from foot to foot when it goes."""

    def __init__(self, art, x, y, s=1, flip=1, size=None, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        self.hold = Node(art, size=size or max(.8, 1.1 * s))
        self.add(self.hold)

    def walk(self, t, dur, x=None, y=None, pace=.9, ease=LINEAR):
        self.to(t, dur, ease, **{k: v for k, v in dict(x=x, y=y).items() if v is not None})
        self.hold.swing("r", 1.8, pace, 0, t, t + dur).swing("y", -5, pace / 2, .2, t, t + dur).swing("k", 3, pace, .25, t, t + dur)
        return self


def elephant(x, y, s=1, flip=1, cl="#c4382f", top="", white=False, **k):
    art = more.elephant(0, 0, 1, 1, cl, top)
    if white:
        art = art.replace("#b7bccb", "#f1eee8").replace("#a4aabc", "#ddd6d2")
    return Beast(art, x, y, s, flip, **k)


def camel(x, y, s=1, flip=1, cl="#c4382f", load=True, **k):
    c = "#d9b27a"
    o = union([rib([(X, -110), (X + 4, -56), (X, 0)], [15, 9, 7]) for X in (-62, -42, 50, 70)] + [cr([(-84, -120), (-70, -168), (-20, -204), (20, -200), (70, -166), (90, -130), (70, -98), (-60, -96)], True), rib([(72, -138), (116, -126), (134, -178), (130, -226)], [24, 18, 13, 12]), cr([(116, -238), (138, -252), (176, -238), (182, -222), (160, -212), (126, -212)], True)], c, 1.6)
    o += P(rib([(-84, -150), (-100, -120), (-96, -92)], [4, 3, 5]), c, INK, 1.2) + C(150, -234, 3, "#111") + P("M130 -248L126 -264L138 -252Z", c, INK, 1.2) + P("M168 -222h12", "none", INK, 1.4)
    o += cloth("M-62 -168C-30 -214 30 -214 60 -170L64 -108C30 -96 -30 -96 -66 -108Z", cl, GOLD, 18) + P("M-66 -112C-30 -100 30 -100 64 -112", "none", GOLD, 4) + P("M126 -222L116 -170M122 -216L182 -220", "none", "#c4382f", 3)
    if load:
        o += G(more.box(0, 0, 92, 52), "translate(0 -152)") + G(more.box(0, 0, 66, 40, "#1f6f78"), "translate(0 -228)")
    return Beast(o, x, y, s, flip, **k)


def cow(x, y, s=1, flip=1, **k):
    """Barmayeh, the cow with all the colours of a peacock."""
    c = "#f3e2c2"
    o = union([rib([(X, -70), (X + 2, -36), (X, 0)], [16, 10, 8]) for X in (-82, -58, 50, 76)] + [cr([(-104, -90), (-96, -142), (-20, -148), (60, -150), (104, -128), (96, -76), (30, -60), (-70, -58)], True), rib([(88, -120), (124, -140), (140, -156)], [28, 22, 18])], c, 1.6)
    o += "".join(flower(X, Y, r, col, "#f0d078", 6) for X, Y, r, col in ((-70, -112, 15, "#2b4fa0"), (-32, -90, 12, "#c4382f"), (-20, -126, 14, "#1f6f78"), (20, -98, 15, "#7a559c"), (54, -126, 13, "#d9762b"), (70, -92, 11, "#2f7a56"), (-84, -80, 9, "#d9762b")))
    o += P(cr([(120, -180), (150, -186), (186, -158), (196, -136), (182, -126), (140, -136), (122, -154)], True), c, INK, 1.6) + C(156, -164, 3.4, "#111") + P(rib([(128, -180), (122, -206), (138, -220)], [8, 6, 0]), GOLD, INK, 1.2) + P(rib([(146, -184), (150, -210), (166, -220)], [8, 6, 0]), GOLD, INK, 1.2) + P("M122 -172L100 -168L118 -160Z", c, INK, 1.2) + P(rib([(-100, -136), (-122, -100), (-118, -50)], [4, 3, 7]), c, INK, 1.2)
    o += P(cr([(-44, -60), (-20, -44), (6, -60)], True), "#f3b6c2", INK, 1.1) + P("M100 -110q20 6 32 -10", "none", "#c4382f", 6) + C(122, -98, 6, GOLD, INK, 1)
    return Beast(o, x, y, s, flip, **k)


class Boat(Node):
    """A sailing ship; whoever travels in it is added to .deck (the deck is y = -40)."""

    def __init__(self, x, y, s=1, flip=1, sail="#fbf0dc", **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        hull = P(cr([(-250, -96), (-200, -44), (0, -30), (190, -46), (262, -120), (240, -20), (170, 44), (-150, 44), (-224, -10)], True), "#8a5a3c", INK, 2) + P(cr([(-240, -70), (-190, -20), (0, -6), (190, -22), (250, -88)]), "none", GOLD, 5) + "".join(flower(X, 16, 9, "#c4382f") for X in (-120, -60, 0, 60, 120))
        self.deck = Node(None)
        self.hold = Node(None).swing("r", 1.8, 4).swing("y", 5, 3.1)
        cloth_ = cloth(cr([(-110, -360), (0, -370), (120, -360), (150, -250), (128, -130), (0, -120), (-120, -130), (-90, -250)], True), sail, "#c4382f", 28)
        self.hold.add(Node(P("M0 -30V-400", "none", INK, 12) + P("M0 -30V-400", "none", "#7a4a2a", 8) + P("M0 -400L52 -386L0 -370Z", "#c4382f", INK, 1.2), 20, size=1), Node(cloth_, 20, 0, wave=[9, .6, 2.8, 0, 1, 0], size=1), self.deck, Node(hull, size=1))
        self.add(self.hold)


class Worm(Node):
    """The worm of Haftvad: grows from its middle; .head opens its mouth with .bite(t0, t1)."""

    def __init__(self, x, y, s=1, flip=1, **more_):
        super().__init__(None, x, y, s=s, sx=flip, **more_)
        way = [(-230, -30), (-170, -86), (-100, -44), (-30, -92), (50, -50), (120, -110)]
        art = P(rib(way, [18, 44, 50, 54, 50, 40], 60), "#a9c94a", INK, 2)
        for X, Y in sample(way, 26)[1:-1]:
            art += P(f"M{X - 6:.0f} {Y - 38:.0f}q22 38 0 74", "none", "#4f7d2a", 2.2) + C(X + 4, Y - 22, 4, "#f0d078")
        self.body = Node(art, wave=[16, 1, 2.2, 0, 0, 1], size=1)
        h = P(cr([(-40, -36), (-8, -54), (34, -46), (54, -16), (44, 20), (4, 38), (-36, 26)], True), "#c9dd6a", INK, 2) + C(14, -18, 9, "#fff", INK, 1.4) + C(17, -17, 4.4, "#111") + P(rib([(-8, -48), (-18, -74), (-6, -90)], [5, 4, 0]), "#4f7d2a", INK, 1) + P(rib([(18, -50), (20, -78), (36, -90)], [5, 4, 0]), "#4f7d2a", INK, 1) + C(-14, 4, 7, "#e58aa0")
        self.head = Node(h, 130, -120, kids=[Node(P(cr([(26, 6), (52, -2), (46, 14), (28, 18)]), "none", INK, 2.6), size=1.2)], size=1.1).swing("r", 6, 2.1)
        self.mouth = Node(P(cr([(20, 0), (56, -10), (56, 26), (24, 32)], True), "#7d1f14", INK, 1.8) + P("M34 24q10 -10 18 -2", "none", "#e58aa0", 5), o=0, size=1.2)
        self.head.add(self.mouth)
        self.add(self.body, self.head)

    def bite(self, t0, t1):
        self.mouth.to(t0, .2, o=1).to(t1, .2, o=0)
        return self


def chessboard(pieces=True, only=None):
    """The board of the painting; only=(row, column) draws a single piece at its place."""
    def q(u, v):
        return (u - 4) / 4 * (92 + 38 * v / 8), -56 + 82 * (v / 8)**1.05
    o = ""
    if only is None:
        o = P("M-140 30L-96 -62H96L140 30V48H-140Z", "#7a4a2a", INK, 1.8)
        for r in range(8):
            for c in range(8):
                o += P("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in (q(c, r), q(c + 1, r), q(c + 1, r + 1), q(c, r + 1))) + "Z", "#fbf0dc" if (r + c) % 2 else "#8a2433", INK, .6)
    if pieces:
        for r in range(8):
            for c in range(8):
                if only and only != (r, c) or 1 < c < 6:
                    continue
                x, y = q(c + .5, r + .75)
                k, h = "#dfeaf3" if c < 4 else "#d8432f", 1.25 if c in (0, 7) else .85
                o += P(f"M{x - 7:.1f} {y:.1f}Q{x - 6:.1f} {y - 9 * h:.1f} {x - 3:.1f} {y - 14 * h:.1f}H{x + 3:.1f}Q{x + 6:.1f} {y - 9 * h:.1f} {x + 7:.1f} {y:.1f}Z", k, INK, 1) + C(x, y - 18 * h, 4.6 * h, k, INK, 1)
    return o


def donkey(x, y, s=.54, flip=1, load="#7a3b22", **k):
    """A donkey, with a chest on its back when load is a colour. It goes with step()."""
    d = Horse(x, y, s, flip, "#a69a8d", "#d9762b", "#5a4a40", **k)
    if load:
        d.hold.add(Node(more.box(0, 0, 190, 110, load), 0, -66, size=.8))
    return d
