"""Direct small symplectic test of the joint-center restriction in Section 5.
No elliptic curve is used. The code computes actual subspace intersections.
"""
import numpy as np
from itertools import product
if not __debug__:raise RuntimeError("enable assertions")
rng=np.random.default_rng(170201)
def mat(a,b):return rng.integers(3,size=(a,b))
def I(n):return np.eye(n,dtype=int)
def z(a,b):return np.zeros((a,b),dtype=int)
def sym(n):
    A=mat(n,n)
    return (A+A.T)%3
def rk(A):
    X=A.copy()%3
    h=0
    for j in range(X.shape[1]):
        ix=np.flatnonzero(X[h:,j])
        if len(ix)==0:continue
        i=h+ix[0]
        X[[i,h]]=X[[h,i]]
        X[h]=X[h]*X[h,j]%3
        col=X[:,j].copy()
        col[h]=0
        X=(X-np.outer(col,X[h]))%3
        h+=1
    return h
def distance(L,M):
    return rk(np.hstack([L,M]))-L.shape[1]
k=6
J=np.block([[z(k,k),I(k)],[-I(k),z(k,k)]])
Om=np.block([[z(k,k),z(k,2*k),I(k)],[z(2*k,k),J,z(2*k,k)],
             [-I(k),z(k,2*k),z(k,k)]])
B=I(12)[:,:6]
Bp=I(12)[:,[6,7,8,9,4,5]]
Q=I(k)[:,:3]
assert distance(B,Bp)==4
def lag(R,A,S):
    # R is L reduced by K. A is the chosen isotropic W lift of Q.
    assert not (A.T@J@A%3).any()
    L=np.block([[I(k)[:,3:],Q@A.T@J@R,Q@S],
                [z(2*k,3),R,A],[z(k,3),z(k,k),Q]])%3
    assert rk(L)==12 and not (L.T@Om@L%3).any()
    return L
def allS():
    for t in product(range(3),repeat=6):
        S=z(3,3)
        S[np.triu_indices(3)]=t
        yield (S+np.triu(S,1).T)%3
def anchor(R):
    return np.block([[I(k),z(k,k)],[z(2*k,k),R],[z(k,k),z(k,k)]])
L0=anchor(I(12)[:,[0,1,4,8,9,11]])
L1=anchor(I(12)[:,[6,7,10,2,3,5]])
assert distance(L0,L1)==6
def check():
    F=mat(6,3)
    A=np.vstack((z(6,3),F))
    S0=sym(3)
    L=lag(B,A,S0)
    assert distance(L0,L)==distance(L1,L)==6
    witnesses=[]
    for j,i in enumerate((2,1)):
        H=I(3)[:,[a for a in range(3) if a!=i]]
        G=mat(4,3)
        Y=F[4:].copy()
        Y[j,i]=(Y[j,i]+1)%3
        Ap=np.vstack([G,z(6,3),Y])
        M=F[:4].T@G
        # The first lift is vF and adds uG, so A^t J(uG) = -F^t G.
        # The second starts at uG and adds vF, giving +G^t F.
        pred=(-M-M.T)%3
        Sp=(S0+pred)%3
        Lp=lag(Bp,Ap,Sp)
        assert distance(Lp,L)==6 and distance(L0,Lp)==distance(L1,Lp)==6
        graph=np.vstack([Q,Y])
        witnesses.append((Lp,H,pred,Sp,graph))
    a,b=witnesses
    assert distance(a[0],b[0])<=6 and distance(a[4],b[4])==2
    assert distance(a[1],b[1])==1
    match=naive=wrong=0
    for S in allS():
        X=lag(B,A,S)
        actual=all(distance(X,T[0])<=6 for T in witnesses)
        compatible=all(not (H.T@(S+P-Sp)@H%3).any() for _,H,P,Sp,_ in witnesses)
        assert actual==compatible
        match+=actual
        raw=all(not (H.T@(S-Sp)@H%3).any() for _,H,P,Sp,_ in witnesses)
        naive+=raw!=actual
        flipped=all(not (H.T@(S-P-Sp)@H%3).any() for _,H,P,Sp,_ in witnesses)
        wrong+=flipped!=actual
    assert match==3
    return naive,wrong
if __name__=="__main__":
    vals=[check() for _ in range(3)]
    assert all(sum(t)>0 for t in zip(*vals))
    print("two lifts: 3 x 729 symmetric completions, 3 legal per trial")
    print("disagreements (omitted correction, wrong sign):",vals)
    print("opposite graph distance=2, compatible-plane distance=1")
