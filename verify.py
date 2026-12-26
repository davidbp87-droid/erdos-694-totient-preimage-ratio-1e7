#!/usr/bin/env python3
"""Adversarial verifier for Erdős #694 totient-preimage census.
Independent Python phi sieve (small range) + exact phi checks + bound
arithmetic + negative controls."""
import re
from fractions import Fraction
from pathlib import Path
txt=(Path(__file__).parent/"results.txt").read_text()
def phi_exact(m):
    r=m; x=m; p=2
    while p*p<=x:
        if x%p==0:
            while x%p==0: x//=p
            r-=r//p
        p+=1 if p==2 else 2
    if x>1: r-=r//x
    return r
records=[(int(a),int(b),int(c),float(d),int(e)) for a,b,c,d,e in
  re.findall(r"^record (\d+) (\d+) (\d+) ([0-9.]+) (\d+)$",txt,re.M)]
def check_records(recs):
    prev=Fraction(-1)
    for n,fmin,fmax,v,cnt in recs:
        assert phi_exact(fmin)==n and phi_exact(fmax)==n,(n,fmin,fmax)
        r=Fraction(fmax,fmin)
        assert abs(float(r)-v)<1e-12 and r>prev
        prev=r
    return prev
check_records(records)
# completeness-bound arithmetic for X=1e7
primes=[2,3,5,7,11,13,17,19,23]
prod_pm1=1
for p in primes[:8]: prod_pm1*=p-1
assert prod_pm1==1658880 and prod_pm1*22>10000000  # 9 distinct primes impossible
prodp=1
for p in primes[:8]: prodp*=p
B=10000000*prodp//prod_pm1
assert B==58471317 and f"B {B}" in txt
# independent Python phi sieve, n<=20000 (bound: k=6, B=20000*30030//5760)
X=20000; Bs=X*30030//5760
phi=list(range(Bs+1))
for i in range(2,Bs+1):
    if phi[i]==i:
        for j in range(i,Bs+1,i): phi[j]-=phi[j]//i
fmin={}; fmax={}; cnt={}
for m in range(1,Bs+1):
    n=phi[m]
    if 1<=n<=X:
        fmin.setdefault(n,m); fmax[n]=m; cnt[n]=cnt.get(n,0)+1
brute=[]; best=Fraction(-1)
for n in sorted(cnt):
    r=Fraction(fmax[n],fmin[n])
    if r>best: best=r; brute.append((n,fmin[n],fmax[n],cnt[n]))
assert brute==[(n,a,b,c) for n,a,b,v,c in records if n<=X],(brute,records)
# known small values (OEIS A002181/A006511 initial terms, by hand/brute above)
assert (fmin[1],fmax[1],cnt[1])==(1,2,2)
assert (fmin[2],fmax[2],cnt[2])==(3,6,3)
assert (fmin[4],fmax[4],cnt[4])==(5,12,4)
assert (fmin[6],fmax[6],cnt[6])==(7,18,4)
assert (fmin[10],fmax[10],cnt[10])==(11,22,2)
chk=re.search(r"checkpoint 10000 maxratio ([0-9.]+) argmax (\d+) fmin (\d+) fmax (\d+) totient_values (\d+)",txt)
assert int(chk.group(5))==sum(1 for n in cnt if n<=10000)
fin=re.search(r"^X 10000000 totient_values (\d+) cnt_eq_2 (\d+) mincnt (\d+) maxcnt (\d+) argmaxcnt (\d+) maxratio ([0-9.]+) argmax (\d+) fmin (\d+) fmax (\d+) cnt_at_argmax (\d+)$",txt,re.M)
assert fin
assert int(fin.group(7))==records[-1][0] and int(fin.group(3))>=2
dist=dict((int(a),int(b)) for a,b in re.findall(r"(\d+):(\d+)",re.search(r"^mult_dist (.*)$",txt,re.M).group(1)))
assert sum(dist.values())==int(fin.group(1))
assert dist[2]==int(fin.group(2)) and min(dist)==int(fin.group(3)) and max(dist)==int(fin.group(4))
top=[(int(a),int(b),int(c)) for a,b,c in re.findall(r"(\d+):(\d+)/(\d+)=",re.search(r"^top (.*)$",txt,re.M).group(1))]
prev=None
for n,a,b in top:  # top entries are n:fmax/fmin=ratio
    assert phi_exact(a)==n and phi_exact(b)==n
    r=Fraction(a,b)
    if prev is not None: assert r<=prev
    prev=r
for bad in [[(96,97,421,4.34,17)],[(96,98,420,4.2857,17)],
            [(96,97,420,4.329896907216495,17),(192,193,840,4.0,21)]]:
    try:
        check_records(bad); raise SystemExit("negative control accepted!")
    except AssertionError:
        pass
print(f"PASS 694: {len(records)} records exact phi, bound B={B}, python sieve<=20000, top{len(top)} exact, negative controls rejected")
