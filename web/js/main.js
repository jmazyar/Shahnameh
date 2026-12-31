// main.js — starts the app: reads the address, shows the page for it, and answers clicks.
//
// Addresses:  #/  #/stories  #/story/yemen  #/story/yemen/poem  #/story/zal/film  #/book  #/read/32  #/read/32/4 (row 4)  #/read/32/4/7 (its couplet 7)  #/read/32/4/e7 (its English line 7)
//             #/search/words
//             #/calendar  #/calendar/1405-10-7  #/calendar/1405  #/pdf/40 (page 40 of the printed book)
import { WORDS } from "./words.js";
import { loadIndex, loadStories, loadWisdom, loadVoices, loadDictionary, loadMoein, loadChapter, loadSections } from "./data.js";
import { matcher, searchChapter } from "./search.js";
import { numberIn } from "./html.js";
import * as views from "./views.js";
import * as dates from "./calendar.js";
import { calendar, calendarYear, fullDate, loadNeighbours } from "./calendar-view.js";
import { pdfPage, showPdfPage, pageNumber, changeZoom, hasPrintedBook } from "./pdf-view.js";
import { filmPage, startFilm } from "./film-view.js";
import { playerIn } from "./player.js";
import { turnPagesIn } from "./swipe.js";
import { explainWordsIn, lookUp, lookUpComplete, meanings } from "./dictionary.js";

const $ = (selector) => document.querySelector(selector);
const main = $("#main");

/** Settings kept in this browser. Reading works without them, for example in a private window. */
const saved = {
  get(key) { try { return JSON.parse(localStorage.getItem(`shahnameh.${key}`)); } catch { return null; } },
  set(key, value) { try { localStorage.setItem(`shahnameh.${key}`, JSON.stringify(value)); } catch { /* not kept */ } },
};
const state = {
  lang: Object.hasOwn(WORDS, saved.get("lang")) ? saved.get("lang") : "fa",
  also: { ...saved.get("also") }, // the calendars shown beside the Persian one
  view: ["both", "en", "fa"].includes(saved.get("view")) ? saved.get("view") : "fa", // the verses in Persian, in English, or both
  only: saved.get("only") === "main" ? "main" : "all", // the stories listed
};
let turn = 0; // counts page changes, so a slow page never replaces a newer one
let shown; // the page on the screen
let installPrompt;
const player = playerIn($("#player"), saved);
const closeMeaning = explainWordsIn(main, $("#meaning"), () => state.lang);

