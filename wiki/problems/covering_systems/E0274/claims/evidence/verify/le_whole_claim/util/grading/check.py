"""Cross-check the referee's census with regenerable group and orbit data.

Run GAP=/path/to/gap python3 -I -B util/grading/check.py from the report directory.
Use GAP 4.16.1 with PerfGrp 1.0.0 and Python 3.11+. See grade.md for scope.
"""
from collections import Counter, defaultdict
from csv import reader
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import os
import subprocess

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "referee" / "assets"


def check(ok, context):
    if not ok:
        raise ValueError(context)


def maximum(n, sizes, edges):
    """Compute the maximum independent weight by splitting on a vertex."""
    graph = defaultdict(set)
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)

    @cache
    def best(nodes):
        if not nodes:
            return 0, ()
        u = max(nodes, key=lambda k: len(graph[k] & nodes))
        if not graph[u] & nodes:
            return sum(sizes[k] for k in nodes), tuple(nodes)
        val, chosen = best(nodes - {u} - graph[u])
        return max((val + sizes[u], chosen + (u,)), best(nodes - {u}))

    val, chosen = best(frozenset(sizes))
    return Q(val, n), chosen


def refine(n, indices, edges):
    classes = defaultdict(set)
    for j, d in indices.items():
        classes[d].add(j)
    incompatible = defaultdict(set)
    for i, j in edges:
        incompatible[i].add(j)
        incompatible[j].add(i)
    # Forget which classes witness possible coexistence of two indices.
    banned = [(d, e) for d, e in combinations(classes, 2)
              if all(classes[e] <= incompatible[i] for i in classes[d])]
    # Seek one simultaneous realization to prove this relaxation tight.
    def search(domains):
        if not domains:
            return True
        d = min(domains, key=lambda x: len(domains[x]))
        return any(search({e: ids - incompatible[i] for e, ids in domains.items() if e != d})
                   for i in domains[d])

    @cache
    def solve(active):
        upper, chosen = maximum(n, {d: n // d for d in active}, banned)
        if search({d: classes[d] for d in chosen}):
            return upper
        # Shrink the unachievable set. Every feasible answer omits a member.
        conflict = set(chosen)
        for d in chosen:
            if not search({e: classes[e] for e in conflict - {d}}):
                conflict.remove(d)
        return max(solve(active - {d}) for d in conflict)

    raw, _ = maximum(n, {d: n // d for d in classes}, banned)
    return raw, solve(frozenset(classes))


def parse(lines):
    orders, groups = {}, {}
    for line in lines:
        cmd, *args = line.split()
        args = list(map(int, args))
        if cmd == "ORDER":
            n, count = args
            orders[n] = count
        elif cmd == "GROUP":
            size, n, q = args
            indices = {}
            edges = set()
            groups[size] = n, q, indices, edges
        elif cmd == "INDEX":
            i, d = args
            indices[i] = d
        elif cmd == "EDGE":
            edges.add(tuple(args))
        else:
            check(cmd == "END", line)
    check(lines[-1] == "END", "incomplete GAP output")
    return orders, groups


@cache
def divisors(n):
    return tuple(d for d in range(1, n+1) if n % d == 0)


@cache
def primes(n):
    return frozenset(p for p in divisors(n) if len(divisors(p)) == 2)


def factor(ps):
    return prod(Q(p, p-1) for p in ps)


def minimal(ds):
    return tuple(sorted(d for d in ds if all(d % e for e in ds if e < d)))


def partitions(xs):
    """Insert the largest member in a block or in any gap as a singleton."""
    if not xs:
        yield ()
        return
    for blocks in partitions(xs[:-1]):
        for i, b in enumerate(blocks):
            yield blocks[:i] + (b + xs[-1:],) + blocks[i+1:]
        for i in range(len(blocks)+1):
            yield blocks[:i] + (xs[-1:],) + blocks[i:]


@cache
def grouped(xs):
    best = Q(1) - prod(1 - Q(1, x) for x in xs)
    for blocks in partitions(xs):
        if len(blocks) == 1 and gcd(*xs) == 1:
            continue
        cost, seen = Q(0), []
        for b in blocks:
            g = gcd(*b)
            shift = min((Q(t, gcd(t, g)) for t in seen), default=None)
            k = 1 - 1/shift if shift else 1
            cost += k * grouped(tuple(d//g for d in b)) / g
            seen.extend(b)
        best = min(cost, best)
    return best


def special(ds, r):
    ps = primes(r) & {2, 3, 5}
    m = max(d for d in divisors(r) if gcd(d, 30) == 1)
    prices = [Q(0), Q(0)]
    generic = Q(0)
    slices = defaultdict(set)
    for d in ds:
        t = max(x for x in divisors(d) if not ps & primes(x))
        slices[t].add(d // t)
    for t, local in slices.items():
        gen = minimal([s for s in local if t*s > 5 and t*s % 5 == 0])
        generic += grouped(gen) / t
        for i, extras in enumerate(([s for s in local if s*t == 5],
                                    [s for s in local if s*t % 5])):
            for s in minimal(extras):
                prices[i] += Q(1, t*s) * min((1-Q(gcd(s,g),g) for g in gen), default=1)
    return (generic + max(prices)) * factor(ps) * sum(divisors(m)) / m


def index_bound(ds, f, r):
    n = f*r
    weights = defaultdict(int)
    pool = {d*b for d in ds | {1} for b in divisors(r)} - {1}
    if f == 960 and r == 14:
        pool.remove(2)
    for x in pool:
        weights[prod(primes(x))] += n//x
    return maximum(n, weights, [(u,v) for u,v in combinations(weights, 2) if gcd(u,v)==1])[0]


def finite(ds, f, r, bound):
    """Test a proposed optimum by exact comparisons, with a witness required."""
    up = {frozenset()}
    for d in divisors(r):
        tail = {t for t in divisors(r) if t%d == 0}
        up.update([s.union(tail) for s in up])
    phi = {d: sum(gcd(i, r//d)==1 for i in range(r//d)) for d in divisors(r)}
    mass = {s: sum(phi[d] for d in s) * f * bound.numerator for s in up}
    w = {d: (f*r//d) * bound.denominator for d in divisors(f*r)}
    def images(local):
        return {s: {d*t for t in s for d in local} for s in up}
    A = images(ds & {5})
    B = images([d for d in ds if d % 5])
    C = images([d for d in ds if d > 5 and d % 5 == 0])
    count, attained = 0, False
    for u in up:
        if not u:
            continue
        subs = [s for s in up if s <= u]
        count += len(subs)**2
        bvals = []
        for b in subs:
            extra = B[b] - C[u]
            nb = sum(w[d] for d in extra)
            bvals.append((nb, nb - mass[b], extra))
        for a in subs:
            na = sum(w[d] for d in A[a] | C[u])
            left = mass[u] - na
            right = mass[a] - na
            for nb, net, extra in bvals:
                if nb >= left and net >= right:
                    surplus = min(nb - left, net - right) - sum(w[d] for d in extra & A[a])
                    check(surplus <= 0, (f, r, bound))
                    attained |= surplus == 0
    check(attained, (f, r, "unattained"))
    return count


def verify(orders, groups):
    expected = {250: (1, 611, "76/105"), 283: (2, 628, "81/112"),
                328: (2, 787, "26/35"), 510: (3, 2124, "71/84"),
                531: (2, 1598, "81/112"), 687: (2, 2122, "83/105")}
    check(groups.keys() == expected.keys(), "group coverage")
    refined = defaultdict(int)
    for count, (n, q, indices, edges) in sorted(groups.items()):
        raw, exact = refine(n, indices, edges)
        print("classes", count, "edges", len(edges), "index relaxation", raw, "exact", exact)
        check((q, len(edges), str(exact)) == expected[count], count)
        check(n == (30240 if q == 3 else 20160) and
              len(indices) == count - 1 - (q > 1), "class coverage")
        refined[q] = max(exact, refined[q])

    cores = {}
    for row in (DATA / "cores.txt").read_text().splitlines():
        f, i, size, maxes, full = row.split()
        f, i = int(f), int(i)
        maximal = set(map(int, maxes.split(',')))
        ds = {d for d in divisors(f) if any(d%x==0 for x in maximal)}
        if int(size):
            ds = set(map(int, full.split(',')))
        check(minimal(ds) == minimal(maximal), (f, i))
        check((f, i) not in cores, "duplicate core")
        cores[f, i] = ds
    check(Counter(f for f, i in cores) == orders, "catalogue")
    pending = {(f,i,r) for f in orders for i in range(1, orders[f]+1)
               for r in range(1, 40319//f+1)}
    print(len(pending), "total pairs")
    split, ratios, counts = Counter(), defaultdict(list), Counter()
    triples, heads = 0, 0
    with (DATA / "pairs.csv").open() as stream:
        rows = reader(stream)
        next(rows)
        for n, f, i, r, rule, value in rows:
            n, f, i, r = map(int, (n, f, i, r))
            pending.remove((f,i,r))
            ds = cores[f, i]
            price = Q(value)
            check(f*r == n and 1440 <= n <= 40319, n)
            if rule == "S1":
                result = grouped(minimal(ds)) * factor(primes(n))
            elif rule in ("6", "11"):
                check(all(d==5 or any(d%k==0 for k in (6,10,15)) for d in ds), (f, i))
                check(primes(f) <= {2,3,5}, (f, i))
                if rule == "6":
                    check(primes(n) <= {2,3,5}, n)
                    result = 1
                else:
                    result = special(ds, r)
            elif rule == "split":
                if 7 in primes(f):
                    base, allowed, shifts = 7, {2,3,7}, (14,24,8,7)
                elif any(primes(d) == {2} for d in ds):
                    base, allowed, shifts = 2, {2,3,5}, (10,16,5,6,15)
                else:
                    base, allowed, shifts = 3, {2,3,5}, (15,81,5,6,10)
                check(primes(f) == allowed, (f,i))
                for d in ds:
                    s = prod(primes(d))
                    if base == 7:
                        test = d%14==0 or d%24==0 or s==2 and d%8==0 or s in (7,21)
                    elif base == 2:
                        test = d%10==0 or s==2 and d%16==0 or s in (5,6,15)
                    else:
                        test = d%15==0 or s==3 and d%81==0 or s in (5,6,10)
                    check(test and any(d%k==0 for k in shifts), (f,i,d))
                split[base] += 1
                result = factor(primes(n)) * (Q(4,21) if base==7 else Q(4,15))
            elif rule == "10":
                triples += finite(ds, f, r, price)
                heads = max(heads, len(divisors(r)))
                result = price
            elif rule == "B":
                result = index_bound(ds, f, r)
            elif rule == "B*":
                check(f==(20160 if r==1 else 10080) and i==1, (f,i,r))
                result = refined[r]
            else:
                raise ValueError(rule)
            check(result == price and 0 < price <= 1, (n,f,i,r,rule,price,result))
            check(rule in ("S1","6","split") or price < 1, "strict inequality")
            counts[rule] += 1
            ratios[rule].append((price, n, f, i))
    check(len(pending)==61 and all(f*r<1440 for f,i,r in pending), "range")
    print(counts, "split", split, "triples", triples, "head divisors", heads)
    for rule, data in sorted(ratios.items()):
        top = max(data)[0]
        print(rule, top, "ties", sum(x[0]==top for x in data))
    check(triples==195306405 and heads==24, "finite coverage")
    check(split == {7:90,2:275,3:69}, "split counts")
    ds = cores[1920, 1]
    check(index_bound(ds, 1920, 21) == Q(68,63), "boundary index")
    finite(ds, 1920, 21, Q(5203,5040))
    print("independent bound checks passed")


if __name__ == "__main__":
    gap = os.environ.get("GAP", "gap")
    lines = subprocess.check_output([gap, "-q", "-r", "-R", "--quitonbreak",
                                     str(HERE / "orbits.g")], text=True).splitlines()
    verify(*parse(lines))
