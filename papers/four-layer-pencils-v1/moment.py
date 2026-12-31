"""Rational interval certificates and direct finite controls over F_3."""
from fractions import Fraction as F
from math import comb
from itertools import product
from collections import Counter
if not __debug__:raise RuntimeError("enable assertions")

def polycheck(lo,hi,c,margin):
    def g(z):
        M=4+z
        b=2+2*z+z*z/4 if lo==0 else F(17,8)+F(3,2)*z+F(3,8)*z*z
        R=4+5*z+c*z*z
        p=(1-margin)*M*M-R+b
        return M*M-b,p,p*p-4*M*M*b
    # Newton interpolation on 0..4, converted into the degree-four Bernstein basis
    def mul(x,y):
        a=[F(0)]*(len(x)+len(y)-1)
        for i,u in enumerate(x):
            for j,v in enumerate(y):a[i+j]+=u*v
        return a
    def bern(v):
        poly=[F(0)]*5
        term=[F(1)]
        for j in range(5):
            for i,w in enumerate(term):poly[i]+=v[0]*w
            term=mul(term,[F(-j,j+1),F(4,j+1)])
            v=[b-a for a,b in zip(v,v[1:])]
        return [sum(poly[i]*F(comb(j,i),comb(4,i)) for i in range(j+1)) for j in range(5)]
    bs=[bern(v) for v in zip(*(g(lo+(hi-lo)*i/4) for i in range(5)))]
    for t in [F(2,7),F(5,8)]:
        assert tuple(sum(a*comb(4,i)*t**i*(1-t)**(4-i) for i,a in enumerate(b)) for b in bs)==g(lo+(hi-lo)*t)
    print("interval",lo,hi,"R2",c,"margin",margin,"minima",*(min(b) for b in bs))
    assert min(map(min,bs))>0

def intervals():
    for c,Z in [(F(5,8),F(9,11)),(F(9,16),F(5,6))]:
        polycheck(F(0),F(2,3),c,F(1,4000))
        polycheck(F(2,3),Z,c,F(1,4000))
    z=F(21,25)
    b=F(17,8)+F(3,2)*z+F(3,8)*z*z
    R=4+5*z+F(9,16)*z*z
    p=(4+z)**2-R+b
    assert p*p<4*(4+z)**2*b
    print("negative control at 21/25",p*p-4*(4+z)**2*b)

def rank(rows):
    d={}
    for a in rows:
        v=list(a)
        for j in range(len(v)):
            u=v[j]
            if u%3==0:continue
            if j not in d:
                d[j]=[(e*u)%3 for e in v]
                break
            v=[(e-u*f)%3 for e,f in zip(v,d[j])]
    return len(d)

# Width-one ambient Fourier computation with a single short chain of length 2.
def beta(x,y):
    l=x[4:6];r=x[6:]
    a=y[4:6];b=y[6:]
    return ((l[0]*b[0]-a[0]*r[0])%3,
            (l[0]*b[1]+l[1]*b[0]-a[0]*r[1]-a[1]*r[0])%3)

def fourier():
    import random
    rng=random.Random(2901)
    total=0
    for d in range(1,6):
        for _ in range(3):
            while True:
                basis=[rng.choices(range(3),k=8) for i in range(d)]
                if rank(basis)==d:break
            vectors=[tuple(sum(c*e for c,e in zip(coeff,col))%3 for col in zip(*basis))
                     for coeff in product(range(3),repeat=d)]
            naive=sum(beta(x,y)==(0,0) for x in vectors for y in vectors)
            S=0
            for a,b in product(range(3),repeat=2):
                D=rank([[sum(i*j for i,j in zip((b,a),beta(x,y))) for x in basis] for y in basis])
                ambient=4 if a else (2 if b else 0)
                assert 2*(d-D)<=16-ambient
                S+=3**(2*d-D)
            assert 9*naive==S
            total+=1
    print("non-product subspaces tested",total)

m=list(product(range(3),repeat=4))
units=[x for x in m if (x[0]*x[3]-x[1]*x[2])%3]
I=(1,0,0,1)
Z=(0,0,0,0)
U=[tuple(int(i==j) for i in range(4)) for j in range(4)]
def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
def neg(x):return tuple(-a%3 for a in x)
def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def bracket(x,y):return add(mul(x,y),neg(mul(y,x)))
def tr(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e+b*g+c*f+d*h)%3
def bij(x):
    return next(y for y in units if mul(x,y)==I)
