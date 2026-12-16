# Review 53 — The harmonic magnetic slope: exact symbol, all-momentum map, colour patterns, an exact lower bound, and the route to the upper certificate

**Provenance:** written by Claude (AI) on 16 December 2026 at the user's request. It follows review 52's finding that at constant (harmonic) field strength the multiplier vanishes at leading order. This is AI verification, not human review.
- **Exact:** the symbol data (§2) and the lower bound C_h ≥ 10.310612 (§5), which is checked in the repository by an integer-only verifier.
- **Numerical evidence, not a certificate:** the momentum and colour maps (§3–4).
- **Not done:** the upper certificate (§6).
- **Correction (16 Dec, after review):** §6 first said a momentum-box certificate would need about 2.5×10¹⁹ boxes and was infeasible. That estimate was wrong; see §6.

## 1. The target

At leading order in δ, constant field strength f = (f_p) over the six planes (|f_p| ≤ 1 per unit plaquette angle) gives H_aug − H_ref = δ·M_f, with λ = 0. The background-uniform harmonic coefficient is

  C_h = sup over coarse momenta k and |f_p| ≤ 1 of λ_max( H₀(k)^{−½} M_f(k) H₀(k)^{−½} ),

and the acceptance inequality is −C_h H₀(k) ⪯ M_f(k) ⪯ C_h H₀(k) for every k and f.

**Exact reductions used:**
- **Linearity in f:** λ_max is convex in f, so the supremum over |f_p| ≤ 1 is attained with every |f_p| = 1. For aligned Abelian fields f_p = σ_p e₃ it is attained at the vertices σ ∈ {±1}⁶, which are 64 patterns.
- **One side suffices:** M_{−f} = −M_f and the permitted set is symmetric under f → −f, so the lower inequality for f is the upper one for −f. Also (σ, −k) and (−σ, k) have the same spectrum (H₀(−k) = conj H₀(k), M(−k) = −conj M(k)), so the 64 aligned sign patterns form 32 classes {σ, −σ}.
- **Colour structure:** with M_p(k) the six Hermitian charged plane forms and W_p = H₀^{−½} M_p H₀^{−½}, a general colour pattern gives the whitened operator Σ_p (f_p·iA) ⊗ W_p(k). Here (iA_c)_{de} = i ε_{cde} are the spin-1 matrices, with eigenvalues 0 and ±1. Aligned patterns are the case f_p = σ_p e₃.

## 2. Exact integer symbol (`53-symbol_exact.py`; its output `symbol_exact.npz` is pinned by hash in the inventory)

**Construction, entirely in integers:**
- L is built from the path census, as Lint/46656.
- P, T = P − R L P, and the rational basis Q (inner links; face differences e_j − e₂₇) are scaled by S = 27·46656.
- G = TQ, H₀ = (KG)ᵀ(KG), and the plane forms Gᵀ Ω_p G are taken as block-0 rows on the Mc = 3 torus.

**Checks:**
- L and T agree with the project's floating-point operators to 2.5×10⁻¹⁶.
- LR = I exactly at the flat field.
- All couplings beyond ℓ¹ = 2 blocks are exactly zero, so the 33 offsets give the exact infinite-volume symbol.
- H₀(−X) = H₀(X)ᵀ and Ω(−X) = −Ω(X)ᵀ exactly.
- The largest entry is 2.2×10¹³, comfortably inside int64.
- The floating-point evaluation reproduces the flat floor 0.032644 and review 52's 10.3106.

## 3. Lane A — every aligned sign pattern, every momentum (numerical)

**Method:**
- A 10⁴ momentum grid (5,008 points after k → −k), with all 64 patterns at each point.
- Nelder–Mead refinement of the 36 patterns whose grid maximum lies within 1.3 of the top.
- Refinement of F(k) = max over patterns from its grid local maxima.

**Results:**

| Rank | Sign class σ (planes 01,02,03,12,13,23), up to global sign | Refined maximum | at k/π |
|---|---|---:|---|
| 1 | ++++++ (all equal) | **10.31061** | (0.6068, 1.3152, 1.6457, 0.2152) |
| 2 | +++++− | 10.30645 | (0.6059, 1.3166, 0.2201, 1.6526) |
| 3 | +++−−+ | 10.18808 | (0.5994, 0.2368, 1.3481, 1.6454) |
| 4 | +++−++ | 10.18482 | (0.6016, 1.6614, 1.3454, 0.2220) |
| 5 | ++++−− | 10.13840 | (0.5976, 1.6702, 0.2308, 1.3588) |
| 6 | +++−−− | 10.12682 | (0.5970, 0.2397, 1.6673, 1.3583) |
| 7–10 | +−+−++, ++−+−−, +−−−−−, +−−−−+ | 9.99–10.03 | |

