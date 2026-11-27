"""Exact checks of every numeric claim in PROOF.md (except the LP certificates: check_certs.py)."""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import random
from chain import d2, d3, d4, B3, A3, B4, A4
def T(n,k): return comb(n,k)-comb(n-2,k)
def tcls(B,k):
    t=0
    for i in range(k,0,-1):
        if B[i-1]==2*k+i: t+=1
        else: break
    return t
def w(B,k,n): return comb(n-3*k+tcls(B,k),tcls(B,k))
ok=True
# 1. Pascal identity for the star values, Kleitman excesses
for k in (3,4,5):
    for n in range(3*k+1,60): assert T(n,k)==T(n-1,k)+T(n-1,k-1)
print('Pascal T_k(n)=T_k(n-1)+T_{k-1}(n-1): ok')
assert (comb(14,5),T(15,5))==(2002,1716) and (comb(11,4),T(12,4))==(330,285) and (comb(8,3),T(9,3))==(56,49)
print('Kleitman excesses 286, 45, 7: ok')
# 2. trace weights: sum = C(n,k); star weight = T; min weight of a set containing 3k is n-3k+1
for k in (3,4,5):
    U=list(combinations(range(1,3*k+1),k))
    for n in range(3*k+1,3*k+12):
        assert sum(w(B,k,n) for B in U)==comb(n,k)
        assert sum(w(B,k,n) for B in U if B[0]<=2)==T(n,k)
        assert min(w(B,k,n) for B in U if B[-1]==3*k)==n-3*k+1
print('weights: total C(n,k), star = T, min heavy weight n-3k+1: ok')
# 3. counting constants of the Case-B double counting, by enumeration
for k in (3,4,5):
    m=3*k; R=list(range(3,m))                       # [3,3k-1]
    def triples_of_E(E):
        rest=[x for x in R if x not in E]; out=[]
        for i,j in ((1,2),(2,1)):
            for Y in combinations(rest,k-2):
                Z=tuple(x for x in rest if x not in Y)
                Q=tuple(sorted((i,)+Y+(m,))); P=tuple(sorted((j,)+Z))
                assert sorted(E+Q+P)==list(range(1,m+1))
                out.append((Q,P))
        return out
    cntQ={}; cntP={}; perE=set()
    for E in combinations(R,k):
        tr=triples_of_E(E); perE.add(len(tr))
        for Q,P in tr: cntQ[Q]=cntQ.get(Q,0)+1; cntP[P]=cntP.get(P,0)+1
    assert perE=={2*comb(2*k-3,k-2)}
    assert set(cntQ.values())=={comb(2*k-1,k)} and set(cntP.values())=={comb(2*k-2,k)}
    rq=Fr(comb(2*k-1,k),2*comb(2*k-3,k-2)); rp=Fr(comb(2*k-2,k),2*comb(2*k-3,k-2))
    assert rq==Fr(2*k-1,k) and rp==Fr(k-1,k)
    print(f'k={k}: per E {2*comb(2*k-3,k-2)} triples, per Q {comb(2*k-1,k)}, per P {comb(2*k-2,k)}; ratios {rq}, {rp}: ok')
# 4. chain numbers
tot=sum(d4(N) for N in range(15,20)); print('sum_{N=15}^{19} d4(N) =',tot,float(tot)); assert tot>=286
tot19=sum(d4(N) for N in range(15,19)); print('sum_{N=15}^{18} d4(N) =',float(tot19),'(< 286: n=19 not reached by the human chain)')
for M in range(12,200): assert d3(M)>0 and d2(M)>0
for N in range(16,200): assert d4(N)>0
print('d2,d3>0 for M>=12 and d4>0 for N>=16 (checked to 200; monotone by the formulas): ok')
