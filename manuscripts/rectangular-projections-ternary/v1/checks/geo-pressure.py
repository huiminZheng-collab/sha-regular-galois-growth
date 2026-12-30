"""Independent finite checks for the diameter argument, pure Python 3."""
from itertools import product, combinations_with_replacement
from random import Random

def rank(rows):
    pivots = {}
    for row in rows:
        v = list(row)
        for i in range(len(v)):
            a = v[i] % 3
            if a == 0:
                continue
            if i not in pivots:
                pivots[i] = [(a*z)%3 for z in v]
                break
            w = pivots[i]
            for j in range(i, len(v)):
                v[j] -= a*w[j]
    return len(pivots)

def zeros(a,b):
    return [[0]*b for _ in range(a)]

def eye(n):
    return [[int(i==j) for i in range(n)] for j in range(n)]

def omega(x,y):
    m = len(x)//2
    return sum(x[i]*y[m+i]-y[i]*x[m+i] for i in range(m)) % 3

def isotropic(rows):
    return all(not omega(x,y) for i,x in enumerate(rows) for y in rows[:i])

def distance(L,R):
    return rank(L+R)-len(L)

# Coordinates K, W_+, K^*, W_- of sizes 10,10,10,10.
# B and B' differ by rotating six coordinate lines. For either B, the
# section D has <b_i,d_j> equal to the Kronecker delta.
K = 10
l = 10
N = K+l
t = 4
E = eye(N*2)
def primal(i,bit):
    return E[K+i+N*bit]

def dual(i,bit):
    return [(1-2*bit)*a for a in E[K+i+N*(1-bit)]]

def baseline(bit):
    return E[:K]+[primal(i,bit) for i in range(l)]

def lift(bits,P,U):
    L = list(E[t:K])
    for i in range(l):
        row = list(primal(i,bits[i]))
        for j in range(t):
            row[j] = -P[i][j]
        L.append(row)
    for j in range(t):
        row = list(E[N+j])
        row[:t] = U[j]
        for i in range(l):
            col = dual(i,bits[i])
            for a in range(N*2):
                row[a] += P[i][j]*col[a]
        L.append(row)
    assert len(L)==N and rank(L)==N and isotropic(L)
    return L

def graph_basis(P,same):
    return [eye(t)[i]+[P[j][i] for j in same] for i in range(t)]

def chart_reading(X,D):
    # V is spanned by (D,I), and the other coordinate is the original
    # horizontal Lagrangian. Project to the even vs odd coordinates.
    rows = []
    for a in X:
        x = [(a[i]-sum(a[N+k]*D[k][i] for k in range(N)))%3 for i in range(N)]
        rows.append(x+a[N:])
    for i in range(N):
        j = next(j for j in range(i,N) if rows[j][i]%3)
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [(rows[i][i]*u)%3 for u in rows[i]]
        for j in range(N):
            if i!=j:
                rows[j] = [(v-rows[j][i]*u)%3 for u,v in zip(rows[i],rows[j])]
    S = [r[N:] for r in rows]
    assert all(S[i][j]==S[j][i] for i in range(N) for j in range(N))
    return tuple(z for row in S[::2] for z in row[1::2])

def rank_test():
    bits = [0]*5+[1]*5
    flip = [0,1,2,5,6,7]
    same = [i for i in range(l) if i not in flip]
    other = [b^int(i in flip) for i,b in enumerate(bits)]
    P = zeros(l,t)
    P[0][1] = P[1][0] = P[5][2] = 1
    P[6][1] = P[7][3] = 2
    P[3][1] = 2
    Ts = [zeros(l,t),zeros(l,t)]
    Ts[0][0][1] = Ts[0][1][1] = 1
    Ts[1][5][1] = 1
    for R in Ts:
        for i in same:
            R[i] = list(P[i])
    Ts[0][3][2] = Ts[0][4][3] = 1
    Ts[1][3][0] = 1
    Ts[1][4][3] = 2
    Hs = [[0,1],[1,2]]
    witnesses = []
    for T,H in zip(Ts,Hs):
        U = zeros(t,t)
        for x in H:
            for y in H:
                U[x][y] = sum((1-2*bits[i])*(P[i][x]*T[i][y]+T[i][x]*P[i][y])
                              for i in flip) % 3
        witnesses.append((lift(other,T,U),U))
        assert distance(graph_basis(P,same),graph_basis(T,same)) == 2
    assert distance(*(graph_basis(T,same) for T in Ts)) == 2
    endpoints = [baseline(0),baseline(1)]
    fixed = endpoints + [w[0] for w in witnesses]
    assert all(distance(X,Y)<=10 for X in fixed for Y in fixed)
    accepted, naive = [], []
    positions = list(combinations_with_replacement(range(3),2))
    for a in product(range(3), repeat=6):
        U = zeros(t,t)
        for (i,j),z in zip(positions,a):
            U[i][j] = U[j][i] = z
        L = lift(bits,P,U)
        if all(U[i][j]==R[i][j] for (_,R),H in zip(witnesses,Hs) for i in H for j in H):
            naive.append(a)
        # Independent test by direct intersections, without the formula for gamma.
        ds = [distance(L,X) for X in fixed]
        assert ds[:2]==[9,9]
        if all(d<=10 for d in ds):
            assert ds[2:]==[10,10]
            accepted.append((a,L))
    assert len(accepted)==3 and not naive
    assert {a for a,L in accepted} == {(0,0,i,0,0,0) for i in range(3)}
    # Balance the two fibres in the same integer size class without
    # affecting either quotient graph or the two prescribed restrictions.
    Uextra = [r[:] for r in witnesses[0][1]]
    Uextra[3][3] = 1
    extra = lift(other,Ts[0],Uextra)
    family = fixed + [L for a,L in accepted] + [extra]
    assert max(distance(X,Y) for X in family for Y in family)==10
    # A common graph chart certifies these are not incompatible abstract points.
    rng = Random(1234567)
    for attempt in range(1,3001):
        D = zeros(N,N)
        for i,j in combinations_with_replacement(range(N),2):
            D[i][j] = D[j][i] = rng.randrange(3)
        C = [v+w for v,w in zip(D, eye(N))]
        if all(rank(X+C)==2*N for X in family):
            assert isotropic(C)
            break
    else:
        raise AssertionError("no common graph chart was found")
    print('Sp(40,3), r=5, t=4, beta=6, e=2, q=2, d=1 (ordinary dimensions)')
    print('accepted among 729 corners by direct distances:',[a for a,L in accepted])
    print('without section correction:',len(naive))
    print('common chart found on trial',attempt)
    assert len({chart_reading(X,D) for X in family})==len(family)
    print('distinct single-window readings:',len(family))

def rounding_test():
    count = 0
    # All partial-graph integral parameters for 1 <= 2r <= 60, y <= 1/2.
    for m in range(1,61):
        for t0 in range((m+3)//4,m//2+1):
            for ell in range(t0,m-t0+1):
                p = m-ell
                twice_d = p-t0
                w = max(0,p-(twice_d+1)//2-1)
                for rank_g in range(twice_d+1):
                    h = max(0,rank_g//2-1)
                    assert h<=w<=p-rank_g+h
                    lower = h*(h-1)//2 + w*(p-rank_g+h-w)
                    # A check on the unnormalised linear loss in the count of cuts.
                    assert 8*lower>=twice_d**2-16*m
                    count += 1
    print('admissible integer cut tuples checked:',count)

if __name__ == '__main__':
    rank_test()
    rounding_test()
