#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="382"
SKILL_SLUG="str-captable-safe-equity-dilution"
REPO_URL="https://github.com/vbc-official/str-captable-safe-equity-dilution.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Current Cap Table" "Existing common shares, issued options, and unallocated option pool shares."
  printf '  - %s: %s\n' "Outstanding Convertibles" "Principal, valuation cap, discount %, and pre/post-money type for each SAFE or note."
  printf '  - %s: %s\n' "New Round Terms" "Pre-money valuation, new investment amount, and target post-money unallocated option pool %."
  printf '  - %s: %s\n' "Pro-Rata & Liquidation Terms" "Any investor pro-rata rights, accrued note interest, or non-standard preferences."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Pre-round and post-round pro-forma cap table model"
  printf '%s\n' "2. [ ] SAFE and convertible note conversion waterfall schedule"
  printf '%s\n' "3. [ ] Option pool top-up and effective pre-money valuation calculation"
  printf '%s\n' "4. [ ] Founder dilution sensitivity table across valuation scenarios"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
