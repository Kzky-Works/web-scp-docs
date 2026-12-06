const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "..", "assets", "recommend.js"), "utf8");
const core = vm.runInNewContext(`${source}\nSCPDocsRecommendCore;`, { URL });

const fixture = [
  { id: "scp-087", title: "The Stairwell", kind: "SCP", score: 420, characters: 3200, modes: ["popular", "short", "eerie"], createdAt: 1000, openUrl: "open/?id=aaa&source=bbb" },
  { id: "scp-096", title: "The Shy Guy", kind: "SCP", score: 510, characters: 4500, modes: ["popular", "short", "eerie"], createdAt: 1010, openUrl: "open/?id=ccc&source=ddd" },
  { id: "scp-106", title: "The Old Man", kind: "SCP", score: 380, characters: 4100, modes: ["popular", "short", "eerie"], createdAt: 1020, openUrl: "open/?id=eee&source=fff" },
  { id: "scp-3001", title: "Red Reality", kind: "SCP", score: 900, characters: 22000, modes: ["popular", "long", "strange"], createdAt: 2000, openUrl: "open/?id=ggg&source=hhh" },
  { id: "scp-999-jp", title: "Hidden Gem", kind: "SCP-JP", score: 45, characters: 8000, modes: ["hidden", "world"], createdAt: 3000, openUrl: "open/?id=iii&source=jjj" },
];

test("returns exact matches without relaxing when pool is sufficient", () => {
  const res = core.recommend(fixture, { mood: "eerie", length: "short", style: "classic" }, { count: 3, rng: () => 0.25 });
  assert.equal(res.relaxationLevel, 0);
  assert.equal(res.picks.length, 3);
  assert.deepEqual([...res.picks.map(a => a.id)].sort(), ["scp-087", "scp-096", "scp-106"]);
});

test("relaxes constraints step by step so results are never empty", () => {
  const res = core.recommend(fixture, { mood: "strange", length: "short", style: "hidden" }, { count: 3, rng: () => 0.1 });
  assert.equal(res.relaxationLevel, 2);
  assert.equal(res.picks.length, 1);
  assert.equal(res.picks[0].id, "scp-3001");
});

test("excludes previously shown ids and wraps cleanly when exhausted", () => {
  const first = core.recommend(fixture, { mood: "eerie", length: "short", style: "classic" }, { count: 2, excludeIds: ["scp-087"], rng: () => 0.5 });
  assert.equal(first.wrapped, false);
  assert.equal(first.picks.some(a => a.id === "scp-087"), false);

  const wrapped = core.recommend(fixture, { mood: "eerie", length: "short", style: "classic" }, { count: 3, excludeIds: ["scp-087", "scp-096", "scp-106"], rng: () => 0.5 });
  assert.equal(wrapped.wrapped, true);
  assert.equal(wrapped.picks.length, 3);
});

test("formats X share text with @SCPdocs and canonical URL", () => {
  const textEn = core.buildShareText(fixture.slice(0, 2), "en", "https://scpdocs.link/recommend.html");
  assert.match(textEn, /SCP-087/);
  assert.match(textEn, /@SCPdocs/);
  assert.match(textEn, /https:\/\/scpdocs\.link\/recommend\.html/);

  const textJa = core.buildShareText(fixture.slice(0, 1), "ja", "https://scpdocs.link/recommend-ja.html");
  assert.match(textJa, /SCP 3問おすすめ診断/);
  assert.match(textJa, /@SCPdocs/);
});

test("builds scpdocs:// deep link from openUrl", () => {
  assert.equal(
    core.articleAppURL(fixture[0], "https://scpdocs.link/recommend.html"),
    "scpdocs://open?id=aaa&source=bbb",
  );
});
