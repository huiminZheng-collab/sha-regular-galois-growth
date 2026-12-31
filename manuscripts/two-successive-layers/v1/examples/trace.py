# Matrix columns are the images of generators in the additive (e,w,q) basis.
import numpy as np
rng = np.random.default_rng(221421)
I = lambda d: np.eye(d, dtype=np.int64)
zero = lambda d: 0*I(d)
side = lambda a,b: np.block([[a,0*a],[0*b,b]])
N = lambda a: np.block([[0*a,a],[0*a,0*a]])
def run(r,sgn):
    m,d = 2*r,8*r
    i = I(d)
    labels = np.tile(np.repeat([0,1],m),2)
    diag = lambda a: a*(labels[:,None]==labels)
    off = lambda a: a-diag(a)
    X = np.block([[zero(m),I(m)],[-I(m),zero(m)]])
    H = -side(X.T,X)               # J^{-1}
    J = -H
    A0 = (-14*(J+i))%27
    R = sgn*np.kron([[0,1],[1,0]],I(d//2))
    B = (i-H.T)@R
    O,phi = B-R,(J-i).T
    rand = lambda: rng.integers(0,3,(d,d))
    D = side(N(I(r)),N(np.diag(np.ones(r-1,dtype=np.int64),1)))
    D = side(D,D)
    Rch = R*(1-2*labels)
    L0 = (2*((i+Rch)@D+(i-Rch)@D.T))%3
    E = diag(rand())
    L = (L0+2*(E-R@E@R))%3
    C = rand()
    e,w,q = np.hsplit(I(3*d),3)
    z = q+3*e@phi
    mod = np.repeat([27,9,3],d)[:,None]
    def Dact(a):
        pick = lambda t,u: np.where(labels==a,t,u)
        de = pick(3*e@B+3*w@L+9*e@C,w)
        dw = pick(3*w@R+9*e@(B@O+phi@L),z)
        dz = pick(9*e@phi@R,-3*w-9*e@phi)
        return np.hstack([de,dw,dz-3*de@phi])%mod
    g,h = Dact(0),Dact(1)
    assert not ((g@h-h@g)%mod).any()
    for a in (g,h):
        assert not ((a*mod.T)%mod).any()
        assert not ((a@a@a+3*a@a+3*a)%mod).any()
    def T(a): return np.where(labels==0,g@a,h@a)
    def U(a): return np.where(labels==1,g@a,h@a)
    D0 = (2*R@(L0-L))%3
    v = e+w@D0+3*e@D0@O
    C0 = C+B@O@D0-D0@O@B+phi@(L@D0-D0@L0)
    assert not ((T(v)-3*v@B-3*U(v)@L0-9*v@C0)%mod).any()
    # Each column of b is a character with values in 27ths.
    t = (A0+3*rand())%9
    b = np.vstack([t,zero(d),3*i-3*phi.T@t])%27
    assert not ((b*mod)%27).any()
    a = np.where(labels==0,g.T@b,h.T@b)
    norm = lambda g: (3*I(3*d)+3*g+g@g).T@b
    c = np.where(labels==1,norm(g),norm(h))-3*b@J
    assert not (a%9).any() and not (c%9).any()
    Z,P = diag(a[:d]//9),off(c[:d]//9)
    bad_drop, bad_raw = 0,0
    for mat in I(r*r).reshape(-1,r,r):
        M = side(N(mat),N(mat))
        W = 2*(i+Rch)@side(M,M)
        assert not ((W@B-B@W)%3).any()
        assert not ((W@L0-L0@W)%3).any()
        bad_raw += int(((W@L-L@W)%3).any())
        val = lambda u: int((W*u).sum()%3)
        assert val(Z@R.T+P@H-C.T@A0@R.T)==0
        bad_drop += int(val(P@H)!=0)
        K = rand()
        assert val(diag(B.T@K)@R.T+(off(K)-diag(K)@J)@H)==0
    print(r,sgn,bad_raw,bad_drop)
for r in (1,2,3,5):
    for eps in (-1,1): run(r,eps)
