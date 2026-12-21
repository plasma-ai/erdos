---
name: analysis/peilinliu66_dev_2026_jsp_000828_erdos_995_complete_lean_formalization/full_resolution
title: "JSP828.full_resolution"
desc: |
  The development claims estimates above and below the critical
  logarithmic exponent and a disproof of the double-logarithm bound.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Write $S_N(x)=\sum_{j<N} f(\{n_jx\})$, starting at zero,
with $n:\mathbb N\to\mathbb N$ and $f$ real and square-integrable on
$[0,1]$. The theorem states the conjunction of three assertions.

1. For any such $n,f$, almost every $x\in[0,1]$ satisfies
   $S_N(x)=o(N(\log N)^{1/2+\varepsilon})$ for every $\varepsilon>0$.
2. There are positive $n_j$ with $n_{j+1}\ge2n_j$ and a mean-zero
   $1$-periodic $f$ as above such that for almost every $x\in[0,1]$
   and all $\varepsilon>0$,
   $\limsup S_N(x)/(N(\log N)^{1/2-\varepsilon})=+\infty$.
3. It is false that for every $n$ satisfying $n_{j+1}>c n_j$ eventually
   for some $c>1$ and every such square-integrable $f$ of mean zero,
   $S_N=o(N\sqrt{\log\log N})$ almost everywhere.

**Source.**
[[analysis/peilinliu66_dev_2026_jsp_000828_erdos_995_complete_lean_formalization/_index|peilinliu66-dev]],
`JSP828/Main.lean`, line 14, and `FullResolution` in
`JSP828/Statement.lean`.

**Proof.** The theorem joins `universal_upper`, `near_sharp_lower` and
`negative_answer`. The last uses the lower example with
$\varepsilon=1/4$ in `JSP828/NegativeAnswer.lean`.

**Read status.** Claims checked. The statements and last comparison were
read on 2026-12-20 without a Lean replay.

**Bears on.** This formalizes the lower example of
[[../wiki/problems/discrepancy/E0995/claims/2026_04_20_ho|Ho's claim]]
on [[../wiki/problems/discrepancy/E0995/_index|Problem 995]].
