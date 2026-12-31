// sw.js — the service worker: lets the app open without internet (offline mode).
//
// The website keeps only what has been opened, and asks the network first. The installed app saves everything (the page asks
// for it, see "save" below): then its saved copy comes first, so it opens at once, with or without internet.
// The Publish workflow replaces "dev" with the short name of the commit.
const VERSION = "dev";
const CACHE = `shahnameh-${VERSION}`;
const FILMS = "shahnameh-films"; // kept from version to version
const TOLD = "shahnameh-told"; // the long recordings, when the reader wants them on the device; kept too, see data.js
/** Whether a cache is an older version of this app. Other apps on the same address (such as jmazyar.github.io) keep theirs in the same place. */
const isOlder = (name) => name.startsWith("shahnameh-") && ![CACHE, FILMS, TOLD].includes(name);

const FILES = [
  "./",
  "index.html",
  "manifest.webmanifest",
  "css/style.css",
  "css/fonts.css",
  "js/main.js",
  "js/views.js",
  "js/words.js",
  "js/words/en.js",
  "js/words/fa.js",
  "js/html.js",
  "js/calendar.js",
  "js/player.js",
  "js/calendar-view.js",
  "js/data.js",
  "js/swipe.js",
  "js/film.js",
  "js/film-view.js",
  "js/pdf-view.js",
  "js/search.js",
  "js/dictionary.js",
  "icons/mark-96.png",
  "icons/icon-192.png",
  "icons/icon-512.png",
  "icons/maskable-512.png",
  "img/hero.avif",
  "img/band.svg",
  "img/paper.avif",
  "fonts/alegreya-400-latin.woff2",
  "fonts/alegreya-400i-latin.woff2",
  "fonts/alegreyasans-400-latin.woff2",
  "fonts/alegreyasans-700-latin.woff2",
  "fonts/notonastaliqurdu-400-arabic.woff2",
  "fonts/vazirmatn-400-arabic.woff2",
  "films/list.json",
  "films/border.avif",
  "data/index.json",
  "data/wisdom.json",
  "data/dictionary.json",
  "data/moein.json",
  "data/stories/en.json",
  "data/stories/fa.json",
  "data/tales/en.json",
  "data/tales/fa.json",
];
// A painting for each story, in two sizes, and the 53 chapters of the poem.
const STORIES = [
  "book-begins", "keyumars", "hushang", "tahmuras", "jamshid", "zahhak", "kaveh", "yemen", "iraj", "manuchehr", "zal", "rudabeh",
  "rostam-born", "nowzar", "rakhsh", "kay-qobad", "mazandaran", "seven-labours", "mazandaran-war", "sudabeh", "flying-throne", "seven-heroes",
  "sohrab", "gordafarid", "siavash-birth", "siavash-fire", "siavash-peace", "siavash-turan", "khosrow-child",
  "bahman-castle", "forud", "bahram-whip", "hamavan", "ashkabus", "kamus", "puladvand", "akvan", "bizhan", "houman",
  "twelve", "shideh", "afrasiab-end", "khosrow-snow", "katayun", "zarir", "esfandiar-chains", "esfandiar-labours",
  "esfandiar", "shaghad", "bahman-revenge", "darab", "alexander-birth", "dara", "kayd", "foor",
  "alexander-qaydafeh", "alexander-wonders", "ardashir", "haftvad", "shapur-birth", "shapur-child", "shapur-rome",
  "mani", "azadeh", "yazdegerd-spring", "bahram-crown", "lonbak", "cobbler", "ruzbeh", "miller", "jamshid-treasure", "arezu",
  "farshidvard", "milk", "bahram-khaqan", "bahram-dragon", "luri", "piruz", "qobad", "mazdak", "anushirvan", "nushzad", "bozorgmehr",
  "mahbod", "khaqan-daughter", "chess", "gav-talhand", "kalila", "locked-box", "shoemaker", "hormozd", "bahram-chubin", "khosrow-hormozd",
  "bandui", "khosrow-rome", "ferdowsi-son", "bahram-end", "gordieh", "shirin", "barbad", "ctesiphon",
  "khosrow-fall", "shirin-end", "queens", "rostam-farrokhzad", "yazdegerd",
];
// The calendar: its twelve months and four seasons.
FILES.push(...Array.from({ length: 12 }, (_, i) => [`img/months/${i + 1}.avif`, `img/months/${i + 1}-small.avif`]).flat(), ...["spring", "summer", "autumn", "winter"].map((n) => `img/months/${n}.avif`));
// The films (films/ID.json and its pictures), their voices and the old paintings are large. They are saved after all others (saveFilms), or once they have been seen. The long recordings (listen/) are saved only when the reader has said so (saveTold).
FILES.push(...STORIES.flatMap((n) => [`img/${n}.avif`, `img/${n}-small.avif`]));
FILES.push(...Array.from({ length: 53 }, (_, i) => `data/book/${i + 1}.json`));

// On a very slow connection, the saved copy is used after this long instead of waiting on.
const NETWORK_WAIT_MS = 3000;
/** The mark in the cache of a version when all its FILES are saved. */
const COMPLETE = "complete";

