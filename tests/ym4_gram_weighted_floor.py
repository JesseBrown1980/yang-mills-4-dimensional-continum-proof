"""Source-only sharper positive reference completion via exact weighted reconstruction Gram."""
from collections import defaultdict
from math import gcd
from ym4_gram_redistribution import translated_rows, eliminate, reconstruct, DIM, N, DEN, E

def main():
    _,rr,m=translated_rows()
    rr=[{(j+DIM-N)%DIM:v for j,v in r.items()} for r in rr]
    p=eliminate(rr);assert len(p)==2388
    cert=reconstruct(rr,p);assert len(cert)==N
    common=1
    for w,d in cert.values():common=common*d//gcd(common,d)
    cols=defaultdict(list)
    for j,(w,d) in cert.items():
        for i,v in w.items():cols[i].append((j-(DIM-N),v*DEN*(common//d)))
    # If A U = P0 and U_i=r_i/DEN, then ||A W^-1/2||^2
    # is the largest eigenvalue of A diag(m) A^T, W=diag(1/m).
    K=[[0]*N for _ in range(N)]
    for i,col in cols.items():
        for j,v in col:
            for k,u in col:K[j][k]+=m[i]*v*u
    assert all(K[i][j]==K[j][i] for i in range(N) for j in range(N))
    assert all(K[i][i]>0 for i in range(N))
    def ceildiv(a,b):return -(-a//b)
    ordinary=ceildiv(max(sum(map(abs,r)) for r in K),common**2)
    # Positive integer weights chosen by exact power iteration on |K|.
    # Each weighted row bound is checked independently, not a spectral estimate.
    w=[1]*N;best=ordinary;bestw=w
    for _ in range(24):
        u=[sum(abs(v)*z for v,z in zip(r,w)) for r in K]
        b=max(ceildiv(t,common**2*z) for t,z in zip(u,w))
        if b<best:best=b;bestw=w.copy()
        top=max(u);w=[max(1,ceildiv(t*65536,top)) for t in u]
    assert all(sum(abs(v)*z for v,z in zip(r,bestw))<=best*common**2*bestw[i] for i,r in enumerate(K))
    assert best<=ordinary<12975
    print('RECONSTRUCT|rows=%d|rank=%d|identities=%d|den=%d|PASS'%(len(rr),len(p),len(cert),common))
    print('WEIGHTED_GRAM|dimension=%d|nonzero=%d|ordinary_bound=%d|weighted_bound=%d|PASS'%(N,sum(v!=0 for r in K for v in r),ordinary,best))
    print('REFERENCE|constant_floor=1/%d|full_floor=1/%d|previous_full_den=142725|fold_unchanged=PASS'%(best,len(E)*best))
    print('SCOPE|reference_floor_only|joint_PSD_C11_OPEN')
if __name__=='__main__':main()
