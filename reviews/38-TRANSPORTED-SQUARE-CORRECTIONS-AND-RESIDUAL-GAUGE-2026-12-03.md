# Review 38 — Square corrections must be transported by the coarse links: an exactly gauge-covariant rule

**Status:** AI research review (Claude, proof seat, December 3, 2026). Floating-point numerics. **Not a certificate.** It continues the user-approved plan of reviews 36–37: keep the small-field domain δ = 1/30, adapt the square corrections to the background, and look for a rule.

**Summary.**
- The background failures of flat square corrections (reviews 36–37) are mostly a coordinate effect.
- The D1 coordinates of a block's crossing links carry the neighbouring block's colour frame. Transporting them by the block's own coarse links gives a parameter-free rule that is **exactly covariant under residual coarse gauge**.
- The untransported flat corrections found so far cannot be background-uniform. A block-constant gauge transformation maps the admissible domain to itself and drives them to λ_min ≈ −0.1, even at zero curvature.
- One flat set of corrections, fitted in the transported frame on a single field, keeps every square piece ≥ 10⁻⁴ (m = 1/100) on every field tested, five of them held out.

## 1. Correction to review 36: the block-0 tests understated the failures

Review 36 tested the flat corrections at one or two blocks per field. Here every square of three period-2 fields was computed at M = 4: 16 block classes × 6 planes = 96 pieces of 2880 × 2880 each.

The bookkeeping is checked first. At the flat field the 16 classes give identical Grams (to 10⁻¹⁵), and the robust corrections keep all 96 flat pieces ≥ 1.01·10⁻⁴.

With review 36's robust m = 1/100 corrections:

| field | θ_max | min λ over 96 pieces | negative pieces |
|---|---:|---:|---:|
| tiled worst field | 0.0333 | −5.0·10⁻³ | 38 |
| gopt_v4 | 0.0333 | −9.1·10⁻³ | 89 |
| gopt_v4_d60 | 0.0167 | −2.5·10⁻³ | 30 |

So review 36's conclusion that a domain δ ≈ 1/60 would let flat corrections suffice is **not supported** (§5 shows why shrinking the domain cannot rescue the untransported corrections found so far). The gopt_v4_d60 field has θ_max ≈ 1/60 and still fails. Its worst class shifts by about 9·θ², not the 1.15·θ² that the single-block scaling test suggested. Review 36's other findings stand:
- the covariant identity;
- the margin cap m + 4·Σ_p μ_p ≤ 0.0326;
- the shifts being far below envelope estimates.

## 2. Class-adapted corrections across fields

Same set-up as review 37: one colour-invariant correction per (class, plane, corner), zero sum per class, m = 1/100, margin 10⁻⁴.

| field | start (robust flat corrections) | oracle result |
|---|---:|---|
| gopt_v4 | −9.1·10⁻³ | all 96 ≥ +7.9·10⁻⁵ (review 37) |
| tiled worst field | −5.0·10⁻³ | all 96 ≥ **+1.000·10⁻⁴** in 15 iterations (independently checked; zero sum to 1.5·10⁻⁸) |
| gopt_v4_d60 | −2.5·10⁻³ | stopped at −2·10⁻⁵ after 4 iterations; made redundant by §4 |

Block-local adaptation exists on every field tested.

## 3. Why simple rules fail

- **Diagonal-change equalization.** Each square cancels its own background change in each corner's diagonal block and adds back the average over the 24 squares at that block; the zero sum makes this parameter-free. On gopt_v4 it makes things much worse: −4.5·10⁻² at half strength and −9.9·10⁻² at full strength, against −9.1·10⁻³ with no adaptation. The diagonal-block changes are first order and large. Each piece stays positive because its own diagonal and off-diagonal changes are coherent, as gauge covariance makes them. Averaging the diagonal changes across squares destroys that coherence.
- **Expansion in the link field is the wrong bookkeeping.** Reversing the background linkwise (U_ℓ → U_ℓ⁻¹, that is A → −A) roughly doubles the largest plaquette angle (0.0333 → 0.070). In the tree gauge the link variables are of order area·θ, and only the curvature is bounded by θ. So "second order in A" is not "second order in θ", and parity in A is not a symmetry of the admissible domain.

**What a rule must look like.** It must be covariant and second order in the curvature, consistent with review 37's finding that the corrections follow the orientation of the block curvature, not its strength.

## 4. The rule: transport by the coarse links

**Diagnosis.** Three candidates were checked against the class pattern of the oracle corrections on gopt_v4. Classes 4–11 need about twice the correction of classes 0–3 and 12–15.
- **Block curvature.** The colour-invariant plane correlation C_X[pl, pl′] = Σ_sites F_pl · F_pl′ is the same in all 16 classes (diagonal 0.1425 ± 0.001, off-diagonal about 0.128). It does not explain the pattern.
- **Coarse plaquette holonomy** around each square. Also nearly constant (0.326–0.334); its correlation with the deficit is 0.18. It does not explain the pattern.
- **Centre-to-centre transports.** These do explain it. Classes 4–11 have a transport of 0.37–0.50 rad in direction 2 or 3; classes 0–3 and 12–15 have at most about 0.17 in those directions.

