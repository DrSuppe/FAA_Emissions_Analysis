#!/bin/zsh
# Copy the assembled paper (docs/paper_ideal) into the working paper repository ../FAA_emissions_paper (T34 ruling
# 2026-12-09: that repo is modifiable; the Overleaf-linked 2027_TurboExpo_Kayser_Emissions stays read-only).
# Usage: scripts/sync_paper_repo.sh [-m "commit message"]   (commits and pushes in the paper repo when -m is given)
set -e
A=$(cd "$(dirname "$0")/.." && pwd); P=${PAPER_REPO:-$A/../FAA_emissions_paper}
python3 "$A/scripts/assemble_paper.py" >/dev/null
rsync -a "$A/docs/paper_ideal/main.tex" "$A/docs/paper_ideal/asmeconf.cls" "$A/docs/paper_ideal/asmeconf.bst" "$A/docs/paper_ideal/references.bib" "$A/docs/paper_ideal/references_overleaf.bib" "$A/docs/paper_ideal/PLAN.md" "$A/docs/paper_ideal/abstract_number_check.md" "$P/"
rsync -a --delete "$A/docs/paper_ideal/sections/" "$P/sections/"
rsync -a --include='*.pdf' --include='*.png' --exclude='*' "$A/docs/paper_ideal/Figures/" "$P/Figures/"
echo "synced to $P"
if [[ "$1" == "-m" && -n "$2" ]]; then cd "$P" && git add -A && git commit -q -m "$2" && git push -q && git log --oneline -1; fi
