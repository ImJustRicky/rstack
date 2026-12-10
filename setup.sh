#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
mode="symlink"
dry_run=0
want_claude=0
want_agents=0

usage() {
  cat <<'EOF'
Usage: bash setup.sh [--dry-run] [--copy] [--claude] [--agents]

Install root rstack skill folders as symlinks by default.
With no target option, installs to both ~/.claude/skills and ~/.agents/skills.

  --dry-run  Show planned actions without changing files
  --copy     Copy skills instead of linking them
  --claude   Install only to ~/.claude/skills
  --agents   Install only to ~/.agents/skills
  --help     Show this help
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --dry-run) dry_run=1 ;;
    --copy) mode="copy" ;;
    --claude) want_claude=1 ;;
    --agents) want_agents=1 ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

if [ "$want_claude" -eq 0 ] && [ "$want_agents" -eq 0 ]; then
  want_claude=1
  want_agents=1
fi

if [ -z "${HOME:-}" ]; then
  echo "HOME is not set" >&2
  exit 1
fi

targets=()
[ "$want_claude" -eq 1 ] && targets+=("$HOME/.claude/skills")
[ "$want_agents" -eq 1 ] && targets+=("$HOME/.agents/skills")

skills=()
for candidate in "$repo_dir"/*/; do
  [ -f "${candidate}SKILL.md" ] || continue
  skills+=("${candidate%/}")
done

if [ "${#skills[@]}" -eq 0 ]; then
  echo "No root skill folders found in $repo_dir" >&2
  exit 1
fi

same_directory() {
  local left="$1" right="$2" left_real right_real
  [ -d "$left" ] && [ -d "$right" ] || return 1
  left_real="$(cd "$left" && pwd -P)"
  right_real="$(cd "$right" && pwd -P)"
  [ "$left_real" = "$right_real" ]
}

# Preflight every destination so a collision cannot leave a partial install.
for target in "${targets[@]}"; do
  for skill in "${skills[@]}"; do
    dest="$target/$(basename "$skill")"
    if [ -L "$dest" ]; then
      if ! same_directory "$dest" "$skill"; then
        echo "Refusing to overwrite unrelated symlink: $dest" >&2
        exit 1
      fi
    elif [ -e "$dest" ]; then
      echo "Refusing to overwrite existing path: $dest" >&2
      exit 1
    fi
  done
done

for target in "${targets[@]}"; do
  if [ "$dry_run" -eq 1 ]; then
    echo "would ensure directory: $target"
  else
    mkdir -p "$target"
  fi

  for skill in "${skills[@]}"; do
    dest="$target/$(basename "$skill")"
    if [ -L "$dest" ] && same_directory "$dest" "$skill"; then
      echo "already linked: $dest"
      continue
    fi

    if [ "$mode" = "copy" ]; then
      if [ "$dry_run" -eq 1 ]; then
        echo "would copy: $skill -> $dest"
      else
        cp -R "$skill" "$dest"
        echo "copied: $dest"
      fi
    else
      if [ "$dry_run" -eq 1 ]; then
        echo "would link: $skill -> $dest"
      else
        ln -s "$skill" "$dest"
        echo "linked: $dest"
      fi
    fi
  done
done
