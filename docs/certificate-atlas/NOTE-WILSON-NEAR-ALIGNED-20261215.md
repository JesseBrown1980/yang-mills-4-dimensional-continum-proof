# Near-aligned production Wilson pair: scaled-observable enclosures
2026-12-15. Inherits PR228 original geometry and conditional action, PR223 radial Haar identity, and PR230 angular reduction. The exact angular formula is used with its continuous aligned limit, not the fixed noncollinear saddle enclosure. Local integer-rational Python executed; source-linked hosted geometry and independent mathematical review pending.

## Original pair and near-aligned family

Let a=5 e0 and b=p e0+q e1, obtained by keeping four of five external staples of the second link at identity and rotating the remaining exclusive fixed link by a rational unit quaternion. Let beta=N^2, r=m/(2N), c=(1-r^2)/(1+r^2), s=2r/(1+r^2), p=4+c, q=s (its sign does not matter). Then a.a=25, b.b=17+8c, a.b=20+5c. Use m=0,1,2,4,8 and N=3^6,3^12. This approaches alignment on the beta^(-1/2) scale; it is not the set of all equilibrium complements. The hosted workflow verifies the existence of the exclusive fixed link from the original ordered 480 plaquettes and the invariant identities. The flat case is compared with PR228's independently derived shared-deficit enclosure.

## Exact radial reference, including q=0

Put t=a.v/5, z=beta(1-t), h0=6, h=sqrt(36-10 z/beta), x=10z/(36 beta), d=N q, lambda=p+5/6, theta=d^2/(2 lambda). After integrating the first link and S2 angular direction, the positive density of z on [0,2 beta], with constants independent of z removed, is
  z^(1/2) exp(-lambda z) A(z) sinh(s_z)/s_z,
  A(z)=sqrt(1-z/(2 beta)) (1-x)^(-3/4) J0(beta h)
       exp[-6 beta (1-sqrt(1-x)-x/2)],
  s_z=d sqrt(2z(1-z/(2 beta))).
The sinh quotient is one at zero. This is the exact Haar marginal; no replacement of the Wilson law by a Gaussian is asserted.

Use the reference weight on the whole half line z^(1/2) exp(-lambda z) sinh(d sqrt(2z))/(d sqrt(2z)). Expanding the positive sinh series and integrating each term gives a normalized mixture: n has Poisson law of mean theta, and conditional z is Gamma(n+3/2, rate lambda). Indeed Gamma(n+3/2)/Gamma(3/2)=(2n+1)!/(4^n n!), so the integrated weights are theta^n/n!. The common exponential exp(theta) cancels. Let H_j=E_ref z^j, K_j=E_ref[n z^j]. Both are finite rational polynomials in theta and lambda^(-1); K_j=theta E_ref[(n+5/2)_j]/lambda^j by Poisson shift. The integer replay computes raw Poisson moments by the binomial recurrence and gamma rising-factor polynomials, including theta=0. No exponential is evaluated.

## Full-domain error

For z<=512 and beta>=2048, x<=z/(2 beta)<=1/8, h>=3. From PR223 and PR228, the three factors in A that are <=1 have respective deficits <=z/(2 beta), 1/(4 beta), 3z^2/(4 beta). Here J0(k)>=1-3/(4k), and the concavity remainder 1-sqrt(1-x)-x/2<=x^2/2 gives the last bound. The remaining factor lies between 1 and 1+4z/beta. In each positive sinh term the angular ratio is (1-z/(2 beta))^n between 1-nz/(2 beta) and 1. Combining the product lower bound for factors in [0,1] with the nonnegative terms gives a reference-normalized raw moment lower bound
  H_j-H_(j+1)/(2 beta)-H_j/(4 beta)-3H_(j+2)/(4 beta)-K_(j+1)/(2 beta)-T_j.
The upper bound is H_j+4H_(j+1)/beta+72 beta^2 T_j. Here T_j bounds the reference tail beyond 512. To see this, tilt by exp(lambda z/2), whose reference normalizer ratio is 2^(3/2) exp(theta), with rate lambda/2 and Poisson mean 2theta. Therefore
  T_j <= 4*3^ceil(theta) H_j(lambda/2,2theta) 2^(-floor(256 lambda)),
using exp(1)<3 and exp(1)>2. The global exact density relative to the reference is at most 72 beta^2: use F(beta h)<=exp(beta h), h<=6-5z/(6 beta), the smaller sinh quotient, and the reciprocal leading radial normalization at beta h0 bounded by 2(6 beta)^2. Outside the physical interval density is zero. Thus no unbounded Taylor extrapolation is made. Denote these raw bounds by l_j,u_j; the positive normalized E[z] lies in [l_1/u_0,u_1/l_0].

## Direct observable enclosure, avoiding cancellation

For L=(5t+1)/h, the conditional shared Wilson mean is L F'(beta h)/F(beta h). The exact identity 1-L=25(1-t^2)/(h(h+5t+1)) avoids subtracting two nearly equal Wilson means. The scaled conditional observable Y(t)=beta(1-L F'/F)/2 satisfies on z<=512
  |Y(t)-(25 z/72+1/8)| <= (4z^2+z+1)/beta.
Proof: h>=6(1-z/(2 beta)), h+5t+1>=12(1-z/beta), so the geometric term beta(1-L)/2 is between (25/72)z(1-z/(2 beta)) and (25/72)z(1+8z/beta). On this interval 0<=L<=1 and L>=1-3z/beta. With k=beta h, the radial mean E[z_rad] is between 3/2-15/(8k) and 3/2+3/k (J1 lower from sqrt truncated factor >=1-y, J0>=1-3/(4k)). The radial contribution L E[z_rad]/(2h) is within (z+1)/beta of 1/8: bound 1/h between 1/6 and (1+2z/beta)/6, use k>=3 beta and L bounds. Combining both errors proves the stated pointwise estimate. On the physical exterior both Y and the affine approximation are bounded in absolute value by beta, so their difference is bounded by 2 beta. Consequently a rigorous normalized error around the affine expression is
  E_err <= ((4u_2+u_1+u_0)/beta+2 beta*72 beta^2 T_0)/l_0.
The final interval is [1/8+(25/72)l_1/u_0-E_err, 1/8+(25/72)u_1/l_0+E_err]. This controls the scaled expectation itself, not merely a small conditional tail.

## Executed integer arithmetic

Ten exact local cases at beta=531441 and 282429536481, five at production. All intervals strictly ordered in m for these test values; all contain the leading reference affine mean. At production the outward enclosures of Y in units 10^-9 and certified ceiling of interval width in units 10^-12 are:
- m=0: [214285714,214285715], width <=14.
- m=1: [219387755,219387756], width <=14.
- m=2: [234693877,234693878], width <=16.
- m=4: [295918367,295918368], width <=26.
- m=8: [540816326,540816327], width <=104.
Maximum width <=104/10^12. The outward printed endpoints have coarser resolution than the internally certified widths. At m=0 the leading reference mean is 3/14, consistent with PR228. This is one family of fixed complements, not an equilibrium sample, a uniform background bound or a positive physical shell witness.

Local source SHA256 ff9226ae6db00794980998a79f7139b13031b1ed8146845424d32a6c13110c08; receipt SHA256 7bcdf534480ae0717ef5a9db7bcbb06c2e8312bcd5019a240fad331e61bf3b50. Git blob matched the locally executed source. Native Rust port, independent review, extension to general bounded scaled transverse fields and the actual Gibbs complement expectation remain open. No promotion of proof nodes, uniform coercivity or continuum mass gap.
