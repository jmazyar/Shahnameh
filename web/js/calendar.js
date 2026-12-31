// calendar.js — the Persian (Solar Hijri) calendar: dates, holidays and old festivals. No page code here.
//
// A date is { y, m, d } with m from 1. Between calendars, days are counted as whole days since 1970-01-01 (UTC).

const DAY = 86400000;
/** The years the 33-year leap rule below is exact for (1502 is the first after them that differs). */
export const FIRST_YEAR = 1178, LAST_YEAR = 1501;

export const isLeap = (y) => (25 * y + 11) % 33 < 8;
export const monthLength = (y, m) => (m <= 6 ? 31 : m <= 11 || isLeap(y) ? 30 : 29);

// The day number of 1 Farvardin of every year, counted from 1 Farvardin 1403 = 20 March 2024.
const newYear = new Map([[1403, Date.UTC(2024, 2, 20) / DAY]]);
for (let y = 1403; y <= LAST_YEAR; y++) newYear.set(y + 1, newYear.get(y) + (isLeap(y) ? 366 : 365));
for (let y = 1402; y >= FIRST_YEAR; y--) newYear.set(y, newYear.get(y + 1) - (isLeap(y) ? 366 : 365));

export const fromPersian = ({ y, m, d }) => newYear.get(y) + (m <= 6 ? (m - 1) * 31 : 186 + (m - 7) * 30) + d - 1;
export function toPersian(day) {
  let y = new Date(day * DAY).getUTCFullYear() - 621;
  if (!newYear.has(y) || day < newYear.get(y)) y--;
  if (!newYear.has(y) || y > LAST_YEAR) return null;
  const n = day - newYear.get(y);
  return n < 186 ? { y, m: Math.floor(n / 31) + 1, d: (n % 31) + 1 } : { y, m: Math.floor((n - 186) / 30) + 7, d: ((n - 186) % 30) + 1 };
}

export const fromGregorian = ({ y, m, d }) => Date.UTC(y, m - 1, d) / DAY;
export function toGregorian(day) {
  const date = new Date(day * DAY);
  return { y: date.getUTCFullYear(), m: date.getUTCMonth() + 1, d: date.getUTCDate() };
}

// Iran's Islamic months begin when the moon is sighted there, so no rule gives them. These are the months of its official
// calendar (University of Tehran) for the Islamic years 1346 to 1449: 1306 to early 1407 in the Persian calendar. The newest are
// foretold and can still change by a day. Three hexadecimal digits a year, one bit a month: 1 = 30 days, 0 = 29.
const MOON_YEAR = 1346, MOON = "6e4b6a5b52b6996d4adc57527a536a9ad54da95d49da55b2ad5556a5752b695b4ab6556b2ad54ec9754b6a56d2ad94dd25792da95" +
  "b52b693749764b725754b6a56d2aea4ed26d935d25d51ba95d4ab5536a9764aea5752ba95b52b5a56d26e536a9d54d56a574a7c47" +
  "d26e54da65672b6937497655aaab652ec97546ea36ca6d52dd25d52da55d4ab6937497a4bb25b52b665ad2ae94ed16e8aea96c";
const moons = [-15525]; // the first day of each month, and of the one after the last
for (const year of MOON.match(/.../g)) for (let bit = 11; bit >= 0; bit--) moons.push(moons.at(-1) + 29 + ((parseInt(year, 16) >> bit) & 1));

// In other years it comes from the browser, by the arithmetic rule that is nearest to Iran's calendar; it may be a day off.
const islamic = new Intl.DateTimeFormat("en-u-ca-islamic-civil-nu-latn", { timeZone: "UTC", year: "numeric", month: "numeric", day: "numeric" });
export function toIslamic(day) {
  if (day >= moons[0] && day < moons.at(-1)) {
    let n = Math.floor((day - moons[0]) / 30); // the month, or a little before it
    while (moons[n + 1] <= day) n++;
    return { y: MOON_YEAR + Math.floor(n / 12), m: (n % 12) + 1, d: day - moons[n] + 1 };
  }
  const part = Object.fromEntries(islamic.formatToParts(day * DAY).map((p) => [p.type, parseInt(p.value, 10)]));
  return { y: part.year, m: part.month, d: part.day };
}

/** Today where the reader is. */
export const today = (now = new Date()) => fromGregorian({ y: now.getFullYear(), m: now.getMonth() + 1, d: now.getDate() });
/** 0 = Saturday, the first day of the Persian week … 6 = Friday. */
export const weekday = (day) => (((day + 5) % 7) + 7) % 7;

export const isValid = (kind, { y, m, d }) => {
  if (![y, m, d].every(Number.isInteger) || m < 1 || m > 12 || d < 1) return false;
  if (kind === "persian") return y >= FIRST_YEAR && y <= LAST_YEAR && d <= monthLength(y, m);
  return y >= FIRST_YEAR + 622 && y <= LAST_YEAR + 621 && d <= new Date(Date.UTC(y, m, 0)).getUTCDate();
};

