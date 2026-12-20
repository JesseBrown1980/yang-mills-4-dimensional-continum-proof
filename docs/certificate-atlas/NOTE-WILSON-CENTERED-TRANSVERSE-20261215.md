# Centered Wilson transverse-domain error — 2026-12-15

Inherits merged PR232 (20/20 hosted PASS, merge 289d5533116df970a10ed62cb7f9d75580eef94c) and its exact positive joint Poisson-gamma reference and observable bounds. Retains both continuous invariant boxes and the original conditional CB-ORIENT rarity budget unchanged. This is a stronger local conditional shared-plaquette mean enclosure, not a computation of the Gibbs complement expectation.

## Centering the normalization

Write nu for the reference law n~Poisson(theta), z|n~Gamma(n+3/2,lambda). Let f(z,n) be the exact nonnegative PR232 density correction, including the radial and angular factors, zero for z>2 beta. Then E_mu z=E_nu(z f)/E_nu f. With H_j=E_nu z^j,

  E_mu z-H_1=E_nu[(z-H_1)(f-1)]/E_nu f.

Consequently Cauchy-Schwarz gives absolute error <=sqrt(Var_nu(z) E_nu[(f-1)^2])/l, where l=1-e_0>0 is the unchanged PR232 normalization lower bound. Var_nu(z)=(3/2+2 theta)/lambda^2 from conditional variance, independently checked by raw moments. This replaces the earlier separate numerator/denominator worst-case deviations.

## Mixed-moment square bound

On z<=cut the PR232 upper/lower correction inequalities give |f-1|<=P(z,n)/beta, P=1/2+(9/2)z+(3/4)z^2+n z/2. This is a conservative sum of the two nonnegative one-sided errors. Everywhere 0<=f<=72 beta^2; thus on the complement |f-1|<=72 beta^2+1. Using the inherited reference tail T_0 gives
  E_nu[(f-1)^2] <= E_nu[P^2]/beta^2+(72 beta^2+1)^2 T_0.
Expand P^2 into nonnegative monomials. The exact mixed moments are E[z^j n^k]=lambda^(-j) E[n^k(n+3/2)_j]. They are finite rational polynomials in theta and inverse lambda with nonnegative coefficients. The replay calculates them by multiplying the rising-factorial polynomial and using the Poisson raw moment binomial recurrence. No transcendental numerical evaluations. The square root is rounded upward at denominator 2^100 by integer isqrt and checked by squaring.

Retain the PR232 affine observable c z+d with c=alpha^2/(2(alpha+1)^2)<=1/2, d=3/(4(alpha+1)), and its exact remainder bound E_obs. The new symmetric enclosure about c H_1+d has radius
  E_new=(1/2)sqrt(Var_nu(z) E_nu[(f-1)^2])/l+E_obs.
All positive upper-envelope terms are nondecreasing in theta and inverse lambda; l is nonincreasing and positive at the worst corner. Thus the same continuous corners and cuts from PR232 certify the whole narrow and wide boxes at beta=9^12. The square-root rounding is monotone. The leading mean at each actual complement uses its own invariants. This is not a grid extrapolation.

## Executed exact replay

At beta=282429536481:
- Narrow: previous width <=3947/10^12; new width <=1470/10^12.
- Wide: previous width <=349119489018/10^12 (same PR232 formula, printed at finer precision); new width <=2429556253/10^12; improvement factor >143.
- Wide mean-z error <=2252417105/10^12; pointwise-observable remainder contribution <=88569575/10^12.
- 33 additional physical-invariant parameter controls; exact variance and shifted moment identities checked. These are arithmetic controls on the continuous formula, not 33 actual equilibrated fields.

Source SHA256 3defee0c2cb50a721eb3373c89f0142132790947f035ad14a2c95af5bbff706f; local receipt SHA256 e40882c9aca876ae250f6872960a935654cc44225fae8a406b8b073cb69f429e. Integer Python local execution. Hosted source and receipt replay pending, Rust port and independent mathematical review not performed.

The inherited probability outside the wide box remains <2^-86 conditional on CB-ORIENT; the unconditional shared-plaquette mean omission remains <2^-47. The conditional mean integration width is not an error bound on the paired shell overlap itself. Actual equilibrium complement expectation, useful source-overlap lower bound, multiscale Gibbs contraction, independent frozen Hessian replay, uniform coercivity and continuum remain OPEN. Next: integrate the first-order centered density correction explicitly, extend the observable covariance bank, and control the genuine complement marginal. No proof-node promotion.
