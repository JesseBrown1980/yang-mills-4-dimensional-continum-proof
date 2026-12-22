# Four-dimensional SU(2) lattice Yang–Mills: exact finite-lattice, strong-coupling and single-step certificates

This repository builds exact, integer-checked certificates for four-dimensional SU(2) Wilson lattice gauge theory, aimed at the Yang–Mills mass gap. **It does not claim the mass gap.** Each result carries a scope and a status label. Most of the work is AI-authored and has had AI verification only; no external human review is recorded ([Review status](#review-status)).

**[▶ Live 3D certificate atlas](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html)** · [Atlas guide](docs/certificate-atlas/README.md) · [Problem statement](PROBLEM.md) · [Obligation ledger](docs/PROOF_OBLIGATIONS.md) · [Bridge ledger](docs/certificate-atlas/BRIDGE-LEDGER.md) · [Dated history](HISTORY.md)

## Current state (22 December 2026)

| Question | Answer | Atlas nodes |
|---|---|---|
| Does 4D Yang–Mills exist as a quantum field theory? | Reported yes: OpenAI's Lean construction, assessed by the Yang–Mills working group on 10 November 2026, gives a Wightman theory as a scaling limit of Wilson lattice theory for every simple compact group. Imported, not reviewed here. Uniqueness of the infinite-volume limit is not proved there. | YM4-29, YM4-Q09 (EXTERNAL) |
| Is there a mass gap? | **Open**, here and in every source we track. | YM4-Q10 (OPEN) |
| Strong coupling | Volume-uniform transfer gap Λ₁/Λ₀ ≤ 18β for β < 1/18 (classical type, explicit constant). **Sharpened step by step:** Wilson mixing for β < 1/9, then 23/125 after one exact decimation, 13/40 after two, 1/3 after a direct third elimination, and **β ≤ 17/50 = 0.34** with a revised comparison. Full heat-bath gap above 1/1648 at 17/50 and above 1/32 at 13/40. **Lattice transfer bound:** a signed-time comparison gives m_lat ≥ log z per time step, **above 2/21 at β = 17/50** and above 2/3 at 13/40, uniform in spatial volume, at fixed lattice spacing. Integer certificates imported byte-identical and replayed in CI; analysis AI-audited, rank 2 and the Review 72 note also read by the repository owner. | VOL06, YM4-STRONG-R0, YM4-STRONG-R1, YM4-STRONG-R2, YM4-STRONG-R69, YM4-STRONG-R3, YM4-STRONG-R72, YM4-TRANSFER-R72 |
| Weak coupling, one lattice scale | Large-field bounds (VOL08–VOL12) and the one-step blocking line (VOL14): exact flat floors, background-uniform covariant locality of the reference Hessian, conditional relative-floor transfer, fixture-level floors of the full Hessian. | VOL08–VOL14 |
| Harmonic coefficient of the one-step floor | **10.310612 ≤ C_h ≤ 11 at every momentum** in the tree slice. At plaquette angle δ = 1/30 the harmonic part alone leaves a floor of at least 1 − 11/30 = 19/30 ≈ 0.633. The coefficient depends on the gauge slice: in a symmetric block-local Coulomb slice it is **4.5897872 < C_h ≤ 5** for the corner-0 form and **4.1442992 < C_h ≤ 22/5** for the four-corner averaged form (harmonic floor ≥ 0.853 at δ = 1/30). Whether the single-step chain can be run in that slice is open. | YM4-HARM-LOWER, YM4-HARM-UPPER, YM4-HARM-COUL-LOWER, YM4-HARM-COUL-UPPER, YM4-HARM-COUL-AVG |
| What is open | The rest of the single step (non-harmonic part, nonlinear remainder, a decomposition that respects the angle budget, a floor uniform over backgrounds), the multiscale iteration, and the critical gates. | YM4-27S, YM4-27, YM4-Q07, YM4-Q08, YM4-Q10 |

**Where the difficulty is.** Every volume-uniform estimate here holds either at strong coupling (β up to 17/50 = 0.34 here; claimed up to β ≈ 0.36 in a December 2026 preprint) or at a single lattice scale at weak coupling (plaquette angles below 1/30, which needs β of order 10⁴). A physical mass gap needs control through the window between them, about four decades of β and, under one-loop running, tens of thousands of blocking steps. Better constants inside the single step move the weak-coupling threshold only polynomially (it grows like C²), so they cannot close the window by themselves; a nonperturbative statement at intermediate coupling is needed. Nothing in this repository crosses the window yet.

## Recent work

| Dates | What changed | Status |
|---|---|---|
| 22 Dec | Strong end extended from β ≤ 23/125 to **β ≤ 17/50**: second exact decimation (13/40), individual density costs with a conditional-variance lift (163/500), direct third elimination (1/3) and a revised comparison (17/50); heat-bath gap > 1/1648 at 17/50; signed-time lattice transfer bound m_lat ≥ log z (> 2/21 at 17/50, > 2/3 at 13/40) at fixed spacing ([note](docs/certificate-atlas/NOTE-YM4-STRONG-END-CHAIN-20261222.md), `tests/test_ym4_strong_end_chain.py`); one slip in the Review 72 note (125t²/384 for 150t²/384) fixed in the outside AI's [corrected edition](docs/certificate-atlas/YM4-COMPARISON72-CORRECTED-20261222.pdf), whose `verify_page6.py` and corrected range checker are replayed in CI with expected outputs frozen first (budget 0.0051240 < 0.0052 at 17/50; only four variance ceilings change); atlas at 168 nodes | DRAFT_CHECKED; strong coupling, fixed spacing only |
| 21 Dec | Strong end imported with CI replay: Wilson mixing for β < 1/9 and, after one exact quarter decimation, for β ≤ 23/125 ([note](docs/certificate-atlas/NOTE-YM4-STRONG-END-RANK0-RANK1-20261221.md)); four-corner averaged harmonic form in the Coulomb slice bracketed 4.1442992 < C_h ≤ 22/5 with independent plane colours (corner-0 lower bound corrected to 4.5897872); atlas at 163 nodes; PRs #213 and #290 closed as superseded | DRAFT_CHECKED; strong coupling only; slice legitimacy open |
| 20 Dec | Harmonic coefficient in a block-local Coulomb slice bracketed 4.46813 ≤ C_h ≤ 5 (integer witness and integer Gram certificate, GitRAM 3); atlas at 160 nodes, PR records refreshed | DRAFT_CHECKED; slice legitimacy open |
| 19 Dec | Atlas reconciled: 17 new nodes (158 total), every file added since 9 December pinned as a resource, PR records through #291; this README reorganized, dated sections moved to [HISTORY.md](HISTORY.md) | navigation only, no status promotion |
| 18–19 Dec | Harmonic coefficient bracketed at every momentum, 10.310612 ≤ C_h ≤ 11 (integer certificates at C = 13, 12, 23/2 and 11); format walls for all-anchor, plane-local and one-extra-axis certificates; curl Gram minimum at all-π; integer spectrum at symmetric momenta | DRAFT_CHECKED |
| 16–18 Dec | Harmonic momentum-region cells at C = 11 and the joint Gram programme (Reviews 58–99): exact controls, no feasible C = 11 point | DRAFT_CHECKED |
| 14–15 Dec | Corrected D3Q census, CIPC141–209 stationarity, physical-slab and transfer-complement research, original Wilson source-shell and Gaussian-covariance candidates; federated research index and frontier audit | candidate level |

## Certificate atlases

**[▶ OPEN THE 4D SU(2) CERTIFICATE ATLAS — LIVE 3D VIEW](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html)** · [Alternative viewer](https://htmlpreview.github.io/?https://raw.githubusercontent.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html) · [Atlas guide](docs/certificate-atlas/README.md) · [Machine-readable inventory](docs/certificate-atlas/certificates.json) · [Proof obligation ledger](docs/certificate-atlas/BRIDGE-LEDGER.md).

![Four-panel 4D certificate atlas](docs/certificate-atlas/overview.svg)

Main inventory (reconciled 22 December 2026): **168 source-linked proof nodes, 1401 pinned evidence resources, 282 PR records, 12 camera views**, including the VOL14 blocking line (21 nodes, with D3Q), the harmonic-coefficient line (12 nodes), the strong end (7 nodes, β ≤ 17/50 with a lattice transfer bound) and the December 14–15 lanes. Existence is an external import (not reviewed here); the mass gap (YM4-Q10) and its critical inputs remain OPEN.

**[▶ OPEN THE COMPANION FINITE S₃ CERTIFICATE ATLAS](https://raw.githack.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/main/docs/certificate-atlas/atlas-current-20261120.html)** · [Finite Yang–Mills repository](https://github.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C). The finite Wilson acceptance and 4D continuous SU(2) research are separately scoped.

**Research in review (status checked December 4, 2026):** [spherical Wilson research atlas — pinned draft preview](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/index.html) · [VOL30 spherical Fischer playback](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol30-spherical-fischer.html) · [VOL32 exact Haar correlations](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol32-exact-haar-correlations.html) · [VOL33 connected shell residuals](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol33-connected-shell-residual.html) · [VOL34 independent Metropolis](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/ym4-vol34-independent-metropolis.html) · [VOL35 L8/L10 comparison](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/vol35-lattice-volume-comparison.html). These are separate, unmerged research views from [PR #113](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/113) (a draft, closed unmerged on 14 December 2026); the pinned draft's numerical measurements retain their exploratory status. Blocking research: [VOL13 — PR #121](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/121) was a draft and was closed unmerged on 14 December 2026. The VOL14 line is merged (VOL14-A in [#122](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/122); the VOL14-C note reached `main` through the D-line stack after [#123](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/123) was closed; D1–D3N through #141–#162) and is indexed in the atlas as 16 nodes. The VOL14-B patches cited by VOL14-C are not published in this repository, and the early D3A draft [#127](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/127) is superseded by the merged D3A note. Research links are additional navigation; the main proof-node inventory retains its own source and review statuses.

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
| **YM4-STRONG-R0/R1** | Wilson Dobrushin coefficient α ≤ 9β (mixing for β < 1/9); after one exact quarter decimation, α_R ≤ ((75/4)β² + (693/8)β⁴)e^{9β²} < 1 for β ≤ 23/125. Transfer gap ≥ −log(α_R)/2 per lattice unit | **strong coupling** | COMPUTED (imported integer certificates as hash-checked integer-only ports with byte-identical receipts, replayed in CI with independent checks); consequences via named classical theorems | Dobrushin 1968, Föllmer 1982, Holley–Stroock 1987 | [note](docs/certificate-atlas/NOTE-YM4-STRONG-END-RANK0-RANK1-20261221.md) · `tests/test_ym4_strong_end_import.py` |
| **YM4-STRONG-R2 / R69 / R3 / R72** | Wilson mixing for β ≤ 13/40 (second exact decimation, 182 survivors), β ≤ 163/500 (individual density costs; conditional-variance lift), β ≤ 1/3 (direct third elimination, 178 survivors) and **β ≤ 17/50** (revised comparison: one normalization, signed far score, Jensen density cost). Full heat-bath gaps > 1/274 → 1/47 → 1/32 at 13/40 and > 1/1648 at 17/50. Weighted maxima 0.9969605, 0.998186767, 0.994660854, 0.998257728 at the four thresholds | **strong coupling, fixed spacing** | COMPUTED (byte-identical integer checkers from the metatagging repository, PRs #20–#23, replayed in CI with independent lattice reconstructions and failing controls); analysis PROOF-WRITTEN, AI-audited; rank 2 and the Review 72 note read by the repository owner | Dobrushin 1968, Wu 2006 | [note](docs/certificate-atlas/NOTE-YM4-STRONG-END-CHAIN-20261222.md) · `tests/test_ym4_strong_end_chain.py` |
| **YM4-TRANSFER-R72** | Signed-time comparison M_z = A_z + B_zD_z < 1 with leg weight z^Δτ gives ‖T on Ω⊥‖ ≤ 1/z, so **m_lat ≥ log z > 2(z−1)/(z+1)**: 2/3, 14/27, 2/7 and 2/21 at β = 13/40, 1/3, 169/500 and 17/50; uniform in spatial volume (sides divisible by 8). Explicit constants for the classical strong-coupling lattice gap | **strong coupling, fixed lattice spacing; not a continuum statement** | COMPUTED (ym4_bridge72.py; spacetime72.py rechecks 182,272 physical rows); spectral step PROOF-WRITTEN via Lüscher's positive transfer operator | Lüscher 1977, Osterwalder–Seiler 1978 | [note](docs/certificate-atlas/NOTE-YM4-STRONG-END-CHAIN-20261222.md) |
| VOL07 | A uniform block covariance rate implies a uniform transfer gap | — | CONDITIONAL; the hypothesis is the open mass-gap rate (MG) | standard clustering ⇔ gap | [note](docs/certificate-atlas/NOTE-YM4-VOL07-PHYSICAL-BLOCK-GAP-CRITERION-20261122.md) |
| VOL08–VOL11 | Plaquette deficit ≤ R(β) = 1/β + (4/(3β)) log(1536 β^{3/2}) uniformly in volume; good- and bad-star bounds; factorization on plaquette-disjoint links | **weak coupling, one lattice scale** | PROOF-WRITTEN, COMPUTED arithmetic; joint bad-island bound OPEN | Bałaban (large fields), Chatterjee 2016 | [VOL09](docs/certificate-atlas/NOTE-YM4-VOL09-PERIODIC-GOOD-STAR-FREQUENCY-20261122.md), [VOL11](docs/certificate-atlas/NOTE-YM4-VOL11-SEPARATED-DEFECTS-20261122.md) |
| **VOL12** | Unconditional bounds for **every** set: μ(S ⊆ bad stars) ≤ ρ⋆^\|S\|, with ρ⋆ = 6·1536·e^{3/4}β^{3/2}e^{−βε/64}; island tail ≤ 72^{m−1}ρ⋆^m; ρ⋆ ≤ 18⁻³ gives 18^{−m−2} | **weak coupling, one lattice scale; even L ≥ 4** | PROOF-WRITTEN (AI-written, awaiting human review), COMPUTED geometry and fixtures | chessboard estimates (Fröhlich–Lieb 1978; Fröhlich–Israel–Lieb–Simon 1978) | [note](docs/certificate-atlas/NOTE-YM4-VOL12-CHESSBOARD-BAD-STAR-CLUSTERS-20261124.md) · `tests/ym4_su2_vol12_chessboard_clusters.py` |
| **VOL14** | One blocking step at small field: the VOL14-C nonlinear SU(2) path-average map; exact flat tree-gauge floors 1/105 (D1) and 1/40 (D2S) and flat weighted locality (D2; D2S at rate ln(11/10)); background-uniform covariant locality of the reference Hessian (D3L with D3M's κ ≤ 2592/2303); D3N: any uniform relative floor ρ > 0 would give locality of the background Hessian | **small field (plaquette angle ≤ 1/30), b = 3, one blocking step** | PROOF-WRITTEN (AI-written; AI-reviewed except VOL14-A, D2S, D3N), COMPUTED (exact checkers, frozen receipts); D3N CONDITIONAL; the uniform relative floor is OPEN | Bałaban (propagators 1984; averaging operations 1985); Combes–Thomas (1973) | [D3L](docs/certificate-atlas/NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md), [D3M](docs/certificate-atlas/NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md), [D2S](docs/certificate-atlas/NOTE-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.md), [D3N](docs/certificate-atlas/NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md) · [atlas ledger](docs/certificate-atlas/BRIDGE-LEDGER.md) |
| **Harmonic coefficient** | The constant-field coefficient of the one-step floor: **10.310612 ≤ C_h ≤ 11 at every momentum**. Lower bound: one rational momentum (in-tree checker). Upper bound: a Gram certificate with one extra axis per plane (six 1920×1920 plane blocks, one 3600×3600 residual), exact folds and integer Cholesky in two checkers. Format walls: the all-anchor family needs C > 11.0054; plane-local corrections need C > 10.826 on 4096 momenta; one extra axis gives 10.389–10.51 on 256 momenta. Curl Gram minimum 0.0544718005 at all-π | **small field, leading order in the plaquette angle, every momentum** | PROOF-WRITTEN (AI), COMPUTED; upper-bound data on GitRAM 3, not yet repository CI | Bałaban (no explicit constants) | [lower bound](docs/certificate-atlas/NOTE-HARMONIC-RESEARCH-RECONCILIATION-20261216.md) · [C_h ≤ 11](https://github.com/JesseBrown1980/Gitram-3/blob/1d159c9abb157ce4f7869286f7a86697f015004f/certificates/review63/README.md) · [no-go, PR #291](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/291) |
| D3Q, CIPC141–195 | Corrected D3Q census (32/32 cells, 960/960 pieces, hosted); exact charts, Newton/Krylov residual descent and the conditional off-block budget β_off < 485000 | small field, single step | COMPUTED (candidate level); no exact stationary point | — | [D3Q](docs/certificate-atlas/NOTE-D3Q-CANDIDATE-CENSUS-COMPLETE-20261215.md) · [CIPC170–177](docs/INTEGRATION-CIPC170-177-20261214.md) |
| CIPC196–209, Wilson shell | Physical slab and transfer-complement gates; original Wilson pair, shell and Gaussian-covariance enclosures at β = 9¹² | physical coupling, finite cutoff | COMPUTED (candidate level); the source-predictor inequality is OPEN | — | [slab](docs/certificate-atlas/NOTE-CIPC207-209-NORMALIZED-COMPLEMENT-20261215.md) · [shell](docs/certificate-atlas/NOTE-WILSON-RADIUS-ONE-JOINT-MATRIX-20261215.md) |
| YM4-06A | S₃ flat sectors on the 3-torus (21 orbits); lock cost min(8, 3L_min) | finite group, structure only | PROOF-WRITTEN, COMPUTED | Burnside counting | [note](docs/NOTE-YM4-06A-GLOBAL-LOCK-20261110.md) |
| YM4-05B | Cantor-27 surrogate update | **not Yang–Mills** | computational experiment only | — | [note](docs/NOTE-YM4-05B-CANTOR27-20261107.md) |
| YM4-04 … 08 | Uniform multiscale control as β(a) → ∞; continuum limit and OS reconstruction; physical mass gap; all compact simple groups; external audit | — | **OPEN** | Bałaban 1984–89; Magnen–Rivasseau–Sénéor 1993 | [obligation ledger](docs/PROOF_OBLIGATIONS.md) |

## Review status

Three different kinds of review are easy to confuse. This page keeps them apart.

| Kind | What it means | Status here |
|---|---|---|
| **External human mathematical review** | A named mathematician, outside the project, reads a written proof and reports on it | **None recorded in this repository** (obligation YM4-08: OPEN). A human review that has taken place should be added here with the reviewer, the scope and the date. |
| **Independent AI verification** | Separate AI seats or sessions (for example GPT-6, Opus 5.5, Fable 5, Claude) reconstruct a derivation or rerun a checker without seeing the author's run | Done for many tracks; archived in `reviews/` and labelled "independent audit" or "seat review" in the notes. Useful internal checking, **not** human review. |
| **Owner read** | The repository owner reads a written analysis and records agreement; inside the project, so not external review | Rank-2 strong-end analysis (21 December 2026) and the Review 72 note on the revised comparison and signed-time transfer bound (22 December 2026): read and agreed. Recorded in the [strong-end chain note](docs/certificate-atlas/NOTE-YM4-STRONG-END-CHAIN-20261222.md). |
| **Formal peer review** | Refereeing by a journal or conference | **None.** |

Status labels on this page never count AI verification as acceptance.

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
| [HISTORY.md](HISTORY.md) | Dated README sections, 29 November – 18 December 2026 (moved byte-identically on 19 December) |
| [CHANGELOG.md](CHANGELOG.md) | Archived README and dated history to 24 November 2026 |
| `tests/`, `scripts/` | Exact-arithmetic checkers, the no-float gate and the run-all script |
| `reviews/` | Archived AI-seat reviews and replays (internal checks, not refereeing) |
| [CHANGELOG.md](CHANGELOG.md) | Dated history and the previous README |

**Related.** A companion repository studies finite S₃ gauge Hamiltonians in 2+1 dimensions. S₃ is not a subgroup of SU(2), so its results are a separate model and are not inputs to the SU(2) estimates here.
