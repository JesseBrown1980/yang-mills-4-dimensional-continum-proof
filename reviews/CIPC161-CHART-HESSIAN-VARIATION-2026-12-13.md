# CIPC161 — quantitative chart-Hessian variation, and a local signed refinement interface

Status: analytic candidate, conditional on CIPC155 (Q=685/81), D3M (raw crossing inverse kappa=2592/2303), CIPC157 (fixture residual) and the CIPC158 chart. CIPC158 remains under review. This is not a stationary-point or continuum certificate.

## 1. Uniform chart derivatives

Use the exact CIPC158 chart on the Euclidean tree-zero, zero-crossing-mean space. For ||z||_2 <= 1/100, the tentative link is U_l e(z_l), where e(z)=(1-|z|^2/4,z)/(1+|z|^2/4). The exact face correction is v_f=(1,x_f)/sqrt(1+|x_f|^2), x_f=-A_f^{-1} b_f. The chart bounds give ||A_f^{-1}|| < 6/5 and |x_f| <= 9/250 < 1/25. These bounds hold throughout the analytic ball; the smaller ball of radius 1/1000000 stays inside the original curvature domain.

Fix a unit Euclidean direction u. Write a_l=|u_l| and m_j(f)=E_f (sum_occ a_l)^j, using the original probability weights over the 10473 connector pairs per face. Occurrences are counted with multiplicity, including inverse links. The path incidence proof in CIPC155 gives sum_f m_2(f) <= Q < 9; m_1^2 <= m_2, m_1 m_2 <= m_3, m_1^3 <= m_3 by moment inequalities. Every path has length <=11, so sum m_3 <= 11 Q <99.

The stereographic e map has directional derivative norms bounded by a_l, 2 a_l^2, 6 a_l^3 through order three. The first bound is the conformal speed |u|/(1+|z|^2/4); for the others differentiate e=2(1,z/2)/(1+|z|^2/4)-1. With d=1+|z|^2/4, |d'|<=a/200, |d''|=a^2/2, d'''=0, and |(1,z/2)|=sqrt(d), direct differentiation gives the claimed bounds. The same upper bounds hold for mixed derivatives with the product of the individual direction norms, by the identical dot-product estimates. Quaternion multiplication by a unit quaternion and conjugation are isometries.

Product differentiation and averaging give ||b_f^(j)||, ||A_f^(j)|| <= j! m_j for j=1,2,3; in A the inserted imaginary test quaternion is fixed and of norm one. Differentiating A x=-b once, twice and three times gives the bounds

    |x'| <= (5/4)m1,
    |x''| <= 6 m2,
    |x'''| <= 39 m3.

For example the third bound follows from (6/5)[6(1+9/250)+6(5/4)+3*6]<39. For v(x)=(1,x)/sqrt(1+|x|^2), its first three derivative operator norms on |x|<=1/25 are bounded by 1,2,4. The first follows from orthogonal projection in the derivative of normalization; the others follow by differentiating (1+|x|^2)^(-1/2). Specifically the second is at most 1+3/625+2/25<2; the third at most 3(1+3/625)+9/25+15/15625<4. Thus

    |v'| <= (5/4)m1,
    |v''| <= 10 m2,
    |v'''| <= 92 m3.

These are absolute norm envelopes, not cancellation estimates.

## 2. Volume-independent Hessian Lipschitz bound

On internal links set m_j=0; on the 27 crossing links of face f use its m_j. Product differentiation of U_l e(z_l) v_f gives link envelopes

    A_l = a_l + (5/4)m1,
    B_l = 2 a_l^2 + (5/2) a_l m1 + 10 m2,
    C_l = 6 a_l^3 + (15/2) a_l^2 m1 + 30 a_l m2 + 92 m3.

Because the crossing sets partition their links and have size 27, Cauchy-Schwarz yields
    max A_l < 5, ||A||_2 < 21,
    sum B_l <= 2472,
    sum C_l <= 247355.
For B use sum_cross a_l m1 <16. For C use max m1 <3, sum a_l^2 <=1, and sum_cross a_l m2 <47. These follow from sum m2 <9 and sum m2^2 <=81. The checker verifies all arithmetic.

For plaquette p put A_p=sum_occ A_l, and similarly B_p,C_p. Then |P'|<=A_p, |P''|<=B_p+A_p^2, |P'''|<=C_p+3A_p B_p+A_p^3. Each fine link occurs in six plaquettes, and each plaquette has four occurrences. Consequently
    sum A_p B_p <= 296640,
    sum A_p^3 <= 211680,
    sum C_p <= 1484130.
