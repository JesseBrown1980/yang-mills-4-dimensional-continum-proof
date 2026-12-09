# Review 48 — The share-driven rule closes at gopt_v4, and the weighted H_aug floor there is certified in integers (VOL14-D3P)

**Status:** AI research review (Claude, proof seat, December 8, 2026). Sections 1–3 are floating-point numerics and **not certificates**. Section 4 is an integer certificate, VOL14-D3P (note, checker, Rust certifier, data, expected receipt and workflow in this PR), replayed by the hosted workflow. Independent mathematical review is pending.

This continues review 47: the search for corrections that make every weighted square piece of H_aug positive, and the integer track planned there. The result is a per-background statement at one non-Abelian minimizer, at a slower weight rate than D3K/D3O. It is not uniform over backgrounds.

**Summary.**
- **The rule did not close at t = 11/10 within budget; it closes at t = 21/20.** At review 47's rate, the balanced share-driven rule went from −1.16·10⁻³ (iteration 23) to −8.7·10⁻⁴ after 28 more iterations, still improving slowly. At t = 21/20, warm-started, it closes its eight training sets in 10 iterations (worst +1.5·10⁻⁵). The decay exponent log(21/20) is 0.51 of log(11/10).
- **gopt_v4 has two block classes, and the rule must see both.** Unchanged on all 32 blocks, that rule passes the eight gopt_v4 blocks with x₀ + x₁ even and fails the eight with x₀ + x₁ odd (−3.0·10⁻³ to −1.15·10⁻²). It also fails all twelve unseen nl_covrand7 blocks (−3.5·10⁻⁵ to −3.3·10⁻³). Retrained with two blocks of each class (12 sets), it closes in 25 iterations (worst +2.9·10⁻⁵).
- **Transfer is partial.** That 12-set rule, unchanged, passes 8 of the 12 unseen gopt_v4 blocks. The other four fail by at most 9.5·10⁻⁵. nl_covrand7 blocks 4 and 5 fail at −9.1 and −8.6·10⁻⁵.
- **Closed at gopt_v4.** Retrained on all 16 gopt_v4 blocks, every block is positive at iteration 2. At iteration 4, where the rule is frozen, the worst block is at +3.55·10⁻⁵.
- **Certified in integers.** For the exactly unitary rational gopt_v4 field: Re(W H W⁻¹) − I/300 ⪰ 0 on Z at t = 21/20 for every centre, so ‖W H⁻¹ W⁻¹‖ ≤ 300. H is the augmented Hessian in D3K's transported block coordinates. The proof checks 480 weighted pieces of size 2880 × 2880 (16 blocks × 6 planes × 5 patterns) with a fixed-point Cholesky certificate each. Hosted replay: all 480 pieces certified in 16 cells, the expected receipt frozen from that run, and a local run of one square reproduces its digests.
- **The Cholesky step moved to Rust.** The repository bans numpy in proof code, and pure-Python fixed-point Cholesky of a 2880 × 2880 piece takes about 19 minutes. A single-file Rust 1.81 certifier runs the same algorithm with the same floors in 128-bit integers with checked bounds in about 4 seconds. On the piece certified first, it gives the identical verdict and the same least slack.

## 1. The rate: t = 11/10 does not close in budget, t = 21/20 does

Training worst (smallest eigenvalue over the five patterns, six planes and eight training sets: gopt_v4 blocks 0–1, nl_covrand7 blocks 0–3, both δ = 1/30 classes), balanced share-driven rule `47-fit13.py`, m = 1/300, margin 10⁻⁴:

| run | iterations | worst set | value |
|---|---|---|---|
| t = 11/10, review 47 | 23 | gopt_v4 block 0 | −1.16·10⁻³ |
| t = 11/10, continued | +28 | gopt_v4 block 0 | −8.7·10⁻⁴ |
| t = 21/20, warm start | 3 | gopt_v4 block 0 | −1.40·10⁻⁴ |
| t = 21/20 | 10 | nl_covrand7 block 0 | **+1.5·10⁻⁵** |

The t = 11/10 run was still gaining about 10⁻⁵ per iteration when it was stopped. So t = 11/10 is not ruled out; it is out of reach of this rule within the time box. Everything below is at t = 21/20.

