// views.js — makes the HTML of each page. Nothing here changes the page by itself: main.js does.
import { WORDS, LANGUAGES } from "./words.js";
import { esc, num } from "./html.js";
import { playIcon } from "./film-view.js";
import { hasPrintedBook } from "./pdf-view.js";
import { icon } from "./player.js";

const REPO = "https://github.com/jmazyar/Shahnameh";
const count = (n, lang) => `${n.toLocaleString(lang === "fa" ? "fa" : "en")} ${WORDS[lang].couplets(n)}`;
const band = '<div class="band" aria-hidden="true"></div>';

export function header({ lang, page }) {
  const t = WORDS[lang];
  const link = (to, name, text) => `<a href="${to}"${page === name ? ' aria-current="page"' : ""}>${text}</a>`;
  return `<a class="brand" href="#/"><img src="icons/mark-96.png" alt="" width="44" height="44"><strong>${t.name}</strong></a>
<nav aria-label="${t.name}">${link("#/stories", "stories", t.stories)}${link("#/book", "book", t.book)}${hasPrintedBook() ? link("#/pdf", "pdf", t.pdf) : ""}${link("#/calendar", "calendar", t.calendar)}${link("#/search", "search", t.search)}</nav>
<select id="language" aria-label="${t.language}">${Object.entries(LANGUAGES).map(([id, name]) => `<option value="${id}" lang="${id}"${id === lang ? " selected" : ""}>${name}</option>`).join("")}</select>`;
}

/** A credit whose details show when it is pointed at or clicked. */
const credit = (id, name, details) => `<span class="credit"><button type="button" aria-expanded="false" aria-describedby="${id}">${name}</button><span class="tip" id="${id}" role="tooltip">${details}</span></span>`;

export function footer({ lang }) {
  const t = WORDS[lang];
  return `<span>${t.by}</span>${credit("by-fa", t.persianText, `${t.persianBy} <a href="https://ganjoor.net/ferdousi/shahname">Ganjoor</a>, <a href="https://fa.wikisource.org/wiki/شاهنامه_(تصحیح_ژول_مل)">Wikisource</a> (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>)`)}${credit("by-en", t.englishText, t.englishBy)}${credit("by-dictionary", t.dictionary, t.dictionaryBy)}${credit("by-old", t.oldPaintings, `${t.oldBy} <a href="https://www.metmuseum.org/hubs/open-access">${t.met}</a>, <a href="https://www.clevelandart.org/open-access">${t.cleveland}</a> (<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>)`)}${credit("by-simple", t.simpleText, t.simpleBy)}<a href="${REPO}">GitHub</a><a href="https://github.com/sponsors/jmazyar">${t.sponsor}</a>`;
}

/** The button that tells a story aloud, or all stories from this one (see player.js, which also changes it). */
const listen = (id, lang, all) => `<button type="button" class="button ${all ? "red-line" : "red"} listen" data-listen="${id}" data-label="${WORDS[lang][all ? "listenAll" : "listen"]}"${all ? " data-all" : ""}><span>${icon("play")} ${WORDS[lang][all ? "listenAll" : "listen"]}</span></button>`;

/** A story with its painting. */
function storyCard(story) {
  return `<a class="card" href="#/story/${story.id}"><span class="card-picture"><img src="img/${story.id}-small.avif" alt="" width="440" height="616" loading="lazy">${story.film ? `<span class="has-film">${playIcon}</span>` : ""}</span>
<strong>${esc(story.title)}</strong><span>${esc(story.blurb)}</span></a>`;
}
/** The famous stories on the home page; the Stories page has all of them. */
const FAMOUS = ["jamshid", "zahhak", "kaveh", "zal", "rudabeh", "seven-labours", "sohrab", "siavash-fire", "bizhan", "esfandiar", "shaghad", "shirin"];

