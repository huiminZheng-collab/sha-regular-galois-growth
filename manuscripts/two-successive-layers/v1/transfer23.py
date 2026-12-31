"""Finite negative controls for Appendix T. Pure Python 3, without SHA arithmetic."""
from itertools import product

def U(A,x):
    a,b,c,d=A
    return (a*x[0]+b*x[1], c*x[0]+d*x[1])

def add(*vectors):
    return tuple(sum(v)%9 for v in zip(*vectors))

def scale(n,x):
    return (x[0]*n%9,x[1]*n%9)

def rho(A,x,n=1):
    return add(x,scale(3*n,U(A,x)))

def transfer():
    # H = h, H' = tau^{-1} h tau, sigma = tau h. A local period reads coordinate 2.
    total=drop=relative=0
    vectors=list(product(range(3),repeat=2))
    for toric,B,x,d in product(vectors,product(range(3),repeat=4),vectors,vectors):
        A=toric+(0,0)
        # Put arbitrary nonzero high digits in Z(h).
        p=add(x,scale(3,(d[1],d[0])))
        q=add(p,scale(3,d))
        # Direct sum over left coset corrections, using Z(H'H) by the cocycle law.
        raw=add(rho(A,p),rho(A,add(q,rho(B,p)),2))
        # Z(sigma^{-1} H sigma)=Z(H^{-1} H' H) by three cocycle operations.
        zconj=add(scale(-1,rho(B,p,-1)),rho(B,q,-1),p)
        delta=add(rho(A,rho(B,zconj)),scale(-1,p))
        assert all(u%3==0 for u in delta+raw)
        rhs=add(scale(3,p),delta,scale(3,U(A,p)))
        assert rhs==raw
        period=add(scale(3,p),delta)[1]
        assert period==raw[1]
        # The cyclotomic trace is tr(A). Subtracting it before taking this term is unsafe.
        wrong=add(rhs,scale(-3*A[0],p))
        relative+=wrong[1]!=period
        drop+=period!=0
        total+=1
    print('coset formula',total,'nonzero period',drop,'wrong scalar subtraction',relative)
    assert total==59049 and drop==39366 and relative==26244

def rows():
    # Size-two error matrices and annihilation of variable deleted input domains.
    vec=list(product(range(3),repeat=2))
    lines=({(1,c) for c in range(3)}|{(0,1)})
    ker=lambda x,v: sum(i*j for i,j in zip(x,v))%3==0
    common=separate=0
    for a,b in product(vec,repeat=2):
        common+=any(ker(a,h) and ker(b,h) for h in lines)
        separate+=all(any(ker(x,h) for h in lines) for x in (a,b))
    assert (common,separate)==(33,81)
    print('two-row annihilators, common and independent',common,separate)
    for m in (2,5,8,11,14):
        for i,j in product(range(m),repeat=2):
            least=(2*((i==j)+1))%3
            assert (least-2*(i==j)-2)//3==-(i==j)
        print('rank-one entrywise relift, carry rank',m)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    transfer()
    rows()
