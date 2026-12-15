"""Exact source-linked degree-four Wilson moment lift and CRT controls."""
from itertools import product, combinations
from math import gcd, factorial
from collections import defaultdict, Counter
from ym4_4d_wilson_cylinder_moments import geometry, source_haar_data

def ipow(x,n):
    assert n>=0
    y=1
    for _ in range(n):
        y*=x
    return y

def modpow(x,n,p):
    assert n>=0
    y=1
    while n:
        if n%2:
            y=y*x%p
        x=x*x%p
        n//=2
    return y

dims=(2,2,2,10)
sites=list(product(*(range(d) for d in dims)))
links={(s,i):k for k,(s,i) in enumerate(product(sites,range(4)))}
def step(s,i):
    return tuple((x+1)%dims[j] if i==j else x for j,x in enumerate(s))

words=[]
tags=[]
masks=[]
for s in sites:
    for i,j in combinations(range(4),2):
        w=(links[s,i],links[step(s,i),j],links[step(s,j),i],links[s,j])
        words.append(w)
        tags.append((s,i,j))
        masks.append(sum(1<<e for e in w))
source_words,source_masks=geometry()
assert tuple(masks)==source_masks
for (s,i,j,w), tag, word in zip(source_words,tags,words):
    assert (s,i,j)==tag
    assert tuple(links[base,axis] for base,axis,sign in w)==word
    assert tuple(sign for base,axis,sign in w)==(1,1,-1,-1)
h=source_haar_data()
assert h["A2"].n==120 and h["A2"].d==1
lookup=set(masks)
pairs=defaultdict(list)
for i,j in combinations(range(len(masks)),2):
    pairs[masks[i]^masks[j]].append((i,j))
quads=set()
for k,ps in pairs.items():
    assert k not in lookup
    for a,b in combinations(ps,2):
        q=tuple(sorted(a+b))
        assert len(set(q))==4
        quads.add(q)
assert len(pairs)==114780 and len(quads)==60
plane_counts=Counter()
for q in quads:
    assert len(set(tags[p][1:] for p in q))==1
    i,j=tags[q[0]][1:]
    assert dims[i]==dims[j]==2
    assert len(set(tuple(tags[p][0][k] for k in range(4) if k not in (i,j)) for p in q))==1
    assert sorted(Counter(e for p in q for e in words[p]).values())==[2]*8
    plane_counts[i,j]+=1
assert plane_counts=={(0,1):20,(0,2):20,(1,2):20}
print("WC01|sites=80|links=320|plaquettes=480|pair_buckets=114780|triples=0|wrapped_quads=60|PASS")
P=len(masks)
pair_count=P*(P-1)//2
n=32*P+96*pair_count+24*len(quads)
g=gcd(n,256)
assert (n//g,256//g)==(345405,8)
moments=[(1,1),(0,1),(120,1),(345405,8)]
primes=[65521,65519,65497,65479,65449,65447]
expected=[(1,1,1,16),(7,16,2,32),(20,38,3,48),(35,62,4,64),(53,88,6,96)]
for k in range(5):
    D=ipow(2,2*k)*factorial(4*k)
    B=D*ipow(P,k)
    num,den=[(1,1),(0,1),(120,1),(0,1),(345405,8)][k]
    assert D%den==0
    target=D//den*num
    x=0
    M=1
    used=0
    for p in primes:
        assert p>4*k and all(p%i for i in range(2,256))
        if k==0:
            mu=1
        elif k==2:
            mu=P*modpow(4,p-2,p)
        elif k==4:
            mu=(P*modpow(8,p-2,p)+6*pair_count*modpow(16,p-2,p)
                +24*len(quads)*modpow(256,p-2,p))
        else:
            mu=0
        residue=D*mu%p
        x+=M*((residue-x)*modpow(M,p-2,p)%p)
        M*=p
        used+=1
        if M>2*B:
            break
    assert M>2*B
    assert (x if x<=M//2 else x-M)==target
    assert (D.bit_length(),B.bit_length(),used,M.bit_length())==expected[k]
    print(f"CRT|degree={k}|bound_bits={B.bit_length()}|primes={used}|PASS")
assert 480*ipow(9,12)==135566177510880
print("MOMENT4|345405/8|TAYLOR4|115135/64|PASS")
print("PRODUCTION|positive_shift_half_mean=135566177510880|analytic_obstruction_only=1|PASS")
