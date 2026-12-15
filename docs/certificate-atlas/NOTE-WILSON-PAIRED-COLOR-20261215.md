# Paired source and shell color integration — 2026-12-15

Inherits original CIPC189 independent color classes, CIPC191 24-plaquette shell bank and direct paired dual, CIPC194 source-link Rao–Blackwellization, and merged PR223 radial intervals. This extends source integration to shell integration; it is not a positive shell bound.

## Exact paired estimator

Let A denote the actual far exterior, and draw two independent entire interiors conditional on A. Let Y=beta(1-W_source)/2 and g a fixed linear combination of the 24 near-shell plaquette deficits. The scaled shell dual is E[delta Y delta g-(delta g)^2/2]. In each replica choose the source link and all bank links of color (mu, transverse parity)=(0,0), all strictly in the larger interior. Condition on the remaining links of both replicas and A. Every action plaquette contains at most one such link, so their conditional law is a product of original one-link Wilson heat baths. Every bank plaquette contains at most one selected link. Source and shell supports are disjoint, hence conditional Cov(Y,g)=0. Denote the conditional source and shell means M_Yi,M_gi and shell variances V_gi. The exact conditional expected dual is

    (M_Y1-M_Y2)(M_g1-M_g2) - ((M_g1-M_g2)^2+V_g1+V_g2)/2.

The variance penalty is necessary; dropping it gives a biased optimistic witness. If a generalized bank shares the selected source link, add Cov(Y,g) in each replica to this expression rather than imposing zero covariance. Reflected copies alone are not independent replicas. Conditional integration preserves expectation and cannot increase variance by the conditional variance identity. The outer marginal and both conditional complement distributions still must be correct.

## Grouped shell covariance

Write each variable plaquette W_j=c_j dot u_e, with the other three links fixed, and group its coefficient into the selected link's vector. For g=sum_j w_j beta(1-W_j)/2 the grouped linear coefficients are b_e=-beta sum_j w_j c_j/2. Thus V_g=sum_e b_e^T K_e b_e. For staple direction h, mean E[u]=m_t h and K_e=v_t hh^T+v_perp(I-hh^T), v_t=Var(t), v_perp=E[1-t^2]/3. At zero concentration use K_e=I/4. At large k use PR223 scaled radial moments to avoid cancellation: v_t=Var(z)/k^2 and v_perp=(2 E z/k-E z^2/k^2)/3. This conditional factorization does not hold when integrating arbitrary adjacent links in the same step.

## Executed controls

Integer Python local reference tests original CIPC191 shell radii r=1,2,3,4, 24 plaquettes each and the central source. All 12 shell plaquettes involving direction 0 are integrated; six distinct selected shell links at odd radii, twelve at even radii. The source and shell selected links are disjoint. Three rational constructed complements per radius. 7500 covariance entry checks at Haar, using the exact degree-two eight-axis cubature for same-link products and independent conditional factors for different links; 12 grouped-versus-dense variance checks. These are local conditional covariance checks, not equilibrium draws or full Wilson integrals.

At the production beta=9^12 on the flat fixed complement every selected link has k=6 beta. The radial interval certifies 149/100<Var(z)<151/100. For illustrative fixed weights w_j=j the group weight square sums are 6030 (odd r) and 3018 (even r). With identical fixed complements in the two independent replicas, mean differences vanish, and the integrated dual is strictly negative: -sum_e w_e^2 Var(z)/144. This is an important negative control: the correct conditional law at a fixed background does not give a positive physical shell witness. The weights are test weights, not trained or accepted physical witness coefficients.

Local source SHA256 d853c13ca83bcd5a98db877b53f3feba178f272c9bd39bc709bceb38f66fdd50. Hosted replay pending. Actual positive-beta Gibbs complement expectation, clipped estimator uncertainty, physical shell contraction and continuum remain OPEN. No proof-node promotion.
