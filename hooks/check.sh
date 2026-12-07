#!/usr/bin/env bash
input=$(cat)
cd "${CLAUDE_PROJECT_DIR:-$PWD}" || exit 0
script=.cstack/check.sh
trusted="$HOME/.claude/cstack/trusted"
state="$HOME/.claude/cstack/state"
mkdir -p "$state"
key=$(printf '%s' "$PWD" | sha256sum | cut -c1-16)

warn() { printf '{"systemMessage":"cstack: %s"}\n' "$1"; exit 0; }

if [ ! -f "$script" ]; then
  grep -qsF "  $PWD/$script" "$trusted" && warn "freigegebenes .cstack/check.sh fehlt, nichts wurde geprüft"
  exit 0
fi
grep -qsxF "$(sha256sum "$PWD/$script")" "$trusted" ||
  warn ".cstack/check.sh ist nicht freigegeben oder wurde geändert, nichts wurde geprüft (/cstack:guard)"

fingerprint() {
  {
    git rev-parse HEAD
    git diff HEAD
    git ls-files -o --exclude-standard -z | xargs -0r sha256sum
    sha256sum "$script"
  } 2>/dev/null | sha256sum | cut -c1-64
}
in_git=$(git rev-parse --is-inside-work-tree 2>/dev/null)
before=$(fingerprint)
[ "$in_git" = true ] && [ "$before" = "$(cat "$state/$key.ok" 2>/dev/null)" ] && exit 0

if output=$(bash "$script" 2>&1); then
  fingerprint > "$state/$key.ok"
  rm -f "$state/$key.fail"
  exit 0
fi

if [ "$in_git" = true ] && grep -q '"stop_hook_active": *true' <<<"$input" &&
  [ "$before" = "$(cat "$state/$key.fail" 2>/dev/null)" ]; then
  warn "Checks schlagen weiterhin fehl und es gab keine Änderung mehr"
fi
printf '%s' "$before" > "$state/$key.fail"
{
  echo "cstack: .cstack/check.sh ist fehlgeschlagen. Behebe die Ursache. Checks nicht abschwächen oder unterdrücken. Geht das nicht, erkläre dem Nutzer warum."
  tail -n 60 <<<"$output"
} >&2
exit 2
