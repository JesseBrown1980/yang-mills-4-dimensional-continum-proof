"""Exact translated curl Gram reconstruction and positive reference completion."""
from collections import defaultdict,Counter
from math import gcd
from ym4_circle_gram_lift import rows,matrices,N,DEN,PLANES,unit,add,sub

E=sorted({(0,)*4}|{unit(i) for i in range(4)}|{add(unit(i),unit(j)) for i,j in PLANES})
DIM=len(E)*N
IX={x:i for i,x in enumerate(E)}

def lin(x,a,y,b):
    out={j:a*v for j,v in x.items() if a*v}
    for j,v in y.items():
        t=out.get(j,0)+b*v
        if t:out[j]=t
        elif j in out:del out[j]
    return out

def normalize(x,w,d):
    # Maintain d*x = sum_i w_i r_i, with d positive.
    g=0
    for v in x.values():g=gcd(g,v)
    if g>1:
        x={j:v//g for j,v in x.items()};d*=g
    g=d
    for v in w.values():g=gcd(g,v)
    if g>1:w={j:v//g for j,v in w.items()};d//=g
    return x,w,d

def translated_rows():
    result=[];multiplicity=[];natural=[]
    for plane,blocks,signed in rows():
        _,curls=matrices(signed)
        for r in curls:
            natural.append({IX[blocks[j//N]]*N+j%N:v for j,v in r.items()})
            support={blocks[j//N] for j in r};a=min(support)
            shifts=[sub(y,a) for y in E if all(add(x,sub(y,a)) in IX for x in support)]
            assert (0,)*4 in shifts and len(shifts) in (1,4,11)
            for t in shifts:
                shifted={IX[add(blocks[j//N],t)]*N+j%N:v for j,v in r.items()}
                assert len(shifted)==len(r)
                for j,v in r.items():assert shifted[IX[add(blocks[j//N],t)]*N+j%N]==v
                result.append(shifted);multiplicity.append(len(shifts))
    return natural,result,multiplicity

def eliminate(rr):
    piv={}
    for i in sorted(range(len(rr)),key=lambda i:len(rr[i])):
        x,w,d=normalize(rr[i],{i:1},1)
        while x:
            j=min(x);v=x[j]
            if j not in piv:
                if v<0:x={k:-t for k,t in x.items()};w={k:-t for k,t in w.items()}
                piv[j]=(x,w,d);break
            y,z,e=piv[j];g=gcd(v,y[j]);a=y[j]//g;b=-v//g
            x,w,d=normalize(lin(x,a,y,b),lin(w,a*e,z,b*d),d*e)
    return piv

def reconstruct(rr,piv):
    # Constant block ordered last; back-substitute within that block only.
    cert={}
    for j in reversed(range(DIM-N,DIM)):
        x,w,d=piv[j];x=x.copy();w=w.copy()
        for k in sorted(set(x)-{j}):
            assert k>j
            z,e=cert[k];v=x[k]
            x,w,d=normalize(lin(x,e,{k:1},-v*e),lin(w,e,z,-v*d),d)
        assert set(x)=={j};d*=x[j]
        if d<0:d=-d;w={k:-v for k,v in w.items()}
        g=d
        for v in w.values():g=gcd(g,v)
        d//=g;w={i:v//g for i,v in w.items()}
        assert d>0
        # Independently reconstruct every claimed integer identity from source rows.
        acc=defaultdict(int)
        for i,v in w.items():
            for k,t in rr[i].items():acc[k]+=v*t
        assert {k:t for k,t in acc.items() if t}=={j:d}
        cert[j]=(w,d)
    return cert

def natural_obstructions(natural):
    active={j for r in natural for j in r}
    for plane,blocks,signed in rows():
        pairs,_=matrices(signed)
        pair=add(unit(plane[0]),unit(plane[1]));i=blocks.index(pair)
        # A zero curl column with a nonzero magnetic column defeats any finite budget
        # for the fixed natural reference and magnetic representatives.
        for j in range(N):
            if IX[pair]*N+j in active:continue
            col=defaultdict(int)
            for a,b in pairs[1]:
                c=b.get(i*N+j,0)
                if c:
                    for k,v in a.items():col[k]+=c*v
            nonzero=[(k,v) for k,v in sorted(col.items()) if v]
            if nonzero:
                k,v=nonzero[0]
                print('NATURAL|plane=%d%d|zero_curl_coordinate=%d|magnetic_row=%d|numerator=%d|REJECT_FIXED_LIFT'%(plane+(IX[pair]*N+j,IX[blocks[k//N]]*N+k%N,v)))
                break
        else:raise AssertionError('missing obstruction')

def main():
    assert DIM==2640 and E[0]==(0,)*4
    pairs=Counter(sub(y,x) for x in E for y in E)
    assert Counter(pairs.values())=={1:42,3:12,4:8,11:1}
    assert len(pairs)==63 and sum(pairs.values())==121
    print('FOLD|blocks=11|offsets=63|ordered_pairs=121|kernel_blocks=58|hermitian_real_kernel_dim=%d|PASS'%(58*N*N))
    natural,rr,m=translated_rows();assert len(natural)==486 and len(rr)==3770
    natural_obstructions(natural)
    rr=[{(j+DIM-N)%DIM:v for j,v in r.items()} for r in rr]
    piv=eliminate(rr);assert len(piv)==2388 and all(j in piv for j in range(DIM-N,DIM))
    cert=reconstruct(rr,piv);assert len(cert)==N
    print('TRANSLATE|original_rows=%d|shifted_rows=%d|rank=%d|constant_coordinates=%d|PASS'%(len(natural),len(rr),len(piv),len(cert)))
    common=1
    for w,d in cert.values():common=common*d//gcd(common,d)
    cols=defaultdict(int);maxrow=0
    for w,d in cert.values():
        a={i:v*DEN*(common//d) for i,v in w.items()}
        maxrow=max(maxrow,sum(abs(x) for x in a.values()))
        for i,x in a.items():cols[i]+=abs(x)
    maxcol=max(cols.values());maxm=max(m);assert maxm==11
    epsden=-(-(maxm*maxrow*maxcol)//(common*common))
    assert epsden==12975 and epsden*common*common>=maxm*maxrow*maxcol
    # H_T >= P_const/epsden. Move that same diagonal mass uniformly to all 11
    # blocks. Each monomial has modulus one on the torus, so the fold is unchanged.
    floor_den=len(E)*epsden;assert floor_den==142725
    print('RECONSTRUCT|identities=%d|max_support=%d|common_den=%d|row_num=%d|col_num=%d|PASS'%(len(cert),max(len(w) for w,d in cert.values()),common,maxrow,maxcol))
    print('REFERENCE|constant_floor=1/%d|full_gram_floor=1/%d|fold_unchanged=PASS'%(epsden,floor_den))
    print('SCOPE|strict_reference_Gram_completion|magnetic_C11_OPEN')
if __name__=='__main__':main()
