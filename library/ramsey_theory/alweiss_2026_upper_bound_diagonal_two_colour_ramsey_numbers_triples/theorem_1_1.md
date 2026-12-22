---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1
title: Theorem 1.1 on the diagonal two-color Ramsey number of triples
desc: |
  For some absolute $C$ and all sufficiently large $n$, the two-color
  Ramsey number of triples satisfies $\log\log r_3(n,n)\le C(\log n)^3$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:07:55Z
---

***

**Source.**
[[ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/_index|Alweiss's preprint]],
[Hexagon 2612.02598v2](https://hexagonmath.org/pdf/2612.02598v2),
19 December 2026, Theorem 1.1 and the consequence on p. 1. The theorem
has the same statement on p. 1 of v1.

**Statement.** Let $r_3(n,n)$ be the least $N$ such that in every
red-blue coloring of the triples of $[N]$, some $n$ points have all
their triples the same color. There is an absolute $C$ such that, for
all sufficiently large integers $n$, with natural logarithms,

$$
\log\log r_3(n,n)\le C(\log n)^3.
$$

For each fixed $c>0$ this gives $r_3(n,n)<2^{2^{n^c}}$ for all
sufficiently large $n$ depending on $c$. Indeed the double logarithm
of the right side is $n^c\log 2+\log\log 2$ and $(\log n)^3=o(n^c)$.

**Proof sketch.** In §§1.1–1.3, pp. 1–4, first take $n=2^{p+1}$ and
suppose neither color has an $n$-clique. Starting with all pairs, apply
Lemma 1.2 at successive levels, changing the sampling law on vertices.
The split sets aside a small mass of pairs. In each remaining class,
red cliques of half the current target size either have small weighted
mass or admit extensions to red cliques of the current size in the
parent class, outside an exceptional set.

Induct down from the absence of red $n$-cliques. In the extension case,
(1.6) bounds the child mass by charging the extensions to the parent
and using the old weight bound on the exception. This needs only an
unconditional bound on the exceptional probability. At level $p$ the
target size is two, so with unit weights the estimates bound the
probability of drawing two distinct vertices. Including pairs set
aside at all levels, this probability is less than $1/10$. Yet the
final law has largest atom at most $e^{R_0}/N$, so for
$N\ge10e^{R_0}$ the probability of a collision is at most $1/10$ as
well. The two probabilities must sum to one.

The parameter choices give $\log R_0=O((\log n)^3)$. In particular,
the extension cost is $n^Cd+t^C$ in the notation of Lemma 1.2. The
coefficient of $d$ is independent of $t$ through all $p$ steps. Round
a general target up to the next power of two and restrict the
resulting clique to the requested size.

**Dependencies.** The splitting lemma (Lemma 1.2, pp. 1–2) uses the
absence of a blue $n$-clique. Sections 2–13, pp. 10–68, prove it,
including the bounds on changes of law. The three references on p. 1
identify formulations. No previous Ramsey bound enters the proof.
In particular,
[Conlon, Fox and Sudakov](https://arxiv.org/pdf/1501.02474v3#page=7),
§2.2, Conjecture 2.6, display a linear top exponent $c't$. The
consequence for every fixed positive power is stronger than the
negation of that display.

**Read status.** Proof verified for Theorem 1.1 of Hexagon v2. The
[[ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/report|whole review]]
and its
[[ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/grade|independent grade]]
of 22 December 2026 UTC cover the full written proof, including Lemma
1.2 and the further consequence on p. 1. The
[[ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/_index|review record]]
also identifies five focused checks and their limits.
For v1 only the statement was checked.

**Bears on.** The bound excludes every fixed positive linear term in
the top exponent in [[../wiki/problems/ramsey_theory/E0564/_index|Problem 564]].
The double logarithm is $o(n)$, so the proposed lower bound in
[[../wiki/problems/ramsey_theory/E0562/_index|Problem 562]] fails at $r=3$.
