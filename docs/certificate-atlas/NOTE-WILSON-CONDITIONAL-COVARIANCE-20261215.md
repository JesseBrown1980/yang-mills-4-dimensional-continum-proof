# Original Wilson pair conditional covariance block — December 15, 2026

Inherits merged PR232/233 (continuous boxes and centered density correction), and merged PR234 (20/20 hosted PASS, merge 940ebb59bc53f0c34dc4fd436665b49b3fda2864). The present covariance enclosures use the more conservative zeroth-order pointwise observable remainder of PR232, not the first-order corrected mean error from PR234. Integer Python executed locally; hosted replay pending. No new continuum proof node.

## Exact conditional second moments

The original adjacent-link action is beta(a.u+b.v+u.v) after the PR228 Haar-preserving frame change. Define Y=beta(1-u.v)/2 and X=beta(5-b.v)/2, the sum of the five exclusive v-plaquette deficits. Let alpha=||a||, S=alpha+1, A=alpha/S, b0=2alpha/S^2, t=a.v/alpha, z=beta(1-t), w=z/beta, h=S sqrt(1-b0 w), k=beta h, L=(1-Aw)/sqrt(1-b0w). For fixed v the conditional mean m(z) of Y is given in PR232. Let T=k(1-r) where r is the radial coordinate along a+v. Conditional variance is exactly

 V_cond(z)=L^2 Var(T)/(4h^2)+beta^2(1-L^2)[2 E T/k-E T^2/k^2]/12.

The spherical transverse covariance is isotropic, not independent of the radial variable. For k>=2 the inherited radial bounds J0>=1-3/(4k), J_j<=g_j and J_j>=g_j-g_(j+1)/(2k), g_j=(3/2)_j, imply |E T-3/2|<=3/k, |E T^2-15/4|<=7/k, E T^2<=6, and |Var(T)-3/2|<=20/k. In particular the transverse coordinate variance differs from 1/k by at most 4/k^2.

On z<=cut, w<=1/4, 3<=S<=6, h>=7S/8, and R=1-L^2=A^2(2w-w^2)/(1-b0w). Then R<=3w, |R-2A^2w|<=3w^2, |L^2/h^2-1/S^2|<=4w/S^2, and 0<=1/h-1/S<=w/S. Applying these bounds to the exact conditional variance gives

 V0(z)=3/(8 S^2)+A^2 z/(2S),
 |V_cond-V0| <= (2z^2+3z+2)/beta.

For instance the radial variance contribution error is <=(z+1)/beta using h>=21/8; the leading transverse term error is <=z^2/beta and the transverse radial-moment correction <=z/beta. The stated polynomial is conservative. Retain m0(z)=c z+d, c=A^2/2, d=3/(4S), and PR232 |m-m0|<=(4z^2+z+1)/beta. The physical exterior uses |m-m0|<=2beta and |V_cond-V0|<=4beta^2.

By total variance Var(Y)=E_mu V_cond+Var_mu m. With e=m-m0 this is compared to the reference center V_Y=c^2 Var_nu z+E_nu V0. The covariance with the alignment coordinate is Cov(Y,z)=Cov_mu(m,z). This alignment coordinate is an auxiliary observable, not an additional original plaquette.

## Exclusive aggregate angular covariance

Write p=a.b/alpha, q^2=||b||^2-p^2. Given t, the perpendicular angular coordinate x is uniform on [-1,1] tilted by exp(s x), s=beta q sqrt(1-t^2). The generating integral H(s)=sinh(s)/s has positive series terms s^(2n)/(2n+1)!. Its index n has exactly the conditional distribution of the augmented PR232 index at fixed z under the corrected law mu. Derivatives of H imply E[s x|z]=2 E_mu[n|z], E[s^2 x^2|z]=E_mu[4n^2-2n|z], also at s=0 by continuity. These are moment identities, not a replacement of the angular random variable by n.

Since X=beta(5-p)/2+p z/2-s x/2 and m(z) depends only on z, with K=p z/2-n one obtains the exact identities

 Cov(Y,X)=Cov_mu(m(z),K),
 Var(X)=Var_mu(K)-E_mu n/2.

