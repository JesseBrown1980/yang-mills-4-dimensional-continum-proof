# Certificate brief: a localized route to the uniform relative floor H_aug ⪰ c·H_ref — viable at c = 0.4, marginal at c = ½

**Provenance:** written by Claude (AI) on 2–3 Dec 2026, summarizing reviews 23–31 and the new measurements in §5–§6 (ε, exact-share windows, patch position). This is a design brief for the proof seat. §2–§3 are exact algebra. The numbers in §5 are floating point at the hardest known fields and are **not certificates**.

## 1. Target

**D3 uniform relative floor.** For every admissible stationary background U (all fine plaquette angles ≤ δ = 1/30), on every compatible periodic torus,

  H_aug(U) ⪰ c·H_ref(U) on Z.

The working value so far has been c = ½. §6 asks whether the downstream argument needs that, or whether a smaller uniform c suffices.

Already certified, and assumed below:
- the flat floors (D1/D2, exact Bloch data for H₀);
- background-uniform covariant locality (D3L/D3M: weighted H_ref floors at t = 201/200 and 257/256);
- the relative floor at the two D3F fixtures (review 19).

Reviews 23–24 showed that crude envelopes cannot reach c = ½ uniformly; the cancellation is global. This brief describes a route that localizes the problem while keeping that cancellation.

## 2. The inequality chain

Notation:
- H′ = H₀^{−½} H H₀^{−½} is the whitened form of any operator H, with H₀^{−½} translation-invariant and exactly computable from the flat Bloch symbols.
- The floor is congruence-invariant: λ_min(H_aug, H_ref) = λ_min(H_aug′, H_ref′).
- Fix a patch level f and write K′ = H_aug′ − f·H_ref′.

**Step A — IMS localization with sine tents.**
- **Tents.** χ_j are block-scalar tents of support L = 3 at every position, with φ = (½, 1/√2, ½) per direction, so Σ_j χ_j² = 1. Their autocorrelation per direction is h₁ = 1, 1/√2, ¼, then 0.
- **Identity.** For any symmetric K′,

  K′ = Σ_j χ_j K′ χ_j + E[K′],  E[K′]_XY = (1 − h(X − Y))·K′_XY.

- **Why whitening is needed.** At U = 1 we have H_aug′ = H_ref′ = I, and E[I] = 0, so the flat loss vanishes exactly. In un-whitened Z-coordinates the flat loss is about 350/(L + 1)² relative to H₀ (review 26), which is hopeless.

**Step B — the window split of the gluing term.**
- **Windows.** W ranges over all 3⁴-block windows, and n_XY counts the windows containing both X and Y (n_XX = 81).
- **Split.** E[K′] = 81⁻¹ Σ_W Ê_W + E₃, with

  Ê_W = Σ_{X≠Y∈W} (81·w_XY / n_XY)·K′_XY,  w = 1 − h.

  E₃ collects the pairs no window contains (|X_i − Y_i| ≥ 3 in some direction).
- **Window sum of H_ref′.** Σ_W 1_W H_ref′ 1_W = 81·(n/81)∘H_ref′.

**Step C — four local lemmas** (each over all admissible backgrounds):

| lemma | statement | type of problem |
|---|---|---|
| **L1** patch floors | λ_min(H_aug′, H_ref′) restricted to the whitened coordinates of every 3⁴ box is ≥ f | finite pencil, 58,320 × 58,320 at b = 3 |
| **L2** window SOS | Ê_W ⪰ −g·H_ref′\|_W for every 3⁴ window | finite pencil, same size |
| **L3** long-range remainder | \|⟨w, E₃ w⟩\| ≤ e₃·⟨w, H_ref′ w⟩ | block-norm envelope over \|d\|_∞ ≥ 3 |
| **L4** window weighting | (n/81)∘H_ref′ ⪯ (1 + ε)·H_ref′ | kernel comparison; ε = 0 exactly at U = 1 |

**Conclusion.** From A–C:

  H_aug′ ⪰ [f − g·(1 + ε) − e₃]·H_ref′,

so H_aug ⪰ c·H_ref follows whenever **f − g(1 + ε) − e₃ ≥ c**.

## 3. Why each lemma is plausible to certify

