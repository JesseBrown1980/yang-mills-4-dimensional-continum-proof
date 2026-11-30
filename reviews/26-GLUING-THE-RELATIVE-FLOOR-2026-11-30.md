# Gluing the relative floor: scalar tents fail, H₀-whitened tents glue the hard field at about 0.65

**Provenance:** written by Claude (AI) on 30 Nov 2026, following review 25. This is AI research. §2 uses exact identities. The numbers are floating point: §3 is flat Bloch symbols in infinite volume, and §4–5 are on the M = 4 torus at the review 16 covariant-worst field tiled with period 2. They are **not certificates**.

**Question.** Review 25 found that the weak modes of H_aug y = λ H_ref y span several blocks. Dirichlet patch floors are 0.940, 0.822 and 0.795 for patch sides 1, 2 and 3, against the global floor 0.7710. A localized certificate must certify patches and glue them. What does gluing cost, and in which coordinates is it cheap?

## 1. Summary

1. **Scalar (IMS) tents in the natural Z-coordinates cannot glue the relative floor.** The flat localization loss is μ₀ ≈ −350/(L + 1)² relative to H₀ for tents of support L blocks: −28.5 at L = 2 and still −2.05 at L = 12 (§3). The reason is that H₀ on Z has spectrum [0.0326, 16.23], a condition number of about 500. Cutting with block-scalar tents makes an error measured on the stiff scale (block norms 3–13), while the floor lives on the soft scale. Even after the factor (1 − f) ≈ 0.18 that §2 provides, reaching the c = ½ budget would need tents about 15 blocks wide.
2. **In H₀-whitened coordinates the flat loss is exactly zero.** Write H′ = H₀^{−½}HH₀^{−½}. At the flat background H_aug′ = H_ref′ = I, and IMS of the identity costs nothing (E[I] = 0). Only the background part H′ − I is cut. At the hard field it is small (a unit vector on one block produces 0.09 on that block, 0.036 at distance 1 and 0.010 at distance 2) and decays by about 1.5–2 e-folds per step (§4).
3. **Whitened patch floors.** 0.8825 and 0.8839 on single blocks, and 0.8190 and 0.8186 on 2⁴ boxes (two inequivalent offsets each). The generalized floor is congruence-invariant, so these are again upper bounds for 0.7710. Whitening lowers the single-block cost from 0.17 to 0.11 but barely changes the 2⁴ box (0.822 → 0.819). The weak mode is a genuine several-block object in both coordinate systems.
4. **The glued bound at the hard field is about 0.65, against the true 0.771 and the target ½.** With L = 2 sine tents in whitened coordinates and f = 0.80 (below both whitened 2⁴-box floors), the gluing term is λ_min(E[H_aug′ − 0.8·H_ref′], H_ref′) ≈ −0.148. Generalized Lanczos reaches −0.1470 in 24 steps, and the band-edge extrapolation gives −0.148. So **floor ≥ 0.80 − 0.148 ≈ 0.65** at this field. Gluing costs about 0.15 of the 0.27 margin, and the c = ½ target survives with about 0.15 to spare.
5. **This works although H_ref is far from H₀ in some directions.** At the hard field the whitened reference H_ref′ spans at least [0.45, 2.27]. That is the non-covariance that forced the covariant reference in review 16. The gluing loss is nevertheless moderate, because E sees only inter-block couplings and the loss is measured against H_ref′ itself, not against I.

## 2. The IMS identity for a relative floor

Let χ_j be block-scalar tents with Σ_j χ_j² = 1, and let h(X − Y) = Σ_j χ_j(X)χ_j(Y) be their autocorrelation. For any symmetric K on Z,

  K = Σ_j χ_j K χ_j + E[K],  E[K]_{XY} = (1 − h(X − Y))·K_{XY}.

Choose K = H_aug − f·H_ref, with f at most every Dirichlet patch floor on supp χ_j. Then each χ_j K χ_j ⪰ 0, so

  **floor ≥ f + λ_min(E[H_aug − f·H_ref], H_ref).**

