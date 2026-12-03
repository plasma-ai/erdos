---
name: problems/integer_sequences/E0012
title: Problem 12
desc: |
  Asks how large an infinite set with no element dividing the sum of two larger
  elements can be, in terms of its counting function, its density and its
  reciprocal sum. The first two questions are answered by a refereed
  construction of 2026, and the third by a kernel-checked Lean proof of 2026
  that the reciprocal sum always converges.
tags:
- Number theory
status: solved
claim: answered
parts: [liminf, density, reciprocal_sum]
created: 2026-09-04T09:17:27Z
updated: 2026-11-29T05:11:12Z
---

# Problem 12

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0012/claims/_index|claims/]]: The 7 claim pages of Problem 12, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A$ be an infinite set such that there are no distinct
$a,b,c\in A$ such that $a\mid (b+c)$ and $b,c>a$. Is there such an $A$ with

$$
\liminf \frac{\lvert A\cap\{1,\ldots,N\}\rvert}{N^{1/2}}>0?
$$

Does there exist some absolute constant $c>0$ such that there are always
infinitely many $N$ with

$$
\lvert A\cap\{1,\ldots,N\}\rvert<N^{1-c}?
$$

Is it true that

$$
\sum_{n\in A}\frac{1}{n}<\infty?
$$

**Formulation.** The erdosproblems.com wording (page last edited 8 April 2026).
Three questions about one class of sets: those in which no element divides the
sum of two *distinct* larger elements, the "property P" of Erdős and Sárközy
(1970, p. 97: "no term $a_i$ divides the sum of two larger terms", read with
distinct terms, since the paper's finite conjecture $\max A(x)=[\tfrac13x]+1$ is
attained by a set containing $2n$ and $3n$ with $2n\mid3n+3n$). Erdős's later
restatements write the condition as $a_j+a_k\not\equiv0\ (\mathrm{mod}\ a_i)$
for $i<j<k$ (1975, p. 302), "no $a_i$ divides the sum of two greater $a$'s"
(1973, p. 132; 1977, p. 52; 1980, p. 113) or "no $a_i$ divides the sum of two
larger $a$'s" (1992, p. 42). The formal-conjectures statement encodes the same
reading: a set is good if it is infinite and $a\mid b+c$, $a<b$, $a<c$ force
$b=c$. The finite version, Problem 13, and Bedert's theorem use the other
reading, in which the two larger terms may coincide; the two readings differ
(see Problem 13). The first question asks for one such set with counting
function of order at least $N^{1/2}$ along every $N$; the second asks whether
every such set is thinner than $N^{1-c}$ infinitely often, for one absolute $c$;
the third whether the reciprocal sum always converges.

**Status.** Solved: yes, no and yes; the erdosproblems.com label was OPEN. The
standing derives from the problem's three parts. The first two, the liminf and
density questions, are answered by an accepted claim and a pending one. The
third, the reciprocal sum, is answered yes by an accepted claim: every infinite
set with property P has $\sum_{n\in A}1/n<\infty$.

There are sets with property P and
$|A\cap\{1,\ldots,N\}|\ge N/(\log N)^{O(\log\log\log N)}$ for all large $N$.
This answers the first question yes and the second no. The construction is
credited to DeepMind's automated prover, AlphaProof Nexus. It was simplified and
sharpened in the thread (7--9 April 2026). It is recorded in the commentary that
the erdosproblems.com curator, Thomas Bloom, rewrote on 8 April 2026, while the
problem's label was OPEN. Formal proofs of the first two parts sit in a fork of
the formal-conjectures collection at pinned commits and in DeepMind's results
repository (none built by this corpus). The result is recorded as an accepted
partial claim on
[[problems/integer_sequences/E0012/claims/2026_04_03_deepmind|the DeepMind claim page]].
Its acceptance is the refereed publication of the named-author paper that
reports the formal proofs and proves both answers, [TKS26] (Science, October
2026; arXiv May 2026, revised June 2026), not the commentary's credit, since
the label settles neither question.

