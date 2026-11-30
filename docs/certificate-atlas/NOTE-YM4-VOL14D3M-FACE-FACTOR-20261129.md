# VOL14-D3M — weighted loop-area face factors and covariant locality

**Status:** author-derived analytic lemma and integer local replay PASS (normal and optimized, byte-identical). Hosted replay and independent review pending. Builds on merged D3L, PR #144 (main 7e8bd24c79aad8501359c69e7731d9e20982744c). The conclusion is restricted to b=3, the original VOL14-C path average, the D1 block-tree gauge and every relevant fine plaquette angle at most 1/30, on compatible periodic volumes. No claim at arbitrary large fields or for the continuum.

## 1. Three path distances, with the original weights

Write P for a sampled complete path holonomy, P0 for the straight centre-to-centre holonomy, and s for the suffix from the crossing target v to the target centre y. The canonical inverse tree suffix s0 is identity in tree gauge. Let v0=y-e_mu be the central crossing target and B_e the coordinate-ordered transverse path from v0 to v, entirely in the target block. Its axis order is precisely D1's crossing-difference order. The tree link from v0 to y is identity. Define nonnegative integer filling costs n,s_count,t_count for the closed words P P0^-1, s s0^-1, and B_e s followed by the inverse central tree link. Then
- dist(P,P0) <= n delta,
- dist(s,s0) <= s_count delta,
- dist(B_e s,1) <= t_count delta.

Use the exact 81 offsets and uniform independent shortest connectors, common weight denominator 46656. The integer checker constructs the three loops for every one of the 10473 path pairs per direction. To reduce a closed word, select an axis letter and its next same-axis letter when they have opposite signs. Commute the first through all intervening perpendicular letters, then cancel the adjacent inverse pair. Recursion selects the least cost among these legal reductions. It need not find the globally least area: any such filling is sufficient. Each adjacent swap costs at most delta in the bi-invariant metric, each inverse cancellation costs zero. A swap leaves each coordinate's ordered step sequence unchanged; cancellation removes a coordinate backtrack. Thus the intermediate paths remain inside the original rectangular box, verified for the starting words, including the target-block suffix loops. This argument holds on the covering lattice before periodic wrapping.

The exact weighted squared counts (numerators over 46656) are:

| axis | n^2 | s_count^2 | t_count^2 |
|---|---:|---:|---:|
| 0 | 2556288 | 496512 | 496512 |
| 1 | 2556288 | 359424 | 496512 |
| 2 | 2556288 | 249984 | 496512 |
| 3 | 2556288 | 168192 | 496512 |

In particular the root-mean-square bounds are 15/2 for n and 10/3 for each suffix count. The mean V has length r<=1 and r>= dot(P0,V)>=1-delta^2 E[n^2]/2>=31/32 at delta<=1/30. Thus the blocking normalization is bounded by 32/31.

## 2. Average the quadratic form, not the individual deviations

Put C=V/r and q=C^-1 P=a+b, with real part a and imaginary vector b. E q=r is exactly real. Unit norm and Jensen yield E|b|^2=1-E[a^2]<=1-r^2<=delta^2 E[n^2].

For the constraint lift R (uniform face variation in tree gauge), the raw 3-by-3 map is A Y=E Im(q O Y), where O=Ad(s^-1 s0). For the transported crossing solve, the same expression holds with O=Ad((B_e s)^-1). In each case O is orthogonal, and ||O-I||<=2 delta u where u is the corresponding suffix count. For a unit imaginary Y,
    Y dot Im(q O Y)
      = a Y dot OY + Y dot (b cross OY)
      >= a - 2 delta^2 u^2 - 2 delta u |b|.
Indeed 1-Y dot OY=||OY-Y||^2/2, a<=1, and Y dot (b cross Y)=0. Take the path expectation and apply Cauchy-Schwarz, not a pointwise bound on the mean-normalized q:
    Y dot A Y >= 1 - delta^2/2 (sqrt(E n^2)+2 sqrt(E u^2))^2
               >= 1 - (85/6)^2/(2*30^2)
               = 2303/2592.
By Cauchy-Schwarz ||A Y||>=Y dot A Y for unit Y, hence both raw inverse norms are <=2592/2303. The normalized derivative is A/r, whose inverse is r A^-1 and no larger. This also controls the combined raw inverse used in the actual right-inverse correction, rather than multiplying separate worst-case normalization factors. The third factor 32/31 is smaller. Thus a single kappa=2592/2303<23/20 bounds all three factors uniformly, without assuming commutation of the SU(2) holonomies or cancellation of their signed first-order errors.

