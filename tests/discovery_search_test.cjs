const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "..", "assets", "discovery.js"), "utf8");
const search = vm.runInNewContext(`${source}\nSCPDocsSearch;`, { URL, URLSearchParams });

const articles = [
  {
    id: "scp-178",
    title: "3-D Specs",
    kind: "翻訳SCP",
    objectClass: "euclid",
    score: 120,
    characters: 4_200,
    tags: ["眼鏡", "視覚"],
    modes: ["popular", "short"],
  },
  {
    id: "scp-178-jp",
    title: "ことばのない記事",
    kind: "SCP-JP",
    objectClass: "keter",
    score: 45,
    characters: 18_000,
    tags: ["反ミーム"],
    modes: ["long", "strange"],
  },
];

function state(overrides = {}) {
  return {
    query: "",
    branch: "",
    tag: "",
    kind: "",
    objectClass: "",
    length: "",
    minimumScore: 0,
    sort: "relevance",
    mode: "",
    page: 1,
    ...overrides,
  };
}

test("normalizes full-width input and typographic hyphens", () => {
  assert.equal(search.normalize(" ＳＣＰ－１７８ "), "scp-178");
});

test("bare number matches nearby article IDs while qualified ID is specific", () => {
  assert.deepEqual(search.filterArticles(articles, state({ query: "178" })).map(article => article.id), [
    "scp-178",
    "scp-178-jp",
  ]);
  assert.deepEqual(search.filterArticles(articles, state({ query: "scp-178-jp" })).map(article => article.id), [
    "scp-178-jp",
  ]);
});

test("combines kind, object class, length, score, and preset filters", () => {
  const filtered = search.filterArticles(articles, state({
    kind: "翻訳SCP",
    objectClass: "euclid",
    length: "short",
    minimumScore: 100,
    mode: "popular",
  }));
  assert.deepEqual(filtered.map(article => article.id), ["scp-178"]);
});

test("filters by one exact tag and keeps it in the URL", () => {
  const filtered = search.filterArticles(articles, state({ tag: "反ミーム" }));
  assert.deepEqual(filtered.map(article => article.id), ["scp-178-jp"]);

  const restored = search.parseState(search.stateParameters(state({ tag: "反ミーム" })));
  assert.equal(restored.tag, "反ミーム");
});

test("builds a normalized tag directory with article counts", () => {
  const directory = search.tagDirectory([
    ...articles,
    { id: "tale", title: "Tale", tags: ["反ミーム", " 視覚 "] },
  ]);
  const counts = Object.fromEntries(directory.map(entry => [entry.label, entry.count]));
  assert.equal(counts["反ミーム"], 2);
  assert.equal(counts["視覚"], 2);
});

test("search state round-trips through URL parameters", () => {
  const original = state({ query: "反ミーム", kind: "SCP-JP", objectClass: "keter", page: 2 });
  const restored = search.parseState(search.stateParameters(original));
  assert.equal(JSON.stringify(restored), JSON.stringify(original));
});

test("builds the installed-app URL from the signed article route", () => {
  const article = { openUrl: "open/?id=a3ecd8849da128f3d092c004&source=c2Nw" };
  assert.equal(
    search.articleAppURL(article, "https://scpdocs.link/discover-ja.html"),
    "scpdocs://open?id=a3ecd8849da128f3d092c004&source=c2Nw",
  );
});

test("opening the app leaves fallback navigation to the user", () => {
  const article = { openUrl: "open/?id=a3ecd8849da128f3d092c004&source=c2Nw" };
  const pageLocation = { href: "https://scpdocs.link/discover-ja.html?q=scp-173" };

  search.openArticleInApp(article, pageLocation);

  assert.equal(
    pageLocation.href,
    "scpdocs://open?id=a3ecd8849da128f3d092c004&source=c2Nw",
  );
});

