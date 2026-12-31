"""An independent local check. Pure Python, no library of number fields.
Standard entry runs both saved tables.
"""
from itertools import product
from math import isqrt
if not __debug__: raise SystemExit('enable assertions')
def seq(s,a,p):
    # x^a+x^-a where x+x^-1=s, in F_p or its quadratic extension
    x,y=2,s
    for b in bin(a)[2:]:
        z=(x*y-s)%p
        x,y=((x*x-2)%p,z) if b=='0' else (z,(y*y-2)%p)
    return x
def root(p):
    e=1 if p%7==1 else -1
    assert (p-e)%7==0
    for s in range(3,p):
        if pow(s*s-4,(p-1)//2,p)!=e%p:continue
        x=seq(s,(p-e)//7,p)
        if x!=2:
            assert (x**3+x*x-2*x-1)%p==0
            return x
    raise ArithmeticError
def prime(p):return p>=2 and all(p%j for j in range(2,isqrt(p)+1))
def cuberoot(p):
    for t in range(2,p):
        r=pow(t,(p-1)//3,p)
        if r!=1:return r
def mul(a,b):
    z=[0]*5
    for i,j in product(range(3),repeat=2):z[i+j]+=a[i]*b[j]
    for i in (4,3):
        t=z[i];z[i-1]-=t;z[i-2]+=2*t;z[i-3]+=t
    return tuple(z[:3])
one=(1,0,0)
theta=(0,1,0)
sigma=(-2,0,1)
def norm(a):
    x,y,z=a;u,v,w=mul(a,theta);h,i,j=mul(a,(0,0,1))
    return x*(v*j-w*i)-y*(u*j-w*h)+z*(u*i-v*h)
def ev(a,x):return a[0]+x*(a[1]+a[2]*x)
def val(v,a):
    p,_,_,r=v
    return (1,r,r*r%p).index(pow(a,(p-1)//3,p))
def orbit(v,a):
    p,_,x,_=v;out=[]
    for _ in range(3):
        out.append(val(v,ev(a,x)))
        x=(x*x-2)%p
    assert sum(out)%3==val(v,norm(a))
    return tuple(out)
def diff(v,a):
    t=orbit(v,a)
    return (t[1]-t[2])%3
def verify(v):
    p,a,x,r=v
    assert prime(p) and p%9==7 and p%7 in [1,6]
    assert norm(a)==p and ev(a,x)%p==0
    assert (x**3+x*x-2*x-1)%p==0
    assert pow(r,3,p)==1 and 1<r<p
    return v
def inner(v,w):
    # trace Gram matrix on (1,theta,theta^2)
    a,b,c=v
    return (3*a-b+5*c)*w[0]+(-a+5*b-4*c)*w[1]+(5*a-4*b+13*c)*w[2]
def reduce_ideal(p,x):
    # a short generator found by reduction and bounded enumeration; all outputs verified exactly
    B=[(p,0,0),(-x,1,0),(-x*x%p,0,1)]
    for _ in range(80):
        B.sort(key=lambda a:inner(a,a))
        if abs(norm(B[0]))==p:break
        revert=False
        for i in range(1,3):
            for j in range(i):
                v,w=B[i],B[j];g=inner(w,w)
                t=(2*inner(v,w)+g)//(2*g)
                c=tuple(h-t*k for h,k in zip(v,w))
                if inner(c,c)<inner(v,v):B[i]=c;revert=True
        if not revert:break
    first=[B[0]]+[tuple(sum(h*k for h,k in zip(c,r)) for r in zip(*B)) for c in product(range(-2,3),repeat=3)]
    for a in first:
        t=norm(a)
        if abs(t)==p:
            a=a if t==p else tuple(-h for h in a)
            assert norm(a)==p and ev(a,x)%p==0
            return a
    raise ArithmeticError((p,x,B))
def elem(p,orient=None):
    x=root(p);a=reduce_ideal(p,x)
    r=cuberoot(p) if orient is None else pow(orient,(p-1)//3,p)
    return verify((p,a,x,r))
def units():
    a=one
    assert norm(theta)==norm(sigma)==1
    for i in range(3):
        b=a
        for j in range(3):
            yield i,j,b
            b=mul(b,sigma)
        a=mul(a,theta)
def all_symbols(primes):
    return tuple(tuple(None if p==q else val(p,q[0]) for q in primes) for p in primes)
old=[1458997,864583,305971,380869,656377,2905783,3056857,99133,305143]
def old_check():
    u=verify((43,(1,0,2),8,36));v=verify((97,(1,0,3),41,35));s=verify((601,(3,-3,4),521,24))
    print('given old-list calibration; row at the logging prime, column is radicand')
    print('unit theta and sigma theta logs at 601',orbit(s,theta),orbit(s,sigma))
    assert len({orbit(s,z) for i,j,z in units()})==9
    for i,p in enumerate(old):
        w=elem(p,97)
        table=all_symbols([u,v,s,w])
        if i==0:print('rational table',table)
        assert table==((None,0,0,2),(1,None,0,0),(1,0,None,0),(0,1,0,None))
        good=[(a,b,mul(w[1],z)) for a,b,z in units() if orbit(s,mul(w[1],z))==(0,0,0)]
        assert len(good)==1
        a,b,gen=good[0]
        assert norm(gen)==p and ev(gen,w[2])%p==0
        f,h=(diff(w,u[1])-diff(s,v[1]))%3,diff(w,s[1])
        assert (f,h)==divmod(i,3)
        print(p, 'alpha',w[1],'x',w[2], 'exps',a,b,'corrected',gen,'V21',orbit(s,gen),'theta at new',orbit(w,theta),'f,h',f,h)
new=[167555977,21392197,17855557,18371599,109642147,34814149,7680553,55495411,209183659]
common=[310143049,4681725469,574238491,1692063673,109642147,1249804753,5239488211,496788181,209183659]
def new_check(lst,ds,es):
    u=elem(43);v=elem(3319);s=elem(383767,43)
    print('stricter calibration U1,U2,V1',u,v,s)
    for j,(p,q,e) in enumerate(zip(lst,ds,es,strict=True)):
        w=elem(p,3319);d=elem(q)
        assert prime(e) and e%9==1 and e%7 in (2,5)
        table=all_symbols([u,v,s,w])
        assert table==((None,0,0,0),(0,None,0,0),(1,0,None,0),(0,1,0,None))
        for i in (s,w):
            assert orbit(i,theta)==orbit(i,sigma)==orbit(i,d[1])==(0,0,0)
            assert val(i,e)==0
        assert orbit(s,w[1])==(0,0,0)
        f,h=(diff(w,u[1])-diff(s,v[1]))%3,diff(w,s[1])
        assert (f,h)==divmod(j,3)
        if j==0:print('rational table',table)
        print('V2',w,'dummy',d,e,'V21',orbit(s,w[1]),'forward',orbit(w,s[1]),'F12',orbit(w,u[1]),'F21',orbit(s,v[1]),'f,h',f,h)
if __name__=='__main__':
    old_check()
    new_check(new,[481489,51001,70729,94291,547,319831,70981,51001,547],[163,37,3547,19,541,19,19,19,37])
    new_check(common,[547]*9,[6275323]*9)
    print('all assertions passed')
