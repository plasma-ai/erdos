"""Cross-check numerical interfaces without importing or running any other file."""

import ast
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions are required")

base = Path(__file__).resolve().parent


def table(folder, name):
    tree = ast.parse((base / folder / "check.py").read_text())
    [assignment] = [
        node for node in tree.body if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)
    ]
    return ast.literal_eval(assignment.value)


goals = table("terminal", "TABLE")
profiles = table("descent", "PROFILES")
targets = table("descent", "TARGETS")
charts = {"6A", "6B", "7A", "7B"}
assert goals.keys() == profiles.keys() == targets.keys() == charts
for key in charts:
    assert len(goals[key]) == 32 and min(goals[key]) > 0
    assert tuple(goals[key]) == profiles[key]
    assert Q(targets[key], 10000) > (Q(73, 100) if key[0] == "6" else Q(367, 500))
assert goals["7B"][26:28] == [262, 262]
assert Q(7483, 10000) > Q(367, 500) and Q(7511, 10000) > Q(367, 500)
for (n, k), choices in table("descent", "CONTOUR").items():
    assert all(t > 100 and count > 0 for t, count in choices)
    assert sum(count for t, count in choices) == (1 if n-k == 2 else 128)
assert set(table("descent", "CONTOUR")) == {(n,k) for n in (6,7) for k in range(2,n-1)}
assert Q(16,5)**2 < Q(9,4)**3
assert Q(7,10)**3 < Q(11,32) and Q(10,7)**2 < Q(33,16)


def atan(d, terms):
    return sum(Q((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(terms))


lo = 16*atan(5,24)-4*atan(239,25)
hi = 16*atan(5,25)-4*atan(239,24)
assert Q(333,106) < Q("3.14159265358") < Q("3.141592653589793238") < lo
assert hi < Q("3.141592653589793239") < Q("3.14159265360") < Q(355,113)
assert hi**2 < Q(79,8)
assert (hi/2)**19/factorial(19) + Q("0.00000000001") < Q(1,10**9)
assert 2048*2**48 < 2**63
assert Q(9612,2**29)+Q(31,2**24)+Q(353,2**26) < Q(27,2**20)
assert sum(c*Q(7,4)**i for i,c in enumerate((74,123,321,109,244))) < 8192
print("Interface checks", len(charts), sum(map(len,goals.values())))
