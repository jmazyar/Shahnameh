// film-view.js — the page of a film: the stage (film.js), the words under it, and the buttons.
import { WORDS } from "./words.js";
import { esc, num } from "./html.js";
import { Film, captions, WIDTH, HEIGHT } from "./film.js";

const ICONS = {
  play: "M7 4l14 8-14 8z", pause: "M6 4h4v16H6zM14 4h4v16h-4z", again: "M12 5V1L6 6l6 5V7a5 5 0 1 1-5 5H5a7 7 0 1 0 7-7z",
  voice: "M4 9v6h4l5 5V4L8 9zM16 8a5 5 0 0 1 0 8M18.5 5a9 9 0 0 1 0 14", full: "M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5",
};
const icon = (name, line) => `<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" ${line ? 'fill="none" stroke="currentColor" stroke-width="2"' : 'fill="currentColor"'}><path d="${ICONS[name]}"/></svg>`;
export const playIcon = icon("play");
const clock = (s, lang) => { const [m, x] = [Math.floor(s / 60), Math.floor(s % 60)]; return `${num(m, lang)}:${num(0, lang).repeat(x < 10 ? 1 : 0)}${num(x, lang)}`; };

/** The page. `films` are the stories with a film, in the order of the book. */
export function filmPage({ index, story, lang, turn }) {
  const t = WORDS[lang], films = index.stories.filter((s) => s.film), at = films.indexOf(story);
  return `<section class="film" style="--ground:${story.color}"><div class="tools"><nav class="seg" aria-label="${t.how}"><a href="#/story/${story.id}/film" aria-current="true">${t.film}</a><a href="#/story/${story.id}">${t.simple}</a><a href="#/story/${story.id}/poem">${t.poem}</a></nav></div>
<h1>${esc(story.title)}</h1>
<div class="cinema" id="cinema"><div class="stage"><canvas id="stage" width="${WIDTH}" height="${HEIGHT}" role="img" aria-label="${esc(story.alt)}"></canvas>
<button type="button" class="big-play" id="big-play" aria-label="${t.play}" hidden>${playIcon}</button><p class="film-wait" id="film-wait" role="status">${t.loading}</p></div>
<p class="caption" id="caption" aria-live="off"></p>
<div class="film-bar"><button type="button" id="film-play" aria-label="${t.play}">${playIcon}</button>
<input id="film-time" type="range" min="0" max="100" step="0.1" value="0" aria-label="${t.filmTime}"><span id="film-clock"></span>
<button type="button" id="film-voice" aria-pressed="false" aria-label="${t.readAloud}" title="${t.readAloud}" hidden>${icon("voice", true)}</button>
<button type="button" id="film-full" aria-label="${t.fullScreen}" title="${t.fullScreen}">${icon("full", true)}</button></div></div>
${turn({ before: films[at - 1], after: films[at + 1], prev: t.prevFilm, next: t.nextFilm, href: (s) => `#/story/${s.id}/film` })}<p class="swipe-hint">${t.swipe}</p></section>`;
}

/** What the recordings of a language say when, or nothing when it cannot be loaded. For each film: `from`, the film's time when each caption begins;
 * `points`, pairs of a time in the recording and the time of the film that belongs to it. */
const loadVoice = async (lang, id) => {
  try { return (await (await fetch(`voice/${lang}.json`)).json())[id]; } catch { return undefined; }
};
/** The film's time for a time of the recording; with back, the other way round. */
export function voiceTime(points, at, back = false) {
  const [x, y] = back ? [1, 0] : [0, 1];
  const next = points.findIndex((p) => p[x] > at), i = next < 0 ? points.length - 1 : Math.max(1, next), a = points[i - 1], b = points[i];
  return a[y] + ((at - a[x]) * (b[y] - a[y])) / (b[x] - a[x]);
}

/** A voice of the device itself for a language, for a film without a recording; none that sends the text to a server. */
const voiceFor = (lang) => globalThis.speechSynthesis?.getVoices().find((v) => v.localService && v.lang.toLowerCase().startsWith(lang));

