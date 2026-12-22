---
name: analysis/elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii/main_theorem
title: "Elbert's inequality (0.1) for real unit sublevel sets"
desc: |
  The greatest length for $|f|\le1$ is $2\sqrt2$ in each even degree and
  strictly smaller in each odd degree.
created: 2026-12-22T04:22:06Z
updated: 2026-12-22T04:22:06Z
---

***

## Statement

For an integer $n\ge1$ let $E_n$ be the supremum of
$|\{x\in\mathbb R:|f(x)|\le1\}|$ for $f(x)=\prod_{j=1}^n(x-x_j)$,
where every $x_j\in[-1,1]$. Repeated roots are allowed. Then

$$
E_n\le 2\sqrt2.
$$

For even $n$ equality holds at $(x^2-1)^{n/2}$. For odd $n$,
$E_n<E_{2n}=2\sqrt2$.

**Source.** [[analysis/elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii/_index|Elbert, Part II]],
p. 299, (0.1), and p. 320, final paragraph of §2.

**Read depth.** Claims checked, proof unreviewed. The
[[../wiki/problems/analysis/E1038/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/analysis/E1038/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC check the application below given the
published theorem.

## Proof pointer

Part II, §2 concludes the even case from (1.49) and (2.25) and uses
the comparison with degree $2n$ from Part I [2] for odd $n$.

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]].
The finite zero set of $f^2-1$ has measure zero. The bound therefore
applies with the same lengths for $|f|<1$. Taking $f=x^2-1$ gives
$0<x^2<2$ and hence length $2\sqrt2$.
