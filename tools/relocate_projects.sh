#!/usr/bin/env bash
# Move the polish-law project family into one folder and keep Claude Code sessions resumable.
#
#   bash relocate_projects.sh            # dry run: prints every step, changes nothing
#   bash relocate_projects.sh --apply    # does it
#   add --force to let pipelines (d9_*, chains) keep running: a same-disk rename does not disturb them;
#   Claude Code sessions still block
#
# Run it from a plain terminal AFTER closing every Claude Code session that works in these folders
# (the script refuses while any process has its working directory inside them).
#
# What it does:
#   1. mv ~/Projects/{poland-law-lean,polish-law-lean,polish-law-lean-video} -> ~/Projects/polish-law/
#      and creates an empty ~/Projects/polish-law/nomystria/ (slot for the final comparison clone).
#   2. Leaves symlinks at the old paths, so hard-coded paths (build_public.sh, scripts, other sessions)
#      keep working.
#   3. Copies Claude Code's per-folder state (~/.claude/projects/<encoded path>/: session transcripts and
#      memory) to the encoded new path, and copies the folder entries in ~/.claude.json. Originals stay.
#   4. Writes ~/Projects/polish-law/README.md with the session ids and the resume commands.
set -euo pipefail

APPLY=0; FORCE=0
for a in "$@"; do [[ "$a" == "--apply" ]] && APPLY=1; [[ "$a" == "--force" ]] && FORCE=1; done
SRC="$HOME/Projects"
DST="$HOME/Projects/polish-law"
REPOS=(poland-law-lean polish-law-lean polish-law-lean-video)
CP="$HOME/.claude/projects"

run() { echo "+ $*"; if (( APPLY )); then "$@"; fi; }
enc() { printf '%s' "$1" | sed 's#[^A-Za-z0-9]#-#g'; }   # Claude Code's folder-name encoding

echo "== mode: $([[ $APPLY == 1 ]] && echo APPLY || echo 'DRY RUN (add --apply)')"

# 0. safety checks
for r in "${REPOS[@]}"; do
  if [[ -L "$SRC/$r" ]]; then echo "!! $SRC/$r is already a symlink (moved before?); stopping"; exit 1; fi
  [[ -d "$SRC/$r" ]] || { echo "!! missing $SRC/$r"; exit 1; }
done
# A rename on the same filesystem does not disturb processes whose working directory is inside (their cwd
# follows the inode), so long-running services may stay up. Claude Code sessions must be closed: they keep
# writing the transcript under the OLD folder key, so the copy made below would miss the last messages.
busy=0
for p in /proc/[0-9]*; do
  c=$(readlink "$p/cwd" 2>/dev/null || true)
  [[ "${p#/proc/}" == "$$" ]] && continue
  for r in "${REPOS[@]}"; do
    if [[ "$c" == "$SRC/$r" || "$c" == "$SRC/$r/"* ]]; then
      cmd=$(tr '\0' ' ' < "$p/cmdline" 2>/dev/null | cut -c1-90)
      re_claude='claude-code|/claude |^claude '; re_pipe='d9_mine|d9_verify|chain[0-9]*[.]sh|hf download'
      blk=0; [[ "$cmd" =~ $re_claude ]] && blk=1; (( ! FORCE )) && [[ "$cmd" =~ $re_pipe ]] && blk=1
      if (( blk )); then
        echo "!! BLOCKING pid ${p#/proc/}: $cmd"; busy=1
      else
        echo "   ok (keeps running) pid ${p#/proc/}: $cmd"
      fi
    fi
  done
done
if (( busy )); then echo "!! close the BLOCKING processes first (Claude Code sessions in VS Code too, pipelines)"; (( APPLY )) && exit 1; fi

# 1-2. move and leave symlinks
run mkdir -p "$DST/nomystria"
for r in "${REPOS[@]}"; do
  run mv "$SRC/$r" "$DST/$r"
  run ln -s "$DST/$r" "$SRC/$r"
done

# 3. Claude Code state
for r in "${REPOS[@]}"; do
  old="$CP/$(enc "$SRC/$r")"; new="$CP/$(enc "$DST/$r")"
  if [[ -d "$old" ]]; then
    if [[ -e "$new" ]]; then echo "   $new exists, leaving it"; else run cp -a "$old" "$new"; fi
  fi
done
if (( APPLY )); then
  cp -a "$HOME/.claude.json" "$HOME/.claude.json.bak-relocate-$(date +%Y%m%d-%H%M%S)"
  python3 - "$SRC" "$DST" "${REPOS[@]}" <<'EOF'
import json, sys, pathlib
src, dst, repos = sys.argv[1], sys.argv[2], sys.argv[3:]
p = pathlib.Path.home() / ".claude.json"
d = json.loads(p.read_text())
pr = d.setdefault("projects", {})
for r in repos:
    o, n = f"{src}/{r}", f"{dst}/{r}"
    if o in pr and n not in pr:
        pr[n] = pr[o]
        print(f"   ~/.claude.json: copied entry {o} -> {n}")
p.write_text(json.dumps(d, indent=2, ensure_ascii=False))
EOF
else
  echo "+ copy ~/.claude.json project entries to the new paths (backup first)"
fi

# 4. README with session ids
readme() {
  echo "# polish-law: project family"
  echo
  echo "Moved here from ~/Projects on $(date +%F). The old paths are symlinks to these folders."
  echo
  echo "| folder | what |"
  echo "|---|---|"
  echo "| poland-law-lean | working repo (private): pipeline, data (gitignored), results, Lean |"
  echo "| polish-law-lean | clean public snapshot, built by poland-law-lean/docs/publication/build_public.sh |"
  echo "| polish-law-lean-video | promo video (Remotion) |"
  echo "| nomystria | empty slot: clone michalasobczak/nomystria-polskie-prawo-lean here for the final comparison |"
  echo
  echo "## Claude Code sessions (resume from inside the folder)"
  echo
  for r in "${REPOS[@]}"; do
    d="$CP/$(enc "$SRC/$r")"
    [[ -d "$d" ]] || continue
    for f in $(ls -t "$d"/*.jsonl 2>/dev/null); do
      id=$(basename "$f" .jsonl)
      echo "- \`cd $DST/$r && claude --resume $id\` (last activity $(date -r "$f" '+%F %H:%M'))"
    done
  done
}
if (( APPLY )); then readme > "$DST/README.md"; echo "   wrote $DST/README.md"; else echo "+ write $DST/README.md:"; readme | sed 's/^/    /'; fi

echo "== done. Next: cd $DST/poland-law-lean && claude --resume <id>   (ids above)"
echo "   If Python scripts complain about the venv, run: cd $DST/poland-law-lean && uv venv --allow-existing && uv pip install -r requirements.txt (or uv sync)."
