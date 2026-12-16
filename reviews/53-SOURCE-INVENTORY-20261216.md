# Review 53 source inventory

AI review (Claude), 16 December 2026: the harmonic (constant-field) magnetic slope C_h of YM4-27S at leading order.

## In this tree

Integer-only; passes `scripts/no_float_gate.py`.

- **Checker:** `tests/ai_review53_harmonic_lower_bound.py`. It certifies **C_h ≥ 10.310612** in exact integer arithmetic, from the VOL14-C path definition alone:
  - an explicit Gaussian-integer witness in the block space Z;
  - a Pythagorean momentum, tan(k_j/2) = 5404/3839, −6785/3664, −1123/1805, 494/1405;
  - the all-equal sign pattern;
  - an exact Rayleigh quotient of 10.3106124011… (an 83-digit over 82-digit fraction).
- **Receipt and workflow:** frozen receipt `reviews/53-EXPECTED-HARMONIC-LOWER-BOUND-20261216.hbp`; workflow `.github/workflows/ai-review53-harmonic-lower-bound.yml`.
- **Negative tests:** each was run once by hand and is not part of the workflow.
  - Breaking one face sum of the witness fails the Z-membership check.
  - Zeroing one inner link value drops the quotient below the target.
- **Cross-check:** the same witness evaluated through the out-of-tree symbol data below gives the identical fraction.

## Outside this tree

These scripts use floating point, numpy/scipy or `fractions`. They are kept in the project and pinned here, following reviews 44–48. They are numerical evidence, not certificates, apart from the exact symbol data and `cert_lower.py`.

- **Dependencies:** they import the project's `reviews/15-bgH.py` (as `bgH.py`, with `YM_MC=3`) and `reviews/52-census52.py` (as `census52.py`).
- **Paths:** they use absolute working paths and need editing to rerun.

| Project file | Purpose | SHA-256 |
|---|---|---|
| 53-symbol_exact.py | Exact integer symbol: H₀ and six plane forms, 33 offsets, Mc = 3 block rows | eaf3b05d3438598d62678a1219e90e18a7d8a060a83616fefa8b63bc4be66ae5 |
| symbol_exact.npz (output; not uploaded, rebuilt by the line above) | Integer symbol data | 1e2a6c352641614daddbdb2db53477c2c0816b56ff7acf135f3a03e2f3ac2090 |
| 53-symb.py | Floating-point evaluator of the integer symbol | d8b38e80f5844ee6ad9e7a2c94607f74e9f189fda8826e979db691bfdded69f3 |
| 53-laneA_scan.py | 10⁴ momentum grid, all 64 aligned patterns | 97bd901e2f6219720292277d71d869970c19b34cdda531678e216ab5b2e24ca6 |
| 53-laneA_refine2.py | Per-pattern refinement | fe185dbff60e0355410cfb399c322f9aa6ee21e6f9cc194acd03cb077b1da8bb |
| 53-laneA_F.py | Refinement of F(k) = max over patterns | 430b7453e4d4f3ee341146a8d78e74a603aace96a6a7db4ecc25c2d31d523e5e |
| 53-laneB.py | General colour patterns: alternating ascent | f6296493c5e3631fd22cf06e893d95165b41314e9ee5328ea22f76f03f1d6287 |
| 53-split_sdp.py | Per-plane relaxation C_split(k), Frank–Wolfe with feasible primal | 00d2729eab6da9f1ddda8d96713d70b767f2faf997ce60e4fe690cb08811a89b |
| 53-split_scan.py | C_split over 136 momenta | 0ef0fa25434cc2f10d63e9309d73128c58e06520978e7308da623e91ed342d1e |
| 53-cert_lower.py | Exact lower bound from the symbol data (Fraction) | 354c2ef503a6349f40b58d1f9ab0fbe3a1e2f66b1ce418453e6fcec89addc93a |
| 53-export_witness.py | Witness exported in link coordinates for the in-tree checker | 32734fe9d85773bf6931b63e0c593e76dfb209353e3b691dc34b9c31c6f0160f |
| 53-recheck_box.py | Corrected momentum-box estimate (whitened frame) | 557e43603fef915e9d7feab61ba520d025db0451a03375cb411a38d30e785622 |
| bgH.py (copy of 15-bgH.py with one docstring line changed) | Geometry and float Hessian | 1717b7f7debdb16f0eefb6eb84d9659e83bdc541f4dddea5519b6811729cff5e |
| 52-census52.py | Path census (Fraction) | c5033a5ba0160f1fa7a76d1ae09d8770ab322d07c9a2a0258e3ef98f37aec757 |
