// html.js — small helpers for making HTML, used by every page.
export const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
/** A number in the digits of the language, without separators. */
export const num = (n, lang) => (lang === "fa" ? n.toLocaleString("fa", { useGrouping: false }) : String(n));
/** The number that a reader has typed, also in Persian or Arabic digits; NaN when it is none. */
export const numberIn = (text) => (text.trim() ? Number(text.replace(/[۰-۹٠-٩]/g, (d) => d.charCodeAt(0) & 15)) : NaN);
