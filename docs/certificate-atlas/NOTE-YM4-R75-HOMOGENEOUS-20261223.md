# YM4-CURVATURE-R75 and YM4-FRAME-L2-R75: two results for the homogeneous Wilson action

Date: 2026-12-23. Status: **DRAFT_CHECKED**. Class: **HOMOGENEOUS WILSON ACTION**. Source: the outside AI's [YM4-ternary75.pdf](YM4-TERNARY75-20261222.pdf), pages 2 and 8–11. The special periodic model of the same source is in a [separate note](NOTE-YM4-PERIODIC-R75-20261223.md); nothing here depends on it.

**The volume-uniform record stays at β ≤ 17/50 (YM4-STRONG-R72).**

## YM4-CURVATURE-R75: everywhere-positive curvature fails for β > 1/8

- Take the field U_μ(x) = (−1)^{x₀+…+x_{μ−1}}·I on an even torus. Every plaquette equals −I.
- Along a transverse direction a_μ(x) = (−1)^{Σx}c_μ with Σc_μ = 0, the plaquette curls satisfy Σ(da)² = 16Σa² (COMPUTED on tori of side 2, 4, 6 and 8; rechecked here in a second representation for four directions).
- With the round metric on SU(2) (Ricci 2), the Bakry–Émery quotient along this direction is exactly **2 − 16β**. It is 0 at β = 1/8, −3.44 at 17/50 and −38 at 5/2.
- So no argument that needs positive curvature at every configuration can go past β = 1/8. Arguments that weight configurations by probability are not excluded, and this says nothing against the mass gap.

## YM4-FRAME-L2-R75: a sharper window on the spatial 2³ torus

It refines YM4-FRAME-L2, on the same torus (24 links, 24 plaquettes, Gauss projection), by separating the 12 winding loops from all higher modes.

| β | λ₁/λ₀ above | λ₁/λ₀ below |
|---|---|---|
| 1/10 | 0.000611 | 0.001148 |
| 1/5 | 0.002276 | 0.006212 |
| 13/40 | 0.005049 | 0.031110 |
| 1/3 | 0.005228 | 0.034485 |
| **17/50** | **0.005369** | **0.037444** |
| 2/5 | 0.006469 | 0.078619 |
| 1/2 | 0.007108 | 0.277711 |
| 11/20 | 0.006527 | 0.532230 |
| 3/5 | 0.005267 | no information |

Lower edges are rounded down and upper edges up.

- **Ingredients (WRITTEN PROOF, AI-audited).**
  - A Hölder bound over 48 images of a 14-plaquette independent family.
  - A Jensen floor cosh(√6 β) for the vacuum.
  - Parity sectors of the three winding directions.
  - Beckner's L² → L⁴ inequality for the Poisson semigroup on S³, for modes of degree at least four.
- **Scope.** One spatial volume. It does not test the volume-uniform statement of YM4-STRONG-R72, whose sides are divisible by 8.

## Diagnostic: two cubes sharing a wall at β = 5/2

In an isolated two-cube geometry, the covariance of the normalized traces of two 3×3 loops lies in [2.626218513, 2.626218514]·10⁻⁹. Replacing the panels by independent ones would lose this term. It is not an upper bound for a full four-dimensional environment, and it has no atlas node.

## Evidence

- Programs `tests/review75/transfer75.py` and `join75.py`, byte-identical to metatagging `32a3e61` (PR #27). Expected outputs were frozen first ([targets](TARGETS-YM4-R75-20261223.md)). Post-exploration replication.
- `tests/test_ym4_review75.py`, in CI (`ym4-review75.yml`). It also checks that the new window at β = 1/10 lies inside the YM4-FRAME-L2 window.
- Review: AI-audited (project reviews 75 and 76). No owner read recorded. No external review. The step most in need of a human reader is the use of Beckner's theorem.

**The continuum mass gap (YM4-Q10) is OPEN.**
