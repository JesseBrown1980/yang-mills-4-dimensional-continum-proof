# Verified charged-sector certificates, an exact stationary point, and the least-action jump

**Provenance:** written by Claude (AI) on 29 Nov 2026. This is AI verification, not human review. Everything here is **verified numerics**: interval (ball) arithmetic with python-flint/Arb at 128 bits, plus floating-point steps with explicit rounding bounds. That is rigorous *given the formulas*. It is **not** the repository's integer certificate convention, and none of it is proof-tree code.

**Scope.** No D3I PR exists yet. This review does three things on the user's instruction:
1. builds an independent check of the D3I target, so it can be compared when D3I lands;
2. applies the principle of least action to the open D3F item, namely the gap between the rational fixture and an exact stationary point;
3. applies the Matrix Laws least-action ternary jump (branch `least-action-jump-20261128`) to the second variation.

## 1. Summary

| Result | δ = 1/30 | δ = 1/36 |
|---|---|---|
| **D3I target at the rational fixture**, 128 charged sectors | **all certified** at c = ½ and at c = 899/1024 | **all certified** at c = ½ and at c = 918/1024 |
| **Exact constrained stationary point U\*** (Krawczyk) | unique in a box of radius 10⁻³⁰; 2.8×10⁻¹² from the fixture | unique in a box of radius 10⁻³⁰; 3.1×10⁻¹² from the fixture |
| **Second variation at U\***, 128 charged + 128 neutral sectors | **all certified** at both constants | **all certified** at both constants |
| **Every temporal length** (least-action jump): 64 matrix inequalities × c ∈ {½, 7/8} | **all 128 certified** | **all 128 certified** |

In words:
- **D3I target.** It holds rigorously on all 256 charged sectors, at c = ½ and to within 10⁻³ of the float floors.
- **Exact stationary points.** Each rational fixture has an exact constrained stationary point of the Wilson action next to it. At that point the second variation satisfies H_aug ⪰ c·H_ref on the whole tangent space, so it is a strict local minimum of the action on {B(U) = C}. This closes D3F's open fixture-versus-exact-point item.
- **Every temporal length.** Through the least-action jump, the bound holds at these backgrounds on the torus 12³ × 3L for **every** L, including the infinite time direction.

## 2. The D3I target at the D3F fixtures, in ball arithmetic

**Method (`19-ver_sectors.py`, library form `19-vs_lib.py`).**
- **Inputs and assembly.** Every link value is taken exactly from D3F's integers, as the stereographic rational ((D² − n²) + 2Dn·i)/(D² + n²) with D = 2⁴⁰. Review 18's validated Bloch assembly is then recomputed entirely in complex balls: the plaquette curl pairing, the Wilson mixed Hessian, the face-mean multiplier term over all 10,473 ordered path pairs per face, and the constraint rows.
- **Character sums.** These use the exact phases ±1, ±i. A γ_N bound accounts for the float summation.
- **Tangent space.** A face's crossing links occur in no other face's constraint row; this is checked as exact zeros. One crossing link per face is therefore an exact pivot and is eliminated in balls: w_piv = X·w_free. The second constraint family (e₊ rows) is proved implied by the first, entry by entry.
- **Positivity.** For each sector:
  - form the Hermitian part of A(c) = H_aug − c·H_ref on the 480-dimensional tangent space;
  - embed it as a 960 × 960 real symmetric matrix;
  - run a float Cholesky of mid − sI with s = λ_est/2;
  - enclose the residual H − sI − LLᵀ in `arb_mat`.

  ‖R‖_F < s proves λ_min(H) ≥ s − ‖R‖_F > 0 for every matrix in the enclosure.
- **Validation.** The ball midpoints reproduce review 18's float floors to 2.0×10⁻¹³ (1/30) and 1.6×10⁻¹³ (1/36), on all 128 characters of both fixtures.