- Ranks 2–6 are the top basin moved by the five nontrivial permutations of axes 1, 2, 3 (axis 0 fixed). The permuted k* lies within 0.044π of each maximizer, and the permuted signs match every row. For example, swapping axes 2 and 3 exchanges planes 02 ↔ 03 and 12 ↔ 13 and reverses the orientation of plane 23, which turns ++++++ into +++++−. The coordinate-ordered tree breaks the permutation symmetry, by at most 1.8% here.
- 18 of the 32 classes were refined one by one; the lowest refined class maximum was 9.61. The other classes are covered by refining F(k) = max over all patterns, which has only three local maxima on the 10⁴ grid. All three converge to ranks 1–3.
- **The global numerical supremum is 10.31061**, at the all-equal-sign class. Every refinement route converges to it.
- Grid-to-refined gains reached +0.86 for some patterns (basin jumps). That is why F(k) was refined directly.
- **Caveat:** this is numerical. Patterns whose grid maximum was more than 1.3 below the top were covered only through F(k).

## 4. Lane B — general colour patterns (numerical, with exact structure)

1. **Optimization.** Alternating ascent over six unit colour vectors and the top eigenvector, from 10 starts (aligned and random), at the two top momenta. Both converge to aligned patterns: 10.3106 at k* (++++++) and 10.3015 at the rank-2 basin (+++++−). No non-aligned pattern exceeded the aligned value.
2. **The per-plane relaxation bounds every colour pattern.** Let C_split(k) = min over Y_p ⪰ ±W_p(k) of λ_max(Σ_p Y_p), which equals max over Z ⪰ 0, tr Z = 1, of Σ_p ‖Z^{½} W_p Z^{½}‖₁.
   - **Why it covers every pattern:** if Y_p ⪰ ±W_p, then I₃⊗Y_p ⪰ (f_p·iA)⊗W_p, because a unit f_p·iA is unitarily diag(1, −1, 0).
   - **Why it is colour-blind:** W_p(−k) = −conj W_p(k), so Y_p(−k) := conj Y_p(k) is feasible at −k. Then I₃⊗Y_p is the symbol of a real, translation-invariant, colour-blind operator.
   - **At k*:** C_split(k*) ≤ **10.369**, from an explicit feasible Y. So at k* no colour pattern exceeds 10.369, 0.6% above the aligned value there.
   - The crude choice Y_p = |W_p| gives only 17.21.
   - Across 136 momenta the bound stays at or below 10.402 (§4a).
3. **The per-plane lemma (exact).** Split H₀ = Σ_p H_p by plaquette plane, which is exact since H₀ = (KG)ᵀ(KG). Suppose colour-blind, translation-invariant corrections Δ_p with Σ_p Δ_p = 0 satisfy C·H_p + Δ_p ⪰ ±M_p for each plane. Then −C·H₀ ⪯ M_f ⪯ C·H₀ for **every** colour pattern with |f_p| ≤ 1.
   - *Proof:* rotate each plane's colour vector to e₃ separately. The colour-blind parts are invariant, and the spin-1 eigenvalues 0, ±1 reduce each plane to its two signs.
   - A real-space proof of plane p's inequality may also use corrections inside plane p's pieces that rotate with plane p's colour, provided they telescope within plane p.
   - So a per-plane certificate settles Lane B automatically. Item 2 puts the price at about 0.06 at k* and at most about 0.09 over the momenta sampled.
4. **Design constraint from review 44.** At the D3F fixtures, colour-blind real corrections stalled, and closing the square pieces needed a charged correction i·D_s that is odd under flux reversal.
   - Under general colour patterns, a flux-odd correction must rotate with **its own plane's** colour and telescope **within that plane**. A flux-odd correction shared across planes would break item 3.
   - Item 2 shows that at constant field, flux-independent per-plane corrections suffice pointwise. They should be tried first.
