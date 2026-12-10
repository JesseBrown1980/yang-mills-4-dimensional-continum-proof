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


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "fan-in":
        fan_in(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 4:
        A.certify = independent_certify
        A.main()
    else:
        raise ValueError("usage: binary cell cells OR fan-in rows expected")
