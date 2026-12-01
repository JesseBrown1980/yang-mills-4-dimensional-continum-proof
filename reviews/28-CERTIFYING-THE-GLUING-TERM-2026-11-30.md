# Certifying the gluing term: norm envelopes overshoot by 7×, and local window SOS reaches about 0.23

**Provenance:** written by Claude (AI) on 30 Nov 2026, following review 27. This is AI research. §2 is exact algebra. The numbers are floating point at the tiled covariant-worst field on the M = 4 torus and are **not certificates**.

**Question.** Reviews 26–27 glued the relative floor from whitened 2⁴-box patches: floor ≥ f − g, with the gluing term g = −λ_min(E[K′], H_ref′) ≈ 0.148, where K′ = H_aug′ − f·H_ref′ and f = 0.80. A certificate needs a provable bound on g. Can g be bounded by block-norm envelopes like D3L's? If not, can it be split into finite-dimensional local problems without losing too much?

## 1. Summary

1. **Norm envelopes overshoot by about 7×.** Exact block columns of K′ (720 basis vectors each, for two inequivalent blocks) give the Schur column sum Σ_Y (1 − h(Y − X))·‖K′_{YX}‖ = **1.073 and 1.075**, in identity units. The true gluing term is 0.148 relative to H_ref′, so the norm bound is about 7× too large, and about 16× after converting with λ_min(H_ref′) ≥ 0.45. Most of the excess comes from the many diagonal neighbours: 24 blocks at l1 = 2 have norms summing to 0.54, against 0.64 for the 8 face neighbours (unweighted sums). The true value is small because these couplings cancel in sign and direction. **A D3L-style norm envelope cannot certify g at this field.**
2. **Local window SOS keeps most of the cancellation.** Split each block-pair term of E[K′] equally among the windows containing both blocks, and certify each window as a finite-dimensional pencil problem, g_W = −λ_min(Ê_W, H_ref′|_W) (§2).

   | windows | blocks per window | largest pair weight | long-range pairs | g_W (window 0000) |
   |---|---|---|---|---|
   | side 2 | 16 | 15 | not covered (envelope 0.146, must be added) | **0.319** |
   | side 3 | 81 | 5.06 | covered | **0.233** |
   | global (no split, review 26) | — | — | — | 0.148 |

   With side-3 windows the split costs a factor 1.58 over the global value, and no separate long-range term is needed.
3. **The two-level local certificate at the hardest known field.** It combines 2⁴-box patch floors (f = 0.80; true minimum 0.817) with 3⁴-window SOS for the gluing term. It gives floor ≳ 0.80 − 0.233·(1 + ε) ≈ **0.57 − 0.23ε**. Here ε accounts for comparing with the window-weighted H_ref′ instead of H_ref′ itself; it is not computed here and is expected to be small. That clears c = ½ only by about 0.05–0.07. **Tight, but inside the budget.**
4. **M = 4 caveat.** On the 4⁴ coarse torus, a pair two blocks apart lies in two side-3 windows because of wrap-around. In infinite volume it lies in one, so its split weight doubles. The M = 4 value is therefore optimistic for those pairs. Estimated from the shell norms and the M = 4 window weights, their weighted norm envelope is of order 0.3. A clean test of side-3 windows needs M ≥ 6.

## 2. The window split (exact)

Let W range over all windows of side s (boxes of s⁴ blocks) on the coarse torus, and let n_XY be the number of windows containing both X and Y (so n_XX = s⁴). For a gluing operator E[K′] = Σ_{X≠Y} w_XY K′_XY with w = 1 − h:

  E[K′] = s⁻⁴ Σ_W Ê_W,  Ê_W = Σ_{X≠Y∈W} (s⁴ w_XY / n_XY)·K′_XY,

which holds whenever every pair with w_XY ≠ 0 lies in some window. Also

  Σ_W 1_W H_ref′ 1_W = s⁴·(n/s⁴)∘H_ref′.

So if Ê_W ⪰ −g_W·H_ref′|_W for every window, then

  E[K′] ⪰ −(max_W g_W)·(n/s⁴)∘H_ref′,

