# WILSON-SHELL:CIPC194 — exact source-link integration and reference-field negative control

2026-12-14. Inherit VOL26 original plaquette source, CIPC190 continuous SU(2) radial law, CIPC191 paired dual, CIPC192 imported CB-ORIENT tail budget. Source field is the authenticated CIPC170 recentered 6^4 rational-reference field enclosure, SHA256 47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1. This is not a draw from the original equilibrium Wilson law, and the 6^4 geometry is not the larger VOL26 shell embedding. No complete Gibbs ensemble integral evaluated.

## 1. Rao–Blackwellize the actual original source

Let F=(1+W_p)/2, Y=beta(1-F) and e any of the four source links strictly inside T_r. Condition on all links except e, including the shell and outer exterior. Then W_p=c dot u with ||c||=1, and the true conditional law is proportional to exp(beta H dot u) against normalized S^3 Haar, H the six original staples. Put h=||H||>0, k=beta h, a=c dot H/h. From CIPC190 use z=k(1-t), t=u dot H/h, m1=E z, m2=E z^2, v=m2-m1^2. The exact conditional mean and variance of the scaled source are

    M_e = beta(1-a)/2 + a*m1/(2h)
    V_e = a^2*v/(4h^2) + beta*(1-a^2)*(2m1-m2/k)/(12h).

The full-sphere angular integration-by-parts identity k E(1-t^2)=3 E t supplies the alternative transverse term beta*(1-a^2)*(1-m1/k)/(4h). At h=0 the exact uniform Haar formulas apply instead (M_e=beta/2, V_e=beta^2/16); low positive concentration needs the direct series, not the high-k asymptotic interval used here.

In CIPC191, two independent interiors share the true outer Gibbs exterior. With fixed shell witness g, condition on both interiors except their selected source links. Their conditional distributions are independent original one-link heat baths. Consequently the paired dual integrand Z=delta Y delta g-(delta g)^2/2 has exact conditional mean Z_RB=(M_e^(1)-M_e^(2))delta g-(delta g)^2/2. E Z_RB=E Z; Var Z-Var Z_RB=E[(delta g)^2(V_e^(1)+V_e^(2))]>=0. Averaging the four fixed link choices preserves expectation and cannot increase variance relative to the raw integrand. No claim of variance reduction by a numerical factor without actual Gibbs draws. This eliminates source-link sampling from the measurement, not outer or conditional interior equilibration. Conditional Jensen gives E[(M_e-T)_+]<=E[(Y-T)_+]; thus CIPC192's clipping error bound 2^-56 for T=R=128 also applies after this exact integration. Same holds for a fixed convex average of the four M_e.

## 2. Executed source-bound interval evaluations

Use the original central 0-1 plaquette translated to each of 16 coarse block origins of the authenticated CIPC170 field. Reconstruct all 5184 links and 7776 original plaquettes, verify every link has six staples, compare 1536 coefficient interval pairs (cyclic product versus direct four basis insertions), compute 64 true continuous one-link conditional means/variances with interval radii and original Haar radial remainder from CIPC190, N=4. All 64 integration-by-parts and 128 alternative moment enclosure-intersection checks pass. Note intersection is a consistency check of valid enclosures, not a claim of identical endpoints or independent physical ensemble reconstruction. Concentration in [1694354219734,1694507477690], scaled source mean in [2027660540898568070,22179717612811453849]/2^40, variance in [337955585805569084,3696770626311191964]/2^40, maximum output interval width 56956/2^40. See summary HBP for source and replay hashes. Replay is exact integer-rational Python, not native Rust; archived gzip/base64 source can be decoded and run with original field as sole argument. Full local receipt hash is pinned in summary.

## 3. Important reference-field rejection for equilibrium measurement

The conditional scaled-source means at every selected link are at least 1844146. CIPC192 under imported CB-ORIENT (even untwisted isotropic L>=4; applies also to L=6) gives P(2Y>C+t)<=exp(-t), C=193. For any fixed selected source and link, conditional Jensen plus Markov with T=1844145 yields

    P(M_e>=1844146) <= E[(M_e-T)_+] <= (1/2) exp(-(2T-193)) < 2^-3688098.

The event includes the evaluated fixed reference enclosure for that source; this does not multiply probabilities across links or invalidate the constrained-Hessian certificate. It is a quantitative negative control against treating the deterministic CIPC170 constrained reference as an equilibrium Gibbs sample at this beta. The reference fields were built for a distinct purpose. Conditional Gibbs integrals evaluated here are legitimate at those fixed complements, but cannot be substituted for the unconditional physical source overlap. Imported chessboard theorem scope and independent review remain as in CIPC192.

## 4. Acceptance boundary

Use source-link integration in the actual paired estimator once the equilibrium outer marginal and the conditional larger-cube Gibbs law can be sampled with a certified error or integrated deterministically. No existing high-beta sampler with that error guarantee was identified. Do not use CIPC170 fields or approximate unconditioned samples to assert source contraction. Corrected D3Q run 49413817347 remains queued; PR214 40 successful/5 queued, PR215 5 successful/13 queued. No duplicate job, native acceptance, main merge or proof promotion. Physical shell inequality at the required scaling, multiscale control, all-sector transfer and continuum remain OPEN.
