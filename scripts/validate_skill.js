#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "382",
  "slug": "str-captable-safe-equity-dilution",
  "title": "Modeling Cap Tables, SAFEs, Priced Rounds, and Option Pool Dilution",
  "description": "Models founder ownership across post-money SAFEs, convertible notes, valuation caps, discount rates, option pool shuffles, and Series A priced equity rounds.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Current Cap Table",
      "detail": "Existing common shares, issued options, and unallocated option pool shares."
    },
    {
      "field": "Outstanding Convertibles",
      "detail": "Principal, valuation cap, discount %, and pre/post-money type for each SAFE or note."
    },
    {
      "field": "New Round Terms",
      "detail": "Pre-money valuation, new investment amount, and target post-money unallocated option pool %."
    },
    {
      "field": "Pro-Rata & Liquidation Terms",
      "detail": "Any investor pro-rata rights, accrued note interest, or non-standard preferences."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Inventory Existing Fully Diluted Shares",
      "actions": [
        "Sum all issued common shares, exercised options, and granted/unallocated option pool shares.",
        "Verify whether any advisor shares or warrants are outstanding and include them in the starting denominator."
      ]
    },
    {
      "stepTitle": "Compute Post-Money SAFE Ownership Slices",
      "actions": [
        "Divide each post-money SAFE amount by its respective post-money valuation cap to determine its exact pre-round ownership %.",
        "Sum all post-money SAFE percentages and apply the implied dilution to existing common shareholders."
      ]
    },
    {
      "stepTitle": "Calculate Priced-Round Conversion Prices",
      "actions": [
        "Compute the Cap Price (Valuation Cap / Company Capitalization) and Discount Price (Round Price * (1 - Discount %)).",
        "Convert each SAFE/note at the lower of the two prices and track any shadow preferred share overhang."
      ]
    },
    {
      "stepTitle": "Solve Option Pool Shuffle Simultaneously",
      "actions": [
        "Calculate the exact new option pool shares required so the unallocated pool equals the investor's target post-money %.",
        "Verify that the option pool increase reduces the effective pre-money price per share paid by the lead investor."
      ]
    },
    {
      "stepTitle": "Generate Pro-Forma Cap Table and Sensitivity",
      "actions": [
        "Produce a clean before-and-after pro-forma cap table showing share counts, price per share, and ownership %.",
        "Run a sensitivity table across 3 valuation scenarios so founders see exact dilution impact."
      ]
    }
  ],
  "rules": [
    "Post-Money SAFE Ownership % = SAFE Investment / Post-Money Valuation Cap.",
    "Conversion Price = MIN(Valuation Cap / Fully Diluted Pre-Round Shares, Round Price * (1 - Discount Rate)).",
    "Post-Money Valuation = Pre-Money Valuation + New Investment (including option pool top-up inside Pre-Money)."
  ],
  "pitfalls": [
    "Stacking multiple post-money SAFEs without realizing they dilute founders cumulatively rather than diluting each other.",
    "Ignoring the option pool shuffle and overestimating founder post-Series A ownership by 5-8%.",
    "Confusing pre-money and post-money SAFE mechanics when mixing older and newer YC templates."
  ],
  "checklist": [
    "Pre-round and post-round pro-forma cap table model",
    "SAFE and convertible note conversion waterfall schedule",
    "Option pool top-up and effective pre-money valuation calculation",
    "Founder dilution sensitivity table across valuation scenarios"
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
