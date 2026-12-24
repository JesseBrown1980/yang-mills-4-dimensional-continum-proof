# Four-dimensional Yang–Mills Certificate Atlas

A source-pinned index of every certificate, receipt and open obligation in the four-dimensional SU(2) programme, with a script-free 3D viewer. The atlas is navigation, not proof: each node links to its immutable source, and no node is ever promoted by the atlas itself. **Reconciled 24 December 2026.** Dated history: [HISTORY.md](HISTORY.md).

## Current inventory (24 December 2026)

**183 nodes · 1809 pinned resources · 296 PR records · 12 camera views.**

| Status | Nodes | Meaning |
|---|---|---|
| FINITE_PASS | 30 | Exact finite-lattice or Haar result with an accepted checker |
| DRAFT_CHECKED | 90 | Exact checker with hosted replay and a written derivation; AI-reviewed at most |
| CONDITIONAL | 10 | An implication whose hypothesis is open |
| OPEN | 14 | Missing mathematics, including the gates YM4-Q01–Q10 (Q09 external) |
| HOLD | 2 | A certificate gate failed by the current envelopes |
| EXTERNAL | 9 | Imported outside result (existence, YM4-29) or external context |
| CANDIDATE | 25 | Outside source located but not matched to this repository's model |
| FINITE_S3 | 2 | Finite S₃ companion results |
| RETIRED | 1 | YM4-Q11, kept for history |

**Gates.** Critical and OPEN: YM4-Q07 (weak-coupling volume-uniform mixing), YM4-Q08 (physical-cube RG contraction), YM4-Q10 (mass gap, uniform exponential clustering). Optional finite-volume route, OPEN: YM4-Q01–Q06. External import: YM4-Q09 (existence, through YM4-29). Retired: YM4-Q11. The single RG step YM4-27S and the multiscale iteration YM4-27 are OPEN.

## The lanes