1. **L1 and L2 are local but not compactly supported.** H₀^{−½} has a translation-invariant kernel that decays like H₀⁻¹ (about 1.4 e-folds per coarse step). So each local pencil depends on the background in the box or window, plus a collar with exponentially small influence. A certificate needs:
   - a truncation lemma, for the collar width against the error;
   - control over the compact but high-dimensional family of local admissible backgrounds, for example a Lipschitz bound in the plaquette angles plus a net, or a perturbative expansion around U = 1 with D3L-style integer envelopes.
2. **L3 suits envelopes.** The far couplings decay fast: block norms ≤ 0.001 beyond l∞ = 2, summing to 0.027 at the hardest field (review 30). Plain norm sums are enough here. The near couplings, by contrast, need the signed window treatment: their norm envelope overshoots 7–8× (review 28).
3. **L4 is a perturbation of zero.** At U = 1, H_ref′ = I and (n/81)∘I = I, so ε comes only from the inter-block part of H_ref′ − I, which is about 0.1 per block (review 26).

## 4. Required inequalities in units

- **L3 in H_ref′ units.** Review 30 measured e₃ in identity units (‖·‖ on whitened coordinates). In H_ref′ units, the safe conversion divides by λ_min(H_ref′) (≥ 0.4515 at the hardest field, review 26), giving e₃ ≤ 0.06. A direct weighted Schur test against H_ref′ would likely recover most of the factor 2.2.
- **f.** f must lie below every box floor, including all positions of a non-periodic background.

## 5. Numbers at the hardest known field (tiled covariant-worst, M = 6, floating point)

| quantity | L = 2 tents | **L = 3 tents** | source |
|---|---|---|---|
| global floor λ_min(H_aug, H_ref) | 0.7710 | 0.7710 | review 25 |
| patch floor (whitened box) | 0.817 (2⁴ box, M = 4, min of 9 offsets) | **0.792** (3⁴ box, M = 6, offset 0000) | reviews 27, 31 |
| f used | 0.80 | **0.78** | — |
| window gluing term g | 0.249 | **0.173** | reviews 29, 31 |
| e₃, identity units | 0.027 | 0.027 | review 30 |
| ε (window weighting, L4) | 0.31 | 0.31 | §6 |
| patch floor at a second box position (offset 1111) | — | 0.79207 (against 0.79224 at 0000) | §6 |
| exact-share window threshold g* (L2′, no ε) | — | ≈ 0.25 | §6 |
| bound f − g − e₃ (ε ignored) | 0.524 | 0.580 | reviews 30–31 |
| **bound f − g(1 + ε) − e₃** | **0.447** | **0.526** | — |

With e₃ converted to H_ref′ units the safe way (÷ 0.4515), the L = 3 bound drops by a further 0.033, to about 0.493. **As formulated, the route clears c = ½ only with L = 3 tents, and only narrowly (0.526). Under the strict e₃ conversion it misses by 0.007.** §6 tests an ε-free reformulation, which does not do better.

## 6. Status of the open items

**ε (L4) — measured: ε ≈ 0.31.**
- **Method.** Generalized Lanczos for the pencil (E_win[H_ref′], H_ref′) at M = 6, with the window kernel n/81 written as an exact 256-term character expansion: per direction ν(d) = (9 + 8cos(πd/3) + cos(πd))/18. Each step applies H_ref′ 257 times.
- **Result.** Ritz −0.3042 at step 13. Band-edge extrapolations give −0.3090 (geometric) and −0.3113 (C/m²). The run was stopped by a container restart at step 14, and the checkpoint was lost in that write; the values come from the run log.
- **Why ε is large although H_ref′ − I is small per block.** It is measured against H_ref′, which reaches down to 0.45 (review 26). In those soft directions the window-weighted operator (n/81)∘H_ref′ smooths the inter-block couplings less than H_ref′ does, by a factor up to 1.31.
- **Consequence.** ε multiplies g. The L = 2 route then fails (0.447), and the L = 3 route clears ½ by only 0.026, or misses by 0.007 under the strict e₃ conversion.

**Recommended reformulation — exact shares, ε = 0.** Do not compare each window against the window-restricted H_ref′. Compare it against an exact share

  Ĥ_W = Σ_{X,Y∈W} (81 / n_XY)·H_ref′_XY  (n_XX = 81, so diagonal blocks keep weight 1).

