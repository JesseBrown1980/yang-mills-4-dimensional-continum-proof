# The augmented form at fine angles up to 1/36, with floor 1/10 (Review 134, 30 December 2026)

**Status.** Written proof with an integer certificate. It is the proof of [Review 131](NOTE-YM4-ANGLE-ONE-FORTIETH-R131-20261228.md) at a larger angle, with the same floor, another return constant and a new table.
Written by an AI. The estimates were read by a separate AI agent at angle 1/40 ([report](../../reviews/131-SECOND-READING-OF-PR-350-20261229.md)). The extension to 1/36 was read by another AI agent ([report](../../reviews/134-SECOND-READING-20261230.md)): verdict *correct after listed repairs*, all carried out here (section 8). **No human review and no external review.**
`YM4-27S` asks for the angle 1/30 and stays **OPEN**.

## 1. Statement

Conventions and hypotheses are those of Review 131.

**Theorem U36.** On the block-local Coulomb slice, at every constrained stationary background with fine plaquette angles at most `1/36`,

    H_aug ⪰ (1/10) H_ref.

| Review | Fine angles up to | Floor |
|---|---|---|
| 129 | 1/100 | 2/5 |
| 130 | 1/90 | 2/5 |
| 131 | 1/40 | 1/10 |
| **134** | **1/36** | **1/10** |
| 133 | 1/34 | 1/100 |

Theorem U36 contains Theorem U40 of Review 131, and Review 130 contains the line of Review 129. No other line contains another.

## 2. What changes against Review 131

Sections 2 to 5 of Review 131 are used word for word with `δ = 1/36`, `Δ = (101/100)δ`, `r = 1/8` and the target `ρ = 1/10`. Three numbers change.

| Quantity | Review 131 | Here |
|---|---|---|
| return constant `κ` | 89/100 | 113/100, valid through 1/30 (section 3) |
| return charge `m = ρr/(r − ρ)·24δ²κ²` | 0.01307 | 12769/1080000 < 0.01183 |
| charge of a square across two faces, `δ + 2δ²` | 21/800 | 19/648 |

The return charge is smaller than before although the angle is larger, because the reference share `r` is 1/8 in place of 11/100.

## 3. The return constant

`‖w‖ ≤ κ‖b‖` with `κ = 113/100` is proved through 1/30 in the [reading of 28 December](../../reviews/131-READING-OF-THE-FRAME-NOTE-20261228.md), sections 1 and 2. The sufficient condition there is, with `u = δ²`, Young parameter `p`, `R = 1/(2κ)` and `a = (1/p − 1)(3.06)²`,

    L(u) = 1 − p − 0.0849 + (a − 16)u > 0,   C(u) = 0.0849 − au − pR² > 0,   L(u)C(u) > 16R²u,   R > 3.06δ.

The test checks it in exact integers for `p = 23/100` and every `0 ≤ u ≤ 1/1296`: `L` and `C` are linear in `u`, and `LC − 16R²u` is concave, since the coefficient of `u²` is `−a(a − 16) < 0`. So the two ends are enough. The second reader derived the inputs `3.06` and `0.0849` again.
The value 97/100 would also do at 1/36, with a very small margin. The table does not need it.

## 4. Why every other estimate still holds at 1/36

| Estimate | Holds for | Source |
|---|---|---|
| window frame: `\|h_ℓ\| ≤ d_ℓΔ`, means of length at least 124/125 | δ ≤ 1/30 | reading of 28 December, section 5 |
| `E_ℓ` | δ ≤ 1/30 | the same |
| block means of length at least 249/250, existence and uniqueness of the change of slice | δ ≤ 1/30 | the same, sections 1 and 2 |
| `\|μ_f\| ≤ (54δ + 72δ²)/(1 − 7225δ²/72)` | δ ≤ 1/30 | Review 129, section 3, and the D3M face estimate |
| one square across two faces: `−(δ + 2δ²)` | every δ | Theorem W⁺ of Review 130 |
| curl, pair term, corners, mean condition, words of the path mean | every δ; each remainder is a Taylor remainder with the angle inside | Review 131, section 4 |
| rotation between the frames: `ρ ≤ 1/2`, and `1 − Re S_v ≤ (13/25)σ_v²` | tested by the program for `ρ`; the second holds for `σ_v ≤ 0.38`, and `σ_v ≤ 0.075` already at 1/34 | Review 131, section 4 |

The integer program computes every allowance again from the lattice at `δ = 1/36`. None is copied from Review 131.

## 5. Certificate

For the [table](../../tests/review134/table134.txt) the [program](../../tests/review134/window134.py) verifies in integers `S^p ± iA^p ⪰ 0` for the 15 classes of squares, `S^M ± iμ̄M ⪰ 0`, both spin blocks for each `T^p`, and

    G ⪰ 1/400.

The [second program](../../tests/review134/recon134.py), which shares no code with the first, verifies the same. Then (1) of Review 131 holds with `r = 1/8`, and Theorem U36 follows as there. ∎

Nothing depends on how the table was found, which was a floating-point search outside the repository.

Both programs take the second-order allowances from the text of Review 131. A false allowance would be in both, as it was once before (Review 131, section 9). The allowances rest on the proofs there and on the reading at 1/40.

## 6. The angle 1/36 in the earlier notes

The angle 1/30 comes from [VOL14-C](NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md), which calls it a sufficient condition, not an optimal domain. [VOL14-D3D](NOTE-YM4-VOL14D3D-EXACT-FACE-CHART-20261126.md) names 1/36 as the tighter fallback, with tolerance `ε = 1/700`, that is, plaquette defect threshold `ε/4 = 1/2800`, at the same coupling `β = 9⁷`.
On 30 December 2026 the owner took 1/36 with floor 1/10 as the working milestone of the single step ([ledger](../PROOF_OBLIGATIONS.md)). The target of `YM4-27S` stays 1/30.

## 7. Replay

    python3 -I -B tests/test_ym4_review134.py

It checks the digests, the charge across two faces and the return constant, runs both programs and rejects thirteen damaged programs and four damaged tables.

## 8. What the second reader changed

Before the freeze a separate AI agent, the same kind of model as the author, read this note and the programs with its own derivations and its own code. Found and repaired:

* one damage test could not fail as intended (`κ = 3/2` still passes; now `9/4`);
* the second program tested the reference share against 1/100 in place of 1/10. The table was not affected. Two damaged tables with share 95/1000 are now rejected, one by each program;
* `κ = 97/100` was replaced by `113/100`, which has much more room;
* two sentences of this note, in sections 1 and 6.

It rebuilt the window matrix from the notes with its own code: the entries agree to `3·10⁻⁹`. It compared every allowance with exact fields; none is exceeded. It did not check VOL14-C and the D3M note as a whole, and it computed no constrained stationary background.

## Remark of 31 December 2026: a missing test in the second program

`recon134.py` does not test that the free parameters `mean amplitude`, `curls` and `reference` of the table are positive, as `2|x||y| ≤ t|x|² + |y|²/t` needs. A forged table with negative values can pass it. The first program tests this and refuses such tables, and the stored table has positive values only, so **the result stands**. "Two programs" was a weaker safeguard here than stated.
Found by a second AI agent; shown, tested and repaired in [Review 139](NOTE-YM4-LARGER-RADIUS-R139-20261231.md), section 5. The frozen program is not changed.
