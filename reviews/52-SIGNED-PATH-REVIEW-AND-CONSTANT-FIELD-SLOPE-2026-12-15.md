# Review 52 — Commit 55b01ab verified; the stationarity structure of H_aug; constant fields force C ≳ 10.3

**Provenance:** written by Claude (AI) on 15 December 2026 at the user's request. This is AI verification, not human review.
- **Part A** uses exact rational and integer arithmetic.
- **Part B** is leading-order floating-point numerics on exact flat operators. It is evidence, not a certificate.

**Scope.** Commit [55b01ab](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/commit/55b01ab8847fda0144ed1f2db9ec068b51a9497c) on the PR #247 branch, together with its parents b4ea7b8 (direct reconstruction and signed face bound) and 5b614fe (face census checker). The commit itself is a 20-line note. Its verifier (SHA-256 c511597d…) was "supplied in conversation" and **is not in the repository**, so every census quantity below was rebuilt from the VOL14-C path definition. That definition is fixed by the repo's `tests/cipc155_uniform_offblock.rs`.

## Summary

1. **Every claim in the restricted-domain chain reproduces exactly.** That covers the census, both signed coefficients, the face bounds, κ(δ), and the floor 0.50979 at δ = 1/150000. The exact half-floor threshold is δ* = 6.80×10⁻⁶, which is 4,902× short of 1/30.
2. **Most of the progress came from removing the lift factor, as you said.** Removing the lift amplification widened the domain ×290. The signed face multiplier and signed Wilson bounds added ×4.2, and the new signed-path envelope ×1.25.
3. **95% of the remaining analytic slope comes from bounding the multiplier term by its size alone.** The leading slope is 194(18 + 54Q₀) = 194(18 + 361) ≈ 73,500, and the 361 is the multiplier bound.
4. **Two exact identities hold at constrained stationary points** (§B1). First, the split of H_aug into a Wilson part and a multiplier part depends on the second-order chart; only their sum is intrinsic. Second, a gauge Ward identity: Hess L annihilates gauge directions that vanish at block centres. H_ref does not.
5. **At leading order in δ, constant field strength forces λ = 0,** so the multiplier term vanishes identically. Its magnetic-moment slope against H_ref is computed exactly in infinite volume: 5.23 for one plane and **10.31 for all six planes**. So **no background-uniform C can be below about 10.3.** Review 17's 3.5 came from a staggered fixture and is not the worst case.
6. **Where the multiplier is active, it cancels 30–40% of the magnetic slope.** For staggered fields, the magnetic term alone gives 5.6–7.8 and the multiplier alone 3.7–5.1, but jointly they give 3.7–5.4, below the constant-field value. The leading-order combined slope, 3.7, matches review 17's 3.46 at the staggered D3F fixture.
7. **Consequence for YM4-27S.** The target C ≤ 15, needed for floor ½ at δ = 1/30, is compatible with C ≥ 10.3, but with only about 1.45× margin. Closing it needs a near-sharp bound on the pure Wilson magnetic term at smooth fields, where stationarity offers no cancellation. Smooth fields are a flat, translation-invariant problem with an exactly local symbol (§B4), which makes them the natural place for a finite certificate.

## Part A — Independent verification of the 55b01ab chain

### A1. Path census (`52-census52.py`)

The path family: offsets z ∈ {−1,0,1}⁴, all orderings of z's steps, three +μ steps, then a reversed ordering. Weights are 1/(81(|z|₁!)²), with denominator 46656.

The per-face signed commutator coefficient γ(e,e′) is the sum of w·s·s′ over occurrence pairs with e before e′, minus the reverse order. These are summed per face before taking absolute values, then folded by link type. The tree-loop costs A_e use the face-local gauge (source tree, target tree and central crossing edge) and the constructive commute-and-cancel filling rule of D3M.