function route() {
  const [page = "", id = "", row = "", spot = ""] = location.hash.replace(/^#\/?/, "").split("/");
  let text = id;
  try { text = decodeURIComponent(id); } catch { /* a broken address: used as it is */ }
  return { page, id: text, row, spot };
}

/** Shows the page of the current address. With keepPlace, the page stays scrolled where it is (language or view changed). */
async function show({ keepPlace = false } = {}) {
  const mine = ++turn;
  closeMeaning();
  const { page, id, row, spot } = route();
  const back = keepPlace ? null : history.state?.place; // reached again with Back or Forward, or loaded again
  const { lang, view } = state;
  const t = WORDS[lang];
  const year = page === "calendar" && dates.isValid("persian", { y: Number(id), m: 1, d: 1 }) ? Number(id) : 0;
  const showing = year ? "year" : page;
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "fa" ? "rtl" : "ltr";
  $("#skip").textContent = t.skip;
  $("#top").innerHTML = views.header({ lang, page: { story: "stories", read: "book" }[page] ?? page });
  $("#foot").innerHTML = views.footer({ lang });
  const place = keepPlace ? currentPlace() : back;
  const typed = keepPlace && $("#q")?.value;
  const waiting = setTimeout(() => { if (mine === turn && !keepPlace) main.innerHTML = views.message(t.loading); }, 250);
  let html, title = t.name, after;
  try {
    const index = await loadIndex(lang);
    if (mine !== turn) return;
    if (page === "pdf" && $("#sheet") && !keepPlace) { clearTimeout(waiting); showPdfPage(index, lang, pageNumber(id)); return; }
    if (page === "") { html = views.home({ index, lang }); after = showTold; }
    else if (page === "install") { html = views.home({ index, lang }); after = () => askToInstall(id); } // the links in the READMEs
    else if (page === "stories") { html = views.stories({ index, lang, only: state.only }); title = t.stories; }
    else if (page === "book") { html = views.book({ index, lang }); title = t.bookTitle; }
    else if (page === "calendar") { html = year ? calendarYear({ lang, year, also: state.also }) : calendar({ lang, day: chosenDay(id), also: state.also }); title = t.calendar; if (!year) after = () => loadNeighbours(chosenDay(id), document.querySelector(".month-picture")); }
    else if (page === "pdf" && hasPrintedBook()) { html = pdfPage({ index, lang, page: pageNumber(id) }); title = t.pdfTitle; after = () => showPdfPage(index, lang, pageNumber(id)); }
    else if (page === "search") { html = views.search({ lang, query: id }); title = t.searchTitle; after = () => runSearch(index, id, mine).then(() => { if (back && mine === turn && scrollY < back.y) restorePlace(back); }); }
    else if (page === "story") {
      const story = index.stories.find((s) => s.id === id);
      if (story?.film && row === "film") {
        html = filmPage({ index, story, lang, turn: views.turn });
        title = story.title;
        after = () => startFilm(story, lang);
      } else if (story) {
        const sections = row === "poem" ? await loadSections(story.sections) : null;
        const [texts, wise] = sections ? [{}, {}] : await Promise.all([loadStories(lang), loadWisdom()]);
        html = views.story({ index, story, text: texts[id], wisdom: wise[id], sections, lang, view });
        title = story.title;
      }
    } else if (page === "read") {
      const at = index.sectionAt.get(Number(id));
      if (at !== undefined) {
        const info = index.sections[at];
        const [section] = await loadSections([info]);
        const hidden = !keepPlace && (view === "fa" ? /^e\d/ : view === "en" ? /^\d/ : /^$^/).test(spot); // a verse found in the language not shown
        html = views.section({ index, at, section, lang, view: hidden ? "both" : view });
        title = info.title;
      }
    }
    html ??= views.message(t.missing);
  } catch (error) {
    console.error(error);
    html = views.message(t.failed, t.retry);
  }
  clearTimeout(waiting);
  if (mine !== turn) return;
  const focused = main.contains(document.activeElement) && document.activeElement; // in the calendar, an arrow or a day keeps the focus
  const again = focused?.dataset?.turn ? `[data-turn="${focused.dataset.turn}"]` : focused && focused.matches(".day") ? ".day[aria-current]" : null;
  main.innerHTML = html;
  document.title = title === t.name ? (page === "" || page === "install" ? t.homeTitle : t.name) : `${title} · ${t.name}`;
  if (shown !== undefined && !keepPlace) ((again && shown === showing && $(again)) || main).focus({ preventScroll: true });
  after?.();
  if ($("[data-listen]") || !$("#player").hidden) loadVoices(lang).then(() => { if (mine === turn) player.pageShown(lang); }).catch(() => {}); // asked for now, so that a click plays at once
  if (typed) $("#q").value = typed;
  const target = page === "read" && row !== "" && !keepPlace ? markVerse(document.getElementById(`s${id}-${row}`), spot) : null;
  if (place) restorePlace(place);
  else if (target) settle(() => target.scrollIntoView({ block: "center" })); else if (page !== "calendar" || shown !== showing) scrollTo(0, 0); // turning a month or year keeps the place
  shown = showing;
}

/** The day number of an address such as 1405-10-7; today when it is no date. */
function chosenDay(text) {
  const [y, m, d] = text.split("-").map(Number);
  return dates.isValid("persian", { y, m, d }) ? dates.fromPersian({ y, m, d }) : dates.today();
}

/** Answers the calendar's date converter. */
function convertDate(form) {
  const { lang } = state;
  const kind = form.kind.value;
  const date = { y: numberIn(form.year.value), m: numberIn(form.month.value), d: numberIn(form.day.value) };
  const answer = form.querySelector("#converted");
  if (!dates.isValid(kind, date)) { answer.textContent = WORDS[lang].badDate; return; }
  const day = kind === "persian" ? dates.fromPersian(date) : dates.fromGregorian(date);
  const p = dates.toPersian(day);
  const other = kind === "persian" ? fullDate("gregorian", day, dates.toGregorian(day), lang) : fullDate("persian", day, p, lang);
  answer.innerHTML = `<a href="#/calendar/${p.y}-${p.m}-${p.d}">${other}</a>`;
}

/** Marks what an address points to: a couplet or an English line of a row, or the whole row when that is not shown. */
function markVerse(row, spot) {
  if (!row) return null;
  let verse = row.querySelectorAll(".couplet")[/^\d+$/.test(spot) ? Number(spot) : -1];
  const english = row.querySelector(".english");
  if (/^e\d+$/.test(spot) && english) { // every line is one piece of text
    const lines = document.createTreeWalker(english, NodeFilter.SHOW_TEXT);
    for (let n = Number(spot.slice(1)); n >= 0 && lines.nextNode(); n--) if (n === 0) {
      verse = document.createElement("span");
      lines.currentNode.replaceWith(verse);
      verse.append(lines.currentNode);
    }
  }
  verse ??= row;
  verse.classList.add("target");
  return verse;
}

let settling = 0;
/** Moves the page, and again in the next moments: rows far away get their real height only when they come near. Stops as soon as the reader scrolls. */
function settle(move, times = 6, mine = ++settling) {
  if (mine !== settling) return;
  move();
  if (times) requestAnimationFrame(() => settle(move, times - 1, mine));
}
for (const name of ["wheel", "touchmove", "keydown"]) addEventListener(name, () => { settling++; }, { passive: true });

const TOP = 80; // the line, in pixels from the top of the window, where reading is taken to be
/** What stands at the top of the window, to find it again after the page is redrawn: a row of verses, and how far through it. */
function currentPlace() {
  const row = [...main.querySelectorAll(".row")].find((r) => r.getBoundingClientRect().bottom > TOP);
  if (!row) return { y: scrollY };
  const { top, height } = row.getBoundingClientRect();
  return { y: scrollY, id: row.id, top, part: top < TOP ? (TOP - top) / height : 0 };
}
function restorePlace(place) {
  const row = place.id && document.getElementById(place.id);
  if (!row || place.top >= innerHeight) scrollTo(0, place.y);
  else settle(() => {
    const { top, height } = row.getBoundingClientRect();
    scrollBy({ top: place.part ? top + place.part * height - TOP : top - place.top, behavior: "instant" });
  });
}
// The place is kept with the page in the browser's history, for coming back to it.
const rememberPlace = () => { try { history.replaceState({ place: currentPlace() }, ""); } catch { /* too often: the one before stays */ } };
let scrolled;
addEventListener("scroll", () => { clearTimeout(scrolled); const mine = turn; scrolled = setTimeout(() => { if (mine === turn) rememberPlace(); }, 200); }, { passive: true });

const MOST = 200; // results shown
async function runSearch(index, query, mine) {
  const t = WORDS[state.lang];
  if (!query.trim()) { $("#q").focus(); return; }
  const status = $("#status");
  status.textContent = t.searching;
  const test = matcher(query);
  const named = [
    ...index.stories.filter((s) => test(`${s.en} ${s.fa} ${s.title}`)).map((s) => ({ href: `#/story/${s.id}`, title: s.title })),
    ...index.chapters.filter((c) => test(`${c.en} ${c.fa} ${c.title}`)).map((c) => ({ href: `#/read/${c.sections[0].id}`, title: c.title })),
    ...index.sections.filter((s) => test(`${s.en} ${s.fa}`)).map((s) => ({ href: `#/read/${s.id}`, title: s.title })),
  ];
  try {
    const persian = /^[\u0600-\u06ff\u200c\s]+$/.test(query.trim());
    if (persian) {
      const [poem, moein] = await Promise.all([loadDictionary(), loadMoein()]);
      const found = lookUpComplete(moein, query, lookUp(poem, query));
      const unknown = !found.name && !found.words.length && !found.more.length && /\s/.test(query.trim()); // several words are no word to explain
      const meaning = unknown ? "" : views.meaningCard(meanings(found, state.lang), found.more, state.lang);
      if (mine !== turn) return;
      $("#explained").innerHTML = meaning; // at once, before the whole poem is searched
    }
    const all = await Promise.all(index.chapters.map((c) => loadChapter(c.id)));
    if (mine !== turn) return;
    const found = [];
    let since = performance.now();
    for (const chapter of all) {
      found.push(...searchChapter(chapter, query));
      if (found.length > MOST) break;
      if (performance.now() - since < 30) continue;
      await new Promise((go) => { setTimeout(go); }); // the page stays free to answer
      if (mine !== turn) return;
      since = performance.now();
    }
    const total = named.length + Math.min(found.length, MOST);
    status.textContent = t.found(total, found.length > MOST);
    $("#results").innerHTML = (named.length ? views.titleResults(named, state.lang) : "") + (found.length ? views.verseResults(found.slice(0, MOST).map((r) => ({ ...r, title: index.sections[index.sectionAt.get(r.section.id)].title })), state.lang) : "");
  } catch (error) {
    console.error(error);
    if (mine === turn) status.textContent = t.failed;
  }
}

document.addEventListener("click", async (event) => {
  const link = event.target.closest("a[href^='#']");
  if (link) rememberPlace();
  if (link?.hash === "#/calendar" && location.hash === "#/calendar") show(); // "Today", when the day has changed since
  const button = event.target.closest("button, #skip");
  if (!button) return;
  if (button.id === "skip") { event.preventDefault(); main.focus(); main.scrollIntoView(); return; }
  const { view, also, only, jump, zoom, listen, told } = button.dataset;
  if (told) return keepTold(told === "yes");
  if (listen) {
    const { lang } = state, all = "all" in button.dataset;
    try {
      const told = await loadVoices(lang), chosen = new Set([...document.querySelectorAll(".card")].map((card) => card.hash.split("/")[2]));
      player.listen(all && route().page === "stories" ? told.filter((s) => chosen.has(s.id)) : told, lang, { id: listen, all });
    } catch (error) { console.error(error); }
    return;
  }
  if (button.matches(".credit button")) {
    if (event.detail === 0) showCredit(button.ariaExpanded === "true" ? null : button.parentElement); // by keyboard; for mouse and finger see below
    return;
  }
  if (zoom) {
    changeZoom(Number(zoom));
    showPdfPage(await loadIndex(state.lang), state.lang, pageNumber(route().id));
  } else if (view) {
    state.view = view;
    saved.set("view", view);
    await show({ keepPlace: true });
    $(`[data-view="${view}"]`)?.focus({ preventScroll: true });
  } else if (also) {
    state.also[also] = !state.also[also];
    saved.set("also", state.also);
    await show({ keepPlace: true });
    $(`[data-also="${also}"]`)?.focus({ preventScroll: true });
  } else if (only) {
    state.only = only;
    saved.set("only", only);
    await show({ keepPlace: true });
    $(`[data-only="${only}"]`)?.focus({ preventScroll: true });
  } else if (jump) document.getElementById(jump)?.scrollIntoView();
  else if ("retry" in button.dataset) show();
  else if ("install" in button.dataset) install();
});
/** Shows the hint of one credit in the footer and hides the others; without a credit, hides them all. */
function showCredit(credit) {
  for (const button of document.querySelectorAll(".credit button")) button.setAttribute("aria-expanded", String(button.parentElement === credit));
}
const creditAt = (event) => event.target.closest?.(".credit") ?? null;
let creditTimer, mouseAt = null; // the credit under the mouse
document.addEventListener("pointerover", (event) => {
  if (event.pointerType !== "mouse") return;
  const left = mouseAt;
  mouseAt = creditAt(event);
  if (mouseAt) { clearTimeout(creditTimer); showCredit(mouseAt); }
  else if (left) creditTimer = setTimeout(showCredit, 250); // time to move from the name to its hint
});
document.addEventListener("pointerdown", (event) => { // a finger opens and closes; a mouse has opened it already
  const credit = creditAt(event);
  const open = credit?.querySelector('[aria-expanded="true"]');
  if (!credit) showCredit();
  else if (event.pointerType !== "mouse" && !event.target.closest(".tip")) showCredit(open ? null : credit);
});
document.addEventListener("focusin", (event) => { if (!creditAt(event)) showCredit(); else if (event.target.matches(":focus-visible")) showCredit(creditAt(event)); });
document.addEventListener("keydown", (event) => { if (event.key === "Escape") showCredit(); });
document.addEventListener("change", async ({ target }) => {
  if (target.id === "language") {
    state.lang = target.value;
    saved.set("lang", state.lang);
    await show({ keepPlace: true });
    $("#language").focus({ preventScroll: true });
    if (installed.matches && navigator.serviceWorker) { saveEverything(); askToKeep(); } // the voices of this language
  } else if (target.id === "pdf-chapter") location.hash = `#/pdf/${target.value}`;
});
// Without internet an old painting that was never opened is not there.
document.addEventListener("error", ({ target }) => { if (target.closest?.(".old-page")) target.closest(".old-page").hidden = true; }, true);
document.addEventListener("submit", (event) => {
  if (event.target.id === "pdf-go") { event.preventDefault(); location.hash = `#/pdf/${pageNumber(numberIn($("#pdf-number").value))}`; return; }
  if (event.target.id === "convert") { event.preventDefault(); convertDate(event.target); return; }
  if (event.target.id !== "search") return;
  event.preventDefault();
  const to = `#/search/${encodeURIComponent($("#q").value.trim())}`;
  if (location.hash === to) show();
  else location.hash = to;
});

async function install() {
  if (installPrompt) {
    const prompt = installPrompt;
    installPrompt = null; // the browser lets it be used once
    $("#install-help").close();
    prompt.prompt();
    return;
  }
  showInstallHelp(state.lang);
}
/** How to install: the steps for each device, and a button where the browser can do it. */
function showInstallHelp(lang) {
  const dialog = $("#install-help");
  Object.assign(dialog, { lang, dir: lang === "fa" ? "rtl" : "ltr", ariaLabel: WORDS[lang].helpTitle, innerHTML: views.installHelp(lang, Boolean(installPrompt)) });
  if (!dialog.open) dialog.showModal();
}
/** The address #/install, or #/install/fa for the window in Persian (as for a language the app no longer has): the first page with this window. A browser installs only after a click in the page itself. */
function askToInstall(lang) {
  history.replaceState(history.state, "", "#/"); // so that it does not open again with Back or a reload
  if (!installed.matches) showInstallHelp(lang ? (Object.hasOwn(WORDS, lang) ? lang : "fa") : "en");
}
addEventListener("beforeinstallprompt", (event) => {
  event.preventDefault();
  installPrompt = event;
  if ($("#install-help").open) showInstallHelp($("#install-help").lang); // now with the button
});
let renewed = false; // a new version of the app has arrived while this page was open
addEventListener("hashchange", () => {
  if (!/^#(\/|$)/.test(location.hash) && location.hash) return;
  if (renewed && !player.playing && !location.hash.endsWith("/film")) location.reload(); // not for a film: after a reload the browser would allow it no sound
  else show();
});

turnPagesIn(main);
history.scrollRestoration = "manual";
// The installed app does not offer to install itself. While it is being installed, the open page can become the app.
const installed = matchMedia("(display-mode: standalone)");
const markInstalled = () => document.documentElement.classList.toggle("installed", installed.matches);
installed.addEventListener("change", markInstalled);
markInstalled();
show();
// Offline use: the installed app saves everything after its first page is there, and asks the browser not to clear it.
const offline = () => navigator.serviceWorker?.register("sw.js").catch(() => {});
let kept = Boolean(navigator.serviceWorker?.controller);
navigator.serviceWorker?.addEventListener("controllerchange", () => { renewed = kept; kept = true; }); // the first time it is this same version
// An installed app often stays open for days: it looks for a new version when the reader comes back.
let day = dates.today();
document.addEventListener("visibilitychange", () => {
  if (document.hidden || day === dates.today()) return;
  day = dates.today();
  if (route().page === "calendar") show({ keepPlace: true }); // left open overnight
});
document.addEventListener("visibilitychange", () => { if (!document.hidden) navigator.serviceWorker?.getRegistration().then((r) => r?.update()).catch(() => {}); });
if (document.readyState === "complete") offline();
else addEventListener("load", offline);
/** The long recordings are large, so the installed app keeps them only when the reader wants it: { fa: true, en: false }; a language that is not there has not been asked for. */
const wantsTold = () => saved.get("told")?.[state.lang];
let full = false; // no more room on the device
async function toldNow() {
  const { lang } = state, all = (await loadVoices(lang)).map((s) => s.told[lang]).filter((x) => x.from);
  return { lang, wanted: Boolean(wantsTold()), full, all: all.length, here: all.filter((x) => x.here).length, size: Math.ceil(all.reduce((sum, x) => sum + x.seconds, 0) * 0.004 / 10) * 10 }; // 32 kilobits a second
}
/** At the end of the first page: what is kept, and a button to change it. */
async function showTold() {
  const box = $("#told");
  if (!box || !installed.matches || !navigator.serviceWorker) return;
  const now = await toldNow().catch(() => ({ all: 0 }));
  if (now.all && now.lang === state.lang) Object.assign(box, { innerHTML: views.keepTold(now), hidden: false });
}
async function askToKeep() {
  if (wantsTold() !== undefined) return;
  const now = await toldNow().catch(() => ({ all: 0 })), dialog = $("#install-help");
  if (!now.all || now.lang !== state.lang || dialog.open) return;
  Object.assign(dialog, { lang: now.lang, dir: now.lang === "fa" ? "rtl" : "ltr", ariaLabel: WORDS[now.lang].keepTitle, innerHTML: views.askToKeep(now) });
  dialog.showModal();
}
async function keepTold(yes) {
  saved.set("told", { ...saved.get("told"), [state.lang]: yes });
  full = false;
  if (!yes) (await navigator.serviceWorker.ready).active?.postMessage({ drop: state.lang });
  await saveEverything();
  await showTold();
  if (location.hash.length < 3) $("#told button")?.focus({ preventScroll: true });
}
let asking, ask;
async function saveEverything() {
  navigator.storage?.persist?.().catch(() => {});
  const registration = await navigator.serviceWorker.ready;
  ask = () => registration.active?.postMessage({ all: true, lang: state.lang, films: canLoadMuch(), told: canLoadMuch() && Boolean(wantsTold()) });
  clearInterval(asking);
  asking = setInterval(ask, 60000);
  ask();
}
/** The films and the long recordings are large: not over a phone's own connection. */
const canLoadMuch = () => !navigator.connection?.saveData && navigator.connection?.type !== "cellular";
if (navigator.serviceWorker) {
  if (installed.matches) { saveEverything(); askToKeep(); }
  addEventListener("appinstalled", saveEverything);
  navigator.serviceWorker.addEventListener("message", ({ data }) => {
    if (data?.telling) { full = Boolean(data.full); showTold(); }
    if (!data?.saved) return;
    if (data.saved === state.lang && data.told === (canLoadMuch() && Boolean(wantsTold()))) clearInterval(asking);
    else ask(); // something else has been saved meanwhile
  });
  navigator.serviceWorker.addEventListener("controllerchange", () => { if (installed.matches) saveEverything(); }); // a new version has its own files
  // What the first visit loads without the service worker is kept too, also what was still on its way when the service worker came.
  if (!navigator.serviceWorker.controller) navigator.serviceWorker.ready.then(({ active }) => {
    const base = new URL("./", location.href.split("#")[0]).href;
    active.postMessage({ keep: ["./"] });
    new PerformanceObserver((list) => {
      const files = list.getEntries().filter((r) => !r.workerStart && r.name.startsWith(base)).map((r) => r.name.slice(base.length));
      if (files.length) active.postMessage({ keep: files });
    }).observe({ type: "resource", buffered: true });
  });
}
