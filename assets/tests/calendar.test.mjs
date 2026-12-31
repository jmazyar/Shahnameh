// Tests for web/js/calendar.js — dates and festivals. Run with:  cd assets && npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import * as c from "../../web/js/calendar.js";

const persian = new Intl.DateTimeFormat("en-u-ca-persian-nu-latn", { timeZone: "UTC", year: "numeric", month: "numeric", day: "numeric" });
const byBrowser = (day) => {
  const part = Object.fromEntries(persian.formatToParts(day * 86400000).map((p) => [p.type, parseInt(p.value, 10)]));
  return { y: part.year, m: part.month, d: part.day };
};

test("Nowruz falls on the known days", () => {
  for (const [y, m, d, year] of [[1979, 3, 21, 1358], [2021, 3, 21, 1400], [2024, 3, 20, 1403], [2025, 3, 21, 1404], [2026, 3, 21, 1405]])
    assert.deepEqual(c.toPersian(c.fromGregorian({ y, m, d })), { y: year, m: 1, d: 1 });
});

test("leap years have 30 days in Esfand", () => {
  for (const y of [1375, 1379, 1383, 1387, 1391, 1395, 1399, 1403, 1408]) assert.equal(c.monthLength(y, 12), 30, String(y));
  for (const y of [1400, 1401, 1402, 1404, 1405, 1407]) assert.equal(c.monthLength(y, 12), 29, String(y));
});

test("every day from 1300 to 1500 agrees with the calendar built into JavaScript, and converts back", () => {
  const end = c.fromPersian({ y: 1500, m: 12, d: 29 });
  for (let day = c.fromPersian({ y: 1300, m: 1, d: 1 }); day <= end; day++) {
    const p = c.toPersian(day);
    assert.deepEqual(p, byBrowser(day));
    assert.equal(c.fromPersian(p), day);
  }
});

test("the first and last year work, and days outside them do not", () => {
  for (const p of [{ y: c.FIRST_YEAR, m: 1, d: 1 }, { y: c.LAST_YEAR, m: 12, d: 29 }]) assert.deepEqual(c.toPersian(c.fromPersian(p)), p);
  assert.equal(c.toPersian(c.fromPersian({ y: c.FIRST_YEAR, m: 1, d: 1 }) - 1), null);
  assert.equal(c.isValid("persian", { y: 1404, m: 12, d: 30 }), false);
  assert.equal(c.isValid("persian", { y: 1403, m: 12, d: 30 }), true);
  assert.equal(c.isValid("gregorian", { y: 2025, m: 2, d: 29 }), false);
  // Every date the converter accepts must have an answer.
  for (const g of [{ y: c.FIRST_YEAR + 622, m: 1, d: 1 }, { y: c.LAST_YEAR + 621, m: 12, d: 31 }])
    assert.ok(!c.isValid("gregorian", g) || c.toPersian(c.fromGregorian(g)));
});

test("weekdays and festivals", () => {
  assert.equal(c.weekday(c.fromGregorian({ y: 2026, m: 3, d: 21 })), 0); // a Saturday
  const names = (p) => c.eventsOn(c.fromPersian(p)).map((e) => e.en).join("; ");
  assert.match(names({ y: 1405, m: 1, d: 1 }), /Nowruz/);
  assert.match(names({ y: 1405, m: 7, d: 16 }), /Mehregan/);
  assert.match(names({ y: 1403, m: 12, d: 28 }), /Chaharshanbe Suri/); // 18 March 2025
  assert.match(names({ y: 1403, m: 12, d: 30 }), /leap year/);
  assert.match(names({ y: 1357, m: 11, d: 22 }), /revolution/);
  assert.equal(names({ y: 1356, m: 11, d: 22 }), "");
  for (let y = 1390; y <= 1420; y++) {
    const all = c.month(y, 12).days.filter((d) => c.eventsOn(d).some((e) => /Chaharshanbe/.test(e.en)));
    assert.equal(all.length, 1, String(y));
  }
});

test("the arrows to the next month are written once, as the browser mirrors them in Persian", async () => {
  const { calendar } = await import("../../web/js/calendar-view.js");
  for (const lang of ["en", "fa"]) {
    const html = calendar({ lang, day: c.fromPersian({ y: 1405, m: 11, d: 1 }), also: {} });
    assert.match(html, /data-turn="next">›</, lang);
    assert.match(html, /data-turn="prev">‹</, lang);
  }
});

test("Religious holidays fall on the days of the calendar published in Iran", () => {
  const all = { 1405: "1/1 1/2 1/25 3/6 3/14 4/3 4/4 5/13 5/21 5/22 5/30 6/8 8/22 10/2 10/16 11/4 12/9 12/19 12/20", 1406: "1/14 2/27 3/4 3/24 3/25 5/3 5/11 5/12 5/20 5/29 8/11 9/21 10/5 10/23 11/28 12/8 12/9" };
  const lunar = new Set(c.LUNAR.map((e) => e[2]));
  for (const [y, days] of Object.entries(all)) {
    const found = Array.from({ length: 12 }, (_, i) => c.month(Number(y), i + 1).days).flat().filter((d) => c.eventsOn(d).some((e) => lunar.has(e.en)));
    assert.equal(found.map((d) => { const p = c.toPersian(d); return `${p.m}/${p.d}`; }).join(" "), days);
  }
});

test("Older Islamic dates are those of Iran", () => {
  assert.deepEqual(c.toIslamic(c.fromGregorian({ y: 2021, m: 7, d: 12 })), { y: 1442, m: 12, d: 1 });
  assert.deepEqual(c.toIslamic(c.fromGregorian({ y: 1928, m: 12, d: 14 })), { y: 1347, m: 7, d: 1 });
});

test("Islamic months have 29 or 30 days and follow each other", () => {
  let before = c.toIslamic(c.fromPersian({ y: 1307, m: 1, d: 1 }));
  for (let day = c.fromPersian({ y: 1307, m: 1, d: 2 }); day < c.fromPersian({ y: 1407, m: 1, d: 1 }); day++) {
    const now = c.toIslamic(day);
    if (now.d === 1) assert.ok(before.d === 29 || before.d === 30, JSON.stringify(before));
    else assert.deepEqual(now, { ...before, d: before.d + 1 });
    before = now;
  }
});
