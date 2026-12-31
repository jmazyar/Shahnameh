// Browser tests of the app. Run with:  cd assets && npm test
import { test, before, after, afterEach } from "node:test";
import assert from "node:assert/strict";
import { chromium } from "playwright";
import { createHash } from "node:crypto";
import { readFileSync, readdirSync } from "node:fs";
import { startServer } from "../serve.mjs";

let server, browser, url, page, errors;
before(async () => {
  server = await startServer(0, (path) => (path.startsWith("/listen/") ? "" : undefined)); // any free port; without the long recordings, which have a test of their own
  url = `http://127.0.0.1:${server.address().port}/`;
  browser = await chromium.launch();
});
after(async () => { await browser?.close(); server?.close(); });
/** The app starts in Persian; most tests read it in English. A language chosen later stays. */
const inEnglish = () => page.addInitScript(() => { try { localStorage["shahnameh.lang"] ??= '"en"'; } catch { /* an empty page */ } });
async function open(hash = "", { english = true, ...options } = {}) {
  page = await browser.newPage({ viewport: { width: 1280, height: 900 }, ...options });
  page.setDefaultTimeout(10000);
  errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  if (english) await inEnglish();
  await page.goto(url + hash);
  await page.waitForSelector("main h1");
}

/** Chooses a language and waits for the page in it. The direction changes at once, the text only when it is loaded. */
async function choose(lang) {
  await page.evaluate((l) => {
    for (const old of document.getElementById("main").children) old.dataset.old = "";
    const list = document.getElementById("language");
    list.value = l;
    list.dispatchEvent(new Event("change", { bubbles: true }));
  }, lang);
  await page.waitForFunction((l) => document.documentElement.lang === l && document.querySelector("#main h1") && !document.querySelector("#main > [data-old]"), lang);
}

afterEach(async () => { if (page) { await page.context().close(); assert.deepEqual(errors, []); } });

test("starts in Persian, right to left, switches to English, and remembers it", async () => {
  await open("", { english: false });
  assert.equal(await page.getAttribute("html", "lang"), "fa");
  assert.equal(await page.getAttribute("html", "dir"), "rtl");
  assert.equal(await page.locator(".hero h1").innerText(), "شاهنامه");
  await choose("en");
  assert.equal(await page.locator(".hero h1").innerText(), "Shahnameh");
  await page.reload();
  await page.waitForSelector(".hero h1");
  assert.equal(await page.getAttribute("html", "dir"), "ltr");
});

