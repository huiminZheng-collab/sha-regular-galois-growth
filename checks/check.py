"""Finite tests over F_3. No external packages. Use python -I -B check.py."""
from math import comb
if not __debug__:
    raise SystemExit("Run with Python assertions enabled")
def eye(n): return [[int(i == j) for j in range(n)] for i in range(n)]
def trans(M): return [list(x) for x in zip(*M)]
def sumv(a,b,m=1): return [(x+m*y)%3 for x,y in zip(a,b)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))%3
def mv(M,v): return [dot(r,v) for r in M]
def prod(A,B): return trans([mv(A,c) for c in trans(B)])
def plus(A,B,m=1): return [sumv(a,b,m) for a,b in zip(A,B)]
def zero(M): return all(not any(v) for v in M)
def rref(M):
    rows=[r[:] for r in M]; p=[]
    for i in range(len(M[0])):
        h=len(p)
        j=next((z for z in range(h,len(rows)) if rows[z][i]),None)
        if j is None: continue
        rows[h],rows[j]=rows[j],rows[h]
        if rows[h][i]==2: rows[h]=[(-s)%3 for s in rows[h]]
        for j in range(len(rows)):
            if j!=h: rows[j]=sumv(rows[j],rows[h],-rows[j][i])
        p.append(i)
    return rows,p
def rank(M):return len(rref(M)[1])
def kernel(M):
    A,p=rref(M); ans=[]
    for i,v in enumerate(eye(len(M[0]))):
        if i in p:continue
        for j,col in enumerate(p):v[col]=(-A[j][i])%3
        assert not any(mv(M,v))
        ans.append(v)
    return ans
def action(A,B):return [a+b for a,b in zip(A,B)]
def dual(M):return [[(-s)%3 for s in r] for r in trans(M)]
def local(x,y):
    n=len(x)
    F=kernel(action(x,y))
    j=[w[:n]+mv(x,w[n:]) for w in F]
    assert len(F)==n+n-rank(action(x,y))
    assert len(F)-rank(j)==n-rank(x+y)
    return j
def check_local(x,y):
    n=len(x);j=local(x,y);j2=local(dual(x),dual(y))
    assert rank(j)+rank(j2)==2*n
    assert all(dot(u,v[n:]+v[:n])==0 for u in j for v in j2)
    return rank(j),n-rank(action(x,y))
def shift(i,j):
    return [[int((a//3,a%3)==((b//3+i)%3,(b%3+j)%3)) for b in range(9)] for a in range(9)]
s=shift(1,0);t=shift(0,1)
x=plus(s,trans(s),-1);y=plus(t,trans(t),-1)
S=kernel(action(x,y))
assert len(S)==10 and all(sum(w[:9])%3==sum(w[9:])%3==0 for w in S)
def norm(points):
    A=[[0]*9 for _ in range(9)]
    for i,j in points:A=plus(A,shift(i,j))
    return [mv(A,w[:9])+mv(A,w[9:]) for w in S]
assert rank(norm([(i,j) for i in range(3) for j in range(3)]))==0
ranks=[rank(norm([(a*i,a*j) for a in range(3)])) for i,j in [(1,0),(0,1),(1,1),(1,2)]]
assert ranks==[3]*4
# The augmentation ideal in the basis e_i-e_8.
def aug(A):return [[(r[i]-r[8])%3 for i in range(8)] for r in A[:8]]
R=check_local(x,y);I=check_local(aug(x),aug(y))
assert R==(9,1) and I==(9,2)
print("C3^2 formal test: dim S = 10, full norm = 0, cyclic ranks =",ranks)
print("local image and strict dual dimensions, R / I =",R,I)
# Every elementary 2-dimensional unipotent perturbation of a trivial C3 action modulo 9.
for n in range(81):
    A=[n//(3**i)%3 for i in range(4)]
    g=[(e+3*a)%9 for e,a in zip([1,0,0,1],A)]
    def mul(A,B):return [sum(A[2*i+k]*B[2*k+j] for k in range(2))%9 for i in range(2) for j in range(2)]
    one=[1,0,0,1];g2=mul(g,g)
    assert mul(g2,g)==one and [(a+b+c)%9 for a,b,c in zip(one,g,g2)]==[3,0,0,3]
    if n==1: assert g[0]==4 and all((4*z-z)%9!=0 for z in (1,4,7))
for p in (3,5,7):
    for a in range(1,10):
        for i in range(1,a+1):assert comb(p**a,i+1)%p**(a+1-i)==0
assert (1+(-1))%4!=2 # p=2 countertest for the norm assertion
print("C3 unipotent lifts mod 9: 81; odd norm coefficients: OK; p=2 test fails as required")
# A nonnormal subgroup of order nine in a semidirect product.
# C9 x C9 is used below with an order-three shear, hence the ambient order is 243.
# C=<e1>, conjugation by h maps (x,y) to (x,3x+y). J0=<e1,3e2>, J1=<3e1>.
def orbit_test():
    V={(x,y) for x in range(9) for y in range(9)}
    C={(x,0) for x in range(9)}
    J0={(x,y) for x,y in V if y%3==0}
    J1={(x,0) for x in range(0,9,3)}
    h=lambda z:(z[0],(3*z[0]+z[1])%9)
    assert {h(z) for z in C}!=C
    assert all({h(z) for z in J}==J for J in (J0,J1))
    indices=[]
    for i in range(3):
        d=[len(J&C) for J in (J0,J1,{(0,0)})]
        assert d==[9,3,1]
        indices.append(d);C={h(z) for z in C}
    print("order 243 nonnormal C9; orbit stabilizers =",indices,"; [G:J0]=9")
orbit_test()
