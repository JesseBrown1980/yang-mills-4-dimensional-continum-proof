# Review 37 — Background-adapted square corrections work on the hardest known field at δ = 1/30

**Status:** AI research review (Claude, proof seat, December 3, 2026). Floating-point numerics. **Not a certificate.** It follows review 36, whose decision the user approved: keep the small-field domain δ = 1/30 and adapt the square corrections to the background, with δ ≈ 1/60 as the fallback.

## 1. What is allowed

Review 36 showed that the plaquette split is covariant: H_ref(U) = Σ_p Σ_X τ_X(Q_p^K(U)) for every background. The diagonal corrections may depend on the background, provided the identity survives. The condition is local: for each block X, the 24 corrections it carries (one for each plane p and corner role u of the squares containing it) must sum to −m·G. Each correction may depend on the background near X. Then

  H_ref(U) − m·G = Σ_p Σ_X τ_X(Q_p^K(U) + diag(Δ_{p,0}(X), …, Δ_{p,3}(X + e_i + e_j)))

holds exactly, and positivity of every square piece gives H_ref(U) ⪰ m.

## 2. Oracle test on the hardest known field

- **Field.** The tiled gopt_v4 field (θ_max = 0.0333), the field on which review 36's flat corrections failed.
- **Squares.** At M = 4 its blocks fall into 16 period-2 classes, giving 96 distinct square pieces (16 base classes × 6 planes), each 2880 × 2880 with colour. All plaquette maps were computed with 72 × 720 right-inverse applications.
- **Corrections.** One 240 × 240 correction per (class, plane, corner), colour-invariant (one copy per colour), with Σ_{p,u} D[c, p, u] = −m·I for each class c. That makes 384 blocks, about 22 million variables.
- **Solver.** L-BFGS on the squared negative parts below a margin of 10⁻⁴, using a partial eigensolver; warm start from review 36's robust m = 1/100 corrections.

| iteration | min λ over 96 pieces | negative pieces |
|---|---:|---:|
| start (robust flat corrections) | −9.1·10⁻³ | 89 |
| 3 | −1.2·10⁻³ | 96 |
| 6 | −3.2·10⁻⁴ | 63 |
| 8 | −7.6·10⁻⁵ | 15 |
| 9 | +5.1·10⁻⁶ | **0** |
| 12 | **+7.9·10⁻⁵** | **0** |

**Independent check** of the iteration-12 checkpoint (stored in float32), recomputing every piece with a full eigensolver:
- per-class zero sum holds to 1.4·10⁻⁸, which is float32 storage precision;
- λ_min over all 96 pieces is **+7.888·10⁻⁵**, with none negative;
- the per-plane minima are 8.2, 7.9, 8.8, 9.3, 9.2 and 9.0 ·10⁻⁵.

The run was stopped by the memory limit after it saved iteration 12; the margin target was 10⁻⁴.

**Result.** Block-local, background-adapted corrections make every square piece of the hardest known field positive definite at m = 1/100 on the δ = 1/30 domain. On this field, flat corrections fail by up to 9·10⁻³.

## 3. What the corrections look like

Split D[c] into its class-average (flat) part and its class-specific part E[c].
- **Size.** The class-specific part is 5.7% of the flat part (Frobenius). The largest corner correction has spectral norm 0.009–0.026.
- **Not strength.** Every block of this field has nearly the same strength (Σθ² ≈ 0.214, θ_max ≈ 1/30), so E does not track strength (correlation −0.24).
- **Orientation.** E splits sharply by orientation. Classes with c₀ ≠ c₁ need corrections about twice as large (‖E‖_F ≈ 0.054–0.064) as classes with c₀ = c₁ (0.029–0.035).

So the adaptation responds to the oriented structure of the block's curvature, not its size. That is what second-order perturbation theory predicts: a response quadratic in the curvature components F_μν, with colour.

## 4. Next steps

1. **A rule, not an oracle.** Parametrize the corrections as a covariant quadratic functional of each block's curvature: E_{p,u}(X) = Σ_j α_j Φ_j(F_X), with colour-invariant contractions of F_μν(x) ⊗ F_ρσ(y) over the block. Fit the α_j on oracle data from several fields (tiled worst, non-periodic, adversarial, gopt_v4), then validate on held-out fields. A positive validation would mean a single explicit rule works across backgrounds.
2. **Second-order lemma.** With a rule of that form, uniformity over all admissible backgrounds reduces to a second-order perturbation statement for each square piece, with explicit constants (review 36 §5).
3. **Fallback kept.** If no low-dimensional rule generalizes, the δ ≈ 1/60 route of review 36 remains.

## Sources

Reviews 34–36; VOL14-D2S note. Scripts in this archive: `37-sq_bg_all.py`, `37-oracle_sos.py`, `37-oracle_struct.py`, `37-oracle_verify.py`.
