"""Finite tests for the four-layer orbit count over F_3, standard library only."""
if not __debug__:
    raise SystemExit('Assertions are required. Use ordinary Python without optimization.')
from collections import Counter
from itertools import product
from math import prod
F=range(3)
zero=(0,0,0,0)
basis=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
M=list(product(F,repeat=4))
def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
def sub(x,y):return tuple((a-b)%3 for a,b in zip(x,y))
def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def com(x,y):return sub(mul(x,y),mul(y,x))
def rk(rows):
    piv={}
    for row in rows:
        v=list(row)
        for i in range(len(v)):
            if not v[i]:continue
            if i not in piv:
                piv[i]=[(v[i]*a)%3 for a in v]
                break
            v=[(a-v[i]*b)%3 for a,b in zip(v,piv[i])]
    return len(piv)
def gauss(n,k):
    if n<k:return 0
    return prod(3**n-3**i for i in range(k))//prod(3**k-3**i for i in range(k))
def defects(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (2-rk([(a,b),(c,d),(e,f),(g,h)]),2-rk([(a,c),(b,d),(e,g),(f,h)]))
def affine():
    total=Counter()
    for x in M:
        marked=Counter()
        for y in M:
            R=com(x,y)
            k,l=defects(x,y)
            total[R,k,l]+=1
            for i in range(k+1):
                for j in range(l+1):
                    marked[R,i,j]+=gauss(k,i)*gauss(l,j)
        for (R,i,j),count in marked.items():assert count<=marked[zero,i,j]
    print("affine commutators of size two, pairs",len(M)**2,"nonempty profiles",len(total))
    print("homogeneous defects",sorted(((k,l),n) for (R,k,l),n in total.items() if R==zero))
def four_r1():
    # Each D is ordered by A1,A2,A3,B1,B2,C. Act via polynomial units.
    sols=list(product(F,repeat=4))
    units=[x for x in sols if x[0]]
    assert len(units)==54
    def conjugate(x,D):
        a,b,c,d,e,f=D
        v,i,j,_=x
        D1=(d+v*i*(a-b))%3
        E1=(e+v*i*(b-c))%3
        return a,b,c,D1,E1,(f+v*i*(d-E1)+v*j*(a-c))%3
    allD=list(product(F,repeat=6))
    marked=set()
    typ=Counter()
    sumcomm=0
    for D in allD:
        a,b,c,d,e,f=D
        num=sum(i*(a-b)%3==i*(b-c)%3==(i*(d-e)+j*(a-c))%3==0 for _,i,j,_ in sols)
        sumcomm+=num*num*2//3
        if D in marked:continue
        orbit={conjugate(x,D) for x in units}
        assert len(orbit)*num==81
        assert not orbit&marked
        marked.update(orbit)
        typ[num]+=1
    assert len(marked)==729
    weight=sum(n*v for n,v in typ.items())
    assert sumcomm==54*weight
    print("width one orbit counts by algebra size",sorted(typ.items()),"sum",weight)
def cubic():
    T=(1,0,0,0)
    def eq(C,x,y):
        return com(T,sub(C,x))+com(T,y)+com(T,y)
    rank=rk(eq(*[w if j==i else zero for j in range(3)]) for i in range(3) for w in basis)
    assert rank==4
    assert 3*rk(com(T,w) for w in basis)==6
    print("negative control: joint cubic and remaining quadratic constraints, actual rank",rank,
          "versus invalid additive rank 6")
def family():
    # A2 has irreducible polynomial X^2+1. Vary all C and some B1,B2.
    A2=(0,2,1,0)
    def block(a,l):
        return [(l,1,0,l),(0,0,0,l),zero][a]
    counts=Counter()
    for a in range(3):
        A1,A3=block(a,1),block(a,2)
        for B1,B2 in product([zero,basis[1],basis[2]],repeat=2):
            for C in M:
                def eq(x,y,z):
                    return (com(x,A1)+com(x,A2)+com(x,A3)
                            +add(com(x,B1),sub(mul(y,A1),mul(A2,y)))
                            +add(com(x,B2),sub(mul(y,A2),mul(A3,y)))
                            +add(add(com(x,C),sub(mul(y,B1),mul(B2,y))),sub(mul(z,A1),mul(A3,z))))
                cols=[eq(*[w if j==i else zero for j in range(3)]) for i in range(3) for w in basis]
                assert 4-rk(cols[8:])==8-rk(cols[4:])==a*a
                f=12-rk(cols)-a*a
                assert 1<=f<=2
                counts[a,f]+=1
    print("width two family, counts by (a,f)",sorted(counts.items()))
if __name__=="__main__":
    affine()
    four_r1()
    cubic()
    family()