self.addEventListener("install", (event) => {
  event.waitUntil(wasComplete().then((all) => (all ? saveAll() : saveSame())));
  self.skipWaiting();
});

/** Whether an older version had saved everything: then the new one does so too, before it takes over. */
async function wasComplete() {
  for (const name of (await caches.keys()).filter(isOlder)) {
    const old = await caches.open(name);
    if ((await old.match(COMPLETE)) || (await old.keys()).length >= 300) return true; // versions before this mark saved everything
  }
  return false;
}

// The installed app asks for everything each time it starts, and again and again until the answer comes: a browser stops a service worker that works for long.
let saving;
self.addEventListener("message", (event) => {
  const { all, keep, lang, films, told = false, drop } = event.data ?? {};
  if (drop) { dropped.add(drop); event.waitUntil(dropTold(drop)); }
  if (keep) event.waitUntil(save(FILES.filter((file) => keep.includes(file)))); // the first visit began before this service worker was there
  if (!all) return;
  if (told) dropped.delete(lang);
  // The answer is what is saved. While something else is being saved, the page has to ask again.
  saving ??= saveAll().then(() => (films ? saveFilms(lang) : undefined)).then(() => (told ? saveTold(lang) : undefined)).then(() => ({ saved: lang, told }), (error) => console.warn(error)).finally(() => { saving = undefined; });
  event.waitUntil(saving.then((done) => { if (done) event.source?.postMessage(done); }));
});

/** Saves the films, the voices of one language and the old paintings, one after the other. Copies that are still the same are kept. */
async function saveFilms(lang) {
  const cache = await caches.open(CACHE), films = await caches.open(FILMS), mark = `films-${lang}`;
  if (await cache.match(mark)) return;
  const sums = await (await fetch("files.json", { cache: "reload" })).json();
  const wanted = Object.keys(sums).filter((f) => !FILES.includes(f) && (/^(films|miniatures)\//.test(f) || f === `voice/${lang}.json` || f.startsWith(`voice/${lang}/`)));
  for (const file of wanted) {
    const copy = await films.match(file);
    if (copy && (await sha1(copy)) === sums[file]) continue;
    await films.add(new Request(file, { cache: "no-cache" }));
  }
  await cache.put(mark, new Response("yes"));
  await cache.put("films", new Response("yes"));
}

/** Saves the long recordings of one language, each under an address with its mark, so that one that was made anew is loaded again. */
const dropped = new Set(); // the languages whose recordings the reader does not want any more
async function saveTold(lang) {
  const list = `listen/${lang}.json`, response = await fetch(list, { cache: "no-cache" });
  if (!response.ok) return;
  await (await caches.open(CACHE)).put(list, response.clone());
  const cache = await caches.open(TOLD), wanted = Object.entries(await response.json()).map(([id, { mark }]) => `listen/${lang}/${id}.mp3?${mark}`);
  for (const request of await cache.keys()) if (request.url.includes(`/listen/${lang}/`) && !wanted.some((file) => request.url.endsWith(file))) await cache.delete(request);
  const say = async (news) => { for (const page of await self.clients.matchAll()) page.postMessage({ telling: lang, ...news }); };
  for (const file of wanted) {
    if (dropped.has(lang)) return dropTold(lang);
    if (await cache.match(file)) continue;
    try { await cache.add(new Request(file, { cache: "no-store" })); } catch (error) {
      if (error.name !== "QuotaExceededError") throw error;
      return say({ full: true });
    }
    await say();
  }
}
async function dropTold(lang) {
  const cache = await caches.open(TOLD);
  for (const request of await cache.keys()) if (request.url.includes(`/listen/${lang}/`)) await cache.delete(request);
}

/** Saves these files of this version, and gives back what went wrong. What is there already, from an attempt that failed or unchanged from an older version, is not loaded again. */
async function save(files) {
  const cache = await caches.open(CACHE);
  const older = await Promise.all((await caches.keys()).filter(isOlder).map((k) => caches.open(k)));
  // The SHA-1 sum of every file, written by the Publish workflow. Without it everything is loaded.
  const sums = await fetch("files.json", { cache: "reload" }).then((r) => (r.ok ? r.json() : {})).catch(() => ({}));
  const done = await Promise.allSettled(files.map(async (file) => {
    const sum = sums[file === "./" ? "index.html" : file], here = await cache.match(file);
    if (here && (!sum || (await sha1(here)) === sum)) return;
    if (sum) {
      for (const old of older) {
        const copy = await old.match(file);
        if (copy && (await sha1(copy.clone())) === sum) return cache.put(file, copy);
      }
    }
    await cache.add(new Request(file, { cache: "no-cache" })); // always asks the server; what the page has just loaded is only confirmed
  }));
  return done.filter((x) => x.status === "rejected").map((x) => x.reason);
}
async function saveAll() {
  const cache = await caches.open(CACHE);
  if (await cache.match(COMPLETE)) return;
  const [failed] = await save(FILES);
  if (failed) throw failed; // the next attempt goes on from here
  await cache.put(COMPLETE, new Response("yes"));
}
/** On the website: what an older version kept is kept in this one too, with all scripts, before the older one goes. */
async function saveSame() {
  const older = await Promise.all((await caches.keys()).filter(isOlder).map((k) => caches.open(k)));
  const had = await Promise.all(FILES.map(async (file) => (await Promise.all(older.map((c) => c.match(file)))).some(Boolean)));
  if (had.includes(true)) await save(FILES.filter((file, i) => had[i] || file === "./" || /\.(js|css)$/.test(file)));
}
const sha1 = async (response) => [...new Uint8Array(await crypto.subtle.digest("SHA-1", await response.arrayBuffer()))].map((b) => b.toString(16).padStart(2, "0")).join("");

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all([...keys.filter(isOlder).map((k) => caches.delete(k)), forgetVoices()]))
  );
  self.clients.claim();
});

