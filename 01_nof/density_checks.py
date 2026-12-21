"""Integral certificates for E. Rectangular rank over one field is insufficient."""
from itertools import combinations, product
from math import gcd, comb
from random import Random
from collections import Counter


def flatten(bits,N,S):
    others=tuple(i for i in range(N) if i not in S)
    def addresses(which):
        return [sum(1<<which[j] for j in range(len(which)) if u>>j&1)
                for u in range(1<<len(which))]
    rows=addresses(S)
    return [(1,)+tuple(bits>>(i|j)&1 for i in rows) for j in addresses(others)]


def pivots(cols,p):
    rows={}
    used=[]
    for c in cols:
        x=list(c)
        for i,h in rows.items():
            if x[i]:
                x=[(a-x[i]*b)%p for a,b in zip(x,h)]
        k=next((j for j,a in enumerate(x) if a),None)
        if k is not None:
            rows[k]=[a*pow(x[k],-1,p)%p for a in x]
            used.append(c)
            if len(used)==len(x):
                return used
    return []


def det(rows):
    # Bareiss elimination with row swaps. No modular determinant oracle.
    m=list(map(list,rows))
    n=len(rows)
    sign=prev=1
    for i in range(n-1):
        z=next((j for j in range(i,n) if m[j][i]),None)
        if z is None:
            return 0
        if z!=i:
            sign=-sign
            m[i],m[z]=m[z],m[i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                x=m[j][k]*m[i][i]-m[j][i]*m[i][k]
                assert x%prev==0
                m[j][k]=x//prev
        prev=m[i][i]
    return m[-1][-1]*sign


def certificate(cols):
    # Return zero for success. A positive answer is a prime detecting failure.
    first=pivots(cols,2)
    if not first:
        return 2
    g=abs(det(first))
    assert g%2
    while g!=1:
        p=next(p for p in range(3,g+1,2) if g%p==0)
        extra=pivots(cols,p)
        if not extra:
            return p
        h=abs(det(extra))
        assert h%p
        g=gcd(g,h)
    return 0


def finite_rank():
    # Distinct corners of the binary square. Every triple is unimodular.
    corners=[(1,)+v for v in product((0,1),repeat=2)]
    assert all(abs(det(t))==1 for t in combinations(corners,3))
    good=0
    for mask in range(65536):
        if all(len(set(flatten(mask,4,(s,))))>=3 for s in range(4)):
            good+=1
    assert 0<good<65536
    print(f"joint primitive single-bit cuts: {good}/65536 four-bit functions")
    # A real and binary full-rank example with rank loss modulo three.
    test=[(1,0,0,0,0)]+[(1,)+tuple(int(i!=j) for j in range(4)) for i in range(4)]
    assert abs(det(test))==3 and certificate(test*4)==3
    assert certificate(test+[(1,1,0,0,0)])==0
    rng=Random(772)
    for N,count in ((6,256),(8,64)):
        hist=Counter()
        for _ in range(count):
            mask=rng.getrandbits(1<<N)
            for l in range(1,N//2):
                for S in combinations(range(N),l):
                    hist[certificate(flatten(mask,N,S))]+=1
        print(f"integral tests N={N} samples={count} outcomes (0 means primitive)={sorted(hist.items())}")
    print("negative control: determinant 3 succeeds over Q and F2, fails over F3")


def witnesses(mul):
    # Binary evaluations of affine functions on the eight points of F2^3.
    code={sum((b^((u&v).bit_count()%2))<<v for v in range(8)) for u,b in product(range(8),(0,1))}
    assert min(x.bit_count() for x in code-{0})==4 and len(code)==16
    assert all((x&y).bit_count()%2==0 for x in code for y in code)
    bits=sum(1<<x for x in code)
    cnt=0
    for size in range(4):
        for S in combinations(range(8),size):
            cols=flatten(bits,8,S)
            assert certificate(cols)==0
            cnt+=1
    print(f"binary [8,4,4] witness, {cnt} augmented submatrices including all three-bit sets")
    # Five ordered GF(8) blocks. Verify every supported-bit cut via projections,
    # without instantiating the largest augmented matrices.
    words=[sum((b^mul(a,z,8))<<(3*z) for z in range(5)) for a,b in product(range(8),repeat=2)]
    queries=set()
    for i,j in combinations(range(5),2):
        slots=(7<<(3*i))|(7<<(3*j))
        queries.update(t for t in range(1<<15) if t&~slots==0)
    for pattern in queries:
        assert len({x&pattern for x in words})==1<<pattern.bit_count()
        assert len({x&~pattern for x in words})==len(words)<1<<(15-pattern.bit_count())
    print(f"GF(8) five-block witness: all {len(queries)} sets inside two blocks, injective opposite views")


def private_columns():
    # Exhaust all maps from three outside bits to two hidden bits. The
    # displayed row is zero on S. It has 0,1,2 hidden bits fixed in turn.
    masks=(12,5,3)
    hist={S:Counter() for S in masks}
    bad={S:0 for S in masks}
    for table in product(range(4),repeat=8):
        words=[4*z+y for z,y in enumerate(table)]
        for S in masks:
            occupied=[w for w in words if not w&S]
            hist[S][len(occupied)]+=1
            collisions=sum(any((other^w)&~S==0 and other!=w for other in words)
                           for w in occupied)
            bad[S]+=comb(collisions,2)
    for S in masks:
        hidden=(S&3).bit_count()
        n=1<<(1+hidden)
        q=1<<hidden
        assert all(hist[S][x]*q**n==4**8*comb(n,x)*(q-1)**(n-x) for x in range(n+1))
        assert bad[S]*4**4<=4**8*comb(8,2)*3**2
    print(f"all 65536 short hidden-word maps, row laws for 0/1/2 hidden pins, "
          f"total collision pairs={list(bad.values())}")
    # Smaller finite parameters than the asymptotic witness. Exhaust the cuts
    # of a specific sampled injective projection, with distance from half 3.
    N,b,s=14,5,4
    cases=0
    for seed in range(10):
        rng=Random(seed)
        words=[]
        for z in range(1<<(N-b)):
            y=rng.getrandbits(6)
            if y<1<<b:
                words.append((z<<b)|y)
        assert len(words)==len({x>>b for x in words})<1<<(N-s)
        ok=True
        tests=0
        minPrivate=len(words)
        for cols in combinations(range(N),s):
            S=sum(1<<j for j in cols)
            mult=Counter(x&~S for x in words)
            private=Counter(x&S for x in words if mult[x&~S]==1)
            cases+=1
            if len(private)!=1<<s:
                ok=False
                break
            tests+=len(private)
            minPrivate=min(minPrivate,min(private.values()))
        if ok:
            break
    assert ok and tests==comb(N,s)*(1<<s)
    # A private column in a larger row set stays private after moving bits
    # to the column side. Also inspect every smaller cut directly.
    for j in range(s):
        for cols in combinations(range(N),j):
            S=sum(1<<i for i in cols)
            mult=Counter(x&~S for x in words)
            assert len({x&S for x in words if mult[x&~S]==1})==1<<j
            tests+=1<<j
    print(f"N={N} witness seed={seed}, support={len(words)}, hidden set size={b}, "
          f"rows through size {s}={tests}, minimum private count on top layer={minPrivate}, "
          f"top-layer cuts visited including restarts={cases}")


def run(mul):
    finite_rank()
    witnesses(mul)
    private_columns()