| Quantity | Claimed | Independent |
|---|---|---|
| Paths | 41,892 (10,473 per direction) | 41,892 |
| Nonzero signed pairs per direction | 17,469 | 17,469 |
| max A_e by direction | 3, 5, 7, 9 | 3, 5, 7, 9 |
| max A_P | 21 | 21 |
| Unsigned Q (CIPC155) | 685/81 | 685/81 |
| **Signed Q₀** | **541/81** | **541/81** |
| **Remainder Q₁** | **79366/81** | **79366/81** |

### A2. Face counts and the floor (`52-chain52.py`)

- **Face counts:** 54 paired plaquettes and 54 boundary incidences per face, with target tree-area sums 36, 54, 72, 90. Hence ‖R_f*∇S‖ ≤ 54δ + 180δ².
- **κ(δ):** κ(δ) = 1/(1 − 7225δ²/72), which equals D3M's constant (15/2 + 20/3)²/2 = 7225/72; κ(1/30) = 2592/2303.
- **The floor:** E(1/150000) = 0.490209 < 0.49021, so the floor is above 0.50979.

| Step | Half-floor δ* | Gain | Gap to 1/30 |
|---|---:|---:|---:|
| Original (review 51) | 4.48×10⁻⁹ | — | 7.4×10⁶ |
| Direct reconstruction (lift factor removed) | 1.30×10⁻⁶ | ×290 | 25,654 |
| + signed face multiplier and signed Wilson term | 5.43×10⁻⁶ | ×4.2 | 6,139 |
| + signed path envelope (55b01ab) | 6.80×10⁻⁶ | ×1.25 | 4,902 |

### A3. Analytic audit

Each step was checked by hand:

1. **Path second derivative.** For a path with right-exponential variations, P(t) = P·Πexp(t v_k). This gives P″ = P(−|Σv|² + 2Σ_{i<j} v_i×v_j) exactly. ✓
2. **Scalar term.** It enters through Im(C*P) with ‖C*P − 1‖ ≤ 42δ: the cap of angle 21δ is convex, so C lies in it too. It contributes 42δ·n·Σ|a|². ✓
3. **Transport error.** ‖Ad(R) − I‖ ≤ 2A_Pδ, so each cross product moves by at most 4A_Pδ|a_i||a_j|. The C*P − 1 factor adds 42δ. Folding the pairs with 2Σ_{i<j}xy ≤ (n−1)Σx² gives the per-path remainder δ[42n + (4A_P + 42)(n − 1)]. ✓
4. **Face-local gauges.** Each face is conjugated separately and the norms are invariant, so this is legitimate. The local gauge is the D1 gauge times a gauge constant on the target block. ✓
5. **Wilson term.** −Re q″ = Re(q)|v|² − Re(q v′) and |Re(q v′)| ≤ sin δ·|v′|. That gives (1 − δ²/2)‖d_U a‖² − 18δ‖a‖²: 3δ per plaquette with 6 plaquettes per link. ✓
6. **Multiplier.** ‖λ_f‖ ≤ κ‖R_f*∇S‖, and DF·R is face-block-diagonal because paths stay inside their two blocks. ✓
7. **Inherited without re-derivation:** D3L's ‖S_pre‖² ≤ 194 envelope and D3M's κ, both AI-authored and pending review. At nonstationary fields the result covers only the gradient-attributed form, as the note says.

**Verdict:** correct as a conditional, restricted-domain statement. Remaining caveats: the verifier is not in the repository, and D3L and D3M are inherited.

## Part B — The structural question

### B1. Exact identities at a constrained stationary point (L = S − λ·F, ∇L = 0)

**(a) Chart freedom.** For any symmetric bilinear link-valued map Y[a,a]:

  H_aug[a,a] = (H_W[a,a] + ∇S·Y[a,a]) − Σ_f λ_f·(D²F_f[a,a] + DF_f Y[a,a]),

because ∇S·Y = λ·DF Y. So "Wilson part" and "multiplier part" depend on the chart. Bounding them separately wastes whatever a better choice of Y would cancel.

