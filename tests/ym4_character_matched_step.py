"""Exact matched sparse one-step line-minimization controls."""
from collections import defaultdict
from itertools import product
from ym4_character_fold import geometry, fold


def dot(a,b):
    return sum(v*b.get(k,0) for k,v in a.items())


def clean(a):
    return {k:v for k,v in a.items() if v}


def main():
    keys,P,labels,supports,_=geometry()
    ix={key:i for i,key in enumerate(keys)}
    cols=defaultdict(list)
    groups=defaultdict(list)
    for a,row in enumerate(P):
        groups[labels[a]].append(a)
        for u,v in row.items():cols[u].append((a,v))
    groups={c:sorted(g,key=lambda a:(sum(len(cols[u]) for u in P[a]),len(P[a]),a)) for c,g in groups.items()}
    def adj(y,mask):
        z=defaultdict(int)
        for (d,i,j),v in y.items():
            for X in supports[i]:
                Y=tuple(a+b for a,b in zip(X,d))
                if Y not in supports[j]:continue
                for a,t in cols[ix[X,i]]:
                    for b,w in cols[ix[Y,j]]:
                        if tuple(t^w for t,w in zip(labels[a],labels[b]))==mask:
                            z[a,b]+=v*t*w
        return clean(z)
    def forward(z):return fold(P,keys,[(a,b,v) for (a,b),v in z.items()])
    checks=better=equal=worse=0
    for mask in product(range(2),repeat=4):
        aa=groups[(0,)*4];bb=groups[mask]
        a,b=aa[0],bb[1];assert a!=b
        for sign in (1,-1):
            r=forward({(a,b):3,(b,a):3*sign});assert r
            # Exact matched line-minimizing directions on identical r.
            # 48 is the verified LCM of ordered-pair slot multiplicities.
            z={}
            for (d,i,j),v in r.items():
                m=sum(tuple(a+b for a,b in zip(X,d)) in supports[j] for X in supports[i])
                assert m>0 and 48%m==0
                z[d,i,j]=v*(48//m)
            a1=forward(adj(r,mask));a2=forward(adj(z,mask))
            def reduction(q):
                p=dot(r,q);s=dot(q,q);assert s>0
                rem={k:s*r.get(k,0)-p*q.get(k,0) for k in r.keys()|q.keys()}
                assert dot(rem,q)==0 and dot(rem,rem)==s*s*dot(r,r)-s*p*p
                return p*p,s
            x,y=reduction(a1);u,v=reduction(a2)
            better+=int(u*y>x*v);equal+=int(u*y==x*v);worse+=int(u*y<x*v)
            checks+=1
    assert checks==32
    print('MATCHED|probes=%d|preconditioned_better=%d|equal=%d|worse=%d|PASS'%(checks,better,equal,worse))
    print('SCOPE|raw_character_sparse_one_step_only|production_speed_comparison_OPEN')
if __name__=='__main__':main()
