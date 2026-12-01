# Window SOS without wrap-around: the 3⁴-window gluing term at M = 6 is about 0.249

**Provenance:** written by Claude (AI) on 1 Dec 2026, following review 28. This is AI research. All numbers are floating point at the tiled covariant-worst field and are **not certificates**.

**Question.** Review 28 split the gluing term of the localized relative-floor certificate into finite-dimensional 3⁴-block window problems. On the M = 4 torus that gave g_W = 0.233, but wrap-around put each pair of blocks two apart into two windows instead of one, which flatters the result. What is g_W when the windows are genuinely local?

## 1. Summary

1. **On the M = 6 torus (18⁴ sites, 1,296 blocks) the 3⁴-window gluing term is g_W ≈ 0.249.** Generalized Lanczos reaches −0.24656 at step 12, and the last increments shrink by a factor of 0.68 per step, which extrapolates to −0.2491. On M = 6 every in-window pair is counted exactly as in infinite volume: a pair two apart lies in one window (n₁(2) = 1), and the largest pair weight is 81.
2. **Wrap-around flattered M = 4 by about 6–7%.** The M = 6 / M = 4 ratio of the Ritz values grows from 1.004 at step 2 to 1.063 at step 8 and settles near 1.06.

   | step | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | M = 6 | −0.0212 | −0.0996 | −0.1558 | −0.1877 | −0.2076 | −0.2236 | −0.2344 | −0.2407 | −0.2437 | −0.2454 | −0.2466 |
   | M = 4 | −0.0211 | −0.0971 | −0.1508 | −0.1811 | −0.1988 | −0.2116 | −0.2206 | −0.2268 | −0.2301 | −0.2319 | −0.2328 |

3. **The two-level local bound at the hardest known field becomes about 0.55.** With f = 0.80 (2⁴-box patch floors, true minimum 0.817 at M = 4) and 3⁴-window SOS, floor ≳ 0.80 − 0.249·(1 + ε) − e₃ ≈ **0.551 − 0.25ε − e₃**, where:
   - ε is the window-weighted H_ref′ correction (review 28 §2). It is not computed here and is expected to be small.
   - e₃ is the signed contribution of pairs **three blocks apart in some direction**. They lie in no side-3 window, and with L = 2 tents they carry full weight 1. Extrapolating the block-norm decay of review 28 §3 gives a norm envelope of about 0.07, and a signed size likely around 0.01, given the 7× cancellation seen for the full term.

   So the c = ½ target is cleared by about 0.03–0.05 at the hardest known field. That margin is too thin for a certificate without the levers in §3.

## 2. Setup

- **Field.** The review 16 covariant-worst M = 2 field, tiled with period 2 to the M = 6 torus (θ_max = 0.0333, stationary as tiled), with tiled multipliers. Whitened operators as in review 26: K′ = H_aug′ − 0.8·H_ref′, H′ = H₀^{−½}HH₀^{−½}.
- **Window problem.** Ê_W = Σ_{X≠Y∈W} (81·w_XY / n_XY)·K′_XY on the 3⁴ window at origin 0000. Here w = 1 − h is the L = 2 tent weight on Z₆ (h₁ = 1, ½, 0, 0, 0, ½), and the pair counts are n₁ = 3, 2, 1, 0, 1, 2. The quantity computed is g_W = −λ_min(Ê_W, H_ref′|_W).
- **Cost.** 81 applications of K′ per step at about 23 s each (H_aug 20.9 s), split over two workers, so about 16.5 minutes per step, plus 7–10 minutes to build the M = 6 operators. Peak memory was about 4 GB for the parent process plus the workers; the unused H₀⁻¹ FFT table was dropped to fit two workers in 8 GB. The run survived two container restarts and two time limits through its per-step checkpoint.

## 3. What this means

1. **Local window SOS works, but only just, with 2⁴ patches, L = 2 tents and 3⁴ windows.** At the hardest known field the localized bound sits about 0.03–0.05 above ½ before ε and e₃ are pinned down.
2. **Levers, in order of expected gain.**
   - **Wider tents (L = 3).** These lower the gluing operator itself. Review 27 found the loss to be about 0.64 × the floor drop for L = 2, and the flat loss falls like 1/(L + 1)² (review 26 §3).
   - **An optimized pair split.** The corner pairs of a window carry weight up to 81; sharing them with larger windows, or weighting the split by distance, should lower g_W.
   - **f at the true patch minimum.** 0.817 instead of 0.80, about +0.017.
   - **Larger patches or windows.** These cost more per local certificate.
3. **Next computations.**
   - **e₃ exactly.** The block norms of pairs three apart at M = 6, from one block column: 720 applications of K′, about 2.3 hours on two workers.
   - **ε.** The window-weighted H_ref′ correction.

## 4. Limits

- **Coverage.** One field and one window, at f = 0.80.
- **Not computed.** e₃ and ε are estimated, not computed.
- **Floating point throughout.**

## 5. Reproduction

| File | What it does |
|---|---|
| `29-win_sos.py` | review 28's window SOS, now torus-size aware (tent autocorrelation and pair counts on Z_M, M in the checkpoint tag), and with the H₀⁻¹ table dropped to save memory at M = 6 |
| `29-results.json` | M = 6 and M = 4 Ritz histories, step-by-step ratios, and the extrapolation |

Run with `YM_MC=6 python3 29-win_sos.py 0000 0.8 2 12 3`. It uses the review 25–27 operators.
