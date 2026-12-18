#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="001"
SKILL_SLUG="web-react-component-architecture"
REPO_URL="https://github.com/vbc-official/web-react-component-architecture.git"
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
  printf '  - %s: %s\n' "Target Component or Feature" "File paths, component tree diagram, or feature specification describing the UI surface to architect."
  printf '  - %s: %s\n' "React & TypeScript Version" "Target React version (e.g., React 18 or 19) and whether Server Components or Client Components are used."
  printf '  - %s: %s\n' "State & Data Sources" "Where state originates (URL params, server cache, local UI state, or form state) and which components mutate it."
  printf '  - %s: %s\n' "Customization Requirements" "Known layout variants, theming hooks, accessibility roles, and extension points required by consumers."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Refactored or newly designed component module hierarchy with clear file boundaries."
  printf '%s\n' "2. [ ] Strict TypeScript prop interfaces and discriminated unions with JSDoc comments on public APIs."
  printf '%s\n' "3. [ ] Unit and component tests covering compound subcomponent wiring, edge variants, and error guards."
  printf '%s\n' "4. [ ] Verified zero unnecessary subtree re-renders on primary user interactions."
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
