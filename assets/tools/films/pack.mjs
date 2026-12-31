// pack.mjs — paints the pieces of a film with a browser and packs them on sheets. Used by make.py.
//   node pack.mjs out/ID        reads out/ID.pieces.json and out/ID.film.json; writes out/ID-1.png … and out/ID.places.json
import { chromium } from "playwright";
import { readFile, writeFile } from "node:fs/promises";
import { seen } from "./seen.mjs";

const names = process.argv.slice(2);
const browser = await chromium.launch();

async function pack(name) {
  const pieces = JSON.parse(await readFile(`${name}.pieces.json`, "utf8"));
  const page = await browser.newPage();
  await page.setContent('<svg xmlns="http://www.w3.org/2000/svg" id="measure" width="10" height="10"></svg>');
  const film = JSON.parse(await readFile(`${name}.film.json`, "utf8"));
  const cuts = await page.evaluate(async (pieces) => {
    const svg = document.querySelector("#measure"), cut = (window.cut = []);
    for (const { svg: art, defs, size } of pieces) {
      svg.innerHTML = `<defs>${defs}</defs><g>${art}</g>`;
      const b = svg.lastChild.getBBox();
      const x = Math.max(-2600, Math.floor(b.x - 8)), y = Math.max(-2600, Math.floor(b.y - 8));
      const w = Math.min(3400, Math.ceil(b.x + b.width + 8 - x)), h = Math.min(3400, Math.ceil(b.y + b.height + 8 - y));
      const [W, H] = [Math.ceil(w * size), Math.ceil(h * size)];
      const image = new Image();
      image.src = URL.createObjectURL(new Blob([`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x} ${y} ${w} ${h}" width="${W}" height="${H}"><defs>${defs}</defs>${art}</svg>`], { type: "image/svg+xml" }));
      await image.decode();
      const canvas = new OffscreenCanvas(W, H), ctx = canvas.getContext("2d", { willReadFrequently: true });
      ctx.drawImage(image, 0, 0);
      URL.revokeObjectURL(image.src);
      // without the empty edges
      const { data } = ctx.getImageData(0, 0, W, H);
      let [l, t, r, d] = [W, H, 0, 0];
      for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (data[(j * W + i) * 4 + 3] > 3) { if (i < l) l = i; if (i > r) r = i; if (j < t) t = j; if (j > d) d = j; }
      cut.push({ canvas, l, t, w: r - l + 1, h: d - t + 1, left: x + l / size, top: y + t / size, size });
    }
    return cut.map(({ canvas, ...box }) => box);
  }, pieces);
  // what is never on the stage is left out (the border has no film)
  const boxes = film && seen(film, cuts).map((box) => box ?? [0, 0, 1, 1]);
  const { places, sheets } = await page.evaluate(async (boxes) => {
    const SIDE = 4096, GAP = 3, cut = window.cut;
    boxes?.forEach(([l, t, r, b], i) => { const c = cut[i]; Object.assign(c, { l: c.l + l, t: c.t + t, w: r - l, h: b - t, left: c.left + l / c.size, top: c.top + t / c.size }); });
    // The pieces come in the order of the film; a sheet holds those of a few shots, so that a phone need not keep them all.
    const AREA = 9e6, order = [];
    let some = [], area = 0;
    const close = () => { order.push(some.sort((a, b) => cut[b].h - cut[a].h)); some = []; area = 0; };
    cut.forEach((c, i) => { some.push(i); area += c.w * c.h; if (area > AREA) close(); });
    if (some.length) close();
    const places = [], sizes = [];
    for (const pieces of order) {
      let sheet = sizes.push({ w: 0, h: 0 }) - 1;
      const rows = []; // of pieces of about the same height; a piece goes on the first row with room
      for (const i of pieces) {
        const c = cut[i];
        let row = rows.find((r) => r.x + c.w <= SIDE && c.h <= r.h);
        if (!row) {
          if (sizes[sheet].h + c.h > SIDE) sheet = sizes.push({ w: 0, h: 0 }) - 1;
          rows.push((row = { sheet, x: 0, y: sizes[sheet].h, h: c.h }));
          sizes[sheet].h += c.h + GAP;
        }
        places[i] = [row.sheet, row.x, row.y, c.w, c.h, +c.left.toFixed(2), +c.top.toFixed(2), +c.size.toFixed(3)];
        row.x += c.w + GAP;
        sizes[row.sheet].w = Math.max(sizes[row.sheet].w, row.x);
      }
    }
    const sheets = [];
    for (const [n, { w, h }] of sizes.entries()) {
      const canvas = Object.assign(document.createElement("canvas"), { width: w, height: h }), ctx = canvas.getContext("2d");
      places.forEach((p, i) => { if (p[0] === n) ctx.drawImage(cut[i].canvas, cut[i].l, cut[i].t, cut[i].w, cut[i].h, p[1], p[2], p[3], p[4]); });
      sheets.push(canvas.toDataURL("image/png").split(",")[1]);
    }
    return { places, sheets };
  }, boxes);
  for (const [i, sheet] of sheets.entries()) await writeFile(`${name}-${i + 1}.png`, Buffer.from(sheet, "base64"));
  await writeFile(`${name}.places.json`, JSON.stringify(places));
  await page.close();
}
for (const name of names) await pack(name);
await browser.close();
