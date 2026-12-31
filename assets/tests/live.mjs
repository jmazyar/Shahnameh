// live.mjs — checks the published site.
//   cd assets && npm run live          (another address: npm run live -- https://example.org/)
// Compares its files with web/, then opens a film and the search in each language.
import { chromium } from "playwright";
import { readdir, readFile } from "node:fs/promises";

const url = process.argv[2] ?? "https://jmazyar.github.io/Shahnameh/";
const web = new URL("../../web/", import.meta.url);
const STAMPED = ["sw.js"]; // the Publish workflow writes the commit into it

const files = (await readdir(web, { recursive: true, withFileTypes: true })).filter((f) => f.isFile() && !f.name.startsWith("."))
  .map((f) => `${f.parentPath}/${f.name}`.slice(web.pathname.length).replace(/^\/+/, ""));
const wrong = [], left = files.filter((f) => !STAMPED.includes(f));
const total = left.length;
await Promise.all(Array.from({ length: 12 }, async () => {
  for (let f; (f = left.pop());) {
    try {
      const answer = await fetch(new URL(f, url), { signal: AbortSignal.timeout(60000) });
      if (!answer.ok) wrong.push(`${f}: ${answer.status}`);
      else if (!Buffer.from(await answer.arrayBuffer()).equals(await readFile(new URL(f, web)))) wrong.push(`${f}: not the same as here`);
    } catch (error) { wrong.push(`${f}: ${error.message}`); }
  }
}));
// The pages for search engines are made while publishing.
const listed = [...(await (await fetch(new URL("sitemap.xml", url))).text()).matchAll(/<loc>(.*?)<\/loc>/g)].map((m) => m[1]);
const pages = [...listed];
await Promise.all(Array.from({ length: 12 }, async () => {
  for (let p; (p = pages.pop());) {
    const answer = await fetch(p, { method: "HEAD", signal: AbortSignal.timeout(60000) }).catch((error) => ({ status: error.message }));
    if (!answer.ok) wrong.push(`${p}: ${answer.status}`);
  }
}));
console.log(`sitemap: ${listed.length} pages`);
console.log(`version ${(await (await fetch(new URL("sw.js", url))).text()).match(/VERSION = "(.*?)"/)?.[1]}: ${total} files compared, ${wrong.length} wrong`);
for (const w of wrong) console.log(`  ${w}`);

const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] });
await Promise.all(["en", "fa"].map(async (lang) => {
  const page = await browser.newPage();
  page.on("pageerror", (e) => wrong.push(`${lang}: ${e.message}`));
  let voice = "the device's voice";
  page.on("response", (r) => { if (r.url().endsWith(".mp3")) voice = `a recorded voice (${r.status()})`; });
  try {
    await page.addInitScript((l) => localStorage.setItem("shahnameh.lang", JSON.stringify(l)), lang);
    await page.goto(`${url}#/story/zal/film`);
    await page.waitForSelector("#caption:not(:empty)");
    await page.waitForTimeout(2000);
    await page.goto(`${url}#/search/${encodeURIComponent("خرد")}`);
    await page.waitForSelector(".meaning .entry");
    await page.waitForSelector("#results .hit-fa");
    console.log(`${lang}: the film plays with ${voice}, the search finds verses and meanings`);
  } catch (error) { wrong.push(`${lang}: ${error.message.split("\n")[0]}`); console.log(wrong.at(-1)); }
}));
await browser.close();
process.exitCode = wrong.length ? 1 : 0;
