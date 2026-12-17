"""Exact production factor assembly in the verified reflection character basis.
Each source row is reconstructed exactly; character masking implements the
reflection average. No positivity claim for the magnetic budget.
"""
from collections import defaultdict
from itertools import product
from hashlib import sha256
from struct import pack
import sys
from ym4_circle_gram_lift import cmul
from ym4_anchor_character_basis import reduce_row,action,reflect,inc,N,E,add
from ym4_anchor_family import CHARS,walsh,K
from ym4_circle_gram_lift import rows,packed

def chi(c,s):return -1 if sum(a*(b<0) for a,b in zip(c,s))%2 else 1

def make_basis():
    signs=list(product((1,-1),repeat=4));chars=list(product((0,1),repeat=4));actions={s:action(s) for s in signs}
    def exponent(X,s,j):return add(add(reflect(X,s),actions[s][j][0]),tuple(int(v<0) for v in s))
    keys=[(X,j) for j in range(N) for X in sorted({exponent(X,s,j) for X in E for s in signs})];ix={v:i for i,v in enumerate(keys)};D=len(keys);assert D==4672
    maps={s:[{ix[exponent(X,s,j),k]:v for k,v in actions[s][j][1].items()} for X,j in keys] for s in signs}
    piv=[]
    for c in chars:
        p={}
        for i in range(D):
            r=defaultdict(int)
            for s in signs:
                for j,v in maps[s][i].items():inc(r,j,chi(c,s)*v)
            r=reduce_row(dict(r),p)
            if r:p[min(r)]=r
        assert all(r[j]==1 for j,r in p.items())
        piv.append(p)
    assert sum(map(len,piv))==D
    return keys,ix,maps,signs,chars,piv

def expand(r,maps,signs,chars,piv):
    out=[];reconstructed=defaultdict(int)
    # Character projections sum to 16 r. Coordinates are exact because the
    # echelon rows have leading coefficient one.
    for c,p in zip(chars,piv):
        q=defaultdict(int)
        for s in signs:
            t=chi(c,s)
            for i,v in r.items():
                for j,w in maps[s][i].items():inc(q,j,t*v*w)
        u={}
        for k,j in enumerate(sorted(p)):
            v=q.get(j,0)
            if v:
                u[k]=v
                for i,w in p[j].items():
                    inc(q,i,-v*w);inc(reconstructed,i,v*w)
        assert not q
        out.append(u)
    assert reconstructed=={i:16*v for i,v in r.items() if v}
    return out

def evaluate(r,vec):
    return tuple(sum(v*vec[i][k] for i,v in r.items()) for k in range(2))

def pair(x,y):return cmul((x[0],-x[1]),y)

def samples(keys,piv):
    out=[];units=((1,0),(0,1),(-1,0),(0,-1))
    for phase in ((0,0,0,0),(1,2,3,0)):
        x=[((17*j)%23-11,(7*j*j)%19-9) for j in range(N)]
        v=[cmul(units[sum(a*b for a,b in zip(X,phase))%4],x[j]) for X,j in keys]
        y=[[evaluate(p[j],v) for j in sorted(p)] for p in piv]
        out.append((v,y))
    return out

def main(output):
    keys,ix,maps,signs,chars,piv=make_basis();dims=list(map(len,piv));ids={c:i for i,c in enumerate(chars)}
    cache={};num=0;all_entries=0;dig=sha256();probes=samples(keys,piv);checks=0
    for plane,bs,signed in rows():
        transformed=[]
        for four in signed:
            a=[]
            for row in four:
                r={ix[bs[j//N],j%N]:v for j,v in row.items()};k=tuple(sorted(r.items()))
                if k not in cache:cache[k]=expand(r,maps,signs,chars,piv)
                a.append(cache[k]);num+=1
            transformed.append(a)
        # Assemble all retained character blocks, in exact integer units.
        # H has denominator (16 DEN)^2; Walsh matrices use an additional 4.
        m,n=plane;counts=[];h=sha256()
        for mode in range(5):
            if mode==0:mask=(0,)*4;Q=[[1]*4 for _ in range(4)]
            else:
                c=CHARS[mode-1];mask=tuple((c[0]^1) if i==m else (c[1]^1) if i==n else 0 for i in range(4))
                Q=[[sum(walsh(c,k)*K((i-k)%4,(j-k)%4) for k in range(4)) for j in range(4)] for i in range(4)]
            count=0;mat={};quadratic=[[0,0] for _ in probes]
            for a,c in enumerate(chars):
                b=ids[tuple(x^y for x,y in zip(c,mask))];pairs=[]
                # For H or Walsh form, each source row pair contributes only
                # in the prescribed character block. This is group averaging.
                for four in transformed:
                    for i in range(4):
                        t=defaultdict(int)
                        for j in range(4):
                            if Q[i][j]:
                                for k,v in four[j][b].items():inc(t,k,Q[i][j]*v)
                        if t and four[i][a]:pairs.append((four[i][a],t))
                # Embed left and right rectangular blocks in a common square
                # for the existing signed packed exact product implementation.
                for i,j,v in packed(pairs,max(dims[a],dims[b])):
                    assert i<dims[a] and j<dims[b]
                    raw=pack('<BBBBHHq',m,n,mode,a,i,j,v);h.update(raw);count+=1
                    if output is not None:output.write(raw)
                    mat[a,i,j]=v
                    for k,(_,y) in enumerate(probes):
                        re,im=pair(y[a][i],y[b][j]);quadratic[k][0]+=v*re;quadratic[k][1]+=v*im
            for (a,i,j),v in mat.items():
                b=ids[tuple(x^y for x,y in zip(chars[a],mask))]
                assert mat[b,j,i]==(v if mode==0 else -v)
            for k,(vec,_) in enumerate(probes):
                direct=[0,0]
                for four in signed:
                    vals=[evaluate({ix[bs[j//N],j%N]:v for j,v in row.items()},vec) for row in four]
                    for i,j in product(range(4),repeat=2):
                        re,im=pair(vals[i],vals[j]);direct[0]+=Q[i][j]*re;direct[1]+=Q[i][j]*im
                assert quadratic[k]==[256*v for v in direct],(plane,mode,k,quadratic[k],direct)
                checks+=1
            counts.append(count);all_entries+=count
        digest=h.hexdigest();dig.update(bytes.fromhex(digest))
        print('ASSEMBLY|plane=%d%d|reference=%d|walsh=%s|sha256=%s|PASS'%(plane+(counts[0],','.join(map(str,counts[1:])),digest)),flush=True)
    assert num==1944
    print('SOURCE_ROWS|rows=%d|distinct=%d|all_exact_reconstruction=PASS'%(num,len(cache)),flush=True)
    print('TOTAL|entries=%d|sha256=%s|PASS'%(all_entries,dig.hexdigest()),flush=True)
    assert checks==60
    print('CONTROL|matrix_transpose_skew=PASS|direct_source_quadratic_checks=%d|PASS'%checks)
    print('SCOPE|exact_character_masked_coefficient_assembly|joint_PSD_OPEN|global_C11_OPEN')
if __name__=='__main__':
    if len(sys.argv)>1:
        with open(sys.argv[1],'wb') as output:main(output)
    else:main(None)
