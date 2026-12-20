# Radius-one complete six-class discrete flat-holonomy reference census
2026-12-15. Inherits merged PR243 (20/20 hosted PASS, merge 945146c979e96e0ae648ae352d8e2b6d2bff737f), PR242 integer local curl reconstruction and periodic projectors, and PR238 original orbit groups. User requested all other classes in parallel before further nonlinear work on 3 and 5.

## Exact computation
Use the identical cubic side-8, radius-one shell and commuting flat sign backgrounds defined in PR243. Execute all sixteen adjoint masks using four parallel workers. Share each inverse solve across all 24 original shell plaquettes, averaging the original six groups rather than assuming a fixed background preserves the group symmetry. The inherited checked residual errors are below 2^-44. No floating point. For each member use B_mask=C_sp[2(P_0,sp+2 P_mask,sp)-3C_sp]/8. Classes 2 and 4 have C_sp=0 exactly: the local cube and source are preserved under swapping axes 2,3 while their transverse 23 plaquette orientation reverses, and the fixed-background connection is gauged to identity on the interior and incident plaquettes. This local projector identity remains true irrespective of the periodic sign twist. The code checks every corresponding residual interval contains zero and verifies the geometric symmetry condition before setting C_sp exactly zero. Hence B_mask=0 in this Gaussian reference even when the twisted full projector is not separately symmetric under that axis swap. No claim of nonlinear trace-deficit zeros.

## Results
96 class-background enclosures, 384 individual shell-member evaluations, all executed and passed. Outward envelope endpoints in units 10^-12:
| Class | Members | Minimum lower endpoint | Maximum upper endpoint | Sign across 16 backgrounds |
|---|---:|---:|---:|---|
|1|4|1798342|1867888|positive|
|2|2|0|0|zero|
|3|4|77880845|78065507|positive|
|4|2|0|0|zero|
|5|4|45168647|47275251|positive|
|6|8|856215|858981|positive|

Class 3 and 5 envelopes reproduce PR243. Class 1 and 6 remain positive; both local-projector null classes remain zero. These are specific Gaussian reference calculations, not genuine nonlinear Gibbs covariances. Class 6 relative envelope spread is about 0.323%, class 1 about 3.87%, class 3 about 0.237%, class 5 about 4.66%, relative to lower endpoints. Class 6 is relatively stable but its small absolute signal makes its nonlinear transfer requirement stricter. If a valid full-measure reference comparison preserved these minima, half-margin target errors for classes 1,3,5,6 would respectively be 899171,38940422,22584323,428107 in units 10^-12 (rounded downward). These are not attained comparison errors. Classes 2 and 4 may be useful diagnostics of nonlinear corrections, not guaranteed physical null channels.

## Reproducibility and limits
Local four-worker Python execution completed on the actual source. SHA256 source e57b76f7caad9c0203b7588b280d0f986bd597fecb28eeeb7e23ed365f825142; receipt ec3cf38a43d219cedb644777a10e7127cabb600c6e544fc89d38468d600435e2. Git blob b9fd45dd19bf5b359c4e353a2caf992b62dc91b7 matched the executed file. Hosted and independent mathematical review pending. Native Rust port not performed. The additional four class results are candidate project-specific numerical observations, not established first discoveries. Continuous holonomies, fluctuating holonomy/zero-mode mixture, nonlinear conditional comparison and all six actual production cross-expectations remain OPEN. No continuum claim or proof-node promotion.
