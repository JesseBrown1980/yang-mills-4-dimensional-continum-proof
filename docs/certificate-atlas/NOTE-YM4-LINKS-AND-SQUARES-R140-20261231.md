# A convex set on which, for the measure cut off there at the coupling 9⁷, every component of every link and square has a standard deviation of at most one eighth of its bound (Review 140, 31 December 2026)

**Status.** Written proof with an integer certificate. It continues Reviews [137](NOTE-YM4-SMALL-FIELDS-R137-20261230.md) and [139](NOTE-YM4-LARGER-RADIUS-R139-20261231.md); notation as there.
Written by an AI. A second AI agent of the same kind read the draft on 31 December, derived sections 2 to 7 on its own before it opened the programs, and recomputed every printed constant ([report](../../reviews/140-SECOND-READING-20261231.md)): *correct after small repairs, no false estimate*. The repairs are carried out (section 10). It then read this note and the programs of this review (section 11 of the report): *the theorem is correct, every number of section 8 is right*; it asked for two better passages in section 6 and smaller changes, made since. **No human review and no external review.**
`YM4-27S` asks for a floor at the angle 1/30 and stays **OPEN**; so do `YM4-27` and the continuum. The checked range in `β` does not change.

## 0. What is new

Reviews 137 and 139 use a cube `|z_ℓ| ≤ R` and the **worst** floor of the second derivative. The yardstick "eight standard deviations fit" then asked for `β ≈ 1.6·10⁸`, a factor 34 above the target `9⁷ = 4782969`. Three things were wasted.

1. The angle of a square was bounded by four links, `4R`, although a typical curl is much smaller than four typical links. So the set is now cut by the squares as well.
2. The fluctuation of **one** link is not governed by the lowest eigenvalue of the window matrix but by one entry of its inverse: 1.64 against 9.96 for the table used here.
3. The background has angles `1/B` far below the angle of the table. So the multiplier and the gradient at the background are small.

With these changes the yardstick is met at `9⁷`, for the measure cut off at the set. What this does not say is in section 1.

## 1. Statement

The coarse torus has even side, at least four. `U` is a constrained stationary background with fine angles at most `1/B = 1/360`. **Its existence is assumed**; coarse fields without such a background are not treated.
Coordinates `z ∈ Z`, `a(z) = z + τy(z)`, `F(z) = S(U exp a(z))` as in Review 137, section 3. For a square `p` with corners `x, x+e_a, x+e_a+e_b, x+e_b` let

    Φ_p(a) = Ad(U_{(x+e_a,b)})⁻¹a_{(x,a)} + a_{(x+e_a,b)} − a_{(x+e_b,a)} − Ad(U_{(x+e_b,a)})⁻¹a_{(x,b)},

the first variation of the square at `U`, a linear map into `R³`. Put

    Ω = { z ∈ Z : |z_ℓ| ≤ R for every link, |Φ_p(z)| ≤ r for every square },    R = 1/173,  r = 1/205.

`Ω` is convex and contains 0 in its interior.

**Theorem.** (a) `F` is strictly convex on `Ω`, uniformly in the volume, and `z = 0` is its only stationary point there. The map `z ↦ U exp a(z)` is injective on `Ω` modulo gauge transformations equal to 1 at the block centres. The conditional Haar measure has a density `𝒥` there with `D² log 𝒥 ≤ K‖w‖²`, `K < 370`.
(b) Let `β ≥ 9⁷` and `T = D²F(z) − β⁻¹D² log 𝒥(z)`. For all `z ∈ Ω`, `w ∈ Z`, unit vectors `n ∈ R³`, links `ℓ` and squares `p`

    (n·w_ℓ)² ≤ c_ℓ T[w,w],    (n·Φ_p(w))² ≤ c_p T[w,w],    64 c_ℓ ≤ 9⁷R²,   64 c_p ≤ 9⁷r².

(c) So for `β ≥ 9⁷` the probability measure on `Ω` with density proportional to `e^{−βF}𝒥` is log-concave. Every component of every `z_ℓ` has standard deviation at most `R/8`, every component of every `Φ_p(z)` at most `r/8`. For `f = n·z_ℓ`, `P(|f − E f| ≥ t·R/8) ≤ 2e^{−t²/2}`; the same with `r` for `f = n·Φ_p(z)`.

