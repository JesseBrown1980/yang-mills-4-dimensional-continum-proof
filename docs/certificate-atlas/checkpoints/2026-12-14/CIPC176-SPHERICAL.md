# CIPC176 — spherical-zero directional reconstruction

Status: LOCAL_REPLAY_PASS / restricted CIPC175 three-coordinate block at authenticated CIPC170 field. No full-field stationarity or continuum claim. The parent is the corrected CIPC174/175 archive PR #212, not main. No change to the no-float gate. Native Rust port and hosted validation pending.

## Mathematical construction

For the constrained chart action f at a center z, use the polar representation z+r*n with |n|=1. The radial coordinate is zero at the center; the sphere retains directions, not additional scalar values at zero. Through order three the directional derivatives are g[n], H[n,n], T[n,n,n]. Their radial coefficients are respectively 1, 1/2 and 1/6 times these contractions. The physical metric on this opposite-crossing-pair block is 2I; a unit coordinate sphere is not a unit physical sphere without the factor sqrt(2). Homogeneous evaluations can use unnormalized integer directions and exact norm-squared factors.

The ternary cube {-1,0,1}^3 has 27 states: a central zero, 26 nonzero rays, 13 antipodal pairs. Axis values and planar sum/difference directions reconstruct 3 linear, 6 symmetric quadratic and 10 symmetric cubic coefficients; one all-positive triple supplies the fully mixed coefficient. Parity is odd/even/odd by degree. These stencils determine the homogeneous tensors in exact arithmetic; intervals enclose the coefficients and independent evaluations must overlap. This is not an arbitrary higher-degree interpolation theorem.

Quadratic decomposition: 3H[n,n]=(3H-tr(H)I)[n,n]+tr(H)|n|^2. Cubic decomposition with t_i=sum_j T_ijj: 5T[n,n,n]=Q[n,n,n]+3|n|^2 t.n where Q is the trace-free tensor 5T-(t_i delta_jk+t_j delta_ik+t_k delta_ij). This preserves both harmonic degrees, not just the traceless part. The physical mixed operator norm of T is bounded by its coordinate Frobenius norm divided by sqrt(8); use all 27 ordered components with multiplicities. The interval cross-product check establishes the rational bound 73/1000 throughout the prior 3D box. This sharpens the rounded bound 1, not the original global envelope. It does not bound cross-block variation.

## Exact replay

Use the CIPC174/175 extraction procedure in [README.md](README.md) and the same three authenticated inputs. From repository root, after that extraction:
```sh
python3 -E -s -B "$src/cipc176_spherical.py" "$work/input" "$work/original174/INPUT-CIPC170.zip" "$work/replay/GRADED-AXES.hbp" > "$work/replay/176-full.hbp"
grep '^CIPC176' "$work/replay/176-full.hbp" > "$work/replay/176.hbp"
cmp "$src/CIPC176-ROWS.hbp" "$work/replay/176.hbp"
```

Local final replay reproduced the previous output byte-for-byte. Source SHA256 f8f2a4f497b24da2dd4cdf7136a4452aeb172fa33d1b9b3a11a042d67b548800; CIPC176 receipt SHA256 9b3407a9f1858ca92aa5419e9124829d2565918ee72b01801fb3b92414637cc1; inherited signed_slice.py SHA256 53bc2f6b4f559f6f715119c1fee5b18b501f3459acb274fe4cfd47a463479297. Full replay SHA256 b7cd48dc922f4b2bfd49735701a6e9704e60742717c67ef3dfac56b32e9ecfed.

## Next gate

The 11520-dimensional chart decomposes into 3840 three-coordinate groups by choosing 26 independent crossing pairs per each of 64 faces and the 2176 free noncrossing links. A star-pair basis has Gram I+J on the 26 pair indices, tensored with the 3x3 component identity. It is not orthogonal. Construct the dependency atlas, certify mixed derivatives between distinct groups, keep the correct Gram metric and handle exceptional interactions rather than treating individual spheres as independent. A sphere per block alone does not recover cross-block information. Full positivity and stationarity remain open.
