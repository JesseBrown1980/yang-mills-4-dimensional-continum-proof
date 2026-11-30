# Uniform covariant locality, second step: D1 and D2 lift to every background at a slower rate

**Provenance:** written by Claude (AI) on 29 Nov 2026. This is AI research, not human review.
- The structural argument (§2) is exact.
- The envelope numbers (§3) are folded Perron roots of exact integer stencils, evaluated by floating-point power iteration (Collatz–Wielandt bounds). They are ready for integer certification, but **not yet certificates**.
- The face factors (§4) are floating-point measurements.

**Question.** Review 20 showed that the covariant floor λ_min(H_ref(U)) is the flat floor up to about 10⁻³·δ², and that D2's locality criterion fails to transfer only because D2's floor certificate is weak. This review asks a constructive question: can D1's floor proof and D2's accretivity proof be *lifted* to every admissible background, with background-uniform constants, using only exact local stencils? The answer is yes at a slower weight rate, and no at D2's rate.

## 1. Summary

1. **Exact structure.**
   - **Each contribution becomes a transported copy.** In the tree-gauge slice, every flat coefficient of D1's curvature reconstruction S (A = S·dA), of T·P and of K = d·T·P becomes, at a background U, the same scalar weight times a norm-≤1 linear map: an orthogonal transport Ad(·), or the vector part of a unit-quaternion product. There is one such map per path or plaquette contribution.
   - **So pre-cancellation sums are uniform envelopes.** The pre-cancellation absolute sums |S|_pre and |K|_pre, and |H|_pre = |K|_preᵀ|K|_pre, dominate the covariant block norms *for every background*. The only exceptions are two face factors, ‖(L_U R)⁻¹‖ and 1/|V_f|, which multiply the face-correction terms.
2. **Pre-cancellation constants** (exact integer stencils from D1's and D2's own builders; folded Perron roots):

   | | flat (D1/D2, post-cancellation) | **covariant, pre-cancellation** |
   |---|---|---|
   | ‖S‖² (floor = 1/‖S‖²) | 104.48 (D1 certified 105) | **193.09** → uniform floor ≥ 1/193 = 0.00518 |
   | D2 conjugation envelope ‖F‖ at t = 65/64 | 0.004823 (D2 certified ≤ 23/4620) | **0.02758** |
   | criterion m − ‖F‖ at t = 65/64 | 0.00475 (D2: 1/220) | **−0.0224: fails** |

3. **At a slower rate the lift closes.** F scales like (t − 1)², so the uniform criterion 1/(193.09·κ²) − κ²·F_pre(t) > 0 holds for
   - t ≤ 201/200 (rate 0.0050 per coarse step) if the face factors satisfy κ ≤ 1.1;
   - t ≤ 257/256 (rate 0.0039) if κ ≤ 1.2.
4. **The face factors are close to 1.** Measured at admissible backgrounds: ‖(L_U R)⁻¹‖ ≤ 1.0012 and 1/|V| ≤ 1.0023 at θ_max ≤ 1/30, and ≤ 1.0018 and ≤ 1.0081 even at θ_max ≈ 0.30. A crude analytic bound is 1 + O(5δ), about 1.2 at δ = 1/30.
5. **Consequence.** Uniform covariant locality follows from D1/D2-type integer certificates plus one analytic face-factor lemma, at weight rate about ln(201/200) instead of ln(65/64). Keeping D2's rate instead requires a sharp covariant floor, at least about 0.0322 against the true value of about 0.0326 (review 20): a near-tight certificate.

## 2. Why pre-cancellation envelopes are background-uniform

Fix a background U in the D1 tree gauge and a tangent variation a (right-trivialized link coordinates).

