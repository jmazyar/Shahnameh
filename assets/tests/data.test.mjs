// Tests for web/data — the poem itself. Run with:  cd assets && npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, existsSync, statSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { WORDS, LANGUAGES } from "../../web/js/words.js";
import { NAMES, SOLAR, LUNAR } from "../../web/js/calendar.js";
import { lookUp, lookUpComplete } from "../../web/js/dictionary.js";
import { PAGES } from "../../web/js/pdf-view.js";

const web = new URL("../../web/", import.meta.url);
const read = (path) => JSON.parse(readFileSync(new URL(path, web), "utf8"));
const index = read("data/index.json");
const chapters = index.chapters.map((c) => read(`data/book/${c.id}.json`));

test("the whole book is there, in order", () => {
  assert.equal(chapters.length, 53);
  const ids = index.chapters.flatMap((c) => c.sections.map((s) => s[0]));
  assert.deepEqual(ids, [...ids].sort((a, b) => a - b));
  assert.equal(new Set(ids).size, ids.length);
  const couplets = chapters.flatMap((c) => c.sections).flatMap((s) => s.rows).reduce((n, r) => n + r[0].length, 0);
  assert.equal(couplets, 51029);
});

test("the list of sections matches the chapters", () => {
  index.chapters.forEach((c, i) => {
    assert.deepEqual(chapters[i].sections.map((s) => [s.id, s.fa, s.en, s.n]), c.sections.map((s) => s.slice(0, 4)));
    for (const s of chapters[i].sections) assert.equal(s.rows.reduce((n, r) => n + r[0].length, 0), s.n, s.en);
  });
});

test("every couplet has two Persian halves, and every row has English beside it", () => {
  for (const s of chapters.flatMap((c) => c.sections)) {
    for (const [couplets, lines] of s.rows) {
      for (const [a, b, mohl, ...rest] of couplets) assert.ok(!rest.length && [undefined, 1].includes(mohl) && [a, b].every((h) => /[\u0600-\u06ff]/.test(h)), `${s.id} ${a} / ${b}`);
      assert.ok(lines.length > 0, `section ${s.id} (${s.en}) has a row without English`);
    }
  }
});