(c) follows from (b): Brascamp–Lieb on a convex set gives `Var f ≤ E⟨∇f, (βT)⁻¹∇f⟩ ≤ c/β`, since `⟨∇f, T⁻¹∇f⟩` on `Z` is the supremum of `(∇f·w)²/T[w,w]`. The tilt by `e^{sf}` does not change the second derivative, so `(log E e^{sf})'' ≤ c/β`, which gives the tail.

**What this is not.**
* It is a statement about the measure **cut off at `Ω`**. Nothing is said about fields outside `Ω`, or about the mass that the full conditional measure gives to the outside.
* The **mean** `E f` is not bounded. Without such a bound the tail does not show that typical fields lie well inside `Ω`.
* The bounds are for **one component**; `R` and `r` bound the length of three. The length has a root mean square up to `√3` times larger.
* Nothing is said about all links at once, about a second step, or about the continuum. The number 8 is a choice.

## 2. The field at a point of Ω

`X` bounds `|a(z)|_∞`, `Y` the correction `|y_f|`. By the lemma of Review 139, section 3, `Y = ν₂R²/(2α)`, `ν₂ = 5321/81`, `α = 1 − Λ_B − (635/81)X`, `X > R + Y`. The frames `κ_f`, the midpoint velocities `τ` and the reference values belong to `U`, so `Λ_B` is the constant `Λ` of Review 135 at the angle `1/B`, and `Δ_B = (101/100)/B`.

**Squares.** Along `U exp(ta)` the square changes with speed `|Φ^t_p(a)|`; `Φ^t` has `Ad(e^{−ta'}U⁻¹)` in place of `Ad(U⁻¹)` in its two carried terms. So its distance from the value at `U` is at most `|Φ_p(a)| + 2X²`. And `Φ_p(a) = Φ_p(z) + Φ_p(τy)`:
* without a crossing link the last term is 0;
* two links that cross the same face carry one common midpoint velocity: `|Φ_p(τy)| ≤ (d_A + d_C + 2min(d_B,d_B'))Δ_BY ≤ 5Δ_BY` (Review 137, step 2);
* a square across two faces (a *corner*): its four links cross four different faces, `|Φ_p(τy)| ≤ 4Y`.

So the angles of `W = U exp a(z)` are at most `θ_f = 1/B + r + 2X² + 5Δ_BY` for the first two kinds and `θ_c = 1/B + r + 2X² + 4Y` for corners, both below `δ = 1/72`: **the certificate applies at `W`.**
Read from another corner a square is conjugated by at most two links, and the difference to the background changes by at most `(2/B)X` for each. So, read from any corner, a square changes by at most `Δ_f = r + 2X² + 4X/B + 5Δ_BY`, or `Δ_c = r + 2X² + 4X/B + 4Y` at corners.

**Multiplier.** `μ(W)` is defined by `D(S∘exp_U)(a)[τy] = ⟨μ, A(a)y⟩` (Review 137, section 3), and `⟨Y,A(a)κYκ⁻¹⟩ ≥ α|Y|²`. The 54 corners at a face contain one crossing link of it. The 54 squares with two give `⟨Im W_p, D⟩`, `|D| ≤ |D_U| + 4X`, `Σ|D_U| ≤ 198Δ_B`. Hence

    α|μ(W)| ≤ 54θ_c + θ_f(198Δ_B + 216X),
    α|μ(W) − μ(U)| ≤ 54(Δ_c + X/B) + Δ_f·198Δ_B + θ_f·216X + |μ(U)|(635/81)X,

with `|μ(U)| ≤ (54/B + 99Δ_B/B + 24Δ_B²/B)/(1−Λ_B)`; `X/B` is the effect of `J(a)` on a square of angle `1/B`.

**Gradient.** `D𝓛(U) = 0`. So in the velocity on the link `ℓ` the gradient of `𝓛 = S − μ(W)·g` at `W` is at most

    γ_ℓ = [6(Δ + X/B) + |μ(U)|n_ℓX + |μ(W)−μ(U)|m_ℓ]·(1+X²),    Δ = Δ_f inside a block, Δ_c on crossing links.

