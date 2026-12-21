"""Exact finite periodic model of the wave and random-flip calculation.

A rational torus substitutes for the continuous annulus in the proof.
The reported bounds certify these finite covariance matrices only.
"""
from fractions import Fraction as Q
from itertools import product
from math import lcm


def positive_definite(a):
    """Schur elimination, tested with strict positive pivots."""
    if not a:
        return True
    if a[0][0]<=0:
        return False
    return positive_definite([[a[i][j]-a[i][0]*a[0][j]/a[0][0]
        for j in range(1,len(a))] for i in range(1,len(a))])


def check_period(edges,period):
    assert period%4==0
    points = list(product(range(3),repeat=2))
    radius = period//4
    freq = [(u,v,u*u+v*v) for u,v in product(range(-radius,radius+1),repeat=2)
            if 1<=u*u+v*v<=radius**2]
    scale = lcm(*(n for u,v,n in freq))
    mass = sum(scale//n for _,_,n in freq)
    # Sum over every frequency and phase, using common integer weights.
    m = len(edges)
    empirical = [[0]*m for _ in edges]
    predicted = [[0]*9 for _ in points]
    for u,v,n in freq:
        weight = scale//n
        pos = [(x*u+y*v)%period for x,y in points]
        for t in range(period):
            signs = [1 if (p+t)%period<period//2 else -1 for p in pos]
            diff = [(i,signs[a]-signs[b]) for i,(a,b) in enumerate(edges) if signs[a]!=signs[b]]
            for i,x in diff:
                for j,y in diff:
                    empirical[i][j] += weight*x*y
        # Phase autocorrelation of a centered square wave.
        for i,x in enumerate(pos):
            for j,y in enumerate(pos):
                distance = min((x-y)%period,(y-x)%period)
                predicted[i][j] += weight*(period-4*distance)
    for i,(a,b) in enumerate(edges):
        for j,(c,d) in enumerate(edges):
            assert empirical[i][j]==predicted[a][c]-predicted[b][c]-predicted[a][d]+predicted[b][d]
    cov = [[Q(x,period*mass) for x in row] for row in empirical]
    def certified(n):
        return positive_definite([[Q(n*int(i==j),8)-cov[i][j] for j in range(m)] for i in range(m)])
    lo,hi = 0,32*m+1
    while hi-lo>1:
        mid = (hi+lo)//2
        if certified(mid):
            hi=mid
        else:
            lo=mid
    assert certified(hi) and not certified(lo)
    print(f"torus={period} frequencies={len(freq)} phases={period} "
          f"edge covariance spectral norm in [{Q(lo,8)}, {Q(hi,8)})")


def check_flips(edges):
    # Compare exact second moments on disjoint boxes, including inter-box edges.
    vectors = [[0,0] for _ in range(9)]
    for j,(v,w) in enumerate(edges):
        for t,x in enumerate((j%5-2, j*j%7-3)):
            vectors[v][t]+=x
            vectors[w][t]-=x
    blocks = [[0,1,3,4],[2,5],[6,7],[8]]
    base = [1,-1,-1,1,1,-1,1,1,1]
    def moment(sign):
        return sum(sum(sign[i]*vectors[i][j] for i in block)**2
                   for block in blocks for j in range(2))
    mass = sum(x*x for v in vectors for x in v)
    for p in (Q(1,8),Q(1,4),Q(1,2)):
        total=0
        for flips in product((0,1),repeat=9):
            x = [(-1 if f else 1)*s for f,s in zip(flips,base)]
            total += p**sum(flips)*(1-p)**(9-sum(flips))*moment(x)
        assert total==(1-2*p)**2*moment(base)+4*p*(1-p)*mass
    print("box second moment: all 512 flip patterns at each of three rational probabilities")
