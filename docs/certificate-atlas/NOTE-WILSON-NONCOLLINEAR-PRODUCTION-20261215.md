# Production-coupling noncollinear Wilson pair: certified one-dimensional marginal
2026-12-15. Inherits merged PR228 original two-link conditional action and rational complements, PR223 radial Haar bounds, and merged PR229/finite PR367 atlas acceptance. Local integer rational Python replay completed. Hosted source geometry replay pending.

## Exact marginal
For action beta(a.u+b.v+u.v) on two unit quaternions let A=||a||^2, B=||b||^2, C=a.b, alpha=sqrt(A)>1, p=C/alpha, q=sqrt(B-p^2)>0. Resolve b along a and a perpendicular direction. With t=a.v/alpha and h(t)=sqrt(A+1+2 alpha t), first integrate u exactly using F(k)=integral exp(k x) dHaar(x). Conditional on t, the next coordinate is uniform on [-sqrt(1-t^2),sqrt(1-t^2)] by the S2 angular law. Its exponential integral is sinh(s)/s with s=beta q sqrt(1-t^2). The S3 scalar density sqrt(1-t^2) cancels that denominator up to a constant. Hence the exact positive marginal density on [-1,1] is proportional to
  D(t)=exp(beta p t) F(beta h(t)) sinh(beta q sqrt(1-t^2)).
This reduces even the general noncollinear two-plane disk integral to one dimension (q>0); the aligned q=0 case has a separate limit. The conditional shared Wilson mean is L(t) F'(beta h)/F(beta h), L(t)=(alpha t+1)/h(t).

## Certified concentration instead of unresolved large exponent quadrature
Define g(t)=p t+h(t)+q sqrt(1-t^2). It is strictly concave on (-1,1):
  g'=p+alpha/h-q t/sqrt(1-t^2),
  -g''=alpha^2/h^3+q/(1-t^2)^(3/2).
The replay uses integer square-root bounds at denominator 2^120 and 52 derivative-sign bisections to bracket the unique maximum t*. On the tested cases q>=1/2 and t* lies in [19/20,999/1000]. On t>=19/20, -g''>=12, since 1-t^2<1/9. For r=1/65536 the full complement outside [l-r,u+r], where [l,u] brackets t*, obeys g<=g(t*)-6r^2 (extend the left bound by monotonicity to the endpoint). This is an all-domain bound, not a Gaussian approximation.

Globally D<=exp(beta g) using F(k)<=exp(k) and sinh(s)<=exp(s). On a central interval of half-width w=1/(1024 beta) about the bracket midpoint, |g'|<256 and beta*256*(w+(u-l)/2)<1. The checks place the interval inside [19/20,999/1000] with s>=1 and beta h>=2. The accepted radial formula and sqrt(1-x)>=1-x give J0(k)>=1-3/(4k); F(k)>=exp(k)/(4k^2) there. Also sinh(s)>=exp(s)/4 and h<=6. Thus the integrated central density is at least 2w exp(beta g(t*))/(3*16*(6 beta)^2), using exp(1)<3. Dividing the full exterior upper integral by this lower bound gives
  P(t outside bracket-expanded interval) <= 1024*3*16*36*beta^3 exp(-6 beta r^2).
At beta=9^12 the integer exponent and bit-length calculation bounds this by 2^-259. This is a probability tail of the fixed-complement conditional marginal, NOT the error of the final expectation or the equilibrium rarity of a background.

Moreover E[1-t_radial]<=3/k for k>=2 by J1<=3/2 and J0>=1-3/(4k). Since alpha-1>1 in these fixtures, 1-3/beta<=F'/F<=1 throughout. L is increasing (L'=alpha^2(alpha+t)/h^3>0); on the bracket-expanded interval it is positive. Use its endpoint enclosures, multiply the lower by 1-3/beta, and allow 2 times the tail on either side since |W|<=1. These are conservative expectation bounds with no numerical exponent evaluation. The observed width is controlled by the finite neighborhood, not 259-bit precision.

## Actual fixed-complement replay
Three noncollinear invariant triples (A,B,C) from PR228: (25,109/5,23), swapped, and (109/5,109/5,529/25). Local tests use these exact triples; hosted workflow imports the original plaquette geometry and PR228 cases and requires byte-identical receipt. All three pass at beta=282429536481. Saddle bracket width <10^-12. Swapped W enclosures overlap. Outward W bounds in units 10^-9 and Y=beta(1-W)/2 bounds in integer units:
- one rotated fixed link, case (0,1): W [992575458,992596709]/10^9; Y [1045454105,1048454841].
- swapped case (1,0): W [992575703,992596464]/10^9; Y [1045488692,1048420254].
- two rotated fixed links, case (1,1): W [985523867,985544684]/10^9; Y [2041304238,2044243733].
These large scaled deficits are legitimate conditional predictions on deliberately chosen nonflat fixed complements, not draws from the physical Gibbs exterior. They do not demonstrate a positive shell witness. The local code does not evaluate arbitrary q near zero, saddles elsewhere, or the full complement distribution.

Source SHA256 cfea17f8333e02de627b4ea4ae976911b4a61686b03052f16f13c83cb44be284; receipt SHA256 15f849156107c30c2c6323fb1339d77bec014021f3a006d174ba48cf94b6b9e5. Native Rust, independent review, general near-aligned production integration with useful scaled-error precision, actual Gibbs expectation, uniform coercivity and physical shell contraction remain OPEN. No proof-node promotion.
