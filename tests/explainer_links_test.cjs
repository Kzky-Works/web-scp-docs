const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "..", "assets", "explainer-links.js"), "utf8");
const Explainers = vm.runInNewContext(`${source}\nSCPDocsExplainerLinks;`, {});

const sampleEntries = {
  "scp-173": {
    aniwota: "https://w.atwiki.jp/aniwotawiki/pages/35330.html",
    pixiv: "https://dic.pixiv.net/a/SCP-173",
    nicopedia: "https://dic.nicovideo.jp/a/SCP-173",
  },
  "scp-040-jp": {
    aniwota: "https://w.atwiki.jp/aniwotawiki/pages/35603.html",
    pixiv: "https://dic.pixiv.net/a/SCP-040-JP",
  },
  "scp-3001": {
    aniwota: "https://w.atwiki.jp/aniwotawiki/pages/36825.html",
    scpdeclassified: "https://www.reddit.com/r/SCPDeclassified/comments/7i2xx3/scp3001_red_reality_part_2/",
  },
};

test("normalizes bare SCP numbers and full-width hyphens", () => {
  assert.equal(Explainers.normalizeId("173"), "scp-173");
  assert.equal(Explainers.normalizeId("040−jp"), "scp-040-jp");
  assert.equal(Explainers.formatCode("040-jp"), "SCP-040-JP");
});

test("returns ONLY verified direct explainer URLs in JA and nothing when missing", () => {
  const ja173 = Explainers.linksForArticle({ id: "scp-173" }, "ja", sampleEntries);
  assert.equal(ja173.length, 3);
  assert.equal(ja173[0].url, "https://w.atwiki.jp/aniwotawiki/pages/35330.html");
  assert.equal(ja173[1].url, "https://dic.pixiv.net/a/SCP-173");
  assert.equal(ja173[2].url, "https://dic.nicovideo.jp/a/SCP-173");

  const ja040 = Explainers.linksForArticle({ id: "scp-040-jp" }, "ja", sampleEntries);
  assert.equal(ja040.length, 2);

  const missing = Explainers.linksForArticle({ id: "scp-9999-jp" }, "ja", sampleEntries);
  assert.equal(missing.length, 0);
});

test("returns ONLY verified direct r/SCPDeclassified URL in EN and nothing when missing", () => {
  const en3001 = Explainers.linksForArticle({ id: "scp-3001" }, "en", sampleEntries);
  assert.equal(en3001.length, 1);
  assert.equal(en3001[0].url, "https://www.reddit.com/r/SCPDeclassified/comments/7i2xx3/scp3001_red_reality_part_2/");

  const en173 = Explainers.linksForArticle({ id: "scp-173" }, "en", sampleEntries);
  assert.equal(en173.length, 0);
});

test("returns empty list for unsupported locales", () => {
  assert.equal(Explainers.linksForArticle({ id: "scp-173" }, "fr", sampleEntries).length, 0);
});
