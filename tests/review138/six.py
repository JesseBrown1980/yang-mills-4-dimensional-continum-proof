"""6j symbols for doubled spins up to LM, floor of |value| 2^62 with sign; exact test of the orthogonality.   usage: six.py out.bin"""
import sys
from array import array
from math import factorial, isqrt
LM = 15


def tri(a, b, c):
    return (a+b+c) % 2 == 0 and abs(a-b) <= c <= a+b


def square(a, b, c, d, e, f):
    """sign and square (numerator, denominator) of {a b c; d e f}"""
    F, n, m = factorial, 1, 1
    al, be = [], [(a+b+d+e)//2, (a+c+d+f)//2, (b+c+e+f)//2]
    for x, y, z in ((a, b, c), (a, e, f), (d, b, f), (d, e, c)):
        n *= F((x+y-z)//2)*F((x-y+z)//2)*F((y+z-x)//2)
        m *= F((x+y+z)//2+1)
        al.append((x+y+z)//2)
    s, big = 0, F(40)**7
    for t in range(max(al), min(be)+1):
        w = F(t+1)*big
        for x in al:
            w = w//F(t-x) if w % F(t-x) == 0 else None
        for x in be:
            w = w//F(x-t) if w % F(x-t) == 0 else None
        s += -w if t % 2 else w
    return (0 if s == 0 else 1 if s > 0 else -1), s*s*n, m*big*big


def main(path):
    keys, vals = array('q'), array('q')
    r = range(LM+1)
    for a in r:
        for b in range(a+1):
            for c in range(b+1):
                if not tri(a, b, c):
                    continue
                for d in r:
                    for e in r:
                        if not tri(d, e, c):
                            continue
                        for f in r:
                            if tri(a, e, f) and tri(d, b, f) and (d, e, f) <= (a, a, a) and max(d, e, f) <= a:
                                s, n, m = square(a, b, c, d, e, f)
                                keys.append(((((a*16+b)*16+c)*16+d)*16+e)*16+f)
                                vals.append(s*isqrt((n << 124)//m))
    # sum over x of (x+1)(f+1) {a b x; d e f}^2 = 1, exactly
    tested = 0
    for a in range(8):
        for b in range(8):
            for d in range(8):
                for e in range(8):
                    for f in range(LM+1):
                        if tri(a, e, f) and tri(d, b, f):
                            p, q = 0, 1
                            for x in range(LM+1):
                                if tri(a, b, x) and tri(d, e, x):
                                    _, n, m = square(a, b, x, d, e, f)
                                    p, q = p*m+n*(x+1)*(f+1)*q, q*m
                            if p != q:
                                raise ValueError('orthogonality')
                            tested += 1
    with open(path, 'wb') as h:
        array('q', [len(keys)]).tofile(h)
        keys.tofile(h)
        vals.tofile(h)
    print('SIXJ|labels<=%d|classes=%d|orthogonality_tests=%d' % (LM, len(keys), tested))


if __name__ == '__main__':
    main(sys.argv[1])
