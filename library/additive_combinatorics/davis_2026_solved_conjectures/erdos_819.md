---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_819
title: Deducing the cutoff formula for Problem 819
desc: |
  Cinna Davis proves that a set of exactly $\lfloor\sqrt N\rfloor$ elements
  of $[1,N]$ can realize $(1/2+o(1))N$ distinct sums in the same interval.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Cinna Davis,
[Sharp asymptotics for the Erdős–Freud sumset problems](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp),
11 December 2026, `README.md`, “The results” and “Deducing the
cutoff formula”, in the
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]].
The
[original posting](https://github.com/1337isnot1337/solved-conjectures/issues/1366#issuecomment-7639013117)
links the reviewed manuscript. See also the
[online edition](https://itsdavis.com/solved-conjectures/results/erdos-819-quasi-sidon/sharp/).
The repository's `LICENSE` gives the MIT license (read 20 December 2026).

**Statement.** For $A\subseteq\{1,\ldots,N\}$ of size
$\lfloor\sqrt N\rfloor$, count the distinct values of $a+b\le N$ with
$a,b\in A$, allowing $a=b$. The maximum $f(N)$ of
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]]
satisfies $f(N)=(1/2+o(1))N$ as $N\to\infty$.

**Proof.** Put $k=\lfloor\sqrt N\rfloor$. Counting unordered pairs
with repetition gives $f(N)\le k(k+1)/2$. For $M=\lfloor N/2\rfloor$,
the [[additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization|construction with one cell]]
gives a set of $a\sim\sqrt{2M}\sim\sqrt N$ integers in $[1,M]$
with $(1/2+o(1))N$ distinct sums. Every sum lies in $[2,2M]$.
The upper endpoint is $N$ for even $N$ and $N-1$ for odd $N$.

If $a>k$, deleting $r=a-k=o(\sqrt N)$ points loses at most
$r(2a-r+1)/2=o(N)$ sums, the number of pairs removed. If $a<k$,
add points in $[1,M]$, possible for large $N$ since $M\ge k$.
All existing sums survive additions. The construction works for
every sufficiently large $M$, giving the limit through all $N$.

**Read status.** Proof verified for the leading term in the
[[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/review|review]]
and [[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026, sections “Shared realization” and “Problem 819”.
The [[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/_index|reading record]]
identifies the four files used. No second term is asserted.
