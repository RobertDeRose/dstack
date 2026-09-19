#!/usr/bin/env bash
set -euo pipefail

repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)
cd "$repo_root"

expected=(
  audit-project
  dstack
  implement
  plan
  review-plan
  setup-project
)

task_skills=(
  audit-project
  implement
  plan
  review-plan
  setup-project
)

if [[ -e SKILL.md ]]; then
  echo "error: root SKILL.md would obscure the sibling multi-skill layout" >&2
  exit 1
fi

mapfile -t actual < <(find skills -mindepth 2 -maxdepth 2 -name SKILL.md -print | sed -E 's#^skills/([^/]+)/SKILL\.md$#\1#' | sort)
mapfile -t wanted < <(printf '%s\n' "${expected[@]}" | sort)

if [[ "${actual[*]}" != "${wanted[*]}" ]]; then
  echo "error: discovered skill directories do not match the maintained set" >&2
  printf 'expected: %s\n' "${wanted[*]}" >&2
  printf 'actual:   %s\n' "${actual[*]}" >&2
  exit 1
fi

for skill in "${expected[@]}"; do
  file="skills/$skill/SKILL.md"
  name=$(awk 'BEGIN { in_frontmatter=0 } NR == 1 && $0 == "---" { in_frontmatter=1; next } in_frontmatter && $0 == "---" { exit } in_frontmatter && /^name:[[:space:]]*/ { sub(/^name:[[:space:]]*/, ""); print; exit }' "$file")
  description=$(awk 'BEGIN { in_frontmatter=0 } NR == 1 && $0 == "---" { in_frontmatter=1; next } in_frontmatter && $0 == "---" { exit } in_frontmatter && /^description:[[:space:]]*/ { sub(/^description:[[:space:]]*/, ""); print; exit }' "$file")

  if [[ "$name" != "$skill" ]]; then
    echo "error: $file declares name '$name', expected '$skill'" >&2
    exit 1
  fi
  if [[ -z "$description" ]]; then
    echo "error: $file is missing a frontmatter description" >&2
    exit 1
  fi
done

for skill in "${task_skills[@]}"; do
  file="skills/$skill/SKILL.md"
  if ! awk '
    BEGIN { in_frontmatter=0; in_depends=0; found=0 }
    NR == 1 && $0 == "---" { in_frontmatter=1; next }
    in_frontmatter && $0 == "---" { exit }
    in_frontmatter && /^depends:[[:space:]]*$/ { in_depends=1; next }
    in_frontmatter && in_depends && /^[[:space:]]*-[[:space:]]+dstack[[:space:]]*$/ { found=1 }
    in_frontmatter && in_depends && /^[^[:space:]]/ { in_depends=0 }
    END { exit(found ? 0 : 1) }
  ' "$file"; then
    echo "error: $file must declare dstack as a dependency" >&2
    exit 1
  fi
done

for reference in assignments documentation native-work pi review testing; do
  test -f "skills/dstack/references/$reference.md" || {
    echo "error: missing shared reference skills/dstack/references/$reference.md" >&2
    exit 1
  }
done

for recipe in python-cli python-http-api rust-cli; do
  test -f "skills/setup-project/references/recipes/$recipe.md" || {
    echo "error: missing setup-project recipe $recipe" >&2
    exit 1
  }
done

printf 'Validated %d installable skills and shared support files.\n' "${#expected[@]}"
