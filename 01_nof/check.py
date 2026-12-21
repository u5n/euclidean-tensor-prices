"""Independent finite sanity checks for barriers.md. Standard library only."""
from itertools import product, combinations, permutations
from collections import Counter
from math import comb
from fractions import Fraction as Q
from orbit_checks import run as orbit_checks
from density_checks import run as density_checks


def mul(x, y, q):
    modulus = {4: 0b111, 8: 0b1011}[q]
    ans = 0
    while y:
        if y & 1:
            ans ^= x
        x <<= 1
        y >>= 1
        if x & q:
            x ^= modulus
    return ans


def eval_at(coeffs, x, q):
    z = 0
    for c in reversed(coeffs):
        z = mul(z, x, q) ^ c
    return z


def rank(rows):
    pivots = {}
    for a in rows:
        while a:
            p = a.bit_length()-1
            if p not in pivots:
                pivots[p] = a
                break
            a ^= pivots[p]
    return len(pivots)


def project(row, cols):
    return tuple(row[i] for i in cols)


def code_test(d, q):
    r = d//2
    words = {tuple(eval_at(coeffs, i, q) for i in range(d))
             for coeffs in product(range(q), repeat=r)}
    assert len(words) == q**r
    cuts = 0
    for size in range(1, r+1):
        for a in combinations(range(d), size):
            b = sorted(set(range(d)) - set(a))
            left = Counter(project(row, a) for row in words)
            right = Counter(project(row, b) for row in words)
            # Disjoint nonempty row supports certify independence over every field.
            assert len(left) == q**size and max(right.values()) == 1
            assert set(left.values()) == {q**(r-size)}
            cuts += 1
    visible = [{row[:i] + row[i+1:] for row in words} for i in range(d)]
    for x in product(range(q), repeat=d):
        admitted = sum(x[:i]+x[i+1:] in visible[i] for i in range(d))
        assert admitted == d if x in words else admitted < 2
    print(f"GF({q}) d={d}: {len(words)} words, {cuts} cut tests, "
          f"{q**d} inputs x {comb(d,2)} protocols")


def planar_test():
    # Cells of the central line arrangement are separated by integral normals.
    # Between consecutive rays their sum is a representative.
    def depth(vs):
        rays = {(u*y, -u*x) for x,y in vs for u in [1,-1] if x or y}
        normals = rays | set(vs) | {(x+z,y+w) for x,y in rays for z,w in rays}
        return max(sum(a*x+b*y > 0 for x,y in vs) for a,b in normals) <= len(vs)//2
    triangle = [(2,0), (-1,2), (-1,-2), (0,0)]
    assert depth(triangle)
    assert not depth([(1,0),(2,1),(2,-1),(-1,0)])
    # For each pairing the other segment cannot reach the opposite edge.
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        a,b = triangle[j]
        u,v = triangle[k]
        def side(p):
            return (u-a)*(p[1]-b)-(v-b)*(p[0]-a)
        assert side((0,0))*side(triangle[i]) > 0
    # Exact rational support-function identity at all tested normals.
    tests = 0
    for pts in (triangle, [(0,0),(2,0),(1,2),(-1,1)], [(2,0),(-2,0),(0,1),(0,-1)]):
        for a,b in product(range(-10,11),repeat=2):
            values = sorted(a*x+b*y for x,y in pts)
            means = [Q(u+v,2) for u,v in combinations(values,2)]
            scalar = min(sum(abs(t-z) for t in values) for z in values)
            assert scalar == 2*(max(means)-min(means))
            if depth(pts):
                assert sum(map(abs,values)) == scalar
            tests += 1
    print(f"planar median and centroid identities: {tests} exact checks, nonconcurrent example passed")


def lifts():
    tests = 0
    for mask in range(256):
        for x,y,z in product(range(2),repeat=3):
            def f(u):
                return (mask >> (4*u+2*y+z)) & 1
            value = sum(f(t)*(x==t) for t in range(2))
            assert value == f(x)
            assert sum((-1)**(x*s+s*t+f(t)) for s,t in product(range(2),repeat=2)) == 2*(-1)**f(x)
            tests += 1
    print(f"indicator and signed lifts: all 256 three-bit tables, {tests} entries")


def rank_test():
    classes = Counter()
    for table in range(65536):
        minimum = 4
        for a in ((0,1),(0,2),(0,3)):
            b = sorted(set(range(4))-set(a))
            rows = [0]*4
            for i in range(16):
                def ix(c):
                    return ((i >> c[0]) & 1) + 2*((i >> c[1]) & 1)
                rows[ix(a)] |= ((table >> i)&1) << ix(b)
            minimum = min(minimum, rank(rows))
        classes[minimum] += 1
    for t in range(1,5):
        bad = sum(v for k,v in classes.items() if k <= 4-t)
        assert Q(bad,65536) <= Q(4*comb(4,2),2**(t*t))
    print("exact minimum cut rank histogram for all four-bit tables:", sorted(classes.items()))
    for m in range(1,9):
        assert rank(sum(1<<y for y in range(2**m) if x&y) for x in range(2**m)) == 2**m-1
    print("monotone intersection over F2: m=1..8")
    for m in range(1,5):
        q = 2**m
        eq1 = [sum(1<<y for y in range(q*q) if x//q==y//q) for x in range(q*q)]
        eq2 = [sum(1<<y for y in range(q*q) if x%q==y%q) for x in range(q*q)]
        assert (rank(eq1),rank(eq2),rank(a&b for a,b in zip(eq1,eq2))) == (q,q,q*q)
    print("two independent equality tests and their conjunction: m=1..4")


def ring_test():
    for mod in range(2,15):
        for n in range(2,8):
            signs = [(-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2))
                     for p in permutations(range(n))]
            assert all((s-1)%mod==0 for s in signs) == (mod==2)
        assert (len({2*i % mod for i in range(mod)})==mod) == bool(mod % 2)
    print("formal determinant coefficients: orders 2..7, moduli 2..14")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions")
    code_test(4,4)
    code_test(6,8)
    planar_test()
    lifts()
    rank_test()
    ring_test()
    orbit_checks()
    density_checks(mul)
    print("PASS. Finite tests only. See barriers.md, orbits.md, density.md and wide.md for proofs.")
