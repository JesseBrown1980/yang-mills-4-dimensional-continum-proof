"""Source-only compact integer witnesses against separate scalar budgets."""
from pathlib import Path
from struct import unpack
from ym4_anchor_budget_witness import rows,evals,POINTS,MODES,N

def main():
    data=list(rows());raw=Path(__file__).with_name('ym4_anchor_compact.hbp').read_text().splitlines()
    assert len(raw)==2
    best={}
    for mode,line in zip(('cyclic','defect'),raw):
        v=unpack('480b',bytes.fromhex(line));x=list(zip(v[::2],v[1::2]));assert len(x)==N
        d,vals=evals(data,POINTS['critical'],x);n=vals[MODES.index(mode)];best[mode]=(n,d)
        print('COMPACT|mode=%s|micro_floor=%d|numerator=%d|denominator=%d|PASS'%(mode,n*1000000//d,n,d))
    a,b=best['cyclic'];c,d=best['defect'];assert a*d+c*b>11*b*d
    print('SEPARATE|micro_floor=%d|C11=REJECT'%((a*d+c*b)*1000000//(b*d)))
    print('SCOPE|separate_uniform_scalar_budgets_only|joint_PSD_OPEN')
if __name__=='__main__':main()
