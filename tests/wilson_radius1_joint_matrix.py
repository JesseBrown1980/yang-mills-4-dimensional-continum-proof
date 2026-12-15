"""Joint six-class Gaussian conditional covariance; integer residual replay."""
from itertools import product, combinations
from collections import defaultdict, deque
from concurrent.futures import ProcessPoolExecutor
from wilson_radius1_gaussian import R,L,S,AX,shift,wrap,word,solve,interval,mul,sub,scale,floor,ceil
from wilson_radius1_all_classes import BANK,GROUPS

SOURCE=((0,0,0,0),0,1)
TARGET=[SOURCE]+BANK
CANON=((2,0,0,0),1,2)
GRP=[(0,)]+list(GROUPS)
UNIT=10**12
EPS=R(1,10**11)

def local_columns():
    I=[(x,i) for x in product(range(-2,3),repeat=4) for i in AX if x[i]<2]
    tree={(shift(x,0,-1),0) for x in product(range(-1,2),repeat=4)}
    E=[e for e in I if e not in tree];ind={e:i for i,e in enumerate(E)}
    rows=[];keys=[]
    for x in product(range(-3,5),repeat=4):
        for i,j in combinations(AX,2):
            d={ind[e]:s for e,s in word(x,i,j) if e in ind}
            if d:rows.append(d);keys.append((x,i,j))
    inc=defaultdict(list)
    for p,d in enumerate(rows):
        for e in d:inc[e].append(p)
    unknown=list(map(len,rows));queue=deque(i for i,n in enumerate(unknown) if n==1);cert={}
    while queue:
        p=queue.popleft();u=[e for e in rows[p] if e not in cert]
        if len(u)!=1:continue
        e=u[0];s=rows[p][e];c={p:s}
        for f,t in rows[p].items():
            if f!=e:
                for k,v in cert[f].items():c[k]=c.get(k,0)-s*t*v
        cert[e]={k:v for k,v in c.items() if v}
        for j in inc[e]:
            unknown[j]-=1
            if unknown[j]==1:queue.append(j)
    assert len(cert)==len(E)==1919 and len(rows)==4800
    for e,c in cert.items():
        d=defaultdict(int)
        for p,v in c.items():
            for f,t in rows[p].items():d[f]+=v*t
        assert {f:v for f,v in d.items() if v}=={e:1}
    assert sum(v*v for c in cert.values() for v in c.values())==3140
    def curl(x):return [sum(s*x[e] for e,s in d.items()) for d in rows]
    def mat(x):
        out=[0]*len(E)
        for d,v in zip(rows,curl(x)):
            for e,s in d.items():out[e]+=s*v
        return out
    out=[]
    for p in (SOURCE,CANON):
        b=[0]*len(E)
        for e,s in rows[keys.index(p)].items():b[e]=s
        x,rr,k=solve(mat,b);err=R(57*rr,S);assert err<R(1,1<<44)
        out.append(({key:R(v,S) for key,v in zip(keys,curl(x))},err))
        print(f'LOCAL|column={p}|iterations={k}|residual_bound=PASS',flush=True)
    return out

def mapped(p,perm,sign):
    x,i,j=p;a,b=perm.index(i),perm.index(j)
    y=tuple(sign[k]*x[perm[k]] for k in AX)
    for k in (a,b):
        if sign[k]<0:y=shift(y,k,-1)
    return (y,min(a,b),max(a,b)),sign[a]*sign[b]*(1 if a<b else -1)

def local_matrix(cols):
    C=[]
    for p in TARGET:
        row=[]
        for q in TARGET:
            if q==SOURCE:key,sg=p,1;col,err=cols[0]
            else:
                y,i,j=q;n=next(k for k in AX if y[k]);perm=(n,i,j,next(k for k in AX if k not in (n,i,j)))
                sign=(1 if y[n]>0 else -1,1,1,1)
                assert mapped(q,perm,sign)==(CANON,1)
                key,sg=mapped(p,perm,sign);col,err=cols[1]
            row.append(interval(sg*col[key],err))
        C.append(row)
    for i,j in product(range(25),repeat=2):
        a,b=C[i][j],C[j][i];assert max(a[0],b[0])<=min(a[1],b[1])
    return C

def green(k):
    V=list(product(range(-3,5),repeat=4));idx={x:i for i,x in enumerate(V)}
    adj=[];sign=[]
    for i in AX:
        for d in (-1,1):
            ys=[shift(x,i,d) for x in V]
            adj.append([idx[wrap(y)] for y in ys])
            sign.append([-1 if i<k and y[i] not in range(-3,5) else 1 for y in ys])
    def mat(x):
        out=[8*v for v in x]
        for a,s in zip(adj,sign):out=[v-t*x[j] for v,t,j in zip(out,s,a)]
        return out
    # Use the mean-zero source for the periodic Green function.
    den=1 if k else len(V)
    b=[0 if k else -1 for _ in V];b[idx[(0,0,0,0)]]+=den
    x,rr,it=solve(mat,b)
    # On the periodic mean-zero space floor >1/2; on twisted space >1/8.
    # Periodic rounding constants cancel from curl pairs.
    err=R(64*rr,S*den);assert err<R(1,1<<44)
    return k,{v:R(a,S*den) for v,a in zip(V,x)},err,it

