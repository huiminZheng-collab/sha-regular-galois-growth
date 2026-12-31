"""Actual prime and curve parameter tests. No Selmer or Sha evaluation."""
if not __debug__: raise SystemExit("Assertions required. Disable Python optimization.")
from itertools import product
from math import isqrt,gcd,prod
import sys

certs=iter([[37,1861],[37,2617],[37,223],[541,853],[541,11311],[541,11941],[3313,4129,888631,17024971]])

def prime(q):
    return q>1 and all(q%j for j in range(2,isqrt(q)+1))

def candidates(line):
    # (Z/f)* modulo sign for f=7,9, in generator 2 coordinates.
    for q in range(13,200000000,6):
        if any(q%f not in (pow(2,i,f),f-pow(2,i,f)) for f,i in zip([7,9],line)):
            continue
        if prime(q):yield q

def run(lines,M,upper):
    u=[next(candidates(i)) for i in lines]
    v=[]
    roots=[]
    cert=next(certs)
    for j,line in enumerate(lines):
        choices=candidates(line) if '--search' in sys.argv else [cert[j]]
        for p in choices:
            if p in u or any(pow(p,(r-1)//3,r)!=1 for r in v):continue
            root=pow(u[j],(p-1)//3,p)
            if root==1:continue
            if any(pow(t,(p-1)//3,p)!=pow(root,int(M[i][j])%3,p) for i,t in enumerate(u)):continue
            if any(pow(t,(p-1)//3,p)!=pow(root,upper[i][j]%3,p) for i,t in enumerate(v)):continue
            roots.append(root)
            v.append(p)
            break
        else:raise RuntimeError('increase search bound')
    assert len(set(v+u))==len(v+u)
    for p,line in zip(u+v,lines+lines):
        assert p%3==1 and prime(p)
        assert all(p%f in (pow(2,i,f),f-pow(2,i,f)) for f,i in zip([7,9],line))
    U=prod(u)
    w,step=1,6*U
    for q,xi in zip(v,roots):
        target=(pow(xi,-1,q)-1)*pow(9*U**2,-1,q)%q
        w+=step*((target-w)*pow(step,-1,q)%q)
        step*=q
    for i in range(1+len(lines)):
        ell=w+i*step
        L=U**2*ell
        Q=1+9*L+27*L**2
        if all(Q%(p*p) for p in v):break
    else:raise AssertionError('one excluded lift per prime')
    b=L*Q
    a=1+9*L
    assert a**3-27*b==1 and gcd(b,6*a)==1
    assert all(b%(p**2)==0 and b%(p**3) for p in u)
    assert all(b%p==0 and b%(p*p) for p in v)
    assert (b//(U**2*prod(v))).bit_length()<=3000
    # Independent verification of the two ways of taking the cubic symbol.
    for i,q in enumerate(v):
        xi=roots[i]
        log=lambda t: [1,xi,xi**2%q].index(pow(t,(q-1)//3,q))
        assert [log(t) for t in u]==[row[i]%3 for row in M]
        assert [log(v[j]) for j in range(len(v)) if i!=j]==[upper[j][i]%3 if j<i else 0 for j in range(len(v)) if i!=j]
        assert a*xi%q==1
        # The two smooth toric points on the special fibre.
        for z in (xi,xi**2%q):
            t=a*z*pow(1-z,-1,q)%q
            x=t*(t+a)%q
            tp=(t+x*pow(2*t+a,-1,q))%q
            assert (3*x+a*a)%q==0
            assert t*pow(t-tp,-1,q)%q==z*z%q
            assert (1-3*x*pow(a*t,-1,q))%q==z*z%q
    print('lines',lines,'M',M,'upper',upper)
    print('u',u,'v',v,'ell',ell,'roots',roots)
    print('extra factors <=',(b//(U**2*prod(v))).bit_length()-1)

L=[(1,0),(0,1),(1,1),(1,2)]
for r,z in product(range(2),range(3)):
    run(L[:2],[[1,1],[-r,1]],[[0,z],[0,0]])
X=[[0,1,1,1],[-1,0,1,1],[-1,-1,0,1],[-1,-1,-1,0]]
# Over F3 invertibility is checked separately. Try a full pair of matrices.
def det(A):
    if not A:return 1
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in A[1:]]) for i,a in enumerate(A[0]))
def plus(A):return [[a+int(i==j) for j,a in enumerate(row)] for i,row in enumerate(A)]
for a in product([1,2],repeat=4):
    for i,x in enumerate(a):X[i][(i+1)%4]=x
    if det(X)%3 and det(plus(X))%3:break
assert det(X)%3 and det(plus(X))%3
run(L,plus(X),[[0,1,2,0],[0,0,1,1],[0,0,0,2],[0,0,0,0]])
print('PASS')
