#!/usr/bin/env bash
# Runs both halves of the comparison. Needs ontologic-exe, z3, cvc5, vampire, uv and Java.
#   ONTOLOGIC=/path/to/ontologic-exe ONTOLOGIC_LIB=/path/to/OntoLogic/ontologic-lib \
#   BFO_CORE=/path/to/ontology-catalog/vendor/bfo/bfo-core.ttl O4T=/path/to/BFO-4-tier ./run.sh
set -uo pipefail
: "${ONTOLOGIC:?}" "${ONTOLOGIC_LIB:?}" "${BFO_CORE:?}" "${O4T:?}"
cd "$(dirname "$0")" || exit 1
export LC_ALL=C.UTF-8   # ontologic-exe fails on its own output under the C locale
lib=(--lib-path "$ONTOLOGIC_LIB")
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
check() {  # one file, one prover; paths are cut so results do not depend on the machine
  local out code
  out=$("$ONTOLOGIC" -i "logic/$1.logic" --solve -p "$2" -T 60 "${lib[@]}" 2>&1); code=$?
  echo "$1 [$2] exit $code: $(grep -E 'SAT|empty|error' <<<"$out" | sed 's#[^ ]*/logic/##g' | cut -c1-110 | tr '\n' ' ')"
}
files=(sd1 facts-self-approved facts-self-approved-closed policy-conflict bfo-category-error bfo-real-iris)
for f in "${files[@]}"; do
  for p in z3 cvc5 vampire; do check "$f" "$p" >"$tmp/$f.$p" & done
  wait   # three provers at a time
done
for f in "${files[@]}"; do cat "$tmp/$f".{z3,cvc5,vampire}; done
rm -rf out
for t in owl shacl; do
  "$ONTOLOGIC" -i logic/sd1.logic -t "$t" -o "out/$t" "${lib[@]}" 2>&1 | grep -E 'Warning'
done
"$ONTOLOGIC" -i logic/bfo-real-iris-ok.logic -t owl -o out/real "${lib[@]}" >/dev/null 2>&1
grep -o 'obo/BFO_[0-9A-Za-z_]*' out/real/* | sort -u | tr '\n' ' '; echo
grep -c 'skos:definition\|rdfs:label' out/owl/ontology.owl | sed 's/^/labels or definitions in OWL export: /'
uv run owl_side.py "$BFO_CORE" "$O4T"
