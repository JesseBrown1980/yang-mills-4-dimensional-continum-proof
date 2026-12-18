#!/bin/sh
# Run from any directory. No network, no solver and no downloads.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
cp proof/*.py proof/*.gz "$tmp"/
case "$#" in
    0) fast=--fast ;;
    1) if [ "$1" != --python ]; then echo 'Usage: sh replay.sh [--python]' >&2; exit 2; fi
       fast= ;;
    *) echo 'Usage: sh replay.sh [--python]' >&2; exit 2 ;;
esac
compare() {
    name=$1
    shift
    python3 -I -B "$@" > "$tmp/$name.hbp"
    cmp "receipts/$name.hbp" "$tmp/$name.hbp"
    cat "$tmp/$name.hbp"
}
if [ -n "$fast" ]; then
    c++ -std=c++17 -O3 -Wall -Wextra -Werror -ftrapv proof/positive.cpp -o "$tmp/positive"
    compare native "$tmp/controls.py"
fi
compare lower "$tmp/verify.py"
compare upper16 "$tmp/upper.py" upper16 $fast
compare polish256 "$tmp/upper.py" polish256 $fast
compare point16 "$tmp/point.py" $fast
echo 'PASS | 4 lower witnesses | 3 upper witnesses | 720 matrix inequalities'
