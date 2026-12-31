// dictionary.js — the meaning of the words of the poem, in Persian.
//
// data/dictionary.json, for the words of the poem: { words: [[headword, vowels, kind, [meaning, …], 1 if written for this app], …],
//                         forms: { word as in the poem: [number in words, counted from 1; 0 for a name], … } }
// data/moein.json: the complete dictionary, for the search page.
// They are made by assets/tools/text/dictionary.py, which leads every word of the poem back to its headword.
import { WORDS } from "./words.js";
import { esc } from "./html.js";
import { plain } from "./search.js";
import { loadDictionary } from "./data.js";

const key = (text) => plain(text).replaceAll(" ", "");

/** The entries for a word, and for the pairs that it makes with its neighbours: { name, words }. */
export function lookUp({ words, forms }, word, before = "", after = "") {
  const get = (k) => (Object.hasOwn(forms, k) ? forms[k] : []);
  const pairs = [[word, after], [before, word]].flatMap(([a, b]) => (a && b ? get(`${key(a)} ${key(b)}`) : []));
  const numbers = [...new Set([...get(key(word)), ...pairs])];
  return { name: numbers.includes(0), words: numbers.filter(Boolean).map((n) => words[n - 1]) };
}

let keys; // the headwords of the complete dictionary in the form they are compared in
/** Adds to `found` (from lookUp) what the complete dictionary has for a word; `more`: other headwords that begin with it. */
export function lookUpComplete(entries, query, found) {
  if (keys?.entries !== entries) keys = { entries, list: entries.map((e) => key(e[0])) };
  const wanted = key(query);
  if (!wanted) return { ...found, more: [] };
  const exact = entries.filter((_, i) => keys.list[i] === wanted);
  // the poem has some of these entries with fewer meanings: here the complete ones take their place
  const same = (a, b) => key(a[0]) === key(b[0]) && a[3].some((m) => b[3].includes(m));
  const words = found.words.map((w) => (w[4] ? w : exact.find((e) => same(w, e)) ?? w));
  const longer = entries.filter((_, i) => keys.list[i] !== wanted && keys.list[i].startsWith(wanted)).map((e) => e[0]);
  return { name: found.name, words: [...new Set([...words, ...exact])], more: [...new Set(longer)].sort((a, b) => a.length - b.length || (a < b ? -1 : 1)) };
}

/** The meanings as HTML; the interface is in the chosen language, the meanings are in Persian. */
export function meanings({ name, words }, lang) {
  const t = WORDS[lang];
  const entries = words.map(([head, vowels, kind, list]) => `<div class="entry" lang="fa" dir="rtl"><h3>${esc(head)}${vowels || kind ? ` <small>${[vowels && `(${esc(vowels)})`, esc(kind)].filter(Boolean).join(" ")}</small>` : ""}</h3>${list.length > 1 ? `<ol>${list.map((m) => `<li>${esc(m)}</li>`).join("")}</ol>` : `<p>${esc(list[0])}</p>`}</div>`).join("");
  return `${name ? `<p>${t.aName}</p>` : ""}${entries}${name || words.length ? "" : `<p>${t.noMeaning}</p>`}${words.some((w) => !w[4]) ? `<p class="from">${t.fromMoein}</p>` : ""}`;
}

const NEAR = 12; // pixels: a finger may land beside the word
/** The word of a verse at a point of the window: { word, before, after, range }, or nothing between the words. */
function wordAt(x, y) {
  const at = document.caretPositionFromPoint?.(x, y);
  const old = at ? null : document.caretRangeFromPoint?.(x, y);
  const [node, offset] = at ? [at.offsetNode, at.offset] : [old?.startContainer, old?.startOffset];
  if (node?.nodeType !== Node.TEXT_NODE || !node.parentElement.closest(".couplet, .verse")) return null;
  const words = [...node.data.matchAll(/\S+/g)];
  const i = words.findIndex((w) => offset >= w.index && offset <= w.index + w[0].length);
  if (i < 0 || !key(words[i][0])) return null;
  const range = document.createRange();
  range.setStart(node, words[i].index);
  range.setEnd(node, words[i].index + words[i][0].length);
  const box = range.getBoundingClientRect();
  if (x < box.left - NEAR || x > box.right + NEAR || y < box.top - NEAR || y > box.bottom + NEAR) return null;
  return { word: words[i][0], before: words[i - 1]?.[0], after: words[i + 1]?.[0], range };
}

/** Opens the meaning of a word of the verses in `root` when it is clicked, in the dialog `panel`. */
export function explainWordsIn(root, panel, language) {
  let asked = 0;
  const close = () => { asked++; panel.close(); globalThis.CSS?.highlights?.delete("word"); };
  root.addEventListener("click", async (event) => {
    if (!event.target.closest(".couplet, .verse") || !getSelection().isCollapsed) return;
    const found = wordAt(event.clientX, event.clientY);
    if (!found) { close(); return; }
    const mine = ++asked;
    const lang = language();
    const t = WORDS[lang];
    if (globalThis.Highlight) CSS.highlights.set("word", new Highlight(found.range));
    const word = found.word.replace(/^[^\p{L}]+|[^\p{L}\p{M}]+$/gu, "");
    let text;
    try { text = meanings(lookUp(await loadDictionary(), found.word, found.before, found.after), lang); } catch (error) { console.error(error); text = `<p>${t.failed}</p>`; }
    if (mine !== asked) return;
    panel.setAttribute("aria-label", t.meaning);
    panel.innerHTML = `<div class="word-head"><h2 lang="fa" dir="rtl">${esc(word)}</h2><a href="#/search/${encodeURIComponent(plain(word))}">${t.findWord}</a><button type="button" data-close>${t.close}</button></div><div class="word-text" tabindex="0">${text}</div>`;
    if (!panel.open) panel.show();
    const hidden = found.range.getBoundingClientRect().bottom - panel.getBoundingClientRect().top + 12;
    if (hidden > 0) scrollBy({ top: hidden, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  });
  panel.addEventListener("click", (event) => { if (event.target.closest("[data-close]")) close(); });
  addEventListener("click", (event) => { // outside the panel; in the verses the listener above decides, and marking text keeps it open
    if (panel.open && !panel.contains(event.target) && !event.target.closest(".couplet, .verse") && getSelection().isCollapsed) close();
  });
  addEventListener("keydown", (event) => { if (event.key === "Escape" && panel.open) close(); });
  return close;
}