export const NAMES = {
  persian: {
    en: ["Farvardin", "Ordibehesht", "Khordad", "Tir", "Mordad", "Shahrivar", "Mehr", "Aban", "Azar", "Dey", "Bahman", "Esfand"],
    fa: ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"],
  },
  gregorian: {
    en: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    fa: ["ژانویه", "فوریه", "مارس", "آوریل", "مه", "ژوئن", "ژوئیه", "اوت", "سپتامبر", "اکتبر", "نوامبر", "دسامبر"],
  },
  islamic: {
    en: ["Muharram", "Safar", "Rabi al-Awwal", "Rabi al-Thani", "Jumada al-Ula", "Jumada al-Thani", "Rajab", "Shaban", "Ramadan", "Shawwal", "Dhu al-Qadah", "Dhu al-Hijjah"],
    fa: ["محرم", "صفر", "ربیع‌الاول", "ربیع‌الثانی", "جمادی‌الاول", "جمادی‌الثانی", "رجب", "شعبان", "رمضان", "شوال", "ذی‌القعده", "ذی‌الحجه"],
  },
  week: {
    en: ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    fa: ["شنبه", "یکشنبه", "دوشنبه", "سه‌شنبه", "چهارشنبه", "پنجشنبه", "جمعه"],
  },
  // In the old calendar each of the 30 days of a month had a name. Ferdowsi dates the end of his book by one: the day of Ard.
  day: {
    en: ["Hormozd", "Bahman", "Ordibehesht", "Shahrivar", "Sepandarmaz", "Khordad", "Amordad", "Dey-be-Azar", "Azar", "Aban", "Khor", "Mah", "Tir", "Gush", "Dey-be-Mehr", "Mehr", "Sorush", "Rashn", "Farvardin", "Bahram", "Ram", "Bad", "Dey-be-Din", "Din", "Ard", "Ashtad", "Asman", "Zamyad", "Mantraspand", "Anaran"],
    fa: ["هرمزد", "بهمن", "اردیبهشت", "شهریور", "سپندارمذ", "خرداد", "امرداد", "دی‌به‌آذر", "آذر", "آبان", "خور", "ماه", "تیر", "گوش", "دی‌به‌مهر", "مهر", "سروش", "رشن", "فروردین", "بهرام", "رام", "باد", "دی‌به‌دین", "دین", "ارد", "اشتاد", "آسمان", "زامیاد", "مانتره‌سپند", "انارام"],
  },
};

