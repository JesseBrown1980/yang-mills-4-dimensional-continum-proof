# CIPC158 — exact nonlinear face chart and proxy-to-chart Hessian transfer

Status: analytic candidate with exact rational checker. Inputs are CIPC155's path census Q=685/81 and D3M's raw inverse bound kappa=2592/2303, the corrected D3P mathematical fan-in (all 480 pieces match old receipts, run 49140402172; overall workflow failed the separate no-float test), and the CIPC157 residual enclosure (run 49147128143). This is conditional on the named inputs and requires separate mathematical review. No exact stationary point, uniform original-domain relative floor or continuum claim.

## 1. Explicit chart, not a linearized constraint

Fix the original rational gopt_v4 tree-gauge background U, and its coarse means C_f=V_f(U)/|V_f(U)|. Work in the Euclidean tree-zero, zero-crossing-mean space Z=ker R*. For z in Z define a unit quaternion e(z_l)=(1-|z_l|^2/4,z_l)/(1+|z_l|^2/4). Its right-exponential logarithm has derivative identity and second derivative zero at 0, and its angle is at most |z_l|. Define the tentative links U_l e(z_l). Tree links remain unchanged.

Every original blocking path crosses its own interface once, in the positive orientation, and no other interface. On crossing links of face f append the same right unit quaternion v_f=(v0,vvec). For fixed z the raw constraint Im(C_f* V_f(U(z,v))) is exactly linear in v_f, of the form b_f(z) v0+A_f(z) vvec. At z=0, b_f=0 and A_f(0)=DF_f R. Here C_f* means quaternion conjugation; the displayed map is real-linear, not an adjoint on link coordinates.

Whenever A_f(z) is invertible, set
    x_f(z)=-A_f(z)^(-1)b_f(z),
    v_f(z)=(1,x_f(z))/sqrt(1+|x_f(z)|^2).
Then the raw imaginary constraint vanishes exactly; on the connected small neighborhood the real part remains positive, so the normalized means are exactly the fixed C_f. All faces solve independently. This gives an explicit smooth local chart with D chart(0)=T=I-R(DF R)^(-1)DF on Z. Since T has left inverse the orthogonal projection to Z, the inverse function theorem on the smooth constraint manifold gives a local parametrization. No global chart/injectivity assertion.

## 2. Uniform small-ball existence and fixture clearance

For ||z||_2<=r, telescope each unit-quaternion product (or product with one inserted unit imaginary test quaternion). Its change is bounded by the sum of the link angles along its occurrences. Cauchy-Schwarz and the CIPC155 weighted occurrence census imply for each face
    |b_f(z)| <= sqrt(Q) r < 3r,
    ||A_f(z)-A_f(0)|| <= sqrt(Q) r < 3r.
The latter follows by applying the product bound to each unit imaginary input, then taking the supremum. The raw fixed-frame projection is contractive.

For r<=1/100, kappa/(1-3 kappa/100)<6/5, so ||A_f(z)^(-1)||<6/5 and |x_f(z)|<18r/5. The geodesic change of an internal link is <=r and of a crossing link <=r+18r/5=23r/5. Each plaquette angle changes by at most 92r/5<20r. The raw real part cannot change sign: each fully corrected path differs from its original by at most 11*(23/5)r, and |V_f(U)|>=31/32. At r<=1/100 the latter dominates the change. Hence the normalized constraint is fixed, not its antipodal value.

The exact original-field audit in the new checker strengthens admissibility to
    theta_p <= 1/30 - 1/50000
for all 7776 plaquettes, by the rational cosine upper bound 1-a^2/2+a^4/24 at a=1/30-1/50000. Consequently the closed z-ball r=1/1000000 lies inside the original small-curvature domain. This radius is sufficient, not optimal.

## 3. Chart Hessian versus gradient-attributed proxy

Let g=grad S, F the raw constraint, A=DF R, lambda=A^(-T)R*g, h=g-DF*lambda. CIPC157 computes the same h using the normalized derivative; its tree-zero norm is in [17408967,17408968]/2^40. In particular the fixture is not stationary.

Consider z(s)=s z. In the original right-exponential coordinates a(s)=log(U^(-1)U(s)), the internal acceleration is zero. On each crossing link the BCH identity gives
    a_l'(0)=z_l+w_f,
    a_l''(0)=v_f''_log(0)+[z_l,w_f],
where w_f=-A_f^(-1)DF_f[z], and v_f''_log is common to the 27 crossing links. The constraint identity gives DF a''+D^2F[Tz,Tz]=0. Thus for S_chart=S composed with the exact chart,
    D^2 S_chart(0)[z,z] = <z,H_aug z> + <h,a''(0)>.
The common acceleration term cancels exactly because R*h=0. For imaginary quaternions [a,b]=2 a cross b, so
    |<h,a''>| <= 2 ||h||_2 ||z||_2 max_f |w_f|
               <= 2 kappa sqrt(Q)||h||_2||z||_2^2
               < 7||h||_2||z||_2^2.
Only the tree-zero components of h are used. Common orthogonal face rotations preserve these Euclidean norms. In a nonorthonormal integer basis the Gram metric must be retained.

The corrected D3P unweighted proxy certificate H_aug >= (1/300)I at this fixture then implies
    D^2 S_chart(0) >= (1/300 - 7*17408968/2^40) I > (1/320) I.
The inequality is exact. It transfers a fixture proxy floor to an actual constraint-preserving chart at the nonstationary fixture. It does not bound the chart Hessian away from its origin.

## 4. Stationary-point existence remains OPEN

The inverse chart Hessian at z=0 is bounded by 320. The resulting sufficient upper estimate for the Newton displacement is 320*17408968/2^40, greater than the certified ball radius 1/1000000. An upper estimate exceeding the radius does not prove the true step leaves the ball. It only means these estimates do not close a Newton/Kantorovich argument. Needed: compute the actual signed Newton direction, obtain directional plaquette clearance, and certify the Hessian variation/inverse on a suitable neighborhood, possibly using a recentered constrained chart. Do not infer a nearby stationary field from the small residual alone.

## Evidence

- [CIPC155 merged](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/190)
- [D3P corrected mathematical fan-in and separate no-float failure](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/49140402172)
- [CIPC157 residual receipt](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/49147128143)
- [Exact rational checker](../tests/cipc158_constraint_chart.py)
