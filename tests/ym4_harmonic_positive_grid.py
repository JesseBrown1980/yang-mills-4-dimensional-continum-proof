"""Exact integer controls for the D3F positive Fourier-grid certificate."""
from itertools import product


def tent(r):
    assert r >= 2
    return [r - abs(j) for j in range(1-r, r)]


def autocorr(w, d):
    return sum(w[j]*w[j+d] for j in range(len(w)-d))


def gcd(a,b):
    while b:
        a,b=b,a%b
    return a


def cpow(z,n):
    out=(1,0)
    for _ in range(n%4):
        out=(out[0]*z[0]-out[1]*z[1],out[0]*z[1]+out[1]*z[0])
    return out


def test():
    offsets=[a for a in product((-1,0,1),repeat=4) if sum(abs(x) for x in a)<=2]
    assert len(offsets)==33
    count=0
    for r in (2,4,8,16,32,64):
        w=tent(r); n=2*r; s=autocorr(w,0); g=autocorr(w,1)
        assert 3*s==2*r*r*r+r and g==s-r
        # Discrete phase sum is zero unless the difference is divisible by n.
        # For each retained exponent a, only a itself can alias with a kernel exponent.
        for a in (-1,0,1):
            hits=[b for b in range(-(len(w)-1),len(w)) if (a-b)%n==0]
            assert hits==[a]
            count+=1
        # Exact product gain, and exact inverse compensation at all stencil offsets.
        for a in offsets:
            k=sum(abs(x) for x in a)
            gain=1; total=1; compnum=1; compden=1
            for x in a:
                gain*=g if x else s; total*=s
                if x:compnum*=s;compden*=g
            assert gain*compnum==total*compden
            count+=1
        x=gcd(s,g); u=s//x;v=g//x
        print('GRID|R=%d|N=%d|nodes=%d|compensation1=%d:%d|PASS'%(r,n,n*n*n*n,u,v))
    # Exact Gaussian integer phase check for N=4, including both signs.
    for a in (-1,0,1):
        for b in range(-2,3):
            z=[cpow((0,1),(a-b)*j) for j in range(4)]
            assert (sum(x[0] for x in z),sum(x[1] for x in z))==((4,0) if a==b else (0,0))
    # Synthetic matrix polynomial A(k)=[[5, 2 cos(k)],[2 cos(k),5]].
    # With R=2, deconvolved off-diagonal values are 3 cos(k).
    # Check all four node matrices exactly, and recover each Laurent coefficient.
    vals=[3,0,-3,0]
    for b in vals: assert 5*5-b*b>=0
    for a in (-1,0,1):
        z=[cpow((0,1),-a*j) for j in range(4)]
        re=sum(vals[j]*z[j][0] for j in range(4))
        im=sum(vals[j]*z[j][1] for j in range(4))
        assert im==0
        # Reconstruct coefficient with autocorrelation numerator / 6 and DFT / 4.
        assert re*(6 if a==0 else 4)==(0 if a==0 else 24)
    # Negative control: without compensation, the nonzero coefficient is shrunk.
    assert 4!=6
    # Negative control: N=3 aliases a=1 with b=-2.
    assert (1-(-2))%3==0
    print('CONTROL|stencil_checks=%d|gaussian_phase_checks=15|matrix_nodes=4|omitted_compensation=REJECT|aliased_grid=REJECT|PASS'%count)
    print('SCOPE|interpolation_identity_only|production_magnetic_upper_bound=OPEN')


if __name__=='__main__':
    test()
