# The augmented form at fine angles up to 1/40, with floor 1/10 (Review 131, 28 December 2026)

**Status.** Written proof with an integer certificate, **corrected on 29 December 2026** (section 9). One AI wrote it. Another AI proposed or corrected the parts marked [S].
On 29 December a separate AI agent, the same kind of model as the author, read all of it, derived the parts marked [N] again and found one false estimate, which is repaired here
([report](../../reviews/131-SECOND-READING-OF-PR-350-20261229.md)). In the text below "the second reading" still means the [reading of 28 December](../../reviews/131-READING-OF-THE-FRAME-NOTE-20261228.md) of the change of slice. **No human review and no external review.** `YM4-27S` asks for the angle 1/30 and stays **OPEN**.
The atlas node is `YM4-FORTIETH-R131`; no status changes elsewhere. The checked homogeneous endpoint stays at `β ≤ 17/50`.

## 1. Statement

Conventions are those of [Review 128](NOTE-YM4-COULOMB-LOCALITY-20261227.md), [Review 129](NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md) and
[Review 130](NOTE-YM4-ANGLE-ONE-NINETIETH-R130-20261228.md): side-three blocks, right velocities, the mean over all shortest connectors, the four-corner
reference `F²`, a coarse torus of even side at least four.

**Theorem U40.** On the block-local Coulomb slice, at every constrained stationary background with fine plaquette angles at most `1/40`,

    H_aug ⪰ (1/10) H_ref.

Review 130 gives `2/5` up to `1/90`. The new floor is lower and the angle is larger by the factor 9/4. Neither statement contains the other.

**Consequence.** Result B of Review 128 holds up to `1/40` with `ρ = 1/10` and no further assumption: the inverse of `H_aug` between two blocks is at most
`4000 t^(−dist)`, `t = 1266/1265`.

Throughout `δ = 1/40`, `Δ = (101/100)δ`, `r = 11/100`. A smaller largest angle satisfies the same hypotheses.

## 2. Another slice for the same form [S]

Let `𝓛 = S − Σ_f μ_f·g_f` with the multipliers and the reference values fixed at the background `U`. A gauge transformation equal to 1 at every block centre
leaves `S` and every path product from centre to centre unchanged. So `L_U D_Uω = 0` and `D𝓛[D_Uω] = 0` identically when `ω` vanishes at the centres.
Differentiate the second identity in a direction `b`. At a constrained stationary point `D𝓛 = 0`, so

    H(b, D_Uω) = 0,    H = D²𝓛(U).

Hence `H(a,a) = H(a',a')` for `a' = a + D_Uω`, and `L_U a' = 0` if `L_U a = 0`. All links move, also those that cross faces.

**The new slice.** In one block let `M_v` be the mean of the shortest paths from the centre to `v`, `Q_v = M_v/|M_v|`, and for an internal link `e = (x,y)`
let `q_e = Q_xU_eQ_y⁻¹` and `b_e = Ad(q_e^{1/2}Q_y) a_e`. The condition is `B*b = 0`: the flat divergence of `b` vanishes at the 80 noncentral sites.
The second reading ([sections 1 and 2](../../reviews/131-READING-OF-THE-FRAME-NOTE-20261228.md)) proves that every `a` on the Coulomb slice has exactly one such `a'`, and that the
generator that leads back satisfies `‖ω‖ ≤ κ‖b‖` with `κ = 89/100` at angles up to `1/40`.