5. **A cheap rigorous fallback:** general colour supremum ≤ 2 × aligned supremum.
   - *Proof:* write the operator as Σ_c iA_c ⊗ X_c with X_c = Σ_p f_p^c W_p and ‖X_c‖ ≤ C_aligned. For ψ = Σ_d e_d⊗ψ_d, the c-th term is at most ‖X_c‖(‖ψ_d‖² + ‖ψ_e‖²) for {c, d, e} = {1, 2, 3}, and Σ_c(1 − ‖ψ_c‖²) = 2.
   - This is too weak for the budget (2 × 10.31 > 15), which is why item 3 matters.

### 4a. Per-plane gap across momenta

**Momenta:** 136 in all: the 36 refined maxima from Lane A plus 100 uniformly random ones. **Method:** 150 Frank–Wolfe iterations per momentum, giving a feasible primal and so an upper bound, in floating point.

| Set | Max aligned value | Max per-plane upper bound | Upper/aligned |
|---|---:|---:|---|
| 36 refined maxima | 10.3106 | **10.402** at k = (0.5405, 1.3095, 1.4705, 0.1854)π, where the aligned value is 10.257 | up − aligned ≤ 0.42 |
| 100 random | 10.065 | 10.243 | 1.006–1.126, median 1.044 |
| At k* | 10.3106 | 10.396 (10.369 with more iterations) | 1.008 |

- **Over every momentum sampled, the colour-blind per-plane relaxation, which covers all colour patterns, stays at or below 10.402.** That is 0.09 above the aligned supremum.
- The largest ratio, 1.126, occurs where the aligned value is only 8.38, far from the supremum.
- The 150-iteration bounds are loose by about 0.03 (10.396 against 10.369 at k*), so the true pointwise supremum of C_split is probably about 10.37–10.40.
- These values are floating point and not certified.

## 5. Exact lower bound — in-tree, integer-only (`tests/ai_review53_harmonic_lower_bound.py`)

**What the checker does**, in exact integers, from the path definition alone, without numpy, the symbol data or bgH:
- builds L and checks LR = I;
- checks that the witness h (244 Gaussian-integer link values on block 0) lies in Z: tree-zero, faces summing to zero, supported in block 0;
- forms g = 46656·h − R(L h);
- sums the Bloch wave over every block shift that reaches the plaquette neighbourhood of supp g; it finds exactly 33, with no range assumption;
- uses Pythagorean momentum tan(k_j/2) = 5404/3839, −6785/3664, −1123/1805, 494/1405, i.e. k ≈ (0.60678, −0.68478, −0.35431, 0.21524)π;
- evaluates ⟨Kg, Kb⟩ and ⟨g, A_σ b⟩ with σ = all −1.

**Result:**
- Both imaginary parts vanish exactly and the curl energy is positive.
- **R = 10.3106124011…** (an 83-digit over 82-digit fraction), so **C_h ≥ 10.310612** is certified.
- Runtime is 0.5 s; there is a frozen receipt and a workflow.

**Cross-check:** the same witness evaluated through the out-of-tree symbol data (`symbol_exact.npz` with Fraction arithmetic) gives the **identical** fraction. Two independent constructions agree exactly: sparse matrices on the Mc = 3 torus via bgH, and a pure-integer stencil on the infinite lattice. The earlier out-of-tree run (`53-cert_lower.py`) at a nearby rational momentum gave 10.3106125006, which is consistent.

**Meaning.**
- For any background-uniform relative bound H_aug ⪰ (1 − Cδ)H_ref at leading order, C ≥ 10.31. Bloch waves at k are limits of ℓ² wave packets on large tori.
- With the floor ½ at δ = 1/30, 15 − 10.31 = 4.69 is left for everything else; with 2/5, 7.69 is left.

## 6. Routes to the upper certificate

**Momentum boxes: costly, not ruled out (corrected).** The first version said about 2.5×10¹⁹ boxes. That was wrong for two reasons:
- It used the unwhitened matrix C H₀ − M. Its smallest eigenvalue (0.138 at k*) is small because H₀ is poorly conditioned, not because the bound is tight.
- It applied that worst margin across the whole torus.

Redone with a fixed congruence H₀(k₀)^{−½} on each box (`53-recheck_box.py`; first-order, floating point, C = 11):

| Momentum | Whitened margin | Box half-width |
|---|---:|---:|
| k* | 0.689 | 5.5×10⁻³ |
| Four random momenta | 1.9–4.0 | 1.3–3.5×10⁻² |