test("number queries rank exact SCP-number first, then branch versions, then other matches", () => {
  const numArticles = [
    { id: "173", title: "173", kind: "Tale", score: 250, characters: 1000, tags: [] },
    { id: "173-3-or-less", title: "173を3語以下で", kind: "Tale", score: 150, characters: 900, tags: [] },
    { id: "scp-173-ko", title: "彫刻公園", kind: "SCP-INT", score: 36, characters: 2000, tags: [] },
    { id: "scp-173-jp", title: "恐竜", kind: "SCP-JP", score: 405, characters: 2000, tags: [] },
    { id: "scp-173", title: "彫刻 - オリジナル", kind: "翻訳SCP", score: 1160, characters: 2400, tags: [] },
    { id: "scp682deadandreborn", title: "SCP-682は死に、生き返る", kind: "Tale", score: 200, characters: 3000, tags: [] },
    { id: "scp-682", title: "不死身の爬虫類", kind: "翻訳SCP", score: 900, characters: 4000, tags: [] },
    { id: "999", title: "999", kind: "Tale", score: 300, characters: 1200, tags: [] },
    { id: "scp-999", title: "くすぐりオバケ", kind: "翻訳SCP", score: 850, characters: 2100, tags: [] },
    { id: "h-s-4960", title: "ほ-S-4960", kind: "GoI", score: 120, characters: 3000, tags: [] },
    { id: "scp-049-jp", title: "049-JP", kind: "SCP-JP", score: 180, characters: 2500, tags: [] },
    { id: "scp-049", title: "ペスト医師", kind: "翻訳SCP", score: 700, characters: 5000, tags: [] },
    { id: "scp-040-jp", title: "ねこですよろしくおねがいします", kind: "SCP-JP", score: 1200, characters: 1500, tags: [] },
    { id: "scp-040-jp-j", title: "ねこですジョーク", kind: "Joke SCP", score: 90, characters: 1000, tags: [] },
  ];

  const r173 = search.filterArticles(numArticles, state({ query: "173" })).map(a => a.id);
  assert.equal(r173[0], "scp-173");
  assert.equal(r173[1], "scp-173-jp");
  assert.equal(r173[2], "scp-173-ko");

  assert.equal(search.filterArticles(numArticles, state({ query: "SCP-173" }))[0].id, "scp-173");
  assert.equal(search.filterArticles(numArticles, state({ query: "682" }))[0].id, "scp-682");
  assert.equal(search.filterArticles(numArticles, state({ query: "999" }))[0].id, "scp-999");

  const r49 = search.filterArticles(numArticles, state({ query: "49" })).map(a => a.id);
  assert.equal(r49[0], "scp-049");
  assert.equal(r49[1], "scp-049-jp");
  assert.equal(search.filterArticles(numArticles, state({ query: "SCP-49" }))[0].id, "scp-049");

  assert.equal(search.filterArticles(numArticles, state({ query: "SCP-040-JP" }))[0].id, "scp-040-jp");

  // Non-relevance sort stays untouched
  const byScore = search.filterArticles(numArticles, state({ query: "173", sort: "score" })).map(a => a.id);
  assert.equal(byScore[0], "scp-173");
  assert.equal(byScore[1], "scp-173-jp");
  assert.equal(byScore[2], "173");
});

test("filters by branch and sorts numerically by SCP number", () => {
  const branchArticles = [
    { id: "scp-0-jp-j", title: "Joke 0", branch: "jp", kind: "Joke SCP", score: 76, characters: 1000, tags: [] },
    { id: "scp-001-jp-j", title: "Joke 001", branch: "jp", kind: "Joke SCP", score: 50, characters: 1000, tags: [] },
    { id: "scp-100-jp", title: "100", branch: "jp", kind: "SCP-JP", score: 50, characters: 1000, tags: [] },
    { id: "scp-002-jp", title: "002", branch: "jp", kind: "SCP-JP", score: 20, characters: 1000, tags: [] },
    { id: "scp-010-jp", title: "010", branch: "jp", kind: "SCP-JP", score: 80, characters: 1000, tags: [] },
    { id: "tale-jp", title: "Tale JP", branch: "jp", kind: "Tale", score: 200, characters: 1000, tags: [] },
    { id: "scp-173", title: "173", branch: "en", kind: "翻訳SCP", score: 1160, characters: 2400, tags: [] },
  ];

  const jpByNum = search.filterArticles(branchArticles, state({ branch: "jp", sort: "number" })).map(a => a.id);
  assert.deepEqual(jpByNum, ["scp-002-jp", "scp-010-jp", "scp-100-jp", "scp-0-jp-j", "scp-001-jp-j", "tale-jp"]);

  const enOnly = search.filterArticles(branchArticles, state({ branch: "en", sort: "number" })).map(a => a.id);
  assert.deepEqual(enOnly, ["scp-173"]);

  const roundTrip = search.parseState(search.stateParameters(state({ branch: "jp", sort: "number" })));
  assert.equal(roundTrip.branch, "jp");
  assert.equal(roundTrip.sort, "number");
});
