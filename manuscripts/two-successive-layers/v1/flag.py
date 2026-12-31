"""Independent small Burnside and flag-orbit checks for Appendix F. Python 3."""
from itertools import product
from functools import lru_cache
from math import prod

if not __debug__:
    raise SystemExit("Run with assertions on.")


@lru_cache(None)
def matrices(n, m):
    return tuple(tuple(tuple(x[i*m:(i+1)*m]) for i in range(n))
                 for x in product(range(3), repeat=n*m))


def rank(a):
    t = [list(row) for row in a]
    n = len(t)
    i = 0
    for j in range(len(t[0])):
        pivot = next((k for k in range(i, n) if t[k][j]), None)
        if pivot is None:
            continue
        t[i], t[pivot] = t[pivot], t[i]
        for k in range(i+1, n):
            c = t[k][j]*t[i][j]
            t[k] = [(x-c*y)%3 for x,y in zip(t[k], t[i])]
        i += 1
    return i


@lru_cache(None)
def gl(n):
    return tuple(a for a in matrices(n,n) if rank(a) == n)


@lru_cache(None)
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c))%3 for c in zip(*b)) for r in a)


def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))


@lru_cache(None)
def inv(a):
    return next(b for b in gl(len(a)) if mul(a,b)==eye(len(a)))


def power3(k):
    n=0
    while 3**n < k:
        n += 1
    assert 3**n == k
    return n


@lru_cache(None)
def hom(s,t):
    return power3(sum(mul(a,s)==mul(t,a) for a in matrices(len(t),len(s))))


def run(p,q,h):
    u, v, m = h+q,p+h,p+q+h
    c = tuple(tuple(int(i<h and i+p==j) for j in range(v)) for i in range(u))
    assert rank(c)==h
    free_c = [b for b in matrices(u,v) if rank(b)==h]
    A = matrices(v,u)
    assert len(free_c) == (prod((3**u-3**i)*(3**v-3**i) for i in range(h))
                           // prod(3**h-3**i for i in range(h)))
    triple, double = 0, 0
    stabilizer = []
    lifts = []
    for s,t in product(gl(u),gl(v)):
        d = hom(s,t)
        assert 2*d <= hom(s,s)+hom(t,t)
        fixed = 3**(2*d)
        triple += fixed*sum(mul(s,r)==mul(r,t) for r in free_c)
        if mul(s,c)!=mul(c,t):
            continue
        double += fixed
        stabilizer.append((s,t))
        # Require a common lift whose restrictions induce s and t.
        z = tuple(tuple(t[i][j] if i<v and j<v else
                        s[i-p][j-p] if i>=p and j>=p else 0
                        for j in range(m)) for i in range(m))
        assert rank(z)==m
        assert tuple(tuple(row[p:]) for row in z[p:])==s
        assert tuple(tuple(row[:v]) for row in z[:v])==t
        lifts.append(z)
    assert len(gl(u))*len(gl(v))==len(stabilizer)*len(free_c)
    assert triple==double*len(free_c)
    # No Burnside used here. Act directly on all pairs with c fixed.
    transforms = [[A.index(mul(t,mul(a,inv(s)))) for a in A] for s,t in stabilizer]
    todo = set(product(range(len(A)),repeat=2))
    classes = 0
    while todo:
        i,j = next(iter(todo))
        orbit = {(f[i],f[j]) for f in transforms}
        assert orbit <= todo
        todo -= orbit
        classes += 1
    assert double==classes*len(stabilizer)
    # Check every admissible flag map, including every corner, at m<=3.
    if m<=3:
        seen=0
        images=set()
        for z in gl(m):
            if any(z[i][j] for i in range(m) for j in range(m)
                   if (i>=p and j<p) or (i>=v and j<v)):
                continue
            seen += 1
            s = tuple(tuple(row[p:]) for row in z[p:])
            t = tuple(tuple(row[:v]) for row in z[:v])
            images.add((s,t))
        assert images==set(stabilizer)
        assert seen==3**(p*q)*len(images)
    print((p,q,h),len(free_c),len(stabilizer),classes)


if __name__=="__main__":
    print("(p,q,h) rank_h_count stabilizer_size flag_pair_orbits")
    for triple in [(1,1,0),(1,2,0),(2,1,0),(1,1,1),(2,2,0)]:
        run(*triple)
    # With only the scalar 2x2 test direction, arbitrary identical end
    # matrices intertwine this direction. The full plane forces scalars.
    bad=((0,1),(0,0))
    assert mul(bad,eye(2))==mul(eye(2),bad) and hom(bad,bad)==2
    print("negative control: shift commutes with the identity only test,",
          "commuting dimension",hom(bad,bad),"of 4")