## 3. What the window certificate gives

The [table](../../tests/review140/table140.txt) at `δ = 1/72` has reference share 1/500 and is accepted for every `|μ_f| ≤ (960/1000)μ̄♯`, with `9948058179/10¹¹` to spare on every window link; `μ̄♯` is the sharper bound of [Review 135](NOTE-YM4-ANGLE-ONE-THIRTY-THIRD-R135-20261230.md). That the allowance may be **below** `μ̄♯` is the use of the small background.
By Review 131, sections 3 to 5, and Review 137, Theorem 1: for `ξ̂` in the slice of `W`, `D²𝓛(W)[ξ̂,ξ̂]` is at least the sum over windows of `⟨ã, Gã⟩`, plus terms that the proof drops because they are not negative. One of them is needed. For a corner `p`, Review 131, section 4, gives `D²S_p ≥ F_p² − (θ+2θ²)Σ|a_ℓ|²`; the charge is in `G`, and the whole `F_p²` is free. Here `F_p² = ¼Σ_c|w_c|²`, `w_c` the first variation of the square seen from its corner `c`.

Keep back a budget `D = diag(d_i, d_c)`, `d_i = 550/10⁴` on internal and `d_c = 250/10⁴` on crossing links. For every link and every square of the window, with `v` its coordinate or its flat curl, the window programs compute an upper bound `k_v ≥ vᵀ(G−D)⁻¹v`. So, as a matrix inequality,

    ⟨ã,Gã⟩ ≥ d_i|ã_int|² + d_c|ã_cr|² + |v·ã|²/k_v.                                                  (1)

A crossing link lies in one window, an internal link and an internal square in eight. The lending terms cancel in the sum over windows before (1) is used. So for one link or one square at a time

    D²𝓛(W)[ξ̂,ξ̂] ≥ 8d_i‖ξ̂_int‖² + d_c‖ξ̂_cr‖² + Q,                                                      (2)

`Q = |ξ̂_ℓ|²/k_ℓ` for a crossing link; `Q = Σ_{8 windows}|ξ̂_ℓ|²/k` for an internal link; `Q = |λ_p·ã|²/k_p`, or the sum over eight windows, for a square that is not a corner; `Q = F_p(ξ̂)²` for a corner.

## 4. Losses

`w ∈ Z`, `a' = w + τy'`, `ξ = J(a)a'`, `ξ̂ = ξ + D_Wω` in the slice of `W`, as in Review 137, section 4. `|y'_f| ≤ (X/α)Σ n^f_ℓ|w_ℓ|`, `|ω| ≤ XΩ|w|` entry by entry, `σ_ℓ = |ω_x| + |ω_y|`.

**`D_Wω` itself.** Let `e = T_Wξ − T_Uw`, `|e_ℓ| ≤ C_ℓX|w_ℓ|`. From `B*(T_Wξ + G_Wω) = 0` and `B*T_Uw = 0` follows `Bω = −Π(e + (G_W−B)ω)`, `Π` the orthogonal projection onto the range of `B`. So `G_Wω = −Πe + (1−Π)(G_W−B)ω`, and

    ‖D_Wω‖ ≤ qX‖w‖ on every block,    q = max C_ℓ + ‖(frame error)·(|ω_x|+|ω_y|)/X‖ < 10.2.                 (3)

Review 137 used `σ` also here, with a factor of about 67.

**Sum.** `D²𝓛[ξ,ξ] ≥ D²𝓛[ξ̂,ξ̂] − Σγ_ℓ(2|ξ_ℓ|σ_ℓ + 3σ_ℓ²)` and `D²F(z)[w,w] ≥ D²𝓛[ξ,ξ] − (7/10)Σγ_ℓ|a_ℓ||a'_ℓ|²` (Review 137, steps 5 and 6). On internal links `‖ξ̂‖² ≥ (1 − 2X² − 2qX)‖w‖²` by (3); crossing links as in Review 137. The term `β⁻¹D² log 𝒥 ≤ (K/β)‖w‖²` is taken from the same budgets. What is left is a `2×2` form in `‖w_int‖`, `‖a'_cr‖`, and it gives

    T[w,w] ≥ Q + f_i‖w_int‖² + f_c‖w_cr‖²,    f_i = 900/10⁴,  f_c = 60/10⁴.                              (4)