| Lane | Nodes | Best results | Status |
|---|---|---|---|
| Foundations and finite lattice | YM4-01 – YM4-24, sample nodes S-* | Gauge invariance, Haar moments, reflection positivity and transfer, exact finite-volume spectra | FINITE_PASS and DRAFT_CHECKED; YM4-08, 14, 15 CONDITIONAL; two sample nodes HOLD |
| Wilson, spatial L = 2 | YM4-WT01, WC01, WV01, WG01–WG09 | Exact transfer, moments, centre sectors, first-excitation order, neutral 42-band | FINITE_PASS |
| Strong coupling and volume | YM4-VOL01 – VOL07 | Selection rules, cube Haar 1/16, fourth-order coefficient, volume-uniform gap for β < 1/18 (VOL06), conditional physical-block rate (VOL07) | DRAFT_CHECKED; VOL05–07 CONDITIONAL; VOL04-AUDIT and VOL05-GEOM FINITE_PASS |
| Strong end (imported, CI replay) | YM4-STRONG-R0, -R1, -R2, -R69, -R3, -R72, YM4-TRANSFER-R72, YM4-FRAME-L2 | Wilson mixing for β < 1/9, then β ≤ 23/125, 13/40, 163/500, 1/3 and **17/50** by exact decimations and sharper comparisons; heat-bath gap > 1/1648 at 17/50; lattice transfer bound m_lat ≥ log z (> 2/21 at 17/50, > 2/3 at 13/40), fixed spacing, uniform in spatial volume; strong coupling only | DRAFT_CHECKED |
| Homogeneous action, Review 75 | YM4-FRAME-L2-R75, YM4-CURVATURE-R75 | Sharper window on one spatial 2³ torus (0.005369 to 0.037444 at β = 17/50); everywhere-positive curvature fails for β > 1/8 | DRAFT_CHECKED |
| **Proof candidates, homogeneous action** | YM4-BOX-R82, YM4-BOX-R85, YM4-BOX-R88, YM4-BOX-R90, YM4-BOX-R91, YM4-BOX-R93 | On every even cubic slice, from one box number: λ₁ ≤ 0.835·λ₀ for 0 < β ≤ 1/2 (R82), up to 14/25 (R85), 16/25 (R88), 13/20 (R90) and 27/40 (R91), and for 17/25 ≤ β ≤ 73/100 (R93); λ₁ ≤ 0.91·λ₀ up to 57/100 (R85), 13/20 (R88), 33/50 (R90), 17/25 (R91) and **59/80** (R93). R82 and R85 re-derived by a second AI reviewer; R85 and, as he reports, R93 read by the repository owner; **R88, R90, R91 and R93 have no second reviewer**; no documented external review. Each builds on the earlier ones; no other node may depend on them, and the checked endpoint stays at 17/50; the atlas test enforces both | DRAFT_CHECKED |
| **Conditional bridge** | YM4-BRIDGE-R89 | One box inequality at one fixed physical size, for all small spacings, implies a unique vacuum and a mass gap in every continuum limit. **The hypothesis is OPEN.** No node may depend on it; the atlas test enforces this | CONDITIONAL |
| **Special periodic models (separate class, not homogeneous Yang–Mills)** | YM4-PERIODIC-R75, YM4-PERIODIC-R76 | R75: β = 5/2 on 246 of 486 plaquettes per cell and 1/5000 on 240. R76: β = 5/2 on 4,096 (A) or 4,256 (B) of 7,776 per period and 1/1600 or 1/3500 on the rest. m ≥ log(3/2)/3 for those measures only. No node outside the class may depend on it; the atlas test enforces this | DRAFT_CHECKED |
| Large field, one scale | YM4-VOL08 – VOL12 | Good and bad stars, plaquette defects, unconditional chessboard bad-star bound (VOL12) | DRAFT_CHECKED, one CONDITIONAL |
| Blocking, single step | YM4-VOL14-A … D3Q, YM4-CIPC-STAT | Flat floors 1/105 and 1/40, covariant locality, conditional transfer D3N, fixture floors D3I/K/O/P, corrected D3Q census, stationarity checkpoints | DRAFT_CHECKED, D3N CONDITIONAL |
| Harmonic coefficient | YM4-HARM-LOWER, -UPPER, -FAMILY-NOGO, -PLANE-BRACKET, -EXTRA-AXIS, -CURL-MIN, -SYM-SPECTRUM, -REGIONS, -GRAM, -COUL-LOWER, -COUL-UPPER, -COUL-AVG | **10.310612 ≤ C_h ≤ 11 at every momentum** in the tree slice; **4.5897872 < C_h ≤ 5** (corner 0) and **4.1442992 < C_h ≤ 22/5** (four-corner average) in the block-local Coulomb slice (whether the chain can use that slice is OPEN); format walls 11.0054 (all-anchor), 10.826 (plane-local, 4096 momenta), 10.389–10.51 (one extra axis); curl minimum 0.0544718005 | DRAFT_CHECKED |
| Physical coupling research | YM4-SLAB-15, YM4-WSHELL-15 | Physical slab and transfer-complement gates; original Wilson shell and Gaussian covariance at β = 9¹² | DRAFT_CHECKED (candidate level) |
| Continuum | YM4-25 – YM4-29, YM4-27S, YM4-Q01–Q11 | Existence imported (YM4-29); everything else OPEN | OPEN, EXTERNAL |
| Outside sources | EXT-* | Lean strong coupling, Lean constructions, Bałaban formalization, one-cube criterion, Shen–Zhu–Zhu, anisotropic couplings, tensor-RG roadmap, finite-torus reduction | CANDIDATE or EXTERNAL |

**Not inputs to any gate:** OpenAI's exotic 4-sphere construction (4 December 2026) concerns the smooth structure of S⁴; the "Brown sphere" of the [collective formula codebook](COLLECTIVE-FORMULA-CODEBOOK.md) is a coordinate architecture, not a physical object.

## [▶ OPEN THE LIVE 4D CERTIFICATE ATLAS](https://raw.githack.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html)

