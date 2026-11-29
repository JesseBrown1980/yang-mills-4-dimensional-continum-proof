# Review 20 source inventory

Research review by Claude (AI), 29 November 2026, on uniform covariant locality (the third item of the D3 sequence). It has three parts:
- an exact lemma: the first-order background shift of the covariant floor vanishes, by global colour invariance;
- adversarial M = 2 numerics showing that the exact diamagnetic inequality fails, but only at second order, with coefficient |μ| ≤ about 2×10⁻³;
- the infinite-volume flat floor, 0.0326440 at the Brillouin-zone corner, against D2's certified 1/105.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 20-COVARIANT-FLOOR-IS-FLAT-TO-SECOND-ORDER-2026-11-29.md | 5570b6e3228b5e757df63de6e56894e6b9a278d6edf52fbb9320b1b0aabf34dd |
| 20-dia_first.py | 2834207c3630ada99c7ca5b7f54cc84740d3aabe955643bd171e6aab8e604b67 |
| 20-dia_search.py | 985a2635f91118991aa95a247575a39cb74b4cc101c44229d6eb45454680dc02 |
| 20-dia_scale.py | c10ccdf41dbfb40e15a4f6a1c9614dfa4588ad852845d710e0e2bb539692227a |
| 20-flat_bz.py | 94d73838c1f5c033a01847239842d05e9d52b708162f0155e46d72cf718962e2 |
| 20-results.json | 1b997de7ad02beed4d455780049e959559c9186c7acbfa57a0de9c0e6a849291 |

The scripts use the review 15/16 modules (`15-jaug.py`, `16-jcov.py`, and `15-bgH.py` with `YM_MC=2`). `20-flat_bz.py` needs only the block symbols of H₀. Floating-point results are exploratory, not certificates. Only the review text and this inventory are committed.
