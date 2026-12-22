# Wilson frame on the spatial 2³ torus: expected outputs (frozen before import)

Date: 2026-12-22.

The module's own predictions W1–W7 were **prospective**: they were frozen in the metatagging repository at `ca966f4` before the module existed (PR #26, merged at `fba9251`). Its outputs were then measured there, so the expected outputs below are a post-exploration replication of that run. This file and the module receipt are committed before the module, the test and the workflow; CI checks that order.

## To be imported, byte for byte, from metatagging `fba92512ed9cd897823db50e1878285e4f38ff39`

| File here | SHA-256 |
|---|---|
| `tests/wilson_frame/wilson_frame_exact.py` | `14c6900b494569af2daafa8c2782f13b45c3415a4e32374778f87cd8b596063f` |

## Frozen expected outputs

| Receipt | SHA-256 |
|---|---|
| `EXPECTED-YM4-WILSON-FRAME-L2-20261222.hbp` (module output; committed with this file) | `aac052a630277b2784e4ed6ed0feaea0409131c0fc48fbbbc9203849f565adb8` |
| `EXPECTED-YM4-WILSON-FRAME-TEST-20261222.hbp` (output of `tests/test_ym4_wilson_frame.py`) | `f6c9c6712688a28ea04efa059b9303dabd3109d6326ccb98bc00a00bd48f9378` |

The test must print, among others:

```
WILSON_FRAME_INDEPENDENT|kappa1_lt_beta_over_4=PROVED_TERMWISE|lower_edge_lt_beta^2/16_lt_9beta=YES|rank0_consistency_independent=YES|json=0
WILSON_FRAME_LOOSENESS|beta=1/10|exp_24beta_lt=1103/100|kappa1_sq_lt=1/1600|upper_edge_lt=1103/160000|proved_bound=9/10|factor_at_least=130|json=0
WILSON_FRAME_AXES|torus=4^4|signed_permutations=384|unit_squares=1536|invariant=YES|second_representation=sites|preferred_time_axis=NONE|json=0
WILSON_FRAME_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|orientation_rule=REJECTED|rejected=3/3|json=0
```

## Scope

- This is a consistency test of the strong-end bounds on one small torus, plus the frame operator the Wilson action defines.
- The R72 bound needs spatial sides divisible by 8, so it is not claimed on 2³.
- Fixed lattice spacing. The continuum mass gap is OPEN.
