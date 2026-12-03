#!/usr/bin/env bash
# Sync remote config files from their upstream URLs.
# Reads sync-manifest.tsv (repo_path<TAB>upstream_url<TAB>label).
# A failed fetch is skipped and never aborts the whole sync.
set -u
cd "$(dirname "$0")/.."

CHANGED=0
FAILED=0
while IFS=$'\t' read -r path url label; do
  # skip comments and empty lines
  case "$path" in ''|'#'*) continue;; esac
  tmp="$(mktemp)"
  if curl -fsSL --max-time 60 -o "$tmp" "$url"; then
    if [ ! -f "$path" ] || ! cmp -s "$tmp" "$path"; then
      mkdir -p "$(dirname "$path")"
      mv "$tmp" "$path"
      echo "UPDATED: $path  ($label)"
      CHANGED=1
    else
      rm -f "$tmp"
    fi
  else
    echo "FAILED: $url  ($label)"
    rm -f "$tmp"
    FAILED=$((FAILED+1))
  fi
done < sync-manifest.tsv

echo "sync done: changed=$CHANGED failed=$FAILED"
if [ "$CHANGED" = "1" ]; then exit 10; fi
exit 0
