# Four-dimensional SU(2) lattice Yang–Mills: exact finite-lattice and strong-coupling results

> **Scope.** This repository studies the four-dimensional Euclidean **SU(2) Wilson lattice gauge theory**. Its results hold on fixed finite lattices, at strong coupling, or at one lattice scale. Some are conditional implications. **The Clay Yang–Mills existence and mass-gap problem is OPEN here.** No continuum theory is constructed and no physical mass gap is proved; the repository name predates this scope statement. See [Review status](#review-status) for what has and has not been checked, and by whom.

Current status, corrections and the November 2026 external landscape: **[PROBLEM.md](PROBLEM.md)**. Prior work for every track: **[docs/REFERENCES.md](docs/REFERENCES.md)**. Full dated history and the previous README: **[CHANGELOG.md](CHANGELOG.md)**.

## Certificate atlases — live 3D viewers

**[▶ OPEN THE 4D SU(2) CERTIFICATE ATLAS — LIVE 3D VIEW](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html)** · [Alternative viewer](https://htmlpreview.github.io/?https://raw.githubusercontent.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html) · [Atlas guide](docs/certificate-atlas/README.md) · [Machine-readable inventory](docs/certificate-atlas/certificates.json) · [Proof obligation ledger](docs/certificate-atlas/BRIDGE-LEDGER.md).

![Four-panel 4D certificate atlas](docs/certificate-atlas/overview.svg)

Main inventory: **138 source-linked proof nodes, 720 evidence resources, 160 PR records, 12 camera views**, including the VOL14 blocking line (17 nodes with D3I). Rebaselined December 5: existence is an external import (not reviewed here); the mass gap (YM4-Q10) and its critical inputs remain OPEN.

**[▶ OPEN THE COMPANION FINITE S₃ CERTIFICATE ATLAS](https://raw.githack.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/main/docs/certificate-atlas/atlas-current-20261120.html)** · [Finite Yang–Mills repository](https://github.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C). The finite Wilson acceptance and 4D continuous SU(2) research are separately scoped.

**Research in review (status checked December 4, 2026):** [spherical Wilson research atlas — pinned draft preview](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/index.html) · [VOL30 spherical Fischer playback](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol30-spherical-fischer.html) · [VOL32 exact Haar correlations](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol32-exact-haar-correlations.html) · [VOL33 connected shell residuals](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol33-connected-shell-residual.html) · [VOL34 independent Metropolis](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/ym4-vol34-independent-metropolis.html) · [VOL35 L8/L10 comparison](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol35-lattice-volume-comparison.html). These are separate, unmerged research views from the draft [PR #113](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/113); the pinned draft's numerical measurements retain their exploratory status. Blocking research: [VOL13 — PR #121](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/121) is still an open draft. The VOL14 line is merged (VOL14-A in [#122](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/122); the VOL14-C note reached `main` through the D-line stack after [#123](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/123) was closed; D1–D3N through #141–#162) and is indexed in the atlas as 16 nodes. The VOL14-B patches cited by VOL14-C are not published in this repository, and the early D3A draft [#127](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/127) is superseded by the merged D3A note. Research links are additional navigation; the main proof-node inventory retains its own source and review statuses.

## Review status

Three different kinds of review are easy to confuse. This page keeps them apart.

| Kind | What it means | Status here |
|---|---|---|
| **External human mathematical review** | A named mathematician, outside the project, reads a written proof and reports on it | **None recorded in this repository** (obligation YM4-08: OPEN). A human review that has taken place should be added here with the reviewer, the scope and the date. |
| **Independent AI verification** | Separate AI seats or sessions (for example GPT-6, Opus 5.5, Fable 5, Claude) reconstruct a derivation or rerun a checker without seeing the author's run | Done for many tracks; archived in `reviews/` and labelled "independent audit" or "seat review" in the notes. Useful internal checking, **not** human review. |
| **Formal peer review** | Refereeing by a journal or conference | **None.** |

Status labels on this page never count AI verification as acceptance.

## December 6 — VOL14-D3K: exact weighted square floor of H_ref at the D3F fixtures (Re(W H_ref W⁻¹) ⪰ 1/150 at t = 11/10)

**AI-authored integer certificate (proof seat). Local replay of all 240 pieces PASS (diagonal-dominance slack ≥ 2⁻¹⁶ in every row); hosted 24-cell replay and independent review pending.** At both D3F rational Abelian fixtures (δ = 1/30, 1/36), on every periodic coarse torus the fixture tiles and for every centre y, Re(W H_ref W⁻¹) ⪰ 1/150 on the block space Z with W = (11/10)^dist(·, y). So H_ref⁻¹ decays at rate ln(11/10) ≈ 0.095 per coarse step with weighted inverse ≤ 150: the same rate as the flat certificate D2S, about 19× faster than the uniform D3L + D3M bound. This converts the floating-point square certificates of reviews 39 and 42 into an exact check at two fields (the "review 39 fixture check"). The method:
- review 35's square split on a background: the plaquettes of plane p based in block X, together with the four face corrections they touch, live on the 2 × 2 block square, and block columns are transported by Ad(q̂⁻¹) of the crossing means;
- review 42's five-field corrections in D2S's integer basis, with the last corner the exact remainder −mG − Σ, and five weight patterns cosh(k ln t) that cover every square, block and centre;
- at the Abelian fixtures each piece splits exactly into a neutral 960 × 960 and a charged complex 960 × 960 block, so 2 fixtures × 2 block classes × 6 planes × 5 patterns × 2 sectors = 240 matrices, each assembled in complex balls at 2⁻⁸⁰ (VOL14-C constraint rows over 10,473 path pairs, no square roots) and proved by D3I's fixed-point Cholesky of A − 2⁻¹⁴ with a diagonally dominant remainder.

At the flat field the same construction reproduces D2S's integer plaquette rows exactly. The expectation file pins all 240 matrix digests. **Fixtures and H_ref only:** a floor uniform over admissible backgrounds (YM4-27S), H_aug locality at the fixtures, D3J and the continuum remain OPEN. [Derivation](docs/certificate-atlas/NOTE-YM4-VOL14D3K-FIXTURE-SQUARE-FLOOR-20261206.md) · [expectations](docs/certificate-atlas/EXPECTED-YM4-VOL14D3K-FIXTURE-SQUARE-FLOOR-20261206.hbp) · [integer checker](tests/ym4_vol14d3k_fixture_square_floor.py) · [fan-in](tests/ym4_vol14d3k_fan_in.py). Interactive graph inventory unchanged.

## December 5 — atlas rebaseline: existence imported, mass gap is the target

The atlas now has **138 nodes** (VOL14-D3I and the split-off single-step node YM4-27S). The eleven continuum subgates were rebaselined after the Yang–Mills working group's [assessment](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/README.md) of OpenAI's Lean construction, which states existence of a Wightman QFT as a scaling limit of 4D Wilson lattice gauge theory for every simple compact group, without uniqueness of the infinite-volume limit or a mass gap.
- **Imported, not proved here:** YM4-29 and YM4-Q09 are EXTERNAL. Nothing in this repository has replayed that Lean package or matched its statements to the SU(2) Wilson target (EXT-OPENAI-VERIFY stays a candidate).
- **The open target:** YM4-Q10 is the MG statement, uniform exponential clustering along the tuned Wilson sequence. Its critical inputs YM4-Q07, YM4-Q08, YM4-27S (the uniform relative floor for one blocking step) and YM4-27 (the multiscale iteration) are OPEN.
- **Downgraded / retired:** YM4-Q01–Q06 are an optional finite-volume route (still OPEN). YM4-Q11, the finite-S₃ to SU(2) map, is retired.

Details: [December 5 ledger entry](docs/certificate-atlas/BRIDGE-LEDGER.md). Reviews 39, 41 and 42 are indexed as floating-point research, not certificates.

## December 5 — VOL14-D3I: charged inertia at the D3F fixtures (H_aug ≻ ½·H_ref on all 256 charged sectors)

**AI-authored integer certificate (proof seat). Local replay of all 256 sectors PASS; hosted 32-cell replay PASS (PR #168); independent review pending.** At both D3F rational Abelian fixtures (δ = 1/36, 1/30) and for every one of the 128 translation characters, the Hermitian form of 2·H_aug − H_ref is certified ⪰ 1/128 on a 480-dimensional complex superspace of the charged tangent space T_k. So H_aug − ½·H_ref ≻ 0 on every charged sector, which closes D3H's next gate 2. D3H's neutral bound (1739/1800, from D3G-A) and the U(1) block splitting then give H_aug ⪰ ½·H_ref on the whole tangent space at both fixtures. The method:
- every coefficient (the plaquette jets, and the face multiplier term over 10,473 path pairs per face) is assembled as an integer complex ball at 2⁻⁸⁰ from D3F's stereographic links;
- the result is Bloch-folded with exact phases and reduced to free coordinates through e₋ face pivots that are structurally zero elsewhere, so no ball-arithmetic implication of the e₊ constraints is used;
- each 960 × 960 real embedding is proved by a fixed-point Cholesky of A − 2⁻⁶ with a diagonally dominant remainder that absorbs every enclosure radius.

The expectation file pins all 256 matrix digests, so the hosted run is an exact reproduction. **Fixtures only:** the transfer to the exact stationary point (an integer Krawczyk, D3J), the uniform D3 relative floor over backgrounds and the continuum remain OPEN. [Derivation](docs/certificate-atlas/NOTE-YM4-VOL14D3I-CHARGED-INERTIA-20261205.md) · [expectations](docs/certificate-atlas/EXPECTED-YM4-VOL14D3I-CHARGED-INERTIA-20261205.hbp) · [integer checker](tests/ym4_vol14d3i_charged_inertia.py) · [fan-in](tests/ym4_vol14d3i_fan_in.py). Interactive graph inventory unchanged.

## December 3 — VOL14-D2S: signed square certificates (flat floor 1/40, weighted rate 6× D2)

**AI-authored derivation (proof seat) with an exact integer checker and certificate data. Local replay PASS, plain and `-O` byte-identical; hosted replay PASS (PR #159); independent review pending.** For the flat b = 3 operator H on Z, the plaquettes of each coordinate plane group into 2 × 2 block squares. This gives an exact split H = Σ τ(Q_p^K) into positive pieces, verified against D3L's flat H at all 33 offsets. Moving positivity between overlapping squares through diagonal-block corrections, with the last correction taken as the exact remainder, yields integer-checked certificates:
- **floor** H|_Z ≥ 1/40 (D1: 1/105; true value 0.032644);
- **weighted locality** Re(W H W⁻¹) ≥ 1/80 for W = (11/10)^dist(·, y), on every periodic torus and for every centre y. Every square of an ℓ¹ torus-distance weight carries one of five local patterns, so 30 pieces (6 planes × 5 patterns) cover all cases. Hence ‖H⁻¹_{XY}‖ ≤ 80·(10/11)^dist: rate ln(11/10) ≈ 0.0953, against D2's ln(65/64) ≈ 0.0155, and covariance prefactor < 1259, against 3000.

Each of the 36 PSD pieces (960 × 960) is proved by an integer fixed-point Cholesky with a diagonally dominant remainder. **Flat only:** background locality (D3L/D3N), the D3 relative floor and the continuum remain OPEN. [Derivation](docs/certificate-atlas/NOTE-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.md) · [receipt](docs/certificate-atlas/YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.hbp) · [expectations](docs/certificate-atlas/EXPECTED-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.hbp) · [integer checker](tests/ym4_vol14d2s_signed_square_floor.py). Interactive graph inventory unchanged.

## December 3 — VOL14-D3N: relative-floor transfer (which D3 constant locality needs)

**AI-authored derivation (proof seat) with an exact integer checker. Local replay PASS, plain and `-O` byte-identical; hosted replay and independent review pending.** If H_aug ⪰ ρ·H_ref with some ρ > 0, then D3L and D3M's κ = 2592/2303 give Re(W H_aug W⁻¹) ≥ ρ/(194κ²) − (115κ² + 2β)(t − 1)² for every t > 1, where β bounds the off-diagonal block Schur norm of H_aug − H_ref. The new integer piece is a t-uniform pre-cancellation envelope, F_pre(t) ≤ 115(t − 1)² for all t > 1, with the majorant's Perron root certified in [114, 115]; it reproduces both D3L rates. Findings:
- at D3M's κ, D3L's rates 201/200 and 257/256 give no floor for ρ ≤ ½, even at β = 0;
- every ρ > 0 gives a slower rate, scaling like √ρ: at ρ = 2/5 and β ≤ 8, t = 1 + 1/446 with weighted inverse ≤ 1228, which is 2.3 times the original VOL14 rate;
- **the D3 constant ½ is not required.** ρ = 2/5 matches the localized route's measured margin (review 32).

Still OPEN: the uniform D3 relative floor at any explicit ρ, a certified β (floating-point estimate ≤ 6), the multiscale use of the slower rate, human review and the continuum. [Derivation](docs/certificate-atlas/NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md) · [receipt](docs/certificate-atlas/YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.hbp) · [expectations](docs/certificate-atlas/EXPECTED-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.hbp) · [integer checker](tests/ym4_vol14d3n_relative_floor_transfer.py). Interactive graph inventory unchanged.

## November 29 — VOL14-D3M: face-factor lemma

**Analytic derivation and local exact replay PASS; hosted and independent mathematical review pending.** On the original b=3 VOL14-C tree-gauge small-plaquette domain (angles ≤ 1/30), weighted loop-area moments of all 10,473 paths per direction give |V| ≥ 31/32 and both raw face inverse norms ≤ 2592/2303 < 23/20. The nonflat crossing projector is controlled by combining its signed face terms before taking norms; the original D3L envelope remains valid. D3L's face-factor hypothesis is supplied on this domain. Weighted accretive floors at t=201/200 and 257/256 are respectively 1709929353453169/4320555791811840000 and 7730177895964273/4320555791811840000, both > 1/3000. The original D2 faster rate, uniform augmented charged positivity, multiscale use, human review and continuum remain OPEN. [Derivation](docs/certificate-atlas/NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md) · [receipt](docs/certificate-atlas/YM4-VOL14D3M-FACE-FACTOR-20261129.hbp) · [expectations](docs/certificate-atlas/EXPECTED-YM4-VOL14D3M-FACE-FACTOR-20261129.hbp). Interactive graph inventory unchanged.

[Independent AI review 22](reviews/22-VOL14D3M-FACE-FACTOR-REVIEW-2026-11-29.md) checks the averaged face-map lemma line by line. It confirms the crossing-projector repair to D3L's written argument; D3L's integer receipts are unchanged. Floating-point cross-checks: all 125,676 loop fillings equal their algebraic-area lower bound, and the per-path bounds are attained exactly by plane-aligned Abelian fields at θ_max = 1/30. These checks are not certificates.

[AI scoping review 23](reviews/23-UNIFORM-RELATIVE-FLOOR-SCOPING-2026-11-29.md) treats the next D3 obligation, a uniform relative floor H_aug ⪰ ½·H_ref over every admissible background. At the hardest M = 2 fields the colour spin coupling ⟨F,[a,a]⟩ causes the whole drop, while the multiplier term is positive. The crude background-uniform envelope bound closes the floor only for plaquette angles below about 3×10⁻⁶, so a structural argument is needed at δ = 1/30. This is floating-point numerics, not a certificate.

[AI research review 24](reviews/24-LEVY-STRUCTURE-AND-INTERFACE-ROUTE-2026-11-29.md) writes the first-order relative-floor operator exactly as two Lévy-area couplings: colour spin on plaquettes and multipliers on block faces. Their separate drop constants (11.29 and 7.21) cancel globally to 7.53, and the multiplier term alone is indefinite. It proposes an interface-potential ("shadow space") certificate supported by review 19's measured interface decay of about 1.2 e-folds per cell. This is floating-point numerics, not a certificate.

[AI research review 25](reviews/25-INTERFACE-LOCALITY-AT-M4-2026-11-30.md) measures interface ("shadow space") locality on the M = 4 torus at the hardest known field. The augmented interface operator H_aug − ½·H_ref decays like the flat one (1.48 / 1.33 e-folds per cell, against flat 1.50 / 1.38). The covariant floor at M = 4 equals the M = 2 value 0.7710, and patch floors of 0.940, 0.822 and 0.795 show the weak modes span several blocks. The decay rate tracks about 6·√(floor − c), and a Combes–Thomas argument makes locality a consequence of a certified floor margin. This is floating-point numerics, not a certificate.

[AI research review 26](reviews/26-GLUING-THE-RELATIVE-FLOOR-2026-11-30.md) asks what it costs to glue the relative floor from patches. Scalar (IMS) tents in the natural coordinates fail, losing about 350/(L+1)² relative to the flat Hessian, because H₀ on Z has condition number about 500. In H₀-whitened coordinates the flat loss vanishes exactly. At the hardest known field (tiled M = 4), 2⁴-block patch floors of 0.819 and a gluing term of about −0.148 give a glued bound of about 0.65, against the true floor 0.771 and the target ½. This is floating-point numerics, not a certificate.

[AI research review 27](reviews/27-GLUING-ROBUSTNESS-2026-11-30.md) tests whether the glued relative floor of review 26 is robust. At the tiled worst field, patch floors at 9 of 16 offsets span only [0.8173, 0.8193]. At a second, non-periodic admissible hard field (θ_max = 0.0333, floor 0.808), the glued bound is about 0.678. At both fields the gluing loss is about 0.64 × the floor drop, which suggests the c = ½ target needs floor ≳ 0.67 (worst known admissible floor: 0.771). This is floating-point numerics, not a certificate.

[AI research review 28](reviews/28-CERTIFYING-THE-GLUING-TERM-2026-11-30.md) asks how the gluing term of the localized relative-floor certificate can be bounded. Block-norm envelopes from exact block columns overshoot by about 7× (1.07 against the true 0.148), so a D3L-style norm bound cannot certify it. A local window-SOS split keeps most of the cancellation: 0.319 with 2⁴ windows and 0.233 with 3⁴ windows. The resulting two-level local bound is about 0.57 at the hardest known field, which clears ½ narrowly. M = 4 wrap-around makes this mildly optimistic, so M ≥ 6 is next. This is floating-point numerics, not a certificate.

[AI research review 29](reviews/29-WINDOW-SOS-AT-M6-2026-12-01.md) recomputes the 3⁴-window gluing term on the M = 6 torus, where block pairs are counted as in infinite volume. The result is g_W ≈ 0.249, against 0.233 at M = 4, where wrap-around flattered it by about 6%. The two-level local bound at the hardest known field becomes about 0.55, minus two small terms still to be computed. That clears ½ by only about 0.03–0.05, so wider tents or an optimized pair split are needed. This is floating-point numerics, not a certificate.

[AI research review 30](reviews/30-LONG-RANGE-REMAINDER-AT-M6-2026-12-01.md) measures the long-range remainder of the window split from an exact M = 6 block column: block pairs three or more apart carry a norm envelope of only 0.027. The local bound at the hardest known field becomes about 0.524 − 0.25ε with no cancellation credited, or about 0.54 otherwise. It clears ½ narrowly, and wider tents (L = 3) come next. This is floating-point numerics, not a certificate.

[AI research review 31](reviews/31-WIDER-TENTS-2026-12-02.md) reruns the localized gluing with wider, three-block sine tents on the M = 6 torus. The gluing term falls from 0.249 to 0.173, while the 3⁴-box patch floor (0.792) costs only 0.025. The local bound at the hardest known field rises from about 0.52 to about 0.58, a margin of about 0.08 over ½ before the ε correction. This is floating-point numerics, not a certificate.

[AI certificate brief, review 32](reviews/32-CERTIFICATE-BRIEF-LOCALIZED-RELATIVE-FLOOR-2026-12-02.md) sets out, for the proof seat, the localized route to the uniform relative floor as an exact inequality chain: whitening, three-block tents, 3⁴ windows and four local lemmas. It adds measurements at the hardest known field: the window-weighting correction ε ≈ 0.31, an ε-free reformulation with threshold about 0.25, and patch floors that do not depend on position. The localized bound is about 0.47–0.53: marginal at c = ½, viable at c = 0.4. The brief asks which c the downstream argument needs. This is floating-point numerics, not a certificate.

[AI research review 34](reviews/34-WHERE-THE-LOCALITY-RATE-IS-LOST-2026-12-03.md) asks where D3N's slow locality rate (about 0.0022 per coarse step) is lost. The weighted floor itself, computed at M = 4 with ℓ¹ weights, stays positive to η ≈ 0.15, and the hardest known background changes it by only about 1%. That is about 70 times the certified rate. The loss is about 20 in floor (D3N's ρ/(194κ²) against the measured 0.0324) and about 180 in the defect coefficient (cancellation-free 162·η² against a measured 0.9·η²). An exact Gram identity, Re(W KᵀK W⁻¹) = K_cᵀK_c − K_sᵀK_s, shows that with absolute values the inter-block term costs the same as D3N's envelope, so the whole gap is sign cancellation. The review proposes a signed flat Bloch certificate and a sharper floor, and asks the multiscale design which rate per b = 3 step it needs. This is floating-point numerics, not a certificate. [Source inventory](reviews/34-SOURCE-INVENTORY-20261203.md).

[AI research record, review 35](reviews/35-SIGNED-SQUARE-CERTIFICATE-SEARCH-2026-12-03.md) documents the floating-point search behind VOL14-D2S. It records the decisions taken after review 34: a target of about 0.1 per b = 3 step, and signed flat certificates first. Square certificates are essentially tight: the floor is feasible up to 0.032 against the true 0.032644, and all 8 weighted direction classes are feasible at t = 11/10. A shared-correction torus mode reaches m = 1/80. Not a certificate. [Source inventory](reviews/35-SOURCE-INVENTORY-20261203.md).

[AI research review 36](reviews/36-SQUARE-CERTIFICATES-AT-BACKGROUNDS-2026-12-03.md) asks whether the D2S square certificates survive nonflat backgrounds. The plaquette split is covariant, so flat corrections give an exact identity at every background, and a uniform floor reduces to positivity of local square pieces. Measured shifts are small and second order (about 1.15·θ², 2000 times below envelope estimates). But a flat-correction certificate can carry only about 1.4·10⁻³ of margin per plane, so on θ ≤ 1/30 it is marginal: a robust fit at m = 1/100 fails on the hardest known field and passes it at half amplitude. The levers are a smaller small-field domain (about 1/60) or background-adapted corrections. Floating point, not a certificate. [Source inventory](reviews/36-SOURCE-INVENTORY-20261203.md).

[AI research review 37](reviews/37-BACKGROUND-ADAPTED-SQUARE-CORRECTIONS-2026-12-03.md) carries out the approved decision: keep δ = 1/30 and adapt the square corrections to the background. On the hardest known field (gopt_v4, θ_max = 0.0333), block-local class-dependent corrections with a zero sum per block, which keep the exact identity, make all 96 square pieces positive at m = 1/100 (minimum +7.9·10⁻⁵, independently checked). Flat corrections fail there by up to 9·10⁻³. The adaptation tracks the orientation of the block curvature, not its strength, pointing to a covariant quadratic rule as the next step. Floating point, not a certificate. [Source inventory](reviews/37-SOURCE-INVENTORY-20261203.md).

[AI research review 38](reviews/38-TRANSPORTED-SQUARE-CORRECTIONS-AND-RESIDUAL-GAUGE-2026-12-03.md) fits a rule for the background-adapted square corrections and finds the cause of the background failures. The D1 coordinates of a block's crossing links carry the neighbouring block's colour frame. Rotating them by the block's own coarse link gives a parameter-free rule that keeps the exact identity and is exactly covariant under residual (block-constant) gauge transformations; those transformations map the small-field domain to itself. One flat correction set fitted in the transported frame on gopt_v4 alone keeps every square piece ≥ 10⁻⁴ at m = 1/100 there and on five held-out fields. Untransported flat corrections fall to λ_min ≈ −0.1 under a random residual gauge, even at zero curvature. This also corrects review 36: the δ ≈ 1/60 fallback is not supported. Floating point, not a certificate. [Source inventory](reviews/38-SOURCE-INVENTORY-20261203.md).

[AI research review 39](reviews/39-TORUS-MODE-TRANSPORTED-CORRECTIONS-2026-12-05.md) carries review 38's transported rule into torus mode, the weighted square split of D2S at t = 11/10. The transport and the weight are both block-diagonal, and the weight is a scalar per block, so the exact identity and the residual-gauge covariance carry over. Review 35's flat torus corrections, even transported, fail on every background. One correction set shared by all five weight patterns, fitted on gopt_v4 and the tiled worst field, keeps all 480 square pieces positive at m = 1/150 on five periodic fields, three of them never fitted (nl_covrand7, gopt_v4_d60, flat), and at single blocks of three non-periodic fields. Lowering m by Δm raises every piece by exactly Δm/24, so it passes for m ≤ 1/137.8: a weighted inverse of about 138 at rate ln(11/10), against 80 for flat D2S and a certified background rate of 0.0022 for D3N. Floating point, not a certificate. [Source inventory](reviews/39-SOURCE-INVENTORY-20261205.md).

[AI research review 41](reviews/41-ADVERSARIAL-TEST-OF-TRANSPORTED-TORUS-CORRECTIONS-2026-12-05.md) is the adversarial test of review 39's correction set that the second cloud seat requested before any uniformity lemma. Eight new fields (random, smooth, Abelian-smooth, staggered Abelian and non-Abelian) were scaled to a largest fine plaquette angle of exactly 1/30. In the tree gauge of the fluctuation chart all eight fail at single blocks, with λ_min from −2.9·10⁻⁷ to −1.73·10⁻³. Lowering m cannot absorb this. H_ref's true weighted floor is unchanged (0.0243–0.0247 at t = 11/10), so the loss is structural. There are two modes. Smooth fields whose gauge-invariant coarse curvature (0.35–0.45) exceeds that of the training minimizers (≤ 0.24) fail; the same field at θ = 1/60 (coarse 0.18) passes. Rough fields fail even at small coarse curvature, and these may lie outside the admissible class of constrained minimizers. Review 39's "passes every test field" therefore holds only within its training family. A uniformity lemma must involve the coarse curvature, and the next test is a refit that includes smooth high-curvature fields. Floating point, not a certificate. [Source inventory](reviews/41-SOURCE-INVENTORY-20261205.md).

[AI research review 42](reviews/42-REFITTING-SHARED-CORRECTIONS-WITH-SMOOTH-FIELDS-2026-12-05.md) is follow-up (a) of review 41: a refit of the shared correction set that includes smooth high-curvature fields, at a single block. Training on the two minimizers plus smooth_s0 and smooth_s1 (28 L-BFGS iterations) lifts every training field to +6.5·10⁻⁵ to +9.2·10⁻⁵ and keeps the never-fitted minimizer-class holdouts at the margin. It extrapolates only partway: the Abelian-smooth field at coarse curvature 0.45 rises from −7.6·10⁻⁴ to −1.26·10⁻⁴. Adding that field to the training (33 more iterations) puts all five training fields, spanning coarse curvature 0.24 to 0.45, at +9.6·10⁻⁵ to +9.8·10⁻⁵, with the holdouts at +1.03·10⁻⁴. The rough staggered non-Abelian field stays at −6.21·10⁻⁴. Review 41's smooth-field failure is therefore a coverage gap: a proof needs a training set that provably contains the extreme points of the admissible class, or background-dependent corrections with an explicit continuity lemma, and all 16 block classes. Floating point, not a certificate. [Source inventory](reviews/42-SOURCE-INVENTORY-20261205.md).

## November 29 — VOL14-D3L background-uniform covariant locality, and reviews 19–21

**VOL14-D3L exact integer replay PASS.** The local replay passes, and the `-O` run is byte-identical. Rebuilding D1's curvature reconstruction S and D2's stencil K *without cancellation* gives background-independent envelopes for the covariant reference operator H_ref(U) at every tree-gauge background:
- ‖|S|_pre‖² ≤ 194, verified by an integer positive weight;
- F_pre(201/200) ≤ 29/10000;
- F_pre(257/256) ≤ 9/5000.

Hence Re(W H_ref(U) W⁻¹) ≥ 1/(194κ²) − κ²c(t). At κ = 1 and t = 201/200 this is ≥ 2187/970000. κ ≤ 23/20 suffices (κ ≤ 13/10 at t = 257/256). The flat D1 and D2 values (105 and 23/4620) are reproduced exactly. **Still OPEN:**
- the face factor κ (original D3L hypothesis, supplied by D3M on the angle ≤ 1/30 domain, pending independent review);
- D2's flat rate 65/64, which this sufficient test rejects;
- the downstream multiscale use of the slower rate, and the continuum.

[Proof and scope](docs/certificate-atlas/NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md) · [frozen receipt](docs/certificate-atlas/YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.hbp) · [expectations](docs/certificate-atlas/EXPECTED-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.hbp) · [integer checker](tests/ym4_vol14d3l_covariant_locality.py).

Independent AI reviews (verified ball arithmetic or floating point; **not certificates**):
- **[Review 19](reviews/19-VERIFIED-SECTORS-EXACT-STATIONARY-POINT-AND-LEAST-ACTION-JUMP-2026-11-29.md).**
  - In 128-bit ball arithmetic, all 256 charged sectors at both D3F fixtures satisfy H_aug − c·H_ref ≻ 0, at c = ½ and at 899/1024 (1/30) and 918/1024 (1/36).
  - A Krawczyk test proves an exact constrained stationary point within 10⁻³⁰ of a refined point, about 3×10⁻¹² from each fixture. All 128 charged and 128 neutral sectors certify there.
  - A least-action ternary jump (Schur form of the Matrix Laws min-plus law) extends the bound to every temporal length on 12³ × 3L.
  - D3I integer inertia remains OPEN.
- **[Review 20](reviews/20-COVARIANT-FLOOR-IS-FLAT-TO-SECOND-ORDER-2026-11-29.md).**
  - The first-order background shift of the covariant floor vanishes exactly, by colour invariance.
  - On M = 2, the worst adversarial second-order coefficient found is about −2×10⁻³.
  - The infinite-volume flat floor is 0.032644, at the Brillouin-zone corner: 3.4× D2's certified 1/105.
- **[Review 21](reviews/21-UNIFORM-COVARIANT-LOCALITY-FROM-PRE-CANCELLATION-ENVELOPES-2026-11-29.md).** The pre-cancellation lift behind D3L.

The interactive graph inventory above is unchanged by this textual update.

## November 29 — VOL14-D3H charged covariant reconstruction

**Modular directional replay PASS; all 20 hosted GitRAM cells and fan-in PASS ([run 46281706035](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/46281706035)).** Both original D3F rational fixtures are SHA-pinned. At characters 0 and 127, the charged first-jet coefficient and mixed-jet directional reconstructions agree between the connector DAG and direct path enumeration in two prime fields. Eight local residue rows are frozen; the completed 20-cell hosted gate covers 512 directional keys (2 fixtures × 128 characters × 2 primes). This is not full Hermitian matrix assembly or a positivity certificate: all 256 charged inertia tests remain NOT_COMPUTED. From D3G-A's pinned premises the neutral covariant relative floor is at least 1739/1800. For D2, the exact length-one and length-two weight excesses give the conditional criterion m − (16641/34611200) R ≥ 1/220; covariant m and R remain OPEN. The frozen-trial Schur denominator must be a certified positive eliminated-block floor of H_aug − c H_ref, not of H_ref alone. Stationary charged continuity, uniform non-Abelian coercivity and continuum remain OPEN. [Proof and scope](docs/certificate-atlas/NOTE-YM4-VOL14D3H-COVARIANT-CHARGED-REPLAY-20261129.md) · [local frozen anchors](docs/certificate-atlas/EXPECTED-YM4-VOL14D3H-CHARGED-REPLAY-20261129.hbp) · [review 17](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/139).

[Independent AI review 18](reviews/18-VOL14D3H-REVIEW-2026-11-29.md) reproduces the anchors and previews all 256 charged sectors in floating point. The measured minima are 0.87824 and 0.89740 at tolerances 1/30 and 1/36 respectively; these are exploratory, not certified. D3I signed real-matrix enclosures and inertia remain OPEN. The interactive graph inventory above is unchanged by this textual update.

## The model

On a periodic hypercubic lattice Λ, each positively oriented link carries $U_\ell\in SU(2)$, and

$$S_W(U;\beta)=\beta\sum_{p}\Big(1-\tfrac12\operatorname{Re}\operatorname{Tr}U_p\Big),\qquad Z_{\Lambda,\beta}=\int\prod_\ell dU_\ell\;e^{-S_W(U;\beta)},$$

with normalized Haar measure and $\beta=4/g^2$. The continuum limit needs $\beta(a)\to\infty$ as the lattice spacing $a\to0$, which is **weak coupling**. Strong coupling (small β) is where cluster and Dobrushin methods work, and it is far from the continuum. Definitions and targets: [PROBLEM.md](PROBLEM.md).

## Results

Status labels used on this page:
- **PROOF-WRITTEN:** a written derivation, not yet refereed.
- **COMPUTED:** an exact-arithmetic checker with a frozen receipt.
- **CONDITIONAL:** an implication whose hypothesis is open.
- **OPEN.**

Notes elsewhere in the repository use older labels: DERIVED, MEASURED, PASS, ACCEPTANCE and others.

| Track | Statement (short) | Regime | Status | Prior work | Note · checker |
|---|---|---|---|---|---|
| YM4-01 | Gauge covariance of plaquettes and the Wilson action | any finite lattice | PROOF-WRITTEN, COMPUTED on 2⁴ | Wilson 1974 | [Lemma 0001](docs/LEMMA-0001-GAUGE-INVARIANCE.md) · `tests/test_exact_su2_4d.py` |
| YM4-02a/b | β = 0 Haar moments; Q8, 2T, 2O, 2I match Haar through degree 3, 5, 7, 11 | finite | PROOF-WRITTEN, COMPUTED | classical designs | [Lemma 0002](docs/LEMMA-0002-HAAR-MOMENTS.md), [Lemma 0003](docs/LEMMA-0003-SUBGROUP-DESIGNS.md) |
| YM4-02c | Reflection positivity; positive transfer matrix with simple top eigenvalue; site-sign characterization | finite, β > 0 | PROOF-WRITTEN (sign theorem possibly new) | Osterwalder–Seiler 1978, Lüscher 1977 | [Lemma 0004](docs/LEMMA-0004-REFLECTION-TRANSFER.md), [sign note](docs/NOTE-YM4-02c-SITE-SIGN.md) |
| YM4-02d | λ₁/λ₀ ≤ tanh(βN_ℓ) | fixed lattice; tends to 1 with volume | PROOF-WRITTEN, COMPUTED | Birkhoff 1957, Bushell 1973 | [note](docs/NOTE-YM4-02d-QUANTITATIVE-GAP.md) |
| YM4-02e, 04B | Volume-uniform bounds for tanh β < 1/14 (transfer) and β < 1/18 (Dobrushin, 18β) | **strong coupling** | PROOF-WRITTEN, COMPUTED | Dobrushin 1968, Föllmer 1982, Seiler 1982 | [02e](docs/NOTE-YM4-02e-KSTEP-AND-LOCALITY.md), [04B](docs/NOTE-YM4-04B-LOCAL-CLUSTER-20261107.md) |
| YM4-03 | Exact gauge-equivariant one-scale decimation and Haar pushforward; 2D closure | finite | PROOF-WRITTEN, COMPUTED | Migdal 1975, Kadanoff 1976, Witten 1991 | [note](docs/NOTE-YM4-03-ONE-SCALE-BLOCKING.md) |
| **YM4-03C** | Exact rational b = 2 blocked action through β¹⁰ (χ₁ enters at β⁸, the chair at β¹⁰) | **strong coupling** | COMPUTED; Rust engine byte-reproducible | strong-coupling expansions (Drouffe–Zuber 1983) | [note](docs/NOTE-YM4-03C-BLOCKED-ACTION.md) · `reviews/fable5-ym4-03c-engine/` |
| YM4-04A | Two exact ternary blocks 18⁴ → 6⁴ → 2⁴ | strong coupling; flows toward β = 0 | COMPUTED | — | [note](docs/NOTE-YM4-04-TWO-TERNARY-BLOCKS-20261107.md) |
| YM4-05A | 2D heat-kernel semigroup; 4D one-link six-staple integral | exact controls | COMPUTED | character expansion | [note](docs/NOTE-YM4-05A-CHARACTER-WEAK-COUPLING-20261107.md) |
| YM4-07B / 07C / SW01 | Physical-unit bridge lemma; source-transfer gate; spectral-window bound | conditional | PROOF-WRITTEN. SW01 bounds the gap from **above**. 07C's S₃ input only sets a threshold. | — | [07B](docs/NOTE-YM4-07B-QUANTIFIED-CONTINUUM-BRIDGE-20261116.md), [07C](docs/NOTE-YM4-07C-WILSON-SOURCE-PROJECTION-BRIDGE-20261120.md), [SW01](docs/certificate-atlas/NOTE-SPECTRAL-WINDOW-DUAL-20261121.md) |
| WT01, WC01, WV01, WG01–WG09 | Exact one-link character transfer; C0/C2/C4 moments; centre sectors; first-excitation ordering; neutral 42-band | **spatial L = 2**, mostly 0 < β ≤ 1/100 | COMPUTED | 't Hooft flux sectors (1979) | [WT01](docs/NOTE-YM4-SU2-WILSON-LOCAL-TRANSFER-20261121.md), [WG03](docs/NOTE-YM4-WG03-FIRST-SU2-CENTER-CHARGED-ENERGY-ORDER-20261121.md), [WG09](docs/NOTE-YM4-WG09-FINITE-BETA-ORDER-CERT-20261121.md) and the other `docs/NOTE-YM4-W*` notes |
| VOL01–VOL05 | Selection rules; cube Haar integral 1/16; fourth-order Schur coefficient | strong coupling, L ≥ 3 | PROOF-WRITTEN, COMPUTED | character expansion | [VOL03](docs/certificate-atlas/NOTE-YM4-VOL03-CUBE-HAAR-NAVIER-CERTIFICATE-20261122.md), [VOL04](docs/certificate-atlas/NOTE-YM4-VOL04-COMPLETE-FOURTH-SCHUR-20261122.md) and the other VOL0x notes |
| VOL06 | Λ₁/Λ₀ ≤ 18β for β < 1/18, uniformly in spatial volume | **strong coupling** | PROOF-WRITTEN (classical theorem, explicit constant) | Osterwalder–Seiler 1978 | [note](docs/certificate-atlas/NOTE-YM4-VOL06-FULL-PHYSICAL-STRONG-COUPLING-GAP-20261122.md) |
| VOL07 | A uniform block covariance rate implies a uniform transfer gap | — | CONDITIONAL; the hypothesis is the open mass-gap rate (MG) | standard clustering ⇔ gap | [note](docs/certificate-atlas/NOTE-YM4-VOL07-PHYSICAL-BLOCK-GAP-CRITERION-20261122.md) |
| VOL08–VOL11 | Plaquette deficit ≤ R(β) = 1/β + (4/(3β)) log(1536 β^{3/2}) uniformly in volume; good- and bad-star bounds; factorization on plaquette-disjoint links | **weak coupling, one lattice scale** | PROOF-WRITTEN, COMPUTED arithmetic; joint bad-island bound OPEN | Bałaban (large fields), Chatterjee 2016 | [VOL09](docs/certificate-atlas/NOTE-YM4-VOL09-PERIODIC-GOOD-STAR-FREQUENCY-20261122.md), [VOL11](docs/certificate-atlas/NOTE-YM4-VOL11-SEPARATED-DEFECTS-20261122.md) |
| **VOL12** | Unconditional bounds for **every** set: μ(S ⊆ bad stars) ≤ ρ⋆^\|S\|, with ρ⋆ = 6·1536·e^{3/4}β^{3/2}e^{−βε/64}; island tail ≤ 72^{m−1}ρ⋆^m; ρ⋆ ≤ 18⁻³ gives 18^{−m−2} | **weak coupling, one lattice scale; even L ≥ 4** | PROOF-WRITTEN (AI-written, awaiting human review), COMPUTED geometry and fixtures | chessboard estimates (Fröhlich–Lieb 1978; Fröhlich–Israel–Lieb–Simon 1978) | [note](docs/certificate-atlas/NOTE-YM4-VOL12-CHESSBOARD-BAD-STAR-CLUSTERS-20261124.md) · `tests/ym4_su2_vol12_chessboard_clusters.py` |
| **VOL14** | One blocking step at small field: the VOL14-C nonlinear SU(2) path-average map; exact flat tree-gauge floors 1/105 (D1) and 1/40 (D2S) and flat weighted locality (D2; D2S at rate ln(11/10)); background-uniform covariant locality of the reference Hessian (D3L with D3M's κ ≤ 2592/2303); D3N: any uniform relative floor ρ > 0 would give locality of the background Hessian | **small field (plaquette angle ≤ 1/30), b = 3, one blocking step** | PROOF-WRITTEN (AI-written; AI-reviewed except VOL14-A, D2S, D3N), COMPUTED (exact checkers, frozen receipts); D3N CONDITIONAL; the uniform relative floor is OPEN | Bałaban (propagators 1984; averaging operations 1985); Combes–Thomas (1973) | [D3L](docs/certificate-atlas/NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md), [D3M](docs/certificate-atlas/NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md), [D2S](docs/certificate-atlas/NOTE-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.md), [D3N](docs/certificate-atlas/NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md) · [atlas ledger](docs/certificate-atlas/BRIDGE-LEDGER.md) |
| YM4-06A | S₃ flat sectors on the 3-torus (21 orbits); lock cost min(8, 3L_min) | finite group, structure only | PROOF-WRITTEN, COMPUTED | Burnside counting | [note](docs/NOTE-YM4-06A-GLOBAL-LOCK-20261110.md) |
| YM4-05B | Cantor-27 surrogate update | **not Yang–Mills** | computational experiment only | — | [note](docs/NOTE-YM4-05B-CANTOR27-20261107.md) |
| YM4-04 … 08 | Uniform multiscale control as β(a) → ∞; continuum limit and OS reconstruction; physical mass gap; all compact simple groups; external audit | — | **OPEN** | Bałaban 1984–89; Magnen–Rivasseau–Sénéor 1993 | [obligation ledger](docs/PROOF_OBLIGATIONS.md) |

**Where the real difficulty is.** Every volume-uniform estimate above, VOL12 and VOL14 included, holds either at strong coupling or at a single lattice scale. A physical mass gap needs control across the roughly β-many scales between the lattice spacing and the confinement length. That is the open uniform clustering rate (MG), which is also the hypothesis of VOL07.

## Reproduce

```bash
bash scripts/run_all_tests.sh                       # every tests/test_*.py, plus every VOL03–VOL14 checker against its receipt
python3 -I -B scripts/no_float_gate.py .            # integer-only static gate
python3 -I -B scripts/check_docs_integrity.py       # Markdown control characters and relative links
python3 -B tests/test_exact_su2_4d.py               # one check, about 0.1 s
```

The full run has 56 runs, including the 16 VOL14 receipt replays added on 4 December 2026; it took 28 minutes in the hosted nightly that day (11 of them for the D2S replay) and about 30 minutes on two local cores; `test_k_step_locality.py` alone takes about 6–10 minutes. CI runs the same suite unfiltered on every push to `main` and nightly (`.github/workflows/ym4-run-all-nightly.yml`). The other workflows are path-filtered per track.

## Repository map

| Path | Contents |
|---|---|
| [PROBLEM.md](PROBLEM.md) | Model, the three targets, current status and corrections |
| [docs/](docs/) | Lemmas 0001–0004 and the YM4-* notes |
| [docs/certificate-atlas/](docs/certificate-atlas/) | VOL notes, frozen `.hbp` receipts, the bridge ledger and the proof-node atlas |
| [docs/PROOF_OBLIGATIONS.md](docs/PROOF_OBLIGATIONS.md) | Ledger of the remaining obligations |
| [docs/REFERENCES.md](docs/REFERENCES.md) | Prior work by track |
| `tests/`, `scripts/` | Exact-arithmetic checkers, the no-float gate and the run-all script |
| `reviews/` | Archived AI-seat reviews and replays (internal checks, not refereeing) |
| [CHANGELOG.md](CHANGELOG.md) | Dated history and the previous README |

**Related.** A companion repository studies finite S₃ gauge Hamiltonians in 2+1 dimensions. S₃ is not a subgroup of SU(2), so its results are a separate model and are not inputs to the SU(2) estimates here.