This proves (a) except for the density.

## 5. One link

`n·w_ℓ = (J⁻ᵀn)·(ξ̂ − D_Wω)_ℓ − n·(τy')_ℓ`, `|J⁻ᵀ| ≤ 1+X²`, `|D_Wω|_ℓ ≤ σ_ℓ`. So `|n·w_ℓ| ≤ (1+X²)|ξ̂_ℓ| + X·Σ_k(row_ℓ)_k|w_k|`; `row_ℓ` has the entries `(1+X²)(Ω_{xk}+Ω_{yk})` and, for a crossing link, `n^f_k/α` in addition. By Cauchy–Schwarz with (4)

    c_ℓ = (1+X²)²k_ℓ + X²|row_int|²/f_i + X²|row_cr|²/f_c,    with 1/Σ_{8}(1/k) in place of k_ℓ for an internal link.

## 6. One square

Write `|·|_T` for the smallest constant with `|·| ≤ constant·√T`. So `|w_ℓ|_T ≤ √c_ℓ`; `|y'_f|_T ≤ Y'` and `|ω_c|_T` by Cauchy–Schwarz with (4); `|ξ̂_ℓ|_T ≤ √k_ℓ` by (4) with the `Q` of that link in one window. For a row put `N(row)² = |row_int|²/f_i + |row_cr|²/f_c`; then `Σrow_k|w_k| ≤ N(row)·(f_i‖w_int‖² + f_c‖w_cr‖²)^{1/2}`. Four steps lead from `Φ_p(w)` to the certificate, read from a corner `c` of the square:

1. Another corner instead of `x`: `(2/B)|w|` for each of at most two links.
2. `Φ_p(w) = Φ_p(a') − Φ_p(τy')`; the last term as in section 2, now with `y'`.
3. `U` against `W` and `a'` against `ξ = J(a)a'`: at most `X(3|a'_1| + |a'_2| + |a'_3| + 3|a'_4|)`: a factor 1 from `J(±a)`, and 2 more for the two carried velocities.
4. `ξ = ξ̂ − D_Wω`: a gauge transformation changes the variation of the square seen from `c` by the commutator of the square with `ω_c`, at most `2δ|ω_c|`.

