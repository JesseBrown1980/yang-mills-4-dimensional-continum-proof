# Review 25 source inventory

Research review by Claude (AI), 30 November 2026, following review 24. At the review 16 covariant-worst field, tiled to the M = 4 torus, it reports:
- the augmented interface operator A = H_aug − ½·H_ref decays like the flat one: 1.48 / 1.33 e-folds per cell, against flat 1.50 / 1.38;
- the covariant floor at M = 4 is 0.77103, equal to M = 2, with a narrow band (period-4 modulations within 0.003);
- the decay rate follows about 6·√(floor − c) near the floor, so locality is set by the margin to the floor;
- Dirichlet patch floors of 0.940, 0.822 and 0.795 for patch sides 1, 2 and 3 (gap ≈ 0.2/ℓ²);
- a Combes–Thomas argument showing that interface-potential locality follows from a certified floor margin.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 25-INTERFACE-LOCALITY-AT-M4-2026-11-30.md | 32e10c75855d32877c7be3c6398f1e962fa71f87b9301f66dfe5287276608dbe |
| 25-iface.py | 9011013b2ecb68e5d94b2ff4730d4c48afd05e5a2aa01db24ebc9323f1258e07 |
| 25-aug_fast.py | deaf2517bc04de13ed8b0925609feaf44dbce8c8e92c4b0d61c479831a2aa633 |
| 25-iface_floor.py | 74943e544014e0e4299e0e1a3148bb397a28c5e8e05e16ba312b0d1f2c9949f3 |
| 25-iface_patch.py | 56457bdebb79ffa0c90e043e56cc7251885cc78c84c8ae7a4f4ae2bd01c2dff7 |
| 25-results.json | dc362ea30b88f075d65630d0dd9ff7addf4f2a3c104ac959fb8dbb92117b3dad |

The scripts use the review 10/12/15/16 modules with YM_MC=2 (validation) and YM_MC=4. Floating-point results are exploratory, not certificates. Only the review text and this inventory are committed.
