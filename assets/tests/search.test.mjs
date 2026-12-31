// Tests for web/js/search.js. Run with:  cd assets && npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import { plain, matcher, searchChapter } from "../../web/js/search.js";

const matches = (text, query) => matcher(query)(text);

test("Persian letters and half-spaces are compared in one form", () => {
  assert.equal(plain("كيخسرو"), plain("کیخسرو"));
  assert.equal(plain("می‌رود"), plain("میرود"));
  assert.ok(matches("چو آمد به نزدیک رستم فراز", "رستم"));
});

test("a word with ۀ finds the spellings of the poem", () => {
  assert.equal(plain("خانۀ"), plain("خانهٔ"));
});

test("English ignores case and accents, and finds the older spelling of a name", () => {
  assert.ok(matches("The learnéd man", "learned"));
  assert.ok(matches("Then Rustam spake to Suhrab", "Rostam Sohrab"));
  assert.ok(!matches("Then Rustam spake", "Zal"));
  assert.ok(!matches("anything", "  "));
});

test("words split over two English lines are found once", () => {
  const chapter = { sections: [{ id: 1, rows: [[[["الف", "ب"]], ["the white", "horse ran", "away"]]] }] };
  assert.equal(searchChapter(chapter, "white horse").length, 1);
  assert.equal(searchChapter(chapter, "horse").length, 1);
  assert.equal(searchChapter(chapter, "horse")[0].spot, "e1");
  assert.equal(searchChapter(chapter, "ب")[0].spot, 0);
});
