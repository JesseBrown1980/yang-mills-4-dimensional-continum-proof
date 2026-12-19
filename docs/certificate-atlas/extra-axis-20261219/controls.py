"""Rejections and positive control for the optional native integer residual check."""
import pathlib
import subprocess
import sys
from array import array

n = 240
unit = 1 << 34
exe = pathlib.Path(__file__).resolve().parent / 'positive'

def test(A,B,ok):
    inp=A.tobytes()+B.tobytes()
    r=subprocess.run([str(exe)],input=inp,stdout=subprocess.PIPE)
    if ok:
        assert r.returncode==0 and r.stdout==b'PD\n'
    else:
        assert r.returncode!=0 and r.stdout==b''

if __name__=='__main__':
    if not __debug__ or sys.byteorder!='little':
        raise SystemExit('Assertions and little-endian integers required')
    a=array('q',[0])*n**2
    b=array('q',[0])*n**2
    for j in range(n):
        a[j*(n+1)]=unit
    test(a,b,True)
    a[0]=-unit
    test(a,b,False)
    a[0]=unit
    a[1]=a[n]=unit
    test(a,b,False)
    a[1]=a[n]=0
    b[1]=unit//3
    test(a,b,False)
    b[n]=-b[1]
    test(a,b,True)
    b[1]=2*unit
    b[n]=-b[1]
    test(a,b,False)
    b[1]=b[n]=0
    a[0]=1<<46
    test(a,b,False)
    test(a[:-1],b,False)
    test(a,b[:1],False)
    print('NATIVE|accepts=2|rejects=7|PASS')
