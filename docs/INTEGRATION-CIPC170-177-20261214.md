# Integrated CIPC170–177 scope — December 14, 2026

This integration combines the original source histories from PRs #206, #207, #210, #211 and the CIPC176/177 research branch with main after PR #212. The only differing path between the independent change sets was README.md; all other changes are selected by exact blob identity with unchanged modes. Original evidence ZIPs remain on the evidence branch and are not in the tracked integration tree.

## Pinned heads

- Previous main: 9724a9e037a22878ea21b703da654b90438fcb8f
- CIPC172, PR #210: 6b0fcf4cb262ab00478c7d4b0124ad1e3a88f094 (includes #206 and #207 ancestry)
- CIPC173, PR #211: 7006c415d4973f2824fd4f47e8604a77d8d6d35d
- CIPC177: 6b84b9d97f51013e7ba56a37ab3ca56185d6b645 (includes CIPC176 and archive source history)

## Acceptance at source heads

PR #206 39/39, #207 9/9, #210 8/8, #211 8/8 hosted checks passed. CIPC172 run 49338949560, 17/17 jobs including fan-in; weighted proxy floor 1/300, conditional chart floor >1/301, full stationarity OPEN. CIPC173 run 49376891596 passed strict native checks. PR #212 19/19 and merged. CIPC176 16/16 and CIPC177 14/14 existing hosted regression runs passed, not dedicated hosted replay. See the [checkpoint documentation](certificate-atlas/checkpoints/2026-12-14/README.md) and the [coupled atlas](certificate-atlas/checkpoints/2026-12-14/CIPC177-COUPLED-ATLAS.md).

Integration acceptance remains required for this new combined tree. The prior pass receipts are tied to their original source commits, not automatically transferred to the combined tree. No gates weakened, no proof status promoted. Full-field uniform neighborhood bounds, stationarity, volume-uniform bounds, continuum construction and mass gap remain OPEN.
