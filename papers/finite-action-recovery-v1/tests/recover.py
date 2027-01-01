"""Deterministic exponent-nine decoder checks. Python 3.10+ and NumPy only.

Use raw image lengths over Z/9 throughout. This file imports no older test.
"""
import itertools as it
from collections import Counter
import numpy as np

assert __debug__
I = lambda n: np.eye(n, dtype=np.int64)
F = list(it.product(range(3), repeat=2))
NONRAT = [(a,b) for a,b in F if b]     # a + b*i with i*i = -1
COLOR = (2,1)
POLYS = ((0,1),(1,2),(2,2))           # x^2 + first*x + second
for c,d in POLYS:
    assert all((a*a+c*a+d)%3 for a in range(3))


def length(cols):
    """Triangular subgroup reduction in (Z/9)^N, first nonzero pivot.

    At pivot 3 one must propagate its order relation to later coordinates.
    Upgrading such a pivot to 1 also propagates the previous generator.
    """
    basis = {}
    for col in cols:
        while col:
            i = min(col)
            u = col[i]
            old = basis.get(i)
            if old is None or (old[i] == 3 and u % 3):
                lead = 1 if u % 3 else 3
                inv = pow(u//lead, -1, 9)
                vec = {j:(z*inv)%9 for j,z in col.items()}
                basis[i] = vec
                if old is not None:
                    col = old
                elif lead == 3:
                    col = {j:3*z%9 for j,z in vec.items() if z%3}
                else:
                    break
                continue
            scale = u//old[i]
            for j,z in old.items():
                t = (col.get(j,0)-z*scale)%9
                if t:
                    col[j] = t
                else:
                    col.pop(j,None)
    return sum(2 if v[j]==1 else 1 for j,v in basis.items())


def small_check():
    # Exhaust the full generated subgroup in each toy case.
    rng = np.random.default_rng(4291)
    for _ in range(40):
        a = rng.integers(9, size=(4,3))
        a[0,:2] *= 3
        a %= 9
        cols = [{j:int(z) for j,z in enumerate(v) if z} for v in a.T]
        exact = {tuple(q) for q in np.array(list(it.product(range(9),repeat=3))) @ a.T % 9}
        assert 3**length(cols) == len(exact)


def check(mod,pair):
    a,b = pair
    assert not np.any((a@b-b@a)%mod[:,None])
    for g in pair:
        assert not np.any((g*mod)%mod[:,None])
        assert not np.any((g@g@g-I(len(g)))%mod[:,None])
    return mod,pair


def basic(w):
    # w=1 rational, w=2 companion, w=3 one copy of each, interleaved
    m = 4*w
    d = 4*m
    A,B = np.zeros((2,m,m),dtype=np.int64)
    for i,(c,h) in enumerate(POLYS):
        sl = slice((i+1)*w,(i+2)*w),slice(i*w,(i+1)*w)
        A[sl] = I(w)
        if w>=2:
            B[sl][:2,:2] = [[0,-h],[1,-c]]
        if w%2:
            B[sl][-1,-1] = int(i>0)
    # Include deep jumps. They respect the repeated-block decomposition.
    A[2*w,0] = 2
    B[3*w,w] = 1
    if w==3:
        A[2*w+2,2] = 2
        B[3*w+2,w+2] = 1
    pair = [I(3*d),I(3*d)]
    for block,arrow in enumerate((A,A.T,B,B.T)):
        i = block//2
        own,op = pair[i],pair[1-i]
        sign = (1,-1,-1,1)[block]
        start = block*m
        e = np.arange(start,start+m)
        other = (e+d//2)%d
        own[e,e] += 3*sign
        own[other,e] = 3
        own[np.ix_(d+e,e)] = 3*(arrow+COLOR[i]*I(m))
        own[d+e,d+e] += 3*sign
        op[d+e,e] = 1
        op[2*d+e,d+e] = 1
        op[d+e,2*d+e] = -3
    return check(np.repeat([9,9,3],d),pair)


def perturb(base,mode):
    """Quotient by <3(W_i+W_j)> or kernel of (E_i+E_j) residues."""
    mod,pair = base
    n = len(mod)
    d = n//3
    assert d==48
    idx = d+9 if mode=='quotient' else 0
    jdx = d+2*12+11 if mode=='quotient' else 2*12+2
    new = mod.copy()
    new[idx] = 3
    out = []
    for g in pair:
        z = g.copy()
        if mode=='quotient':
            # New i-th basis vector is e_i+e_j.
            z[:,idx] += z[:,jdx]
            z[jdx] -= z[idx]
            assert not np.any((3*z[:,idx])%new)
            assert not np.any((3*z[:,idx]-3*I(n)[:,idx])%mod)
            morph = I(n)
            morph[jdx,idx] = -1
            assert not np.any((morph@g-z@morph)%new[:,None])
        else:
            # New j-th basis vector is e_j-e_i; take 3e_i in place of e_i.
            z[:,jdx] -= z[:,idx]
            z[idx] += z[jdx]
            z[:,idx] *= 3
            assert not np.any(z[idx]%3)
            z[idx] //= 3
            morph = I(n)
            morph[idx,jdx] = -1
            morph[idx,idx] = 3
            assert not np.any((g@morph-morph@z)%mod[:,None])
        out.append(z%new[:,None])
    # Both exact sequences are nonsplit even for additive groups.
    assert sum(mod==9)-sum(new==9) == 1
    return check(new,out)


def decomposition(base,left,right):
    # Verify the raw coordinate permutation for the merged clean block.
    perm = [3*i+j for part in [(0,1),(2,)] for i in range(48) for j in part]
    assert np.array_equal(base[0][perm],np.concatenate((left[0],right[0])))
    for z,x,y in zip(base[1],left[1],right[1]):
        w = z[np.ix_(perm,perm)]
        n = len(x)
        assert not np.any(w[:n,n:]) and not np.any(w[n:,:n])
        assert np.array_equal(w[:n,:n],x) and np.array_equal(w[n:,n:],y)


def sparsecols(blockrows,mod,nvars,degree):
    n = len(mod)
    # Embed each output coordinate of order 3 via multiplication by 3.
    cols = [{} for _ in range(n*nvars*degree)]
    for row,brow in enumerate(blockrows):
        for col,mat in brow.items():
            mats = mat if isinstance(mat,tuple) else (mat,)
            for k,z in enumerate(mats):
                z = (z*(9//mod)[:,None])%9
                a,b = z.nonzero()
                for l in range(degree):
                    sign = -1 if l+k==2 else 1
                    offset = n*(row*degree+(l+k)%degree)
                    start = n*(col*degree+l)
                    for i,j,val in zip(a.tolist(),b.tolist(),z[a,b].tolist()):
                        cols[start+j][offset+i] = (sign*val)%9
    return cols


def score(mod,dif,color,letters,lam=None,weak=False):
    # 0,1 are pure letters; -1 is the pencil, in execution order.
    ident = I(len(mod))
    raw = (dif[0]-3*ident,dif[1]+3*ident)
    lead = [raw[i]-3*color[i]*dif[1-i] for i in (0,1)]
    rows = []
    for step,k in enumerate(letters):
        pos = 2*step
        def active(i,extra):
            a = {pos+i:lead[i],pos+1-i:-3*ident,**extra}
            if step<2 and (k!=-1 or i==1):
                a[pos+2+i] = -3*dif[1-i]
            return a
        if k==-1:
            l,h = lam
            rows.append({6:dif[0]+3*ident,7:dif[1]})
            rows.append(active(0,{6:-3*dif[1]}))
            rows.append(active(1,{7:(-3*l*dif[0],-3*h*dif[0])}))
        else:
            rows.append(active(k,{}))
            z = dif[k] if weak else dif[0]+dif[1]
            rows.append({pos+1-k:z@raw[1-k],pos+k:-3*z})
    ext = 1 if lam is None else 2
    ans = length(sparsecols(rows,mod,6 if lam is None else 8,ext))
    assert ans%ext==0
    return ans//ext


def table(base):
    mod,(x,y) = base
    n = len(mod)
    # Hide the basis by the independent generators xy, xy^-1.
    a,b = (x@y)%mod[:,None],(x@y@y)%mod[:,None]
    dif = {v: (np.linalg.matrix_power(a,v[0])@np.linalg.matrix_power(b,v[1])-I(n))%mod[:,None]
           for v in F[1:]}
    ranks = {}
    for v,t in dif.items():
        ranks[v] = length(({int(j):3*int(c%3) for j,c in enumerate(col) if c%3} for col in t.T))
    return mod,dif,ranks


def frames(blocks):
    def rank(v):
        return sum(n*block[2][v] for n,block in blocks)
    order = sorted(F[1:],key=rank)
    ranks = tuple(rank(v) for v in order)
    assert 0<ranks[0] and ranks[3]<ranks[4]
    filtered = [z for z in it.permutations(order[:4],2) if (z[0][0]*z[1][1]-z[0][1]*z[1][0])%3]
    assert len(filtered)==8
    return sorted(filtered),ranks


def evaluate():
    small_check()
    both = basic(3)
    clean = basic(2),basic(1)
    decomposition(both,*clean)
    data = [table(obj) for obj in (*clean,perturb(both,'quotient'),perturb(both,'submodule'))]
    print('40 toy image groups checked by exhaustive enumeration.')
    print('First blocks in order: companion, marker, joint quotient, joint submodule.')
    print('Lengths:',[int(sum(1+(mod==9).astype(int))) for mod,_,_ in data])
    print('All action, comparison-map and nonsplitting checks passed.')
    cache = {}
    def calc(index,fr,color,word,lam=None):
        k = (index,fr,color,word,lam)
        if k not in cache:
            mod,dif,_ = data[index]
            cache[k] = score(mod,[dif[x] for x in fr],color,word,lam)
        return cache[k]
    for b,q in ((9,7),(8,7),(9,6),(8,6)):
        for mode in (2,3):
            weights = (b-1,q-1,int(mode==2),int(mode==3))
            r = 2*b+q
            m = 4*r
            cand,group_ranks = frames(list(zip(weights,data)))
            def ask(fr,color,word,lam=None):
                return sum(w*calc(i,fr,color,word,lam) for i,w in enumerate(weights) if w)
            cube = {(fr,c):max(ask(fr,c,(i,)*3) for i in (0,1)) for fr in cand for c in F}
            win = sorted(cube,key=cube.get)
            gap = cube[win[4]]-cube[win[3]]
            assert gap>0
            marker = {(fr,c):max(ask(fr,c,(1,i,i)) for i in (0,1)) for fr,c in win[:4]}
            ordered = sorted(marker,key=marker.get)
            gap2 = marker[ordered[1]]-marker[ordered[0]]
            assert gap2>0
            fr,c = ordered[0]
            assert (fr,c)==(((2,2),(2,1)),COLOR)
            print('b,q',b,q,('quotient' if mode==2 else 'submodule'),
                  'ranks',group_ranks,'cube histogram',sorted(Counter(v-44*m for v in cube.values()).items()),
                  'gaps',gap,gap2)
            print(' marker winners and centered scores',[(k,marker[k]-44*m) for k in ordered])
            for edge in range(3):
                def val(z):
                    return max(ask(fr,c,tuple(-1 if j==edge else i for j in range(3)),z)
                               for i in (0,1))
                spec = [val(v)-63*m for v in NONRAT]
                roots = [z for z,v in zip(NONRAT,spec) if v==min(spec)]
                assert len(roots)==2
                (a1,b1),(a2,b2) = roots
                assert (a1*b2+a2*b1)%3==0
                output = (-(a1+a2)%3,(a1*a2-b1*b2)%3)
                assert output==POLYS[edge]
                print(' edge',edge,spec,'monic coefficients',output)
    print('Spectral order',NONRAT)
    # Certify all multiplicities B=b-1,Q=q-1 >=0 using the three
    # coefficients (constant,B,Q) of every elementary score. A maximum
    # is affine when a single carrier simultaneously attains all maxima.
    # Crucially we do not sum the componentwise maxima without that test.
    for mode in (2,3):
        def envelope(f,col,choices,lam=None):
            off = 44 if lam is None else 63
            scores = [tuple(calc(i,f,col,w,lam)-off*s for i,s in ((mode,12),(0,8),(1,4)))
                      for w in choices]
            mx = tuple(map(max,zip(*scores)))
            assert mx in scores,(mode,f,col,choices,scores)
            return mx
        delta = 0 if mode==2 else -3
        low = []
        for f in cand:
            for col in F:
                v = envelope(f,col,[(z,)*3 for z in (0,1)])
                if v==(delta,2,1):
                    low.append((f,col))
                else:
                    assert v[0]>=delta+9 and v[1:]==(8,4)
        assert len(low)==4 and (fr,c) in low
        for f,col in low:
            v = envelope(f,col,[(1,z,z) for z in (0,1)])
            assert v==(delta,2,int((f,col)!=(fr,c))),v
        for edge,(u,v) in enumerate(POLYS):
            for z in NONRAT:
                h,l = z
                root = (h*h-l*l+u*h+v)%3==0 and (2*h+u)*l%3==0
                words = [tuple(-1 if j==edge else a for j in range(3)) for a in (0,1)]
                val = envelope(fr,c,words,z)
                assert val==(delta-2,2-int(root),1),val
        # For b=q=1 the observation is precisely this one damaged summand.
        # All four marker maxima and all six spectral maxima on each edge tie.
        print('mode',mode,'affine envelopes certified; marker gap q-1, spectral gap b-1.')
        print(' b=q=1: four marker ties at',delta,'and six spectral ties per edge at',delta-2)
    for mode,kind in ((2,'quotient'),(3,'submodule')):
        for pen in (False,True):
            losses = [cache[(0,*args)]+cache[(1,*args)]-s
                      for (idx,*args),s in cache.items() if idx==mode and (args[-1]!=None)==pen]
            assert min(losses)>=0 and max(losses)<=(6 if not pen else 7 if mode==2 else 8)
            print(kind, 'pencil' if pen else 'pure', 'raw loss histogram', sorted(Counter(losses).items()))
    # Negative control for the inactive row, on one undamaged marker.
    mod,dif,_ = data[1]
    clean,weak = (score(mod,[dif[x] for x in fr],c,(1,0,0),weak=flag) for flag in (False,True))
    assert clean!=weak
    print('Marker clean / deleting own inactive multiplier',clean,weak)
    print('Distinct cached systems',len(cache))
    print('Finite examples only. No arithmetic realization or constant optimality claim.')


if __name__=='__main__':
    evaluate()
