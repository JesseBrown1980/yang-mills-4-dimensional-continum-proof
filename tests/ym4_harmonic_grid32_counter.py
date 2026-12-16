"""Exact flat integer stencil from VOL14-C paths; no numerical eigensolver."""
from itertools import product, permutations, combinations
from collections import defaultdict
DEN=46656
LOC=list(product((-1,0,1),repeat=4))
PLANES=list(combinations(range(4),2))
ZERO=(0,0,0,0)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def unit(i):return tuple(int(j==i) for j in range(4))
def block(x):return tuple((v+1)//3 for v in x)
def local(x):return tuple((v+1)%3-1 for v in x)
def tree():
    t=set()
    for z in LOC:
        x=ZERO
        for i,v in enumerate(z):
            if v==1:t.add((x,i));x=add(x,unit(i))
            if v==-1:x=sub(x,unit(i));t.add((x,i))
    assert len(t)==80
    return t

def stencils():
    out=[]
    for mu in range(4):
        row=defaultdict(int);n=0;total=0
        for z in LOC:
            pp=list(permutations([(i,v) for i,v in enumerate(z) if v]))
            w,r=divmod(DEN,81*len(pp)*len(pp));assert r==0
            for p in pp:
                for q in pp:
                    x=ZERO
                    for i,s in list(p)+[(mu,1)]*3+[(i,-v) for i,v in reversed(q)]:
                        if s<0:x=sub(x,unit(i))
                        row[x,i]+=s*w
                        if s>0:x=add(x,unit(i))
                    assert x==tuple(3*int(i==mu) for i in range(4));n+=1;total+=w
        assert n==10473 and total==DEN
        out.append({k:v for k,v in row.items() if v})
    return out

def inc(row,key,v):
    row[key]+=v
    if not row[key]:del row[key]
def basis():
    t=tree();b=defaultdict(dict);j=0
    for x in LOC:
        for i in range(4):
            if x[i]!=1 and (x,i) not in t:b[x,i][j]=1;j+=1
    assert j==136
    for mu in range(4):
        f=[x for x in LOC if x[mu]==1];assert len(f)==27
        for x in f[:-1]:b[x,mu][j]=1;b[f[-1],mu][j]=-1;j+=1
    assert j==240
    return b


WITNESS = (
    "433501009072f8ff1c080100eeaffdff2e5f00000853ffff50aa0200b750f9ff0a030100ec62feffbe5f04000915faff805b010040ebfeff2d600000"
    "f1ebffff57580200e913faff314b01004b98feff6991ffff2fc7ffff8e450300cc1bfbffef180500d97efbffe4af010077eeffff9f0fffff1e9e0000"
    "0d5f04004e2afbffa22902005f4effffe96c050045aafbff2b340200f30a0000521f0700ec1dfcffc6d80200a3bb00001a7e0100c937fbff64fafeff"
    "0f9f0000d12300005991ffff6b270200fef0fbff5300ffff7af30000d4e9030015e7fbff4bd6feffefb40100d06e00001e250000f82302007caafcff"
    "9d47fffff88b000046c0ffff69d9ffff9ce90300caf3fcffa580ffff199d01000cc5ffff26a8000080f30300f297fcff2755ffff634f0100563b0400"
    "8906fdfffe91ffff1c8f010033bb05008f80fcffeacfffffb02a02004a320400ce06fbff211300009e6effffa5dd0400f424fbff5b550600a7edfaff"
    "f5c6000040e1ffff59f104002ab3fbffc3abffff30120000b5040500d40bfcffbc5f0600f866fbff4e1d000049a700004e6c06000831fbffbdaf0600"
    "6d3cfbff19a9070005b6faff44aa0400d9d0f9ff8a0101001f89ffff3849000048020000439f05009a68faff0bd80000afb8ffffcd4e0700c6b8faff"
    "80fb0000b4cbfffff146000063050000f70305008c11fbff4da5000067cbffff80110000cc2b00009665050016b4fbff941207007878fbff4a960000"
    "f3e1ffff62edffff011c000019d60600d6f5faff42ba00004edfffff57730700291cfbff6fa500001cf7ffffd3dc0800d1cdfaff41d7000007efffff"
    "b6560300f9d9fcff0e490100d60d00009c2000004c140000185f03008b04fdff9c060100d82400005fc504003655fcfffa21010051380000081a0000"
    "c40600001d320300d1aafdff87b900001002000058140000dc2200001ddc0300aac0fcffc3af000088080000252200008a160000317a0400d98cfcff"
    "cccd00007fe1ffff731e04003d8efcff5ab600000bf9ffffe6f204008b6dfbff8ce3000002f5ffffa30d04008601fcff7adcffffba05000072350400"
    "3c92fbff0cee040088a3faffdbeaffff1ceeffffcf400400bb12fcffc31c00007dfbffff35c7030025effbff9555040051c8faff9a490000b5ffffff"
    "20b4040073f8faff7167040031a4faff9f660400b4b4f9ff673900005ed6010017f4ffffeda30000a0d8ffffb95801001738ffffe3ee00001f8affff"
    "49020000286effff934f0100a5b500006d290000e94ffeff8f520000ab8c0000b23cffff8d28feff6405010022cffdff9c7f0000f0f8fcff89180000"
    "4d120200af39ffff19160000366c0000b5a00100c41bffff466c01003c91fefff76effffa10400008c350100ab4dfffff26700009d0e00004d740000"
    "57befeff0e0f0000947cffffeab8000099b8feff2761000054c3fefff7080000077ffeff61e6ffff3f6800000d22ffffe1500000394c000048c1ffff"
    "54eaffffaca3ffff70c10000305b020056720000d644010063edffffa9e9ffff1dc50000e03c0100a7790000d04300006b220000130dffff17afffff"
    "f24effff7487ffffb068feff26f9feff5427fdffa01e020037d2010091a0010000020100203001005a1a000067ba0100ba1d010027db00004a5f0000"
    "4f010100e7b5ffffbe1b0100a50700005fb100001580ffffcd2f00004cebfeffbb6afffff30201003f21ffff293f00005d4efeffef71ffff8c7effff"
    "3b6200003832ffff3eceffffdda6feffc052ffff76a3feffb3d2ffffcc57feff685effff0c9a0b004adff8ffd07f0c00002ffaff24000e005a78fbff"
    "fedd0b00fe2efaffcdc10c00d929fbffadc20d003b38fcff75850d009d2dfbff4a460e005df2fbff08a90f006cb8fcffc7570000e7700100a3faffff"
    "15e50000b7beffff4763000019000000979f000030b9ffff6a1d0000598affff7095ffffe9c6ffff62ebffff0a8effff807bffff5a5affff39f6feff"
    "88b1f4ff7ff7060086a1f3ffddc3050084eff1ff9eb004003152f4ffd37005004674f3ff09960400d16cf2ffe5b303004ba9f2ff256f04005813f2ff"
    "25ca030012170d00b5f7000087e80c00ce8002009e0f0d00b443040006be08001f6affff02fd0800a9390000ba740900762a0100dc250a00e9c4feff"
    "65990a003164ffff32760b00241400002b3d0000359a0100811a0000d3210100731a0000b2b30000a349fffff0240000d55affff93b7ffff2366ffff"
    "8650ffff4dd6feff5d92feff9c00ffff0548feffb816ffffe6e5fdff2c38f3ffda1f01009ffdf2ff827dffff3d66f2ff07acfdffa4a8f7ffe9860000"
    "ba75f7ff79ccffff43ebf6ffe10dffff30d0f6ff24baffff70a4f6ffab64ffffc04e0000e9d0ffff2de000008836ffff701d020005acfdff601f0100"
    "afe8feff52080100a416feff613e0100259cfcffaa3d0100f38afcff4388000033ccfbff67ddffff9182faff9fb1ffff96d9feff88a9ffff2ef5feff"
    "aebaffff49fdfeffabd0ffff1d23ffffcab3ffff4b3fffff0b73ffff2045ffff8dbaffffa696ffff1d89ffff2d98ffff5b22ffff3599ffff7f6efeff"
    "67e20000f27afeff81cd01005942feffa7ae03004bcbfeff122f02008e6dfffff9df020016c8ffff27080400c4d0ffff767e04009cc200003c9a0400"
)
from math import isqrt
S=1<<80

def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cconj(a):return a[0],-a[1]
def iadd(a,b):return a[0]+b[0],a[1]+b[1]
def ineg(a):return -a[1],-a[0]
def imul(a,b):
    p=[x*y for x in a for y in b];return min(p)//S,-(-max(p)//S)
def sqrt_i(a):
    assert a[0]>=0
    return isqrt(a[0]*S),isqrt(a[1]*S)+1

def cpow_phase():
    c=(0,0)
    for _ in range(3):c=sqrt_i(((S+c[0])//2,-(-(S+c[1])//2)))
    s=sqrt_i(((S-imul(c,c)[1]),S-imul(c,c)[0]))
    p=[((S,S),(0,0))]
    for _ in range(31):
        a,b=p[-1];p.append((iadd(imul(a,c),ineg(imul(b,s))),iadd(imul(a,s),imul(b,c))))
    return p

def main():
    raw=bytes.fromhex(WITNESS);assert len(raw)==1920
    z=[(int.from_bytes(raw[i:i+4],'little',signed=True),int.from_bytes(raw[i+4:i+8],'little',signed=True)) for i in range(0,len(raw),8)];assert len(z)==240
    b=basis();L=stencils();face=[]
    for mu in range(4):
        f=defaultdict(int)
        for (x,i),v in L[mu].items():
            for j,c in b[local(x),i].items():inc(f,(block(x),j),v*c)
        face.append(f)
    def row(x,i):
        X=block(x);r=defaultdict(lambda:[0,0])
        for j,c in b[local(x),i].items():
            for h in (0,1):r[X][h]+=DEN*c*z[j][h]
        if local(x)[i]==1:
            for (Y,j),c in face[i].items():
                for h in (0,1):r[add(X,Y)][h]-=c*z[j][h]
        return {X:tuple(v) for X,v in r.items() if any(v)}
    H=defaultdict(lambda:[0,0]);M=defaultdict(lambda:[0,0])
    def pair(acc,a,b,c):
        for X,u in a.items():
            for Y,v in b.items():
                w=cmul(cconj(u),v);d=sub(Y,X)
                for h in (0,1):acc[d][h]+=c*w[h]
    for m,n in PLANES:
        for x in LOC:
            rr=[row(x,m),row(add(x,unit(m)),n),row(add(x,unit(n)),m),row(x,n)]
            curl=defaultdict(lambda:[0,0]);ss=(1,1,-1,-1)
            for s,r in zip(ss,rr):
                for X,v in r.items():
                    for h in (0,1):curl[X][h]+=s*v[h]
            pair(H,curl,curl,1)
            for i,j in combinations(range(4),2):
                pair(M,rr[i],rr[j],ss[i]*ss[j]);pair(M,rr[j],rr[i],-ss[i]*ss[j])
    p=cpow_phase();node=(9,20,25,3);hr=[0,0];mr=[0,0]
    for d in set(H)|set(M):
        assert all(abs(v)<=1 for v in d) and sum(abs(v) for v in d)<=2
        k=sum(a*b for a,b in zip(d,node))%32;a,b=p[k];n=sum(abs(v) for v in d);comp=(28900,29070,29241)[n]
        def prod(v,x):
            t=[v*y for y in x];return min(t),max(t)
        # Real of H*phase and of -i M*phase.
        h= iadd(prod(H[d][0],a),prod(-H[d][1],b))
        m= iadd(prod(M[d][0],b),prod(M[d][1],a))
        for i in (0,1):hr[i]+=comp*h[i];mr[i]+=comp*m[i]
    assert hr[0]>0 and mr[1]<-11*hr[1]
    assert -1000000*mr[1]>11521034*hr[1]
    assert -1000000*mr[0]<11521035*hr[0]
    print('COUNTER|N=32|node=9,20,25,3|H_positive=PASS|ratio_abs_between=11521034:11521035/1000000|C11_rejected=PASS')
    print('SCOPE|compensated_aligned_symbol_only|uncompensated_upper_bound_OPEN')
if __name__=='__main__':main()
