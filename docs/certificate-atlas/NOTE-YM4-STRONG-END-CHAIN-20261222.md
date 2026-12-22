# Strong end of 4D SU(2) Wilson theory: from β < 1/18 to β ≤ 17/50, and a lattice transfer bound (22 December 2026)

This note records how far the strong-coupling end of the programme has got. It covers five atlas nodes:
- **YM4-STRONG-R2**
- **YM4-STRONG-R69**
- **YM4-STRONG-R3**
- **YM4-STRONG-R72**
- **YM4-TRANSFER-R72**

They extend YM4-STRONG-R0/R1 ([note](NOTE-YM4-STRONG-END-RANK0-RANK1-20261221.md)).

**The mass gap is not claimed.** Everything here holds at fixed lattice spacing at strong coupling. The continuum mass gap (YM4-Q10) remains **OPEN**.

## The board

The Wilson measure is in the Dobrushin uniqueness regime (weighted influence matrix below 1) for β up to:

| Step | β | What made it possible | Atlas node |
|---|---|---|---|
| classical | 1/18 ≈ 0.056 | Dobrushin with α ≤ 18β | VOL06 |
| rank 0 | 1/9 ≈ 0.111 | tilted-spin covariance, α ≤ 9β | YM4-STRONG-R0 |
| rank 1 | 23/125 = 0.184 | one exact quarter decimation | YM4-STRONG-R1 |
| rank 2 | **13/40 = 0.325** | a second exact decimation (10 more links per 64 sites); 182 positive integer weights | **YM4-STRONG-R2** |
| individual costs | **163/500 = 0.326** | each row carries its own density cost; a conditional-variance lift | **YM4-STRONG-R69** |
| rank 3 | **1/3 ≈ 0.333** | a direct third elimination (4 more per 64 sites); Haar rotation; conditional averaging | **YM4-STRONG-R3** |
| revised comparison | **17/50 = 0.34** | one normalization for six branches; signed far score F = 1/4 − t/160; density cost Γ_i | **YM4-STRONG-R72** |

Full heat-bath spectral gap, one rate-one clock per link, on tori with sides divisible by 8. Each entry is conditional on the written analysis:

| β | rank 2 | + variance lift | rank 3 | revised |
|---|---|---|---|---|
| 13/40 | > 1/410 400 901 | > 1/274 | > 1/47 | **> 1/32** |
| 1/3 | — | — | > 1/522 | **> 1/65** |
| 17/50 | — | — | — | **> 1/1648** |

**Lattice transfer bound (YM4-TRANSFER-R72).** Weight every leg of the comparison by z^{Δτ}, its signed time displacement. If M_z = A_z + B_zD_z contracts for both z and 1/z, influences across n time steps decay like z⁻ⁿ. Covariances of gauge-invariant local observables then decay at the same rate. With Lüscher's positive self-adjoint transfer operator (YM4-04), the spectral theorem gives ‖T|_{Ω⊥}‖ ≤ 1/z: a lattice mass gap m_lat ≥ log z per time step. The rate is uniform in the spatial volume.

| β | z | m_lat ≥ log z > 2(z−1)/(z+1) |
|---|---|---|
| 13/40 | 2 | 2/3 |
| 1/3 | 17/10 | 14/27 |
| 169/500 | 4/3 | 2/7 |
| 17/50 | 11/10 | 2/21 |

This makes explicit, with integer-checked constants, the classical fact that strong-coupling lattice Yang–Mills has a mass gap (Osterwalder–Seiler 1978).

## Evidence in this repository

- **Checkers.** `tests/strong_end_chain/` holds eleven integer-only scripts, byte-identical to Metatagging-data-for-a-Quantum-universe main `aac1b10` (PRs #20–#24). In each of those PRs the replication targets were frozen and pushed before the import, and are marked post-exploration. No file is ported, and the no-float gate passes without exceptions.
- **Receipts.** `EXPECTED-YM4-STRONG-R*-20261222.hbp` are byte-identical to the source receipts.
- **`tests/test_ym4_strong_end_chain.py`** (receipt `EXPECTED-YM4-STRONG-END-CHAIN-20261222.hbp`, CI `ym4-strong-end-chain.yml`):
  - pins every file;
  - replays eight checkers normally and with `-O`, plus two `--base` modes;
  - runs `compare72.py` (8 matrices, 253 472 entries, 1424 weights, 0 mismatches) and `spacetime72.py` (182 272 physical time-weighted rows, 0 mismatches);
  - checks that the independent orbit construction gives the lattice checkers' peak fractions exactly, 8 of 8;
  - recomputes the lift arithmetic, the survivor inverse gap at 17/50 and the transfer rate floors;
  - rejects six tamper controls.
- **A correction, now in the source.** The first edition of the Review 72 note wrote 125t²/384 in its page 6 variance budget. The correct coefficient is 150t²/384, because the Taylor factor is B²(1 + B) at B = 5.
  - The outside AI issued a [corrected edition](YM4-COMPARISON72-CORRECTED-20261222.pdf) the same day. It changes only page 6, the status paragraph on page 1, the record on page 14 and the footers.
  - Its checker `verify_page6.py` and `ym4_range72_corrected.py` were added with their expected outputs frozen first ([targets](TARGETS-YM4-STRONG-R72-PAGE6-20261222.md)). `ym4_range72_corrected.py` is `ym4_range71.py` with that one coefficient changed.
  - Three separate computations agree on the budget, all below 52/10000: this test, `verify_page6.py` and the corrected range checker. The values are 0.0046712, 0.0049174, 0.0050611 and 0.0051240 at the four endpoints.
  - The corrected receipt differs from the first in the four variance ceilings only (4524 → 4672, 4754 → 4918, 4888 → 5062, 4947 → 5124, in units of 10⁻⁶). So the constant H and every matrix are unchanged.
  - Control: a cap of 0.0051 rejects the corrected checker but not the first one.

## Review status

- **Integer checks:** COMPUTED and replayed in CI.
- **The analysis is a written proof.** It covers the conditional estimates, the Haar rotation, the conditional-variance lift, the third-elimination operator, the density cost Γ_i, the signed-time coupling and the transfer argument.
  - An AI reviewer (Claude) audited every step; the project notes record these as reviews 68–72.
  - Untrusted floating-point checks agreed with every constant. Several of them are within 1–2% of the true value: the near cost N₅, the cross-branch C and the far cost F.
- **Human review.** The repository owner, Jesse Brown, read the rank-2 analysis (21 December) and the Review 72 note (22 December), and agrees with both. The Review 69 and rank-3 drafts were AI-read only, though the Review 72 note restates their argument.
- **No external review.** The endpoints, the costs and the time weights were chosen after exploration. At 17/50 only one of the five third cuts passes, with a 0.17% margin.

## What this does not do

- **It cannot reach the continuum.** The physical gap is m(β)/a along a → 0, which needs β → ∞. Strong-coupling contraction cannot get there.
- **The strong side is still short of the measured crossover.** The atlas places the measured gap at β = 5/2, which is 7.4 times above 17/50.
- **The weak-coupling single-step line is a separate effort.** VOL14 and the harmonic coefficient are separate work, and YM4-27S, YM4-27, YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**.
- Going beyond 17/50 in this framework needs a new ingredient. With the present costs the tilt range and the series range are almost used up: 36T = 4.16 against 21/5.
