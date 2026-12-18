# Review 105 — collective Fourier-nullspace jumps

Status: algebraic lemma and synthetic exact controls; production replay pending. No proof-node promotion.

Inherits Review 77 exact right inverse (scale 512) on the signed-equivariant Fourier image, and Reviews 96–98 guarded jumps. For admissible V, with F linear and FR=I on its image, P=I-RF obeys FP=0, P²=P, and P acts identically on ker F. If R=S/512, integer-scaled correction W=512V-SF(V) satisfies F(W)=0 and the scaled projector obeys W(W(V))=512W(V). These statements require the original mask and parity hypotheses. No orthogonality or PSD preservation is asserted.

For X with F(X)=T, X+sum c_i P(V_i) preserves T. For Hermitian blocks, maximize m subject to X+sum c_i P(V_i) >= mI blockwise; optionally freeze residual blocks by additional linear constraints. Rank and conditioning of the correction bank must be checked separately.

Review 104 reported ||I-UB||_infty < 1/392615274623. Conditional on that certificate, y=Bc+eta gives ||Uy-c|| <= epsilon||c||+||U eta||. This is not independent replay of Review 104.

Synthetic control: F(x)=sum x_i, R(s)=(s,0,...,0). Exact BigInt basis tests executed in an independent JS calculation (not repository proof runtime): n=27,64,81,243, respectively 27,64,81,243 basis vectors checked for FP=0 and P²=P, all passed. Nullity n-1, not n independent corrections. This is a toy control only. The companion integer Python reference is supplied for replay; hosted execution pending.

Production gates: authenticate Review 77 and Review 104 payloads; construct admissible seed banks of 27/64/81/243 independent directions after projection; check rank, exact fold including zeros, residual guard, interval spectral floors and matched runtime. Radial sampling is a candidate generator, not physical geometry. Do not confuse evolution powers with optimizer secants. Joint PSD, global C=11 and continuum gap remain OPEN.
