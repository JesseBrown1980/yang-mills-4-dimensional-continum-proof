# Review 35 — Searching for signed square certificates of the flat operator

**Status:** AI research record (Claude, proof seat, December 3, 2026). Floating-point search that produced the data for the integer-checked VOL14-D2S certificates. The search itself is not a certificate; the certificates are the D2S checker's exact replays.

## 1. Decisions taken

The user asked the proof seat to make the decisions left open by review 34 and carry out the next steps.

- **Target rate.** About η ≈ 0.1 per b = 3 step, with t = 11/10 as the concrete target. A multiscale argument at a fixed b = 3 needs an order-one decay per few blocks to beat polymer entropy. Living with 0.002 would require super-blocks of about 3⁶, outside the b = 3 D1–D3 machinery. D3N's rate stays on record as a valid fallback.
- **Order of work.** First, signed flat certificates, which improve D1 and D2 directly and test whether keeping signs can be certified at all. Then background and D3 work.

## 2. Why not Bloch grids

The flat symbol H(θ) is a 240 × 240 matrix trigonometric polynomial on the 4-torus.
- Its inter-block coupling spans 229 of 240 dimensions, so a Schur-complement reduction gains almost nothing.
- Its bottom band is nearly flat: at t = 11/10 the floor is 0.0306 at the corner, and the median over the Brillouin zone is only 0.046.
- A grid-plus-Lipschitz certificate would need spacing of about 5·10⁻⁴ over T⁴.

Block-norm (signed-within-block) Schur bounds do worse than the entrywise Perron value: coefficient 26–33 against 20.

## 3. Local square certificates

Plaquettes of plane (i, j) based in a block touch exactly the square {0, e_i, e_j, e_i + e_j}. Their Gram matrices Q_p^K split H exactly. A certificate of H_t − m·G as Σ τ_X(Q_p) with Q_p ⪰ 0 is a finite positive-semidefinite feasibility problem: six 960 × 960 pieces.

- **Solvers.** cvxpy and SCS-direct ran out of memory (7 GB). Plain alternating projections stalled. L-BFGS on the squared negative part, over the affine set of splits, works and needs about 50 MB.
- **Floor (t = 1), full split freedom.** Feasible at m = 0.005, 0.012, 0.02, 0.03 and 0.032. The true floor is 0.032644, so square certificates are essentially tight. The m = 0.02 solution reproduces the symbol to 1.6·10⁻¹⁴, and every piece is PSD.
- **Structure.** Corrections to the plaquette split sit mostly in the diagonal blocks (norm 0.37 at one corner, against 0.02 on edges) and are not low-rank. Freeing only the diagonal blocks still reaches m = 0.03, which cuts the data to 23 symmetric 240 × 240 blocks. A data-free closed form (one Schur-complement corner per plane) fails.
- **Weighted (t = 11/10), directional, full freedom.** All 8 direction classes are feasible at m = 0.02, including (1,1,−1,−1), whose true floor is 0.0214.
- **Torus mode.** The ℓ¹ torus-distance weight shows each square one of five local patterns, so a single set of diagonal corrections shared across the patterns certifies every torus and every centre. Feasible at m = 1/100 and 1/80. At m = 1/60 it stalls at a smallest eigenvalue of about −2.7·10⁻⁴.

## 4. From float to exact

- **Margin.** Solve with a margin: L-BFGS with μ > 0, reaching 2.9·10⁻⁴ (floor) and 5.5·10⁻⁵ (torus).
- **Rounding.** Round 23 corrections to scale 2¹⁶ (floor) or 2¹⁷ (torus); the 24th is the exact remainder. At 2¹⁴ the remainder corner of the floor certificate turns negative.
- **Exact check.** The D2S checker passes both files in about 14 minutes (pure Python integers). Data sizes are 0.70 MB and 0.80 MB gzipped.

## 5. Scope

These are flat certificates. The covariant correction K_U − K₀ is of order cδ·‖K‖, far above the floor, so they do not transfer to backgrounds by perturbation. A background-uniform signed certificate is the open problem identified by review 34.

## Sources

VOL14-D2S note and checker; D1, D2, D3L, D3N notes; reviews 32 and 34. Scripts in this archive: `35-zbasis.py`, `35-sqsos_lbfgs.py`, `35-sqsos_lbfgs_diag.py`, `35-joint_sos.py`, `35-make_data.py`, `35-make_joint_data.py`, `35-verify_sq.py`, `35-bloch_struct.py`.
