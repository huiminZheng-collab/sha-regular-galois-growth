"""Joint annihilators on a non-invariant test plane. No arithmetic oracle."""
import itertools as it
import numpy as np
def vectors(n):
    return np.array(list(it.product(range(3), repeat=n)),dtype=np.int64)
def rank(M):
    M=M.copy()%3
    r=0
    for row in M.T:
        col=np.flatnonzero(row[r:])
        if len(col)==0:
            continue
        j=r+col[0]
        M[[r,j]]=M[[j,r]]
        M[r]=M[r]*row[r]%3
        M[r+1:]=(M[r+1:]-row[r+1:,None]*M[r])%3
        r+=1
    return r
# Six-coordinate tests on two lines. The second mixes the coordinates of the first.
v=vectors(6)
rays=[r for r in vectors(3) if any(r) and r[np.flatnonzero(r)[0]]==1]
w=np.array([[[a,b,c],[d,e,f],[e,f,a]] for a,b,c,d,e,f in np.eye(6,dtype=int)])
z=np.transpose(w,(0,2,1))[:,[1,2,0],:] + w[:,[2,0,1],[0,1,2]][:,:,None]
assert rank(w.reshape(6,-1))==6
sizes={}
for d,e in it.product(rays, repeat=2):
    A=np.concatenate([w@d,z@e],axis=1)%3
    valid=v[((v@A)%3==0).all(axis=1)]
    # Directly enumerate annihilators of the surviving tests.
    direct=v[((v@valid.T)%3==0).all(axis=1)]
    # Allow arbitrary rank-one row errors with either given covector.
    predicted=np.unique(v@A.T%3,axis=0)
    assert np.array_equal(direct,predicted)
    assert len(direct)*len(valid)==3**6
    sizes[len(valid)]=sizes.get(len(valid),0)+1
print("two common row domains:",sum(sizes.values()),"survivor histogram:",sorted(sizes.items()))
# A *single* common row deletion allows any matrix of rank at most one.
# Independent row deletions allow all matrices. Arbitrary dual-uncorrected
# basis changes already produce as many linear forms as the order of GL.
mats=vectors(9).reshape(-1,3,3)
ranks=np.bincount([rank(M) for M in mats])
assert tuple(ranks)==(1,338,8112,11232)
print("size 3 common deletion",sum(ranks[:2]),"separate",len(mats),"uncorrected changes",ranks[-1])
# Integral lifts must preserve the chosen projection.
for m in [2,5,8,11,14,17]:
    I=np.eye(m,dtype=int)
    J=np.ones((m,m),dtype=int)
    P=(I+J)%3
    assert not ((P@P-P)%3).any()
    carry=((2*P)%3-2*I-2*J)//3
    assert rank(carry)==m
    lift=I-pow(m,-1,9)*J
    assert not ((lift@lift-lift)%9).any()
    assert rank((2*lift-2*I-2*J)//3)<=1
print("carry ranks checked for six sizes, up to 17")
for lam,b in [(1.5,4),(3,10)]:
    import math
    tail=math.exp(1.01*lam)*lam**(b+1)/math.factorial(b+1)/(1-lam**2/((b+2)*(b+3)))
    assert tail<(.32 if b==4 else .11)
    print("relative sieve deficiency upper bound",format(tail,".8f"))
from fractions import Fraction as F
d1,d2=F(20,281),F(10,521)
assert 14*d1-1==-F(1,281) and 26*d2-F(1,2)==-F(1,1042)
print("sieve margins",1-14*d1,F(1,2)-26*d2,"extra factors",1+int(F(7,2)/d2)+int(2/d1))
