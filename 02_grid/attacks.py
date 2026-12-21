"""Finite adversarial tests for (8), (11) and (12). No fitted constants."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, isqrt
from random import Random


def balanced_sets(n):
    for size in range((n+2)//3,2*n//3+1):
        yield from ((0,)+s for s in combinations(range(1,n),size-1))


def edges(r):
    return ([(i,i+1) for i in range(r*r) if i%r<r-1]+
            [(i,i+r) for i in range(r*r-r)])


def linear_cases():
    # A two-point placement with signed capacities has exactly D(0)/W = |R|.
    # Enumerate orientations in Gray order. The cut scan is independent of grouping.
    for r in (2,3):
        n=r*r
        E=edges(r)
        A=list(balanced_sets(n))
        hist=Counter()
        charges=set()
        g=[0]*n
        for s,t in E:
            g[s]+=1
            g[t]-=1
        for serial in range(1<<len(E)):
            if serial:
                index=(serial & -serial).bit_length()-1
                i,j=E[index]
                change=2 if (serial^(serial>>1))>>index&1==0 else -2
                g[i]+=change
                g[j]-=change
            assert sum(g)==0 and max(map(abs,g))<=4
            charges.add(tuple(g))
            hist[sum(sum(g[i] for i in a)==0 for a in A)]+=1
        print(f"parallel r={r} orientations={sum(hist.values())} charge vectors={len(charges)} "
              f"zero-saving unordered cuts range=[{min(hist)},{max(hist)}] of {len(A)}")
        assert min(hist)>0
    # With equal widths the scalar estimates of (9) can all hold while (11)
    # at zero fails on this PARTICULAR cut. The quantified existence is separate.
    for r in (4,8,16,32,64,128,256):
        n=r*r
        crossing=[(i,j) for i,j in edges(r) if i<n//2<=j]
        bias=sum(1 if k<r//2+1 else -1 for k in range(len(crossing)))
        assert bias==2 and sum((1 if i<n//2 else -1)+(1 if j<n//2 else -1)
                               for i,j in edges(r))==0
    print("single-cut trap: balanced horizontal split, D(0)/W=2, Q=J=0, seven even sides")
    # Unequal widths. Tree flows on the horizontal rows and left spine.
    for r in (2,3,4):
        n=r*r
        E=edges(r)
        for delta in (F(1,2),F(1,11),F(1,4096)):
            g=[F(0)]*n
            for i,j in E:
                size=(r-j%r if j==i+1 else (n-j if j%r==0 else 0))
                mu=1+delta*size/n
                assert 1<=mu<=1+delta
                g[i]+=mu
                g[j]-=mu
            vals=[]
            for a in balanced_sets(n):
                v=sum(g[i] for i in a)
                assert (v-delta*(n-len(a))/n).denominator==1
                vals.append(abs(v)/delta)
            assert min(vals)>=F(1,3)
        print(f"perturbed spanning tree r={r} trials={3*len(vals)} minimum |R|/delta={min(vals)}")


def exact_hubs():
    # The four corners are at integer distances 6,8,10. Their center is
    # at distance 5. All 4-multiset medians have elementary dual certificates.
    points=((0,0),(6,0),(0,8),(6,8),(3,4))
    dist=[[isqrt((x-a)**2+(y-b)**2) for x,y in points] for a,b in points]
    med={}
    for ids in product(range(4),repeat=4):
        i,j,k,l=ids
        hub=4 if len(set(ids))==4 else next(v for v in ids if ids.count(v)>=2)
        primal=sum(dist[hub][h] for h in ids)
        dual=max(dist[i][j]+dist[k][l],dist[i][k]+dist[j][l],dist[i][l]+dist[j][k])
        assert primal==dual
        med[ids]=(hub,primal)
    # Precompute integer incidence terms. u is scaled by 5, t by 400.
    # The projector numerator w w^T uses the length-five perpendicular w.
    terms={}
    for i,j,axis,sign,plus,minus in product(range(4),range(4),(1,-1),(1,-1),range(5),range(5)):
        p=points[i]
        l=dist[i][j]
        if l:
            u,v=((a-b)*5//l for a,b in zip(p,points[j]))
        else:
            u,v=axis*5,0
        assert u*u+v*v==25
        t=min(400,14400//(l*l)) if l else 400
        assert F(t,400)==(min(1,F(36,l*l)) if l else 1)
        P,Q=points[plus],points[minus]
        z=plus if sign==1 else minus
        a,b=p[0]-points[z][0],p[1]-points[z][1]
        slack=5*dist[i][z]-u*a-v*b
        Wres=u*b-v*a
        Wcenter=u*(2*p[1]-P[1]-Q[1])-v*(2*p[0]-P[0]-Q[0])
        Wy=u*(P[1]-Q[1])-v*(P[0]-Q[0])
        assert slack>=0 and Wres**2<=10*slack*dist[i][z]
        terms[i,j,axis,sign,plus,minus]=(slack,sign*(u*(P[0]-Q[0])+v*(P[1]-Q[1])),
            t*Wres**2,t*Wcenter**2,t*Wy**2,2*sign*t*Wcenter*Wy,
            -v*sign*t*Wres,u*sign*t*Wres,t*t*dist[i][z])
    inc=(0,1,0,2,1,3,2,3)
    splits=[tuple(1 if i in a else -1 for i in inc) for a in map(set,balanced_sets(4))]
    tested=good=bad=singular=0
    best=-1000
    best_ids=None
    for ids in product(range(4),repeat=8):
        T=sum(dist[ids[i]][ids[i+1]] for i in range(0,8,2))
        worst=1000
        for signs in splits:
            p,cp=med[tuple(v for v,s in zip(ids,signs) if s==1)]
            q,cq=med[tuple(v for v,s in zip(ids,signs) if s==-1)]
            saving=T-cp-cq
            worst=min(worst,saving)
            S,twiceR,energy,F4,Y2,mixed,rx,ry,length=map(sum,zip(*(
                terms[ids[i],ids[i^1],1-i%2*2,signs[i],p,q] for i in range(8))))
            assert 10*saving==twiceR-2*S
            assert 4*energy==F4+Y2-mixed
            assert energy<=40000*S
            assert rx*rx+ry*ry<=250*S*length
            if 2*abs(mixed)<=F4+Y2:
                assert F4+Y2<=8*energy
                good+=1
            if F4+Y2>8*energy:
                bad+=1
                singular+=int(S==0)
            tested+=1
        if worst>best:
            best,best_ids=worst,ids
    assert tested==196608 and good>0 and singular>0
    print(f"all rectangle placements={4**8} certified optimal cut objectives={tested} "
          f"largest min D(0)={best} first witness={best_ids}")
    print(f"mixed-term absorption condition met={good} failures with condition=0 "
          f"failures if dropped={bad} of which zero slack={singular}")


def shells():
    # Enumerate the exact shell and the quotient by ALL whole-box flips.
    # No independence between vertices is assumed.
    rng=Random(719)
    n=12
    blocks=((0,1,4,5),(2,3,6,7),(8,9),(10,11))
    E=[(i,j) for i in range(n) for j in range(i+1,n)
       if j==i+4 or (j==i+1 and i%4!=3)]
    sets=0
    for case in range(12):
        vec=[[0]*3 for _ in range(n)]
        for i,j in E:
            a=[rng.randrange(-7,8) for _ in range(3)]
            if case==0:
                a=[1,0,0]
            if case==1:
                a=[0,0,0]
            for h in range(3):
                vec[i][h]+=a[h]
                vec[j][h]-=a[h]
        base=[rng.choice((-1,1)) for _ in range(n)]
        def val(x):
            return sum(sum(x[i]*vec[i][h] for i in b)**2 for b in blocks for h in range(3))
        mass=sum(z*z for row in vec for z in row)
        for j in range(n+1):
            s=0
            orbits=Counter()
            mean=val(base)*n*(n-1)+4*j*(n-j)*(mass-val(base))
            for I in combinations(range(n),j):
                x=tuple(-a if i in I else a for i,a in enumerate(base))
                sq=val(x)
                s+=sq
                if sq*n*(n-1)<=2*mean:
                    canonical=tuple(x[i]*x[b[0]] for b in blocks for i in b)
                    orbits[canonical]+=1
                sets+=1
            assert s*n*(n-1)==mean*comb(n,j)
            assert 2*sum(orbits.values())>=comb(n,j)
            assert max(orbits.values())<=2**len(blocks)
            assert 2*len(orbits)*2**len(blocks)>=comb(n,j)
    print(f"fixed-count flips={sets} shells=156, moments and full-box preimage bounds exact")


def split_zero(vals, ids):
    # Repeated states in the opposite-sign partial sum walk yield a short
    # zero subsum without searching subsets. All original identities are kept.
    left=list(ids)
    assert sum(vals[i] for i in left)==0
    while left:
        state=0
        seen={0:0}
        path=[]
        while True:
            k=next(j for j,i in enumerate(left) if state==0 or vals[i]*state<0)
            idx=left.pop(k)
            path.append(idx)
            state+=vals[idx]
            if state in seen:
                start=seen[state]
                left.extend(path[:start])
                group=path[start:]
                assert sum(vals[i] for i in group)==0
                yield group
                break
            seen[state]=len(path)


def parity_groups():
    rng=Random(1817)
    cases=removed=even=0
    for D,r,a in product((1,2,3,7),(8,17,32,47),(2,4,6)):
        g=[0]*(r*r)
        # q_e is a surrogate for angular defect, eps is in fixed units.
        eps=[0]*(r*r)
        q=[]
        for i,j in edges(r):
            k=rng.randint((D+1)//2,2*D)*rng.choice((-1,1))
            g[i]+=k
            g[j]-=k
            w=rng.choice((0,0,0,0,0,0,1,512))
            e=rng.randint(-2*w,2*w)
            eps[i]+=e
            eps[j]-=e
            q.append((i,j,w))
        def tile(i,x,y):
            return ((i//r+x)//a,(i%r+y)//a)
        cost,x,y=min((sum(w for i,j,w in q if tile(i,x,y)!=tile(j,x,y)),x,y)
                     for x,y in product(range(a),repeat=2))
        lam=2*sum(w for i,j,w in q)
        assert 2*cost*a<=lam
        tiles=defaultdict(list)
        for i in range(r*r):
            tiles[tile(i,x,y)].append(i)
        G={b:sum(g[i] for i in t) for b,t in tiles.items()}
        assert max(map(abs,G.values()))<=8*D*a
        blocks=list(split_zero(G,tiles))
        coverage=[]
        total=0
        for bs in blocks:
            assert len(bs)<=16*D*a+1
            ids=[i for t in bs for i in tiles[t]]
            coverage.extend(ids)
            total+=abs(sum(eps[i] for i in ids))
            groups=list(split_zero(g,ids))
            assert max(map(len,groups))<=16*D+1
            basis={}
            reserve=set()
            parity=0
            for l,group in enumerate(groups):
                if any(abs(eps[i])*r*r>12*lam for i in group):
                    reserve.add(l)
                    continue
                pat=0
                for i in group:
                    pat^=1<<(g[i]+8*D)
                parity^=pat
                code=1<<l
                while pat:
                    top=pat.bit_length()
                    if top not in basis:
                        basis[top]=(pat,code)
                        break
                    mask,c=basis[top]
                    pat^=mask
                    code^=c
            take=0
            while parity:
                mask,c=basis[parity.bit_length()]
                parity^=mask
                take^=c
            assert take.bit_count()<=16*D+1
            reserve.update(l for l in range(len(groups)) if take>>l&1)
            rest=defaultdict(list)
            signs={i:1 for i in ids}
            for l,group in enumerate(groups):
                if l not in reserve:
                    for i in group:
                        rest[g[i]].append(i)
                else:
                    removed+=len(group)
            for row in rest.values():
                assert len(row)%2==0
                even+=len(row)
                rng.shuffle(row)
                for i in row[:len(row)//2]:
                    signs[i]=-1
            assert sum(signs[i]*g[i] for i in ids)==0
            assert abs(sum((signs[i]-1)*eps[i] for i in ids))*r*r<=24*len(ids)*lam
        assert total*a<=2*lam and sorted(coverage)==list(range(r*r))
        cases+=1
    assert even and removed
    print(f"tile and parity certificates={cases} reserved vertices={removed} freely paired={even}")


def rounding():
    # Exact rational escape direction by weighted Gram-Schmidt inside ker P.
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y,strict=True))
    def kernel(P,free):
        pivots={}
        for row in P:
            b={j:F(row[j]) for j in free}
            for j,old in pivots.items():
                b={i:b[i]-b[j]*old[i] for i in free}
            for j in free:
                if b[j]:
                    pivots[j]={i:b[i]/b[j] for i in free}
                    break
        for j in free:
            if j in pivots:
                continue
            z=[F(i==j) for i in range(len(P[0]))]
            for i,old in reversed(list(pivots.items())):
                z[i]=-sum(a*z[t] for t,a in old.items())
            assert all(dot(row,z)==0 for row in P)
            yield z
    rng=Random(2239)
    frozen=trials=zeros=interior=0
    for k,n,case in product((1,2,3),(4,7,10),range(8)):
        R=[[rng.randint(-1,1) for i in range(n)] for _ in range(3)]
        P=[[rng.randint(-3,3) for i in range(n)] for _ in range(k)]
        if case==1:
            R=[[0]*n]
        if case==2:
            P=[[1]*n]*k
            R=[[1]*n]*3
        if case==3:
            P=[[0]*n for _ in range(k)]
        if case==4:
            R=[[0]*(n//2)+[1]*(n-n//2)]
        x=[F(0)]*n
        weights=[dot(c,c) for c in zip(*R)]
        def diag(y,z):
            return sum(w*i*j for w,i,j in zip(weights,y,z))
        def energy(rows,z):
            return sum(dot(t,z)**2 for t in rows)
        def phi(z):
            return energy(R,z)-2*diag(z,z)
        while True:
            free=[i for i,t in enumerate(x) if abs(t)<1]
            if len(free)<=2*k:
                break
            basis=[]
            for direction in kernel(P,free):
                z=direction
                for q in basis:
                    c=diag(q,z)/diag(q,q)
                    z=[a-c*b for a,b in zip(z,q)]
                if phi(z)<=0:
                    break
                basis.append(z)
            assert phi(z)<=0 and any(z) and energy(P,z)==0
            zeros+=int(diag(z,z)==0)
            hits=[(t-x[i])/z[i] for i in free if z[i] for t in (-1,1)]
            lo=max(t for t in hits if t<0)
            hi=min(t for t in hits if t>0)
            xleft,xright=([v+t*a for v,a in zip(x,z)] for t in (lo,hi))
            assert hi*phi(xleft)-lo*phi(xright)<=(hi-lo)*phi(x)
            y=min((xleft,xright),key=phi)
            assert phi(y)<=phi(x) and energy(P,y)==0 and max(map(abs,y))==1
            assert sum(abs(t)<1 for t in y)<len(free)
            x=y
            frozen+=1
        interior+=sum(0<abs(t)<1 for t in x)
        Pvar=sum((1-x[i]**2)*sum(row[i]**2 for row in P) for i in free)
        Rvar=energy(R,x)+sum((1-x[i]**2)*weights[i] for i in free)
        assert Rvar<=3*sum(weights)
        total=Sp=Sr=success=F(0)
        for outcome in product((-1,1),repeat=len(free)):
            y=x.copy()
            mass=F(1)
            for i,t in zip(free,outcome):
                y[i]=t
                mass*=(1+x[i]*t)/2
            ep,er=energy(P,y),energy(R,y)
            Sp+=ep*mass
            Sr+=er*mass
            total+=mass
            if ep<=4*Pvar and er<=4*Rvar:
                success+=mass
        assert (total,Sp,Sr)==(1,Pvar,Rvar) and success>=F(1,2)
        trials+=1
    assert zeros>0 and interior>0
    print(f"exact kernel rounding cases={trials} steps={frozen} null steps={zeros} "
          f"fractional final coordinates={interior}, all residual outcomes checked")


def run():
    rounding()
    shells()
    exact_hubs()
    linear_cases()
    parity_groups()
