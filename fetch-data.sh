#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p data
fetch() {
  local name=$1 id=$2 header=$3
  curl -fsSL "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t" -o "data/$name.part"
  local actual
  actual=$(head -n 1 "data/$name.part")
  if [[ "$actual" != "$header"* ]]; then
    printf 'Unexpected CSV header for %s\n' "$name" >&2
    exit 1
  fi
  mv "data/$name.part" "data/$name"
}
fetch nuek-vuh3.csv 1XmmUpuTwNH6YZHZMVRYQe0vJvBy3vQY5 '"call_number","unit_id"'
