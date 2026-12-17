"""Integer-only checkpoint completeness and integrity controls, not PSD evidence."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory


def digest(path):
    h=sha256()
    with path.open('rb') as f:
        while True:
            b=f.read(1048576)
            if not b:break
            h.update(b)
    return h.hexdigest()


def names(sweeps):
    assert sweeps>=1
    out=[]
    for s in range(1,sweeps+1):
        for p in range(6):
            out.extend('s%03d-p%d-b%d.npz'%(s,p,k) for k in range(4))
            out.append('s%03d-p%d.npz'%(s,p))
        out.append('s%03d-complete.npz'%s)
    assert len(out)==31*sweeps
    return out


def ledger(root,sweeps):
    return [(n,(root.joinpath(n)).stat().st_size,digest(root.joinpath(n))) for n in names(sweeps)]


def verify(root,sweeps,expected):
    assert [n for n,_,_ in expected]==names(sweeps)
    assert all(size>0 and len(h)==64 for _,size,h in expected)
    for n,size,h in expected:
        p=root.joinpath(n)
        assert p.is_file() and p.stat().st_size==size
        assert digest(p)==h


def rejected(fn):
    try:fn()
    except (AssertionError,FileNotFoundError):return True
    return False


def main():
    # Synthetic bytes use production checkpoint topology, not matrix data.
    with TemporaryDirectory() as d:
        root=Path(d);ns=names(2)
        for n in ns:(root.joinpath(n)).write_bytes(n.encode('ascii'))
        expected=ledger(root,2);verify(root,2,expected)
        assert rejected(lambda:verify(root,2,expected[:-1]))
        print('LEDGER|sweeps=2|block_files=48|plane_files=12|complete_files=2|entries=62|PASS')
        p=root.joinpath(ns[0]);old=p.read_bytes();p.write_bytes(b'X'+old[1:])
        assert rejected(lambda:verify(root,2,expected));p.write_bytes(old)
        p=root.joinpath(ns[-1]);old=p.read_bytes();p.unlink()
        assert rejected(lambda:verify(root,2,expected));p.write_bytes(old)
        verify(root,2,expected)
        print('CONTROL|truncated_ledger=REJECT|same_length_mutation=REJECT|missing_completion=REJECT|restored=PASS')
    print('SCOPE|checkpoint_integrity_only|joint_PSD_OPEN')
if __name__=='__main__':main()
