# Strong end, ranks 0 and 1: Wilson mixing for β < 1/9 and for β ≤ 23/125

Date: 21 December 2026. AI-authored (Claude); AI verification only, no external human review.

Labels:
- **COMPUTED:** exact integer checker with a frozen receipt, replayed in this repository's CI;
- **NAMED:** a classical theorem, cited and not re-proved here;
- **OPEN.**

## Statement

For the SU(2) Wilson action S = β Σ_P (1 − ½ tr U_P) on ℤ⁴ (the normalization of [PROBLEM.md](../../PROBLEM.md)):

| Rank | What is done first | Dobrushin coefficient | Mixing region | Fundamental activity u = I₂/I₁ at the edge |
|---|---|---|---|---|
| classical (VOL06, YM4-04B) | nothing | α ≤ 18β | β < 1/18 | 0.013888 |
| **0** | nothing; sharper single-link variance | **α ≤ 9β** | **β < 1/9** | 0.027764 |
| **1** | exact integration of a quarter of the links | **α_R ≤ ((75/4)β² + (693/8)β⁴)·e^{9β²}** | **β ≤ 23/125 = 0.184** | 0.045936 |

At β = 37/200 the rank-1 bound exceeds 1 (≥ 1.0112), so the certificate stops there; nothing is claimed beyond it.

**Consequences (NAMED).** Dobrushin's uniqueness theorem and the Föllmer covariance estimate give exponential decay of covariances uniformly in volume. At rank 1 the decimated links are conditionally independent given the rest, so the decay carries over to the full Wilson measure. With reflection positivity (YM4-02c) this gives a transfer gap of at least −log(9β) per lattice unit at rank 0 and −log(α_R)/2 at rank 1.

## Why each step holds (COMPUTED unless marked)

**Rank 0** (`strong_end_dobrushin_exact.py`):
1. Exhaustive geometry: each link lies in 6 plaquettes and has 18 plaquette neighbours.
2. The single-link conditional law is exp(β⟨u, y⟩) on S³, with y the staple sum. Changing one neighbour moves one staple by |d| ≤ 2.
3. TV ≤ (β/2)|d|·sup √λ_max(Cov), where the tilted covariance has one parallel and three transverse variances.
4. Lemma A: E[t²] ≥ 1/4 for every tilt (series coefficients 3k/(4k!(k+2)!) ≥ 0). Lemma B: Var(t) ≤ 1/4 for tilts up to 2 (exact coefficients to order 122 plus a tail bound 6B(60) < 1/8). So λ_max ≤ 1/4 for β ≤ 1/3.
5. TV ≤ β/2 per neighbour, and α ≤ 18·β/2 = 9β.

**Rank 1** (`strong_end_decimation_exact.py`):
1. A 2-periodic set S of links, one leaving every site (density 1/4), meets every plaquette exactly once. This is checked on the 2⁴ cell (96/96 plaquettes), the 4⁴ torus (1536/1536) and a ℤ⁴ window.
2. Integrating S out is exact: ∫ e^{β⟨u,x⟩} du = 2I₁(β|x|)/(β|x|). Every plaquette is absorbed, and the law of the remaining links R is Π_s G(|x_s|).
3. Lemmas H1 (zI₁ − 4I₂ has coefficients 2k/(k!(k+2)!)) and H2 (96I₂ − (24 − z²)zI₁ has coefficients 8k(k+4)(k−1)/(k!(k+2)!)) bound h = g′/r and its oscillation.
4. Influence per neighbour by interpolation, the Holley–Stroock comparison (NAMED) and E⟨w,u⟩² = |w|²/4 on S³; summing over the neighbourhood gives the bound above.

## What this repository checks (`tests/test_ym4_strong_end_import.py`, receipt `EXPECTED-YM4-STRONG-END-IMPORT-20261221.hbp`)

- **Provenance:** eight files and receipts pinned by SHA-256. The unit tests and predictions are byte-identical copies from the source commit `ff2fa5e`.
  - The two certificate modules are integer-only ports: six integer powers `base ** exp` are rewritten as `int_power(base, exp)` (repeated multiplication, refusing negative exponents), and `need()` is defined locally instead of being imported from `frame_matrix_exact`.
  - The test undoes exactly these seven edits and checks the SHA-256 of the source files at `ff2fa5e`. So each port is provably the source plus the listed edits.
  - Each checker is run twice and compared byte for byte with its receipt, which is byte-identical to the source receipt. The source repository's 22 unit tests are also run.
- **Independent rederivations** (no imported code):
  - link geometry on the 4⁴ torus (1024 links, each with 6 plaquettes and 18 neighbours);
  - the perfect cover from a literal copy of the table, and equality with the imported table;
  - the closed forms of Lemmas A, H1 and H2 from the Bessel series, to order 80;
  - the rank-1 bound below 1 at 23/125 (≤ 0.9955), using a separately written exponential upper bound;
  - the rank-1 bound above 1 at 37/200 (≥ 1.0112), using an exponential lower bound;
  - the rank-1 bound below 9β at 111 points of (0, 1/9].
- **Tamper controls:** a changed cover entry, a changed receipt and a changed pin are each rejected.
- **No-float gate:** the ports pass this repository's gate with no entry in `scripts/FLOAT-EVIDENCE.txt`. That was the reason for porting: the source's integer powers with variable exponents, and its `dataclasses` import via `frame_matrix_exact`, would otherwise need listed exceptions.

## Scope

- **Strong coupling only.** β ≤ 23/125 is about 14 times below β = 5/2, where the measured SU(2) gap corresponds to a correlation length of about 1.4 lattice spacings.
- Further exact transformations (ranks 2 and up), finite-box criteria and sharper single-link constants are the next gates.
- The weak-coupling iteration (YM4-27S, YM4-27) and the gates YM4-Q07, YM4-Q08 and YM4-Q10 are OPEN. So is the continuum mass gap.

Source documents: [STRONG-END-DOBRUSHIN-V1](https://github.com/JesseBrown1980/Metatagging-data-for-a-Quantum-universe/blob/ff2fa5e4e442d3ace6819830038c33233b6363b6/docs/STRONG-END-DOBRUSHIN-V1.md), [STRONG-END-DECIMATION-V1](https://github.com/JesseBrown1980/Metatagging-data-for-a-Quantum-universe/blob/ff2fa5e4e442d3ace6819830038c33233b6363b6/docs/STRONG-END-DECIMATION-V1.md).