Nat Sothanaphan's note of 8 April 2026 gives its own construction answering the
same two questions. The note was produced with GPT-5.4 Thinking and linked in
the thread on 7 April. It is recorded as a pending partial claim on
[[problems/integer_sequences/E0012/claims/2026_04_07_sothanaphan|Sothanaphan's claim page]].

Before 2026 the results in hand were the density-zero theorem of Erdős and
Sárközy (1970), their $p^2$ example with counting function $\gg N^{1/2}/\log N$,
the Elsholtz--Planitzer construction with
$\gg N^{1/2}/((\log N)^{1/2}(\log\log N)^2(\log\log\log N)^2)$ (2017), and, for
pairwise coprime sets only, Schoen's $\ll N^{2/3}$ and Baier's
$\ll N^{2/3}/\log N$ infinitely often. Schoen's and Baier's bounds are refereed
results. They are recorded as accepted partial claims on
[[problems/integer_sequences/E0012/claims/2001_04_01_schoen|Schoen's claim page]]
and
[[problems/integer_sequences/E0012/claims/2004_10_08_baier|Baier's claim page]],
and they answer the second question for that subclass only.

The third question is answered by Will Howe, Grant Huffman, Jensen Kohlmeyer and
Liam Kruer [HHKK26], in a Lean proof submitted on 6 November 2026 to the bounty
site Conjectures.io with a manuscript. They prove that one absolute constant
bounds $\sum_{n\in A}1/n$ for every set with property P, the form Erdős and
Sárközy conjectured in 1970, so every infinite such set has a convergent
reciprocal sum. The proof reduces to sets of primes with property P and bounds
their reciprocal sums uniformly by sieve methods. Conjectures.io certified it on
11 November 2026. It is recorded as an accepted partial claim on
[[problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|its claim page]],
on this corpus's rebuild and kernel replay of the file and a graded review of
its formal statement against the question; it is not refereed. Every earlier
construction has convergent reciprocal sum, and a comment in the thread explains
why congruence constructions cannot reach divergence. The earlier proof claim on
the question, of 30 July 2026, is recorded as a rejected partial claim on
[[problems/integer_sequences/E0012/claims/2026_07_30_ndikum_ndikum|the Ndikums' claim page]].
Plasma AI proves that the reciprocal sum converges for several classes of sets.
Among them are the sets whose shared primes, those dividing two elements, have
convergent reciprocal sum; these include pairwise coprime sets and sets with
bounded pairwise greatest common divisors. It also bounds the partial sums
$\sum_{a\in A,\,a\le N}1/a$ of every set with property P by $O(\log\log N)$,
which does not give convergence. This is recorded as a pending partial claim on
[[problems/integer_sequences/E0012/claims/2026_10_19_plasma_ai|its claim page]],
author-recorded at tier 0, and settles no part; the uniform bound above implies
its convergence and its $O(\log\log N)$ bound, though not its explicit
constants. Neither of these two claims changes the standing.

**Source.** [erdosproblems.com/12](https://www.erdosproblems.com/12), accessed
2026-09-18: the problem page (OPEN, a label erdosproblems.com glosses as open
and not resolvable by a finite computation; last edited 8 April 2026; source
keys [ErSa70], [Er73], [Er75b], [Er77c], [Er80, p. 113], [Er92c], [Er95c],
[Er97], [Er97b], [Er97e], [Er98]), its thirteen-comment discussion thread (7--9
April
2026) and its proof-claim tab with one partial claim. Cite as: T. F. Bloom,
Erdős Problem #12, https://www.erdosproblems.com/12, accessed 2026-09-18.

**References.**

- [ErSa70] Erdős, P. and Sárközi, A., On the divisibility properties of
  sequences of integers. Proc. London Math. Soc. (3) 21 (1970), no. 1,
  97--101; the definition and conjecture (1), p. 97; the Theorem, the
  best-possible construction, the conjectures and the $p^2$ example, p. 98.
  Library home:
  [[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/_index|erdos_1970_divisibility_properties_sequences_integers]].
- [ElPl17] Elsholtz, C. and Planitzer, S., On Erdős and Sárközy's sequences
  with Property P. Monatsh. Math. 182 (2017), no. 3, 565--575, DOI
  10.1007/s00605-016-0995-9; arXiv:1609.07935v1 (26 September 2016;
  the journal text has not been compared with it). Library home:
  [[../library/integer_sequences/elsholtz_2017_erdos_sarkozy_s_sequences/_index|elsholtz_2017_erdos_sarkozy_s_sequences]].
- [Ba04] Baier, S., A note on P-sets. Integers 4 (2004), #A13, 6 pp.
  Library home:
  [[../library/integer_sequences/baier_2004_6/_index|baier_2004_6]].
- [Sc01] Schoen, T., On a problem of Erdős and Sárközy. J. Combin. Theory
  Ser. A 94 (2001), no. 1, 191--195, DOI 10.1006/jcta.2000.3142; the
  definitions, p. 191; the recalled conjecture, pp. 191--192; the $p^2$
  example, p. 192; the Theorem, p. 193; the Remarks, p. 195 (PDF pp. 1--5 of
  the publisher's open-archive file). Library home:
  [[../library/integer_sequences/schoen_2001_problem_erdos_sarkozy/_index|schoen_2001_problem_erdos_sarkozy]].
- [Er73] Erdős, P., Problems and results on combinatorial number theory. A
  Survey of Combinatorial Theory (Fort Collins, 1971), North-Holland (1973),
  117--138; the passage on printed pp. 132--133. Library home:
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]].
- [Er75b] Erdős, P., Problems and results in combinatorial number theory.
  Journées Arithmétiques de Bordeaux (1974), Astérisque 24--25 (1975),
  295--310; printed pp. 302--303. Library home:
  [[../library/additive_combinatorics/erdos_1975_problems_results_combinatorial_number_theory/_index|erdos_1975_problems_results_combinatorial_number_theory]].
- [Er77c] Erdős, P., Problems and results on combinatorial number theory
  III. Number Theory Day (New York, 1976), Lecture Notes in Math. 626
  (1977), 43--72; printed pp. 52--53. Library home:
  [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]].
- [Er80] Erdős, P., A survey of problems in combinatorial number theory.
  Ann. Discrete Math. 6 (1980), 89--115; printed p. 113. Library home:
  [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]].
- [Er92c] Erdős, P., Some of my forgotten problems in number theory.
  Hardy-Ramanujan J. (1992), 34--50; Section 4, printed p. 42. Library home:
  [[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|erdos_1992_my_forgotten_problems_number_theory]].
- [Er95c] Erdős, P., Some problems in number theory. Octogon Math. Mag.
  (1995), 3--5. Not held; no open route found.
- [Er97] Erdős, P., Problems in number theory. New Zealand J. Math.
  (1997), 155--160. Not held; no open route found.
- [Er97b] Erdős, P., Some old and new problems in various branches of
  combinatorics. Discrete Math. 165/166 (1997), 227--231, DOI
  10.1016/S0012-365X(96)00173-2; item 9, printed p. 230 (PDF p. 4 of the
  publisher's open-archive file): the three questions restated (the origin,
  below). Library home:
  [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/_index|erdos_1997_some_old_new_problems_various_branches_combinatorics]];
  result page
  [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/section_9|Item 9]].
- [Er97e] Erdős, P., Some of my favourite unsolved problems. Math. Japon.
  (1997), 527--537. Not held; no open route found.
- [Er98] Erdős, P., Some of my new and almost new problems and results in
  combinatorial number theory. Number Theory (Eger, 1996), de Gruyter
  (1998), 169--180. Not held (paywalled).
- [TKS26] Tsoukalas, G., Kovsharov, A., Shirobokov, S. and eighteen
  further authors, Advancing mathematics research with AI-driven formal
  proof search. Science 394 (2026), 234--239, DOI 10.1126/science.aej2213;
  arXiv:2605.22763 (v1 21 May 2026; v2 8 June 2026). Table 1 of Section 3
  (v2) lists parts (i) and (ii) of this problem among the nine Erdős problems
  its agent resolved, and Appendix B.4 gives informal proofs of the first two
  questions. Library home:
  [[../library/additive_combinatorics/tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search/_index|tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search]];
  result pages
  [[../library/additive_combinatorics/tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search/erdos_12_i|Erdős #12-(i)]]
  and
  [[../library/additive_combinatorics/tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search/erdos_12_ii|Erdős #12-(ii)]].
- [So26] Sothanaphan, N., A compact block construction for parts 1 and 2 of
  Erdős Problem 12. Note dated 8 April 2026, 6 pp., produced with GPT-5.4
  Thinking as its disclosure states, linked in the erdosproblems.com thread on 7
  April 2026:
  [drive.google.com](https://drive.google.com/file/d/15oHXNPNx68spt4QttwNx7bCfX7g_7MoO/view);
  Theorems 5.1 and 5.2 and Remark 1.2. Recorded on
  [[problems/integer_sequences/E0012/claims/2026_04_07_sothanaphan|its claim page]].
- [HHKK26] Howe, W., Huffman, G., Kohlmeyer, J. and Kruer, L., The three parts
  of Erdős Problem 12: counting functions and reciprocal sums. Manuscript dated
  5 November 2026, 16 pp., supplied with the Conjectures.io record of their
  Lean proof of the third part; Theorem 1.3, with its proof in Sections 3--8,
  gives the uniform reciprocal bound, and Theorems 1.1 and 1.2 expose the first
  two answers with attribution to [TKS26]. Library home:
  [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums]];
  result page
  [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3|Theorem 1.3]].
  Recorded on
  [[problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|its claim page]].

**Formalization.** Statement only in this repository's Lean project; an
outside Lean proof of the third part has been replayed here (below). The file
[`ErdosProblems/12.lean`](https://github.com/google-deepmind/formal-conjectures/blob/d5ba143cc2fafd48cc6d5b6320a3aab287c38df7/FormalConjectures/ErdosProblems/12.lean)
of formal-conjectures (Apache License 2.0), at the commit the link pins (main on
2026-09-18), defines
`IsGood (A : Set ℕ) : Prop := A.Infinite ∧ ∀ᵉ (a ∈ A) (b ∈ A) (c ∈ A), a ∣ b + c → a < b → a < c → b = c`
and declares the three parts:
`erdos_12.parts.i`, that `answer(True)` holds if and only if some $A$ with
`IsGood A` has $\liminf_N\lvert A\cap[1,N]\rvert/\sqrt N>0$,
and
`erdos_12.parts.ii`, that `answer(False)` holds if and only if some $c>0$ has,
for every $A$ with `IsGood A`, $\lvert A\cap[1,N]\rvert<N^{1-c}$ for infinitely
many $N$,
both `category research solved` with proof `sorry` and a `formal_proof`
attribute pointing into the fork `mo271/formal-conjectures` at pinned commits,
[part i at line 810](https://github.com/mo271/formal-conjectures/blob/8d872b465955e46e2d28bc165d186ea41fd0da9e/FormalConjectures/ErdosProblems/12.lean#L810)
and
[part ii at line 740](https://github.com/mo271/formal-conjectures/blob/118a6a60df73a9f47d6c89f3cdb3786eaa2e8d0a/FormalConjectures/ErdosProblems/12.lean#L740),
and
`erdos_12.parts.iii`, that `answer(sorry)` holds if and only if
$\sum_{n\in A}1/n$ converges for every $A$ with `IsGood A`,
`category research open`. Six further declarations record the 1970 theorems and
examples and the Schoen and Baier bounds as `research solved` variants with
`sorry` bodies, and `isGood_example` (the $p^2$ set) as a `textbook` item with a
`formal_proof` attribute into the same fork. The community database (accessed
2026-09-18) records the problem open and the statement formalized, both with
last update 31 August 2025, and `formal_status` unformalized, without a date; it
has no field for a formal proof's location. The fork files are described below;
this corpus has built neither. Conjectures.io's task for the third part uses the
same `IsGood`, at the public commit
[`7d1a8c99`](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/12.lean)
with an audit patch that drops the answer marker, so that it states
`∀ A, IsGood A → Summable (fun n : A ↦ (1/n : ℝ))`; the proof of it that this
corpus replayed in Lean's kernel is recorded on
[[problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|the Howe, Huffman, Kohlmeyer and Kruer claim page]].

## Current assessment

**The question.** The statement above; OPEN, glossed by erdosproblems.com as not
resolvable by a finite computation, last edited 8 April 2026. The commentary, in
this page's words: the problem is Erdős and Sárközy's, who showed that such a
set has density zero and that no uniform improvement holds, since for every
function $f$ tending to infinity some such set has more than $N/f(N)$ elements
below $N$ for infinitely many $N$ (their example takes the integers of
$(y_i,\tfrac32y_i)$ that are $1$ modulo $(2y_{i-1})!$, for a fast-growing
sequence $y_i$); the squares of the primes $p\equiv3\ (\mathrm{mod}\ 4)$ form a
set with $\liminf|A\cap\{1,\ldots,N\}|\log N/N^{1/2}>0$; Elsholtz and Planitzer
reach
$|A\cap\{1,\ldots,N\}|\gg N^{1/2}/((\log N)^{1/2}(\log\log N)^2(\log\log\log N)^2)$;
for pairwise coprime sets Schoen proved $\ll N^{2/3}$ infinitely often and Baier
$\ll N^{2/3}/\log N$; a construction credited to DeepMind answers the second
question no and therefore the first yes, and after the thread's simplifications
a set with counting function at least $N/(\log N)^{O(\log\log\log N)}$ for all
large $N$ is known; whether such a set can have $\sum_{n\in A}1/n=\infty$ is
stated as unknown; the finite version is Problem 13. The thread and the
proof-claim tab are summarized below.

**The origin.** Erdős and Sárközi 1970, p. 97: "We say that a sequence $A$ has
property P if no term $a_i$ divides the sum of two larger terms. We believe that
if $A$ has property P then (1) $\max A(x)=[\tfrac13x]+1$." P. 98: the
[[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/theorem|Theorem]]
("Let the infinite set $A$ satisfy property P. Then $A$ has density $0$"), its
best-possible construction, and the
[[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/conjecture_p98|conjectures]]:
"Probably, if $A$ satisfies P then $\sum1/a_i$ is convergent and in fact
$\sum1/a_i<c$ where $c$ is an absolute constant. Also, probably,
$A(x)<x^{1-c_1}$ for infinitely many $x$", followed by the example $a_i=p_i^2$,
$p_i\equiv3\ (\mathrm{mod}\ 4)$, with $A(x)>cx^{1/2}/\log x$ for every $x$: "We
have not been able to do better." The three questions of erdosproblems.com are,
in order, the liminf strengthening of that example, the second conjecture, and
the first. Erdős restated the problem in 1973 (pp. 132--133: "Probably
$\sum1/a_i<\infty$ holds"), 1975 (pp. 302--303: "we conjecture that
$\sum a_i^{-1}<\infty$ and that $A(X)<X^{1-\varepsilon}$ for infinitely many
$X$"), 1977 (pp. 52--53: "it is not hard to prove that our sequence has density
$0$ but it is much harder to prove that $\sum1/a_i<\infty$"), 1980 (p. 113: "We
could not prove that $\sum1/a_i<\infty$") and 1992 (p. 42), each time as the
open reciprocal-sum question; the 1975 one is stated as a conjecture, as the
card of that source also records. The 1997 restatement [Er97b] (item 9, p. 230)
asks all three questions in a compressed form: whether a sequence with property
P can satisfy "$a_n>n^2$ for all $n>n_0$" (printed with $>$, read as $<$, since
the $p_n^2$ example is said to increase "just a little too fast"), "Perhaps
every sequence with property P satisfies $a_n>n^{1+c}$ for infinitely many $n$
and sufficiently small $c$", and "Probably, $\sum1/a_m<\infty$ holds for every
sequence with property P"; it prints property P as "no $a_i$ divides the sum of
two other $a'_n$", without "larger".

**Results in hand before 2026.** Density zero (the 1970 Theorem). Lower bounds:
the $p^2$ example, $\gg N^{1/2}/\log N$ for every $N$ (1970, p. 98), and
Elsholtz--Planitzer's
[[../library/integer_sequences/elsholtz_2017_erdos_sarkozy_s_sequences/theorem|Theorem]]
(p. 1), an explicit union of sets of squares $q_i^4\nu^2$ with $\nu$ a product
of exactly $i$ distinct primes $\equiv3\ (\mathrm{mod}\ 4)$ and counting
function $\gg\sqrt x/(\sqrt{\log x}(\log\log x)^2(\log\log\log x)^2)$ (Monatsh.
Math. 2017, refereed; cited from the arXiv v1). Upper bounds exist only in the
pairwise coprime case: Schoen's
[[../library/integer_sequences/schoen_2001_problem_erdos_sarkozy/theorem|Theorem]]
(p. 193), $\mathcal A(n)<2n^{2/3}$ for infinitely many $n$ for a P-set with
$(a_i,a_j)=1$ for all $i<j$ (J. Combin. Theory Ser. A 2001, refereed; recorded
on
[[problems/integer_sequences/E0012/claims/2001_04_01_schoen|Schoen's claim page]]),
by the analytic large sieve with the elements of $\mathcal A$ up to
$\lceil N^{1/2}\rceil$ as denominators, and Baier's
[[../library/integer_sequences/baier_2004_6/theorem|Theorem]] (p. 2),
$A_S(N)<(3+\varepsilon)N^{2/3}(\log N)^{-1}$ for infinitely many $N$ (Integers
2004, refereed; recorded on
[[problems/integer_sequences/E0012/claims/2004_10_08_baier|Baier's claim page]]),
by the arithmetic large sieve with the elements of $S$ as moduli. The
"counterexample" Baier attributes to Schoen is the $p^2$ example of [ErSa70],
which Schoen recalls on p. 192 ("following [2]") to show that $c$ cannot exceed
$1/2$ in the second question for coprime sets; the Remarks (p. 195) restate it
as: the exponent $2/3$ "cannot be substituteded [sic] by $1/2-\varepsilon$" (p.
192 prints the observation as "$c<1/2$ is impossible" [sic], a misprint for
$c>1/2$, as the library card notes). Schoen's P-set definition, like Baier's,
lets the two larger elements coincide (its equation form $x+y=kz$, $x,y>z$
admits $x=y$). Read depth: each statement is checked against its source;
Schoen's proof (pp. 193--194) has been followed step by step; no other proof has
been followed; nothing is independently reviewed.

**The 2026 constructions (credited by the erdosproblems.com commentary;
provenance recorded, not judged).** The thread, oldest first, with
erdosproblems.com's accounts named as erdosproblems.com names them: the Lean
proof of the first question was made public on 3 April 2026 as a pull request to
formal-conjectures from a fork (merged 7 April), and the proof of the second in
a second pull request opened on 7 April; a comment of 11:37 on 7 April 2026 (the
account GTsoukalas) reports that DeepMind's automated prover produced Lean
proofs of the first two questions, links the two fork files, and gives informal
proofs derived from them; both build $A$ as a union of blocks $B_i$ in short
intervals $[P_i,1.1P_i]$, each block free of three-term progressions (a base-$3$
digit set in the first proof, a Behrend sphere in the second), with every
element of $B_i$ divisible by the $i$-th odd prime and congruent to $1$ modulo
the earlier ones, so that a relation $a\mid b+c$ across blocks fails modulo that
prime and within a block forces $b+c=2a$; the first proof takes
$|B_i|\gg\sqrt{P_{i+1}}$ for the liminf, the second
$|B_k|\ge(\max B_{k+1})^{1-c}$ for the density. A reply of 11:54 the same day
(the account TFBloom) asked for a summary and a human-readable PDF; a comment of
15:18 (the account TerenceTao) summarized the first construction, observed that
the conditions $b,c>a$ already exclude $2a=b+c$, so no progression-free
ingredient is needed and a minor tweak of the 1970 construction suffices, and
called the solution notable as an AI-generated partial solution to a problem
with prior human partial progress; a comment of 21:40 (Nat Sothanaphan) reports
simplifying the proofs with GPT-5.4 Thinking and links the poster's dated note,
recorded on
[[problems/integer_sequences/E0012/claims/2026_04_07_sothanaphan|its claim page]];
a comment of 22:33 (the account TFBloom) gives the simpler construction
$B_k=\{C^{k\log k}<n<\tfrac32C^{k\log k}:n\equiv1\ (\mathrm{mod}\ p_i),\ i<k,\ n\equiv0\ (\mathrm{mod}\ p_k)\}$
with, for each $\varepsilon>0$ and a suitable constant $C$,
$|A\cap[1,N]|\gg_\varepsilon N^{1-\varepsilon}$ for all large $N$, and suggests,
with a caveat, the stronger $\gg N/\exp(O(\sqrt{\log N\log\log N}))$, which
needs $C$ to grow with $k$; a comment of 03:39 on 8 April (the account
TerenceTao) encodes the congruence conditions in binary, using $\asymp\log k$
primes per block, to reach $|A\cap[1,N]|\gg N/(\log N)^{O(\log\log\log N)}$; a
comment of 05:36 (the account TFBloom) gives the equivalent form with the binary
digits of $k$ and notes that relaxing $n\equiv1$ to $n\in[1,p_i/2)$ modulo $p_i$
gives density $\gg1/((\log N)(\log\log N)^{O(1)})$ for infinitely many $N$; and
comments of 8 and 9 April (Sothanaphan, the curator and Tao) discuss the third
question, the last explaining why block constructions with congruence conditions
need pairwise distinct moduli $q_k$ growing at least linearly, so that
$\sum_k1/q_k$ is at best barely divergent and the side conditions push the
reciprocal sum to convergence; a negative answer to the third question would
therefore need a construction that is not a system of congruence conditions on
blocks, and the comment suggests instead that an inverse theorem might show such
constructions nearly optimal. The construction and the erdosproblems.com credit
are recorded on
[[problems/integer_sequences/E0012/claims/2026_04_03_deepmind|the DeepMind claim page]].
The curator's commentary of 8 April 2026 credits the result and the thread
endorses it, but the problem's label was OPEN and settled neither question, so
that credit is not acceptance; the claim is accepted on the refereed
publication of [TKS26], and the formal proofs (below) were not built.
Provenance: erdosproblems.com names DeepMind; the arguments are attributed to
an automated prover, and the thread's informal proofs are derived from its Lean
proofs by the people named above. The paper [TKS26] by twenty-one named
authors, published in Science in October 2026, whose arXiv abstract reports
that an autonomous agent "resolved 9 of 353 open Erdős problems" by formal
proof search, is the named-author report of this work and names the prover
AlphaProof Nexus: Table 1 of its Section 3 (v2) lists parts (i) and (ii) of
this problem among the nine problems resolved, Section 3 discusses the first
question, and Appendix B.4 gives informal proofs of the first two questions
derived from the Lean proofs. The Science text and its supplement were not
read; the account follows arXiv v2.
Read depth of the constructions: the informal arguments have not been checked
step by step, and the two Lean files have not been built.

**External formal proofs.** The fork file for part (i), linked under
Formalization (892 lines), proves `erdos_12.parts.i` at line 810 from a lemma
`exists_dense_good_set` and leaves the other parts and variants as `sorry` (ten
in the file); the fork file for part (ii) (812 lines) proves `erdos_12.parts.ii`
at line 740 from a lemma `cilleruelo_dense_good_set`, again with ten `sorry`
elsewhere. Neither file declares an axiom or uses `native_decide`; neither was
built or kernel-checked here, no statement-fidelity review exists, and the
`IsGood` predicate of the collection (distinct larger elements) was compared
with the erdosproblems.com wording as stated under Formulation. The Lean files
that [TKS26] links, `erdos_12.parts.i.lean` (1,237 lines) and
`erdos_12.parts.ii.lean` (794 lines) in DeepMind's results repository, pinned
on the claim page at its commit of 2026-05-19, prove the same two
formal-conjectures statements as `target_theorem_0` by different files; the
first builds its set from congruence conditions alone, without the
progression-free blocks the paper's prose describes. They were read statically,
not built.

**The third question.** Answered yes, as Erdős and Sárközy conjectured. Every
construction above has $\sum_{n\in A}1/n<\infty$; the thread's barrier remark
says why congruence blocks cannot do otherwise, and erdosproblems.com's author
expects convergence. [HHKK26], Theorem 1.3, proves an absolute constant $C$ with
$\sum_{n\in A}1/n\le C$ for every set with property P, and a Lean file of 18,875
lines, submitted with it to Conjectures.io and certified there on 11 November
2026, proves the formal-conjectures statement of the question and, within the
same closure, that uniform bound. The argument reduces a finite property-P set
to an odd primitive one, splits that by largest prime factor into prime fibers
with property P, and sums the fibers with a random model of prime-factor
prefixes. The least primes of earlier fibers act as guards that restrict later
fibers to one class of each opposite residue pair, and sets of primes under $k$
such guards have reciprocal mass $O(2^{-k}(1+k))$ at the right scale, by
Brun–Titchmarsh, the large sieve and an incompatibility between separated blocks
of rough elements; an adapted schedule activates the guards so that the expected
costs sum. The manuscript credits the reduction to odd primitive sets and the
guard problem to this wiki's composite-modulus sieve lead, below. This corpus
rebuilt the file on its pinned toolchain, replayed it in Lean's kernel from an
empty environment and checked its target against the question, which it implies,
in both readings of property P; the manuscript's proofs have been read but not
checked line by line. It is recorded as an accepted partial claim on
[[problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|its claim page]].
The proof-claim tab holds one partial claim, submitted 30 July 2026 by Philip
Ndikum and Serge Ndikum with Libertas Superintelligence, the system the tab
names, asserting convergence for every good set through a block decomposition
theorem, with a Lean development the claimants describe as kernel-checked apart
from one declared axiom and a repository whose head commit on 2026-09-18 was
dated 10 September 2026; erdosproblems.com has not examined it, it is
unrefereed, its declared axiom `growth_ineq` is false (at $i=0$ it puts the
least element of every good set above $3^{8000}$, which the $p^2$ example
refutes), so the development proves nothing, and its two comments, one pointing
at that axiom, are recorded on
[[problems/integer_sequences/E0012/claims/2026_07_30_ndikum_ndikum|its claim page]],
a rejected partial claim that does not change the standing; the rest of the
argument has not been examined.

**Search scope.** The routes below found one refereed account of the 2026
constructions, [TKS26], one proof of the reciprocal-sum question, the
Conjectures.io record with its manuscript [HHKK26], and no other proof or
disproof of it or bound for general sets beyond those above.

- erdosproblems.com: problem page, discussion thread and proof-claim tab;
  formal-conjectures at the pinned commit and the two fork files at their
  pinned commits; the community database; the claim repository's head
  commit.
- Conjectures.io, accessed 2026-11-17: the problem page of part (iii), its
  record, solution file and attached manuscript, and the task bundle, admission
  audit and reinstatement log in conjectures-tasks; erdosproblems.ai: the
  problem's discussion endpoint (no outside claim).
- arXiv: the API records of 1609.07935 (v1 only; DOI to Monatsh. Math.),
  2301.07065 and 2605.22763 (v2, 8 June 2026); the queries
  `abs:"property P" AND (Sárközy OR Sarkozy OR "two larger")` (two
  records, both already recorded in the library) and `abs:"non-dividing" OR abs:"nondividing" OR all:"divides the sum of two larger"`
  (twelve records, none new).
- Crossref: the records of [ElPl17], [Sc01] (open-access license from
  2013), [ErSa70] and the Science DOI of [TKS26].
- Semantic Scholar: the citation lists of [ElPl17] and of Bedert 2023 (no
  records returned).
- The primary sources at the pages cited: [ErSa70] pp. 97--98, [Er73]
  pp. 132--133, [Er75b] pp. 302--303, [Er77c] pp. 52--53, [Er80] p. 113,
  [Er92c] p. 42, [ElPl17] pp. 1--2, [Ba04] pp. 1--2 and [Sc01]
  pp. 191--195.

Not searched: MathSciNet, zbMATH, Google Scholar, X. Not held: [Er95c],
[Er97], [Er97e], [Er98].

**Remaining gaps.** (1) The answers to the first two questions rest on the
refereed publication of [TKS26], whose Science text and supplement were not read
here (the account follows arXiv v2), and on Lean files not built by this corpus;
this corpus has not reviewed the arguments. (2) The answer to the third question
rests on one Lean file, replayed here in Lean's kernel only (Conjectures.io ran
no second kernel either), and on an unrefereed manuscript, [HHKK26], whose
proofs have been read but not checked line by line. (3) Four Erdős problem
papers erdosproblems.com cites are not held; [Er97b] restates the three
questions without new results. (4) Proofs are compiled as statements only,
except Schoen's, followed step by step but not independently reviewed.

## Research

[[research/property_p_reciprocal_sum/_index|Property P and reciprocal
summability]] gives the complete author-recorded argument and its remaining gap.
Density zero gives dyadic reciprocal masses tending to zero, not a summable
series. The 1970 proof fixes density-dependent parameters and compares widely
separated scales, so its inspected mechanism does not give the needed
summability. Property P rules out every infinite arithmetic progression, hence
every infinite ultimately periodic set; that obstruction does not rule out a
nonperiodic divergent example.

[[research/leads/property_p_sieve_multiplicity/_index|The composite-modulus
sieve lead proves, by gluing finite blocks placed in residue classes, that the
third question is equivalent to a uniform bound on the reciprocal sums of
finite property-P sets]]. It also proves convergence for pairwise coprime sets,
bounds the reciprocal sum of a property-P subset of $\{1,\ldots,N\}$ by an
absolute constant when its elements have no prime factor up to
$8(\log_2N+1)$ and by $O(\log\log N)$ in general, and records the multiscale
charges that fail. Its whole sketch reduces the third question to one open
joint guard budget. It also proves that block constructions whose protection
is visible in their block residues and whose blocks have ratio at most $3/2$,
the kind recorded above, have reciprocal sum at most $\log(3/2)$ plus an
explicit counting error. An odd-modulus extension and an unproved inverse
estimate retain that error: certification alone does not give a bound for
arbitrary sets. Its arguments are author-recorded and unreviewed. The uniform
bound itself is proved by the Lean file recorded on
[[problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|the Howe, Huffman, Kohlmeyer and Kruer claim page]].

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]]
- [[../library/additive_combinatorics/erdos_1975_problems_results_combinatorial_number_theory/_index|erdos_1975_problems_results_combinatorial_number_theory]]
- [[../library/additive_combinatorics/tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search/_index|tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search]]
- [[../library/additive_combinatorics/tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search/erdos_12_i|tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search / erdos_12_i]]
- [[../library/additive_combinatorics/tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search/erdos_12_ii|tsoukalas_2026_advancing_mathematics_research_ai_driven_formal_proof_search / erdos_12_ii]]
- [[../library/integer_sequences/baier_2004_6/_index|baier_2004_6]]
- [[../library/integer_sequences/baier_2004_6/theorem|baier_2004_6 / theorem]]
- [[../library/integer_sequences/elsholtz_2017_erdos_sarkozy_s_sequences/_index|elsholtz_2017_erdos_sarkozy_s_sequences]]
- [[../library/integer_sequences/elsholtz_2017_erdos_sarkozy_s_sequences/theorem|elsholtz_2017_erdos_sarkozy_s_sequences / theorem]]
- [[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/_index|erdos_1970_divisibility_properties_sequences_integers]]
- [[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/conjecture_p98|erdos_1970_divisibility_properties_sequences_integers / conjecture_p98]]
- [[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/theorem|erdos_1970_divisibility_properties_sequences_integers / theorem]]
- [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]]
- [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/_index|erdos_1997_some_old_new_problems_various_branches_combinatorics]]
- [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/section_9|erdos_1997_some_old_new_problems_various_branches_combinatorics / section_9]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_3_1|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums / lemma_3_1]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_4_1|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums / lemma_4_1]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_1|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums / lemma_5_1]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums / lemma_5_2]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_6_2|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums / lemma_6_2]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums / proposition_7_3]]
- [[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3|howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums / theorem_1_3]]
- [[../library/integer_sequences/schoen_2001_problem_erdos_sarkozy/_index|schoen_2001_problem_erdos_sarkozy]]
- [[../library/integer_sequences/schoen_2001_problem_erdos_sarkozy/theorem|schoen_2001_problem_erdos_sarkozy / theorem]]
- [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]]
- [[../library/primes/montgomery_vaughan_2006_multiplicative_number_theory_i/_index|montgomery_vaughan_2006_multiplicative_number_theory_i]]
- [[../library/primes/montgomery_vaughan_2006_multiplicative_number_theory_i/theorem_3_9|montgomery_vaughan_2006_multiplicative_number_theory_i / theorem_3_9]]
- [[../library/primes/ramare_ruzsa_2001_dense_subsets_sifted_sequences/_index|ramare_ruzsa_2001_dense_subsets_sifted_sequences]]
- [[../library/primes/ramare_ruzsa_2001_dense_subsets_sifted_sequences/theorem_5|ramare_ruzsa_2001_dense_subsets_sifted_sequences / theorem_5]]

<!-- END problem library links -->
