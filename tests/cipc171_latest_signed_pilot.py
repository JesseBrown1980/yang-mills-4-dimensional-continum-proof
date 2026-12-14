#!/usr/bin/env python3
"""CIPC171: direct signed pilot at CIPC169 field, and conditional chart floor."""
from pathlib import Path
import sys
import cipc170_orthogonal_residual as M

def main():
    links=M.read_field(Path(sys.argv[1]))
    def qf(li):
        return links[li]
    atlas=Path(__file__).resolve().parent.parent.joinpath("docs/certificate-atlas")
    tree=M.K.domain(M.A.read_field(atlas.joinpath(M.A.FIELD)))
    M.C.measure(qf)
    g=M.K.gradient(qf)
    faces=M.N.face_data(qf,g)
    h=M.N.ambient_gradient(g,faces,tree)
    M.req(M.C.residual_bounds(h)==(M.OLD_LO,M.OLD_HI),"authenticated nonlinear residual")
    M.K.certify_geometry(qf,faces,tree)
    # If the full 1/300 proxy floor is reproduced, the correction bound
    # gives a chart floor strictly above 1/301. This is not a full replay.
    margin=(1<<40)-7*M.OLD_HI*300*301
    M.req(margin>0,"conditional chart floor")
    print("CIPC171_FLOOR|proxy=1/300|chart_gt=1/301|margin=%d|conditional_on_full_replay=YES|PASS"%margin,flush=True)
    for base,pi in ((9,0),(0,5)):
        M.P.signed_square(qf,str(Path(sys.argv[2]).resolve()),atlas,base,pi)
    print("CIPC171|squares=2/96|pieces=10/480|stationarity=OPEN|uniform=OPEN|PASS",flush=True)

if __name__=="__main__":
    main()
