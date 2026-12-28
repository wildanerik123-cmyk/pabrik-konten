#!/bin/bash
# kirim.sh SLUG BERKAS...  : simpan gambar/catatan di cabang "pratinjau" (tidak memicu alur lain)
set -euo pipefail
slug=$1; shift; t=$(mktemp -d); url="https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
for i in 1 2 3 4; do
  rm -rf "$t"; git clone -q --depth 1 -b pratinjau "$url" "$t" 2>/dev/null || { mkdir -p "$t"; git -C "$t" init -q -b pratinjau; git -C "$t" remote add origin "$url"; }
  mkdir -p "$t/$slug"; for f in "$@"; do [ -f "$f" ] && cp "$f" "$t/$slug/"; done; echo "$GITHUB_SHA" > "$t/$slug/versi.txt"
  git -C "$t" add -A; git -C "$t" -c user.name=pabrik -c user.email=pabrik@users.noreply.github.com commit -qm "$slug" || true
  git -C "$t" push -q origin pratinjau && exit 0; sleep $((i*5))
done; exit 1
