#!/usr/bin/env bash
# Run every tests/test_*.py file and every VOL checker, unfiltered.
# The VOL checker outputs are compared byte for byte with their frozen receipts.
# Usage: bash scripts/run_all_tests.sh [OUTDIR [PART PARTS]]
# With PART and PARTS only every PARTS-th run is done, beginning with PART
# (0 to PARTS-1); all parts together are the full suite.
set -uo pipefail
out="${1:-build/run-all}"
part="${2:-0}"
parts_total="${3:-1}"
if ! [[ "$part" =~ ^[0-9]+$ && "$parts_total" =~ ^[1-9][0-9]*$ ]] || [ "$part" -ge "$parts_total" ]; then
  echo "usage: $0 [OUTDIR [PART PARTS]], 0 <= PART < PARTS" >&2
  exit 2
fi
index=-1
mkdir -p "$out"
fail=0
total=0

# the next run of the suite: does it belong to this part?
mine() {
  index=$((index + 1))
  [ $((index % parts_total)) -eq "$part" ]
}

run() {
  local file="$1" log="$2"
  local start end
  start=$(date +%s)
  if python3 -B "$file" > "$log" 2>&1; then
    end=$(date +%s)
    echo "RUN_ALL|file=$file|status=PASS|seconds=$((end - start))|json=0"
  else
    end=$(date +%s)
    echo "RUN_ALL|file=$file|status=FAIL|seconds=$((end - start))|json=0"
    tail -5 "$log" | sed 's/^/    /'
    fail=$((fail + 1))
  fi
  total=$((total + 1))
}

for t in tests/test_*.py; do
  mine || continue
  run "$t" "$out/$(basename "$t" .py).log"
done

# VOL checker -> frozen receipt (byte-identical output required).
pairs="
ym4_su2_vol03_cube_haar_cell_tree:YM4-VOL03-CUBE-HAAR-TREE-20261122
ym4_su2_vol04_full_fourth_schur:YM4-VOL04-COMPLETE-FOURTH-SCHUR-20261122
ym4_su2_vol04_independent_parity_audit:YM4-VOL04-INDEPENDENT-QUARTIC-PARITY-20261122
ym4_su2_vol05_wilson_spectral_support:YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122
ym4_su2_vol06_full_spectrum:YM4-VOL06-FULL-PHYSICAL-GAP-20261122
ym4_su2_vol07_block_rate:YM4-VOL07-PHYSICAL-BLOCK-RATE-20261122
ym4_su2_vol08_wilson_star:YM4-VOL08-WILSON-STAR-20261122
ym4_su2_vol09_periodic_good_star:YM4-VOL09-PERIODIC-GOOD-STAR-20261122
ym4_su2_vol10_bad_island:YM4-VOL10-BAD-ISLAND-20261122
ym4_su2_vol11_separated_defects:YM4-VOL11-SEPARATED-DEFECTS-20261122
ym4_su2_vol12_chessboard_clusters:YM4-VOL12-CHESSBOARD-CLUSTERS-20261124
"
for pair in $pairs; do
  mine || continue
  checker="tests/${pair%%:*}.py"
  receipt="docs/certificate-atlas/${pair##*:}.hbp"
  log="$out/${pair%%:*}.hbp"
  run "$checker" "$log"
  if cmp -s "$log" "$receipt"; then
    echo "RUN_ALL|receipt=$receipt|byte_identical=YES|json=0"
  else
    echo "RUN_ALL|receipt=$receipt|byte_identical=NO|json=0"
    fail=$((fail + 1))
  fi
done

# VOL14 blocking line: replay each frozen receipt the way its own workflow
# does. Several scripts in one entry are concatenated (comma separated).
# D3H's 20-cell GitRAM replay stays in its own workflow, which runs weekly.
while IFS='|' read -r name cmds; do
  [ -n "$name" ] || continue
  mine || continue
  receipt="docs/certificate-atlas/$name.hbp"
  log="$out/$name.hbp"
  : > "$log"
  status=PASS
  start=$(date +%s)
  IFS=',' read -r -a parts <<< "$cmds"
  for cmd in "${parts[@]}"; do
    read -r -a argv <<< "$cmd"
    if ! python3 -B "${argv[@]}" >> "$log" 2>> "$log.err"; then
      status=FAIL
      tail -5 "$log.err" | sed 's/^/    /'
    fi
  done
  end=$(date +%s)
  echo "RUN_ALL|file=$name|status=$status|seconds=$((end - start))|json=0"
  [ "$status" = PASS ] || fail=$((fail + 1))
  total=$((total + 1))
  if cmp -s "$log" "$receipt"; then
    echo "RUN_ALL|receipt=$receipt|byte_identical=YES|json=0"
  else
    echo "RUN_ALL|receipt=$receipt|byte_identical=NO|json=0"
    fail=$((fail + 1))
  fi
done <<'REPLAYS'
YM4-VOL14-GAUSSIAN-BLOCKING-20261124|tests/ym4_su2_vol14_gaussian_blocking.py
YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124|tests/ym4_su2_vol14c_symmetric_path_blocking.py
YM4-VOL14D1-TREE-GAUGE-20261124|tests/ym4_vol14d1_tree_gauge.py
YM4-VOL14D2-WEIGHTED-LOCALITY-20261125|tests/ym4_vol14d2_weighted_locality.py
YM4-VOL14D3A-COVARIANT-FACE-20261126|tests/ym4_vol14d3a_covariant_face.py
YM4-VOL14D3B-SIGNED-CURVATURE-20261126|tests/ym4_vol14d3b_signed_curvature.py
YM4-VOL14D3C-FACE-CANCELLATION-20261126|tests/ym4_vol14d3c_face_cancellation.py
YM4-VOL14D3D-EXACT-FACE-CHART-20261126|tests/ym4_vol14d3d_exact_face_chart.py
YM4-VOL14D3E-FROZEN-DAG-20261126|tests/ym4_vol14d3e_frozen_dag.py
YM4-VOL14D3F-RATIONAL-SHADOW-GLUING-20261126|tests/ym4_vol14d3f_rational_fixture.py,tests/ym4_vol14d3f_signed_gluing.py
YM4-VOL14D3G-KEYED-NEUTRAL-20261127|tests/ym4_vol14d3ga_neutral_curl.py,tests/ym4_vol14d3gc_sector_keys.py
YM4-VOL14D3G-FULL-SECTOR-KEYS-20261127|tests/ym4_vol14d3gc_full_sector_keys.py
YM4-VOL14D3L-COVARIANT-LOCALITY-20261129|tests/ym4_vol14d3l_covariant_locality.py
YM4-VOL14D3M-FACE-FACTOR-20261129|tests/ym4_vol14d3m_face_factor.py
YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203|tests/ym4_vol14d3n_relative_floor_transfer.py
YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203|tests/ym4_vol14d2s_signed_square_floor.py docs/certificate-atlas/DATA-YM4-VOL14D2S-FLAT-FLOOR-20261203.txt.gz docs/certificate-atlas/DATA-YM4-VOL14D2S-TORUS-T11-10-20261203.txt.gz
REPLAYS

echo "RUN_ALL_VERDICT|part=$part|parts=$parts_total|suite=$((index + 1))|runs=$total|failures=$fail|json=0"
[ "$fail" -eq 0 ]
