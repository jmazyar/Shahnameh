// screenshots.mjs — takes the two pictures used in the README.
//   cd assets && npm run screenshots          (saves them in assets/screenshots)
import { chromium } from "playwright";
import { mkdir, writeFile } from "node:fs/promises";
import { startServer } from "../serve.mjs";

const out = process.argv[2] ?? "screenshots";
await mkdir(out, { recursive: true });
const server = await startServer(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const browser = await chromium.launch();

async function shoot(name, hash, { width = 1360, height = 860, scale = 1 } = {}) {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: scale });
  await page.addInitScript(() => localStorage.setItem("shahnameh.lang", '"en"'));
  await page.goto(url + hash);
  await page.waitForSelector("main h1");
  await page.evaluate(() => document.fonts.ready);
  await page.waitForFunction(() => [...document.images].every((i) => i.complete || i.getBoundingClientRect().top > innerHeight));
  await page.waitForTimeout(300);
  const picture = (await page.screenshot()).toString("base64");
  await page.goto("about:blank");
  // WebP: about a quarter of the size of a PNG
  const webp = await page.evaluate(async (data) => {
    const image = new Image();
    image.src = `data:image/png;base64,${data}`;
    await image.decode();
    const canvas = Object.assign(document.createElement("canvas"), { width: image.width, height: image.height });
    canvas.getContext("2d").drawImage(image, 0, 0);
    return canvas.toDataURL("image/webp", 0.88).split(",")[1];
  }, picture);
  await writeFile(`${out}/${name}.webp`, webp, "base64");
  await page.context().close();
  console.log(`${out}/${name}.webp`);
}
await Promise.all([
  shoot("home", "#/"),
  shoot("phone", "#/story/yemen", { width: 390, height: 844, scale: 2 }),
]);
await browser.close();
server.close();
