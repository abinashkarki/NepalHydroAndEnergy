#!/usr/bin/env node
"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const source = fs.readFileSync(path.join(ROOT, "wiki/explorer/shared/wiki-loader.js"), "utf8");
const window = {};
vm.runInNewContext(source, { window, console, Date, encodeURIComponent });

const {
  renderWikiMarkdown,
  frontmatterScalar,
  frontmatterList,
  publicMaturity,
  readerCategoryLabel,
  renderPageStatus,
  renderPlantChips,
  renderSourceProvenance,
  renderClaimGovernance,
} = window.NepalExplorer;

const marked = require("../wiki/explorer/shared/marked.min.js");
const riverIndex = {
  allSlugs: ["trishuli-cascade", "gandaki-basin"],
  slugToTitle: {"gandaki-basin": "Gandaki Basin"},
};
const river = renderWikiMarkdown([
  "| Parameter | Value | Notes |",
  "| --- | --- | --- |",
  "| River | [[trishuli-cascade|Trishuli]] tributary, [[gandaki-basin]] | Kept in third cell |",
  "",
  "Outside table: [[trishuli-cascade|Trishuli]].",
].join("\n"), marked, riverIndex);
assert.match(river, /<td>River<\/td>\s*<td><a [^>]+>Trishuli<\/a> tributary, <a [^>]+>Gandaki Basin<\/a><\/td>\s*<td>Kept in third cell<\/td>/);
assert.match(river, /<p>Outside table: <a [^>]+>Trishuli<\/a>\.<\/p>/);
assert.doesNotMatch(river, /\[\[trishuli-cascade|&lt;\/t[dr]&gt;/);

const sourceFrontmatter = `
title: "Grid source: annual report"
maturity: verified-core
source_type: annual-report
source_author: Nepal Electricity Authority
source_date: 2025-07-15
source_url: https://example.test/report.pdf
verified_on: 2026-07-19
caveat: Figures are fiscal-year aggregates.
`;

assert.equal(frontmatterScalar(sourceFrontmatter, "title"), "Grid source: annual report");
assert.equal(publicMaturity(sourceFrontmatter), "verified-core");
assert.equal(publicMaturity("page_quality: flagship"), "verified-core");
assert.equal(publicMaturity("generator: auto-stub"), "registry-record");
assert.equal(publicMaturity("page_quality: analysis"), "working-page");

const blockList = `sources:
  - nea-annual-report-fy2024-25
  - doed-solar-power-plants-table`;
assert.deepEqual(
  Array.from(frontmatterList(blockList, "sources")),
  ["nea-annual-report-fy2024-25", "doed-solar-power-plants-table"],
);

const sourceCard = renderSourceProvenance(sourceFrontmatter);
assert.match(sourceCard, /Source provenance/);
assert.match(sourceCard, /Nepal Electricity Authority/);
assert.match(sourceCard, /2026-07-19/);
assert.match(sourceCard, /Open source/);
assert.match(sourceCard, /Figures are fiscal-year aggregates/);

const unsafeCard = renderSourceProvenance("source_url: javascript:alert(1)");
assert.doesNotMatch(unsafeCard, /href=/);

const omittedLocalCard = renderSourceProvenance("source_url: ../../../data/raw/research/report.pdf");
assert.doesNotMatch(omittedLocalCard, /href=/);
assert.match(omittedLocalCard, /Asset not included in public release/);

const omittedLocalCardWithStatus = renderSourceProvenance(`
source_url: /data/raw/research/report.pdf?download=1
source_access: archived copy
`);
assert.doesNotMatch(omittedLocalCardWithStatus, /href=/);
assert.match(omittedLocalCardWithStatus, /Archived Copy · Asset not included in public release/);

const bundledLocalCard = renderSourceProvenance("source_url: /wiki/assets/report.pdf");
assert.match(bundledLocalCard, /href="\/wiki\/assets\/report\.pdf"/);
assert.match(bundledLocalCard, /Open source/);

const pageStatus = renderPageStatus("maturity: working-page\nupdated: 2026-07-19\nreview_due: 2020-01-01");
assert.match(pageStatus.line, /Working Page/);
assert.match(pageStatus.line, /Review overdue/);

const claimCard = renderClaimGovernance(
  "seasonal-mismatch",
  `claim_id: C-TEST
confidence: medium
status: active
verified_on: 2026-07-19
sources: [nea-annual-report-fy2024-25, doed-solar-power-plants-table]`,
  {
    slugToTitle: {
      "nea-annual-report-fy2024-25": "NEA Annual Report FY2024/25",
      "doed-solar-power-plants-table": "DoED Solar Registry",
    },
  },
);
assert.match(claimCard, /Claim evidence/);
assert.match(claimCard, /C-TEST/);
assert.match(claimCard, /NEA Annual Report FY2024\/25/);
assert.match(claimCard, /DoED Solar Registry/);

console.log("OK: wiki reader metadata tests passed");

// Plant class + status chips (reader header).
const chips = renderPlantChips({ plant_class: "hydro-operating", plant_status: "operating" });
assert.match(chips, /Hydro · operating/);
assert.match(chips, /plant-status-operating/);
assert.equal(renderPlantChips(null), "");
assert.equal(renderPlantChips({ plant_class: "bogus<script>", plant_status: "" }), "");
assert.match(renderPageStatus("page_quality: record", { plant_class: "solar", plant_status: "planned" }).line, /Planned/);
assert.equal(readerCategoryLabel("concepts", "page_role: meta"), "About & Methodology");
assert.equal(readerCategoryLabel("concepts", "tags: [hydrology]"), "Explainer");