export function home({ index, lang }) {
  const t = WORDS[lang];
  const story = (id) => index.stories.find((s) => s.id === id);
  return `<section class="hero"><img src="img/hero.avif" alt="${esc(t.heroAlt)}" width="2200" height="949">
<div class="hero-text"><h1>${t.title}</h1><p>${t.sub}</p><div class="buttons">
<a class="button gold" href="#/stories">${t.start}</a><button type="button" class="button line-button" data-install>${t.install}</button></div></div></section>${band}
<section class="invocation"><p class="verse" dir="rtl" lang="fa"><span>به نام خداوند جان و خرد</span><span>کزین برتر اندیشه بر نگذرد</span></p>${t.invocation ? `<p class="old">${t.invocation}</p>` : ""}</section>
<section class="paper"><h2>${t.famous}</h2><div class="cards">${FAMOUS.map((id) => storyCard(story(id))).join("")}</div>
<p class="after"><a class="button red" href="#/stories">${t.allStories} (${num(index.stories.length, lang)})</a> ${listen(index.stories[0].id, lang, true)} <a class="button red-line" href="#/book">${t.bookTitle}</a></p></section>
<section class="green"><h2>${t.ages}</h2><div class="ages">${index.ages.map((list, i) => `<div><h3>${t.age[i]}</h3><ul>${list.map((c) => `<li><a href="#/read/${c.sections[0].id}">${esc(c.title)}</a></li>`).join("")}</ul></div>`).join("")}</div></section>${band}
<section class="offline"><div><h2>${t.offTitle}</h2><p>${t.offText}</p></div><div class="buttons"><button type="button" class="button gold" data-install>${t.install}</button></div></section><section class="offline" id="told" hidden></section>`;
}

/** The main stories: with these alone one can follow the poem from beginning to end. */
const MAIN = new Set([...FAMOUS, "book-begins", "keyumars", "hushang", "iraj", "manuchehr", "rostam-born", "rakhsh", "kay-qobad", "sudabeh", "siavash-birth", "siavash-turan", "khosrow-child", "forud", "hamavan", "ashkabus", "twelve", "shideh", "afrasiab-end", "khosrow-snow", "katayun", "esfandiar-labours",
  "darab", "dara", "alexander-wonders", "ardashir", "shapur-rome", "bahram-crown", "bahram-dragon", "mazdak", "bozorgmehr", "chess", "bahram-chubin", "khosrow-fall", "rostam-farrokhzad", "yazdegerd"]);

/** All stories by age; the one about the prologue stands before the age of myth. */
export function stories({ index, lang, only }) {
  const t = WORDS[lang];
  const main = index.stories.filter((s) => MAIN.has(s.id)), list = only === "main" ? main : index.stories;
  const b = (id, text, n) => `<button type="button" data-only="${id}" aria-pressed="${id === only}">${text} (${num(n, lang)})</button>`;
  return `<section class="paper full"><h1>${t.stories}</h1><p class="filter"><span class="seg">${b("all", t.allStories, index.stories.length)}${b("main", t.mainStories, main.length)}</span> ${listen(list[0].id, lang, true)}</p>${index.ages.map((chapters, i) => `<h2>${t.age[i]}</h2><div class="cards small">${list.filter((s) => chapters.includes(s.chapter) || (!i && s.chapter === index.chapters[0])).map((s) => storyCard(s)).join("")}</div>`).join("")}</section>`;
}

export function book({ index, lang }) {
  const t = WORDS[lang];
  const total = (c) => c.sections.reduce((sum, s) => sum + s.n, 0);
  return `<section class="paper full"><h1>${t.bookTitle}</h1><p class="intro">${t.bookText}</p><div>
${index.chapters.map((c) => {
    const mine = index.stories.filter((s) => s.sections.some((x) => x.chapter === c));
    return `<div class="chapter" id="chapter-${c.id}"><div><h2><a href="#/read/${c.sections[0].id}">${num(c.id, lang)}. ${esc(c.title)}</a></h2>
<details><summary>${num(c.sections.length, lang)} ${t.parts(c.sections.length)}, ${count(total(c), lang)}</summary><ol>${c.sections.map((s) => `<li><a href="#/read/${s.id}">${esc(s.title)}</a></li>`).join("")}</ol></details>${hasPrintedBook() ? `<a class="to-pdf" href="#/pdf/${c.sections[0].page}">${t.openPdf}</a>` : ""}</div>
<div class="chapter-stories">${mine.map((s) => `<a class="mini" href="#/story/${s.id}"><img src="img/${s.id}-small.avif" alt="" width="60" height="84" loading="lazy"><span><strong>${esc(s.title)}</strong><span>${esc(s.blurb)}</span></span></a>`).join("")}</div></div>`;
  }).join("")}</div></section>`;
}

