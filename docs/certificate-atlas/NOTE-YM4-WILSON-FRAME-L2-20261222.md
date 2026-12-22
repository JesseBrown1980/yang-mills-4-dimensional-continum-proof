# YM4-FRAME-L2: the Wilson frame operator on the spatial 2³ torus, and no preferred time axis

Date: 2026-12-22. Status: **DRAFT_CHECKED**. The integer checker was imported byte-identical from Metatagging-data-for-a-Quantum-universe PR #26, whose predictions W1–W7 were frozen before the module existed (prospective). It is replayed here by `tests/test_ym4_wilson_frame.py`. The written steps are AI-authored. There is no human or external review.

## Why it matters for the frame picture

In a frame-by-frame universe, the mass gap is the rate at which the frame operator shrinks everything except the vacuum. A reversible frame step (a permutation) shrinks nothing. The quantum-universe repository proved this about its own engine. The frame operator that the SU(2) Wilson action defines is Lüscher's positive transfer matrix (YM4-04). This node puts that operator into the frame engine and checks it against the proved strong-end bounds.

## Statements

1. **One-link frame (exact).** On class functions, the Wilson frame step is diagonal in characters, with eigenvalues κ_r = I_{r+1}(β)/I₁(β).
   - They are certified at nine couplings from 1/1000 to 17/50, with 1 > κ₁ > κ₂ > κ₃ > κ₄ > 0.
   - κ₁ < β/4 for every β > 0. This test proves it independently, by comparing the two Bessel series term by term.
2. **Spatial 2³ torus (WRITTEN PROOF and COMPUTED).** The torus has 24 links, all 24 spatial plaquettes and the full Gauss projection. With T = B^{1/2} P K P B^{1/2} and e^{−48β} ≤ B ≤ 1 (WG03), min–max and the Jensen vacuum floor λ₀ ≥ e^{−24β} give

   e^{−48β} κ₁² ≤ λ₁/λ₀ ≤ e^{24β} κ₁².

   - All 24 links have distinct endpoints, so the second eigenvalue of K is κ₁². It is reached by the 12 two-link winding loops.
   - This exact window never contradicts the proved bounds λ₁/λ₀ ≤ 9β (rank 0, β < 1/9) or 18β (VOL06, β < 1/18). Indeed its lower edge is below β²/16 < 9β.
   - At β = 1/10 the true ratio is at least 130 times below 9β. The proved floors are sound and very conservative at small volume.
   - The window stops carrying information between β = 1/5 and 13/40. The R72 bound needs sides divisible by 8, so it is not claimed on 2³.
3. **No preferred time axis (COMPUTED and WRITTEN PROOF).**
   - All 384 signed axis permutations preserve the plaquette set on 2⁴ and 4⁴. This test rechecks 4⁴ in a second representation.
   - Reversing a plaquette's orientation leaves Tr U_p unchanged, so the Wilson measure is invariant under every one of them.
   - Every strong-end construction carries over under such a symmetry with identical matrices. Hence each bound proved with axis 3 as time, including m_lat ≥ log z (YM4-TRANSFER-R72), holds with any axis as time.
   - This is the lattice remnant of relativity. Equal decay along diagonals, or a relativistic dispersion law, needs correlation lengths of many lattice spacings and is not claimed.

## Evidence

- `tests/wilson_frame/wilson_frame_exact.py`, byte-identical to metatagging `fba9251`.
- Receipts `EXPECTED-YM4-WILSON-FRAME-L2-20261222.hbp` (module) and `EXPECTED-YM4-WILSON-FRAME-TEST-20261222.hbp` (test). Expected outputs were frozen first ([targets](TARGETS-YM4-WILSON-FRAME-L2-20261222.md)).
- CI: `ym4-wilson-frame.yml` (freeze order, no-float gate, replay normal and `-O`, 3 tamper controls).

## Scope

One small torus at fixed lattice spacing, at strong coupling, as a consistency check. **The continuum mass gap (YM4-Q10) is OPEN.**
