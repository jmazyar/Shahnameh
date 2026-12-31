"""Makes two files from the Moein dictionary, in Persian: web/data/dictionary.json, the meaning of the words of the poem,
and web/data/moein.json, the complete dictionary for the search page.

python3 dictionary.py MoeinDictionaryProcessed.jsonl [--missing]

The poem seldom has a word as the dictionary lists it. So every word of the poem is led back to its headwords here:
"nashnidam" to "shanidan", "bedargah" to "dargah", "aspan" to "asb". Only entries that the poem needs are kept.
src/entries.txt says which entries fit the poem where a word has several.
src/glossary.txt has words, old spellings and joined words that the dictionary lacks. --missing lists what is still unknown.
"""
import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE / "../../../web/data"


def plain(text):
    """A word in the form it is compared in, as plain() in web/js/search.js."""
    text = re.sub("[\u0300-\u036f\u064b-\u065f\u0670\u0640\u200b-\u200f]", "", unicodedata.normalize("NFD", text))
    text = text.translate(str.maketrans("آأإٱيىئكؤۀة", "ااااییی" + "کوهه"))
    return " ".join(re.sub(r"[^\w]+|_", " ", text).split())


# ---- the dictionary ----
KINDS = [("مص ل", "مصدر لازم"), ("مص م", "مصدر متعدی"), ("مص", "مصدر"), ("حامص", "اسم مصدر"), ("اِمص", "اسم مصدر"), ("اِفا", "صفت فاعلی"),
         ("ص فا", "صفت فاعلی"), ("اِمف", "صفت مفعولی"), ("ص مف", "صفت مفعولی"), ("ص نسب", "صفت نسبی"), ("ص", "صفت"), ("ق", "قید"), ("اِ", "اسم"),
         ("ضم", "ضمیر"), ("شب جم", "شبه جمله"), ("حر", "حرف"), ("پیش", "پیشوند"), ("پس", "پسوند")]
MARKS = "\u064b-\u0652"


def join_broken(lines):
    """Joins words that the file has broken in two ("کاس ه"), where the parts are no words but the whole is."""
    seen = collections.Counter(w for l in lines for w in re.findall(r"[\u0621-\u06cc]+", l))
    def fix(m):
        a, b = m[1], m[2]
        whole = seen[a + b]
        return a + b if whole >= 4 and min(seen[a], seen[b]) * 6 < whole and not {a, b} & {"و", "به", "از", "که", "در", "بی", "هر"} else m[0]
    pair = re.compile(r"(?<![\u0621-\u06cc])([\u0621-\u06cc]+) (?=([\u0621-\u06cc]+))")
    out = []
    for l in lines:
        head = re.match(r"[^(\[]*", l)[0]
        rest = l[len(head):]
        done, at = [], 0
        for m in pair.finditer(rest):
            joined = fix(m)
            done.append(rest[at:m.start()] + (m[1] if joined == m[1] + m[2] else m[0]))
            at = m.end()
        out.append(head + "".join(done) + rest[at:])
    return out


MODERN = re.compile(r"\[\s*(?:فر|انگ|روس|آلم|ایتا|اسپا|لا|پرت|ژا)\s*\.")  # words from newer European languages: never in the poem
COARSE = re.compile("تناسلی|جماع|مقاربت|آمیزش جنسی|مدفوع|باد صدادار|روسپی|مستراح|مقعد|شهوت ران|فاحشه")


