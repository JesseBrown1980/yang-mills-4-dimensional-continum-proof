"""Conditional Wilson pair dual and rare-complement second-moment budget."""
from wilson_pair_variance import R, BETA, evaluate, floor, ceil

SCALE=10**12

def dual_interval(c,ec,v,ev,w):
    # Multiplication by a signed coefficient reverses covariance endpoints.
    a,b=2*w*(c-ec),2*w*(c+ec)
    if b<a:a,b=b,a
    return a-w*w*(v+ev),b-w*w*(v-ev)

def rare_budget(blocks):
    assert blocks>=1
    # Two replicas, at most 'blocks' fixed adjacent pairs each.
    delta=R(2*blocks,1<<86)
    T=128
    # E[Y^2 1_B] <= T^2 delta + (T+1/2) exp(-(2T-193)).
    assert 10*(2*T-193)//7==90
    moment=T*T*delta+R(2*T+1,2*(1<<90))
    return delta,moment,6*moment

def main():
    assert 6000+4200+1470+343>12000
    for blocks,bits in ((1,68),(4,66),(25,63)):
        d,m,z=rare_budget(blocks)
        assert z<R(1,1<<bits)
        print(f'OMISSION|blocks_per_replica={blocks}|event={d.n}/{d.d}|second_moment={m.n}/{m.d}|dual={z.n}/{z.d}|dual_lt_2^-{bits}|PASS')
    rows=[]
    for m in (0,1,2,4,8):
        N=3**12;r=R(m,2*N)
        p=4+(1-r*r).div(1+r*r)
        q=(2*r).div(1+r*r)
        D=BETA*q*q
        v,e,c,ce,x,xe,vx,ve=evaluate(R(5),p,D,512)
        assert R(0)<vx-ve
        lo,hi=dual_interval(x,xe,vx,ve,R(1,8))
        rows.append((x,xe,lo,hi))
        print(f'LOCAL|m={m}|cov_1e12={floor(x-xe,SCALE)},{ceil(x+xe,SCALE)}|dual_w1over8_1e12={floor(lo,SCALE)},{ceil(hi,SCALE)}|PASS')
    x,xe,lo,hi=rows[0]
    assert R(0)<lo<=hi
    assert rows[-1][0]+rows[-1][1]<R(0)
    assert rows[-1][3]<R(0)
    # A negative witness coefficient helps the negative-covariance fixture,
    # but the same fixed coefficient cannot help both sign regimes.
    v,e,c,ce,x,xe,vx,ve=evaluate(R(5),R(5),R(0),512)
    assert dual_interval(x,xe,vx,ve,R(-1,8))[1]<R(0)
    assert hi<2*R(1,8)*(x-xe)
    print('CONTROLS|positive_flat_dual=PASS|negative_covariance_rotation=PASS|fixed_sign_obstruction=PASS|variance_penalty=PASS')
    print('SCOPE|local_exclusive_bank_only|actual_Gibbs_shell_expectation=OPEN')

if __name__=='__main__':main()
