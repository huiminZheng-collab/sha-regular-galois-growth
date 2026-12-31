"""Finite comparisons, local symbol tests and trace checks."""
from pathlib import Path
from itertools import product
import subprocess, sys, math, re
import numpy as np
base = Path(__file__).resolve().parent
rng = np.random.default_rng(22031)

def rank(A):
    A = np.array(A, dtype=np.int64) % 3
    r = 0
    for j in range(A.shape[1]):
        nz = np.flatnonzero(A[r:,j])
        if not len(nz):
            continue
        row = nz[0]+r
        A[[r,row]] = A[[row,r]]
        A[r] = A[r]*A[r,j] % 3
        A[r+1:] = (A[r+1:] - A[r+1:,j,None]*A[r]) % 3
        r += 1
    return r

def centraldim(*Ms):
    s = len(Ms[0])
    eye = np.eye(s,dtype=int)
    return s*s-rank(np.vstack([np.kron(M,eye)-np.kron(eye,M.T) for M in Ms]))

def end(a,h):
    m = 2*a+h
    I = np.eye(m,dtype=int)
    J = np.diag(np.ones(a-1,dtype=int),1)
    D1 = 0*I
    D1[:a,-a:] = np.eye(a,dtype=int)
    D1[a:a+h,a:a+h] = np.roll(np.eye(h,dtype=int),1,axis=1)
    D2 = rng.integers(3,size=(m,m))
    D2[:,:a] = 0
    D2[-a:,:] = 0
    D2[:a,-a:] = J
    np.fill_diagonal(D2,0)
    assert centraldim(D1)==2*a*a+h
    z = centraldim(D1,D2)
    assert a*a+1<=z<=a*a+a+h
    def E(i,j):
        D = np.zeros_like(I)
        D[i,m-a+j]=1
        return D
    X = np.block([[0*I,I],[-I,0*I]])
    eye = np.eye(2*m,dtype=int)
    As = (-2*(eye-X)@X)%3
    A0 = np.block([[As.T,0*eye],[0*eye,As]])
    for eps in (1,-1):
        R = eps*np.block([[0*eye,eye],[eye,0*eye]])
        B = (np.eye(4*m,dtype=int)+np.block([[X,0*eye],[0*eye,X.T]]))@R
        Y = -np.block([[X.T,0*eye],[0*eye,X]])
        assert not ((B.T@A0-R.T@Y)%3).any()
        Z1, Z2, coords = [],[],[]
        for i,j in product(range(a),repeat=2):
            e = E(i,j)
            for D in (D1,D2):
                assert not ((D@e)%3).any() and not ((e@D)%3).any()
            p = np.block([[e,0*e],[0*e,e]])*2
            u = eps*np.block([[e,0*e],[0*e,-e]])*2
            W = np.block([[p,u],[u,p]])
            assert not ((B@W-W@B)%3).any()
            b = np.block([[0*e,e],[0*e,0*e]])
            Z1.append(W.flatten())
            Z2.append((np.block([[0*eye,-2*b],[b.T,0*eye]])@A0@R).flatten() %3)
            coords.append((As@p).T.flatten())
        T = np.array(Z1) @ np.array(Z2).T % 3
        assert np.array_equal(T,(eps*np.eye(a*a,dtype=int))%3)
        assert not ((np.array(coords)@np.array([np.block([[0*I,E(i,j)],[0*I,0*I]]).flatten()
                         for i,j in product(range(a),repeat=2)]).T)%3).any()
    print(f"a={a} h={h} commutant={z} allowed=[{a*a},{a*a+a+h}] tag_rank={a*a} wrong_2P=0")

def collisions():
    # Exact enumeration of a tiny rank partition and a worst possible moving error
    allm = np.array(list(product(range(3),repeat=4)),dtype=int)
    ranks = np.bincount([rank(x.reshape(2,2)) for x in allm])
    assert tuple(ranks)==(1,32,48)
    for dim in range(5):
        # Start with a uniform label. Subtracting its projection saturates the one-loss bound.
        Y = allm.copy()
        Y[:,:dim]=0
        counts = np.unique(Y,axis=0,return_counts=True)[1]
        assert counts@counts==81*3**dim
    print("matrix ranks at size 2:",ranks.tolist(),"sharp collision costs:", [3**d for d in range(5)])
    for length in (400,500):
        gap = 108+(length+1)*math.log(54)-math.lgamma(length+2)
        assert math.exp(gap)/(1-54**2/((length+2)*(length+3))) < .5
        level = 2*length+6
        print("balanced length",length,"summed exponent",round(.5+2*level/4000-1,3))

def replay():
    def out(command, **kwargs):
        return subprocess.run([sys.executable,'-B',command],capture_output=True,
                    encoding='utf-8',cwd=base,check=True,**kwargs).stdout.strip()
    assert out('symbol.py') == (base/'symbol.out').read_text(encoding='utf-8-sig').strip()
    rows = out('trace.py')
    print(rows)
    assert rows == (base/'trace.out').read_text(encoding='utf-8-sig').strip()
    print("symbol and trace records agree")

if __name__=='__main__':
    for a,h in [(1,0),(1,2),(2,0),(2,2),(3,3),(3,4),(4,0),(5,5),(6,3)]:
        end(a,h)
    collisions()
    replay()
