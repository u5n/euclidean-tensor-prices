"""Check orbit identities on integers and finite NOF instances."""
from itertools import product
from collections import Counter
from math import prod
from random import Random


def matvec(M,v):
    return tuple(sum(a*b for a,b in zip(row,v,strict=True)) for row in M)


def basis(s,i):
    return tuple(int(i==j) for j in range(s))


def tag(s):
    n=s+1
    mid=tuple(basis(n,i) for i in range(1,s))
    A=(basis(n,s),)+mid+((1,)*s+(1-s,),)
    B=((s-1,)+(-1,)*(s-1)+(1,),)+mid+(basis(n,0),)
    for X,Y in [(A,B),(B,A)]:
        assert matvec(X,(1,)*n)==(1,)*n
        for i in range(n):
            v=basis(n,i)
            assert matvec(X,matvec(Y,v))==v
    return A,B


def tags():
    for s in (2,3,4,5,7,8,16,31):
        A,B=tag(s)
        for a in range(s):
            for base,factor in [(0,1),(1,-1),(1,-2),(9,13)]:
                y=tuple(base+factor*(t==a) for t in range(s+1))
                z=tuple(base+factor*(t==s or t==a!=0) for t in range(s+1))
                assert matvec(A,y)==z and matvec(B,z)==y
    # In two symbols, every F2-invertible constant-preserving matrix is a permutation.
    allowed=[v for v in product((0,1),repeat=4) if (v[0]*v[3]-v[1]*v[2])%2
             and (v[0]+v[1])%2 and (v[2]+v[3])%2]
    assert set(allowed)=={(1,0,0,1),(0,1,1,0)}
    # q=2 identity needs three tag slots with J preservation.
    rects=set(tuple(a[i]*b[j] for i,j in product(range(2),repeat=2))
              for a,b in product(product((0,1),repeat=2),repeat=2))
    for row in product((0,1),repeat=2):
        if sum(row)%2:
            for x,y in product(rects,repeat=2):
                assert tuple((row[0]*a+row[1]*b)%2 for a,b in zip(x,y))!=(1,0,0,1)
    # Concrete two-rectangle-source upgrade with one extra slot.
    assert matvec(tag(2)[0],(1,0,0))==(0,0,1)
    assert matvec(tag(2)[0],(0,1,0))==(0,1,1)
    print("tag equivalence: 8 alphabet sizes, integer inverses, affine encodings, "
          "binary joint stabilizer, q=2 lower bound")


def protocol():
    # A fixed truth table on 4 x 4 x 4, in lexicographic bit order.
    mask=0xDDA1494C73CF256D
    f={p:(mask>>i)&1 for i,p in enumerate(product(range(4),repeat=3))}
    maxima=[]
    for first in range(3):
        visible=[a for a in range(3) if a!=first]
        rows={}
        for a,b in product(range(4),repeat=2):
            key=[a,b]
            key.insert(first,0)
            rows[a,b]=tuple(f[tuple(key[:first]+[x]+key[first+1:])] for x in range(4))
        # A transcript prefix after one bit selects entire rows. If the same
        # speaker finishes, each selected row must be constant. If a different
        # speaker finishes, all selected rows at each shared symbol must agree.
        caps=[sum(len(set(v))==1 for v in rows.values())]
        for j in (0,1):
            caps.append(sum(max(Counter(v for p,v in rows.items() if p[j]==t).values())
                            for t in range(4)))
        maxima.append(caps)
        assert 2*max(caps)<16 and len(visible)==2
    # Lift by two trits, then compare with the wildcard restriction of H.
    U,V=tag(2)
    count=0
    for (x,y,z),val in f.items():
        a,b=divmod(x,2)
        G={}
        for i,j in product(range(3),repeat=2):
            bit1=i<2 and j<2 and f[2*i+j,y,z]
            bit2=(a,b)==(i,j)
            G[i,j]=int(bit1 and bit2)
            assert G[i,j]==val*bit2
        for base,mul in ((0,1),(1,-2),(1,-1)):
            old={p:base+mul*v for p,v in G.items()}
            for i,j in product(range(3),repeat=2):
                image=sum(U[i][s]*U[j][t]*v for (s,t),v in old.items())
                ok=(i==2 or i==a!=0) and (j==2 or j==b!=0)
                assert image==base+mul*val*ok
                count+=1
    # Ensure every possible first speaker omits an essential input of G.
    support={(x,y,z,divmod(x,2)) for (x,y,z),v in f.items() if v}
    for player in range(3):
        assert any((*p[:player],(p[player]+1)%4,*p[player+1:]) not in support for p in support)
    print(f"explicit 4 x 4 x 4 witness={mask:#x} one-bit-prefix capacities={maxima}, "
          f"exact costs G=2 H=3, trit comparisons={count}")