/** The verses of one section: rows of Persian couplets with their English lines beside them. */
export function verses(section, { lang, view }) {
  const t = WORDS[lang];
  return section.rows.map(([couplets, lines], i) => {
    const persian = couplets.length
      ? couplets.map(([a, b, mohl]) => `<p class="couplet${mohl ? " mohl" : ""}"><span>${esc(a)}</span> <span>${esc(b)}</span></p>`).join("")
      : `<p class="note" lang="${lang}" dir="auto">${t.onlyEnglish}</p>`;
    const paragraphs = lines.join("<br>").split("<br>\n").map((p) => p.split("<br>").map((l) => esc(l.trim())).join("<br>"));
    return `<div class="row" id="s${section.id}-${i}">${view === "en" ? "" : `<div class="persian" dir="rtl" lang="fa">${persian}</div>`}${view === "fa" ? "" : `<div class="english" dir="ltr" lang="en">${paragraphs.map((p) => `<p>${p}</p>`).join("")}</div>`}</div>`;
  }).join("");
}

/** Says that the words of the verses can be opened (see dictionary.js). */
const wordHint = (lang, view) => (view === "en" ? "" : `<p class="word-hint">${WORDS[lang].wordHint}</p>`);

function viewSwitch(lang, view) {
  const t = WORDS[lang];
  const b = (id, text, l = "") => `<button type="button" data-view="${id}"${l} aria-pressed="${view === id}">${text}</button>`;
  return `<div class="seg" role="group" aria-label="${t.show}">${b("both", t.both)}${b("en", t.english, ' lang="en"')}${b("fa", t.persian, ' lang="fa"')}</div>`;
}

const heading = (item, view, level) => {
  const en = `<span class="t-en" lang="en" dir="ltr">${esc(item.en)}</span>`;
  const fa = `<span class="t-fa" lang="fa" dir="rtl">${esc(item.fa)}</span>`;
  return `<h${level}>${view === "both" ? en + fa : view === "en" ? en : fa}</h${level}>`;
};

/** The credit of the translation, with the volume and page of a section. */
function source(section, lang) {
  const t = WORDS[lang];
  const [vol, page] = section.ref ?? [];
  return [t.translation, vol && t.vol(num(vol, lang)), vol && page && t.page(num(page, lang))].filter(Boolean).join(lang === "fa" ? "، " : ", ");
}

/** What stands under the verses: where they come from. */
const sources = (sections, lang, view) => `${view !== "en" && sections.some((s) => s.rows.some((r) => r[0].some((c) => c[2]))) ? `<p class="source mohl">${WORDS[lang].fromMohl}</p>` : ""}${view === "fa" ? "" : `<p class="source">${source(sections[0], lang)}. ${WORDS[lang].spelling}</p>`}`;

/** The links to the previous and the next page. Swiping follows them too (see swipe.js). */
export const turn = ({ before, after, prev, next, href }) => `<nav class="turn">${before ? `<a class="button red-line" data-turn="prev" href="${href(before)}"><small>${prev}</small>${esc(before.title)}</a>` : "<span></span>"}${after ? `<a class="button red" data-turn="next" href="${href(after)}"><small>${next}</small>${esc(after.title)}</a>` : ""}</nav>`;

/** A couplet or two with advice, at the end of a story, and what they mean. */
function wisdomBox({ section, row, spot, verse, meaning, by }, lang) {
  const t = WORDS[lang];
  return `<section class="wisdom" aria-labelledby="wisdom"><h2 id="wisdom">${t.wisdom}</h2>
<div class="persian" dir="rtl" lang="fa">${verse.map(([a, b]) => `<p class="couplet"><span>${esc(a)}</span> <span>${esc(b)}</span></p>`).join("")}</div>
<p>${esc(meaning[lang])}</p><p class="said">${by ? `<span>${esc(by[lang])}</span>` : ""}<a href="#/read/${section}/${row}/${spot}">${t.wisdomPlace}</a></p></section>`;
}

/** A page of an old handwritten book that shows the story. The picture leads to the museum, where it can be seen larger. */
function oldPage({ id, old, page: [number, width, height, place, years] }, lang) {
  const t = WORDS[lang];
  const cleveland = number.includes("."); // the numbers of that museum have points, those of the Metropolitan Museum have none
  const museum = (html) => `<a href="${cleveland ? "https://www.clevelandart.org/art/" : "https://www.metmuseum.org/art/collection/search/"}${number}">${html}</a>`;
  const time = years.replace(/\d+/g, (year) => num(year - (lang === "fa" ? 621 : 0), lang)); // Persian readers count the solar Hijri years
  return `<figure class="old-page"><h2>${t.oldPainting}</h2>${museum(`<img src="miniatures/${id}.avif" alt="${esc(old)}" width="${width}" height="${height}" loading="lazy">`)}
<figcaption>${esc(old)}<small>${t.oldFrom(place, time)} ${museum(cleveland ? t.cleveland : t.met)}</small></figcaption></figure>`;
}

