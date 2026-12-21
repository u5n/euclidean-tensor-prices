"""Exact finite checks for the graph geometry. No floating-point optimization."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, isqrt
from collections import Counter
from projection import check_projection
from waves import check_period, check_flips
from attacks import run as attack_estimates
from list_checks import run as list_checks


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


def scale(k,a):
    return tuple(k*x for x in a)


def vsum(items):
    return tuple(map(sum,zip(*items,strict=True)))


def norm2(x):
    return dot(x,x)


def root(v):
    v = Q(v)
    t = Q(isqrt(v.numerator),isqrt(v.denominator))
    assert t*t == v
    return t


def grid(r):
    return [(i,i+step) for i in range(r*r)
            for step in (1,r) if i+step < r*r and (step==r or i%r<r-1)]


def cuts(d):
    for k in range((d+2)//3,(2*d)//3+1):
        for xs in combinations(range(1,d), k-1):
            yield {0,*xs}


def inverse(mat):
    d = len(mat)
    a = [list(map(Q,row))+[Q(j==i) for j in range(d)] for i,row in enumerate(mat)]
    for i in range(d):
        k = next(j for j in range(i,d) if a[j][i])
        a[i],a[k] = a[k],a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(d):
            if i!=j:
                a[j] = list(sub(a[j],scale(a[j][i],a[i])))
    return [row[d:] for row in a]


def check_grid(r):
    d = r*r
    edges = grid(r)
    m = len(edges)
    lap = [[0]*d for _ in range(d)]
    for i,j in edges:
        lap[i][i]+=1
        lap[j][j]+=1
        lap[i][j]-=1
        lap[j][i]-=1
    green = inverse([[Q(x)+Q(1,d) for x in row] for row in lap])
    flows = [sub(green[i],green[j]) for i,j in edges]
    for (i,j),f in zip(edges,flows):
        assert sum(f)==0
        assert [dot(row,f) for row in lap] == [int(t==i)-int(t==j) for t in range(d)]
    m2 = 2*max(map(norm2,flows))
    pad2 = [1-norm2(f)/m2 for f in flows]
    assert min(pad2) == Q(1,2)
    hist = Counter()
    values = Counter()
    seen = set()
    for A in cuts(d):
        coeff = [int(i in A)-int(j in A) for i,j in edges]
        boundary = tuple(i for i,c in enumerate(coeff) if c)
        assert boundary not in seen
        seen.add(boundary)
        t = len(boundary)
        hist[t] += 1
        flow = vsum(scale(coeff[i],flows[i]) for i in boundary)
        assert flow == tuple(int(i in A)-Q(len(A),d) for i in range(d))
        v2 = norm2(flow)/m2+sum(pad2[i] for i in boundary)
        assert v2 >= Q(len(A)*(d-len(A)),d)/m2+Q(t,2)
        values[v2]+=1
    assert all(hist[t] <= comb(m,t) for t in hist)
    assert 2*sum(hist.values()) == sum(comb(d,k) for k in range((d+2)//3, 2*d//3+1))
    # h^2 = min ||a_A||^2/4. W <= sqrt(4*pi*ln(2m)).
    width = isqrt(13*(2*m-1).bit_length())+1
    def certificate(w):
        # Each D_A >= ||a_A||^2/(4m). Round powers down in the exponent.
        return sum(Q(2*count,1<<int(w*v/(4*m*width))) for v,count in values.items())
    lo,hi = 0,1
    while certificate(hi)>=1:
        hi *= 2
    while hi-lo>1:
        mid = (hi+lo)//2
        if certificate(mid)<1:
            hi = mid
        else:
            lo = mid
    assert certificate(hi)<1<=certificate(hi-1)
    print(f"r={r} unordered cuts={len(seen)} M^2={m2} min score^2={min(values)} "
          f"certified w={hi} sum upper bound={certificate(hi)}")


def perp(u,x):
    return sub(x,scale(dot(u,x),u))


def check_slack():
    # All distances between these points are 0, 3, 4 or 5.
    pts = [(0,0),(3,0),(0,4),(3,4)]
    edges = grid(2)
    count = 0
    for placement in [[(0,1),(0,2),(1,2),(3,3)],[(0,1),(2,3),(1,0),(3,2)]]:
        incidences = []
        T = 0
        for (i,j),(x,y) in zip(edges,placement):
            u = sub(pts[x],pts[y])
            dist = root(norm2(u))
            T += dist
            u = scale(1/dist,u) if dist else (Q(0),Q(1))
            weight = min(Q(1),Q(4)/(dist*dist)) if dist else Q(1)
            incidences.extend([(i,pts[x],u,weight),(j,pts[y],scale(-1,u),weight)])
        Qmat = [vsum(scale(t,perp(u,e)) for _,p,u,t in incidences) for e in [(1,0),(0,1)]]
        at = vsum(scale(t,perp(u,p)) for _,p,u,t in incidences)
        if Qmat[0][0]*Qmat[1][1] != Qmat[0][1]**2:
            m0 = tuple(dot(row,at) for row in inverse(Qmat))
        else:
            assert Qmat[0]==(0,0) and at[0]==0
            m0 = (0,at[1]/Qmat[1][1])
        assert tuple(dot(row,m0) for row in Qmat)==at
        for A in cuts(4):
            for plus,minus in product(pts,repeat=2):
                y = sub(plus,minus)
                center = scale(Q(1,2),vsum([plus,minus]))
                R = (0,0)
                residual = (0,0)
                S = cost = length = excess = base = 0
                for i,p,u,t in incidences:
                    sign = 1 if i in A else -1
                    h = sub(p,plus if i in A else minus)
                    a = root(norm2(h))
                    b = a-dot(u,h)
                    assert b>=0 and norm2(perp(u,h))<=2*b*a
                    cost += a
                    length += t*t*a
                    S += b
                    R = vsum([R,scale(Q(sign,2),u)])
                    residual = vsum([residual,scale(sign*t,perp(u,h))])
                    excess += t*norm2(perp(u,sub(p,center)))
                    base += t*norm2(perp(u,sub(p,m0)))
                assert T-cost==dot(R,y)-S
                assert norm2(residual)<=2*S*length
                delta = sub(center,m0)
                assert excess == base+dot(delta,[dot(row,delta) for row in Qmat])
                count += 1
    print("arbitrary-terminal slack and least squares:",count,"cases, including singular Q")


def check_transport():
    # Dual of (20). Compute the minimum-energy extension independently
    # by the inverse lattice Laplacian; include holes and long interactions.
    for r in (3,4,5,6):
        d=r*r
        E=grid(r)
        sites=[i for i in range(d) if (i//r+i%r)%2==0]
        paths={}
        load=Counter()
        divergence=[[Q(0)]*3 for _ in range(d)]
        mass=0
        for i,j in combinations(sites,2):
            mu=Q(1,1+abs(i-j))
            vec=(i%3-1,j%5-2,(i*j)%7-3)
            route=[]
            t=i
            while t%r!=j%r:
                u=t+(1 if t%r<j%r else -1)
                route.append((t,u))
                t=u
            while t!=j:
                route.append((t,t+r))
                t+=r
            mass+=mu*norm2(vec)
            for k,x in enumerate(vec):
                divergence[i][k]+=mu*x
                divergence[j][k]-=mu*x
            for a,b in route:
                e=min(a,b),max(a,b)
                assert e in E
                load[e]+=mu*len(route)
                paths[e]=vsum([paths.get(e,(0,0,0)),scale(mu if a<b else -mu,vec)])
        lap=[[Q(1,d)]*d for _ in range(d)]
        for i,j in E:
            lap[i][i]+=1
            lap[j][j]+=1
            lap[i][j]-=1
            lap[j][i]-=1
        green=inverse(lap)
        h=[vsum(scale(x,z) for x,z in zip(row,divergence)) for row in green]
        dual={(i,j):sub(h[i],h[j]) for i,j in E}
        def div(flow):
            v=[(0,0,0)]*d
            for (i,j),z in flow.items():
                v[i]=vsum([v[i],z])
                v[j]=sub(v[j],z)
            return list(map(list,v))
        assert div(paths)==div(dual)==divergence
        e1=sum(map(norm2,dual.values()))
        e2=sum(map(norm2,paths.values()))
        assert e1<=e2<=max(load.values())*mass
        assert e2==e1+sum(norm2(sub(paths.get(e,(0,0,0)),dual[e])) for e in E)
        print(f"lattice transport r={r} sites={len(sites)} holes={d-len(sites)} "
              f"routed paths={comb(len(sites),2)}, energy and divergence exact")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions")
    for side in (2,3,4):
        check_grid(side)
    check_slack()
    for period in (12,24,48):
        check_period(grid(3),period)
    check_flips(grid(3))
    attack_estimates()
    list_checks()
    check_transport()
    for a in range(2,6):
        check_projection(a)
    print("PASS. Finite certificates only. No inference about asymptotic constants.")
