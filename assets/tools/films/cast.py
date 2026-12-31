"""cast.py — the people who come back in several films, always in the same clothes."""
from puppets import *


def rostam(x, y, **k):
    return Person(x, y, "#2f7a56", kind="rostam", **k)


def rakhsh(x, y, rider=False, **k):
    """Rostam's horse, saffron and rose; with rider=True, Rostam rides."""
    k.setdefault("s", .8)
    if rider:
        k = {"robe": "#2f7a56", "trousers": "#8a2433", "hat": "leopard", "beard": "#7a3a1c", "tiger": True, "skin": more.SK2, **k}
    return Horse(x, y, col="#c76a3a", cloth="#1f6f78", mane="#5a2416", **k)


def king(x, y, **k):
    """King Kavus, on his feet or seated."""
    k = {"beard": "#8d8478", "motif": "#fff0c0", **k}
    return Person(x, y, "#8a2433", "#c98f28", "crown", **k)


def noble(x, y, n=0, **k):
    robe, coat, hat, beard = [("#2f7a56", "#e6bf73", "#c4382f", "#241914"), ("#d9762b", "#1f6f78", "#2b4fa0", None), ("#2b4fa0", None, "#c4382f", "#8d8478"), ("#7a559c", "#f0c25a", "#1f6f78", "#241914"), ("#c98f28", "#a8396b", "#2f7a56", None), ("#a8396b", "#2f7a56", "#d9762b", "#5a3620")][n % 6]
    k = {"hat": "turban", "beard": beard, "hatc": hat, "front": (30, -108), "back": (-26, -104), **k}
    return Person(x, y, robe, coat, **k)


def lady(x, y, n=0, **k):
    robe, coat, veil = [("#a8396b", "#f0c25a", "#f7f3ea"), ("#2b4fa0", None, "#f7f3ea"), ("#2f7a56", None, "#e6bf73"), ("#d9762b", None, "#f7f3ea"), ("#7a559c", None, "#f3a9c0")][n % 5]
    k = {"hat": "veil", "hatc": veil, "motif": "#fbf0dc", "step": 14, "front": (28, -108), "back": (-24, -104), **k}
    return Person(x, y, robe, coat, female=True, **k)


def soldier(x, y, n=0, **k):
    robe = ["#c4382f", "#2b4fa0", "#2f7a56", "#7a559c", "#d9762b"][n % 5]
    k = {"hat": "helmet", "beard": "#241914" if n % 2 else None, "front": (40, -120), **k}
    return Person(x, y, robe, None, **k)


def spear(l=250):
    """To put in a hand: person.front.hand.add(spear())"""
    return extra(more.spear(0, 0, l, 0), 0, 0, r=0)


def blade(r=160, s=1):
    """A sword for a hand: 180 goes on in the line of the arm, 90 stands across it."""
    return extra(scenes.sword(0, 0, 0, 1), 0, 0, s, r=r)


def zahhak(x, y, **k):
    k = {"front": (56, -70), "back": (-54, -70), "beard": "#241914", **k}
    return Person(x, y, "#3b2a4a", "#7c1f2c", "crown", motif="#d9a93a", **k)


def with_snakes(p, t=None):
    """Lets the two snakes grow from the shoulders."""
    out = []
    for X, fl, n in ((-26, -1, 1), (27, 1, 2)):
        k = Snake(X, p.top + 22, .72, fl, n)
        if t is not None:
            k.at.update(sy=.02, sx=.4 * fl, o=0)
            k.to(t + n * .2, .1, o=1).to(t + n * .2 + .1, 1.6, BACK, sy=1, sx=fl)
        p.hold.kids.insert(0, k)
        out.append(k)
    return out


def zal(x, y, **k):
    """Zal, born with white hair."""
    k = {"hair": "#f7f3ea", "beard": "#f7f3ea", "hatc": "#1f6f78", **k}
    return Person(x, y, "#2b4fa0", "#f0c25a", "turban", **k)


COATS = [("#c4382f", "#2b4fa0", "#8a5a3c", "#2f7a56"), ("#2f7a56", "#d9762b", "#e9e2d6", "#c4382f"), ("#2b4fa0", "#c4382f", "#2b2630", "#d9762b"), ("#7a559c", "#2f7a56", "#c76a3a", "#1f6f78")]


def knight(x, y, n=0, **k):
    """A soldier on horseback."""
    robe, trousers, col, cloth_ = COATS[n % 4]
    k = {"s": .66, "hat": "helmet", "beard": "#241914" if n % 2 else None, "front": (98, -160), "mane": mix(col, "#000000", .45), **k}
    return Horse(x, y, col=col, cloth=cloth_, robe=robe, trousers=trousers, **k)


def bow(x=0, y=0, r=0, s=.9):
    """A drawn bow with its arrow, for a hand."""
    return extra(scenes.bow(0, 0, 1, 0), x, y, s, r=r)


def young_zal(x, y, **k):
    return Person(x, y, "#fbf0dc", None, "cap", None, **{"motif": "#c98f28", "hatc": "#fffdf6", "hair": "#fffdf6", **k})


def portrait(hat="crown", beard="#241914", female=False, hatc="#c4382f", hair="#241914", s=1, x=0):
    """Head and shoulders, for the thoughts of others."""
    return Node(G(looks(-190, hat, beard, female, "#f6d9bd", hatc, 1.12, hair), "translate(0 255)"), x, 0, s=s, size=1.2)
