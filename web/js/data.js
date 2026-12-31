// data.js — the poem and the stories.
//
// data/index.json     the chapters with their sections, and the stories with their place in the poem
// data/book/N.json    one chapter: { id, fa, en, sections: [{ id, fa, en, n, ref: [volume, page], rows }] }
// data/tales/xx.json  titles and names in one language, and the short stories that the films tell
// data/stories/xx.json  the stories in simple words, for reading
// data/wisdom.json    the couplets with advice at the end of the stories
// data/dictionary.json  the meaning of the words of the poem, in Persian (see dictionary.js)
// data/moein.json     the complete Moein dictionary, for the search page
// voice/xx.json     the recordings of the short stories in one language, for the films
// listen/xx.json    the recordings of the stories for reading: { id: { seconds, from: [when each paragraph begins, …] } }
// films/list.json     the stories that have a film (films/ID.json, see film.js)
//
// A row: [ [[half, half], …Persian couplets], ["English line", …] ]. A line starting with "\n" begins a new
// paragraph. A couplet with a third part, [half, half, 1], comes from Jules Mohl's edition.

const files = new Map();
/** A file, loaded once. */
function json(path) {
  if (!files.has(path)) {
    const loading = fetch(path).then((response) => {
      if (!response.ok) throw new Error(`${path}: ${response.status}`);
      return response.json();
    });
    loading.catch(() => files.delete(path)); // so that trying again really tries again
    files.set(path, loading);
  }
  return files.get(path);
}

let index;
/** The chapters and stories, with a lookup from section to chapter and to the stories it belongs to. */
function connect(data) {
  data.sections = data.chapters.flatMap((c) => c.sections = c.sections.map(([id, fa, en, n, page]) => ({ id, fa, en, n, page, chapter: c })));
  data.sectionAt = new Map(data.sections.map((s, i) => [s.id, i]));
  for (const story of data.stories) {
    story.sections = data.sections.filter((s) => s.id >= story.range[0] && s.id <= story.range[1]);
    story.chapter = story.sections[0].chapter;
    story.told = {}; // its recordings, see loadVoices
  }
  // The first chapter is the prologue; then myth (to Fereydun), heroes (to Dara) and history (from Alexander).
  data.ages = [data.chapters.slice(1, 7), data.chapters.slice(7, 34), data.chapters.slice(34)];
  return data;
}

/** The index in one language: every chapter, section and story has a `title`; stories also `blurb`, `alt` and `text`. */
export async function loadIndex(lang) {
  const [data, tales, films] = await Promise.all([json("data/index.json"), json(`data/tales/${lang}.json`), json("films/list.json")]);
  index ??= connect(data);
  for (const c of index.chapters) c.title = tales.chapters[c.id];
  for (const s of index.sections) s.title = lang === "fa" ? s.fa : s.en; // the headings exist in these two languages only
  for (const s of index.stories) Object.assign(s, tales.stories[s.id], { film: films.includes(s.id) });
  return index;
}

/** The stories in one language, for reading: { id: [paragraph, …] }. The shorter `text` in the index is spoken in the films. */
export const loadStories = (lang) => json(`data/stories/${lang}.json`);

/** The couplets with advice at the end of a story: { id: { section, row, verse, meaning, by } }. Not every story has them. */
export const loadWisdom = () => json("data/wisdom.json");

/** The long recordings that are on this device, with their marks (see saveTold in sw.js). */
async function onDevice() {
  try { return (await caches.has("shahnameh-told")) ? new Set((await (await caches.open("shahnameh-told")).keys()).map(({ url }) => url.slice(url.lastIndexOf("/listen/") + 1))) : new Set(); } catch { return new Set(); }
}

/** The stories that can be listened to in a language. Each gets `told[lang]`, its recording: { src, seconds, from, here: whether it is on this device }. Without one of the text for reading it is that of the film, which has no `from`. */
export async function loadVoices(lang) {
  const [long, short, { stories }, here] = await Promise.all([json(`listen/${lang}.json`).catch(() => ({})), json(`voice/${lang}.json`), loadIndex(lang), onDevice()]);
  for (const { id, told } of stories) {
    const file = `listen/${lang}/${id}.mp3`, marked = `${file}?${long[id]?.mark}`;
    if (long[id]) told[lang] = { ...long[id], src: here.has(marked) ? marked : file, here: here.has(marked) };
    else if (short[id]) told[lang] = { seconds: short[id].points.at(-1)[0], src: `voice/${lang}/${id}.mp3` };
  }
  return stories.filter((s) => s.told[lang]);
}

/** The meaning of the words of the poem (see dictionary.js). */
export const loadDictionary = () => json("data/dictionary.json");
/** The complete dictionary: [[headword, vowels, kind, [meaning, …]], …]. */
export const loadMoein = () => json("data/moein.json");

export const loadChapter = (id) => json(`data/book/${id}.json`);

/** The verses of the given sections, which may lie in several chapters. */
export async function loadSections(list) {
  const loaded = await Promise.all([...new Set(list.map((s) => s.chapter.id))].map(loadChapter));
  const byId = new Map(loaded.flatMap((c) => c.sections.map((s) => [s.id, s])));
  return list.map((s) => ({ ...byId.get(s.id), title: s.title }));
}
