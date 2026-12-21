---
name: analysis/wentainx_2026_jsp_000971_erdos_1166/erdos_1166
title: JSP000971.erdos_1166
desc: |
  The formalization states an eventual log-squared upper bound for the
  number of distinct favorites, with a path-dependent constant.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[analysis/wentainx_2026_jsp_000971_erdos_1166/_index|The wentAInx development]],
[Final.lean](https://github.com/wentAInx/jsp-000971-erdos-1166/blob/v0.2.0/Final.lean),
`JSP000971.erdos_1166`.

**Statement.** Start planar simple random walk at the origin with
independent steps uniform on the four unit lattice vectors. For each $k$
let $F(k)$ contain every site tied for the most visits from time $0$
through $k$. For almost every path there are a real $C>0$ and an integer
$N\ge0$ such that for all $n\ge N$,

$$
\left|\bigcup_{k=0}^n F(k)\right|\le C(\log n)^2.
$$

**Proof pointer.** `Counting.lean` defines `historical` as the union
through time $n$. At any fixed value of the maximum visit count the sets
of maximizers are nested. The imported Problem 1165 argument supplies an
eventual bound of three maximizers. In `MaximumLog.lean` a summable
maximum tail follows from the estimate for visits at the origin, giving
an eventual upper bound of $2000(\log n)^2$ for the number of levels.
`ae_historicalLogBound` combines these two inputs.

**Read status.** Claims checked on 2026-12-20 against `Final.lean`,
`Counting.lean` and the walk law in `ErdosProblems/Erdos1165/Basic.lean`.
The assembly in `MaximumLog.lean` was read. The imported proofs were not
verified and the project was not rebuilt here.

## Bears on

- [[../wiki/problems/analysis/E1166/_index|Problem 1166]] asks for a fixed
  exponent. The exponent here is two, with a multiplicative constant.
