# VOL14-D3L — background-uniform covariant locality from pre-cancellation envelopes

**Status:** AI-authored derivation (Claude, reviews 20–21) with an exact integer checker. Local replay PASS, and the plain run and the `-O` run are byte-identical. Hosted replay is by this PR's workflow. Independent mathematical review is pending.

**Scope:**
- b = 3 tree gauge;
- the covariant reference operator H_ref(U) = (T_U P)ᵀ d_Uᵀ d_U (T_U P) on Z;
- every background U in the D1 tree-gauge slice.

The result is **conditional on one face-factor bound κ** (§4), which is OPEN. There is no physical mass gap and no continuum statement.

## 1. Statement

Let κ ≥ 1 bound all three face factors at U:
- ‖(L_U R)⁻¹‖ for the right inverse in T_U;
- the inverse of the transported crossing-weight sum in the D1 crossing solve;
- 1/|V_f| for the blocking normalization.

For every periodic torus compatible with b = 3, every centre block y, the weight W = t^dist(·,y) and every z ∈ Z:

  Re⟨z, W H_ref(U) W⁻¹ z⟩ ≥ (1/(194 κ²) − κ² c(t)) ‖z‖²,

with c(201/200) = 29/10000 and c(257/256) = 9/5000. In particular:
- at κ = 1 and t = 201/200 the floor is ≥ 2187/970000 (about 1/444);
- κ ≤ 23/20 suffices at t = 201/200;
- κ ≤ 13/10 suffices at t = 257/256.

The weighted inverse is then bounded by the reciprocal floor, which gives covariance decay at rate ln t per coarse step, uniformly in the background.

## 2. Why the envelopes are background-uniform

Each statement below holds in the tree-gauge slice with right-trivialized link variations.

1. **Covariant curl.** (d_U a)_p = Σ_{i=1..4} ±Ad(g_{p,i}) a_{ℓ_i}, where g_{p,i} are partial plaquette holonomies. Each term is the flat term composed with an orthogonal map.
2. **Blocking derivative.** vec(C̄ δV_f) = Σ_P w_P vec(C̄V_P · Ad(suffix_P⁻¹) a_{ℓ_P}). Here C̄V_P is a unit quaternion, so each path contributes w_P times a map of norm ≤ 1. Normalizing V_f/|V_f| contributes 1/|V_f|.
3. **Right inverse.** T_U = P − R(L_U R)⁻¹L_U P, with P the fixed flat projector (identity minus crossing means). The correction is uniform on a face, hence orthogonal to Z, so ‖T_U z‖ ≥ ‖z‖.
4. **Reconstruction.** D1's identity A = S·dA is a linearized Stokes formula: a closed-loop holonomy variation is a sum of transported plaquette curvatures over a spanning surface. Covariantly S_U therefore has D1's scalar weights times orthogonal maps, with the crossing solve inverting a transported weight sum (a face factor).

So every 3 × 3 block norm of S_U, T_U P, K_U = d_U T_U P and H_ref(U) is bounded by κ (or κ²) times the **cancellation-free absolute sum** of the flat contributions. D1's and D2's folded weighted-Schur arguments then apply to these background-independent integer envelopes:
- H_ref(U) ≥ 1/(κ²‖|S|_pre‖²), because ‖T_U z‖² ≤ ‖S_U‖²‖d_U T_U z‖² and ‖T_U z‖ ≥ ‖z‖;
- the Hermitian-part error of W H_ref W⁻¹ is dominated by κ²·F_pre(t).

## 3. What the checker verifies (integers only)

`tests/ym4_vol14d3l_covariant_locality.py` rebuilds D1's S and D2's K, once with signed accumulation and once without cancellation.

| Check | Result |
|---|---|
| flat S reproduces D1 | weighted sequence 291, 118, 109, 107, 106, **105**, 105, 105 |
| ‖\|S\|_pre‖² by integer positive weight | **≤ 194** (float Perron value 193.09) |
| flat H reproduces D2 | 525780 integer entries; F(65/64) ≤ 23/4620 |
| pre-cancellation H | 33 offsets, ℓ¹ range 2, 1077036 entries |
| F_pre at D2's t = 65/64 against 1/194 | **REJECTED** by this sufficient test (float value 0.0276) |
| F_pre(201/200) | **≤ 29/10000** |
| F_pre(257/256) | **≤ 9/5000** |
| floor at κ = 1, t = 201/200 | 1/194 − 29/10000 = **2187/970000** |
| κ thresholds | 194·κ⁴·c < 1 holds for κ = 23/20 (t = 201/200) and κ = 13/10 (t = 257/256), and fails for κ = 6/5 at t = 201/200 |

## 4. The open face factor

Floating-point measurements (review 21, M = 2):
- ‖(L_U R)⁻¹‖ ≤ 1.0012 and 1/|V_f| ≤ 1.0023 at θ_max ≤ 1/30;
- ‖(L_U R)⁻¹‖ ≤ 1.0018 and 1/|V_f| ≤ 1.0081 at θ_max ≈ 0.30.

Each factor is an average of 27 path contributions, each a near-identity unit-quaternion map. A crude triangle-inequality bound on loop areas is too weak at δ = 1/30, because it ignores the averaging. A rigorous lemma κ ≤ 1 + O(δ) with an explicit constant, small enough to give κ ≤ 23/20 (or 13/10 at the slower rate), is the remaining input.

## 5. Relation to D2's rate

This sufficient test cannot reach D2's flat rate ln(65/64): there, the cancellation-free envelope (0.0276) exceeds the cancellation-free floor (1/194). Review 20 shows the true covariant floor is the flat floor 0.032644 up to O(10⁻³·δ²). With that floor certified, 0.032644 − 0.0276 ≈ 0.0051 > 1/220. The alternative route keeps ln(65/64) but needs a near-sharp certified covariant floor.

[Integer checker](../../tests/ym4_vol14d3l_covariant_locality.py) · [frozen receipt](YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.hbp) · [expectations](EXPECTED-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.hbp) · [review 20](../../reviews/20-COVARIANT-FLOOR-IS-FLAT-TO-SECOND-ORDER-2026-11-29.md) · [review 21](../../reviews/21-UNIFORM-COVARIANT-LOCALITY-FROM-PRE-CANCELLATION-ENVELOPES-2026-11-29.md) · [D1 note](NOTE-YM4-VOL14D1-TREE-GAUGE-20261124.md) · [D2 note](NOTE-YM4-VOL14D2-WEIGHTED-LOCALITY-20261125.md). Still OPEN: the face-factor lemma, a sharp covariant floor, the downstream multiscale use of the slower rate, and all continuum gates.
