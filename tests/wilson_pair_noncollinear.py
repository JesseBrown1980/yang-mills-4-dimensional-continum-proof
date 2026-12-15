"""General two-link invariant Taylor integration, weak-coupling reference."""
from math import comb, factorial
from itertools import product
from wilson_pair_center import R, geometry, floor, ceil

def power(x,n):
    assert n>=0
    y=R(1)
    for _ in range(n):y=y*x
    return y

def dot(a,b):return R(sum(x*y for x,y in zip(a,b)),25)

def moment(A,B,C,i,j):
    if (i+j)%2:return R(0)
    m=(i+j)//2
    s=R(0)
    for l in range(m+1):
        h=i-2*l;t=m-l-h
        if h<0 or t<0:continue
        s+=R(comb(m,l)*comb(m-l,h))*power(A,l)*power(2*C,h)*power(B,t)
    return s*R(comb(2*m,m),m+1).div(power(R(4),m)).div(comb(2*m,i))

def eval_pair(A,B,C,beta,N):
    # Z = integrate exp(beta*(a.u+b.v+c*u.v)), c=1.
    # dZ/dc / beta is the unnormalized shared Wilson observable.
    cache={(i,j):moment(A,B,C,i,j) for i in range(N+2) for j in range(N+2-i)}
    Z=W=R(0)
    for n in range((N+1)//2+1):
        for j in range(N+2-2*n):
            d=2*n+j
            f=power(beta,d).div(power(R(4),n)*factorial(n)*factorial(n+1)*factorial(j))
            if d<=N:
                Z+=f*sum((R(comb(n,i))*power(A+1,n-i)*power(R(2),i)*cache[i,j] for i in range(n+1)),R(0))
            if n:
                W+=f.div(beta)*2*n*sum((R(comb(n-1,i))*power(A+1,n-1-i)*power(R(2),i)*(cache[i,j]+cache[i+1,j]) for i in range(n)),R(0))
    x=11*beta
    assert x<R(N+2)
    err=power(x,N+1).div(factorial(N+1)).div(R(1)-x.div(N+2))
    assert R(0)<Z-err and R(0)<W-err
    return (W-err).div(Z+err),(W+err).div(Z-err)

def cases(words):
    x=(0,0,0,0);u=(x,0);v=(x,1)
    bank=[]
    for w in words:
        s={(y,i) for y,i,t in w}
        if u in s or v in s:bank.append(w)
    assert len(bank)==11
    supports=[{(y,i) for y,i,t in w} for w in bank]
    picks=[]
    for e in (u,v):
        candidates=[(f,w) for w,s in zip(bank,supports) if e in s and not ({u,v}<=s) for f in s-{u,v} if sum(f in z for z in supports)==1]
        f,w=min(candidates)
        picks.append(f)
    assert picks[0]!=picks[1]
    for i,j in product(range(2),repeat=2):
        fixed={picks[0]:(3,4,0,0) if i else (5,0,0,0),picks[1]:(3,0,4,0) if j else (5,0,0,0)}
        fields=[]
        for e in (u,v):
            field=[0,0,0,0]
            for w,s in zip(bank,supports):
                if e not in s or {u,v}<=s:continue
                z=next(t for y,d,t in w if (y,d)==e)
                q=[(fixed[y,d],t) for y,d,t in w if (y,d) in fixed]
                assert len(q)<=1
                a,t=q[0] if q else ((5,0,0,0),1)
                for k in range(4):field[k]+=a[k] if k==0 else -z*t*a[k]
            fields.append(field)
        A,B,C=dot(fields[0],fields[1]),dot(fields[0],fields[0]),dot(fields[1],fields[1])
        if i or j:assert A*A<B*C
        yield i,j,B,C,A

def main(words):
    beta=R(1,8)
    for i,j,A,B,C in cases(words):
        lo,hi=eval_pair(A,B,C,beta,18)
        a,b=eval_pair(B,A,C,beta,18)
        assert (lo,hi)==(a,b)
        a,b=eval_pair(A,B,C,beta,16)
        assert lo<=b and a<=hi
        assert hi-lo<R(1,10**12)
        print(f'NONCOLLINEAR|u={i}|v={j}|beta=1/8|W_1e12={floor(lo,10**12)},{ceil(hi,10**12)}|PASS')
    print('COMPLETE|geometries=4|noncollinear=3|swap=4|degree_overlap=4|scope=weak_coupling_fixed_complement|PASS')

if __name__=='__main__':main(geometry())
