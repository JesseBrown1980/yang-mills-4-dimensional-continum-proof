"""Integer/rational operator norm bounds for uniform Fourier repair.
No numerical eigensolver and no production PSD assertion.
"""
from collections import defaultdict, Counter
from math import gcd
from ym4_anchor_character_assembly import make_basis, expand
from ym4_gram_redistribution import sub


def gram_bound(rows, weights, divisors):
    cols = defaultdict(list)
    for i, row in enumerate(rows):
        for j, v in row.items():
            cols[j].append((i, v))
    peak_num, peak_den = 0, 1
    for i, row in enumerate(rows):
        g = defaultdict(int)
        for k, v in row.items():
            for j, w in cols[k]:
                g[j] += v*w*weights[k]
        num, den = sum(map(abs, g.values())), divisors[i]
        if num*peak_den > peak_num*den:
            peak_num, peak_den = num, den
    g = gcd(peak_num, peak_den)
    return peak_num//g, peak_den//g


def main():
    keys, _, maps, signs, chars, piv = make_basis()
    P = [r for p in piv for _, r in sorted(p.items())]
    n = len(P)
    assert n == 4672
    starts = [0]
    for p in piv:
        starts.append(starts[-1] + len(p))
    W = []
    for i in range(n):
        blocks = expand({i: 1}, maps, signs, chars, piv)
        W.append({starts[c]+j:v for c,b in enumerate(blocks) for j,v in b.items()})
    assert sum(map(len,W)) == 99456
    for A,B in ((P,W),(W,P)):
        for i,r in enumerate(A):
            acc=defaultdict(int)
            for j,v in r.items():
                for k,w in B[j].items():
                    acc[k]+=v*w
            assert {k:v for k,v in acc.items() if v} == {i:16}
    d = [sum(v*v for v in r.values()) for r in P]
    assert min(d)>0
    # P0 = diag(d)^(-1/2) P, W0=P0^-1=(W/16) diag(d)^(1/2).
    # P0 P0^T is similar to diag(d)^(-1) P P^T.
    p0 = gram_bound(P,[1]*n,d)
    w0 = gram_bound(W,d,[256]*n)
    p = gram_bound(P,[1]*n,[1]*n)
    w = gram_bound(W,[1]*n,[256]*n)
    assert (p0,w0,p,w)==((600,11),(80,1),(4368,1),(3,4))
    def show(x):return str(x[0]) if x[1]==1 else "%d/%d"%x
    print(f'NORM|dimension={n}|inverse_identities={2*n}|raw_P_squared_upper={show(p)}|raw_W_squared_upper={show(w)}|normalized_P_squared_upper={show(p0)}|normalized_W_squared_upper={show(w0)}|PASS')
    supports=defaultdict(list)
    for X,i in keys:supports[i].append(X)
    kinds=Counter(tuple(v) for v in supports.values());hist=Counter()
    for a,na in kinds.items():
        for b,nb in kinds.items():
            for m in Counter(sub(y,x) for x in a for y in b).values():hist[m]+=na*nb
    assert sum(hist.values())==6086448
    assert sum(m*v for m,v in hist.items())==n*n
    print(f'SLOTS|attainable={sum(hist.values())}|ordered_pairs={n*n}|min_multiplicity={min(hist)}|max_multiplicity={max(hist)}|PASS')
    # The exact rational gate compares squared margins; no square roots.
    # If ||E||_F <= B sqrt(s), a strict margin t is retained when t^2 > B^2 s.
    def gate(t,s,B):
        a,b=t;c,d=s;e,f=B
        assert b>0 and d>0 and f>0
        return a>0 and c>=0 and a*a*f*f*d>e*e*c*b*b
    checks=0
    for B in (w,w0):
        a,b=B
        for den in (1,7,48,86016):
            s=(1,den*den);t=(a,b*den)
            assert gate((a+b,b*den),s,B)
            assert not gate(t,s,B)
            assert not gate((a-b,b*den),s,B)
            assert not gate((-a,b*den),s,B)
            checks+=4
    print(f'MARGIN|strict_rational_controls={checks}|boundary_rejected=PASS|negative_margin_rejected=PASS')
    print('SCOPE|operator_bounds_and_sufficient_repair_margin_only|production_PSD_OPEN')
if __name__=='__main__':main()
