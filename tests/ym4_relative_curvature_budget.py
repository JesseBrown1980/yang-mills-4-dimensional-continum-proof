"""Integer/rational audit of inherited relative curvature and signed face bounds."""
from ym4_integer_ratio import F, div, integer_power
from itertools import product
Q=F(685,81)
k0=F(2592,2303)

def kappa(d):
    return div(1, 1 - F(7225, 72) * d * d)

def loss(d):
    k=kappa(d)
    return div(d * d, 2)+194*k*k*(18*d+Q*k*(54*d+180*d*d))

def main():
    sums=[]
    for mu in range(4):
        coords=[]
        for z in product(range(-1,2),repeat=3):
            a=list(z);a.insert(mu,-1);coords.append(tuple(a))
        P=set(coords);pairs=set();boundary=0;area=0
        for x in P:
            for nu in range(4):
                if nu==mu:continue
                for sign in (-1,1):
                    y=tuple(v+(sign if j==nu else 0) for j,v in enumerate(x))
                    if y not in P:boundary+=1
                    elif sign==1:
                        pairs.add((x,nu));area+=sum(abs(x[j]) for j in range(nu+1,4))
        assert len(P)==27 and len(pairs)==54 and boundary==54
        assert 2*len(pairs)+boundary==162
        sums.append(area)
        print(f'FACE|axis={mu}|paired=54|boundary=54|tree_area_sum={area}|PASS')
    assert sums==[36,54,72,90]
    assert kappa(F(1,30))==k0
    old=div(F(1, 2), 194 * k0 * k0 * (1 + 27 * k0 * k0 * Q) * (24 + 162 * k0 * Q))
    direct=div(F(1, 2), 194 * k0 * k0 * (24 + 162 * k0 * Q))
    assert div(direct, old)>290
    d=F(1,190000);r=1-loss(d)
    assert r>F(515,1000) and div(d, old)>1175
    assert loss(F(1,180000))>F(1,2)
    # D3N weighted transfer using original off-block bound, recomputed at d.
    k=kappa(d); A=(1+27*k*k*Q)*(24*d+Q*k*(54*d+180*d*d)); off=32*A
    N=400
    weighted=div(F(1, 2), 194 * k * k)-div(115 * k * k + 2 * off, integer_power(N, 2))
    assert weighted>F(1,800)
    print(f'RELATIVE|old_delta={old}|direct_delta={direct}|new_delta={d}|floor_gt_515over1000|expansion_gt_1175|PASS')
    print(f'WEIGHTED|N={N}|floor_gt_1over800|PASS')
    print('SCOPE|conditional_on_D3L_D3M_CIPC155|restricted_angle_only|full_domain_OPEN')
if __name__=='__main__':main()