The negative angular variance correction is essential. It is not a claim that K has the physical law of X. The leading reference centers are

 C_YX=c[(p/2)V-theta/lambda],
 V_X=(p^2/4)V+theta/2-p theta/lambda,

where V=Var_nu z=(3/2+2theta)/lambda^2, Cov_nu(z,n)=theta/lambda, Var_nu n=theta. All reference polynomials use actual invariants. Swapping the links supplies the analogous block for the five exclusive u-plaquettes, on a domain satisfying the swapped hypotheses; it does not yet provide Cov(X_u,X_v).

## Full-domain bounds and exact arithmetic

Let l>0 bound E_nu f below, N2 bound E_nu[(f-1)^2], and dz=sqrt(V N2)/l as in PR233. For the corrected variance of z, use the centered quadratic: the fourth cumulant is k4=6(3/2+4theta)/lambda^4, so Var_nu[(z-H1)^2]=k4+2V^2. The error dv=sqrt((k4+2V^2) N2)/l+dz^2 accounts for the shift of mean. For n, dn=sqrt(theta N2)/l, dnvar=sqrt((theta+2theta^2) N2)/l+dn^2. The mixed covariance error dzn<=sqrt(sqrt((k4+3V^2)(theta+3theta^2))N2)/l+dz dn follows by Cauchy-Schwarz applied to the centered product and subtracting the mean shifts. These are errors for the corrected auxiliary law, not for the unknown Gibbs exterior.

Let U_j bound the unnormalized z moments above, M=72beta^2 and T0 the inherited tail. Then e2=[(16U4+8U3+9U2+2U1+U0)/beta^2+4beta^2 M T0]/l bounds E_mu e^2. Let ve=[(2U2+3U1+2U0)/beta+4beta^2 M T0]/l bound E_mu|V_cond-V0|. Write vu=V+dv, kup=(25/2)vu+2(theta+dnvar), a conservative upper bound for Var_mu K. The code evaluates symmetric error radii:

 E_Y=dv/4+sqrt(vu e2)+e2+dz/6+ve;
 E_zY=dv/2+sqrt(vu e2);
 E_YX=((5/2)dv+dzn)/2+sqrt(kup e2);
 E_X=(25/4)dv+dnvar+5dzn+dn/2.

All envelopes are monotone nonnegative in theta and inverse lambda, with positive l at the inherited worst corners. They therefore apply on the same continuous narrow and wide boxes of PR232. Positive semidefiniteness of the true covariance follows from its probabilistic definition, not from every possible combination of interval endpoints. The replay checks reference block PSD for the 33 invariant points.

## Exact local replay, scope and next gate

At beta=282429536481 the uniform narrow widths for Var(Y), Cov(Y,z), Cov(Y,X), Var(X) respectively are bounded by [3662,3816,17120,71731]/10^12. Wide widths respectively [57973465080,108548751747,718572924667,7935849439479]/10^12. At the exactly flat complement the outward intervals for Var(Y), Cov(Y,X), Var(X) respectively are [30612244885,30612244911], [38265306116,38265306129], [275510204076,275510204087], all divided by 10^12. The flat leading centers are 3/98, 15/392, 27/98. These are local fixed-complement results, including a strictly positive local covariance; the wide intervals can be too loose to certify a useful positive physical overlap. The two-observable block is not the 24-plaquette shell bank.

33 exact invariant controls, checked reference cumulants, PSD and exact rational outward square roots. Local source SHA256 3dd88f923bdd22802a445b9694d5d36faae464c637cf946473b59fd6e92571fa; receipt SHA256 e4f9119f15db6d9b0634fe9fb4f0fa0bf58be65f6e92c325cac21b9cf9db4666. Git source blob a76a3bfb051dc0768831f571f244b167442c5fb1 verified against executed local source. Hosted acceptance checks original WC01 geometry. No new Rust implementation or independent analytic review. Inherited CB-ORIENT domain rarity probability remains conditional; its previous mean omission budget does not apply unchanged to unbounded second moments. Need separate second-moment/paired-observable tail and complement-marginal control, first-order covariance correction, full exclusive/source-shell bank, physical contraction and multiscale excited-space transfer. Independent frozen Hessian replay and continuum remain OPEN.
