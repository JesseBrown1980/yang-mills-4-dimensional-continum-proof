#!/usr/bin/env python3
"""CIPC192: exact rational arithmetic for the inherited Wilson rarity moment bound.
Analytic input: VOL12 CB-ORIENT, original even periodic Wilson law.
No Gibbs integral or shell overlap evaluated here.
"""
from fractions import Fraction as F
from math import factorial

def req(ok, name):
    if not ok:
        raise ValueError(name)

# exp(7/10)>2 by its cubic Taylor polynomial.
exp_lower = sum(F(7,10)**i/factorial(i) for i in range(4))
req(exp_lower>2, 'exponential comparison')
print(f'CIPC192_EXP|taylor_cubic={exp_lower}|greater_than_2=YES|PASS')
for k in (3,6,9,12,15,18):
    n=3**k; beta=n*n; d=3
    A=(24*(d*n)**3)**4
    B=A.bit_length()
    s=(7*B+9)//10
    c=F(48,d*d)+s
    C=-(-c.numerator//c.denominator)
    req(A<2**B and F(s)>=F(7*B,10), 'cap prefactor')
    req(F(C,beta)>F(48,d*d*beta) and C<2*beta, 'threshold in theorem scope')
    U=F(C*C+2*C+2,4*beta*beta)
    U0=min(U,F(1,4))
    gain=(F(1,4)/U0)
    print(f'CIPC192_MOMENT|k={k}|beta={beta}|cap_den={d*n}|prefactor_bits={B}|shift={s}|C={C}|source_variance_upper={U0}|gain_floor={gain.numerator//gain.denominator}|PASS')
    if k==12:
        req(C==193 and U==F(37637,319065772307490039453444), 'production bound')
        T=128; R=128
        req(2*T>C, 'clipping threshold')
        error=F(R,2**(2*T-C))
        req(error==F(1,2**56), 'paired error')
        req(U<F(1,8*10**18), 'production rational ceiling')
        print(f'CIPC192_CLIP|beta={beta}|C={C}|T={T}|witness_range={R}|scaled_variance_upper={F(C*C+2*C+2,4)}|dual_error_upper={error}|PASS')
print('CIPC192_SCOPE|arithmetic=EXACT|rarity_theorem=IMPORTED|source_variance=ANALYTIC_UPPER|positive_beta_overlap=NOT_EVALUATED|uniform_mass_gap=OPEN')