1. **Covariant curl.** (d_U a)_p = Σ_{i=1..4} ±Ad(g_{p,i}) a_{ℓ_i}, where g_{p,i} is the partial holonomy from the plaquette base point. Each term is the flat term composed with an orthogonal map. Hence each 3 × 3 block of K_U = d_U T_U P is a sum of (flat scalar weight) × (orthogonal map) over its contributing links, and its norm is at most the pre-cancellation sum.
2. **Blocking derivative.** vec(C̄·δV_f) = Σ_P w_P · vec(C̄ V_P · Ad(suffix_P⁻¹) a_ℓ), where C̄V_P is a unit quaternion. So each path contribution is a norm-≤1 map times w_P, and |L_U| ≤ |L|_pre entrywise in block norm. The normalization of B = V/|V| contributes the factor 1/|V_f|.
3. **Right inverse.** T_U = P − R(L_U R)⁻¹L_U P. Here P is the fixed flat projector (identity minus crossing means) and R is the uniform face lift. The correction is uniform on the face and therefore orthogonal to Z, so ‖T_U z‖ ≥ ‖z‖ still holds. Its size is controlled by ‖(L_U R)⁻¹‖·|L_U P|_pre.
4. **Reconstruction.** D1's identity A_e = Σ_p ±(dA)_p (perpendicular swaps along tree paths, then the crossing solve) is a linearized Stokes formula. Covariantly, the variation of a closed-loop holonomy is the sum over a spanning surface of transported curvatures. So S_U has the same scalar weights times orthogonal transports, and the crossing solve brings in the same face factors.
5. **Conclusion.** With κ bounding both face factors:
   - ‖S_U‖² ≤ κ²·‖|S|_pre‖², so H_ref(U) = ‖d_U T_U z‖² ≥ ‖z‖²/(κ²·193.09);
   - the Hermitian-part error of W·H_ref(U)·W⁻¹ is dominated blockwise by κ²·F_pre(t).

   Both are D2's own folded weighted-Schur arguments, now applied to background-independent integer envelopes. Hence Re(W H_ref W⁻¹) ≥ 1/(193.09·κ²) − κ²·F_pre(t), uniformly in U.

## 3. The uniform criterion against the weight rate

