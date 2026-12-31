// search.js — finds words in the whole poem, in Persian or English.

/** Text in the form it is compared in: no accents or vowel marks, one form of each Persian letter, no half-spaces. */
export function plain(text) {
  return text
    .normalize("NFD")
    .replace(/[\u0300-\u036f\u064b-\u065f\u0670\u0640]/g, "")
    .replace(/[آأإٱ]/g, "ا")
    .replace(/[يىئ]/g, "ی")
    .replace(/ك/g, "ک")
    .replace(/[ؤ]/g, "و")
    .replace(/[ۀ\u06d5ة]/g, "ه") // U+06D5 is what NFD makes of ۀ
    .replace(/[\u200b-\u200f]/g, "")
    .replace(/[’‘'ʼ]/g, "")
    .toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, " ")
    .trim();
}

/** Newer spellings of names, and how the old translation writes them. */
const OLD_NAMES = {
  rostam: "rustam", sohrab: "suhrab", fereydun: "faridun", fereydoun: "faridun", siavash: "siyawush", esfandiar: "asfandiyar", rudabeh: "rudaba",
  sudabeh: "sudaba", manizheh: "manizha", kavus: "kaus", khosrow: "khusrau", goshtasp: "gushtasp", lohrasp: "luhrasp", goudarz: "gudarz",
  bozorgmehr: "buzurjmihr", alexander: "sikandar", yemen: "yaman", tahmineh: "tahmina", manuchehr: "minuchihr", yazdegerd: "yazdagird",
  anushirvan: "nushirwan", hormozd: "hurmuzd", parviz: "parwiz", kay: "kai", haftvad: "haftwad", nowzar: "naudar", gordafarid: "gurdafrid",
};

/** A test for one query: whether every word of it begins a word of a text (or its older spelling does). */
export function matcher(query) {
  const wanted = plain(query).split(" ").filter(Boolean).map((w) => [` ${w}`, ...(OLD_NAMES[w] ? [` ${OLD_NAMES[w]}`] : [])]);
  const test = (...texts) => test.prepared(texts.map(prepare).join(""));
  test.prepared = (text) => wanted.length > 0 && wanted.every((forms) => forms.some((form) => text.includes(form)));
  return test;
}
const prepare = (text) => ` ${plain(text)}`;

const ready = new WeakMap(); // row: its couplets and its English lines as they are compared. Making them takes most of the time of a first search
const prepareRow = (row) => {
  if (!ready.has(row)) ready.set(row, [row[0].map(([a, b]) => prepare(a) + prepare(b)), row[1].map(prepare)]);
  return ready.get(row);
};

/** Places in one chapter where a couplet, or two English lines next to each other, holds every word. `spot`: which one of its row, as in addresses. */
export function searchChapter(chapter, query) {
  const test = matcher(query);
  const persian = /[\u0600-\u06ff]/.test(query); // each language is only looked for in its own verses
  const found = [];
  for (const section of chapter.sections) {
    section.rows.forEach((verses, row) => {
      const [couplets, lines] = verses, [fa, en] = prepareRow(verses);
      if (persian) {
        couplets.forEach(([a, b], i) => { if (test.prepared(fa[i])) found.push({ section, row, spot: i, lang: "fa", text: [a, b] }); });
        return;
      }
      const hits = en.map(test.prepared);
      lines.forEach((line, i) => {
        const next = lines[i + 1] ?? "";
        if (hits[i] || (next && !hits[i + 1] && test.prepared(en[i] + en[i + 1]))) found.push({ section, row, spot: `e${i}`, lang: "en", text: [line, next] });
      });
    });
  }
  return found;
}
