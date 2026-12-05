---
name: problems/factorials_binomials/E0390
title: Problem 390
desc: |
  Asks whether there is a constant $c$, and what it is, with
  $f(n)-2n\sim cn/\log n$, where $f(n)$ is the least $m$ such that
  $n!=a_1\cdots a_k$ with $n<a_1<\cdots<a_k=m$.
tags:
- Number theory
- Factorials
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T02:37:01Z
---

# Problem 390

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0390/claims/_index|claims/]]: The 3 claim pages of Problem 390, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(n)$ be the minimal $m$ such that

$$
n! = a_1\cdots a_k
$$

with $n< a_1<\cdots <a_k=m$. Is there (and what is it) a constant $c$ such that

$$
f(n)-2n \sim c\frac{n}{\log n}?
$$

**Formulation.** The erdosproblems.com wording is the question of Erdős and
Graham [ErGr80, display (6), printed p. 75], who write
$n!=(n+i_1)\cdots(n+i_k)$ with $0<i_1<\cdots<i_k$ and ask for the constant in
$\min i_k=n+cn/\log n$, and of Erdős, Guy and Selfridge [EGS82, p. 244]. The
logarithm is natural: [EGS82] writes $\ln$, and every constant below is for
the natural logarithm. For $n\le2$ no product of integers greater than $n$
equals $n!$, so $f(n)$ is defined for $n\ge3$.

**Status.** Shouqiao Wang's manuscript of July 2026 [Wan26] claims the answer
yes, with

$$
c=C_0=\frac{\sum_{r=1}^{13}\frac{1}{(r+1)(2r+1)}}{\sum_{p\le23}\frac{1}{p-1}}
=\frac{4029639598}{25970038185}=0.15516\ldots,
$$

the sum in the denominator running over the primes $p\le23$. The manuscript
says that its proof was found by GPT-5.6; the claim is recorded on
[[problems/factorials_binomials/E0390/claims/2026_07_18_wang|its claim page]].
Its lower bound is the thirteen-layer argument of Samuel Mausberg's note of
May 2026 [Mau26], written with GPT-5.5 Pro, which states that
$\liminf_{n\to\infty}(f(n)-2n)\log n/n\ge C_0$
([[problems/factorials_binomials/E0390/claims/2026_05_02_mausberg|claim page]]);
its upper bound, a construction filling most of its 117 pages, is new. Neither
work is refereed, and this repository has not checked either proof. Before
them, Erdős, Guy and Selfridge [EGS82, Theorem 3] stated that $f(n)-2n$ has
exact order $n/\log n$
([[problems/factorials_binomials/E0390/claims/1982_01_01_erdos_guy_selfridge|claim page]]):
their proof gives a lower constant arbitrarily close to $1/9$ and the upper
constant $1.7$, and they expected the limit constant to exist.