## 3. Justification of the crossing solve and the D3L stencil

The nonflat D1 reconstruction must use the actual differentiated square identity, not differentiate a product of conjugated plaquettes while ignoring derivatives of the conjugators. In right exponential coordinates, for a positive interface link U_e, transverse source link L_s and target link L_t, use P_square=U_e L_t U_eprime^-1 L_s^-1 (or inverse orientation). Solve the identity U_eprime=L_s^-1 P_square^-1 U_e L_t and differentiate the product and inverses exactly. The coefficient of the preceding crossing variation is Ad(L_t^-1); the other three contributions are signed orthogonal transports of the plaquette variation and the two internal-link variations. Iterate along D1's transverse path to obtain a_e=Ad(B_e^-1) a_e0 + H_e(F). The coefficient count in H_e is dominated by D1's pre-cancellation crossing-difference rows. For an internal link, successively remove the highest occupied transverse axis larger than the link axis. The two transverse connecting links in the corresponding square are canonical tree links (all higher coordinates zero after previous removals), with zero variations. The same square identity reduces the internal variation to the next internal variation plus one transported plaquette variation; it terminates at a tree edge. This yields precisely the internal signed swap counts in D1, now with orthogonal transports. These local identities work even when curvature is nonzero. Substitution into the original raw constraint and inversion of its transported crossing sum then gives the D3L S_pre majorant multiplied by kappa; the residual term H_e itself has coefficient norm one <=kappa.

There is a potential gap in simply copying D3L's flat formula L P on the crossing face: at a nonflat background the individual crossing coefficients are not equal. Here is the exact resolution with the same envelope. Write C_e for the raw 3-by-3 derivative coefficient at fine crossing edge e, including its path weights; ||C_e||<=1/27 because that crossing has total path weight 1/27. Their sum A is the raw uniform face map above. For the full tangent projector T P, on the ambient crossing columns,
    (T P)_(e,e') = delta_(e,e') I - A^-1 C_e'.
This follows by expanding P=I-R mean and using A^-1 sum C_e=I. For off-diagonal blocks the norm is <=kappa/27. For the diagonal block write I-A^-1 C_e=A^-1 sum_(e'!=e) C_e', whose norm is <=26 kappa/27. These are exactly kappa times the absolute entries of the flat crossing projector used by D3L. The internal columns are the identity/tree-zero projector plus the raw constraint correction; their norms are bounded by kappa times the original pre-cancellation internal coefficients. There is no product of two kappa factors in T P. Combining the crossing contributions *before* taking absolute values is essential. The covariant curl adds orthogonal transports and leaves the original support. Consequently the existing D3L pre-cancellation K and H envelopes apply, with kappa and kappa^2 respectively. This supplements D3L's written argument without changing its integer stencils.

## 4. Consequences for the D3L gate

Apply the pinned D3L integer bounds ||S_pre||^2<=194, c(201/200)<=29/10000 and c(257/256)<=9/5000. The face-factor hypothesis is now supplied on the stated small-plaquette domain. The unweighted floor is at least 1/(194 kappa^2), not 1/194. The weighted Hermitian-part floor is at least 1/(194 kappa^2)-kappa^2 c(t). The new checker verifies the following exact rational lower bounds:

| weight t | floor |
|---|---|
| 201/200 | 1709929353453169/4320555791811840000 > 1/3000 |
| 257/256 | 7730177895964273/4320555791811840000 > 1/3000 |

The slower-rate covariant locality conclusion therefore follows on the original admissible domain, conditional only on the previously stated D3L stencil verification and the written analytic derivations being correct. This is an AI-authored proof candidate pending independent mathematical review; the integer checker verifies geometry and rational inequalities, not general noncommutative analysis. The larger delta=1/20 fails this particular sufficient fast-rate test; this is not a counterexample to actual locality. No proof of the original D2 rate 65/64, no uniform augmented charged floor, no multiscale entropy/energy closure, no mass gap or continuum. Do not extend the result to arbitrary backgrounds outside the angle tolerance.

[Integer checker](../../tests/ym4_vol14d3m_face_factor.py) · [frozen expectations](EXPECTED-YM4-VOL14D3M-FACE-FACTOR-20261129.hbp) · [local receipt](YM4-VOL14D3M-FACE-FACTOR-20261129.hbp) · [D3L](NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md) · [D1](NOTE-YM4-VOL14D1-TREE-GAUGE-20261124.md) · [D3A](NOTE-YM4-VOL14D3A-COVARIANT-FACE-20261126.md).
