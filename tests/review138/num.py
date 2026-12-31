"""Second program for the box number: intervals with integer end points (unit 2^-UN), Bessel ratios, coefficients of the plaquette weight.
Written without the programs of tests/review132.  Integers only."""
from math import isqrt
UN = 300
W1 = 1 << UN


def whole_power(x, k):
    """integer power, k >= 0"""
    r = 1
    while k:
        r = r*x if k & 1 else r
        x, k = x*x, k >> 1
    return r


class V:
    """interval [lo, hi] in units of 2^-300, rounded outwards"""
    __slots__ = ('lo', 'hi')

    def __init__(self, lo, hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi
        if self.lo > self.hi:
            raise ValueError('empty interval')

    @staticmethod
    def frac(p, q=1):
        return V((p << UN)//q, -((-p << UN)//q))

    def __add__(self, o):
        o = lift(o)
        return V(self.lo+o.lo, self.hi+o.hi)
    __radd__ = __add__

    def __neg__(self):
        return V(-self.hi, -self.lo)

    def __sub__(self, o):
        return self+(-lift(o))

    def __rsub__(self, o):
        return lift(o)+(-self)

    def __mul__(self, o):
        if isinstance(o, int):
            return V(self.lo*o, self.hi*o) if o >= 0 else V(self.hi*o, self.lo*o)
        t = (self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi)
        return V(min(t) >> UN, -(-max(t) >> UN))
    __rmul__ = __mul__

    def by(self, o):
        """quotient, divisor positive"""
        o = lift(o)
        if o.lo <= 0:
            raise ValueError('divisor not positive')
        t = [(x << UN, d) for x in (self.lo, self.hi) for d in (o.lo, o.hi)]
        return V(min(x//d for x, d in t), max(-(-x//d) for x, d in t))

    def pw(self, k):
        r = V(W1)
        for _ in range(k):
            r = r*self
        return r

    def sq(self):
        r = self*self
        return V(max(r.lo, 0), r.hi)

    def rt(self):
        """square root; a negative lower end counts as 0"""
        if self.hi < 0:
            raise ValueError('root of a negative number')
        return V(isqrt(max(self.lo, 0) << UN), isqrt(self.hi << UN)+1)

    def top(self):
        return V(self.hi)

    def bot(self):
        return V(self.lo)

    def plus(self):
        return V(max(self.lo, 0), max(self.hi, 0))

    def __lt__(self, o):
        """certainly smaller"""
        return self.hi < lift(o).lo

    def dec(self, k=7, up=True):
        ten = whole_power(10, k)
        x = -((-self.hi*ten) >> UN) if up else (self.lo*ten) >> UN
        s = '-' if x < 0 else ''
        x = abs(x)
        return '%s%d.%0*d' % (s, x//ten, k, x % ten)


def lift(o):
    return o if isinstance(o, V) else V(o << UN)


def total(it):
    s = V(0)
    for x in it:
        s = s+x
    return s


def ln(x):
    """natural logarithm of an interval in (0, 2^60)"""
    def one(v, up):
        k = 0
        while v >= 3*W1//2:
            v, k = -(-v >> 1) if up else v >> 1, k+1
        while v < 3*W1//4:
            v, k = v << 1, k-1
        return atanh2(v)+k*LN2
    return V(one(x.lo, False).lo, one(x.hi, True).hi)


def atanh2(v):
    """ln(v) = 2 artanh((v-1)/(v+1)), 3/4 <= v < 3/2, |t| <= 1/5"""
    t = V(((v-W1) << UN)//(v+W1), -((-(v-W1) << UN)//(v+W1)))
    t2, s, p = t.sq(), V(0), t
    for k in range(60):
        s = s+p.by(2*k+1)
        p = p*t2
    m = max(abs(p.lo), abs(p.hi))
    return (s+V(-2*m, 2*m))*2


def _ln2():
    # ln 2 = 2 artanh(1/3)
    s, p = V(0), V.frac(1, 3)
    for k in range(80):
        s = s+p.by(2*k+1)
        p = p*V.frac(1, 9)
    return (s+V(0, 2*p.hi))*2


LN2 = _ln2()


def exp(x):
    """exponential of an interval in (-100, 100): Taylor series at x/2^10, ten squarings"""
    def one(v, up):
        y = V(v >> 10, -(-v >> 10))
        s, t = V(0), V(W1)
        for k in range(1, 60):
            s = s+t
            t = (t*y).by(k)
        m = max(abs(t.lo), abs(t.hi))
        s = s+V(-2*m, 2*m)
        for _ in range(10):
            s = s.sq()
        return s.hi if up else s.lo
    if abs(x.lo) > 100*W1 or abs(x.hi) > 100*W1:
        raise ValueError('exponent')
    return V(one(x.lo, False), one(x.hi, True))


def root_k(p, q, k):
    """(p/q)^(1/k) as an interval"""
    n = (p << (k*UN))//q
    lo, hi = 0, 1
    while whole_power(hi, k) <= n:
        hi = hi << 1
    while hi-lo > 1:
        m = (lo+hi) >> 1
        if whole_power(m, k) <= n:
            lo = m
        else:
            hi = m
    return V(lo, lo+1)


class Weight:
    """w(U) = exp(b s)/c0, s = half trace, b = p/q;  w = sum (n+1) a_n chi_n,  a_n = I_(n+1)(b)/I_1(b);
    a, a1, a2: coefficients of w, s w, s^2 w in the same normalisation; c0 = 2 I_1(b)/b"""
    TOP = 46

    def __init__(self, p, q):
        x2 = V.frac(p*p, 4*q*q)
        self.p, self.q = p, q
        bes = []
        for n in range(self.TOP+4):
            # I_(n+1)(b) (2/b)^(n+1) = sum_j x2^j / (j! (n+1+j)!)
            t = V(W1)
            for i in range(1, n+2):
                t = t.by(i)
            s = V(0)
            for j in range(1, 70):
                s = s+t
                t = (t*x2).by(j*(n+1+j))
            bes.append(s+V(0, 2*t.hi))               # ratio of the terms below 1/2 from there on
        self.c0 = bes[0]
        half = V.frac(p, 2*q)
        self.a, f = [], V(W1)
        for n in range(self.TOP+4):
            self.a.append((bes[n]*f).by(bes[0]) if n else V(W1))
            f = f*half
        self.a1 = shift(self.a)
        self.a2 = shift(self.a1)
        self.u = self.a[1]
        self.lc = ln(self.c0)
        # a_(n+1)/a_n decreases with n, so all sums below stop at TOP with a rest under 2^-96
        if not (self.a[self.TOP]*4 < self.a[self.TOP-1] and self.a[self.TOP]*(1 << 96) < 1):
            raise ValueError('cut of the series')


def shift(a):
    """coefficients of s f from those of f: ((n) a_(n-1) + (n+2) a_(n+1)) / (2(n+1))"""
    return [((a[n-1]*n if n else V(0))+a[n+1]*(n+2)).by(2*(n+1)) for n in range(len(a)-1)]
