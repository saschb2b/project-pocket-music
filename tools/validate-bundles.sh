#!/usr/bin/env bash
# Validate both knowledge bundles under the producer gate.
#
# The validators are not vendored here -- they ship with the okf and odsf
# skills and track their specs, so a copy in this repo would rot. This locates
# them instead.
#
#   ./tools/validate-bundles.sh
#   SKILLS_DIR=/path/to/skills/skills/engineering ./tools/validate-bundles.sh

set -uo pipefail
cd "$(dirname "$0")/.."

find_skills() {
  [ -n "${SKILLS_DIR:-}" ] && { echo "$SKILLS_DIR"; return; }
  for c in \
    "$HOME"/.claude/plugins/marketplaces/*/skills/engineering \
    "$HOME"/.claude/skills/engineering \
    ../skills/skills/engineering \
    ./skills/skills/engineering
  do
    [ -f "$c/okf/okf-validate.mjs" ] && { echo "$c"; return; }
  done
}

SK="$(find_skills)"
if [ -z "$SK" ]; then
  cat >&2 <<'MSG'
Cannot find the okf/odsf validators.

Install the skills as a plugin:
    /plugin marketplace add saschb2b/skills

or clone them and point at the directory:
    git clone https://github.com/saschb2b/skills
    SKILLS_DIR=$PWD/skills/skills/engineering ./tools/validate-bundles.sh
MSG
  exit 2
fi

echo "validators: $SK"
fail=0
run() { echo; echo "--- $* ---"; node "$@" || fail=1; }

# docs/ is plain OKF. design/system/ is ODSF, whose first rule is OKF
# conformance, so it gets checked by both.
run "$SK/okf/okf-validate.mjs"   docs           --strict --drift
run "$SK/odsf/odsf-validate.mjs" design/system  --strict
run "$SK/okf/okf-validate.mjs"   design/system  --strict --drift

echo
[ "$fail" -eq 0 ] && echo "both bundles conformant" || echo "producer gate FAILED"
exit "$fail"
