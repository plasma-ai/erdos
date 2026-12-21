---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_fixed_length
title: Fixed length in Problem 1186
desc: |
  OpenAI Codex claims that the minimum count of monochromatic progressions
  divided by the square of the interval length converges for each fixed
  progression length.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** OpenAI Codex,
[Monochromatic progression densities on intervals and cycles](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/progressions/),
Section 1, in
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Cinna Davis's collection]].
The
[12 December 2026 version](https://github.com/1337isnot1337/solved-conjectures/blob/01c5f04e82915f67819b70af9a4b714a5119623b/results/costello-elvin-interval-limit/PROGRESSIONS.md)
is under the repository's MIT license (`LICENSE` read 20 December 2026).

**Statement.** For a fixed integer $k\ge2$, let $A(n,k)$ be the minimum,
over two-colorings of $[1,n]$, of the number of monochromatic progressions
$a,a+d,\ldots,a+(k-1)d$ there with $d\ge1$. The claim is that
$A(n,k)/n^2$ converges to the extremal constant $\delta_k$ of
[[../wiki/problems/additive_combinatorics/E1186/_index|Problem 1186]].

The proposed value is an infimum over two-color tables $C$ indexed by
residues modulo any positive integer $q$ and a partition of the unit
interval into finitely many equal subintervals. With $u,v$ independent
uniform residues modulo $q$, the expression is

$$
\delta_k=\inf_C\int_{\substack{x,t>0\\x+(k-1)t\le1}}
\Pr_{u,v}\bigl(C(u+iv,x+it)\text{ is constant for }0\le i<k\bigr)
\,dx\,dt .
$$

**Proof pointer.** Apply the collection's
[limit theorem for color patterns](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/)
to ordered tuples with all second differences zero. Reversal counts each
positive step twice and the constant tuples contribute $n$. The total
ordered count is $n^2/(k-1)+O_k(n)$, so the minimum monochromatic fraction
must be divided by $2(k-1)$ for the interval normalization.

**Read status.** Claims checked on 20 December 2026 against Section 1 and
the overview of the limit theorem. The reduction was read. The proof of
the limit theorem was not checked.
