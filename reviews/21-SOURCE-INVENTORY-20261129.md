# Review 21 source inventory

Research review by Claude (AI), 29 November 2026, on uniform covariant locality. It shows that the D1 floor and the D2 conjugation envelope lift to every tree-gauge background through cancellation-free absolute envelopes, at a slower weight rate, conditional on a face factor κ. The certificate this review suggests is implemented in the same pull request as the integer checker `tests/ym4_vol14d3l_covariant_locality.py` (VOL14-D3L). The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 21-UNIFORM-COVARIANT-LOCALITY-FROM-PRE-CANCELLATION-ENVELOPES-2026-11-29.md | 4dddf99c6fac438b92efeaf191e801289ce49e4158f6e2ae74df252bcc56798a |
| 21-cov_env.py | 92e0f7f9450043a17dd01aa25514f35510da4ac57eb895bbbab0ce656b0f148a |
| 21-face_factors.py | d6e4fc8b3387e15f73d15a2a8d57e33e644c04318be5fe03d079ec85f403b917 |
| 21-results.json | 5d522e6dd719823e187cbf28f3f387319a09ce132eee1c3c57bc3c8d621a6a9c |

`21-cov_env.py` imports the repository checkers for D1 and D2 and evaluates the folded Perron roots in floating point. `21-face_factors.py` uses the review 15/16 modules with `YM_MC=2`. Floating-point results are exploratory; the exact statements are those of VOL14-D3L. Only the review text and this inventory are committed.
