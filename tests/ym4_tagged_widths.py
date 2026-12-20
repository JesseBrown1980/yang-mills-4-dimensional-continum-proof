"""Integer replay of independent matrix directions, tag ranks and decoded proposals."""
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
        ent={};co=defaultdict(int);out=[];start=0
        for g,lane in enumerate(blocks):
            row=defaultdict(int);m=e=0
            for j,v in lane.items():
                a=v*X[g][j]
                for h,u in lane.items():
                    if h>=j:ent[g,j,h]=v*u
                m+=a*roots[start+j];e+=abs(a)
                for k,w in P[start+j].items():row[k]+=v*w
            start+=len(piv[g])
            out.append((max(0,abs(m)-e)**2,(abs(m)+e)**2))
            rr=[(keys[k],v) for k,v in row.items() if v]
            for (x,u),a in rr:
                for (y,v),b in rr:
                    co[u,v,tuple(t-s for s,t in zip(x,y))]+=a*b
        cache[i]=({k:v for k,v in co.items() if v},out,ent)
        return cache[i]
    def diff(pair):
        a,b=pair
        ca,x,l=column(a);cb,y,r=column(b)
        assert a!=b and ca==cb
        return ([(u-t,v-s) for (u,v),(s,t) in zip(x,y)],
                {k:l.get(k,0)-r.get(k,0) for k in l.keys()|r.keys() if l.get(k,0)!=r.get(k,0)})
    old=[diff(pair)[1] for pair in data['original']]
    assert len(old)==81 and len(data['pairs'])==243
    for dep in ({65:1,34:-1,30:1,0:-1},{77:1,19:1,49:-1},{78:1,23:-1,10:-1}):
        assert all(sum(v*old[i].get(k,0) for i,v in dep.items())==0
                   for k in set().union(*(old[i] for i in dep)))
    assert data['pairs'][:78]==[r for i,r in enumerate(data['original']) if i not in (65,77,78)]
    columns=[diff(pair) for pair in data['pairs']]
    den=[256*scale**2*n for n in norms]
    common=1
    for d in den:common*=d
    for n in (27,81,243,64):
        t=data[str(n)];tags=list(map(tuple,t['tags']));U=t['U'];w=t['coeff'];msg=t['msg']
        assert len(U)==len(w)==len(msg)==n and len(tags)==len(set(tags))==n-16
        assert all(len(row)==n for row in U) and any(w)
        assert t['scale']==1<<30
        tagmap={k:i+16 for i,k in enumerate(tags)}
        scaled=[]
        for bounds,entries in columns[:n]:
            cells=[(i,l*(common//den[i]),h*(common//den[i])) for i,(l,h) in enumerate(bounds) if l or h]
            cells.extend((tagmap[k],v*common,v*common) for k,v in entries.items() if k in tagmap)
            scaled.append(cells)
        lo=[0]*n;hi=[0]*n
        for c,cells in enumerate(scaled):
            for i,l,h in cells:
                lo[i]+=min(l*w[c],h*w[c]);hi[i]+=max(l*w[c],h*w[c])
        for i,row in enumerate(U):
            err=0
            for j,cells in enumerate(scaled):
                a=b=-(common<<64)*int(i==j)
                for k,l,h in cells:
                    u=row[k]
                    a+=u*(l if u>=0 else h);b+=u*(h if u>=0 else l)
                err+=max(abs(a),abs(b))
            assert err<(common<<64)
            assert max(abs((v<<40)-msg[i]*common) for v in [lo[i],hi[i]])*2<common
            assert abs(sum(x*y for x,y in zip(row,msg))-(w[i]<<104))*2<(1<<104)
        print('RANK',n,'TAGS',n-16,'RECOVERED',n,'PASS')
    print('ORIGINAL_MATRIX_RANK 78 | NEW_FOLDED_PAIRS 243 | FULL_PSD OPEN')

if __name__=='__main__':
    assert __debug__
    check(parse(Path(__file__).with_suffix('.json').read_text().strip()))
