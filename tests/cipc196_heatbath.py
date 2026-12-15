"""CIPC196: integer-interval SU(2) one-link heat-bath diagnostic.

The ideal algorithm uses unbiased lazy bits. This seeded finite enclosure
diagnostic does not certify equilibrium or entropy.
"""
from math import isqrt
from random import Random


class Box:
    def __init__(self, p):
        self.s = 1 << p
        self.zero = (0, 0)
        self.one = (self.s, self.s)

    def const(self, n, d=1):
        return (n*self.s//d, -(-n*self.s//d))

    def add(self, a, b):
        return (a[0]+b[0], a[1]+b[1])

    def sub(self, a, b):
        return (a[0]-b[1], a[1]-b[0])

    def mul(self, a, b):
        v = [x*y for x in a for y in b]
        return (min(v)//self.s, -(-max(v)//self.s))

    def div(self, a, b):
        assert b[0] > 0
        v = [(x*self.s, y) for x in a for y in b]
        return (min(x//y for x,y in v), max(-(-x//y) for x,y in v))

    def sq(self, a):
        lo = 0 if a[0] <= 0 <= a[1] else min(x*x for x in a)
        hi = max(x*x for x in a)
        return (lo//self.s, -(-hi//self.s))

    def sqrt(self, a):
        assert a[0] >= 0
        lo = isqrt(a[0]*self.s)
        hi = isqrt(a[1]*self.s)
        return (lo, hi + (hi*hi < a[1]*self.s))

    def sum(self, terms):
        lo = hi = 0
        for a,b in terms:
            lo += a
            hi += b
        return lo,hi

    def atanh_log(self, r, n):
        p = r
        r2 = self.sq(r)
        total = self.zero
        for i in range(n):
            total = self.add(total, self.div(p, self.const(2*i+1)))
            p = self.mul(p,r2)
        # True r <= 1/3. Twice the omitted positive series <= 3*r^(2*n+1).
        two = self.mul(self.const(2),total)
        return (two[0],two[1]+3*p[1])

    def neglog_point(self,x):
        assert 0 < x <= self.s
        n = self.s.bit_length()-x.bit_length()
        w = x << n
        r = self.div(self.const(w-self.s),self.const(w+self.s))
        terms = self.s.bit_length()//2+8
        return self.sub(self.mul(self.const(n),self.atanh_log(self.const(1,3),terms)),
                        self.atanh_log(r,terms))

    def neglog(self,u):
        assert u[0] > 0
        return (self.neglog_point(u[1])[0],self.neglog_point(u[0])[1])


class Bits:
    def __init__(self,rng,n):
        self.rng=rng
        self.val=rng.getrandbits(n)
        self.n=n

    def extend(self,n):
        assert n >= self.n
        self.val=(self.val << (n-self.n)) | self.rng.getrandbits(n-self.n)
        self.n=n

    def box(self,b):
        d=b.s >> self.n
        assert d > 0
        return (self.val*d,(self.val+1)*d)


def qmul(b,u,v):
    a,x,y,z=u
    c,i,j,k=v
    m=b.mul
    sub=b.sub
    return [sub(m(a,c),b.sum([m(x,i),m(y,j),m(z,k)])),
            sub(b.sum([m(a,i),m(x,c),m(y,k)]),m(z,j)),
            sub(b.sum([m(a,j),m(y,c),m(z,i)]),m(x,k)),
            sub(b.sum([m(a,k),m(z,c),m(x,j)]),m(y,i))]


def cube_direction(rng,disk,normstats):
    d=2 if disk else 4
    while True:
        streams=[Bits(rng,64) for _ in range(d)]
        normstats[0]+=1
        for bits in (64,128,256,512):
            b=Box(max(192,3*bits))
            for s in streams:
                s.extend(bits)
            v=[b.sub(b.mul(b.const(2),s.box(b)),b.one) for s in streams]
            h=b.sum(b.sq(x) for x in v)
            if h[0]>b.s:
                break
            if h[1]<=b.s and h[0]>0:
                normstats[1]+=1
                if disk:
                    x,y=v
                    z=b.sqrt(b.sub(b.one,h))
                    ans=[b.mul(b.const(2),b.mul(x,z)),b.mul(b.const(2),b.mul(y,z)),
                         b.sub(b.one,b.mul(b.const(2),h))]
                else:
                    r=b.sqrt(h)
                    ans=[b.div(x,r) for x in v]
                return b,ans
        else:
            raise ArithmeticError("unresolved cube decision")


def radial(rng,kn,kd,stats):
    while True:
        streams=[Bits(rng,64) for _ in range(2+rng.getrandbits(1))]
        stats[0]+=1
        for bits in (64,128,256,512):
            b=Box(max(192,3*bits))
            for s in streams:
                s.extend(bits)
            u=[s.box(b) for s in streams]
            if any(x[0]==0 for x in u[:-1]):
                continue
            k=b.const(kn,kd)
            z=b.sum(b.neglog(x) for x in u[:-1])
            twok=b.mul(b.const(2),k)
            if z[0]>twok[1]:
                break
            if z[1]>twok[0] or z[0]<0:
                continue
            f=b.sub(b.one,b.div(z,twok))
            if f[0]<0:
                continue
            lhs=b.mul(b.sq(u[-1]),b.sq(b.add(b.one,z)))
            rhs=b.mul(b.const(4),b.mul(z,f))
            if lhs[0]>rhs[1]:
                break
            if lhs[1]<=rhs[0]:
                stats[1]+=1
                w=b.div(z,k)
                t=b.sub(b.one,w)
                r2=b.mul(w,b.sub(b.const(2),w))
                if r2[0]<0:
                    raise ArithmeticError("negative radius enclosure")
                return b,t,b.sqrt(r2)
        else:
            raise ArithmeticError("unresolved radial decision")


def rescale(a,old,new):
    return (a[0]*new//old,-(-a[1]*new//old))


def sample(rng,kn,kd,stats,directions):
    assert 0<=kn and kd>0
    if kn>=kd:
        b,t,r=radial(rng,kn,kd,stats)
        c,v=cube_direction(rng,True,directions)
        v=[rescale(a,c.s,b.s) for a in v]
        q=[t]+[b.mul(r,a) for a in v]
    else:
        while True:
            stats[0]+=1
            b,q=cube_direction(rng,False,directions)
            t=q[0]
            if kn==0:
                stats[1]+=1
                break
            # Keep the same proposal and same acceptance bits. Refine only
            # the latter here; abort rather than redraw if the proposal
            # enclosure prevents resolution.
            s=Bits(rng,64)
            cut=b.mul(b.const(kn,kd),b.sub(b.one,t))
            for bits in (64,128):
                s.extend(bits)
                u=s.box(b)
                if u[0]==0:
                    continue
                e=b.neglog(u)
                if e[1]<cut[0]:
                    break
                if e[0]>=cut[1]:
                    stats[1]+=1
                    break
            else:
                raise ArithmeticError("unresolved low-concentration decision")
            if e[0]>=cut[1]:
                break
    # Non-axis staple frame, exactly unit: (1,2,2,4)/5.
    frame=[b.const(i,5) for i in (1,2,2,4)]
    out=qmul(b,frame,q)
    norm=b.sum(b.sq(v) for v in out)
    dot=b.sum(b.mul(x,y) for x,y in zip(frame,out))
    assert norm[0]<=b.s<=norm[1]
    assert dot[0]<=t[1] and t[0]<=dot[1]
    # Stronger common intersection is sufficient for this diagnostic;
    # independent exact rotation identity tested separately.
    return b,out,t


def main():
    rng=Random(196)
    for kn,kd in [(0,1),(1,2),(1,1),(64,1),(1024,1),(9**12,1),(6*9**12,1)]:
        stats=[0,0]
        directions=[0,0]
        maxwidth=0
        for _ in range(128):
            b,q,t=sample(rng,kn,kd,stats,directions)
            maxwidth=max(maxwidth,max(-(-(hi-lo)*(1<<64)//b.s) for lo,hi in q))
        assert stats[1]==128
        print("CIPC196|k=%d/%d|accepted=%d|proposals=%d|direction_trials=%d|direction_accepts=%d|max_component_width_2^-64=%d|PASS|diagnostic_only=1" %
              (kn,kd,stats[1],stats[0],directions[0],directions[1],maxwidth))


if __name__=="__main__":
    main()
