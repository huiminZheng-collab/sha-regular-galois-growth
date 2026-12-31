if not __debug__: raise RuntimeError("enable assertions")
"""Small checks over GF(3) only. Use python -B edges.py, no external modules."""
from itertools import product
from random import Random

def mm(A,B):
    return [[sum(a*b for a,b in zip(v,w))%3 for w in zip(*B)] for v in A]

def eye(u):
    return [[int(i == j) for j in range(u)] for i in range(u)]

def lin(a,A,b,B):
    return [[(a*x+b*y)%3 for x,y in zip(v,w)] for v,w in zip(A,B)]

def flat(A):
    return sum(A,[])

def rank(rows):
    """Gaussian row elimination over GF(3)."""
    base={}
    for vals in rows:
        row={i:a%3 for i,a in enumerate(vals) if a%3}
        while row:
            j=min(row)
            c=row[j]
            if j not in base:
                base[j]={i:(c*a)%3 for i,a in row.items()}
                break
            for i,a in base[j].items():
                w=(row.get(i,0)-c*a)%3
                if w:
                    row[i]=w
                else:
                    row.pop(i,None)
    return len(base)

def kernels():
    """Check the sole obstruction to constructing Phi, also on mixed blocks."""
    I=eye(2)
    Z=lin(0,I,0,I)
    pencils=[]
    for x in product(range(3),repeat=4):
        A=[x[:2],x[2:]]
        pencils.append((I,A))
        if mm(A,A)==Z:
            pencils.append((A,I))
        if mm(A,A)==[list(z) for z in A] and 0<sum(int(a!=0) for a in x) and rank(A)==1:
            for c in range(3):
                pencils.append((A,lin(1,I,c-1,A)))
    assert len(pencils)==126
    E=[[[int(i*2+j==a) for j in range(2)]for i in range(2)]for a in range(4)]
    for L,R in product(pencils,repeat=2):
        rows=[]
        for U,V in [(A,Z) for A in E]+[(Z,A) for A in E]:
            w=sum((flat(lin(1,mm(U,A),-1,mm(B,V))) for A,B in zip(L,R)),[])
            rows.append(w+flat(lin(1,U,-1,V)))
        assert rank(rows)==rank(row[:8] for row in rows)
    print("normalized pencils of width 2",len(pencils),"ordered pairs",len(pencils)**2)

def sample(u,control=False):
    rng=Random(391057+u)
    m=16*u
    X,Y=([[0]*m for _ in range(m)] for _ in range(2))
    I=eye(u)
    Z=lin(0,I,0,I)
    N=[[int(i+1==j) for j in range(u)] for i in range(u)]
    # Multiplication by x and Frobenius for x-1, x^2+1, x^3-x+1
    J={1:I,2:[[0,2],[1,0]],3:[[0,0,2],[1,0,1],[0,1,0]]}[u]
    F={1:I,2:[[1,0],[0,2]],3:[[1,2,1],[0,1,1],[0,0,1]]}[u]
    assert rank(J)==u and mm(F,J)==mm(mm(J,mm(J,J)),F)
    T=[I,I,I,J]
    S=[F,I,I,N]
    for _ in range(u-1):
        S[3]=mm(S[3],F)
    assert mm(S[3],F)==N
    if control:
        T=S=[I]*4
    chi=[(1,0),(1,1),(1,2),(0,1)]
    def put(i,c,j,d,A,B):
        for O,M in zip((X,Y),(A,B)):
            for t in range(u):
                z=(j*4+d)*u+t
                w=(i*4+c)*u
                O[z][w:w+u]=M[t]
    def rand():
        return [[rng.randrange(3) for _ in range(u)] for _ in range(u)] if not control else Z
    for i in range(3):
        for c in range(4):
            a,b=chi[(c+i+1)%4]
            put(i,c,i+1,c,lin(a,I,0,Z),lin(b,I,0,Z))
            for j in range(i+2,4):
                for d in range(4):
                    if j==i+2 and d==(c-1)%4:
                        R=rand()
                        Q=[T,S][i][c]
                        put(i,c,j,d,lin(a,R,1-a,Q),lin(b,R,a,Q))
                    else:
                        put(i,c,j,d,rand(),rand())
    return X,Y

def enddim(X,Y):
    n=len(X)
    def relations():
        # No a priori shape is imposed on the commuting matrix.
        for A in (X,Y):
            for i,j in product(range(n),repeat=2):
                v=[0]*(n*n)
                for t in range(n):
                    v[i*n+t]+=A[t][j]
                    v[t*n+j]-=A[i][t]
                yield v
    return n*n-rank(relations())

if __name__=="__main__":
    kernels()
    for u,control in product((1,2,3),(False,True)):
        X,Y=sample(u,control)
        ranks=[]
        for a,b in ((1,0),(1,1),(1,2),(0,1)):
            W=lin(a,X,b,Y)
            ranks.append(rank(mm(mm(W,W),W)))
        dim=enddim(X,Y)
        assert ranks==[u]*4
        target=20*u*u+1
        if control:
            assert dim>target
        else:
            assert dim==target
        print("u",u,"control",control,"ranks",ranks,"End dimension",dim,"target",target)
