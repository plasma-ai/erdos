# Mathematical subject for Problem 324

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-09-000013-v2, max-otc/crx-erdos-324 at a148f3fc5e2266efb9165090f3c212a829d59a43, archive member Challenge.lean.
Target Erdos324.erdos_324.

# wiki/problems/diophantine_problems/E0324/_index.md

**Statement.** Does there exist a polynomial $f(x)\in\mathbb{Z}[x]$ such that
all the sums $f(a)+f(b)$ with $a<b$ nonnegative integers are distinct?

# wiki/problems/diophantine_problems/E0324/claims/2026_12_12_guillabert.md

**Claim.** Max Guillabert claims that $(X+1)^n$ for a sufficiently large
odd integer $n$ gives distinct sums on the pairs $0\le a<b$, answering
[[problems/diophantine_problems/E0324/_index|Problem 324]] affirmatively.

# library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324.md

## Statement

**`Erdos324.erdos_324`** in
[`Solution.lean`](https://github.com/max-otc/crx-erdos-324/blob/a148f3fc5e2266efb9165090f3c212a829d59a43/Solution.lean)
of
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/_index|Guillabert's development]].
Guillabert states that there is an $f\in\mathbb Z[X]$ such that the map
$(a,b)\mapsto f(a)+f(b)$ is injective on the pairs of natural numbers
with $a<b$, zero included. The theorem takes no hypothesis.