const VOICE_WAIT_MS = 3000; // so long a film waits for its recording
let place = { id: "", time: 0 }; // where the last film was stopped: a change of language goes on from there
let aloud; // whether the reader wants to hear the story; not asked yet: a recorded voice speaks, the device's own does not

/** Starts the film on the open page. It ends by itself when the page goes away. */
export async function startFilm(story, lang) {
  const t = WORDS[lang];
  const $ = (id) => document.getElementById(id);
  const [canvas, caption, play, big, bar, watch, wait] = ["stage", "caption", "film-play", "big-play", "film-time", "film-clock", "film-wait"].map($);
  const here = () => canvas.isConnected;
  const failed = () => { if (here()) wait.innerHTML = `${t.failed}<br><button type="button" class="button red" data-retry>${t.retry}</button>`; };
  // The recording is loaded together with the film, so that the story is heard from its first word.
  const recording = () => fetch(`voice/${lang}/${story.id}.mp3`).then((r) => (r.ok ? r.blob() : Promise.reject(new Error(`voice: ${r.status}`))));
  let early = (aloud ?? true) ? recording() : undefined;
  early?.catch(() => {}); // it is tried again when it is needed
  let film, recorded;
  try { [film, recorded] = await Promise.all([Film.load(story.id), loadVoice(lang, story.id)]); } catch (error) {
    console.error(error);
    failed();
    return;
  }
  if (!here()) return;
  if (film.data.paragraphs.length !== story.text.length) { // the film is newer than this app, whose new version is still being loaded
    navigator.serviceWorker?.addEventListener("controllerchange", () => { if (here()) location.reload(); }, { once: true });
    navigator.serviceWorker?.getRegistration().then((r) => r?.update()).catch(() => {});
    setTimeout(failed, 60000);
    return;
  }
  if (early && recorded) await Promise.race([early.catch(() => {}), new Promise((go) => { setTimeout(go, VOICE_WAIT_MS); })]);
  if (!here()) return;
  wait.textContent = "";
  const words = captions(film.data, story.text);
  if (recorded?.from.length === words.length) words.forEach((w, i) => { w.from = recorded.from[i]; w.to = Math.max(w.to, w.from); if (i && words[i - 1].paragraph === w.paragraph) words[i - 1].to = w.from; });
  else recorded = undefined; // the words were changed after the recording
  const sound = recorded && new Audio();
  let blocked = false; // whether the browser allows no sound before the reader presses something
  const hearing = () => sound && !blocked && (aloud ?? true);
  let time = place.id === story.id ? place.time : 0, playing = false, last = 0, said = -1, speaking = false, moved = true;
  if (time > film.length - 1) time = 0;
  bar.max = film.length.toFixed(1);

  const fit = () => {
    const wide = Math.min(1920, Math.round(canvas.clientWidth * Math.min(devicePixelRatio || 1, 2)));
    if (wide > 0 && wide !== canvas.width) { Object.assign(canvas, { width: wide, height: Math.round((wide * HEIGHT) / WIDTH) }); moved = true; }
  };
  const hush = () => { speaking = false; sound?.pause(); globalThis.speechSynthesis?.cancel(); };
  let loading;
  /** Loads the whole recording, so that it can also be kept for offline use, and then speaks. */
  const load = () => {
    loading ??= (early ?? recording()).then((blob) => {
      if (!here()) return;
      sound.src = URL.createObjectURL(blob);
      if (playing) sing();
    }).catch((error) => { console.warn(error); loading = early = undefined; });
  };
  /** Starts the recording where the film is. When the browser allows no sound yet, the film goes on without it. */
  const sing = () => {
    if (!hearing() || time >= film.length) return;
    if (!sound.src) { load(); return; }
    sound.currentTime = voiceTime(recorded.points, time, true);
    sound.play().catch((error) => { if (error.name === "NotAllowedError") { blocked = true; if (here()) offer(); } });
  };
  const speak = (text, seconds) => {
    if (sound) return;
    hush();
    const voice = aloud && voiceFor(lang);
    if (!voice) return;
    const words = new SpeechSynthesisUtterance(text);
    Object.assign(words, { voice, lang: voice.lang, rate: Math.max(0.8, Math.min(1.15, text.length / 14.5 / seconds)) });
    words.onend = words.onerror = () => { speaking = false; };
    speaking = true;
    speechSynthesis.speak(words);
  };
  const button = () => {
    const done = time >= film.length;
    play.innerHTML = playing ? icon("pause") : done ? icon("again") : playIcon;
    play.setAttribute("aria-label", playing ? t.pause : done ? t.again : t.play);
    big.hidden = playing;
    big.innerHTML = done ? icon("again") : playIcon;
  };
  const show = () => {
    const now = words.findIndex((w) => time >= w.from - 0.05 && time < w.to);
    if (now !== said) {
      said = now;
      caption.textContent = now < 0 ? "" : words[now].text;
      if (now >= 0 && playing) speak(words[now].text, words[now].to - words[now].from);
    }
    film.draw(canvas, Math.min(time, film.length - 0.01));
    if (document.activeElement !== bar || playing) bar.value = time;
    watch.textContent = `${clock(time, lang)} / ${clock(film.length, lang)}`;
    bar.setAttribute("aria-valuetext", clock(time, lang));
  };
  const frame = (at) => {
    if (!here()) { place = { id: story.id, time }; hush(); if (sound?.src) URL.revokeObjectURL(sound.src); globalThis.speechSynthesis?.removeEventListener?.("voiceschanged", offer); return; }
    const step = Math.min(0.1, (at - last) / 1000);
    last = at;
    if (playing) {
      // the voice may need longer than the words were given: the film waits for it, almost standing still
      const slow = speaking && said >= 0 && time > words[said].to - 0.35 ? 0.08 : 1;
      time = Math.min(film.length, time + step * slow);
      if (sound && !sound.paused && !sound.ended && sound.readyState > 2) { // the film follows the recording: small steps, or a jump when far away
        const there = voiceTime(recorded.points, sound.currentTime);
        time = Math.abs(there - time) > 0.4 ? there : time + (there - time) * 0.15;
      }
      if (time >= film.length) { playing = false; button(); }
      moved = true;
    }
    if (moved) { moved = false; show(); }
    requestAnimationFrame(frame);
  };
  const start = (on) => {
    if (on && time >= film.length) { time = 0; said = -1; }
    playing = on;
    if (on) { said = -1; document.dispatchEvent(new Event("film-start")); sing(); } else hush();
    moved = true;
    button();
  };
  play.onclick = big.onclick = canvas.onclick = () => { if (!playing) { blocked = false; offer(); } start(!playing); };
  bar.oninput = () => { time = Number(bar.value); hush(); said = -1; moved = true; button(); };
  bar.onchange = () => { if (playing) sing(); };
  $("film-full").onclick = () => (document.fullscreenElement ? document.exitFullscreen() : $("cinema").requestFullscreen?.());
  if (!$("cinema").requestFullscreen) $("film-full").hidden = true;
  const voice = $("film-voice");
  const offer = () => { voice.hidden = !sound && !voiceFor(lang); voice.setAttribute("aria-pressed", Boolean(sound ? hearing() : aloud && !voice.hidden)); };
  offer();
  globalThis.speechSynthesis?.addEventListener?.("voiceschanged", offer);
  voice.onclick = () => { aloud = sound ? !hearing() : !aloud; blocked = false; offer(); hush(); said = -1; moved = true; if (playing) sing(); };
  new ResizeObserver(fit).observe(canvas);
  fit();
  canvas.addEventListener("film-pause", () => start(false));
  start(!matchMedia("(prefers-reduced-motion: reduce)").matches);
  requestAnimationFrame((at) => { last = at; frame(at); });
}

addEventListener("keydown", (event) => {
  if (event.key !== " " || !document.getElementById("stage") || event.target.closest?.("button, a, input, select")) return;
  event.preventDefault();
  document.getElementById("film-play").click();
});
document.addEventListener("visibilitychange", () => { if (document.hidden) document.getElementById("stage")?.dispatchEvent(new Event("film-pause")); });
