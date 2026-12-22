"""Exact certificate and independent finite stress tests for the real-capacity theorem."""
from itertools import product, combinations
from fractions import Fraction as F
from math import comb
from collections import Counter
from functools import lru_cache

V=list(product(range(-4,5),repeat=2))
E=[((x,y),w) for x,y in V for w in [(x+1,y),(x,y+1)] if w in V]
Y=[
    44, -76, 44, -62, -109, -75, -139, 122, -139, 139, 58, 139, 61, -44, -125, 139,
    107, -90, 44, -51, 139, -109, 139, 71, -71, -139, -71, 44, -57, -58, 62, 44,
    -107, -90, -51, 51, 44, -44, -77, -76, -56, 51, -44, -44, 125, -125, -139, -44,
    139, -139, -139, -97, -44, 44, -44, -77, -44, -56, -44, -144, 56, 130, 51, -44,
    -44, -44, 139, -90, -58, 51, 139, -44, -77, -44, 44, -144, 144, 144, 135, 139,
    139, -44, -44, -44, -44, -44, -104, -44, 79, -44, 46, 139, -49, -44, 139, 135,
    139, 139, 139, 51, 44, -90, -44, 90, 139, -93, -44, -93, -44, 90, 90, -44,
    135, -44, 139, -44, -44, 51, 51, -44, -90, -44, 93, 139, -90, -74, -60, 139,
    -109, 70, -44, 139, -44, -44, -44, -83, -76, -62, -45, -61, -44, 84, 101, 115,
]
assert len(Y)==len(E)==144
def base(e):
    (x,y),(u,v)=e
    return (-1)**((x+y)%2)*(90 if x!=u else -90)+(32*(1 if x>=0 else -1) if x!=u else 0)
patch={e:F(y-base(e),72) for e,y in zip(E,Y)}
def divergence(f):
    v=Counter()
    for (a,b),x in f.items():
        v[a]+=x
        v[b]-=x
    return v
c=divergence(patch)
assert all(c[x,y]==8*int(x==y==0)-F(8,9)*int(x==0) for x,y in V)
assert all(abs(y)==144 if (0,0) in e else 44<=abs(y)<=139 for e,y in zip(E,Y))
assert all((y if e[0]==(0,0) else -y)==144 for e,y in zip(E,Y) if (0,0) in e)

def check_square(r):
    # Use the orientation east and north. Compute everything in integer units 1/(72 r^2).
    a=-(r//2); b=a+r-1; d=r*r
    f={}; dirs=[(1,0),(0,1),(-1,0),(0,-1)]
    def push(v,w,t):
        if w<v:v,w,t=w,v,-t
        f[v,w]=f.get((v,w),0)+t
    for x,y in product(range(a,b),repeat=2):
        sq=[(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
        for v,w in zip(sq,sq[1:]+sq[:1]):
            push(v,w,45*d*(-1)**((x+y)%2))
    for x in range(a,b):
        for y in range(-4,5):
            push((x,y),(x+1,y),64*r*(r*int(x>=0)-(x-a+1)))
    for y in range(a,b):
        t=64*r*max(0,min(y,4)+5)-576*(y-a+1)
        for x in range(a,b+1):push((x,y),(x,y+1),t)
    for (v,w),z in patch.items():push(v,w,int(72*z)*d)
    def out(v,w):return f[v,w] if v<w else -f[w,v]
    err=[out((0,0),v)-144*(d-1) for v in dirs]
    assert sum(err)==0
    for (x,y),z in zip(dirs[:3],err[:3]):
        for v,w in zip([(0,0),(x,y),(x,y-1)],[(x,y),(x,y-1),(0,-1)]):
            # Use only nondegenerate squares. North goes round the east and south corners.
            if y==0:push(v,w,-z)
        if y==1:
            cycle=[(0,0),(0,1),(1,1),(1,0),(1,-1),(0,-1),(0,0)]
            for v,w in zip(cycle,cycle[1:]):push(v,w,-z)
        else:push((0,-1),(0,0),-z)
    vals=divergence(f)
    assert len(f)==2*r*(r-1) and len(vals)==d
    assert all(x==576*(d-1) if v==(0,0) else x==-576 for v,x in vals.items())
    assert all(36*(d-1)<=abs(x)<=144*(d-1) for x in f.values())
    assert all(out((0,0),v)==144*(d-1) for v in dirs)
    print('square',r,'min capacity',F(min(map(abs,f.values())),72*(d-1)),'max 2, exact divergence OK')

def test_paths():
    # Simulate the ordered sign transitions for all short multisets on an integer mesh.
    trials=0
    from itertools import combinations_with_replacement
    for n in range(4,9):
        for X in combinations_with_replacement(range(-3,4),n):
            if sum(X):continue
            if X.count(-3)>X.count(3):X=tuple(-x for x in X)
            h=X.count(3)-X.count(-3)
            for m in combinations(range(n),n//2):
                A=set(m); a=sum(X[i] for i in A)
                if a<=1:continue
                step=[-x if i in A else x for i,x in enumerate(X)]
                if step.count(3)<step.count(-3):continue
                # Paired heavy flips cost zero on this mesh.
                walk=[a]
                for s in [z for z in step if abs(z)<=2]+[3]*(step.count(3)-step.count(-3)):
                    walk.append(walk[-1]+s)
                assert walk[-1]==-a and min(map(abs,walk))<=1
                trials+=1
    print('oriented path tests',trials)
    for h in range(100):
        for i in range(100,151):
            q=F(i,300)
            assert max(F(0),q*h-h//2)<=q
    for n in range(4,25):
        k=(n+2)//3
        vals=[F(8*min(i,n-i),n-1) for i in range(k,n-k+1)]
        assert min(vals)==F(8*k,n-1)
        assert sum(comb(n-1,i)+comb(n-1,i-1) for i in range(k,n-k+1))==sum(comb(n,i) for i in range(k,n-k+1))
    print('endpoint and rounding inequalities OK')

if __name__=='__main__':
    print('9 by 9 core verified on all 144 edges and 81 vertices')
    for r in (100,101,256,257):check_square(r)
    test_paths()
