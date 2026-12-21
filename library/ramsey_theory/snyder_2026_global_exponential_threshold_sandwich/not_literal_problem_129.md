---
name: ramsey_theory/snyder_2026_global_exponential_threshold_sandwich/not_literal_problem_129
title: "not_literalProblem129. Failure already at two colors"
desc: |
  Star Fleet Math claims that no $C>1$ gives $R(n;3,2)<C^{\sqrt n}$ for
  every natural $n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In
[[ramsey_theory/snyder_2026_global_exponential_threshold_sandwich/_index|F-015]],
`Basic.lean` defines `RamseyAt N n r` to mean that every symmetric coloring
of vertex pairs on $N$ vertices with $r$ colors admits an $n$-set and a
color missing on triangles of distinct vertices in that set. Write
$R(n;3,r)$ for the infimum of such $N$ in the naturals. In `ExactFinal.lean`,
`not_literalProblem129` denies that for every $r\ge2$ there exists a real
$C>1$ with $R(n;3,r)<C^{\sqrt n}$ for all natural $n$.

**Proof pointer.** The proof specializes to $r=2$. It uses attainment of
the infimum and the colorings in `RamseyCounterexample.lean` on $2^t$
vertices in which every $60t$-set contains triangles of both colors.

**Read status.** Claims checked on 2026-12-20 against the definitions and
theorem, with selected proof steps. No build or replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0129/_index|#129]]. The failure for two
  colors would refute the full assertion as printed.
