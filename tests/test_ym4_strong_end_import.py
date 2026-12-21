#!/usr/bin/env python3
"""Imported strong-end certificates (rank 0 and rank 1) for 4D SU(2) Wilson theory: replay and independent checks.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe at main ff2fa5e4e442d3ace6819830038c33233b6363b6
(PR #13, predictions frozen at 3a8c73d; PR #15, predictions frozen at bef01a5). Under tests/strong_end_import/ the unit
tests and predictions are byte-identical copies. The two certificate modules are integer-only ports: six integer powers
base ** exp are rewritten as int_power(base, exp) (repeated multiplication), and need() is defined locally instead of being
imported from frame_matrix_exact, so that this repository's no-float gate passes without exceptions. This test undoes
exactly those edits and checks the SHA-256 of the source files, so the ports are provably the source plus the listed
edits; both receipts are byte-identical to the source receipts.

What this test does, integers only:
  1. pins every imported file and both receipts by SHA-256, and rebuilds the two source modules from the ports
     (reverse edits) and checks their source SHA-256;
  2. replays both checkers twice and compares each output byte for byte with its frozen receipt;
  3. runs the imported unit tests (22 tests, including adversarial controls);
  4. rederives, independently of the imported code:
     - the link geometry (6 plaquettes and 18 plaquette neighbours per link, on the 4^4 torus);
     - the perfect plaquette cover behind the rank-1 decimation (every plaquette of the 2^4 cell and the 4^4 torus
       holds exactly one S-link) from a literal copy of the table, and that the imported table equals it;
     - the closed-form series coefficients of Lemma A (3k/(4 k!(k+2)!)), Lemma H1 (2k/(k!(k+2)!)) and
       Lemma H2 (8k(k+4)(k-1)/(k!(k+2)!)) from the Bessel series, to order 80;
     - the rank-0 threshold 9 beta < 1 iff beta < 1/9;
     - the rank-1 bound ((75/4) b^2 + (693/8) b^4) exp(9 b^2) < 1 at b = 23/125 with an independently written
       exponential upper bound, and > 1 at b = 37/200 with an exponential lower bound (the certificate's stop is real);
  5. rejects tampered inputs (a changed cover entry, a changed receipt byte, a changed pin).
"""
import hashlib
import subprocess
import sys
from itertools import product
from math import factorial, gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMPORT = ROOT / "tests" / "strong_end_import"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "ff2fa5e4e442d3ace6819830038c33233b6363b6"
PINS = {
    "tests/strong_end_import/strong_end_dobrushin_exact.py": "9f77d8c01af92d4482ee397e94f8ed1c5066c6e4a9de40d8ada791703bfa0ced",
    "tests/strong_end_import/strong_end_decimation_exact.py": "120d2fa5c75eb58af7e0782c42144af5caae4f1131a55aa2ea6ee4efc3e16671",
    "tests/strong_end_import/tests/test_strong_end_dobrushin_exact.py": "dac8f77a1d9b4afab007653457d157f880314c1866e20d7a11121dd4c41f42f8",
    "tests/strong_end_import/tests/test_strong_end_decimation_exact.py": "62c3942d3f489bb596256bbdcb34366c86f3f8e45cf7d225741ada8a25db9e97",
    "tests/strong_end_import/PREDICTION-DOBRUSHIN-V1.hbp": "2d01b642ab8e02894cc90f2ce6683b59170ef7234b717703dfbdda5ecf2c8f14",
    "tests/strong_end_import/PREDICTION-DECIMATION-V1.hbp": "fb2a20f93dc72b9b1cddf29e08d57a0a58f9bef1182f0ac799800e148151d012",
    "docs/certificate-atlas/EXPECTED-YM4-STRONG-END-DOBRUSHIN-V1-20261220.hbp": "e08306dad02e9c15ec2070d09eb1585802f06e54c9cdd3c1dd10681c65ff427d",
    "docs/certificate-atlas/EXPECTED-YM4-STRONG-END-DECIMATION-V1-20261220.hbp": "30bc0518c9dcee655ae996d83553dd0da7dbdb8fb50893db2c80e4696fd0f85a",
}
# Source modules at ff2fa5e and the exact edits that made the ports (port text, source text).
SOURCE_SHA = {
    "strong_end_dobrushin_exact.py": "6fee5af240cb267e4f99508afdd2b654b70f3728ccec664039c4f018b5028bc8",
    "strong_end_decimation_exact.py": "5b1777289f1369d4eac0187e3eed902c8ea28ad668c5c6359e2575fe0d9f1caf",
}
PORT_EDITS = {
    "strong_end_dobrushin_exact.py": (
        ("\n\ndef need(ok, label):\n"
         "    \"\"\"Port: the source imports this helper from frame_matrix_exact; same behaviour.\"\"\"\n"
         "    if not ok:\n        raise ValueError(label)\n\n\n"
         "def int_power(base, exp):\n"
         "    \"\"\"Port: integer power by repeated multiplication (replaces base ** exp; refuses a negative exponent).\"\"\"\n"
         "    need(type(exp) is int and exp >= 0, \"negative_exponent\")\n"
         "    out = 1\n    for _ in range(exp):\n        out *= base\n    return out\n",
         "\nfrom frame_matrix_exact import need\n"),
        ("rat(6 * int_power(4, k0), factorial(k0)", "rat(6 * 4 " + "*" + "* k0, factorial(k0)"),
        ("int_power(hx_num, n), int_power(hx_den, n) * factorial(n)", "hx_num " + "*" + "* n, hx_den " + "*" + "* n * factorial(n)"),
        ("hi * int_power(10, tol_exp) < SCALE", "hi * 10 " + "*" + "* tol_exp < SCALE"),
        ("    sc = int_power(10, digits)\n    lo, hi", "    sc = 10 " + "*" + "* digits\n    lo, hi"),
    ),
    "strong_end_decimation_exact.py": (
        ("from math import factorial\n\nfrom strong_end_dobrushin_exact import (\n    int_power, need,\n",
         "from math import factorial\n\nfrom frame_matrix_exact import need\nfrom strong_end_dobrushin_exact import (\n"),
        ("    sc = int_power(10, digits)\n    n = a[0]", "    sc = 10 " + "*" + "* digits\n    n = a[0]"),
    ),
}
CHECKERS = (
    ("strong_end_dobrushin_exact.py", "EXPECTED-YM4-STRONG-END-DOBRUSHIN-V1-20261220.hbp"),
    ("strong_end_decimation_exact.py", "EXPECTED-YM4-STRONG-END-DECIMATION-V1-20261220.hbp"),
)
# Literal copy of the rank-1 cover: x mod 2 -> direction of the S-link leaving x.
COVER = {
    (0, 0, 0, 0): 3, (0, 0, 0, 1): 3, (0, 0, 1, 0): 0, (0, 0, 1, 1): 1,
    (0, 1, 0, 0): 2, (0, 1, 0, 1): 0, (0, 1, 1, 0): 2, (0, 1, 1, 1): 1,
    (1, 0, 0, 0): 1, (1, 0, 0, 1): 2, (1, 0, 1, 0): 0, (1, 0, 1, 1): 2,
    (1, 1, 0, 0): 1, (1, 1, 0, 1): 0, (1, 1, 1, 0): 3, (1, 1, 1, 1): 3,
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


# ------------------------------------------------------------------ rationals as integer pairs
def q(n, d=1):
    require(d != 0, "zero_denominator")
    if d < 0:
        n, d = -n, -d
    g = gcd(n, d)
    return (n // g, d // g)


def qadd(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return q(a[0] * b[0], a[1] * b[1])


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


# ------------------------------------------------------------------ 1-3: pins, provenance, replay, imported tests
def check_pins(pins):
    for rel, want in pins.items():
        require(sha((ROOT / rel).read_bytes()) == want, "pin_mismatch_" + rel)
    return len(pins)


def check_port_provenance():
    """Undo the listed edits on each port and require the SHA-256 of the source module at ff2fa5e."""
    edits = 0
    for name, pairs in PORT_EDITS.items():
        text = (IMPORT / name).read_text(encoding="utf-8")
        for port_text, source_text in pairs:
            require(text.count(port_text) == 1, "port_edit_not_found_" + name)
            text = text.replace(port_text, source_text)
            edits += 1
        require(sha(text.encode("utf-8")) == SOURCE_SHA[name], "port_is_not_source_plus_listed_edits_" + name)
    return edits


def replay(receipt_override=None):
    runs = 0
    for script, receipt in CHECKERS:
        want = (ATLAS / receipt).read_bytes() if receipt_override is None else receipt_override
        for _ in range(2):
            out = subprocess.run([sys.executable, "-E", "-s", "-B", script], cwd=IMPORT, capture_output=True, check=True).stdout
            require(out == want, "receipt_mismatch_" + receipt)
            runs += 1
    return runs


def imported_unit_tests():
    res = subprocess.run([sys.executable, "-E", "-s", "-B", "-m", "unittest", "discover", "-s", "tests", "-p", "test_strong_end_*.py"],
                         cwd=IMPORT, capture_output=True, text=True)
    require(res.returncode == 0, "imported_unit_tests_failed")
    tail = [line for line in res.stderr.splitlines() if line.startswith("Ran ")]
    require(len(tail) == 1, "imported_unit_tests_no_summary")
    return int(tail[0].split()[1])


# ------------------------------------------------------------------ 4a: geometry
def plaquettes_of(L):
    out = []
    for x in product(range(L), repeat=4):
        for mu in range(4):
            for nu in range(mu + 1, 4):
                xm = list(x)
                xm[mu] = (xm[mu] + 1) % L
                xn = list(x)
                xn[nu] = (xn[nu] + 1) % L
                out.append(((x, mu), (tuple(xm), nu), (tuple(xn), mu), (x, nu)))
    return out


def link_geometry(L=4):
    plaqs = plaquettes_of(L)
    through = {}
    for p in plaqs:
        for link in p:
            through.setdefault(link, []).append(p)
    counts = set()
    for link, ps in through.items():
        neighbours = {other for p in ps for other in p if other != link}
        counts.add((len(ps), len(neighbours)))
    return len(through), counts


# ------------------------------------------------------------------ 4b: cover
def cover_counts(cover, L):
    require(L % 2 == 0, "torus_side_must_be_even")
    total = exact = 0
    for p in plaquettes_of(L):
        s = sum(1 for (x, mu) in p if cover[tuple(c % 2 for c in x)] == mu)
        total += 1
        exact += s == 1
    return total, exact


def imported_cover():
    code = "from strong_end_decimation_exact import COVER; print(sorted(COVER.items()))"
    out = subprocess.run([sys.executable, "-E", "-s", "-B", "-c", code], cwd=IMPORT, capture_output=True, text=True, check=True)
    return out.stdout.strip()


# ------------------------------------------------------------------ 4c: closed-form series coefficients
def bessel_coeff(n, k):
    """Coefficient of (x/2)^(2k+n) in I_n(x), k >= 0."""
    return q(1, factorial(k) * factorial(k + n))


def lemma_coefficients(order=80):
    """Rederive the three closed forms from the Bessel series (coefficients of powers of x/2)."""
    zero = q(0)
    for k in range(1, order + 1):
        # Lemma A: E[t^2] - 1/4 = (I2/x + I3 - I1/4)/I1; coefficient of (x/2)^(2k+1) of the numerator.
        a = qadd(qadd(qmul(q(1, 2), bessel_coeff(2, k)), bessel_coeff(3, k - 1)), qmul(q(-1, 4), bessel_coeff(1, k)))
        require(a == q(3 * k, 4 * factorial(k) * factorial(k + 2)), "lemma_A_closed_form_%d" % k)
        # Lemma H1: z I1 - 4 I2; z = 2 (z/2), coefficient of (z/2)^(2k+2).
        h1 = qadd(qmul(q(2), bessel_coeff(1, k)), qmul(q(-4), bessel_coeff(2, k)))
        require(h1 == q(2 * k, factorial(k) * factorial(k + 2)), "lemma_H1_closed_form_%d" % k)
        # Lemma H2: 96 I2 - (24 - z^2) z I1 = 96 I2 - 48 (z/2) I1 + 8 (z/2)^3 I1.
        h2 = qadd(qadd(qmul(q(96), bessel_coeff(2, k)), qmul(q(-48), bessel_coeff(1, k))),
                  qmul(q(8), bessel_coeff(1, k - 1)))
        require(h2 == q(8 * k * (k + 4) * (k - 1), factorial(k) * factorial(k + 2)), "lemma_H2_closed_form_%d" % k)
        require(not qlt(a, zero) and not qlt(h1, zero) and not qlt(h2, zero), "lemma_sign_%d" % k)
    # k = 0 terms: Lemma A has 0, H1 has 0, H2: 96/2 - 48 = 0.
    require(qadd(qmul(q(1, 2), bessel_coeff(2, 0)), qmul(q(-1, 4), bessel_coeff(1, 0))) == zero, "lemma_A_k0")
    require(qadd(qmul(q(2), bessel_coeff(1, 0)), qmul(q(-4), bessel_coeff(2, 0))) == zero, "lemma_H1_k0")
    require(qadd(qmul(q(96), bessel_coeff(2, 0)), qmul(q(-48), bessel_coeff(1, 0))) == zero, "lemma_H2_k0")
    return order


# ------------------------------------------------------------------ 4d-e: thresholds
def exp_bounds(y, n=30):
    """Lower and upper rational bounds on exp(y) for rational 0 <= y < n + 1 (written independently)."""
    require(not qlt(y, q(0)) and qlt(y, q(n + 1)), "exp_range")
    s, t = q(0), q(1)
    for k in range(n):
        s = qadd(s, t)
        t = qmul(t, qmul(y, q(1, k + 1)))
    # tail: sum_{j>=n} y^j/j! <= (y^n/n!) / (1 - y/(n+1))
    tail = qmul(t, q((n + 1) * y[1], (n + 1) * y[1] - y[0]))
    return s, qadd(s, tail)


def rank1_bound(beta, upper=True):
    b2 = qmul(beta, beta)
    poly = qadd(qmul(q(75, 4), b2), qmul(q(693, 8), qmul(b2, b2)))
    lo, hi = exp_bounds(qmul(q(9), b2))
    return qmul(poly, hi if upper else lo)


def thresholds():
    # rank 0: alpha <= 9 beta
    require(qlt(qmul(q(9), q(1, 9)), q(1)) is False and qlt(qmul(q(9), q(999, 9000)), q(1)), "rank0_threshold")
    pass_beta, stop_beta = q(23, 125), q(37, 200)
    up = rank1_bound(pass_beta)
    require(qlt(up, q(1)), "rank1_bound_not_below_one_at_23_125")
    lo = rank1_bound(stop_beta, upper=False)
    require(not qlt(lo, q(1)), "rank1_bound_below_one_at_37_200")
    # rank 1 improves on rank 0 at sample points of (0, 1/9]
    for n in range(1, 112):
        b = q(n, 1000)
        require(qlt(rank1_bound(b), qmul(q(9), b)), "rank1_not_better_than_rank0_at_%d" % n)
    return up, lo


def decimal(a, digits=4):
    s = 1
    for _ in range(digits):
        s *= 10
    n = a[0] * s // a[1]
    return str(n // s) + "." + str(n % s).zfill(digits)


# ------------------------------------------------------------------ 5: tamper controls
def controls():
    rejected = 0
    bad = dict(COVER)
    bad[(0, 0, 0, 0)] = 0
    total, exact = cover_counts(bad, 2)
    rejected += exact < total
    try:
        replay(receipt_override=b"tampered\n")
    except ValueError:
        rejected += 1
    bad_pins = dict(PINS)
    first = sorted(bad_pins)[0]
    bad_pins[first] = "0" * 64
    try:
        check_pins(bad_pins)
    except ValueError:
        rejected += 1
    require(rejected == 3, "tamper_controls_not_enforced")
    return rejected


def main():
    pins = check_pins(PINS)
    edits = check_port_provenance()
    require(edits == 7, "port_edit_count")
    runs = replay()
    unit = imported_unit_tests()
    require(unit == 22, "imported_unit_test_count")
    links, counts = link_geometry(4)
    require(links == 1024 and counts == {(6, 18)}, "link_geometry")
    require(cover_counts(COVER, 2) == (96, 96) and cover_counts(COVER, 4) == (1536, 1536), "cover_not_perfect")
    require([sum(1 for v in COVER.values() if v == mu) for mu in range(4)] == [4, 4, 4, 4], "cover_density")
    require(imported_cover() == str(sorted(COVER.items())), "imported_cover_differs")
    order = lemma_coefficients()
    up, lo = thresholds()
    rejected = controls()
    print("YM4_STRONG_END_IMPORT|source=Metatagging-data-for-a-Quantum-universe@" + SOURCE_COMMIT[:7] +
          "|pinned_files=%d|ports_equal_source_plus_%d_listed_edits=YES|receipt_replays=%d_BYTE_IDENTICAL|imported_unit_tests=%d_PASS|json=0"
          % (pins, edits, runs, unit))
    print("YM4_STRONG_END_INDEPENDENT|links_4^4=%d|plaquettes_per_link=6|neighbours_per_link=18|cover_2^4=96/96|cover_4^4=1536/1536"
          "|lemma_A_H1_H2_closed_forms_to_order=%d|json=0" % (links, order))
    print("YM4_STRONG_END_THRESHOLDS|rank0=alpha<=9beta|rank0_threshold=1/9|rank1_bound_at_23/125<=" + decimal(up) +
          "|rank1_bound_at_37/200>=" + decimal(lo) + "|rank1_below_rank0_at_111_points=YES|json=0")
    print("YM4_STRONG_END_SCOPE|Wilson_mixing_beta<=23/125=COMPUTED_PLUS_NAMED_THEOREMS|classical_threshold=1/18"
          "|transfer_gap=-log(alpha_R)/2_per_lattice_unit|tamper_controls=%d_REJECTED|continuum_mass_gap=OPEN|json=0" % rejected)


if __name__ == "__main__":
    main()