test("a language that the app no longer has gives way to Persian", async () => {
  const lost = readFileSync(new URL("../../web/404.html", import.meta.url), "utf8");
  const site = await startServer(0, (path) => (/^\/(ru|tg|zh)\//.test(path) ? lost : undefined));
  const at = `http://127.0.0.1:${site.address().port}/`;
  try {
    for (const [from, to] of [["#/story/zal", "#/story/zal"], ["ru/story/zal/", "#/story/zal"], ["zh/stories/", "#/stories"], ["tg/", "#/"], ["#/install/ru", "#/"]]) {
      await page?.context().close().catch(() => {});
      page = await browser.newPage();
      errors = [];
      page.on("pageerror", (e) => errors.push(e.message));
      await page.addInitScript(() => { localStorage["shahnameh.lang"] = '"ru"'; });
      await page.goto(at + from);
      await page.waitForSelector("main h1");
      assert.equal(await page.evaluate(() => location.pathname + location.hash), `/${to}`);
      assert.deepEqual(await page.evaluate(() => [document.documentElement.lang, document.documentElement.dir, document.getElementById("language").value]), ["fa", "rtl", "fa"]);
      assert.match(await page.locator("main h1").first().innerText(), /[\u0600-\u06ff]/);
      if (from.includes("install")) await page.waitForSelector('#install-help[open][lang="fa"]');
      assert.deepEqual(errors, [], from);
    }
  } finally { site.close(); site.closeAllConnections(); }
});

test("the story of the King of Yemen’s daughters shows Persian first, and English beside it when asked, and remembers it", async () => {
  await open("#/stories");
  await page.click('a[href="#/story/yemen"]');
  await page.waitForSelector(".tale p");
  assert.match(await page.locator(".tale").innerText(), /Jandal/);
  await page.click('.seg a[href="#/story/yemen/poem"]');
  await page.waitForSelector(".row");
  assert.equal(await page.locator(".english").count(), 0);
  await page.click('[data-view="both"]');
  await page.waitForSelector(".english");
  await page.reload();
  await page.waitForSelector(".english");
  const fa = await page.locator(".row .persian").first().boundingBox();
  const en = await page.locator(".row .english").first().boundingBox();
  assert.ok(Math.abs(fa.y - en.y) < 5 && Math.abs(fa.x - en.x) > 200, "beside each other");
  await page.click('[data-view="en"]');
  await page.waitForFunction(() => !document.querySelector(".persian"));
  await page.click('[data-view="fa"]');
  await page.waitForFunction(() => document.querySelector(".persian") && !document.querySelector(".english"));
});

test("the whole book lists all chapters with their stories, and leads from section to section", async () => {
  await open("#/book");
  assert.equal(await page.locator(".chapter").count(), 53);
  assert.ok(await page.locator('#chapter-7 .chapter-stories a[href="#/story/yemen"]').count());
  await page.goto(`${url}#/read/32`);
  await page.waitForSelector(".belongs");
  await page.click(".turn .red");
  await page.waitForFunction(() => location.hash === "#/read/33");
  await page.waitForSelector("#s33 .row");
});

test("changing the view keeps the place", async () => {
  await open("#/story/zal/poem");
  await page.click('[data-view="both"]');
  await page.waitForSelector(".english");
  await page.waitForTimeout(500); // the page has settled
  await page.evaluate(() => document.querySelector("#s50").scrollIntoView());
  const id = await page.evaluate(() => [...document.querySelectorAll(".row")].find((r) => r.getBoundingClientRect().bottom > 80).id);
  await page.evaluate(() => document.querySelector('[data-view="fa"]').click());
  await page.waitForFunction(() => !document.querySelector(".english"));
  await page.mouse.wheel(0, -2000); // the reader scrolls at once, while the page still settles
  await page.waitForTimeout(300);
  assert.ok(await page.evaluate(() => document.querySelector("#s50").getBoundingClientRect().top) > 1000, "the reader is not pulled back");
  await page.evaluate(() => document.querySelector("#s50").scrollIntoView());
  await page.evaluate(() => document.querySelector('[data-view="both"]').click());
  await page.waitForFunction(() => document.querySelector(".english"));
  const top = await page.evaluate((x) => document.getElementById(x).getBoundingClientRect().top, id);
  assert.ok(top > -400 && top < 900, `${id} is still in sight (${top})`);
});

test("search finds verses in both languages and opens the place", async () => {
  await open("#/search");
  assert.match(await page.locator(".about-moein[open]").innerText(), /Moein.*Tehran/s);
  await page.fill("#q", "Rostam");
  await page.press("#q", "Enter");
  await page.waitForSelector("#results .hit-en");
  assert.equal(await page.locator(".about-moein[open]").count(), 0, "results have the room");
  await page.fill("#q", "بسی رنج بردم");
  await page.press("#q", "Enter");
  await page.waitForFunction(() => /found|Nothing/.test(document.querySelector("#status")?.textContent) && decodeURIComponent(location.hash).includes("رنج"));
  await page.waitForSelector("#results .hit-fa");
  await page.goto(`${url}#/search/${encodeURIComponent("سیمرغ")}`);
  await page.waitForSelector("#results .hit-fa");
  await page.locator("#results a:has(.hit-fa)").first().click();
  await page.waitForSelector(".row .target");
});

/** Whether the marked verse is on the screen. */
const verseIsSeen = () => page.waitForFunction(() => {
  const box = document.querySelector(".row .target")?.getBoundingClientRect();
  return box && box.top >= 0 && box.bottom <= innerHeight;
});

test("on a phone a found verse is on the screen, and Back returns to the same place", async () => {
  await open(`#/search/${encodeURIComponent("سیمرغ")}`, { viewport: { width: 375, height: 740 } });
  await page.waitForSelector("#results .hit-fa");
  for (const n of [0, 6, 13]) {
    await page.locator("#results a:has(.hit-fa)").nth(n).click();
    await verseIsSeen();
    await page.goBack();
    await page.waitForFunction((n) => { const box = document.querySelectorAll("#results a:has(.hit-fa)")[n]?.getBoundingClientRect(); return box && box.top < innerHeight && box.bottom > 0; }, n);
  }
  await page.goto(`${url}#/search/Simurgh`);
  await page.waitForSelector("#results .hit-en");
  await page.locator("#results a:has(.hit-en)").nth(4).click();
  await verseIsSeen();
  assert.match(await page.locator(".row .target").innerText(), /Sim/);
});

test("changing the language of the verses keeps the place inside a long row", async () => {
  await open("#/read/121", { viewport: { width: 375, height: 740 } });
  const through = () => page.evaluate(() => {
    const box = document.getElementById("s121-3").getBoundingClientRect();
    return (80 - box.top) / box.height;
  });
  await page.evaluate(async () => {
    const row = document.getElementById("s121-3");
    for (let i = 0; i < 6; i++) { const box = row.getBoundingClientRect(); scrollBy(0, box.top + box.height * 0.7 - 80); await new Promise(requestAnimationFrame); }
  });
  for (const view of ["fa", "both", "en"]) {
    await page.evaluate((v) => document.querySelector(`[data-view="${v}"]`).click(), view);
    await page.waitForSelector(`[data-view="${view}"][aria-pressed="true"]`);
    await page.waitForTimeout(300);
    assert.ok(Math.abs((await through()) - 0.7) < 0.05, `${view}: ${await through()}`);
  }
});

test("the home page shows the famous stories in one list", async () => {
  await open();
  assert.equal(await page.locator("main .cards").count(), 1);
  assert.equal(await page.locator('main .card[href="#/story/sohrab"] .has-film').count(), 1);
});

test("a film is told by a recorded voice, which leads the picture and can be switched off", async () => {
  await open("#/story/zal");
  await page.evaluate(() => { window.Audio = class extends window.Audio { constructor() { super(); window.sound = this; } }; });
  await page.click(".watch");
  await page.waitForFunction(() => window.sound?.currentTime > 1.5);
  const place = () => page.evaluate(() => [window.sound.currentTime, Number(document.getElementById("film-time").value), document.getElementById("caption").textContent]);
  const [heard, seen, words] = await place();
  assert.ok(Math.abs(heard - seen) < 0.5, `${heard} heard, ${seen} seen`);
  assert.match(words, /^Sam was the greatest hero/);
  await page.locator("#film-time").fill("60");
  await page.waitForFunction(() => window.sound.currentTime > 60.3);
  const [later, picture] = await place();
  assert.ok(Math.abs(later - picture) < 0.5, `${later} heard, ${picture} seen`);
  await page.click("#film-voice");
  assert.equal(await page.getAttribute("#film-voice", "aria-pressed"), "false");
  assert.ok(await page.evaluate(() => window.sound.paused));
  await page.waitForFunction(() => Number(document.getElementById("film-time").value) > 62);
  await page.click("#film-voice");
  await page.waitForFunction(() => !window.sound.paused);
  await page.click("#film-play");
  assert.ok(await page.evaluate(() => window.sound.paused));
});

test("the list of stories can be cut down to the main ones, and stays so", async () => {
  await open("#/stories");
  const cards = page.locator("main .card"), all = await cards.count();
  await page.click('[data-only="main"]');
  await page.waitForSelector('[data-only="main"][aria-pressed="true"]');
  const few = await cards.count();
  assert.ok(few > 20 && few < all / 1.5, `${few} of ${all}`);
  await page.reload();
  await page.waitForSelector('[data-only="main"][aria-pressed="true"]');
  assert.equal(await cards.count(), few);
  await page.click('[data-only="all"]');
  await page.waitForSelector('[data-only="all"][aria-pressed="true"]');
  assert.equal(await cards.count(), all);
});

test("start reading always opens the list of stories", async () => {
  await open("#/story/haftvad");
  await page.goto(`${url}#/`);
  await page.click(".hero .gold");
  await page.waitForSelector('main .cards.small a[href="#/story/zahhak"]');
  assert.equal(await page.evaluate(() => location.hash), "#/stories");
});

test("the calendar shows a month with its festivals, turns the pages and converts dates", async () => {
  await open("#/calendar/1405-1-1");
  assert.match(await page.locator(".day-info h2").innerText(), /Saturday, 1 Farvardin 1405/);
  assert.equal(await page.locator(".day small").count(), 0, "only Persian dates at first");
  assert.doesNotMatch(await page.locator(".calendar").innerText(), /March|Shawwal/);
  await page.click('[data-also="gregorian"]');
  await page.waitForSelector(".day small");
  assert.match(await page.locator(".day-info dl").innerText(), /21 March 2026/);
  assert.doesNotMatch(await page.locator(".calendar").innerText(), /Shawwal/);
  await page.click('[data-also="islamic"]');
  await page.waitForFunction(() => /Shawwal 1447/.test(document.querySelector(".day-info dl").innerText));
  await page.reload();
  await page.waitForSelector('[data-also="islamic"][aria-pressed="true"]');
  await page.click('[data-also="islamic"]');
  await page.waitForSelector('[data-also="islamic"][aria-pressed="false"]');
  assert.match(await page.locator(".events").first().innerText(), /Nowruz/);
  assert.equal(await page.locator(".grid .day").count(), 31);
  await page.click('.month-head a[aria-label="Previous month"]');
  await page.waitForFunction(() => /Esfand 1404/.test(document.querySelector(".month h2").textContent));
  assert.equal(await page.locator(".grid .day").count(), 29);
  await page.selectOption('[name="kind"]', "gregorian");
  for (const [name, value] of [["day", "20"], ["month", "3"], ["year", "2024"]]) await page.fill(`[name="${name}"]`, value);
  await page.click("#convert button");
  assert.match(await page.locator("#converted").innerText(), /Wednesday, 1 Farvardin 1403/);
  await page.fill('[name="day"]', "31");
  await page.fill('[name="month"]', "2");
  await page.click("#convert button");
  assert.match(await page.locator("#converted").innerText(), /no such date/);
  await page.click('.buttons a[href="#/calendar"]');
  await page.waitForSelector('.day[data-today][aria-current="date"]');
});

test("the calendar shows a whole year in seasons", async () => {
  await open("#/calendar/1405-1-1");
  assert.match(await page.locator(".month .season-name").innerText(), /Spring/);
  await page.click('.buttons a[href="#/calendar/1405"]');
  await page.waitForSelector(".season");
  assert.deepEqual(await page.locator("h3.season-name").allInnerTexts(), ["Spring", "Summer", "Autumn", "Winter"]);
  assert.equal(await page.locator(".small-month .month-picture").count(), 12);
  assert.equal(await page.locator(".season-picture").count(), 4);
  await page.click('[data-also="gregorian"]');
  await page.waitForFunction(() => /22 June 2026/.test(document.querySelector(".season-name.summer").innerText));
  assert.equal(await page.locator(".small-month").count(), 12);
  assert.equal(await page.locator(".small-month .grid > :not(:empty)").count(), 365);
  await page.click('[aria-label="Previous year"]');
  await page.waitForFunction(() => location.hash === "#/calendar/1404" && /1404/.test(document.querySelector(".year h2").textContent));
  await page.click('.small-month[href="#/calendar/1404-12-1"]');
  await page.waitForFunction(() => /Esfand 1404/.test(document.querySelector(".month h2")?.textContent));
  await open("#/calendar/1501");
  assert.equal(await page.locator('[data-turn="next"]').count(), 0);
});

test("the simple stories can be read in both languages", async () => {
  await open("#/story/sohrab");
  for (const [lang, name] of [["fa", "سهراب"], ["en", "Sohrab"]]) {
    await page.selectOption("#language", lang);
    await page.waitForFunction((x) => document.documentElement.lang === x[0] && document.querySelector(".tale")?.innerText.includes(x[1]), [lang, name]);
    assert.ok(!(await page.locator("body").innerText()).includes("undefined"), lang);
  }
  for (const hash of ["#/", "#/book", "#/pdf/3", "#/calendar/1405-1-1", "#/calendar/1405", "#/story/sohrab/poem"]) for (const lang of ["fa", "en"]) {
    await page.goto(url + hash);
    await choose(lang);
    assert.ok(!(await page.locator("body").innerText()).includes("undefined"), `${hash} ${lang}`);
  }
});

/** Moves a finger over the page, as a phone does. */
async function swipe(dx, dy = 0) {
  await page.evaluate(([x, y]) => {
    const target = document.querySelector("main p, main .day");
    const touch = (cx, cy) => new Touch({ identifier: 1, target, clientX: cx, clientY: cy });
    const send = (type, t, on) => target.dispatchEvent(new TouchEvent(type, { bubbles: true, touches: on ? [t] : [], changedTouches: [t] }));
    send("touchstart", touch(180, 400), true);
    send("touchend", touch(180 + x, 400 + y), false);
  }, [dx, dy]);
}

test("swiping and arrow keys turn the page, the other way round in Persian", async () => {
  const at = (hash) => page.waitForFunction((h) => location.hash === h && document.querySelector("[data-turn]"), hash);
  await open("#/story/yemen", { viewport: { width: 390, height: 800 }, hasTouch: true });
  await swipe(-120); await at("#/story/iraj");
  await swipe(120); await at("#/story/yemen");
  await swipe(-120, 70); await at("#/story/iraj"); // a little slanted, as from a thumb
  await swipe(120, -70); await at("#/story/yemen");
  await swipe(-120, 200); // mostly downwards: scrolling, not turning
  await swipe(-20);
  assert.equal(await page.evaluate(() => location.hash), "#/story/yemen");
  await page.keyboard.press("ArrowRight"); await at("#/story/iraj");
  await choose("fa");
  await swipe(120); await at("#/story/manuchehr");
  await page.goto(`${url}#/calendar/1405-1-1`);
  await page.waitForSelector(".day");
  await swipe(120); await at("#/calendar/1405-2-1");
  await page.evaluate(async () => { // the next swipe begins on the old month and ends when the new one is there already
    const day = document.querySelector(".day"), text = document.querySelector("main p");
    const send = (type, x, on) => { const t = new Touch({ identifier: 1, target: day, clientX: x, clientY: 400 }); day.dispatchEvent(new TouchEvent(type, { bubbles: true, touches: on ? [t] : [], changedTouches: [t] })); };
    getSelection().selectAllChildren(text); // left over from a long press
    send("touchstart", 100, true);
    location.hash = "#/calendar/1405-3-1";
    while (day.isConnected) await new Promise((r) => setTimeout(r, 10));
    send("touchend", 240, false);
  });
  await at("#/calendar/1405-4-1");
});

test("the printed book opens at a page and loads only a part of the file", async () => {
  await page?.context().close().catch(() => {});
  let loaded = 0;
  page = await browser.newPage({ viewport: { width: 1000, height: 900 }, serviceWorkers: "block" });
  errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("response", (r) => { if (r.url().endsWith(".pdf") && r.status() === 206) loaded += Number(r.headers()["content-length"]); });
  await inEnglish();
  await page.goto(`${url}#/pdf/82`);
  const drawn = () => page.waitForFunction(() => document.querySelector('#sheet[aria-busy="false"] canvas'));
  await drawn();
  const ink = () => page.evaluate(() => { const c = document.querySelector("#sheet canvas"); const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] < 128) n++; return n; });
  const first = await ink();
  assert.ok(first > 2000, `the page shows text (${first})`);
  assert.ok(loaded > 0 && loaded < 2500000, `${loaded} bytes loaded`);
  await page.click('.pdf-turn [data-turn="next"]');
  await page.waitForFunction(() => location.hash === "#/pdf/83" && document.querySelector('#sheet[aria-busy="false"] canvas[aria-label*="83"]'));
  assert.notEqual(await ink(), first);
  await page.fill("#pdf-number", "1973");
  await page.press("#pdf-number", "Enter");
  await page.waitForFunction(() => location.hash === "#/pdf/1973" && document.querySelector('#sheet[aria-busy="false"] canvas[aria-label*="973"]'));
  const width = await page.evaluate(() => document.querySelector("#sheet canvas").clientWidth);
  await page.click('[data-zoom="1"]');
  await page.waitForFunction((w) => document.querySelector("#sheet canvas").clientWidth > w, width);
});

