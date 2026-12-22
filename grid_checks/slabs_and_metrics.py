"""Exact support, Green matrix, width, and metric checks for Track 2. No simulation."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import factorial, log, ceil
from collections import Counter
import sympy as sp
import numpy as np

def binary_projection(n):
    bits=(n-1).bit_length()
    M=1<<bits
    def increment(i,active):
        carry=int(active);y=0
        for l in range(bits):
            b=(i>>l)&1
            y|=(b^carry)<<l
            carry=b&carry
        return y
    for i,active in product(range(M),range(2)):
        assert increment(i,active)==(i+active)%M
    # Local count chains implemented on integer bits.
    for row in product(range(2),repeat=n):
        ok=0
        for middle in product(range(2),repeat=n-1):
            c=(0,)+middle+(1,)
            ok+=all(c[i+1]==c[i]+row[i] for i in range(n))
        assert ok==int(sum(row)==1)
    # Given the words, use a permutation as the row and column count witness.
    # Enumerate all words without following a cycle to construct them.
    total=0
    for perm in permutations(range(n)):
        seen=set();j=0
        while j not in seen:seen.add(j);j=perm[j]
        if n<=5:
            count=0
            for z in product(range(M),repeat=n-1):
                u=(0,)+z
                count+=all(not b or u[b]==(u[i]+1)%M for i,b in enumerate(perm))
        else:
            # Independent consistency check via the sum of the word differences.
            # A non-root cycle cannot be longer than n-1, hence fails the modular sum.
            rest=set(range(n));count=1
            while rest:
                x=min(rest);part=set()
                while x not in part:
                    part.add(x);rest.remove(x);x=perm[x]
                if 0 not in part:count*=M if len(part)%M==0 else 0
        assert count==int(len(seen)==n)
        total+=count
    assert total==factorial(n-1)
    print('HC',n,'permutation tests',factorial(n),'unit multiplicities',total,
          'all words enumerated' if n<=5 else 'cycle consistency')

def slab(s,b,exhaust):
    V=list(product(range(s),range(s),range(b)))
    E=[(i,j) for i,j in combinations(range(len(V)),2) if sum(abs(x-y) for x,y in zip(V[i],V[j]))==1]
    d=len(V);m=len(E)
    B=sp.zeros(d,m)
    for a,(i,j) in enumerate(E):B[i,a]=1;B[j,a]=-1
    P=sp.eye(d)-sp.ones(d)/d
    F0=(B*B.T+sp.ones(d)/d).inv()*B
    assert F0*B.T==P
    G=F0.T*F0
    R=max(G.diagonal())
    # Scale by 2R so the completion along private axes has squared length at least 1/2.
    G1=G/(2*R)+sp.diag(*[1-x/(2*R) for x in G.diagonal()])
    assert all(t==1 for t in G1.diagonal())
    if exhaust:
        Q=B*G1*B.T
        Q0=P/(2*R)+B*sp.diag(*[1-x/(2*R) for x in G.diagonal()])*B.T
        assert Q==Q0
        D=int(sp.ilcm(*[int(x.q) for x in Q]))
        A=np.array([[1]+list(row) for row in product(range(2),repeat=d-1)
                      if d<=3*(sum(row)+1)<=2*d],dtype=np.int64)
        Y=np.array(Q*D,dtype=np.int64)
        assert max(abs(Y.flatten()))*d*d<2**60
        t=abs(A@np.array(B,dtype=np.int64)).sum(axis=1)
        a=A.sum(axis=1)
        y=(A*(A@Y)).sum(axis=1)
        p=int(R.p);q=int(R.q)
        assert np.all(y*(2*d*p)>=D*(a*(d-a)*q+d*p*t))
        print('slab',s,s,b,'max Green squared',R,'balanced cuts',len(y),'exact min score squared',F(int(y.min()),D))
    else:print('slab',s,s,b,'max Green squared',R,'matrix identity checked')

def width_checks():
    # Exact Gaussian width of a segment and a planar polygon via its perimeter.
    # E||g_2||=sqrt(pi/2); direction average of the support function = perimeter/(2*pi).
    pi=sp.pi
    assert sp.simplify(sp.sqrt(2*pi)*sp.sqrt(pi/2)/(2*pi)-sp.Rational(1,2))==0
    x=sp.symbols('x',positive=True)
    assert sp.simplify(sp.sqrt(2*pi)*2*sp.integrate(x*sp.exp(-x*x/2)/sp.sqrt(2*pi),(x,0,sp.oo)))==2
    assert sp.simplify(sp.sqrt(2*pi)*sp.sqrt(pi/2)*4*sp.sqrt(2)/(2*pi))==2*sp.sqrt(2)
    # Rademacher sums of test vectors, exact second moment and maxima.
    for n in range(2,9):
        rows=list(product((-1,1),repeat=n))
        assert sum(sum(t)**2 for t in rows)==n*2**n
        assert {max(abs(x) for x in row) for row in rows}=={1}
    print('Gaussian segment width 2 and diamond width 2 sqrt(2), Rademacher moments OK')

def artificial_metric():
    # A terminal per incidence of the 2x2 square and one ordered hub pair per cut.
    E=[(0,1),(0,2),(1,3),(2,3)]
    cuts=[set([0,i]) for i in [1,2,3]]
    n=8+2*len(cuts)
    D=np.full((n,n),2,dtype=int)
    np.fill_diagonal(D,0)
    for e,(i,j) in enumerate(E):
        D[2*e,2*e+1]=D[2*e+1,2*e]=4
        for k,A in enumerate(cuts):
            if (i in A)!=(j in A):
                for a,x in enumerate([i,j]):
                    for b in [0,1]:
                        u,v=2*e+a,8+2*k+b
                        D[u,v]=D[v,u]=1 if int(x in A)==b else 3
    for i,j,k in product(range(n),repeat=3):
        assert D[i,j]<=D[i,k]+D[k,j]
        assert max(abs(D[i,:]-D[j,:]))==D[i,j]
    for k,A in enumerate(cuts):
        cost=sum(D[2*e+a,8+2*k+int(x in A)] for e,p in enumerate(E) for a,x in enumerate(p))
        assert 16-cost==2*sum((i in A)!=(j in A) for i,j in E)
    print('Non-spectral example',n,'points, triangle and sup norm distances OK')

def tree_factor(m,labels):
    # Split each integer mass into tokens, pair opposite tokens or match the dominant class.
    B=max(labels)+1
    pool=[[i for i,l in enumerate(labels) if l==b for _ in range(m[i])] for b in range(B)]
    M=sum(m);j=max(range(B),key=lambda b:len(pool[b]))
    if 2*len(pool[j])>M:
        pairs=list(zip(pool[j],[i for b in range(B) if b!=j for i in pool[b]]))
    else:
        t=sum(pool,[]);assert len(t)%2==0
        pairs=zip(t[:M//2],t[M//2:])
    v=[[0]*B for _ in m]
    for i,l in enumerate(labels):v[i][l]=m[i]
    for i,k in pairs:
        assert labels[i]!=labels[k]
        v[i][labels[k]]-=1;v[k][labels[i]]-=1
    assert all(sum(x*x for x in a)<=2*b*b for a,b in zip(v,m))
    assert sum(sum(t)**2 for t in zip(*v))==max(0,2*len(pool[j])-M)**2
    return v

def cones():
    # A two-factor star product with different non-collinear radius vectors.
    # Each normalized profile has denominator 5.
    a=[3,4,3,4,3,4,3,4];b=[7-x for x in a]
    lab=[0,0,0,0,0,1,2,1];lab2=[0,1,2,1,2,0,1,2]
    va=tree_factor(a,lab);vb=tree_factor(b,lab2)
    tests=[]
    for u,v in [(5,0),(4,3),(3,4),(0,5)]:
        for i,j in product(range(3),repeat=2):
            t=[x[i]*u+y[j]*v for x,y in zip(va,vb)]
            for h in range(len(a)):
                actual=(1 if lab[h]==i else -1)*a[h]*u+(1 if lab2[h]==j else -1)*b[h]*v
                assert -25<=actual<=t[h]<=25
                # Lower bound on the square of the distance and on the projected penalty.
                D2=50-2*actual
                assert D2>=50-2*t[h]
                rhs=F(5)-F(t[h],5)+F(625-t[h]**2,500)
                assert D2>=rhs**2
            tests.append((sum(625-x*x for x in t),t,(u,v,i,j)))
    Q0,t0,r0=min(tests)
    signs=[1 if x>=0 else -1 for x in t0]
    for Q,t,(u,v,i,j) in tests:
        dot=(1 if i==r0[2] else -1)*u*r0[0]+(1 if j==r0[3] else -1)*v*r0[1]
        e=1 if dot>=0 else -1
        mismatch=sum(25-e*s*x for s,x in zip(signs,t))
        assert Q>=Q0 and mismatch*25<=100*Q
        assert sum((x-u)**2+(y-v)**2 for x,y in zip(a,b))*25<=2*Q
    print('Tree-product admissible directions',len(tests),'paired majorants, curvature, sign pattern OK')

if __name__=='__main__':
    for n in range(2,9):binary_projection(n)
    for a,b in [(2,1),(2,2),(3,1),(3,2),(3,3),(4,3)]:slab(a,b,a*a*b<=18)
    width_checks();artificial_metric();cones()
