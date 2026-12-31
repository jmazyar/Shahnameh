// render.mjs — turns out/NAME.svg into out/NAME.png with a browser. Used by paint.py.
import { chromium } from "playwright";
import { readFile } from "node:fs/promises";

const names = process.argv.slice(2);
const out = new URL("out/", import.meta.url);
const font = (await readFile(new URL("../../../web/fonts/notonastaliqurdu-400-arabic.woff2", import.meta.url))).toString("base64");  // for the verses in the paintings
const browser = await chromium.launch();
async function work() {
  for (let name; (name = names.shift()); ) {
    const svg = await readFile(new URL(`${name}.svg`, out), "utf8");
    const [, width, height] = svg.match(/width="(\d+)" height="(\d+)"/).map(Number);
    const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2 });
    await page.setContent(`<style>@font-face{font-family:Panel;src:url(data:font/woff2;base64,${font})}</style><body style="margin:0">${svg}`);
    await page.evaluate(() => document.fonts.load("20px Panel", "شاه"));
    await page.screenshot({ path: new URL(`${name}.png`, out).pathname });
    await page.close();
  }
}
await Promise.all([work(), work(), work()]);
await browser.close();