[Alternate live HTML renderer](https://htmlpreview.github.io/?https://raw.githubusercontent.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/main/docs/certificate-atlas/index.html) · [Standalone graph](index.html) · [Four-panel SVG overview](overview.svg) · [Complete source and PR manifest](certificates.json) · [HBP proof-node index](ATLAS-INDEX.hbp) · [Open gate and external certificate search](BRIDGE-LEDGER.md) · [Viewer help](OPEN-3D-VIEWER.md).

**Use the rendered link, not the ordinary GitHub HTML file view.** The atlas is a standalone offline-capable **SVG/CSS-only** page. Four graph families, three camera positions, clickable 3D proof points and linked source records reproduce the existing finite atlas's interaction style. No JavaScript or remote graph libraries are required.

![4D proof graph overview](overview.svg)

## Inventory and scientific scope

The manifest is a source-linked **index, not a replacement for original certificates**. It records pinned 4D `main` sources through commit 133629e (reconciled 19 December 2026), the examined PR #75–#80 stacked draft tree, open PR heads and research branches by immutable commit, certificate folders on GitRAM 3, exact HBP/HBI/SHA review receipts and checks, machine source hashes, and links to the finite and independent-public-research repositories.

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

The source of truth for the atlas is `certificates.json` plus `ATLAS-INDEX.hbp`. Run `python3 -I -B -X utf8 tests/test_ym4_certificate_atlas.py` after editing. The test enforces unique IDs, dependency consistency, immutable external sources, 12 selectable SVG panels, count consistency (163 nodes, 25 external candidates, 1289 resources, 280 PR records), visible OPEN nodes, reciprocal finite link, and fail-closed scope rules with 45 negative controls. The workflow produces a byte-identical HBP receipt and checks optimized replay.

To add evidence, preserve prior pinned records, add a dated node, update the linked proof obligations and statuses, and keep a distinct machine or theorem acceptance gate. If an external paper addresses an OPEN node, mark **CANDIDATE** until its mathematical object and proof checker are compatible. Continuum existence is an external import (YM4-29, not reviewed here); the full physical mass gap remains **OPEN**.

## Recent changes

| Date | Change |
|---|---|
| 20 December | Two nodes for the block-local Coulomb slice: YM4-HARM-COUL-LOWER (integer witness, C_h ≥ 4.46813) and YM4-HARM-COUL-UPPER (integer Gram certificate, C_h ≤ 5), both on GitRAM 3 (`certificates/review65`); 42 resources pinned (files changed on `main` since 133629e and the GitRAM 3 folder); PR records refreshed from GitHub (#207, #210, #211 closed; #208, #288, #289, #291, #292 merged); test extended to 160 nodes and 43 negative controls. No status promotion. |
| 21 December | Three nodes: YM4-STRONG-R0 and YM4-STRONG-R1 (strong-end integer certificates imported from the metatagging repository and replayed in CI by `tests/test_ym4_strong_end_import.py`) and YM4-HARM-COUL-AVG (four-corner averaged form, 4.1442992 < C_h ≤ 22/5, GitRAM 3); corner-0 lower bound corrected to 4.5897872 with independent colours; 1289 resources; PR records refreshed from GitHub (#213 and #290 closed unmerged; #293 merged; stale draft states corrected); test extended to 163 nodes and 45 negative controls. No status promotion. |
| 22 December | Five nodes for the strong-end chain: YM4-STRONG-R2 (β ≤ 13/40), YM4-STRONG-R69 (163/500), YM4-STRONG-R3 (1/3), YM4-STRONG-R72 (17/50) and YM4-TRANSFER-R72 (m_lat ≥ log z at fixed spacing), all DRAFT_CHECKED; nine checkers imported byte-identical from the metatagging repository (PRs #20–#23 at 5a23dc5) and replayed in CI by `tests/test_ym4_strong_end_chain.py`; 82 resources pinned (files changed on `main` since 19f8f71, the import commit and the metatagging sources); PR #294 recorded; new "Strong end · Dec 22" row in all viewer trays; test extended to 168 nodes and 47 negative controls. See [NOTE-YM4-STRONG-END-CHAIN-20261222.md](NOTE-YM4-STRONG-END-CHAIN-20261222.md). |
| 22 December (later) | Review 72 corrected edition: the outside AI's [corrected PDF](YM4-COMPARISON72-CORRECTED-20261222.pdf) (page 6 coefficient 150), `verify_page6.py` and `ym4_range72_corrected.py` imported byte-identical from metatagging PR #24 with expected outputs frozen first ([targets](TARGETS-YM4-STRONG-R72-PAGE6-20261222.md)) and replayed by `tests/test_ym4_strong_end_chain.py`; YM4-STRONG-R72 text updated; 30 resources pinned; PR #295 recorded. No new node, no status change. |
| 22 December (frame) | One node: YM4-FRAME-L2, the Wilson frame operator on the spatial 2³ torus, with an exact window for λ₁/λ₀ consistent with the strong-end bounds and no preferred time axis ([note](NOTE-YM4-WILSON-FRAME-L2-20261222.md), `tests/test_ym4_wilson_frame.py`); imported from metatagging PR #26 with expected outputs frozen first; tray item FRAME-L2 in the "Strong end · Dec 22" row; test at 169 nodes. No status promotion. |
| 23 December | Three nodes from Review 75: YM4-PERIODIC-R75 in the new class of special periodic models (own tray row), and YM4-FRAME-L2-R75 and YM4-CURVATURE-R75 for the homogeneous action. Imported byte-identical from metatagging PR #27 with expected outputs frozen first ([targets](TARGETS-YM4-R75-20261223.md)), replayed by `tests/test_ym4_review75.py`; 40 resources pinned; PR #297 recorded; atlas test at 172 nodes and 51 negative controls, four of them for the class separation. No status promotion. |
| 23 December (Review 76) | One node: YM4-PERIODIC-R76 (models A and B) in the class of special periodic models. The shared-wall calculation of the same source is a [local diagnostic](NOTE-YM4-R76-WALL-DIAGNOSTIC-20261223.md) without a node. Imported byte-identical from metatagging PR #28 with expected outputs frozen first ([targets](TARGETS-YM4-R76-20261223.md)), replayed by `tests/test_ym4_review76.py`; 33 resources pinned; PR #298 recorded; atlas test at 173 nodes and 54 negative controls. No status promotion. |
| 23 December (Review 82) | One node: YM4-BOX-R82, a proof candidate for the homogeneous action (0 < β ≤ 1/2, even cubic slices). Imported from metatagging PR #30 with expected outputs frozen first ([targets](TARGETS-YM4-R82-20261223.md)), replayed by `tests/test_ym4_review82.py`; powers written with a guarded integer helper, outputs byte-identical; 27 resources pinned; PRs #299 and #300 recorded; atlas test at 174 nodes and 58 negative controls. No status promotion. |
| 23 December (Review 85) | One node: YM4-BOX-R85, a second proof candidate for the homogeneous action (1/2 ≤ β ≤ 57/100, even cubic slices), built on YM4-BOX-R82. Imported from metatagging PR #31 with expected outputs frozen first ([targets](TARGETS-YM4-R85-20261223.md)), replayed by `tests/test_ym4_review85.py`; three changes of form for the no-floating-point gate, outputs byte-identical; 35 resources pinned; PR #301 recorded; owner read recorded. The rule for candidates is made precise: only another proof candidate may depend on one. Atlas test at 175 nodes and 62 negative controls. No status promotion. |
| 24 December (Review 96) | One node: YM4-MATRIX-R96, DRAFT_CHECKED, the matrix laws around the cores of YM4-CERT-R95. Imported from metatagging PR #40 with the expected output frozen first ([targets](TARGETS-YM4-R96-20261224.md)), replayed by `tests/test_ym4_review96.py`; one helper added for powers with a computed exponent, output byte-identical. 28 resources pinned; PR #309 recorded. **Three of its six laws are checked on instances only and are not proved.** Atlas test at 183 nodes and 90 negative controls. No status promotion. |
| 24 December (Review 95) | One node: YM4-CERT-R95, DRAFT_CHECKED, integer certificates for the polynomial cores of the inequalities that YM4-BOX-R82 and YM4-BRIDGE-R89 rest on. Imported from metatagging PR #39 with the expected output frozen first ([targets](TARGETS-YM4-R95-20261224.md)), replayed by `tests/test_ym4_review95.py`; byte-identical. 28 resources pinned; PR #308 recorded. It covers those cores only, and the reductions to them are read by one AI. Atlas test at 182 nodes and 88 negative controls. No status promotion. |
| 24 December (Review 94) | One node: YM4-LANDING-R94, CONDITIONAL, the landing criterion. Imported from metatagging PR #38 with the expected output frozen first ([targets](TARGETS-YM4-R94-20261224.md)), replayed by `tests/test_ym4_review94.py`; byte-identical. 32 resources pinned; PR #307 recorded. It proves no case of the hypothesis H(ℓ) and no mass gap, and no node may depend on it. Self-check by the AI author; one outside AI read two of its sections; no human review. Atlas test at 181 nodes and 86 negative controls. No status promotion. |
| 24 December (Review 93) | One node: YM4-BOX-R93, a sixth proof candidate for the homogeneous action (17/25 ≤ β ≤ 59/80, even cubic slices). Imported from metatagging PR #36 with expected outputs frozen first ([targets](TARGETS-YM4-R93-20261224.md)), replayed by `tests/test_ym4_review93.py`; one power written through a helper for the no-floating-point gate, outputs byte-identical. 39 resources pinned; PR #306 recorded. The sentence on what ends near β = 0.9 is corrected in the Review 91 note and in the obligations ledger (metatagging PR #37). Self-check by the AI author; the owner reports that he reviewed it; no second reviewer. Atlas test at 180 nodes and 83 negative controls. No status promotion. |
| 24 December (Reviews 91 and 92) | One node: YM4-BOX-R91, a fifth proof candidate for the homogeneous action (13/20 ≤ β ≤ 17/25, even cubic slices). Imported from metatagging PR #35 with expected outputs frozen first ([targets](TARGETS-YM4-R91-20261224.md)), replayed by `tests/test_ym4_review91.py`; one helper renamed for the no-floating-point gate, outputs byte-identical. The note of YM4-BRIDGE-R89 gains the match with the source of the outside existence proof (Review 92; still CONDITIONAL). 48 resources pinned; PRs #304 and #305 recorded. Self-check by the AI author; no second reviewer. Atlas test at 179 nodes and 79 negative controls. No status promotion. |
| 23 December (reported reading) | No node added or changed. The owner reports that a friend, whom he describes as an expert, read Reviews 88, 89 and 90 and found them in order; no name, no field and no written comments, so it is recorded as reported and not as an external review. Atlas test at 178 nodes and 75 negative controls. |
| 23 December (Reviews 89 and 90) | Two nodes: YM4-BOX-R90, a fourth proof candidate for the homogeneous action (16/25 ≤ β ≤ 33/50, even cubic slices), and YM4-BRIDGE-R89, CONDITIONAL with an OPEN hypothesis. Imported byte-identical from metatagging PR #33 with expected outputs frozen first ([targets](TARGETS-YM4-R90-20261223.md)), replayed by `tests/test_ym4_review90.py`; 49 resources pinned; PR #303 recorded. The comparison with outside claims is corrected. Self-check by the AI author; no second reviewer. Atlas test at 178 nodes and 73 negative controls. No status promotion. |
| 23 December (Review 88) | One node: YM4-BOX-R88, a third proof candidate for the homogeneous action (14/25 ≤ β ≤ 13/20, even cubic slices), built on YM4-BOX-R82 and YM4-BOX-R85. Imported from metatagging PR #32 with expected outputs frozen first ([targets](TARGETS-YM4-R88-20261223.md)), replayed by `tests/test_ym4_review88.py`; two comments reworded for the no-floating-point gate, outputs byte-identical; 35 resources pinned; PR #302 recorded. Self-check by its AI author; no second reviewer. Atlas test at 176 nodes and 66 negative controls. No status promotion. |
| 19 December | Reconciliation: 17 nodes added (13 internal, 4 outside sources), every file added or changed on `main` since 9 December pinned as a resource, PR records #180–#291 added, harmonic and December 14–15 lanes shown in all viewer trays, test extended to 158 nodes and 41 negative controls. This guide reorganized; dated sections moved to [HISTORY.md](HISTORY.md). |
| 16–18 December | Harmonic momentum-region cells and the joint Gram programme, Reviews 58–99 (see [HISTORY.md](HISTORY.md)). |
| 14–15 December | Federated research index, frontier audit, Wilson supplement acceptance, CIPC and physical-slab research (see [HISTORY.md](HISTORY.md)). |
