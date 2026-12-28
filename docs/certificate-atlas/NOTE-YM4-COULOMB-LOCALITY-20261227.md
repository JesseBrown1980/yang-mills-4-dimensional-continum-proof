# Review 128 — locality on the block-local Coulomb slice at fine angles up to 1/30

**Class: written proof with certified arithmetic, plus one conditional statement.** The mathematics was supplied by
the operator on 27 December 2026 as a research note written by an AI, with an integer program. It was read here line
by line by a second AI, which found no error and recomputed every finite input with a separate program. **No human
review and no external review are recorded.** [Replay targets](TARGETS-YM4-R128-20261227.md), frozen before the programs.

**What it does not do.** `YM4-27S` stays OPEN. The statement concerns the reference form, not the augmented Hessian.
No uniform `ρ` is established at `1/30`, no measure is estimated, no endpoint moves from `β ≤ 17/50`, no node is added
or changes status, and the continuum mass gap stays OPEN.

## 1. Statement

Keep the [VOL14-C](NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md) blocking map with `b = 3`, the centre-pinned
gauge subgroup and the transported [D3A](NOTE-YM4-VOL14D3A-COVARIANT-FACE-20261126.md) face lift. Replace the condition
that tree variations vanish by covariant divergence zero on internal links at the 80 noncentral sites of each block.
Average the four curl squares that a plaquette has, one for each starting corner. Take a periodic torus of even coarse
side at least four and a background `U` with every fine plaquette angle at most `δ = 1/30`. Fix a block `Y` and put
`W_X = t^dist(X,Y)`.

**Result A.** For every such background, with no stationarity assumption,

    H_ref ⪰ 1/106,      Re(W H_ref W⁻¹) ⪰ 1/400   at t = 201/200.

So the block of `H_ref⁻¹` from `Y` to `X` has norm at most `400 (200/201)^dist(X,Y)`.

**Result B, conditional.** At constrained stationary backgrounds assume `H_aug ⪰ ρ H_ref` with `0 < ρ ≤ 1`, uniformly.
Then for `t = 1 + 1/N` with `N² ≥ 160000/ρ` the weighted augmented form is at least `ρ/400`. With `ρ = 2/5` the inverse
norm is at most 1000 at `t = 641/640`.

**Added 27 December 2026.** [Review 129](NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md) proves the hypothesis with `ρ = 2/5` for angles
up to `1/100` (written proof, read by a second AI, no human review). At `1/30` it stays open.

[D3N](NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md) needed two open inputs, `ρ` and a bound on the off-diagonal
part of `H_aug − H_ref`. Section 8 needs only `ρ`, because it bounds the whole augmented form from above.

## 2. Coordinates

Links are unit quaternions and vary as `U_ℓ exp(s a_ℓ)` with imaginary `a_ℓ`. Put `S = Σ_p (1 − Re U_p)`; the Wilson
prefactor is removed. For a coarse face `f` let `V_f` be the path mean and `C_f = V_f/|V_f|`, held fixed when
differentiating. The constraint is `g_f = Im(C_f⁻¹ V_f)` and `L = Dg`. It has the same zero set and proportional first
derivatives as the normalised one of [D3E](NOTE-YM4-VOL14D3E-FROZEN-DAG-20261126.md).

A tangent is `a = (u, c)`: per block, 216 positive internal links and 108 crossing links, each crossing link belonging
to its source block. A generator `φ` vanishes at block centres, and on internal links

    (G_U φ)_{v,i} = Ad(U_{v,i}⁻¹) φ_v − φ_{v+e_i}.

The slice is `G_U* u = 0`. `G_U` is injective by propagation along a spanning tree, so orthogonal projection picks one
representative of each gauge class; the same gauge variation is applied to the crossing links and `La = 0` is unchanged.

Let `R` be the face lift with its 27 isometries per face, `E = R/√27`, and `v = (1 − EE*) c`. The coordinates are
`z = (u, v)` with `G_U* u = 0` and `E* v = 0`, which is `3(216 − 80 + 108 − 4) = 720` per block. Section 5 recovers `c`
uniquely, `a = T z`. Weights that are constant on blocks commute with both restrictions. The reference is

    ⟨z, H_ref z⟩ = Σ_p ¼ Σ_{j=0..3} |D P_{p,j}(U)[T z]|²,

`P_{p,j}` being the holonomy of `p` read from corner `j`.

## 3. Internal links: the frame

At a vertex `v` of a block let `M_v` be the mean of the shortest path products from the centre and `Q_v = M_v/|M_v|`.
Two orderings of at most four letters differ by at most six plaquette swaps, so `|M_v| ≥ 1 − (6δ)²/2 ≥ r = 49/50`.

For an internal link `(v,i)` let `k_{vi}` be the number of nonzero coordinates of `v` other than `i`. Take a uniform
ordering at the endpoint farther from the centre and move the letter `i` to its end. That costs `k_{vi}/2` swaps on
average, so `|M_v U_{v,i} − M_{v+e_i}| ≤ k_{vi} δ/2`. Normalising is `1/r`-Lipschitz on vectors of length at least `r`,
and `‖Ad(q) − 1‖ ≤ 2|q − 1|`, so in the frames `Q` every internal link satisfies `‖Ad(U′_{v,i}) − 1‖ ≤ k_{vi} δ/r`. The
change of frame fixes centres, preserves norms and intertwines the covariant gradients. It is used only for estimates.