| | δ = 1/30 | δ = 1/36 |
|---|---|---|
| sectors certified at c = ½ | **128 / 128** | **128 / 128** |
| sectors certified at c_sharp | **128 / 128** (899/1024 = 0.877930) | **128 / 128** (918/1024 = 0.896484) |
| e₊ family implied; pivots exact | all sectors | all sectors |
| weakest sector, float floor | (1,1,0,0): 0.8782401297 | (1,1,0,0): 0.8974047381 |
| certified λ_min lower bound in the weakest sector, c_sharp | 5.3×10⁻⁵ | 1.5×10⁻⁴ |
| smallest certified λ_min lower bound over sectors, c = ½ | 1.36×10⁻² | 1.36×10⁻² |
| smallest relative λ_min at c = ½ (λ_min / largest entry) | 1.08×10⁻³ | 1.09×10⁻³ |
| largest residual bound ‖R‖_F | 5.3×10⁻¹⁰ | 5.3×10⁻¹⁰ |
| largest entry radius after ball assembly | 1.3×10⁻¹⁵ | 1.3×10⁻¹⁵ |
| wall time (2 cores, both fixtures in parallel) | 20 min | 20 min |

**Reading.**
- **The D3I target holds on all 256 charged sectors.** It holds with a large margin at c = ½, and also at the sharper dyadic constants 899/1024 = 0.87793 (1/30) and 918/1024 = 0.89648 (1/36). These sit only 3.1×10⁻⁴ and 9.2×10⁻⁴ below the float floors 0.87824 and 0.89740.
- **H_ref ⪰ 0 is a Gram form**, so the certificate at c_sharp implies every c ≤ c_sharp.
- **The weakest sectors are (1,1,0,0) and (3,1,0,0)**, exactly as review 18 predicted. At c_sharp their certified lower bound is 5.3×10⁻⁵ (1/30), against residual bounds of 3.4×10⁻¹⁰.
- **Margin for D3I.** The proof seat's integer LDLᵀ at the 2⁴⁰ scale has ample room at c = ½: the relative λ_min is ≥ 1.08×10⁻³ of the largest entry in every sector.

## 3. Least action I: an exact constrained stationary point next to each fixture

D3F lists as open the difference between the Hessian at the rational fixture (stationarity defect about 10⁻¹¹) and at the exact nearby stationary point. The principle of least action closes it directly. The background is a constrained critical point of the Wilson action, so prove one exists, and certify the second variation there.

**Reduction.**
- **Symmetric criticality.** The fixture and its blocked field C = B(U_fix) are Abelian and periodic with primitive cell (3, 6, 3, 3). By Palais' principle of symmetric criticality (compact group of cell translations and the residual U(1) colour rotation, acting by isometries), a critical point of S restricted to periodic Abelian fields on {B(U) = C} is a critical point on the full SU(2) constraint manifold of the torus.
- **Gauge.** Block-internal gauge transformations leave S and B invariant, so working in the tree-gauge slice loses nothing.
- **Unknowns.** 488 non-tree link angles θ and 8 face multipliers ν.
- **Equations (constrained Euler–Lagrange, KKT).**
  - ∂S/∂θ_l − Σ_f ν_f ∂g_f/∂θ_l = 0 on the non-tree links l, with S = Σ_p(1 − cos θ_p);
  - g_f = Im(C̄_f V_f) = 0, where V_f is the face mean summed over the weighted connector paths.

**Method (`19-la_newton.py`).**
1. Chord-Newton refinement from the fixture, in 128-bit balls.
2. The Krawczyk test K(X) = x̃ − Y F(x̃) + (I − Y F′(X))(X − x̃) ⊂ int X on a box X of radius r. Here Y is the float inverse of the Jacobian, and F′(X) is the ball enclosure of the Jacobian over the whole box.

Inclusion proves that F has exactly one zero in X.

