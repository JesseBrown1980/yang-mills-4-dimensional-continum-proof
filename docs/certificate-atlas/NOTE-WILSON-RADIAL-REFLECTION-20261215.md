# Local Wilson radial CRT lift and gauge-covariant reflection
2026-12-15. Inherits the original WC01 source, [CIPC195 radial heat bath](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/7ed665da816306e6d821fd150b5bef725cbd9940/docs/certificate-atlas/NOTE-CIPC195-RADIAL-HEATBATH-20261215.md), [CRT moment lift](NOTE-WILSON-CRT-MOMENT-LIFT-20261215.md), and [source chart](NOTE-SOURCE-CHART-CRT-CAPACITY-20261215.md). The [programmable reflection operator](https://github.com/JesseBrown1980/programmable-quantum-reflection-operator) motivates a reversible intervention; here the operator is the standard SU(2) microcanonical overrelaxation, not a quantum optical mirror or a new physical law.

## Exact conditional reflection
Hold all other links fixed and form the oriented staple H so the affected action is a constant minus beta Re(U H) (scalar quaternion part). For H nonzero let h=H/||H|| and t=Re(Uh). Define R_H(U)=h* U* h*, with * quaternion conjugate. Then R_H(U)h=(Uh)*, so t, the original total Wilson action and the SU(2) unit norm are unchanged; R_H squared is identity. Multiplication by fixed unit quaternions and inversion preserve Haar. Under a gauge transformation U -> g_x U g_y*, H -> g_y H g_x*, the reflected link transforms identically to U. At H=0 use identity. Thus each fixed-link update preserves the full finite Wilson Gibbs measure by conditional integration. This is a measure-preserving involution, NOT a contraction or an independent equilibrium draw; deterministic sequences remain on a fixed action surface. A mixed heat-bath chain needs separate ergodicity and quantitative mixing control. Reflecting the transverse components makes conditional odd functions cancel in an antithetic pair, but only in the fixed staple frame.

Local Python independent geometry: original WC01 2x2x2x10, 320 links, 480 ordered plaquettes, six staples per link. Tested all 320 links in each of three constructed rational unit fields (one identity, two patterned). 960/960 action, norm and involution checks PASS, including independently recalculated incident plaquette sums; other plaquettes are unchanged. These are not the original CIPC170 background or draws from equilibrium. Hosted verifier imports the original geometry source directly.

## Original conditional integral at large k
k=beta||H||, z=k(1-t). Define J_j(k)= integral from zero to 2k of z^(j+1/2) exp(-z) sqrt(1-z/(2k)) dz / Gamma(3/2). Then E[z^j|H]=J_j/J_0. The SU(2) one-link normalization before the constant Wilson action factor is exp(k)*sqrt(2/pi)*k^(-3/2)*J_0. No approximation of that exponential prefactor is asserted.

Let a_m=Catalan(m-1)/2^(2m-1), g_j=(2j+1)!!/2^j. Set P_d(x)=1-sum_(m=1)^d a_m x^m, f(x)=sqrt(1-x) for 0<=x<=1 and 0 for x>1. The a_m are nonnegative and sum to one. For 0<=x<=1, the positive tail is <=x^(d+1). For x>=1, sum a_m x^m<=x^d, so |P_d(x)|<=x^(d+1). Hence the global bound |f-P_d|<=x^(d+1). Integrating against the nonnegative gamma weight on the whole positive half-line proves
 J_j(k) in [Q_j-E_j,Q_j+E_j],
 Q_j=g_j-sum_(m=1)^d a_m*g_(j+m)/(2k)^m,
 E_j=g_(j+d+1)/(2k)^(d+1).
This controls the entire truncated radial integral, including the tail beyond 2k. When the J_0 lower endpoint is positive, divide lower by upper and upper by lower to enclose the positive moments.

For d=6, use symbolic variable 1/k and denominator 2^(j+24). The integer coefficients are c_0=2^24 (2j+1)!! and c_m=-2^(4(6-m)+1)*Catalan(m-1)*(2(j+m)+1)!! for m=1..6. For j=0..4, |c_m|<=2^24*21!!, 58 bits, using Catalan(m-1)<=4^(m-1). Four verified distinct 16-bit primes 65521,65519,65497,65479 have 64-bit product exceeding twice the bound. All 35 signed coefficients reconstructed with 140 modular evaluations via independent modular Catalan recurrence and odd-product factorial. No use of the historic 143-prime set is necessary for this bank. This is a new local coefficient bank, not the full Hessian adjoint bank.

Exact normalized moment enclosure widths <=2^-b for j=1,2,3,4:
k=64: b=30,27,24,20
k=1024: b=58,55,52,48
k=9^12: b=255,251,248,245
k=6*9^12: b=273,270,266,263.
These are absolute widths in scaled z moments, not probabilities or accuracy of full lattice observables. Concentrations are selected test values; k=6 beta occurs at the flat field, k=beta is a separate concentration test, not an assertion that all staples have norm one. No uniform lower bound on k is assumed.

## Next physical gate
Compute transverse S2 moments and staple-frame tensor integrals, extend enclosures over rational staple-norm intervals (J_j monotone in k), supply a low-k branch, then evaluate paired conditional interiors with common true Gibbs exterior. The local conditional reflection/interval identities do not prove global shell contraction, uniform multiscale Gibbs control or physical excited-space transfer. No proof-node promotion or continuum claim. Local integer Python replay PASS; hosted source-linked replay pending; native Rust port not yet done.