def periodic_matrix(mask,greens):
    perm=tuple(i for i in AX if (mask>>i)&1)+tuple(i for i in AX if not (mask>>i)&1)
    k=mask.bit_count();g,err=greens[k]
    def value(x,y):
        d=tuple(x[i]-y[i] for i in perm);w=wrap(d)
        sg=(-1 if sum((d[i]-w[i])//L for i in range(k))%2 else 1)
        return sg*g[w]
    out=[]
    for p in TARGET:
        row=[]
        for q in TARGET:
            a=sum((s*t*value(x,y) for (x,i),s in word(*p) for (y,j),t in word(*q) if i==j),R(0))
            row.append(interval(a,err))
        out.append(row)
    for i,j in product(range(25),repeat=2):
        a,b=out[i][j],out[j][i];assert max(a[0],b[0])<=min(a[1],b[1])
    return out

def joint(C,P,A):
    J=[]
    for I in GRP:
        row=[]
        for H in GRP:
            vals=[]
            for i,j in product(I,H):
                c=C[i][j];g=P[i][j];t=A[i][j]
                mix=(g[0]+2*t[0],g[1]+2*t[1])
                vals.append(scale(mul(c,sub(scale(mix,R(2)),scale(c,R(3)))),R(1,8)))
            lo=sum(v[0] for v in vals).div(len(vals));hi=sum(v[1] for v in vals).div(len(vals))
            row.append((lo,hi))
        J.append(row)
    for i in (2,4):
        assert J[0][i][0]<=R(0)<=J[0][i][1]
        J[0][i]=J[i][0]=(R(0),R(0))
    M=[]
    for i in range(7):
        row=[]
        for j in range(7):
            lo=max(J[i][j][0],J[j][i][0]);hi=min(J[i][j][1],J[j][i][1]);assert lo<=hi
            v=R(floor((lo+hi).div(2),UNIT),UNIT)
            assert v-EPS<=lo<=hi<=v+EPS
            row.append(v)
        M.append(row)
    return M

def absr(x):return max(x,-x)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),R(0))
def mv(A,x):return [dot(a,x) for a in A]
def solve_small(A,b):
    n=len(b);H=[row[:]+[v] for row,v in zip(A,b)]
    for i in range(n):
        d=H[i][i];assert R(0)<d
        H[i]=[x.div(d) for x in H[i]]
        for j in range(n):
            if i!=j:
                a=H[j][i];H[j]=[x-a*y for x,y in zip(H[j],H[i])]
    x=[row[-1] for row in H];assert mv(A,x)==b
    return x

def opt(M,ids):
    A=[[M[i][j] for j in ids] for i in ids];b=[M[0][i] for i in ids]
    n=len(ids)
    # Gershgorin with interval entry errors; certificate of invertibility.
    lam=min(A[i][i]-sum((absr(A[i][j]) for j in range(n) if j!=i),R(0)) for i in range(n))-n*EPS
    assert R(0)<lam
    x=solve_small(A,b);l1=sum(map(absr,x),R(0));assert l1<1
    D=dot(b,x);e=EPS*(2*l1+l1*l1)
    # Evaluate the fixed rational witness, then bound residual improvement.
    upper=D+e+R(n)*EPS*EPS*(1+l1)*(1+l1).div(lam)
    return D-e,upper,x,lam

def main():
    C=local_matrix(local_columns())
    with ProcessPoolExecutor(max_workers=4) as pool:rows=list(pool.map(green,range(5)))
    greens={k:(g,e) for k,g,e,it in rows}
    for k,g,e,it in rows:print(f'GREEN|twisted_axes={k}|iterations={it}|PASS')
    P=periodic_matrix(0,greens)
    fixed=None
    for mask in range(16):
        A=periodic_matrix(mask,greens);M=joint(C,P,A)
        all6=opt(M,list(range(1,7)));four=opt(M,[1,3,5,6]);two=opt(M,[3,5]);sing=[opt(M,[j]) for j in range(1,7)]
        best=max(sing,key=lambda r:r[0])
        # Compare exact enclosures, not rounded output.
        assert all6[0]>four[1] and four[0]>two[1] and two[0]>best[1]
        assert all6[0]>R(0) and all6[1]<M[0][0]-EPS
        # Euclidean coefficient error <= sqrt(6)*EPS*(1+l1)/lam.
        l1=sum(map(absr,all6[2]),R(0));ce=(3*EPS*(1+l1)).div(all6[3])
        assert all6[2][1]+ce<R(0) and all6[2][3]+ce<R(0)
        if fixed is None:fixed=all6[2]
        l1f=sum(map(absr,fixed),R(0));K=[row[1:] for row in M[1:]]
        fd=2*dot(M[0][1:],fixed)-dot(fixed,mv(K,fixed))
        fe=EPS*(2*l1f+l1f*l1f)
        assert fd-fe>best[1]
        print(f'FIXED|{mask:02d}|dual={floor(fd-fe,10**15)},{ceil(fd+fe,10**15)}|coefficient_error_1e12={ceil(ce,UNIT)}|both_null_coefficients_negative=PASS')
        print(f'MASK|{mask:02d}|all6={floor(all6[0],10**15)},{ceil(all6[1],10**15)}|four={floor(four[0],10**15)},{ceil(four[1],10**15)}|two={floor(two[0],10**15)},{ceil(two[1],10**15)}|single={floor(best[0],10**15)},{ceil(best[1],10**15)}|metric_floor_1e12={floor(all6[3],UNIT)}|PASS')
        if mask==0:
            for i,row in enumerate(M):print('MATRIX|'+str(i)+'|'+','.join(str(floor(v,UNIT)) for v in row))
            print('WEIGHTS|'+','.join(str(floor(v,UNIT)) for v in all6[2]))
            print('BUDGET|matrix_entry_radius=1e-11|dual_scale=1e15|matrix_scale=1e12')
    print('SCOPE|six_orbit_average_witness_only|fixed_background_Gaussian|nonlinear_Gibbs_OPEN')

if __name__=='__main__':main()
