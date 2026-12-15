"""CIPC177 structural dependencies of the exact CIPC158 chart on 6^4.
Support overestimates are deliberate: no numerical cancellation is assumed.
"""
from itertools import product, permutations, combinations
from hashlib import sha256
from pathlib import Path
import sys

def req(ok, msg):
    if not ok: raise ValueError(msg)

def idx(s,m):
    n=0
    for x in s: n=6*n+x%6
    return 4*n+m

def walk(s, steps):
    pos=list(s); out=[]
    for m,sg in steps:
        if sg<0: pos[m]-=1
        out.append(idx(pos,m))
        if sg>0: pos[m]+=1
    return out

loc=list(product((-1,0,1),repeat=4)); blocks=list(product(range(2),repeat=4))
tree=set(); faces=[]; paths_total=0; owner={}
for block in blocks:
    root=tuple(3*x for x in block)
    for z in loc: tree.update(walk(root,tuple((m,x) for m,x in enumerate(z) if x)))
    for mu in range(4):
        crossing=sorted(idx(tuple(x+y for x,y in zip(root,z)),mu) for z in loc if z[mu]==1)
        f=len(faces); support=set(); pairs=0
        for i in crossing:
            req(i not in owner,'face ownership'); owner[i]=f
        for z in loc:
            start=tuple(x+y for x,y in zip(root,z)); end=tuple(x+3*(i==mu) for i,x in enumerate(start))
            mid=walk(start,((mu,1),)*3); support.update(mid)
            req(len(set(mid)&set(crossing))==1,'one crossing')
            ps=list(permutations(tuple((m,x) for m,x in enumerate(z) if x)))
            for p in ps:
                support.update(walk(root,p)); support.update(walk(end,tuple((m,-sg) for m,sg in reversed(p))))
            pairs+=len(ps)*len(ps)
        req(pairs==10473,'face paths'); paths_total+=pairs
        faces.append((crossing,support))
req(len(tree)==1280 and len(owner)==1728 and not tree&set(owner),'geometry partition')
req(paths_total==670272,'path census')
for f,(cl,support) in enumerate(faces):
    req(set(cl)==set(support)&set(owner),'independent crossing correction')
# Orthogonal integer Helmert basis; first selected pair preserves CIPC175.
# Each vector has k +1s followed by -k, so norm squared k(k+1).
groups=[]; by_link=[0]*5184
for f,(cl,support) in enumerate(faces):
    order=([253,257]+[i for i in cl if i not in (253,257)]) if 253 in cl else cl
    req(set(order)==set(cl),'basis order')
    prior=[]
    for k in range(1,27):
        v={i:1 for i in order[:k]};v[order[k]]=-k
        req(sum(v.values())==0 and sum(x*x for x in v.values())==k*(k+1),'metric')
        for w in prior: req(sum(x*w.get(i,0) for i,x in v.items())==0,'orthogonal')
        prior.append(v); g=len(groups);groups.append((f,k,k*(k+1),v))
        for i in v: by_link[i]|=1<<g
for i in range(5184):
    if i not in tree and i not in owner:
        g=len(groups);groups.append((-1,i,1,{i:1}));by_link[i]=1<<g
req(len(groups)==3840,'dimension');req(sum(1 for g in groups if g[0]<0)==2176,'internal')
def union(xs):
    a=0
    for x in xs:a|=x
    return a
face_deps=[union(by_link[i] for i in support) for cl,support in faces]
corrected=[by_link[i]|(face_deps[owner[i]] if i in owner else 0) for i in range(5184)]
req(all(not corrected[i] for i in tree),'fixed tree')
# Each plaquette is a hyperedge: all higher derivatives with groups not
# jointly present in any hyperedge are identically zero wherever chart exists.
adj=[0]*len(groups); direct=[0]*len(groups); hist={}; hyper=[]; seen=set()
def clique(m,rows):
    x=m
    while x:
        b=x&-x;g=b.bit_length()-1;rows[g]|=m;x-=b
