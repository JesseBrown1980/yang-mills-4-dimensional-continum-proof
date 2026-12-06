# Four-dimensional Yang–Mills Certificate Atlas

**[▶ Open the live main atlas](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html)** · **[Companion finite atlas](https://raw.githack.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/main/docs/certificate-atlas/atlas-current-20261120.html)**. Current main inventory: 138 nodes, 720 resources, 160 PR records (December 5).

**Research in review (status checked December 4, 2026):** [spherical Wilson research atlas — pinned draft preview](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/index.html) · [VOL30 spherical Fischer playback](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol30-spherical-fischer.html) · [VOL32 exact Haar correlations](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol32-exact-haar-correlations.html) · [VOL33 connected shell residuals](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol33-connected-shell-residual.html) · [VOL34 independent Metropolis](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/ym4-vol34-independent-metropolis.html) · [VOL35 L8/L10 comparison](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol35-lattice-volume-comparison.html). These are separate, unmerged research views from the draft [PR #113](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/113); the pinned draft's numerical measurements retain their exploratory status. Blocking research: [VOL13 — PR #121](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/121) is still an open draft. The VOL14 line is merged (VOL14-A in [#122](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/122); the VOL14-C note reached `main` through the D-line stack after [#123](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/123) was closed; D1–D3N through #141–#162) and is indexed in the atlas as 16 nodes. The VOL14-B patches cited by VOL14-C are not published in this repository, and the early D3A draft [#127](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/127) is superseded by the merged D3A note. Research links are additional navigation; the main proof-node inventory retains its own source and review statuses.

## December 6 — VOL14-D3K: exact weighted square floor of H_ref at the D3F fixtures (Re(W H_ref W⁻¹) ⪰ 1/150 at t = 11/10)

**AI-authored integer certificate (proof seat). Local replay of all 240 pieces PASS (diagonal-dominance slack ≥ 2⁻¹⁶ in every row); hosted 24-cell replay and independent review pending.** At both D3F rational Abelian fixtures (δ = 1/30, 1/36), on every periodic coarse torus the fixture tiles and for every centre y, Re(W H_ref W⁻¹) ⪰ 1/150 on the block space Z with W = (11/10)^dist(·, y). So H_ref⁻¹ decays at rate ln(11/10) ≈ 0.095 per coarse step with weighted inverse ≤ 150: the same rate as the flat certificate D2S, about 19× faster than the uniform D3L + D3M bound. This converts the floating-point square certificates of reviews 39 and 42 into an exact check at two fields (the "review 39 fixture check"). The method:
- review 35's square split on a background: the plaquettes of plane p based in block X, together with the four face corrections they touch, live on the 2 × 2 block square, and block columns are transported by Ad(q̂⁻¹) of the crossing means;
- review 42's five-field corrections in D2S's integer basis, with the last corner the exact remainder −mG − Σ, and five weight patterns cosh(k ln t) that cover every square, block and centre;
- at the Abelian fixtures each piece splits exactly into a neutral 960 × 960 and a charged complex 960 × 960 block, so 2 fixtures × 2 block classes × 6 planes × 5 patterns × 2 sectors = 240 matrices, each assembled in complex balls at 2⁻⁸⁰ (VOL14-C constraint rows over 10,473 path pairs, no square roots) and proved by D3I's fixed-point Cholesky of A − 2⁻¹⁴ with a diagonally dominant remainder.

At the flat field the same construction reproduces D2S's integer plaquette rows exactly. The expectation file pins all 240 matrix digests. **Fixtures and H_ref only:** a floor uniform over admissible backgrounds (YM4-27S), H_aug locality at the fixtures, D3J and the continuum remain OPEN. [Derivation](NOTE-YM4-VOL14D3K-FIXTURE-SQUARE-FLOOR-20261206.md) · [expectations](EXPECTED-YM4-VOL14D3K-FIXTURE-SQUARE-FLOOR-20261206.hbp) · [integer checker](../../tests/ym4_vol14d3k_fixture_square_floor.py) · [fan-in](../../tests/ym4_vol14d3k_fan_in.py). Interactive graph inventory unchanged.

## December 5 — atlas rebaseline: existence imported, mass gap is the target

The atlas now has **138 nodes** (VOL14-D3I and the split-off single-step node YM4-27S). The eleven continuum subgates were rebaselined after the Yang–Mills working group's [assessment](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/README.md) of OpenAI's Lean construction, which states existence of a Wightman QFT as a scaling limit of 4D Wilson lattice gauge theory for every simple compact group, without uniqueness of the infinite-volume limit or a mass gap.
- **Imported, not proved here:** YM4-29 and YM4-Q09 are EXTERNAL. Nothing in this repository has replayed that Lean package or matched its statements to the SU(2) Wilson target (EXT-OPENAI-VERIFY stays a candidate).
- **The open target:** YM4-Q10 is the MG statement, uniform exponential clustering along the tuned Wilson sequence. Its critical inputs YM4-Q07, YM4-Q08, YM4-27S (the uniform relative floor for one blocking step) and YM4-27 (the multiscale iteration) are OPEN.
- **Downgraded / retired:** YM4-Q01–Q06 are an optional finite-volume route (still OPEN). YM4-Q11, the finite-S₃ to SU(2) map, is retired.

Details: [December 5 ledger entry](BRIDGE-LEDGER.md). Reviews 39, 41 and 42 are indexed as floating-point research, not certificates.

## December 5 — VOL14-D3I: charged inertia at the D3F fixtures (H_aug ≻ ½·H_ref on all 256 charged sectors)

**AI-authored integer certificate (proof seat). Local replay of all 256 sectors PASS; hosted 32-cell replay PASS (PR #168); independent review pending.** At both D3F rational Abelian fixtures (δ = 1/36, 1/30) and for every one of the 128 translation characters, the Hermitian form of 2·H_aug − H_ref is certified ⪰ 1/128 on a 480-dimensional complex superspace of the charged tangent space T_k. So H_aug − ½·H_ref ≻ 0 on every charged sector, which closes D3H's next gate 2. D3H's neutral bound (1739/1800, from D3G-A) and the U(1) block splitting then give H_aug ⪰ ½·H_ref on the whole tangent space at both fixtures. The method:
- every coefficient (the plaquette jets, and the face multiplier term over 10,473 path pairs per face) is assembled as an integer complex ball at 2⁻⁸⁰ from D3F's stereographic links;
- the result is Bloch-folded with exact phases and reduced to free coordinates through e₋ face pivots that are structurally zero elsewhere, so no ball-arithmetic implication of the e₊ constraints is used;
- each 960 × 960 real embedding is proved by a fixed-point Cholesky of A − 2⁻⁶ with a diagonally dominant remainder that absorbs every enclosure radius.

The expectation file pins all 256 matrix digests, so the hosted run is an exact reproduction. **Fixtures only:** the transfer to the exact stationary point (an integer Krawczyk, D3J), the uniform D3 relative floor over backgrounds and the continuum remain OPEN. [Derivation](NOTE-YM4-VOL14D3I-CHARGED-INERTIA-20261205.md) · [expectations](EXPECTED-YM4-VOL14D3I-CHARGED-INERTIA-20261205.hbp) · [integer checker](../../tests/ym4_vol14d3i_charged_inertia.py) · [fan-in](../../tests/ym4_vol14d3i_fan_in.py). Interactive graph inventory unchanged.

## December 4 — the VOL14 blocking line is in the atlas

Sixteen nodes, **YM4-VOL14-A … YM4-VOL14-D3N**, are indexed in `certificates.json`, `ATLAS-INDEX.hbp`, all twelve camera views and the four overview panels, with source cards pinned to commit `54a5015`. Fifteen are DRAFT_CHECKED (exact checkers with hosted replay; AI-authored, with the independent AI review named on each card; D2S and VOL14-A have none yet) and D3N is CONDITIONAL on the OPEN uniform relative floor. The [ledger entry](BRIDGE-LEDGER.md) maps them to the OPEN multiscale nodes YM4-27 and YM4-Q08; all eleven continuum gates remain OPEN. The manifest also indexes reviews 06–38, the WT01 prediction receipt missed on November 21, and PR records #107–#162, and records four PR lifecycle changes since November 24 (#102–#104 merged, #83 draft). [overview.svg](overview.svg) parses as XML again: a bare `<` in a VOL05 tooltip had cut the standalone image after its first panel since November 22. Floating-point research in reviews 23–38 is not registered as certificates. The status lines inside the VOL14 notes were written when each note was authored (several still say "hosted replay pending"); the notes are frozen sources, so their current replay and review status is recorded on the source cards and in the ledger instead. From December 4 the nightly run also replays every VOL14 receipt except D3H, whose 20-cell replay runs weekly in its own workflow.

## November 24 — VOL12 unconditional periodic bad-star and island bound

[Proof](NOTE-YM4-VOL12-CHESSBOARD-BAD-STAR-CLUSTERS-20261124.md) · [checker](../../tests/ym4_su2_vol12_chessboard_clusters.py) · [prediction](PREDICT-YM4-VOL12-CHESSBOARD-CLUSTERS-20261124.hbp) · [receipt](YM4-VOL12-CHESSBOARD-CLUSTERS-20261124.hbp) · [merged PR #119](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/119).

VOL12-A–E are indexed in all twelve camera views and four overview panels. The original SU(2) equilibrium bound holds on even periodic L >= 4 at one lattice scale: arbitrary-set probability <= rho_star^|S|; rooted island probability <= 72^(m-1) rho_star^m. The VOL10 conditional joint input is now supplied in this regime. Arbitrary-boundary conditioned control, odd L, external human mathematical review and all eleven continuum gates remain OPEN. Atlas coordinates are navigation only.

Inventory after VOL12: 120 nodes, 558 resources, 107 PR records.

## December 3 — VOL14-D2S: signed square certificates (flat floor 1/40, weighted rate 6× D2)

**AI-authored derivation (proof seat) with an exact integer checker and certificate data. Local replay PASS, plain and `-O` byte-identical; hosted replay PASS (PR #159); independent review pending.** For the flat b = 3 operator H on Z, the plaquettes of each coordinate plane group into 2 × 2 block squares. This gives an exact split H = Σ τ(Q_p^K) into positive pieces, verified against D3L's flat H at all 33 offsets. Moving positivity between overlapping squares through diagonal-block corrections, with the last correction taken as the exact remainder, yields integer-checked certificates:
- **floor** H|_Z ≥ 1/40 (D1: 1/105; true value 0.032644);
- **weighted locality** Re(W H W⁻¹) ≥ 1/80 for W = (11/10)^dist(·, y), on every periodic torus and for every centre y. Every square of an ℓ¹ torus-distance weight carries one of five local patterns, so 30 pieces (6 planes × 5 patterns) cover all cases. Hence ‖H⁻¹_{XY}‖ ≤ 80·(10/11)^dist: rate ln(11/10) ≈ 0.0953, against D2's ln(65/64) ≈ 0.0155, and covariance prefactor < 1259, against 3000.

Each of the 36 PSD pieces (960 × 960) is proved by an integer fixed-point Cholesky with a diagonally dominant remainder. **Flat only:** background locality (D3L/D3N), the D3 relative floor and the continuum remain OPEN. [Derivation](NOTE-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.md) · [receipt](YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.hbp) · [expectations](EXPECTED-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.hbp) · [integer checker](../../tests/ym4_vol14d2s_signed_square_floor.py). Interactive graph inventory unchanged.

## December 3 — VOL14-D3N: relative-floor transfer (which D3 constant locality needs)

**AI-authored derivation (proof seat) with an exact integer checker. Local replay PASS, plain and `-O` byte-identical; hosted replay and independent review pending.** If H_aug ⪰ ρ·H_ref with some ρ > 0, then D3L and D3M's κ = 2592/2303 give Re(W H_aug W⁻¹) ≥ ρ/(194κ²) − (115κ² + 2β)(t − 1)² for every t > 1, where β bounds the off-diagonal block Schur norm of H_aug − H_ref. The new integer piece is a t-uniform pre-cancellation envelope, F_pre(t) ≤ 115(t − 1)² for all t > 1, with the majorant's Perron root certified in [114, 115]; it reproduces both D3L rates. Findings:
- at D3M's κ, D3L's rates 201/200 and 257/256 give no floor for ρ ≤ ½, even at β = 0;
- every ρ > 0 gives a slower rate, scaling like √ρ: at ρ = 2/5 and β ≤ 8, t = 1 + 1/446 with weighted inverse ≤ 1228, which is 2.3 times the original VOL14 rate;
- **the D3 constant ½ is not required.** ρ = 2/5 matches the localized route's measured margin (review 32).

Still OPEN: the uniform D3 relative floor at any explicit ρ, a certified β (floating-point estimate ≤ 6), the multiscale use of the slower rate, human review and the continuum. [Derivation](NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md) · [receipt](YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.hbp) · [expectations](EXPECTED-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.hbp) · [integer checker](../../tests/ym4_vol14d3n_relative_floor_transfer.py). Interactive graph inventory unchanged.

## November 29 — VOL14-D3M: face-factor lemma

**Analytic derivation and local exact replay PASS; hosted and independent mathematical review pending.** On the original b=3 VOL14-C tree-gauge small-plaquette domain (angles ≤ 1/30), weighted loop-area moments of all 10,473 paths per direction give |V| ≥ 31/32 and both raw face inverse norms ≤ 2592/2303 < 23/20. The nonflat crossing projector is controlled by combining its signed face terms before taking norms; the original D3L envelope remains valid. D3L's face-factor hypothesis is supplied on this domain. Weighted accretive floors at t=201/200 and 257/256 are respectively 1709929353453169/4320555791811840000 and 7730177895964273/4320555791811840000, both > 1/3000. The original D2 faster rate, uniform augmented charged positivity, multiscale use, human review and continuum remain OPEN. [Derivation](NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md) · [receipt](YM4-VOL14D3M-FACE-FACTOR-20261129.hbp) · [expectations](EXPECTED-YM4-VOL14D3M-FACE-FACTOR-20261129.hbp). Interactive graph inventory unchanged.

[Independent AI review 22](../../reviews/22-VOL14D3M-FACE-FACTOR-REVIEW-2026-11-29.md) checks the averaged face-map lemma line by line. It confirms the crossing-projector repair to D3L's written argument; D3L's integer receipts are unchanged. Floating-point cross-checks: all 125,676 loop fillings equal their algebraic-area lower bound, and the per-path bounds are attained exactly by plane-aligned Abelian fields at θ_max = 1/30. These checks are not certificates.

[AI scoping review 23](../../reviews/23-UNIFORM-RELATIVE-FLOOR-SCOPING-2026-11-29.md) treats the next D3 obligation, a uniform relative floor H_aug ⪰ ½·H_ref over every admissible background. At the hardest M = 2 fields the colour spin coupling ⟨F,[a,a]⟩ causes the whole drop, while the multiplier term is positive. The crude background-uniform envelope bound closes the floor only for plaquette angles below about 3×10⁻⁶, so a structural argument is needed at δ = 1/30. This is floating-point numerics, not a certificate.

[AI research review 24](../../reviews/24-LEVY-STRUCTURE-AND-INTERFACE-ROUTE-2026-11-29.md) writes the first-order relative-floor operator exactly as two Lévy-area couplings: colour spin on plaquettes and multipliers on block faces. Their separate drop constants (11.29 and 7.21) cancel globally to 7.53, and the multiplier term alone is indefinite. It proposes an interface-potential ("shadow space") certificate supported by review 19's measured interface decay of about 1.2 e-folds per cell. This is floating-point numerics, not a certificate.

[AI research review 25](../../reviews/25-INTERFACE-LOCALITY-AT-M4-2026-11-30.md) measures interface ("shadow space") locality on the M = 4 torus at the hardest known field. The augmented interface operator H_aug − ½·H_ref decays like the flat one (1.48 / 1.33 e-folds per cell, against flat 1.50 / 1.38). The covariant floor at M = 4 equals the M = 2 value 0.7710, and patch floors of 0.940, 0.822 and 0.795 show the weak modes span several blocks. The decay rate tracks about 6·√(floor − c), and a Combes–Thomas argument makes locality a consequence of a certified floor margin. This is floating-point numerics, not a certificate.

[AI research review 26](../../reviews/26-GLUING-THE-RELATIVE-FLOOR-2026-11-30.md) asks what it costs to glue the relative floor from patches. Scalar (IMS) tents in the natural coordinates fail, losing about 350/(L+1)² relative to the flat Hessian, because H₀ on Z has condition number about 500. In H₀-whitened coordinates the flat loss vanishes exactly. At the hardest known field (tiled M = 4), 2⁴-block patch floors of 0.819 and a gluing term of about −0.148 give a glued bound of about 0.65, against the true floor 0.771 and the target ½. This is floating-point numerics, not a certificate.

[AI research review 27](../../reviews/27-GLUING-ROBUSTNESS-2026-11-30.md) tests whether the glued relative floor of review 26 is robust. At the tiled worst field, patch floors at 9 of 16 offsets span only [0.8173, 0.8193]. At a second, non-periodic admissible hard field (θ_max = 0.0333, floor 0.808), the glued bound is about 0.678. At both fields the gluing loss is about 0.64 × the floor drop, which suggests the c = ½ target needs floor ≳ 0.67 (worst known admissible floor: 0.771). This is floating-point numerics, not a certificate.

[AI research review 28](../../reviews/28-CERTIFYING-THE-GLUING-TERM-2026-11-30.md) asks how the gluing term of the localized relative-floor certificate can be bounded. Block-norm envelopes from exact block columns overshoot by about 7× (1.07 against the true 0.148), so a D3L-style norm bound cannot certify it. A local window-SOS split keeps most of the cancellation: 0.319 with 2⁴ windows and 0.233 with 3⁴ windows. The resulting two-level local bound is about 0.57 at the hardest known field, which clears ½ narrowly. M = 4 wrap-around makes this mildly optimistic, so M ≥ 6 is next. This is floating-point numerics, not a certificate.

[AI research review 29](../../reviews/29-WINDOW-SOS-AT-M6-2026-12-01.md) recomputes the 3⁴-window gluing term on the M = 6 torus, where block pairs are counted as in infinite volume. The result is g_W ≈ 0.249, against 0.233 at M = 4, where wrap-around flattered it by about 6%. The two-level local bound at the hardest known field becomes about 0.55, minus two small terms still to be computed. That clears ½ by only about 0.03–0.05, so wider tents or an optimized pair split are needed. This is floating-point numerics, not a certificate.

[AI research review 30](../../reviews/30-LONG-RANGE-REMAINDER-AT-M6-2026-12-01.md) measures the long-range remainder of the window split from an exact M = 6 block column: block pairs three or more apart carry a norm envelope of only 0.027. The local bound at the hardest known field becomes about 0.524 − 0.25ε with no cancellation credited, or about 0.54 otherwise. It clears ½ narrowly, and wider tents (L = 3) come next. This is floating-point numerics, not a certificate.

[AI research review 31](../../reviews/31-WIDER-TENTS-2026-12-02.md) reruns the localized gluing with wider, three-block sine tents on the M = 6 torus. The gluing term falls from 0.249 to 0.173, while the 3⁴-box patch floor (0.792) costs only 0.025. The local bound at the hardest known field rises from about 0.52 to about 0.58, a margin of about 0.08 over ½ before the ε correction. This is floating-point numerics, not a certificate.

[AI certificate brief, review 32](../../reviews/32-CERTIFICATE-BRIEF-LOCALIZED-RELATIVE-FLOOR-2026-12-02.md) sets out, for the proof seat, the localized route to the uniform relative floor as an exact inequality chain: whitening, three-block tents, 3⁴ windows and four local lemmas. It adds measurements at the hardest known field: the window-weighting correction ε ≈ 0.31, an ε-free reformulation with threshold about 0.25, and patch floors that do not depend on position. The localized bound is about 0.47–0.53: marginal at c = ½, viable at c = 0.4. The brief asks which c the downstream argument needs. This is floating-point numerics, not a certificate.

[AI research review 34](../../reviews/34-WHERE-THE-LOCALITY-RATE-IS-LOST-2026-12-03.md) asks where D3N's slow locality rate (about 0.0022 per coarse step) is lost. The weighted floor itself, computed at M = 4 with ℓ¹ weights, stays positive to η ≈ 0.15, and the hardest known background changes it by only about 1%. That is about 70 times the certified rate. The loss is about 20 in floor (D3N's ρ/(194κ²) against the measured 0.0324) and about 180 in the defect coefficient (cancellation-free 162·η² against a measured 0.9·η²). An exact Gram identity, Re(W KᵀK W⁻¹) = K_cᵀK_c − K_sᵀK_s, shows that with absolute values the inter-block term costs the same as D3N's envelope, so the whole gap is sign cancellation. The review proposes a signed flat Bloch certificate and a sharper floor, and asks the multiscale design which rate per b = 3 step it needs. This is floating-point numerics, not a certificate. [Source inventory](../../reviews/34-SOURCE-INVENTORY-20261203.md).

[AI research record, review 35](../../reviews/35-SIGNED-SQUARE-CERTIFICATE-SEARCH-2026-12-03.md) documents the floating-point search behind VOL14-D2S. It records the decisions taken after review 34: a target of about 0.1 per b = 3 step, and signed flat certificates first. Square certificates are essentially tight: the floor is feasible up to 0.032 against the true 0.032644, and all 8 weighted direction classes are feasible at t = 11/10. A shared-correction torus mode reaches m = 1/80. Not a certificate. [Source inventory](../../reviews/35-SOURCE-INVENTORY-20261203.md).

[AI research review 36](../../reviews/36-SQUARE-CERTIFICATES-AT-BACKGROUNDS-2026-12-03.md) asks whether the D2S square certificates survive nonflat backgrounds. The plaquette split is covariant, so flat corrections give an exact identity at every background, and a uniform floor reduces to positivity of local square pieces. Measured shifts are small and second order (about 1.15·θ², 2000 times below envelope estimates). But a flat-correction certificate can carry only about 1.4·10⁻³ of margin per plane, so on θ ≤ 1/30 it is marginal: a robust fit at m = 1/100 fails on the hardest known field and passes it at half amplitude. The levers are a smaller small-field domain (about 1/60) or background-adapted corrections. Floating point, not a certificate. [Source inventory](../../reviews/36-SOURCE-INVENTORY-20261203.md).

[AI research review 37](../../reviews/37-BACKGROUND-ADAPTED-SQUARE-CORRECTIONS-2026-12-03.md) carries out the approved decision: keep δ = 1/30 and adapt the square corrections to the background. On the hardest known field (gopt_v4, θ_max = 0.0333), block-local class-dependent corrections with a zero sum per block, which keep the exact identity, make all 96 square pieces positive at m = 1/100 (minimum +7.9·10⁻⁵, independently checked). Flat corrections fail there by up to 9·10⁻³. The adaptation tracks the orientation of the block curvature, not its strength, pointing to a covariant quadratic rule as the next step. Floating point, not a certificate. [Source inventory](../../reviews/37-SOURCE-INVENTORY-20261203.md).

[AI research review 38](../../reviews/38-TRANSPORTED-SQUARE-CORRECTIONS-AND-RESIDUAL-GAUGE-2026-12-03.md) fits a rule for the background-adapted square corrections and finds the cause of the background failures. The D1 coordinates of a block's crossing links carry the neighbouring block's colour frame. Rotating them by the block's own coarse link gives a parameter-free rule that keeps the exact identity and is exactly covariant under residual (block-constant) gauge transformations; those transformations map the small-field domain to itself. One flat correction set fitted in the transported frame on gopt_v4 alone keeps every square piece ≥ 10⁻⁴ at m = 1/100 there and on five held-out fields. Untransported flat corrections fall to λ_min ≈ −0.1 under a random residual gauge, even at zero curvature. This also corrects review 36: the δ ≈ 1/60 fallback is not supported. Floating point, not a certificate. [Source inventory](../../reviews/38-SOURCE-INVENTORY-20261203.md).

[AI research review 39](../../reviews/39-TORUS-MODE-TRANSPORTED-CORRECTIONS-2026-12-05.md) carries review 38's transported rule into torus mode, the weighted square split of D2S at t = 11/10. The transport and the weight are both block-diagonal, and the weight is a scalar per block, so the exact identity and the residual-gauge covariance carry over. Review 35's flat torus corrections, even transported, fail on every background. One correction set shared by all five weight patterns, fitted on gopt_v4 and the tiled worst field, keeps all 480 square pieces positive at m = 1/150 on five periodic fields, three of them never fitted (nl_covrand7, gopt_v4_d60, flat), and at single blocks of three non-periodic fields. Lowering m by Δm raises every piece by exactly Δm/24, so it passes for m ≤ 1/137.8: a weighted inverse of about 138 at rate ln(11/10), against 80 for flat D2S and a certified background rate of 0.0022 for D3N. Floating point, not a certificate. [Source inventory](../../reviews/39-SOURCE-INVENTORY-20261205.md).

[AI research review 41](../../reviews/41-ADVERSARIAL-TEST-OF-TRANSPORTED-TORUS-CORRECTIONS-2026-12-05.md) is the adversarial test of review 39's correction set that the second cloud seat requested before any uniformity lemma. Eight new fields (random, smooth, Abelian-smooth, staggered Abelian and non-Abelian) were scaled to a largest fine plaquette angle of exactly 1/30. In the tree gauge of the fluctuation chart all eight fail at single blocks, with λ_min from −2.9·10⁻⁷ to −1.73·10⁻³. Lowering m cannot absorb this. H_ref's true weighted floor is unchanged (0.0243–0.0247 at t = 11/10), so the loss is structural. There are two modes. Smooth fields whose gauge-invariant coarse curvature (0.35–0.45) exceeds that of the training minimizers (≤ 0.24) fail; the same field at θ = 1/60 (coarse 0.18) passes. Rough fields fail even at small coarse curvature, and these may lie outside the admissible class of constrained minimizers. Review 39's "passes every test field" therefore holds only within its training family. A uniformity lemma must involve the coarse curvature, and the next test is a refit that includes smooth high-curvature fields. Floating point, not a certificate. [Source inventory](../../reviews/41-SOURCE-INVENTORY-20261205.md).

[AI research review 42](../../reviews/42-REFITTING-SHARED-CORRECTIONS-WITH-SMOOTH-FIELDS-2026-12-05.md) is follow-up (a) of review 41: a refit of the shared correction set that includes smooth high-curvature fields, at a single block. Training on the two minimizers plus smooth_s0 and smooth_s1 (28 L-BFGS iterations) lifts every training field to +6.5·10⁻⁵ to +9.2·10⁻⁵ and keeps the never-fitted minimizer-class holdouts at the margin. It extrapolates only partway: the Abelian-smooth field at coarse curvature 0.45 rises from −7.6·10⁻⁴ to −1.26·10⁻⁴. Adding that field to the training (33 more iterations) puts all five training fields, spanning coarse curvature 0.24 to 0.45, at +9.6·10⁻⁵ to +9.8·10⁻⁵, with the holdouts at +1.03·10⁻⁴. The rough staggered non-Abelian field stays at −6.21·10⁻⁴. Review 41's smooth-field failure is therefore a coverage gap: a proof needs a training set that provably contains the extreme points of the admissible class, or background-dependent corrections with an explicit continuity lemma, and all 16 block classes. Floating point, not a certificate. [Source inventory](../../reviews/42-SOURCE-INVENTORY-20261205.md).

## November 29 — VOL14-D3L background-uniform covariant locality, and reviews 19–21

**VOL14-D3L exact integer replay PASS.** The local replay passes, and the `-O` run is byte-identical. Rebuilding D1's curvature reconstruction S and D2's stencil K *without cancellation* gives background-independent envelopes for the covariant reference operator H_ref(U) at every tree-gauge background:
- ‖|S|_pre‖² ≤ 194, verified by an integer positive weight;
- F_pre(201/200) ≤ 29/10000;
- F_pre(257/256) ≤ 9/5000.

Hence Re(W H_ref(U) W⁻¹) ≥ 1/(194κ²) − κ²c(t). At κ = 1 and t = 201/200 this is ≥ 2187/970000. κ ≤ 23/20 suffices (κ ≤ 13/10 at t = 257/256). The flat D1 and D2 values (105 and 23/4620) are reproduced exactly. **Still OPEN:**
- the face factor κ (original D3L hypothesis, supplied by D3M on the angle ≤ 1/30 domain, pending independent review);
- D2's flat rate 65/64, which this sufficient test rejects;
- the downstream multiscale use of the slower rate, and the continuum.

[Proof and scope](NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md) · [frozen receipt](YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.hbp) · [expectations](EXPECTED-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.hbp) · [integer checker](../../tests/ym4_vol14d3l_covariant_locality.py).

Independent AI reviews (verified ball arithmetic or floating point; **not certificates**):
- **[Review 19](../../reviews/19-VERIFIED-SECTORS-EXACT-STATIONARY-POINT-AND-LEAST-ACTION-JUMP-2026-11-29.md).**
  - In 128-bit ball arithmetic, all 256 charged sectors at both D3F fixtures satisfy H_aug − c·H_ref ≻ 0, at c = ½ and at 899/1024 (1/30) and 918/1024 (1/36).
  - A Krawczyk test proves an exact constrained stationary point within 10⁻³⁰ of a refined point, about 3×10⁻¹² from each fixture. All 128 charged and 128 neutral sectors certify there.
  - A least-action ternary jump (Schur form of the Matrix Laws min-plus law) extends the bound to every temporal length on 12³ × 3L.
  - D3I integer inertia remains OPEN.
- **[Review 20](../../reviews/20-COVARIANT-FLOOR-IS-FLAT-TO-SECOND-ORDER-2026-11-29.md).**
  - The first-order background shift of the covariant floor vanishes exactly, by colour invariance.
  - On M = 2, the worst adversarial second-order coefficient found is about −2×10⁻³.
  - The infinite-volume flat floor is 0.032644, at the Brillouin-zone corner: 3.4× D2's certified 1/105.
- **[Review 21](../../reviews/21-UNIFORM-COVARIANT-LOCALITY-FROM-PRE-CANCELLATION-ENVELOPES-2026-11-29.md).** The pre-cancellation lift behind D3L.

The interactive graph inventory above is unchanged by this textual update.

## November 29 — VOL14-D3H charged covariant reconstruction

**Modular directional replay PASS; all 20 hosted GitRAM cells and fan-in PASS ([run 46281706035](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/46281706035)).** Both original D3F rational fixtures are SHA-pinned. At characters 0 and 127, the charged first-jet coefficient and mixed-jet directional reconstructions agree between the connector DAG and direct path enumeration in two prime fields. Eight local residue rows are frozen; the completed 20-cell hosted gate covers 512 directional keys (2 fixtures × 128 characters × 2 primes). This is not full Hermitian matrix assembly or a positivity certificate: all 256 charged inertia tests remain NOT_COMPUTED. From D3G-A's pinned premises the neutral covariant relative floor is at least 1739/1800. For D2, the exact length-one and length-two weight excesses give the conditional criterion m − (16641/34611200) R ≥ 1/220; covariant m and R remain OPEN. The frozen-trial Schur denominator must be a certified positive eliminated-block floor of H_aug − c H_ref, not of H_ref alone. Stationary charged continuity, uniform non-Abelian coercivity and continuum remain OPEN. [Proof and scope](NOTE-YM4-VOL14D3H-COVARIANT-CHARGED-REPLAY-20261129.md) · [local frozen anchors](EXPECTED-YM4-VOL14D3H-CHARGED-REPLAY-20261129.hbp) · [review 17](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/139).

[Independent AI review 18](../../reviews/18-VOL14D3H-REVIEW-2026-11-29.md) reproduces the anchors and previews all 256 charged sectors in floating point. The measured minima are 0.87824 and 0.89740 at tolerances 1/30 and 1/36 respectively; these are exploratory, not certified. D3I signed real-matrix enclosures and inertia remain OPEN. The interactive graph inventory above is unchanged by this textual update.

## November 22 — VOL11 original SU2 exponential Haar and genuine separated-plaquette joint certificate

[Continuous SU2 mathematical theorem](NOTE-YM4-VOL11-SEPARATED-DEFECTS-20261122.md) · [independent proof audit](../../reviews/YM4-VOL11-HAAR-JOINT-INDEPENDENT-AUDIT-20261122.md) · [original 4D integer source](../../tests/ym4_su2_vol11_separated_defects.py) · [exact frozen HBP](YM4-VOL11-SEPARATED-DEFECTS-20261122.hbp) · [PR #111](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/111).

Inventory: **115 source-linked proof nodes**, **553 evidence resources**, **104 PR records**, with VOL11-HAAR, VOL11-JOINT, and VOL11-AUDIT clickable in all 12 script-free camera views and 4 overview panels. At beta=81 the original continuous SU2 normalized Haar defect tail, conditional on an epsilon=1/16 good six-staple exterior, is **less than 1/1,000,000**. A separated original-link set factors conditionally in the full original SU2 Wilson law, yielding **q_beta^r** for the event of r marked defective plaquettes with all r gauge-invariant good exteriors. A full-Gibbs unconditional joint estimate includes explicit correlated bad-exterior contamination. The new deterministic Wilson energy budget improves the periodic good/bad exterior frequency to \(p_\star\le12R(\beta)/\epsilon\) (half the VOL09 union envelope), with an exact \(\beta=9^8,\epsilon=1/16\) value **11,456/43,046,721**. The bad-exterior **joint** activity, continuum physical-size cube, source weight and eleven original continuum gates remain OPEN, with 28 scope and negative controls preserving that boundary.


## November 22 — VOL10 original SU2 finite-box occupancy and conditional bad-island certificate

[Original SU2 theorem](NOTE-YM4-VOL10-BAD-ISLAND-CRITERION-20261122.md) · [independent analytic reconstruction](../../reviews/YM4-VOL10-ORIGINAL-SU2-BOX-ISLAND-AUDIT-20261122.md) · [integer-only original 4D graph](../../tests/ym4_su2_vol10_bad_island.py) · [frozen HBP](YM4-VOL10-BAD-ISLAND-20261122.hbp) · [PR #110](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/110).

Atlas inventory: **112 proof nodes**, **548 source-linked evidence resources**, **103 PR records**, across twelve script-free camera views and four overview projections. VOL10-BOX is a DRAFT_CHECKED original SU2 periodic finite-box probability bound and exact four-to-one defective-plaquette budget. VOL10-ISLAND is a CONDITIONAL 18-degree root-animal theorem with the model-specific original SU2 joint probability input explicitly OPEN. VOL10-AUDIT records a separate mathematical reconstruction and a deliberately correlated counterexample. A fixed physical-size arbitrary-boundary gauge-invariant cube, multiscale original SU2 bad-island activity, and all eleven continuum gates remain OPEN.


## November 22 — VOL09 uniform SU2 good-star frequency under periodic Gibbs measure

[Mathematical theorem](NOTE-YM4-VOL09-PERIODIC-GOOD-STAR-FREQUENCY-20261122.md) · [independent KL audit](../../reviews/YM4-VOL09-KL-PERIODIC-GOOD-STAR-AUDIT-20261122.md) · [integer-only reproducibility](../../tests/ym4_su2_vol09_periodic_good_star.py) · [frozen HBP](YM4-VOL09-PERIODIC-GOOD-STAR-20261122.hbp) · [PR #109](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/109).

The atlas now indexes **109 nodes**, **543 source resources**, and **102 PR records**. VOL09 and VOL09-AUDIT are distinct source-pinned DRAFT_CHECKED nodes in all twelve graph camera views and all four overview panels. Haar caps and convex free energy give a volume-uniform periodic equilibrium mean original SU2 plaquette deficit and gauge-invariant bad-star probability. An independent KL argument reconstructs the factor 4/3 in the exact bound. A shrinking star alignment tolerance can coexist with vanishing bad-star frequency as beta grows. The remaining physical-size arbitrary-boundary cube, correlated bad-island controls, continuum field construction and eleven original continuum gates remain OPEN.


## November 22 — VOL08 original SU(2) Wilson good/bad boundary certificate

[Full continuous-Haar proof](NOTE-YM4-VOL08-ORIGINAL-SU2-WILSON-STAR-20261122.md) · [Independent integration-by-parts review](../../reviews/YM4-VOL08-HAAR-BY-PARTS-INDEPENDENT-AUDIT-20261122.md) · [exact 4D integer checker](../../tests/ym4_su2_vol08_wilson_star.py) · [frozen HBP](YM4-VOL08-WILSON-STAR-20261122.hbp) · [PR #108](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/108).

The research atlas contains **107 proof nodes**, **538 evidence resources** and **101 PR records**, with three new VOL08 nodes linked in all twelve 3D graph camera views and all four overview panels. The full original SU2 local conditional on an aligned gauge-invariant star gives an exact bound **401/8640** for one original Wilson plaquette failure at beta 81. A realizable single-exterior-link center flip produces a common gauge-invariant plaquette TV separation **at least 29/36** at the same coupling. A different continuous SU2 Haar proof uses exact integration by parts. All three nodes remain DRAFT_CHECKED pending external human review; the original weak-coupling physical-size cube and bad-block probability are OPEN along with eleven continuum gates.


## November 22 — VOL07 physical-block mass acceptance interface

[Physical-block criterion note](NOTE-YM4-VOL07-PHYSICAL-BLOCK-GAP-CRITERION-20261122.md) · [exact integer rate controls](../../tests/ym4_su2_vol07_block_rate.py) · [frozen HBP](YM4-VOL07-PHYSICAL-BLOCK-RATE-20261122.hbp) · [draft PR #106](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/106).

The 4D atlas now indexes **104 proof nodes**, **533 evidence resources**, and **100 PR records** in the VOL07 atlas research branch. VOL07 is CONDITIONAL and VOL07-RATE is DRAFT_CHECKED, visible in all twelve graph-camera views and four-panel overview. The exact theorem translates all bounded original Gauss-invariant spatial-slice block covariance rate q(a)^n into full spectrum ratio <=q(a)^(1/b(a)) and physical mass >=-log(q(a))/(a b(a)). The attached integer tests are abstract ternary rate examples and negative controls. Real original SU2 one-cube block influence along beta(a)->infinity, nonvanishing continuum source and OS reconstruction remain OPEN, preserving 11 original continuum gates.


## November 22 — VOL06 candidate entire physical strong-coupling transfer spectrum

The [interactive 4D atlas](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html) has **102 proof nodes**, **529 evidence resources**, and **99 PR records** in research branch [VOL06 PR #105](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/105). Its two new source-linked nodes are clickable in all twelve graph-camera views and four overview panels.

The [new analytic note](NOTE-YM4-VOL06-FULL-PHYSICAL-STRONG-COUPLING-GAP-20261122.md) proposes a full physical finite-volume spectral bound, extending [VOL05](NOTE-YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122.md) from the local Wilson-visible spectral measure to *all* nonvacuum Gauss-invariant SU(2) eigenstates, including center-charged and Wilson-dark sectors. The observation is that an eigenvector divided by its strictly positive continuous physical transfer vacuum is a bounded spatial-slice gauge observable. The Dobrushin covariance bound holds for all such observables, with spatial-volume-dependent prefactor but an L-independent exponential base 18 beta; taking spectral n-th roots removes the prefactor. This gives a **candidate transfer ratio bound ≤18 beta** for every fixed L>=3 at 0<beta<1/18, and ≤9/500 at beta=1/1000.

**Independent analytic audit:** [fresh proof reconstruction](../../reviews/YM4-VOL06-INDEPENDENT-ANALYTIC-AUDIT-20261122.md) checks the published total-variation comparison, tilt factor 1/4, genuine Wilson transfer and bounded vacuum quotient. It is source-indexed across all twelve views. External peer review and continuum extension remain OPEN. **Acceptance:** VOL06 is tagged CONDITIONAL and geometry checker DRAFT_CHECKED. External Dobrushin comparison, the centered transfer covariance insertion and positivity-improving Gauss transfer, and eigenfunction regularity require independent analytic signoff. Strong-coupling lattice-time units and all eleven open weak-coupling/continuum obligations are preserved as separate proof targets. [Exact rational receipt](YM4-VOL06-FULL-PHYSICAL-GAP-20261122.hbp) · [original integer geometry and spectral-root checker](../../tests/ym4_su2_vol06_full_spectrum.py).


## November 22 — VOL05 all-volume local Wilson strong-coupling spectral support

The [interactive 4D atlas](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html) now has **99 source-linked proof nodes**, **524 indexed evidence resources** and **98 PR records**, including new VOL05 conditional spectral-support and independent 4D geometry certificates.

Using the previously accepted [YM4-04B Dobrushin connected-correlation bound](../NOTE-YM4-04B-LOCAL-CLUSTER-20261107.md) and the standard positive original Wilson transfer, [VOL05](NOTE-YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122.md) gives a **spatial-volume-uniform strong-coupling local Wilson spectral measure**: for all 0<beta<1/18, its visible transfer ratio is <=18 beta, and the **total centered local Wilson spectral weight** is >=(1-12 beta)/4. At beta=1/1000: **ratio <=9/500** and **total weight >=247/1000**, independently of spatial L.

The named Rebeschini–van Handel comparison theorem and the original continuous SU2 positive transfer construction are explicit analytical inputs. The exact HBP and integer geometry checker are source-pinned, with independent physical peer review as a separate gate. The **full first physical excitation, continuum scaling and Yang–Mills mass gap** remain OPEN.

[Original VOL05 HBP](YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122.hbp) · [exact 4D geometry code](../../tests/ym4_su2_vol05_wilson_spectral_support.py) · [full proof scope](NOTE-YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122.md).


## November 22 — VOL04 complete original-SU2 physical fourth-order coefficient

The [clickable 4D certificate atlas](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html) now contains **97 proof nodes**, **520 indexed evidence files** and **97 PR records**. VOL04 adds the complete original physical Gauss-projected fourth-order neutral plaquette-band coefficient, and VOL04-AUDIT adds the independent all-3,240-pair L=3 quartic-parity verification with L=4,5 controls.

For every fixed spatial L>=3, [VOL04](NOTE-YM4-VOL04-COMPLETE-FOURTH-SCHUR-20261122.md) gives
`Q4 = (23/384)I + (A_cube+A_edge)/256`, with **exact L-independent coefficient norm 7/48**, after original continuous-SU2 Haar, vacuum elimination, physical six-fundamental-link electric Schur correction and true-vacuum normalization. The uniform fourth-order **coefficient** is accepted internally subject to replay; the finite-beta remainder is **O_L(beta5)**, and its volume-independent bound is OPEN.

The largest *within-band* eigenvalue spacing scales at most as 55/(32L²), so the upcoming uniform-volume proof targets the **vacuum-to-neutral-band mass gap and connected local Wilson correlations**, preserving all **11 OPEN** continuum obligations. [Exact HBP](YM4-VOL04-COMPLETE-FOURTH-SCHUR-20261122.hbp) · [independent audit HBP](YM4-VOL04-INDEPENDENT-QUARTIC-PARITY-20261122.hbp) · [proof source](../../tests/ym4_su2_vol04_full_fourth_schur.py).


**Additional exact local bound:** every plaquette is contained in two elementary cubes and has exactly ten other faces in those cube boundaries. Thus the isolated raw cube-only fourth-order matrix is 10-regular with exact operator norm **5/128 uniformly for L>=3**. This does not yet bound the complete physical fourth-order Feshbach operator.

## November 22 — VOL03 exact fourth-order cube Haar and external Lean certificate mapping

The live 4D atlas now has **95 source-linked nodes, 514 indexed resources and 96 PR records**, including [VOL03 exact cube Haar](NOTE-YM4-VOL03-CUBE-HAAR-NAVIER-CERTIFICATE-20261122.md) and an external [Alpöge–Buckmaster Navier–Stokes Lean cell-layer formalization](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546). Both have clickable proof nodes in the live 3D viewer.

The original continuous-SU2 six-face Haar integral is **1/16**; the specified raw fourth-order Wilson cube term is **1/256**. The synthetic two-block positivity tree is a conditional assembly test, with full physical SU2 fourth-order Schur/Feshbach and uniform-in-volume estimates OPEN.

The upstream Navier repo has formal conditional Lean proof interfaces, a theorem comparator and cell-form objects, but no publicly released numerical certificate or 128-bit Arb/FLINT verifier. Its patched Lean package was not rebuilt at release. Their fluid theorem is not imported as SU2 evidence.

[Exact HBP receipt](YM4-VOL03-CUBE-HAAR-TREE-20261122.hbp) · [Integer producer](../../tests/ym4_su2_vol03_cube_haar_cell_tree.py) · [Live 3D atlas](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html). The original 11 continuum obligations remain OPEN.


**VOL02 follow-up:** [exact five-face parity and fourth-order threshold](NOTE-YM4-VOL02-THIRD-MAGNETIC-SELECTION-20261122.md) — for every spatial L>=3, the first three fundamental-plaquette-band coefficients are scalar after vacuum reduction; first possible nonscalar term is fourth order. Original physical volume-uniform remainder is OPEN. [Frozen prediction](PREDICT-YM4-VOL02-THIRD-MAGNETIC-SELECTION-20261122.hbp) and [source checker](../../tests/ym4_su2_vol02_third_parity.py) are indexed in the machine manifest. The live graph has a new clickable VOL02 node in all twelve views.

## November 22 — Complete original Wilson certificate reconciliation and volume bridge

The **[live clickable 4D atlas](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html)** now has **93 curated source-linked nodes**, **504 indexed resources**, **94 PR history entries**, and **11 explicitly OPEN continuum obligations**. The preceding November 21 survey of 76 nodes is preserved as historical context. The 16 new 3D graph points cover original SU2 local transfer WT01, original Wilson cylinder WC01, physical-vacuum WV01, WG01 through WG08, WG09 symmetry/Haar/spin/full-operator acceptance, and VOL01 larger-volume geometry.

For **fixed spatial L=2** and **0<beta<=10^-12**, [WG09 independently audited full-operator ordering](../NOTE-YM4-WG09-FINITE-BETA-ORDER-CERT-20261121.md) identifies the individual first *center-neutral* Wilson-visible eigenmode with true-vacuum squared spectral weight >1/289 and physical eigenvalue spacing greater than exp(-24 beta) kappa1(beta)^4 (21/320) beta^3. The first excitation across all physical center sectors is still charged and has zero local contractible Wilson weight. Hosted [exact independent audit and remainder verification](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/44956744803) passed; PRs #96, #97 and #98 are merged. All original source files and SHA receipts have pinned links in the machine manifest.

The new [YM4-VOL01 larger-volume structural result](NOTE-YM4-VOL01-VOLUME-SLOPE-OBSTRUCTION-20261122.md) proves that the fundamental plaquette-band first magnetic derivative vanishes for L>=3, unlike the exceptional L=2 double-winding six-block mechanism. The next mathematical objective is an exact third-order **connected plaquette kernel** with an **L-independent cluster error**. This is an uncompleted volume-uniform spectral theorem; higher-volume/weak-coupling/continuum obligations remain OPEN.

The graph is SVG/CSS only, with four modes and three camera views. Click the new green WG or blue VOL nodes to open their source cards. The older pinned records are preserved, and each new source is pinned to an exact repository commit.


## November 21 — Second certified-source survey

The live atlas now contains **76 source-linked graph nodes**, including **22 external candidate references** and the unchanged **11 OPEN proof tasks**. [The new cross-repository search ledger](EXTERNAL-SEARCH-ROUND2-20261121.md) records Lean strong-coupling correlations, exact SU(2) Racah/6j coefficients, Wilson cluster-area bounds, Euclidean spectral dual methods, and formal comparison targets; each source links to its exact original repository commit or published DOI. None is automatically promoted to a continuum SU(2) result.

We also added [YM4-SW01](NOTE-SPECTRAL-WINDOW-DUAL-20261121.md), a genuine *positive spectral measure* dual-polynomial inequality with an [exact-integer checker](../../tests/test_ym4_certificate_spectral_window_dual.py) and [frozen prediction](PREDICT-SPECTRAL-WINDOW-DUAL-20261121.hbp). It operates on **certified physically normalized connected Wilson moments**; its calibration test uses an explicitly labelled toy spectrum. A positive result proves **total window weight**, while the first excited Wilson state remains a distinct eigenvalue-isolation gate.



**Pinned audit: November 21, 2026.** Companion to the [finite 3D Yang–Mills certificate atlas](https://raw.githack.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/main/docs/certificate-atlas/atlas-current-20261120.html) and its original-source finite S₃ Wilson weight acceptance.

## [▶ OPEN THE LIVE 4D CERTIFICATE ATLAS](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html)

[Alternate live HTML renderer](https://htmlpreview.github.io/?https://raw.githubusercontent.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html) · [Standalone graph](index.html) · [Four-panel SVG overview](overview.svg) · [Complete source and PR manifest](certificates.json) · [HBP proof-node index](ATLAS-INDEX.hbp) · [Open gate and external certificate search](BRIDGE-LEDGER.md) · [Viewer help](OPEN-3D-VIEWER.md).

**Use the rendered link, not the ordinary GitHub HTML file view.** The atlas is a standalone offline-capable **SVG/CSS-only** page. Four graph families, three camera positions, clickable 3D proof points and linked source records reproduce the existing finite atlas's interaction style. No JavaScript or remote graph libraries are required.

![4D proof graph overview](overview.svg)

## Inventory and scientific scope

The manifest is a source-linked **index, not a replacement for original certificates**. It records pinned 4D `main` notes (through the VOL14 line, commit 54a5015) and the examined PR #75–#80 stacked draft tree, exact HBP/HBI/SHA review receipts and checks, machine source hashes, and links to the finite and independent-public-research repositories.

All curated graph nodes carry **status, model group, physical assumptions, dependencies, proof stage, and an immutable source link**. The proof graph's 3D coordinates are intentionally categorical. They encode proof workflow, not measured energy eigenvalues, coupling values, gap sizes, performance or certificate rank.

The colors explicitly distinguish:
- **Accepted finite-scope internal result:** a mathematical claim with finite-lattice/Haar assumptions and an existing source.
- **Draft-checked:** an exact checker with hosted replay and a written derivation, on `main` or a pinned PR. Each card names the independent AI audit when one exists; no record has external human review, and the atlas never promotes a draft-checked node to an accepted result.
- **Conditional:** a proof implication with an unproved hypothesis.
- **Open / Hold:** a missing mathematical input, or a certificate gate failed by the current envelopes.
- **Finite S₃ / External candidate:** a separately sourced theorem, calculation or lead; no automatic transfer to SU(2) or continuum mass gap.

The **OPEN CERTIFICATES** map and [acceptance/search ledger](BRIDGE-LEDGER.md) mark our next proof obligations and record which outside certificates we have located, including their gauge group, normalization, level of formal proof, and missing transport.

## Ways to use the atlas

1. Select **Proof architecture** to see the sequence from Haar and transfer to Wilson and the continuum conditions.
2. Select **Wilson and spectrum** to find the original first-weight target, source Gram/moment inputs and physical-time normalization.
3. Select **Representation cutoffs** to compare the *verified inequalities* for powers of three, with HOLD/ PASS labels clearly separated from actual eigenvalues.
4. Select **Cross-repository** to see the bridge to the [finite atlas](https://raw.githack.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/main/docs/certificate-atlas/atlas-current-20261120.html) and independently attributed Lean and analytical certificates.

Tap a colored point to scroll directly to its source card. The original 4D notes, immutable PR heads, raw HBP, checkers, CI and original companion links remain the evidence; the graph never generates new mathematical conclusions.

## Updating the atlas

The source of truth for the atlas is `certificates.json` plus `ATLAS-INDEX.hbp`. Run `python3 -I -B -X utf8 tests/test_ym4_certificate_atlas.py` after editing. The test enforces unique IDs, dependency consistency, immutable external sources, 12 selectable SVG panels, count consistency, visible OPEN nodes, reciprocal finite link, and fail-closed scope rules. The workflow produces a byte-identical HBP receipt and checks optimized replay.

To add evidence, preserve prior pinned records, add a dated node, update the linked proof obligations and statuses, and keep a distinct machine or theorem acceptance gate. If an external paper addresses an OPEN node, mark **CANDIDATE** until its mathematical object and proof checker are compatible. The known 4D continuum existence and full physical mass gap remain **OPEN**.

### Expanded external certificate audit (November 21)

**22 attributed external candidate nodes**, including the originally identified conditional proofs, are source-pinned in the 3D graph. [The external match ledger](BRIDGE-LEDGER.md) ranks the Lean Wilson construction, OS reconstruction, O(N) RG reference, exact rational quaternion code, SU(2) loop identity, statement anti-vacuity and dual spectral methods. We have incorporated a clean-room **integer-only SU(2) holonomy and normalized trace-closure check**, documented in [the exact algebra certificate](EXACT-SU2-WILSON-ALGEBRA.md). The eleven red OPEN mathematical requirements are preserved.