| | δ = 1/30 | δ = 1/36 |
|---|---|---|
| KKT residual max\|F\| at the fixture (\|∇S\| = 0.279 / 0.233) | 1.1×10⁻¹¹ | 1.5×10⁻¹¹ |
| after chord steps 1 and 2 | 6.5×10⁻²⁵, 7.2×10⁻³⁶ | 9.3×10⁻²⁵, 6.4×10⁻³⁶ |
| condition number of the 496 × 496 Jacobian | 326 | 326 |
| Krawczyk box radius r | 10⁻³⁰ | 10⁻³⁰ |
| max \|Y F(x̃)\| | 1.1×10⁻³⁴ | 9.3×10⁻³⁵ |
| max row sum of \|I − Y F′(X)\| | 6.9×10⁻¹² | 6.2×10⁻¹² |
| **K(X) ⊂ int X** | **yes** | **yes** |
| distance from the fixture: max link / ℓ² over links | 2.8×10⁻¹² / 1.6×10⁻¹¹ | 3.1×10⁻¹² / 1.6×10⁻¹¹ |
| largest plaquette angle at U\* | ≤ 0.0333172 (< 1/30) | ≤ 0.0277646 (< 1/36) |
| multipliers ν\* | ±0.599680 on the two direction-0 faces, 0 elsewhere | ±0.499746, 0 elsewhere |

**Reading.**
- **Existence.** At each fixture there is a unique exact constrained stationary point U* within 10⁻³⁰ of the refined centre. It lies 2.8×10⁻¹² (1/30) and 3.1×10⁻¹² (1/36) from the rational fixture in the largest link angle. That is consistent with D3F's stated defect.
- **Admissibility.** The largest plaquette angle at U* is at most 0.0333172 < 1/30 and 0.0277646 < 1/36, so U* stays admissible.
- **Multipliers.** They are ν = ±0.59968 (1/30) and ±0.49975 (1/36) on the two direction-0 faces and zero elsewhere, matching the staggered structure.
- **D3H agreement.** At U*, D3H's multiplier formula μ = λ/|V|² times |V| equals ν to 7×10⁻²⁸. The face-mean directions equal C to 5×10⁻³⁰.

## 4. Least action II: the second variation at U* is certified positive in every sector

At an exact stationary point, the augmented G-chart Hessian *is* the second variation of the action on the constraint manifold. `19-la_cert.py` encloses U* link by link (each angle in centre ± r) and repeats the §2 certificate there:
- **charged sectors:** all 128 characters, D3H split-algebra assembly;
- **neutral sectors:** all 128 characters. Here H_aug = Hess S − Σ_f ν_f Hess g_f and H_ref is the curl Gram, in angle coordinates with Bloch tables.

| | δ = 1/30 | δ = 1/36 |
|---|---|---|
| charged sectors certified, c = ½ / c_sharp | **128 / 128**, **128 / 128** | **128 / 128**, **128 / 128** |
| charged minimum floor (midpoint) | 0.8782401297 at (1,1,0,0) | 0.8974047381 at (1,1,0,0) |
| largest change of a charged floor, fixture → U\* | 8.5×10⁻¹² | 8.8×10⁻¹² |
| neutral sectors certified, c = ½ / c_sharp | **128 / 128**, **128 / 128** | **128 / 128**, **128 / 128** |
| neutral minimum floor | 0.9989962 at k = 0 | 0.9993028 at k = 0 |
| review 17 neutral covariant floor (independent JAX, M = 2) | 0.998996 | 0.999303 |
| smallest certified λ_min lower bound at c = ½: charged / neutral | 1.36×10⁻² / 6.9×10⁻³ | 1.36×10⁻² / 6.9×10⁻³ |
| smallest at c_sharp: charged / neutral | 5.3×10⁻⁵ / 1.7×10⁻³ | 1.5×10⁻⁴ / 1.4×10⁻³ |
| D3H multiplier μ·\|V\| vs ν\*; V_f/\|V_f\| vs C_f | 6.5×10⁻²⁸; 5.1×10⁻³⁰ | 6.5×10⁻²⁸; 5.0×10⁻³⁰ |