for s in product(range(6),repeat=4):
    for i,j in combinations(range(4),2):
        si=tuple(x+(m==i) for m,x in enumerate(s));sj=tuple(x+(m==j) for m,x in enumerate(s))
        ids=(idx(s,i),idx(si,j),idx(sj,i),idx(s,j));d=union(corrected[k] for k in ids);e=union(by_link[k] for k in ids)
        req(e&d==e,'direct subset');clique(d,adj);clique(e,direct);hyper.append((ids,d));seen.add(d);n=d.bit_count();hist[n]=hist.get(n,0)+1
req(len(hyper)==7776,'plaquette census')
req(all((a>>i)&1 for i,a in enumerate(adj)),'all groups represented')
# Independent reciprocity and exact support count.
for i,a in enumerate(adj):
    x=a
    while x:
        b=x&-x;j=b.bit_length()-1;req((adj[j]>>i)&1,'reciprocity');x-=b
N=len(groups); edges=(sum(a.bit_count() for a in adj)-N)//2;de=(sum(a.bit_count() for a in direct)-N)//2
allpairs=N*(N-1)//2
req(de<=edges<=allpairs,'pair census')
# Exact certificate of structural zero using absence from all hyperedges.
# Find disjoint partners for the CIPC175 group.
g0=next(i for i,g in enumerate(groups) if g[3]=={253:1,257:-1})
zeros=[i for i in range(N) if not (adj[g0]>>i)&1]
req(len(zeros)==N-adj[g0].bit_count(),'zero count')
print('CIPC177_GEOMETRY|tree=1280|faces=64|crossings=1728|path_pairs=670272|plaquettes=7776|PASS|json=0')
print('CIPC177_GRAM|groups=3840|dimensions=11520|crossing_groups=1664|internal_groups=2176|orthogonal_pair_checks=20800|metric_min=1|metric_max=702|PASS|json=0')
print(f'CIPC177_HYPER|distinct_supports={len(seen)}|min_groups={min(hist)}|max_groups={max(hist)}|face_min={min(x.bit_count() for x in face_deps)}|face_max={max(x.bit_count() for x in face_deps)}|PASS|json=0')
print(f'CIPC177_EDGES|all_pairs={allpairs}|direct_pairs={de}|corrected_pairs={edges}|structural_zero_pairs={allpairs-edges}|max_neighbors={max(a.bit_count()-1 for a in adj)}|PASS|json=0')
print(f'CIPC177_SELECTED|group={g0}|possible_neighbors={adj[g0].bit_count()-1}|zero_neighbors={len(zeros)}|first_zero={zeros[0]}|PASS|json=0')
print('CIPC177_SCOPE|nonzero_edges=UPPER_SUPPORT_ONLY|cross_block_values=OPEN|full_positivity=OPEN|stationarity=OPEN|PASS|json=0')
if len(sys.argv)>1:
    p=Path(sys.argv[1]);p.mkdir(parents=True,exist_ok=True)
    data=''.join(f'{i}|{f}|{k}|{metric}|'+','.join(f'{l}:{v[l]}' for l in sorted(v))+'\n' for i,(f,k,metric,v) in enumerate(groups));p.joinpath('GROUPS.hbp').write_text(data,encoding='ascii')
    p.joinpath('SUPPORTS.hbp').write_text(''.join(f'{i}|'+','.join(str(k) for k in ids)+'|'+format(d,'x')+'\n' for i,(ids,d) in enumerate(hyper)),encoding='ascii')
    p.joinpath('ADJACENCY.hbp').write_text(''.join(f'{i}|{a:x}\n' for i,a in enumerate(adj)),encoding='ascii')
    for name in ('GROUPS.hbp','SUPPORTS.hbp','ADJACENCY.hbp'):
        print(f'CIPC177_DIGEST|file={name}|sha256={sha256(p.joinpath(name).read_bytes()).hexdigest()}|PASS|json=0')
