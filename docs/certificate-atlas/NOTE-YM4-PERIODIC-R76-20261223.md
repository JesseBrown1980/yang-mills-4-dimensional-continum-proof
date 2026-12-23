# YM4-PERIODIC-R76: two special periodic models, not homogeneous Yang–Mills

Date: 2026-12-23. Status: **DRAFT_CHECKED**. Class: **SPECIAL PERIODIC MODEL**.

**Models A and B are not the Wilson action at any single β. They do not move the homogeneous record, which stays at β ≤ 17/50 (YM4-STRONG-R72).** The shared-wall diagnostic of the same source is in a [separate note](NOTE-YM4-R76-WALL-DIAGNOSTIC-20261223.md).

## The models

Both have period 6. They keep every strong plaquette of [YM4-PERIODIC-R75](NOTE-YM4-PERIODIC-R75-20261223.md) and make some 3⁴ blocks completely strong: 2 of the 16 blocks per period in A, 4 in B.

| Per 6⁴ period (7,776 plaquettes) | R75 | Model A | Model B |
|---|---|---|---|
| Plaquettes at β = 5/2 | 3,936 | 4,096 | 4,256 |
| Coupling on the rest | 1/5000 | 1/1600 | 1/3500 |
| Closed unit cubes, of 5,184 | 0 | 192 | 384 |
| Closed unit 4-cubes, of 1,296 | 0 | 32 | 64 |
| Aligned side-3 cubes closed, of 64 | 64 | 64 | 64 |

The counts are recomputed here from the coordinate rules, without the imported programs. The same check confirms that both patterns are invariant under reflecting any axis, which the transfer argument needs.

## Statements

1. **Averaging rule (WRITTEN PROOF, pages 7–8 of the [source](YM4-WALLS76-20261223.pdf)).** A hidden variable that occurs exactly once in a weak plaquette word contributes a factor κ₁ < 317/625. With s such variables, the direct cost of that plaquette drops from γ to γ·min(1, (317/625)^s + γN).
2. **Row certificates (COMPUTED).** Nine positive integer vectors per model bound every row, with time weight 3/2 on any axis and in both directions. The largest row is below 0.955523 in A and below 0.970505 in B. `physical76.py` rebuilds 433,440 and 401,472 rows on the lattice with 0 mismatches.
3. **Transfer bound (WRITTEN PROOF on top of 2).** m ≥ log(3/2)/3 > 2/15 per fine step, uniformly in spatial volume (sides multiples of six, at least twelve), at fixed spacing.
4. **The averaging rule is needed (COMPUTED).** Without it both comparisons fail (negative control). Closing more cells is therefore not what raises the small coupling: B closes twice as many cells as A and allows a smaller one.

## Distance to the homogeneous theory

The homogeneous theory at β = 5/2 would need the small couplings raised by a factor of 4,000 in A and 8,750 in B. Nothing here justifies that step.

## Evidence

- Programs `tests/review76/cells76.py` and `physical76.py`, byte-identical to metatagging `9c661ac` (PR #28). Expected outputs were frozen first ([targets](TARGETS-YM4-R76-20261223.md)). Post-exploration replication.
- `tests/test_ym4_review76.py`, in CI (`ym4-review76.yml`): replay normal and `-O`, the cell count, the reflection check, 6 tamper controls. The 2.1 MB weight table is regenerated and compared by hash.
- Review: AI-audited (project review 76). No owner read recorded. No external review.

**The homogeneous theory at β = 5/2 and the continuum mass gap (YM4-Q10) are OPEN.**
