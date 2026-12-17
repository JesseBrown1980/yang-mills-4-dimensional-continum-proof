"""Exact full inverse of the character covector matrix, with integer scale 16."""
from collections import defaultdict
from hashlib import sha256
from struct import pack
import sys
from ym4_anchor_character_assembly import make_basis,expand
from ym4_harmonic_symmetry_census import inc

def main(output):
    keys,ix,maps,signs,chars,piv=make_basis();P=[r for p in piv for _,r in sorted(p.items())];D=len(P)
    starts=[0]
    for p in piv:starts.append(starts[-1]+len(p))
    cols=defaultdict(dict);h=sha256();nnz=peak=0;rowpeak=0
    for i in range(D):
        blocks=expand({i:1},maps,signs,chars,piv)
        r={starts[c]+j:v for c,b in enumerate(blocks) for j,v in b.items()}
        acc=defaultdict(int)
        for j,v in r.items():
            cols[j][i]=v
            for k,w in P[j].items():inc(acc,k,v*w)
            raw=pack('<HHq',i,j,v);h.update(raw)
            if output is not None:output.write(raw)
        assert dict(acc)=={i:16}
        nnz+=len(r);peak=max(peak,max(map(abs,r.values())));rowpeak=max(rowpeak,len(r))
    # Verify the opposite product separately, using the same exact rows.
    inv=defaultdict(dict)
    for j,col in cols.items():
        for i,v in col.items():inv[i][j]=v
    for i,r in enumerate(P):
        acc=defaultdict(int)
        for j,v in r.items():
            for k,w in inv[j].items():inc(acc,k,v*w)
        assert dict(acc)=={i:16}
    print('INVERSE|dimension=%d|nonzeros=%d|max_abs=%d|max_row_nonzeros=%d|left_identities=%d|right_identities=%d|scale=16|sha256=%s|PASS'%(D,nnz,peak,rowpeak,D,D,h.hexdigest()),flush=True)
    print('SCOPE|exact_basis_inverse_only|joint_PSD_OPEN')
if __name__=='__main__':
    if len(sys.argv)>1:
        with open(sys.argv[1],'wb') as output:main(output)
    else:main(None)
