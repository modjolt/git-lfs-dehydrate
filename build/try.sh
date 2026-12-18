#!/usr/bin/env bash
# Tries a download on this system: unpacks it, checks its version, and runs the mod's two checks with it.
# Usage: build/try.sh <folder with the downloads>
set -euo pipefail
dist=$(cd "$1" && pwd); here=$(cd "$(dirname "$0")/.." && pwd); work=$(mktemp -d)
case "$(uname -s)/$(uname -m)" in
  Linux/x86_64) f=git-lfs-dehydrate_linux_amd64 ;;
  Linux/aarch64) f=git-lfs-dehydrate_linux_arm64 ;;
  Darwin/x86_64) f=git-lfs-dehydrate_darwin_amd64 ;;
  Darwin/arm64) f=git-lfs-dehydrate_darwin_arm64 ;;
  *) echo "no download for $(uname -s)/$(uname -m)"; exit 1 ;;
esac
tar -xzf "$dist/$f.tar.gz" -C "$work"
v=$("$work/git-lfs/git-lfs" version); echo "$v"
grep -qF 'git-lfs/3.8.1-modjolt.1 ' <<< "$v"
export GIT_LFS_BIN="$work/git-lfs/git-lfs"
python3 "$here/dehydrate/checks/dehydrate.py" dehydrate
python3 "$here/dehydrate/checks/dehydrate.py" stock
