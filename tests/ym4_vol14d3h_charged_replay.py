#!/usr/bin/env python3
"""D3F rational-source charged modular jet replay; no real sign conclusions."""
from itertools import product, permutations
from pathlib import Path
from hashlib import sha256
import sys
SH=(3,6,3,3); Z=(0,)*4; CENTRES=(Z,(0,3,0,0))
OFF=tuple(product((-1,0,1),repeat=4))
LINKS=tuple((x,m) for x in product(*(range(n) for n in SH)) for m in range(4))
FACES=tuple((c,m) for c in CENTRES for m in range(4))
CHARS=tuple(product(range(4),range(2),range(4),range(4)))
FIX='305b5acbac5f7636908a2081754122fb79b4b7661fde44cb4fb5f4bfc028ec54'
def req(b,s):
    if not b: raise ValueError(s)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def step(x,m,s=1):return tuple(v+(s if j==m else 0) for j,v in enumerate(x))
def wrap(x):return tuple(v%n for v,n in zip(x,SH))
def word(z):return tuple((i,v) for i,v in enumerate(z) if v)
def walk(x,w):
    out=[]
    for m,s in w:
        y=step(x,m,s);out.append((x if s==1 else y,m,s));x=y
    return out
def face(c,m):return tuple((add(c,z),m) for z in OFF if z[m]==1)
class Replay:
    def __init__(self,ns,p):
        self.p=p;self.I=pow(3,(p-1)//4,p);req(self.I*self.I%p==p-1,'root')
        D=2**40;self.q={}
        for k,n in ns.items():
            den=(D*D+n*n)%p;req(den!=0,'denominator')
            a=(D*D-n*n)*pow(den,-1,p)%p;b=2*D*n*pow(den,-1,p)%p
            self.q[k]=((a-self.I*b)%p,(a+self.I*b)%p);req(self.q[k][0]*self.q[k][1]%p==1,'unit')
        self.tree={(wrap(x),m) for c in CENTRES for z in OFF for x,m,s in walk(c,word(z))}
        req(len(self.tree)==160 and all(ns[k]==0 for k in self.tree),'tree')
        self.cross={(wrap(x),m) for c,m in FACES for x,m in face(c,m)}
        req(len(self.cross)==216 and not self.tree&self.cross,'faces')
        self.rows={}
        for c,m in FACES:
            a=self.mean(c,m,self.redge,self.rmul,self.radd,self.rscale,self.rconj,(1,1,{},{}),(0,0,{},{}),False)
            b=self.mean(c,m,self.redge,self.rmul,self.radd,self.rscale,self.rconj,(1,1,{},{}),(0,0,{},{}),True)
            req(a==b,'first jet DAG/direct');f=set(face(c,m));req(a[0]*a[1]%p!=0,'mean')
            for row in a[2:]:
                req(all(k in f or (wrap(k[0]),k[1]) not in self.cross for k in row),'face support')
                req(sum(row.get(k,0) for k in f)%p!=0,'face inverse')
            self.rows[c,m]=a
        self.mu=self.multipliers()
    def inc(self,d,k,v):
        v=(d.get(k,0)+v)%self.p
        if v:d[k]=v
        elif k in d:del d[k]
    def radd(self,a,b):
        r=dict(a[2]);s=dict(a[3]);p=self.p
        for k,v in b[2].items():self.inc(r,k,v)
        for k,v in b[3].items():self.inc(s,k,v)
        return ((a[0]+b[0])%p,(a[1]+b[1])%p,r,s)
    def rscale(self,a,n):
        p=self.p;return (a[0]*n%p,a[1]*n%p,{k:v*n%p for k,v in a[2].items() if v*n%p},{k:v*n%p for k,v in a[3].items() if v*n%p})
    def rmul(self,a,b):
        p=self.p;r={};s={}
        for k,v in a[2].items():self.inc(r,k,v*b[1])
        for k,v in b[2].items():self.inc(r,k,a[0]*v)
        for k,v in a[3].items():self.inc(s,k,v*b[0])
        for k,v in b[3].items():self.inc(s,k,a[1]*v)
        return (a[0]*b[0]%p,a[1]*b[1]%p,r,s)
    def rconj(self,a):return (a[1],a[0],{k:-v%self.p for k,v in a[2].items()},{k:-v%self.p for k,v in a[3].items()})
    def redge(self,x,m,s):
        a,b=self.q[wrap(x),m]
        return (a,b,{(x,m):a},{(x,m):b}) if s==1 else (b,a,{(x,m):-a%self.p},{(x,m):-b%self.p})
    def mean(self,c,m,edge,mul,plus,scale,conj,one,zero,direct):
        p=self.p;y=step(c,m,3);out=zero
        def path(x,w):
            a=one
            for l in walk(x,w):a=mul(a,edge(*l))
            return a
        def cache(c0):
            a={Z:one}
            for z in sorted(OFF,key=lambda z:len(word(z)))[1:]:
                t=zero
                for j,s in word(z):
                    z0=step(z,j,-s);x=add(c0,z0)
                    t=plus(t,mul(a[z0],edge(x if s==1 else step(x,j,-1),j,s)))
                a[z]=scale(t,pow(len(word(z)),-1,p))
            return a
        if not direct:a,b=cache(c),cache(y)
        for z in OFF:
            mid=((m,1),)*3
            if direct:
                ps=tuple(permutations(word(z)));w=pow(81*len(ps)**2,-1,p)
                for a0 in ps:
                    for b0 in ps:out=plus(out,scale(path(c,a0+mid+tuple((j,-s) for j,s in reversed(b0))),w))
            else:out=plus(out,scale(mul(mul(a[z],path(add(c,z),mid)),conj(b[z])),pow(81,-1,p)))
        return out
    def phase(self,x,k):return pow(self.I,sum((v//n)*b*s for v,n,b,s in zip(x,SH,k,(1,2,1,1)))%4,self.p)
    def field(self,k,which):
        p=self.p;z={l:0 if l in self.tree else (17*(i+1)**2+31*which*(i+1)+sum(k))%p for i,l in enumerate(LINKS)}
        def get(x,m):return z[wrap(x),m]*self.phase(x,k)%p
        def shift(f,delta):
            for x,j in f:z[wrap(x),j]=(get(x,j)-delta)*pow(self.phase(x,k),-1,p)%p
        for c,m in FACES:
            f=face(c,m);shift(f,sum(get(*l) for l in f)*pow(27,-1,p)%p)
            req(sum(get(*l) for l in f)%p==0,'section')
        def evalrow(row):return sum(v*get(*l) for l,v in row.items())%p
        for c,m in FACES:
            row=self.rows[c,m][which+1];f=face(c,m);shift(f,evalrow(row)*pow(sum(row.get(l,0) for l in f)%p,-1,p)%p)
        req(all(evalrow(a[which+1])==0 for a in self.rows.values()),'tangent');req(all(z[l]==0 for l in self.tree),'tree tangent')
        return get
    def plaquettes(self):
        for x,m in LINKS:
            for n in range(m+1,4):yield walk(x,((m,1),(n,1),(m,-1),(n,-1)))
    def multipliers(self):
        p=self.p;grad={l:0 for l in LINKS};inv=pow(2*self.I,-1,p)
        for ls in self.plaquettes():
            a=b=1
            for x,m,s in ls:
                v,w=self.q[wrap(x),m];a=a*(v if s==1 else w)%p;b=b*(w if s==1 else v)%p
            sine=(b-a)*inv%p
            for x,m,s in ls:grad[wrap(x),m]=(grad[wrap(x),m]+s*sine)%p
        return {(c,m):sum(grad[wrap(x),j] for x,j in face(c,m))*pow(self.rows[c,m][0]*self.rows[c,m][1]%p,-1,p)%p for c,m in FACES}
    # e+=j+I*k is upper-right 1; e-=j-I*k is lower-left -4.
    # Jet (base diagonal, first upper/lower, mixed diagonal).
    def jmul(self,A,B):
        a,b,u,v,c,d=A;e,f,s,t,g,h=B
        return tuple(x%self.p for x in (a*e,b*f,a*s+u*f,b*t+v*e,c*e+a*g+u*t,d*f+b*h+v*s))
    def sector(self,k,direct):
        p=self.p;u=self.field(k,1);v=self.field(tuple(-x for x in k),2)
        def edge(x,m,s):
            a,b=self.q[wrap(x),m];r=u(x,m);t=v(x,m);h=-2*r*t
            return tuple(x%p for x in ((a,b,a*r,-4*b*t,a*h,b*h) if s==1 else (b,a,-a*r,4*b*t,b*h,a*h)))
        def plus(a,b):return tuple((x+y)%p for x,y in zip(a,b))
        def scale(a,n):return tuple(x*n%p for x in a)
        def conj(a):return (a[1],a[0],-a[2]%p,-a[3]%p,a[5],a[4])
        one=(1,1,0,0,0,0);zero=(0,)*6;inv2=pow(2,-1,p);inv2i=pow(2*self.I,-1,p)
        href=haug=0
        for ls in self.plaquettes():
            j=one
            for l in ls:j=self.jmul(j,edge(*l))
            a,b,s,t,c,d=j;req(a*b%p==1,'plaquette norm')
            href=(href-s*t*inv2)%p;haug=(haug-(c+d)*inv2)%p
        for c,m in FACES:
            args=(c,m,edge,self.jmul,plus,scale,conj,one,zero)
            a,b,s,t,g,h=self.mean(*args,False)
            req((a,b)==self.rows[c,m][:2] and s==0 and t==0,'mixed tangent')
            if direct:req((a,b,s,t,g,h)==self.mean(*args,True),'mixed DAG/direct')
            haug=(haug-self.mu[c,m]*(a*h-b*g)*inv2i)%p
        return href,haug,(2*haug-href)%p

def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'docs/certificate-atlas/FIXTURE-YM4-VOL14D3F-RATIONAL-STAGGERED-20261126.txt'
    cell=int(sys.argv[2]) if len(sys.argv)>2 else 0;cells=int(sys.argv[3]) if len(sys.argv)>3 else 20
    req(0<=cell<cells,'cell');data=path.read_bytes();req(sha256(data).hexdigest()==FIX,'source')
    for line in data.decode('ascii').splitlines():
        d,vs,w=line.split('|');vals=tuple(map(int,vs.split(',')));req(len(w)==648 and len(vals)==33,'shape')
        ns=dict(zip(LINKS,(vals[int(ch,36)] for ch in w)))
        for p in (65537,998244353):
            r=Replay(ns,p)
            for i,k in enumerate(CHARS):
                if i%cells!=cell:continue
                h,a,t=r.sector(k,i in (0,127))
                print('CHARGED|delta='+d+'|prime='+str(p)+'|sector='+str(i)+'|key='+','.join(map(str,k))+'|href='+str(h)+'|haug='+str(a)+'|twice_pencil='+str(t),flush=True)
    print('CHARGED_REPLAY_PASS|cell='+str(cell)+'|cells='+str(cells)+'|scope=MODULAR_DIRECTIONAL_ONLY|positivity=NOT_COMPUTED')
if __name__=='__main__':main()
