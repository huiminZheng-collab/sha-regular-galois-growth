"""Independent idempotent-lift check on all unital subalgebras of M2(F3)."""
from itertools import product
from collections import defaultdict,Counter
if not __debug__:raise RuntimeError('assertions required')
V=list(product(range(3),repeat=4))
o=V[0]
I=(1,0,0,1)
def add(x,y):
    return tuple((a+b)%3 for a,b in zip(x,y))
def sub(x,y):
    return tuple((a-b)%3 for a,b in zip(x,y))
def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
def subspaces():
    seen={frozenset([o])}
    queue=list(seen)
    for U in queue:
        for v in V:
            if v in U:continue
            W=frozenset(U|{add(x,v) for x in U}|{sub(x,v) for x in U})
            if W not in seen:
                seen.add(W)
                queue.append(W)
    return queue
spaces=subspaces()
assert len(spaces)==212
algs=[A for A in spaces if I in A and all(mul(x,y) in A for x in A for y in A)]
def normalized(A):
    for e in A:
        if mul(e,e)!=e:continue
        f=sub(I,e)
        for n in A:
            if mul(n,n)!=o or mul(e,n)!=n or mul(n,e)!=n:continue
            for t in A:
                if mul(f,t)==t and mul(t,f)==t:
                    yield add(f,n),add(e,t),e
def size(X):return [1,3,9,27,81].index(len(X))
stats=Counter()
num=0
largest=0
for A in algs:
    triples=list(normalized(A))
    assert len({(x,y) for x,y,e in triples})==len(triples)
    assert all(sub(I,mul(x,x))==e for x,y,e in triples)
    for H in spaces:
        if not H<=A:continue
        if any(mul(x,y) not in H or mul(y,x) not in H for x in A for y in H):continue
        stats[size(A),size(H)]+=1
        residue={x:min(add(x,h) for h in H) for x in A}
        groups=defaultdict(list)
        for x,y,e in triples:
            groups[residue[x],residue[y]].append(e)
        units={add(I,v) for v in H if (lambda g:(g[0]*g[3]-g[1]*g[2])%3)(add(I,v))}
        for es in groups.values():
            num+=1
            largest=max(largest,len(es)/len(H))
            assert len(set(residue[e] for e in es))==1
            todo=set(es)
            orbits=0
            while todo:
                e=next(iter(todo))
                f=sub(I,e)
                orb={d for d in set(es) if any(mul(g,e)==mul(d,g) for g in units)}
                assert orb and orb<=todo
                todo-=orb
                orbits+=1
                cen={x for x in H if mul(x,e)==mul(e,x)}
                assert 4*len(orb)*len(cen)<=9*len(H)
                for d in orb:
                    assert es.count(d)<=len(cen)
            assert orbits<=4 and len(es)<=9*len(H)
print("subspaces, unital algebras, ideal pairs, occupied residues",len(spaces),len(algs),sum(stats.values()),num)
print("algebra/ideal dimension counts",sorted(stats.items()))
print("largest ratio to ideal size",largest)
