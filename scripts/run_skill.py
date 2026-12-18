#!/usr/bin/env python3
"""Python runner and input validator for str-captable-safe-equity-dilution."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
