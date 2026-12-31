"""Puts finished paintings side by side in one picture, to look at them together after a change.

    python3 sheet.py                  all of web/img, in out/sheet.png
    python3 sheet.py zal rakhsh kayd  only these
"""
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
IMG = HERE.parents[2] / "web" / "img"
WIDE, HIGH = 320, 448

names = sys.argv[1:] or sorted(p.stem for p in IMG.glob("*.avif") if Image.open(p).height > Image.open(p).width)
row = min(len(names), 6)
sheet = Image.new("RGB", (row * (WIDE + 4), -(-len(names) // row) * (HIGH + 4)), "white")
for i, name in enumerate(names):
    sheet.paste(Image.open(IMG / f"{name}.avif").convert("RGB").resize((WIDE, HIGH), Image.LANCZOS), (i % row * (WIDE + 4), i // row * (HIGH + 4)))
(HERE / "out").mkdir(exist_ok=True)
sheet.save(HERE / "out" / "sheet.png")
print(HERE / "out" / "sheet.png")
