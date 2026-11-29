#!/usr/bin/env python3
"""Independent shard-coverage verifier and exact conditional locality arithmetic."""
from itertools import product
from pathlib import Path
import sys

def require(b,msg):
    if not b: raise ValueError(msg)

def coverage(rows):
    chars=tuple(product(range(4),range(2),range(4),range(4)))
    keys=set()
    for line in rows:
        fields=line.split('|')
        require(fields[0]=='CHARGED' and len(fields)==8,'row schema')
        d,p,i,k,h,a,t=(f.split('=',1)[1] for f in fields[1:])
        d,p,i,h,a,t=map(int,(d,p,i,h,a,t))
        require(d in (30,36) and p in (65537,998244353) and 0<=i<128,'source key')
        require(tuple(map(int,k.split(',')))==chars[i],'Bloch key')
        require(all(0<=v<p for v in (h,a,t)) and t==(2*a-h)%p,'pencil residue')
        key=(d,p,i)
        require(key not in keys,'duplicate')
        keys.add(key)
    require(keys==set(product((30,36),(65537,998244353),range(128))),'incomplete')
    return keys

def locality():
    # Exact neutral D3G-A covariant floor from pinned premises.
    require(1799-60==1739 and 2*1739>1800,'neutral bound')
    # Weight coefficient (r^l+r^-l)/2 - 1, l=1,2; r=65/64.
    den=2*65**2*64**2
    require(den==34611200 and (65**2-64**2)**2==16641,'weight factor')
    require(den==4160*2*65*64,'length-one coefficient')
    # D2 flat calibration m=1/105 and excess<=23/4620.
    require(4620==105*44 and 4620==220*21 and 44-23==21,'flat calibration')
    # Href=I and Haug=0 is an explicit failure of the proposed Schur premise.
    # A(1/2)=-I/2 even though Href has unit floor.
    require(2*0-1==-1,'Schur counterexample')
    print('D3H_LOCALITY|neutral_relative_ge=1739/1800|eta1=4160/34611200|eta2=16641/34611200|flat_calibration=1/220|covariant_m_R=OPEN|Schur_Q_floor=OPEN')

def main():
    locality()
    if len(sys.argv)==1:return
    rows=Path(sys.argv[1]).read_text().splitlines()
    coverage(rows)
    expected=Path(sys.argv[2]).read_text().splitlines()
    require(len(expected)==8 and all(r in rows for r in expected),'local sealed residues')
    for bad in (rows[:-1], rows[:-1]+rows[:1], [rows[0].rsplit('=',1)[0]+'=-1']+rows[1:]):
        try:coverage(bad)
        except ValueError:continue
        raise ValueError('bad evidence accepted')
    print('D3H_FAN_IN_PASS|fixtures=2|characters=128|primes=2|directional_rows=512|local_anchors=8|missing_duplicate_tamper=REJECTED|charged_inertia=NOT_COMPUTED|uniform_covariant_locality=OPEN|continuum=OPEN')
if __name__=='__main__':main()