test("the install link opens the first page with the way to install", async () => {
  await open("#/install");
  await page.waitForSelector("#install-help[open] li");
  assert.equal(await page.evaluate(() => location.hash), "#/");
  await page.evaluate(() => { // a browser that can install says so, sometimes a little later
    const event = new Event("beforeinstallprompt");
    event.prompt = () => { window.asked = true; };
    dispatchEvent(event);
  });
  await page.waitForSelector("#install-help [data-install]");
  assert.equal(await page.locator("#install-help li").count(), 3); // the steps stay
  await page.click("#install-help [data-install]");
  assert.equal(await page.evaluate(() => window.asked), true);
  assert.equal(await page.locator("#install-help[open]").count(), 0);
});

test("the install window is in the language of its link, over the Persian page", async () => {
  for (const [hash, lang, dir] of [["#/install", "en", "ltr"], ["#/install/fa", "fa", "rtl"]]) {
    await open(hash, { english: false });
    await page.waitForSelector(`#install-help[open][lang="${lang}"][dir="${dir}"] li`);
    assert.equal(await page.getAttribute("html", "lang"), "fa");
    await page.evaluate(() => dispatchEvent(new Event("beforeinstallprompt")));
    await page.waitForSelector(`#install-help[lang="${lang}"] [data-install]`);
    if (lang !== "fa") await page.context().close();
  }
});

