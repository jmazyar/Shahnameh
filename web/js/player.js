// player.js — the stories told aloud: one player at the bottom of the window. It goes on while other pages are read, and
// when the app is in the background; the phone shows its buttons on the locked screen. "List" opens the stories and the choices:
// what follows a story, any order, the speed, and a time after which it stops. A story left in the middle goes on from there.
import { WORDS } from "./words.js";
import { esc, num } from "./html.js";

const SPEEDS = [0.75, 0.9, 1, 1.15, 1.3, 1.5], SLEEP = [0, 15, 30, 60], AFTER = ["next", "round", "same", "stop"]; // SLEEP: minutes
const SKIP = 10, KEEP = 5, EDGE = 3; // seconds: a step back or on; until the place is kept again; what counts as the beginning or the end

const SHAPES = {
  play: "M7 4l14 8-14 8z", pause: "M6 4h4v16H6zM14 4h4v16h-4z", back: "M5 4h3v16H5zM20 4v16L9 12z", on: "M16 4h3v16h-3zM4 4v16l11-8z",
  close: "M6 4.6 4.6 6l6 6-6 6L6 19.4l6-6 6 6 1.4-1.4-6-6 6-6L18 4.6l-6 6z", list: "M3 5h18v2H3zM3 11h18v2H3zM3 17h18v2H3z",
  mix: "M16 3h5v5h-2V6.4L6.4 19H3v-2h2.600L17.6 5H16zM3 5h3.400l3.8 3.8-1.4 1.400L5.6 7H3zM14.2 12.800l4.8 4.800V16h2v5h-5v-2h1.600l-4.8-4.800z",
  less: "M12 4V1L7 5l5 4V6a6 6 0 1 1-6 6H4a8 8 0 1 0 8-8z", more: "M12 4V1l5 4-5 4V6a6 6 0 1 0 6 6h2a8 8 0 1 1-8-8z",
};
export const icon = (name) => `<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="currentColor"><path d="${SHAPES[name]}"/></svg>`;
const clock = (s, lang) => { const [m, x] = [Math.floor(s / 60), Math.floor(s % 60)]; return `${num(m, lang)}:${x < 10 ? num(0, lang) : ""}${num(x, lang)}`; };

// A place in a story is kept as a number from 0 to 1 that fits both languages and every recording: each paragraph is an equal part of it.
/** When the paragraphs of a recording begin, and its end. One without `from` counts as a single paragraph. */
const bounds = ({ from = [0], seconds }) => [0, ...from.slice(1), seconds];
export function placeAt(recording, second) {
  const all = bounds(recording), last = all.length - 2, i = Math.min(last, all.findLastIndex((x) => x <= second));
  return Math.min(1, (i + (second - all[i]) / (all[i + 1] - all[i])) / (last + 1));
}
export function secondAt(recording, place) {
  const all = bounds(recording), last = all.length - 2, at = place * (last + 1), i = Math.min(last, Math.floor(at));
  return all[i] + (at - i) * (all[i + 1] - all[i]);
}