**Source.** [erdosproblems.com/390](https://www.erdosproblems.com/390), accessed
2026-12-05: the problem page (header key [ErGr80]; commentary crediting
$f(n)-2n\asymp n/\log n$ to [EGS82]; a formalized statement; OEIS A193429),
its discussion thread of three comments (30 August 2025, 2 and 3 May 2026) and
its proof-claims tab with one claim (19 July 2026). Cite as: T. F. Bloom,
Erdős Problem #390, https://www.erdosproblems.com/390, accessed 2026-12-05.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève (1980); Section 8, display (6) and the remark
  after it, printed p. 75. Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [EGS82] Erdős, P. and Guy, R. K. and Selfridge, J. L., Another property of
  $239$ and some related questions. Proceedings of the Eleventh Manitoba
  Conference on Numerical Mathematics and Computing (Winnipeg, 1981), Congr.
  Numer. 34 (1982), 243--257, Zbl 0536.10007; Theorem 1, p. 243; Theorem 3
  and the expected asymptotic, p. 244; proof of Theorem 3, pp. 255--256.
  Library home:
  [[../library/factorials_binomials/erdos_1982_another_property_239_related_questions/_index|erdos_1982_another_property_239_related_questions]];
  result pages
  [[../library/factorials_binomials/erdos_1982_another_property_239_related_questions/theorem_1|Theorem 1]]
  and
  [[../library/factorials_binomials/erdos_1982_another_property_239_related_questions/theorem_3|Theorem 3]].
- [Tao25] Tao, T., comment in the erdosproblems.com forum thread of Problem
  390, 30 August 2025, https://www.erdosproblems.com/forum/thread/390.
- [Mau26] Mausberg, S., A Thirteen-Layer Lower Bound for Erdős Problem #390.
  Note dated 2 May 2026, 4 pp., posted in the erdosproblems.com forum thread
  of the problem; Theorem 1, p. 2; the choice of thirteen layers, p. 2;
  Remark 1, p. 4. Library home:
  [[../library/factorials_binomials/mausberg_2026_thirteen_layer_lower_bound_erdos_problem/_index|mausberg_2026_thirteen_layer_lower_bound_erdos_problem]];
  result page
  [[../library/factorials_binomials/mausberg_2026_thirteen_layer_lower_bound_erdos_problem/theorem_1|Theorem 1]].
- [Wan26] Wang, S., A Proposed Solution to Erdős Problem 390. Manuscript in
  the author's repository github.com/ShouqiaoW/erdos, folder 390, revision of
  22 July 2026, 117 pp.; Theorem 1.1, p. 3; Lemma 3.1, p. 9; Lemma 3.2,
  p. 10; Theorem 10.3, p. 115; Appendix A, p. 116. Library home:
  [[../library/factorials_binomials/wang_2026_proposed_solution_erdos_problem_390/_index|wang_2026_proposed_solution_erdos_problem_390]].
- [ACRSTUV25] Alexeev, B., Conway, E., Rosenfeld, M., Sutherland, A. V., Tao,
  T., Uhr, M. and Ventullo, K., Decomposing a factorial into large factors.
  arXiv:2503.20170 (v4, 3 April 2026); on Problem 391, cited here only as the
  work [Tao25] points to. Library home:
  [[../library/factorials_binomials/alexeev_2025_decomposing_factorial_into_large_factors/_index|alexeev_2025_decomposing_factorial_into_large_factors]].
- [OEIS] Marshall, W. R., Sequence A193429, The On-Line Encyclopedia of
  Integer Sequences (31 July 2011; revision 31, 2 May 2026): $f(n)$ for
  $n\ge3$, with a table of values to $n=168$.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/390.lean),
