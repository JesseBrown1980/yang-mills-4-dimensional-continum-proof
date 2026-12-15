# Full excited transfer bound — conditional lemma

Let T be a positive self-adjoint vacuum-normalized transfer operator with invariant vacuum removed. Let P,Q be complementary orthogonal projections on the excited space. For S=T^b, suppose ||PSP||<=alpha, ||QSQ||<=eta, ||PSQ||<=epsilon. For any x,y in the two sectors, the quadratic form is bounded above by alpha||x||²+2epsilon||x||||y||+eta||y||². Thus S is bounded above by the largest eigenvalue of the scalar 2x2 comparison matrix. Positivity gives the same bound on its norm.

For a proposed q>0, the exact sufficient certificate is alpha<=q, eta<=q, epsilon²<=(q-alpha)(q-eta). This follows by positive semidefiniteness of qI minus the comparison matrix. In common denominator D, use nonnegative integers A,C,B,Q with A,C<=Q and B²<=(Q-A)(Q-C). Require Q<D for a positive finite-scale gap. The physical bound is -log(q)/(ba). A continuum claim requires q(a,L)<=exp(-ba Delta) uniformly along the required scaling and volume limits, with a fixed Delta>0, plus continuum reconstruction. No such estimates are supplied here.

Counterexample to coarse-only certification: S=diag(1/2,1-delta) on the excited space, delta>0 tending to zero. Coarse norm stays 1/2 while the full gap vanishes.

## Next source-specific gates
- Reuse D3P weighted Hessian and inverse bounds only at their certified field and scale; establish a uniform neighborhood and control its complement.
- Smooth quaternionic blocking: M transforms covariantly at coarse endpoints; normalize exp(k Tr(V†M)) by sum_{n>=0}(k² det M)^n/(n!(n+1)!). Haar normalization follows from S³ moments. This does not prove coercivity or reflection positivity.
- Establish gauge-fixed conditional fluctuation bounds, large-field probability and off-diagonal transfer coupling independently.
- Use ternary spin labels n=2j without replacing SU(2). For beta>0, Wilson coefficients c_n=2(n+1)I_{n+1}(beta)/beta; uniform single-plaquette tail <=sum_{n>N}(n+1)c_n. Accumulated lattice error is separate.
- Preserve existing YM4-04/05/06 open status. No continuum result or independent Lean verification claimed.
