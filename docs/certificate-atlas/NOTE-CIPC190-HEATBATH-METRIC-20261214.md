# WILSON-SHELL:CIPC190 — rigorous rescaled continuous SU(2) heat-bath covariance

2026-12-14. Supplemental candidate extending original [VOL25](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/672ce2ba84806029143368460423266ff9806568/docs/certificate-atlas/NOTE-YM4-VOL25-SU2-HEATBATH-13BLOCKS-20261123.md) and CIPC189. This addresses local moment conditioning, not the missing quantitative physical source overlap.

Let k=beta||H||, where H is the original six-staple Wilson resultant. In the adapted frame t=u dot n, z=k(1-t), y_i=sqrt(k)u_i, and q=1/(2k). For k>0 the exact radial law of z has density proportional to z^(1/2) exp(-z) sqrt(1-qz) on [0,1/q]. Rescale the VOL25 13 features to the scalar pair (z,z^2-5z), three vector pairs (y_i,(z-5/2)y_i), and five transverse tensors (y1*y2,y1*y3,y2*y3,y1^2-y3^2,y2^2-y3^2), centered under the actual heat bath. These are an invertible change of basis modulo constants, not a replacement law or dimensional reduction.

Write M_j=(3/2)_j, P_N(x)=1-sum_(n=1)^N a_n x^n, a_1=1/2, a_(n+1)=a_n(2n-1)/(2n+2). Then a_n>0 and sum a_n=1. The normalized raw integral J_j=int_0^(1/q) z^(j+1/2) exp(-z) sqrt(1-qz) dz / Gamma(3/2) satisfies

    |J_j - sum_(n=0)^N c_n q^n M_(j+n)| <= 3 q^(N+1) M_(j+N+1)

where c_0=1 and c_n=-a_n. For x in [0,1], the series remainder is at most x^(N+1); outside that interval, |P_N(x)|<=2 x^(N+1). Integrating the two error regions against the positive gamma weight gives the conservative bound, without evaluating exp or Gamma numerically. The actual radial moments m_j=J_j/J_0. Interval evaluation covers a continuum of q including zero as a limiting endpoint; no finite sampling claim.

With a=m1,b=m2,c=m3,d=m4, the scalar covariance entries are b-a^2, c-5b-a(b-5a), d-10c+25b-(b-5a)^2. Put v0=(2a-2qb)/3,v1=(2b-2qc)/3,v2=(2c-2qd)/3. Each vector pair has entries v0,v1-(5/2)v0,v2-5v1+(25/4)v0. Put R=4b-8qc+4q^2d. The tensor eigenvalues are R/15 (three times), 2R/15 and 2R/5. This follows from the unchanged conditional transverse uniform S^2 angular law. In the k->infinity limit the blocks have scalar eigenvalues 3/2,15/2, vector 1,5/2 and tensor 1,1,1,2,6.

Exact rational interval computation with N=12 and Gershgorin proves
    (4/5) I <= K_scaled <= 12 I     for every k>=64;
    (99/100) I <= K_scaled <= 8 I  for every k>=1024.
These bounds hold for the stated rescaled basis only. For small k use the original VOL25 coordinates or a separate certified evaluation, not this high-k inequality. Independent positive Haar series through order 256 at k=32 and 64 lie inside all 5 moment enclosures. At k=9^12 and 6*9^12, each of the 5 moment intervals has width <2^-320. These are two concentration values, not a claim that all lattice staples have such concentrations.

CIPC189 implication: on any selected independent class subset S with all k_e>=1024, tensor covariance satisfies (99/100)^|S| I <= K_S <= 8^|S| I. Hence the local conditional source witness is bounded below by 8^-|S| V_S^T V_S, with V_S the covariances in the scaled basis. The good-concentration event is measurable in the conditioning complement. An expectation restricted to that event remains a valid lower witness. This can avoid fragile explicit inverses; it supplies neither a lower bound on the probability of that event nor a lower bound on actual source overlap or relative shell contraction. Do not add color classes without weights.

Executed integer Python Fraction diagnostic: [ROWS](checkpoints/2026-12-14/CIPC190-ROWS.hbp) SHA256 66040b434a58a286682b1a57d5c13205c171a69ed8c7bc8ec006199e90a7e624. [Archived replay](checkpoints/2026-12-14/CIPC190-REPLAY.py.gz.b64.txt), decode base64 and gzip; replay.py SHA256 202f4e6c98d624960bbbfe45b494f666cdf6f55f2747427c4aa075b1c2b3a63f. Run in normal Python mode (assertions enabled). Native Rust and independent mathematical acceptance pending. Actual source predictor moments, bad-region and scale control, uniform physical mass gap OPEN.

Lane A parallel diagnostic: copied four corrected CIPC154 helpers from D3Q blob e7504e649a6e3c484727cc266ee952858cea7044 and replayed original endpoint census: 22500 at scale 4, 22500 at 2^80, 6545 scaling, 4624 quaternion-scalar, 1080 old under-enclosures rejected, separate production counterexample PASS. This is a local extracted helper check, not execution of the full corrected D3Q source tree or 960-piece replay. No hosted dispatch or proof promotion.
