#!/usr/bin/env python3
"""Second program for the box number of 2x4^3, SU(2), 0 < beta <= 93/100.  Written from the formulas of the note, without the programs of tests/review132.
Integers only.  Proof of every step: the note.   usage: chain2.py WORKDIR [coupling*1000 ...]     (no coupling: everything)"""
import hashlib
import pathlib
import subprocess
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import coef                                              # noqa: E402
from box2 import Slice, Sums, need, upper                # noqa: E402
from coef import rows                                    # noqa: E402
from low2 import low                                     # noqa: E402
from num import UN, V, W1, Weight, exp, ln               # noqa: E402

CUT = 20                                                 # energy of the intermediate states
NODES = (500, 560, 610, 650, 690, 720, 750, 775, 800, 820, 840, 860, 875, 890, 900, 910, 915, 920, 925, 930)
PARTS = ((0, 920, 359, 835), (920, 930, 425, 950))


def call(args, out=None):
    r = subprocess.run([str(x) for x in args], capture_output=True, text=True, check=False)
    if r.returncode:
        raise SystemExit('REJECTED: '+(r.stderr.strip() or r.stdout.strip() or str(args[0])))
    if out is not None:
        out.write_text(r.stdout, encoding='utf-8')
    return r.stdout


class Chain:
    def __init__(self, work):
        self.dir = pathlib.Path(work)
        self.dir.mkdir(parents=True, exist_ok=True)
        f = self.file
        for n, more in (('sums2', ['-fopenmp']), ('sup2', [])):
            call(['gcc', '-O2']+more+['-o', f(n), HERE.joinpath(n+'.c')])
        print(call([sys.executable, '-I', '-B', HERE.joinpath('six.py'), f('six.bin')]).strip(), flush=True)
        f('layer.txt').write_text(''.join(call([f('sup2'), 2, e]) for e in range(2, 13, 2)), encoding='utf-8')
        f('slice.txt').write_text(''.join(call([f('sup2'), 3, e]) for e in range(4, 13, 2)), encoding='utf-8')
        call([f('sup2'), 2, 6, 'list'], f('rho.txt'))
        self.states, self.layer = Slice(f('slice.txt')), rows(f('layer.txt'))
        print('STATES2|slice=2^3|all_flux_sectors|'+','.join('%d:%d' % (e, sum(self.states.n.get((e, k), 0) for k in range(4))) for e in range(4, 13, 2)), flush=True)
        self.low = {}

    def file(self, name):
        return self.dir.joinpath(name)

    def bottom(self, k, unit):
        if (k, unit) not in self.low:
            self.low[k, unit] = low(k, unit)
        return self.low[k, unit]

    def node(self, k):
        f = self.file
        coef.main(k, 1000, f('layer.txt'), f('rho.txt'), f('coef.txt'))
        call([f('sums2'), f('six.bin'), f('coef.txt'), f('sums.txt'), CUT])
        text, d = f('sums.txt').read_text(encoding='utf-8'), {}
        up = upper(k, 1000, Sums(text), self.states, self.layer, d)
        lo = self.bottom(k, 1000)
        need((up*2-lo).hi >= 0, 'box number negative')        # exp(-e(2)) is a sum of squares of probabilities
        print('NODE2|beta=%d/1000|log_Z(2;4,4,4)<=%s|log_Z(4;4,4,4)>=%s|e(2)<=%s|Z(4;2,2,2)_by_number_of_twists<=%s|int_W^2<=%s|other_axis_tests=%d_with_against_without_vertical_links,%d_others|differ_by<=%d/10^7,below_2^-20:%d/10^7|sums=%s'
              % (k, up.dec(7), lo.dec(7, False), (up*2-lo).dec(7), ','.join(x.dec(6) for x in d['z']), d['G'].dec(3), d['mixed'], d['other'], d['near'][True], d['near'][False], hashlib.sha256(text.encode()).hexdigest()), flush=True)
        return up