Let `G₀` be the flat gradient, `D = G₀*G₀` and `J_v = Σ_{i: v_i<1} k_{vi}²`. On the 80 noncentral vertices

    160 D − diag(J) ≻ 0      (certified by elimination; 156 is the least integer that works).

Hence `‖(G_U − G₀)φ‖² ≤ 160 (δ/r)² ‖G₀φ‖²`. For `u` in the slice, `⟨u, G₀φ⟩ = ⟨u, (G₀ − G_U)φ⟩`, so the part of `u` along
flat gradients is at most `√160 (δ/r)‖u‖`. On the open block the flat curl `d₀` satisfies `d₀*d₀ ⪰ 2` off the flat
gradients; the certificate is `d₀*d₀ + 2∇∇* − 2 ⪰ 0` on all 216 links. Therefore

    ‖d₀u‖ ≥ √(2(1 − 160(δ/r)²)) ‖u‖ > (5/4)‖u‖.

## 4. Internal links: curl and corners

Write a square as `U₁U₂U₃⁻¹U₄⁻¹`. Transported to the opposite corner, its left logarithmic derivative is

    Ad(U₂⁻¹)a₁ + a₂ − a₃ − Ad(U₃⁻¹)a₄.

On an internal square, in the frames of Section 3, this differs from the flat sum by at most `(3δ/r)(|a₁| + |a₄|)`. A
link sits in those two positions at most three times, so the total error is at most `√6(3δ/r)‖u‖ < ‖u‖/4`.

Starting one corner later conjugates the loop by a link that is itself varying. Since the loop is within `2δ` of the
identity in the adjoint, the transported derivative changes by at most `2δ|a_ℓ|`. With `F_p² = ¼Σ_j f_j²` this gives

    f₀ ≤ F_p + (δ/4)(3|a₁| + |a₂| + |a₃| + 3|a₄|),

and each link lies in at most six squares, so the total is at most `δ√(20·6)‖u‖/4 ≤ ‖u‖/10`. Writing `F_i` for the
internal-square part of the reference energy,

    F_i ≥ (5/4 − 1/4 − 1/10)‖u‖ = (9/10)‖u‖.

## 5. Crossing links: solving for the mean

Split `L = (L_i, L_c)` and put `A = L_c R`, face by face. The [D3M](NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md) estimate
gives `‖A⁻¹‖ ≤ 2592/2303 < κ := 8/7`. Its inputs are the root mean square loop areas `15/2` and `10/3`. Both were
recomputed here from a closed formula: the area of a D3M loop is the sum of the absolute winding areas of its
projections on the six coordinate planes. This also shows that the D3M fillings are the least possible.

Folding the internal occurrences of each link type into one block by the triangle inequality gives a nonnegative matrix
of four rows with denominator 1944 and Gram entries `2809728` and `2529792`, so

    27‖L_i‖² ≤ 27(2809728 + 3·2529792)/1944² < 75.

Each crossing link has weight `1/27`, so `√27 L_c` is a contraction. With `c = v + Ey` the constraint reads
`Ay = −√27(L_c v + L_i u)`, which has one solution; this defines `T`. Since `[A, √27 L_c|_{E*v=0}]` is a contraction,
`v` alone gives a pair `(v, y)` of norm at most `κ‖v‖`. With `i = ‖u‖`, `p = ‖v‖`, `c* = ‖c‖`,

    c* ≤ κ(p + √75 i).

## 6. Crossing links: variation along a face

Use the target-tree frames, in which removing `EE*` subtracts an ordinary mean. The open 3×3×3 face has Poincaré constant
one, so `p` is at most the norm of the nearest-neighbour differences. For parallel crossing links `e, e′` joined by
internal links `L_s, L_t`, the formula of Section 4 bounds `|Ad(L_t⁻¹)a_e − a_{e′}|` by the derivative norm plus
`|a_{L_s}| + |a_{L_t}|` at both corners on the source side. The two corners on the target side cost at most `2δ|a_e|` and
`2δ|a_{e′}|`. Averaging the four costs `δ(|a_e| + |a_{e′}|)/2` per square.

Replacing the transported difference by the ordinary one moves a letter through the later letters of the target tree,
at most `k_j` swaps with `Σ_j k_j² ≤ 3² + 2² + 1² = 14` per target, and so costs at most `2√14 δ c*`. A crossing link has
at most six such neighbours and an internal link lies on at most three faces. With `F_f` the energy of these squares,

    p ≤ F_f + √6 i + (2√14 + √3)δ c* ≤ F_f + (5/2) i + (31/100) c*,

and with Section 5, `p ≤ 2F_f + 9i`. The frame is only a change of basis: no velocity on the tree is set to zero. The 54
squares per block that cross two faces only add energy.

## 7. Result A

