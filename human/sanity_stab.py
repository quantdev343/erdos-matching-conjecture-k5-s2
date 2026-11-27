"""Sanity: the human lower bounds d3(M), d4(N) never exceed the exact deficits found by ILP
(full constraint set, not the 1/2-relaxation), for the families containing (3,4,5) / (3,4,5,6)."""
from math import comb
from k4 import ilp
from chain import d3, d4
for M in range(12,18):
    s=comb(M,3)-comb(M-2,3); h,_=ilp(3,M,f1=[(3,4,5)],only12=False)
    print('k=3 M',M,'exact deficit',s-h,'human bound',float(d3(M))); assert s-h>=d3(M)
for N in range(15,20):
    s=comb(N,4)-comb(N-2,4); h,_=ilp(4,N,f1=[(3,4,5,6)],only12=False)
    print('k=4 N',N,'exact deficit',s-h,'human bound',float(d4(N))); assert s-h>=d4(N)
