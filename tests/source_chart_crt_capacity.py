"""Integer checks of source-chart Cauchy constants and conservative CRT capacity."""
from math import factorial

def ipow(x,n):
    assert n>=0
    y=1
    for _ in range(n):
        y*=x
    return y

for r,s,M in [(1,2,121),(1,4,14)]:
    a=4*s*s+3*r*r+12*r*s
    d=4*s*s-3*r*r
    assert d>0
    assert ipow(a,4)+ipow(d,4)<=M*ipow(d,4)
    assert ipow(a,4)+ipow(d,4)>(M-1)*ipow(d,4)
    print(f'CHART|radius={r}/{s}|norm_bound={a}/{d}|deficit_bound={M}|PASS')
beta=ipow(9,12)
limit=1<<4432
P=480
for label,x,n in [('symbolic',P,109),('weighted',P*beta,59)]:
    def twice_bound(k):
        return 2*ipow(2,2*k)*factorial(4*k)*ipow(x,k)
    a,b=twice_bound(n),twice_bound(n+1)
    assert a<limit and b>=(1<<4433)
    print(f'CRT|{label}|degree={n}|twice_bound_bits={a.bit_length()}|next_bits={b.bit_length()}|PASS')
for k in [0,1,2,4,16,64,100,110]:
    a=2*121*ipow(4,k)*beta
    assert a<limit
    print(f'BARE|degree={k}|twice_bound_bits={a.bit_length()}|PASS')
assert (2*ipow(2,4414)*beta).bit_length()==4454
print('CHART_CRT|symbolic_beta_separation=PASS|constrained_chart=OPEN')