**(b) Gauge Ward identity.** L is invariant under gauge transformations that are trivial at block centres, since F_f only sees the centres. Differentiating twice at a stationary point gives Hess L[d_Uω, b] = 0 for all b and all ω with ω(centres) = 0. By contrast, H_ref[d_Uω, b] = ⟨d_U d_U ω, d_U b⟩ involves [F, ω] and is O(δ). Near-gauge directions are where H_aug and H_ref differ structurally. (Exact derivation; not checked numerically here.)

**(c) Leading order.** H_aug − H_ref = Δ₁ + O(δ²), with

  Δ₁[a] = ⟨f, a∧a⟩ − ⟨λ, (a∧a)_B⟩,  where (a∧a)_p = 2Σ_{i<j} v_i×v_j.

Stationarity reads dᵀf = Bᵀλ. **For harmonic backgrounds, dᵀf = 0, which includes constant field strength. There λ = 0, the multiplier term vanishes, and Δ₁ is the pure Wilson magnetic moment.** Such backgrounds are genuine leading-order constrained minimizers, because the problem is convex.

**Validation.** The decomposition H_W[x] = Σ_p[Re q_p|v_p|² + Im q_p·v′_p] matches the project's exact Wilson Hessian (`15-bgH.py`) to 3×10⁻¹⁶ at a random non-Abelian background.

### B2. Constant fields: no multiplier, slope ≥ 10.3

The relative slope here is the extreme generalized eigenvalue of Δ₁ against H₀ on the constrained tangent range(TP), divided by the plaquette angle. H₀ is computed exactly: its flat floor is 0.032644, matching review 20.

| Constant field | Mc = 2 torus | Mc = 3 torus | **Infinite volume** |
|---|---:|---:|---:|
| One plane (Abelian) | 4.74 | 5.07 | **5.23** |
| All six planes, aligned (Abelian) | 9.17 | 10.09 | **10.31** |
| Self-dual Abelian pattern | 8.13 | — | — |
| Instanton-like, f = η^a_{μν}e_a | 7.06 | — | — |
| Anti-self-dual, η̄ | 7.06 | — | — |
| Random colour per plane (3 samples) | 7.8–8.1 | — | — |

**How the infinite-volume values were obtained.** The block-row couplings of H₀ and of the magnetic form are exactly zero beyond ℓ¹ = 2 blocks, the same 33 offsets as D3F. All 33 are distinct modulo 3, so the Mc = 3 rows give the exact infinite-volume symbol: a 240×240 trigonometric polynomial in the coarse momentum k. The supremum comes from an 8⁴ k-grid plus local refinement. The aligned all-plane maximum sits at k ≈ (0.61, 1.32, 1.65, 0.22)π.

**Readings:**
- At δ = 1/30 the worst constant field gives a leading-order floor of about 1 − 10.31/30 ≈ 0.66.
- Floor ½ at 1/30 is therefore plausible, but **any uniform proof needs C ≤ 15 against a true value of at least 10.3.**
- The non-Abelian patterns tried were all below the aligned Abelian one, at Mc = 2 only.

### B3. Staggered fields: where the multiplier works

**Method.** The background is the exact leading-order constrained minimizer for staggered coarse data, Abelian with direction n = e₃, on the Mc = 2 torus. Its stationarity residual is 10⁻¹⁴, and λ is the face right inverse. Slopes are per unit plaquette angle, against H₀.

| Coarse data | Magnetic alone | Multiplier alone | **Combined** | max\|λ\|/max\|f\| |
|---|---:|---:|---:|---:|
| c_{X,0} = (−1)^{X₁} | 5.64 | 3.74 | **3.68** | 18 |
| c_{X,0} = (−1)^{X₁}, c_{X,2} = (−1)^{X₃} | 6.07 | 4.15 | **3.78** | 18 |
| c_{X,m} = (−1)^{X_{m+1}} (all directions) | 7.83 | 5.12 | **5.44** | 18 |

