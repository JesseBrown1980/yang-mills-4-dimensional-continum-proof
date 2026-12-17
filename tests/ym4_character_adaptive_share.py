"""Exact one-dimensional Rayleigh-cut envelope, synthetic controls only."""
from itertools import combinations
from math import gcd


def lower_envelope(lines):
    """Maximize min(a+b*s) on 0<=s<=1, using integer rational pairs.
    Each line can be a normalized Rayleigh upper cut after clearing a
    common positive denominator. Return optimum s and envelope value.
    """
    assert lines
    points={(0,1),(1,1)}
    for (a,b),(c,d) in combinations(lines,2):
        n,q=c-a,b-d
        if q<0:n,q=-n,-q
        if q and 0<=n<=q:
            g=gcd(n,q);points.add((n//g,q//g))
    best=None
    for n,q in sorted(points):
        t=min(a*q+b*n for a,b in lines)
        if best is None or t*best[3]>best[2]*q:best=(n,q,t,q)
    return best


def main():
    # Six planes receive (1-s)/6 each; residual receives s.
    # Scale eigenvalue lines by 6. Synthetic diagonal pencil cases with
    # known optimum s=k/17, and distinct inactive constraints.
    for k in range(1,17):
        lines=[(-k,17-k),(0,-k)]+[(20+j,-j) for j in range(5)]
        n,q,t,d=lower_envelope(lines)
        assert n*17==k*q and t*17==-k*k*d
        assert all(a*q+b*n>=t for a,b in lines)
        # Weighted combination of the two active cuts is constant and
        # equals the claimed optimum, globally bounding all shares.
        assert k*lines[0][1]+(17-k)*lines[1][1]==0
        assert (k*lines[0][0]+(17-k)*lines[1][0])*d==17*t
    assert lower_envelope([(0,1),(2,1)])[0:2]==(1,1)
    assert lower_envelope([(0,-1),(2,-1)])[0:2]==(0,1)
    print('ADAPTIVE|interior_optima=16|endpoint_optima=2|exact_rayleigh_upper_controls=16|PASS')
    print('SCOPE|synthetic_affine_diagonal_pencils_only|production_share_OPTIMIZATION_OPEN')
if __name__=='__main__':main()
