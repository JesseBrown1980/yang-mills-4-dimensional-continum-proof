#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
cp ./*.py ./*.gz ./*.txt "$work/"
check() {
    label=$1
    shift
    python3 -I -B "$@" >"$work/$label.hbp"
    cmp "$label.hbp" "$work/$label.hbp"
    cat "$work/$label.hbp"
}
fast=''
case "$#" in
    0) c++ -O3 -ftrapv -Wall -Wextra -Werror -std=c++17 positive.cpp -o "$work/positive"
       check native "$work/controls.py"
       fast=--fast ;;
    1) [ "$1" = "--python" ] || exit 2 ;;
    *) exit 2 ;;
esac
check minimum "$work/minimum.py"
check curl "$work/curl.py"
check range "$work/range_bound.py"
check lower "$work/verify.py"
check upper "$work/upper.py" $fast
echo 'PASS | global curl minimum | conditional range | 111011 on 256 momenta'

