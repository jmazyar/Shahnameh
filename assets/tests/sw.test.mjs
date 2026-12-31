// Tests for web/sw.js — the files kept for offline use. Run with:  cd assets && npm test
// A file the app needs but sw.js does not list is silently missing offline.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import vm from "node:vm";

const web = new URL("../../web/", import.meta.url);
const source = readFileSync(new URL("sw.js", web), "utf8");

/** The FILES list, as sw.js itself makes it. */
const files = new Set(vm.runInNewContext(`${source}\nFILES`, { self: { addEventListener() {} } }));
const filesIn = (dir, ext) => readdirSync(new URL(dir, web)).filter((f) => ext.test(f)).map((f) => `${dir}${f}`);

test("every file sw.js lists exists", () => {
  for (const file of files) if (file !== "./") assert.ok(existsSync(new URL(file, web)), `sw.js lists ${file}, which is not in web/`);
});

test("every file the app loads is kept for offline use", () => {
  const needed = [
    "index.html", "manifest.webmanifest", "films/list.json", "films/border.avif",
    ...filesIn("js/", /\.js$/), ...filesIn("js/words/", /\.js$/), ...filesIn("data/", /\.json$/), ...filesIn("data/tales/", /\.json$/), ...filesIn("data/stories/", /\.json$/), ...filesIn("css/", /\.css$/), ...filesIn("fonts/", /\.woff2$/),
    ...filesIn("icons/", /\.(svg|png)$/), ...filesIn("img/", /\.(svg|avif)$/), ...filesIn("img/months/", /\.avif$/), ...filesIn("data/book/", /\.json$/),
  ];
  assert.deepEqual(needed.filter((f) => !files.has(f)), [], "add these to FILES in web/sw.js");
  assert.deepEqual([...files].filter((f) => /^(pdf|lib)\//.test(f)), [], "the printed book is on the website only");
  assert.deepEqual([...files].filter((f) => f.startsWith("listen/")), [], "the long recordings are saved only when the reader wants them");
});

test("the installed app answers from its saved files, without the network, and the website from the network", async () => {
  const listeners = {}, asked = [];
  let complete = true;
  const saved = { match: async (request) => ((request === "complete" && complete) || request.url?.endsWith("/js/main.js") ? "saved" : undefined), put: async () => {} };
  vm.runInNewContext(source.replace('VERSION = "dev"', 'VERSION = "1.0.0"'), {
    self: { addEventListener: (name, f) => { listeners[name] = f; } }, location: { origin: "https://x" }, URL, Response, setTimeout: (f, ms) => setTimeout(f, ms).unref(),
    caches: { open: async () => saved }, fetch: async (request) => { asked.push(request.url); return new Response("new"); },
  });
  const ask = (path) => new Promise((resolve) => listeners.fetch({ request: { method: "GET", url: `https://x/${path}` }, waitUntil() {}, respondWith: resolve }));
  assert.equal(await ask("js/main.js"), "saved");
  assert.deepEqual(asked, []);
  assert.equal(await (await ask("js/other.js")).text(), "new");
  assert.deepEqual(asked, ["https://x/js/other.js"]);
  complete = false; // on the website, where not everything is saved
  assert.equal(await (await ask("js/main.js")).text(), "new");
});

test("a part of a recording is cut from the whole, which is kept", async () => {
  const listeners = {}, kept = new Map();
  vm.runInNewContext(source, {
    self: { addEventListener: (name, f) => { listeners[name] = f; } }, location: { origin: "https://x" }, URL, Request, Response, setTimeout: (f, ms) => setTimeout(f, ms).unref(),
    caches: { open: async () => ({ match: async (r) => kept.get(r.url ?? r)?.clone(), put: async (r, response) => { kept.set(r.url, response); } }) },
    fetch: async (r) => { assert.equal(r.headers.get("range"), null); return new Response("0123456789"); },
  });
  const ask = (range) => new Promise((resolve) => listeners.fetch({ request: new Request("https://x/voice/fa/zal.mp3?kept", { headers: range ? { range } : {} }), waitUntil() {}, respondWith: resolve }));
  const part = await ask("bytes=2-4");
  assert.deepEqual([part.status, part.headers.get("content-range"), await part.text()], [206, "bytes 2-4/10", "234"]);
  assert.equal(await (await ask("bytes=7-")).text(), "789");
  assert.equal((await ask("bytes=10-")).status, 416);
  assert.equal(await (await ask()).text(), "0123456789");
  assert.ok(kept.has("https://x/voice/fa/zal.mp3"));
  listeners.fetch({ request: new Request("https://x/listen/fa/zal.mp3", { headers: { range: "bytes=2-4" } }), respondWith: () => assert.fail("the browser itself plays a long recording, part by part") });
});

test("the Publish workflow can write the version", () => {
  assert.match(source, /^const VERSION = "dev";/m);
});
