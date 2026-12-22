"""Independent enumeration of the small orders and the possible core-free quotients."""
from collections import Counter
from itertools import product
from pathlib import Path
import re

if not __debug__:
    raise SystemExit('Run without -O so every assertion is checked')


def factors(n):
    f = []
    i = 2
    while i * i <= n:
        while n % i == 0:
            f.append(i)
            n //= i
        i += 1
    return f + ([n] if n > 1 else [])


def simple_layers(n):
    f = factors(n)
    if len(f) < 2:
        return 1
    p, q, r = f[0], f[1], f[-1]
    if len(f) == 2:
        return 1 + (p == q or q % p == 1)
    if len(f) == 3:
        if p == r:
            return 5
        if p == q:
            return 2 + 2*(r % p == 1) + (r % (p*p) == 1) + (n == 12)
        if q == r:
            return 2 + (2 + p//2 + (p % 2))*(q % p == 1) + (p > 2 and (q+1) % p == 0)
        return (1 + (r % (p*q) == 1) + (r % q == 1) + (r % p == 1)
                + (q % p == 1)*(p if r % p == 1 else 1))
    if n < 1001 and n not in (512, 768):
        return None
    e = len(f)-1
    if f.count(q) != e:
        return None
    p = r if p == q else p
    if q == 2 and e <= 8:
        base = [5,14,51,267,2328,56092]
        add = [[7,2,1],[28,9,2,1],[144,40,9,2,1],[1120,243,42,9,2,1],
               [16996,2183,259,42,9,2,1],[1027380,32836,2339,263,42,9,2,1]]
        other = {3:[3,10,36,156,845,6763],5:[0,1,3,10,34,153],7:[1,1,2,9,25,81],
                 17:[0,0,0,0,0,1],31:[0,0,1,1,2,5],127:[0,0,0,0,1,1]}
    elif q == 3 and e <= 6:
        base = [5,15,67,504]
        add = [[8,2,1],[34,11,2,1],[242,52,11,2,1],[3529,395,61,11,2,1]]
        other = {2:[10,40,194,1294],5:[0,1,2,5],7:[0,0,0,1],11:[0,0,1,1],13:[1,2,4,18]}
    elif q == 5 and e <= 5:
        base = [5,15,77]
        add = [[10,2,1],[44,15,2,1],[411,84,15,2,1]]
        other = {2:[10,40,205],3:[2,6,26],11:[0,0,1],13:[0,1,2],31:[1,1,2],71:[0,0,1]}
    elif q == 7 and e <= 4:
        base = [5,15]
        add = [[12,2,1],[54,19,2,1]]
        other = {2:[10,40],3:[14,54],5:[0,1],19:[1,1]}
    else:
        return None
    return base[e-3] + sum(add[e-3][:factors(p-1).count(q)]) + other.get(p,[0]*6)[e-3]


def entries(path):
    data = path.read_text().replace("\\\n", "")
    pat = r"SMALL_GROUP_LIB\[\s*(\d+)\s*\](?:\[\s*(\d+)\s*\])?\s*:=\s*\[(.*?)\]\s*;"
    rows = re.findall(pat, data, re.S)
    assert rows
    for n, block, seq in rows:
        depth, count = 0, 1
        assert seq.strip() and not seq.strip().endswith(",")
        for c in seq:
            if c in "[(":
                depth += 1
            if c in "])":
                depth -= 1
                assert depth >= 0
            if c == "," and depth == 0:
                count += 1
        assert depth == 0
        yield int(n), block, count


assets = Path(__file__).resolve().parents[2] / 'assets/whole_claim'
lists = []
for line in (assets / 'lists.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    order, block, count = map(int, line.split())
    assert count > 0
    lists.append((order, str(block) if block else '', count))
ranks = []
for line in (assets / 'ranks.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    rank, start, length = map(int, line.split())
    ranks.append((start, start + length - 1, str(rank)))

if Path('catalogue').is_dir():
    files = list(Path("catalogue/smallgrp").glob("small[25]/*.z.txt"))
    assert len(files) == 107
    raw = [row for file in files for row in entries(file)]
    assert all(not block for n, block, count in raw)
    extra = Path("extra/catalogue/smallgrp")
    raw.extend(row for f in (extra/"small2").glob("sml864.?.txt") for row in entries(f))
    assert sorted(raw) == lists
    ranges = (extra/"small7/smlgp7.g.txt").read_text().split("Append( SMALL_GROUPS_512_TYPES, [")[1].split("] );")[0]
    rows = re.findall(r"\[\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\s*\]", ranges)
    assert [(int(a), int(b), d) for a,b,d,c in rows] == ranks

g = {n:v for n in range(1,2001) if (v := simple_layers(n)) is not None}
for n, block, size in lists:
    if not block:
        assert n not in g, n
        g[n] = size
for n,size in {256:56092,384:20169,576:8681,640:21541,864:4725,896:19349,960:11394,
               1296:3609,1344:11720,1440:5958,1600:10281,1728:47937,1944:3973,
               1152:157877,1920:241004,512:10494213,1536:408641062}.items():
    assert n not in g
    g[n] = size
assert set(g) == set(range(1,2001)) - {1024}
assert sum(g.values()) == 423164062, sum(g.values())
assert [g[1<<i] for i in range(10)] == [1,1,2,5,14,51,267,2328,56092,10494213]
maxima = [max((g[n],-n) for n in g if 2**(i-1) < n < 2**i) for i in range(2,12)]
assert maxima == [(1,-3),(2,-6),(5,-12),(15,-24),(52,-48),(231,-96),(1543,-192),
                  (20169,-384),(1090235,-768),(408641062,-1536)]
assert [row for row in lists if row[1]] == [
    (864,"1",2500),(864,"2",2225)]
last = seven = 0
for a,b,d in ranks:
    assert int(a) == last+1 <= int(b)
    seven += (int(b)-last)*(d == '7')
    last = int(b)
assert last == g[512] and seven == 1139
assert [sum(g[q<<j] for j in range(6) for q in qs) for qs in [[9],[15],range(17,32,2)]] == [1313,1486,10237]
print("Orders",len(g),sum(g.values()),maxima,"rank seven",seven)


def two(n):
    return (n & -n).bit_length()-1


def gl_two(q):
    return sum(two(p**i - 1) for p,e in Counter(factors(q)).items() for i in range(1,e+1))


assert [max(map(gl_two,range(1,n,2))) for n in (32,64)] == [5,6]
assert [q*(q*q-1)//(1+q%2) for q in range(5,16) if len(set(factors(q))) == 1
        and q*(q*q-1)//(1+q%2) <= 2016] == [60,168,504,360,660,1092]


def closure(identity, gens):
    group = {identity}
    stack = [identity]
    while stack:
        a = stack.pop()
        for b in gens:
            x = a.translate(b)
            if x not in group:
                stack.append(x)
                group.add(x)
    return frozenset(group)


def types(p,d):
    vec = list(product(range(p), repeat=d))
    def perm(f):
        a = [vec.index(tuple(x%p for x in f(v))) for v in vec]
        assert len(set(a)) == len(a)
        return bytes(a+list(range(len(a),256)))
    one = bytes(range(256))
    if p == 3:
        syl = [perm(lambda v:(v[0]-v[1],v[0]+v[1])+v[2:]),
               perm(lambda v:(v[0],-v[1])+v[2:])]
        if d == 3:
            syl.append(perm(lambda v:(v[0],v[1],-v[2])))
    else:
        syl = [perm(lambda v:(v[1],v[0])),perm(lambda v:(2*v[0],v[1]))]
    S = closure(one, syl)
    assert len(S) == 1<<gl_two(p**d)
    matrices = [perm(lambda v:(2*v[0],)+v[1:])]
    for i in range(d):
        for j in range(d):
            if i != j:
                matrices.append(perm(lambda v:v[:i]+(v[i]+v[j],)+v[i+1:]))
    inverses = [(m,bytes(m.index(i) for i in range(256))) for m in matrices]
    todo = [frozenset([one])]
    sub = set(todo)
    while todo:
        h = todo.pop()
        for a in S-h:
            k = closure(one,h | {a})
            if k not in sub:
                sub.add(k)
                todo.append(k)
    counts = Counter()
    while sub:
        h = sub.pop()
        j = two(len(h))
        t = j - two(len(closure(one,{x.translate(x) for x in h})))
        assert t <= 3
        if p**d == 9:
            assert t <= 2 and 2*max(len(closure(one,[x])) for x in h) >= len(h)
        counts[j,t] += 1
        orbit = {h}
        stack = [h]
        while stack:
            k = stack.pop()
            for m,u in inverses:
                l = frozenset(m.translate(x).translate(u) for x in k)
                if l not in orbit:
                    orbit.add(l)
                    stack.append(l)
        sub -= orbit
    print("GL",d,p,Counter(dict(sorted(counts.items()))))
    return counts


g9,g25,g27 = types(3,2),types(5,2),types(3,3)
assert g9 + Counter([(0,0),(1,1)]) == {(0,0):2,(1,1):3,(2,1):1,(2,2):1,(3,1):1,(3,2):2,(4,2):1}
# C2 x C4 as an explicit group of translations
U = [(i,j) for i in range(2) for j in range(4)]
trans = {bytes([U.index(((i+k)%2,(j+l)%4)) for i,j in U]+list(range(8,256))) for k,l in U}
one = bytes(range(256))
ab = {closure(one,[x,y]) for x in trans for y in trans}
assert Counter((two(len(h)),two(len(h))-two(len({x.translate(x) for x in h}))) for h in ab) == {
    (0,0):1,(1,1):3,(2,1):2,(2,2):1,(3,2):1}
width5 = [1+two(16),1+two(18),5+2+2,1+two(22),3+sum(g25.values()),
          2+5+sum(g27.values())+sum(g9.values())+2+2,1+two(28),1+two(30)]
assert width5 == [5,2,9,2,20,46,3,2], width5
print("Width 5",width5)
