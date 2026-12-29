# Outside results, new measurements, and what they change (23 December 2026)

Labels: **claimed** = stated in an unrefereed source, not checked here; **measured** = floating-point simulation, untrusted; **exact** = exact arithmetic or a closed formula. Nothing on this page is a certificate of this repository, and no atlas status changes.

## 1. Our strong-coupling range is not a record

Same convention everywhere: weight exp(β·½Tr U_p) per plaquette, four dimensions, SU(2), fixed lattice spacing, uniform in the volume.

| Source | Date | Range | Gap stated | Status |
|---|---|---|---|---|
| This repository, YM4-STRONG-R72 and YM4-TRANSFER-R72 | 22 Dec 2026 | β ≤ 17/50 = 0.34 | > 2/21 at 0.34 | DRAFT_CHECKED, AI-audited |
| Bhattacharjee, Bhattacharya, Lockwood, Romanov, forest gauge ([repository](https://github.com/romanov360/4Y-M), [10.5281/zenodo.23444338](https://doi.org/10.5281/zenodo.23444338)) | Oct–Dec 2026 | β ≤ 0.348 | explicit | claimed |
| [Preprints.org 202611.1282](https://www.preprints.org/manuscript/202611.1282/v4) | 8 Dec 2026 | β ≤ 0.3626 | explicit | claimed |
| H. T. Rajabu, [10.5281/zenodo.23691339](https://doi.org/10.5281/zenodo.23691339) | Oct 2026 | β ≤ 0.419 | 0.68 at 0.4 | claimed |
| H. T. Rajabu, [10.5281/zenodo.25433563](https://doi.org/10.5281/zenodo.25433563) | 19 Dec 2026 | β ≤ 0.46 | > 0.23, spatial sides ≥ 5 | claimed |
| H. T. Rajabu, version 2.2 of [10.5281/zenodo.23691339](https://doi.org/10.5281/zenodo.23691339) (added 28 December 2026) | Dec 2026 | β ≤ 0.51 | transfer-matrix gap; unique Gibbs measure for β ≤ 0.511 | claimed; known here only from the description in [this survey](https://www.alphaxiv.org/abs/2612.dobrushin-criterion-su2-lattice-yang-mills), by exact decimation and a cluster expansion. A separate result from the 0.46 above, which is for periodic boxes. The paper was not read |
| D. Kang, [su2-wilson-transfer-gap](https://github.com/d3741141-arch/su2-wilson-transfer-gap) v0.3.2 | 20 Dec 2026 | β ≤ 0.56 | > 5.27·10⁻⁵, even spatial sides ≥ 32 | claimed; its numbers were rerun by [one outside reader](https://github.com/jpbruneton/open_quantum_problems/issues/171), who asks for human review of a step with margin 0.001. **Not replayed here** |
| D. Stapleton, [10.5281/zenodo.24737809](https://doi.org/10.5281/zenodo.24737809) (added later the same day) | 1 Dec 2026 | β ≤ 0.67, 0.72, 0.79 | > 7.0, 6.8, 6.5 | claimed; abstract read only; boundary conditions not stated there. **Not supported as it stands:** the author's own audit of 4 December reports fatal errors in the SU(3) paper of the same design ([YM4-BOX-R90, section 6](certificate-atlas/NOTE-YM4-BOX-R90-20261223.md)) |
| J. C. da Silva Junior, Zenodo 25303933 (added 28 December 2026) | 16 Dec 2026 | β ≤ 0.6246 | – | claimed; a one-box test on periodic boxes with sides ≥ 4·10⁷. Known here only from the notes of the last repository in this table |
| Y. Yan, Zenodo 24245672 (added 28 December 2026) | 15 Nov 2026 | β ≤ 0.672487 | – | claimed; infinite volume, unique state and decay. Known here only from the same notes |
| H. T. Rajabu, Zenodo 25503120 (added 28 December 2026) | 21 Dec 2026 | β ≤ 0.8123 | – | claimed; periodic boxes with even sides ≥ 1012. The paper could not be opened here and is **not checked**; known from the same notes |
| H. T. Rajabu, Zenodo 25434121 (added 28 December 2026) | 11 Dec 2026 | β ≤ 0.81379 | – | claimed; infinite volume with free boundaries. The paper could not be opened here and is **not checked**; known from the same notes |
| [arhancanli/yang-mills-mass-gap](https://github.com/arhancanli/yang-mills-mass-gap), commit f81981c, method after A. Francescato (added 28 December 2026) | 23 Dec 2026 | β ≤ 0.91 | λ₁/λ₀ < 1 on every periodic slice with all sides ≥ 4 | claimed; read by internal AI referees only, as stated there. **Read and replayed here on 28 December:** every step of the final chain derived again, both programs rerun, the overlap tables at 0.91 rebuilt; no error found. An AI check, not a human review. Its tables use floating point with proved error bounds, so it is not a certificate under the integer rule of this repository |
| **This repository**, YM4-BOX-R132 (added 29 December 2026) | 29 Dec 2026 | β ≤ 0.93 | λ₁/λ₀ ≤ 0.95 on every periodic cubic slice of even side ≥ 4 | proof candidate in integers, written by an AI and read by a second one (two errors repaired); not refereed. A search of the web and of the repositories above on 29 December 2026 found no larger explicit range (texts that claim every coupling at once are not counted); the 0.91 repository had not changed since 23 December. The search does not prove that none exists |
| Mentioned in Kang's preprint, source not found (added later the same day) | – | β ≤ 0.711 | – | infinite lattice with free boundary; not seen |

**How Rajabu's first result compares with ours** (from the abstract and from the description in [this survey](https://www.alphaxiv.org/abs/2612.dobrushin-criterion-su2-lattice-yang-mills); the paper itself was not available to us):

| | Rajabu | This repository |
|---|---|---|
| Gauge fixed first (removes a quarter of the links) | yes | no |
| Neighbours per link before any integration | 12 | 18 |
| Rounds of exact link integration | 1 | 3 |
| Influence per neighbour, Wasserstein form | β/4 (chordal), β/(2√3) (geodesic) | β/(2√3) (geodesic, metatagging PR #16) |
| Threshold before any integration | 1/3 and 1/(2√3) ≈ 0.289 | 1/(3√3) ≈ 0.192 |

His work predates ours. Our three-round elimination without gauge fixing was not found elsewhere, but it does not reach as far.

## 2. In three dimensions a different idea passes through intermediate coupling

A. Francescato ([su2-3d-gap-area-law](https://github.com/altair-veyr/su2-3d-gap-area-law), hexagon 2612.00919) claims, for 3D SU(2) and every β ≤ 2, a gap above 0.385 on every slice with sides ≥ 8. The evidence is computer-assisted, with stated hypotheses on floating-point kernels, and reviewed by language models only.

The method is the **purity bootstrap**: OpenAI's Haldane-gap proof, extended to higher dimensions by T. Grover ([arXiv 2611.07400](https://arxiv.org/abs/2611.07400)) and used for lattice gauge theory by Sussman and Alpöge. One number on one small box,

e(s) = 2·log Z(s; 2s, …, 2s) − log Z(2s; 2s, …, 2s),

controls every larger box, because Z is a trace of powers of a positive transfer matrix in every direction. **Addition, same day:** four-dimensional versions of the criterion exist. Grover states the test for any number of space dimensions (Eq. 14); Francescato's repository contains a four-dimensional doubling lemma; an unrefereed preprint by K. Rémondière treats "the doubling test in dimensions four and three"; and the preprint 202611.1282 above reduces the four-dimensional gap to one inequality between two finite tori. We have not found it used in four dimensions beyond strong coupling. Our own use is in six proof candidates: [YM4-BOX-R82](certificate-atlas/NOTE-YM4-BOX-R82-20261223.md) up to β = 1/2, [YM4-BOX-R85](certificate-atlas/NOTE-YM4-BOX-R85-20261223.md) up to β = 57/100, [YM4-BOX-R88](certificate-atlas/NOTE-YM4-BOX-R88-20261223.md) up to β = 13/20, [YM4-BOX-R90](certificate-atlas/NOTE-YM4-BOX-R90-20261223.md) up to β = 33/50, [YM4-BOX-R91](certificate-atlas/NOTE-YM4-BOX-R91-20261224.md) up to β = 17/25 and [YM4-BOX-R93](certificate-atlas/NOTE-YM4-BOX-R93-20261224.md) up to β = 59/80.

## 3. Measurements of 23 December (measured, outside this repository)

**Question:** how much of a signal survives across three columns when the surroundings are frozen at a typical field?

| Cross-section | Free massless field (exact) | U(1), β = 1.1 (no gap) | SU(2), β = 4 | SU(2), β = 2.5 | SU(2), β = 2.3 |
|---|---|---|---|---|---|
| 9 × 9 × 9 | 0.222 | 0.226 ± 0.006 | 0.185 ± 0.004 | **0.106 ± 0.004** | < 0.022 |
| 3 × 9 × 9 | 0.222 | 0.220 ± 0.002 | 0.192 ± 0.002 | 0.179 ± 0.003 | 0.128 ± 0.003 |

- A flat strip with frozen surroundings attenuates in every theory, including massless U(1). That attenuation is not evidence for a gap.
- The excess at β = 2.5 appears only when all three transverse directions are open.
- With a perfectly smooth boundary the values at β = 2.5 and 2.3 rise to 0.150 and 0.112, so a bound over all exteriors is much harder than a typical one.
- One observable was measured. Small values are not upper bounds for others.

**Rule for this repository:** a proposed criterion is tried first on U(1) at β = 1.1 and on SU(2) at β = 4. If it reports a gap there, it is wrong.

Programs and raw records are kept with the project reviews 77–79, outside the certificate path.

## 4. Consequence for the programme

- Extending the strong-coupling range by better one-link estimates is now well covered by others.
- The open place with a finite target is the box number e(s) in four dimensions at intermediate β.

**The continuum mass gap (YM4-Q10) remains OPEN.**
