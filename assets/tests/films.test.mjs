// Tests for web/films — the moving stories. Run with:  cd assets && npm test
import { test, before, after, afterEach } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { chromium } from "playwright";
import { startServer } from "../serve.mjs";
import { captions } from "../../web/js/film.js";
import { LANGUAGES } from "../../web/js/words.js";

const web = new URL("../../web/", import.meta.url);
const read = (path) => JSON.parse(readFileSync(new URL(path, web), "utf8"));
const list = read("films/list.json");
const stories = new Map(read("data/index.json").stories.map((s) => [s.id, s]));
const tales = Object.keys(LANGUAGES).map((lang) => [lang, read(`data/tales/${lang}.json`).stories]);

/** The width and height of an AVIF picture, from its "ispe" box. */
function sizeOf(file) {
  const bytes = readFileSync(new URL(`films/${file}`, web));
  const at = bytes.indexOf("ispe") + 8;
  return [bytes.readUInt32BE(at), bytes.readUInt32BE(at + 4)];
}

test("the list of films and the files belong together", () => {
  const files = readdirSync(new URL("films/", web));
  assert.deepEqual(files.filter((f) => f.endsWith(".json") && f !== "list.json").map((f) => f.slice(0, -5)).sort(), list);
  for (const id of list) assert.ok(stories.has(id), id);
  const sheets = list.flatMap((id) => read(`films/${id}.json`).sheets);
  assert.deepEqual(files.filter((f) => f.endsWith(".avif")).sort(), ["border.avif", ...sheets].sort());
});

for (const id of list) {
  test(`film ${id}: its shots, pieces and words are complete`, () => {
    const film = read(`films/${id}.json`);
    const sizes = film.sheets.map(sizeOf);
    for (const [sheet, x, y, w, h] of film.parts) assert.ok(w > 0 && h > 0 && x + w <= sizes[sheet][0] && y + h <= sizes[sheet][1], "a piece outside its sheet");
    const times = film.shots.map((s) => s.t);
    assert.equal(times[0], 0);
    assert.deepEqual(times, [...times].sort((a, b) => a - b));
    assert.ok(times.at(-1) < film.length && film.length > 60 && film.length < 240, `${film.length} s`);
    const check = (node) => {
      if (node.i !== undefined) assert.ok(film.parts[node.i], `piece ${node.i}`);
      for (const [name, keys] of Object.entries(node.K ?? {})) for (let i = 1; i < keys.length; i++) assert.ok(keys[i][0] >= keys[i - 1][0], `${name}: ${keys}`);
      node.c?.forEach(check);
    };
    for (const shot of film.shots) shot.c.forEach(check);
    for (const [lang, tale] of tales) {
      const text = tale[id].text;
      assert.equal(film.paragraphs.length, text.length, lang);
      const words = captions(film, text);
      const plain = (s) => s.replace(/\s/g, "");
      assert.equal(plain(words.map((w) => w.text).join("")), plain(text.join("")), `${lang}: no word is lost`);
      for (const w of words) assert.ok(w.text.length <= 330 && w.to - w.from > 0.8 && w.to <= film.length + 0.01, `${lang}: ${w.text}`);
    }
  });
}

let server, browser, url, page, errors;
before(async () => {
  server = await startServer(0);
  url = `http://127.0.0.1:${server.address().port}/`;
  browser = await chromium.launch();
});
after(async () => { await browser?.close(); server?.close(); });
afterEach(async () => { if (page) { await page.context().close(); page = undefined; assert.deepEqual(errors, []); } });
/** The app starts in Persian; most tests read it in English. A language chosen later stays. */
const inEnglish = () => page.addInitScript(() => { try { localStorage["shahnameh.lang"] ??= '"en"'; } catch { /* an empty page */ } });
async function open(hash, options = {}) {
  page = await browser.newPage({ viewport: { width: 1000, height: 800 }, ...options });
  page.setDefaultTimeout(10000);
  errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await inEnglish();
  await page.goto(url + hash);
}
const ready = () => page.waitForFunction(() => document.getElementById("film-clock")?.textContent.includes("/"));
const seconds = () => page.evaluate(() => Number(document.getElementById("film-time").value));
const seek = (to) => page.evaluate((t) => { const bar = document.getElementById("film-time"); bar.value = t; bar.dispatchEvent(new Event("input")); }, to);

test("a film plays with its words, stops, jumps, and goes on in another language", async () => {
  await open("#/story/zal");
  await page.click(".watch");
  await ready();
  await page.waitForFunction(() => Number(document.getElementById("film-time").value) > 0.5);
  await page.waitForFunction(() => document.getElementById("caption").textContent.length > 10);
  await page.click("#film-play");
  await page.waitForTimeout(100); // the last picture is drawn
  const stopped = await seconds();
  await page.waitForTimeout(300);
  assert.equal(await seconds(), stopped, "stopped");
  await seek(60);
  await page.waitForFunction(() => document.getElementById("film-clock").textContent.startsWith("1:00"));
  for (const [lang, letters] of [["fa", "[\u0600-\u06ff]"], ["en", "[a-z]"]]) {
    await page.selectOption("#language", lang);
    await page.waitForFunction((l) => new RegExp(l).test(document.getElementById("caption")?.textContent), letters);
    assert.ok((await seconds()) >= 59, `${lang}: goes on from the same place`);
  }
  await seek(9999); // the end
  await page.waitForFunction(() => !document.getElementById("big-play").hidden);
  await page.click(".turn a");
  await page.waitForFunction(() => !location.hash.includes("/zal/") && location.hash.endsWith("/film"));
});

test("a film waits for a press when the reader wants less movement, and fits a small phone", async () => {
  await open("#/story/haftvad/film", { viewport: { width: 360, height: 700 }, reducedMotion: "reduce" });
  await ready();
  for (const lang of ["fa", "en"]) {
    await page.selectOption("#language", lang);
    await page.waitForFunction((l) => document.documentElement.lang === l && document.getElementById("film-clock")?.textContent.includes("/"), lang);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${lang}: nothing sticks out`);
  }
  assert.equal(await seconds(), 0);
  await page.click("#big-play");
  await page.waitForFunction(() => Number(document.getElementById("film-time").value) > 0.3);
});

test("a film that cannot be loaded says so", async () => {
  page = await browser.newPage();
  await inEnglish();
  errors = [];
  await page.route("**/films/zal.json", (route) => route.abort());
  await page.goto(`${url}#/story/zal/film`);
  await page.waitForFunction(() => /could not|again/i.test(document.getElementById("film-wait")?.textContent ?? ""));
});
