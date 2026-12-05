---
name: problems/covering_systems/E0278
title: Problem 278
desc: |
  Asks for the maximum density of integers covered by choosing one congruence
  class for each modulus in a finite set, and whether equal classes minimize the
  density.
tags:
- Number theory
- Covering systems
status: claimed
claim: answered
parts: [maximum, equal_residues]
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T02:37:01Z
---

# Problem 278

[[problems/covering_systems/_index|..]]

[[problems/covering_systems/E0278/claims/_index|claims/]]: The 5 claim pages of Problem 278, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A=\{n_1<\cdots<n_r\}$ be a finite set of positive integers.
What is the maximum density of integers covered by a suitable choice of
congruences $a_i\pmod{n_i}$?

Is the minimum density achieved when all the $a_i$ are equal?

**Formulation.** Erdős and Graham [ErGr80, printed p. 28, read on the page
image] ask, "For a finite set of moduli $n_1, n_2, \ldots, n_r$", for "the
minimum value of the density of integers not hit by a suitable choice of
congruences $a_i$ (mod $n_i$)", and then "Is the worst choice obtained by
taking all the $a_i$ equal?" The erdosproblems.com wording asks the same two
questions about the covered set, the complement: its maximum covered density
is one minus their minimum, and its minimum covered density is their worst
choice. The page's parts are `maximum`, the first question, and
`equal_residues`, the second.

**Status.** Claimed: Yoshiharu Onishi's pending claim of 10 September 2026
asserts a complete answer to the first question, the maximum covered density
as the largest clique inclusion-exclusion value over the compatibility graphs
that residue choices realize, with a gcd-based dynamic program that computes
it ([[problems/covering_systems/E0278/claims/2026_09_10_onishi|claim page]]).
That answer is an exact finite optimization, and whether such an answer is
what the question asks was left unresolved on the erdosproblems.com thread.
The second question is answered yes: equal residues cover least, by Rogers'
theorem, first printed in Halberstam and Roth's *Sequences* (1966), and
independently by Simpson (1986)
([[problems/covering_systems/E0278/claims/1966_01_01_rogers|Rogers]],
[[problems/covering_systems/E0278/claims/1986_04_01_simpson|Simpson]]). On the
first question the established results are the exact value for pairwise
coprime moduli, and a two-sided bound for every set and an asymptotic formula
for large moduli in a short window, both due to Filaseta, Ford, Konyagin,
Pomerance and Yu (2007). Cambie and Schroeder claim exact formulas for
structured families of moduli and complexity results that argue against an
efficient general formula.

