"""Exact arithmetic for the fully human stability chain (see PROOF.md, Section 4)."""
from fractions import Fraction as Fr
from math import comb
def d2(R):  # graphs on [R], nu<=2, shifted, containing {3,4}: |G| <= max(R+2,10); star value 2R-3
    return (2*R-3) - max(R+2,10)
def B3(M):  # case B'' for k=3 on [M] with {3,4,5} in K
    return (1-Fr(5,3)/(M-8))*max(0,comb(M-5,2)-6)
def A3(M):
    return sum(d2(R) for R in range(9,M)) - 7
def d3(M): return min(B3(M),A3(M))
def B4(N):
    return (1-Fr(7,4)/(N-11))*max(0,comb(N-6,3)-20)
def A4(N):
    return sum(d3(M) for M in range(12,N)) - 45
def d4(N): return min(B4(N),A4(N))
if __name__=="__main__":
    for R in range(9,20): print('d2',R,d2(R))
    for M in range(12,20): print('M',M,'B3',float(B3(M)),'A3',A3(M),'d3',float(d3(M)))
    for N in range(15,22): print('N',N,'B4',float(B4(N)),'A4',float(A4(N)),'d4',float(d4(N)))
    for n in range(16,26):
        tot=sum(d4(N) for N in range(15,n))
        print('n',n,'sum d4(15..n-1) =',float(tot),'needed 286 ->', 'CLOSES' if tot>=286 else 'no')
