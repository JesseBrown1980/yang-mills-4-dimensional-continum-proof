# Review 47 — A correction rule driven by the face-multiplier shares carries over to unseen blocks (float, interim)

**Status:** AI research review (Claude, proof seat, December 8, 2026). Floating-point numerics. **Not a certificate.** This continues review 46: the search for one correction rule that makes every square piece of H_aug positive at every block of every admissible background (the shape YM4-27S needs). Review 46 ended with a gauge-covariant rule linear in the block field strength that carried over to some held-out data but failed on nl_covrand7 block 2. This review finds the cause, shows that field-strength rules memorize rather than generalize, and introduces a rule driven by each square's face-multiplier shares that generalizes. That rule has not yet closed: its training sets are at −0.4 to −1.2·10⁻³ at m = 1/300.

**Summary.**
- **The failure is one plane, and the cause is field orientation.** At nl_covrand7 block 2 the review 46 rule fails almost entirely in plane (1,2): −1.0·10⁻² against −6·10⁻⁴ at block 0. The magnetic part has the same size there. What differs is the direction of that plane's field: block 2's plane-(1,2) field points 52° away from block 0's, while blocks 0 and 1 of nl_covrand7, and all gopt_v4 blocks, share one arrangement.
- **Field-strength rules memorize.** Adding covariant terms quadratic in the plane fields ([f_p × f_q]× and traceless f_p f_pᵀ, about 39 million coefficients) fits whatever is trained, block 2 included. Unseen blocks still fail at 5–10 times the training level: nl_covrand7 blocks 4 and 5 at −6.0 and −7.9·10⁻³ against a training worst of −7·10⁻⁴. Adding two more training blocks moves them only to −5.3 and −7.1·10⁻³.
- **A rule driven by the shares generalizes.** The odd corrections are made linear in the square's own face-multiplier shares, the exact coefficients of its magnetic-moment terms, with coefficients tied across the six squares sharing each face. This keeps the bookkeeping exact for any field. Unseen blocks then land at training level. At 23 iterations the training worst is −1.16·10⁻³; four of five held-out sets lie between −0.17 and −1.23·10⁻³, and nl_covrand7 block 5 is at −3.1·10⁻³.
- **Not finished.** No version closes at m = 1/300 yet; the run continues.

## 1. Why nl_covrand7 block 2 failed

Per plane, worst over the five weight patterns, review 46's iteration-20 rule (`47-diag10.py`):

| plane | block 0 | block 2 |
|---|---|---|
| (0,1) | −3.5·10⁻⁴ | −1.5·10⁻³ |
| (0,2) | −3.0·10⁻⁴ | −1.8·10⁻³ |
| (0,3) | −3.0·10⁻⁴ | −8.0·10⁻⁴ |
| **(1,2)** | −6.3·10⁻⁴ | **−1.0·10⁻²** |
| (1,3) | −7.7·10⁻⁴ | −7.9·10⁻⁴ |
| (2,3) | −6.6·10⁻⁴ | −2.1·10⁻³ |

- **Not the size of the obstruction.** The magnetic part G_aug − G_ref has extreme eigenvalues ±0.09 in plane (1,2) at blocks 0, 1 and 2 alike (Frobenius norm 0.71, 0.67, 0.71).
- **Not a frame mismatch.** The gradient-attributed shares of review 44 (`47-sharesprep.py`) point along the plane field of the face's blocks. The sign-agnostic angle has median 16–21° in the lower block's frame, 90th percentile 57°.
- **The field direction.** Plane (1,2)'s block field is (0.0030, −0.0134, −0.0015) at block 0 and (0.0106, −0.0065, 0.0047) at block 2: 52° apart. In review 46 I said block 2's field was "within a few per cent" of blocks 0 and 1. That compared magnitudes only, and it was wrong about directions.

## 2. Field-strength rules memorize

`47-fit11.py` adds gauge-covariant terms quadratic in the field to review 46's fit10:
- corners: kron([f_p × f_q]×, K[q,p,u]) for the square's plane p and every other plane q, plus kron(f_p f_pᵀ − |f_p|²I/3, S[p,u]);
- edges: the same forms with general coefficients.

Per-(p,q) corner sums over u and per-plane edge-pair sums vanish, so Σ pieces = Re(W H_aug W⁻¹) − m holds for any field. The rule has about 39 million coefficients. Trained on gopt_v4 block 0, nl_covrand7 blocks 0–2 and both δ = 1/30 classes, nl_covrand7 block 2 goes from −3.0·10⁻³ to −4.4·10⁻⁴ in 16 iterations (training worst −7.2·10⁻⁴). Unchanged, on other data:

| set | smallest eigenvalue |
|---|---|
| gopt_v4 block 2 (held out) | −5.0·10⁻⁴ |
| δ = 1/36, block 0 (held out) | −5.5·10⁻⁵ |
| gopt_v4 block 1 (trained in review 46, not here) | −2.1·10⁻³ |
| nl_covrand7 block 3 (held out) | −3.7·10⁻³ |
| nl_covrand7 block 4 (held out) | −6.0·10⁻³ |
| nl_covrand7 block 5 (held out) | −7.9·10⁻³ |
| gopt_v4 block 3 (held out) | −2.4·10⁻³ |

**Learning curve.** Adding nl_covrand7 block 3 and gopt_v4 block 1 to training (eight sets, five iterations; the pieces now stream from disk) gives:
- nl_covrand7 block 4: −5.3·10⁻³;
- nl_covrand7 block 5: −7.1·10⁻³;
- gopt_v4 block 3: −1.0·10⁻³.