- That is roughly 10⁸–10⁹ first-order boxes.
- Second-order bounds and the k → −k and axis symmetries would cut this further.
- Each box still needs a rigorous positive-semidefinite check of a 240×240 matrix, so the route is costly but feasible in principle.
- A trigonometric matrix sum of squares (Gram form) in momentum space is another option.

**A real-space sum of squares fits the project's existing machinery best** (D2S signed squares; D3K and D3O square pieces with corrections and exact integer Cholesky):
- Write C·H₀ − M_σ as a sum of translated local pieces C·S_p ± Mag_p plus corrections that telescope to zero, organized per plane as in §4.3.
- Prove each piece positive semidefinite in exact integers.
- By §4.3, such a certificate covers every colour pattern at once.
- The flat, translation-invariant setting needs one piece family per plane, not per background, which is simpler than D3O/P/Q.

**Expected cost.**
- Pointwise, per-plane splitting costs about 0.06 at k* and at most about 0.09 at the sampled momenta (≤ 10.402). Finite-range corrections will cost more, and a target of **C_h ≤ 11** leaves about 0.6 for that.
- Corrections are unavoidable: review 44 found that the magnetic term lies in the kernel of each square's own curl.

## 7. Coercivity budget at δ = 1/30 (illustrative)

| Item | Value |
|---|---|
| Certified lower bound on C_h | 10.310612 |
| Numerical supremum (aligned, all momenta) | 10.31061 |
| Per-plane relaxation at k* (covers all colour patterns) | ≤ 10.369 |
| Per-plane relaxation, worst of 136 momenta | ≤ 10.402 |
| Target certified C_h | 11 |
| Leading-order floor at C = 11 | 1 − 11/30 = 0.6333 |
| Room above ½ for nonlinear and non-harmonic terms | 0.1333 |
| Room above 2/5 | 0.2333 |

The non-harmonic part, where the multiplier is active, showed combined slopes of 3.7–5.4 in review 52. Lane C (the joint Wilson–multiplier bound at non-harmonic backgrounds), lane D (the nonlinear remainder) and the decomposition f = f_h + f_s, which must preserve the pointwise curvature budget, are not addressed here.

## 8. Repository

Branch `ai/reviews-52-53-harmonic-slope`, stacked on PR #247's branch (base 55b01ab):

| Item | Files |
|---|---|
| Review 52 verifier (closes the 55b01ab reproducibility gap) | `tests/ai_review52_signed_path_census.py`, receipt, workflow |
| Review 53 checker | `tests/ai_review53_harmonic_lower_bound.py`, receipt, workflow |
| Notes | Reviews 52 and 53, with source inventories |

**No-float gate:** both checkers pass `scripts/no_float_gate.py`.
- The base 55b01ab already fails the gate on four files from earlier commits on that branch: `tests/wilson_heatbath_moments.py`, `tests/wilson_joint_six_class.py`, `tests/wilson_radius1_local_tensor.py` and `tests/ym4_relative_curvature_budget.py`, which use `fractions` or true division. The count goes from 287 code files with 4 failures to 289 with 4.
- Those four need converting or listing before PR #247 can pass the `no_float` workflow.

The floating-point scripts here cannot be tracked under the no-float rule. Following reviews 44–48, they stay in the project, pinned by SHA-256 in `reviews/53-SOURCE-INVENTORY-20261216.md`.

## Files (project)

| File | Purpose |
|---|---|
| `53-symbol_exact.py` | Exact integer symbol: H₀ and six plane forms, 33 offsets (writes `symbol_exact.npz`, 437 kB, hash in the inventory) |
| `53-symb.py` | Evaluator |
| `53-laneA_scan.py`, `53-laneA_refine2.py`, `53-laneA_F.py` | Lane A grid, per-pattern refinement, F refinement |
| `53-laneB.py` | Colour-pattern ascent |
| `53-split_sdp.py`, `53-split_scan.py` | Per-plane relaxation bounds (scan: 136 momenta, 2671 s) |
| `53-cert_lower.py` | Exact lower bound from the symbol data (Fraction) |
| `53-export_witness.py` | Exports the witness in basis-free link coordinates for the in-tree checker |
| `53-ai_review53_harmonic_lower_bound.py` | Copy of the in-tree integer checker |
| `53-results.json` | Key numbers |
