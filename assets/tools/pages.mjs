// pages.mjs — writes a page of its own for every story in both languages, and the sitemap, so that search engines find them.
//   node assets/tools/pages.mjs FOLDER
// The app shows everything in one page, after the # of its address, and search engines leave that part out.
// The Publish workflow runs this in its copy of web/. The pages are not kept in the project:
//   story/ID/  stories/          in English
//   fa/story/ID/  fa/stories/    in Persian
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { pathToFileURL } from "node:url";

const SITE = "https://jmazyar.github.io/Shahnameh/";
const web = new URL("../../web/", import.meta.url);
// The app's own code makes the pages. It expects a browser: here is as much of one as it needs.
globalThis.fetch = async (path) => ({ ok: true, json: async () => JSON.parse(await readFile(new URL(path, web), "utf8")) });
globalThis.matchMedia = () => ({ matches: false });
globalThis.addEventListener ??= () => {};
globalThis.document ??= { addEventListener() {} };
const { LANGUAGES, WORDS } = await import(new URL("js/words.js", web));
const { loadIndex, loadStories, loadWisdom } = await import(new URL("js/data.js", web));
const { esc } = await import(new URL("js/html.js", web));
const views = await import(new URL("js/views.js", web));

/** The address of a page below the site's own. */
const at = (lang, page) => `${lang === "en" ? "" : `${lang}/`}${page}/`;

/** A whole page. Its links to the app take its language along. */
function whole({ lang, page, title, description, picture, body }) {
  const t = WORDS[lang];
  const others = Object.entries(LANGUAGES);
  const base = "../".repeat(at(lang, page).split("/").length - 1);
  const html = `<!doctype html>
<html lang="${lang}" dir="${lang === "fa" ? "rtl" : "ltr"}">
<head>
<meta charset="utf-8">
<base href="${base}">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>${esc(title)}</title>
<meta name="description" content="${esc(description)}">
<link rel="canonical" href="${SITE}${at(lang, page)}">
${others.map(([l]) => `<link rel="alternate" hreflang="${l}" href="${SITE}${at(l, page)}">`).join("\n")}
<link rel="alternate" hreflang="x-default" href="${SITE}${at("en", page)}">
<meta property="og:type" content="article">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(description)}">
<meta property="og:url" content="${SITE}${at(lang, page)}">
<meta property="og:image" content="${SITE}img/share/${picture}.jpg">
<meta name="theme-color" content="#101f52">
<link rel="icon" href="icons/mark-96.png" type="image/png">
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/style.css">
<script>addEventListener("click", (e) => { if (e.target.closest?.('a[href^="#"]')) try { localStorage.setItem("shahnameh.lang", '"${lang}"'); } catch {} });</script>
</head>
<body>
<header id="top">${views.header({ lang, page: "stories" }).replace(/<select.*<\/select>/s, "")}</header>
<main id="main">${body}</main>
<footer id="foot"><span>${t.by}</span>${others.map(([l, name]) => `<a href="${at(l, page)}" lang="${l}" hreflang="${l}"${l === lang ? ' aria-current="page"' : ""}>${name}</a>`).join("")}</footer>
</body>
</html>
`;
  // Links to a story and to the list lead to these pages; all others open the app. Listening works in the app only.
  return html.replace(/ ?<button[^>]* data-listen=.*?<\/button>/gs, "").replace(/href="#\/(story\/[\w-]+|stories)"/g, (_, to) => `href="${at(lang, to)}"`);
}

/** Writes all pages into the folder `out` (a file URL) and returns their addresses. */
export async function writePages(out) {
  const pages = [];
  const write = async (page) => {
    const folder = new URL(at(page.lang, page.page), out);
    await mkdir(folder, { recursive: true });
    await writeFile(new URL("index.html", folder), whole(page));
    pages.push(at(page.lang, page.page));
  };
  const wisdom = await loadWisdom();
  for (const lang of Object.keys(LANGUAGES)) {
    const t = WORDS[lang], index = await loadIndex(lang), texts = await loadStories(lang);
    await write({ lang, page: "stories", picture: "app", title: t.storiesTitle, description: t.sub, body: views.stories({ index, lang, only: "all" }).replace(/<p class="filter">.*?<\/p>/s, "") });
    for (const story of index.stories) {
      const body = views.story({ index, story, text: texts[story.id], wisdom: wisdom[story.id], lang, view: "both" }).replace(/<p class="swipe-hint">.*?<\/p>/s, "");
      await write({ lang, page: `story/${story.id}`, picture: story.id, title: `${story.title} | ${t.storyTitle}`, description: `${story.blurb} ${t.storyAbout}`, body });
    }
  }
  await writeFile(new URL("sitemap.xml", out), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${["", ...pages].map((p) => `<url><loc>${SITE}${p}</loc></url>`).join("\n")}
</urlset>
`);
  return pages;
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) {
  if (!process.argv[2]) throw new Error("Say which folder: node assets/tools/pages.mjs FOLDER");
  console.log(`${(await writePages(pathToFileURL(`${process.argv[2]}/`))).length} pages and sitemap.xml`);
}
