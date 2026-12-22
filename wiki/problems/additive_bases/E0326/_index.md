---
name: problems/additive_bases/E0326
title: Problem 326
desc: |
  Aron Bhalla constructs a minimal asymptotic basis of order $2$ with
  $A(x)=C\sqrt x+O(1)$ for some $C>0$. Its elements in increasing order
  satisfy $a_k/k^2\to C^{-2}$, contrary to Erdős and Graham's conjecture.
tags:
- Number theory
- Additive bases
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:53:37Z
---

# Problem 326

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0326/claims/_index|claims/]]: The 2 claim pages of Problem 326, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Does there exist $A=\{a_1<a_2<\cdots\}\subset \mathbb{N}$ which
is a minimal basis of order $2$ (i.e. every large integer is the sum of $2$
elements from $A$, and no proper subset of $A$ has this property), such that

$$
\lim_{k\to \infty}\frac{a_k}{k^2}=c
$$

for some $c\neq 0$?

**Formulation.** Erdős first asked the question for any basis of order $2$,
not necessarily minimal: "It was asked by Erdős whether there is an infinite
sequence $\{a_k\}$ for which $n=a_i+a_j$ is solvable for every $n$ and which
satisfies $a_k/k^2\to c$" [ErGr80, p. 47]. The answer to that question is
yes: Cassels [Ca57] gave such a basis, with $a_k=ck^2+O(k)$, as [ErGr80],
p. 47, and the erdosproblems.com commentary record. Erdős and Graham add that
"there is a small amount of 'cheating' going on here", since Cassels starts from
a basis $\{b_k\}$ for which $\limsup b_k/k^2$ differs from $\liminf b_k/k^2$ and
then adds new terms. They call the minimal-basis question of the Statement "the
'correct' way of formulating the question" [ErGr80, p. 47] and conjecture that
the answer is no [ErGr80, p. 48]. They also give "another way of stating the
problem" [ErGr80, p. 48]: does every basis of order $2$ have a subset
$\{a_k\}$ which is also a basis and for which $\lim a_k/k^2$ does not exist?
Until April 2026 the erdosproblems.com wording asked that question, as the
formal-conjectures statement of that wording also records (Formalization
below). A note posted on the thread on 2026-04-16 by Przemek Chojecki, who
attributes it to GPT-5.4, answered it no [Ch26]: the positive integers whose
ternary digits are all $0$ or $1$ form a basis of order $2$ every sub-basis of
which has $b_k/k^2\to0$, so the limit exists. The erdosproblems.com curator
replied the same day that the limit was meant to be nonzero, since otherwise
there are easy counterexamples such as this one, and rewrote the problem as
the present question (page last edited 2026-04-17). The note does not address
that question, so it answers a variant, and
[[problems/additive_bases/E0326/claims/2026_04_16_chojecki|its claim page]]
records it as rejected.

**Status.** Yes.
[[problems/additive_bases/E0326/claims/2026_05_20_bhalla|Aron Bhalla]]
constructs a minimal asymptotic basis of order $2$ with
$A(x)=C\sqrt x+O(1)$ for some $C>0$ [Bh26, Theorem 1.1]. Its limit
$c=C^{-2}>0$ disproves the conjecture of Erdős and Graham. Cassels
answered the earlier question without minimality in 1957.

