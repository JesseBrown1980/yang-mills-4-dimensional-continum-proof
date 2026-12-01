# The long-range remainder of the window split, measured at M = 6: e₃ ≤ 0.027

**Provenance:** written by Claude (AI) on 1 Dec 2026, following review 29. This is AI research. All numbers are floating point at the tiled covariant-worst field and are **not certificates**.

**Question.** Review 29's 3⁴-window split of the gluing term covers every block pair at most two blocks apart in each direction. Pairs **three apart** in some direction lie in no 3⁴ window. With L = 2 tents they carry full weight 1, so they form a remainder e₃ that must be bounded separately. Review 29 estimated its norm envelope at about 0.07 by extrapolation. What is it?

## 1. Summary

1. **e₃ is small: a norm envelope of 0.0272.** The exact block column of K′ = H_aug′ − 0.8·H_ref′ for one block on the M = 6 torus has 720 basis vectors, and its 1,295 off-diagonal 720×720 blocks give spectral norms. The 671 blocks with l∞ ≥ 3 have norms summing to **0.0272**, and the largest is **0.00103**. That is well below review 29's extrapolated 0.07, because the l∞ = 3 couplings decay faster than the extrapolation assumed.
2. **The two-level local bound at the hardest known field, with e₃ bounded by norms (no cancellation credited):**

   **floor ≳ 0.80 − 0.249·(1 + ε) − 0.027 ≈ 0.524 − 0.25ε.**

   Here 0.80 is the 2⁴-box patch floor used (true minimum 0.817), 0.249 is review 29's 3⁴-window gluing term, and ε is the window-weighted H_ref′ correction (still not computed). If e₃'s signed size is a few thousandths, consistent with the 7× cancellation seen for the full term, the bound is about 0.54. **The c = ½ target is cleared, but only by 0.02–0.05.**
3. **The M = 6 column confirms the near-range structure and shows what M = 4 merged.**

   | shell (l1, l∞) | blocks at M = 6 | largest norm | sum (M = 6) | sum (M = 4) |
   |---|---|---|---|---|
   | (1, 1) | 8 | 0.0881 | 0.644 | 0.644 |
   | (2, 1) | 24 | 0.0311 | 0.540 | 0.541 |
   | (3, 1) | 32 | 0.0094 | 0.194 | 0.195 |
   | (4, 1) | 16 | 0.0029 | 0.031 | 0.031 |
   | l∞ = 2 (all l1) | 544 | 0.0085 | 0.242 | 0.146 |
   | l∞ ≥ 3 (all l1) | 671 | 0.0010 | **0.027** | — |

   - **l∞ = 1:** the shells agree to three digits between the two tori.
   - **l∞ = 2:** at M = 4 wrap-around merged these pairs, so their envelope was undercounted there (0.146 against 0.242 at M = 6).
   - **Weighted Schur sum:** Σ(1 − h)‖K′_{YX}‖ is 1.195 at M = 6, against 1.073 at M = 4. The norm-envelope route of review 28 is therefore about 8× off at M = 6.

## 2. Setup

- **Field and operator.** As in review 29: the tiled covariant-worst field at M = 6, K′ = H_aug′ − 0.8·H_ref′ in H₀-whitened coordinates, source block X = 0.
- **Computation.**
  - 720 applications of K′ at about 29 s each per worker, two workers, with a checkpointed memmap of 2.7 GB on disk.
  - The run was stopped once by the 2-hour limit and resumed from 384 of 720.
  - Spectral norms of all 1,296 blocks, by dense SVD.
- **What e₃ bounds.** Write E[K′] = 81⁻¹Σ_W Ê_W + E₃, where E₃ collects the pairs no 3⁴ window contains. Then |⟨w, E₃ w⟩| ≤ ⟨|w|, G₃|w|⟩ with G₃,_{YX} = ‖K′_{YX}‖ on those pairs. By the Schur test, λ_max(G₃) is at most the largest column sum. For the period-2 field the column sums of the 16 block classes are expected to be close; only class 0000 was computed. The bound is in identity units. Converting to H_ref′ units multiplies by at most 1/λ_min(H_ref′) ≤ 2.2, about 0.06 in the worst case.

## 3. Reading

1. **The window split is not undone by its uncovered pairs.** Review 28 found that norm envelopes fail by 7×, but the far tail is small enough that even a norm bound on it is harmless. Only the near pairs need the signed treatment, and the windows give them that.
2. **The bottleneck is the window term itself (0.249).** That is why the next step is wider tents (L = 3). They lower the gluing weights to 0.29 for neighbours, 0.75 for blocks two apart and 1 beyond, against 0.5, 1 and 1 for L = 2. The cost is patch floors on 3⁴ instead of 2⁴ boxes, about 0.795 against 0.822 in z-coordinates (review 25). The whitened 3⁴-box floor at M = 6 is running now.
3. **Why ε matters.** It enters multiplied by 0.249, and the margin is a few hundredths, so ε above about 0.1 would close it. It needs the side-3 window autocorrelation of H_ref′, a 625-term expansion that is cheap per term (H_ref′ only). That is the other open item.

## 4. Limits

- **Coverage.** One field, one source-block class, and one torus (M = 6).
- **Not done.** e₃ is bounded by norms, and its signed value is not computed. ε is not computed.
- **Floating point throughout.**

## 5. Reproduction

| File | What it does |
|---|---|
| `30-env_cols.py` | exact block column of K′ (checkpointed memmap), spectral norms of all blocks, shell sums, and the l∞ ≥ 3 envelope, on any torus (tent weights and distances on Z_M) |
| `30-results.json` | the M = 6 column summary, the M = 4 comparison, and the resulting local bound |

Run with `YM_MC=6 python3 30-env_cols.py 0 0.8 2`. It uses the review 25–29 operators.
