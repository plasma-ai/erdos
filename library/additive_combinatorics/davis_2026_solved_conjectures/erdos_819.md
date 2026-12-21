---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_819
title: Deducing the cutoff formula for Problem 819
desc: |
  Cinna Davis claims that a set of exactly $\lfloor\sqrt N\rfloor$ elements
  of $[1,N]$ can realize $(1/2+o(1))N$ distinct sums in the same interval.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[Sharp asymptotics for the Erdős–Freud sumset problems](https://itsdavis.com/solved-conjectures/results/erdos-819-quasi-sidon/sharp/),
11 December 2026, “The results” and “Deducing the cutoff formula” in the
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]].
The
[original posting](https://github.com/1337isnot1337/solved-conjectures/issues/1366#issuecomment-7639013117)
links the
[manuscript](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp).
The repository's `LICENSE` gives the MIT license (read 20 December 2026).

**Statement.** For $A\subseteq\{1,\ldots,N\}$ of size
$\lfloor\sqrt N\rfloor$, count the distinct values of $a+b\le N$ with
$a,b\in A$, allowing $a=b$. The maximum $f(N)$ of
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]]
is claimed to satisfy $f(N)=(1/2+o(1))N$ as $N\to\infty$.

**Proof pointer.** The upper bound counts unordered pairs with repetition.
For $M=\lfloor N/2\rfloor$, the one-entry probability vector in the
construction gives a set of $(\sqrt2+o(1))\sqrt M$ integers in $[1,M]$
with all but $o(M)$ of the possible distinct sums. The construction uses
cyclic sets with few differences, random translations and a common dilation,
then extra modular coordinates to separate sums. All sums fit the cutoff.
Adjusting the cardinality by $o(\sqrt N)$ changes the count by $o(N)$.

**Read status.** Claims checked on 20 December 2026 against the original
`README.md` and the web exposition. The construction outline and the
deduction for the cutoff were read. The supporting proofs were not checked.