**Reading.**
- **Strict local minimum.** The charged and neutral sectors together cover the whole tangent space of the 12⁴ torus (D3F's sector reduction). So U* is a strict local minimum of the Wilson action on {B(U) = C}, modulo gauge, with H_aug(U*) ⪰ c·H_ref(U*) at c = ½ and at c_sharp. In the literal sense, U* is a least-action background field for the blocked data C.
- **Neutral check.** The neutral k = 0 floor 0.9989962 equals review 17's independent JAX neutral covariant floor (0.998996). D3G-A's analytic neutral bound is ≥ 0.966.
- **Fixture versus exact point.** The charged floors at U* differ from the fixture's by at most 8.8×10⁻¹². For a certificate this closes D3F's open item: the D3I statement transfers to an exact stationary point, with all the margin left.

## 5. Least action III: the ternary jump gives every temporal length at once

**The law.** The Matrix Laws identity is the min-plus composition K₃ₙ = Kₙ ⊗ Kₙ ⊗ Kₙ for least-action path kernels. Its scope note says Yang–Mills needs a sum-product or operator-bound argument.

**The bridge at quadratic order.** For quadratic forms, min-plus composition is a Schur complement: min_y of a quadratic in (x, y, z) is the Schur complement onto (x, z). That Schur complement is also the exponent of the Gaussian integral over y. So min-plus and sum-product agree at quadratic order (up to the determinant prefactor), and our D3 statements are quadratic-form inequalities.

**Chain form (`19-la_jump.py`).**
- **Setup.** Keep time explicit and Bloch-reduce only space: the 12³ spatial torus has 32 characters. Per temporal cell the unknowns are the 488 non-tree link values.
- **Penalty form.** The form A_ρ = Herm(H_aug − c·H_ref) + ρ·Σ_faces |C w|² is block Toeplitz in time, with couplings reaching two cells. The second term is a Finsler penalty, so no constraint elimination is needed along the chain.
- **Stage form.** ⟨w, A_ρ w⟩ = Σ_t Q(w_t, w_{t+1}, w_{t+2}).

**Least action.** The Bellman value function on pair states s = (w_t, w_{t+1}) is

  X(s) = min_{w″} [ Q_γ(s, w″) + X(s′) ],  with s′ = (w_{t+1}, w″) and Q_γ = Q − (γ/3)·I.

It is the least action from a boundary slice out to infinity. The ternary jump composes n-stage kernels on pair states, K₂ → K₆ → K₁₈ → K₅₄ → …, and X is read off as min over the terminal state.

**Certificate (telescoping).** Suppose

  M = Q − (γ/3)·I + diag(0, X) − diag(X, 0) ⪰ 0.

Since Σ_t [X(s_{t+1}) − X(s_t)] = 0 on any ring, ⟨w, A_ρ w⟩ ≥ γ‖w‖² holds on rings of every length L ≥ 1 and on the infinite chain. On the constrained tangent space the penalty vanishes, so H_aug − c·H_ref ≥ γ there.

So **one matrix inequality of size 1464 (complex) per spatial character** proves the second-variation bound on the torus 12³ × 3L **for every L**. M is verified with a float Cholesky and rigorous Higham-type γₙ bounds (`certify_fast`). That bound was cross-checked against the arb residual enclosure: it was conservative by a factor of about 140 on a test matrix.

| | δ = 1/30 | δ = 1/36 |
|---|---|---|
| matrix inequalities (32 spatial characters × charged/neutral × c ∈ {½, 7/8}) | **128, all certified** | **128, all certified** |
| chain symbol vs §4 sector floors (all 4 temporal characters, all 256 sectors) | ≤ 9.7×10⁻¹⁴ | ≤ 1.7×10⁻¹³ |
| Finsler weight ρ used | 10² or 10³ | 10² or 10³ |
| ternary jumps to convergence (horizon in stages) | 3 (54) at ½; 3–4 (54–162) at 7/8 | 3 (54) |
| Bellman fixed-point residual of X | ≤ 1.2×10⁻¹⁴ | ≤ 8.7×10⁻¹⁵ |
| sequential Bellman steps to the same tolerance | 10–12 at ½; 11–45 at 7/8 | 10–12 at ½; 11–16 at 7/8 |
| jump X vs sequential X | ≤ 9.8×10⁻¹⁴ | ≤ 1.1×10⁻¹⁴ |
| smallest certified γ (A_ρ ⪰ γ on every ring) | 5.4×10⁻³ at ½; 3.4×10⁻⁴ at 7/8 | 5.4×10⁻³ at ½; 1.4×10⁻³ at 7/8 |
| smallest certified λ_min lower bound of M | 9.0×10⁻⁴ at ½; 5.6×10⁻⁵ at 7/8 | 9.0×10⁻⁴ at ½; 2.3×10⁻⁴ at 7/8 |

**Reading.**
- **All 256 inequalities certify.** For both fixtures, at the exact stationary point, H_aug − c·H_ref ≻ 0 holds for c = ½ and c = 7/8 on the constrained tangent space of the torus 12³ × 3L, for every L ≥ 1 and on the infinite time direction. This is the Matrix Laws horizon jump in the literal sense: a finite computation covering all horizons.
- **Validation.** At the four temporal characters of the 12⁴ torus, the chain symbol reproduces the §4 sector floors to 1.7×10⁻¹³. The two assemblies are independent: elimination versus null space, and full characters versus chain blocks.
- **Convergence tracks the margin.** At c = ½ the jump converges in 3 compositions (horizon 54). At c = 7/8, nearer the floor, it takes 4 (horizon 162): the value function's decay rate reflects the margin.
- **Cost, honestly.** Each ternary composition is a dense Schur step on 4 × 488 variables, so the jump uses about log₃(horizon) compositions instead of horizon-many Bellman steps. At this state size it is **not** faster in wall time than sequential Bellman (10–45 sequential steps reach the tolerance that 3–4 jumps reach). Its value is the explicit n-step kernel and the fixed point. The least-action value function X *is* the certificate object.
- **Scope of the length statement.**
  - It covers the D3F backgrounds at U*, every temporal length, and the 12³ spatial torus.
  - Other spatial sizes would need their spatial characters (any finite set is a finite list of these LMIs).
  - Uniformity over backgrounds is still open.
  - The multidimensional analogue (telescoping potentials X_μ in all four directions, a local sum-of-squares certificate) would give every volume at once, but is not attempted here.

## 6. Consequences for D3I/D3J and GitRAM

1. **D3I comparison.** When D3I lands, its certified per-sector margins can be compared directly with `19-sector-data.json`, which holds every sector at the fixture and at U\*. The weakest sectors, (1,1,0,0) and (3,1,0,0), are where the integer LDLᵀ is tightest. At c = ½ there is about 10⁻³ relative room.
2. **D3J: exact stationary point.** The Krawczyk data are small: a 496-dimensional Jacobian, condition number 326, contraction 7×10⁻¹². An integer version is cheap. Store x̃ as dyadic rationals (2⁻¹²⁸ grid), certify ‖Y F(x̃)‖ and the contraction with outward-rounded integer arithmetic, then rerun the D3I sector LDLᵀ with links in the box (radius 10⁻³⁰, invisible at the 2⁴⁰ scale).
3. **D3K: every temporal length.** The 64 per-fixture LMIs (32 spatial characters × charged/neutral) shard naturally over GitRAM's 20 cells, about 3–4 LMIs per cell per fixture. In integer form: store X and ρ as rationals and run an outward-rounded LDLᵀ of the 2928-dimensional real M.
4. **GitRAM and the no-float rule.** This review's verifiers use floating point, so they cannot run on GitRAM inside the proof tree. The sharded integer versions above are the proof seat's to build. My scripts accept `cell N` arguments so they can be sharded the same way in a scratch environment.

## 7. Limits

- **Verified numerics, not integer certificates.** Rigor rests on Arb's ball arithmetic, IEEE rounding with explicit γ bounds, and the correctness of the bilinear-form formulas. Review 18 validated those against independent JAX operators to 10⁻¹⁶.
- **Two specific backgrounds.** Both are Abelian periodic. Uniformity over admissible backgrounds, the real D3 statement, is untouched.
- **Spatial size fixed.** The length jump covers the time direction only, on the 12³ spatial torus.
- **Symmetric criticality** is used in its standard compact-group form. The constraint manifold is smooth near U* because the pivots are nonzero.
- **Very short tori.** For L = 1 or 2 temporal cells, the chain statement is about the operator as defined, with aliased couplings. On such tori a block is adjacent to itself in time, and the D3 setup may require longer tori anyway.
- **Running inside the proof tree.** The sharding arguments (`cell N`) let these scripts run on GitRAM-style matrices, but they use floats, so they must stay outside the proof tree.

## 8. Paste-ready note for the D3I PR (when it opens)

> AI review (Claude), 29 Nov 2026: independent cross-check for D3I. These are verified ball-arithmetic numerics, not integer certificates.
>
> **Fixtures.** At both D3F fixtures, all 128 charged sectors satisfy H_aug − c·H_ref ≻ 0 on the 480-dimensional tangent space, at c = ½ and at c = 899/1024 (1/30) and 918/1024 (1/36). The assembly is enclosed in 128-bit Arb balls built from the exact stereographic links. Positivity is shown by a float Cholesky whose residual is enclosed in arb (‖R‖_F ≤ 5.3×10⁻¹⁰). The weakest sectors are (1,1,0,0) and (3,1,0,0). The smallest relative λ_min at c = ½ is 1.08×10⁻³ of the largest entry, so an integer LDLᵀ at the 2⁴⁰ scale has ample room.
>
> **Exact stationary point.** A Krawczyk test on the constrained Euler–Lagrange equations proves a unique exact stationary point within 10⁻³⁰ of a refined point, and 3×10⁻¹² from each fixture. At that point all 128 charged and 128 neutral sectors certify at both constants. So the point is a strict local minimum of the action on {B(U) = C}, and the D3I statement transfers to an exact stationary point.
>
> **Every temporal length.** A least-action ternary jump (the Schur-complement form of the Matrix Laws min-plus law) gives one telescoping matrix inequality per spatial character. Together these prove the bound on 12³ × 3L for every L.
>
> Per-sector margins for comparison are in `reviews/19-sector-data.json` in the project archive.

## 9. Reproduction

Scripts are stored in the project as `reviews/19-*.py`. They use `18-d3h_float.py` (geometry) and need python-flint ≥ 0.9.

| Script | What it does |
|---|---|
| `19-ver_sectors.py` | ball-arithmetic certificate of all 128 charged sectors at a D3F fixture, c = ½ and c_sharp |
| `19-vs_lib.py` | the same as a library (BReplay accepts link balls; sparse tables) |
| `19-la_newton.py` | KKT system, chord-Newton in balls, Krawczyk existence and uniqueness of U* |
| `19-la_cert.py` | charged and neutral sector certificates at U* |
| `19-la_jump.py` | chain blocks, Finsler penalty, ternary least-action jump, telescoping LMI with rigorous float bounds |
| `19-fast_vs_arb.py` | cross-check of the fast residual bound against the arb enclosure |
| `19-results.json` | all numbers above |
| `19-sector-data.json` | every sector (fixture and U\*) and every chain inequality, with certified lower bounds |
