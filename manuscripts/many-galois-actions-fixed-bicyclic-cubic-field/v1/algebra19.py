"""Finite checks of actions.tex. Python 3, NumPy. No Selmer computation."""
if not __debug__: raise SystemExit("Assertions required. Disable Python optimization.")
from itertools import product
import numpy as np
rng=np.random.default_rng(1937)
def mat(a,b):return rng.integers(3,size=(a,b),dtype=np.int64)
def eye(n):return np.eye(n,dtype=np.int64)
def rank(A):
    a=A.copy()%3
    r=0
    for j in range(a.shape[1]):
        k=np.flatnonzero(a[r:,j])
        if not len(k):continue
        i=r+k[0]
        a[[r,i]]=a[[i,r]]
        a[r]=a[r]*a[r,j]%3
        col=a[:,j].copy()
        col[r]=0
        a=(a-np.outer(col,a[r]))%3
        r+=1
    return r
def same(A,B):return not np.any((A-B)%3)
def inv(A):
    X=np.hstack([A,eye(len(A))])
    for i in range(len(A)):
        k=i+np.flatnonzero(X[i:,i]%3)[0]
        X[[i,k]]=X[[k,i]]
        X[i]=X[i]*X[i,i]%3
        c=X[:,i].copy()
        c[i]=0
        X=(X-np.outer(c,X[i]))%3
    return X[:,len(A):]
def GL(n):
    while True:
        x=mat(n,n)
        if rank(x)==n:return x
def skew(m):
    t=mat(m,m)
    return (t-t.T)%3
def tridiag(m):
    t=np.diag(np.ones(m-1,dtype=int),1)
    return t-t.T
def test_profiles():
    total=0
    for s in range(1,5):
        I=eye(s)
        O=0*I
        for r in range(s+1):
            D=np.diag([1]*r+[0]*(s-r))
            X=np.block([[O,I],[-D,O]])
            assert rank(X+eye(2*s))==2*s
            for v in range(45):
                Z=mat(s,s)
                C=np.block([[O,I],[D,Z]])
                assert rank(C)==s+r
                assert rank(np.block([[C*0,C],[-C.T,C*0]]))==2*(s+r)
                total+=1
    # Replacing the full upper-right block by a singular one can make Z matter.
    assert rank(np.array([[0,0],[0,1]]))!=rank(np.zeros((2,2),dtype=int))
    print('rank profiles',total,'and one missing-pivot negative control')
def test_ring():
    lines=[(1,0),(0,1),(1,1),(1,2)]
    G=list(product(range(3),repeat=2))
    I=eye(9)
    def perm(g):
        return I[[G.index(tuple((a+b)%3 for a,b in zip(h,g))) for h in G]]
    t=[perm(g)-I for g in lines]
    N=[I+perm(g)+perm(g)@perm(g) for g in lines]
    assert not np.any(t[0]@t[1]@t[2]@t[3])
    for i in range(4):
        # in C3: product of three factors divided by 3 is t times a unit.
        F=[a for j,a in enumerate(t) if j!=i]
        q=F[0]@F[1]@F[2]
        g=perm(lines[(i+1)%4])
        assert any(np.array_equal(q,sign*(g-I)@N[i]@np.linalg.matrix_power(g,h))
                   for sign in [-1,1] for h in range(3))
    for b in [2,3,4]:
        d=2*b
        B=mat(d,d)
        # Mod-nine dual of a square group-ring presentation, in line order.
        op=np.kron(-3*B,I)
        for i in range(d):op[9*i:9*i+9,9*i:9*i+9]+=t[i//2]
        for z in eye(d):
            W=(B@z)%3
            # r_i(x+c_i)-r_i(x)=W_i. Distinct choices differ by own-invariant functions.
            x=np.concatenate([[z[i]+3*W[i]*(h[0] if lines[i//2][0] else h[1]) for h in G] for i in range(d)])
            assert not np.any(op@x%9)
            for j in range(b):
                for i in range(d):
                    own=i//2
                    y=x[9*i:9*i+9]
                    assert not np.any(t[j]@y%3)
                    u=t[j]@y//3
                    if j==own: assert same(u,W[i])
                    else:
                        assert same(t[own]@u,0) and same(N[j]@u,0)
                        assert rank(np.column_stack((t[j]@N[own],u)))==rank(t[j]@N[own])
    print('four norm-product identities and intrinsic maps on 2, 3, 4 lines')
def test_skew():
    count=0
    for m in range(1,9):
        A=tridiag(m)
        assert rank(np.vstack([eye(m)[0]@np.linalg.matrix_power(A,i) for i in range(m)]))==m
        for r in range(1,m):
            for _ in range(8):
                g=GL(m)
                L=g[:,:r]
                proj=inv(g)[r:,:]
                a=r-rank(L.T@L)
                images=[]
                for j in range(m):
                    for h in range(j):
                        y=np.outer(proj[:,j],L[h])
                        y-=np.outer(proj[:,h],L[j])
                        images.append(y.flatten())
                assert rank(np.array(images))==r*(m-r)-a*(a+1)//2
                count+=1
    print('skew compression checks',count)
def test_blocks():
    # Nonzero Q is possible. In this example Q is invertible, and (15) must hold.
    for m in range(1,7):
        I=eye(m)
        O=0*I
        J=np.block([[O,I],[I,O]])
        a=GL(m)
        c=GL(m)
        block=np.block([[O,a],[c.T,O]])
        target=np.block([[O,c.T],[a,O]])
        assert same(J@block,target@J)
        # On a single vertex all four change blocks must be used.
        z=tridiag(m)
        B=np.block([[O,I],[I,z]])
        U=np.block([[I,I],[I,I+z]])
        assert same(U@B,B@U)
        # Arbitrary conjugating upper-right blocks. Set the two upper equations exact.
        Q,Qj=GL(m),GL(m)
        W,Wj=GL(m),GL(m)
        Zj=skew(m)
        Zij=c.T@(Wj+Zj)-W@a
        prime=Q@c.T@inv(Qj)
        assert same(Q@W@a+Q@Zij,prime@Qj@(Wj+Zj))
    # A wrong Q equation from pairing an arrow with its reverse.
    a=np.array([[1,1],[0,1]])
    assert rank(eye(2)-a.T@a)==2
    # X12=I,X21=a,B'12=I,B'21=a^t, Q1=I,Q2=a^t solves upper-left equations.
    Q1=eye(2)
    Q2=a.T
    assert same(Q1@a.T,Q2) and same(Q2,a.T@Q1)
    print('transpose and elimination checks, high-Q and false elimination controls')
if __name__=='__main__':
    test_profiles()
    test_ring()
    test_skew()
    test_blocks()
    print('PASS')