## 2. Two block classes

The t = 21/20 rule, unchanged, on every block of both minimizers (`48-allbases13k.sh`):

| field | blocks passing | failing blocks (worst) |
|---|---|---|
| gopt_v4 | 0–3, 12–15 (x₀ + x₁ even) | 4–11 (x₀ + x₁ odd): −3.0·10⁻³ to −1.15·10⁻² |
| nl_covrand7 | 0–3 (trained) | all twelve others: −3.5·10⁻⁵ to −3.3·10⁻³ |

Block b has coarse coordinates (x₀, x₁, x₂, x₃) in lexicographic order, so blocks 4–11 are exactly those with x₀ + x₁ odd. gopt_v4 is period-2 and its two classes differ. Both training blocks of review 47 (0 and 1) were in the even class. A frame-transport correction for the odd class (transporting the corner frames along the coarse links before the rule reads the shares) changed nothing.

**Two-class retrain.** Adding gopt_v4 blocks 4 and 5 (odd) and nl_covrand7 blocks 7 and 12 (12 sets) closes in 25 iterations:

| set | worst eigenvalue |
|---|---|
| gopt_v4 blocks 0, 1, 4, 5 | +5.42, +3.27, +2.95, +4.42 ·10⁻⁵ |
| nl_covrand7 blocks 0, 1, 2, 3, 7, 12 | +7.05, +6.63, +5.66, +5.53, +4.93, +8.21 ·10⁻⁵ |
| δ = 1/30, both classes | +9.52·10⁻⁵ |

**Transfer, unchanged:**

| field | unseen blocks passing | failing |
|---|---|---|
| gopt_v4 | 2, 6, 9, 11, 12, 13, 14, 15 | 3 (−1.0·10⁻⁶), 7 (−7.0·10⁻⁵), 8 (−9.5·10⁻⁵), 10 (−7.0·10⁻⁶) |
| nl_covrand7 | — | 4 (−9.1·10⁻⁵), 5 (−8.6·10⁻⁵) |

I stopped the nl_covrand7 sweep after block 5 to free the machine for the retrain below. The failures are now 30–100 times smaller than before the retrain, but transfer is not complete.

## 3. Closing at gopt_v4

The certificate in section 4 is per background, so the rule may be trained on every block of that background. Retrained from the 12-set rule on all 16 gopt_v4 blocks (the stored square pieces were halved to fit: `fit13` reads only the H_aug pieces, so the H_ref copies were dropped, `48-strip_s.py`):

| iteration | worst block | value | blocks negative |
|---|---|---|---|
| 0 | 8 | −9.5·10⁻⁵ | 4 |
| 1 | 8 | −1.7·10⁻⁵ | 1 |
| 2 | 8 | +5.8·10⁻⁶ | 0 |
| 4 (frozen) | 9 | **+3.55·10⁻⁵** | 0 |

All 16 blocks at iteration 4 (smallest eigenvalue over the six planes and five patterns):

| block | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| ·10⁻⁵ | +7.75 | +6.78 | +5.79 | +5.82 | +7.01 | +6.60 | +6.45 | +6.48 |

| block | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|
| ·10⁻⁵ | +5.15 | **+3.55** | +5.67 | +6.60 | +4.77 | +6.46 | +6.13 | +7.47 |

**Other data, unchanged.** The frozen rule keeps both D3F fixtures positive (δ = 1/30: +8.9·10⁻⁵; δ = 1/36: at least the 10⁻⁴ margin). It also keeps positive the six nl_covrand7 blocks trained in section 2 (+0.86 to +7.4·10⁻⁵). The other ten nl_covrand7 blocks fail, from −4.0·10⁻⁶ (block 13) to −1.48·10⁻³ (block 10). Training on one field's 16 blocks pulled the rule toward that field. nl_covrand7 needs its own blocks in training before it can be certified.

## 4. VOL14-D3P: the integer certificate

The derivation is in [NOTE-YM4-VOL14D3P-NONABELIAN-HAUG-FLOOR-20261208.md](../docs/certificate-atlas/NOTE-YM4-VOL14D3P-NONABELIAN-HAUG-FLOOR-20261208.md). In outline:

