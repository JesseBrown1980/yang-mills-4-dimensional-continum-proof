"""CIPC142 full original assembly + independent native residual, with strict fan-in.
The source-seat matrix assembly is shared. No continuum or uniform-field claim.
"""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile

import ym4_vol14d3p_nonabelian_haug_floor as A
import ym4_vol14d3p_fan_in as F


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def independent_certify(binary, blob, ck):
    require(len(blob) == 36+8*(2880*2880+2880), "CHQ length")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)/"piece.chq"
        p.write_bytes(blob)
        out = subprocess.run([binary, str(p)], check=True, capture_output=True, text=True)
    lines = out.stdout.splitlines()
    require(len(lines) == 2 and lines[0].startswith("CHOL|") and
            lines[1].startswith("CIPC141_RESIDUAL|least_slack="), "native output")
    f = dict(t.split("=", 1) for t in lines[0].split("|")[1:])
    slack = int(lines[1].split("=", 1)[1])
    require(f == dict(n="2880", sigma=str(1<<31), tau=str(1<<30),
                      chol_bits="32", checksum=str(ck), certified="1",
                      least_slack_bits="62"), "native binding")
    require(slack >= 1<<61 and slack.bit_length() == 62, "native slack")
    print("CIPC142_RESIDUAL|sha256=%s|slack=%d" % (sha256(blob).hexdigest(), slack), flush=True)
    return 62


def fan_in(rows, expected):
    # Validate source-seat rows through their existing complete coverage gate.
    lines = Path(rows).read_text(encoding="ascii").splitlines()
    original = [l for l in lines if l.startswith(("D3P_PIECE|","D3P_SQUARE|","D3P_FLAT_SELFTEST|"))]
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)/"original.hbp"
        p.write_text("\n".join(original)+"\n", encoding="ascii")
        saved = sys.argv
        try:
            sys.argv = ["fan_in", str(p), expected]
            F.main()
        finally:
            sys.argv = saved
    want = {F.fields(l)[1]["chq_sha256"] for l in Path(expected).read_text(encoding="ascii").splitlines() if l}
    require(len(want) == 480, "expected digest coverage")
    seen = {}
    for l in lines:
        if not l.startswith("CIPC142_RESIDUAL|"):
            continue
        tag, f = F.fields(l)
        require(set(f) == {"sha256","slack"}, "residual schema")
        h, s = f["sha256"], int(f["slack"])
        require(h in want and h not in seen and s >= 1<<61 and s.bit_length() == 62, "residual mismatch")
        seen[h] = s
    require(set(seen) == want, "independent coverage")
    print("CIPC142|pieces=480/480|matrix_assembly=SHARED|integer_residual=INDEPENDENT|minimum_slack=%d|PASS" % min(seen.values()))


def replay(binary, cell, cells):
    # Explicit orchestration: no mutation of the source module or its functions.
    require(0 <= cell < cells <= 16, "cell")
    X, L, SQ = A.X, A.L, A.SQ
    atlas = Path(__file__).resolve().parent.parent / "docs/certificate-atlas"
    nv = A.read_field(atlas / A.FIELD)
    cache = {}
    def qf(li):
        if li not in cache:
            cache[li] = X.qrat(nv[li])
        return cache[li]
    cols = SQ.z_basis()
    geo = dict(LINKS=L.LINKS, cols=cols, LOC=X.LOC, path_of=X.path_of,
               sidx=X.sidx, unit=X.unit, side=X.SIDE, Mc=X.MC, planes=X.PLANES)
    gint = [sum(ci.get(k,0)*v for k,v in cj.items()) for ci in cols for cj in cols]
    rule, dsha = A.read_rule(atlas/A.DATA, gint)
    require(dsha == A.DATA_SHA, "rule pin")
    weights = {0:(1,1), 1:(841,840), 2:(354481,352800)}
    if cell == 0:
        A.flat_selftest(geo)
    sh = A.Shares(qf,geo)
    for base in range(cell,16,cells):
        center = X.COARSE[base]
        uses = {}
        for pi in range(6):
            sq, faces = sh.square(center,pi)
            for fu,mu,cl,rows,lri,bq,nv_ in faces:
                key = (sq.Xc[fu],mu)
                uses[key] = uses.get(key,0)+1
        hc = {}
        for pi in range(6):
            sq,faces = sh.square(center,pi)
            own,six,lam = [],[],[]
            for k,(u,w,ax) in enumerate(A.EDGES):
                mu = X.PLANES[pi][ax]
                sx = sh.six(sq.Xc[u],mu)
                require(sum(1 for slot,v in sx if slot == pi*4+k)==1,"own slot")
                lk = [A.ball_sum([v[e] for slot,v in sx]) for e in range(3)]
                tot = A.face_total(qf,geo,faces[A.FACE_OF_EDGE[k]])
                require(all(abs(lk[e][0]-tot[e][0]) <= lk[e][1]+tot[e][1] for e in range(3)),"share sum")
                own.append(sh.share(center,pi,k))
                six.append(sx)
                lam.append(lk)
            o,d,den = A.corrections(rule,pi,own,six,lam)
            sq,faces,g,gr = A.square_form(qf,geo,center,pi,sh,hc,uses)
            b = ",".join(map(str,center))
            p = ",".join(map(str,X.PLANES[pi]))
            for sg in A.PATTERNS:
                blob,ck = A.piece_chq(g,gr,o,d,den,pi,sg,weights)
                bits = independent_certify(binary,blob,ck)
                print("D3P_PIECE|block=%s|plane=%s|pattern=%d,%d|n=2880|chq_sha256=%s|least_slack_bits=%d|json=0" %
                      (b,p,sg[0],sg[1],sha256(blob).hexdigest(),bits),flush=True)
                del blob
            print("D3P_SQUARE|block=%s|plane=%s|faces=4|six_share_sums=PASS|json=0"%(b,p),flush=True)
            del g,gr,o,d


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "fan-in":
        fan_in(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 4:
        replay(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
    else:
        raise ValueError("usage: binary cell cells OR fan-in rows expected")
