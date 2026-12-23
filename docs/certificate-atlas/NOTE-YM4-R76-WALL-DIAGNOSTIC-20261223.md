# Review 76, local diagnostic: one wall between two 3×3 panels at β = 5/2

Date: 2026-12-23. Class: **LOCAL DIAGNOSTIC**. It has no atlas node and nothing depends on it. The periodic models of the same source are in a [separate note](NOTE-YM4-PERIODIC-R76-20261223.md).

**The homogeneous volume-uniform record stays at β ≤ 17/50 (YM4-STRONG-R72).**

## What is computed

Two 3×3 panels share a wall. All 27 interior links are integrated exactly by characters, for a prescribed exterior in which every coupling is 5/2. One boundary link on each side of the wall is then changed to its antipode. The contrast is |tanh(D/4)|, where D is the mixed difference of the log density.

| Exterior | Middle links | Junction links |
|---|---|---|
| Cancelling | 0.0000197 | 0.0000197 |
| Aligned path | 0.102737 | 0.518768 |
| Aligned path, change in the probability of a sign event | 0.043642 | 0.232313 |

Values are rounded down (COMPUTED, `wall76.py`; derivation WRITTEN PROOF, AI-audited).

## What it says, and what it does not

- A bound that must hold for every exterior has to pay at least the aligned values.
- The table does not bound the contrast over all exteriors.
- It says nothing about how likely the aligned exterior is in the homogeneous theory.

## Evidence

- `tests/review76/wall76.py`, byte-identical to metatagging `9c661ac` (PR #28), frozen first ([targets](TARGETS-YM4-R76-20261223.md)). Source: [YM4-walls76.pdf](YM4-WALLS76-20261223.pdf). Post-exploration replication.
- `tests/test_ym4_review76.py`, in CI (`ym4-review76.yml`): replay normal and `-O`, monotonicity in the coupling, agreement of the fully coupled path with uniform β = 5/2, tamper controls.
- Review: AI-audited (project review 76). No owner read recorded. No external review.

**The homogeneous theory at β = 5/2 and the continuum mass gap (YM4-Q10) are OPEN.**