Let `F² = ⟨z, H_ref z⟩ ≥ F_i² + F_f²`. For `s = 1, 8`,

    s²i² + p² ≤ [(s² + 81)·100/81 + 4] F²,

below 106 and 200. This is the first floor. Let `D₈(u,v) = (8u, v)` and `H̃ = D₈⁻¹H_ref D₈⁻¹`. By Section 5,
`‖Tz‖² ≤ [1 + κ²(1 + 75/64)](64i² + p²) < 4‖D₈z‖²`, a derivative is at most the sum of its four link norms and a link
lies in six squares, so `1/200 ⪯ H̃ ⪯ 96`.

A lifted face sees two blocks and a square at most the four blocks of a coarse square, so `H̃` has range at most two.
Suppose `m ⪯ H̃ ⪯ M`. For a unit vector the even part in `θ` of the form of `e^{iθD}H̃e^{−iθD}`, `D` being the distance from
`Y`, is a polynomial `g(cos θ)` of degree at most two with values in `[m, M]` on `[−1, 1]`. At `x = cosh(log t)` it is the
form of `Re(W H̃ W⁻¹)`. Interpolating at `1, 0, −1`,

    g(x) ≥ m − (M − m)(x² − 1) ≥ m − M(t − 1)².

At `t = 201/200` this is at least `1/200 − 96/200² = 13/5000 > 1/400`. `D₈` commutes with `W` and `D₈² ⪰ 1`, so the bound
survives undoing the scaling. ∎

## 8. Result B

At a constrained stationary background `DS = μDg`. Differentiating the invariance of `S − μg` along the centre-pinned
gauge orbit leaves those directions in the radical of the augmented Hessian, because the term with the first
differential vanishes; this is [D3B](NOTE-YM4-VOL14D3B-SIGNED-CURVATURE-20261126.md), and it is why the slice may be changed.

The gradient of `S` on a link is at most `6δ`. Testing `DS = μL` on a uniform transported variation of one face gives
`‖μ_f‖ ≤ 27·6δκ`. The second derivative of a path product along a link exponential is at most `(Σ_j|a_{ℓ_j}|)²`, paths
have at most 11 letters, and no fine link has more than `1992/1944` mean occurrences over all faces. Hence

    |⟨z, H_aug z⟩| ≤ (24 + 27·6δκ·11·1992/1944)‖Tz‖² ≤ 400‖D₈z‖².

If `H_aug ⪰ ρH_ref` then the scaled form is at least `ρ/200`. The multiplier term also has range at most two. Section 7
gives `ρ/200 − 400/N²` at `t = 1 + 1/N`, which is at least `ρ/400` when `N² ≥ 160000/ρ`. ∎

The comparison must be in this slice with this four-corner reference. The harmonic bound `C_h ≤ 22/5` of
`YM4-HARM-COUL-AVG`, or a floor at two fields in tree coordinates, does not replace it.

## 9. What the review consisted of

| Part | How it was checked | Result |
|---|---|---|
| Sections 2 to 8, every implication | read and rederived by a second AI | no error found |
| Finite inputs of the supplied program | [supplied program](../../tests/ym4_coulomb_locality.py), read in full, then replayed | receipt reproduced |
| The same inputs | [separate program](../../tests/review128/own128.py): closed formulas and elimination, no shared code | the same numbers |
| Chain of constants | rational rounding against the claim | `1/floor ≤ 82.6` and `154.6`, against 106 and 200 |
| Twelve damaged programs and one damaged receipt | [replay test](../../tests/test_ym4_review128.py) | all rejected |

Three places where a slip would have been easy were rederived separately: the averaged frame (Section 3), the two
source corners on a face (Section 6), and the use of stationarity (Section 8, needed there and not in Result A).

**Search for a counterexample, floating point, not evidence.** The reference operator was also built from the definitions
of Section 2 outside the repository, and its lowest eigenvalue was computed at gauge-rotated random, constant
non-Abelian, coherent and alternating fields scaled to a largest angle of `1/30`. The smallest value found was `0.579` at
coarse side two and `0.585` at coarse side four, against the proved `1/106 ≈ 0.0094`. Nothing here depends on it.

**Dependencies.** Section 5 uses the D3M face estimate, itself an AI-written lemma whose human review is pending. The rest
is self-contained given VOL14-C and D3A.

## 10. What comes next

Show `H_aug ⪰ ρ H_ref` uniformly on this slice at `1/30`. The operator's target is `ρ = 2/5`, that is, a signed bound
`H_aug − H_ref ⪰ −(3/5)H_ref` that includes the multiplier term and the nonlinear remainder. Any uniform positive `ρ` gives
some rate. The effective measure, the large-field sets, later non-Wilson actions and summability over scales are separate.

**Measured, floating point, outside the repository, not evidence.** At eight constrained stationary fields on coarse side
two, with largest angle within two per cent of `1/30`, the smallest ratio of `H_aug` to `H_ref` on this slice came out
between `0.91` and `0.95`. So the target `2/5` is not contradicted by anything tried so far. Eight fields on a small torus
say nothing about the rest.
