"""Joint factor/Fourier acceptance mechanics. Synthetic controls, no C=11 certificate."""
from collections import defaultdict, Counter
from itertools import combinations
from ym4_character_fold import geometry, fold
from ym4_character_sparse_psd import verify, factor_product
from ym4_circle_gram_lift import rows, matrices, packed, DEN, N
from ym4_gram_redistribution import sub
from ym4_anchor_family import BITS, walsh


def clean(x):return {k:v for k,v in x.items() if v}


def topology(labels):
    groups=[]
    for p in list(combinations(range(4),2))+[None]:
        g=defaultdict(list)
        for i,c in enumerate(labels):
            g[c if p is None else tuple(c[j] for j in range(4) if j not in p)].append(i)
        groups.append(list(g.values()))
    return groups


def collect(P,keys,labels,certs):
    """All matrices at one positive common denominator; verify every block first."""
    groups=topology(labels);assert len(certs)==7
    real=defaultdict(int);imag=[]
    for p,(blocks,cs) in enumerate(zip(groups,certs)):
        assert len(blocks)==len(cs)
        re=[];im=[]
        for ix,(a,columns,weights,lden,dden) in zip(blocks,cs):
            assert verify(len(ix),a,1,columns,lden,weights,dden)
            for (i,j),(x,y) in a.items():
                u,v=ix[i],ix[j]
                if x:
                    assert labels[u]==labels[v]
                    re.append((u,v,x))
                if y:
                    assert p<6
                    im.append((u,v,y))
        for k,v in fold(P,keys,re).items():real[k]+=v
        if p<6:
            m,n=list(combinations(range(4),2))[p]
            for k in range(4):
                imag.append(fold(P,keys,[(u,v,y*walsh((labels[u][m]^labels[v][m]^1,labels[u][n]^labels[v][n]^1),k)) for u,v,y in im]))
    return clean(real),imag


def equal(got,target,den,tden):
    assert type(den) is int and type(tden) is int and den>0 and tden>0
    assert len(got[1])==len(target[1])==24
    return all({k:tden*v for k,v in clean(a).items()}=={k:den*v for k,v in clean(b).items()} for a,b in zip([got[0]]+got[1],[target[0]]+target[1]))


def original_target():
    """Independent original stencil at all four anchors, not a candidate-derived target."""
    real=defaultdict(int);imag=[]
    for _,bs,signed in rows():
        pairs,_=matrices(signed);q=defaultdict(int)
        for i,j,v in packed(pairs[0],4*N):real[sub(bs[j//N],bs[i//N]),i%N,j%N]+=11*v
        for k in range(4):
            q=defaultdict(int)
            rotated,_=matrices([a[k:]+a[:k] for a in signed])
            for i,j,v in packed(rotated[1],4*N):q[sub(bs[j//N],bs[i//N]),i%N,j%N]-=v
            imag.append(clean(q))
    return clean(real),imag


def verify_production(certs,den):
    keys,P,labels,_,_=geometry()
    return equal(collect(P,keys,labels,certs),original_target(),den,DEN*DEN)


def reject(fn):
    try:return not fn()
    except AssertionError:return True


def main():
    keys,P,labels,supports,offsets=geometry();groups=topology(labels)
    assert len(offsets)==405 and sum(map(len,groups))==40
    kinds=Counter(tuple(sorted(v)) for v in supports.values())
    attainable=sum(na*nb*len({sub(y,x) for x in a for y in b}) for a,na in kinds.items() for b,nb in kinds.items())
    assert attainable==6086448
    # Synthetic rank-one block factors. Independently expand each factor to
    # monomial coordinates, then form its outer product, rather than folding A.
    certs=[];rr=defaultdict(int);ii=[]
    for p,blocks in enumerate(groups):
        cs=[];zs=[defaultdict(int) for _ in range(4)]
        for ix in blocks:
            col={0:(2,0)}
            if p<6:
                b=next(j for j,u in enumerate(ix) if labels[u]!=labels[ix[0]])
                col[b]=(0,3)
            w=[1];a=factor_product(len(ix),[col],w);cs.append((a,[col],w,1,1))
            # Independently construct each anchor by a signed real diagonal
            # congruence and, for reversed orientation, complex conjugation.
            for k,(s,t) in enumerate(BITS):
                mono=defaultdict(lambda:[0,0])
                for j,(x,y) in col.items():
                    if p<6:
                        m,n=list(combinations(range(4),2))[p];c=labels[ix[j]]
                        sign=(-1 if (c[m]*s+c[n]*t)%2 else 1)
                        x*=sign;y*=sign*(-1 if (s+t)%2 else 1)
                    for u,v in P[ix[j]].items():mono[u][0]+=x*v;mono[u][1]+=y*v
                for u,(x,y) in mono.items():
                    X,i=keys[u]
                    for v,(a,b) in mono.items():
                        Y,j=keys[v];key=(sub(Y,X),i,j)
                        if k==0:rr[key]+=x*a+y*b
                        zs[k][key]+=y*a-x*b
        certs.append(cs)
        if p<6:ii.extend(clean(z) for z in zs)
        else:assert all(not clean(z) for z in zs)
    synthetic=(clean(rr),ii);got=collect(P,keys,labels,certs)
    assert equal(got,synthetic,7,7)
    assert not equal(got,synthetic,8,7)
    # An omitted zero constraint must not be ignored.
    extra=next((sub(y,x),i,j) for i in supports for j in supports for x in supports[i] for y in supports[j] if (sum(map(abs,sub(y,x)))>2 or max(map(abs,sub(y,x)))>1) and (sub(y,x),i,j) not in got[0])
    bad=got[0].copy();bad[extra]=1;assert not equal((bad,got[1]),synthetic,7,7)
    for p in range(24):
        bad=[a.copy() for a in got[1]];k=next(iter(bad[p]));bad[p][k]+=1
        assert not equal((got[0],bad),synthetic,7,7)
    a,L,w,l,d=certs[0][0];bad=a.copy();bad[0,0]=(bad[0,0][0]+1,0)
    broken=[c.copy() for c in certs];broken[0][0]=(bad,L,w,l,d)
    assert reject(lambda:collect(P,keys,labels,broken))
    target=original_target();assert not equal(got,target,7,DEN*DEN)
    print('JOINT|blocks=40|offsets=%d|attainable_slots=%d|synthetic_joint_equal=PASS|anchors=24|corruptions=27|PASS'%(len(offsets),attainable))
    print('SOURCE|real_nonzeros=%d|imag_nonzeros=%d|synthetic_vs_original=REJECT'%(len(target[0]),sum(map(len,target[1]))))
    print('SCOPE|joint_all_anchor_gate_controls_only|production_PSD_OPEN')
if __name__=='__main__':main()
