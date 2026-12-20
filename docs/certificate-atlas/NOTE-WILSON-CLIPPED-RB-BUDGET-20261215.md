# Paired Gibbs error budget after conditional integration — 2026-12-15

Inherits [CIPC192](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/7ed665da816306e6d821fd150b5bef725cbd9940/docs/certificate-atlas/NOTE-CIPC192-SOURCE-MOMENT-BUDGET-20261214.md), accepted PR225, and the paired color integrator from PR226 (20/20 hosted PASS before a README conflict with the merged PR225). Source, workflow and original note from PR226 were copied byte-identically onto the current main base. This note adds an analytic error budget, not an evaluated physical expectation.

## Unconditional tail and clipping both sides

Under the imported CB-ORIENT theorem's original even untwisted periodic Gibbs hypotheses at beta=9^12, every scaled plaquette deficit Y=beta(1-W)/2 obeys P(2Y>193+t)<=exp(-t) for t>=0. Both replicas must have the original unconditional marginal; their common outer exterior is sampled from the true Gibbs marginal. No independence between different plaquettes is assumed. For T>=97 set p=exp(-(2T-193)), E=(Y-T)_+. Tail integration gives E[E]<=p/2 and E[E^2]<=p/2. For fixed g=sum_j c_j Y_j, sum |c_j|<=1, define g_T=sum_j c_j min(Y_j,T), R=sum_j |c_j|(Y_j-T)_+. Then |g-g_T|<=R, |g_T|<=T, E R<=p/2, E R^2<=p/2 by convexity. In each of two replicas let A=E_1+E_2, B=R_1+R_2. E A,E B<=p and E AB,E B^2<=2p by Cauchy-Schwarz. With Z=delta Y delta g-(delta g)^2/2 and Z_T the same expression with both inputs clipped, the cross term error is bounded by A(2T+B)+2TB; the square term error by B(4T+B)/2. Consequently E|Z-Z_T| <= (6T+3)p.

Since 0<=Y_T<=T and g_T has range width at most T (even for signed coefficients), |delta Y_T|,|delta g_T|<=T. Completing the square gives -3T^2/2<=Z_T<=T^2/2.

## Keep exact linear conditional integration

Let C be the conditioning sigma-field for the two replicas in PR226. Its raw analytic integrator computes B=E[Z|C], with the complete shell variance penalty. Clip B, not the input link functions, to I=[-3T^2/2,T^2/2], and call this B_T. E[Z_T|C] lies in I, so projection to I yields |B-B_T|<=|B-E[Z_T|C]|. Conditional Jensen proves E|B-B_T|<=(6T+3)p. This preserves the analytic linear-link integrations, and requires only clipping their final scalar interval. It does not identify B_T with the conditional expectation of the clipped integrand.

If an approximate joint complement distribution is within total variation delta of the true distribution (TV defined as supremum event discrepancy), the expectation of B_T changes by at most 2T^2 delta. Thus for a certified lower enclosure L of its approximate expectation (including numerical or statistical uncertainty), E Z >= L-2T^2 delta-(6T+3)p. A sufficient scaled source acceptance criterion from CIPC192 is this lower bound >= kappa*37637/4 for the scalar plaquette. This remains conditional on the inherited rarity and source variance theorem. It is sufficient, not necessary. The joint TV budget can be bounded by outer marginal error plus two conditional interior kernel errors (uniform over exterior, or averaged with appropriate exact marginal); conditional independence of the replica draws is still essential. No such useful production-scale TV guarantee has been established.

## Executed integer controls and budgets

T=128,160,192 give tail bounds strictly below 2^-80, 2^-171, 2^-261 respectively, using exp(7/10)>2 and integer bit bounds. Bounded estimator range widths 32768,51200,73728 respectively. At T=128, TV<=2^-30 would give error <=2^-15. This is a hypothetical requirement, not achieved mixing accuracy.

Exact abstract five-atom correlated-law tests: 900 paired atom checks, 144 conditional group clipping controls, signed witness coefficients, first/second overshoot moments and extremal two-point TV range controls. These verify algebra, not the original Gibbs law. Conservative one-sided Hoeffding at T=128 and failure probability <=2^-40 needs 21,474,836,480 independent draws for error 1, or 5,497,558,138,880 for error 1/16; these are sufficient theoretical budgets using exp(1)>2, not runtime measurements or lower bounds on required samples. Variance-sensitive bounds or deterministic integration are preferable. No iid draws claimed.

Local integer Python source SHA256 63b97cdc190d9669dacb7a064c460f6f8a7f3bc8cd2da232ea69168c2039f3ce; receipt SHA256 9d7639cd680e6a7c23190544387bcb3e516a7f18989c206612d5f5f5d2d7756a. Hosted replay pending. No native Rust port yet; no physical gap, uniform Gibbs contraction or independent D3Q replay promotion.