**Source.** [erdosproblems.com/278](https://www.erdosproblems.com/278),
accessed 2026-09-04 and 2026-12-05: the problem page (last edited 20 January
2026; source key [ErGr80, p.28]; commentary crediting Simpson [Si86] with
settling the second question; thanks to Sarosh Adenwalla), its discussion
thread (five comments, 26 August 2025 to 23 September 2026) and its
proof-claims tab (two claims, by Cambie and by Onishi), the thread and the
tab frozen since 6 October 2026. Cite as: T. F. Bloom, Erdős Problem #278,
https://www.erdosproblems.com/278, accessed 2026-12-05.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève (1980); the question, printed p. 28. Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [HaRo66] Halberstam, H. and Roth, K. F., Sequences. Vol. I. Clarendon
  Press, Oxford (1966), pp. 242--244, Rogers' theorem; second edition,
  Springer, New York (1983), Section 5.3. Not read here.
- [Si86] Simpson, R. J., Exact coverings of the integers by arithmetic
  progressions. Discrete Math. 59 (1986), no. 1--2, 181--190, DOI
  10.1016/0012-365X(86)90079-8; Lemma 2.3. Library home:
  [[../library/covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions/_index|simpson_1986_exact_coverings_integers_arithmetic_progressions]];
  result page
  [[../library/covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions/lemma_2_3|Lemma 2.3]].
- [FFKPY07] Filaseta, M., Ford, K., Konyagin, S., Pomerance, C. and Yu, G.,
  Sieving by large integers and covering systems of congruences. J. Amer.
  Math. Soc. 20 (2007), 495--517, DOI 10.1090/S0894-0347-06-00549-2; in
  arXiv:math/0507374v3, display (1.1), p. 4, Theorem B and the citation of
  Rogers' theorem, p. 5, Lemma 2.1, p. 6. Library home:
  [[../library/integer_sequences/filaseta_2007_sieving_large_integers_covering_systems_congruences/_index|filaseta_2007_sieving_large_integers_covering_systems_congruences]];
  result pages
  [[../library/integer_sequences/filaseta_2007_sieving_large_integers_covering_systems_congruences/lemma_2_1|Lemma 2.1]]
  and
  [[../library/integer_sequences/filaseta_2007_sieving_large_integers_covering_systems_congruences/theorem_b|Theorem B]].
- [Ta26] Tao, T., Rogers' theorem on sieving. What's new (blog), 19 January
  2026,
  https://terrytao.wordpress.com/2026/01/19/rogers-theorem-on-sieving/;
  Theorems 1, 3, 5 and 6, and Tao's comment of 5 March 2026 on Simpson.
  Library home:
  [[../library/covering_systems/tao_2026_rogers_theorem_sieving/_index|tao_2026_rogers_theorem_sieving]];
  result page
  [[../library/covering_systems/tao_2026_rogers_theorem_sieving/theorem_1|Theorem 1]].
- [Ad25] Adenwalla, S., A question of Erdős and Graham on covering systems.
  arXiv:2501.15170 (v3, 3 December 2025); Integers 26 (2026), #A52; Lemma
  2.1 and the closing question of Section 5. Library home:
  [[../library/covering_systems/adenwalla_2025_question_erdos_graham_covering_systems/_index|adenwalla_2025_question_erdos_graham_covering_systems]].
- [Ca25] Cambie, S., Proving it is impossible; on Erdős problem #278.
  arXiv:2508.18270 (v1, 25 August 2025; v2, 17 August 2026); in v2,
  Proposition 2 and formula (3), p. 2, Theorem 3, Corollary 4 and Remark 5,
  pp. 2--3, Proposition 6, p. 4, and the conclusion, p. 5. Library home:
  [[../library/covering_systems/cambie_2025_proving_it_is_impossible_erdos_problem/_index|cambie_2025_proving_it_is_impossible_erdos_problem]]
  (which records v1).
- [KaKoKu25] Kawamura, A., Kobayashi, Y. and Kusano, Y., Pinwheel covering.
  Algorithms and Complexity, CIAC 2025, Part II, Lecture Notes in Comput.
  Sci. 15680, Springer (2025), 185--199, DOI
  10.1007/978-3-031-92935-9_12; Theorem 3, as [Ca25] cites it. Not read here.
- [On26] Onishi, Y., Exact optimization of congruence-class unions:
  fixed-parameter algorithms and a Lean verification. Version 1.2, 11
  September 2026,
  https://github.com/yoshiyoyoyo44/erdos278/releases/download/v1.2/erdos278-paper.pdf;
  Theorem 1.1, p. 2, Lemma 2.1, p. 3, Theorem 3.1, p. 4. Recorded on
  [[problems/covering_systems/E0278/claims/2026_09_10_onishi|its claim page]].
- [Sc26] Schroeder, M., Erdős Problem 278: formulas and complexity of
  maximum covered density. Zenodo, DOI 10.5281/zenodo.22874487 (version 1,
  published 22 September 2026; title page dated 21 September 2026);
  Theorems A--E, pp. 3--4, Theorem 7.1, and Section 15.1. Recorded on
  [[problems/covering_systems/E0278/claims/2026_09_22_schroeder|its claim page]].

**Formalization.** No formalization of the problem was found on 2026-12-05:
the erdosproblems.com page shows no formalized statement; there is no
`ErdosProblems/278.lean` in
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/2e9a436c2d4d8eda08b3ff28dfe73a61ac7549fd/FormalConjectures/ErdosProblems);
the community database
([teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/c1515ff370fa57e80c2122d72eeb4489f3529917/data/problems.yaml))
records the statement as unformalized (entry last updated 31 August 2025).
Onishi's and Schroeder's manuscripts come with Lean developments of their own
results, described on their claim pages and not built here.

## Current assessment

**The question.** For a finite set $A$ of moduli, write $M(A)$ for the largest
density of a union of classes $a_i\pmod{n_i}$, one per modulus, and
$U(A)=1-M(A)$ for the least uncovered density. Every such union is periodic
modulo $L=\operatorname{lcm}(n_1,\ldots,n_r)$, so $M(A)$ is attained, is
rational, and is computed exactly by a search over the $\prod_in_i$ residue
vectors. The first question therefore asks for a description of $M(A)$ more
informative than that search; Erdős and Graham do not say what form it should
take. The second asks whether the least covered density comes from equal
residues. For $A=\{2,6,10\}$, equal residues cover $1/2$, while $0\pmod2$,
$1\pmod6$ and $1\pmod{10}$ cover $1/2+1/6+1/10-1/30=11/15$, the maximum
(computed here: a class modulo $6$ or $10$ adds nothing unless its parity is
opposite to the class modulo $2$, and two such odd classes meet, since
$\gcd(6,10)=2$). Bloom's catalog labeled the problem OPEN up to 6 October
2026, when erdosproblems.com stopped showing labels, while its commentary
recorded the second question as settled.

