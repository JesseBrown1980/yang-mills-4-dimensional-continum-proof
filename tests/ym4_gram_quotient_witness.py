"""Exact bilinear lower witnesses for fixed translated-reference Gram budgets."""
from pathlib import Path
from math import isqrt
from ym4_gram_redistribution import E,IX,DIM,N,DEN,translated_rows,eliminate,rows,matrices
from ym4_circle_gram_lift import packed
F=142725

def main():
    _,rr,m=translated_rows();p=set(eliminate(rr));assert len(p)==2388
    for plane,blocks,signed in rows():
        path=Path(__file__).parent.joinpath('quotient-%d%d.txt'%plane)
        x={};y={};seen=set()
        for line in path.read_text().splitlines():
            j,a,b=map(int,line.split());assert j in p and j not in seen and (a or b)
            seen.add(j);x[j]=a;y[j]=b
        def energy(z):
            g=sum(44//w*sum(v*z.get(j,0) for j,v in r.items())**2 for r,w in zip(rr,m))
            correction=44*DEN*DEN*sum((1-11*(j<N))*v*v for j,v in z.items())
            return g,F*g+correction
        ax,bx=energy(x);ay,by=energy(y);assert min(ax,bx,ay,by)>0
        magnetic=0
        for i,j,v in packed(matrices(signed)[0][1],4*N):
            a=IX[blocks[i//N]]*N+i%N;b=IX[blocks[j//N]]*N+j%N
            magnetic+=v*x.get(a,0)*y.get(b,0)
        # |x* M y| <= C sqrt((x* G x)(y* G y)) is necessary for +/-M <= CG.
        for name,num,den in [('translated',(44*magnetic)**2,ax*ay),('positive',(44*F*magnetic)**2,bx*by)]:
            assert num>121*den
            lo=isqrt(num*1000000//den)
            assert lo*lo*den<=1000000*num<(lo+1)*(lo+1)*den
            print('WITNESS|plane=%d%d|reference=%s|support=%d|C_lower_milli=%d|numerator=%d|denominator=%d|C11=REJECT'%(plane+(name,len(seen),lo,num,den)),flush=True)
    print('SCOPE|fixed_natural_magnetic_and_reference_representatives_only|global_torus_C11_OPEN')
if __name__=='__main__':main()
