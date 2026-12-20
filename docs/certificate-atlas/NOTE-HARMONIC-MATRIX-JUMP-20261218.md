# Review 96 — matrix secant jumps, all-anchor bounds and fifth-sweep recovery

2026-12-18. PR284 passed 35/35 and merged at c1fe7a0a7ff9600c37945d600919fb13f2198076. No proof promotion.

## Authenticated original-anchor numerical searches

DR121 minimum -0.0041650331510133445, gap norm sum 0.24919508889494144, negative norm sum 0.05491309003191176. All seven indefinite. SHA256 0b5f705d78717652b46a1a422f4747547f84a9a45102f59b6319c14cd3a46bed. Alternative dual step 0.001 (increased from 0.00025), minimum -0.011187531594696435, pairing -1.0000000000000047, shifted pairing 28.535083409998585. SHA256 6595b3444050d360a8343737a7a769d7c088b3357b34fa2ed7c016c79783f253. Still weaker than historical best; no separator.

## Collective matrix jump

For affine map F and exact equal-target points X0,X1, F(X1+a(X1-X0))=F(X1) for any real a, since F(X1-X0)=0. For approximate target residual norms e0,e1 and a>=0, the extrapolated residual norm is at most (1+a)e1+a e0 in exact arithmetic; finite precision additionally needs rounding bounds. This identity does not preserve PSD. The worst minimum eigenvalue of the seven-matrix direct sum is concave in a because it is the infimum over unit vectors of affine Rayleigh forms. Thus use safeguarded scalar line search rather than interpreting a as an executed iteration count. Exact rational Rayleigh cuts can upper-bound the optimum along the line, and verified spectral floors can give a lower bound; no exact optimum along the line is asserted here.

Original anchor: authenticate DR117 and DR121, apply the original affine projector to both, evaluate all seven matrices at each of six trial multipliers. Worst minima:
0: -0.00416503315101352
1: -0.004049444607145035
2: -0.00397540874760823
4: -0.004108814205447814
8: -0.015739816901714703
16: -0.08435072444732622.
Best sampled a=2 reduces worst negativity by about 4.55%; not eight executed sweeps or a proven wall-clock speedup. Reproject extrapolated raw DR state: max difference from extrapolated affine state 1.2212453270876722e-15; maximum real target residual 8.881784197001252e-15, imaginary 5.551115123125783e-17. All seven indefinite. Separate raw restart candidate SHA256 17f0e485a264de188383f7ea2a98daebfd01ef6f296f1c960ee55d3d8e866d32.

Reduced anchor: authenticate restored fourth and fifth checkpoints; evaluate all 40 blocks for each of three trial multipliers. Worst and residual minima: 0.5 (-0.3874464125453498,-0.07673013554864731); 1 (-0.3767092690009556,-0.078868938335786); 2 (-0.3594590274975067,-0.08943177640967119). Best sampled a=2 improves worst negativity about 10.04% relative to restored sweep 5, but residual worsens. No new ordinary sweep claimed. Direct numerical folded changes from sweep 5: real 3.965361025648484e-14, maximum imaginary 6.381071886163436e-16. These are differences, not absolute exact source equality. Separate 40-block jump candidate SHA256 a42b2bc2bc80b3d30ec106a1b5b4e9d6e8a87f2ba2f3ce703f217735e80306f5. Future jump acceptance should monitor the residual explicitly, use certified floors and actual error bounds, and compare against ordinary steps under matched time budgets.

## All-anchor and fourth-sweep spectral verification

Remaining 18 third-sweep anchored maps independently completed at 2^-48 fixed point, two duplicated map receipts identical. Total 25 maps, 583200000 coefficient slots, including required zeros. All-anchor maximum magnetic weighted norm upper bound 66674766722354935/306354878664883681886208, shared real upper 311050488586712581/204236585776589121257472. All 25 actual error bounds and previous third-sweep floors yield independent sufficient margin -509288/1000000, unchanged from base-only check; positivity rejected. This bounds errors, not exact equality.

All 40 fourth-sweep stored block factors generated and replayed using checked local research integer kernels; same-kernel replay, not a second full independent implementation. Worst legacy floor A3_0 -120420239280875/281474976710656; exact integer Rayleigh upper -132340456980997342996190133/309485010289334600901591040. Tighter ceil-sqrt row modulus with same factor yields -120408389444886/281474976710656. All six worst magnetic blocks and R4 tested with the tighter bound; R4 unchanged. Portable triangular accumulation controls: 36 modulus controls, 32 full-row matches, nontrivial complex 266-dimensional synthetic fixture, repeated identical receipts. Native Rust triangular loop processes each conjugate pair once and supports legacy YM4FLR95 and tight YM4FLR96 witnesses. Strict checked arithmetic and no unsafe; native hosted tests pending. Local compiler download unavailable, no actual full-block native Rust replay claimed.

## Recovered fifth sweep and preservation

Verified recovered fourth checkpoint 60f3f4bc0282c48a5f7bf77398f4af4048a9a062c9e9b9e604b92fdc00ab89c8. Regenerated all 24 cone blocks and six plane repairs. Initial memory-limit failure resolved by releasing saved plane arrays before the shared normal correction. PCG retained iteration 2, removing 76.61776954301865% squared residual. Complete 40-block eigenvalue diagnostics: worst -0.3995572056701542 and residual -0.0752629793174903. Real folded change 1.9732696379670678e-14, max imaginary 3.190535943081718e-16 relative to restored fourth sweep. Reproduces historical sweep 5 to numerical roundoff, not byte identity. Recovered SHA256 8d9c9eeb69a861f876049c3cbd4d293292eaa1dc6977f152797d443fccca83b9. Four raw parts each for restored fifth sweep and separate reduced jump candidate, independently hashed; concatenation digest checked. No sixth ordinary sweep.

Research replay archive ym4_harmonic_review96_replay.zip SHA256 65808dd020b198ec8cd202ddf1f251846d627c40175883d96fd2be899ff9c3e1; 248 manifest entries, ZIP integrity checked. Includes numerical jump scripts/logs, integer factor witnesses, actual error-bound receipts and manifests. Large checkpoints and split chunks separate. Numerical scripts outside integer proof core. Production joint PSD, exact global C=11 equality and continuum mass gap OPEN.
