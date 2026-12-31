# Larger radii of convexity: two new window tables and a sharper lift (Review 139, 31 December 2026)

**Status.** Written proof with integer certificates. It extends Theorems 2 and 3 of [Review 137](NOTE-YM4-SMALL-FIELDS-R137-20261230.md); notation as there.
Written by an AI. The estimate of section 3 was found by another AI system that the owner runs. A second AI agent read the draft, derived that estimate again on its own and found the statements correct ([report](../../reviews/139-SECOND-READING-20261231.md)). It read the draft and the programs of the search repository, not this text and not the programs as packaged here. **No human review and no external review.**
`YM4-27S` asks for a floor at the angle 1/30 and stays **OPEN**; so do `YM4-27` and the continuum. The checked range in `β` does not change.

## 1. Statement

**Theorem 2 with new constants.** Let `U` be a constrained stationary background with fine angles at most `1/B`. In the coordinates `z ∈ Z` of Review 137, section 3, let `F(z)` be the Wilson action. For all `z ∈ Z` with `|z|_∞ ≤ R` and all `w ∈ Z`

    D²F(z)[w,w] ≥ c_i‖w_int‖² + c_c‖w_cr‖²,

uniformly in the volume, for each row of the table.

**Theorem 3 with new constants.** On that set the density of the conditional Haar measure satisfies `D² log 𝒥 ≤ K‖w‖²` (an upper bound only). For `β ≥ β₀` the density of `e^{−βS}` is log-concave with constant at least `(3/4)βc_c` on crossing and `(9/10)βc_i` on internal links, so by Brascamp–Lieb the covariance there is at most `(4/3)/(c_cβ)` and `(10/9)/(c_iβ)`.

| Setting | Table angle `δ` | Background `1/B` | Cap on `\|a\|_∞` | Radius `R` | `c_i`, `c_c` | `K` | `β₀` | Covariance, crossing and internal |
|---|---|---|---|---|---|---|---|---|
| Review 137, for comparison | 1/36 | 1/43 | 1/1000 | 1/1100 | 1/100, 1/1000 | 239 | 10⁶ | `(4000/3)/β`, `(1000/9)/β` |
| `36` | 1/36 | 1/43 | 1/1000 | **1/1034** | 1/100, 1/1000 | 239 | 10⁶ | `(4000/3)/β`, `(1000/9)/β` |
| `48near` | 1/48 | 1/93 | 1/400 | **1/432** | 1/20, 1/40 | 270 | 10⁵ | `(160/3)/β`, `(200/9)/β` |
| `48far` | 1/48 | 1/150 | 1/283 | **1/315** | 1/20, 1/40 | 290 | 10⁵ | `(160/3)/β`, `(200/9)/β` |
| `60near` | 1/60 | 1/180 | 1/360 | **1/392** | 1/10, 1/20 | 270 | 10⁵ | `(80/3)/β`, `(100/9)/β` |
| `60far` | 1/60 | 1/480 | 1/276 | **1/307** | 1/10, 1/20 | 290 | 10⁵ | `(80/3)/β`, `(100/9)/β` |

No row contains another: a larger radius is paid for with a smaller background angle.

## 2. The tables at 1/48 and 1/60

For every field with fine angles at most `δ`, stationary or not, every family `|μ_f| ≤ (11/10)·μ̄♯` and every `a` in the slice of Review 131 at `W`,

    D²(S − μ·g)(W)[a,a] ≥ (1/50) F_W(a)² + 8s‖a_int‖² + s‖a_cr‖²,     μ̄♯ = (54δ + 99δΔ + 24δΔ²)/(1 − Λ),

with `s = 5886774509/10¹¹` at 1/48 and `s = 8136652953/10¹¹` at 1/60. This is Theorem 1 of Review 137 with other numbers: Review 131 proves the inequality from the angles, the mean condition, the block condition and the bound of `μ`, and nothing else. The bound `μ̄♯` is the sharper one of [Review 135](NOTE-YM4-ANGLE-ONE-THIRTY-THIRD-R135-20261230.md), section 3. The return charge is not used.
**The room 11/10 is needed.** At the settings of section 1, `|μ(W)|` is bounded by about 1.27 to 1.30 at 1/48 and 1.01 to 1.03 at 1/60, above `μ̄♯ = 1.1895` and `0.9384`. (For the first row, the sentence of Review 137 that no larger allowance is needed stays true.)

[window139.py](../../tests/review139/window139.py) and [recon139.py](../../tests/review139/recon139.py) check both tables in integers. They share no code. Both take the second-order allowances and `μ̄♯` from the text of Reviews 131 and 135. The tables come from a floating-point search outside this repository; nothing depends on it.

## 3. The sharper lift

Review 137 writes the field as `a(z) = z + τy(z)`, where `y(z)` restores the block averages, and bounds `|a(z)|_∞ ≤ X + ν₂X_aX/α`. Let `X = |z|_∞`, `X_a` the cap on `|a|_∞`, `α = 1 − Λ − (635/81)X_a > 0`, `ν₂ = E|P|² = 5321/81`.

**Lemma.** If `B(X) = X + ν₂X²/(2α) < X_a`, the constraints have exactly one solution with `|a|_∞ ≤ X_a`; it depends smoothly on `z`, and `|a(z)|_∞ ≤ B(X)`.

