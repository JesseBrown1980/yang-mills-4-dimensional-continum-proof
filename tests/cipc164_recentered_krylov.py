#!/usr/bin/env python3
"""CIPC164: authenticated four-step candidate and direct recentered signed pilot."""
from hashlib import sha256
from pathlib import Path
import sys
import cipc159_newton_action as N
import cipc163_nonlinear_candidate as C
from cipc157_stationarity import domain,gradient
from cipc153_augmented import native
import cipc162_local_schur as L

A=N.A
X=N.X
S=N.S
Z=N.Z
req=N.req


def read_candidate(path,tree,faces):
    raw=path.read_bytes()
    rows=raw.decode("ascii").splitlines()
    req(len(rows)==5185 and int(rows[0])==S,"CIPC160 candidate schema")
    exact=[]
    for row in rows[1:]:
        li,*vals=map(int,row.split())
        req(li==len(exact) and len(vals)==3,"candidate row")
        req(li not in tree or all(v==0 for v in vals),"tree zero")
        exact.append(vals)
    for f in faces:
        for c in range(3):
            req(sum(exact[li][c] for li in f[4])==0,"exact crossing sums")
    dx=[[(n,0) for n in u] for u in exact]
    req(N.scaled_norm(dx)<=2871200,"frozen CIPC160 norm")
    print("CIPC164_INPUT|links=5184|crossing_sums=192|sha256=%s|PASS"%sha256(raw).hexdigest(),flush=True)
    return dx


def reconstruct(qf,dx,faces,tree):
    trial=[X.qmul(qf(i),C.stereographic(u)) for i,u in enumerate(dx)]
    def tf(i):
        return trial[i]
    links=trial[:]
    for i,f in enumerate(faces):
        corr=C.correction(C.face_linear(tf,f))
        for li in f[4]:
            links[li]=X.qmul(trial[li],corr)
        print("CIPC164_FACE|index=%d|constraint=ENCLOSED|PASS"%i,flush=True)
    for li in tree:
        req(all(abs(links[li][j]-X.QONE[j])<=links[li][4] for j in range(4)),"tree gauge")
    return links


def signed_square(qf,binary,atlas,base,pi):
    cols=A.SQ.z_basis()
    geo=dict(LINKS=A.L.LINKS,cols=cols,LOC=X.LOC,path_of=X.path_of,
             sidx=X.sidx,unit=X.unit,side=X.SIDE,Mc=X.MC,planes=X.PLANES)
    gram=[sum(ci.get(k,0)*v for k,v in cj.items()) for ci in cols for cj in cols]
    rule,dsha=A.read_rule(atlas.joinpath(A.DATA),gram)
    req(dsha==A.DATA_SHA,"unchanged rule pin")
    center=X.COARSE[base]
    sh=A.Shares(qf,geo)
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
    _,_,g,gr=A.square_form(qf,geo,center,pi,sh)
    tn,td=21,20
    weights={0:(1,1),1:(tn*tn+td*td,2*tn*td),
             2:(tn**4+td**4,2*tn*tn*td*td)}
    for sg in A.PATTERNS:
        blob,ck=A.piece_chq(g,gr,o,d,den,pi,sg,weights)
        slack=native(binary,blob,ck)
        print("CIPC164_SIGNED|base=%d|plane=%d|pattern=%d,%d|n=2880|sha256=%s|slack=%d|PASS"%
              (base,pi,sg[0],sg[1],sha256(blob).hexdigest(),slack),flush=True)
    print("CIPC164_SQUARE|base=%d|plane=%d|patterns=5|unchanged_rule=YES|PASS"%(base,pi),flush=True)


def main():
    req(len(sys.argv)==6,"usage: candidate binary output base plane")
    path=Path(sys.argv[3])
    path.mkdir(parents=True,exist_ok=True)
    base,pi=int(sys.argv[4]),int(sys.argv[5])
    req(0<=base<16 and 0<=pi<6,"square index")
    atlas=Path(__file__).resolve().parent.parent.joinpath("docs/certificate-atlas")
    nv=A.read_field(atlas.joinpath(A.FIELD))
    tree=domain(nv)
    old=[X.qrat(t) for t in nv]
    def qf(li):
        return old[li]
    g=gradient(qf)
    faces=N.face_data(qf,g)
    h=N.ambient_gradient(g,faces,tree)
    req(17408967<=N.scaled_norm(h)<=17408969,"original residual")
    dx=read_candidate(Path(sys.argv[1]),tree,faces)
    N.clearance(dx,(S,0),faces)
    links=reconstruct(qf,dx,faces,tree)
    def cf(li):
        return links[li]
    C.measure(cf)
    ng=gradient(cf)
    nf=N.face_data(cf,ng)
    for f,ff in zip(faces,nf):
        req(all(abs(a-b)<=f[2][4]+ff[2][4] for a,b in zip(f[2][:4],ff[2][:4])),"fixed means enclosure")
    hh=N.ambient_gradient(ng,nf,tree)
    lo,hi=C.residual_bounds(hh)
    print("CIPC164_NONLINEAR|faces=64|lower_2p40=%d|upper_2p40=%d|linearized_upper_2p40=1586809|improved=%s|stationarity=%s|PASS"%
          (lo,hi,"YES" if hi<5490539 else "NOT_CERTIFIED","EXCLUDED" if lo>0 else "OPEN"),flush=True)
    raw=(str(S)+"\n"+"\n".join(str(i)+" "+" ".join(str(t) for t in q) for i,q in enumerate(links))+"\n").encode("ascii")
    (path.joinpath("FIELD-BALLS.hbp")).write_bytes(raw)
    print("CIPC164_FIELD|links=5184|sha256=%s|PASS"%sha256(raw).hexdigest(),flush=True)
    v=[N.norm_upper([u]) for u in dx]
    a,b=L.row_bound(L.geometry(),v)
    L.report("CIPC164_SCHUR",a,b,S)
    signed_square(cf,str(Path(sys.argv[2]).resolve()),atlas,base,pi)
    print("CIPC164|squares=1/96|pieces=5/480|stationarity=OPEN|uniform=OPEN|PASS",flush=True)


if __name__=="__main__":
    main()