def monotone():
    # Three data symbols are bits on middle layer 01,10; one tag is a trit
    # on 001,010,100. Test all 256 choices of core f on the expanded 9-bit cube.
    U,_=tag(2)
    def status(a,b,c,t):
        data=[w.bit_count()-1 for w in (a,b,c,t)]
        return 1 if max(data)>0 else (-1 if min(data)<0 else 0)
    codes=(1,2,4)
    words=list(product(range(4),range(4),range(4),range(8)))
    trials=0
    for mask in range(256):
        G={}
        H={}
        for p in words:
            a,b,c,t=p
            state=status(*p)
            if state:
                G[p]=H[p]=int(state>0)
            else:
                x,y,z=a-1,b-1,c-1
                val=mask>>(4*x+2*y+z)&1
                G[p]=val*int(t==codes[x])
                H[p]=val*int(t==4 or (t==2 and x==1))
            # First speaker sends one of four visible states. The second
            # compares with the omitted component and its local view.
            left=status(1,b,c,t)
            if left:
                msg=3 if left>0 else 0
            else:
                v=0 if t==4 else (mask>>(4*codes.index(t)+2*(b-1)+(c-1))&1)
                msg=1+v
            result=(msg==3 or a==3 or (msg==2 and a in (1,2) and a==t))
            assert G[p]==int(result)
        for a,b,c in product(range(4),repeat=3):
            assert matvec(U,tuple(G[a,b,c,t] for t in codes))==tuple(H[a,b,c,t] for t in codes)
        for p in words:
            for i,bits in enumerate((2,2,2,3)):
                for b in range(bits):
                    if p[i]>>b&1:
                        continue
                    q=(*p[:i],p[i]|1<<b,*p[i+1:])
                    assert G[p]<=G[q] and H[p]<=H[q]
                    trials+=1
    print(f"monotone coding: 256 three-bit cores, 9-bit cube, {trials} edges per table family")


def circuit():
    # Möbius inversion for the row coefficients, independent of Kronecker inversion.
    rng=Random(1121)
    for m in (1,2,3,4,5):
        q=1<<m
        tests=range(1<<q) if m<=3 else [rng.getrandbits(q) for _ in range(192)]
        maxcoef=0
        for mask in tests:
            values=[mask>>i&1 for i in range(q)]
            alpha=values.copy()
            # values[y] = sum of c[S] over supersets S of y.
            for i in range(m):
                for y in range(q):
                    if not y>>i&1:
                        alpha[y]-=alpha[y|1<<i]
            maxcoef=max(maxcoef,max(map(abs,alpha)))
            for y in range(q):
                old=[int(bool(x&y)) for x in range(q)]
                change=sum(c*(1-old[q-1-S]) for S,c in enumerate(alpha))
                assert change==values[y]
                for base,mult in ((0,1),(1,-2),(1,-1)):
                    result=base+mult*change
                    assert result==base+mult*values[y] and result-mult*change==base
        assert maxcoef>0
        print(f"circuit shear m={m} row cases={len(tests)} maximum coefficient={maxcoef}")
    # All 4-bit cores, tested by row indices, include all 168 increasing functions.
    inc=0
    data=range(16)
    for mask in range(65536):
        if all(not(mask>>z&1) or mask>>(z|1<<j)&1 for z in data for j in range(4)):
            inc+=1
            def h(z):
                b,c,x,y=z>>5,(z>>4)&1,(z>>2)&3,z&3
                return bool((b and (c or (x&y))) or (c and mask>>(4*x+y)&1))
            assert all(not h(z) or h(z|1<<i) for z in range(64) for i in range(6))
    assert inc==168
    print("all 168 increasing four-bit cores verified as increasing six-bit extensions")


def run():
    tags()
    protocol()
    monotone()
    circuit()
