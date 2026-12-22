# Review 72 corrected edition in the strong-end chain: expected outputs (frozen before import)

Date: 2026-12-22.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the two receipts beside it are committed before the two checkers, the corrected PDF and the test changes. CI checks that order.

The values were frozen in the metatagging repository first, in PR #24 (targets at `92d5eaf`, merged at `aac1b10`), and replayed locally once more here (project review 73).

## What will be imported, byte for byte, from metatagging `aac1b108287cf576aaf63f667dbcbccda35df2d1`

| File here | Source | SHA-256 |
|---|---|---|
| `tests/strong_end_chain/verify_page6.py` | `verify_page6.py`, as received from the outside AI | `00b22d3befb466580cb6874f4ab21e1237ddc6e4e7b9eff4d29a4346abde53a8` |
| `tests/strong_end_chain/ym4_range72_corrected.py` | `ym4_range72_corrected.py`, which is `ym4_range71.py` with `125*sq(t)*R(1,384)` → `150*sq(t)*R(1,384)` | `404a627af1a88c32195ba8eb2225ec75898d189459b7ef88b5178194d9fb5f1a` |
| `docs/certificate-atlas/YM4-COMPARISON72-CORRECTED-20261222.pdf` | `docs/YM4-comparison72-corrected.pdf` (14 pages) | `2c612e9437609387735e0f0bb6d36121bb5e9e01541e0052880d574f9dd17b54` |

## Frozen expected outputs

| Receipt (committed with this file) | SHA-256 |
|---|---|
| `EXPECTED-YM4-STRONG-R72-PAGE6-20261222.hbp` (output of `verify_page6.py`) | `9867939727b3827020c291410c8ce34daab0c1ee6ca503563922b070ee71682d` |
| `EXPECTED-YM4-STRONG-R72-CORRECTED-RANGE-20261222.hbp` (output of `ym4_range72_corrected.py`) | `24bdfc8f86a7d4d40d5c4143c101ec8854a72df0e44a620108d2ca9df4e92f8c` |
| New `EXPECTED-YM4-STRONG-END-CHAIN-20261222.hbp` (output of the extended `tests/test_ym4_strong_end_chain.py`) | `9aa437865da206836a2b9981a6bf5016dd4eec8ded560e824de9b5bb19e08eac` |

The extended chain test must print these lines in place of the current ones:

```
STRONG_CHAIN_PINS|source=Metatagging-data-for-a-Quantum-universe@aac1b108287c|checkers=11|receipts=10|byte_identical_to_source=YES|ported=NONE|json=0
STRONG_CHAIN_REPLAY|checkers=8|modes=normal,optimized|base_modes=2|receipts_byte_identical=YES|json=0
STRONG_CHAIN_PAGE6|corrected_edition=YES|budget_three_ways=EQUAL|delta_var_ceil_1e6=4672,4918,5062,5124|was=4524,4754,4888,4947|checker_diff=one_coefficient|receipt_diff=4_lines|matrices_unchanged=YES|json=0
STRONG_CHAIN_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|budget_300=REJECTED|endpoint_998=REJECTED|page6_coefficient_B4=REJECTED|corrected_cap_51=REJECTED|uncorrected_cap_51=PASSES|rejected=6/6|json=0
```

Every other line is unchanged, including `STRONG_CHAIN_CORRECTION|...|budget_ceil_1e7=46712,49174,50611,51240|...`.

## Scope

- These checks cover one constant of a written argument.
- The matrices, weights, heat-bath gaps and transfer floors are unchanged.
- Everything holds at fixed lattice spacing. The continuum mass gap is OPEN.
