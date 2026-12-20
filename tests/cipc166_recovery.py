#!/usr/bin/env python3
"""Reconcile the original CIPC166 receipts without rerunning unchanged matrix arithmetic."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import cipc166_recentered_full_floor as F

OLD="eeb9500ebc6f015a0c94d8bb93feaec3eeda7c67"
MERGE="186f5eebafc0ea69d49d607773f075d353aeb857"
PATCH="tests/cipc164_recentered_krylov.py"
REPLACEMENTS=(
    ("atlas/A.DATA","atlas.joinpath(A.DATA)"),
    ('path/"FIELD-BALLS.hbp"','path.joinpath("FIELD-BALLS.hbp")'),
    ('Path(__file__).resolve().parent.parent/"docs/certificate-atlas"','Path(__file__).resolve().parent.parent.joinpath("docs/certificate-atlas")'),
    ("atlas/A.FIELD","atlas.joinpath(A.FIELD)"),
)

def old_bytes(name):
    return subprocess.run(["git","show",OLD+":"+name],check=True,capture_output=True).stdout

def main():
    src=Path(sys.argv[1])
    dest=Path(sys.argv[2])
    F.req(len(list(src.glob("cell-*")))==32,"16 zip and directory pairs")
    sources=None
    inputs=None
    combined=[]
    for i in range(16):
        d=src.joinpath("cell-"+str(i))
        F.req(d.joinpath("COMMIT.hbp").read_text().strip()==MERGE,"original checkout pin")
        s=d.joinpath("SOURCES.sha256").read_bytes()
        t=d.joinpath("INPUT.sha256").read_bytes()
        if sources is None:
            sources=s
            inputs=t
        F.req(s==sources and t==inputs,"identical receipt sources and inputs")
        rr=d.joinpath("ROWS.hbp").read_text().splitlines()
        F.req(len(rr)==37,"cell rows")
        combined.extend(rr)
    F.req(sources is not None,"source manifest")
    paths=set()
    for row in sources.decode("ascii").splitlines():
        digest,name=row.split(maxsplit=1)
        F.req(name not in paths,"unique source path")
        paths.add(name)
        old=old_bytes(name)
        F.req(sha256(old).hexdigest()==digest,"original source hash")
        if name==PATCH:
            expected=old.decode("utf-8")
            for a,b in REPLACEMENTS:
                F.req(expected.count(a)==1,"unique path-only substitution")
                expected=expected.replace(a,b)
            F.req(Path(name).read_bytes()==expected.encode("utf-8"),"path-only patch")
        else:
            F.req(Path(name).read_bytes()==old,"unchanged arithmetic source")
    F.req(PATCH in paths,"patched source included")
    out=dest.joinpath("ROWS.hbp")
    out.write_text("\n".join(sorted(combined))+"\n",encoding="ascii")
    F.reconcile(out)
    print("CIPC166_RECOVERY|sources=PINNED|path_only_patch=PASS|all_cell_receipts=16/16|PASS")

if __name__=="__main__":
    main()