**The second question: answered.** Rogers' theorem states that for fixed
moduli the integers lying in none of the classes are densest when every
$a_i=0$; since a common translate changes nothing, equal residues cover least.
It was first printed, as an unpublished result communicated by Rogers, in
[HaRo66, pp. 242--244], and [FFKPY07, p. 5] cite it there. Simpson
[Si86, Lemma 2.3] proved independently that the covered density is at least
$\sum_i1/n_i-\sum_{i<j}1/[n_i,n_j]+\sum_{i<j<k}1/[n_i,n_j,n_k]-\cdots$, with
equality for equal residues, which is the same fact made explicit by
inclusion-exclusion. Tao's post of January 2026 [Ta26, Theorems 1, 3, 5, 6]
gives a short proof: in a cyclic group of prime-power order the subgroups form
a chain, and the inequality passes to products of groups of coprime orders.
The two attributions are recorded on their own pages
([[problems/covering_systems/E0278/claims/1966_01_01_rogers|Rogers]],
[[problems/covering_systems/E0278/claims/1986_04_01_simpson|Simpson]]).

**The first question: established results.** If the moduli are pairwise
coprime, the Chinese remainder theorem makes the uncovered density
$\prod_i(1-1/n_i)$ for every choice, so $M(A)=1-\prod_i(1-1/n_i)$ [Ta26]. For
every finite set, a greedy choice of residues gives
$U(A)\le\alpha(A)=\prod_i(1-1/n_i)$ [FFKPY07, (1.1)], and Lemma 2.1 of
[FFKPY07] gives $U(A)\ge\alpha(A)-\beta(A)$ with
$\beta(A)=\sum_{i<j,\ (n_i,n_j)>1}1/(n_in_j)$, so

$$
1-\alpha(A)\le M(A)\le1-\alpha(A)+\beta(A).
$$

Theorem B of [FFKPY07] gives an asymptotic formula for large moduli in a short
window: if $0<c<1/2$, $N\ge20$,
$1<K\le\exp(c\log N\log\log\log N/\log\log N)$ and $A\subseteq(N,KN]$, then
$U(A)=(1+o(1))\alpha(A)$ as $N\to\infty$, the $o(1)$ depending only on $c$.
Adenwalla [Ad25, Lemma 2.1] proves that a coprime-disjoint choice, one in
which any two classes whose moduli share a prime are disjoint, covers the
density

$$
\sum_{\emptyset\ne J\text{ pairwise coprime}}(-1)^{|J|+1}\prod_{j\in J}\frac1{n_j},
$$

which depends only on the moduli, and closes by recalling Erdős and Graham's
question about the maximum. That a coprime-disjoint choice, when one exists,
attains $M(A)$ is not proved there.

**The first question: claims neither refereed nor checked here.**
Stijn Cambie's note [Ca25], posted on 25 August 2025 and revised on 17 August
2026, argues that no general answer of the hoped-for kind should be expected
([[problems/covering_systems/E0278/claims/2025_08_25_cambie|claim page]]). Its
Proposition 2 states that for the distinct moduli $\{3\}\cup\{3p:p\in P\}$,
$P$ a finite set of primes other than $3$,

$$
U=\frac13\min_{P=P_1\sqcup P_2}\Bigl(\prod_{p\in P_1}\Bigl(1-\frac1p\Bigr)
+\prod_{p\in P_2}\Bigl(1-\frac1p\Bigr)\Bigr),
$$

a balanced-partition problem, with a $q$-part analogue for moduli
$\{qp:p\in P\}$ (formula (3)). Its Theorem 3 states that for lists in which a
modulus may repeat, deciding $U=0$ is NP-hard, being the Exact Pinwheel
Covering problem proved NP-hard in [KaKoKu25, Theorem 3]; the note credits this
observation to the AI system GPT Pro Sol 5.6. Its Proposition 6 shows that for
primes in a short interval the subset-sum order of the weights
$-\log(1-1/p)$ can match that of Chvátal's hard knapsack instances, which
obstructs the comparison-based recursive algorithms of Chvátal's class. The
note says that it does not prove that no closed formula exists and that its
NP-hardness does not cover distinct moduli (Remark 5 and the conclusion).

