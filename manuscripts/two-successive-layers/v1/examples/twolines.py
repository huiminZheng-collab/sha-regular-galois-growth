"""A genuine semistable curve satisfying the low rational table and both cubic ray prescriptions.
Elementary integer verification and search. No calculation of a Selmer or Sha group."""
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
spec=spec_from_file_location('numsym', Path(__file__).with_name('symbol.py'))
s=module_from_spec(spec)
spec.loader.exec_module(s)
from itertools import product
from math import gcd
assert __debug__

def mtype(i,p):
    return p%9==7 and p%7 in (1,6) if i==0 else p%9==1 and p%7 in (2,5)
def poly(i,t):
    return t**3+t*t-2*t-1 if i==0 else t**3-3*t+1
def norm(i,v):
    if i==0:return s.norm(v)
    a,b,c=v
    return (a*((a+3*c)**2-b*(3*b-c)) + c*(b*(a+3*c)-c*(3*b-c))-b*(b*b-c*(a+3*c)))
def root(i,p):
    if i==0:return s.root(p)
    assert p%9==1
    for t in range(2,p):
        y=pow(t,(p-1)//9,p)
        if pow(y,3,p)!=1:
            x=(y+pow(y,-1,p))%p
            assert poly(i,x)%p==0
            return x
def val(q,x):
    return pow(x,(q-1)//3,q)
def orbit(i,q,x,v):
    out=[]
    for _ in range(3):
        assert poly(i,x)%q==0
        out.append(val(q,s.ev(v,x)))
        x=(x*x-2)%q
    assert out[0]*out[1]*out[2]%q==val(q,norm(i,v))
    return tuple(out)
def candidates(i):
    for p in range(13,100000000,3):
        if mtype(i,p) and s.prime(p):yield p
def second(i):
    for q in candidates(i):
        if q in U+V or any(val(p,q)!=1 for p in U+V):continue
        xi=val(q,U[i])
        if xi==1 or val(q,U[1-i])!=pow(xi,2-i,q):continue
        if any(val(q,p)!=1 for p in V):continue
        x=root(i,q)
        if orbit(i,q,x,s.theta)==(1,1,1):return q
    raise ValueError
def find_element(i,which,prime=None):
    for r in range(1,65):
        for v in product(range(-r,r+1),repeat=3):
            if max(map(abs,v))!=r:continue
            p=norm(i,v)
            if p<3 or not mtype(i,p):continue
            if prime is not None:
                if p!=prime:continue
            elif p in U+V or not s.prime(p):continue
            if which=='dummy':
                if val(V[1-i],p)!=1:continue
                if orbit(i,V[i],root(i,V[i]),v)!=(1,1,1):continue
            x=root(i,p)
            assert any(s.ev(v,u)%p==0 for u in (x,x*x-2,(x*x-2)**2-2))
            return p,v
    raise ValueError
U=[43]
U.append(next(p for p in candidates(1) if val(43,p)==val(p,43)==1))
V=[]
V.append(second(0))
V.append(second(1))
print('rational primes U,V',U,V)
D=[]
for i in range(2):
    # certify two independent unit classes in the rank two unit group by all three conjugates
    q=next(p for p in candidates(i) if len(set(orbit(i,p,root(i,p),s.theta)))==3)
    logs=orbit(i,q,root(i,q),s.theta)
    print('field',i,'unit witness',q,logs)
    x=root(i,V[i])
    assert orbit(i,V[i],x,s.theta)==(1,1,1)
    _,alpha=find_element(i,'first',U[i])
    p,v=find_element(i,'dummy')
    D.append(p)
    xi=val(V[i],U[i])
    edge=tuple((1,xi,xi*xi%V[i]).index(t) for t in orbit(i,V[i],x,alpha))
    assert sum(edge)%3==1
    print('dummy',p,v,'first generator',alpha,'own vector',edge,'selected root',x,'xi',xi)
for i,q in enumerate(V):
    assert val(q,D[1-i])==1
    assert all(val(q,p)==1 for p in V if p!=q)
    desired=[1,2] if i==0 else [1,1]
    assert all(val(q,p)==pow(val(q,U[i]),c,q) for c,p in zip(desired,U))
print('first by second [[1,1],[2,1]], all reverse, first-first and distinct second-second zero')
# T0=1. Combine the prescribed roots on both lines and avoid other small factors.
u=U[0]*U[1]
l=0
step=1
for i,q in enumerate(V):
    rho=(pow(val(q,U[i]),-1,q)-1)*pow(9*u*u,-1,q)%q
    l+=((rho-l)*pow(step,-1,q)%q)*step
    step*=q
for _ in range(100000):
    L=u*u*l
    a=1+9*L
    Q=1+9*L+27*L*L
    if all(l%p and Q%p for p in D+[p for p in range(2,102) if s.prime(p)]) and all(
        Q%q==0 and Q%(q*q) and l%q for q in V) and gcd(l,u)==1:break
    l+=step
else:raise ValueError
b=L*Q
assert a**3-27*b==1
assert all(pow(a,-1,q)==val(q,U[i]) for i,q in enumerate(V))
assert all(b%(p*p)==0 and b%(p**3)!=0 for p in U)
assert gcd(a*(a**3-24*b),b)==gcd(a*(a**3+216*b),b)==1
print('T0=1 l=',l,'a=',a,'b=',b,'Q=',Q)
print('bound on extra prime factors with multiplicity', (l*(Q//step)).bit_length()-1)
print('both curves semistable by discriminant and c4. No top label or Sha calculation.')