**Source.** [erdosproblems.com/326](https://www.erdosproblems.com/326), accessed
2026-12-05: the problem page (last edited 17 April 2026; header key
[ErGr80, p. 47]; commentary crediting the answer to Erdős's original question
to Cassels [Ca57] and recording the conjecture of Erdős and Graham; a
formalized statement), its discussion thread (twelve comments, 17 December
2025 to 15 June 2026, and two deleted posts) and its empty proof-claims tab.
Cite as: T. F. Bloom, Erdős Problem #326, https://www.erdosproblems.com/326,
accessed 2026-12-05.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève, Geneva, 1980; the question, Cassels's basis and
  the "cheating" remark, p. 47; the conjecture and the alternative statement,
  p. 48. Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [Ca57] Cassels, J. W. S., Über Basen der natürlichen Zahlenreihe. Abh. Math.
  Sem. Univ. Hamburg 21 (1957), 247-257, DOI 10.1007/BF02941936, Zbl
  0077.26302; the basis with $a_k=ck^2+O(k)$, as reported in [ErGr80], p. 47,
  and presented in [Na10], Theorem 8. Not read here.
- [Na10] Nathanson, M. B., Cassels bases. In Additive Number Theory, Springer,
  2010, 259-285, DOI 10.1007/978-0-387-68361-4_19, read as arXiv:0905.3144v1;
  Theorem 1, p. 2; Theorem 5, p. 8; Theorem 7, p. 13; Theorem 8, p. 14.
  Library home:
  [[../library/additive_bases/nathanson_2010_cassels_bases/_index|nathanson_2010_cassels_bases]];
  result pages
  [[../library/additive_bases/nathanson_2010_cassels_bases/theorem_1|Theorem 1]]
  and
  [[../library/additive_bases/nathanson_2010_cassels_bases/theorem_8|Theorem 8]].
- [Na14] Nathanson, M. B., Paul Erdős and additive bases. arXiv:1401.7598v1
  (2014); thin bases and minimal asymptotic bases, p. 3. Library home:
  [[../library/additive_bases/nathanson_2014_paul_erdos_additive_bases/_index|nathanson_2014_paul_erdos_additive_bases]];
  result page
  [[../library/additive_bases/nathanson_2014_paul_erdos_additive_bases/definition_p3|Definition (p. 3)]].
- [Bh26] Bhalla, A., A Regularly Thin Minimal Asymptotic Basis of Order Two.
  Unpublished manuscript, 20 May 2026, revised 14 June 2026 (the links are on
  the claim page); Theorem 1.1, p. 1; Lemmas 3.2, 4.1 and 6.3, pp. 5, 7 and
  11; Sections 7 and 8, pp. 12-17. Library home:
  [[../library/additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/_index|bhalla_2026_regularly_thin_minimal_asymptotic_basis_order]];
  result page
  [[../library/additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/theorem_1_1|Theorem 1.1]].
- [Ch26] A counterexample to the literal formulation of Erdős Problem #326.
  Note of 16 April 2026, posted by P. Chojecki, no byline printed,
  https://www.ulam.ai/research/erdos326.pdf; Theorem 1, p. 2. Library home:
  [[../library/additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/_index|chojecki_2026_counterexample_literal_formulation_erdos_problem_326]];
  result page
  [[../library/additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/theorem_1|Theorem 1]].

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b91bfbd0ab620215163e6c488bbb916d5/FormalConjectures/ErdosProblems/326.lean),
read on 2026-12-05 at its latest change (14 October 2026), states the
minimal-basis question as `erdos_326`, labeled research open, and Cassels's
version, a basis of order $2$ with $a_k/k^2$ tending to a positive limit, as
`erdos_326.variants.eq`, labeled research solved. Before a change of 12
September 2026 the file stated erdosproblems.com's earlier wording: for every
additive basis $A$ of order $2$, must some $B\subseteq A$ that is also a basis
have no limit of $b_k/k^2$? The community database
([teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/a3a50107c64d70acc03ff720250062c25a785cd0/data/problems.yaml),
read 2026-12-05) records the problem open (an entry last updated 31 August
2025), the statement formalized and `formal_status` unformalized. Bhalla's
reported Lean development is described on
[[problems/additive_bases/E0326/claims/2026_05_20_bhalla|the claim page]]; it
has not been built here.

## Current assessment

**The question.** The Statement asks for a minimal asymptotic basis of order
$2$ whose elements satisfy $a_k\sim ck^2$ with $c>0$. Every asymptotic basis
of order $2$ has $A(x)\gg\sqrt x$, so $a_k\ll k^2$ ([Na10],
[[../library/additive_bases/nathanson_2010_cassels_bases/theorem_1|Theorem 1]],
p. 2), and a limit of $a_k/k^2$ is finite when it exists. The question is
therefore whether a minimal basis can be thin with a regular counting
function, $A(x)\sim c^{-1/2}\sqrt x$. Erdős and Graham conjectured that it
cannot [ErGr80, p. 48].

**What is known.** Without minimality the answer is yes. Cassels [Ca57] built a
basis of order $2$ with $a_k=\lambda k^2+O(k)$ for some $\lambda>0$ ([ErGr80],
p. 47; [Na10],
[[../library/additive_bases/nathanson_2010_cassels_bases/theorem_8|Theorem 8]],
p. 14). In Nathanson's account the construction first gives a basis whose gaps
grow linearly (Theorem 7, p. 13) and then embeds it in a sequence with
$c_k=(\gamma k/2)^2+O(k)$ (Theorem 5, p. 8). A set that contains a basis is a
basis, so the added terms are redundant: this is the "cheating" Erdős and
Graham point out, and the basis is far from minimal. Minimal bases of order
$2$ that are also thin, so that $a_k\asymp k^2$, were constructed by Nathanson
([Na14],
[[../library/additive_bases/nathanson_2014_paul_erdos_additive_bases/definition_p3|p. 3]]),
but the survey says nothing about whether $a_k/k^2$ can converge for them, and
Bhalla's introduction describes the counting functions of the earlier thin
minimal bases as block-structured and oscillating [Bh26]. Cassels's theorem
answers Erdős's original question, a variant that the Statement sets aside;
it was never submitted as a claim and has no claim page.

