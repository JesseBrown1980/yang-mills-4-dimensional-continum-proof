"""Exact reduced integer pairs for Wilson diagnostics. No true division."""
from math import gcd

class F:
    __slots__ = ('numerator', 'denominator')

    def __init__(self, n=0, d=1):
        if isinstance(n, F):
            assert d == 1
            n, d = n.numerator, n.denominator
        assert type(n) is int and type(d) is int and d != 0
        if d < 0:
            n, d = -n, -d
        g = gcd(n, d)
        self.numerator, self.denominator = n//g, d//g

    def __add__(self, other):
        other = F(other)
        return F(self.numerator*other.denominator + other.numerator*self.denominator, self.denominator*other.denominator)
    __radd__ = __add__

    def __neg__(self):
        return F(-self.numerator, self.denominator)

    def __sub__(self, other):
        return self + (-F(other))

    def __rsub__(self, other):
        return F(other) + (-self)

    def __mul__(self, other):
        other = F(other)
        a,b,c,d=self.numerator,self.denominator,other.numerator,other.denominator
        g,h=gcd(a,d),gcd(c,b)
        return F((a//g)*(c//h),(b//h)*(d//g))
    __rmul__ = __mul__

    def __bool__(self):
        return self.numerator != 0

    def __abs__(self):
        return F(abs(self.numerator), self.denominator)

    def __eq__(self, other):
        if not isinstance(other,(int,F)):return NotImplemented
        other=F(other)
        return self.numerator==other.numerator and self.denominator==other.denominator

    def __lt__(self, other):
        other=F(other)
        return self.numerator*other.denominator<other.numerator*self.denominator

    def __le__(self, other):
        other=F(other)
        return self.numerator*other.denominator<=other.numerator*self.denominator

    def __gt__(self, other):
        return F(other)<self

    def __ge__(self, other):
        return F(other)<=self

    def __hash__(self):
        return hash(self.numerator) if self.denominator==1 else hash((self.numerator,self.denominator))

    def __str__(self):
        return str(self.numerator) if self.denominator==1 else str(self.numerator)+'/'+str(self.denominator)
    __repr__ = __str__

    def __floordiv__(self, other):
        x=div(self,other)
        return x.numerator//x.denominator

    def __rfloordiv__(self, other):
        return F(other)//self


def div(a,b):
    a,b=F(a),F(b)
    assert b.numerator!=0
    return a*F(b.denominator,b.numerator)


def integer_power(a,n):
    assert type(n) is int
    if n<0:
        a=div(1,a);n=-n
    out=1
    while n:
        if n&1:out=out*a
        n//=2
        if n:a=a*a
    return out