Two structural facts follow.
- **E is linear and kills block-diagonal terms.** E[K] = E[H_aug − H_ref] + (1 − f)·E[H_ref]. At the flat background the first term vanishes, so the flat loss is (1 − f)·μ₀ with μ₀ = λ_min(E[H₀], H₀).
- **The identity is free.** E[I] = 0 because I is block-diagonal. Any coordinate change that turns the flat operator into the identity removes the flat loss completely. Whitening by H₀^{−½} does this, and the identity is congruence-invariant: floor = λ_min(H_aug′, H_ref′).

## 3. Scalar tents in Z-coordinates: the flat loss (exact Bloch symbols)

H₀ has block offsets with |X|_∞ ≤ 1 (33 offsets). For tents with lag-1 autocorrelation a, the loss symbol is Ê(k) = Σ_X (1 − a^{|X|₁}) M_X e^{ik·X}. Sine tents of support L are optimal, with a = cos(π/(L + 1)). Minimizing over an 8⁴ Brillouin-zone grid:

| tent support L | a | μ₀ = min_k λ_min(Ê, Ĥ₀) | μ₀·(L + 1)² |
|---|---|---|---|
| 2 | 0.500 | −28.51 | −257 |
| 3 | 0.707 | −18.44 | −295 |
| 4 | 0.809 | −12.58 | −314 |
| 6 | 0.901 | −6.78 | −332 |
| 8 | 0.940 | −4.20 | −340 |
| 12 | 0.971 | −2.05 | −346 |

The minimum is at k = (0, π, π, π) in every case. The absolute loss at L = 2 is −3.40 in identity units, and H₀ there is 0.037. H₀ on Z ranges from 0.0326 (at k = (π, π, π, π)) to 16.23.

## 4. Whitened coordinates: background deviations and patch floors

**Background deviations are small and local.** Apply H′ − I to unit random vectors on block 0 and take the largest block norm of the response at each coarse distance (three vectors):

| operator | r = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| H_aug′ − I | 9.2e-2 | 3.6e-2 | 9.9e-3 | 3.8e-3 | 4.4e-4 | 8.1e-5 | 2.0e-5 | 4.6e-6 | 1.4e-6 |
| H_ref′ − I | 8.6e-2 | 3.7e-2 | 8.8e-3 | 3.5e-3 | 4.7e-4 | 7.4e-5 | 1.9e-5 | 3.7e-6 | 1.1e-6 |

**But not uniformly small.** Lanczos on H_ref′ (30 steps) gives Ritz extremes 0.4515 and 2.2705. In its softest direction, H_ref at this field is only 0.45×H₀. The approximate Ritz vector is spread over many blocks (the top 16 of 256 carry 47% of its norm), and two of the three colours carry 88% of it. Random vectors do not see this, but the floor problem does.

**Whitened Dirichlet patch floors.** Restrict the pencil (H_aug′, H_ref′) to w-vectors supported on a box of blocks. Congruence invariance makes the global value 0.7710 again, so these are upper bounds:

| box side | offset 0 | offset 1 | z-coordinate floors (review 25) |
|---|---|---|---|
| 1 | 0.88248 | 0.88390 | 0.94094 / 0.94028 |
| 2 | 0.81898 | 0.81858 | 0.82244 / 0.82231 |

Whitening cuts the single-block confinement cost from 0.17 to 0.11 and changes the 2⁴ box by only 0.004.

## 5. The glued bound at the hard field

**Setup.**
- **Tents.** L = 2 sine tents on the 4⁴ coarse torus, at all 256 positions. Each tent is ¼ on its 2⁴ box, so Σ_j χ_j² = 1 and h(d) = Π_i(½ + ½cos(πd_i/2)).
- **Character expansion.** h(X − Y) = 2⁻⁴Σ_{S,σ} u_{S,σ}(X)u_{S,σ}(Y) with 81 sign patterns u. So E[K]w = Kw − 2⁻⁴Σ u·K(u·w) costs 82 applications of K per matvec. The expansion reproduces h(0) = 1 to 2×10⁻¹⁵.
- **Lanczos.** Generalized symmetric Lanczos for the pencil (E[H_aug′ − 0.8·H_ref′], H_ref′), with H_ref′-orthogonality, CG solves (rtol 10⁻⁷) and full reorthogonalization.

