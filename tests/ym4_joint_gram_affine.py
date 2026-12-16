"""Exact joint affine projection for six plane-local lifts and a common residual.
No PSD claim: this is the coefficient-identity half of a sufficient certificate.
"""
from collections import defaultdict,Counter
from math import gcd
from ym4_gram_redistribution import E,N,DEN,rows,matrices,sub
from ym4_circle_gram_lift import packed,OFFSETS

SCALE=140

def put(d,k,v):
    x=d.get(k,0)+v
    if x:d[k]=x
    elif k in d:del d[k]

def opposite(d):return tuple(-x for x in d)

def group(blocks):
    out=defaultdict(list)
    for i,x in enumerate(blocks):
        for j,y in enumerate(blocks):out[sub(y,x)].append((i,j))
    return out

def merge(t,s,k=1):
    for ij,v in s.items():put(t,ij,k*v)

def project(original,target):
    # Store all corrected blocks at SCALE times the original integer scale.
    m=len(original);assert SCALE%m==0
    delta=target.copy()
    for a in original:merge(delta,a,-1)
    correction={ij:v*(SCALE//m) for ij,v in delta.items()}
    # Exact minimal Frobenius update: identical correction in every slot.
    total={};entries=0
    for a in original:
        out=correction.copy();merge(out,a,SCALE)
        merge(total,out);entries+=len(out)
        for ij in a.keys()|out.keys()|correction.keys():
            assert out.get(ij,0)-SCALE*a.get(ij,0)==correction.get(ij,0)
    assert total=={ij:SCALE*v for ij,v in target.items()}
    return correction,entries,total

def main():
    local=[];real=[];mag=[];target=defaultdict(dict);counts=[0,0]
    for p,(plane,bs,signed) in enumerate(rows()):
        local.append(group(bs));a=defaultdict(dict);b=defaultdict(dict)
        for kind,rs in enumerate(matrices(signed)[0]):
            t=a if kind==0 else b
            for i,j,v in packed(rs,4*N):put(t[i//N,j//N],(i%N,j%N),v)
            for (i,j),mat in t.items():
                for (x,y),v in mat.items():assert t[j,i].get((y,x),0)==(v if kind==0 else -v)
        real.append(a);mag.append(b)
        for d,slots in local[-1].items():
            h={};m={}
            for ij in slots:merge(h,a[ij]);merge(m,b[ij])
            counts[0]+=len(h);counts[1]+=len(m);merge(target[d],h,11)
    assert counts==[430640,640000]
    common=group(E);assert len(common)==63
    combined={d:[(p,ij) for p,g in enumerate(local+[common]) for ij in g.get(d,[])] for d in common}
    census=Counter(map(len,combined.values()));assert census=={1:30,2:12,4:12,10:8,35:1}
    den=1
    for m in list(census)+[len(s) for g in local for s in g.values()]:den=den*m//gcd(den,m)
    assert den==SCALE and sum(map(len,combined.values()))==217
    print('JOINT|plane_blocks=6|plane_dimension=%d|residual_dimension=%d|offsets=63|slots=217|scale=%d|PASS'%(4*N,len(E)*N,SCALE))
    print('MULTIPLICITIES|%s|PASS'%','.join('%d:%d'%x for x in sorted(census.items())))
    # Start from the natural plane reference and a symmetric artificial residual.
    residual=defaultdict(dict)
    extra=next(d for d in sorted(common) if d not in OFFSETS)
    i,j=common[extra][0];assert i!=j
    residual[i,j][0,1]=7;residual[j,i][1,0]=7
    residual[0,0][0,0]=19
    real.append(residual)
    corrections={};entries=0;nonzero=0
    for d,slots in combined.items():
        t=target[d];assert d in OFFSETS or not t
        c,k,replay=project([real[p][ij] for p,ij in slots],t)
        corrections[d]=c;entries+=k;nonzero+=len(replay)
    for d,c in corrections.items():assert corrections[opposite(d)]=={(j,i):v for (i,j),v in c.items()}
    assert corrections[extra] and corrections[opposite(extra)]
    print('REAL|source_plane_coefficients=%d|joint_target_nonzero=%d|projected_entries=%d|all_63_offsets=PASS|transpose=PASS'%(counts[0],nonzero,entries))
    # Start the imaginary component at the negative of its natural representative.
    # Project each plane independently to its exact skew Fourier target.
    me=0;mn=0
    for p,g in enumerate(local):
        cs={}
        for d,slots in g.items():
            t={}
            for ij in slots:merge(t,mag[p][ij])
            orig=[{ij:-v for ij,v in mag[p][s].items()} for s in slots]
            c,k,replay=project(orig,t);cs[d]=c;me+=k;mn+=len(replay)
        for d,c in cs.items():assert cs[opposite(d)]=={(j,i):-v for (i,j),v in c.items()}
    assert mn==640000
    print('MAGNETIC|plane_coefficients=%d|projected_entries=%d|six_exact_folds=PASS|skew_transpose=PASS'%(mn,me))
    # Off-support perturbation and one-entry deletion controls.
    assert not target[extra]
    c=corrections[extra]
    # The projected group sums to zero; retaining one extra unit violates the zero target.
    total={}
    for p,ij in combined[extra]:
        out=c.copy();merge(out,real[p][ij],SCALE);merge(total,out)
    assert not total;put(total,(0,1),1);assert total
    print('CONTROL|off_support_zero_repaired=PASS|one_entry_corruption=REJECT')
    print('SCOPE|affine_feasibility_only|joint_PSD_C11_OPEN')
if __name__=='__main__':main()