- **Field.** gopt_v4's links rounded to stereographic rationals with D = 2⁴⁰, so every link is exactly in SU(2). It is a numerical minimizer, not an exact stationary point. H_aug uses the actual gradient multipliers of this field.
- **Square forms.** These are exact ball arithmetic at 2⁻⁸⁰: transported and T_U P-constrained columns, plaquette Hessians, face Hessians and exact gradient-attributed shares. The checker verifies three structural facts. Every face's six shares sum to its independently assembled multiplier. No face row touches another face's crossing links. Every column is tangent to all four faces.
- **Corrections.** These are the frozen rule of section 3, mapped to D2S's integer basis at 2³⁰. The remainders are formed in the checker, so the torus cancellations are integer identities.
- **Certificate.** Each piece is rounded to 2⁻⁴⁸ with row radii, then D3K/D3O's fixed-point Cholesky of A − 2⁻¹⁷ I runs with a diagonally dominant residual (slack S·(row radius + 2⁻¹⁸)). The Cholesky runs in `ym4_vol14d3p_cholesky.rs`, which echoes an input checksum.
- **Self-tests.** At the flat field, the square form equals D2S's plaquette Gram colour by colour. At the fixture, the six-share sums are checked.

**Integer track, how it got here:**
- The first exact non-Abelian piece (gopt_v4 block 0, plane (1,2), pattern (1,1)) was certified with numpy residue arithmetic outside the proof tree (least slack 62 bits). That route cannot enter the tree, since the gate bans numpy.
- The pure-Python D3O certify takes about 19 minutes on that piece. The Rust certifier takes 4 seconds and gives the same verdict and slack.
- The pure-Python assembly takes about 8.5 minutes per square. Most of it goes to the Wilson Gram (4.8 min) and the face Hessians (2.7 min). The face Hessians are cached across the six squares of a base block.

**Results.** All 480 pieces are certified in the hosted 16-cell run of PR #178. Every piece has a least diagonal-dominance slack of at least 2⁻¹⁹ per row (62 bits at scale 2⁸⁰). Every square's six-share check passes (96/96), and so does the flat self-test. The cells took 37–75 minutes. The expected receipt pins the digest of every integer piece handed to the certifier. The local run of block 9, plane (0,1), gives the same five digests. The fan-in line:

```
D3P_FAN_IN|pieces=480/480|psd=480/480|squares=96/96|six_share_sums=96/96|blocks=16|planes=6|patterns=5|flat_selftest=PASS|least_slack_bits=62|json=0
```

The margin behind the slack is the floating-point one of section 3: at least 3.55·10⁻⁵ in the orthonormal basis, against σ + τ = 1.14·10⁻⁵.

## 5. What this establishes and what stays open

**Established (integer certificate).** A weighted floor of H_aug, ‖W H⁻¹ W⁻¹‖ ≤ 300 at t = 21/20, at one exactly unitary non-Abelian background close to a minimizer. This is the first non-Abelian member of the D3K/D3O family. It is per background: the corrections were fitted to this field's 16 blocks.

**Open:**
- **The rate t = 11/10 at non-Abelian backgrounds.** The rule family has not closed there.
- **Other backgrounds.** nl_covrand7 is not certified, and the rule does not yet transfer completely.
- **Uniformity over admissible backgrounds (YM4-27S).** This needs a rule that closes everywhere, with a continuity argument.
- **The exact stationary point.** The certified field is a rounded numerical minimizer.
- **The multiscale step and the continuum.**

## Files

Outside the proof tree (project archive, `48-*`): `48-make_d3p_data.py` (writes the field fixture and the integer rule data from the floating-point rule), `48-strip_s.py`, `48-allbases13k.sh`, `48-cert_piece.py`, `48-rns_chol.py`, `48-cert_square.py` and `48-nab_fast.py` (the numpy residue-arithmetic prototypes used for the first exact piece and for timing), `48-to_chq.py` (feeds a dumped piece to the Rust certifier), `48-cmp_sh.py` (exact against floating-point shares), `48-one_square.py` (local one-square harness) and `48-results.json`. The three rules (npz) are identified by SHA-256 in the inventory. In the tree: the VOL14-D3P files listed in the note.
