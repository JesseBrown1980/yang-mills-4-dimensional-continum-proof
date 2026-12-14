#!/usr/bin/env python3
"""CIPC166: full signed replay on the authenticated CIPC164 exact-field enclosure."""
from hashlib import sha256
from pathlib import Path
import sys
import cipc164_recentered_krylov as P

A=P.A
X=P.X
req=P.req
FIELD_SHA="efbe90f6397096ee0d04aa4845eb44f1209d917e27325d617c1c8f85d09f5fb2"
PILOT={
    (1,1):"a6701608bb5b48f38a6e81328005278b5e87135ba9fb3fc1f6600324047e7389",
    (1,-1):"1e31e903ff4a54a9b595ceda5f81b04baf79ef274ae88f30a687b2ce165e8e2a",
    (1,0):"096fd2afe1550e4bc9269d314bbab3e81b232618513f09ea5807605af1d38dc1",
    (0,1):"44444dc67c9c5e942ea8c65377e689ed845c2b7e102e9c981816b423c67afa58",
    (0,0):"90b69ca5b6e88f2f2c79687450317ff1493379d53aa57eeb7ee07c41057c1562",
}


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
            if base==9 and pi==0:
                req(digest==PILOT[sg],"CIPC164 pilot digest")
            print("CIPC166_PIECE|base=%d|plane=%d|pattern=%d,%d|n=2880|sha256=%s|slack=%d|PASS"%
                  (base,pi,sg[0],sg[1],digest,slack),flush=True)
        print("CIPC166_SQUARE|base=%d|plane=%d|patterns=5|six_share_enclosures=PASS|PASS"%(base,pi),flush=True)
        del g,gr,o,d
    req(not cache and all(v==0 for v in uses.values()),"face cache census")
    print("CIPC166_CELL|base=%d|field_sha256=%s|rule_sha256=%s|pieces=30|PASS"%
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
        if line.startswith("CIPC166_PIECE|"):
            v=fields(line,"CIPC166_PIECE",("base","plane","pattern","n","sha256","slack"))
            key=(int(v["base"]),int(v["plane"]),tuple(map(int,v["pattern"].split(","))))
            req(key in expected and key not in pieces,"piece coverage")
            digest=v["sha256"]
            slack=int(v["slack"])
            req(v["n"]=="2880" and len(digest)==64 and all(c in "0123456789abcdef" for c in digest) and slack>=1<<61,"native certificate")
            pieces[key]=digest
            least=slack if least is None else min(least,slack)
        elif line.startswith("CIPC166_SQUARE|"):
            v=fields(line,"CIPC166_SQUARE",("base","plane","patterns","six_share_enclosures"))
            key=(int(v["base"]),int(v["plane"]))
            req(key not in squares and v["patterns"]=="5" and v["six_share_enclosures"]=="PASS","square coverage")
            squares.add(key)
        elif line.startswith("CIPC166_CELL|"):
            v=fields(line,"CIPC166_CELL",("base","field_sha256","rule_sha256","pieces"))
            b=int(v["base"])
            req(b not in cells and v["field_sha256"]==FIELD_SHA and v["rule_sha256"]==A.DATA_SHA and v["pieces"]=="30","cell pin")
            cells.add(b)
        else:
            req(False,"unknown row")
    req(set(pieces)==expected and squares=={(b,p) for b in range(16) for p in range(6)} and cells==set(range(16)),"complete coverage")
    req(all(pieces[9,0,s]==d for s,d in PILOT.items()),"pilot digest fan-in")
    print("CIPC166_FAN_IN|cells=16/16|squares=96/96|pieces=480/480|pilot_digests=5/5|least_slack=%d|PASS"%least)
    print("CIPC166_SCOPE|weighted_proxy_floor=1/300|t=21/20|recentered_field=%s|chart_transfer=CONDITIONAL|stationarity=OPEN|uniform=OPEN|continuum=OPEN"%FIELD_SHA)


if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="fan-in":
        reconcile(Path(sys.argv[2]))
    else:
        req(len(sys.argv)==5 and sys.argv[1]=="cell","usage")
        cell(Path(sys.argv[2]),str(Path(sys.argv[3]).resolve()),int(sys.argv[4]))
