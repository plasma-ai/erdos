"""Independent check of Theorem 1, paper/hs40319.tex and shell notes.
The frozen 2026-12-23 subject and source boundaries are in ../../review.md.

From the report folder, run
    GAP=/path/to/gap python3 -I -B util/referee/check.py
Use Python 3.11+, GAP 4.16.1 with the distributed packages including PerfGrp
1.0.0 and a C++20 compiler named c++. A full run takes a few minutes.
The full check rebuilds the 191 nontrivial perfect cores and six class graphs.
It checks the 2535 pairs in [1440,40319] with exact integer and rational
arithmetic. It relies on the GAP catalogue and group routines. The deduction
from these bounds, literature premises and remaining limits are in review.md.
The optional --quick checks small synthetic and hand cases only.
"""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
UTIL = ROOT / "util"
ASSETS = ROOT / "assets"
sys.path.insert(0, str(UTIL))

from arithmetic import (decode, divisors, gp, index_bound, index_set,
                        mixed_bound, require, split_bound, subsets, weight)
from census import (audit_graph, census, classify, shell_ratio, side_claims,
                    triples)
from refined import optimize, parse


def reject(call):
    try:
        call()
    except ValueError:
        return
    raise ValueError("failed to reject negative control")


def gate(exact, reference):
    require(exact == reference, "disagreement with retained mathematical data")


def controls(binary):
    # Inputs on opposite sides of shell, support and graph tests.
    ds = (5,6,10,12,15,20,30,60)
    require(gp((6,10,15)) == Q(4,15) and gp((5,6)) == Q(1,3), "GP")
    require(classify(60,1,ds) == ('6',Q(1)) and
            classify(60,42,ds) is None, "smoothness and mixed threshold")
    require(mixed_bound(ds,(2,3)) == Q(9,10), "two-prime slice")
    require(split_bound((5,6,10,15,16,30)) == Q(4,15) and
            split_bound((5,6,10,15,16,30,11)) is None, "uncovered support")
    require(split_bound((7,8,14,21,24,42)) == Q(4,21), "grouped class")
    for case in [(2,3,6),(2,4,6,8),(5,6,10,12,15,20,30,60)]:
        brute = max(weight(s) for s in subsets(case)
                    if all(gcd(a,b)>1 for a,b in combinations(s,2)))
        require(index_bound(case)==brute, "support optimizer")
    require(index_bound((2,4,6,8))>1 and index_bound((4,6,8))<1, "index 2")
    rep = {1:2,2:2,3:3,4:4,5:6}
    banned = defaultdict(set, {1:{3,4},2:{3},3:{1,2},4:{1}})
    require(optimize(12,rep,banned)[0] == Q(11,12), "same index")
    require(optimize(12,rep,defaultdict(set))[0] > 1, "missing exclusions")

    # Brute-force subsets independently for a small divisor lattice.
    r = 6
    div = divisors(r)
    masks = [sum(1<<j for j,d in enumerate(div) if d in s) for s in subsets(div)
             if all(e in s for d in s for e in div if e%d==0)]
    ratios = [shell_ratio(ds,r,a,b,u) for a,b,u in product(masks,repeat=3)
              if u and not ((a|b)&~u)]
    samples = [(60,r,ds), (6,1,(2,3,6)), (12,1,(2,3,4,6,12))]
    small, equal, above = list(triples(binary, samples))
    require(small == (len(masks),len(ratios),max(ratios)), "small shell")
    require(small[2] < 1 and equal[2]==1 and above[2]>1, "strictness")
    reject(lambda: gate(equal[2]<1, True))
    reject(lambda: gate('x',''))
    reject(lambda: decode(["60 1 9 5,6,10 5,6,60"]))
    print("controls passed including an exact equality and strict failures")


def gap_job(worker):
    command = [os.environ.get("GAP","gap"), "-q", "-r", "-R", "--quitonbreak"]
    if worker == 4:
        command.append(str(UTIL / "refined.g"))
    else:
        command.extend(["-c", f"worker:={worker};;", str(UTIL / "catalogue.g")])
    return subprocess.run(command, check=True, text=True, stdout=subprocess.PIPE,
                          stdin=subprocess.DEVNULL).stdout.splitlines()


def coverage(lines):
    data = decode(lines)
    require(len(data)==191 and min(f for f,i in data)==60 and
            sum(f>20000 for f,i in data)==90 and
            sum(line.split()[2]=="0" for line in lines)==55, "catalogue coverage")
    return data


def pair_table(results):
    records = ["order,core,number,quotient,rule,bound"]
    for (f,i,r),(method,x) in sorted(results.items()):
        records.append(f"{f*r},{f},{i},{r},{method},{x}")
    return records


def full(binary):
    with ThreadPoolExecutor(max_workers=5) as pool:
        *shards, graph = pool.map(gap_job, range(5))
    lines = sorted(sum(shards,[]),key=lambda line:tuple(map(int,line.split()[:2])))
    data = coverage(lines)
    reject(lambda: coverage(lines[:-1]))
    reject(lambda: parse(graph[:-1]))
    gate(lines, (ASSETS / "cores.txt").read_text().splitlines())
    print("regenerated",len(data),"cores")
    side_claims(data)
    aut, refined = audit_graph(graph,data)
    results = census(data,aut,refined,binary)
    gate(pair_table(results), (ASSETS / "pairs.csv").read_text().splitlines())

    # Separate diagnostics outside the theorem, limited to these seven pairs.
    boundary = [(960,1),(960,2),(1920,1),(10080,1),(20160,1),(20160,2),(20160,3)]
    rows = [(f,40320//f,data[f,i]) for f,i in boundary]
    for (f,r,ds), (_,_,x) in zip(rows, triples(binary,rows), strict=True):
        require(classify(f,r,ds) is None and index_bound(index_set(ds,r))>=1
                and x>=1, '40320 screen')
    print("checked seven boundary pairs through B and the specified T10 split")
    print("verified all",len(results),"in-range pairs above the literature cutoff")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="small controls only")
    options = parser.parse_args()
    with TemporaryDirectory() as folder:
        binary = Path(folder) / "triples"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra",
                        str(UTIL / "triples.cpp"), "-o", str(binary)], check=True)
        controls(binary)
        if not options.quick:
            full(binary)


if __name__ == "__main__":
    main()
