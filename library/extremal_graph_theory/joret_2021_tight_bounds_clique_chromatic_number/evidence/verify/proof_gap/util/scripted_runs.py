"""Scripted runs of the recoloring algorithm FIX on the graph of the review.

The algorithm is Algorithm 1 of Joret, Micek, Reed and Smid, Electron. J.
Combin. 28(3) (2021), P3.51, p. 5, with the lists L^v_u of p. 4 and the flaws
B_w, Z_w of p. 4, and the flaw order of Molloy, arXiv:1701.09133v2, p. 6
(every B before every Z; each kind by vertex label).

The graph: independent sets X (q vertices) and U (Delta - q vertices) with
every edge between them, a vertex b joined to all of X and U, and a vertex v
joined to all of U. Vertex ids are the labels: v = 0, b = 1, X = 2..q+1,
U = q+2..Delta+1, so v has the least label and b the next.

Parameters: Delta = 100, eps = 1/2, so L = Delta**(1/4) and every comparison
with L is made exactly in integers (|L_w| < L iff |L_w|**4 < Delta).
q = floor(1.5 * 100 / ln 100) = 32.

Each step applies a chosen outcome of the random recoloring. The program
checks that the outcome is allowed by the step's lists (so it has positive
probability) and evaluates every flaw from the definitions to find the flaw
the algorithm takes next. It checks three paths:

  P  the run of the reviewed paragraph (root call FIX(Z_b) on the all-blank
     coloring), for two outcomes of the first step that differ on U;
  C  root calls taken in the flaw order, so the first root call is at v;
  D  the run P continued for at least 2n steps by repeating a two-step cycle.

and one negative control (labels with b least), on which the check "the next
flaw is B_v" must fail. It exits 1 if any check fails.

Run from the repository root:
nice -n 19 python3 -I library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/util/scripted_runs.py
"""

import math
import sys
from itertools import product

DELTA = 100
Q = 32
N_VERTICES = DELTA + 2
V, B = 0, 1
X = list(range(2, Q + 2))
U = list(range(Q + 2, DELTA + 2))
BLANK = 0
COLOURS = frozenset(range(1, Q + 1))

failures = []


def check(condition, message):
    """Record one check; print its outcome."""
    print(("ok    " if condition else "FAIL  ") + message)
    if not condition:
        failures.append(message)


def build_graph():
    """Return the adjacency sets of the graph."""
    adj = [set() for _ in range(N_VERTICES)]
    for x in X:
        for u in U:
            adj[x].add(u)
            adj[u].add(x)
    for w in X + U:
        adj[B].add(w)
        adj[w].add(B)
    for u in U:
        adj[V].add(u)
        adj[u].add(V)
    return adj


ADJ = build_graph()


def distances():
    """Return all-pairs distances by breadth-first search."""
    table = []
    for source in range(N_VERTICES):
        dist = [None] * N_VERTICES
        dist[source] = 0
        frontier = [source]
        while frontier:
            nxt = []
            for w in frontier:
                for y in ADJ[w]:
                    if dist[y] is None:
                        dist[y] = dist[w] + 1
                        nxt.append(y)
            frontier = nxt
        table.append(dist)
    return table


DIST = distances()


def maximal_cliques():
    """Return all maximal cliques (Bron-Kerbosch with pivot)."""
    found = []

    def expand(r, p, x):
        if not p and not x:
            found.append(frozenset(r))
            return
        pivot = max(p | x, key=lambda w: len(ADJ[w] & p))
        for w in list(p - ADJ[pivot]):
            expand(r | {w}, p & ADJ[w], x & ADJ[w])
            p = p - {w}
            x = x | {w}

    expand(set(), set(range(N_VERTICES)), set())
    return found


CLIQUES = [c for c in maximal_cliques() if len(c) >= 2]


def avail(w, col):
    """L_w: Blank and the colours not on N(w)."""
    return {BLANK} | (COLOURS - {col[y] for y in ADJ[w]})


def flaw_b(w, col):
    """B_w: |L_w| < L, with L**4 == DELTA."""
    return len(avail(w, col)) ** 4 < DELTA


def flaw_z(w, col):
    """Z_w: sum over c in L_w of |T_{w,c}| > L |L_w| / 10."""
    lw = avail(w, col)
    total = 0
    for y in ADJ[w]:
        if col[y] == BLANK:
            total += len((avail(y, col) & lw) - {BLANK})
    return (10 * total) ** 4 > DELTA * len(lw) ** 4


