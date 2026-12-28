# Review 129 — a uniform floor for the full second variation at fine angles up to 1/100

**Class: written proof with an exact integer certificate.** Written by one AI on 27 December 2026 and read by a second AI, the
operator's, on 28 December 2026. **No human review and no external review.** [Replay targets](TARGETS-YM4-R129-20261227.md),
frozen before the programs. The frozen targets and receipts still say "no second reader", which was true when they were frozen.

**The second reading.** [The report](../../reviews/129-SECOND-READING-OF-PR-347-20261228.md) found no blocking mathematical error in
Sections 2 to 5. Its program takes only the two parameter tables from this one, rebuilds the lattice, the paths and both matrices, and
finds 459 positive pivots for each on the full space, without the reflection classes. Both rounded matrices agree entry for entry. The
writer of this note reran it with the same output. That program uses a rational-number library that the
[integer-only gate](../../scripts/no_float_gate.py) does not admit, so it is recorded by digest and not kept here: SHA-256
`6d675aa48adefd3cd4253e036ce5d21d9c266fcb76e04714f3d9ca169215a857`. The same AI contributed to Review 128, so this is a second
reading of Review 129 only. The last section of the report proposes an extension to `1/90`. It is not part of this result.

**What it does not do.** `YM4-27S` asks for a uniform floor at angles up to `1/30` and stays OPEN. This covers `1/100`. No
endpoint moves from `β ≤ 17/50`, no node is added or changes status, and the continuum mass gap stays OPEN.

## 1. Statements

Notation is that of [Review 128](NOTE-YM4-COULOMB-LOCALITY-20261227.md): blocks of side three, the VOL14-C path mean, the
block-local Coulomb slice, right exponential variations `U_ℓ exp(s a_ℓ)`, `S = Σ_p(1 − Re U_p)`, and

    F²(a) = Σ_p F_p²,   F_p² = ¼ Σ_c f_c²,   f_c = |D P_{p,c}[a]|   for the four starting corners c,

so that `⟨z, H_ref z⟩ = F²(Tz)`. All fine plaquette angles are at most `δ`.

**Theorem W.** For every background and every variation `a`,

    D²S(a,a) ≥ (1 − δ²/2) F²(a) − (6δ + 18δ²)|a|².

**Theorem U.** Let `δ ≤ 1/100`. At every constrained stationary background on the block-local Coulomb slice,

    H_aug ⪰ (2/5) H_ref,      H_aug = T*(D²S − Σ_f μ_f·D²g_f)T.

**Floor.** Let `δ ≤ 1/100`. On the same slice, with no stationarity, `F²(a) ≥ (1/5)|a|²` whenever `La = 0` and `G_U*u = 0`.

**Consequence.** Result B of Review 128 assumed `H_aug ⪰ ρH_ref`. For `δ ≤ 1/100` and an even coarse side of at least four it
now holds with `ρ = 2/5` and no further assumption: the inverse of `H_aug` between blocks `Y` and `X` has norm at most
`1000 (640/641)^dist(X,Y)`.

The earlier uniform result, in [Review 52](../../reviews/52-SIGNED-PATH-REVIEW-AND-CONSTANT-FIELD-SLOPE-2026-12-15.md), is a floor
`0.50979` in the tree slice at angles up to `1/150000`. The slices and the reference forms differ, so the two floors are not
the same number. The angle range is 1500 times wider.

## 2. Theorem W

Read the loop from corner `c` as `P = U₁^±U₂^±U₃^±U₄^±` and carry each signed velocity to the end of the word, giving imaginary
`v₁,…,v₄` with `|v_i| = |a_i|`. Then `P(s) = P·∏ exp(s v_i)`, so

    P″ = P(−|w|² + 2 Σ_{i<j} v_i × v_j),   w = Σ v_i,   |w| = f_c.

With `P = cos θ + n sin θ`,

    D²S_p = cos θ · f_c² + 2 sin θ Σ_{i<j} x_ij,    x_ij = n·(v_i × v_j).

This holds for each corner, so average it. Starting at corner `c` moves the links `i < c` to the end of the word and turns
their velocities by `Ad(P)`, which fixes `n`. A pair on the same side of the cut keeps `x_ij`. A pair separated by the cut
changes sign up to an error of at most `2 sin θ |v_i||v_j|`. The pair `i < j` is separated by `j − i` of the four cuts, so its
mean coefficient is `1 − (j−i)/2`: one half for neighbours, zero for opposite links, minus one half for the pair `(1,4)`. Hence

    D²S_p ≥ cos θ F_p² − sin θ (|v₁||v₂| + |v₂||v₃| + |v₃||v₄| + |v₄||v₁|) − sin²θ Σ_{i<j}(j−i)|v_i||v_j|
         ≥ cos θ F_p² − (sin θ + 3 sin²θ) Σ_{ℓ∈p}|a_ℓ|².

