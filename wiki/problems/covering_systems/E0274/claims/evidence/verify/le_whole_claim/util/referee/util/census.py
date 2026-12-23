"""Rebuild the census. Every rule has its own eligibility and inequality test."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd, lcm
from subprocess import run

from arithmetic import (coprime_part, divisors, gp, index_bound, index_set,
                        minimum, mixed_bound, mixed_classes, pi_factor,
                        primes, require, subsets, support_bounds, split_bound, weight)
from refined import optimize, parse


def audit_graph(lines, data):
    groups, aut = parse(lines)
    expected = [Q(76,105), Q(83,105), Q(81,112), Q(26,35), Q(81,112), Q(71,84)]
    results = {}
    for j in range(1,7):
        n, q, count, rep, banned, flags = groups[j]
        require(n == (30240 if j == 6 else 20160) and
                q == [1,2,2,2,2,3][j-1] and
                count == [250,687,531,328,283,510][j-1] and
                len(rep) == count - (1 if j == 1 else 2), ('classes',j))
        require(all(k in banned[i] for i,d in rep.items()
                    for k,e in rep.items() if gcd(d,e)==1), ('coprime',j))
        ds = set(rep.values())
        require(ds <= index_set(data[n//q,1],q), ('bad extension',j))
        if j == 1:
            require(ds == set(data[20160,1]), 'double cover indices')
            for mask, x in [(1,Q(629,840)), (2,Q(367,630))]:
                remaining = {d for i,d in rep.items() if not flags[i] & mask}
                require(index_bound(remaining) == x < 1, 'direct factors')
        cost, chosen = optimize(n, rep, banned)
        unrefined = index_bound(ds)
        require(unrefined == (Q(1159,1080) if j == 6 else Q(1301,1260)) > 1,
                ('unrefined',j))
        require(cost == expected[j-1] < 1, ('refined',j,cost))
        print('group',j,'classes',count,'forbidden pairs',sum(map(len,banned.values()))//2,
              'unrefined',unrefined,'refined',cost)
        results[j] = cost
    # 10080 and 14520 have quotient order 1 at the first use.
    require(aut[10080,1] == 40320 and aut[14520,1] == 72600, 'aut')
    return aut, {(20160,1,1): results[1],
                 (10080,1,2): max(results[j] for j in range(2,6)),
                 (10080,1,3): results[6]}


def inspect_early(data, aut):
    expected = {}
    for i in (1,2):
        for p, v in zip([7,11,13,17,19], ['571/840','571/880','3997/6240',
                                         '1713/2720','571/912']):
            expected[960,i,p] = Q(v)
        expected[960,i,14] = Q(1403,1680)
        ds = index_set(data[960,i],7)
        seven = sorted(weight(s) for s in support_bounds(ds))
        require(seven == sorted(map(Q,['571/840','567/840','508/840','1783/6720',
                                      '209/336','85/192','2587/6720'])), seven)
    for i,x in [(1,1283),(2,1231),(3,1231),(5,1231),(6,1151),(7,1203)]:
        expected[1920,i,7] = Q(x,1680)
    expected[2160,1,7] = Q(34,45)
    expected[14520,1,1] = Q(443,726)
    expected[10080,1,1] = Q(2389,2520)
    require(len(data[10080,1]) == 56 and
            weight([d for d in data[10080,1] if d%2==0]) == Q(2389,2520), 'even')
    for (f,i,r), value in expected.items():
        if r != 1:
            p = 7 if r == 14 else r
            require(gcd(f*aut[f,i], p) == 1, (f,i,p))
        indices = index_set(data[f,i], r)
        if r == 14:
            require(index_bound(indices) == Q(2243,1680) > 1, 'index 2')
            indices.remove(2)
            require(indices == index_set(data[f,i],7) | {2*d for d in index_set(data[f,i],7)},
                    'index 2 removal')
        require(index_bound(indices) == value < 1, ('early B',f,i,r,value))
    return expected


def density(ds):
    ds = minimum(ds)
    n = lcm(*ds)
    return Q(sum(any(k%d==0 for d in ds) for k in range(n)),n)


def side_claims(data):
    # The full configurations evaluate the limits directly by residues in each slice.
    rows = {60:'31/60 2/3 7/10 7/12 9/10 3/4 25/32 1',
            120:'71/120 2/3 4/5 2/3 9/10 3/4 57/64 1',
            360:'11/20 23/30 27/40 61/96 9/10 31/36 49/64 1'}
    for f, row in rows.items():
        ds = data[f,1]
        for ps, c in zip(subsets((2,3,5)), map(Q,row.split())):
            generic, a, b = mixed_classes(ds)
            limits = []
            for special in (a,b):
                slices = defaultdict(set)
                for d in generic | special:
                    t = coprime_part(d, ps)
                    slices[t].add(d//t)
                limits.append(pi_factor(ps)*sum(density(s)/t for t,s in slices.items()))
            require(max(limits) == mixed_bound(ds,ps) == c, ('mixed',f,ps))
    blocked = [0,0,0,0]
    for (f,i),ds in data.items():
        lower = max(density(family) for family in support_bounds(ds))
        if (f,i) in [(10080,1),(20160,1)]:
            require(lower == density((6,8,10,14)) == Q(23,70), '23/70')
        if (f,i) == (14520,1):
            require(lower == density((6,10,15)) == Q(4,15), '4/15')
        for n in range(f,40320,f):
            if pi_factor(primes(n))*lower > 1:
                blocked[(n>=1440)+(n>=6720)+(n>20000)] += 1
    require(blocked == [11,101,354,643], blocked)
    require(gp(minimum(data[60,1]))*pi_factor(primes(60))==Q(5,4), 'A5 GP')
    print('LB obstruction by interval (including below 1440)',blocked)


def classify(f, r, ds):
    n = f*r
    factor = pi_factor(primes(n))
    one = gp(minimum(ds))*factor
    if one <= 1:
        return 'S1', one
    if all(d==5 or d%6==0 or d%10==0 or d%15==0 for d in ds):
        if set(primes(n)) <= {2,3,5}:
            return '6', Q(1)
        if set(primes(f)) <= {2,3,5}:
            m = coprime_part(r, (2,3,5))
            c = mixed_bound(ds, primes(r//m))*Q(sum(divisors(m)),m)
            if c < 1:
                return '11', c
    split = split_bound(ds)
    if split is not None and split*factor <= 1:
        return 'split', split*factor
    if n>20000:
        value = index_bound(index_set(ds,r))
        if value < 1:
            return 'B', value
    return None


def shell_ratio(ds, r, a, b, u):
    div = divisors(r)
    def read(bits):
        s = {d for j,d in enumerate(div) if bits & (1<<j)}
        require(all(y in s for d in s for y in div if y%d==0), 'up-set')
        return s
    A,B,U = map(read, (a,b,u))
    require(U and A <= U and B <= U, 'illegal triple')
    def mass(s):
        return Q(sum(any(j%d==0 for d in s) for j in range(r)),r)
    shell = {d*h for family,heads in zip(mixed_classes(ds),(U,A,B))
             for d in family for h in heads}
    return weight(shell)/max(mass(U),mass(A)+mass(B))


def triples(binary, rows):
    feed = ''.join(' '.join(map(str,(f,r,*ds)))+'\n' for f,r,ds in rows)
    output = run([binary],input=feed,check=True,capture_output=True,text=True)
    lines = output.stdout.splitlines()
    require(len(lines) == len(rows), 'missing triples')
    for (f,r,ds), line in zip(rows,lines):
        ff,rr,sets,count,value,a,b,u = line.split()
        require((int(ff),int(rr))==(f,r) and int(sets)>=2 and int(count)>=4, line)
        ratio = Q(value)
        require(shell_ratio(ds,r,int(a),int(b),int(u)) == ratio, line)
        yield int(sets), int(count), ratio


def census(data, aut, refined, binary):
    early = inspect_early(data,aut)
    results = {}
    pending = []
    for (f,i),ds in sorted(data.items()):
        for n in range(f,40320,f):
            if n<1440:
                continue
            r = n//f
            key = f,i,r
            method = classify(f,r,ds)
            if method:
                results[key] = method
            elif key in early:
                results[key] = 'B', early[key]
            else:
                pending.append(key)
    require(set(early) & {k for k in results if results[k][0] != 'B'} ==
            {(2160,1,7)} and results[2160,1,7] == ('11',Q(34,45)), 'overlap')
    inputs = [(f,r,data[f,i]) for f,i,r in pending]
    details = list(triples(binary, inputs))
    failures = {}
    checked = 0
    for key, (sets,count,ratio) in zip(pending,details):
        f,i,r = key
        if ratio < 1:
            results[key] = '10', ratio
            checked += count
        else:
            failures[key] = ratio
    require(failures == {(20160,1,1): Q(559,420), (10080,1,2): Q(559,420),
                         (10080,1,3): Q(79,56)} and failures.keys()==refined.keys(),
            failures)
    require([index_bound(index_set(data[f,i],r)) for f,i,r in
             [(20160,1,1),(10080,1,2),(10080,1,3)]] ==
            [Q(1301,1260),Q(1931,1260),Q(185,168)], 'B failures')
    results.update({key:('B*', value) for key,value in refined.items()})
    require(len(results)==2535, 'census')
    print('T10 successful triples',checked,'max up-sets',max(x[0] for x in details))
    names = ['S1','6','11','split','B','10','B*']
    print('interval',*names)
    for low,high,expected in [(1440,6719,[117,42,98,48,0,3,0]),
                              (6720,20000,[289,55,324,158,20,10,0]),
                              (20001,40319,[452,48,545,228,56,39,3])]:
        counts = Counter(name for (f,i,r),(name,_) in results.items() if low<=f*r<=high)
        values = [counts[k] for k in names]
        require(values == expected, values)
        print(low,*values)
    print('largest bound in each rule',*(str(max(x for m,x in results.values() if m==k))
                                        for k in names))
    print('T10 failed ratios',*(str(failures[key]) for key in sorted(failures)))
    return results
