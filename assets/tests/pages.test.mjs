// Tests of the pages for search engines (tools/pages.mjs).   node --test assets/tests/pages.test.mjs
import assert from "node:assert/strict";
import { test } from "node:test";
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { pathToFileURL } from "node:url";
import { writePages } from "../tools/pages.mjs";

const web = new URL("../../web/", import.meta.url);

test("every story has a page in both languages, and the sitemap lists them all", async () => {
  const folder = mkdtempSync(join(tmpdir(), "pages-"));
  const out = pathToFileURL(`${folder}/`);
  try {
    const pages = await writePages(out);
    const { stories } = JSON.parse(readFileSync(new URL("data/index.json", web), "utf8"));
    assert.equal(pages.length, 2 * (stories.length + 1));
    const titles = new Set();
    const sitemap = readFileSync(new URL("sitemap.xml", out), "utf8");
    for (const page of pages) {
      const html = readFileSync(new URL(`${page}index.html`, out), "utf8");
      assert.ok(sitemap.includes(`<loc>https://jmazyar.github.io/Shahnameh/${page}</loc>`), page);
      assert.ok(html.includes(`<link rel="canonical" href="https://jmazyar.github.io/Shahnameh/${page}">`), page);
      assert.ok(existsSync(new URL(html.match(/og:image" content="https:\/\/jmazyar\.github\.io\/Shahnameh\/(.*?)"/)[1], web)), `${page}: the picture for shared links`);
      titles.add(html.match(/<title>(.*?)<\/title>/)[1]);
      assert.doesNotMatch(html, /undefined|\[object/, page);
      const root = new URL(html.match(/<base href="(.*?)">/)[1], new URL(page, out)); // where the page's links start
      assert.equal(root.href, out.href, page);
      for (const [, to] of html.matchAll(/(?:href|src)="(?!https?:|#)([^"]+)"/g)) {
        if (/^(\.\.\/)+$/.test(to)) continue;
        assert.ok(existsSync(new URL(to.endsWith("/") ? `${to}index.html` : to, to.endsWith("/") ? out : web)), `${page}: ${to}`);
      }
    }
    assert.equal(titles.size, pages.length, "every page has a title of its own");
    assert.match(readFileSync(new URL("fa/story/zal/index.html", out), "utf8"), /<html lang="fa" dir="rtl">.*سام بزرگ/s);
  } finally { rmSync(folder, { recursive: true }); }
});
