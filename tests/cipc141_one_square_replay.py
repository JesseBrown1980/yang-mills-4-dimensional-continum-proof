"""CIPC-141: source-seat assembly, separately implemented native residual replay.
This is not independent augmented-Hessian assembly or a continuum proof.
"""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile
import ym4_vol14d3p_nonabelian_haug_floor as A

EXPECTED = {
    (0, 0): "922e6996873c435812672d1a60a997f3deef36182091a7f6d83e8a481e77339e",
    (0, 1): "379c82fb26406f9818b01ef619641a8fa2253c11276fab30799a841b6c8884ac",
    (1, -1): "a6958250c2dab09c96797b45450c5820c9fc99438bbaaa3c94857de06675ef0e",
    (1, 0): "a081cfa50e8367c16a930e25e6cf45a09158acc297f33e248d08e8acf355f758",
    (1, 1): "61fa3e142a4a95c5ffa52fbf4cbe9e5e14225150854619df89d43ffec60c0de0",
}


def main():
    binary = str(Path(sys.argv[1]).resolve())
    atlas = Path(__file__).resolve().parent.parent / "docs/certificate-atlas"
    X, L, SQ = A.X, A.L, A.SQ
    nv = A.read_field(atlas / A.FIELD)
    cache = {}

    def qf(li):
        if li not in cache:
            cache[li] = X.qrat(nv[li])
        return cache[li]

    cols = SQ.z_basis()
    geo = dict(LINKS=L.LINKS, cols=cols, LOC=X.LOC, path_of=X.path_of,
               sidx=X.sidx, unit=X.unit, side=X.SIDE, Mc=X.MC, planes=X.PLANES)
    gint = [sum(ci.get(k, 0)*v for k, v in cj.items()) for ci in cols for cj in cols]
    rule, dsha = A.read_rule(atlas / A.DATA, gint)
    A.req(dsha == A.DATA_SHA, "rule pin")
    center = (1, 0, 0, 1)
    pi = 0
    A.req(X.COARSE[9] == center and X.PLANES[pi] == (0, 1), "target")
    sh = A.Shares(qf, geo)
    sq, faces = sh.square(center, pi)
    own, six, lam = [], [], []
    for k, (u, w, ax) in enumerate(A.EDGES):
        mu = X.PLANES[pi][ax]
        sx = sh.six(sq.Xc[u], mu)
        A.req(sum(1 for slot, v in sx if slot == pi*4+k) == 1, "own_slot")
        lk = [A.ball_sum([v[e] for slot, v in sx]) for e in range(3)]
        tot = A.face_total(qf, geo, faces[A.FACE_OF_EDGE[k]])
        A.req(all(abs(lk[e][0]-tot[e][0]) <= lk[e][1]+tot[e][1]
                  for e in range(3)), "share_sum")
        own.append(sh.share(center, pi, k))
        six.append(sx)
        lam.append(lk)
    o, d, den = A.corrections(rule, pi, own, six, lam)
    sq, faces, g, gr = A.square_form(qf, geo, center, pi, sh)
    weights = {0:(1,1), 1:(841,840), 2:(354481,352800)}
    # t=21/20; second coefficient = (21**4+20**4)/(2*21**2*20**2).
    A.req(weights[2] == (21**4+20**4, 2*21**2*20**2), "weights")
    done = set()
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "piece.chq"
        for sg in A.PATTERNS:
            blob, ck = A.piece_chq(g, gr, o, d, den, pi, sg, weights)
            digest = sha256(blob).hexdigest()
            A.req(sg not in done and digest == EXPECTED[sg], "frozen CHQ digest")
            A.req(len(blob) == 36+8*(2880*2880+2880), "CHQ length")
            path.write_bytes(blob)
            out = subprocess.run([binary, str(path)], check=True, capture_output=True, text=True)
            lines = out.stdout.splitlines()
            A.req(len(lines) == 2 and lines[0].startswith("CHOL|")
                  and lines[1].startswith("CIPC141_RESIDUAL|"), "native output")
            f = dict(x.split("=",1) for x in lines[0].split("|")[1:])
            slack = int(lines[1].split("=",1)[1])
            A.req(f["certified"] == "1" and int(f["checksum"]) == ck
                  and f["n"] == "2880" and f["sigma"] == str(1<<31)
                  and f["tau"] == str(1<<30) and f["chol_bits"] == "32"
                  and int(f["least_slack_bits"]) == slack.bit_length() == 62
                  and slack >= 1<<61, "native floor")
            done.add(sg)
            print("CIPC141_PIECE|block=1,0,0,1|plane=0,1|pattern=%d,%d|sha256=%s|slack=%d|PASS" %
                  (sg[0], sg[1], digest, slack), flush=True)
            del blob
        A.req(done == set(EXPECTED), "coverage")
    print("CIPC141|pieces=5|matrix_assembly=SHARED|integer_residual=INDEPENDENT|PASS", flush=True)


if __name__ == "__main__":
    main()
