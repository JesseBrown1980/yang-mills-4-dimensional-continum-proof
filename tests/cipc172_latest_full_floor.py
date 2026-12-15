#!/usr/bin/env python3
"""CIPC172: full signed replay on the authenticated CIPC170 exact-field enclosure."""
from hashlib import sha256
from pathlib import Path
import sys
import cipc164_recentered_krylov as P

A=P.A
X=P.X
req=P.req
FIELD_SHA="47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1"


def read_field(path):
    raw=path.read_bytes()
    req(sha256(raw).hexdigest()==FIELD_SHA,"CIPC164 field pin")
    rows=raw.decode("ascii").splitlines()
    req(len(rows)==5185 and int(rows[0])==X.ONE,"field schema")
    out=[]
    for row in rows[1:]:
        li,*v=map(int,row.split())
        req(li==len(out) and len(v)==5 and v[4]>=0,"field row")
        out.append(tuple(v))
    return out


def cell(field,binary,base):
    req(0<=base<16,"cell")
    links=read_field(field)
    def qf(li):
        return links[li]
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    import cipc170_orthogonal_residual as M
    tree=M.K.domain(M.A.read_field(atlas/M.A.FIELD))
    M.C.measure(qf)
    g=M.K.gradient(qf)
    faces=M.N.face_data(qf,g)
    h=M.N.ambient_gradient(g,faces,tree)
    req(M.C.residual_bounds(h)==(152301,152302),"CIPC170 residual binding")
    M.K.certify_geometry(qf,faces,tree)
    cols=A.SQ.z_basis()
    geo=dict(LINKS=A.L.LINKS,cols=cols,LOC=X.LOC,path_of=X.path_of,
             sidx=X.sidx,unit=X.unit,side=X.SIDE,Mc=X.MC,planes=X.PLANES)
    gram=[sum(ci.get(k,0)*v for k,v in cj.items()) for ci in cols for cj in cols]
    rule,dsha=A.read_rule(atlas/A.DATA,gram)
    req(dsha==A.DATA_SHA,"rule pin")
    sh=A.Shares(qf,geo)
    center=X.COARSE[base]
    uses={}
    for pi in range(6):
        sq,faces=sh.square(center,pi)
        for fu,mu,cl,rows,lri,bq,nv in faces:
            key=(sq.Xc[fu],mu)
            uses[key]=uses.get(key,0)+1
    cache={}
    tn,td=21,20
    weights={0:(1,1),1:(tn*tn+td*td,2*tn*td),
             2:(tn**4+td**4,2*tn*tn*td*td)}
    for pi in range(6):
        sq,faces=sh.square(center,pi)
        A.structure(faces,sq.columns(faces))
        own,six,lam=[],[],[]
        for k,(u,w,ax) in enumerate(A.EDGES):
            mu=X.PLANES[pi][ax]
            sx=sh.six(sq.Xc[u],mu)
            req(sum(1 for slot,v in sx if slot==pi*4+k)==1,"own slot")
            lk=[A.ball_sum([v[c] for slot,v in sx]) for c in range(3)]
            tot=A.face_total(qf,geo,faces[A.FACE_OF_EDGE[k]])
            req(all(abs(lk[c][0]-tot[c][0])<=lk[c][1]+tot[c][1] for c in range(3)),"share enclosure")
            own.append(sh.share(center,pi,k))
            six.append(sx)
            lam.append(lk)
        o,d,den=A.corrections(rule,pi,own,six,lam)
        _,_,g,gr=A.square_form(qf,geo,center,pi,sh,cache,uses)
        for sg in A.PATTERNS:
            blob,ck=A.piece_chq(g,gr,o,d,den,pi,sg,weights)
            slack=P.native(binary,blob,ck)
            digest=sha256(blob).hexdigest()
            print("CIPC172_PIECE|base=%d|plane=%d|pattern=%d,%d|n=2880|sha256=%s|slack=%d|PASS"%
                  (base,pi,sg[0],sg[1],digest,slack),flush=True)
        print("CIPC172_SQUARE|base=%d|plane=%d|patterns=5|six_share_enclosures=PASS|PASS"%(base,pi),flush=True)
        del g,gr,o,d
    req(not cache and all(v==0 for v in uses.values()),"face cache census")
    print("CIPC172_CELL|base=%d|field_sha256=%s|rule_sha256=%s|pieces=30|PASS"%
          (base,FIELD_SHA,dsha),flush=True)


def fields(line,prefix,keys):
    a=line.split("|")
    req(a[0]==prefix and a[-1]=="PASS","row schema")
    vals=dict(x.split("=",1) for x in a[1:-1])
    req(len(a)==len(keys)+2 and set(vals)==set(keys),"row keys")
    return vals


def reconcile(path):
    expected={(b,p,s) for b in range(16) for p in range(6) for s in A.PATTERNS}
    pieces={}
    squares=set()
    cells=set()
    least=None
    for line in path.read_text(encoding="ascii").splitlines():
        if line.startswith("CIPC172_PIECE|"):
            v=fields(line,"CIPC172_PIECE",("base","plane","pattern","n","sha256","slack"))
            key=(int(v["base"]),int(v["plane"]),tuple(map(int,v["pattern"].split(","))))
            req(key in expected and key not in pieces,"piece coverage")
            digest=v["sha256"]
            slack=int(v["slack"])
            req(v["n"]=="2880" and len(digest)==64 and all(c in "0123456789abcdef" for c in digest) and slack>=1<<61,"native certificate")
            pieces[key]=digest
            least=slack if least is None else min(least,slack)
        elif line.startswith("CIPC172_SQUARE|"):
            v=fields(line,"CIPC172_SQUARE",("base","plane","patterns","six_share_enclosures"))
            key=(int(v["base"]),int(v["plane"]))
            req(key not in squares and v["patterns"]=="5" and v["six_share_enclosures"]=="PASS","square coverage")
            squares.add(key)
        elif line.startswith("CIPC172_CELL|"):
            v=fields(line,"CIPC172_CELL",("base","field_sha256","rule_sha256","pieces"))
            b=int(v["base"])
            req(b not in cells and v["field_sha256"]==FIELD_SHA and v["rule_sha256"]==A.DATA_SHA and v["pieces"]=="30","cell pin")
            cells.add(b)
        else:
            req(False,"unknown row")
    req(set(pieces)==expected and squares=={(b,p) for b in range(16) for p in range(6)} and cells==set(range(16)),"complete coverage")
    print("CIPC172_FAN_IN|cells=16/16|squares=96/96|pieces=480/480|least_slack=%d|PASS"%least)
    margin=(1<<40)-7*152302*300*301
    req(margin>0,"chart correction margin")
    print("CIPC172_CHART|proxy=1/300|chart_gt=1/301|margin=%d|conditional_on_chart_transfer=YES|PASS"%margin)
    print("CIPC172_SCOPE|weighted_proxy_floor=1/300|t=21/20|recentered_field=%s|chart_transfer=CONDITIONAL|stationarity=OPEN|uniform=OPEN|continuum=OPEN"%FIELD_SHA)


if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="fan-in":
        reconcile(Path(sys.argv[2]))
    else:
        req(len(sys.argv)==5 and sys.argv[1]=="cell","usage")
        cell(Path(sys.argv[2]),str(Path(sys.argv[3]).resolve()),int(sys.argv[4]))
