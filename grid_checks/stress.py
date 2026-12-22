"""Stress the estimates where a wrong quantifier, parity, or scale would change the claim."""
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement
from collections import Counter
import sympy as s
import numpy as np
from slabs_and_metrics import tree_factor

def profiles():
    # Critical exponents as exact identities, including the inverse scale for log factors.
    a,b,c=s.symbols('a b c', real=True)
    D=2/(2-a)
    assert s.simplify(1+D*a/2-D)==0
    assert s.solve(s.Eq(D,s.Rational(3,2)),a)==[s.Rational(2,3)]
    assert s.solve(s.Eq(3*b/4,-s.Rational(5,4)),b)==[-s.Rational(5,3)]
    assert s.solve(s.Eq(3*b/4,-s.Rational(3,4)),b)==[-1]
    assert s.solve(s.Eq(3*c/4,-s.Rational(1,2)),c)==[-s.Rational(2,3)]
    g=(1-a)/128
    for p in [1-5*g-(a+8*g),1-(a+9*g),s.Rational(1,2)-(a/2+10*g),
              1-g-(1-6*g),a/2+7*g-(2*g+(a+9*g)/2)]:
        assert s.simplify(p/g).is_positive
    print('symbolic critical powers and partial-coloring margins checked')

def signed_paths():
    # Exact heavy matching: include unequal heavy magnitudes, strict and tied cases.
    vals=(-9,-7,-6,-1,0,1,6,7,9)
    success=0
    for n in range(4,9):
        for X0 in combinations_with_replacement(vals,n):
            if sum(X0):continue
            X=X0
            if sum(x>6 for x in X)<sum(x< -6 for x in X):X=tuple(-x for x in X)
            a=sum(x>6 for x in X);b=sum(x< -6 for x in X)
            for q in [Q(1,3),Q(3,8),Q(11,24),Q(1,2)]:
                delta=max(0,q*(a-b)-(a-b)//2)
                assert delta<=q
                # Exact common-offset rounding, tested on each constant interval.
                lo=q*a-delta;hi=q*b
                endpoints=sorted({Q(0),Q(1),1-lo%1,1-hi%1})
                mass=0;A=B=0
                for u,v in zip(endpoints,endpoints[1:]):
                    x,y=int(u+lo),int(u+hi)
                    assert 0<=x<=a and 0<=y<=b and x-y<=(a-b)//2
                    mass+=v-u;A+=(v-u)*x;B+=(v-u)*y
                assert mass==1 and A==lo and B==hi
            for subset in combinations(range(n),n//2):
                init=sum(X[i] for i in subset)
                if init<=3:continue
                d=[z if i not in subset else -z for i,z in enumerate(X)]
                pos=[z for z in d if z>6];neg=[z for z in d if z< -6]
                if len(pos)<len(neg):continue
                # Deliberately use the smallest positive changes on the most negative ones.
                pos.sort();neg.sort()
                changes=[a+b for a,b in zip(pos,neg)]+pos[len(neg):]+[x for x in d if abs(x)<=6]
                assert min(changes)>=-6 and sum(changes)==-2*init
                for order in [sorted(changes),sorted(changes,reverse=True)]:
                    walk=[init]
                    for x in order:walk.append(walk[-1]+x)
                    assert min(map(abs,walk))<=3
                success+=1
    print('unequal heavy path instances',success)

def branch_stress():
    # Exact numerator arithmetic. The three trees have radial coefficients 1,2,2 in
    # units 1/3. Probe every branch triple for each orientation of this and other radii.
    rng=np.random.default_rng(379)
    dirs=[(1,2,2),(2,1,2),(2,2,1),(3,0,0),(0,3,0),(0,0,3)]
    trials=0;best=Q(0)
    for run in range(100):
        n=12
        a=np.array([dirs[k] for k in rng.integers(0,3,size=n//2).repeat(2)],dtype=np.int64)
        labs=rng.integers(0,4,size=(n,3))
        reps=[]
        for j in range(3):
            z=np.array(tree_factor(list(a[:,j]),list(labs[:,j])),dtype=np.int64)
            z=np.pad(z,((0,0),(0,4-z.shape[1])))
            assert np.all((z*z).sum(axis=1)<=2*a[:,j]**2)
            reps.append(z)
        branches=np.array(list(product(range(4),repeat=3)))
        tests=np.vstack([branches]*len(dirs))
        b=np.repeat(np.array(dirs),len(branches),axis=0)
        t=sum(b[:,j,None]*reps[j][:,tests[:,j]].T for j in range(3))
        assert abs(t).max()<=9
        deficit=(81-t*t).sum(axis=1)
        ref=int(deficit.argmin());sg=np.where(t[ref]>=0,1,-1)
        orient=np.where((b*b[ref]*np.where(tests==tests[ref],1,-1)).sum(axis=1)>=0,1,-1)
        gap=9*(9-orient[:,None]*sg*t).sum(axis=1)
        assert np.all(gap<=100*deficit)
        for x,y in zip(gap,deficit):
            if y:best=max(best,Q(int(x),int(y)))
        trials+=len(t)
    print('product-tree direction comparisons',trials,'largest observed (4) ratio',best)
    # A counterexample to dropping the tree correction completely.
    # One segment through the root, opposite rays mapped to orthogonal axes.
    # True derivative is -1 and true distance is exactly 1+u.
    # Retaining the derivative but adding a strictly positive transverse penalty fails.
    u=Q(1,2)
    root=Q(0);terminal=Q(1);hub=-u
    def branch(x):return (max(Q(0),x),max(Q(0),-x))
    x=branch(terminal);y=branch(hub)
    true_gain=abs(terminal-root)-abs(terminal-hub)
    first_order=-u
    penalty=(sum(t*t for t in y)-sum(v*w for v,w in zip(x,y))**2)/8
    assert true_gain>first_order-penalty and true_gain==first_order
    print('naive orthogonal branch curvature bound rejected on opposite rays')

def expectation():
    # Check the categorical cyclic-increment covariance on every fixed-size shell.
    n=7;k=3;start=np.array([0,1,2,1,1,0,2])
    for m in range(n+1):
        flips=np.array([[int(i in A) for i in range(n)] for A in combinations(range(n),m)])
        B=len(flips)
        for c in range(k):
            y=((start+flips)%k==c).astype(np.int64)
            z=((start+1)%k==c).astype(np.int64)-(start==c).astype(np.int64)
            assert np.array_equal(n*y.sum(axis=0),B*(n*(start==c)+m*z))
            center=n*y-(n*(start==c)+m*z)
            assert np.array_equal((n-1)*center.T@center,B*m*(n-m)*(n*np.eye(n,dtype=np.int64)-1)*np.outer(z,z))
    print('three-color fixed-shell covariance exact for every shell on seven sites')
if __name__=='__main__':
    profiles();signed_paths();branch_stress();expectation()
