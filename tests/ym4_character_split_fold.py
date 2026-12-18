"""Exact high-precision bit decode and Euclidean limb-fold controls."""
from collections import defaultdict
from itertools import product
from ym4_character_fold import geometry,fold
from ym4_character_absolute_bounds import quant_raw,le_sqrt


def trunc48(bits):
    assert type(bits) is int and 0<=bits<1<<64
    e=(bits>>52)&2047
    assert e<=1034
    m=(bits&((1<<52)-1))|((1<<52) if e else 0)
    v=(m>>max(0,1027-e if e else 1026))<<max(0,e-1027)
    return -v if bits>>63 else v


def split_fold(P,keys,entries,radix):
    assert radix>0
    hi=fold(P,keys,[(a,b,v//radix) for a,b,v in entries])
    lo=fold(P,keys,[(a,b,v%radix) for a,b,v in entries])
    # Include all keys from both limbs, including cancellation to zero.
    out={k:radix*hi.get(k,0)+lo.get(k,0) for k in hi.keys()|lo.keys()}
    return {k:v for k,v in out.items() if v}


def controls():
    bits=raw=cases=slots=0
    for sign,e,frac in product((0,1),(0,1,974,975,976,1022,1023,1026,1027,1028,1034),(0,1,1<<51,(1<<52)-1)):
        u=(sign<<63)|(e<<52)|frac
        m=frac+((1<<52) if e else 0);shift=(e-1023-52 if e else -1074)+48
        want=(m<<shift if shift>=0 else m//(1<<(-shift)))
        assert trunc48(u)==(-want if sign else want);bits+=1
    for d,q,sign in product((1,2,3,17,216,216*216),(0,1,17,1<<48,1<<56,(1<<60)-1),(-1,1)):
        z,e=quant_raw(sign*q,d);a=abs(z)
        assert le_sqrt(a-e,q,d) and (a+e)**2*d>=(q+1)**2;raw+=1
    keys,P,labels,_,_=geometry();groups=defaultdict(list)
    for i,c in enumerate(labels):groups[c].append(i)
    for mask in product(range(2),repeat=4):
        for parity in (1,-1):
            # Values deliberately include negative nonmultiples, cancellation,
            # and integers too wide for unsplit 64-bit accumulation.
            c=(0,)*4;a=groups[c][7];b=groups[mask][11];v=(1<<60)+37
            e=[(a,b,v),(b,a,parity*v),(a,b,-(1<<40)-9)]
            direct=fold(P,keys,e)
            for radix in (1<<20,1<<31,1<<40):
                assert split_fold(P,keys,e,radix)==direct;cases+=1;slots+=len(direct)
    print('SPLIT_FOLD|bit_controls=%d|raw_controls=%d|geometry_cases=%d|slot_comparisons=%d|PASS'%(bits,raw,cases,slots))
    print('SCOPE|exact_split_linearity_and_scalar_controls_only|production_PSD_OPEN')
if __name__=='__main__':controls()
