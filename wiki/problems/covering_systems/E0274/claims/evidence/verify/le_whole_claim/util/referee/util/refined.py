"""Exact weighted independent sets, with one possible representative per index."""
from collections import defaultdict
from fractions import Fraction as Q
from arithmetic import require


def parse(lines):
    groups, aut = {}, {}
    for line in lines:
        cmd, *rest = line.split()
        args = list(map(int, rest))
        if cmd == 'GROUP':
            a, n, q, count = args
            require(a not in groups, 'duplicate group')
            rep, banned, flags = {}, defaultdict(set), {}
            groups[a] = n, q, count, rep, banned, flags
        elif cmd == 'REP':
            i, index, mask = args
            require(i not in rep and n % index == 0 and index > q, args)
            rep[i] = index
            flags[i] = mask
        elif cmd == 'BAN':
            i, j = args
            require(rep[i] != rep[j] and i < j and j not in banned[i], args)
            banned[i].add(j)
            banned[j].add(i)
        elif cmd == 'AUT':
            f,i,k = args
            aut[f,i] = k
        else:
            require(line == 'FINISHED', line)
    require(lines[-1] == 'FINISHED' and set(groups)==set(range(1,7)), 'missing group')
    return groups, aut


def optimize(n, rep, banned):
    """Branch on the least remaining index, including a skip branch."""
    by_index = defaultdict(list)
    for i, d in rep.items():
        by_index[d].append(i)

    best = 0
    winner = ()

    def visit(chosen, value, options):
        nonlocal best, winner
        if value + sum(n // d for d in options) <= best:
            return
        if not options:
            best = value
            winner = chosen
            return
        d = min(options)
        possible = options.pop(d)
        # Discard duplicate or more restrictive choices within this index.
        pool = set().union(*options.values())
        tried = []
        for i in sorted(possible, key=lambda j: len(banned[j])):
            cut = banned[i] & pool
            if any(prev <= cut for prev in tried):
                continue
            tried.append(cut)
            child = {e: survivors for e, ids in options.items() if (survivors := ids-cut)}
            visit(chosen+(i,), value+n//d, child)
        visit(chosen, value, options)

    visit((), 0, {d:set(v) for d,v in by_index.items()})
    ds = {rep[i] for i in winner}
    require(len(winner) == len(ds) and sum(n//d for d in ds)==best and
            all(not (banned[i] & set(winner)) for i in winner), 'invalid optimum')
    return Q(best,n), sorted(ds)