Thus |D^3 S_chart[u,u,u]| <= 2585730 throughout the analytic ball.

For symmetric trilinear T with diagonal bound d, unit u,v satisfy 6T(u,u,v)=T(u+v)^3-T(u-v)^3-2T(v)^3 (notation T(w)^3=T(w,w,w)). The parallelogram identity implies ||u+v||^3+||u-v||^3<=8, hence |T(u,u,v)|<=5d/3. Integrating along a segment gives a Hessian operator-norm Lipschitz constant L=4400000 throughout the analytic ball. This is independent of lattice volume under the named geometric and inverse assumptions.

Inside the admissible ball use the exact unit-quaternion identity -Re P'''=3<P',P''>+<P-1,P'''>. Since ||P-1|| <=1/30 there, the diagonal bound improves to 1611151, so L=2700000 suffices there. No extrapolation to the full curvature family is made: the chart is centered on the original fixture and its fixed means.

## 3. Exact stationary-point gate and its current failure

Assume H_chart(0)>=1/320 I as in CIPC158. For candidate x, let a>=||x||, epsilon>=||h+H_chart(0)x||. On a closed ball centered at x of radius r, contained in the admissible chart ball, a sufficient condition is

    m_eff = 1/320 - L(a+r) > 0,
    epsilon + L a^2/2 < r m_eff.

The first gives a positive Hessian lower bound; the second makes the outward radial derivative strictly positive on the boundary, by Taylor integration. The action attains a minimum in the compact ball, which must be interior, hence stationary; strict convexity ensures uniqueness in the ball. This is a local finite-dimensional conclusion.

With common integer denominator D, use integer numerators A,R,E for a,r,epsilon. The conditions are exactly
    1000000(A+R)<=D,
    M=D-320 L(A+R)>0,
    160(2 E D + L A^2)<R M.
The strict last comparison is essential. The checker includes positive, equality, negative-residual, domain and curvature controls.

At a recentered origin with the same floor and variation constant, the sufficient radius r=1/(640 L)=1/1728000000 would require residual strictly below 1/(640^2 L)=1/1105920000000. The original residual lower bound 17408967/2^40 is more than 17 million times that threshold. This crude analytic Lipschitz bound therefore does NOT close the current stationarity gate. The small radius is a limitation of the envelope, not evidence that no stationary point exists.

## 4. Local directional refinement (next certificate, not implemented here)

To avoid a single global worst-case constant, retain the nonnegative path-moment polynomials rather than replacing them by Q. For a vector of nonnegative link magnitudes a, define m_j(a)=E (sum_occ a_l)^j. Use coefficient majorants for Taylor series of the inverse equation:
    X_n=(6/5)[(1+9/250)m_n + sum_{k=1}^{n-1} m_k X_{n-k}], n=1,2,3.
For normalized corrections use V1=X1, V2=X2+X1^2, V3=X3+2X1 X2+X1^3. Multiply the link coefficient majorants (1,a,a^2,a^3) and (1,V1,V2,V3), then multiply four link series at each plaquette and sum the cubic coefficients to obtain a homogeneous cubic F with nonnegative coefficients. This construction uses coefficientwise mixed-derivative bounds, not just diagonal moment inequalities.

For an actual displacement v, the coefficient Q_v(a)=2[t^2 s] F(t a+s |v|) majorizes |D^3 S[u,u,v]| at a=|u|. It is a nonnegative quadratic form. A Schur row sum bound is max_l (partial Q_v/partial a_l)(1)/2, since the quadratic coefficient matrix is symmetric nonnegative. This can be evaluated with sparse automatic differentiation of the path sums, without assembling a full Hessian. Retain all mixed terms before applying Schur; replacing products of different moments by a single moment is not valid coefficientwise. The intended next gate is this local majorant or a signed interval Hessian on a recentered chart, plus recomputation of the nonlinear gradient at the candidate, rather than relying on the coarse Taylor remainder from the original center.

## Evidence

- [CIPC155 path incidence](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/190)
- [CIPC157 exact residual](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/49147128143)
- [CIPC158 candidate chart](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/193)
- [CIPC160 candidate Krylov engine](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/195)
- [Native arithmetic checker](../tests/cipc161_chart_variation.rs)
