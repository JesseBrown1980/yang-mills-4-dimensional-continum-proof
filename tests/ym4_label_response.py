"""Exact replay of character responses. Quotients are inputs from the local matrix audit."""
from collections import defaultdict
from pathlib import Path
from math import isqrt
def parse(source):
    """Read the canonical fixture grammar of signed integers, lists and named fields."""
    pos=0
    def value():
        nonlocal pos
        ch=source[pos]
        if ch in '[{':
            close=']' if ch=='[' else '}'
            result=[] if ch=='[' else {}
            pos+=1
            while source[pos]!=close:
                if result:
                    assert source[pos]==','
                    pos+=1
                if ch=='[':
                    result.append(value())
                else:
                    assert source[pos]=='"'
                    end=source.index('"',pos+1)
                    name=source[pos+1:end]
                    assert name.isalnum() and name not in result and source[end+1]==':'
                    pos=end+2
                    result[name]=value()
            pos+=1
            return result
        start=pos
        if ch=='-':pos+=1
        while pos<len(source) and source[pos] in '0123456789':pos+=1
        token=source[start:pos]
        n=int(token)
        assert token==str(n)
        return n
    answer=value()
    assert pos==len(source)
    return answer

from ym4_anchor_character_assembly import make_basis, expand

def check(data):
    keys,_,maps,signs,chars,piv=make_basis()
    P=[r for p in piv for _,r in sorted(p.items())]
    nx=[sum(t*t for t in a.values()) for a in P]
    scale=1<<96
    roots=[isqrt(n*scale*scale) for n in nx]
    X=data['vectors']
    assert len(X)==len(piv)==16
    norms=[sum(t*t for t in x) for x in X]
    assert min(norms)>0 and all(len(x)==len(p) for x,p in zip(X,piv))
    cache={}
    def column(i):
        if i in cache:return cache[i]
        assert 0<=i<len(keys)
        blocks=expand({i:1},maps,signs,chars,piv)
        co=defaultdict(int);out=[];start=0
        for g,lane in enumerate(blocks):
            row=defaultdict(int);m=e=0
            for j,v in lane.items():
                a=v*X[g][j]
                m+=a*roots[start+j];e+=abs(a)
                for k,w in P[start+j].items():row[k]+=v*w
            start+=len(piv[g])
            out.append((max(0,abs(m)-e)**2,(abs(m)+e)**2))
            rr=[(keys[k],v) for k,v in row.items() if v]
            for (x,u),a in rr:
                for (y,v),b in rr:
                    co[u,v,tuple(t-s for s,t in zip(x,y))]+=a*b
        cache[i]=({k:v for k,v in co.items() if v},out)
        return cache[i]
    A=[]
    assert len(data['pairs'])==81
    for a,b in data['pairs']:
        ca,x=column(a);cb,y=column(b)
        assert ca==cb and a!=b
        A.append([(l-t,h-s) for (l,h),(s,t) in zip(x,y)])
    den=[256*scale**2*n for n in norms]
    for m in (3,9,27,81):
        ticket=data[str(m)];d=min(m,16)
        rows,cols,U,z=[ticket[k] for k in ('rows','cols','U','z')]
        assert len(z)==m and max(map(abs,z))<=10**9
        assert len(set(rows))==len(set(cols))==len(U)==len(rows)==len(cols)==d
        assert min(rows+cols)>=0 and max(rows)<16 and max(cols)<m
        common=1<<64
        for g in rows:common*=den[g]
        for i,weights in enumerate(U):
            assert len(weights)==d
            error=0
            for j,c in enumerate(cols):
                lo=hi=-common*int(i==j)
                for g,v in zip(rows,weights):
                    a,b=A[c][g];k=v*(common//(den[g]<<64))
                    lo+=min(k*a,k*b);hi+=max(k*a,k*b)
                error+=max(abs(lo),abs(hi))
            assert error<common
        gain=[sum(q*A[k][g][int(q<0)] for k,q in enumerate(z)) for g in range(16)]
        if m>=9:assert min(gain)>0
        if m==81:
            assert len(data['base'])==16
            for g,((n,dn),h) in enumerate(zip(data['base'],gain)):
                assert dn>0 and n<0 and n*10**9*den[g]+2*h*dn>0
        print('LABELS',m,'RANK',d,'POSITIVE_GAINS',sum(q>0 for q in gain))
    print('EXACT_FOLDED_PAIRS 81 | FULL_PSD OPEN')
if __name__=='__main__':
    assert __debug__
    check(parse(Path(__file__).with_suffix('.json').read_text().strip()))