**The way back.** At a corner `c` the covariant curl of `D_Uω` is a commutator with the plaquette, at most `2δ|ω_c|`. Each site is a corner of 24 squares, so
`F(D_Uω)² ≤ 24δ²‖ω‖²` and `F(a) ≤ F(a') + γ‖b‖` with `γ² = 24δ²κ²`. If on the new slice

    H(a',a') ≥ r F(a')² + m‖b‖²,    m = (1/10) r/(r − 1/10) · γ² = 261393/20000000,                       (1)

then Cauchy–Schwarz gives `H(a,a) ≥ (1/10)F(a)²`. The rest of this note proves (1).

## 3. One window

A window is two neighbouring blocks, the centres at `0` and `3e₀`: 459 links, 486 squares. Frames are those of Review 129: at each site the
normalised mean of the shortest paths from `b₁ = e₀` and, through the middle link, from `b₂ = 2e₀`. In the frame a link is `exp h_ℓ` with `|h_ℓ| ≤ d_ℓΔ`,
`d_ℓ = ½Σ_{j≠i}|v_j − m_j|`. Let `ã_ℓ` be the velocity carried to the midpoint of its link.

**One vector per square [S].** For a square take the difference of the products along its two outward two-step paths, with the signs of the steps, and its
imaginary part `F_p`. For a square across the middle use the average of the differences seen from `b₁` and `b₂`. Then `|F_p| ≤ δ` and

    |h_ℓ − Σ_p s_ℓp F_p| ≤ E_ℓ,    Σ_p |s_ℓp| = d_ℓ,

with `s` the strips swept by the frame words and `E_ℓ` from section 5 of the second reading. Its table of `E_ℓ` and `s` was rebuilt here exactly.

The vector at a corner differs from `F_p`. With `d_A + d_C` and `d_B + d_D` the deviations of the two outward two-step paths, `|Im U_p − F_p|` is at most `Δδ` times
the sum for the path through that corner at a middle corner, and `Δδ` times the smaller sum at the inner and outer corner. For a square across the middle every corner is a middle corner for one of the two bases, and the bound is the sum through that corner plus `g_p`, times `Δδ`. [N]
*Proof.* With `E = AC − BD`: at the inner corner `U_p − 1 = E(BD)⁻¹` and `1 − U_p⁻¹ = E(AC)⁻¹`; at the corner between `A` and `C`, `1 − U_p⁻¹ = A⁻¹EC⁻¹`; the others
are the same. ∎

## 4. The terms, to first order with an error [N]

Each term is written as its flat value, plus `Σ_p F_p·(first-order form)`, plus an error bounded by an explicit sum of products of norms.

**Squares.** For every corner `c`, `D²S_p = cos θ |w_c|² + 2Φ_c·Σ_{i<j}v_i×v_j`, where the word starts at `c`, the velocities `v_i` are carried to the opposite corner,
`w_c = Σv_i`, and `Φ_c` is the imaginary part of the loop there (Review 129, section 2). Average over `c`.

* *Curl.* `F_p² = ¼Σ_c|w_c|²` and `w_c = λ·ã + X_c + Y_c`, `λ·ã` the flat curl, `X_c` linear in `h`. A velocity carried by a rotation of angle `2(|x|+|y|)` has
  second-order part at most `2(|x|+|y|)²|a|`. Dropping `|X_c + Y_c|²`, which is not negative,

      F_p² ≥ |λ·ã|² + 2λ·ã · ¼Σ_c X_c − 2|λ·ã| Σ_i c_i|a_i|,
      c_i = [2D_i² + (D_i+2D_j)² + (D_i+2D_k)²]Δ²/128 + ½(E_j + E_k),    D = 4d,

  with `j, k` the neighbours of `i` in the square. In the average the half-link rotations of link `i` itself cancel, so only `E_j` and `E_k` enter.
* *Pair term.* For neighbours `i, i+1` three of the four cuts give `Φ·(v_i×v_{i+1})` at their common corner. The fourth gives its negative, turned by
  the whole loop. For opposite links two cuts go one way round and two the other way, with opposite signs. So the average is `F_p·Σ_i ã_i×ã_{i+1}` (signed) up to

      Σ_i [δΔ(d_i + d_{i+1} + φ_i) + δ²]|a_i||a_{i+1}| + 2δ²(|a₁||a₃| + |a₂||a₄|),

  `φ_i` the corner bound of section 3.
* The coefficient of `F_p²` in `D²S_p − rF_p²` is at least `f = 1 − δ²/2 − r > 0`.

**Squares across two faces** (corrected on 29 December). By Theorem W⁺ of Review 130, section 4, for one square,
`D²S_p ≥ F_p² − (θ + 2θ²)Σ_{ℓ∈p}|a_ℓ|²`. The coefficient of `F_p²` in `D²S_p − rF_p²` is then `1 − r > 0`, and

    D²S_p − rF_p² ≥ −(δ + 2δ²) Σ_{ℓ∈p}|a_ℓ|² = −(21/800) Σ_{ℓ∈p}|a_ℓ|².

The first version had `δ` alone. That is false: at `θ = 1/40` the lowest eigenvalue of the left side is `−1.01387 δ`.

**Multiplier.** `|μ_f| ≤ μ̄ = (54δ + 72δ²)/(1 − 7225δ²/72)`: the test of Review 129, section 3, in a target tree that takes the face normal first [S]. Write the second derivative
of the path mean at the background as `Q(1)`, each shortened word being a product of `e^{σh/2}e^{sσã}e^{σh/2}`. Then `μ·D²g(a,a) = ⟨Cμ, Q(1)⟩`. By section 3 of the second reading the scalar
`−E|W|²` of `Q(0)` may be replaced inside this pairing by `E|W|²(V − 1)`. So the pairing is the flat skew form, with a vector of norm at most `μ̄`, plus at most

    μ̄[ δΣ_p‖Σ_ℓ s_ℓpZ_ℓ‖ + (2942/81)Δ²E|W|² + Σ_ℓ E_ℓ‖Z_ℓ‖ + ½Δ²E D_P²(Σ|ã|)² ],    Z_ℓh = Y_ℓh + m_ℓE|W|²h.

An insertion of a unit vector at a letter costs at most `(Σ|ã|)²`, so `Σ E_ℓ‖Z_ℓ‖ ≤ E[E_P(Σ|ã|)²] + (Σ|m_ℓ|E_ℓ)E|W|²`, `E_P` the sum of `E_ℓ` along the word.

**Mean condition.** With `V` the path mean, `Z = Z₀ + Z⃗` its first variation and `v = V⃗/V₀`, `Im(V̄Z) = 0` reads `Z⃗ − v×Z⃗ = Z₀v`. The operator `1 − v×` has an inverse of norm at most one, so

    Z⃗ − (1 − v×)⁻¹(Z₀v) = 0.

Here `Z⃗ = Σm_ℓã_ℓ + (linear in h) + error`, error at most `½Δ²E D_P²` per passage and `E_ℓ` times the absolute linear coefficient. The scalar part of `pãS` is that of `ãSp`, and `Sp` is
conjugate to the path. So `|Z₀| ≤ E Σ min(n_Pδ, D_PΔ)|ã|`, and `|v| ≤ (20/3)δ/(1 − ½δ²E n_P²)`.

**Block condition: the rotation between the two frames.** For a site `v` with block centre `c` let `N_v` be the mean of the shortest paths `c → v` in the window frame, `S_v = N_v/|N_v|`. Up to
one rotation for the whole block, `b_e = Ad(R)ã_e`, `R = M/|M|`, `M = ½(S_xe^{h/2} + S_ye^{−h/2})`, `|M|² = 1 − |q_e − 1|²/4` (second reading, section 6).

*Strips.* From a base `b`, the word "axis path `b → c`, then a shortest path `c → v`" has the same product as the path alone, since the axis is trivial in the frame. The mean of
the shortest words `b → v` is the real number `r_v`. Compare the two. If the path from `c` has a step back towards `b`, bring that step to the front, where it cancels. In a uniform word `b → v` mark, uniformly, as
many axis letters as remain, and bring them to the front. This leaves the same uniform words. Every exchange of neighbouring letters is a square with a prefix and a suffix. So

    |Im N_v − Σ_pθ_vpF_p| ≤ δΔ·κ_v,

`κ_v` the mean, over bases, words, marks and exchanges, of the deviations of all other letters plus `g_p`. An exchange with a step towards the base starts at the wrong corner of its square. There the difference
is `AED` instead of `E`, with `A, D` the two axis links, which adds `d_A + d_D`.

*Rotation.* Put `σ_v = |Im S_v|`, `u = d_e^bδ·250/249 ≥ |q_e − 1|`, `d_e^b` the deviation of `e` from its own block centre, `h = d_eΔ`. Then

    2 Im M = (S⃗_x + S⃗_y)cos(h/2) + (Re S_x − Re S_y)sin(h/2)ĥ + sin(h/2)(S⃗_x − S⃗_y)×ĥ,    |S_x − S_y| ≤ u + h,

and `|Ad(R)A − A − 2R⃗×A| ≤ (ρ²/2 + ρ³/7)|A|` for `|2R⃗| ≤ ρ ≤ 1/2`. Collecting,

    |b_e − ã_e − Σ_p(θ_xp + θ_yp)F_p×ã_e| ≤ ε_e|ã_e|,

with `ε_e` the sum of `ρ²/2 + ρ³/7`, `(κ_x + κ_y)δΔ`, the normalisation of `N_v`, `(σ_x+σ_y)h²/8`, `(13/50)h(σ_x²+σ_y²)`, `½h(u+h)` and the normalisation of `M`. The term with 13/50 uses `1 − Re S_v ≤ (13/25)σ_v²`, which holds because `Re S_v > 0` and `σ_v ≤ 0.062` here. Its mean over the 432 internal links is about
`12.7δ²`. The bound of the second reading for the same quantity, with the conversion to squares, is about three times larger.

## 5. The window inequality

Choose, once for all windows and invariant under the symmetries of a window: shares of the squares and links; two linear maps, the multipliers `y₀(ã)` of the mean condition and `y_v(ã)` of the block
conditions; and a quadratic form `𝒬` on the internal links of a block.

* A square inside a block lies in eight windows, and its shares add up to one. A square across one face belongs to that face. The link shares `τ` add up to zero.
* On the slice the two conditions vanish, so `2y₀·(mean condition)` and `2Σy_v·(block condition at v)` may be added.
* **Lending.** Each block gives `𝒬(b)` to its eight windows, in eight positions. The eight images of `𝒬` under the symmetries of the block add up to zero. The numbers `b` are common to the eight windows up to one rotation, which
  `𝒬` does not see. So the sum over windows does not change. In a window `𝒬(b)` is again flat value, first order and error, with `|b_e − ã_e| ≤ z_e|ã_e|`.

Then `H(a',a') − rF(a')² − m‖b‖²` is at least the sum over windows of

    𝒢(ã) + Σ_p F_p·Σ_{ij}A^p_{ij} ã_i×ã_j − μ·Σ M_{ij}ã_i×ã_j − μ̄δ Σ_p‖Z^p(ã)‖ − (errors),                 (2)

where `𝒢` is the flat form `f·Σ s_p|λ_p·ã|² − Στ|ã|² + 2y₀·Σmã + 2Σy_v·(div ã)_v + 𝒬(ã)`, and **all** first-order terms of one square are collected in one antisymmetric matrix `A^p`: curl, pair term, both conditions, lending.

**Splittings.** Three facts remove the unknown vectors from (2).

1. If `S` is real symmetric and `S ± iA ⪰ 0`, then `|F·ΣA_{ij}ã_i×ã_j| ≤ |F| Σ S_{ij}ã_i·ã_j`. Decompose along `F`; on the other two components use one complex vector.
2. For unit `h` and a unit quaternion `q`, `⟨q, Z(ã)h⟩` is a quadratic form in `ã`. Turn `h` to `e₃` and the part of `q` orthogonal to it to `e₁`. The form is `q₃H₃ + q₀H₀ + q₁H₁`, a point of the
   unit sphere. It is the expectation of `σ_z⊗H₃ + σ_y⊗H₀ + σ_x⊗H₁` in a spin state. So `|⟨q, Z(ã)h⟩| ≤ ΣS_{ij}ã_i·ã_j` for all `h` and `q` as soon as `1₂⊗S⊗1₃` dominates that operator. It splits into two real blocks
   of size 3·459.
3. Every error is a sum of terms `2c|x(ã)||y(ã)| ≤ c(t|x|² + |y|²/t)` with a chosen `t > 0`.

By fact 1 with `S^p` for each square and `S^M` for the multiplier, fact 2 with `T^p`, and fact 3, (2) is at least `Σ G_{ij}ã_i·ã_j` with one real symmetric matrix

    G = 𝒢 − δΣ_pS^p − S^M − Σ_pT^p − (diagonal and low-rank forms from the errors and from m).                    (3)

The 486 squares form 15 classes under the 96 symmetries of a window. `S^p` and `T^p` are given for one square of each class and moved by the symmetries.

**Certificate.** For the [table](../../tests/review131/table131.txt), the [program](../../tests/review131/window131.py) verifies in integers `S^p ± iA^p ⪰ 0`, `S^M ± iμ̄M ⪰ 0`, both spin blocks for each `T^p`, and

    G ⪰ 1/50.

So (1) holds, with `(1/50)Σ_windows|ã|²` to spare, and Theorem U40 follows by section 2. ∎

Nothing depends on how the table was found, which was a floating-point search outside the repository.

## 6. How it was checked

| Item | Check |
|---|---|
| Geometry, `s`, `E_ℓ`, `v_ℓ` | rebuilt here; all 459 rows equal the tables of the second reader, whose program shares no code with these |
| Matrices `A^p`, `Z^p` | [second program](../../tests/review131/recon131.py): read off from quaternion products with one infinitesimal curvature; equal to the first program up to one unit in 10¹¹ on the classes compared |
| Strips of section 4 | the second program checks that they reproduce the linear gauge maps exactly, on every link and site |
| `S`, `T`, `G` | tested by both programs, with different elimination orders and scales |
| Damaged programs and tables | [replay test](../../tests/test_ym4_review131.py), all rejected |

A positivity test is an integer square root `LLᵀ` with its remainder bounded row by row, and an eigenvalue reserve above that remainder and above all rounding.

**What agreement of the two programs does not show.** `recon131.py` derives the first-order matrices again, but it takes the second-order allowances of section 4 from this note. The
false estimate of the first version was in both programs. The allowances rest on the proofs of section 4 and on the reading of 29 December, not on the agreement. The [replay test](../../tests/test_ym4_review131.py) now also tests
the charge of squares across two faces with exact integers at one angle, and rejects the first version of it.

Outside the repository, in floating point and not as evidence: every first-order term was compared with exact nonlinear values. The reader of 29 December wrote separate code and compared every allowance with
exact fields at largest angle 1/40, some of them pushed towards the worst case. After the repair none is exceeded; the closest are 1.000 (opposite links), 0.998 (`|Z₀|`) and 0.990 (`d_ℓΔ`). The exact window form stayed at least 0.046 above the
certified matrix, and its lowest value found is 0.084 per `|ã|²`. The first version of this note said 0.15; that number was not reproduced and is withdrawn. An earlier version of the search had a wrong relative
sign between the curl and pair terms. All numbers here were computed after that correction.

## 7. What the reader of 29 December did and did not check

Derived again, in agreement: all of section 4 except the squares across two faces, the corner bound of section 3, section 2 with (1) and `m`, and section 5 including the counts on a coarse torus of side four. Read, not derived again:
`‖E(fu)‖ ≤ 3.06δ` inside the proof of `κ = 89/100`, and `E_ℓ` for links across the middle face. Not reviewed: the D3M note as a whole, VOL14-C, and Result B of Review 128 beyond its arithmetic.
No constrained stationary background was simulated; the test used arbitrary fields and multipliers up to `μ̄`, which is more than the proof needs.

**Dependencies.** The D3M face estimate, AI-written with human review pending, VOL14-C, and the two readings cited above, themselves AI texts.

## 8. What stops it short of 1/30

The search has not been repeated between `1/40` and `1/30` with the corrected charges. Earlier runs at `1/36` and `1/30`, which still had the wrong sign described above, found no margin. At `1/30` the errors of second order are then of
the size of what the first-order terms leave. This limits the method, not the inequality.
Two savings are known: combining the squares across two faces with the multiplier in windows of four blocks, and smaller second-order allowances.

## 9. Correction of 29 December 2026

**What was wrong.** Section 4 quoted Review 130 for the squares across two faces and lost the real part `2(1 − cos θ)` of the matrix `J`. The bound `−δΣ|a_ℓ|²` that followed is false, by 1.4 per cent at `1/40`.
Both programs used it. It was found by the reader of 29 December and confirmed by the author in two ways, from the 4 × 4 matrices and from group elements.

**What it changes.** The charge is `δ + 2δ²` now. The table is the same, and the window matrix still passes with `1/50` to spare on every link. Theorem U40 is unchanged. Reviews 129 and 130 are not affected:
they use `δ + 3δ²` for a square, and Theorem W⁺ was right. The first receipts, frozen on 28 December, stay in the repository and are **superseded**.

## Remark of 31 December 2026: a missing test in the second program

`recon131.py` does not test that the free parameters `mean amplitude`, `curls` and `reference` of the table are positive, as `2|x||y| ≤ t|x|² + |y|²/t` needs. A forged table with negative values can pass it. The first program tests this and refuses such tables, and the stored table has positive values only, so **the result stands**. "Two programs" was a weaker safeguard here than stated.
Found by a second AI agent; shown, tested and repaired in [Review 139](NOTE-YM4-LARGER-RADIUS-R139-20261231.md), section 5. The frozen program is not changed.
