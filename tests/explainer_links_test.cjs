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
    namuwiki: "https://namu.wiki/w/SCP-173",
    moegirl: "https://zh.moegirl.org.cn/SCP-173",
    yt_exploring: "https://www.youtube.com/watch?v=wxPTvT18UZg",
  },
  "scp-040-jp": {
    aniwota: "https://w.atwiki.jp/aniwotawiki/pages/35603.html",
    pixiv: "https://dic.pixiv.net/a/SCP-040-JP",
    curated: [
      { lang: "ja", label: "note考察記事", url: "https://note.com/example/n/n1234567890" },
    ],
  },
  "scp-3001": {
    aniwota: "https://w.atwiki.jp/aniwotawiki/pages/36825.html",
    scpdeclassified: "https://redd.it/7i2xwl",
    yt_exploring: "https://www.youtube.com/watch?v=BEjb6irNNX4",
    yt_404studio: "https://www.youtube.com/watch?v=Et9wlOapnms",
  },
};

test("normalizes bare SCP numbers and full-width hyphens", () => {
  assert.equal(Explainers.normalizeId("173"), "scp-173");
  assert.equal(Explainers.normalizeId("040−jp"), "scp-040-jp");
  assert.equal(Explainers.formatCode("040-jp"), "SCP-040-JP");
});

test("returns verified JA wikis, trusted YouTube channels, and curated notes only when present", () => {
  const ja173 = Explainers.linksForArticle({ id: "scp-173" }, "ja", sampleEntries);
  assert.equal(ja173.length, 3);
  assert.equal(ja173[0].url, "https://w.atwiki.jp/aniwotawiki/pages/35330.html");
  assert.equal(ja173[1].url, "https://dic.pixiv.net/a/SCP-173");
  assert.equal(ja173[2].url, "https://dic.nicovideo.jp/a/SCP-173");

  const ja3001 = Explainers.linksForArticle({ id: "scp-3001" }, "ja", sampleEntries);
  assert.equal(ja3001.length, 2);
  assert.equal(ja3001[1].id, "yt_404studio");
  assert.equal(ja3001[1].url, "https://www.youtube.com/watch?v=Et9wlOapnms");

  const ja040 = Explainers.linksForArticle({ id: "scp-040-jp" }, "ja", sampleEntries);
  assert.equal(ja040.length, 3);
  assert.equal(ja040[2].label, "note考察記事");

  const missing = Explainers.linksForArticle({ id: "scp-9999-jp" }, "ja", sampleEntries);
  assert.equal(missing.length, 0);
});

test("returns verified EN SCPDeclassified and YouTube links only when present", () => {
  const en3001 = Explainers.linksForArticle({ id: "scp-3001" }, "en", sampleEntries);
  assert.equal(en3001.length, 2);
  assert.equal(en3001[0].url, "https://redd.it/7i2xwl");
  assert.equal(en3001[1].id, "yt_exploring");

  const en040 = Explainers.linksForArticle({ id: "scp-040-jp" }, "en", sampleEntries);
  assert.equal(en040.length, 0);
});

test("returns localized Namuwiki for ko and Moegirlpedia for zh-Hans/zh-Hant", () => {
  const ko173 = Explainers.linksForArticle({ id: "scp-173" }, "ko", sampleEntries);
  assert.equal(ko173.length, 1);
  assert.equal(ko173[0].label, "나무위키");
  assert.equal(ko173[0].url, "https://namu.wiki/w/SCP-173");

  const zhHans173 = Explainers.linksForArticle({ id: "scp-173" }, "zh-Hans", sampleEntries);
  assert.equal(zhHans173.length, 1);
  assert.equal(zhHans173[0].label, "萌娘百科");

  const zhHant173 = Explainers.linksForArticle({ id: "scp-173" }, "zh-Hant", sampleEntries);
  assert.equal(zhHant173.length, 1);
  assert.equal(zhHant173[0].url, "https://zh.moegirl.org.cn/SCP-173");
});

test("returns empty list for unsupported locales", () => {
  assert.equal(Explainers.linksForArticle({ id: "scp-173" }, "fr", sampleEntries).length, 0);
});
