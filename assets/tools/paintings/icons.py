# icons.py — the icon of the app.
from more import *


def sun(scale):
    """The gold sun (shamseh) that opens old Persian books: the icon of the app."""
    return G(shamseh(0, 0, 86, 16), f"translate(256 256) scale({scale})")


def icon():
    return rect(0, 0, 512, 512, "#1a3277") + rect(18, 18, 476, 476, "none", GOLD, 6) + rect(30, 30, 452, 452, "none", GOLD, 2) + sun(1.95)


def maskable():
    """Without the frame, for phones that cut the icon into a circle or another shape."""
    return rect(0, 0, 512, 512, "#1a3277") + sun(1.95)


def mark():
    """Round, for a browser tab and the top of the page."""
    return rect(0, 0, 512, 512, "#101f52") + C(256, 256, 238, "#1a3277", GOLD, 20) + sun(2.12)


ICONS = {"icon": (512, 192), "maskable": (512,), "mark": (96,)}  # the sizes they are saved in


def paint(name):
    save(name, 512, 512, globals()[name](), False)