def entry(line, complete=False):
    """One line of the file as [headword, pronunciation, kind, [meaning, …]]. For the poem, without modern words and coarse meanings."""
    if not complete and MODERN.search(line[:80]):
        return None
    m = re.match(r"\s*([^(\[:=\d]+?)\s*(?=[(\[:=\d]|$)", line)
    if not m or m.end() == len(line) or len(m[1]) > 28:  # a few lines have the meaning right after the word
        m = re.match(r"\s*(\S+)\s*!?\s*", line)
    head, rest = m[1].strip(" .!"), line[m.end():].strip()
    sound = kind = ""
    while (m := re.match(r"\s*(?:\(([^)]*)\)|\[([^\]]*)\])\s*", rest)):
        inside = (m[1] or "").strip()
        if m[1] is not None and inside:
            found = [name for mark, name in KINDS if re.search(rf"(?:^|[\s.]){mark}(?:مر)?\s*\.", inside)]
            if found:
                kind = kind or found[0]
            elif plain(inside) == plain(head):
                pass  # "the same": the file repeats the word where the book has a sign
            elif re.search(f"[{MARKS}]", inside) and not sound:
                sound = re.sub(r"^[^\u064b-\u0652.]{2,}\.\s*", "", inside).strip(" .")  # without the word itself in front
            elif len(inside) > 14:
                break
        rest = rest[m.end():]
    rest = re.sub(r"\s+([.،؛:!؟»)])", r"\1", rest)
    rest = re.sub(r"\(\s+", "(", rest)
    parts = [p.strip(" -.،؛") for p in re.split(r"(?:^|(?<=[\s.]))\d{1,2}\s*-\s*", rest)]
    def tidy(p):
        p = re.sub(r"^\([^)]{1,14}\.\s*\)\s*", "", p) if re.match(r"\((?:اِ|ص|ق|مص|حامص)", p) else p
        p = re.sub(r"(?<=[\u0621-\u06cc])ة(?![\u0621-\u06cc])", "هٔ", p)  # the file writes the ending "-e ye" so
        p = re.sub(r"^=\s*", "همان ", p)
        p = re.sub(r"\bنک\b\.?", "نگاه کنید به", p)
        return re.sub(r"\s+", " ", re.sub(r"\.(?=[؛،])", "", p)).strip(" -.،؛")
    parts = [t for t in map(tidy, parts) if t and t != ":" and (complete or not COARSE.search(t) and not t.startswith("(عا"))]  # "(عا.)": everyday speech of today
    parts = [p.translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")) for p in parts]
    return [head, sound, kind, parts] if parts else None


# ---- the forms of words ----
# Present stems that do not follow from the infinitive.
STEMS = """آمدن=آی آ|آوردن=آور آر|آراستن=آرای آرا|آزردن=آزار|آزمودن=آزمای آزما|آسودن=آسای آسا|آشفتن=آشوب|آفریدن=آفرین|آکندن=آکن|آگندن=آگن|آلودن=آلای آلا|آمیختن=آمیز|آموختن=آموز|آویختن=آویز|آهیختن=آهنج|آهختن=آهنج|آختن=آز|آشامیدن=آشام
ارزیدن=ارز|افتادن=افت|اوفتادن=اوفت|فتادن=فت|افراختن=افراز|افراشتن=افراز|فراختن=فراز|افروختن=افروز|فروختن=فروش فروز|افزودن=افزای افزا|فزودن=فزای فزا|افسردن=افسر|فسردن=فسر|افشاندن=افشان|فشاندن=فشان|افشردن=افشار|فشردن=فشار|افکندن=افکن|فکندن=فکن|افگندن=افگن|فگندن=فگن|انباشتن=انبار|انداختن=انداز|اندوختن=اندوز|اندودن=اندای|انگاشتن=انگار|انگیختن=انگیز|ایستادن=ایست|استادن=است|ستادن=ست
باختن=باز|باریدن=بار|بایستن=بای|بخشودن=بخشای بخشا|بردن=بر|بستن=بند|بودن=باش بو|بیختن=بیز|پالودن=پالای پالا|پختن=پز|پذیرفتن=پذیر|پرداختن=پرداز|پنداشتن=پندار|پیراستن=پیرای|پیمودن=پیمای پیما|پیوستن=پیوند|تاختن=تاز|تافتن=تاب|توانستن=توان|توختن=توز|جستن=جوی جو جه|چیدن=چین|خاستن=خیز|خستن=خل|خفتن=خسپ خواب|خواستن=خواه|خواندن=خوان
دادن=ده|داشتن=دار|دانستن=دان|درودن=درو|دوختن=دوز|دیدن=بین|دویدن=دو|راندن=ران|ربودن=ربای ربا|رستن=ره روی|رسیدن=رس|رشتن=ریس|رفتن=رو|روفتن=روب|رفتن=روب|ریختن=ریز|زادن=زای زا|زدن=زن|زدودن=زدای|زیستن=زی|ساختن=ساز|سپردن=سپار سپر|سپوختن=سپوز|ستدن=ستان|ستودن=ستای ستا|سرودن=سرای سرا|سرشتن=سرش|سفتن=سنب|سوختن=سوز|شتافتن=شتاب|شدن=شو|شستن=شوی|شکستن=شکن|شکافتن=شکاف|شکفتن=شکف|شمردن=شمار شمر|شناختن=شناس|شنیدن=شنو|شنودن=شنو|شایستن=شای
غنودن=غنو|فرستادن=فرست|فرسودن=فرسای|فرمودن=فرمای فرما|فریفتن=فریب|فشردن=فشار|کاستن=کاه|کاشتن=کار|کشتن=کش کار|کردن=کن|کندن=کن|کوفتن=کوب|گداختن=گداز|گذاشتن=گذار|گزاردن=گزار|گذشتن=گذر|گرفتن=گیر|گریختن=گریز|گریستن=گری|گزیدن=گزین گز|گسستن=گسل|گسیختن=گسل|گسلیدن=گسل|گساردن=گسار|گستردن=گستر|گشادن=گشای گشا|گشودن=گشای گشا|گفتن=گوی گو|گماشتن=گمار|گشتن=گرد|گردیدن=گرد|گنجیدن=گنج
ماندن=مان|مردن=میر|نشستن=نشین|نشاندن=نشان|نشاختن=نشاز|نگاشتن=نگار|نگریستن=نگر|نمودن=نمای نما|نواختن=نواز|نوشتن=نویس|نهادن=نه|نهفتن=نهنب|یازیدن=یاز|یافتن=یاب|یارستن=یار|هشتن=هل|هلیدن=هل"""
VERB = {"": 0, "م": 0, "ی": 0, "د": 1, "یم": 0, "ید": 0, "ند": 0, "ست": 2, "ه": 2, "هام": 2, "های": 2, "هاند": 2, "هاست": 2, "ستند": 2, "ستی": 2, "ستم": 2, "گان": 2, "ان": 1, "نده": 1, "ندگان": 1,
        "اد": 1, "ش": 0, "ت": 0, "شان": 0, "مش": 0, "مت": 0, "یش": 0, "دش": 1, "ندش": 0, "یدش": 0, "یمش": 0, "دم": 1, "دت": 1, "ندی": 2, "می": 2, "ا": 0, "دی": 1, "ندم": 0, "ندت": 0, "یمت": 0, "نی": 2, "ن": 2, "ادا": 1, "های ": 2, "های": 2, "انند": 1, "انم": 1, "اند": 1, "اندم": 1, "انید": 1, "انی": 1, "انیم": 1, "انش": 1}
# (0: both stems, 1: present stem only, 2: past stem only)
BEFORE = sorted({a + b for a in ("", "بر", "در", "باز", "فرو", "فرا", "اندر") for b in ("", "ب", "ن", "م", "بی", "نی", "می", "همی", "نمی", "نمیب", "بن")}, key=len)
ENDS = ["ه", "ها", "های", "هایی", "هاش", "ان", "انی", "یان", "ی", "یی", "م", "ام", "ت", "ات", "ش", "اش", "یش", "یت", "یم", "ستش", "مان", "تان", "شان", "را", "ست", "ستی", "ستم", "ستند", "اند", "ند", "یند", "یست", "ید", "ای", "تر", "تری", "ترین", "ا", "ک", "انش", "انت", "انم", "انند", "انست", "گی", "وار", "گانی"]
JOINED = ["مرا", "چون", "ترا", "چو", "تا", "را", "که", "از", "بر", "در", "هر", "ز", "و"]  # words that are sometimes written together with the next one
BEGINS = ["ب", "به", "ک", "که", "ز", "کز", "وز", "چ", "ن", "نا", "بی", "هم", "ار", "و", "بر", "در", "از", "پر", "ور"]


class Finder:
    def __init__(self, entries, glossary, names, words, parts):
        self.words, self.parts = words, parts  # how often each word stands in the poem, and the parts at half-spaces
        self.heads = collections.defaultdict(list)
        for i, e in enumerate(entries):
            for part in {plain(e[0])}:
                self.heads[part].append(i)
        self.glossary, self.names = glossary, names
        irregular = {plain(k): [plain(s) for s in v.split()] for k, v in (x.split("=") for x in re.split(r"[|\n]", STEMS))}
        self.past, self.present = collections.defaultdict(list), collections.defaultdict(list)
        for head in sorted({*self.heads, *irregular, *glossary}):
            if " " in head or not re.search("[دت]ن$", head) or len(head) < 4 and head not in irregular:
                continue
            if head not in irregular and head not in glossary and not any(entries[i][2] == "" or entries[i][2].startswith("مصدر") for i in self.heads[head]):
                continue
            self.past[head[:-1]].append(head)
            for s in irregular.get(head) or ([head[:-3]] if head.endswith("یدن") else []):
                self.present[s].append(head)

    def often(self, verb):
        """How often the poem has the past of a verb: "zad", "bezad", "nazad"."""
        return sum(self.words[a + verb[:-1] + b] for a in ("", "ب", "ن") for b in ("", "ند")) + self.words[verb]

    def verbs(self, word):
        """The infinitives that a word may be a form of, the simplest reading first: [(prefix, end, infinitive)]."""
        out = []
        for before in BEFORE:
            if not word.startswith(before):
                continue
            rests = [word[len(before):]]
            if before[-2:] in ("بی", "نی", "می"):
                rests.append("ا" + rests[0])  # "biandakht" is written "bindakht"
            for rest, (end, which) in ((r, e) for r in rests for e in VERB.items()):
                stem = rest[:len(rest) - len(end)] if rest.endswith(end) else ""
                if len(stem) < 2:
                    continue
                for w, table in ((1, self.present), (2, self.past)):
                    if which in (0, w):
                        # In the poem a bare present stem is a verb only after a prefix ("bebin") or as part of a compound.
                        out += [(before, end, w, v) for v in table.get(stem, ())]
        # A verb with its own prefix ("bar-amadan") is meant before the simple one.
        full = [plain(b) + v for b, _, _, v in out for b in ([b[:2]] if b[:2] in ("بر", "در") else [])]
        return sorted(out, key=lambda x: (len(x[0]) + len(x[1]), len(x[0]), -self.often(x[3]))), [f for f in full if f in self.heads]

    def known(self, word):
        return word in self.heads or word in self.glossary or word in self.names

    def used(self, word):
        """Known, and a word of its own in the poem: only then may it be found inside another."""
        return self.words[word] > 1 and (self.known(word) or word in self.past)

    def nouns(self, word):
        """The words that are left when an ending or a joined small word is taken off."""
        out = []
        for end in ENDS:
            if word.endswith(end) and len(word) - len(end) >= 2:
                out.append((len(end), word[:-len(end)]))
        for a, b in (("گان", "ه"), ("گانش", "ه"), ("گی", "ه"), ("گانی", "ه"), ("ب", "پ"), ("گانست", "ه")):
            if word.endswith(a) and len(word) - len(a) >= 2 and a != "ب":
                out.append((len(a) - 1, word[:-len(a)] + b))
        for begin in BEGINS:
            if word.startswith(begin) and (len(word) - len(begin) >= 3 or self.words[word[len(begin):]] > 40 and len(word) - len(begin) == 2):
                out.append((len(begin) + .5, word[len(begin):]))
        return [w for _, w in sorted(out)]

    def spellings(self, word):
        """Old spellings and their newer ones: asp and asb, afgandan and afkandan."""
        for a, b in (("سپ", "سب"), ("فگ", "فک"), ("اگن", "اکن"), ("گه", "گاه"), ("سیه", "سیاه"), ("شه", "شاه"), ("ره", "راه"), ("گشا", "گشای"), ("پیل", "فیل"), ("ذ", "د"), ("خو", "خ"), ("او", "ا"), ("پار", "فار"), ("خچ", "خج")):
            if a in word:
                yield word.replace(a, b)

    def find(self, word, deep=2):
        """What to show for a word: a list of headword keys, the best first."""
        return [k for k in self.search(word, deep) if k[0] == "=" or k in self.heads or k in self.glossary]

    def halves(self, word):
        """The two parts of a joined word such as "jang-juy", when both are known."""
        best = (0, [])
        for at in range(2, len(word) - 1):
            a, b = word[:at], word[at:]
            if max(len(a), len(b)) < 3 or not self.used(a):
                continue
            stems = [v for v in self.present.get(b, ()) if len(b) > 2 and (v in self.heads or v in self.glossary)][:1]
            if self.used(b) or stems:
                score = min(self.words[a], self.words[b] + 20 * len(stems)) * (1 + min(len(a), len(b)))
                best = max(best, (score, [a, *(stems or [b])]))
        return best[1]

    def split(self, word):
        """The parts of a word that is written with half-spaces, without the endings."""
        out = []
        for part in self.parts.get(word, ()):
            if part in ("ی", "یی", "ای", "ها", "های", "هایی", "اش", "ام", "ات", "می", "همی", "نمی", "ست", "اند", "ایم", "اید", "تر", "ترین", "ان", "ش", "م", "ت", "و", "شان", "بی"):
                continue
            found = self.search(part, 1)
            out += [found[0]] if found else []
        return out

    def search(self, word, deep):
        out = []
        if word in self.glossary:
            return [word]
        verbs, full = self.verbs(word)
        verbs = [v for v in verbs if v[3] in self.heads or v[3] in self.glossary]
        if word in self.heads or word in self.names or any(self.used(n) for n in self.nouns(word)):
            verbs = [v for v in verbs if self.often(v[3])]  # "sarat" is "sar-e to", not the rare verb "saridan"
        if word not in self.heads and word not in self.names and deep:
            for small in ("ها", "های", "هاش", "هایی"):
                if word.endswith(small) and self.used(word[:-len(small)]) and len(word) - len(small) > 1:
                    return self.search(word[:-len(small)], 0)
            if not any(self.words[v[:-1]] + self.words[v] > 2 for *_, v in verbs):
                for small in JOINED:
                    rest = word[len(small):]
                    if word.startswith(small) and len(rest) > 1 and self.words[rest] > (4 if len(rest) > 2 else 40) and (f := self.search(rest, 0)):
                        return f
        exact = [word] if word in self.heads else []
        bare = [v for b, e, w, v in verbs if not b and not e and w == 2]
        whole = [v for b, e, w, v in verbs if not b and e]
        near = [v for b, e, w, v in verbs if b and whole and len(b + e) < min(len(e) for b, e, _, _ in verbs if not b and e)]  # "namand" is "mandan", not "nemudan"
        if word in self.names:
            out.append("=" + word)
        if exact:
            out += (exact + bare if word in ("مرد", "کشت", "شست") else bare + exact)
            out += [v for b, e, w, v in verbs if not b and not e and w == 1]
            if not out[0] == word or len(word) > 3:
                out += [v for b, e, w, v in verbs if not b and e and (w == 2 or e == "نده")]
            return list(dict.fromkeys(out))
        if out:
            return list(dict.fromkeys(out + bare))
        plains = [n for n in self.nouns(word) if self.used(n)] or [n for n in self.nouns(word)[:3] if len(n) > 3 and n in self.heads]
        if bare or whole:
            return list(dict.fromkeys(bare + near + whole + [n for n in plains[:1] if len(n) > 2 and word.startswith(n)]))
        if verbs:
            return list(dict.fromkeys(full + [v for *_, v in verbs][:3]))
        if deep == 2 and (parts := self.split(word)):
            return list(dict.fromkeys(parts))
        plains = [n for n in plains if self.find(n, 0)] if deep else plains
        if plains:
            plains = plains[:1] if len(plains[0]) > 2 or len(plains) == 1 else plains[:2]
            return list(dict.fromkeys(f for n in plains for f in ((self.search(n, 0) if n not in self.names else ["=" + n]) if deep else [n])))
        for s in self.spellings(word):
            if (f := self.find(s, 0) if deep else []):
                return f
        if deep:
            if deep == 2 and (f := self.halves(word)):
                return f
            for n in self.nouns(word):
                if len(n) > 2 and (f := self.find(n, deep - 1)):
                    return f
        return []


def read_glossary():
    """src/glossary.txt: "word, other spelling = meaning ; meaning". "> word" means: see that word."""
    out, same = {}, {}
    for n, line in enumerate((HERE / "src/glossary.txt").read_text().splitlines()):
        if not line.strip() or line.startswith("#"):
            continue
        words, meaning = (x.strip() for x in line.split("=", 1))
        for w in words.split("،"):
            key = plain(w)
            assert key not in out, f"glossary line {n + 1}: {w} is there twice"
            out[key] = [w.strip(), meaning]
    return out


def choose(entries):
    """The entries in the order of src/entries.txt, without those that never fit the poem."""
    groups = collections.defaultdict(list)
    for e in entries:
        groups[e[0]].append(e)
    for line in (HERE / "src/entries.txt").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            head, order = line.split("=")
            groups[head] = [groups[head][int(n) - 1] for n in order.split() if n != "0" and int(n) <= len(groups[head])]
    return [e for group in groups.values() for e in group]


def main():
    lines = [json.loads(l)["line"] for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    lines = join_broken(lines)
    entries = [e for e in map(entry, lines) if e]
    whole = [e for e in (entry(l, True) for l in lines) if e]
    (DATA / "moein.json").write_text(json.dumps(whole, ensure_ascii=False, separators=(",", ":")))
    print(f"{len(whole)} of {len(lines)} entries in moein.json")
    entries = choose(entries)
    glossary = read_glossary()
    names = {plain(w) for l in (HERE / "src/names.txt").read_text().splitlines() if "=" in l and not l.startswith("#") for w in re.split("[,،]", l.split("=")[0])}

    words, pairs, parts = collections.Counter(), collections.Counter(), {}
    for path in sorted((DATA / "book").glob("*.json")):
        for section in json.loads(path.read_text())["sections"]:
            for couplets, _ in section["rows"]:
                for c in couplets:
                    for half in c[:2]:
                        keys = [k for k in (plain(w) for w in half.split()) if k]
                        keys = [x for k in keys for x in k.split()]
                        parts.update((plain(w), [plain(p) for p in w.split("\u200c") if plain(p)]) for w in half.split() if "\u200c" in w.strip("\u200c"))
                        words.update(keys)
                        pairs.update(" ".join(p) for p in zip(keys, keys[1:]))

    finder = Finder(entries, glossary, names, words, parts)
    kept, number, forms, missing = [], {}, {}, []
    def keep(key):
        if key not in number:
            number[key] = []
            if key.startswith("="):
                number[key].append(0)
            elif key in glossary:
                kept.append([glossary[key][0], "", "", [x.strip() for x in glossary[key][1].split("؛")], 1])
                number[key].append(len(kept))
            for i in () if key in glossary else finder.heads.get(key, ()):
                kept.append(entries[i])
                number[key].append(len(kept))
                see = re.fullmatch("نگاه کنید به ([^؛،:(]+)", " ".join(entries[i][3]))
                if see and plain(see[1]) != key:  # the entry only names another one: that one follows it
                    number[key] += [n for n in keep(plain(see[1])) if n and n not in number[key]]
        return number[key]
    for word, n in words.items():
        if (found := finder.find(word)):
            forms[word] = list(dict.fromkeys(i for f in found for i in keep(f)))
        if not forms.get(word):
            forms.pop(word, None)
            missing.append((n, word))
    for pair in pairs:
        if pair in finder.heads:
            forms[pair] = keep(pair)
    for i, e in enumerate(kept, 1):  # the headwords themselves, for looking them up in the search
        forms.setdefault(plain(e[0]), [i])
    text = json.dumps({"words": kept, "forms": dict(sorted(forms.items()))}, ensure_ascii=False, separators=(",", ":"))
    (DATA / "dictionary.json").write_text(text)
    total = sum(words.values())
    lost = sum(n for n, _ in missing)
    print(f"{len(kept)} entries, {len(forms)} forms, {len(text.encode()) / 1e6:.1f} MB; unknown: {len(missing)} of {len(words)} words, {100 * lost / total:.1f}% of the text")
    if "--missing" in sys.argv:
        print("verbs without an entry:", *[k for v in finder.past.values() for k in v if k not in finder.heads and k not in glossary])
        for n, w in sorted(missing, reverse=True):
            print(n, w)


if __name__ == "__main__":
    main()
