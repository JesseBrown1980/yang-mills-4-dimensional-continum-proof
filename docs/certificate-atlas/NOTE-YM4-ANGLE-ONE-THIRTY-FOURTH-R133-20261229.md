# The augmented form at fine angles up to 1/34, with floor 1/100 (Review 133, 29 December 2026)

**Status.** Written proof with an integer certificate. It is the proof of [Review 131](NOTE-YM4-ANGLE-ONE-FORTIETH-R131-20261228.md) at a larger angle, with a lower floor and a new table. **No new estimate is used.**
Written by an AI. The estimates were read by a separate AI agent at angle 1/40 ([report](../../reviews/131-SECOND-READING-OF-PR-350-20261229.md)). The extension to 1/34 was read by another AI agent ([report](../../reviews/134-SECOND-READING-20261230.md), item B): verdict *correct after listed repairs*, text only, carried out here. **No human review and no external review.**
`YM4-27S` asks for the angle 1/30 and stays **OPEN**.

## 1. Statement

Conventions and hypotheses are those of Review 131.

**Theorem U34.** On the block-local Coulomb slice, at every constrained stationary background with fine plaquette angles at most `1/34`,

    H_aug ⪰ (1/100) H_ref.

| Review | Fine angles up to | Floor |
|---|---|---|
| 129 | 1/100 | 2/5 |
| 130 | 1/90 | 2/5 |
| 131 | 1/40 | 1/10 |
| **133** | **1/34** | **1/100** |

Review 130 contains the line of Review 129. No other line contains another. A lower floor is a weaker statement about the form, a larger angle a stronger one about the field.

**Consequence.** Result B of [Review 128](NOTE-YM4-COULOMB-LOCALITY-20261227.md) needs any uniform `ρ > 0`. With `ρ = 1/100` and `N = 4000` the inverse of `H_aug` between two blocks is at most `40000 t^(−dist)`,
`t = 4001/4000`, at angles up to `1/34`. The bound falls by a factor `e` in 4000 blocks and gets below 1 only after about 42 400; what matters is that it is uniform.

## 2. What changes against Review 131

Sections 2 to 5 of Review 131 are used word for word with `δ = 1/34`, `Δ = (101/100)δ`, `r = 13/1000` and the target `ρ = 1/100`. Three numbers change.

| Quantity | Review 131 | Here |
|---|---|---|
| return constant `κ` | 89/100 | 113/100, valid through 1/30 ([reading of 28 December](../../reviews/131-READING-OF-THE-FRAME-NOTE-20261228.md), sections 1 and 2) |
| return charge `m = ρr/(r − ρ)·24δ²κ²` | 0.01307 | 165997/144500000 < 0.00115 |
| charge of a square across two faces, `δ + 2δ²` | 21/800 | 9/289 |

## 3. Why every estimate still holds at 1/34

| Estimate | Holds for | Source |
|---|---|---|
| window frame: `\|h_ℓ\| ≤ d_ℓΔ`, means of length at least 124/125 | δ ≤ 1/30 | reading of 28 December, section 5 |
| `E_ℓ` | δ ≤ 1/30 | the same |
| block means of length at least 249/250, existence and uniqueness of the change of slice, `κ` | δ ≤ 1/30 | the same, sections 1 and 2 |
| `\|μ_f\| ≤ (54δ + 72δ²)/(1 − 7225δ²/72)` | δ ≤ 1/30 | Review 129, section 3, and the D3M face estimate |
| one square across two faces: `−(δ + 2δ²)` | every δ | Theorem W⁺ of Review 130 |
| curl, pair term, corners, mean condition, words of the path mean | every δ; each remainder is a Taylor remainder with the angle inside | Review 131, section 4 |
| rotation between the frames: `ρ ≤ 1/2`, and `1 − Re S_v ≤ (13/25)σ_v²` | tested by the program for `ρ`; `σ_v ≤ 0.075` here, and the inequality holds for `σ_v ≤ 0.38` | Review 131, section 4 |

The integer program computes every allowance again from the lattice at `δ = 1/34`. None is copied from Review 131.

## 4. Certificate

For the [table](../../tests/review133/table133.txt) the [program](../../tests/review133/window133.py) verifies in integers `S^p ± iA^p ⪰ 0` for the 15 classes of squares, `S^M ± iμ̄M ⪰ 0`, both spin blocks for each `T^p`, and

    G ⪰ 1/400.

The [second program](../../tests/review133/recon133.py), which shares no code with the first, verifies the same. Then (1) of Review 131 holds with `r = 13/1000`, and Theorem U34 follows as there. ∎

Nothing depends on how the table was found, which was a floating-point search outside the repository.

## 5. What agreement of the two programs does not show

Both programs take the second-order allowances from the text of Review 131. A false allowance would be in both, as it was once before (Review 131, section 9). The allowances rest on the proofs there and on the reading at 1/40.

## 6. What stops it short of 1/30

The same search, in floating point and not as evidence, leaves these margins with every charge included:

| Angle | Floor | Margin |
|---|---|---|
| 1/36 | 1/20 | 0.0162 |
| 1/35 | 1/100 | 0.0168 |
| 1/35 | 1/30 | 0.0133 |
| 1/34 | 1/100 | 0.0099 |
| 1/33 | 1/100 | 0.0021 |
| 1/32 | 1/100 | below zero |

A finished table needs about 0.003 of the margin, because the splittings of the pair term have to be of a form that integers can test. So this window ends near `1/34`. At `1/30` about 0.02 is missing. Possible savings, estimated in floating point:

* squares across two faces together with the multiplier, in windows of four blocks: about 0.02 at leading order, less after the rotations between the frames are paid;
* the fact that the field closes around every cube (the sum over its six faces is of second order): about 0.003;
* sharper second-order allowances, which are now 0.06 in total;
* a sharper bound of the multiplier, 0.96 of the present one at `1/34` and 0.95 at `1/30`. It is **not** used here. With it the angle 1/33 passes ([Review 135](NOTE-YM4-ANGLE-ONE-THIRTY-THIRD-R135-20261230.md)); the search stays below zero at `1/32`.

## 7. Replay

    python3 -I -B tests/test_ym4_review133.py

It checks the digests, the charge across two faces and the return constant, runs both programs and rejects thirteen damaged programs and two damaged tables.

Outside the repository, in floating point and not as evidence: the separate code of the reader of 29 December compared every allowance with exact fields again, now at largest angle `1/34` (random, constant, sign-changing and mixed fields). None is exceeded. The closest are 1.000 (opposite links),
0.970 (rotation between the frames), 0.957 (`|Z₀|`) and 0.952 (`d_ℓΔ`). The author ran it, so this is not a second reading.

## Remark of 31 December 2026: a missing test in the second program

`recon133.py` does not test that the free parameters `mean amplitude`, `curls` and `reference` of the table are positive, as `2|x||y| ≤ t|x|² + |y|²/t` needs. A forged table with negative values can pass it. The first program tests this and refuses such tables, and the stored table has positive values only, so **the result stands**. "Two programs" was a weaker safeguard here than stated.
Found by a second AI agent; shown, tested and repaired in [Review 139](NOTE-YM4-LARGER-RADIUS-R139-20261231.md), section 5. The frozen program is not changed.
