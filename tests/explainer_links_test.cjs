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
    yt_de_official: "https://www.youtube.com/watch?v=era6I-fScJY",
    yt_it_ferdinand: "https://www.youtube.com/watch?v=AhsW87WT2VQ",
    yt_fr_archives: "https://www.youtube.com/watch?v=Ni7Fy9OzYf0",
    yt_ru_protocols: "https://www.youtube.com/watch?v=eSIyzRRmmJ8",
    yt_pl_piofli: "https://www.youtube.com/watch?v=qMPm_HaRUe0",
    yt_cs_archivy: "https://www.youtube.com/watch?v=fVkmnUa5SHc",
    yt_tr_scptr: "https://www.youtube.com/watch?v=xQQzmQOpC4w",
    yt_vn_official: "https://www.youtube.com/watch?v=mmpOzwRgQ0w",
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

test("returns verified European YouTube explainer links for de, it, fr, ru, pl", () => {
  const de = Explainers.linksForArticle({ id: "scp-173" }, "de", sampleEntries);
  assert.equal(de.length, 1);
  assert.equal(de[0].label, "SCP Foundation DE (YouTube)");

  const it = Explainers.linksForArticle({ id: "scp-173" }, "it", sampleEntries);
  assert.equal(it.length, 1);
  assert.equal(it[0].label, "Dr. D. Ferdinand (YouTube)");

  const fr = Explainers.linksForArticle({ id: "scp-173" }, "fr", sampleEntries);
  assert.equal(fr.length, 1);
  assert.equal(fr[0].label, "Archives Fondation SCP (YouTube)");

  const ru = Explainers.linksForArticle({ id: "scp-173" }, "ru", sampleEntries);
  assert.equal(ru.length, 1);
  assert.equal(ru[0].label, "Протоколы SCP (YouTube)");

  const pl = Explainers.linksForArticle({ id: "scp-173" }, "pl", sampleEntries);
  assert.equal(pl.length, 1);
  assert.equal(pl[0].label, "piofli (YouTube)");

  assert.equal(Explainers.linksForArticle({ id: "scp-173" }, "cs", sampleEntries)[0].label, "Nadační Archivy (YouTube)");
  assert.equal(Explainers.linksForArticle({ id: "scp-173" }, "tr", sampleEntries)[0].label, "SCP Türkiye (YouTube)");
  assert.equal(Explainers.linksForArticle({ id: "scp-173" }, "vi", sampleEntries)[0].label, "SCP Foundation Vietnam (YouTube)");
});

test("returns empty list for unsupported locales", () => {
  assert.equal(Explainers.linksForArticle({ id: "scp-173" }, "id", sampleEntries).length, 0);
});
