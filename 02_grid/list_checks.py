"""Exact finite audits for the common-cut argument in G-list."""
from itertools import product,combinations
from random import Random
from collections import defaultdict


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def signed(sign,rows):
    return tuple(dot(sign,c) for c in zip(*rows))


def sq(x):
    return dot(x,x)


def cov(rows):
    # Compute the trace of the squared operator in feature coordinates.
    cols=list(zip(*rows))
    return sum(dot(x,y)**2 for x in cols for y in cols)


def lists():
    rng=Random(10709)
    tests=partial=0
    for n,k in ((7,2),(8,2),(10,3),(11,3)):
        for case in range(6):
            low=[(1,rng.randrange(-2,3)) for _ in range(n)]
            arrays=[]
            for j in range(k):
                mode=(case+j)%6
                if mode==0:
                    rows=[(0,0)]*n
                elif mode==1:
                    rows=[(i+1,1,-i) for i in range(n)]
                elif mode==2:
                    rows=[(int(i==j),) for i in range(n)]
                elif mode==3:
                    rows=[tuple(int(i==t) for t in range(n)) for i in range(n)]
                else:
                    rows=[tuple(rng.randint(-3,3) for _ in range(5)) for i in range(n)]
                arrays.append(rows)
            masses=[sum(map(sq,rows)) for rows in arrays]
            sums=[0]*k
            second=[0]*k
            cells=defaultdict(list)
            for signs in product((-1,1),repeat=n):
                observed=[]
                for j,rows in enumerate(arrays):
                    energy=sq(signed(signs,rows))
                    observed.append(energy)
                    sums[j]+=energy
                    second[j]+=(energy-masses[j])**2
                    tests+=1
                if all(x<=4*m for x,m in zip(observed,masses)):
                    cells[signed(signs,low)].append(signs)
            for j,rows in enumerate(arrays):
                assert sums[j]==masses[j]<<n
                var=4*sum(dot(x,y)**2 for x,y in combinations(rows,2))
                assert second[j]==var<<n
                assert var==2*(cov(rows)-sum(sq(x)**2 for x in rows))
            family=max(cells.values(),key=len)
            x=family[0]
            violations=[0]*(k+1)
            # Check the union estimate against the entire sign cube, and test
            # separation only when its exact finite premise holds.
            for same in product((0,1),repeat=n):
                violations[-1]+=int(4*sum(same)>3*n)
                for j,rows in enumerate(arrays):
                    rest=sum(sq(a)*c for a,c in zip(rows,same))
                    violations[j]+=int(4*rest>3*masses[j])
            # Only large, diffuse arrays are constrained in the lemma.
            active=[j for j,r in enumerate(arrays) if violations[j]*12<len(family)]
            need=sum(violations[j] for j in active)+violations[-1]
            hits=0
            for y in family:
                z=tuple((a-b)//2 for a,b in zip(x,y))
                assert signed(z,low)==(0,0)
                assert all(sq(signed(z,r))<=4*m for r,m in zip(arrays,masses))
                if 4*z.count(0)>3*n:
                    continue
                if all(4*sum(sq(row) for a,row in zip(z,arrays[j]) if a==0)<=3*masses[j]
                       for j in active):
                    hits+=1
            assert need>=len(family) or hits
            partial+=hits
    assert partial>0
    print(f"list moments={tests} two independent variance formulas, valid partial signs={partial}")


def adaptive_grid():
    # W=2 for antipodal parallel terminals. Compare a fixed list
    # with an unrestricted cut-dependent choice.
    # Take an exact 3 by 3 grid with every orientation as an independent row.
    E=[(i,j) for i in range(9) for j in range(i+1,9)
       if j-i==3 or (j-i==1 and i//3==j//3)]
    cuts=[(0,)+a for k in (2,3,4,5) for a in combinations(range(1,9),k)]
    C=[[int(i in A)-int(j in A) for i,j in E] for A in cuts]
    best=[0]*len(cuts)
    zeros=[]
    witnesses={}
    for row in product((-1,1),repeat=len(E)):
        vals=[abs(dot(row,c)) for c in C]
        best=[max(a,b) for a,b in zip(best,vals)]
        zeros.append(sum(1<<i for i,v in enumerate(vals) if v==0))
        witnesses[zeros[-1]]=''.join('+' if x==1 else '-' for x in row)
    assert all(v==sq(c) for v,c in zip(best,C)) and min(best)==3
    # A list of two at r=3 need not have a common exactly vanishing cut.
    # This is a warning against replacing asymptotic smallness by exact zero.
    unique=sorted(set(zeros))
    found=next(((x,y) for i,x in enumerate(unique) for y in unique[:i] if not x&y),None)
    assert found and all(found)
    print(f"3x3 unrestricted choice: {len(zeros)} orientations, {len(cuts)} cuts, "
          f"min best |R|={min(best)}, disjoint zero sets for {[witnesses[x] for x in found]}")


def run():
    lists()
    adaptive_grid()
