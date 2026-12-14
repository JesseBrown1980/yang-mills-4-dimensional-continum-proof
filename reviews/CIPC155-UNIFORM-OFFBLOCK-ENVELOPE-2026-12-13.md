# CIPC155 — volume-uniform off-block envelope from the original b=3 path incidence

**Status:** new analytic proof candidate, conditional on the D3L/D3M face-inverse and coordinate hypotheses. Integer path census and rational constant checks accompany it; independent mathematical review and hosted verification pending. This is not a relative-floor or continuum proof.

## 1. Scope and normalization

Use the original Wilson action S = sum_p (1 - Re U_p), with Re U_p the scalar part of a unit quaternion, all fine plaquette angles at most delta=1/30, the D1 tree-gauge slice, and the VOL14-C path mean V_f. Take the local raw constraint F_f(U') = Im(C_f^* V_f(U')), C_f = V_f(U)/|V_f(U)| fixed at the background U. Its tangent agrees with the normalized constraint. Use the D3M bound ||(DF R)^(-1)|| <= kappa=2592/2303 for the raw face derivative; R inserts a common 3-vector on each of 27 crossing links, with disjoint supports across faces. The normalized-constraint multiplier term agrees on tangent vectors with the raw one by the chain rule at a constrained stationary point. Equivalently use the gradient-attributed raw multiplier as in D3P.

Write T = (I-R(DF R)^(-1)DF)P on the block-local zero-mean, tree-zero coordinates Z. Blockwise orthogonal transport as in D3P preserves these norms and the zero-crossing-mean condition. H_ref = T* d_U* d_U T, H_aug = T*(H_W - sum_f lambda_f . D^2 F_f)T. The proof applies to this specific normalization, not arbitrary Hessian rescalings. D3F's reduced offset set has 33 offsets including zero; on a torus aliases can only reduce the number of distinct off-diagonal blocks.

## 2. Exact local path census

For a VOL14-C path P, let ell(P) be its length and n_l(P) the number of occurrences of the positively anchored link l, including reversed occurrences. Define

    Q = max_l sum_f sum_P w_P ell(P) n_l(P).

For each coarse direction, enumerate all 81 offsets z in {-1,0,1}^4, all independent shortest connector permutations, three positive middle steps, and the reversed target connector. Weights are 1/(81*(|z|_1!)^2); their common denominator is 46656. Fold the positive anchor of every link occurrence modulo the b=3 block, retaining the direction. Folding is exact: for a fixed fine link each occurrence in an anchored path gives exactly one translated coarse face modulo the torus. This works also under periodic aliases because occurrences, not distinct labels, are counted.

Independent census:
- 4 x 10473 = 41892 paths, total numerator weight 4 x 46656;
- 324 fine link types, max path length 11;
- max length-weighted numerator 394560, so Q = 685/81 < 9;
- max unweighted incidence numerator 47808 (not used in the bound).

For a right-exponential link variation a, multiplication by all undifferentiated unit quaternions is isometric. Therefore ||D P[a]|| <= sum_{occ}|a_l| and ||D^2 P[a,a]|| <= (sum_{occ}|a_l|)^2; the latter includes repeated-link derivatives and both orders of mixed derivatives. Cauchy-Schwarz gives (sum_{occ}|a_l|)^2 <= ell(P) sum_{occ}|a_l|^2. Jensen for the path mean, and orthogonal projection to Im, imply simultaneously

    sum_f ||DF_f[a]||^2 <= Q ||a||^2,
    sum_f ||D^2 F_f[a,a]|| <= Q ||a||^2.

These inequalities concern the raw fixed-frame constraints, avoiding derivatives of the normalization in this step.

## 3. Uniform lift and multiplier bounds

On Z, Pz=z and R's image (uniform crossing variations) is orthogonal to z; disjoint face supports give ||R||^2=27. Thus

    ||T||^2 <= 1 + 27 kappa^2 Q.

At each link the norm of the Wilson gradient is <=6 sin(delta)<=6delta, since six plaquettes meet a link and the imaginary part of each plaquette has length <=sin(delta). At a constrained stationary point, R*grad S=(DF R)*lambda, or take this equality as the definition of the D3P gradient-attributed raw multiplier. Since the inverse is face-block-diagonal,

    max_f ||lambda_f|| <= 27*6*delta*kappa = 27*kappa/5.

No bound on the absolute gauge links is assumed.

## 4. Wilson curvature difference

For a plaquette quaternion q(s) along a right-exponential variation, unit norm implies <q,q''>=-||q'||^2. The covariant curl is q' in a unit-quaternion tangent frame, hence its squared norm is ||q'||^2. The Wilson Hessian contribution minus its reference Gram contribution is exactly

    -Re(q'') - ||q'||^2 = -<1-q,q''>.

The chord length ||1-q||<=delta and the product rule yields ||q''||<=(sum_{l in p}||a_l||)^2. Each plaquette has four occurrences, each link belongs to six plaquettes. Consequently

    |<a,(H_W-d_U*d_U)a>| <= 24 delta ||a||^2.

This is an O(delta) bound, not a triangle bound on two large independent Hessians.

## 5. Uniform off-block bound

Combining sections 2-4 by the quadratic-form norm identity for real symmetric operators,

    ||B|| <= (1+27 kappa^2 Q)(24 delta + Q*27*kappa/5)
    B = H_aug-H_ref.

For every X the reduced range allows at most 32 distinct Y != X. Each block compression has norm <=||B||. Therefore

    beta = sup_X sum_{Y != X} ||B_XY||
         <= 32 (1+27 kappa^2 Q)(4/5+27*kappa*Q/5)
         < 485000.

This is very conservative compared with the exploratory beta<=8 in D3N. It is finite, explicit and volume independent under the stated hypotheses. No uniform bound of 8 is claimed. The orthogonal transport and raw multiplier normalization must be independently checked against the full D3M/D3P definitions before promotion.

## 6. D3N consequence, conditional on the remaining relative floor

Use rho=2/5 as the research target, beta=485000 and kappa=2592/2303. D3N needs

    N^2 >= 388 kappa^2 (115 kappa^2 + 2 beta)/rho.

Integer cross multiplication gives minimum N=34526 for this sufficient bound. Then t=34527/34526 and the weighted inverse ceiling is 1229. This is a much weaker locality rate than the exploratory beta=8 budget, but proves why a sharp off-block bound is not logically necessary for the single-step positivity argument. It may still be necessary to improve the rate substantially for multiscale control.

**Remaining mathematical gate:** prove H_aug >= (2/5) H_ref uniformly. Review 32's whitened L1-L4 inequalities are still open; an alternate signed compact-support route is D3F's compensated tent identity applied to H_aug-(2/5)H_ref (not H0), with the same stencil and identical compensation of both terms. No local compensated pencil has been certified here. Stationary-point transfer, all-scale control, mixing and physical mass gap remain OPEN.

## 7. Sources and reproducibility

- [D3M](../docs/certificate-atlas/NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md): raw crossing inverse and orthogonal transports.
- [D3L](../docs/certificate-atlas/NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md): T, covariant curl and reference form.
- [VOL14-C](../docs/certificate-atlas/NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md): original path family.
- [D3F](../docs/certificate-atlas/NOTE-YM4-VOL14D3F-RATIONAL-SHADOW-GLUING-20261126.md): 33 offsets and signed compensated tents.
- [D3N](../docs/certificate-atlas/NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md): conditional weighted locality inequality.
- [Native exact census](../tests/cipc155_uniform_offblock.rs): reconstructs original path weights, incidence and rational budgets without floating point.