def least_flaw(centre, col, rank):
    """The flaw the while loop of FIX at centre takes next, or None."""
    order = sorted(range(N_VERTICES), key=lambda w: rank[w])
    for w in order:
        if DIST[centre][w] <= 2 and flaw_b(w, col):
            return ("B", w)
    for w in order:
        if DIST[centre][w] <= 3 and flaw_z(w, col):
            return ("Z", w)
    return None


def least_flaw_anywhere(col, rank):
    """The least flaw of the whole coloring in the flaw order."""
    order = sorted(range(N_VERTICES), key=lambda w: rank[w])
    for w in order:
        if flaw_b(w, col):
            return ("B", w)
    for w in order:
        if flaw_z(w, col):
            return ("Z", w)
    return None


def step_lists(centre, col):
    """L^centre_u for u in N(centre): Blank and colours not on N(u) - N(centre)."""
    outside = {}
    for u in ADJ[centre]:
        seen = {col[y] for y in ADJ[u] - ADJ[centre]}
        outside[u] = {BLANK} | (COLOURS - seen)
    return outside


def is_partial_clique_colouring(col):
    """No maximal clique of size at least two is monochromatic and not Blank."""
    for clique in CLIQUES:
        colours = {col[w] for w in clique}
        if len(colours) == 1 and colours != {BLANK}:
            return False
    return True


def run_step(centre, col, outcome):
    """Apply one recoloring of N(centre); return the new coloring and a record."""
    lists = step_lists(centre, col)
    allowed = all(outcome[u] in lists[u] for u in ADJ[centre])
    erased = {u: col[u] for u in ADJ[centre]}
    in_lists = all(erased[u] in lists[u] for u in ADJ[centre])
    flaw_held = flaw_b(centre, col) or flaw_z(centre, col)
    big_lambda = math.prod(len(lists[u]) for u in ADJ[centre])
    new = list(col)
    for u in ADJ[centre]:
        new[u] = outcome[u]
    record = {
        "allowed": allowed,
        "erased_in_lists": in_lists,
        "flaw_held": flaw_held,
        "lambda": big_lambda,
        "lists": lists,
        "lists_unchanged": step_lists(centre, new) == lists,
        "partial_clique": is_partial_clique_colouring(new),
    }
    return new, record


def indexed_set_size(centre, col, lists):
    """Count assignments from the lists for which B_centre or Z_centre holds."""
    members = sorted(ADJ[centre])
    count = 0
    for values in product(*(sorted(lists[u]) for u in members)):
        trial = list(col)
        for u, c in zip(members, values):
            trial[u] = c
        if flaw_b(centre, trial) or flaw_z(centre, trial):
            count += 1
    return count


def outcome_x_and_u(shift):
    """X gets colours 1..q bijectively; U gets all q colours, shifted."""
    outcome = {}
    for i, x in enumerate(X):
        outcome[x] = i + 1
    for j, u in enumerate(U):
        outcome[u] = (j + shift) % Q + 1
    return outcome


def blank_u():
    """The only outcome of a step whose lists are all {Blank}."""
    return {u: BLANK for u in U}


def check_bad_step(centre, col, label):
    """Run the step at v whose lists are {Blank}; check the reviewed claims."""
    new, record = run_step(centre, col, blank_u())
    check(all(record["lists"][u] == {BLANK} for u in U),
          f"{label}: every L^v_u is {{Blank}}")
    check(record["allowed"], f"{label}: the step blanks U")
    check(not record["erased_in_lists"],
          f"{label}: the erased coloring is not an assignment from the lists")
    check(record["flaw_held"], f"{label}: B_v held before the step")
    check(record["lambda"] == 1, f"{label}: Lambda = 1 at this step")
    check(indexed_set_size(centre, col, record["lists"]) == 0,
          f"{label}: no assignment from the lists has B_v or Z_v")
    check(2 * record["lambda"] < DELTA ** 4,
          f"{label}: the per-line bound 2 Delta^-4 Lambda is below 1")
    return new


def graph_checks():
    """Degrees, maximal cliques and clique chromatic number."""
    check(Q == math.floor(1.5 * DELTA / math.log(DELTA)),
          "q = floor((1 + eps) Delta / ln Delta) with eps = 1/2")
    check(max(len(a) for a in ADJ) == DELTA, "maximum degree is Delta")
    expected = {frozenset({B, u, x}) for u in U for x in X}
    expected |= {frozenset({V, u}) for u in U}
    check(set(CLIQUES) == expected,
          "maximal cliques are the triangles {b,u,x} and the edges {v,u}")
    two = [1 if w in (B, V) else 2 for w in range(N_VERTICES)]
    check(all(len({two[w] for w in c}) == 2 for c in CLIQUES),
          "the 2-coloring {b,v} / X and U is a clique coloring")
    check(len(CLIQUES) > 0, "one colour is not enough (a maximal clique exists)")


