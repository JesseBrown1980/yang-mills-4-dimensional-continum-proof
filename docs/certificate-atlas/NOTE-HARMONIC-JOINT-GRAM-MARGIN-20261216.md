# Review 71 — exact weighted factor-margin acceptance
2026-12-16. Review 71: exact factor-plus-weighted-diagonal-residual acceptance for the joint harmonic Gram system after scale-140 Fourier correction. Sparse synthetic factors at all seven production dimensions pass; deliberate corruption and ordinary dominance negative control behave as required. Exact production source target reconstruction (383056 reference and 640000 magnetic nonzero folded keys). Two executions of the same integer checker match; no production PSD candidate accepted. Numerical relaxed Douglas-Rachford diagnostic remains negative. Global C=11 and continuum obligations OPEN.

PR260 merged at 04b538321bfed5575a4ccdfacb696519cbbeae99 after 20/20 hosted workflows, including source-only affine identity replay 49904834031.

## Exact sufficient rule

Supply six complex integer row-factor arrays L_p and one real Gram residual factor array, at common positive denominator den divisible by DEN=46656, and nonnegative diagonal reserves s in units den^2. The initial scaled Gram numerator is L* L+diag(s). The residual Gram must be real. Reconstruct original reference targets 11H0 and imaginary targets -B_p directly from the original source, scaled by (den/DEN)^2. Apply Review70's equal-slot affine correction at integer scale 140, reconstruct each corrected fold including all 63 offsets and zero entries, and collect the Hermitian correction Delta in each block.

Let w have positive integer entries. A sufficient PSD condition for the corrected numerator is that for every i,

(140 s_i+Re Delta_ii) w_i >= sum_{j != i} (|Re Delta_ij|+|Im Delta_ij|) w_j.

The checker explicitly verifies real transpose and imaginary skew-transpose of Delta, with zero imaginary diagonal. The condition makes diag(w) [140 diag(s)+Delta] diag(w) Hermitian diagonally dominant with nonnegative diagonal, hence PSD by Gershgorin. Invertible congruence transfers positivity back. Adding the exact PSD term 140 L*L proves the corrected Gram is PSD at denominator 140 den^2. Together with the exact folds, all seven successful blocks would give the restricted common-lift global all-colour C=11 certificate. Negative margin rejects only this sufficient factor/reserve test, not the original feasibility problem.

The 2x2 residual [[1,2],[2,5]] fails ordinary diagonal dominance and passes weighted dominance with w=(2,1). The synthetic seven-block test uses dimensions 960 six times and 2640 once, exact full offset topology, sparse integer complex factors, diagonal reserves and deliberate changes to an off-support real target and a skew target. Two real and eight imaginary correction entries are checked; minimum weighted margin 13020. A large negative diagonal target perturbation is rejected. Separately reconstruct all production source targets, with 383056 nonzero summed reference keys and 640000 plane magnetic keys over the 63 offsets. Two executions of the same standard-library integer checker gave identical receipts; not two independent implementations. Sparse Gram construction is exact but not performance-tested for dense production factors. The production wrapper accepts integer factor data from its caller; candidate parsing, dense factor acceleration and full production execution are still outstanding. No production PSD acceptance claimed.

[Checker](../../tests/ym4_joint_gram_margin.py), SHA256 e8eefe92c0147c4dea832184dc0517673040af65604bd4845bcd7c7107c57258. [Receipt](EXPECTED-HARMONIC-JOINT-GRAM-MARGIN-20261216.hbp), SHA256 ac9fe47bc23f5bbfda4d15e15f0499227090ced5811020e9cc3e94b5ca42a2a4. Dedicated hosted workflow is included, pending acceptance.

## Numerical candidate generation, not certificate data

Local over-relaxed Douglas-Rachford run at C=11, relaxation 1.6, 32 sweeps, same scaled affine system as Review70. Final projection gap norm sum 0.6078268063, minimum affine eigenvalue -0.0177909334, sum negative norms 0.3475176696. Compare Review70's 16-sweep ordinary DR gap 1.2131702945, minimum -0.0322530693 and negative norm sum 0.6824752194. Negative in all seven blocks; no feasible candidate, convergence theorem or infeasibility claimed. The run uses numerical arithmetic only for untrusted candidate generation, not the proof core. Numerical checkpoint is a restart state, not an accepted affine matrix. No global harmonic or continuum proof-node promotion; prior coverage register unchanged.
