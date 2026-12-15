# CIPC159 — matrix-free signed Newton action, first Krylov trial

Status: implementation and derivation candidate, hosted verification pending. Builds on corrected CIPC154, CIPC157's residual, and the CIPC158 nonlinear chart. It does not assert that a stationary point exists.

Use Euclidean tree-zero link coordinates and the orthogonal projection P to Z=ker R*. The normalized face derivative L and J=(LR)^(-1)L give T=I-RJ on Z. For z in Z let w(z)=-Jz be the face shifts. CIPC158's actual chart Hessian is the bilinear form of the proxy plus the BCH term
    C(z,v) = sum_cross h_l dot (z_l cross w_f(v) + v_l cross w_f(z)).
Thus its action is
    H_chart z = P[(I-J*R*) B Tz + W(z) - J* K(z)],
    W_l(z)=w_f(z) cross h_l on crossing links, zero elsewhere,
    K_f(z)=sum_crossing h_l cross z_l,
where B=H_W - sum_f m_f D^2 Im(C_f* V_f) and m_f=(LR)^(-T)R*g/|V_f|. All terms use the same Euclidean link metric. The correction sign follows from cyclic permutation of the scalar triple product.

The expensive face Hessian need not be formed. For a fixed direction a=Tz, represent each factor by its quaternion value and directional derivative. A forward link has F'=F a_l; an inverse link has F'=-a_l F. A colour derivative inserts F E_c or -E_c F respectively, and its mixed derivative in the same exponential factor equals -a_l,c F. Multiplying directional prefix, insertion and suffix pairs gives the full mixed derivative, including repeated occurrences. Independently averaged source and target connectors may be multiplied as means, including their derivative pairs; this follows by distributivity and the original conditional independence. This avoids enumerating every ordered connector pair and avoids storing a full matrix.

Take the exact dyadic negative midpoint of h, projected with exact zero crossing sums, as the first Krylov seed z. Compute one enclosed action H_chart z, and choose the positive dyadic midpoint quotient alpha=-<h,z>/<z,H_chart z>. The residual enclosure ||h+alpha H_chart z|| measures the quality of the first trial, not a complete Newton solve. It need not be smaller than ||h|| in Euclidean norm (the step minimizes the quadratic along its line).

Directional clearance uses the exact candidate alpha z. For each face, the first derivative raw DF z=|V| Lz; the second-order error in the raw constraint of the stereographic tentative links is at most Q||z||^2. Indeed along e(tz), the speed is at most |z| and acceleration at most 2|z|^2 on the small ball; the product acceleration is bounded by 2(sum_occ |z_l|)^2. Taylor with integral remainder and CIPC155 incidence give the stated error. Hence the face shift angle is bounded by (6/5)(||Lz||+9||z||^2) when ||z||<=1/100. Sum the link-specific angle bounds around each plaquette and compare with CIPC158's 1/50000 clearance. This certifies only the tested trial if all 7776 pass, and never declares stationarity. Full Newton iteration, independent Hessian-action comparisons, a neighborhood Hessian variation bound and the continuum remain open.

[Code](../tests/cipc159_newton_action.py) · [CIPC158](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/193)
