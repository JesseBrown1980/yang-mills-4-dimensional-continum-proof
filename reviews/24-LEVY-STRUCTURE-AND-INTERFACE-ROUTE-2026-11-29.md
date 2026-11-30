# The first-order relative floor as two Lévy-area couplings, the multiplier's sign, and the interface ("shadow space") route

**Provenance:** written by Claude (AI) on 29 Nov 2026, following review 23. This is AI research. §2 is an exact derivation, validated numerically. Everything else is floating point on the M = 2 torus and **not a certificate**.

## 1. Summary

1. **An exact first-order formula.** At a small background exp(sA), with A the flat constrained minimizer for coarse data v,

   d/ds (H_aug − H_ref) |_{s=0} = W₁,  W₁(a) = 2·[ Σ_p F₁,p · Lévy_p(a) − Σ_e μ₁,e · E_P Lévy_P(a) ],  a = T z.

   Here Lévy_w(a) = Σ_{i<j} η_i × η_j is the ordered Lévy area of the signed link variations along a word w. The first sum runs over plaquette loops and gives the colour spin coupling. The second runs over the face connector paths and is weighted by the first-order multipliers μ₁. The ‖[A, a]‖² and T_U variations cancel exactly between H_aug and H_ref. Validated against the central-difference W₁ on random vectors to 3×10⁻⁶ – 2.5×10⁻⁵ relative.
2. **The two couplings are separately large and cancel globally.** On review 16's worst coarse data:

   | Operator | κ = largest negative eigenvalue relative to H₀ |
   |---|---|
   | full W₁ | **7.53** (review 16: 7.53) |
   | spin coupling alone | 11.29 |
   | multiplier coupling alone | 7.21 |

   The first-order multipliers are large (max |μ₁| = 49.8 per unit normalized curvature).
3. **The multiplier term is indefinite.** This is expected: at first order it is traceless. At the D3G three-colour field its extreme values relative to H_ref are −0.145 and +0.140. The three hardest fields give:

   | Field (θ_max ≈ 1/30) | multiplier part, min | curvature part, min | sum of the two minima | actual combined drop (1 − floor) |
   |---|---|---|---|---|
   | review 16 covariant-worst (D3G path) | −0.225 | −0.350 | −0.575 | 0.229 |
   | review 16 covariant-worst (random path) | −0.275 | −0.391 | −0.666 | 0.214 |
   | review 15 step 4 | −0.240 | −0.356 | −0.596 | 0.223 |

   Each part alone can lower the floor by 0.23–0.39. Their sum would put it near 0.35, yet the actual drop is only 0.21–0.23, because the two parts' negative directions differ. The curvature part alone never falls below about −0.39, so H_Wilson ⪰ 0.6·H_ref at every hard field. The multiplier term is what defeats triangle-inequality bounds, even though in reality it helps.
4. **No pointwise cancellation.** Fill each connector loop P·P₀⁻¹ by perpendicular swaps, and spread μ₁ over the filling surfaces into a plaquette field Φ. The residual curvature Ψ = F₁ − Φ is then not small: max |Ψ| = 15.3 against max |F₁| = 1. The Ψ part and the remainder have κ = 15.7 and 15.0, and they cancel to 7.53. So the cancellation that keeps κ near 7.5 is spectral and global. This is consistent with the multiplier μ being fixed by the global stationarity condition ∇S = Gᵀμ.
5. **The interface route.** The user's "shadow space between pixels" picture fits this exactly:
   - the pixels are the 3⁴ blocks;
   - the shadow space is the crossing-link layer on each block face, where the multipliers live;
   - the global state of the last slice is the Schur complement, or Bellman value function, that summarizes everything behind an interface.

   Review 19's every-length certificates already measured how local that interface state is. Its influence decays at **0.9–1.4 e-folds per cell** at c = ½ (median 1.20), and slower near the floor (0.34–1.22 at c = 7/8). That is the quantitative input an interface-potential certificate needs (§4).

## 2. The Lévy-area formula

- **Spin coupling.** For a plaquette p with loop-ordered transported variations η_i, Hess S_p = cos θ_p·|Ση_i|² + 2 sin θ_p · n_p · Σ_{i<j} η_i × η_j. The first term is H_ref's density. At first order, sin θ_p·n_p = s·F₁,p and η_i = σ_i a_{ℓ_i}, so the difference H_Wilson − H_ref contributes 2s·Σ_p F₁,p·Lévy_p(a).
- **Multiplier coupling.** The multiplier part is −Σ_e μ_e·Hess(Im C̄_e V_e). At U = 1, the second derivative of a path product is 2·E_P Lévy_P(a), and μ_e = s μ₁,e + O(s²).
- **Exact cancellations.** The ‖[A, a]‖² terms and the T_U variation appear identically in H_aug and H_ref, so they cancel exactly.

## 3. Why the residual-curvature grouping fails

Concatenation gives Lévy(αβ) = Lévy(α) + Lévy(β) + S(α) × S(β), and reversal gives Lévy(α⁻¹) = −Lévy(α). On the tangent space, E_P S(P) = L_e a = 0. Hence:

  E_P Lévy_P = Lévy_{P₀} + E_P Lévy(P·P₀⁻¹),

and filling each loop by swaps gives Σ_{p ∈ fill}(±Lévy_p) plus terms that each carry a curl factor (da)_p. So W₁ = 2·Σ_p Ψ_p·Lévy_p(a) + R(a), with Ψ = F₁ − Σ_e μ₁,e·(filling chain of e). The data in §1 show both pieces are large (κ about 15 each) and nearly cancel. The useful structure is not a small residual field.

## 4. The interface ("shadow space") certificate

- **Shape.** For a background periodic in one direction, review 19 certified A = H_aug − c·H_ref ⪰ γ on every length using a single interface potential X. The condition is local term + X(next interface) − X(this interface) ⪰ γ/3·I, and the sum over slices telescopes.
- **Locality evidence.** The optimal X (the least-action value function) converged with horizon at 0.9–1.4 e-folds per cell (c = ½). So the interface state at a face is fixed, to about 10⁻⁵, by roughly the nearest 10 cells.
- **What it would take uniformly.**
  1. A 4D version: potentials on the faces in all four directions. This is a local sum-of-squares certificate, with each block's local matrix plus its face potentials positive.
  2. Potentials that depend only on the background near each face, which the decay data support.
  3. A local certificate over all local admissible backgrounds. This is a compact family, but high-dimensional; it needs perturbative control within each patch.
  4. A continuity (bootstrap) argument to make it rigorous. Admissible backgrounds form a connected set containing U = 1, where A = ½·H₀ ≻ 0. If "A ⪰ γ/2 implies A ⪰ γ" holds via quasi-local interface potentials, positivity propagates to the whole admissible set.
- **What M = 2 cannot show.** Face Schur complements on the 2⁴ coarse torus cannot measure decay: every block is within one step of every other in each direction. Testing the uniform version needs M ≥ 4 with matrix-free interior solves, which is the next computation.

## 5. Reproduction

| File | What it does |
|---|---|
| `24-levy.py` | first-order Lévy formula and its validation; loop fillings, Φ and Ψ; κ of each part |
| `24-mult_sign.py` | extreme generalized eigenvalues of the multiplier and curvature parts against H_ref |
| `24-results.json` | all numbers above, including the review 19 interface decay rates |