/** Month, day, whether it is a public holiday in Iran, the names, and the page of the book that tells of it. */
export const SOLAR = [
  [1, 1, 1, "Nowruz, the New Year. Jamshid founds it in the Shahnameh", "نوروز؛ در شاهنامه جمشید آن را بنیاد می‌نهد", "#/read/19"],
  [1, 2, 1, "Nowruz holiday", "تعطیلات نوروز"], [1, 3, 1, "Nowruz holiday", "تعطیلات نوروز"], [1, 4, 1, "Nowruz holiday", "تعطیلات نوروز"],
  [1, 12, 1, "Islamic Republic Day", "روز جمهوری اسلامی"],
  [1, 13, 1, "Sizdah Bedar, the day in nature", "سیزده‌به‌در، روز طبیعت"],
  [1, 19, 0, "Farvardingan, the old day of remembering the dead", "جشن فروردینگان، یاد درگذشتگان"],
  [1, 25, 0, "Attar Day", "روز بزرگداشت عطار"],
  [2, 1, 0, "Saadi Day", "روز بزرگداشت سعدی"],
  [2, 3, 0, "Ordibeheshtgan, an old festival", "جشن اردیبهشتگان"],
  [2, 25, 0, "Ferdowsi Day", "روز بزرگداشت فردوسی", "#/story/ferdowsi-son"],
  [2, 28, 0, "Khayyam Day", "روز بزرگداشت خیام"],
  [3, 6, 0, "Khordadgan, an old festival", "جشن خردادگان"],
  [3, 14, 1, "Death of Ruhollah Khomeini", "درگذشت روح‌الله خمینی"], [3, 15, 1, "Uprising of 15 Khordad", "قیام ۱۵ خرداد"],
  [4, 13, 0, "Tirgan, the old midsummer festival", "جشن تیرگان"],
  [5, 7, 0, "Amordadgan, an old festival", "جشن امردادگان"],
  [6, 1, 0, "Avicenna Day", "روز بزرگداشت ابن سینا"],
  [6, 4, 0, "Shahrivargan, an old festival", "جشن شهریورگان"],
  [6, 27, 0, "Day of Persian poetry and literature", "روز شعر و ادب فارسی"],
  [7, 8, 0, "Rumi Day", "روز بزرگداشت مولوی"],
  [7, 16, 0, "Mehregan. Fereydun founds it in the Shahnameh", "جشن مهرگان؛ در شاهنامه فریدون آن را بنیاد می‌نهد", "#/read/29"],
  [7, 20, 0, "Hafez Day", "روز بزرگداشت حافظ"],
  [8, 10, 0, "Abangan, the old festival of water", "جشن آبانگان"],
  [9, 9, 0, "Azargan, the old festival of fire", "جشن آذرگان"],
  [9, 30, 0, "Yalda, the longest night (this evening)", "شب یلدا"],
  [10, 1, 0, "Khorramruz, the old festival at the beginning of winter", "جشن خرم‌روز، آغاز زمستان"],
  [10, 4, 0, "Rudaki Day", "روز بزرگداشت رودکی"],
  [11, 2, 0, "Bahmangan, an old festival", "جشن بهمنگان"],
  [11, 10, 0, "Sadeh, the festival of fire (this evening). Hushang founds it in the Shahnameh", "جشن سده؛ در شاهنامه هوشنگ آن را بنیاد می‌نهد", "#/read/15"],
  [11, 22, 1, "Victory of the 1979 revolution", "پیروزی انقلاب ۱۳۵۷"],
  [12, 5, 0, "Sepandarmazgan, the old festival of love and the earth", "جشن سپندارمذگان"],
  [12, 21, 0, "Nezami Day", "روز بزرگداشت نظامی"],
  [12, 25, 0, "Ferdowsi finishes the Shahnameh, on the day of Ard in Esfand", "پایان سرودن شاهنامه، ارد روز از اسفند", "#/read/679"],
  [12, 25, 0, "Parvin Etesami Day", "روز بزرگداشت پروین اعتصامی"],
  [12, 29, 1, "Nationalisation of the oil industry", "ملی شدن صنعت نفت"],
  [12, 30, 1, "The last day of a leap year", "آخرین روز سال کبیسه"],
];
/** The first year of the days that remember something of modern times. */
const SINCE = { "1-12": 1358, "3-14": 1368, "3-15": 1342, "11-22": 1357, "12-29": 1329 };
export const LUNAR = [
  [1, 9, "Tasua", "تاسوعا"], [1, 10, "Ashura", "عاشورا"], [2, 20, "Arbaeen", "اربعین"],
  [2, 28, "Death of the Prophet; martyrdom of Imam Hasan", "رحلت پیامبر و شهادت امام حسن"], [2, "last", "Martyrdom of Imam Reza", "شهادت امام رضا"],
  [3, 8, "Martyrdom of Imam Hasan al-Askari", "شهادت امام حسن عسکری"], [3, 17, "Birth of the Prophet and of Imam Sadeq", "میلاد پیامبر و امام صادق"],
  [6, 3, "Martyrdom of Fatimah", "شهادت حضرت فاطمه"], [7, 13, "Birth of Imam Ali", "ولادت امام علی"], [7, 27, "Mabas, the Prophet’s mission", "مبعث"],
  [8, 15, "Birth of Imam Mahdi", "ولادت امام مهدی"], [9, 21, "Martyrdom of Imam Ali", "شهادت امام علی"],
  [10, 1, "Eid al-Fitr", "عید فطر"], [10, 2, "Eid al-Fitr holiday", "تعطیل عید فطر"], [10, 25, "Martyrdom of Imam Sadeq", "شهادت امام صادق"],
  [12, 10, "Eid al-Adha", "عید قربان"], [12, 18, "Eid al-Ghadir", "عید غدیر"],
];

/** The holidays and festivals of one day: [{ en, fa, off, href }]. */
export function eventsOn(day) {
  const p = toPersian(day);
  const events = SOLAR.filter(([m, d]) => m === p.m && d === p.d && p.y >= (SINCE[`${m}-${d}`] ?? 0)).map(([, , off, en, fa, href]) => ({ en, fa, off: Boolean(off), href }));
  // Chaharshanbe Suri: the Tuesday evening before the last Wednesday of the year.
  const left = monthLength(p.y, p.m) - p.d;
  if (p.m === 12 && weekday(day) === 3 && left >= 1 && left <= 7) events.push({ en: "Chaharshanbe Suri, the fire evening", fa: "چهارشنبه‌سوری", off: false });
  const i = toIslamic(day);
  const last = toIslamic(day + 1).m !== i.m;
  for (const [m, d, en, fa] of LUNAR) if (m === i.m && (d === i.d || (d === "last" && last))) events.push({ en, fa, off: true });
  return events;
}

/** The days of a Persian month, with the empty places before its first day. */
export function month(y, m) {
  const first = fromPersian({ y, m, d: 1 });
  return { before: weekday(first), days: Array.from({ length: monthLength(y, m) }, (_, i) => first + i) };
}