F_pre(t) = w₁(t)·F₁ + w₂(t)·F₂, with w_ℓ(t) = (t^ℓ − 1)²/(2t^ℓ) (D2's exact factors). The table gives 1/(193.09κ²) − κ²F_pre(t) for several face-factor bounds κ = 1 + ε. The last column uses the true flat floor instead of 1/193; it is not certified.

| t | F_flat | F_pre | ε = 0 | ε = 0.05 | ε = 0.1 | ε = 0.2 | true floor 0.032644 − F_pre |
|---|---|---|---|---|---|---|---|
| 65/64 (D2) | 0.00482 | 0.02758 | −0.0224 | −0.0257 | −0.0291 | −0.0361 | 0.00506 |
| 101/100 | 0.00199 | 0.01136 | −0.0062 | −0.0078 | −0.0095 | −0.0128 | 0.0213 |
| 129/128 | 0.00122 | 0.00695 | −0.0018 | −0.0030 | −0.0041 | −0.0064 | 0.0257 |
| 151/150 | 0.00089 | 0.00507 | +0.0001 | −0.0009 | −0.0019 | −0.0037 | 0.0276 |
| **201/200** | 0.00050 | 0.00285 | **+0.0023** | **+0.0016** | **+0.0008** | −0.0005 | 0.0298 |
| **257/256** | 0.00030 | 0.00174 | **+0.0034** | **+0.0028** | **+0.0022** | **+0.0011** | 0.0309 |
| 513/512 | 0.00008 | 0.00044 | +0.0047 | +0.0042 | +0.0038 | +0.0030 | 0.0322 |

**Reading.**
- With the measured face factors (ε ≈ 0.003), t = 201/200 gives a uniform accretive floor of about 0.0023 (≈ 1/430).
- With the crude analytic ε = 0.2, t = 257/256 still gives about 0.0011.
- The corresponding weighted covariance bound has the shape ‖C_xy‖ ≲ (1/floor)·‖T_U‖²·t^{−r}: exponential decay at rate ln t per coarse step, uniformly in the background.
- D2's flat rate, ln(65/64), is recovered only with a nearly sharp covariant floor (last column), i.e. the route review 20 described.

## 4. Face factors

| Background (M = 2) | θ_max | ‖(L_U R)⁻¹‖ | 1/min\|V_f\| |
|---|---|---|---|
| flat | 0 | 1 | 1 |
| review 15 step 4 (three colours) | 0.0333 | 1.00123 | 1.00231 |
| review 16 covariant-worst (D3G path) | 0.0333 | 1.00019 | 1.00223 |
| review 16 covariant-worst (random 7) | 0.0333 | 1.00049 | 1.00216 |
| review 20 adversarial (random, smooth) | 0.0333 | ≤ 1.00003 | ≤ 1.00011 |
| review 20 adversarial at θ = 0.1 | 0.1 | 1.00012 | 1.00076 |
| random fields | 0.09–0.30 | ≤ 1.00177 | ≤ 1.00805 |

These are averages over 27 crossing paths of near-identity unit quaternions, so the first-order deviations largely cancel. A rigorous lemma, for example ‖L_U R − I‖ ≤ c·δ from the loop areas between connector and tree paths, is needed; c ≈ 5 suffices for ε ≤ 0.2 at δ = 1/30.

## 5. What to certify (a suggested D3 item)

1. **Pre-cancellation D1.** Rebuild D1's S with cancellation-free accumulation (each swap, crossing difference and connector-path contribution in absolute value). Then certify ‖|S|_pre‖² ≤ 194 with an integer positive weight, exactly as D1 certifies 105.
2. **Pre-cancellation D2.** Rebuild D2's K with cancellation-free accumulation of the connector paths in T·P and of the four plaquette links in K. Form |H|_pre = |K|_preᵀ|K|_pre and certify F_pre(201/200) w ≤ c·w with c ≤ 0.00286 (or at 257/256 with c ≤ 0.00175).
3. **Face lemma.** Prove κ ≤ 1 + ε (‖(L_U R)⁻¹‖ ≤ 1 + ε and |V_f| ≥ 1/(1 + ε)) for admissible backgrounds at δ = 1/30.
4. **Uniform covariant accretivity.** Then Re(W H_ref(U) W⁻¹) ≥ 1/(193.09·(1 + ε)²) − (1 + ε)²·c > 0 for every admissible U, every periodic torus and every centre. It also gives a covariant complex Bloch strip for periodic backgrounds, of width ln t.

Whether the D3 multiscale bookkeeping tolerates the slower rate (about 0.004–0.005 per coarse step instead of 0.0155) is for the proof seat to decide. D2 already flagged polymer entropy as a separate issue. The alternative is the sharp-floor route of review 20, which keeps ln(65/64).

## 6. Limits

- The Perron roots are floating-point power-iteration (Collatz–Wielandt) values on exact integer stencils. They reproduce D1's 105 (104.48) and D2's ≤ 23/4620 (0.004823) on the flat side, but they are not integer certificates.
- The pre-cancellation envelope is a worst case over all transports. Some flat cancellations may survive covariantly (for example where two contributions share a transport), so the true uniform constants are better than these.
- The face factors are measured, not proved.
- The tree-gauge slice and the D1 reconstruction paths are taken as given. A different reconstruction (for example path-averaged, as in VOL14-C) could lower ‖|S|_pre‖.

## 7. Reproduction

Scripts are stored in the project as `reviews/21-*.py`.

| Script | What it does |
|---|---|
| `21-cov_env.py` | rebuilds D1's S and D2's K from the repository checkers with signed and cancellation-free accumulation; folded Perron roots; criterion against rate and face factor |
| `21-face_factors.py` | ‖(L_U R)⁻¹‖ and 1/\|V_f\| at admissible backgrounds (uses the review 15/16 modules, `YM_MC=2`) |
| `21-results.json` | all numbers above |
