# Uniform relative floor H_aug ⪰ ½·H_ref: what drives the drop, and why crude envelopes cannot close it

**Provenance:** written by Claude (AI) on 29 Nov 2026. This is a research scoping note. The numbers are floating point on the M = 2 torus and are **not certificates**. The constants in §3 come from short exact arguments.

**Question.** After D3L and D3M, covariant locality holds uniformly on the admissible domain (all fine plaquette angles θ_p ≤ 1/30). The remaining core of D3 is a **uniform relative floor**: H_aug(U) ⪰ c·H_ref(U) for every admissible stationary background, not only at the two D3F fixtures (review 19). Can the D3L/D3M envelope method, applied to H_aug − H_ref, close it?

## 1. Which term lowers the floor

The augmented form splits as H_aug = H_Wilson + H_mult. Here H_Wilson is the Hessian of the Wilson action along the same tangent vectors a = T_U z, and H_mult is the multiplier term. Per plaquette:

  Hess S_p(a, a) − |X₁,p|² = (cos θ_p − 1)·|X₁,p|² + 2 sin θ_p · n_p · Σ_{i<j} η_i × η_j.

Here X₁,p = d_U a at p, U_p = cos θ_p + sin θ_p·n_p, and the η_i are the four transported link variations. The second term is the colour "spin" coupling ⟨F, [a, a]⟩.

The table evaluates this split at the hardest known M = 2 fields, on the lowest covariant eigenvector (normalized so that ⟨y, H_ref y⟩ = 1).

| Field (θ_max ≈ 1/30) | covariant floor | Wilson-curvature part | multiplier part | ‖a‖²/H_ref | curvature / (θ‖a‖²) | multiplier / (θ‖a‖²) |
|---|---|---|---|---|---|---|
| D3G three colours | 0.8487 | −0.165 | +0.014 | 6.66 | −0.74 | +0.06 |
| review 16 covariant-worst (D3G path) | 0.7710 | −0.295 | +0.066 | 9.38 | −0.95 | +0.21 |
| review 16 covariant-worst (random path) | 0.7858 | −0.311 | +0.097 | 8.31 | −1.12 | +0.35 |

On random vectors both parts are of order 10⁻⁴.

**Reading.**
- **The spin term causes the whole drop.** The multiplier term is *positive* at every hard field: it raises the floor by 0.01–0.10.
- **Moderate ‖a‖² on the weak modes.** The weakest covariant modes have ‖a‖²/H_ref ≈ 7–9, well below the worst possible value 1/λ_min(H_ref) ≈ 31.
- **Small effective coupling.** The spin coupling is about 1.1·θ_max·‖a‖² at worst.

## 2. The crude uniform bound

Uniform in the background, using only exact local facts:
- **Spin term.** Σ_{i<j}|η_i||η_j| ≤ (3/2)Σ_i|η_i|² per plaquette, and each link lies in 6 plaquettes, so |spin| ≤ 18·θ·‖a‖². Also (1 − cos θ)|X₁|² ≤ (θ²/2)·H_ref.
- **Multiplier term.** The second variation of a path product is bounded by 2·len_P·Σ_{i∈P}|a_i|². The path-length-weighted occupancy is Ω = max_ℓ Σ_faces Σ_{P∋ℓ} w_P·len_P·n_{P,ℓ} = **5.50** (exact path list; lengths 3–11). So |mult| ≤ 2Ω·μ_max·‖a‖², with μ_max of order 54θ from D3C's face-gradient bound.
- **‖a‖² against H_ref.** D3L and D3M give ‖a‖² ≤ 194κ²·H_ref ≤ 246·H_ref.

Together these give H_aug ⪰ (1 − θ²/2 − 246·θ·(18 + 11·μ_max/θ))·H_ref. The floor ½ then needs θ ≲ 3×10⁻⁶. The bound is valid, but useless at any practical tolerance.

| Loss factor (crude / effective at the worst field) | value |
|---|---|
| ‖a‖² against H_ref (246 against about 9) | about 27× |
| spin coupling (18 against about 1.1) | about 16× |
| multiplier coupling (sign and size) | above 500×, and the true sign is helpful |

## 3. Consequences

1. **The envelope technique that closed locality cannot close the relative floor at δ = 1/30.** The relative floor depends on how the spin coupling acts on the weakest modes, not on worst-case block norms.
2. **What a proof at δ = 1/30 has to capture.** There are three separate effects:
   - **The spin term on the weak modes.** These are block-scale modes with ‖a‖²/H_ref ≈ 8, not the global minimum of H_ref. A localized (IMS or tent) argument could compare ‖a‖² with H_ref patch by patch, using local floors near the sharp value.
   - **The multiplier term's sign.** It is positive at every hard field tested. At a stationary point the multiplier is fixed by ∇S = Gᵀμ, so the multiplier Hessian is tied to the curvature through stationarity. A signed identity, rather than a norm bound, may make it harmless.
   - **Local certificates plus gluing.** D3F's tent-compensated gluing (review 13) is linear in the form, and each patch can be put in its own gauge (review 16). Certifying H_aug − ½H_ref patch by patch for all local admissible backgrounds is a compact but high-dimensional parameter problem; it needs a perturbative bound inside each patch.
3. **Small-angle fallback.** The crude bound does give an explicit uniform floor for θ ≲ 3×10⁻⁶. Asymptotically (β → ∞ with small-field tolerances shrinking) that may still be usable, but the large-field activity e^{−βδ²} would then need β of order 10¹¹ or more. That is a poor trade compared with a structural argument.

## 4. Reproduction

| File | What it does |
|---|---|
| `23-split.py` | curvature and multiplier split of H_aug − H_ref at the hardest M = 2 fields (review 15/16 modules, `YM_MC=2`) |
| `23-results.json` | all numbers above, including the occupancy constant Ω |