read on 2026-12-05 (last changed 14 October 2026), states the existence of
$c$ as `erdos_390`, marked research open, and the order of magnitude as
`erdos_390.variants.theta`, marked research solved and credited to [EGS82]; it
does not ask for the value of $c$. Wang added a
[Lean development](https://github.com/ShouqiaoW/erdos/tree/61325b10bbdc29f4fb5e0618b414b9f2189333ad/390/lean)
for Theorem 1.1 to the same repository on 28 July 2026, with a bridge to the
formal-conjectures definition of $f$. The community database
([teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml),
read 2026-12-05) lists it as "Machine-checked against Mathlib; bridged to the
Formal Conjectures statement" and keeps the informal status open, since the
development is "Not yet digested by a human reader". This repository has not
built it; what it contains is recorded on
[[problems/factorials_binomials/E0390/claims/2026_07_18_wang|the claim page]].

## Current assessment

**The question.** For $n\ge3$ let $f(n)$ be the least possible largest factor
when $n!$ is written as a product of distinct integers greater than $n$. The
problem asks whether $(f(n)-2n)\log n/n$ has a limit, and what it is. Theorem 1
of [EGS82] (p. 243) states that no such product has all its factors at most
$2n$ once $n>239$, so $f(n)>2n$ from then on. Erdős and Graham [ErGr80,
printed p. 75] credit Erdős and Selfridge with $\min i_k=n+cn/\log n$, "which
is in fact the right order of magnitude", and add: "However, the exact value
of $c$ is not known." erdosproblems.com gives the question with the remark that
Erdős, Guy and Selfridge showed $f(n)-2n\asymp n/\log n$; Bloom's catalog
labeled it OPEN (LEAN) in the copies of 4 and 5 September 2026, before
erdosproblems.com stopped showing labels on 6 October 2026. OEIS A193429 lists
$f(n)$ for $n\le168$ (not recomputed here).

**What the literature states.** Theorem 3 of [EGS82] (p. 244;
[[../library/factorials_binomials/erdos_1982_another_property_239_related_questions/theorem_3|result page]])
states that there are constants $0<c_1<c_2$ with
$2n+c_1n/\ln n<f(n)<2n+c_2n/\ln n$ for all sufficiently large $n$. In the
proof (pp. 255--256), each prime $p\in(n/2,2n/3)$ divides $n!$ exactly once,
so $2p$ and $3p$ cannot both be factors. About $n/(6\ln n)$ multiples of $2$
or $3$ in $(n,f(n)]$ are therefore left out, and since the exponents of $2$
and $3$ in $n!$ are $n+O(\ln n)$ and $n/2+O(\ln n)$, the interval must reach
far enough beyond $2n$ to make up the loss; this gives $c_1$ arbitrarily close
to $1/9$. The upper bound starts from $(n+1)\cdots(2n)=\binom{2n}{n}\,n!$. The
prime powers dividing $\binom{2n}{n}$, multiplied by powers of $2$ into
$(n,2n]$, are cancelled, which leaves $n!=2^m\prod(n+i)$ over most $i\le n$,
and the factor $2^m$ is absorbed by doubling the first $m$ of the $n+i$, so
that $f(n)<2n+2m(1+o(1))$. Counting the primes of $\binom{2n}{n}$ in the
ranges $(n/(w+1),2n/(2w+1)]$ bounds $m$ by $n/\ln n$ times a series that the
authors bound by $0.85$ (its sum is $0.8456\ldots$, recomputed here), so
$c_2=1.7$ (p. 256). The authors add (p. 244) that "No doubt there is a
constant $c$" with $f(n)=2n+cn/\ln n+o(n/\ln n)$, perhaps provable by a more
careful use of their method. The paper appeared in a conference proceedings
volume, reviewed in zbMATH; no record of refereeing was found.

**The thirteen-layer lower bound.** In the erdosproblems.com thread
[Tao25], Tao recast the argument of [EGS82] through the identity above. He
observed that its lower bound ignores the further primes in $(2n/6,2n/5]$,
$(2n/8,2n/7]$ and so on, and that its upper bound balances only powers of $2$;
he suggested that methods of [ACRSTUV25], written for the related Problem 391,
may be relevant. Mausberg's note [Mau26], written with GPT-5.5 Pro, quantifies
the first of these remarks in its
[[../library/factorials_binomials/mausberg_2026_thirteen_layer_lower_bound_erdos_problem/theorem_1|Theorem 1]]
(p. 2). It uses the complement form: for $M>n$, $f(n)\le M$ exactly when
$Q(n,M)=M!/(n!)^2$ is a product of distinct integers in $(n,M]$. Let
$M=2n+h$ with $h=O(n/\log n)$ and $1\le r\le13$. Every prime $P$ with
$M/(2r+2)<P\le M/(2r+1)$ and $n/(r+1)<P\le n/r$ divides $Q(n,M)$ exactly once,
so it lies in a single factor $Pq$ with $r+1\le q\le2r+1$, and such a
$q\le27$ has a prime factor at most $23$. Layer $r$ holds
$(1/((r+1)(2r+1))+o(1))\,n/\log n$ such primes, while the exponents of the
primes up to $23$ in $Q(n,M)$ total $h\sum_{p\le23}1/(p-1)+O(\log n)$.
Comparing the two gives $h\ge(C_0-o(1))\,n/\log n$, and $C_0>1/9$. The note's
Remark 1 (p. 4) says that its count is a necessary condition only, and the
note claims no upper bound; on p. 2 it says that stopping at thirteen layers
suits this particular cut and is no claim of global optimality. A commenter
in the thread reported on 3 May 2026 that a standard check had found no
issues.

**The claimed answer.** Wang's manuscript [Wan26] was posted in the author's
GitHub repository on 18 July 2026, revised on 19 and 22 July, and submitted
as a proof claim on erdosproblems.com on 19 July 2026. Its Theorem 1.1 (p. 3)
claims that $f(n)=2n+C_0n/\log n+o(n/\log n)$. Its lower bound, Lemma 3.2
(p. 10), is Mausberg's argument, after Lemma 3.1 (p. 9), which rules out
every $M\le2n$ for large $n$; Theorem 1 of [EGS82] states this for $n>239$.
Its upper bound, Theorem 10.3 (p. 115), states that for fixed $c>C_0$ and
$M=2n+\lceil cn/\log n\rceil$, every sufficiently large $n$ has a set of
distinct integers in $(n,M]$ with product $Q(n,M)$; the complement of that set
in $(n,M]$ is a factorization of $n!$ with largest factor at most $M$. The
construction, in Sections 4 to 10, assigns the large primes through an exact
allocation of cofactors whose finite part is a rational certificate checked by
a companion Python script. It then fits the exponents of the smaller primes
fractionally, with smooth-number estimates and a Poisson–Dickman model, and
turns the result into a set of distinct integers by local switches and a final
rounding step. Appendix A (p. 116) says that the script checks the
certificate's finitely many rational claims and none of the analytic steps.
The manuscript says that the solution was found by GPT-5.6. Since the claimed
constant is the thirteen-layer bound itself, the claim implies that this cut
is sharp, which Mausberg's note leaves open. The external Lean development
under Formalization above is meant to prove the same theorem; this repository
has not built it.

**Remaining gaps.** Whether the limit exists, and whether it equals $C_0$,
rests on the upper bound of [Wan26] and its Lean development, neither checked
here. Without them, the sources state the order of magnitude, with
$\liminf(f(n)-2n)\log n/n\ge C_0$ from [Mau26] and
$\limsup(f(n)-2n)\log n/n\le1.7$ from [EGS82]; the search found no other
improvement of either constant.

**Search scope and read depth.** The status search of 2026-12-05 covered the
erdosproblems.com problem page, thread and proof-claims tab as saved that day
(and the copies of 4 and 5 September and 13 October 2026, for the label); the
erdosproblems.ai discussion record of the problem (no claims, no comments);
arXiv API queries on the problem number, the title of [EGS82], factorials
written as products of distinct factors, and the authors Mausberg and Wang (no
posting of [Mau26] or [Wan26] found); web searches on the problem, its
constant and [EGS82]; the zbMATH Open record of [EGS82]; the formal-conjectures
file and its history; the community database; the history of the folder of
[Wan26] (unchanged since 28 July 2026); and OEIS A193429. Not searched:
MathSciNet, Google Scholar, Semantic Scholar (rate-limited), X. Read depth:
[ErGr80] p. 75 on the page image; [EGS82] Theorems 1 and 3 and the remark of
p. 244 clause by clause, and the proof of Theorem 3 for its structure and
constants, with p. 256 on the page image; [Mau26] and [Tao25] in full; of
[Wan26], the statements of Theorem 1.1, Lemmas 1.2, 3.1 and 3.2, Theorem 10.3
and Appendix A, not their proofs. No proof is independently reviewed in this
repository.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/factorials_binomials/alexeev_2025_decomposing_factorial_into_large_factors/_index|alexeev_2025_decomposing_factorial_into_large_factors]]
- [[../library/factorials_binomials/alexeev_2025_decomposing_factorial_into_large_factors/theorem_1_3|alexeev_2025_decomposing_factorial_into_large_factors / theorem_1_3]]
- [[../library/factorials_binomials/erdos_1982_another_property_239_related_questions/_index|erdos_1982_another_property_239_related_questions]]
- [[../library/factorials_binomials/erdos_1982_another_property_239_related_questions/theorem_3|erdos_1982_another_property_239_related_questions / theorem_3]]
- [[../library/factorials_binomials/mausberg_2026_thirteen_layer_lower_bound_erdos_problem/_index|mausberg_2026_thirteen_layer_lower_bound_erdos_problem]]
- [[../library/factorials_binomials/mausberg_2026_thirteen_layer_lower_bound_erdos_problem/theorem_1|mausberg_2026_thirteen_layer_lower_bound_erdos_problem / theorem_1]]
- [[../library/factorials_binomials/wang_2026_proposed_solution_erdos_problem_390/_index|wang_2026_proposed_solution_erdos_problem_390]]

<!-- END problem library links -->
