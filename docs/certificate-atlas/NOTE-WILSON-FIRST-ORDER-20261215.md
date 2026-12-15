# First-order corrected Wilson conditional mean
2026-12-15. Inherits PR232 continuous invariant boxes and conditional rarity bridge, and merged PR233 centered reference moments (20/20 hosted PASS, merge 01f791dbf28f71192ac320ab12eb982d2eb174c5). New exact local Python integer-pair replay. No equilibrium expectation or continuum promotion.

## Explicit first-order terms

Use the exact PR232 joint reference law nu: n is Poisson(theta), z given n is Gamma(n+3/2,lambda). Write S=alpha+1, A=alpha/S, b=2alpha/S^2, w=z/beta, x=bw, h=S sqrt(1-x), lambda=p+A, theta=D/(2lambda). On the inherited boxes 3<=S<=6, 0<=A<=1, 0<=b<=1/2. Use the same cuts 512 and 16384, w<=1/4 on the central domain. The exact density correction f is the product of sqrt(1-w/2), (1-x)^(-3/4), J0(beta h), exp[-beta S(1-sqrt(1-x)-x/2)], and (1-w/2)^n. Its first-order correction is
 F1=(-1/4+3b/4)z-3/(8S)-Sb^2 z^2/8-nz/2.
The conditional scaled observable Y(t)=beta(1-L F'/F)/2, L=(1-Aw)/sqrt(1-x), has first-order expansion
 Y(t)=c z+d+Y1/beta+remainder,
 c=A^2/2, d=3/(4S),
 Y1=(Ab/4-3b^2/16)z^2+3(b-A)z/(4S)-3/(16S^2).
The first-order corrected center for the exact expectation is
 C=d+c H1+[c Cov_nu(z,F1)+E_nu Y1]/beta,
 H1=E_nu z. Every term is a finite rational mixed Poisson-gamma moment at the actual invariants.

## Remainder control on the full physical domain

Use P=1/2+9z/2+3z^2/4+nz/2 from PR233. On z<=cut, |F1|<=P and |f-1|<=P/beta. Define Q=P^2+4z^2+2z+2+z^3+z^4+n^2 z^2. Then |f-1-F1/beta|<=Q/beta^2 there. To verify: expand the five factors individually to first order. For sqrt the remainder is bounded by z^2/beta^2; for the inverse fractional power the binomial coefficients are <=1 and the geometric tail gives <=2z^2/beta^2. For J0 use the degree-one radial enclosure, remainder <=15/(16 k^2), k=beta h, plus reciprocal replacement by 1/(beta S), bounded together by (2+2z)/beta^2. For the exponential write the nonnegative exponent magnitude d0=beta S(1-sqrt(1-x)-x/2). The sqrt series beyond degree two contributes <=z^3/beta^2 and 0<=exp(-d0)-1+d0<=d0^2/2<=z^4/beta^2. The integer angular power Taylor remainder is <=n(n-1)w^2/8 for n>=2, zero for n=0,1. In multiplying factors, all partial products are <=2 (only the inverse fractional power exceeds one). Telescoping the difference of the product from 1 plus the sum of deviations bounds the cross terms by twice the sum over distinct unordered pairs of absolute deviations, <=P^2/beta^2. Summing gives Q.

For the observable, expand (1-x)^(-1/2) through degree two; binomial coefficients <=1 give a remainder <=x^3/(1-x). Multiplication by 1-Aw gives the stated geometric first-order correction with error <=z^3/beta^2. For the radial mean R(k)=J1(k)/J0(k), the degree-one enclosure and J0>=1-3/(4k) yield |R(k)-(3/2-3/(8k))|<=16/k^2 for k>=2. In L R(k)/(2h), expand L/h=(1-Aw)/(S(1-x)) through degree one, with remainder <=w^2/S. Also |L/h^2-1/S^2|<=4w/S^2 by the binomial expansion or derivative bound on x<=1/8. With h>=S(1-w/2)>=21/8, combine the geometric and radial remainder bounds to obtain
 |Y-(c z+d+Y1/beta)|<=2(z^3+z^2+z+1)/beta^2.
On the physical tail z<=2beta the difference is <=8beta since 0<=Y<=beta, c<=1/2, d<=1/4 and |Y1|<=B=z^2+z+1.

## Integrated error budget

Let T_j=2^(-512) E_tilt z^j bound reference tails, where tilt has lambda/2,2theta; the same bound works for every nonnegative mixed polynomial in z,n. Let M=72beta^2, p0=E P/beta+(M+1)T0, l=1-p0>0. Globally f<=M, including zero beyond 2beta. Set
 N2=E P^2/beta^2+(M+1)^2 T0,
 R2=E Q^2/beta^4+2(M+1)^2 T0+2 E_tilt P^2/(2^512 beta^2).
These bound E(f-1)^2 and E(f-1-F1/beta)^2 respectively. The centered identity from PR233 gives the error after subtracting Cov(z,F1)/beta from the shift in z:
 Zerr <= [sqrt(Var(z) R2)+sqrt(Var(z) E P^2) p0/beta]/l.
The second term accounts for dividing by E f rather than one. For the observable correction |E_mu Y1-E_nu Y1|/beta<=sqrt(E B^2 N2)/(beta l). Finally use U_j=H_j+4H_(j+1)/beta+M T_j to integrate the pointwise observable remainder, bounded by [2 sum_{j=0..3} U_j/beta^2+8beta M T0]/l. The final radius is one-half Zerr plus these last two terms. All envelope polynomials are nondecreasing in theta and inverse lambda; use the same two continuous worst corners from PR232. Square roots rounded upward at scale 2^100 and checked. This bounds the original interacting conditional expectation, not a simulation or a point-grid extrapolation.

## Executed integer replay

At beta=282429536481, narrow uniform width <=870/10^21, wide uniform width <=698210113/10^15, 33 additional invariant parameter controls. Flat corrected center rounded upward in units 10^-18 is 214285714285644608; its width <=184/10^24 (this is a bound from the analytic remainder, not independent high-precision quadrature). Local source and receipt hashes eaa8f46d165e5114b1d02ba0f6bdd99d6912b564d7e01cf842eaab1394deb004 and e818b1167425056c0c272eb4e018a830213875af50f7641560eaf84c5f123d40. Git source blob checked against the actually executed file. Hosted and independent mathematical review pending.

The inherited CB-ORIENT-dependent wide-box complement probability <2^-86 and mean omission <2^-47 are unchanged. Actual equilibrium complement expectation, paired source-shell covariance, independent frozen Hessian replay, multiscale contraction and continuum remain OPEN. This result narrows conditional means only; it is not a positive overlap certificate. Native Rust port not performed.