test("the installed app is without the printed book and does not offer to install itself", async () => {
  await open();
  await page.addInitScript(() => {
    const real = window.matchMedia.bind(window);
    window.matchMedia = (query) => (query.includes("standalone") ? { matches: true, addEventListener() {} } : real(query));
  });
  assert.equal(await page.locator("[data-install]:visible").count(), 2);
  for (const hash of ["#/", "#/read/32", "#/story/zal/poem"]) {
    await page.goto(`${url}${hash}`);
    await page.reload();
    await page.waitForSelector("main h1, main .row");
    assert.equal(await page.locator('a[href^="#/pdf"]').count(), 0, hash);
    assert.equal(await page.locator("[data-install]:visible, .offline:visible").count(), 0, hash);
  }
  await page.goto(`${url}#/pdf/40`);
  await page.getByText("There is nothing at this address").waitFor();
  assert.equal(await page.locator("#sheet").count(), 0);
});

test("a story ends with its wisdom, which leads to the verses", async () => {
  for (const lang of ["en", "fa"]) {
    await open("#/story/kaveh", { viewport: { width: 360, height: 760 } });
    if (lang !== "en") await choose(lang);
    assert.ok(await page.locator(".wisdom .couplet").count());
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), lang);
    await page.click(".wisdom a");
    await page.waitForSelector(".couplet.target");
    if (lang !== "fa") await page.context().close();
  }
});

