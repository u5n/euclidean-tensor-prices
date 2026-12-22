"""Independent finite checks for line lists, the Haar tests, and fixed routing trees."""
from itertools import combinations, product
from fractions import Fraction as F
from math import isqrt, comb
import networkx as nx
import numpy as np
from collections import Counter

def square(r):
    V=list(product(range(r), repeat=2))
    E=[(i,j) for i in range(r*r) for j in (i+1,i+r)
       if j<r*r and sum(abs(x-y) for x,y in zip(V[i],V[j]))==1]
    B=np.zeros((r*r,len(E)),dtype=np.int64)
    for k,(i,j) in enumerate(E):B[i,k]=1;B[j,k]=-1
    return V,E,B

def balanced(n):
    return np.array([[1]+list(x) for x in product(range(2),repeat=n-1)
                     if n<=3*(1+sum(x))<=2*n],dtype=np.int64)

def line_optima(r):
    V,E,B=square(r); cuts=balanced(len(V))
    # Identify complementary rows. The scalar maximum for a given cut is its boundary.
    S=np.array([[1]+list(x) for x in product((-1,1),repeat=len(E)-1)],dtype=np.int64)
    A=cuts@B
    g=np.abs(A@S.T)
    assert np.array_equal(g.max(axis=1),np.abs(A).sum(axis=1))
    assert g.min(axis=0).max()==0
    # Search for exact two-placement optima by intersecting failure masks.
    opt=0
    for t in range(1,int(g.max(axis=1).min())+1):
        masks={int.from_bytes(np.packbits(a).tobytes(),'big') for a in (g<t).T}
        if any((a&b)==0 for a in masks for b in masks):opt=t
    print(r,'by',r,'unordered balanced cuts',len(cuts),'minimax scalar scores t=1,2,unlimited',0,opt,int(g.max(axis=1).min()))
    # Verify (1) directly for hub values on the two segment endpoints.
    for j in range(0,len(S),max(1,len(S)//11)):
        f=S[j]
        for cut,score in zip(cuts[::3],g[::3,j]):
            h=F(3,2)
            def obj(z):
                return 2*len(E)-sum(abs(f[e]-z[cut[i]])+abs(-f[e]-z[cut[k]]) for e,(i,k) in enumerate(E))-h*abs(z[1]-z[0])
            assert max(obj(z) for z in product((-1,1),repeat=2))==2*max(0,int(score)-h)

def walsh(q):
    V=list(product(range(q),repeat=2))
    def bent(x):
        return sum(((x>>j)&3)==3 for j in range(0,q.bit_length()-1,2))
    U=np.array([[(-1)**((x&i).bit_count()+(y&j).bit_count()+bent(x)+bent(y))
                 for x,y in V] for i,j in V],dtype=np.int64)
    assert np.array_equal(U@U.T,q*q*np.eye(q*q,dtype=np.int64))
    assert np.all(abs(U.sum(axis=1))==q)
    S=np.array([int(x%isqrt(q)==0 and y%isqrt(q)==0) for x,y in V])
    C=U-(U.sum(axis=1)//q)[:,None]*S
    assert np.all(C.sum(axis=1)==0)
    s=1
    while s<=q:
        for A,k in [(U,2),(C,3)]:
            sums=A.reshape(q*q,q//s,s,q//s,s).sum(axis=(2,4))
            assert abs(sums).max()<=k*s
        s*=2
    return C,S

def anchors():
    C,S=walsh(4);walsh(16)
    q=4;b=3;r=b*q
    V,E,B=square(r)
    sites=[(x*b)*r+y*b for x,y in product(range(q),repeat=2)]
    # A separate exact integer routing check, using a flow certificate at capacity 22.
    G=nx.DiGraph()
    for i,j in E:
        G.add_edge(i,j,capacity=22);G.add_edge(j,i,capacity=22)
    src,dst=r*r,r*r+1
    peak=0
    for c in C:
        H=G.copy()
        for i,x in zip(sites,c):
            if x>0:H.add_edge(src,i,capacity=int(x))
            if x<0:H.add_edge(i,dst,capacity=-int(x))
        val,flow=nx.maximum_flow(H,src,dst)
        assert val==int(c.clip(min=0).sum())
        f=np.array([flow[i][j]-flow[j][i] for i,j in E],dtype=np.int64)
        expected=np.zeros(r*r,dtype=np.int64);expected[sites]=c
        assert np.array_equal(B@f,expected)
        peak=max(peak,int(abs(f).max()))
        signs=np.where(np.arange(44)[:,None]<22+f,1,-1)
        assert np.array_equal(signs.sum(axis=0),2*f)
    X=np.array(list(product(range(2),repeat=16)),dtype=np.int64)
    scores=X@C.T
    assert np.array_equal((scores*scores).sum(axis=1),((4*X-(X@S)[:,None])**2).sum(axis=1))
    n=X.sum(axis=1)
    assert np.all(16*abs(scores).max(axis=1)**2>=n*(16-n))
    assert np.all(abs(scores).max(axis=1)[(n>=4)&(n<=12)]>=2)
    print('Walsh and dyadic sums q=4,16. Checked',len(X),'anchor patterns and all',len(C),'integer routes. Largest observed load',peak)
    # Distribute one unit per tile to the tile mean and recover it by binary digits.
    F0=np.zeros(len(E),dtype=np.int64); edges={e:k for k,e in enumerate(E)}
    for root in sites:
        for x,y in product(range(b),repeat=2):
            i=root
            for step in [r]*x+[1]*y:
                F0[edges[i,i+step]]+=1;i+=step
    assert abs(F0).max()<=b*b
    ex=-np.ones(len(V),dtype=np.int64);ex[sites]+=b*b
    assert np.array_equal(B@F0,ex)
    m=20; D=1<<m
    dig=((F0+b*b)*D//(2*b*b)).clip(max=D-1)
    digits=[np.where((dig>>(m-j))&1,1,-1) for j in range(1,m+1)]
    recovered=sum(row*(1<<(m-j)) for j,row in enumerate(digits,1))-1
    assert abs(recovered*b*b-F0*D).sum()*100<D*b*b

def haar():
    r=4;V,E,B=square(r)
    A=balanced(16);P=[];Z=[]
    for l in [4,2]:
        for i,j in product(range(0,r,l),repeat=2):
            for h,v in [(1,0),(0,1),(1,1)]:
                a=np.array([((1 if x-i<l//2 else -1)**h)*((1 if y-j<l//2 else -1)**v)*(r//l)
                     if i<=x<i+l and j<=y<j+l else 0 for x,y in V],dtype=np.int64)
                f=np.zeros(len(E),dtype=np.int64)
                for t,(u,w) in enumerate(E):
                    x,y=V[u]
                    if h and w-u==r:f[t]=sum(a[y:u+1:r])
                    elif not h and w-u==1:f[t]=sum(a[x*r:u+1])
                assert np.array_equal(B@f,a) and abs(f).max()<=r
                P.append(a)
    P=np.array(P)
    assert np.array_equal(P@P.T,16*np.eye(15,dtype=np.int64))
    assert np.array_equal(((A@P.T)**2).sum(axis=1),A.sum(axis=1)*(16-A.sum(axis=1)))
    print('Haar flows exact, balanced Parseval identities',len(A))
    for K in range(1,8):
        for vals in product(range(3),repeat=5):
            X=sorted(vals,reverse=True);M=sum(X[:K]);v=sum(x*x for x in X[K:])
            if M*M<K*v:assert all(K*x*x<=v for x in X[K:])
            # Rademacher fourth moment and lower-tail bound.
            y=[sum(a*b for a,b in zip(X,s)) for s in product((-1,1),repeat=5)]
            var=sum(x*x for x in X)
            assert sum(z*z for z in y)==32*var
            assert sum(z**4 for z in y)<=96*var**2
            if var:assert sum(z>0 and 4*z*z>=var for z in y)>=3

def fine_scales():
    V,E,B=square(4)
    A=balanced(16);cross=abs(A@B).sum(axis=1)
    seen=set();first=0
    # B0=2, each translated tile has 1,2 or 4 sites, use denominator 4 throughout.
    power=np.zeros(len(A),dtype=np.int64)
    for h,k in product(range(2),repeat=2):
        tile={}
        for i,(x,y) in enumerate(V):tile.setdefault(((x-h)//2,(y-k)//2),[]).append(i)
        delta=[]
        for T in tile.values():
            assert 4%len(T)==0
            seen.update((i,j) for i,j in E if i in T and j in T)
            delta.append(A[:,T[0]]*4-(A[:,T].sum(axis=1)*(4//len(T))))
        z=np.array(delta).T
        dim=1<<(len(tile)-1).bit_length()
        H=np.array([[(-1)**((i&j).bit_count()) for j in range(len(tile))] for i in range(dim)])
        assert np.array_equal(H.T@H,dim*np.eye(len(tile),dtype=np.int64))
        assert np.all(abs(z@H.T).max(axis=1)**2>=(z*z).sum(axis=1))
        power+=(z*z).sum(axis=1)
    assert seen==set(E) and np.all(cross<=8*power)
    print('Linear-list endpoint, all translated fine-scale boundary checks',len(A))

def routing_trees():
    # All three-way surjections on the 2x2 grid, both path and Steiner-star.
    V,E,B=square(2);tests=0
    for labels in product(range(3),repeat=4):
        if len(set(labels))!=3:continue
        R=np.array([B[np.array(labels)==j].sum(axis=0) for j in range(3)])
        assert np.all(R.sum(axis=0)==0)
        assert (R*R).sum()==2*sum(labels[i]!=labels[j] for i,j in E)
        for edges in [[(0,1),(1,2)],[(3,0),(3,1),(3,2)]]:
            n=max(max(e) for e in edges)+1
            data=np.vstack([R,np.zeros((n-3,len(E)),dtype=int)])
            sub=data.copy()
            for a,b in reversed(edges):sub[a]+=sub[b]
            for w in product((-1,1),repeat=n):
                z=np.array(w)[:,None]*np.arange(1,len(E)+1)
                assert (data*z).sum()==sum((sub[b]*(z[b]-z[a])).sum() for a,b in edges)
                tests+=1
    print('Weighted tree identity specializations',tests)
    for x in range(128):
        a=F(x,128);g=(1-a)/128
        assert 1-5*g>a+8*g and a/2+10*g<F(1,2)
        assert (2/(2-a)>F(3,2))==(a>F(2,3))
    print('Exponent checks OK')
if __name__=='__main__':
    line_optima(2);line_optima(3);anchors();haar();fine_scales();routing_trees()