Every link lies in six plaquettes. ∎ The averaging is what replaces the 18 of the earlier Wilson loss by 6. The inequality is
also checked on 4000 exact integer instances.

## 3. The multiplier

`DS = Σ_f μ_f·Dg_f`, `g_f = Im(C_f⁻¹V_f)`. Test it on the face lift `RY`, supported on the 27 crossing links of `f`, for which
`L_{f′}RY = 0` when `f′ ≠ f`. A square with one link in the face gives at most `δ|Y|`, and there are 54. A square with two
gives the difference of two transports of `Y`, at most `2kδ`, times `sin θ ≤ δ`, where `k` counts the later letters of the
target tree. Over the other 54 squares `Σ2k ≤ 180` for every direction. The [D3M](NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md) face
estimate bounds the inverse of `L_fR`, so

    |μ_f| ≤ μ̄ := (54δ + 180δ²)/(1 − 7225δ²/72).

## 4. One window: two neighbouring blocks

Fix a face, say in direction 0, from the block at `0` to the block at `3e₀`. The window has 459 links, 486 squares and 160
noncentral sites. Everything below is done in a frame chosen for this window. Norms do not depend on the frame.

**Frame.** Let `b₁ = e₀`, `b₂ = 2e₀` be the ends of the middle link `g`. For a vertex `v` let `M_v` be half the mean of the shortest
path products from `b₁` plus `g` times half the mean from `b₂`, and `Q_v = M_v/|M_v|`. Any two of these products differ by at most
12 plaquette swaps: compare them from the base farther from `v` along the axis, where both become shortest words with at most three
axial and three transverse letters, after one cancellation if needed. So `|M_v| ≥ 1 − 72δ²`. For a link `ℓ = (v,i)` and a base `b`, mark a uniformly chosen letter `±e_i` in a uniform
word to the farther endpoint and move it to the end. Deleting it leaves a uniform word to the nearer endpoint, and on average it
passes half of the letters of the other axes. Averaging the two bases, `|M_vU_ℓ − M_{v+e_i}| ≤ d_ℓ δ` with

    d_ℓ = ½ Σ_{j≠i} |v_j − m_j|,    m = (3/2, 0, 0, 0),    d_ℓ ≤ 9/4.

So in the frame every link has angle at most `d_ℓ Δ`, `Δ = (126/125)δ`. The factor covers `1/|M_v|` and the passage from
chord to angle. Links on the axis have `d_ℓ = 0`, so the straight path `P₀` between centres is exactly `1`.

Let `ã_ℓ` be the velocity carried to the midpoint of its link. A half link turns it by at most `d_ℓΔ`, a whole one by at most `2d_ℓΔ`.

**Curl.** Carry the velocities of a square to the corner opposite the start. Then `f_c = |λ·ã + e_c|`, `λ·ã` the flat signed sum. The two
links touching that corner contribute `d_ℓΔ|a_ℓ|` to `|e_c|` and each of the others `(2d_{ℓ′} + d_ℓ)Δ|a_ℓ|`, with `ℓ′` the link it is
carried along. For any `0 < η < 1`,

    F_p² ≥ (1 − η)|λ·ã|² − (1/η − 1)·¼Σ_c|e_c|²,    |e_c|² ≤ (Σ g)(Σ g|a|²).

**Coulomb condition.** At a noncentral site `0 = (G_U*u)_v` gives `|flat divergence of ã| ≤ Σ d_ℓΔ|a_ℓ|`.

**Mean condition.** Write a path as `P = p_i·S_i`, split at the midpoint of its `i`-th link. In the frame
`DV[a] = E Σ_i σ_i p_i ã_i S_i =: Z`, and `Im(C⁻¹Z) = 0` means `Z = yC` with `y = Re(C⁻¹Z) = −E(b_P·v_P)`, `b_P = Im(C⁻¹P)`. Let `n_P` be the
number of squares between `P` and `P₀`; its mean is `n̄ = 20/3`. Then `|P − 1| ≤ n_Pδ`, `|C − 1| ≤ n̄Δ`, `|b_P| ≤ (n_P + n̄)Δ`, and

    |E Σ_i σ_i ã_i| ≤ Δ E Σ_i min(D_P, 2min(|p_i|,|S_i|) + n_P)|a_i| + n̄Δ² E (n_P + n̄) Σ_i|a_i|,

where `D_P` is the sum of the deviations along `P` and `|p_i|, |S_i|` stand for the sums along the two parts. The two entries of the
minimum come from `p ã S` directly and from `(p ã p⁻¹)P`, or its mirror image.

**Second variation of the mean.** `D²V[a,a] = E(Σ_i p_iã_i²S_i + 2Σ_{i<j}σ_iσ_j p_iã_i m_{ij} ã_j S_j)`. Since `ã_i²` is a negative scalar,

    Im(C⁻¹D²V[a,a]) = Σ_{ℓ,ℓ′} M_{ℓℓ′} ã_ℓ × ã_ℓ′ + error,