def between(c, up, a, b, x, y):
    """upper bound of e(2; beta) for x <= beta <= y inside the node interval [a, b]; a, b in 1/1000, x, y in 1/64000.
       log Z(2) + 768 log c0 is convex: below its chord.  Chord - 768 log c0 is concave: below its tangent at x (the derivative of log c0 is I_2/I_1).
       log Z(2) and log Z(4) increase with beta: value at b, value at x."""
    wa, wb, wx = Weight(a, 1000), Weight(b, 1000), Weight(x, 64000)
    fa, fb = up[a]+wa.lc*768, up[b]+wb.lc*768
    slope = (fb-fa)*V.frac(1000, b-a)
    at = fa+slope*V.frac(x-64*a, 64000)-wx.lc*768
    s = at+(slope-wx.u*768).plus()*V.frac(y-x, 64000)
    t = s if s.hi < up[b].hi else up[b]
    return (t*2-c.bottom(x, 64000)).top()


def cover(c, up, start, end, limit):
    """halve the cells until the bound holds in each of them"""
    worst, count, todo = V(0), 0, []
    lim = V.frac(limit, 10000)
    if start == 0:                                       # log Z(4) >= 0 and log Z(2) increases
        worst, count, start = (up[NODES[0]]*2).top(), 1, NODES[0]
        need(worst < lim, 'first cell')
    for a, b in zip(NODES, NODES[1:]):
        if start <= a and b <= end:
            todo.append((a, b, 64*a, 64*b))
    need(todo[0][0] == start and todo[-1][1] == end and all(p[1] == q[0] for p, q in zip(todo, todo[1:])), 'cover')
    while todo:
        a, b, x, y = todo.pop()
        v = between(c, up, a, b, x, y)
        if v < lim:
            count += 1
            worst = v if v.hi > worst.hi else worst
        else:
            need(y-x > 1, 'cell at %d/64000' % x)
            m = (x+y)//2
            todo += [(a, b, x, m), (a, b, m, y)]
    return worst, count


def g_inv(v):
    """r with (1+r)^2/(1+r^2) = v, that is r = (1-(1-t^2)^(1/2))/t, t = v-1"""
    t = v-1
    r = (1-(1-t.sq()).rt()).by(t).top()
    need(r < V.frac(1, 4), 'radius above 1/4')
    return r


def rounds(e, num):
    """from side 4 to all even sides (Review 82, Lemmas 1 to 3): radius r_n, rate (lambda_1/lambda_0)^n <= r_n.
       One round n -> n+1: three transverse steps, one step in time, exponent q = (n+1)/n.  Ends when 121 r_n <= x^n and 121 r_n <= 1; then rounds of any ratio up to 2 keep the bound."""
    x, n = V.frac(num, 1000), 2
    r = g_inv(exp(V.frac(e, 10000)))
    while True:
        rate = x.pw(n)
        need(r.hi <= rate.lo, 'rate at n = %d' % n)
        if (r*121).hi <= rate.lo and (r*121).hi <= W1:
            return n, r
        q = V.frac(n+1, n)
        for _ in range(3):
            a = exp(ln(r+1)*q)
            r = g_inv(a.sq().by(1+exp(ln(r)*q).sq()))
        r = exp(ln(r)*q).top()
        n += 1
        need(n < 400, 'no decay')


def main():
    c = Chain(sys.argv[1])
    if len(sys.argv) > 2:
        for k in sys.argv[2:]:
            c.node(int(k))
        return
    up = {k: c.node(k) for k in NODES}
    for start, end, e, ratio in PARTS:
        worst, count = cover(c, up, start, end, e)
        n, _ = rounds(e, ratio)
        print('BOX2|%d/1000<=beta<=%d/1000|cells=%d|no_gap|e(2)<=%s|limit=%d/10000' % (start, end, count, worst.dec(7), e), flush=True)
        print('GAP2|%d/1000<=beta<=%d/1000|lambda1/lambda0<=%d/1000 on every cubic slice of side 2n, n>=2|single_rounds_to_n=%d|then_doublings' % (start, end, ratio, n), flush=True)
    print('RESULT2|SU(2), d=4, homogeneous Wilson action, 0<beta<=93/100|second program, no code of the first|class=PROOF_CANDIDATE|PASS')


if __name__ == '__main__':
    main()