**Corner.** Here `c` is the corner with the smallest `|w_c(ξ̂)|`, which is at most `F_p(ξ̂)`. **It depends on `w`**, so every term is bounded for all four corners, and `|ω_c|` by its largest value over all sites. The four lifts of step 2 and the term of step 4 have the form `Σrow_k|w_k|`. They and `F_p` are estimated **together**: by (4) with `Q = F_p²`, `F_p + Σrow_k|w_k| ≤ √(1+s²)√T` for every `s ≥ N(row)`. Take `s = Y'_4 + 2δ·max_c N(row of ω_c)`, `Y'_4 = N`(the four lifts together); each of the four blocks at the corner sees two of the faces. The bounds `|·|_T` alone, which may use `Q`, would only give `1 + s`. So

    √c_p = √(1+s²) + (8X + 4/B)(√c_cr + Y').

**Other squares.** Here the best corner is chosen. Compare with the flat curl in the window frame. The frames of a window see squares inside its blocks and at its face, so with `Δ = (101/100)θ_f` the two velocities next to `c` turn by at most `(d_i + 2d_j)Δ`, the other two by `d_jΔ`. `|w_c(ξ̂)| ≤ |λ_p·ã| + Σ(…)|ã_i|`, `|λ_p·ã| ≤ √k_p√T`; a square inside a block is seen by eight windows. The sum of all terms is `√c_p`.

## 7. The density

As in Review 137, section 5, with one sharper step. If `U exp ã` is the gauge transform of `U exp a` by `h = e^η`, `|η| ≤ 8.1X`, then along `e^{sη}` the coordinate `a(s)` runs from `a` to `ã` with constant speed `|Ad(e^{−a}U⁻¹)η_x − η_y| ≤ 16.2X`. It stays below `9.1X`, so the logarithm is defined. **Both ends** have length at most `X`, so the mean over `s` of `|a(s)|` is at most `X + 16.2X/4 = 5.05X`, and the mean of `|J⁻¹(±a(s)) − 1|` at most `(101/100)·5.05X`. Review 137 used `18X`. The contraction is below 0.39. The bound `K` is the formula of Review 137 at the new `X`.

## 8. The numbers

[set140.py](../../tests/review140/set140.py) computes every constant in rational numbers and integers from the output of [window140.py](../../tests/review140/window140.py). [own140.py](../../tests/review140/own140.py) does it again without shared code, from the output of [recon140.py](../../tests/review140/recon140.py). The two window programs build the matrix `G` in different ways and find the 945 constants `k_v` in different ways: one factor with exact residual, or an approximate inverse with exact residual. They agree to 0.02 per cent.

| | |
|---|---|
| `X`; angles of `W`: squares at a face or inside, corners | 0.00695; 0.00777, 0.01240, allowed 0.01388 |
| multiplier, allowed; its change; largest `γ` | **0.7251 of 0.7443**; 0.579; 0.618 |
| losses inside a block: second order; from (3) | 0.142 and 0.062, of 0.440 |
| contraction; `K` | 0.382; 369.1 |
| `c_ℓ` internal, crossing | 0.224; 2.258 |
| `c_p` corner, face, inside | 1.448; 1.625; 1.263 |
| links: `8√(c/9⁷)`, allowed | **0.005497 of 0.005780** (4.9 per cent of room) |
| squares: `8√(c/9⁷)`, allowed | **0.004663 of 0.004878** (4.4 per cent) |

The same settings pass down to `β = 4.38·10⁶`. The first program also tests eleven numerical conditions of Review 137 at the new `X` and prints both sides.

## 9. What was tested in floating point (not evidence)

By the second reader, **for the first draft**: backgrounds with largest angle 1/480, `R = 1/170`, `r = 1/177`, an earlier table at 1/72, coarse side two, where the theorem is not claimed. Nothing was measured at 1/360 or in the set of section 1.

| Item | Outcome |
|---|---|
| section 3 with the real window matrices of the first table: lowest eigenvalue on the slice of `D²(S−μ·g)` minus all windows minus `ΣF_p²` over corners, at least 0 needed | 0.145 at a background, 0.131 after pushing a field of angle 1/72 with the full multiplier |
| true value of the constants, at 0 and at points pushed to the boundary of the first set | crossing link 0.277, internal link 0.095, corner 0.481, face 0.494, inside 0.499 |
| estimates for one square (angle, other corner, step 3, step 4 of section 6) | reached to 0.9999, never exceeded |
| change of a square on the lattice, multiplier, gradient, `D_Wω` | 0.97, 0.48, 0.51, 0.10 of their bounds |

So the proved constants are still 2 to 8 times too large.

## 10. The second reading

| Finding | Repair |
|---|---|
| Nothing tied the window constants to their table: with an allowance typed by hand the reader got a false PASS (no stored result was affected) | the window programs print digest, angle and allowance of the table; the constants programs read them and ask for the full acceptance of the table |
| The statement left out the coarse side, the existence of `U`, the one component, all links at once; title and introduction claimed too much | section 1, title, section 0 |
| Seven of the reader's 18 damages of the first program were not noticed, among them four removed guards | the guards of the angles, the multiplier, the floors, the lift, the frame equation, the block operator, the injectivity, one of the eleven conditions and the final test now have a case that they must refuse; the conditions are printed |
| Unused room at the corners: one Cauchy–Schwarz for `F_p` and the lifts | adopted, section 6; the corner constant of the first draft was 2.35. Also adopted: `θ_f` for the frames of a window |
| Four slips in the text | corrected |
| Second look: the joint estimate at a corner did not follow from the definition used, and the corner depends on `w` (the programs did both right) | section 6 rewritten; no number changes |

Not derived again by the reader: the second-order allowances of Review 131, VOL14-C, D3M and Review 128. A false allowance there would be in both window programs.