def path_p(rank):
    """The reviewed run: root FIX(Z_b) on the all-blank coloring."""
    blank = [BLANK] * N_VERTICES
    check(flaw_z(B, blank), "P: Z_b holds in the all-blank coloring")
    results = []
    for shift in (0, 1):
        label = f"P(shift {shift})"
        col1, rec1 = run_step(B, blank, outcome_x_and_u(shift))
        check(all(len(rec1["lists"][u]) == Q + 1 for u in ADJ[B]),
              f"{label}: every list of the first step is full")
        check(rec1["allowed"] and rec1["erased_in_lists"] and rec1["flaw_held"],
              f"{label}: the first step is regular")
        check(rec1["partial_clique"], f"{label}: sigma_1 is a partial clique coloring")
        check(rec1["lists_unchanged"], f"{label}: lists unchanged in the first step")
        nxt = least_flaw(B, col1, rank)
        check(nxt == ("B", V), f"{label}: the next flaw is B_v")
        col2 = check_bad_step(V, col1, label)
        results.append((col1, col2, [("Z", B), nxt]))
    check(results[0][0] != results[1][0],
          "P: the two first-step outcomes differ")
    check(results[0][1] == results[1][1] and results[0][2] == results[1][2],
          "P: both give the same coloring after step 2 and the same flaws")
    return results[0][1]


def path_c(rank):
    """Root calls in the flaw order: the first root call is at v."""
    blank = [BLANK] * N_VERTICES
    check(not any(flaw_b(w, blank) for w in range(N_VERTICES)),
          "C: no B flaw holds in the all-blank coloring")
    check(all(flaw_z(w, blank) for w in range(N_VERTICES)),
          "C: every Z flaw holds in the all-blank coloring")
    root = least_flaw_anywhere(blank, rank)
    check(root == ("Z", V), "C: the least flaw of the all-blank coloring is Z_v")
    col1, rec1 = run_step(V, blank, {u: 1 for u in U})
    check(rec1["allowed"] and rec1["erased_in_lists"] and rec1["flaw_held"],
          "C: step 1 (U all colour 1) is regular")
    nxt = least_flaw(V, col1, rank)
    check(nxt == ("Z", B), "C: the next flaw is Z_b")
    col2, rec2 = run_step(B, col1, outcome_x_and_u(0))
    check(rec2["allowed"] and rec2["erased_in_lists"] and rec2["flaw_held"],
          "C: step 2 (X and U all q colours) is regular")
    check(rec2["partial_clique"], "C: sigma_2 is a partial clique coloring")
    nxt = least_flaw(B, col2, rank)
    check(nxt == ("B", V), "C: the next flaw is B_v")
    check_bad_step(V, col2, "C step 3")


def path_d(col, rank):
    """Continue run P: repeat (FIX(B_b), FIX(B_v)) until 2n steps are done."""
    steps, bad = 2, 1
    target = 2 * N_VERTICES
    ok = True
    while steps < target:
        if least_flaw(V, col, rank) != ("B", B):
            ok = False
            break
        col, rec = run_step(B, col, outcome_x_and_u(0))
        ok = ok and rec["allowed"] and rec["erased_in_lists"] and rec["flaw_held"]
        if least_flaw(B, col, rank) != ("B", V):
            ok = False
            break
        lists = step_lists(V, col)
        ok = ok and all(lists[u] == {BLANK} for u in U)
        erased_in = all(col[u] in lists[u] for u in U)
        col, rec = run_step(V, col, blank_u())
        ok = ok and rec["allowed"] and not erased_in
        steps += 2
        bad += 1
    check(ok and steps >= target,
          f"D: a run of {steps} >= 2n = {target} steps, each outcome allowed,"
          f" with {bad} steps whose erased coloring is outside the lists")


def negative_control():
    """With b least, the flaw after the first step is B_b, not B_v."""
    rank = list(range(N_VERTICES))
    rank[V], rank[B] = rank[B], rank[V]
    blank = [BLANK] * N_VERTICES
    col1, _ = run_step(B, blank, outcome_x_and_u(0))
    nxt = least_flaw(B, col1, rank)
    check(nxt == ("B", B) and nxt != ("B", V),
          "control: with b least the next flaw is B_b, so the B_v check can fail")


def main():
    rank = list(range(N_VERTICES))
    graph_checks()
    col2 = path_p(rank)
    path_c(rank)
    path_d(col2, rank)
    negative_control()
    if failures:
        print(f"{len(failures)} check(s) failed")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