**Ritz history (minimum / maximum).**

| step | 2 | 4 | 6 | 8 | 10 | 12 | 15 | 20 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| min | −0.0185 | −0.0976 | −0.1268 | −0.1383 | −0.1430 | −0.1449 | −0.1459 | −0.1466 | −0.1470 |
| max | +0.0129 | +0.0875 | +0.1175 | +0.1292 | +0.1332 | +0.1355 | +0.1370 | +0.1376 | +0.1376 |

**Reading.**
- **Convergence.** After step 15 the decrease is a steady 1.2×10⁻⁴ per step. That is the O(1/m²) approach typical at a band edge. Fitting λ(m) = λ∞ + C/m² to steps 20/22 and 22/24 gives λ∞ = −0.1479 and −0.1481. The last Ritz pair has residual estimate 2.6×10⁻³. So λ_min ≈ −0.148, and the glued bound 0.80 + λ_min ≈ **0.652**. This is numerical, not certified.
- **Choice of f.** f = 0.80 is below both computed whitened 2⁴-box floors (0.8186, 0.8190). With f at the computed minimum, 0.8186, the bound would be about 0.02 higher. The other 14 offset classes of the period-2 background were not computed.
- **Spectrum of E.** E[K′] has a nearly symmetric spectrum (about ±0.14). Gluing perturbs by about ±0.15 against H_ref′, which is about 55% of the margin 0.27 at c = ½.

## 6. What this means for the certificate

1. **Choose the coordinates first.** Scalar partitions of unity in the raw Z-coordinates are useless for the relative floor, because H₀ on Z is badly conditioned (about 500). In H₀-whitened coordinates the flat loss vanishes identically, and at the hardest known field the full gluing loss is about 0.15. The whitening H₀^{−½} is translation-invariant and background-independent, and it is exactly computable from the flat Bloch symbols, the same data behind D2. Its kernel decays like H₀⁻¹, about 1.4 e-folds per cell, so it suits certificates.
2. **A concrete localized certificate shape.** For every admissible background, the steps are:
   1. **Local:** the whitened Dirichlet floor on every 2⁴ box is ≥ f. This is a finite-dimensional pencil (11,520 × 11,520 at b = 3), depending on the background in the box plus an H₀^{−½} collar with exponentially small tails.
   2. **Gluing:** λ_min(E[H_aug′ − f·H_ref′], H_ref′) ≥ −g, which needs a bound on the inter-block couplings of the whitened background deviation.
   3. **Conclusion:** floor ≥ f − g.

   At this field f ≈ 0.82 and g ≈ 0.148, so the budget for the spread of f over other backgrounds is about 0.17 at c = ½.
3. **What remains hard.** Step 1 must hold over all local admissible backgrounds, a compact but high-dimensional family that needs perturbative control. Step 2 needs a certified bound on g, but E kills block-diagonal terms and the deviations decay by 1.5–2 e-folds per cell, so a Schur-type bound with signed (pre-cancellation) block envelopes in the D3L style is plausible. The operator-valued interface potentials of review 24 remain the fallback if scalar tents in whitened coordinates prove too lossy at other backgrounds.
4. **Limits.** One background (period-2 tiling of the covariant-worst field) and one torus (M = 4). Tents of width 2 only; wider tents need M ≥ 6. Floating point throughout.

## 7. Reproduction

| File | What it does |
|---|---|
| `26-ims_flat.py` | flat IMS loss μ₀(L) from the Bloch symbols of H₀ (exact up to floating point, infinite volume) |
| `26-ims_flat2.py` | spectrum of H₀ on Z and the absolute loss at L = 2 |
| `26-iface_white.py` | whitened operators at the tiled M = 4 field: patch floors, deviation probe, and the L = 2 IMS loss via the 81-term character expansion of h |
| `26-results.json` | all numbers above |

The scripts use the review 25 operators (`iface.py`, `aug_fast.py`) and the review 10 flat tables (`HZoff.npy`, `common.h0m12`).
