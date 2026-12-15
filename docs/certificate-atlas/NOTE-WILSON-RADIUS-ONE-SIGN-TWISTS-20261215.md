# Radius-one classes 3 and 5: discrete flat-holonomy Gaussian controls
2026-12-15. Inherits merged PR242 (20/20 hosted PASS, merge 112717aff46074299f9750fd77662d20988e8a69). Both requested classes evaluated in the same exact residual-certified Gaussian reference extension, with four parallel process workers sharing the reference geometry. This is NOT an SU(2) nonlinear equilibrium calculation.

## Geometry and discrete backgrounds
Use the original side-8 periodic geometry and radius-one shell of PR242. Choose commuting SU(2) flat holonomies around the four periodic directions, each either I or i sigma_3. Their adjoint actions are either identity or diag(-1,-1,1), so one real color is neutral and the other two have the same sign boundary condition. There are 16 masks of these adjoint signs. They are specific flat backgrounds, not a decomposition of the full Wilson measure into 16 sectors. Gauge the flat connection to identity away from periodic seams (coordinates -3 through 4). The interior cube and all target plaquettes do not cross a seam. The conditional residual curl projector C is therefore precisely the untwisted local one from PR242 for each color.

The twisted scalar Laplacian acts by 8g minus the eight neighbors, with a sign on each crossing of a selected seam. For nonzero mask at least one antiperiodic direction gives spectrum >=2-2 cos(pi/8)>1/8, using cos(pi/8)^2=(2+sqrt(2))/4<7/8<225/256. Its inverse applied to the delta source yields g. Translate that source to obtain the two scalar potentials for the oriented central 01 curl source: u_0(x)=g(x)-g(x-e_1), u_1(x)=g(x-e_0)-g(x). Translation signs are absent on the target coordinates used, including the shifted arguments, which remain in the chosen coordinate box. Curl these potentials to recover the entries P_mask of the twisted curl projector by the flat discrete Hodge identity. The mask-zero case uses the separately certified mean-zero periodic solves of PR242.

All solves use the inherited signed integer fixed-point solver, scale 2^72 and recomputed exact residual norm. For a twisted scalar solve residual <=2^-52, the error of a scalar inverse entry is <=8 times its residual norm. At most eight signed terms occur in a target curl of the two potentials, so the checked outward error <=64 times the residual norm is <2^-44. The inherited local and untwisted projector error bounds also hold. No floating arithmetic used. Convergence speed is not assumed for certification.

## Conditional covariance per background
In a fixed flat background the three Gaussian colors are independent. Wick and total covariance give for an individual plaquette p and central source s:
  B_mask(p)=C_sp [2(P_0,sp+2 P_mask,sp)-3 C_sp]/8.
For each of classes 3 and 5, evaluate all four original members and average the interval bounds. Do not assume that the fixed background preserves the original orbit symmetry. This defines a Gaussian reference with the holonomy fixed; it does not control conditioning on fluctuating holonomies or nonlinear zero modes.

All 16 masks and both classes executed, 32 class enclosures (128 member evaluations), four process workers. Outward intervals in units 10^-12:
| mask | class 3 | class 5 |
|---|---|---|
| 0 | 77880845–77880846 | 45888075–45888076 |
| 1 | 77935323–77935324 | 47212389–47212390 |
| 2 | 77935323–77935324 | 47212389–47212390 |
| 3 | 77983643–77983644 | 47275250–47275251 |
| 4 | 77908057–77908058 | 45498073–45498074 |
| 5 | 77980702–77980703 | 46130303–46130304 |
| 6 | 77980702–77980703 | 46130303–46130304 |
| 7 | 78033446–78033447 | 46388971–46388972 |
| 8 | 77908057–77908058 | 45498073–45498074 |
| 9 | 77980702–77980703 | 46130303–46130304 |
| 10 | 77980702–77980703 | 46130303–46130304 |
| 11 | 78033446–78033447 | 46388971–46388972 |
| 12 | 77930559–77930560 | 45168647–45168648 |
| 13 | 78007500–78007501 | 45572757–45572758 |
| 14 | 78007500–78007501 | 45572757–45572758 |
| 15 | 78065506–78065507 | 45811522–45811523 |

Uniform over these discrete controls: class 3 [77880845,78065507]/10^12, class 5 [45168647,47275251]/10^12. Strict positivity in every tested case. Class 3 has smaller relative spread and larger sign margin. Comparison budgets, if a genuinely applicable reference were established with at least these lower bounds, would be <38940/10^9 and <22584/10^9 respectively to retain at least approximately half the reference lower bound. These are target errors, not achieved nonlinear error bounds.

The values appear to be new project-specific computations extending PR242; no priority claim is established. The finite set of adjoint sign twists does not cover arbitrary continuous commuting holonomies. The next mathematical targets are a uniform continuous-holonomy projector bound (including near-trivial phases and their small eigenvalues), and separate control of nonlinear measure and conditional means, including constant noncommuting modes. No physical B sign, global equilibrium sample, production covariance value, mass-gap or continuum result is inferred. Actual nonlinear classes 3 and 5 remain OPEN.

## Reproducibility
Local integer Python replay completed. Source SHA256 698161dee0a97eb6547ee0b25547c0e8beb7b7fe4d900fb45cf206d9a4f4bf06; receipt SHA256 f7d6e47270b10694a7a5909543c8f5e36c1ab7c81b4fe30171c56e6cd0cbee83. Git blob 9d19a5057b24c35db27b824c93df3abedff61de2 verified byte-identical. Hosted acceptance, independent analytic review and native Rust port pending. No proof-node promotion.