**Readings:**
- Bounded separately, the two terms would give 9.4–13.0. Jointly they give 3.7–5.4.
- The first row reproduces review 17's measured D3F slope of 3.46 at leading order.
- The analytic bound ‖λ‖ ≤ 54δκ is three times the actual 18δ.
- The combined slopes at non-harmonic fields stay below the harmonic (constant-field) value.

### B4. What this means for closing YM4-27S

**Where the bound loses.** Three factors account for the gap between the analytic slope (~73,000) and the sharp leading-order value (≥ 10.3):
- **Reconstruction:** 194κ² is used where the sharp constant is 1/0.032644 = 30.6, a factor of 6.3.
- **Wilson magnetic term:** the bound 18δ‖a‖², converted to H_ref units, overshoots the sharp 10.3 by about 50×. The worst magnetic modes are not the lowest modes of H₀.
- **Multiplier:** bounded by its size alone, it is overcounted by more than 1,000×, and in reality it partly cancels the magnetic term.

**The structural point.** The worst backgrounds are smooth fields, and there stationarity makes the multiplier vanish. So the joint Wilson–multiplier cancellation you asked about is real and worth 30–40%, but it is not where the uniform constant is decided. The decisive estimate is a **relative form bound for the Wilson magnetic moment against H_ref on the block-constrained space**.

**Suggested route (a proposal, not a proof):**
1. **L1, the harmonic part: a finite certificate.** For constant fields, Δ₁ and H₀ are translation-invariant with an exactly local symbol (33 offsets, 240×240). Certifying sup_k λ_max(H₀(k)^{−1/2}M_n(k)H₀(k)^{−1/2}) ≤ C_h for all field patterns would take interval arithmetic over k-boxes; the patterns can be reduced by linearity in f and by symmetry. Expect C_h ≈ 10.3. Slowly varying harmonic fields would then follow by an IMS-type partition of unity, at a cost controlled by field gradients.
2. **L2, the source part.** Split f = f_h + f_s, with f_s the part that generates λ. Bound the magnetic and multiplier terms of f_s jointly using the gradient-attributed square shares already in the D3O/P/Q machinery, which are local and finite. The numbers in §B3 suggest a joint slope well below C_h. The split must be done in norms compatible with the ∞-norm angle bound; that is still open.
3. **L3, the remainders.** The O(δ²) terms and the covariant corrections H_ref(U) − H₀, which the A_e machinery of 55b01ab already controls at O(δ).

**Margin.** With C_h ≈ 10.3 the floor at δ = 1/30 is about 0.66 at leading order, so floor ½ leaves room for C ≈ 15. The 2/5 floor targeted by CIPC155 leaves more (C ≈ 18).

**Limits:**
- Part B is leading order in δ with flat transport.
- The staggered and non-Abelian patterns are on the Mc = 2 torus only; only the Abelian constant fields are done in infinite volume.
- Nothing here is a certificate, a uniform proof, or a statement about the continuum.

## Files

| File | Purpose |
|---|---|
| `52-census52.py` | Independent path census: Q, Q₀, Q₁, A_e, A_P, signed pairs |
| `52-chain52.py` | Face counts, κ(δ), E(δ), threshold, slope breakdown |
| `52-const_field.py` | Constant-field magnetic slopes at Mc = 2 (Abelian patterns) |
| `52-const_nonabelian.py` | 3-colour constant fields at Mc = 2 (instanton-like, random colours) |
| `52-bloch_const.py` | Mc = 3 Bloch decomposition and the exact infinite-volume symbol |
| `52-stagger_field.py` | Leading-order staggered minimizers: magnetic, multiplier and combined slopes |
| `52-check_decomp.py` | H_W = cosine/curl + magnetic decomposition against `15-bgH.py` |
| `52-results.json` | Key numbers |

The Part B scripts import the project's `reviews/15-bgH.py`, saved as `bgH.py`, unchanged. `52-stagger_field.py` imports `paths` and `occurrences` from `52-census52.py`, saved as `census52.py`.
