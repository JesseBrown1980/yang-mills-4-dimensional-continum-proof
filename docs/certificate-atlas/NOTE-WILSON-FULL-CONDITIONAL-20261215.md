# Full-concentration SU(2) conditional tensors and independent-pair control

2026-12-15. Inherits [radial reflection and CRT](NOTE-WILSON-RADIAL-REFLECTION-20261215.md), the original CIPC190 transverse covariance and [CIPC194 source-link integration](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/3f3482539fd59be5b1c4abe740ebaa0e941528d6/docs/certificate-atlas/NOTE-CIPC194-SOURCE-LINK-INTEGRATION-20261214.md). PR #224 documenting the complete corrected D3Q candidate census has merged after 19/19 workflows. This note provides a full-concentration local input, not an equilibrium measurement.

## Low and high concentration

Use the exact original conditional law dmu_k proportional to exp(kt)dHaar, t=u dot h, h the unit staple direction, k=beta ||H||. When H=0 take any fixed frame and k=0. For 0<=k<=64 let A_r(k)=E_Haar[t^r exp(kt)], r=0..4. For even s, E_Haar t^s=(s-1)!!/[2^(s/2)(s/2+1)!], and for odd s the moment is zero. Every nonzero Taylor summand in A_r is nonnegative. Sum n=0..256, with remainder between zero and k^257/[257!(1-k/258)] (geometric domination using |t|<=1). Divide by A_0 with positive interval denominator. At zero concentration this is exact. All A_r are nondecreasing for k>=0, so interval endpoints enclose numerator and denominator.

For k>=64 inherit the degree-six radial Q_j +/- E_j result. The J_j are nonnegative and nondecreasing in k, by pointwise monotonicity of the truncated square-root factor. Enclose J_j on rational k endpoints and normalize, then t=1-z/k gives t^r by the binomial theorem. At the regime boundary both certified methods apply; if an interval straddles 64, split it and take the interval hull. That split is a mathematical prescription, not yet an automated dispatcher.

## Complete local tensor and source

In the staple frame u=(t,sqrt(1-t^2)n), n uniform on S^2 independent of t. Any monomial with an odd transverse exponent integrates to zero. For even transverse exponents a,b,c, let d=(a+b+c)/2. The exact angular factor is (a-1)!!(b-1)!!(c-1)!!/(2d+1)!!, with (-1)!!=1. Multiply it by sum_(j=0)^d (-1)^j binom(d,j) E[t^(r+2j)]. This covers all 70 monomials of total degree <=4, including constants. Trace relations follow from ||u||^2=1. This is an adapted-frame tensor, not a global coordinate field.

For the original one-link Wilson source W=c dot u, ||c||=1, rotational invariance around h reduces it to W=a t+b u_1 with a=c dot h, b=sqrt(1-a^2). The binomial expansion yields all source moments through fourth order. Code currently accepts rational a,b; for general original rational link/staple data, outward interval alignment and multiplication or a rotation-free tensor transform remain to be implemented. Source concentrations are test values, not inferred equilibrium staples.

## Independent paired conditional sources

For independent conditional draws W_1,W_2 with fixed respective complements, E[(W_1-W_2)^r]=sum_j (-1)^j binom(r,j) E[W_1^(r-j)] E[W_2^j]. In particular Var(delta W)=v1+v2; the fourth central moment is mu4_1+mu4_2+6v1v2. The scaled source Y=beta(1-W)/2 changes the r-th difference moment by (-beta/2)^r. For the CIPC191/194 paired dual Z=delta Y delta g-(delta g)^2/2 with fixed shell witness difference delta g, its conditional mean is delta g times E delta Y minus (delta g)^2/2, conditional variance (delta g)^2 (beta/2)^2(v1+v2), and fourth central moment (delta g)^4 (beta/2)^4 (mu4_1+mu4_2+6v1v2). This supplies local error/moment control once the actual common exterior and independent interiors are obtained; it does not supply them.

## Reflection guard

A reflected copy has the right single-draw law but is dependent on its original. At k=0, for any unit source direction the independent pair has E[(W_1-W_2)^2]=1/2 and fourth difference 5/8. For same-draw reflection, longitudinal difference is identically zero; pure transverse squared difference has expectation one. Thus replacing an independent replica by its reflected copy changes the dual's pairing law. Reflection may instead be used as antithetic averaging within each independent draw, preserving the expectation and eliminating the odd transverse part.

## Executed arithmetic

[Verifier](../../tests/wilson_full_conditional.py) and [hosted workflow](../../.github/workflows/wilson-full-conditional.yml). Local exact integer Python, source SHA256 91e40df4a05ad0b1c72e14019be5e8aa7ccdcc6b2d9b76e370b2563ab97da607; receipt SHA256 496c2c1cf48c04edf18a9c953b336a56610e793809d18a1867e5d02589954cc1. At k=0,1,8,32,64,1024,9^12,6*9^12: 560 tensor evaluations, 120 trace consistency controls, 70 low/high enclosure overlap controls, 24 same-law paired source controls using three rational directions, seven cross-concentration fixed-complement model controls of variance and fourth central moment. Constructed staple H=(28,4,0,0)/5, norm sqrt(32), tested with rational 160-bit square-root endpoints; this is a norm-interval consistency check, not a reconstructed equilibrium field. All local controls passed. These interval overlap checks are consistency checks, not independent evaluations of the physical Gibbs ensemble. Native Rust 1.81 and hosted replay pending.

## Next gate

Feed actual original CIPC170/194 source alignment intervals into the new tensor evaluator and compare prior source mean/variance enclosures; then obtain the outer Gibbs law and two independent conditional interiors (or deterministic certified integration). CIPC170 is a negative equilibrium control, not an equilibrium sample. No proof-node promotion, shell contraction, global mixing, uniform transfer or continuum gap claim.