/** A story: in simple words, or (with `sections`) as the verses of the poem. */
export function story({ index, story: s, text, wisdom, sections, lang, view }) {
  const t = WORDS[lang];
  const at = index.stories.indexOf(s);
  const end = sections ? "/poem" : "";
  const choice = (to, text, on) => `<a href="#/story/${s.id}${to}"${on ? ' aria-current="true"' : ""}>${text}</a>`;
  const simple = () => `<h1><span>${esc(s.title)}</span>${lang === "fa" ? "" : `<span class="t-fa" lang="fa" dir="rtl">${esc(s.fa)}</span>`}</h1>
${s.film ? `<p class="buttons"><a class="button gold watch" href="#/story/${s.id}/film">${playIcon} ${t.watch}</a> ${listen(s.id, lang)}</p>` : ""}<div class="tale" data-tale="${s.id}">${text.map((p) => `<p>${esc(p)}</p>`).join("")}</div>${s.old ? oldPage(s, lang) : ""}${wisdom ? wisdomBox(wisdom, lang) : ""}
<p class="buttons"><a class="button red" href="#/story/${s.id}/poem">${t.readPoem}</a></p><p class="source">${t.simpleNote}</p>`;
  const poem = () => `${heading({ en: s.en, fa: s.fa }, view, 1)}<p class="blurb">${esc(s.blurb)}</p>
${sections.length > 2 ? `<details class="inside"><summary>${t.inThisStory}: ${num(sections.length, lang)} ${t.parts(sections.length)}</summary><ol>${sections.map((x) => `<li><button type="button" data-jump="s${x.id}">${esc(x.title)}</button></li>`).join("")}</ol></details>` : ""}
${wordHint(lang, view)}${sections.map((x) => `<section id="s${x.id}">${sections.length > 1 ? heading(x, view, 2) : ""}${verses(x, { lang, view })}</section>`).join("")}
${sources(sections, lang, view)}`;
  return `<div class="reader" style="--ground:${s.color}">
<img class="painting" src="img/${s.id}.avif" alt="${esc(s.alt)}" width="1000" height="1400">
<article><div class="tools"><nav class="seg" aria-label="${t.how}">${s.film ? choice("/film", t.film, false) : ""}${choice("", t.simple, !sections)}${choice("/poem", t.poem, sections)}</nav>${sections ? viewSwitch(lang, view) : ""}<a href="#/read/${s.sections[0].id}">${t.inBook}</a></div>
${sections ? poem() : simple()}
${turn({ before: index.stories[at - 1], after: index.stories[at + 1], prev: t.prevStory, next: t.nextStory, href: (x) => `#/story/${x.id}${end}` })}<p class="swipe-hint">${t.swipe}</p>
</article></div>`;
}

export function section({ index, at, section: s, lang, view }) {
  const t = WORDS[lang];
  const info = index.sections[at];
  const mine = index.stories.filter((x) => x.sections.includes(info));
  const c = info.chapter;
  return `<div class="reader in-book" style="--ground:#1a3277">
<aside><h2><a href="#/book">${t.contents}</a></h2><h3>${num(c.id, lang)}. ${esc(c.title)}</h3><ol>${c.sections.map((x) => `<li><a href="#/read/${x.id}"${x === info ? ' aria-current="page"' : ""}>${esc(x.title)}</a></li>`).join("")}</ol></aside>
<article><div class="tools">${viewSwitch(lang, view)}<a class="only-small" href="#/book">${t.contents}</a>${hasPrintedBook() ? `<a href="#/pdf/${info.page}">${t.openPdf}</a>` : ""}</div>
<p class="where">${num(c.id, lang)}. ${esc(c.title)}</p>${heading(s, view, 1)}
${mine.map((x) => `<a class="belongs" href="#/story/${x.id}"><img src="img/${x.id}-small.avif" alt="" width="60" height="84"><span>${t.partOf}<strong>${esc(x.title)}</strong></span></a>`).join("")}
${wordHint(lang, view)}<section id="s${s.id}">${verses(s, { lang, view })}</section>
${sources([s], lang, view)}
${turn({ before: index.sections[at - 1], after: index.sections[at + 1], prev: t.prev, next: t.next, href: (x) => `#/read/${x.id}` })}<p class="swipe-hint">${t.swipe}</p>
</article></div>`;
}

const EXAMPLES = ["خرد", "نخجیر", "دژم", "کمند", "فرزانه"]; // words of the poem to try in the dictionary
export function search({ lang, query }) {
  const t = WORDS[lang];
  const [about, ...lines] = t.aboutMoein; // open until something is searched
  return `<section class="paper full"><h1>${t.searchTitle}</h1><form id="search" role="search"><label for="q">${t.searchLabel}</label><div class="search-row"><input id="q" type="search" dir="auto" autocomplete="off" value="${esc(query)}"><button class="button red">${t.searchGo}</button></div></form><div id="explained"></div><p id="status" role="status"></p><div id="results"></div>
<details class="about-moein"${query ? "" : " open"}><summary><h2>${about}</h2></summary>${lines.map((x) => `<p>${x}</p>`).join("")}
<p>${t.moeinTry} ${EXAMPLES.map((w) => `<a lang="fa" href="#/search/${encodeURIComponent(w)}">${w}</a>`).join(" ")}</p></details></section>`;
}

export function titleResults(items, lang) {
  return `<h2>${WORDS[lang].titles}</h2><ul class="found">${items.map((i) => `<li><a href="${i.href}">${esc(i.title)}</a></li>`).join("")}</ul>`;
}
export function verseResults(items, lang) {
  return `<h2>${WORDS[lang].verses}</h2><ul class="found">${items.map((r) => `<li><a href="#/read/${r.section.id}/${r.row}/${r.spot}"><span class="${r.lang === "fa" ? "hit-fa" : "hit-en"}" lang="${r.lang}" dir="${r.lang === "fa" ? "rtl" : "ltr"}">${r.text.filter(Boolean).map((x) => esc(x.trim())).join(r.lang === "fa" ? " <i></i> " : "<br>")}</span><small>${esc(r.title)}</small></a></li>`).join("")}</ul>`;
}
const MOST_MORE = 60; // headwords listed under a meaning
/** What the dictionary says, in the search; `more`: other headwords that begin with the same letters. */
export const meaningCard = (text, more, lang) => `<section class="meaning"><h2>${WORDS[lang].meaning}</h2>${text}${more.length ? `<details class="more-words"${text.includes("entry") ? "" : " open"}><summary>${WORDS[lang].moreWords(num(more.length, lang))}</summary><p lang="fa" dir="rtl">${more.slice(0, MOST_MORE).map((w) => `<a href="#/search/${encodeURIComponent(w)}">${esc(w)}</a>`).join(" ")}</p></details>` : ""}</section>`;
export const message = (text, retry) => `<section class="paper full"><p>${text}</p>${retry ? `<button type="button" class="button red" data-retry>${retry}</button>` : ""}</section>`;
/** In the installed app: whether the long recordings are kept on this device. `wanted`: what the reader has chosen; of `all` recordings, `here` are on the device; `size` in MB. */
export function keepTold({ lang, wanted, here, all, size, full }) {
  const t = WORDS[lang], text = !wanted ? t.keepAsk(num(size, lang)) : full ? t.keepFull : here < all ? t.keeping(num(here, lang), num(all, lang)) : t.keptAll;
  return `<div><h2>${t.keepTitle}</h2><p role="status">${text}</p></div><div class="buttons"><button type="button" class="button ${wanted ? "line-button" : "gold"}" data-told="${wanted ? "no" : "yes"}">${wanted ? t.keepDrop : t.keepYes}</button></div>`;
}
/** The same question in a window, once for each language. */
export function askToKeep({ lang, size }) {
  const t = WORDS[lang];
  return `<h2>${t.keepTitle}</h2><p>${t.keepAsk(num(size, lang))}</p><p>${t.keepLater}</p><form method="dialog" class="buttons"><button class="button red" data-told="yes">${t.keepYes}</button><button class="button red-line" data-told="no">${t.keepNo}</button></form>`;
}
/** How to install the app; `ready`: the browser can do it itself, with one button. */
export function installHelp(lang, ready) {
  const t = WORDS[lang];
  return `<h2>${t.helpTitle}</h2><ul>${t.help.map((x) => `<li>${x}</li>`).join("")}</ul><form method="dialog" class="buttons">${ready ? `<button type="button" class="button red" data-install>${t.install}</button>` : ""}<button class="button ${ready ? "red-line" : "red"}">${t.close}</button></form>`;
}
