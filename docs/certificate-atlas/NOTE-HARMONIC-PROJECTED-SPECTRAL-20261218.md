# Projected spectral corrections and an obstruction to fixed sums

This record tracks the accelerated branch from the sixth reduced sweep. The parallel secant-line investigation in PR #288 uses separate candidates. Numbers below are local unless a hosted check is explicitly identified.

## Results

The grouped Fourier rounding estimate replaces the worst-row estimate by a sum over pairs of character groups. For P the raw basis, define H_ab as the sum of absolute entries of PPᵀ over rows in group a and columns in group b. When E is supported inside diagonal group blocks with entrywise bound e, expansion of the squared Frobenius norm gives ‖PᵀEP‖²_F ≤ e² Σ_ab H_ab². Each coefficient fold divided by the square root of its multiplicity is contractive by Cauchy–Schwarz. On sweep six the real error bound fell below 5.781e-8 and all 24 magnetic error bounds below 2.258e-8.

Sweep seven followed by extrapolation X6 + 11(X7 − X6) and two projected updates yielded a worst eigenvalue in [−0.161811907, −0.161604224]. The input SHA-256 was 7156aea47a13e9d1ff2934ecdfd5c10b752347b0c57b6079a975565ed0a15cd4. The Rust fixtures in this PR cover the complete R0 and R8 factors of that candidate. They include matrix bits and integer factors. The hashes authenticate the exported fixtures. They do not verify the entire checkpoint.

Sweep eight from this input had numerical minimum −0.1732361343 and common residual −0.0387702931. Extrapolating three steps worsened the minimum to −0.2099805522. Restoring the input residual and allocating (R8 − R7)/6 to each corresponding plane block preserved the shared real sum in exact arithmetic. Two projected steps of length 5/2 then improved both negativity measures. Here R8 and R7 denote the sweep residual families.

| Candidate | Worst Hermitian eigenvalue interval | Sufficient grid margin |
| --- | --- | --- |
| Direct mixed correction from the input | [−0.142748396, −0.142547152] | −0.142751 |
| Protected sweep eight with corrections | [−0.135139541, −0.134972033] | −0.135142 |

Each interval uses 40 checked integer factor bounds and an exact dyadic Rayleigh upper witness. The 24 magnetic maps transfer by byte identity from sweep eight for the protected candidate and from the input for the direct correction. Both real maps were recomputed. For the protected result, the real and largest magnetic weighted error bounds are below 5.773e-8 and 2.257e-8. These are local Python/C++ results. The protected checkpoint SHA-256 is 6705c4f27dc1da8a2d0767a5ed196cab4482b11c64b31ac2dac43991e748a8d4.

## Conditional descent and its limitation

In the real Hilbert space of Hermitian magnetic blocks let L retain real diagonal character blocks with zero sum across planes. Its orthogonal projection P_L retains those real blocks and subtracts their six-plane mean. For d = max(0,−λ_min(X)) take the spectral function G with weight (u−a d)_+ + b u on a negative eigenvalue −u and zero elsewhere. The update is X' = X + h P_L G. The protected run uses a = 29/50, b = 3/50 and h = 5/2. The direct run uses a = 1/2, b = 3/10 and h = 2.

If a PSD Y exists with Y−X in L, then ⟨G,Y⟩ ≥ 0 and −⟨G,X⟩ ≥ ‖G‖²/(1−a+b), since each weight is at most (1−a+b)u. Expanding the square and using orthogonality gives

    ‖X'−Y‖² ≤ ‖X−Y‖² − (2/[h(1−a+b)] − 1) ‖X'−X‖².

The coefficients are 2/3 and 1/4 respectively. This exact-arithmetic statement assumes feasibility within the fixed affine slice. It gives no uniform contraction factor.

In fact, for every one of the 16 groups in each stored output, an integer vector x has a strictly negative quotient on the sum S of its six real principal blocks. PSD would force every such sum to be PSD. Even allowing transfers to the residual leaves a negative quotient on S+R in all groups. For the protected candidate, group zero gives

    xᵀ(S+R)x / (7 xᵀx) =
    −40461078322714979175879110832197814883125 / 1219572003245847880531555727805422812266496.

Thus the worst eigenvalue stays below −0.03317645 under any redistribution preserving that seven-block sum. This obstruction applies to fixed sums only. The full Fourier constraints allow other changes. In a local numerical trial, subtracting the uniform Fourier repair from the negative-part correction of the group sums gave a maximum folded change below 6e-16. The minimum group-average eigenvalue improved from −0.0333031 to −0.0246677 at unit step. This is a diagnostic, with no exact kernel claim.

The separate original-anchor DR125 minimum was −0.0040336133. The dual minimum reached −0.0089619288 with positive shifted pairing 22.65949. Production joint positivity, the global coefficient-11 inequality and continuum obligations remain open.

The unit-step trial worsened the full minimum to −0.1438100 and aggregate negativity to 10.42834. It was rejected.

[Review 103](NOTE-HARMONIC-LABEL-RESPONSE-20261218.md) checks the rank of Fourier-preserving directions and compares fixed witnesses with the full matrix spectrum.
