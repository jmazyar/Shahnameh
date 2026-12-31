"""python3 fonts.py FONT   makes the Nastaliq font of the app small: only the letters that Persian and the texts of the app need.

FONT is the full font, notonastaliqurdu-400-arabic.woff2 from Google Fonts. Needs: pip install fonttools brotli"""
import sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

WEB = Path(__file__).resolve().parents[2] / "web"
PERSIAN = "ابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهیءآأؤئإةيكىۀە" + "".join(map(chr, [*range(0x64B, 0x656), 0x670])) + "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩،؛؟٪٫٬ـ\u200c\u200d\u200e "

font = TTFont(sys.argv[1])
used = {c for p in WEB.rglob("*") if p.suffix in (".json", ".js", ".html") and "lib" not in p.parts for c in p.read_text("utf8")}
options = subset.Options(flavor="woff2", layout_features=["*"])
subsetter = subset.Subsetter(options)
subsetter.populate(text=PERSIAN + "".join(c for c in used if "\u0600" <= c <= "\u06ff"))
subsetter.subset(font)
subset.save_font(font, WEB / "fonts" / "notonastaliqurdu-400-arabic.woff2", options)
