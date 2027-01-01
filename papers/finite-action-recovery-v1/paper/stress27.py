"""Adversarial mixed-order checks of the simultaneous quotient lemma.
Run with python -I -B stress27.py.  NumPy is the only dependency.
The oblique subspaces here are not limited to the coordinate marker example.
"""
import numpy as np

assert __debug__
rng = np.random.default_rng(393827)


def rand(n, d):
    return rng.integers(0, 3, (n, d), dtype=np.int64)


def eye(n):
    return np.eye(n, dtype=np.int64)


def solve(a, b):
    """One F3 solution for every column of b, or None."""
    x = np.hstack([a, b]) % 3
    piv = []
    m = a.shape[1]
    for j in range(m):
        h = len(piv)
        nz = np.flatnonzero(x[h:, j])
        if not len(nz):
            continue
        i = h + nz[0]
        x[[i, h]] = x[[h, i]]
        x[h] = x[h] * x[h, j] % 3
        y = x[:, j].copy()
        y[h] = 0
        x = (x - y[:, None] * x[h]) % 3
        piv.append(j)
    if x[len(piv):, m:].any():
        return None
    res = np.zeros((m, b.shape[1]), dtype=np.int64)
    res[piv] = x[:len(piv), m:]
    assert not ((a @ res - b) % 3).any()
    return res


def full(n, d):
    while True:
        a = rand(n, d)
        if solve(a.T, eye(d)) is not None:
            return a


def diag(a, b):
    return np.block([[a, np.zeros((a.shape[0], b.shape[1]), dtype=np.int64)],
                     [np.zeros((b.shape[0], a.shape[1]), dtype=np.int64), b]])


def run(m, width, config):
    d = 4*m
    ln = 2*m
    R = np.diag(np.repeat([1, -1, -1, 1], m))
    O = np.roll(eye(d), ln, axis=0)
    B = R+O
    Phi = -B@O
    Psi = solve(Phi, eye(d))
    idx = np.arange(d)
    block = idx//m
    within = block[:, None] == block
    same = (idx[:, None]//ln == idx//ln)
    flip = same & ~within
    signs = np.diag(R)
    diff = signs[:, None]-signs
    PP = diag(full(m, m), full(m, m))
    P = diag(PP, PP)
    Pinv = solve(P, eye(d))
    if config == "oblique":
        K = full(d, width)
    elif config == "one-line":
        K = np.vstack([full(ln, width), np.zeros((ln, width), dtype=np.int64)])
    elif config == "coincident":
        part = full(m, width)
        K = np.vstack([part, 2*part, part, 2*part]) % 3
    H = K @ rand(width, d) % 3
    Lt = rand(d, d)*within
    Delta = H*within
    Ls = Pinv @ (Lt @ P - Delta) % 3
    Ct = rand(d, d) if (width+m) % 2 else np.zeros((d, d), dtype=np.int64)
    Cs = Pinv @ Ct @ P % 3
    assert not (((Lt@P-P@Ls-Delta) % 3).any() or ((Ct@P-P@Cs) % 3).any())
    A = diff*H*flip % 3
    V = (H*~same + A@O) % 3
    F = (Psi@(B@O@A-V@B) + Lt@A-A@Ls) % 3
    Y = np.zeros_like(F)
    V0 = np.zeros_like(F)
    for pos in [0, 1]:
        i = slice(pos*m, pos*m+m)
        j = slice(ln+pos*m, ln+pos*m+m)
        D = solve(np.hstack([K[i], -K[j]]), F[i,i]-F[j,j])
        assert D is not None
        Y[:ln, i] = K[:ln] @ D[:width] % 3
        Y[ln:, j] = K[ln:] @ D[width:] % 3
        assert not ((F[i,i]-Y[i,i]-F[j,j]+Y[j,j]) % 3).any()
        V0[i,i] = -2 * R[i,i] @ (F[i,i]-Y[i,i]) % 3
    f = (F-Y+Psi@(B@V0-V0@B))%3
    D0 = -diff*f*flip % 3
    J0 = -(f+R@D0-D0@B) % 3
    assert not (J0*same).any()
    mods = np.repeat([27, 9, 3], d)[:, None]
    E, W, Z = np.split(eye(3*d), 3, axis=1)
    Z = (Z+3*E@Phi) % mods

    def model(L,C):
        own = [3*E@B+3*W@L+9*E@C, 3*W@R+9*E@(B@O+Phi@L), 9*E@Phi@R]
        other = [W, Z, -3*W-9*E@Phi]
        for i in [0,1]:
            mat = [np.where((idx//ln==i),o,u) for o,u in zip(own,other)]
            mat[2] -= 3*mat[0]@Phi
            g = (eye(3*d)+np.hstack(mat)) % mods
            assert not ((g*mods.T) % mods).any()
            assert not ((g@g@g-eye(3*d)) % mods).any()
            yield g

    S = tuple(model(Ls, Cs))
    T = tuple(model(Lt, Ct))
    for x,y in (S,T):
        assert not ((x@y-y@x)%mods).any()
    parts = diag(K[:ln], K[ln:])
    stable = np.hstack([3*W@K, 9*E@Phi@parts]) % mods

    def in_closure(x):
        if (x[:d]%9).any() or (x[d:2*d]%3).any() or (x[2*d:]%3).any():
            return False
        return solve(K,x[d:2*d]//3) is not None and solve(Phi@parts,x[:d]//9) is not None

    assert all(in_closure(g@stable) for g in T)
    # Test every column, on the independent additive generators.
    def check(v):
        def other(a):
            return np.hstack([(T[1-i]-eye(3*d))@col for i,col in enumerate(np.hsplit(a,2))])%mods
        w = other(v)
        lift = np.hstack([v,w,other(w)-3*v@Phi])%mods
        assert not ((lift*mods.T)%mods).any()
        assert solve(lift,eye(3*d)) is not None
        return all(in_closure(g@lift-lift@h) for g,h in zip(T,S))

    raw = (E@P+W@A+3*E@V)%mods
    corrected = (raw+3*E@V0+Z@D0+3*W@J0)%mods
    assert check(corrected)
    return int(not check(raw)), int(Ct.any())


for c in ["oblique","coincident","one-line"]:
    tests = [run(m,w,c) for m in range(2,7) for w in range(1,m) for _ in range(5)]
    raw,nonzero = np.asarray(tests).sum(axis=0)
    assert raw > 0
    print(c, "corrected", len(tests), "raw failures", int(raw), "nonzero C", int(nonzero))
print("Every corrected map intertwines both actions modulo the stable closure.")
