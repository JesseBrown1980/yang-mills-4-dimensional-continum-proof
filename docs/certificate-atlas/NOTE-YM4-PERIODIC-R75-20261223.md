# YM4-PERIODIC-R75: a special periodic model, not homogeneous Yang–Mills

Date: 2026-12-23. Status: **DRAFT_CHECKED**. Class: **SPECIAL PERIODIC MODEL**.

**This model is not the Wilson action at any single β. It does not move the homogeneous record, which stays at β ≤ 17/50 (YM4-STRONG-R72).** The homogeneous results of the same source are in a [separate note](NOTE-YM4-R75-HOMOGENEOUS-20261223.md).

## The model

In each 3⁴ cell, 246 of the 486 plaquettes carry β = 5/2 and the other 240 carry γ = 1/5000. The rule (page 3 of the [source](YM4-TERNARY75-20261222.pdf)) uses only the coordinates mod 3 and is invariant under reflecting any axis.

| Plane | 01 | 02 | 03 | 12 | 13 | 23 | Total |
|---|---|---|---|---|---|---|---|
| β = 5/2 | 73 | 61 | 57 | 25 | 21 | 9 | 246 |
| γ = 1/5000 | 8 | 20 | 24 | 56 | 60 | 72 | 240 |

## Statements

1. **Exact change of variables (WRITTEN PROOF).** Tree gauge fixing (80 links per cell), six 3×3 panels, and 192 triangular face variables leave 202 reference variables per cell. The panel density differs from 1 by less than 9/1000.
2. **Row certificates (COMPUTED).** With prices 9/1000 per panel and γ per small plaquette, nine positive integer vectors give row maxima 0.964415 untilted and at most 0.984101 with time weight 3/2, on every axis and in both directions. `physical75.py` rebuilds 147,258 rows on the actual 9⁴ torus with 0 mismatches.
3. **Transfer bound (WRITTEN PROOF on top of 2).** The operator over one period of three layers is positive: it factors as A₀A₁A₀* with A₁ ≥ 0. Off the vacuum its norm is at most 2/3, so m ≥ log(3/2)/3 > 2/15 per fine step, uniformly in spatial volume (sides multiples of three, at least nine), at fixed spacing.
4. **Where it stops (COMPUTED).** At γ = 1/4000, or with time weight 2, this comparison fails: the row minima are 1.169918 and 1.023182. That is a limit of the method, not evidence of a phase transition.

## What the strong plaquettes close

This count is independent of the imported programs.

| Cubes on 9⁴ | All faces at 5/2 |
|---|---|
| Unit cubes (6 faces) | 0 of 26,244 |
| Aligned side-3 cubes (54 faces) | 324 of 324 |

So with γ switched off, the model is an interacting four-dimensional gauge theory on the coarse lattice, with plaquette weight equal to the ninth convolution power of the β = 5/2 weight. Its first character coefficient is below 23/10000, less than the Wilson action has at β = 1/100. That coarse theory is deep in strong coupling, and the bound covers a small perturbation of it.

## Distance to the homogeneous theory

Raising the 240 small couplings from 1/5000 to 5/2, a factor of 12,500, would give homogeneous Yang–Mills at β = 5/2. Nothing here justifies that step.

## Evidence

- Programs `tests/review75/periodic75.py` and `physical75.py`, byte-identical to metatagging `32a3e61` (PR #27). Expected outputs were frozen first ([targets](TARGETS-YM4-R75-20261223.md)). Post-exploration replication.
- `tests/test_ym4_review75.py`, in CI (`ym4-review75.yml`): replay normal and `-O`, the cube count, 6 tamper controls.
- Review: AI-audited (project reviews 75 and 76). No owner read recorded. No external review.

**The homogeneous theory at β = 5/2 and the continuum mass gap (YM4-Q10) are OPEN.**
