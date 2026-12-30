"""A direct incidence check in a six-dimensional symplectic space over F_3.
Standard Python. Coordinates are (K, W, K*), each of size 2.
The input spaces are constructed without the lift formulas.
"""
from itertools import product, combinations_with_replacement
from collections import Counter
if not __debug__:
    raise RuntimeError("enable assertions")
def mul(a, v):
    return tuple(a*i % 3 for i in v)
def add(v, u):
    return tuple((i+j)%3 for i,j in zip(v,u))
def sp(a,b):
    return (a[0]*b[4]+a[1]*b[5]+a[2]*b[3]
            -a[4]*b[0]-a[5]*b[1]-a[3]*b[2]) % 3
def lg(n):
    return {1:0,3:1,9:2,27:3}[n]
def spaces():
    # All reduced row echelon matrices of rank three, with no choices of charts.
    rows = []
    for p in range(6):
        rows.append([(0,)*p+(1,)+r for r in product(range(3), repeat=5-p)])
    for i in range(4):
        for j in range(i+1,5):
            for k in range(j+1,6):
                for a in rows[i]:
                    if a[j] or a[k]: continue
                    for b in rows[j]:
                        if b[k] or sp(a,b): continue
                        for c in rows[k]:
                            if sp(a,c) or sp(b,c): continue
                            A,B,C = [[mul(t,v) for t in range(3)] for v in (a,b,c)]
                            yield frozenset(add(add(u,v),w) for u in A for v in B for w in C)
def encode(L):
    lookup = {}
    for x in sorted(L):
        lookup.setdefault(x[4:],{}).setdefault(x[2:4],x[:2])
    return L,lookup,lookup.keys(),lookup[(0,0)].keys()
def check():
    groups = [[],[],[]]
    for L in spaces():
        item = encode(L)
        assert len(item[-1])==3
        groups[lg(len(item[2]))].append(item)
    assert [len(c) for c in groups] == [4,144,972]
    hist = Counter()
    for t,group in enumerate(groups):
        for (L,f,Q,B),(R,g,U,C) in combinations_with_replacement(group,2):
            J = Q & U
            common = {u:f[u].keys() & g[u].keys() for u in J}
            J0 = [u for u in J if common[u]]
            # K differences at the same W coordinate, evaluated on J0.
            def diff(u):
                z = min(common[u])
                a,b = f[u][z]
                c,d = g[u][z]
                return a-c,b-d
            rad = 0
            for u in J0:
                a,b = diff(u)
                if all((a*v+b*w)%3 == 0 for v,w in J0):
                    rad += 1
            j, h = lg(len(J)), lg(len(J0))
            beta, loss, rank = int(B != C), j-h, h-lg(rad)
            predicted = beta + 2*(t-j) + 2*loss + rank
            actual = 3 - lg(len(L & R))
            assert predicted == actual
            hist[t,loss,rank] += 1
    assert sum(hist.values()) == sum(len(c)*(len(c)+1)//2 for c in groups)
    print("symplectic dimension 6, all Lagrangians by projection",list(map(len,groups)))
    print("equal-projection-dimension pairs with replacement",sum(hist.values()))
    print("nonzero quotient-map loss",sum(n for (t,f,i),n in hist.items() if f))
    print("both loss and bilinear rank positive",sum(n for (t,f,i),n in hist.items() if f*i))
    assert hist[2,1,1]>0
if __name__=="__main__":
    check()
