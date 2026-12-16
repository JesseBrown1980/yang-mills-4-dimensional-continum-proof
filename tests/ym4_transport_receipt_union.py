"""Audit the coverage of trusted/replayed local transported receipts, not PSD itself."""
from itertools import product
from pathlib import Path
import sys

KEYS={''.join(map(str,v)) for v in product(range(3),repeat=4)}

def collect(paths):
    arcs=None;rows={};matches=0
    for path in paths:
        lines=path.read_text().splitlines()
        arc=[s for s in lines if s.startswith('CELL|')]
        assert len(arc)==1 and arc[0].startswith('CELL|half_angle_radius=1/256|')
        if arcs is None:arcs=arc[0]
        assert arc[0]==arcs
        seen=set()
        for s in lines:
            if not s.startswith('TRANSPORT|'):continue
            assert s.endswith('|PASS')
            fields=s.split('|');assert len(fields)==6
            d=dict(x.split('=') for x in fields[1:-1])
            key=d['ids'];assert key in KEYS and key not in seen
            row=tuple(int(d[k]) for k in ('rounding','W_norm','slack'))
            assert row[0]>=0 and row[1]>0 and row[2]>0
            if key in rows:assert rows[key]==row;matches+=1
            rows[key]=row;seen.add(key)
    return rows,matches

def main():
    rows,matches=collect([Path(x) for x in sys.argv[1:]])
    corners={''.join(x) for x in product('02',repeat=4)}
    slice0={k for k in KEYS if k[0]=='0'}
    print('UNION|vertices=%d/81|identical_duplicates=%d|corners=%d/16|first_axis_left_slice=%d/27'%(len(rows),matches,len(corners&rows.keys()),len(slice0&rows.keys())))
    if rows.keys()==KEYS:print('COVERAGE|complete=PASS|requires_underlying_PSD_replay')
    else:print('COVERAGE|complete=OPEN|missing=%d'%(len(KEYS-rows.keys())))
if __name__=='__main__':main()
