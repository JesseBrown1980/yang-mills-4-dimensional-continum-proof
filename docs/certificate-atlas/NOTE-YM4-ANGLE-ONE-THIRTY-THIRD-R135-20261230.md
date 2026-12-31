# The augmented form at fine angles up to 1/33, with floor 1/100 (Review 135, 30 December 2026)

**Status.** Written proof with an integer certificate. It is the proof of [Review 133](NOTE-YM4-ANGLE-ONE-THIRTY-FOURTH-R133-20261229.md) at a larger angle, with one new estimate: a sharper bound of the multiplier (section 3).
Written by an AI. The new bound and the table were read by a separate AI agent, the same kind of model as the author ([report](../../reviews/134-SECOND-READING-20261230.md)): verdict *correct*. **No human review and no external review.**
`YM4-27S` asks for the angle 1/30 and stays **OPEN**.

## 1. Statement

Conventions and hypotheses are those of [Review 131](NOTE-YM4-ANGLE-ONE-FORTIETH-R131-20261228.md).

**Theorem U33.** On the block-local Coulomb slice, at every constrained stationary background with fine plaquette angles at most `1/33`,

    H_aug ⪰ (1/100) H_ref.

It contains Theorem U34 of Review 133, which does not need the new bound. It does not contain [Review 134](NOTE-YM4-ANGLE-ONE-THIRTY-SIXTH-R134-20261230.md): floor 1/10 up to 1/36.

## 2. What changes against Review 133

`δ = 1/33`, `Δ = (101/100)δ`, `r = 13/1000`, `ρ = 1/100`, `κ = 113/100` (the test checks its condition for every angle up to 1/33).

| Quantity | Review 133 | Here |
|---|---|---|
| return charge `m = ρr/(r − ρ)·24δ²κ²` | 165997/144500000 | 165997/136125000 < 0.00122 |
| charge of a square across two faces, `δ + 2δ²` | 9/289 | 35/1089 |
| bound of the multiplier | `(54δ + 72δ²)/(1 − 7225δ²/72)` | section 3 |

The ranges in section 3 of Review 133 hold up to 1/30. The rotation between the frames has `σ_v ≤ 0.077` here; the inequality it serves holds up to 0.38.

## 3. A sharper bound of the multiplier

Notation of Review 131: window frame, `|h_ℓ| ≤ d_ℓΔ`, `Δ = (101/100)δ`, `δ ≤ 1/30`.

**Lemma.** At a constrained stationary background with fine angles at most `δ` every multiplier satisfies

    |μ_f| ≤ (54δ + 99δΔ + 24δΔ²) / (1 − Λ),    Λ = 2e + (1 − x + e)q + q²/2,

`e = (1057/54)Δ²`, `x = 1 − e`, `q = 2e/(2x − e)`. At 1/33 this is 0.958 of the bound used in Review 131, at 1/30 it is 0.947.

*Proof.* Let `f` be the middle face of the window, crossed by 27 links. For a path `P` of the mean let `p` be the product of its links up to the midpoint of the crossing link and `s` the product from there on, both in the window frame, so `P = ps`.
`E` is the mean over the paths, `V = E ps`, `C = V/|V|`. `E|p−1|²` and `E|s−1|²` are at most `ED²Δ²`, `D` the sum of the deviations of the letters with one half for the crossing link; the exact value of `ED²` is `1057/54` for both.

1. *Test variation.* Take `a` supported on the 27 links with one common midpoint velocity `κYκ⁻¹` in the window frame, `Y` the unit vector along `μ_f`, `κ = E s/|E s|`. The paths of other faces do not use these links. So stationarity gives
   `DS[a] = |μ_f| ⟨CY, A⟩`, `A = E αYβ`, `α = pκ`, `β = κ⁻¹s`, with the inner product of quaternions.
