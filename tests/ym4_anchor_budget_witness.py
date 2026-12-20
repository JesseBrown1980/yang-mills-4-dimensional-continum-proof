"""Integer-only physical-torus Rayleigh witnesses; no numerical eigensolver."""
from pathlib import Path
from ym4_circle_gram_lift import rows,N,cmul
from ym4_anchor_family import CHARS,walsh
MODES=('anchored','all_anchor','cyclic','defect','split','walsh_split')
POINTS={'zero':[(0,1)]*4,'critical':[(5404,3839),(-6785,3664),(-1123,1805),(494,1405)]}

def phases(bs,t):
    out=[]
    for X in bs:
        z=(1,0)
        for x,(a,b) in zip(X,t):
            d=a*a+b*b;v=(b*b-a*a,2*a*b)
            assert v[0]*v[0]+v[1]*v[1]==d*d
            assert x in (0,1)
            z=cmul(z,v if x else (d,0))
        out.append(z)
    return out

def evals(data,t,x):
    h=0;M=[]
    for plane,bs,rs in data:
        z=phases(bs,t);a=[cmul(p,v) for p in z for v in x];q=[0]*4
        for four in rs:
            v=[(sum(c*a[j][0] for j,c in r.items()),sum(c*a[j][1] for j,c in r.items())) for r in four]
            h+=sum(sum(t[k] for t in v)**2 for k in range(2))
            for k in range(4):
                w=v[k:]+v[:k]
                q[k]+=2*sum(w[i][0]*w[j][1]-w[i][1]*w[j][0] for i in range(4) for j in range(i+1,4))
        M.append(q)
    assert h>0
    cyc=[sum(q) for q in M];defect=[4*q[0]-s for q,s in zip(M,cyc)]
    w=[[sum(walsh(c,k)*q[k] for k in range(4)) for c in CHARS] for q in M]
    assert all(sum(q)==4*m[0] for q,m in zip(w,M))
    # All numerator budgets at the common scale four times H.
    return 4*h,[4*sum(abs(q[0]) for q in M),4*sum(max(map(abs,q)) for q in M),sum(map(abs,cyc)),sum(map(abs,defect)),sum(map(abs,cyc))+sum(map(abs,defect)),sum(abs(v) for q in w for v in q)]

def main():
    data=list(rows());best={}
    for name,t in POINTS.items():
        for line in Path(__file__).with_name('witness-'+name+'.txt').read_text().splitlines():
            mode,v=line.split('|');assert mode in MODES
            x=[tuple(map(int,a.split(','))) for a in v.split(';')];assert len(x)==N and all(len(a)==2 for a in x)
            h,vals=evals(data,t,x)
            for m,n in zip(MODES,vals):
                if m not in best or n*best[m][1]>h*best[m][0]:best[m]=(n,h,name,mode)
    for mode in MODES:
        n,d,name,seed=best[mode];print('LOWER|mode=%s|point=%s|witness=%s|micro_floor=%d|numerator=%d|denominator=%d|PASS'%(mode,name,seed,n*1000000//d,n,d))
    c,a,*_=best['cyclic'];f,b,*_=best['defect'];assert c*b+f*a>11*a*b
    print('SEPARATE_BUDGET|sum_micro_floor=%d|C11=REJECT'%(1000000*(c*b+f*a)//(a*b)))
    print('SCOPE|separate_uniform_scalar_budgets_only|joint_matrix_budget_OPEN|global_C11_OPEN')
if __name__=='__main__':main()
