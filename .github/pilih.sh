#!/bin/bash
# Menentukan episode yang dikerjakan: input manual, atau folder yang berubah di commit terakhir.
set -euo pipefail
s="${MANUAL:-}"
[ -n "$s" ] || s=$(git diff --name-only HEAD~1 HEAD | grep -oP "$POLA" | sort -u | head -1 || true)
[[ "$s" =~ ^[a-z0-9-]{3,50}$ && -f "episode/$s/naskah.json" ]] || { echo "tidak ada episode yang perlu dikerjakan"; echo "slug=" >> "$GITHUB_OUTPUT"; exit 0; }
echo "slug=$s" >> "$GITHUB_OUTPUT"
python3 - "$s" >> "$GITHUB_OUTPUT" <<'PY'
import json, sys
N = json.load(open(f"episode/{sys.argv[1]}/naskah.json", encoding="utf-8")); T = json.load(open("suara_tokoh/daftar.json", encoding="utf-8"))
print("adegan=" + json.dumps(sorted({l["adegan"] for l in N["kalimat"]} | {int(k) for k in N.get("adegan", {})}))); print("tokoh=" + ("ya" if set(N.get("tokoh_baru", {})) - set(T) else "tidak"))
PY