test("each story has its sections and its painting", () => {
  const ids = new Set(index.chapters.flatMap((c) => c.sections.map((s) => s[0])));
  const starts = index.stories.map((s) => s.range[0]);
  assert.deepEqual(starts, [...starts].sort((a, b) => a - b), "the stories follow the order of the book");
  for (const s of index.stories) {
    assert.ok(ids.has(s.range[0]) && ids.has(s.range[1]) && s.range[0] <= s.range[1], s.id);
    assert.match(s.color, /^#[0-9a-f]{3,6}$/i, s.id);
    for (const size of ["", "-small"]) assert.ok(existsSync(new URL(`img/${s.id}${size}.avif`, web)), s.id);
  }
});

test("the wisdom under a story is quoted from its own verses, with its meaning in both languages", () => {
  const sections = new Map(chapters.flatMap((c) => c.sections.map((s) => [s.id, s])));
  const wisdom = read("data/wisdom.json");
  for (const [id, { section, row, spot, verse, meaning, by }] of Object.entries(wisdom)) {
    const [from, to] = index.stories.find((s) => s.id === id).range;
    assert.ok(section >= from && section <= to, id);
    const verses = sections.get(section).rows.slice(row).flatMap((r) => r[0].map(([a, b]) => `${a} / ${b}`)).join("\n");
    assert.ok(verses.includes(verse.map((c) => c.join(" / ")).join("\n")), id);
    assert.deepEqual(sections.get(section).rows[row][0][spot].slice(0, 2), verse[0], id);
    for (const lang of Object.keys(LANGUAGES)) assert.ok(meaning[lang] && (!by || by[lang]), `${id} ${lang}`);
  }
});

test("both languages have every story, chapter and word", () => {
  const letters = { en: /^[^\u0400-\u04ff\u0600-\u06ff\u4e00-\u9fff]+$/, fa: /[\u0600-\u06ff]/ };
  const english = read("data/tales/en.json");
  assert.deepEqual(Object.keys(WORDS), Object.keys(LANGUAGES));
  for (const lang of Object.keys(LANGUAGES)) {
    const tales = read(`data/tales/${lang}.json`);
    assert.deepEqual(Object.keys(tales.stories), index.stories.map((s) => s.id), lang);
    assert.deepEqual(Object.keys(tales.chapters), index.chapters.map((c) => String(c.id)), lang);
    for (const [id, tale] of Object.entries(tales.stories)) {
      assert.equal(tale.text.length, english.stories[id].text.length, `${lang} ${id}: as many paragraphs as in English`);
      for (const text of [tale.title, tale.blurb, tale.alt, ...tale.text]) assert.match(text, letters[lang], `${lang} ${id}`);
    }
    const full = read(`data/stories/${lang}.json`), fullEnglish = read("data/stories/en.json");
    assert.deepEqual(Object.keys(full), index.stories.map((s) => s.id), lang);
    for (const [id, text] of Object.entries(full)) {
      assert.equal(text.length, fullEnglish[id].length, `${lang} ${id}: as many paragraphs as in English`);
      for (const p of text) assert.match(p, letters[lang], `${lang} ${id}`);
    }
    const words = WORDS[lang];
    for (const key of Object.keys(WORDS.en)) assert.equal(typeof words[key], typeof WORDS.en[key], `${lang}: ${key}`);
  }
  for (const [kind, names] of Object.entries(NAMES)) assert.equal(names.fa.length, names.en.length, kind);
  for (const [en, fa] of [...SOLAR.map((e) => e.slice(3, 5)), ...LUNAR.map((e) => e.slice(2, 4))]) assert.ok(letters.en.test(en) && letters.fa.test(fa), en);
});

test("the Persian interface counts the solar Hijri years", () => {
  const text = readFileSync(new URL("js/words/fa.js", web), "utf8").replace("۱۹۷۳ صفحه", ""); // (the pages of the printed book)
  assert.deepEqual(text.match(/(?<![۰-۹])(۱[۴-۹]|۲۰)[۰-۹]{2}(?![۰-۹])/g)?.filter((y) => y > "۱۴۱۰") ?? [], []);
});

test("every old painting is there, with its size and a caption in both languages", () => {
  const shown = index.stories.filter((s) => s.page);
  assert.ok(shown.length > 50);
  assert.deepEqual(readdirSync(new URL("miniatures/", web)).sort(), shown.map((s) => `${s.id}.avif`).sort());
  for (const { page } of shown) assert.ok(page.length === 5 && page[1] > 0 && page[2] > 0 && /^(-|[a-z]+)$/.test(page[3]) && /^\d{4}/.test(page[4]), page.join());
  for (const lang of Object.keys(LANGUAGES)) {
    const { stories } = read(`data/tales/${lang}.json`);
    assert.deepEqual(Object.keys(stories).filter((id) => stories[id].old).sort(), shown.map((s) => s.id).sort(), lang);
  }
});

for (const lang of Object.keys(LANGUAGES)) test(`every recorded voice fits the words of its film: ${lang}`, () => {
  const films = JSON.parse(execFileSync("node", [new URL("../tools/voice/captions.mjs", import.meta.url).pathname, lang], { encoding: "utf8", maxBuffer: 1e8 }));
  const voices = read(`voice/${lang}.json`);
  const fits = (id) => voices[id]?.mark === films[id].mark && voices[id].from.length === films[id].captions.length && existsSync(new URL(`voice/${lang}/${id}.mp3`, web));
  assert.deepEqual(Object.keys(voices).filter((id) => !films[id] || !fits(id)), [], "record these again: assets/tools/voice/speak.py");
});

// They are made one by one: a story that is not in the index yet is told with the recording of its film.
for (const lang of Object.keys(LANGUAGES)) test(`every long recording fits its story: ${lang}`, () => {
  if (!existsSync(new URL(`listen/${lang}.json`, web))) return;
  const stories = read(`data/stories/${lang}.json`);
  for (const [id, { seconds, from }] of Object.entries(read(`listen/${lang}.json`))) {
    assert.equal(from.length, stories[id]?.length, `${id}: as many paragraphs as in the text`);
    assert.ok(from.every((x, i) => x >= 0 && x > (from[i - 1] ?? -1)) && from.at(-1) < seconds, id);
    const size = statSync(new URL(`listen/${lang}/${id}.mp3`, web)).size;
    assert.ok(Math.abs(size / 4000 - seconds) < 2, `${id}: ${size / 4000} s, not ${seconds} s`); // 32 kilobits a second
  }
});

test("the reading copy of the Persian films has the same sentences, with the vowels", () => {
  const films = JSON.parse(execFileSync("node", [new URL("../tools/voice/captions.mjs", import.meta.url).pathname, "fa"], { encoding: "utf8", maxBuffer: 1e8 }));
  const letters = (s) => [...s.replace(/[^\p{L}\p{N}]/gu, "")].sort();
  const other = (a, b) => { const rest = [...b]; return a.filter((x) => { const i = rest.indexOf(x); if (i >= 0) rest.splice(i, 1); return i < 0; }).length; };
  // a few words are spelled for the ear: up to four letters of a caption may differ
  const same = (a, b) => other(a, b) <= 4 && other(b, a) <= 4;
  const wrong = Object.entries(films).flatMap(([id, { captions }]) => captions.filter((c) => !c.say || !same(letters(c.say), letters(c.text))).map((c) => `${id}: ${c.text}`));
  assert.deepEqual(wrong, []);
});

test("every section has its page in the printed book, in order", () => {
  const pages = index.chapters.flatMap((c) => c.sections.map((s) => s[4]));
  assert.ok(pages.every((p, i) => p >= (pages[i - 1] ?? 1) && p <= PAGES));
});

test("known verses stand beside their translation", () => {
  const section = (id) => chapters.flatMap((c) => c.sections).find((s) => s.id === id);
  assert.match(section(1).rows[0][1][0], /Lord of both wisdom and mind/);
  assert.match(section(30).rows[0][1][0], /fifty years/);
  assert.equal(index.stories.find((s) => s.id === "yemen").range.join(), "29,32");
  // Passages that the main text lacks come from Mohl's edition: Fereydun tests his sons as a dragon; Mount Sepand.
  for (const [id, words] of [[32, /اژدها/], [78, /کوه سپند/]]) assert.ok(section(id).rows.some((r) => r[0].some(([a, b, mohl]) => mohl && words.test(`${a} ${b}`))), String(id));
});

test("the dictionary explains nearly every word of the poem", () => {
  const dictionary = read("data/dictionary.json");
  for (const numbers of Object.values(dictionary.forms)) assert.ok(numbers.length && numbers.every((n) => n >= 0 && n <= dictionary.words.length));
  for (const [head, , , list] of dictionary.words) assert.ok(head && list.length && list.every(Boolean), head);
  let all = 0, known = 0;
  for (const text of chapters.flatMap((c) => c.sections).flatMap((s) => s.rows).flatMap(([couplets]) => couplets).flatMap((c) => c.slice(0, 2)))
    for (const word of text.split(/\s+/).filter((w) => /\p{L}/u.test(w))) {
      all++;
      const found = lookUp(dictionary, word);
      if (found.name || found.words.length) known++;
    }
  assert.ok(known / all > 0.99, `${known} of ${all}`);
});

test("the dictionary knows hard words, old spellings, verbs and names", () => {
  const dictionary = read("data/dictionary.json");
  const heads = (word) => lookUp(dictionary, word).words.map((w) => w[0]);
  assert.match(lookUp(dictionary, "دژم").words[0][3].join(), /افسرده/);
  assert.equal(heads("نشنید")[0], "شنیدن");
  assert.equal(heads("بدرگاه")[0], "درگاه");
  assert.equal(heads("برافگند")[0], "افکندن");
  assert.equal(heads("نخچیر")[0], "نخجیر");
  assert.ok(lookUp(dictionary, "سیاوش").name);
  // small words: what they mean in the verse, not the letter or a rare word that looks the same
  const first = (word) => lookUp(dictionary, word).words[0][3].join("؛ ");
  for (const [word, meaning] of [["ز", /^از/], ["بزد", /زدن/], ["شما", /ضمیر/], ["سرت", /سرِ تو/], ["شود", /گشتن/], ["ره", /راه/]]) assert.match(first(word), meaning, word);
  assert.equal(heads("نماند")[0], "ماندن");
  assert.equal(heads("لبش")[0], "لب");
  assert.deepEqual(lookUp(dictionary, "constructor"), { name: false, words: [] });
});

test("the complete dictionary is there and adds to the words of the poem", () => {
  const [poem, moein] = [read("data/dictionary.json"), read("data/moein.json")];
  assert.ok(moein.length > 36000, moein.length);
  for (const [head, , , list] of moein) assert.ok(head && list.length && list.every(Boolean), head);
  const find = (word) => lookUpComplete(moein, word, lookUp(poem, word));
  assert.equal(find("تلفن").words[0][0], "تلفن"); // not in the poem
  assert.equal(lookUp(poem, "تلفن").words.length, 0);
  assert.equal(find("آب خفته").words[0][0], "آب خفته");
  assert.ok(find("کتاب").more.includes("کتابخانه") || find("کتاب").more.some((w) => w.startsWith("کتاب")));
  assert.match(find("ز").words[0][3][0], /^از/); // the meaning in the poem comes before the letter
  assert.ok(find("ز").words.length > 1);
  assert.equal(find("نشنید").words[0][0], "شنیدن"); // forms of the poem still work
  const sun = find("خورشید").words;
  assert.equal(new Set(sun.map((w) => JSON.stringify(w))).size, sun.length, "nothing twice");
  assert.deepEqual(find("ققققق"), { name: false, words: [], more: [] });
});