/** Voices of languages that the app once had leave the room they took. */
async function forgetVoices() {
  const films = await caches.open(FILMS);
  for (const request of await films.keys()) if (/\/voice\/(?!en|fa)/.test(request.url)) await films.delete(request);
}

self.addEventListener("fetch", (event) => {
  const { origin, pathname, search } = new URL(event.request.url);
  if (event.request.method !== "GET" || origin !== location.origin) return;
  if (/\/(pdf|lib)\//.test(pathname)) return; // the printed book is on the website only
  if (/\/listen\/.*\.mp3$/.test(pathname)) { // the long recordings are large: the browser itself plays them from the network, part by part. The page asks with a mark for those on the device
    if (search) event.respondWith(caches.open(TOLD).then((cache) => cache.match(event.request.url)).then((whole) => (whole ? part(whole, event.request) : fetch(event.request))));
    return;
  }
  if (/\/voice\/.*\.mp3$/.test(pathname)) event.respondWith(recording(event));
  else if (/\/(voice|miniatures)\/|\/films\/(?!list\.json|border\.avif)/.test(pathname)) event.respondWith(film(event));
  else event.respondWith(answer(event));
});

/** The copy saved by this version. */
const saved = async (request) => (await caches.open(CACHE)).match(request, { ignoreSearch: true });

/** With everything saved, the copy of this version; otherwise, and while developing, the network first, so that old and new files do not mix. */
async function answer(event) {
  if (VERSION !== "dev" && (await saved(COMPLETE))) return (await saved(event.request)) ?? networkFirst(event);
  return networkFirst(event);
}

/** Loads a file and keeps a copy; no room for the copy is no error. */
async function load(event, name) {
  const response = await fetch(event.request);
  if (response.ok) {
    const copy = response.clone();
    event.waitUntil(caches.open(name).then((cache) => cache.put(event.request, copy)).catch(() => {}));
  }
  return response;
}

/** A film: from the network, so that its files belong together; offline the copy from when it was watched. In the installed app all of them are saved. */
async function film(event) {
  const kept = async () => (await caches.open(FILMS)).match(event.request);
  const [, lang] = /\/voice\/([a-z]+)[/.]/.exec(event.request.url) ?? [];
  const copy = VERSION !== "dev" && (await saved(lang ? `films-${lang}` : "films")) && (await kept());
  if (copy) return copy;
  try {
    const response = await load(event, FILMS);
    return response.ok ? response : (await kept()) ?? response;
  } catch { return (await kept()) ?? Response.error(); }
}

/** A recording. Players ask for a part of it: the whole is loaded and kept, and that part is cut from it (some browsers play nothing otherwise). */
async function recording(event) {
  const whole = await film({ request: new Request(event.request.url.replace(/\?.*/, "")), waitUntil: (promise) => event.waitUntil(promise) });
  return part(whole, event.request);
}
async function part(whole, request) {
  const range = /^bytes=(\d+)-(\d*)$/.exec(request.headers.get("range") ?? "");
  if (!range || whole.status !== 200) return whole;
  const sound = await whole.blob(), from = Number(range[1]), to = Math.min(range[2] ? Number(range[2]) : Infinity, sound.size - 1);
  if (from > to) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${sound.size}` } });
  return new Response(sound.slice(from, to + 1), { status: 206, headers: { "Content-Type": "audio/mpeg", "Content-Length": to - from + 1, "Content-Range": `bytes ${from}-${to}/${sound.size}`, "Accept-Ranges": "bytes" } });
}

/** The newest file from the network; the saved copy when offline, or when the network is very slow. */
async function networkFirst(event) {
  const { request } = event;
  const network = load(event, CACHE);
  event.waitUntil(network.catch(() => {})); // also when the saved copy is used meanwhile
  network.catch(() => {}); // a failure after the saved copy was used is no error
  try {
    const slow = new Promise((resolve) => setTimeout(resolve, NETWORK_WAIT_MS));
    const first = await Promise.race([network, slow]); // undefined when the network is slow
    if (first) return first.ok ? first : (await saved(request)) ?? first;
    return (await saved(request)) ?? (await network); // nothing saved: keep waiting for the network
  } catch {
    return (await saved(request)) ?? Response.error(); // offline
  }
}