test("a story shows its page of an old book, unless it cannot be loaded", async () => {
  await open("#/story/tahmuras", { viewport: { width: 360, height: 760 } });
  await page.locator(".old-page").scrollIntoViewIfNeeded();
  await page.waitForFunction(() => document.querySelector(".old-page img").naturalWidth > 500);
  assert.match(await page.locator(".old-page a").first().getAttribute("href"), /metmuseum\.org\/art\/collection\/search\/\d+$/);
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await page.context().route("**/miniatures/hushang.avif", (route) => route.abort());
  await page.evaluate(() => { location.hash = "#/story/hushang"; });
  await page.waitForFunction(() => document.querySelector(".old-page img")?.src.includes("hushang"));
  await page.evaluate(() => { document.querySelector(".old-page img").loading = "eager"; });
  await page.waitForFunction(() => document.querySelector(".old-page").hidden);
});

test("the credits show their details on a click", async () => {
  await open();
  assert.ok(!(await page.isVisible("#by-fa")));
  await page.click(".credit button");
  await page.mouse.move(5, 5);
  assert.match(await page.locator("#by-fa").innerText(), /Mohl/);
  await page.setViewportSize({ width: 360, height: 700 });
  for (const lang of ["en", "fa"]) {
    await choose(lang);
    for (const id of ["by-fa", "by-en", "by-simple"]) {
      await page.click(`[aria-describedby="${id}"]`);
      const box = await page.locator(`#${id}`).boundingBox();
      assert.ok(box.x >= 0 && box.x + box.width <= 360, `${id} ${lang} fits on a phone`);
    }
  }
});

test("nothing is wider than a phone's screen, and every picture loads", async () => {
  await open("", { viewport: { width: 360, height: 760 } });
  for (const hash of ["#/", "#/stories", "#/book", "#/story/yemen", "#/story/lonbak/poem", "#/pdf/40", "#/read/32", "#/calendar", "#/calendar/1405-1-1", "#/calendar/1405", "#/search/zal"]) {
    for (const lang of ["en", "fa"]) {
      await page.evaluate(() => { document.getElementById("main").innerHTML = ""; location.hash = "#/empty"; }); // so that nothing is left of the page before
      await page.goto(url + hash);
      await choose(lang);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      assert.ok(wide <= 0, `${hash} ${lang}: ${wide}px too wide`);
      const broken = await page.evaluate(() => [...document.images].filter((i) => i.complete && !i.naturalWidth).map((i) => i.src));
      assert.deepEqual(broken, []);
      assert.deepEqual(errors, [], `${hash} ${lang}`);
    }
  }
});

/** Waits until these files are in the saved copies. */
async function kept(...files) {
  for (let i = 0; i < 300; i++) {
    if (await page.evaluate(async (all) => (await Promise.all(all.map((f) => caches.match(f)))).every(Boolean), files)) return;
    await page.waitForTimeout(200);
  }
  assert.fail(`not saved: ${files}`);
}
/** As when the reader installs the app; waits until everything is saved. */
async function installed(films) {
  await page.evaluate((all) => { Object.defineProperty(navigator, "connection", { value: { saveData: !all } }); dispatchEvent(new Event("appinstalled")); }, films);
  await kept("complete");
}

test("a visit saves only what was opened; the installed app opens everything without internet", async () => {
  await open();
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.waitForFunction(() => navigator.serviceWorker.controller);
  assert.equal(await page.evaluate(() => caches.match("data/book/53.json").then(Boolean)), false);
  await installed(false);
  await page.context().setOffline(true);
  server.closeAllConnections();
  await page.goto(`${url}#/story/chess/poem`);
  await page.reload();
  await page.waitForSelector(".row");
  await page.waitForFunction(() => document.querySelector(".painting").naturalWidth > 0);
  await page.goto(`${url}#/read/679`);
  await page.waitForSelector("#s679 .row");
});

test("the website opens without internet what was opened before, also after a new version", async () => {
  let version = "1.0.0";
  const site = await startServer(0, (path) => (path === "/sw.js" ? readFileSync(new URL("../../web/sw.js", import.meta.url), "utf8").replace('VERSION = "dev"', `VERSION = "${version}"`) : undefined));
  const at = `http://127.0.0.1:${site.address().port}/`;
  const offline = async () => {
    await page.context().setOffline(true);
    site.closeAllConnections();
    await page.reload();
    await page.waitForSelector(".tale p");
    await page.context().setOffline(false);
  };
  try {
    page = await browser.newPage();
    errors = [];
    await page.goto(`${at}#/story/zal`); // the first visit, before there is a service worker
    await page.waitForSelector(".tale p");
    await kept("./", "js/main.js", "data/stories/fa.json", "img/zal.avif");
    await offline();
    version = "2.0.0";
    await page.evaluate(async () => {
      const registration = await navigator.serviceWorker.getRegistration();
      const changed = new Promise((done) => navigator.serviceWorker.addEventListener("controllerchange", done, { once: true }));
      await registration.update();
      await changed;
    });
    await page.waitForFunction(async () => !(await caches.keys()).includes("shahnameh-1.0.0"));
    await offline();
  } finally { site.close(); site.closeAllConnections(); }
});

