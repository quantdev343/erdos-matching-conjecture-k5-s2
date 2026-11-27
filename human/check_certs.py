"""Independent exact checker for the LP-duality certificates.  Rebuilds C([15],5), weights and the
constraint semantics from scratch (no import of the generating code).
A certificate is: multipliers s_(A,B) >= 0 for down-set constraints x_A - x_B <= 0 (B = A with one
coordinate lowered by 1) and multipliers p_{T} >= 0 for triples T = {B1,B2,B3} partitioning [15]
with 1, 2 in different blocks (x_B1 + x_B2 + x_B3 <= 2).  For every 0/1 (indeed every [0,1])
vector x obeying the leaf's fixings,
   sum_B w(B) x_B = sum s*(x_A - x_B) + sum p*(sum_T x) + sum_B r_B x_B
                 <= 2 * sum p + sum_B max over allowed x_B of r_B x_B,
where r = w - (constraint combination).  We compute this bound exactly."""
import sys, json
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
n=None
def weight(B,n):
    t=0
    for i in range(5,0,-1):
        if B[i-1]==10+i: t+=1
        else: break
    return comb(n-15+t,t)
def leq(B,A): return all(b<=a for b,a in zip(B,A))
def check(fname):
    d=json.load(open(fname)); n=d['n']; Tn=comb(n,5)-comb(n-2,5)
    U=list(combinations(range(1,16),5)); Us=set(U)
    assert sum(weight(B,n) for B in U)==comb(n,5)
    for name,L in d['leaves'].items():
        r={B:Fr(weight(B,n)) for B in U}
        const=Fr(0)
        for A,B,t in L['shift_mult']:
            A=tuple(A);B=tuple(B);t=Fr(t); assert t>=0 and A in Us and B in Us
            diff=[i for i in range(5) if A[i]!=B[i]]
            assert len(diff)==1 and A[diff[0]]-B[diff[0]]==1, (A,B)
            r[A]-=t; r[B]+=t            # t*(x_A - x_B) <= 0
        for *Ts,t in L['triple_mult']:
            Ts=[tuple(x) for x in Ts]; t=Fr(t); assert t>=0
            assert all(x in Us for x in Ts)
            assert sorted(sum(Ts,()))==list(range(1,16)), Ts      # partition of [15]
            assert sum(1 for x in Ts if 1 in x and 2 in x)==0       # 1,2 in different blocks
            for x in Ts: r[x]-=t
            const+=2*t
        # fixings: x_B = 1 for B <= some fix1 set (down-set), x_B = 0 for B >= some fix0 set;
        # the fixed values are consequences of the case hypothesis and the down-set property.
        f1=[tuple(x) for x in L['fix1']]; f0=[tuple(x) for x in L['fix0']]
        bound=const
        for B in U:
            one=any(leq(B,A) for A in f1); zero=any(leq(A,B) for A in f0)
            assert not(one and zero)
            if one: bound+=r[B]
            elif zero: pass
            else: bound+=max(r[B],0)
        ok = bound < Tn+1
        print(f'{fname} leaf {name}: exact bound {float(bound):.4f} (= {bound}) vs T={Tn}: {"OK (<= T after integer rounding)" if ok else "FAIL"}')
        assert ok
for f in sys.argv[1:]: check(f)
