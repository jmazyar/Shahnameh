// pdf-view.js — the printed Persian book: shows one page of the PDF at a time. Only the parts of the
// file that a page needs are loaded. Reading the PDF is done by PDF.js (lib/pdfjs), loaded when first used.
import { WORDS } from "./words.js";
import { esc, num } from "./html.js";

const FILE = "pdf/Shahnameh-Ferdowsi.pdf";
export const PAGES = 1973;
const ZOOMS = [1, 1.35, 1.8, 2.5];

/** The printed book is part of the website only: the installed app does not have it. */
export const hasPrintedBook = () => !matchMedia("(display-mode: standalone)").matches;

export const pageNumber = (text) => Math.min(PAGES, Math.max(1, Math.round(Number(text)) || 1));

let book, zoom = 0, wanted = 0;
function open() {
  book ??= (async () => {
    const pdfjs = await import("../lib/pdfjs/pdf.min.mjs");
    pdfjs.GlobalWorkerOptions.workerSrc = new URL("../lib/pdfjs/pdf.worker.min.mjs", import.meta.url).href;
    return pdfjs.getDocument({ url: FILE, disableAutoFetch: true, disableStream: true, isEvalSupported: false }).promise;
  })();
  book.catch(() => { book = null; }); // so that trying again really tries again
  return book;
}

export function pdfPage({ index, lang, page }) {
  const t = WORDS[lang];
  // The book is Persian: its next page lies to the left.
  return `<section class="paper full pdf"><h1>${t.pdfTitle}</h1><p class="intro">${t.pdfText}</p>
<form id="pdf-go"><label>${t.chapter} <select id="pdf-chapter">${index.chapters.map((c) => `<option value="${c.sections[0].page}">${num(c.id, lang)}. ${esc(c.title)}</option>`).join("")}</select></label>
<label>${t.pdfGo} <input id="pdf-number" inputmode="numeric" maxlength="4" autocomplete="off" value="${page}" required></label>
<span class="zoom"><button type="button" class="button red-line" data-zoom="-1" aria-label="${t.zoomOut}">−</button><button type="button" class="button red-line" data-zoom="1" aria-label="${t.zoomIn}">+</button></span>
<a href="${FILE}" download>${t.pdfSave}</a></form>
<nav class="pdf-turn" dir="rtl"></nav>
<div id="sheet" tabindex="0" aria-busy="true"></div><p id="pdf-status" role="status">${t.loading}</p>
<p class="swipe-hint">${t.swipe}</p></section>`;
}

/** Draws a page into the open PDF view. */
export async function showPdfPage(index, lang, page) {
  const t = WORDS[lang];
  const mine = ++wanted;
  const [sheet, status] = [document.querySelector("#sheet"), document.querySelector("#pdf-status")];
  const link = (n, turn, text) => (n >= 1 && n <= PAGES ? `<a class="button red-line" href="#/pdf/${n}" data-turn="${turn}" lang="${lang}" dir="auto">${text}</a>` : "<span></span>");
  const turned = document.activeElement?.closest?.(".pdf-turn [data-turn]")?.dataset.turn;
  document.querySelector(".pdf-turn").innerHTML = `${link(page - 1, "prev", t.pdfPrev)}<b dir="${lang === "fa" ? "rtl" : "ltr"}">${num(page, lang)} / ${num(PAGES, lang)}</b>${link(page + 1, "next", t.pdfNext)}`;
  if (turned) document.querySelector(`.pdf-turn [data-turn="${turned}"]`)?.focus({ preventScroll: true }); // for turning on with the keyboard
  document.querySelector("#pdf-number").value = page;
  const chapter = index.chapters.findLast((c) => c.sections[0].page <= page) ?? index.chapters[0];
  document.querySelector("#pdf-chapter").value = chapter.sections[0].page;
  sheet.setAttribute("aria-busy", "true");
  const slow = setTimeout(() => { if (mine === wanted) status.textContent = t.loading; }, 300);
  try {
    const pdf = await open();
    const leaf = await pdf.getPage(page);
    if (mine !== wanted || !sheet.isConnected) return;
    const plain = leaf.getViewport({ scale: 1 });
    const width = Math.min(sheet.clientWidth, 860) * ZOOMS[zoom];
    const viewport = leaf.getViewport({ scale: (width / plain.width) * Math.min(devicePixelRatio || 1, 2) });
    const canvas = document.createElement("canvas");
    Object.assign(canvas, { width: Math.round(viewport.width), height: Math.round(viewport.height) });
    canvas.style.width = `${width}px`;
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", t.pdfPage(num(page, lang)));
    await leaf.render({ canvas, viewport }).promise;
    if (mine !== wanted || !sheet.isConnected) return;
    sheet.replaceChildren(canvas); // the page before stays until this one is ready
    status.textContent = "";
    if (page < PAGES) pdf.getPage(page + 1).catch(() => {}); // so that turning the page is quick
  } catch (error) {
    console.error(error);
    if (mine === wanted) status.textContent = t.failed;
  } finally {
    clearTimeout(slow);
    if (mine === wanted) sheet.setAttribute("aria-busy", "false");
  }
}

/** Larger (1) or smaller (-1). */
export function changeZoom(step) {
  zoom = Math.min(ZOOMS.length - 1, Math.max(0, zoom + step));
}