Six plane fields in colour space form a 15-parameter family of arrangements up to rotation. A handful of training points cannot pin down a response with tens of millions of coefficients, and each new nl_covrand7 block is effectively a new case.

## 3. A rule driven by the shares

The magnetic-moment term of square s on face e is −Σ_c s_{e,c}^{(s)} H_{e,c}. Here s_e^{(s)} is the square's gradient-attributed share of the face multiplier (in m = λ/|V| units), and the six shares of a face sum to its total l_e. Write d^{(s)} = s^{(s)} − l_e/6, so the six d's of a face sum to zero.

**`47-fit12.py`: one coefficient matrix per direction.**
- edge k of square (X, p), along μ: O = kron(I₃, B[p,k]) + kron([d_k]×, Ed[μ]) + kron([l_k]×, El[p,k]);
- corner u: D = kron(I₃, A[p,u]) + Σ_{faces k at u, role r} ( kron([d_k]×, Cd[μ_k, r]) + kron([l_k]×, Cl[p,k,r]) ), with Cd and Cl antisymmetric.

Why the bookkeeping is exact:
- Ed and Cd are common to the six squares sharing a face, and the six d's sum to zero, so their terms cancel.
- El and Cl sum to zero over the six (plane, position) slots of each direction (and role), as do B, with A summing to −m·I.

So Σ pieces = Re(W H_aug W⁻¹) − m holds for every field. The rule has 7.6 million coefficients. The shares are used in the face's lower-block frame. That is exact for the identity, but approximate for covariance at the face's upper block, where the frames differ by a few degrees at these fields.

| iteration | training worst (8 sets) | held out (nl_covrand7 b4 / b5, gopt_v4 b3, δ = 1/36) |
|---|---|---|
| start (colour-blind part only) | −1.38·10⁻² | |
| 5 | −5.84·10⁻³ | −5.1 / −5.0, −3.9, −2.0 (all ·10⁻³) |
| 11 (stalling) | −3.88·10⁻³ | |

The held-out sets sit inside the training range. That is the first sign of real generalization.

**`47-fit13.py`: one balanced coefficient per slot.** Each edge and corner d-term gets its own coefficient per (plane, position) and role. Each square's term is balanced explicitly against the five other squares sharing the face, using their shares:

  T_s = kron([d_s]×, X[slot_s]) − (1/6) Σ_{s′ ∋ e} kron([d_{s′}]×, X[slot_{s′}]),

whose six-square sum is zero for every field. The shares of all six squares come from `47-sharesprep2.py`. It checks that they sum to the face total and that the square's own share matches, which they do to 10⁻⁹. The rule has 11 million coefficients. Started from fit12's set, it reproduces fit12's values exactly.

| iteration | training worst | training range |
|---|---|---|
| start | −3.79·10⁻³ | −2.0 to −3.8·10⁻³ |
| 5 | −2.98·10⁻³ | −1.6 to −3.0·10⁻³ |
| 10 | −2.32·10⁻³ | −1.2 to −2.3·10⁻³ |
| 18 | −1.46·10⁻³ | −0.57 to −1.46·10⁻³ |
| 23 | **−1.16·10⁻³** | −0.41 to −1.16·10⁻³ |

Held out, unchanged:

| held-out set | iteration 5 | iteration 23 |
|---|---|---|
| gopt_v4 block 2 | | −1.23·10⁻³ |
| gopt_v4 block 3 | −2.48·10⁻³ | −0.91·10⁻³ |
| nl_covrand7 block 4 | −2.70·10⁻³ | −1.19·10⁻³ |
| nl_covrand7 block 5 | −3.85·10⁻³ | −3.07·10⁻³ |
| δ = 1/36, block 0 | | −1.66·10⁻⁴ |

Four of five held-out sets sit at training level. nl_covrand7 block 5 trails at 2.6 times the training worst.

## 4. What this means

1. **The right input is the obstruction's own coefficients.** A correction rule that reads block-averaged field strengths has to learn how the magnetic term depends on the arrangement of six plane fields. With few examples it memorizes. A rule that reads each square's face-multiplier shares is linear in exactly what makes the pieces negative, and it carries over to unseen blocks of both minimizers and to the held-out Abelian fixture.
2. **Exactness is preserved by construction.** Every term either has coefficients common to the squares sharing a face, multiplied by share deviations that sum to zero, or coefficients that sum to zero over those squares. So the identity Σ pieces = Re(W H_aug W⁻¹) − m holds for any background without fitting. A certificate in the D3K/D3O family could carry such a rule as integer data plus the shares, which are rational functions of the field.
3. **Open.**
   - No version has closed at m = 1/300.
   - One held-out block trails.
   - Gauge covariance at the face's upper block is approximate, by a few degrees; transporting the shares by the face connector would make it exact.
   - Everything here is at two period-2 minimizers and the D3F fixtures, square pieces at a few base blocks, floating point. Nothing is uniform over backgrounds.

## Sources

Reviews 44 and 46. Scripts: `47-diag10.py`, `47-fit11.py`, `47-sharesprep.py`, `47-sharesprep2.py`, `47-fit12.py`, `47-fit13.py`; the square pieces are built by review 44's `44-haug_sq.py` (build mode, split grad), the field strengths by `46-fstrength.py`. Results: `47-results.json`.
