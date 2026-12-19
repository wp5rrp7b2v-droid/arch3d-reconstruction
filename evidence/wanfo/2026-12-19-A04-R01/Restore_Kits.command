#!/bin/bash
# Optional local ZIP restoration for offline transfer. Requires no network or additional packages.
set -euo pipefail
cd "$(dirname "$0")"
if command -v shasum >/dev/null; then verify_file(){ shasum -a 256 "$1" | cut -d' ' -f1; }
else verify_file(){ sha256sum "$1" | cut -d' ' -f1; };fi
temp=''
trap 'if [[ -n "$temp" ]]; then rm -f -- "$temp"; fi' EXIT
for folder in A*/Wanfo_*_Kit.zip.parts; do
  file="${folder%.parts}"
  expected="$(cut -d' ' -f1 "$folder/SHA256.txt")"
  if [[ ! -e "$file" ]];then
    temp="$(mktemp "$folder/restore.XXXXXX")"
    cat "$folder"/part-* > "$temp"
    [[ "$(verify_file "$temp")" == "$expected" ]] || { echo "Checksum failed: $file"; exit 1; }
    mv -n "$temp" "$file"
    temp=''
  fi
  [[ "$(verify_file "$file")" == "$expected" ]] || { echo "Different existing file, left untouched: $file"; exit 1; }
  echo "Verified $file"
done