2. *The constraint from below.* `⟨CY, αYβ⟩ = 1 − ½|αYβ − CY|²`. Put `ᾱ = Eα`, `b = Eβ = |E s| > 0`, `a₀ = ᾱ/|ᾱ|`. Since `a₀` and `1` are the unit quaternions closest in the mean to `α` and `β`, `E|α−a₀|² ≤ E|p−1|² ≤ e` and `E|β−1|² ≤ e`,
   and `1 − |ᾱ| ≤ e/2`, `1 − b ≤ e/2`. Hence `E|αYβ − a₀Y|² ≤ (2√e)² = 4e`. Next `V = ᾱb + ε₁` and `E αYβ = ᾱYb + ε₂` with `|ε₁|, |ε₂| ≤ (E|α−ᾱ|²·E|β−b|²)^½ ≤ e`. So `|C − a₀| ≤ 2e/(2x − e) = q`, because `|ᾱ|b ≥ 1 − e = x`,
   and `|E αYβ − a₀Y| ≤ 1 − x + e`. Expanding the square around `a₀Y`, `½E|αYβ − CY|² ≤ 2e + (1 − x + e)q + ½q²`.
3. *The action from above.* 54 squares contain one of the 27 links and give at most `δ` each. The 54 squares inside the face contain two, `A` and `C`, and two side links `B`, `B'`. Let `ρ` and `λ` be the vector parts of the two products from the
   midpoint of `A` to the midpoint of `C`, along `B'` and along `B`. The derivative of such a square along `Y'` is `2|Y'·(ρ×λ)| = |Y'·((ρ−λ)×(ρ+λ))|`. The two products differ by the holonomy, so `|ρ−λ| ≤ δ`. And `|ρ+λ| ≤ (d_B + d_B')Δ + ½d_Ad_CΔ²`: with
   `X = e^{h_A/2}`, `Z = e^{h_C/2}` the sum of the products is `XZ̄ + X̄Z + X(B'−1)Z̄ + X̄(B−1)Z`, and the vector part of `XZ̄ + X̄Z` is `−2x×z`. Over the 54 squares `Σ(d_B + d_B') = 99` and `Σd_Ad_C = 48`. ∎

The sums 1057/54, 99 and 48 are exact and were computed from the lattice, by the author and again by the reader. The programs write `1 − x + e` as `2e`. In floating point, and not as evidence, the left side of step 2 was at least 0.990 at `δ = 1/30` on fields pushed towards the worst case; the bound is 0.9544.

## 4. Certificate

For the [table](../../tests/review135/table135.txt) the [program](../../tests/review135/window135.py) verifies in integers `S^p ± iA^p ⪰ 0` for the 15 classes of squares, `S^M ± iμ̄M ⪰ 0`, both spin blocks for each `T^p`, and

    G ⪰ 1/1000.

The [second program](../../tests/review135/recon135.py), which shares no code with the first, verifies the same. Then (1) of Review 131 holds with `r = 13/1000`, and Theorem U33 follows as there. ∎

Nothing depends on how the table was found, which was a floating-point search outside the repository. The margin is thin: the smallest eigenvalue of `G` is about 0.0019. Both programs take the second-order allowances and the new bound from the text.
The same search fails at 1/32. So this window ends here, and 1/30 needs another idea.

## 5. Replay

    python3 -I -B tests/test_ym4_review135.py

It checks the digests, the charge across two faces and the return constant, runs both programs and rejects thirteen damaged programs and two damaged tables.

## Remark of 31 December 2026: a missing test in the second program

`recon135.py` does not test that the free parameters `mean amplitude`, `curls` and `reference` of the table are positive, as `2|x||y| ≤ t|x|² + |y|²/t` needs. A forged table with negative values can pass it. The first program tests this and refuses such tables, and the stored table has positive values only, so **the result stands**. "Two programs" was a weaker safeguard here than stated.
Found by a second AI agent; shown, tested and repaired in [Review 139](NOTE-YM4-LARGER-RADIUS-R139-20261231.md), section 5. The frozen program is not changed.
