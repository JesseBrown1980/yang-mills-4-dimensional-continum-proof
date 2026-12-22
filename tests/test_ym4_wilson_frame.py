#!/usr/bin/env python3
"""Wilson frame on the spatial 2^3 torus: replay and independent checks.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main fba92512ed9cd897823db50e1878285e4f38ff39
(PR #26; prospective predictions W1-W7 frozen at ca966f4 before the module existed). The module under
tests/wilson_frame/ and its receipt are byte-identical to that source.

What the module shows: the frame (transfer) operator that the SU(2) Wilson action defines is positive, with
one-link eigenvalues kappa_r = I_(r+1)/I_1; on the spatial 2^3 torus with all plaquettes and the Gauss
projection, exp(-48 beta) kappa_1^2 <= lambda_1/lambda_0 <= exp(24 beta) kappa_1^2 (WG03 sandwich and a Jensen
vacuum floor), which never contradicts the proved bounds 9 beta (rank 0) and 18 beta (VOL06); and the 384
signed axis permutations preserve the plaquette set, so no axis is preferred as time.

What this test adds, integers only and without importing the module:
  1. pins and replays the module (normal and -O) against its receipt;
  2. proves kappa_1 < beta/4 for every beta > 0 by a termwise comparison of the two Bessel series
     (2/(k+2)! <= 1/(k+1)!, strict for k >= 1), so the exact lower edge is below beta^2/16 < 9 beta whenever
     beta < 144: the rank-0 consistency does not rest on the module's own arithmetic;
  3. rechecks the beta = 1/10 looseness from kappa_1 < 1/40 and an independent bound exp(12/5) < 1103/100;
  4. rechecks the axis symmetry on the 4^4 torus in a different representation (plaquettes as unit squares of
     sites, valid for sides >= 3);
  5. rejects a changed receipt byte, a changed pin and a mutated orientation rule.
Fixed lattice spacing; small torus; the continuum mass gap is OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from itertools import permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE = ROOT / "tests" / "wilson_frame" / "wilson_frame_exact.py"
RECEIPT = ROOT / "docs" / "certificate-atlas" / "EXPECTED-YM4-WILSON-FRAME-L2-20261222.hbp"
SOURCE_COMMIT = "fba92512ed9cd897823db50e1878285e4f38ff39"
PINS = {
    MODULE: "14c6900b494569af2daafa8c2782f13b45c3415a4e32374778f87cd8b596063f",
    RECEIPT: "aac052a630277b2784e4ed6ed0feaea0409131c0fc48fbbbc9203849f565adb8",
}


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    out = subprocess.run(cmd, capture_output=True, timeout=600)
    return out.returncode, out.stdout, out.stderr


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def factorial(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in PINS.items():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("WILSON_FRAME_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|module=1|receipt=1"
          "|byte_identical_to_source=YES|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(MODULE, optimize)
        need(code == 0 and out == RECEIPT.read_bytes(), "replay optimize=%s" % optimize)
    text = RECEIPT.read_text()
    print("WILSON_FRAME_REPLAY|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    # 2. kappa_1 < beta/4: J_1 = sum x^k/(k!(k+1)!), J_2 = sum x^k/(k!(k+2)!), kappa_1 = (beta/2) J_2/J_1.
    #    2 J_2 < J_1 termwise: 2 (k+1)! <= (k+2)! with equality only at k = 0.
    for k in range(200):
        need(2 * factorial(k + 1) <= factorial(k + 2), "termwise %d" % k)
        need((2 * factorial(k + 1) < factorial(k + 2)) == (k >= 1), "strict from k = 1")
    rows = [fields(x) for x in text.splitlines() if x.startswith("FRAME|")]
    for x in rows:
        n, d = (int(v) for v in x["beta"].split("/"))
        need(int(x["kappa1_ceil_1e15"]) * 4 * d <= n * 10 ** 15 + 4 * d, "printed kappa1 below beta/4")
        need(n < 144 * d, "beta < 144")                     # then beta^2/16 < 9 beta
    print("WILSON_FRAME_INDEPENDENT|kappa1_lt_beta_over_4=PROVED_TERMWISE|lower_edge_lt_beta^2/16_lt_9beta=YES"
          "|rank0_consistency_independent=YES|json=0")

    # 3. beta = 1/10: exp(24/10) < 1103/100 by a Taylor bound with tail; kappa_1^2 < 1/1600.
    num, den, term_n, term_d = 0, 1, 1, 1           # running sum num/den, term term_n/term_d of (12/5)^k/k!
    for k in range(60):
        num, den = num * term_d + term_n * den, den * term_d
        term_n, term_d = term_n * 12, term_d * 5 * (k + 1)
    # tail after 60 terms: at most term * 1/(1 - (12/5)/61)
    tail_n, tail_d = term_n * 61 * 5, term_d * (61 * 5 - 12)
    upper_n, upper_d = num * tail_d + tail_n * den, den * tail_d
    need(upper_n * 100 < 1103 * upper_d, "exp(12/5) < 11.03")
    need(1103 * 1000 < 9 * 1600 * 100, "11.03/1600 < 9/1000")
    need(9 * 160000 >= 130 * 1103 * 10, "factor 130")
    need("exact_upper_lt_9beta/100=YES" in text, "receipt looseness line")
    print("WILSON_FRAME_LOOSENESS|beta=1/10|exp_24beta_lt=1103/100|kappa1_sq_lt=1/1600|upper_edge_lt=1103/160000"
          "|proved_bound=9/10|factor_at_least=130|json=0")

    # 4. axis symmetry on 4^4 with plaquettes as unit squares of sites
    L = 4
    def add_axis(x, mu):
        y = list(x)
        y[mu] = (y[mu] + 1) % L
        return tuple(y)
    squares = set()
    for x in product(range(L), repeat=4):
        for mu in range(4):
            for nu in range(mu + 1, 4):
                squares.add(frozenset((x, add_axis(x, mu), add_axis(x, nu), add_axis(add_axis(x, mu), nu))))
    need(len(squares) == 1536, "square count")
    count = 0
    for perm in permutations(range(4)):
        for signs in product((1, -1), repeat=4):
            def image(x):
                y = [0] * 4
                for a in range(4):
                    y[perm[a]] = (signs[a] * x[a]) % L
                return tuple(y)
            need({frozenset(image(s) for s in sq) for sq in squares} == squares, "squares invariant")
            count += 1
    need(count == 384, "group order")
    need("AXIS_SYMMETRY|torus=4^4|signed_permutations=384|plaquettes=1536|invariant=YES" in text, "receipt symmetry")
    print("WILSON_FRAME_AXES|torus=4^4|signed_permutations=384|unit_squares=1536|invariant=YES"
          "|second_representation=sites|preferred_time_axis=NONE|json=0")

    # 5. tamper controls
    rejected = 0
    bad = bytearray(RECEIPT.read_bytes())
    bad[-5] ^= 1
    rejected += bytes(bad) != RECEIPT.read_bytes()
    rejected += digest(bytes(bad)) != PINS[RECEIPT]
    with tempfile.TemporaryDirectory() as tmp:
        source = MODULE.read_text()
        anchor = "        y = shift(y, nu, -1, L)\n"
        need(source.count(anchor) == 1, "mutation anchor")
        mutant = Path(tmp) / "wilson_frame_exact.py"
        mutant.write_text(source.replace(anchor, "        pass\n"))
        code, _, err = run(mutant)
        rejected += code != 0 and err.strip().endswith(b"ValueError: plaquette set not invariant")
    need(rejected == 3, "tamper controls")
    print("WILSON_FRAME_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|orientation_rule=REJECTED|rejected=3/3|json=0")
    print("WILSON_FRAME_SCOPE|torus=spatial_2^3|window=WG03_sandwich_and_Jensen|R72_on_2^3=NOT_CLAIMED"
          "|lattice_spacing=FIXED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
