# Review 36 — Do square certificates survive backgrounds? Second-order shifts and a robust search

**Status:** AI research review (Claude, proof seat, December 3, 2026). Floating-point numerics plus one exact algebraic identity. **Not a certificate.** It follows VOL14-D2S (PR #159), which certified the flat operator only.

## 1. The covariant identity

The plaquette split holds at every background. In the tree gauge, H_ref(U) = K_UᵀK_U is a sum over plaquettes, and the plaquettes of plane p based in a block touch exactly the 2 × 2 block square of that plane. So

  H_ref(U) = Σ_p Σ_X τ_X(Q_p^K(U)),  Q_p^K(U) = k_p(U)ᵀk_p(U),

exactly, for every U. Two consequences follow.

- **Flat corrections give an identity at every background.** The diagonal corrections Δ of a flat D2S certificate are background-independent and sum to −m·G. So H_ref(U) − m·G = Σ τ_X(Q_p^K(U) + diag Δ_p) holds identically in U. A background-uniform floor H_ref(U) ⪰ m then reduces to a local statement: each square piece Q_p^K(U) + diag Δ_p must stay PSD over the compact family of admissible local backgrounds (each square's four blocks plus their right-inverse halo).
- **Rotation freedom.** In orthonormal Z coordinates (G = I), the corrections at block X may be conjugated by any orthogonal map R_X of Z_X, provided every square containing X uses the same R_X. Then Σ R_Xᵀ Δ R_X = R_Xᵀ(−m·I)R_X = −m·I, so the identity survives. A piece is PSD exactly when the rotated plaquette map k_p(U)·diag(R_u)ᵀ is, together with the flat corrections. This freedom has not been used yet.

## 2. Measured shifts: small and second order

The test builds the covariant square pieces at real backgrounds (M = 4 torus, 2880 × 2880 with colour). It adds the flat m = 1/40 corrections, mapped to the orthonormal coordinates by one 240 × 240 change of basis. The link orderings of the two codebases coincide.
- **Validation.** At the flat field the background code reproduces the certificate: smallest eigenvalue 2.6–2.8·10⁻⁴ per plane, against 2.9·10⁻⁴ from the exact stencil.

Smallest eigenvalue per plane, (0,1) (0,2) (0,3) (1,2) (1,3) (2,3):

| background | block | λ_min per plane |
|---|---|---|
| flat | 0 | 2.6e-4, 2.7e-4, 2.6e-4, 2.6e-4, 2.6e-4, 2.8e-4 |
| tiled worst field, θ_max 0.0333 | 0 | −1.0e-3, −3.7e-4, −2.4e-4, −4.7e-4, −1.6e-4, 2.8e-4 |
| tiled worst field | 85 | −1.0e-3, −6.9e-4, −5.9e-5, −3.9e-4, −4.1e-5, 2.8e-4 |
| non-periodic field, θ_max 0.0333 | 0 | −6.6e-4, −2.0e-4, −1.0e-4, −9.4e-5, 1.2e-5, 2.8e-4 |
| non-periodic field | 128 | −6.5e-4, −1.7e-4, −1.4e-4, −4.2e-5, −1.0e-6, 2.8e-4 |

- **Size.** The background moves the pieces by at most about 1.3·10⁻³. A naive envelope predicts a shift of order θ·‖Q‖ ≈ 2.7, so the true shift is about 2000 times smaller. Plane (2,3) is not moved at all.
- **Order.** Scaling the worst field's gauge potential by ½ and ¼ (θ_max 0.017 and 0.009) gives plane (0,1) shifts of 1.28·10⁻³, 4.0·10⁻⁴ and 8.3·10⁻⁵. That fits shift ∝ θ^2.1, with coefficient about 1.15·θ². Plane (0,2) falls faster (exponent about 2.6). This matches review 20's finding that first-order background effects cancel by colour invariance.

## 3. Margins cannot simply be re-sized

The total margin of a square certificate is capped: summing the pieces over all positions gives m + 4·Σ_p μ_p ≤ λ_min(H) ≈ 0.0326. So margins cannot exceed about 1.4·10⁻³ per plane even at m = 0.

Re-solving the flat corrections at m = 1/100, with plane margins of 1.25 times the shifts measured above, does not give robustness. At the tiled field the pieces go to −6.6e-4, 1.8e-4, −6.1e-4, −1.0e-3, −5.6e-4 and 8.2e-5, and at the non-periodic field they are similar but milder. Redistributing margin changes the low eigenspaces, and the shifts grow to about 2·10⁻³. **Robustness has to be optimized against backgrounds directly.**

## 4. Robust search

**Fit.** L-BFGS over one set of flat corrections (m = 1/100, margin 10⁻⁴), against the 6 flat pieces and 12 background pieces: tiled worst field and non-periodic field, block 0 each. It converges in 9 iterations, with all 18 pieces ≥ 10⁻⁴.

**Held-out validation, same corrections:**

| background | θ_max | λ_min per plane (0,1) (0,2) (0,3) (1,2) (1,3) (2,3) | verdict |
|---|---|---|---|
| tiled worst field, block 85 (other period-2 class) | 0.0333 | 3.3e-4, **−4.0e-4**, 1.3e-4, 1.1e-4, 1.1e-4, 1.0e-4 | fails |
| non-periodic field, block 128 | 0.0333 | 7.3e-4, 3.5e-4, 1.5e-4, 5.0e-4, 1.1e-4, 1.0e-4 | passes |
| adversarial field adv_Ustar_30 | 0.0333 | 1.2e-3, 8.3e-4, 2.2e-4, 5.2e-4, 1.1e-4, 1.0e-4 | passes |
| adversarial field adv_Ustar_36 | 0.0278 | 1.2e-3, 8.3e-4, 2.2e-4, 5.2e-4, 1.1e-4, 1.0e-4 | passes |
| tiled gopt_v4 field | 0.0333 | 9.7e-4, −9.1e-4, −1.6e-3, −1.0e-3, **−1.7e-3**, −7.1e-5 | fails |
| Ustar_0.03 (outside the domain) | 0.0438 | 1.5e-4, −1.3e-3, −1.1e-3, −3.5e-4, −6.2e-4, −7.8e-4 | out of domain |
| gopt_v4 at half amplitude | 0.0185 | 1.2e-3, 4.1e-4, 2.3e-5, 5.1e-4, 1.1e-4, 1.0e-4 | passes |
| gopt_v4 at half amplitude, original m = 1/40 corrections | 0.0185 | 8.5e-5, −1.1e-4, −1.3e-4, 1.6e-4, −3.7e-5, 2.8e-4 | fails |

**Reading.** Shifts are about 1.15·θ², reaching about 1.5 times that on the hardest fields. At θ = 1/30 that is 1.3–2·10⁻³ per plane. A flat-correction square certificate can carry at most about 1.4·10⁻³ of margin per plane even at m = 0, because m + 4·Σ_p μ_p ≤ 0.0326. **So on the small-field domain θ ≤ 1/30, flat corrections are at best marginal and fail on the hardest known field.** At θ ≈ 1/54 the same hardest field passes at m = 1/100. Since shifts scale like θ², at θ ≤ 1/60 margins of about 4·10⁻⁴ per plane should suffice, which would leave room for a uniform floor of order 0.01–0.02.

## 5. Roadmap to a background-uniform signed certificate

1. **Choose the lever.** Two routes are left.
   - **Smaller small-field domain.** At δ ≈ 1/60, flat corrections appear sufficient. Smaller δ also improves D3M's face factor, but it makes the large-field (bad-plaquette) side more expensive, needing larger β in the VOL09–VOL12 estimates. This is a program-level trade-off for the team.
   - **Background-adapted corrections at δ = 1/30.** Use the rotation freedom R_X, for example a colour frame per block, or block-local zero-sum corrections Δ_{p,u}(U_X) with Σ_{p,u} = −m·G per block. The identity is preserved, and the second-order shifts may shrink.
2. **Robust library.** Whichever route is chosen, fit against all 16 period-2 classes of the tiled field, gopt_v4, the adversarial fields and new adversarial local fields, and validate on held-out ones.
3. **Second-order lemma.** For rigour: λ_min(Q_p^K(U) + diag Δ_p) ≥ μ_p − C·δ² over all admissible local backgrounds, with explicit C. The structure to exploit: on the low eigenspace of the flat piece, the first-order background term vanishes by colour invariance when that space is colour-scalar. The cross terms with the high eigenspace are controlled by a Schur complement against the piece's spectral gap.
4. **Payoff.** A uniform covariant floor of about 0.01, against D3L/D3M's 1/(194κ²) ≈ 0.0041. In torus mode it would give a signed, background-uniform weighted locality certificate, the missing ingredient identified in review 34.

## Sources

VOL14-D2S note and checker (PR #159); D1, D2, D3L, D3M, D3N notes; reviews 20, 34 and 35. Scripts in this archive: `36-sq_bg.py`, `36-robust_sos.py`, `36-sqsos_lbfgs_diag_mu.py`.
