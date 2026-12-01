# Review 28 source inventory

Research review by Claude (AI), 30 November 2026, following review 27. It asks whether the gluing term of the localized relative-floor certificate can be bounded:
- block-norm (Schur) envelopes from exact block columns give 1.07, about 7× the true 0.148, so they cannot certify it;
- a local window-SOS split gives g_W = 0.319 with side-2 windows (long-range pairs not covered) and 0.233 with side-3 windows (all pairs covered);
- the resulting two-level local bound is about 0.57 − 0.23ε at the hardest known field, with a wrap-around caveat at M = 4.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 28-CERTIFYING-THE-GLUING-TERM-2026-11-30.md | cac3caff88d869007af6c89e2e2f9be6d0ac4636a94f1f2c211756cdb3f91c0a |
| 28-env_cols.py | e9bce3e52f86e9e06b817c82552d832c4e75f70cead6428a3ea22a6ee513ab5c |
| 28-win_sos.py | 1c50158d58ec1d276907d8f3cd467233c332fd332292c0ed41f5ed7d7b921ef7 |
| 28-results.json | 1b5a5a8195c9555e107162244e742b771f207cb656b48d6f4cac8e46ca63807d |

The scripts use the review 25–27 operators with YM_MC=4. Floating-point results are exploratory, not certificates. Only the review text and this inventory are committed.
