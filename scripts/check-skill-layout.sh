#!/usr/bin/env bash
#
# Validates the multi-skill layout under skills/.
#
# Skills are discovered from the filesystem, so adding or removing a skill
# needs no change here. Skill prose is not inspected, and links to supporting
# files are checked by the Markdown linter, not by this script.

set -euo pipefail

# The shared skill that every other skill must declare as a dependency.
readonly SHARED_SKILL='dstack'

#######################################
# Prints an error message to stderr.
# Arguments:
#   Message text.
#######################################
err() {
  echo "error: $*" >&2
}

#######################################
# Prints the YAML frontmatter of a skill file, without the --- delimiters.
# Arguments:
#   Path to a SKILL.md file.
# Outputs:
#   Frontmatter lines to stdout; nothing when the file has no frontmatter.
#######################################
frontmatter() {
  awk '
    NR == 1 && $0 == "---" { inside = 1; next }
    inside && $0 == "---" { exit }
    inside { print }
  ' "$1"
}

#######################################
# Prints the value of a scalar frontmatter field, without surrounding quotes.
# Arguments:
#   Path to a SKILL.md file.
#   Field name.
# Outputs:
#   The value to stdout; nothing when the field is absent or empty.
#######################################
frontmatter_field() {
  frontmatter "$1" \
    | sed -n "s/^$2:[[:space:]]*//p" \
    | sed -e 's/^"\(.*\)"$/\1/' -e 's/[[:space:]]*$//'
}

#######################################
# Checks whether a skill lists the shared skill under its depends field.
# Arguments:
#   Path to a SKILL.md file.
# Returns:
#   0 if the dependency is declared, non-zero otherwise.
#######################################
depends_on_shared_skill() {
  frontmatter "$1" | awk -v shared="${SHARED_SKILL}" '
    /^depends:[[:space:]]*$/ { in_depends = 1; next }
    /^[^[:space:]]/ { in_depends = 0 }
    in_depends && $1 == "-" && $2 == shared && NF == 2 { found = 1 }
    END { exit(found ? 0 : 1) }
  '
}

#######################################
# Validates one skill directory.
# Arguments:
#   Skill directory, such as skills/plan.
# Outputs:
#   One error line to stderr per problem found.
# Returns:
#   0 if the skill is valid, 1 otherwise.
#######################################
check_skill() {
  local dir="$1"
  local skill="${dir##*/}"
  local file="${dir}/SKILL.md"
  local name
  local status=0

  if [[ ! -f "${file}" ]]; then
    err "${dir} has no SKILL.md"
    return 1
  fi

  # The installer identifies a skill by its frontmatter name, so a name that
  # differs from the directory installs under an unexpected path.
  name="$(frontmatter_field "${file}" name)"
  if [[ "${name}" != "${skill}" ]]; then
    err "${file} declares name '${name}', expected '${skill}'"
    status=1
  fi
  if [[ -z "$(frontmatter_field "${file}" description)" ]]; then
    err "${file} is missing a frontmatter description"
    status=1
  fi
  if [[ "${skill}" != "${SHARED_SKILL}" ]] \
    && ! depends_on_shared_skill "${file}"; then
    err "${file} must declare ${SHARED_SKILL} as a dependency"
    status=1
  fi
  return "${status}"
}

#######################################
# Validates every skill directory in the repository.
# Outputs:
#   Errors to stderr, or a one-line summary to stdout on success.
# Returns:
#   0 if the layout is valid, 1 otherwise.
#######################################
main() {
  local dir
  local count=0
  local status=0

  cd "$(dirname "${BASH_SOURCE[0]}")/.."

  if [[ -e SKILL.md ]]; then
    err "root SKILL.md would obscure the sibling multi-skill layout"
    status=1
  fi
  if [[ ! -f "skills/${SHARED_SKILL}/SKILL.md" ]]; then
    err "missing shared skill skills/${SHARED_SKILL}/SKILL.md"
    status=1
  fi

  for dir in skills/*/; do
    [[ -d "${dir}" ]] || continue
    check_skill "${dir%/}" || status=1
    count=$((count + 1))
  done

  if ((status != 0)); then
    return 1
  fi
  echo "Validated ${count} installable skills."
}

main "$@"
