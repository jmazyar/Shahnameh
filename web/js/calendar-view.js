// calendar-view.js — makes the HTML of the calendar page.
import { WORDS } from "./words.js";
import { esc, num } from "./html.js";
import { NAMES, FIRST_YEAR, LAST_YEAR, eventsOn, isValid, month, toPersian, toGregorian, toIslamic, today, weekday } from "./calendar.js";

/** The names of the months or days in a language. */
const names = (lang, kind) => NAMES[kind][lang];

/** The days of the week, short, from Saturday. */
const WEEK = { en: ["Sat", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri"], fa: ["ش", "ی", "د", "س", "چ", "پ", "ج"] };

const written = (kind, date, lang) => `${num(date.d, lang)} ${names(lang, kind)[date.m - 1]} ${num(date.y, lang)}`;

/** The same with the day of the week in front. */
export const fullDate = (kind, day, date, lang) => `${names(lang, "week")[weekday(day)]}${lang === "fa" ? "، " : ", "}${written(kind, date, lang)}`;

/** The months a Persian month covers in another calendar, such as “March – April 2026”. */
function span(kind, convert, days, lang) {
  const [a, b] = [convert(days[0]), convert(days.at(-1))];
  const name = (d) => names(lang, kind)[d.m - 1];
  return a.y === b.y ? `${a.m === b.m ? name(a) : `${name(a)} – ${name(b)}`} ${num(a.y, lang)}` : `${name(a)} ${num(a.y, lang)} – ${name(b)} ${num(b.y, lang)}`;
}

const eventList = (events, lang) => events.map((e) => `<li${e.off ? ' class="off"' : ""}>${esc(e[lang])}${e.off ? ` <small>(${WORDS[lang].holiday})</small>` : ""}${e.href ? ` <a href="${e.href}">${WORDS[lang].readIt}</a>` : ""}</li>`).join("");

/** An arrow to another month or year; nothing where the calendar ends. */
function arrow(by, label, to) { // the browser mirrors ‹ and › where text runs from right to left
  if (!isValid("persian", { m: 1, d: 1, ...to })) return "<span></span>";
  const forward = by > 0;
  return `<a class="button red-line" href="#/calendar/${[to.y, to.m, to.d].filter(Boolean).join("-")}" aria-label="${label}" data-turn="${forward ? "next" : "prev"}">${forward ? "›" : "‹"}</a>`;
}

const isOff = (day, events) => weekday(day) === 6 || events.some((e) => e.off);

/** The seasons begin with the first, fourth, seventh and tenth month, at the equinoxes and solstices. */
const SEASONS = ["spring", "summer", "autumn", "winter"];
const seasonOf = (m) => Math.floor((m - 1) / 3);

/** The painting of a month. Clouds, branches and flowers leave its frame, so nothing is drawn around it. */
const monthPicture = (m, small = "") => `<img class="month-picture" src="img/months/${m}${small}.avif" alt="" width="${small ? 480 : 1200}" height="${small ? 320 : 800}" decoding="${small ? "async" : "sync"}">`;
/** Loads the paintings of the months before and after, once the one on the page is there, so that they are ready when the page is turned. */
export function loadNeighbours(day, shown) {
  const { m } = toPersian(day);
  const load = () => { for (const n of [m % 12 + 1, (m + 10) % 12 + 1]) new Image().src = `img/months/${n}.avif`; };
  if (!shown || shown.complete) load();
  else shown.addEventListener("load", () => { if (shown.isConnected) load(); }, { once: true });
}

/** The other calendars that can be shown beside the Persian one, with how a day becomes a date there. */
const OTHERS = { gregorian: toGregorian, islamic: toIslamic };
const chosenOf = (also) => Object.entries(OTHERS).filter(([kind]) => also[kind]);
const otherButtons = (also, lang) => `<p class="also"><span>${WORDS[lang].alsoShow}</span><span class="seg">${Object.keys(OTHERS).map((kind) => `<button type="button" data-also="${kind}" aria-pressed="${Boolean(also[kind])}">${WORDS[lang][kind]}</button>`).join("")}</span></p>`;
const spans = (also, days, lang) => chosenOf(also).map(([kind, convert]) => span(kind, convert, days, lang)).join("<br>");

/** The page for a whole year: its seasons, each with a wide painting and three small months. */
export function calendarYear({ lang, year, also }) {
  const t = WORDS[lang];
  const now = today();
  const small = (m) => {
    const { before, days } = month(year, m);
    const name = names(lang, "persian")[m - 1];
    const cell = (d, i) => {
      const events = eventsOn(d);
      return `<span class="${isOff(d, events) ? "off" : ""}${events.length ? " marked" : ""}"${d === now ? " data-today" : ""}>${num(i + 1, lang)}</span>`;
    };
    return `<a class="small-month" href="#/calendar/${year}-${m}-1" aria-label="${name} ${num(year, lang)}">${monthPicture(m, "-small")}<b>${name}</b><span class="grid" aria-hidden="true">${"<span></span>".repeat(before)}${days.map(cell).join("")}</span></a>`;
  };
  const season = (_, i) => {
    const first = month(year, i * 3 + 1).days[0];
    return `<section class="season"><img class="season-picture" src="img/months/${SEASONS[i]}.avif" alt="" width="1800" height="600" decoding="async"><h3 class="season-name ${SEASONS[i]}">${t.seasons[i]}${chosenOf(also).map(([kind, convert]) => `<small>${t.begins(written(kind, convert(first), lang))}</small>`).join("")}</h3>${[1, 2, 3].map((n) => small(i * 3 + n)).join("")}</section>`;
  };
  const ends = [month(year, 1).days[0], month(year, 12).days.at(-1)];
  return `<section class="paper full"><h1>${t.calendar}</h1><div class="year">
<div class="month-head">${arrow(-1, t.prevYear, { y: year - 1 })}<div><h2 aria-live="polite">${t.wholeYear(num(year, lang))}</h2><p>${spans(also, ends, lang)}</p></div>${arrow(1, t.nextYear, { y: year + 1 })}</div>${otherButtons(also, lang)}
${SEASONS.map(season).join("")}
<p class="key">${t.yearKey}</p><p class="buttons"><a class="button red" href="#/calendar">${t.today}</a></p></div></section>`;
}

/** The page for the month of the chosen day (a day number, see calendar.js). `also`: which other calendars to show. */
export function calendar({ lang, day, also }) {
  const t = WORDS[lang];
  const p = toPersian(day);
  const { before, days } = month(p.y, p.m);
  const now = today();
  const events = new Map(days.map((d) => [d, eventsOn(d)]));
  const turn = (by, label) => {
    const n = p.y * 12 + p.m - 1 + by;
    return arrow(by, label, { y: Math.floor(n / 12), m: (n % 12) + 1, d: 1 });
  };
  const cell = (d) => {
    const [x, list] = [toPersian(d), events.get(d)];
    const label = `${fullDate("persian", d, x, lang)}${list.map((e) => `; ${e[lang]}`).join("")}`;
    return `<a href="#/calendar/${x.y}-${x.m}-${x.d}" class="day${isOff(d, list) ? " off" : ""}${list.length ? " marked" : ""}"${d === day ? ' aria-current="date"' : ""}${d === now ? " data-today" : ""} aria-label="${esc(label)}"><b>${num(x.d, lang)}</b>${also.gregorian ? `<small>${num(toGregorian(d).d, "en")}</small>` : ""}${also.islamic ? `<small lang="fa">${num(toIslamic(d).d, "fa")}</small>` : ""}</a>`;
  };
  const chosen = events.get(day);
  const dayName = names(lang, "day")[p.d - 1];
  const field = (name, max) => `<input name="${name}" inputmode="numeric" maxlength="${String(max).length}" autocomplete="off" required aria-label="${t[name]}" placeholder="${t[name]}">`;
  return `<section class="paper full"><h1>${t.calendar}</h1><div class="calendar">
<div class="month">${monthPicture(p.m)}<div class="month-head">${turn(-1, t.prevMonth)}<div><h2 aria-live="polite">${names(lang, "persian")[p.m - 1]} ${num(p.y, lang)}</h2><p><b class="season-name ${SEASONS[seasonOf(p.m)]}">${t.seasons[seasonOf(p.m)]}</b></p><p>${spans(also, days, lang)}</p></div>${turn(1, t.nextMonth)}</div>${otherButtons(also, lang)}
<div class="grid">${names(lang, "week").map((w, i) => `<span class="week"><abbr title="${w}">${WEEK[lang][i]}</abbr></span>`).join("")}${"<span></span>".repeat(before)}${days.map(cell).join("")}</div>
${also.gregorian && also.islamic ? `<p class="key">${t.smallNumbers}</p>` : ""}<p class="swipe-hint">${t.swipe}</p>
<p class="buttons"><a class="button red" href="#/calendar">${t.today}</a> <a class="button red-line" href="#/calendar/${p.y}">${t.wholeYear(num(p.y, lang))}</a></p></div>
<div class="day-info"><h2>${fullDate("persian", day, p, lang)}</h2>
<dl>${chosenOf(also).map(([kind, convert]) => `<dt>${t[kind]}</dt><dd>${written(kind, convert(day), lang)}</dd>`).join("")}${dayName ? `<dt>${t.dayName}</dt><dd>${dayName}</dd>` : ""}</dl>
${chosen.length ? `<ul class="events">${eventList(chosen, lang)}</ul>` : ""}
<h3>${t.thisMonth}</h3><ul class="events dated">${days.filter((d) => events.get(d).length).map((d) => `<li><a class="date" href="#/calendar/${p.y}-${p.m}-${toPersian(d).d}">${num(toPersian(d).d, lang)}</a><ul>${eventList(events.get(d), lang)}</ul></li>`).join("") || `<li>${t.noEvents}</li>`}</ul>
<h3>${t.convert}</h3><form id="convert"><select name="kind" aria-label="${t.from}"><option value="persian">${t.persianDate}</option><option value="gregorian">${t.gregorian}</option></select>${field("day", 31)}${field("month", 12)}${field("year", LAST_YEAR + 621)}<button class="button red">${t.convertGo}</button><p role="status" id="converted"></p></form>
<p class="source">${t.moonNote}</p></div></div></section>`;
}
