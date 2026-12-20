# CIPC160 — independent ordered mixed-derivative comparison and integer Krylov pilot

Status: source implementation, hosted results pending. CIPC158 and CIPC159 are still queued at the time of this submission. No production Hessian-action or Newton acceptance is inferred.

## Independent reconstruction

For right-exponential increments exp(s a + t b), the coefficient of st in a single factor is -<a,b> times that factor. For a positive orientation the linear coefficients are U a and U b; for a reversed orientation they are -a U* and -b U*. Multiply the four coefficient components (1,s,t,st) as a truncated two-variable quaternion polynomial. The mixed term of a product is A_st B + A_s B_t + A_t B_s + A B_st. This handles repeated links and both mixed occurrence orders, without a sparse Hessian or CIPC159's connector factorization.

A separate exact integer calculation on 1,536 synthetic quaternion words reproduced the explicit occurrence-pair expansion in every case and rejected omission of the same-occurrence term in 1,305 cases. This is a small algebra test, not an original-field acceptance receipt.

The committed audit performs:
- 108 interval mixed-word controls against explicit occurrence-pair expansion;
- independent mixed directional Wilson calculation on all 7,776 original plaquettes;
- full ordered connector-pair sums on four original faces, one per axis, 41,892 paths total, comparing to the factorized CIPC159 action contracted against a distinct test direction;
- negative sign controls. These comparisons use common interval primitives and common lifted vectors; they do not constitute independent reconstruction of every operator component or a separate blind reviewer.

## Krylov trial

Start from the exact projected dyadic negative midpoint of the enclosed constrained gradient. Four conjugate-gradient-style steps use dyadic midpoint quotients and exact zero-sum reprojection. The recurrence is an approximate search, not an exact CG proof. At each step the denominator must have a strictly positive interval lower endpoint. After the fourth step, apply the interval Hessian afresh to the exact rounded candidate x, not the recursive residual. The receipt reports the enclosed norm ||h+H_chart x||. Conditional on CIPC158's floor, the error to the exact **linearized** Newton solution is bounded by 320 times this residual. Directional clearance is checked on all 7,776 plaquettes for the exact candidate; the number certified, not a generic PASS label, determines whether all pass.

The audit and solver jobs are separate, with the solver dependent on the independent audit. A failed certificate cannot count as a passed target. No full-face independent action comparison, nonlinear Hessian variation bound, nearby stationary point, original-domain relative floor or continuum claim.

[Source](../tests/cipc160_action_krylov.py) · [CIPC159](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/194)