test("a new version loads only what has changed, goes on after a failure, and keeps the films", async () => {
  const web = new URL("../../web/", import.meta.url);
  const files = readdirSync(web, { recursive: true, withFileTypes: true }).filter((f) => f.isFile()).map((f) => `${f.parentPath}/${f.name}`.slice(web.pathname.length).replace(/^\//, "")).filter((f) => !/^(pdf|lib|img\/share|listen)\//.test(f) && (!/^(films|voice|miniatures)\//.test(f) || /films\/(list|border|luri)|voice\/en(\.json|\/luri)|miniatures\/jamshid/.test(f)));
  const sum = (body) => createHash("sha1").update(body).digest("hex");
  let version = "1.0.0", broken = "", asked = [];
  const changed = { "/sw.js": () => readFileSync(new URL("sw.js", web), "utf8").replace('VERSION = "dev"', `VERSION = "${version}"`), "/css/style.css": () => `${readFileSync(new URL("css/style.css", web), "utf8")}/* ${version} */` };
  changed["/files.json"] = () => JSON.stringify({ ...Object.fromEntries(files.map((f) => [f, sum(changed[`/${f}`]?.() ?? readFileSync(new URL(f, web)))])), "listen/en/luri.mp3": "0" });
  const site = await startServer(0, (path) => { asked.push(path); return path === broken ? "" : changed[path]?.(); });
  const at = `http://127.0.0.1:${site.address().port}/`;
  try {
    page = await browser.newPage();
    await inEnglish();
    errors = [];
    const caches = () => page.evaluate(async () => Object.fromEntries(await Promise.all((await window.caches.keys()).map(async (k) => [k, (await (await window.caches.open(k)).keys()).length]))));
    const update = () => page.evaluate(async () => {
      const registration = await navigator.serviceWorker.getRegistration();
      await registration.update().catch(() => {});
      const worker = registration.installing;
      if (worker) await new Promise((done) => worker.addEventListener("statechange", () => /activated|redundant/.test(worker.state) && done()));
    });
    await page.goto(at);
    await page.evaluate(() => navigator.serviceWorker.ready);
    await page.waitForFunction(() => navigator.serviceWorker.controller);
    await installed(true);
    await kept("films/luri.json", "films/luri-1.avif", "voice/en.json", "voice/en/luri.mp3", "films-en");
    assert.deepEqual(asked.filter((path) => /^\/listen\/.*\.mp3$/.test(path)), [], "the long recordings are not saved in advance");
    await page.goto(`${at}#/story/zal/film`);
    await page.waitForFunction(() => document.getElementById("film-clock")?.textContent.includes("/"));
    await kept("films/zal.json", "films/zal-1.avif");

    [version, broken, asked] = ["2.0.0", "/css/style.css", []];
    await update();
    assert.ok((await caches())["shahnameh-1.0.0"], "the old version stays when an update fails");
    [broken, asked] = ["", []];
    await update();
    const now = await caches();
    assert.deepEqual(Object.keys(now).sort(), ["shahnameh-2.0.0", "shahnameh-films"]);
    assert.ok(now["shahnameh-films"] > 1);
    assert.ok(asked.includes("/css/style.css") && asked.length < 8, `loaded again: ${asked}`);

    await page.evaluate(() => { window.before = true; location.hash = "#/story/zal"; }); // the next page is already the new version
    await page.waitForFunction(() => !window.before && document.querySelector(".watch"));
    await page.click(".watch");
    await page.waitForFunction(() => document.getElementById("film-clock")?.textContent.includes("/"));

    await page.context().setOffline(true);
    site.closeAllConnections();
    await page.reload();
    await page.waitForFunction(() => document.getElementById("film-clock")?.textContent.includes("/"));
  } finally { site.close(); site.closeAllConnections(); }
});

/** Clicks a word of the verses, in the couplet that holds it. */
async function clickWord(word, options = {}) {
  const at = await page.evaluate((w) => {
    for (const span of document.querySelectorAll(".row .couplet span")) {
      const i = span.textContent.split(" ").indexOf(w);
      if (i < 0) continue;
      const range = document.createRange();
      const from = span.textContent.split(" ").slice(0, i).join(" ").length + (i ? 1 : 0);
      range.setStart(span.firstChild, from);
      range.setEnd(span.firstChild, from + w.length);
      if (range.getBoundingClientRect().bottom > innerHeight || range.getBoundingClientRect().top < 0) span.scrollIntoView({ block: "center" });
      const box = range.getBoundingClientRect();
      return { x: box.x + box.width / 2, y: box.y + box.height / 2 };
    }
  }, word);
  if (options.tap) await page.touchscreen.tap(at.x, at.y);
  else await page.mouse.click(at.x, at.y);
}

test("clicking a word of the poem shows its meaning, and Escape or a click outside closes it", async () => {
  await open("#/read/2");
  assert.match(await page.locator(".word-hint").innerText(), /Tap a word/);
  await clickWord("خرد");
  await page.waitForSelector("#meaning[open]");
  assert.equal(await page.locator("#meaning h2").innerText(), "خرد");
  assert.match(await page.locator("#meaning .word-text").innerText(), /عقل/);
  await page.keyboard.press("Escape");
  assert.equal(await page.locator("#meaning[open]").count(), 0);
  await clickWord("خرد");
  await page.waitForSelector("#meaning[open]");
  await page.click("#meaning h2");
  assert.equal(await page.locator("#meaning[open]").count(), 1, "a click inside keeps it open");
  await page.click(".word-hint");
  assert.equal(await page.locator("#meaning[open]").count(), 0, "a click outside closes it");
  await clickWord("خرد");
  await page.waitForSelector("#meaning[open]");
  await page.click("#meaning a");
  await page.waitForSelector(".meaning .entry");
  assert.equal(await page.locator("#meaning[open]").count(), 0, "it closes when the page changes");
  assert.match(await page.locator(".meaning").innerText(), /عقل/);
  await page.fill("#q", "شنیدن");
  await page.press("#q", "Enter");
  await page.waitForFunction(() => document.querySelector(".meaning")?.textContent.includes("گوش دادن"));
});

test("on a phone the meaning does not cover the word", async () => {
  await open("#/read/2", { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await clickWord("خرد", { tap: true });
  await page.waitForSelector("#meaning[open]");
  await page.waitForTimeout(700);
  assert.ok(await page.evaluate(() => { const [range] = CSS.highlights.get("word"); return range.getBoundingClientRect().bottom < document.querySelector("#meaning").getBoundingClientRect().top; }));
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), 0);
  await page.touchscreen.tap(195, 30);
  assert.equal(await page.locator("#meaning[open]").count(), 0, "a touch outside closes it");
});

test("only one hint of the footer is open at a time, and it goes away", async () => {
  await open();
  const shown = () => page.locator(".tip:visible").evaluateAll((all) => all.map((e) => e.id));
  const credits = page.locator(".credit button");
  await credits.nth(0).click();
  assert.deepEqual(await shown(), ["by-fa"]);
  await credits.nth(1).hover();
  assert.deepEqual(await shown(), ["by-en"]);
  await credits.nth(2).click();
  assert.deepEqual(await shown(), ["by-dictionary"]);
  await page.locator("#by-dictionary a").hover(); // its link can be reached
  await page.waitForTimeout(400);
  assert.deepEqual(await shown(), ["by-dictionary"]);
  await page.locator(".brand").hover();
  await page.waitForTimeout(400);
  assert.deepEqual(await shown(), []);
  await credits.nth(0).focus();
  await page.keyboard.press("Tab");
  await page.keyboard.press("Escape");
  assert.deepEqual(await shown(), []);
  await credits.last().focus();
  await page.keyboard.press("Escape");
  await page.keyboard.press("Enter");
  assert.deepEqual(await shown(), ["by-simple"]);
});

test("on a phone a tap opens a hint of the footer, and the next tap closes it", async () => {
  await open("", { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  const shown = () => page.locator(".tip:visible").evaluateAll((all) => all.map((e) => e.id));
  const credits = page.locator(".credit button");
  await credits.nth(0).tap();
  assert.deepEqual(await shown(), ["by-fa"]);
  await credits.nth(1).tap();
  assert.deepEqual(await shown(), ["by-en"]);
  await credits.nth(1).tap();
  assert.deepEqual(await shown(), []);
  await credits.last().tap();
  assert.deepEqual(await shown(), ["by-simple"]);
  await page.locator("#foot").tap({ position: { x: 4, y: 4 } });
  assert.deepEqual(await shown(), []);
});

const player = {
  title: () => page.locator(".player-title a").innerText(),
  playing: () => page.waitForFunction(() => document.querySelector('[data-player="play"]')?.title === "Pause" && Number(document.querySelector('[data-player="time"]').value) >= 1),
  stopped: () => page.waitForFunction(() => document.querySelector('[data-player="play"]')?.title === "Play"),
  to: (second) => page.locator('[data-player="time"]').evaluate((bar, x) => { bar.value = x; bar.dispatchEvent(new Event("input", { bubbles: true })); bar.dispatchEvent(new Event("change", { bubbles: true })); }, second),
  end: async () => player.to(await page.locator('[data-player="time"]').evaluate((bar) => bar.max - 1)),
};
test("a story told aloud goes on while other pages are read, stops for a film, and speaks the language of the app", async () => {
  await open("#/story/akvan");
  assert.ok(await page.locator("#player").isHidden());
  await page.click("[data-listen]");
  await player.playing();
  assert.match(await page.locator("[data-listen]").innerText(), /Pause/);
  await page.evaluate(() => { location.hash = "#/calendar"; });
  await page.waitForSelector(".month");
  await player.to(20);
  await page.waitForFunction(() => Number(document.querySelector('[data-player="time"]').value) >= 21);
  await page.selectOption("#language", "fa");
  await page.waitForFunction(() => /[\u0600-\u06ff]/.test(document.querySelector(".player-title").innerText));
  assert.ok(await page.locator('[data-player="time"]').evaluate((bar) => bar.value > 10)); // about the same place in the other language
  await page.selectOption("#language", "en");
  await page.waitForFunction(() => /[a-z]/i.test(document.querySelector(".player-title").innerText));
  await player.playing();
  await page.evaluate(() => { location.hash = "#/story/akvan/film"; });
  await page.waitForSelector('#film-play[aria-label="Stop"]');
  await player.stopped();
  await page.click('[data-player="play"]');
  await page.waitForSelector('#film-play[aria-label="Play"]');
});

test("after a story the player stops, unless all are to be told", async () => {
  await open("#/story/akvan");
  await page.click("[data-listen]");
  await player.playing();
  await player.end();
  await player.stopped();
  assert.equal(await player.title(), await page.locator("h1 span").first().innerText());
  await page.evaluate(() => { location.hash = "#/stories"; });
  await page.click("[data-all]");
  await player.playing();
  const first = await player.title();
  await player.end();
  await page.waitForFunction((x) => document.querySelector(".player-title a").innerText !== x, first);
  await page.click('[data-player="list"]');
  assert.ok(await page.locator("#player li").count() > 90);
  assert.equal(await page.evaluate(() => JSON.parse(localStorage.getItem("shahnameh.player"))?.after), undefined); // the choice of the reader has not changed
});

test("listening plays the full text, marks its paragraph, goes on where it stopped, and says when it cannot", async () => {
  const web = new URL("../../web/", import.meta.url), asked = [];
  // As a long recording, that of a film is taken, with equal paragraphs; the story of Chess has none.
  const count = JSON.parse(readFileSync(new URL("data/stories/en.json", web), "utf8")).akvan.length;
  const index = (each) => JSON.stringify({ akvan: { seconds: each * count, from: Array.from({ length: count }, (_, i) => i * each) } });
  let broken = false;
  const site = await startServer(0, (path) => {
    asked.push(path);
    if (path === "/listen/en.json") return index(6);
    if (path === "/listen/fa.json") return index(5);
    if (path.startsWith("/listen/")) return broken ? "" : readFileSync(new URL(path.slice(1).replace("listen/", "voice/"), web));
  });
  const at = `http://127.0.0.1:${site.address().port}/`, place = () => page.evaluate(() => JSON.parse(localStorage["shahnameh.places"] ?? "{}").akvan);
  const marked = (n) => page.waitForFunction((i) => { const all = [...document.querySelectorAll(".tale p")]; return all[i].ariaCurrent === "true" && all.filter((p) => p.ariaCurrent).length === 1; }, n);
  try {
    page = await browser.newPage();
    errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    await inEnglish();
    await page.goto(`${at}#/story/akvan`);
    await page.evaluate(() => navigator.serviceWorker.ready);
    await page.waitForFunction(() => navigator.serviceWorker.controller);
    await page.click("[data-listen]");
    await player.playing();
    await marked(0);
    assert.ok(asked.includes("/listen/en/akvan.mp3") && !asked.includes("/voice/en/akvan.mp3"));
    await player.to(26);
    await marked(4);
    await page.selectOption("#language", "fa"); // the same paragraph in the other language
    await page.waitForFunction(() => document.documentElement.lang === "fa" && Number(document.querySelector('[data-player="time"]').value) >= 21);
    await marked(4);
    await page.selectOption("#language", "en");
    await page.waitForFunction(() => /[a-z]/i.test(document.querySelector(".player-title").innerText));
    await player.to(38);
    await marked(6);
    await page.click('[data-player="close"]');
    assert.equal(await page.locator(".tale [aria-current]").count(), 0);
    assert.ok(Math.floor(await place() * count) === 6, `${await place()}`);

    broken = true; // no connection
    await page.reload();
    await page.waitForSelector(".tale p");
    await page.click("[data-listen]");
    await page.getByText("The recording could not be opened").waitFor();
    broken = false;
    await page.click('[data-player="play"]');
    await page.waitForFunction(() => document.querySelector('[data-player="time"]').value >= 38);
    await player.playing();
    await marked(6);
    await page.locator('[data-player="time"]').evaluate((bar) => { bar.value = bar.max - 1; bar.dispatchEvent(new Event("change", { bubbles: true })); });
    await player.stopped();
    assert.equal(await place(), undefined, "forgotten at the end");
    assert.equal(await page.evaluate(async () => (await Promise.all((await caches.keys()).map(async (k) => (await (await caches.open(k)).keys()).map((r) => r.url)))).flat().filter((u) => /listen.*mp3/.test(u)).length), 0, "not kept");

    await page.evaluate(() => { location.hash = "#/story/chess"; });
    await page.click('[data-listen="chess"]');
    await player.playing();
    assert.ok(asked.includes("/voice/en/chess.mp3") && !asked.includes("/listen/en/chess.mp3"), "without a long recording, that of the film");
    assert.equal(await page.locator(".tale [aria-current]").count(), 0);
  } finally { site.close(); site.closeAllConnections(); }
});

test("the installed app asks whether to keep the long recordings, tells them without internet, and removes them again", async () => {
  const web = new URL("../../web/", import.meta.url), asked = [];
  const count = JSON.parse(readFileSync(new URL("data/stories/en.json", web), "utf8")).akvan.length, one = (mark) => ({ seconds: 6 * count, from: Array.from({ length: count }, (_, i) => i * 6), mark });
  const sound = readFileSync(new URL("voice/en/akvan.mp3", web));
  const site = await startServer(0, (path) => {
    asked.push(path);
    if (path === "/files.json") return JSON.stringify({ "voice/en.json": "0" });
    if (path.startsWith("/listen/")) return path.endsWith(".json") ? JSON.stringify({ akvan: one(1), chess: one(2) }) : sound;
  });
  const at = `http://127.0.0.1:${site.address().port}/`;
  const told = () => page.evaluate(async () => (await (await caches.open("shahnameh-told")).keys()).map((r) => r.url.replace(/.*listen/, "listen")).sort());
  const recordings = () => asked.filter((path) => /^\/listen\/.*mp3$/.test(path));
  try {
    page = await browser.newPage();
    page.setDefaultTimeout(15000);
    errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    await inEnglish();
    await page.addInitScript(() => {
      const real = window.matchMedia.bind(window);
      window.matchMedia = (query) => (query.includes("standalone") ? { matches: true, addEventListener() {} } : real(query));
    });
    await page.goto(at);
    await page.locator("#install-help[open]").getByText("Keep the full stories").waitFor();
    assert.deepEqual(recordings(), [], "not before the reader has said so");
    await page.click('#install-help [data-told="yes"]');
    await page.locator("#told").getByText("All stories, read aloud in English").waitFor();
    assert.deepEqual(await told(), ["listen/en/akvan.mp3?1", "listen/en/chess.mp3?2"]);
    assert.equal(recordings().length, 2);

    await page.context().setOffline(true);
    site.closeAllConnections();
    await page.goto(`${at}#/story/akvan`);
    await page.reload();
    await page.click('[data-listen="akvan"]');
    await player.playing();
    await player.to(26);
    await page.waitForFunction(() => document.querySelectorAll(".tale p")[4].ariaCurrent === "true");
    await page.context().setOffline(false);

    await page.goto(`${at}#/`);
    assert.equal(await page.locator("#install-help[open]").count(), 0, "asked only once");
    await page.click('#told [data-told="no"]');
    await page.locator("#told").getByText("Keep the full stories").waitFor();
    await page.waitForFunction(async () => (await (await caches.open("shahnameh-told")).keys()).length === 0);
    await choose("fa"); // the other language has a question of its own
    await page.locator("#install-help[open] [data-told='no']").click();
    assert.equal(await page.locator("#told").getAttribute("hidden"), null);
  } finally { site.close(); site.closeAllConnections(); }
});
