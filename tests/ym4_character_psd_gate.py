"""Exact integer PSD and dual trace-shift sufficient conditions.
Small integer controls; no production matrix PSD assertion.
"""
from math import gcd
from ym4_circle_gram_lift import rows, matrices, DEN


def psd_rank(re, im):
    # Hermitian integer matrix, positive common denominator omitted.
    # Realification preserves PSD, and doubles the complex rank.
    n=len(re)
    if not n or len(im)!=n or any(len(r)!=n for r in re+im):
        raise ValueError('shape')
    if any(type(v) is not int for r in re+im for v in r):
        raise ValueError('integer entries required')
    if any(re[i][j]!=re[j][i] or im[i][j]!=-im[j][i] for i in range(n) for j in range(n)):
        raise ValueError('Hermitian structure')
    a=[re[i][:]+[-v for v in im[i]] for i in range(n)] + [im[i][:]+re[i][:] for i in range(n)]
    prev=1;rank=0
    for k in range(2*n):
        p=a[k][k]
        if p<0:return None
        if p==0:
            if any(a[k][j] for j in range(k+1,2*n)):return None
            continue
        for i in range(k+1,2*n):
            for j in range(i,2*n):
                q,r=divmod(p*a[i][j]-a[i][k]*a[k][j],prev)
                assert r==0
                a[i][j]=a[j][i]=q
        prev=p;rank+=1
    assert rank%2==0
    return rank//2


def gram(x,y):
    n=len(x);m=len(x[0])
    re=[[sum(x[i][k]*x[j][k]+y[i][k]*y[j][k] for k in range(m)) for j in range(n)] for i in range(n)]
    im=[[sum(y[i][k]*x[j][k]-x[i][k]*y[j][k] for k in range(m)) for j in range(n)] for i in range(n)]
    return re,im


def main():
    # Deterministic complex Gram controls with a guaranteed rank-r submatrix.
    positive=negative=0
    for n in range(1,10):
        for r in range(1,n+1):
            x=[[int(i==k) if i<r else (3*i+5*k)%11-5 for k in range(r)] for i in range(n)]
            y=[[0 if i<r else (7*i+2*k)%9-4 for k in range(r)] for i in range(n)]
            # Reverse the row order and insert an exact null row before pivots.
            for X,Y in ((x,y),(x[::-1],y[::-1]),([[0]*r]+x,[[0]*r]+y)):
                re,im=gram(X,Y);assert psd_rank(re,im)==r;positive+=1
                re[0][0]=-1;assert psd_rank(re,im) is None;negative+=1
    for re,im in (([[0,1],[1,0]],[[0,0],[0,0]]),([[0,0],[0,1]],[[0,1],[-1,0]]),([[1,2],[2,1]],[[0,0],[0,0]]),([[1,0],[0,1]],[[0,2],[-2,0]])):
        assert psd_rank(re,im) is None;negative+=1
    assert psd_rank([[0,0],[0,0]],[[0,0],[0,0]])==0;positive+=1
    malformed=0
    for re,im in (([[1,2],[0,1]],[[0,0],[0,0]]),([[1]],[[1]]),([[1,0]],[[0]])):
        try:psd_rank(re,im)
        except ValueError:malformed+=1
        else:raise AssertionError('malformed accepted')
    print('PSD|positive_and_singular=%d|indefinite_rejected=%d|malformed_rejected=%d|PASS'%(positive,negative,malformed))
    # Pairing of the Fourier zero-offset identity trace multiplier with target.
    n=0;trace=0
    for _,_,signed in rows():
        _,curls=matrices(signed)
        for r in curls:n+=1;trace+=11*sum(v*v for v in r.values())
    den=DEN*DEN;g=gcd(trace,den);T,U=trace//g,den//g
    assert (n,T,U)==(486,5596184,243)
    print('TRACE|curl_rows=%d|target_pairing_num=%d|target_pairing_den=%d|PASS'%(n,T,U))
    # If all adjoint blocks have a certified floor -d, trace direction
    # floor >= 1/B. Shift tau=B*d. Require pairing -h + tau*T/U < 0.
    # d=dnum/dden, h=hnum/hden, B=bnum/bden. Cross multiplication only.
    def shift(dnum,dden,hnum,hden,bnum,bden):
        assert dnum>=0 and dden>0 and hden>0 and bnum>0 and bden>0
        return hnum>0 and hnum*dden*bden*U>dnum*hden*bnum*T
    checks=0
    for bnum,bden in ((3,4),(80,1)):
        for dden in (1,17,65521,86016):
            # At exactly the pairing-zero boundary the witness is not strict.
            hnum=bnum*T;hden=dden*bden*U
            assert shift(1,dden,hnum+1,hden,bnum,bden)
            assert not shift(1,dden,hnum,hden,bnum,bden)
            assert not shift(1,dden,hnum-1,hden,bnum,bden)
            assert not shift(1,dden,-hnum,hden,bnum,bden)
            checks+=4
    print('DUAL_SHIFT|strict_pairing_controls=%d|raw_and_normalized=PASS'%checks)
    print('SCOPE|integer_PSD_small_controls_and_dual_shift_gate_only|production_PSD_OPEN')
if __name__=='__main__':main()
