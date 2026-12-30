const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "..", "assets", "recommend.js"), "utf8");
const core = vm.runInNewContext(`${source}\nSCPDocsRecommendCore;`, { URL });

const tasteFixture = {
  locale: "en",
  seeds: [
    { id: "scp-173", near: ["scp-689", "scp-087", "scp-096"] },
    { id: "scp-3001", near: ["scp-3999", "scp-2718"] },
  ],
  featuredSeeds: ["scp-173", "scp-3001"],
  elements: {
    "fear.none": ["scp-999", "scp-5031"],
    "fear.scary": ["scp-087", "scp-689", "scp-096"],
    "aftertaste.twist": ["scp-5031", "scp-689", "scp-3999"],
    "aftertaste.warm": ["scp-999", "scp-5031"],
    "reading.short": ["scp-999", "scp-689"],
  },
  articles: {
    "scp-173": { id: "scp-173", title: "The Sculpture", kind: "SCP", score: 900, characters: 2400, openUrl: "open/?id=173&source=en", url: "https://scp-wiki.wikidot.com/scp-173", tags: ["euclid"] },
    "scp-689": { id: "scp-689", title: "Haunter in the Dark", kind: "SCP", score: 420, characters: 3200, openUrl: "open/?id=689&source=en", url: "https://scp-wiki.wikidot.com/scp-689", tags: ["keter"] },
    "scp-087": { id: "scp-087", title: "The Stairwell", kind: "SCP", score: 510, characters: 4500, openUrl: "open/?id=087&source=en", url: "https://scp-wiki.wikidot.com/scp-087", tags: ["euclid"] },
    "scp-096": { id: "scp-096", title: "The Shy Guy", kind: "SCP", score: 780, characters: 5100, openUrl: "open/?id=096&source=en", url: "https://scp-wiki.wikidot.com/scp-096", tags: ["euclid"] },
    "scp-3001": { id: "scp-3001", title: "Red Reality", kind: "SCP", score: 950, characters: 22000, openUrl: "open/?id=3001&source=en", url: "https://scp-wiki.wikidot.com/scp-3001", tags: ["euclid"] },
    "scp-3999": { id: "scp-3999", title: "I Am At The Center of Everything", kind: "SCP", score: 800, characters: 18000, openUrl: "open/?id=3999&source=en", url: "https://scp-wiki.wikidot.com/scp-3999", tags: ["apollyon"] },
    "scp-2718": { id: "scp-2718", title: "What Happens After", kind: "SCP", score: 870, characters: 16000, openUrl: "open/?id=2718&source=en", url: "https://scp-wiki.wikidot.com/scp-2718", tags: ["keter"] },
    "scp-999": { id: "scp-999", title: "The Tickle Monster", kind: "SCP", score: 910, characters: 2800, openUrl: "open/?id=999&source=en", url: "https://scp-wiki.wikidot.com/scp-999", tags: ["safe"] },
    "scp-5031": { id: "scp-5031", title: "Yet Another Murder Monster", kind: "SCP", score: 880, characters: 6200, openUrl: "open/?id=5031&source=en", url: "https://scp-wiki.wikidot.com/scp-5031", tags: ["euclid"] },
  },
};

test("seed-only search returns precomputed near picks with leansTo attribution", () => {
  const res = core.searchTaste(tasteFixture, { seeds: ["scp-173"], elements: [] }, { count: 3, rng: () => 0.1 });
  assert.equal(res.relaxed, false);
  assert.equal(res.picks.length, 3);
  assert.equal(res.picks.some(p => p.article.id === "scp-173"), false);
  assert.equal(res.picks[0].article.id, "scp-689");
  assert.equal(res.picks[0].leansTo.id, "scp-173");
});

test("multi-axis element search intersects across axes and ORs within same axis", () => {
  const res = core.searchTaste(
    tasteFixture,
    { seeds: [], elements: ["fear.none", "aftertaste.twist"] },
    { count: 5, rng: () => 0.2 },
  );
  assert.equal(res.relaxed, false);
  assert.deepEqual(Array.from(res.picks, p => p.article.id), ["scp-5031"]);
  assert.deepEqual(Array.from(res.picks[0].matchedElements).sort(), ["aftertaste.twist", "fear.none"]);
});

test("relaxes gracefully when strict multi-axis intersection is empty", () => {
  const res = core.searchTaste(
    tasteFixture,
    { seeds: [], elements: ["fear.none", "aftertaste.twist", "reading.short"] },
    { count: 5, rng: () => 0.2 },
  );
  assert.equal(res.relaxed, true);
  assert.ok(res.picks.length >= 1);
});

test("redraw excludes previously shown ids and wraps cleanly when exhausted", () => {
  const first = core.searchTaste(
    tasteFixture,
    { seeds: ["scp-173"], elements: [] },
    { count: 2, excludeIds: ["scp-689"], rng: () => 0.3 },
  );
  assert.equal(first.wrapped, false);
  assert.equal(first.picks.some(p => p.article.id === "scp-689"), false);

  const wrapped = core.searchTaste(
    tasteFixture,
    { seeds: ["scp-173"], elements: [] },
    { count: 3, excludeIds: ["scp-689", "scp-087", "scp-096"], rng: () => 0.3 },
  );
  assert.equal(wrapped.wrapped, true);
  assert.equal(wrapped.picks.length, 3);
});

test("findSeeds matches by number, padded slug, or title", () => {
  const byNum = core.findSeeds("173", tasteFixture.seeds, tasteFixture.articles);
  assert.equal(byNum[0].id, "scp-173");
  const byTitle = core.findSeeds("Red Reality", tasteFixture.seeds, tasteFixture.articles);
  assert.equal(byTitle[0].id, "scp-3001");
});

test("estimateReadingTime scales for Japanese and English locales", () => {
  assert.equal(core.estimateReadingTime(3000, "ja"), "約5分");
  assert.equal(core.estimateReadingTime(3300, "en"), "~3 min");
  assert.equal(core.estimateReadingTime(200, "ja"), "1分未満");
});

test("formats X share text with @SCPdocs and canonical URL", () => {
  const picks = [{ article: tasteFixture.articles["scp-689"] }, { article: tasteFixture.articles["scp-5031"] }];
  const textEn = core.buildShareText(picks, "en", "https://scpdocs.link/recommend.html");
  assert.match(textEn, /SCP-689/);
  assert.match(textEn, /@SCPdocs/);
  assert.match(textEn, /https:\/\/scpdocs\.link\/recommend\.html/);

  const textJa = core.buildShareText(picks, "ja", "https://scpdocs.link/recommend-ja.html");
  assert.match(textJa, /好みから選んだおすすめSCP/);
  assert.match(textJa, /@SCPdocs/);
});

test("builds scpdocs:// deep link from openUrl", () => {
  assert.equal(
    core.articleAppURL(tasteFixture.articles["scp-173"], "https://scpdocs.link/recommend.html"),
    "scpdocs://open?id=173&source=en",
  );
});
