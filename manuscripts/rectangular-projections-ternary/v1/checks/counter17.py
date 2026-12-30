"""Finite algebra checks for the two-witness estimate. Standard library."""
from itertools import product, combinations_with_replacement
from fractions import Fraction as F

if not __debug__: raise RuntimeError("run with assertions")

def check_cross(e,d):
    n=e+d
    positions=list(combinations_with_replacement(range(n),2))
    nsol=0
    I=set(range(e))
    J=set(range(e-d))|set(range(e,n))
    for coeff in product(range(3),repeat=len(positions)):
        if all(not x or not ({i,j}<=I or {i,j}<=J)
               for x,(i,j) in zip(coeff,positions)):
            nsol+=1
    assert nsol==3**(d*d)
    print("cross",e,d,nsol)

def check_budget():
    count=0
    for k in range(1,71):
        for i in range(1,k+1):
            x=F(i,k)
            for j in range(i):
                y=F(j,k)
                w=1-x
                e=x-y
                t=1-y
                A1=F(5,2)-y*y/2-(3-y)*x
                A2=w*(F(5,2)-3*x/2+y)
                A=max(A1,A2)
                assert w*(3-x)-A1==(w*w+e*e)/2
                D=e*w+2*x*e+4*w-w*w
                assert D-2*x*t-t*t/2==A1
                assert A2==A1-e*w+e*e/2
                E=min(e-x*y,y*(w-y),x*y-y*y/2)
                assert E*(3-x)<=e*A
                count+=1
    print("exact scalar checks",count)
    count=0
    k=12
    for eta in (F(0),F(1,3),F(2)):
        for u,v,j,l in product(range(k+1),repeat=4):
            x,y,q,d=(F(i,k) for i in (u,v,j,l))
            w,e=1-x,x-y
            if not (0<=d<=min(e,w) and q<=w+d): continue
            f=lambda z:(4+2*eta)*z-z*z
            D=e*w+2*x*e+f(w)
            L=(e-d)*(w-q+d)+2*d*w+2*x*(e+d)+d*d+f(w-d)
            assert L==D-e*q+d*(q-1-y-2*eta)-d*d
            assert L<=D-e*q
            count+=1
    print("fiber checks",count)

if __name__=="__main__":
    for e,d in ((1,0),(1,1),(2,0),(2,1),(2,2),(3,1)):
        check_cross(e,d)
    check_budget()