and the glued floor is ≥ f − max_W g_W·(1 + ε), with ε = λ_max((n/s⁴)∘H_ref′ − H_ref′, H_ref′). The counts per direction on Z₄ are n₁(d) = 2, 1, 0, 1 for side 2 (d = 2 is not covered) and 3, 2, 2, 2 for side 3. In infinite volume the side-3 counts would be 3, 2, 1, 0, ….

## 3. Block-column envelope

| neighbour shell (l1, l∞) | blocks | largest ‖K′_{YX}‖ (X = 0 / X = 85) | sum of norms |
|---|---|---|---|
| (1, 1) | 8 | 0.0881 / 0.0878 | 0.644 / 0.647 |
| (2, 1) | 24 | 0.0311 / 0.0301 | 0.541 / 0.541 |
| (2, 2) | 4 | 0.0088 / 0.0082 | 0.027 / 0.027 |
| (3, 1) | 32 | 0.0095 / 0.0098 | 0.195 / 0.195 |
| (3, 2) | 24 | 0.0034 / 0.0036 | 0.056 / 0.056 |
| (4, 1) | 16 | 0.0029 / 0.0029 | 0.031 / 0.031 |
| (4, 2) | 54 | 0.0015 / 0.0015 | 0.044 / 0.044 |
| (5–8, 2) | 93 | ≤ 0.0005 | 0.018 / 0.018 |

The diagonal block norm ‖K′_{XX}‖ is 0.387. The weighted column sum is 1.073 / 1.075, and the unweighted off-diagonal sum is 1.557 / 1.560. Long-range pairs (l∞ = 2, weight 1 for L = 2 tents) carry an envelope of 0.146.

## 4. Window SOS runs

Generalized Lanczos is run on the window pencil (Ê_W, H_ref′|_W), with Dirichlet restriction, CG solves and full reorthogonalization, checkpointed. Each step applies K′ once per window block (16 or 81 applications).

| step | 3 | 6 | 9 | 12 | 13 | 15 |
|---|---|---|---|---|---|---|
| side 2, window 0000 | −0.112 | −0.270 | −0.312 | −0.315 | — | −0.319 |
| side 3, window 0000 | −0.097 | −0.199 | −0.227 | −0.233 | −0.2334 | — |

Both runs converge well within the step budget, because the window problems are much smaller than the global one: 11,520 and 58,320 dimensions, against 184,320.

## 5. What this means for the certificate

1. **The gluing term needs signed, structured control, not norms.** That matches D3M's lesson for locality: combine signed terms before taking norms. Here the combination is a local SOS.
2. **A complete local architecture now exists in outline.**
   1. Whitened patch floors on 2⁴ boxes ≥ f, for all local backgrounds.
   2. Window SOS on 3⁴ windows ≥ −g, for all local backgrounds.
   3. The ε-correction.
   4. Floor ≥ f − g(1 + ε).

   Every piece is a finite-dimensional pencil inequality over a compact family of local backgrounds. At the hardest known field it clears ½ by about 0.05–0.07.
3. **Levers to widen the margin.**
   - Use f at the true patch minimum (0.817 rather than 0.80, worth about +0.017).
   - Optimize the pair split instead of sharing equally; the corner pairs carry the largest weights.
   - Use wider tents (L = 3), which lower the gluing term itself and need M ≥ 6.
   - Use larger windows.
4. **Next computation.** Repeat the side-3 window SOS on an M = 6 torus. That removes the wrap-around optimism of §1.4 and also allows L = 3 tents. With the vectorized operators, one H_aug application costs about 15 s at M = 6.

## 6. Limits

- **Coverage.** One field (the tiled covariant-worst field), one window per side (0000), and one torus (M = 4). On M = 4 a side-3 window is 81 of 256 blocks, so it is not genuinely local.
- **ε not computed.** It needs a 625-term expansion of the side-3 window autocorrelation.
- **Floating point throughout.**

## 7. Reproduction

| File | What it does |
|---|---|
| `28-env_cols.py` | exact block columns of K′ = H_aug′ − f·H_ref′ for a source block (checkpointed memmap), with block norms and weighted envelope sums |
| `28-win_sos.py` | window split of the gluing term for any window side, with pair counts n_XY taken on the torus, and checkpointed generalized Lanczos for g_W |
| `28-results.json` | all numbers above |

The scripts use the review 25–27 operators (`iface.py` with `load_field`, `aug_fast.py`) and run with `YM_MC=4`.
