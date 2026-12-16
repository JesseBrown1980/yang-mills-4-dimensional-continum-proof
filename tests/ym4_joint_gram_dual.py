"""Exact sufficient separating-dual test for the restricted joint Gram system."""
from ym4_joint_gram_margin import geometry, source_targets
from ym4_gram_redistribution import E, N, DEN


def opposite(d):
    return tuple(-x for x in d)


def validate(t, offsets, n, sign):
    assert set(t)==set(offsets)
    for d,a in t.items():
        assert all(0<=i<n and 0<=j<n and v!=0 for (i,j),v in a.items())
        assert t[opposite(d)]=={(j,i):sign*v for (i,j),v in a.items()}


def dot(a,b):
    return sum(v*b.get(k,0) for k,v in a.items())


def dual_margin(real, imag, weights, groups, n):
    # Q = A^* y; each block repeats the corresponding offset multiplier.
    dim=len(weights);assert dim>0 and min(weights)>0
    reserve=[0]*dim
    for d,slots in groups.items():
        for bi,bj in slots:
            for (i,j),v in real[d].items():
                a,b=bi*n+i,bj*n+j
                reserve[a]+=(v if a==b else -abs(v))*weights[b]
            if imag is not None:
                for (i,j),v in imag[d].items():
                    a,b=bi*n+i,bj*n+j
                    assert a!=b
                    reserve[a]-=abs(v)*weights[b]
    return min(reserve)


def audit(real,imag,weights,target,geo,n):
    local,common,_=geo
    assert len(imag)==6 and len(weights)==7
    validate(real,common,n,1)
    for u,g in zip(imag,local):validate(u,g,n,-1)
    dims=[4*n]*6+[len(E)*n]
    assert [len(w) for w in weights]==dims
    h,b=target
    validate(h,common,n,1)
    for v,g in zip(b,local):validate(v,g,n,-1)
    margins=[dual_margin(real,u,w,g,n) for u,w,g in zip(imag,weights,local)]
    margins.append(dual_margin(real,None,weights[-1],common,n))
    obj=sum(dot(real[d],h[d]) for d in common)
    obj+=sum(dot(u[d],v[d]) for u,v,g in zip(imag,b,local) for d in g)
    return margins,obj


def accept_production(real,imag,weights):
    geo=geometry()
    margins,obj=audit(real,imag,weights,source_targets(DEN,geo),geo,N)
    assert min(margins)>=0 and obj<0
    return margins,obj


def controls():
    geo=geometry();local,common,_=geo;zero=(0,)*4
    real={d:{} for d in common};real[zero]={(i,i):2 for i in range(N)}
    imag=[{d:{} for d in g} for g in local]
    imag[0][zero]={(0,1):1,(1,0):-1}
    weights=[[1]*(4*N) for _ in local]+[[1]*(len(E)*N)]
    h={d:{} for d in common};h[zero]={(0,0):-1}
    b=[{d:{} for d in g} for g in local]
    b[0][zero]={(0,1):1,(1,0):-1}
    margins,obj=audit(real,imag,weights,(h,b),geo,N)
    assert min(margins)==1 and obj==0
    print('CONTROL|zero_pairing=%d|strict_separator=REJECT'%obj)
    h[zero][0,0]=-2
    margins,obj=audit(real,imag,weights,(h,b),geo,N)
    assert margins==[1,2,2,2,2,2,2] and obj==-2
    print('SYNTHETIC|dimensions=960x6,2640|margins=%s|pairing=%d|strict_separator=PASS'%(margins,obj))
    real[zero][0,0]=-1
    margins,obj=audit(real,imag,weights,(h,b),geo,N)
    assert min(margins)<0
    print('CONTROL|nonpositive_adjoint=REJECT')
    real[zero][0,0]=2
    margins,obj=audit(real,imag,weights,source_targets(DEN,geo),geo,N)
    assert min(margins)==1 and obj>0
    print('SOURCE|adjoint_PSD=PASS|pairing=%d|separator=REJECT'%obj)
    print('SCOPE|dual_acceptance_rule_only|production_separator_OPEN|global_C11_OPEN')

if __name__=='__main__':controls()
