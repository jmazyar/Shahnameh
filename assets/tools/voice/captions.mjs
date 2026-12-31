// captions.mjs LANG ID… — prints for each film what is said when: {ID: {length, captions: [{from, to, text, paragraph}], mark}}.
// The mark changes with the words and their times: a recording with another mark no longer fits.
// A language whose writing leaves sounds out has a reading copy, read-LANG.txt: "# ID", then one line for each caption. It is added as `say`.
import { readFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import { crc32 } from "node:zlib";
import { captions } from "../../../web/js/film.js";

const web = new URL("../../../web/", import.meta.url);
const read = async (path) => JSON.parse(await readFile(new URL(path, web), "utf8"));
const [lang, ...ids] = process.argv.slice(2);
const { stories } = await read(`data/tales/${lang}.json`);
const copy = new URL(`read-${lang}.txt`, import.meta.url);
const say = !existsSync(copy) ? {} : Object.fromEntries((await readFile(copy, "utf8")).trim().split(/^# /m).slice(1).map((film) => { const [id, ...lines] = film.trim().split("\n"); return [id, lines]; }));
const all = {};
for (const id of ids.length ? ids : await read("films/list.json")) {
  const film = await read(`films/${id}.json`);
  const said = { length: film.length, captions: captions(film, stories[id].text) };
  if (say[id]) said.captions.forEach((c, i) => { c.say = say[id][i]; });
  all[id] = { ...said, mark: crc32(JSON.stringify(said)) };
}
console.log(JSON.stringify(all));
