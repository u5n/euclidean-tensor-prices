"""Finite projection certificate. Every port and wire is explicit."""
from collections import defaultdict, Counter
from itertools import permutations, product
from math import factorial


def network(n):
    tables = []
    ports = defaultdict(list)
    def add(tag,labels):
        i = len(tables)
        tables.append((tag,tuple(labels)))
        for label in labels:
            ports[label].append(i)
    for direction in range(2):
        for row in range(n):
            for pos in range(n):
                a = (row,pos) if direction==0 else (pos,row)
                labels = [('bit',*a)]
                if pos:
                    labels.append(('state',direction,row,pos))
                if pos+1<n:
                    labels.append(('state',direction,row,pos+1))
                add(('count',pos),labels)
    add(('pin',),[('bit',0,0)])
    for t,i,j in product(range(n),repeat=3):
        add(('weight',i,j),[('bit',t,i),('bit',(t+1)%n,j)])
    wires = []
    for label,ends in ports.items():
        if len(ends)==2:
            wires.append((*ends,label))
            continue
        assert label[0]=='bit' and len(ends)>=3
        chain = []
        for _ in range(len(ends)-2):
            chain.append(len(tables))
            tables.append((('copy',),(label,)*3))
        for u,v in zip(chain,chain[1:]):
            wires.append((u,v,label))
        for i,end in enumerate(ends):
            wires.append((end,chain[min(max(i-1,0),len(chain)-1)],label))
    return tables,wires


def validate_routes(tables,wires):
    used = defaultdict(list)
    centers = {(3*i+1,0):i for i in range(len(tables))}
    links = {}
    points = defaultdict(list)
    side = max(3*len(tables),len(wires)+1)
    def spoke(i,label,col):
        row = 3*i+len(used[i])
        used[i].append(label)
        start = (3*i+1,0)
        return [start]+([(row,0)] if start[0]!=row else [])+[(row,j) for j in range(1,col+1)]
    for col,(i,j,label) in enumerate(wires,1):
        left,right = spoke(i,label,col),spoke(j,label,col)
        x,y = left[-1][0],right[-1][0]
        step = 1 if x<y else -1
        path = left+[(t,col) for t in range(x+step,y,step)]+right[::-1]
        assert len(set(path))==len(path)
        for a,b in zip(path,path[1:]):
            link = tuple(sorted([a,b]))
            assert 0<=min(*a,*b) and max(*a,*b)<side
            assert sum(abs(u-v) for u,v in zip(a,b))==1 and link not in links
            links[link] = col
        for a,b,c in zip(path,path[1:],path[2:]):
            assert b not in centers
            points[b].append((a,c))
    crossings = 0
    for ((i,j),paths) in points.items():
        assert len(paths)<=2
        if len(paths)==2:
            assert all(a[0]+c[0]==2*i and a[1]+c[1]==2*j for a,c in paths)
            crossings+=1
    for i,(_,labels) in enumerate(tables):
        assert 1<=len(labels)<=3 and Counter(labels)==Counter(used[i])
    return side,crossings


def validate_monomials(n,tables):
    actual = Counter()
    for order in product(range(n),repeat=n):
        # Exactly one location per time step. No filtering on columns or start here.
        values = {('bit',t,i):int(order[t]==i) for t,i in product(range(n),repeat=2)}
        for direction,row,pos in product(range(2),range(n),range(1,n)):
            values['state',direction,row,pos] = sum(
                values[('bit',row,k) if direction==0 else ('bit',k,row)] for k in range(pos))
        monomial = []
        for tag,labels in tables:
            xs = [values[l] for l in labels]
            if max(xs)>1:
                break
            if tag[0]=='count':
                a = xs[1] if tag[1] else 0
                b = xs[-1] if tag[1]<n-1 else 1
                if a+xs[0]!=b:
                    break
            elif tag[0]=='pin' and xs!=[1]:
                break
            elif tag[0]=='weight' and xs==[1,1]:
                monomial.append(tag[1:])
            elif tag[0]=='copy':
                assert xs[0]==xs[1]==xs[2]
        else:
            actual[tuple(sorted(monomial))]+=1
    expected = Counter()
    for p in permutations(range(n)):
        i = 0
        orbit = set()
        while i not in orbit:
            orbit.add(i)
            i = p[i]
        if len(orbit)==n:
            expected[tuple(enumerate(p))]+=1
    assert actual==expected and len(actual)==factorial(n-1)
    assert set(actual.values())=={1}
    return len(actual)


def check_projection(n):
    tables,wires = network(n)
    side,crossings = validate_routes(tables,wires)
    assert side <= 20*n**3
    count = validate_monomials(n,tables)
    print(f"HC({n}): {count} unit coefficients, {len(tables)} nodes, {len(wires)} wires, "
          f"{crossings} crossings, side {side}")