The reason is a property of the coordinates. In the right-trivialized D1 coordinates, a crossing link's variation transforms with the gauge rotation of the neighbouring block, while internal links transform with the block's own rotation. So the colour frame of a block's crossing coordinates is its neighbour's. The coarse links (normalized crossing means, D3M's V_f) can be as large as 0.5, while the fine curvature is at most 1/30.

**Rule.** For block X and face μ, let R_X act on Z_X as Ad(V_{X,μ}) on all 27 crossing links of face μ, and as the identity on internal links.
- R_X is orthogonal and preserves Z: the same rotation on every link of a face keeps the zero crossing mean.
- It depends only on X's own coarse links, so the corrections R_Xᵀ(D ⊗ I₃)R_X are shared by all 24 squares containing X.
- The zero sum, and so the exact identity, survive. This is review 36's rotation freedom, with the rotation fixed by the background.

**Results.** All squares of each field (M = 4, 96 pieces of 2880 × 2880), m = 1/100:

| corrections | gopt_v4 (θ 0.0333) | tiled worst (θ 0.0333) | gopt_v4_d60 (θ 0.0167) |
|---|---:|---:|---:|
| robust flat, untransported | −9.1·10⁻³ | −5.0·10⁻³ | −2.5·10⁻³ |
| robust flat, transported (no fitting) | −1.36·10⁻³ | **+1.008·10⁻⁴** | **+1.004·10⁻⁴** |
| robust flat, opposite orientation | −2.4·10⁻² | — | — |
| one flat set fitted in the transported frame on gopt_v4 only | **+1.001·10⁻⁴** | **+1.110·10⁻⁴** (held out) | **+1.136·10⁻⁴** (held out) |

**Held-out non-periodic fields** (same fitted corrections, sq_bg_transport.py; all six square pieces at the base block, built from that block's own coarse links):

| field | θ_max | block | λ_min per plane (0,1) (0,2) (0,3) (1,2) (1,3) (2,3) | min |
|---|---:|---|---|---:|
| non-periodic field | 0.0333 | 0 | 5.6, 2.5, 2.2, 1.1, 1.3, 1.3 ·10⁻⁴ | 1.130·10⁻⁴ |
| non-periodic field | 0.0333 | 128 | 5.6, 2.5, 2.2, 1.1, 1.3, 1.3 ·10⁻⁴ | 1.132·10⁻⁴ |
| adversarial adv_Ustar_30 | 0.0333 | 0, 85 | 5.7, 2.9, 2.3, 1.2, 1.3, 1.4 ·10⁻⁴ | 1.148·10⁻⁴ |
| adversarial adv_Ustar_36 | 0.0278 | 0 | 5.7, 2.9, 2.3, 1.2, 1.3, 1.4 ·10⁻⁴ | 1.149·10⁻⁴ |

These three fields have full strength in every block (θ ≥ 0.028 at all 256 blocks). But the untransported robust corrections also passed them in review 36, so they show that the transport does no harm there. The informative held-out tests are the tiled and gopt_v4_d60 fields above, where untransported corrections fail, and the gauge test of §5.

**Reading.** The transport removes the gauge-dependent part of the background dependence, which is most of it. The opposite orientation makes things worse, which confirms the mechanism. What remains is a genuine curvature effect, and a single flat set of corrections absorbs it on every field tested.

## 5. Why the transport is necessary: residual coarse gauge

**The symmetry.** Let h_X ∈ SU(2) be any choice per block, and g_x = h_{block(x)}. Then U^g_{x,μ} = g_x U_{x,μ} g_{x+μ}⁻¹ has the following properties.
- **Tree links stay 1**, because both ends are in the same block. So the D1 tree gauge is kept.
- **Plaquette angles are unchanged.** So U^g is admissible exactly when U is: the small-field domain is invariant.
- **The D1 coordinates rotate.** A right-trivialized variation U_ℓ exp(ξ_ℓ) transforms with the gauge rotation at the link's end. So S_X acts as Ad(h_X) on the internal links of block X, and as Ad(h_{X+μ}) on its crossing links of face μ. S_X preserves Z, and the plaquette maps obey Q_p^K(U^g) = Sᵀ Q_p^K(U) S.
- **The coarse links transform** as V_{X,μ} → h_X V_{X,μ} h_{X+μ}⁻¹.

**Exact covariance of the rule.** On crossing links of face μ, R_X(U^g)·S_X = Ad(h_X V h_{X+μ}⁻¹)·Ad(h_{X+μ}) = Ad(h_X)·Ad(V). On internal links it is Ad(h_X)·1. So R_X(U^g)S_X = Ad(h_X)R_X(U), and a uniform colour rotation commutes with D ⊗ I₃. Hence every transported piece obeys

  P_p(U^g) = Sᵀ P_p(U) S,  P_p(U) = Q_p^K(U) + blockdiag_u R_{X_u}(U)ᵀ(D_{p,u} ⊗ I₃)R_{X_u}(U).

The spectra are therefore functions of gauge-invariant data alone. Untransported flat corrections are not covariant, because S mixes two different colour rotations inside one block.

**Numerical check** (sq_bg_gauge.py). The non-periodic field, base block 0, with a Haar-random h_X in every block. Tree links stay 1 to 4·10⁻¹⁶ and θ_max is unchanged.

| corrections | λ_min before | λ_min after random residual gauge | max change of the 20 lowest eigenvalues |
|---|---:|---:|---:|
| robust flat, untransported | +1.008·10⁻⁴ | **−1.110·10⁻¹** | 1.1·10⁻¹ |
| robust flat, transported | +1.010·10⁻⁴ | +1.010·10⁻⁴ | 1.5·10⁻¹⁵ |
| transported fit | +1.130·10⁻⁴ | +1.130·10⁻⁴ | 1.4·10⁻¹⁵ |

The largest coarse-link angle at the square's blocks went from 0.21 to 3.08.

**Pure gauge, zero curvature.** The flat field with another random residual gauge (θ_max = 4·10⁻¹⁶; coarse-link angles up to 3.12):
- untransported robust corrections go from +1.010·10⁻⁴ to **−1.011·10⁻¹**;
- the transported robust corrections and the transported fit stay at +1.010·10⁻⁴ and +1.149·10⁻⁴, with spectra unchanged to 1.4·10⁻¹⁵.

So untransported corrections fail on a background with no curvature at all.

**Consequences.**
1. **Untransported flat corrections are covariant only in a special case:** when they couple neither internal links to crossing links nor one face's crossing links to another's. Then S(D ⊗ I₃)Sᵀ = D ⊗ I₃.
   - Every correction set found so far has such couplings, and fails under residual gauge at any δ, because the domain contains every residual gauge image.
   - Review 36's "shifts ∝ θ²" scaling and §1's 9·θ² were measured in one particular coarse gauge, and they mix gauge and curvature effects.
   - Whether decoupled corrections could carry a floor is open; the transport makes that restriction unnecessary.
2. **The question is now gauge invariant.** Fixing the residual gauge does not help either: in infinite volume, coarse links in any axial coarse gauge grow with distance (they are holonomies of large coarse loops).
3. **What remains is gauge invariant.** With the rule, the background enters the pieces only through gauge-invariant local data: the fine curvature, the coarse holonomies, and the spread of each face's crossing links about their mean. That is the setting in which a second-order perturbation lemma can be uniform.

## 6. Next steps

1. **Exact certificate at fixtures.** Build a D2S-style integer check of the transported rule at fixed backgrounds (the tiled worst field and gopt_v4): exact transported corrections in rational coordinates, exact pieces, fixed-point Cholesky. This tests the whole pipeline. The transports involve square roots, so they need rational approximation with a small Lipschitz margin.
2. **Uniformity lemma.** In the transported frame, bound λ_min(P_p(U)) ≥ μ_p − C·(gauge-invariant local size)² over the admissible domain, with explicit C. The structure to use: by §5 the bound may be proved in any residual gauge adapted to the square, for example one with V = 1 on three of the square's four coarse links. Then the remaining background is measured by gauge-invariant local quantities: the fine curvature, the coarse holonomy of the square, and the spread of each face's crossing links about their mean.
3. **A higher floor and torus mode.** Push m upward with the rule fixed, within review 36's cap. Then repeat the construction in torus mode (t = 11/10): the rule commutes with the weights, because both are block-diagonal and the weight is constant on blocks. That gives the signed, background-uniform weighted locality certificate that review 34 identified as missing.

## Sources

Reviews 34–37; VOL14-D1, D2S and D3M notes; `bgH.gauge_transform`. Scripts in this archive: `38-sq_bg_all.py` (all square maps of a period-2 field), `38-oracle_sos.py` and `38-oracle_verify.py` (class oracle), `38-rule_test.py` and `38-rule2_test.py` (failed simple rules), `38-curv_feat.py`, `38-coarse_hol.py` and `38-transport_feat.py` (diagnosis), `38-transport_rule.py` (parameter-free rule), `38-transported_fit.py` (fit in the transported frame), `38-sq_bg_transport.py` (held-out single-block test), `38-sq_bg_gauge.py` (residual gauge test).