Then 81⁻¹Σ_W Ĥ_W = H_ref′ − H_ref′,far, where H_ref′,far is the part of H_ref′ on pairs no window covers, a tail that can be bounded like e₃. The window lemma becomes

  **L2′:** Ê_W + g·Ĥ_W ⪰ 0 for every window,

which needs **no positivity of Ĥ_W** and no L4. The conclusion is H_aug′ ⪰ (f − g − e₃ − g·h₃)·H_ref′, with h₃ the far-tail bound of H_ref′. This was run at the cost of one window run (81 applications of K′ and of H_ref′ per Lanczos step); the result is in the next item.

**Exact-share window lemma (L2′) — measured: g* ≈ 0.25.**
- **Method.** One Euclidean Lanczos run on Ê_W + 0.18·Ĥ_W at window 0000 (L = 3, f = 0.78, M = 6), storing Ê_W Q and Ĥ_W Q. For each g, the projected λ_min(QᵀÊQ + g·QᵀĤQ) is a Rayleigh–Ritz upper estimate, so its root g* is a lower estimate of the true threshold.
- **Result.** g* = 0.0043, 0.026, 0.059, 0.093, 0.131, 0.163, 0.191, 0.213, 0.228, 0.238, 0.244 at steps 2–12. The geometric tail (ratio about 0.6) gives **g* ≈ 0.25**. At g = 0.18 the window operator is indefinite (λ_min = −0.028). The projected minimum of Ĥ_W stays positive (0.437).
- **Comparison with the ε route.** The effective cost there is g(1 + ε) = 0.173 × 1.31 = 0.227. **The two formulations agree to within about 10%: the window-weighting loss is intrinsic to this localization, not an artifact of how ε was set up.** The exact-share bound is about 0.78 − 0.25 − 0.027 ≈ 0.50, slightly below the ε route.

**Patch position — measured: no dependence.** The whitened 3⁴-box floor at offset 1111, by checkpointed Lanczos, is 0.79207, against 0.79224 at offset 0000 (LOBPCG). These are the two inequivalent box classes along the diagonal of the period-2 background. The window term was computed only at window 0000. For this period-2 field it is expected to vary as little as the patch floor, but that is not checked.

**Bottom line at the hardest known field (L = 3, 3⁴ patches and windows).**

| formulation | bound (e₃ in identity units) | bound (strict e₃) |
|---|---|---|
| window SOS + ε | **0.526** | 0.493 |
| exact shares | ≈ 0.50 | ≈ 0.47 |

The localized route reaches the c = ½ line but does not clear it with margin. It clears **c = 0.4** with a margin of 0.07–0.13 in every variant.

**Question for the proof seat.** Which c does the downstream multiscale argument need? If any uniform c > 0 suffices (for example c = 0.4, with the downstream constants adjusted), this route is viable as it stands. If c = ½ is required, the margin must come from:
- **optimized pair splits** — the equal split is not optimal; a small SDP over the split weights per displacement class could lower g;
- **wider tents and windows (L = 4, 4⁴)** — this needs M ≥ 8, beyond this session's machine;
- **a sharper e₃ conversion** — a weighted Schur test against H_ref′ instead of division by λ_min(H_ref′).

## 7. Suggested order of attack

1. **L4 (ε) and L3 (e₃).** Envelope-type lemmas in the D3L style, with near-flat structure. They are likely the cheapest to certify.
2. **A truncation lemma for H₀^{−½}.** The collar width against error, from the exact Bloch data.
3. **L1 and L2 at the two D3F fixtures.** Exact interval arithmetic on finite pencils of the review 19 kind. This checks the architecture end to end at fixed backgrounds.
4. **L1 and L2 uniformly over local backgrounds.** This is the hard core: a perturbative or net argument over the compact local family.

## 8. Risks

- **Coverage.** Two fields have been tested (reviews 25–27, 31). A harder admissible field, or a localized weak mode, could lower f or raise g. At the hardest known field the margin is −0.03 to +0.03 at c = ½, depending on formulation, and 0.07–0.13 at c = 0.4.
- **Volume.** M = 6 counts block pairs as in infinite volume for 3⁴ windows. Larger tents or windows would need M ≥ 8.
- **Uniformity.** The uniform L1/L2 step is a high-dimensional compact family. Its cost is unknown, and it is where this route can fail.