/** The player in this box. `saved` keeps what the reader has chosen, and where each story was left. By itself no other story follows. */
export function playerIn(box, saved) {
  const sound = new Audio(), media = navigator.mediaSession;
  sound.preload = "none";
  const wish = { after: "stop", mix: false, speed: 1, ...saved.get("player") }; // what the reader has chosen
  const choose = (change) => { Object.assign(wish, change); saved.set("player", { ...saved.get("player"), ...change }); };
  let list = [], order = [], story, told, lang, dragged = false, jump = 0, kept = 0, stopAt = 0, sleep = 0, open = false;
  const $ = (name) => box.querySelector(`[data-player="${name}"]`);
  const length = () => (Number.isFinite(sound.duration) ? sound.duration : told.seconds);
  const now = () => jump || sound.currentTime; // `jump`: where to begin, until the recording is there
  /** Keeps where the story is; nothing at its beginning and its end. */
  function remember() {
    if (!story || jump || !sound.readyState) return;
    kept = sound.currentTime;
    const { [story.id]: before, ...places } = saved.get("places") ?? {};
    if (kept > EDGE && kept < length() - EDGE) places[story.id] = Number(placeAt(told, kept).toFixed(4));
    else if (before === undefined) return;
    saved.set("places", places);
  }
  /** The story before (-1) or after (1) this one, in the order of playing; "round" begins again after the last. */
  const beside = (step) => {
    const at = order.indexOf(story) + step;
    return order[at] ?? (wish.after === "round" ? order.at(at < 0 ? -1 : 0) : undefined);
  };
  /** The order of playing: as in the list, or any order that begins with this story. */
  function sort() {
    order = [...list];
    if (!wish.mix) return;
    for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
    order.splice(order.indexOf(story), 1);
    order.unshift(story);
  }

  /** The bar for this story, in the language of the app. */
  function build() {
    const t = WORDS[lang], button = (name, label, shape = name, more = "") => `<button type="button" data-player="${name}" aria-label="${label}" title="${label}"${more}>${icon(shape)}</button>`;
    box.setAttribute("aria-label", t.player);
    const select = (name, label, all, now) => `<label>${label} <select data-player="${name}">${all.map(([value, text]) => `<option value="${value}"${value === now ? " selected" : ""}>${text}</option>`).join("")}</select></label>`;
    const focused = box.contains(document.activeElement) && document.activeElement.dataset.player, scrolled = $("stories")?.scrollTop;
    box.innerHTML = `<div class="player-panel" id="player-panel"${open ? "" : " hidden"}><div class="player-choices">
${select("after", t.afterStory, AFTER.map((x) => [x, t.after[x]]), wish.after)}${select("speed", t.speed, SPEEDS.map((x) => [x, `${num(x, lang)}×`]), wish.speed)}${select("sleep", t.sleep, SLEEP.map((x) => [x, x ? t.minutes(num(x, lang)) : t.never]), sleep)}
<button type="button" data-player="mix" aria-pressed="${wish.mix}">${icon("mix")} ${t.mix}</button></div>
<ol data-player="stories">${list.map((s) => `<li><button type="button" data-story="${s.id}"${s === story ? ' aria-current="true"' : ""}><span>${esc(s.title)}</span><small>${clock(s.told[lang].seconds, lang)}</small></button></li>`).join("")}</ol></div>
<img class="player-cover" src="img/${story.id}-small.avif" alt="">
<p class="player-title"><a href="#/story/${story.id}">${esc(story.title)}</a><small data-player="note" role="status"></small></p>
<div class="player-buttons" dir="ltr">${button("back", t.storyBefore)}${button("less", t.skipBack)}${button("play", t.listenOn)}${button("more", t.skipOn)}${button("on", t.storyAfter)}</div>
<div class="player-time" dir="ltr"><input type="range" data-player="time" min="0" step="1" value="0" aria-label="${t.playTime}"><span data-player="clock"></span></div>
<div class="player-more">${button("list", t.playList, "list", ` aria-expanded="${open}" aria-controls="player-panel"`)}${button("close", t.close)}</div>`;
    $("back").disabled = !beside(-1);
    $("on").disabled = !beside(1);
    box.hidden = false;
    if (scrolled) $("stories").scrollTop = scrolled;
    if (focused) $(focused)?.focus({ preventScroll: true });
    if (media && globalThis.MediaMetadata) {
      media.metadata = new MediaMetadata({ title: story.title, artist: story.chapter.title, album: t.name, artwork: [{ src: `img/share/${story.id}.jpg`, sizes: "500x700", type: "image/jpeg" }] });
    }
    tick();
    mark();
  }
  function tick() {
    if (!story || dragged) return;
    const bar = $("time"), whole = clock(length(), lang);
    bar.max = Math.round(length());
    bar.value = now();
    bar.setAttribute("aria-valuetext", clock(now(), lang));
    $("clock").textContent = `${clock(now(), lang)} / ${whole}`;
    $("clock").style.minWidth = `${2 * whole.length + 1}ch`; // so that the bar keeps its length after ten minutes
    follow();
  }
  /** Marks the paragraph that is being read, where the page shows the text of this story. */
  function follow() {
    const text = document.querySelectorAll(".tale p"), its = story && told.from?.length === text.length && text[0]?.parentElement.dataset.tale === story.id;
    const at = its && now() ? Math.max(0, told.from.findLastIndex((x) => x <= now())) : -1;
    text.forEach((p, i) => { if (i !== at) p.removeAttribute("aria-current"); else if (!p.ariaCurrent) p.setAttribute("aria-current", "true"); });
  }
  /** Shows on every button whether its story is playing. */
  function mark() {
    if (!story) return;
    const t = WORDS[lang], playing = !sound.paused && !sound.error, play = $("play");
    play.innerHTML = icon(playing ? "pause" : "play");
    play.ariaLabel = play.title = playing ? t.listenPause : t.listenOn;
    for (const b of document.querySelectorAll("[data-listen]")) {
      const its = b.dataset.listen === story.id && playing;
      b.innerHTML = `<span>${icon(its ? "pause" : "play")} ${its ? t.listenPause : b.dataset.label}</span>`;
    }
    if (media) media.playbackState = playing ? "playing" : "paused";
  }
  function note(text = "") { if (story) $("note").textContent = text; }
  function go() {
    note();
    document.getElementById("stage")?.dispatchEvent(new Event("film-pause")); // not two voices at the same time
    if (sound.error) { jump = now(); sound.load(); } // the connection is back: on from the same place
    sound.play().catch((error) => { if (error.name !== "AbortError") mark(); }); // stopped by the browser, or no connection (see "error")
  }
  function start(next, place = saved.get("places")?.[next.id] ?? 0) {
    story = next;
    told = story.told[lang];
    if (!order.includes(story)) sort();
    jump = kept = secondAt(told, place);
    // Kept by the service worker, the recording of a film has an address of its own: Chrome does not go on with a copy from there when the beginning came from the network.
    sound.src = `${told.src}${told.src.startsWith("voice/") && navigator.serviceWorker?.controller ? "?kept" : ""}`;
    sound.defaultPlaybackRate = sound.playbackRate = wish.speed;
    build();
  }
  function step(by) {
    const next = beside(by);
    if (next) { remember(); start(next); go(); }
  }
  function close() {
    remember();
    sound.pause();
    sound.removeAttribute("src");
    sound.load();
    mark();
    story = undefined;
    follow();
    order = [];
    sleep = stopAt = 0;
    open = false;
    box.hidden = true;
    box.innerHTML = "";
    if (media) { media.metadata = null; media.playbackState = "none"; }
  }
  const toggle = () => (sound.paused || sound.error ? go() : sound.pause());
  function seek(to) {
    const second = Math.max(0, Math.min(to, length()));
    if (sound.readyState) { jump = 0; sound.currentTime = second; } else jump = second;
    tick();
  }

  sound.addEventListener("loadedmetadata", () => { if (jump) seek(jump); });
  sound.addEventListener("timeupdate", () => {
    if (Math.abs(sound.currentTime - kept) >= KEEP) remember();
    if (!stopAt || Date.now() < stopAt) return;
    sleep = stopAt = 0;
    sound.pause();
    $("sleep").value = 0;
  });
  for (const name of ["timeupdate", "durationchange"]) sound.addEventListener(name, tick);
  for (const name of ["play", "pause"]) sound.addEventListener(name, mark);
  sound.addEventListener("pause", remember);
  addEventListener("pagehide", remember);
  sound.addEventListener("ended", () => {
    if (wish.after === "same") { sound.currentTime = 0; go(); }
    else if (wish.after !== "stop" && beside(1)) step(1);
    else { sound.currentTime = 0; mark(); }
  });
  sound.addEventListener("error", () => { if (story && sound.getAttribute("src")) { mark(); note(WORDS[lang].noSound); } });
  document.addEventListener("film-start", () => sound.pause());
  box.addEventListener("click", (event) => {
    const button = event.target.closest("button"), what = button?.dataset.player;
    if (button?.dataset.story) { if (button.dataset.story === story.id) toggle(); else { remember(); start(list.find((s) => s.id === button.dataset.story)); go(); } }
    else if (what === "play") toggle();
    else if (what === "back") step(-1);
    else if (what === "on") step(1);
    else if (what === "less") seek(now() - SKIP);
    else if (what === "more") seek(now() + SKIP);
    else if (what === "close") close();
    else if (what === "mix") { choose({ mix: !wish.mix }); sort(); build(); }
    else if (what === "list") {
      open = !open;
      build();
      if (open) { const all = $("stories"), now = all.querySelector("[aria-current]"); all.scrollTop = now.offsetTop - all.offsetTop - all.clientHeight / 2; }
    }
  });
  box.addEventListener("keydown", (event) => { if (event.key === "Escape" && open) { open = false; build(); $("list").focus(); } });
  box.addEventListener("input", ({ target }) => { if (target !== $("time")) return; dragged = true; $("clock").textContent = `${clock($("time").value, lang)} / ${clock(length(), lang)}`; });
  box.addEventListener("change", ({ target }) => {
    const { player: what } = target.dataset;
    if (what === "after") { choose({ after: target.value }); build(); }
    else if (what === "speed") { choose({ speed: Number(target.value) }); sound.defaultPlaybackRate = sound.playbackRate = wish.speed; }
    else if (what === "sleep") { sleep = Number(target.value); stopAt = sleep && Date.now() + sleep * 60000; }
    if (what !== "time") return;
    dragged = false;
    seek(Number($("time").value));
  });
  const actions = { play: go, pause: () => sound.pause(), stop: close, previoustrack: () => step(-1), nexttrack: () => step(1), seekbackward: () => seek(now() - SKIP), seekforward: () => seek(now() + SKIP), seekto: (e) => seek(e.seekTime) };
  for (const [name, action] of Object.entries(actions)) try { media?.setActionHandler(name, (e) => { if (story) action(e); }); } catch { /* a button this browser does not have */ }

  return {
    /** Tells a story of this list, or all of them from the first one. The same one again stops it, and goes on. */
    listen(stories, language, { id = stories[0].id, all } = {}) {
      const same = story?.id === id && lang === language;
      if (!all && !same) wish.after = saved.get("player")?.after ?? "stop";
      else if (all && ["same", "stop"].includes(wish.after)) wish.after = "next"; // for this time only
      if (!same) remember();
      list = stories;
      lang = language;
      if (same) { sort(); build(); return toggle(); }
      story = list.find((s) => s.id === (all && wish.mix ? list[Math.floor(Math.random() * list.length)].id : id));
      sort();
      start(story);
      go();
    },
    /** A new page is shown, perhaps in another language: then the story goes on in that language, from the same paragraph. */
    pageShown(language) {
      if (!story) return;
      if (lang === language) { follow(); return mark(); }
      if (!list.every((s) => s.told[language])) return close();
      const place = placeAt(told, now()), playing = !sound.paused;
      lang = language;
      start(story, place); // the stories have the titles of this language now
      if (playing) go();
    },
    get playing() { return !sound.paused && !sound.error; },
  };
}
