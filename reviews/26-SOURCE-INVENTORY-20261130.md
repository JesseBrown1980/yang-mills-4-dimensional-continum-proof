# Review 26 source inventory

Research review by Claude (AI), 30 November 2026, following review 25. It reports on gluing the relative floor H_aug ⪰ c·H_ref from patches:
- scalar (IMS) tents in Z-coordinates fail: the flat loss is about −350/(L+1)² relative to H0, because H0 on Z has condition number about 500;
- in H0-whitened coordinates the flat loss vanishes exactly, since E[I] = 0;
- at the hardest known field (tiled M = 4), whitened patch floors are 0.883 (one block) and 0.819 (2⁴ box), and the L = 2 gluing term is about −0.148;
- the resulting glued bound is about 0.65, against the true floor 0.771 and the target ½;
- H_ref differs from H0 by factors 0.45–2.27 at that field.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 26-GLUING-THE-RELATIVE-FLOOR-2026-11-30.md | 17194bc22261763144f62b8e3fbabd9b9882b3ebafd7124a251c44fbc963241c |
| 26-ims_flat.py | 073fdff14e905852ceaea3ba61c616c0704bfeabd47352d58237e73bb3586d93 |
| 26-ims_flat2.py | 0cb767e5e06b2398c7c859003677f2efdd24d3edbc9963539d512ba4fa6d89b2 |
| 26-iface_white.py | be981a60450b5989a137da9620ba45982b11192a9787c60cbe54c768cc3196f9 |
| 26-results.json | 375331cf2944d7e837a04cb34e69429f71ae15a264fe4363471f550510dc8272 |

The scripts use the review 25 operators (iface.py, aug_fast.py) and the review 10 flat tables, with YM_MC=4. Floating-point results are exploratory, not certificates. Only the review text and this inventory are committed.
