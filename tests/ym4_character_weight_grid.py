"""Exact finite-grid max-min allocation with aggregate-cost guard."""
from itertools import product


def min_cost(options,q,floor):
    # Dynamic programming over exact share sums. Values are (cost, lexicographic weights).
    states={0:(0,())}
    for plane in options:
        new={}
        for used,(cost,weights) in states.items():
            for w,(value,c) in plane.items():
                if value<floor or used+w>q:continue
                key=used+w;v=(cost+c,weights+(w,))
                if key not in new or v<new[key]:new[key]=v
        states=new
    return states.get(q)


def solve(options,q,cap,residual_floor,residual_cost):
    assert len(options)==6 and type(q) is int and q>=0
    assert all(type(x) is int for x in (cap,residual_floor,residual_cost)) and residual_cost>=0
    assert all(type(w) is int and 0<=w<=q and type(v) is int and type(c) is int and c>=0 for p in options for w,(v,c) in p.items())
    levels=sorted({min(v,residual_floor) for p in options for v,c in p.values()})
    lo,hi=0,len(levels)-1;best=None
    while lo<=hi:
        j=(lo+hi)//2;z=levels[j];r=min_cost(options,q,z)
        if r is not None and r[0]+residual_cost<=cap:
            best=(z,r[0]+residual_cost,r[1]);lo=j+1
        else:hi=j-1
    return best


def controls():
    cases=enumerated=empty=0
    for q in (3,5,7):
        for seed in range(16):
            options=[{w:(((w*(i+3)+seed*7+i*i)%23)-11,(w-i)**2+(seed+i)%3) for w in range(q+1) if (w+i+seed)%5!=0 or w==0} for i in range(6)]
            cap=10+seed*2;rf=(seed%7)-3;rc=seed%3
            best=None
            for k in product(*(p.keys() for p in options)):
                if sum(k)!=q:continue
                enumerated+=1
                cost=rc+sum(p[w][1] for p,w in zip(options,k))
                if cost>cap:continue
                z=min([rf]+[p[w][0] for p,w in zip(options,k)])
                a=(-z,cost,k)
                if best is None or a<best:best=a
            expected=None if best is None else (-best[0],best[1],best[2])
            assert solve(options,q,cap,rf,rc)==expected
            cases+=1;empty+=expected is None
    # Force distinct options, ties and an empty exact-share sum.
    opt=[{0:(4,1),1:(4,1)} for _ in range(6)]
    assert solve(opt,3,6,10,0)==(4,6,(0,0,0,1,1,1))
    assert solve(opt,7,100,10,0) is None
    assert solve(opt,3,5,10,0) is None
    print('WEIGHT_GRID|matched=%d|enumerated=%d|empty=%d|edge_controls=3|PASS'%(cases,enumerated,empty))
    # Review99 observed numerical eigenvalue/cost table, rounded to integer
    # units of 10^-12. This fixture certifies selection on the table only.
    actual=[
        {1:(-300037128849,3817711389710),2:(-300272307907,3822302282098),3:(-300510491226,3827082655698)},
        {1:(-322997277829,3853393941439),2:(-323072064220,3857893983231),3:(-323149018137,3862582938029)},
        {1:(-300949114856,3772198495871),2:(-300993215711,3776455753620),3:(-301040528987,3780908816602)},
        {1:(-381910185630,3949189422219),2:(-381918939486,3953795539093),3:(-381929451318,3958585971512)},
        {1:(-351954300154,3852262606886),2:(-351877359688,3856570971109),3:(-351802963238,3861071177831)},
        {1:(-325263136242,3800439978059),2:(-325099939135,3804672600277),3:(-324940453791,3809103179557)}]
    cap,rf,rc=26377975853159,-75262979318,3280275248497
    candidates=[];count=0
    for k in product((1,2,3),repeat=6):
        if sum(k)!=12:continue
        count+=1
        cost=rc+sum(p[w][1] for p,w in zip(actual,k))
        if cost<=cap:
            z=min([rf]+[p[w][0] for p,w in zip(actual,k)])
            candidates.append((-z,cost,k))
    z,c,k=min(candidates)
    assert count==len(candidates)==141
    assert solve(actual,12,cap,rf,rc)==(-z,c,k)==(-381910185630,26351653010925,(1,2,3,1,2,3))
    print('WEIGHT_GRID_TABLE|plane_options=18|share_compositions=141|guard_pass=141|selected=1,2,3,1,2,3|margin=-381910185630|cost=26351653010925|PASS')
    print('SCOPE|finite_tabulated_margin_and_cost_grid_only|production_PSD_OPEN')
if __name__=='__main__':controls()