with `M` antisymmetric, the mean over paths of the ordered pairs. Positions along a path are counted separately: 2618 of the 10473
paths pass some link twice, and both passages keep their error terms even where their contributions to `M` cancel. The error is at most `Δ Σ B_{ℓℓ′}|a_ℓ||a_ℓ′|`, with
`B` the path mean of `n_P + n̄` on the diagonal and `n̄ + min(D_P, n_P + 2min(|p_i|,|S_i|) + 2min(|p_j|,|S_j|))` off it. In the last expression each of the two insertions
is carried to its own nearer end. This is consistent, because for `i < j` the parts `p` grow and the parts `S` shrink along the path, so
the case where `i` goes to the end and `j` to the start does not occur. For any positive `t`,
`Σ B|a||a| ≤ Σ_ℓ (Bt)_ℓ/t_ℓ |a_ℓ|²`.

**Colour.** For a unit vector `n`, split `ã` into its part along `n` and a complex vector `ζ ∈ ℂ^459` for the other two components. Then
`n·Σ M ã×ã = ζ*(−iM)ζ`. So if `X` is real symmetric and `X + iμ̄M ≻ 0`, then `Σ X_{ℓℓ′}ã_ℓ·ã_ℓ′ − μ·Σ M ã×ã ≥ 0` for every
`|μ| ≤ μ̄`, by complex conjugation and convexity.

## 5. Summing the windows

Give each square inside a block a share in each of the eight windows that contain the block, adding up to one, and each link a share
`τ` in those windows adding up to at least `6δ + 18δ²`. A square or link that crosses one face belongs to that face's window. The 54
squares per block that cross two faces enter only through their loss in Theorem W, since `1 − δ²/2 − ρ > 0`. Shares depend only on
the distance to the mid-plane and the sorted transverse distances. A single link share may be negative. Only the sum over windows
matters, since the frame of each window preserves `|a_ℓ|`.

For `a` in the slice add `K_G` times (squared flat divergence minus its bound) and `K_L` times (squared flat mean minus its bound).
Both are nonpositive. The result for one window is a real symmetric matrix `X` on 459 links, and

    D²S(a,a) − Σ_f μ_f·D²g_f(a,a) − ρF²(a) ≥ Σ_windows [ Σ X ã·ã − μ_f·Σ M ã×ã ].

**Certificate.** For `δ = 1/100`, `ρ = 2/5` and the table in [the program](../../tests/review129/window129.py), `X + iμ̄M ≻ 0`. Entries are rounded to
integers over `10⁷`, with the largest possible rounding error subtracted from the diagonal. The matrix commutes with the three transverse
reflections, which split it into classes of 112, 68, 68, 40, 68, 40, 40 and 23. Fraction-free elimination over the Gaussian integers gives
459 positive pivots. This proves Theorem U at `δ = 1/100`, and a smaller `δ` satisfies the same hypothesis. ∎

The link shares in the table add up to `0.0249` more than needed, so the difference is in fact at least `(249/10000)|a|²`.

**Floor.** The same matrix without the loss and multiplier terms, with shares `τ` adding up to `1/5`, is certified with its own table. ∎

## 6. How it was checked

| Part | Check |
|---|---|
| Matrix inequality | integers only, normal and optimised modes agree |
| Frame deviations, mean, pair form | recomputed by [a second program](../../tests/review129/inputs129.py) from explicit words and a recursion, no shared code |
| Theorem W | the same second program, 4000 exact integer instances, no violation |
| Table of parameters | found by floating-point search outside the repository; nothing depends on how it was found |
| Twelve damaged programs, one damaged receipt | [replay test](../../tests/test_ym4_review129.py), all rejected |

Outside the repository, in floating point, each error bound of Section 4 was also compared with the actual quantity at random,
coherent, sign-changing and alternating window fields at `1/100` and `1/30`. None was exceeded, and the frame bound was attained to within
one per cent. This is not evidence for the theorem. A mistake in Sections 2 to 5 would not be caught by the integer check, so these
are the sections that need a second reader.

**Dependencies.** The D3M face estimate, AI-written with human review pending, and VOL14-C.

## 7. What stops it short of 1/30

* The window argument itself. With all errors included, the floating-point search still closes at `1/92` and fails at `1/90`
  for this form of the estimates. Added 28 December 2026: [Review 130](NOTE-YM4-ANGLE-ONE-NINETIETH-R130-20261228.md) shortens the
  error terms and reaches `1/90`.
* The plain floor `F² ≥ ½|a|²` cannot come from two-block windows. At zero field their best constant is about `0.44`, measured. The torus value is
  about `0.586`, and it needs the squares that cross two faces.
* At leading order, worst-case signs for both losses give a slope of about 17 to 18, measured on a small torus. At `1/30` that already uses
  up nearly all of the `3/5` available. Reaching `1/30` with `ρ = 2/5` needs either a smaller target, or the use of signs and stationarity,
  which this argument discards. The eight stationary fields measured in Review 128 lost less than a tenth.
