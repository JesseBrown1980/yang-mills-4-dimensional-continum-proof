"""Exact matrix-free raw-character normal operator; sparse probe scope only."""
from collections import defaultdict
from itertools import product
from ym4_character_fold import geometry, fold, adjoint_entry
from ym4_gram_redistribution import sub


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
    checks=entries=slot_count=zero_checks=0
    for mask in product(range(2),repeat=4):
        aa=groups[(0,)*4];bb=groups[mask]
        a,b=aa[0],bb[1];assert a!=b
        for sign in (1,-1):
            r=forward({(a,b):3,(b,a):3*sign});assert r
            g=adj(r,mask);assert g
            assert all(g.get((j,i),0)==sign*v for (i,j),v in g.items())
            # Independently find every row that can contribute to either physical index.
            # Rows outside these sets cannot meet a nonzero Fourier coefficient.
            possible=set()
            for (d,i,j) in r:
                for Y in supports[j]:
                    X=sub(Y,d)
                    if (X,i) not in ix:continue
                    possible.update((a,b) for a,_ in cols[ix[X,i]] for b,_ in cols[ix[Y,j]])
            assert set(g)<=possible
            for i,j in possible:
                if tuple(a^b for a,b in zip(labels[i],labels[j]))!=mask:continue
                direct=adjoint_entry(P,keys,i,j,r)
                assert g.get((i,j),0)==direct
                zero_checks+=int(direct==0)
            q=forward(g)
            gg,qq=dot(g,g),dot(q,q)
            assert dot(r,q)==gg and gg>0 and qq>0
            # Exact line minimization of ||r - alpha F F* r||^2.
            # alpha = <r,q>/<q,q>; retain numerator only.
            rem={k:qq*r.get(k,0)-gg*q.get(k,0) for k in r.keys()|q.keys()}
            assert dot(rem,q)==0
            assert dot(rem,rem)==qq*qq*dot(r,r)-qq*gg*gg
            assert dot(rem,rem)<qq*qq*dot(r,r)
            wrong={k:qq*r.get(k,0)+gg*q.get(k,0) for k in r.keys()|q.keys()}
            assert dot(wrong,wrong)>qq*qq*dot(r,r)
            # The same real adjoint is copied seven times in the joint budget.
            if mask==(0,)*4 and sign==1:
                assert dot(r,{k:7*v for k,v in q.items()})==7*gg
            checks+=1;entries+=len(g);slot_count+=len(q)
    assert checks==32
    print('NORMAL|masks=16|parities=2|adjoint_energy_checks=%d|exact_line_minimizations=%d|negative_controls=%d|adjoint_entries=%d|normal_slots=%d|zero_entries_checked=%d|PASS'%(checks,checks,checks,entries,slot_count,zero_checks))
    print('SCOPE|raw_character_sparse_probes_only|full_projection_and_joint_PSD_OPEN')
if __name__=='__main__':main()
