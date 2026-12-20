"""Integer fold redistribution and exact necessary budget controls, not a PSD certificate."""
from collections import defaultdict
from math import gcd,isqrt
from ym4_gram_redistribution import E,IX,DIM,N,DEN,translated_rows,eliminate,rows,matrices,sub
from ym4_circle_gram_lift import packed
F=142725
W=44*F

def null_basis(rr):
    piv=eliminate(rr);free=sorted(set(range(DIM))-piv.keys());out=[]
    for k in free:
        x={k:1}
        for j in sorted(piv,reverse=True):
            r=piv[j][0];v=sum(t*x.get(i,0) for i,t in r.items() if i!=j)
            if v:
                a=r[j];g=gcd(v,a);a//=g;v//=g
                x={i:a*t for i,t in x.items()};x[j]=-v
                g=0
                for t in x.values():g=gcd(g,t)
                x={i:t//g for i,t in x.items()}
        assert x[k]!=0 and all(i not in free or i==k for i in x)
        assert all(sum(t*x.get(i,0) for i,t in r.items())==0 for r in rr)
        assert all(i>=N for i in x)
        out.append(x)
    assert len(out)==252
    return free,out

def pairs():
    p=defaultdict(list)
    for X in E:
        for Y in E:p[sub(Y,X)].append((IX[X],IX[Y]))
    return p

def distribute(v,ws):
    # All weights positive. Round magnitudes down, place residual on max capacity.
    S=sum(ws);a=[abs(v)*w//S for w in ws]
    k=max(range(len(ws)),key=lambda i:ws[i]);a[k]+=abs(v)-sum(a)
    a=[x if v>=0 else -x for x in a];assert sum(a)==v
    return a

def main():
    _,rr,m=translated_rows();ds=[0]*DIM
    for r,k in zip(rr,m):
        assert 44%k==0
        for i,v in r.items():ds[i]+=44//k*v*v
    D=W*DEN*DEN
    g=[v*F+44*DEN*DEN*(1-(11 if i<N else 0)) for i,v in enumerate(ds)]
    assert min(g)>0
    pp=pairs();free,nb=null_basis(rr)
    print('NULL|dimension=%d|unit_vectors=%d|max_support=%d|PASS'%(len(nb),sum(len(x)==1 for x in nb),max(map(len,nb))),flush=True)
    inv=defaultdict(list)
    for k,x in enumerate(nb):
        for i,t in x.items():inv[i].append((k,t))
    norm=[sum(t*t for t in x.values()) for x in nb]
    agg=defaultdict(int);agg_w=defaultdict(int);all_folds=0
    for plane,blocks,signed in rows():
        B=defaultdict(int);nat=defaultdict(int);weighted=defaultdict(int)
        for i,j,v in packed(matrices(signed)[0][1],4*N):
            a=IX[blocks[i//N]]*N+i%N;b=IX[blocks[j//N]]*N+j%N
            B[sub(blocks[j//N],blocks[i//N]),i%N,j%N]+=v;nat[a,b]+=v
        B={k:v for k,v in B.items() if v};all_folds+=len(B)
        for (d,i,j),v in B.items():
            rev=(tuple(-x for x in d),j,i);assert B[rev]==-v
            agg[d,i,j]+=abs(v)
            if (d,i,j)>rev:continue
            ps=[(x*N+i,y*N+j) for x,y in pp[d]];ws=[isqrt(g[a]*g[b]) for a,b in ps]
            assert min(ws)>0
            for (a,b),z in zip(ps,distribute(v,ws)):
                if z:weighted[a,b]=z;weighted[b,a]=-z
        replay=defaultdict(int)
        for (a,b),v in weighted.items():
            assert weighted[b,a]==-v
            replay[sub(E[b//N],E[a//N]),a%N,b%N]+=v
            agg_w[a,b]+=abs(v)
        assert {k:v for k,v in replay.items() if v}==B
        # Necessary compression tests on the exact nullspace of the translated rows.
        for name,T in [('natural',nat),('weighted',weighted)]:
            mixed=defaultdict(int);nn=defaultdict(int)
            for (a,b),v in T.items():
                if not v:continue
                for k,t in inv[a]:mixed[k,b]+=t*v
            for (k,b),v in mixed.items():
                for l,t in inv[b]:nn[k,l]+=v*t
            best=None
            for (k,b),v in mixed.items():
                if not v:continue
                n=(W*v)**2;d=(D//F)*norm[k]*g[b]
                if best is None or n*best[1]>d*best[0]:best=(n,d,k,b,v)
            if best is None:
                print('MIXED|plane=%d%d|method=%s|null_annihilated=PASS'%(plane+(name,)),flush=True)
                continue
            n,d,k,b,v=best
            print('MIXED|plane=%d%d|method=%s|free=%d|coordinate=%d|squared_floor=%d|numerator=%d|denominator=%d|C11=%s'%(plane+(name,free[k],b,n//d,n,d,'REJECT' if n>121*d else 'NOT_REJECTED')),flush=True)
            vals=[(v,k,l) for (k,l),v in nn.items() if v]
            print('NULL_COMPRESSION|plane=%d%d|method=%s|nonzero=%d'%(plane+(name,len(vals))),flush=True)
            if vals:
                best=None
                for v,k,l in vals:
                    n=(F*v)**2;d=DEN**4*norm[k]*norm[l]
                    if best is None or n*best[1]>d*best[0]:best=(n,d,k,l,v)
                n,d,k,l,v=best
                print('NULL_PAIR|plane=%d%d|method=%s|free=%d,%d|squared_floor=%d|numerator=%d|denominator=%d|C11=%s'%(plane+(name,free[k],free[l],n//d,n,d,'REJECT' if n>121*d else 'NOT_REJECTED')),flush=True)
        print('FOLD|plane=%d%d|coefficients=%d|weighted_entries=%d|exact=PASS'%(plane+(len(B),len(weighted))),flush=True)
    uniform=0
    for (d,i,j),v in agg.items():
        ps=[(x*N+i,y*N+j) for x,y in pp[d]]
        if any((W*v)**2>121*len(ps)**2*g[a]*g[b] for a,b in ps):uniform+=1
    fails=sum((W*v)**2>121*g[a]*g[b] for (a,b),v in agg_w.items())
    assert all((W*v)**2<=g[a]*g[b] for (a,b),v in agg_w.items())
    print('ENTRYWISE|plane_coefficients=%d|distinct_folded=%d|uniform_rejected_keys=%d|weighted_entries=%d|weighted_C11_rejected=%d|weighted_C1_entrywise=PASS'%(all_folds,len(agg),uniform,len(agg_w),fails),flush=True)
    print('SCOPE|necessary_budget_controls_only|global_C11_OPEN')
if __name__=='__main__':main()
