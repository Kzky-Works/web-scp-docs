const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "..", "assets", "explainer-links.js"), "utf8");
const Explainers = vm.runInNewContext(`${source}\nSCPDocsExplainerLinks;`, { encodeURIComponent });

test("normalizes bare SCP numbers and full-width hyphens", () => {
  assert.equal(Explainers.normalizeQuery("173"), "SCP-173");
  assert.equal(Explainers.normalizeQuery("040−jp"), "SCP-040-JP");
  assert.equal(Explainers.normalizeQuery("scp-3000"), "SCP-3000");
});

test("uses verified direct URL for SCP-173 in JA and safe search URLs for others", () => {
  const ja173 = Explainers.linksForArticle({ id: "scp-173", title: "彫刻" }, "ja");
  assert.equal(ja173.length, 3);
  assert.equal(ja173[0].url, "https://w.atwiki.jp/aniwotawiki/pages/36585.html");
  assert.equal(ja173[1].url, "https://dic.pixiv.net/a/SCP-173");

  const jaOther = Explainers.linksForArticle({ id: "scp-040-jp", title: "ねこです" }, "ja");
  assert.equal(jaOther[0].url, "https://w.atwiki.jp/aniwotawiki/search?keyword=SCP-040-JP");
  assert.equal(jaOther[1].url, "https://dic.pixiv.net/search?query=SCP-040-JP");
  assert.equal(jaOther[2].url, "https://dic.nicovideo.jp/s/SCP-040-JP");
});

test("builds English explainer search URLs for r/SCPDeclassified and The Exploring Series", () => {
  const en = Explainers.linksForArticle({ id: "scp-3000", title: "Anantashesha" }, "en");
  assert.equal(en.length, 2);
  assert.equal(en[0].url, "https://www.reddit.com/r/SCPDeclassified/search/?q=SCP-3000&restrict_sr=1");
  assert.equal(en[1].url, "https://www.youtube.com/@TheExploringSeries/search?query=SCP-3000");
});

test("returns empty list for unsupported locales", () => {
  assert.equal(Explainers.linksForArticle({ id: "scp-173", title: "SCP-173" }, "fr").length, 0);
});