Yoshiharu Onishi's manuscript [On26], prepared with the AI systems GPT-5.6 Sol
and GPT-6 Astra, claims the characterization in Status. Call $i$ and $j$
compatible when $\gcd(n_i,n_j)\mid a_i-a_j$; by the Chinese remainder theorem
a subfamily has a common point exactly when it is a clique of this graph, so
the covered density is $\sum_S(-1)^{|S|+1}/\operatorname{lcm}_{i\in S}n_i$
over the nonempty cliques $S$ [On26, Lemma 2.1]. The manuscript claims a
mixed-integer formulation of $M(A)$ with $r^2-1$ integer variables and a
deterministic algorithm finding $M(A)$ and optimal residues in
$2^{O(r^2)}\operatorname{poly}(B)$ bit operations, $B$ the input length,
without factoring [On26, Theorem 1.1], with a Lean companion. It describes
itself as an algorithmic treatment and assumes no form of closed formula. On
the claim, Cambie called it a complementary attempt reaching an essentially
opposite answer and noted that for moduli up to $2^{\varepsilon r}$ the bound
is no better than enumerating residue vectors; Onishi replied that the
algorithm and the hardness results do not contradict each other. These
comments are recorded on the claim page.

Michael Schroeder's manuscript [Sc26], whose acknowledgments disclose research
assistance by AI systems of OpenAI and Anthropic, claims for distinct moduli:
that when a coprime-disjoint choice exists, every such choice is optimal, so
that $M(A)$ equals Adenwalla's expression above, which happens in particular
when each prime $p$ divides at most $p$ moduli (Theorem A); a formula for
$U(A)$ for every $A$ as a minimum over finitely many local residue states
(Theorem 7.1); #P-hardness of evaluating $M(A)$ even when an optimal choice is
explicit (Theorem B); NP-hardness of deciding $U(A)=0$ for distinct moduli,
the case Cambie leaves open (Theorem C); NP-completeness of threshold
decisions on $\{3\}\cup\{3m_i\}$ (Theorem D); and fixed-parameter
tractability in the treewidth of the graph joining moduli that share a prime
(Theorem E)
([[problems/covering_systems/E0278/claims/2026_09_22_schroeder|claim page]]).
It offers these as parts of a combined answer, not as a closed formula.

**What remains open.** No informative general formula for $M(A)$ is
established. The pending claims give exact values only as finite
optimizations, for all $A$ (Onishi; Schroeder's Theorem 7.1), or closed forms
for structured families (Cambie; Schroeder's Theorem A). If their hardness
claims hold, no exact evaluation in polynomial time exists unless
$\mathrm P=\mathrm{NP}$, for lists of moduli and, by Schroeder's Theorem C,
for distinct moduli; Schroeder leaves open whether the distinct-modulus
covering decision lies in NP (Section 15.1). Whether an exact finite
optimization answers the first question is a judgment about what Erdős and
Graham asked; the erdosproblems.com curator gave none before the thread was
frozen.

**Search and read depth.** The status search of 2026-12-05 covered the
erdosproblems.com pages above, the erdosproblems.ai discussion endpoint (no
claims listed), web searches for the problem, for maximum covered and minimum
uncovered density, for Rogers' theorem and for pinwheel covering, the Crossref
and zbMATH Open records of [Si86], the formal-conjectures repository and the
community database; it did not cover MathSciNet, Google Scholar, X or an
arXiv full-text query. Read: [ErGr80] p. 28 on the page image; [Ca25] v2 in
full; [Ta26] in full, with its comments; [Ad25] Lemma 2.1 with its proof and
Section 5; [FFKPY07] through the library's result pages, whose statements were
checked against the arXiv v3 page images; [On26] pp. 1--4 and [Sc26]
Section 1, Theorem 7.1 and Section 15.1, at statement level. [Si86], [HaRo66]
and [KaKoKu25] were not read: the publisher refused the request for [Si86],
and their statements are taken from [Ta26], [Ca25], [Ad25], [FFKPY07] and the
erdosproblems.com commentary. Nothing here is independently reviewed by this
project.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/covering_systems/cambie_2025_proving_it_is_impossible_erdos_problem/_index|cambie_2025_proving_it_is_impossible_erdos_problem]]
- [[../library/covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions/_index|simpson_1986_exact_coverings_integers_arithmetic_progressions]]
- [[../library/covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions/lemma_2_3|simpson_1986_exact_coverings_integers_arithmetic_progressions / lemma_2_3]]
- [[../library/covering_systems/tao_2026_rogers_theorem_sieving/_index|tao_2026_rogers_theorem_sieving]]
- [[../library/covering_systems/tao_2026_rogers_theorem_sieving/theorem_1|tao_2026_rogers_theorem_sieving / theorem_1]]

<!-- END problem library links -->
