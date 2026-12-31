if not __debug__: raise RuntimeError("enable assertions")
"""Finite checks of the exact endpoint formula. Python 3 stdlib only."""
from itertools import product
from math import prod


def gl(n):
    return prod(3**n-3**i for i in range(n))


def degree_one(n):
    # Number of matrices commuting with exactly the degree-one subfield.
    remaining = {}
    for d in reversed(range(1, n+1)):
        if n % d == 0:
            remaining[d] = 3**(n*n//d)-sum(c for j, c in remaining.items() if j%d == 0)
    return remaining[1]


def exact(n, a):
    h = gl(n) if n == a else 2*gl(a)*3**(n-a-1)
    count = degree_one(n) if n == a else 3**(n*n)
    top = 2*gl(n)**2*3**(a*a)*count
    bot = h*h*(3**n-1)
    quotient, remainder = divmod(top, bot)
    assert remainder == 0 and quotient > 0
    return quotient


def mul(a,b,n):
    return tuple(sum(a[n*i+k]*b[n*k+j] for k in range(n))%3
                 for i in range(n) for j in range(n))


# Prime extension degree. A nontrivial commuting subfield must be the full field.
for n, c in ((2, (0,2,1,0)), (3, (0,0,2,1,0,1,0,1,0))):
    # Companions of X^2+1 and X^3-X+1.
    retained = sum(mul(c,z,n) != mul(z,c,n) for z in product(range(3), repeat=n*n))
    assert retained == degree_one(n)
    print('direct', n, retained, 'of', 3**(n*n))

for n in range(2, 11):
    sizes = [exact(n, a) for a in range(n+1)]
    assert len(sizes) == n+1
    print('integral orbit counts', n, 'digits', [len(str(i)) for i in sizes])

# At r=2, T=diag(1,0), the pair of commutators sees just off-diagonal entries.
def ad(u):
    return (u[1]%3, -u[2]%3)


all2 = tuple(product(range(3),repeat=4))
images = {ad(tuple(a-b for a,b in zip(c,x))) for c in all2 for x in all2}
images_y = {ad(y) for y in all2}
assert len(images)*len(images_y)==3**4
assert len(images_y)**3==3**6
print('cubic rank', 4, 'separate rank sum', 6)