*Proof.* Let `h_f(a) = Im(C_f⁻¹V_f(U exp a))`. Then `h_f(0) = 0`, and `Dh_f(0)z = Dg_f(U)[z] = 0` because this defines `Z`. **So the error of the constraints vanishes to first order at `z`.** In a reduced word with `m` letters no link appears twice, and the second derivative of the product along `tz` is at most `m²X²`; hence `|h_f(z)| ≤ ν₂X²/2`.
Write the correction on the crossing links of the face as `τR_f v`, `R_f v = κ_f v κ_f⁻¹` with the unit quaternion of Review 137, section 1, and `G(v) = h_f(z + τR_f v)`. As long as the argument stays below `X_a`, `⟨u, DG(v)u⟩ ≥ α|u|²`: at `U` this is step 2 of the sharper multiplier bound, and moving away costs at most `(635/81)|a|_∞`, since each word has one crossing letter of the face. On `|v| = X_a − X` therefore `⟨v,G(v)⟩ ≥ |v|(α|v| − ν₂X²/2) > 0`. By Brouwer's theorem `G` has a zero inside; by monotonicity it has only one, and `|v| ≤ ν₂X²/(2α)`. `DG` is invertible there, so the solution is smooth. The paths of a face use no crossing link of another face, so the faces are solved one by one. ∎

Every other estimate of Review 137 uses `z` only through `|a|_∞ ≤ X_a` and through the angles of `W`, at most `1/B + 4X_a ≤ δ`. So Theorem 2 holds with the larger radius `R` for which `B(R) < X_a`.

## 4. The constants

[radius139.py](../../tests/review139/radius139.py) and [own139.py](../../tests/review139/own139.py) are the two programs of Review 137 with the setting as an argument and the lift of section 3. They share no code. What changes against Review 137:

| | `36` | `48near` | `48far` | `60near` | `60far` |
|---|---|---|---|---|---|
| contraction in the proof that the map is injective (must be below 1) | 0.350 | 0.510 | 0.656 | 0.518 | 0.661 |
| bound of `D² log 𝒥` found | 238.02 | 258.04 | 284.82 | 256.59 | 278.28 |

The first program now also tests eleven numerical conditions that Review 137 states in its text without a program: `7/10` in `|R| ≤ (7/10)|a||a'|²`, `1+X²` and `1−2X²` for `J`, `3.998` and `249/250` for the frames, `8.1`, `18` and `11/10` in the proof that the map is injective, and three constants of the block determinant and of `log det J`. They hold at every setting.

## 5. Two gaps in earlier check programs

**Free parameters that may be negative.** The table contains numbers `t` used in `2|x||y| ≤ t|x|² + |y|²/t`. This needs `t > 0`. The first window program always tested it. The second one did not, in Reviews 131, 133, 134 and 135: with negative numbers there the charges turn into gains. The replay test shows that `recon134.py` accepts a table with negative `curls`, and that `recon139.py` without its new guard accepts a forged table at 1/48 with the false surplus 1/2. **No result falls:** the first program refuses such tables, and all stored tables have positive numbers, which the test checks. But for these reviews "both programs accept" was a weaker safeguard than stated. `recon139.py` has the test. Found by the second reader.

**A factor 36 in the test of the background angle.** `own137.py`, the second program of Review 137, tested `1000·36·43 ≥ 36·(1000 + 4·43)`. The right test is `1000·43 ≥ 36·(1000 + 4·43)`. The old one accepts background angles that are too large, even 1/10. **Theorem 2 of Review 137 stands:** 43000 ≥ 42192, and the first program had the right test. `own139.py` is repaired. Found by the other AI system.

The frozen programs of Reviews 131 to 137 stay as they are; their notes carry a dated remark.

## 6. What is not shown, and how far the target is

Fields outside the set are not treated, so there is no statement about the full measure, a second step or the continuum.
Yardstick, not a theorem: ask that eight standard deviations of one component on a crossing link fit into the radius, `8√(c/β) = R`, with `c/β` the covariance bound above.

| Setting | `β` with the proved covariance | `β` with the lowest curvature 0.58 seen in floating point |
|---|---|---|
| Review 137 | `1.0·10¹¹` | `1.3·10⁸` |
| `36` | `9.1·10¹⁰` | `1.2·10⁸` |
| `48near` | `6.4·10⁸` | `2.1·10⁷` |
| `48far` | `3.4·10⁸` | `1.1·10⁷` |
| `60near` | `2.6·10⁸` | `1.7·10⁷` |
| `60far` | `1.6·10⁸` | `1.0·10⁷` |

The target coupling `9⁷ ≈ 4.8·10⁶` is **not reached**: a factor of about 34 is missing with the proved covariance, about 2.2 with the measured curvature.

What limits the radius now is the budget for the angles, `1/B + 4X_a ≤ δ`, not the losses in the estimates. More than this budget gives needs a window inequality at larger angles with a comparable surplus.

## 7. What was tested in floating point (not evidence)

By the second reader, coarse side two, own code. Smallest quotient of `D²F` against the right side of Theorem 2, after pushing field and direction, at the radii of the draft (1/480 at 1/48, 1/435 at 1/60): 19.60 and 9.81; it has to be at least 1. The window inequality of section 2, pushed: 3.22 and 2.39. No counterexample was found. The larger radii of section 1 were not tested this way.
