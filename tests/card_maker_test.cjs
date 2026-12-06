const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "..", "assets", "card-maker.js"), "utf8");
const core = vm.runInNewContext(`${source}\nSCPDocsCardMakerCore;`, {});

const catalog = [
  { id: "scp-173", title: "The Sculpture", score: 1200, tags: ["euclid", "statue"] },
  { id: "scp-049", title: "Plague Doctor", score: 950, tags: ["euclid", "humanoid"] },
  { id: "scp-040-jp", title: "ねこですよろしくおねがいします", score: 1500, tags: ["safe", "猫"] },
  { id: "scp-5000", title: "Why?", score: 3400, tags: ["safe", "mystery"] },
  { id: "scp-999", title: "The Tickle Monster", score: 2500, tags: ["safe", "amorphous"] },
];

test("adds without duplicates, respects maxCount, removes, and reorders", () => {
  let list = [];
  list = core.addArticle(list, catalog[0], 4);
  list = core.addArticle(list, catalog[0], 4);
  list = core.addArticle(list, catalog[1], 4);
  assert.deepEqual([...list.map(a => a.id)], ["scp-173", "scp-049"]);

  list = core.moveArticle(list, 1, -1);
  assert.deepEqual([...list.map(a => a.id)], ["scp-049", "scp-173"]);

  list = core.removeArticle(list, "scp-049");
  assert.deepEqual([...list.map(a => a.id)], ["scp-173"]);
});

test("ranks exact ID matches ahead of score-only matches", () => {
  const hits = core.searchMatches(catalog, "040-jp");
  assert.equal(hits[0].id, "scp-040-jp");
});

test("randomFill fills up to targetCount without duplicating existing picks", () => {
  const filled = core.randomFill(catalog, [catalog[0]], 4, () => 0.3);
  assert.equal(filled.length, 4);
  assert.equal(filled[0].id, "scp-173");
  assert.equal(new Set(filled.map(a => a.id)).size, 4);
});

test("buildPostText includes title, item codes, page URL, and @SCPdocs", () => {
  const text = core.buildPostText({
    title: "私を構成するSCP 4選",
    selected: catalog.slice(0, 2),
    locale: "ja",
    pageURL: "https://scpdocs.link/card-maker-ja.html",
  });
  assert.match(text, /私を構成するSCP 4選/);
  assert.match(text, /SCP-173 \/ SCP-049/);
  assert.match(text, /@SCPdocs/);
  assert.match(text, /card-maker-ja\.html/);
});
