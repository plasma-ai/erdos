---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f
title: "Theorem F: f(n) tends to infinity"
desc: |
  States that for every K the factorial n! is, for all large n, not a product
  of two or more distinct integers in an interval of length K, so that the
  least spread f(n) of Problem 393 tends to infinity, with f(n) at least
  (1/23 - o(1)) log n; deduced from a three-term height bound.
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:22Z
---

***

## Statement

Here $f(n)$ is, for $n\ge2$, the least $m\ge1$ such that $n!$ is a product of
distinct positive integers whose least and greatest differ by $m$ (p. 3, where
the paper writes integers and $n\ge1$), the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]].

**Theorem F** (p. 3). Every fixed width is eventually excluded: for each $K$,
once $n$ is large enough $n!$ is not the product of two or more distinct
integers that fit in an interval of length $K$. So $f(n)\to\infty$, and the
rate stated is $f(n)\ge(1/23-o(1))\log n$.

**Proposition 8.1** (p. 10), on which it rests, is a height bound for three
terms. The weights are $\gamma_\pm(0)=0$, $\gamma_\pm(1)=-\tfrac12$,
$\gamma_+(k)=0.309(k-2)$ and $\gamma_-(k)=0.155(k-2)$ for $k\ge2$, and
$\kappa(0)=0$, $\kappa(k)=\min(0,k/3-1)$ for $k\ge1$. For pairwise coprime
positive integers with $u+d=v$, each prime gets a cost $c(p)$: $-3$ at $p=2$
and $p=3$, and $\gamma_+(v_p(u))+\gamma_-(v_p(v))+\kappa(v_p(d))$ at $p\ge5$.
The proposition bounds the total,

$$\sum_pc(p)\log p\le\max\bigl(\tfrac13\log v,\,10\bigr)+2.333,$$

and gives the same bound with $u$ and $v$ exchanged in the weights.

The paper does not present $f(n)\to\infty$ as first (pp. 2, 4): Luca deduced
it from the abc conjecture, and the paper says that OpenAI's development
contains a Lean proof of abc from which Kosters derived $f(n)\to\infty$ in
Lean. It presents its own route as one that uses the height inequality alone
and gives a rate.

**Source.** J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers*, preprint dated 17
December 2026, 23 pp.; Theorem F, p. 3; Proposition 8.1, p. 10, with its
proof outline on p. 11; proof of Theorem F, p. 11. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]]
names the edition read.

**Read status.** Claims checked: the statements of Theorem F and Proposition
8.1 were read clause by clause on the print. The paper gives Proposition 8.1 a
proof outline only and refers to its Lean proof for the rest. The card records
how far the proofs were read and why the results are recorded as stated, not
as verified here.

## Proof pointer

*Proposition 8.1* (outline, p. 11). The paper applies the height inequality of
OpenAI's Lean development, which it calls `Cyclic.Global`, to the row
$(y+x,\,y-x)$ with $x^2=\pm u$, $y^2=\pm v$ and $y^2-x^2=d$. At a prime not
dividing $d$ both entries are units and the local analysis for a consecutive
pair applies; at a prime dividing $d$ the inactive clause costs
$\kappa(v_p(d))$; the primes $2$ and $3$ are charged a flat $-3$. The complete
proof is said to be the Lean theorem `height3` of the paper's own tree.

*Theorem F* (p. 11). Let $n!$ be the product of a set $S$ of at least two
integers in $[a,a+K]$, with least element $u$ and greatest $v$, and take
$n\ge K$, as one may for a fixed $K$. Dividing $u$, $v$ and $v-u$ by
$\gcd(u,v)\le K$ gives a coprime triple $u'+d'=v'$ with $d'\le K$, so every
prime of $u'v'd'$ is at most $n$. Adding Proposition 8.1 for both
orientations, with $\prod_{p\le n}p\le4^n$ and the flat cost at $2$ and $3$,
gives $\log v'\le23n+O(\log K+1)$. Since $n!\le v^{K+1}$, this forces
$n\log n-n\le(K+1)(23n+O(\log K+1))$, which fails once $\log n$ exceeds
$23(K+1)$ plus a lower-order term.

*In Lean.* The target `spread_eventually_false` of the tree's
`Challenge.lean` states the first sentence of Theorem F, for sets of at least
two distinct natural numbers in an interval of length $K$. The paper's
Appendix A (p. 22) lists the rate $1/23$ as proved on paper only. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
holds the Lean tree. In the Linux replay of 2026-12-21 the target passed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|receipt]]).
A graded statement review of 20 December found the target faithful to the
first sentence of Theorem F
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/grade|grade]]).
Its verdict on the Problem 393 targets as a whole, refuted-as-stated, rests on
two other targets, those for Theorem J(b) and Proposition 8.3, which state
weaker bounds than the paper's.
A second graded review, to which those two targets were put in their weaker
forms, found all ten faithful, with the verdict refutation-failed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/grade|grade]]).

## Dependencies

Proposition 8.1 of the paper, and through it the height inequality of OpenAI's
Lean development for Beal's conjecture, which is not refereed and has
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|its own page]];
the OpenAI files that the paper's tree vendors are inside the card's evidence
archive. The bound $\prod_{p\le n}p\le4^n$.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: the
  theorem states, with no hypothesis, the consequence that Luca's theorem
  gives under the abc conjecture.
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|Theorem I]]
  and
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|Theorem J]]
  of the same paper are stronger.