**Bhalla's construction.** In the revision of 14 June 2026 [Bh26],
[[../library/additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/theorem_1_1|Theorem 1.1]]
(p. 1) gives the stronger bounded error in the counting function. The
basis $A$ is the union of the finite sets built in successive epochs
(Sections 7 and 8, pp. 12–17). In epoch $j$ choose an earlier element
$u$ and reserve a large square $X_j$ for it. Blocks of new elements
cover the next interval of sums except $X_j$ (Lemma 3.2). Two sets
on opposite sides of $X_j$ cover the join near $2X_j$ (Lemma 4.1).
After the lower set goes in, adding $X_j-u$ gives $X_j$ its only
unordered representation. All further additions preserve it. Every
element serves as $u$ infinitely often, so deleting even one element
leaves infinitely many large sums uncovered.

The blocks force only a bounded number of points into each square shell
(Lemma 6.3). This leaves room to fill each sufficiently large shell
$[r^2,(r+1)^2)$ to exactly $\lfloor C(r+1)\rfloor-\lfloor Cr\rfloor$
points while preserving the unique representation (Lemma 5.3).
Summing over the complete shells and counting at most $\lceil C\rceil$
points of the last shell gives $A(x)=C\sqrt x+O(1)$. Hence
$k=A(a_k)=C\sqrt{a_k}+O(1)$ and $a_k=C^{-2}k^2+O(k)$. The ratio
limit alone would not give the bounded counting error.

**The variant.** Chojecki's note [Ch26] answers no the wording the problem had
on erdosproblems.com until April 2026, Erdős and Graham's alternative
statement read with a limit $0$ allowed: in its ternary-digit basis every
sub-basis has $b_k/k^2\to0$
([[../library/additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/theorem_1|Theorem 1]],
p. 2). Its basis has $a_k/k^2\to0$, and it says nothing about minimal bases
with a nonzero limit.

**Scope.** The proof gives one positive limit for order $2$. It does
not address the analogous question about $a_k\sim ck^h$ for minimal
asymptotic bases of order $h\ge3$ [Bh26, p. 1].

**Search and read depth.** The status search of 2026-12-05 covered
erdosproblems.com's pages for the problem (problem page, thread and
proof-claims tab, with the copies of 4 and 5 September 2026); the
erdosproblems.ai discussion endpoint, which lists no claims of its own; the
formal-conjectures file and its history; the community database; arXiv (an
abstract search for "minimal asymptotic basis", seven records from 2023 to
2026, none whose title or abstract concerns the growth of $a_k/k^2$ in a
minimal basis, and an author search for Aron Bhalla, with no record); zbMATH
Open and Crossref (the records of [Ca57] and [Na10]); and a general web
search. MathSciNet, Google Scholar and X were not searched, and Semantic
Scholar refused the query with a rate-limit error. Read depth: [ErGr80]
pp. 47-48 on the page images; [Na10] Theorems 1 and 8 checked clause by
clause, with the deduction of Theorem 8 read and the proofs of Theorems 5 and
7 not checked. The short proofs in [Ch26] were read through. The full
written proof of [Bh26, Theorem 1.1] was checked with the integer
choices and probability bounds recorded on
[[problems/additive_bases/E0326/claims/2026_05_20_bhalla|the claim page]].
Cassels's paper and the reported Lean development were not read.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/_index|bhalla_2026_regularly_thin_minimal_asymptotic_basis_order]]
- [[../library/additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/theorem_1_1|bhalla_2026_regularly_thin_minimal_asymptotic_basis_order / theorem_1_1]]
- [[../library/additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/_index|chojecki_2026_counterexample_literal_formulation_erdos_problem_326]]
- [[../library/additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/theorem_1|chojecki_2026_counterexample_literal_formulation_erdos_problem_326 / theorem_1]]
- [[../library/additive_bases/nathanson_2010_cassels_bases/_index|nathanson_2010_cassels_bases]]
- [[../library/additive_bases/nathanson_2010_cassels_bases/theorem_1|nathanson_2010_cassels_bases / theorem_1]]
- [[../library/additive_bases/nathanson_2010_cassels_bases/theorem_8|nathanson_2010_cassels_bases / theorem_8]]
- [[../library/additive_bases/nathanson_2014_paul_erdos_additive_bases/_index|nathanson_2014_paul_erdos_additive_bases]]
- [[../library/additive_bases/nathanson_2014_paul_erdos_additive_bases/definition_p3|nathanson_2014_paul_erdos_additive_bases / definition_p3]]

<!-- END problem library links -->
