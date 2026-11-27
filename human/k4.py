import sys, numpy as np
from itertools import combinations
from math import comb
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
def model(k):
    M=3*k; U=list(combinations(range(1,M+1),k)); idx={B:i for i,B in enumerate(U)}
    sh=[]
    for A in U:
        for i in range(k):
            lo=A[i-1] if i else 0
            if A[i]-1>lo: sh.append((idx[A],idx[A[:i]+(A[i]-1,)+A[i+1:]]))
    full=set(range(1,M+1)); P=[]
    for A in U:
        if A[0]!=1: continue
        rest=sorted(full-set(A))
        for Bt in combinations(rest[1:],k-1):
            B=(rest[0],)+Bt; C=tuple(sorted(set(rest)-set(B)))
            P.append((idx[A],idx[B],idx[C]))
    return M,U,idx,sh,P
def wt(B,k,M,n):
    t=0
    for i in range(k,0,-1):
        if B[i-1]==M-k+i: t+=1
        else: break
    return comb(n-M+t,t)
def ilp(k,n,f1=(),f0=(),only12=True):
    M,U,idx,sh,P=model(k)
    rows,cols,vals,ub=[],[],[],[]; r=0
    for a,b in sh: rows+=[r,r]; cols+=[a,b]; vals+=[1,-1]; ub.append(0); r+=1
    for p in P:
        if only12 and any(1 in U[i] and 2 in U[i] for i in p): continue
        for v in p: rows.append(r); cols.append(v); vals.append(1)
        ub.append(2); r+=1
    A=coo_matrix((vals,(rows,cols)),shape=(r,len(U))).tocsr()
    lb=np.zeros(len(U)); hb=np.ones(len(U))
    for B in f1: lb[idx[B]]=1
    for B in f0: hb[idx[B]]=0
    res=milp(-np.array([wt(B,k,M,n) for B in U],float),constraints=[LinearConstraint(A,-np.inf,ub)],integrality=np.ones(len(U)),bounds=Bounds(lb,hb))
    G=[U[i] for i in range(len(U)) if res.x[i]>.5]
    mx=[B for B in G if not any(B2!=B and all(b<=c for b,c in zip(B,B2)) for B2 in G)]
    return round(-res.fun),mx
if __name__=="__main__":
    k=4
    for N in range(13,20):
        s=comb(N,4)-comb(N-2,4)
        a,mxa=ilp(k,N,f1=[(3,4,5,6)])
        b,_=ilp(k,N,f1=[(3,4,5,6)],f0=[(3,4,5,12)])
        c,mxc=ilp(k,N,f1=[(3,4,5,12)])
        print(N,'star',s,'h(N)=max with 3456',a,'deficit',s-a,'| caseB\' with 3456',s-b,'| caseA\' (3,4,5,12)',s-c,mxc,'| HM guess',comb(N-6,3)-1,flush=True)
