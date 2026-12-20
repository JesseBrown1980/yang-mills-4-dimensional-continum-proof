"""Exact rational sparse Hermitian PSD factor verification on production block sizes.
Synthetic fixtures only, not a production feasible Gram certificate.
"""
from collections import defaultdict
from itertools import combinations
from ym4_character_fold import geometry


def entries_valid(a,n):
    return all(type(i) is int and type(j) is int and 0<=i<n and 0<=j<n and type(x) is int and type(y) is int and (x or y) for (i,j),(x,y) in a.items())


def factor_product(n,columns,weights):
    z=defaultdict(lambda:[0,0])
    for col,w in zip(columns,weights):
        assert type(w) is int and w>=0
        assert all(type(i) is int and 0<=i<n and type(x) is int and type(y) is int and (x or y) for i,(x,y) in col.items())
        if not w:continue
        for i,(x,y) in col.items():
            for j,(u,v) in col.items():
                z[i,j][0]+=w*(x*u+y*v)
                z[i,j][1]+=w*(y*u-x*v)
    return {k:tuple(v) for k,v in z.items() if any(v)}


def verify(n,a,aden,columns,lden,weights,dden):
    assert type(n) is int and n>0
    assert all(type(d) is int and d>0 for d in (aden,lden,dden))
    assert len(columns)==len(weights) and entries_valid(a,n)
    assert all(type(w) is int and w>=0 for w in weights)
    z=factor_product(n,columns,weights)
    # Check full union, including entries absent from one or both sparse dictionaries.
    scale=lden*lden*dden
    return {k:(scale*x,scale*y) for k,(x,y) in a.items()}=={k:(aden*x,aden*y) for k,(x,y) in z.items()}


def reject(fn):
    try:return not fn()
    except AssertionError:return True


def main():
    _,_,labels,_,_=geometry()
    groups=defaultdict(int)
    for c in labels:groups[c]+=1
    dims=[]
    for m,n in combinations(range(4),2):
        d=defaultdict(int)
        for c,k in groups.items():d[tuple(c[j] for j in range(4) if j not in (m,n))]+=k
        dims.extend(d.values())
    dims.extend(groups.values())
    assert len(dims)==40 and sum(dims)==7*4672
    checks=entries=cols=0
    for n in dims:
        # Sparse integer factors deliberately leave the final row null and
        # include imaginary off-diagonal terms and a zero-weight column.
        L=[{i:(2,0),i+1:(1,1)} for i in range(n-2)]+[{n-1:(1,2)}]
        w=[1+i%5 for i in range(n-2)]+[0]
        # Independent construction from the two-entry columns, not factor_product.
        A={}
        for i in range(n-1):
            d=4*w[i] if i<n-2 else 0
            if i:d+=2*w[i-1]
            if d:A[i,i]=(d,0)
        for i in range(n-2):
            A[i,i+1]=(2*w[i],-2*w[i]);A[i+1,i]=(2*w[i],2*w[i])
        # A/63 = (L/3) diag(w/7) (L/3)^*.
        assert verify(n,A,63,L,3,w,7)
        bad=A.copy();bad[0,0]=(bad[0,0][0]+1,0)
        assert reject(lambda:verify(n,bad,63,L,3,w,7))
        bad=A.copy();bad[n-1,n-1]=(1,0)
        assert reject(lambda:verify(n,bad,63,L,3,w,7))
        bad=A.copy();del bad[0,1]
        assert reject(lambda:verify(n,bad,63,L,3,w,7))
        badw=w.copy();badw[0]=-1
        assert reject(lambda:verify(n,A,63,L,3,badw,7))
        assert reject(lambda:verify(n,A,64,L,3,w,7))
        checks+=1;entries+=len(A);cols+=len(L)
    print('SPARSE_PSD|blocks=%d|dimensions_sum=%d|max_dimension=%d|factor_columns=%d|matrix_nonzeros=%d|negative_controls=%d|PASS'%(checks,sum(dims),max(dims),cols,entries,5*checks))
    print('SCOPE|production_dimensions_synthetic_sparse_factors_only|production_joint_PSD_OPEN')
if __name__=='__main__':main()