inv={x:bij(x) for x in units}
def basis(T):
    B=[]
    for x in T:
        if rank(B+[x])>len(B):B.append(x)
    return B

def jets():
    # All ordered degree-two prefixes up to leading-coefficient conjugation.
    # The t^2 lift of the commutator is checked directly by linear equations.
    seen=set()
    profiles=Counter()
    count=0
    for A in m:
        if A in seen:continue
        seen.update(mul(mul(g,A),inv[g]) for g in units)
        image={}
        for x in m:image.setdefault(bracket(x,A),[]).append(x)
        C=image[Z]
        for B in m:
            lifts={x:image[neg(bracket(x,B))] for x in C if neg(bracket(x,B)) in image}
            P=list(lifts)
            d=rank(P)
            assert 3**d==len(P)
            G=[g for g in P if g in inv]
            base=basis(P)
            restriction={x:tuple(tr(x,y) for y in base) for x in m}
            reps={v:x for x,v in restriction.items()}
            assert len(reps)==3**d
            shifts={}
            affine=linear=0
            for g in G:
                gd=inv[g]
                shifts[g]=set(restriction[mul(bracket(t,B),gd)] for t in lifts[g])
                assert len(shifts[g])==1
                shifts[g]=next(iter(shifts[g]))
                for v,x in reps.items():
                    w=restriction[mul(mul(g,x),gd)]
                    linear+=v==w
                    affine+=v==add(w,shifts[g])
            assert affine<=linear and affine%len(G)==linear%len(G)==0
            assert all(shifts[mul(x,y)]==add(shifts[x],restriction[mul(mul(x,reps[shifts[y]]),inv[x])]) for x in G for y in G)
            residual={x:{neg(add(bracket(t,B),u)) for t in lifts[x] for u in image} for x in P}
            counts=Counter()
            for D in m:
                S=[x for x in P if bracket(x,D) in residual[x]]
                d3=rank(S)
                assert 3**d3==len(S)
                counts[d3]+=1
                if D in (Z,I,U[1]):
                    cols=[]
                    for i,x in enumerate([A,B,D]):
                        for T in U:
                            cols.append((0,)*(4*i)+sum((bracket(T,Y) for Y in [A,B,D][:3-i]),()))
                    assert 12-rank(cols)==rank(C)+d+d3
                count+=1
            for d3,num in counts.items():
                assert num*3**d3<=len(m)*2**2*(linear//len(G))
                profiles[d,d3]+=num
    print("t-adic lift profiles, conjugacy representatives for coefficient zero",count,sorted(profiles.items()))
    assert count==12*81*81
def affine_shift():
    A=[[0,0,0],[0,0,0],[0,0,1]]
    B=[[0,0,1],[0,0,0],[1,0,0]]
    G=[[0,1,0],[1,0,0],[0,0,1]]
    H=[[0,0,1],[0,0,-1],[1,-1,0]]
    def product3(X,Y):
        return [[sum(u*v for u,v in zip(row,col))%3 for col in zip(*Y)] for row in X]
    def comm3(X,Y):
        return [[(a-b)%3 for a,b in zip(row,col)] for row,col in zip(product3(X,Y),product3(Y,X))]
    def flat(X):
        return sum(X,[])
    assert not any(flat(comm3(G,A)))
    assert all((u+v)%3==0 for u,v in zip(flat(comm3(H,A)),flat(comm3(G,B))))
    shift=product3(comm3(H,B),G)
    assert shift==[[1,0,0],[0,2,0],[0,0,0]]
    basis3=[[[int(i==a and j==b) for j in range(3)] for i in range(3)] for a,b in product(range(3),repeat=2)]
    def centralizer_dim(coeffs):
        n=len(coeffs)
        return n*9-rank([[0]*(9*i)+sum([flat(comm3(T,Y)) for Y in coeffs[:n-i]],[]) for i in range(n) for T in basis3])
    assert [centralizer_dim([A,B,[[0]*3]*3][:i]) for i in (1,2,3)]==[5,10,13]
    print("nonzero affine shift",shift,"constant dimensions 5 5 3")

if __name__=="__main__":
    intervals()
    fourier()
    jets()
    affine_shift()
