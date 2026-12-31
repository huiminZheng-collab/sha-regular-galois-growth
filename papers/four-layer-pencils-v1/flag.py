if not __debug__: raise RuntimeError("enable assertions")
"""Exact interval certificate for the residual charge and rank thresholds."""
from fractions import Fraction as F
from math import comb
from itertools import product
from collections import Counter

def B(x):
    if 5*x<=4:
        return x*(2-x)/4
    return x*x/2-F(2,9)*(2*x-1)**2

def Y(x):
    return min(F(1,4),(1-x*x)/2)

def C(k):
    if 3*k<=1: return k
    if 2*k<=1: return 2*k*k+(1-2*k)**2
    return k*k+(1-k)**2

def upper(n,N,x,X,k,K):
    return N*N*B(X)-max(0,k*(k-1+n*(1-X/2)),(1-C(K))/2-N*N*Y(x))

def boxcheck(target):
    root=tuple(map(F,(0,1,0,1,0,1)))
    work=[(root,0)]
    leaves=Counter()
    worst=F(0)
    while work:
        box,d=work.pop()
        b=upper(*box)
        if b<=target:
            leaves[d]+=1
            worst=max(worst,b)
            continue
        assert d<20,(d,box,b)
        def split(a,b):
            mid=(a+b)/2
            return (a,mid),(mid,b)
        n,N,x,X,k,K=box
        for A,D,E in product(split(n,N),split(x,X),split(k,K)):
            work.append((A+D+E,d+1))
    assert sum(F(num,8**d) for d,num in leaves.items())==1
    print("residual target",target,"largest certified bound",worst)
    print("octree leaves by depth",sorted(leaves.items()))

def tobern(g):
    # Use forward differences of the sampled quartic to form Newton basis
    # or solve directly on the Bernstein grid.
    A=[]
    for j in range(5):
        t=F(j,4)
        A.append([comb(4,i)*t**i*(1-t)**(4-i) for i in range(5)]+[g(t)])
    for i in range(5):
        assert A[i][i]
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(5):
            if j!=i:A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

def check_endpoint(c,d,Z,margin):
    def polys(t):
        z=Z*t
        m=4+z
        b=2+2*z+d*z*z
        R=4+5*z+c*z*z
        g=(1-margin)*m*m-R+b
        return m*m-b,g,g*g-4*m*m*b
    coeff=[min(tobern(lambda t:polys(t)[i])) for i in range(3)]
    print("R,B,threshold,margin",c,d,Z,margin,"minimum coefficients",*(str(x) for x in coeff))
    assert min(coeff)>0

if __name__=='__main__':
    boxcheck(F(3,16))
    check_endpoint(F(17,24),F(1,3),F(7,10),F(1,3000))
    check_endpoint(F(5,8),F(1,4),F(74,100),F(1,3000))
    check_endpoint(F(9,16),F(1,4),F(3,4),F(1,3000))
    z=F(19,25)
    b=2+2*z+z*z/4
    R=4+5*z+F(9,16)*z*z
    m=4+z
    assert (m*m-R+b)**2<4*m*m*b
    print("failure of the numerical relaxation with z=19/25 verified")
