---
name: problems/unit_fractions/E0311
title: Problem 311
desc: |
  Astra claims that the least nonzero distance $\delta(N)$ from one to a
  sum of distinct reciprocals with denominators at most $N$ has no finite
  positive limiting exponential rate.
tags:
- Number theory
- Unit fractions
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 311

[[problems/unit_fractions/_index|..]]

[[problems/unit_fractions/E0311/claims/_index|claims/]]: The 1 claim page of Problem 311, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $\delta(N)$ be the minimal non-zero value of $\lvert
1-\sum_{n\in A}\frac{1}{n}\rvert$ as $A$ ranges over all subsets of
$\{1,\ldots,N\}$. Is it true that

$$
\delta(N)=e^{-(c+o(1))N}
$$

for some constant $c\in (0,1)$?

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18
(page last edited 16 January 2026). $\delta(N)$ is the least nonzero
distance from $1$ to a reciprocal subset sum of $\{1,\ldots,N\}$. The 1980
monograph minimizes only over sets $A$ containing no $S$ with
$\sum_{n\in S}1/n=1$. A discussion comment of 17 August 2025 gives
Kovač's equivalence. A set containing such an $S$ and having nonzero
error overshoots by at least $1/N$. To get a positive residual at most
$1/N$ without such a subset, start with the empty set at $N=1$. At each
step $N\ge2$ add $N$ only if the residual exceeds $1/N$. After an
addition it lies in $(0,1/(N-1)-1/N]$. This proves equality of the
minima for every $N$, including ties, as in Section 1 of [As26].
Since $\delta(N)\ge1/\mathrm{lcm}(1,\ldots,N)=e^{-(1+o(1))N}$,
the question is whether $\delta(N)$ is exponentially small with a rate
strictly between the trivial rate $1$ and $0$; erdosproblems.com writes the
conjectured constant as $c\in(0,1)$.

**Status.** Assuming the logarithmic determinant inequality [AV],
[[problems/unit_fractions/E0311/claims/2026_12_18_astra|Astra]]
excludes every finite positive limit of $-\log\delta(N)/N$. The claimed
disproof leaves open whether the ratio converges to zero.

**Source.** [erdosproblems.com/311](https://www.erdosproblems.com/311),
accessed 2026-09-18: the problem page (labeled OPEN, with erdosproblems.com's
standard note that no finite computation can settle it; source key [ErGr80,
p. 40]; last edited 16 January 2026; "Formalised statement? No (create
one)"), its eight-comment discussion thread and its empty proof-claim tab.
The commentary links Tang's note on GitHub and thanks Vjekoslav Kovač and
Quanyu Tang. Cite as: T. F. Bloom, Erdős Problem #311,
https://www.erdosproblems.com/311, accessed 2026-09-18.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève (1980), printed p. 40. Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [Ta26] Tang, Q., A note on Problem #311. Author's note, version 2, dated
  15 January 2026, 7 pages, in the GitHub repository
  `QuanyuTang/erdos-problem-311-note` (`On_Erdős_Problem_311_v2.pdf`, the
  repository's head of 15 January 2026); not on arXiv, no journal record.
  Library home:
  [[../library/unit_fractions/tang_2026_note_problem_311/_index|tang_2026_note_problem_311]];
  result page for Theorem 4.1.
- [LiSa24] Liu, Y. P. and Sawhney, M., On further questions regarding unit
  fractions. arXiv:2404.07113v1 (2024); Int. Math. Res. Not. 2026, no. 2,
  rnaf382. The input of Tang's note (its Proposition 3.2 and Lemma 4.1);
  used on this page only through that note. Library home:
  [[../library/unit_fractions/liu_2024_further_questions_regarding_unit_fractions/_index|liu_2024_further_questions_regarding_unit_fractions]].
- [As26] Astra,
  [No positive limiting exponential rate for reciprocal subset sums near one](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/reciprocal-gap.md),
  18 December 2026, Sections 1–5. The
  [[../library/unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/_index|library card]]
  records the edition and the credit for research direction to
  `BarkaszPeter`.
- [AV] Levent Alpöge, an anonymous collaborator and Claude,
  [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5|Arithmetic.V.SharpForm.towerCondition_5]],
  `AdjoinRange.lean`, line 44, in Andrew Sutherland's readable edition
  of 16 December 2026, project `06-vojta`. The linked result page
  identifies the theorem, its definitions and the reported checks.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/311.lean)
asks for convergence of $-\log\delta(N)/N$ to some $c\in(0,1)$.
Astra's Lean theorem `Erdos311.negationOfPin` states its negation.
Neither Astra's Lean development nor the upstream project was built
or replayed here.

## Current assessment

[[../library/unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/theorem_1|Astra's Theorem 1]]
states that $u(n)=-\log\delta(n)$ cannot grow as $cn+o(n)$ with $c>0$.
Using [AV], Astra bounds the number of distinct values $u(n)\ge\eta N$
with $n\le N$ by a constant $D(\eta)$ for each fixed $\eta>0$ and all
large $N$.

For each qualifying value choose one minimizing set and multiply its
signed error by $L_N=\operatorname{lcm}(1,\ldots,N)$. Each resulting
integer $x$ satisfies $0<|x|\le L_N e^{-\eta N}$. For fixed large $J$,
$N\ge2J^2$ and a prime $N/J<p\le N$, only multiples $pb$ with $b\le J$
contribute to the reciprocal terms modulo $p$. Multiplying by $L_J$
expresses each numerator modulo $p$ as a common scalar times a subset
sum of the $L_J/b$. This gives labels from a fixed finite set for
every tuple. If the label vector vanishes, all the numerators in the
tuple are divisible by $p$, so the all-ones label works.

These primes contribute at least $\log L_N-O(N/J)$ to $\log L_N$.
For sufficiently large tuple length and $J$, the height bound in
[[../library/unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|Lemma 1]]
forces one fixed nonzero polynomial to vanish on the entire Cartesian
power of the chosen numerators. Interpolation bounds the number of
distinct values by its degree.

If $u(n)/n\to c>0$, take $\eta=c/4$ and $m=D(\eta)+1$. For $N=2mb$
and $b$ sufficiently large, the $m$ values at $(m+i)b$, $0\le i<m$,
are within $cb/4$ of centers spaced $cb$ apart. They are distinct
and exceed $\eta N$, contradicting the bound. Taking logarithms shows
this rules out the displayed asymptotic.

**Independent review.** On 22 December 2026 the
[[problems/unit_fractions/E0311/claims/evidence/verify/whole_claim/report|whole review]]
found **refutation-failed** for the written argument and its application
using [AV] under the usual rational conventions. Its
[[problems/unit_fractions/E0311/claims/evidence/verify/whole_claim/grade|grade]]
was **PASS**. A separate
[[problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/report|focused review]]
checked those conventions against the imported definitions and proved
the implication from [AV] to Lemma 1. It found **refutation-failed**,
with a [[problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/grade|grade]]
of **PASS**. Both reviews use the external theorem at **claims checked**
depth. Sutherland reports replays covering the imports of the Vojta
targets in the readable edition. His axiom report names those targets.
The axioms used by [AV] itself remain to be confirmed independently.
Neither review certifies the external theorem's internal proof, the
rest of the development or Astra's formalization.

**The question (erdosproblems.com formulation of 2026-09-18).** Bloom's
catalog labeled the problem OPEN. The commentary gives the trivial
lower bound $\delta(N)\ge1/[1,\ldots,N]=e^{-(1+o(1))N}$ and records
Kovač's equivalence of the two formulations. It also cites Tang's claim
$\delta(N)\le\exp(-c\,N/(\log N\log\log N)^3)$ for some constant $c>0$
in the second version of his note.
The thread had eight comments, all unverified by erdosproblems.com.
On 17 August 2025 it recorded the equivalence argument, a
table of $\delta(N)$ for $N\le25$ and the observation
$e^{-0.71N}\le\delta(N)\le e^{-0.52N}$ for $3\le N\le25$; 12 and 14 January
2026, the author of the note announcing first the bound with $(\log\log N)^4$
and then the strengthened one with $(\log\log N)^3$, each comment linking the
GitHub note (the second its version 2); 13 January 2026, a comparison with the
bounds of Problem 317; 1 July 2026, two observations by Sawin: proving
even $\delta(N)>1/[1,\ldots,N]$ is in their view already nontrivial, since
equality forces $[1,\ldots,N]/p\equiv\pm1\pmod p$ with one sign for all
primes $p\in(N/2,N]$, and a heuristic value for $c$,
$c=\int_0^1h(e^{-\alpha/t})\,dt$ with $\alpha$ solving
$\int_0^1e^{-\alpha/t}\,dt/t=1$ and $h$ the binary entropy function; 2 July
2026, two further comments by Sawin recorded below; 3 July 2026, an
alternative candidate $c=\int_0^1h(1/(1+e^{\alpha t}))\,dt$ with $\alpha$
solving $\int_0^1(1+e^{\alpha t})^{-1}\,dt/t=1$. The proof-claim tab was
empty on 18 September 2026.

**Origin.** Printed p. 40 of the 1980 monograph, with $\mathscr X$ the
family of finite sets of distinct positive integers whose reciprocals sum
to $1$: "What is
$\min_{S_n}\bigl|1-\sum_{s\in S_n}\frac1s\bigr|$ where
$S_n\subseteq\{1,2,\ldots,n\}$ ranges over all sets containing no set of
$\mathscr X$, i.e., $1\ne\sum_{s\in S_n}\varepsilon_s/s$, $\varepsilon_s=0$
or $1$. It should be $e^{-(c+o(1))n}$ for some $c$, $0<c<1$. It is
trivially at least $\mathrm{lcm}(1,2,\ldots,n)^{-1}$ and it is probably much
larger." The erdosproblems.com question is this one without the admissibility
condition, which changes nothing by the argument above.

**Bounds.** A nonzero $1-\sum_{n\in A}1/n$ is a nonzero rational
with denominator dividing $\mathrm{lcm}(1,\ldots,N)$, and
$\log\mathrm{lcm}(1,\ldots,N)=\psi(N)=(1+o(1))N$ by the prime number
theorem. The upper bound is Tang's
[[../library/unit_fractions/tang_2026_note_problem_311/theorem_4_1|Theorem 4.1]]
(note v2, p. 6; its one-page deduction from the note's Lemma 3.3 checked
in full): there are absolute constants $c_0>0$ and
$N_0$ with $\delta(N)\le\exp(-c_0N/((\log N)^3(\log\log N)^3))$ for
$N\ge N_0$, the bound the erdosproblems.com commentary displays. The
construction takes $t=\mathrm{lcm}(1,\ldots,\lfloor S\rfloor)$ with
$S=c_1N/((\log N)^3(\log\log N)^3)$ and represents $1-1/t$ as a reciprocal
sum over a subset of $[N/16,N]$ by Lemma 3.3, a strengthening of Liu and
Sawhney's Lemma 4.1 obtained from a refinement of a special case of their
Proposition 3.2 (four changes, listed in the note's Remark 3.2); that part
is recorded in outline only. The note is an author's manuscript,
distributed through GitHub, with no refereeing or independent review
found; erdosproblems.com adopted the bound in its commentary (page edited 16
January 2026). These two bounds alone do not determine a limiting rate.

**Small values (recomputed for this page).** $\delta(N)$ for $N\le25$ was recomputed
by exact arithmetic (subset sums over the common denominator
$\mathrm{lcm}(1,\ldots,N)$, split into two halves) and agrees with the
thread's table: $1,\tfrac12,\tfrac16,\tfrac1{12},\tfrac1{30},\tfrac1{30},
\tfrac1{105},\tfrac1{120},\tfrac1{252},\tfrac1{360},\tfrac1{2310},\tfrac1{2310},
\tfrac1{2310},\tfrac1{2772},\tfrac1{2772},\tfrac1{6160},\tfrac1{30940},
\tfrac1{30940},\tfrac5{298452},\tfrac5{298452},\tfrac{11}{1244880},
\tfrac{23}{17907120},\tfrac1{1105104},\tfrac1{1105104},\tfrac1{1593900}$;
the inequalities $e^{-0.71N}\le\delta(N)\le e^{-0.52N}$ hold for
$3\le N\le25$; and $\delta(N)=1/\mathrm{lcm}(1,\ldots,N)$ exactly for
$N\le4$ only, the inequality being strict for $5\le N\le25$. These are
consistency checks, not evidence for the conjectured rate.

**Heuristics and forum arguments (leads with provenance, not status).**

- For a negative answer (Sawin, 2 July 2026, crediting Sawhney by e-mail):
  the number of distinct values of $\sum_{n\in A}1/n$ over
  $A\subseteq\{1,\ldots,N\}$ is $e^{O(N\log\log N/\log N)}$ (split by
  whether the largest prime factor of $n$ exceeds $N/\log N$), which leads
  Sawin to guess that $\delta(N)\ge e^{-O(N\log\log N/\log N)}$, so that the
  answer would be no. The same comment claims, by comparing the
  denominators of $\delta(N)$, $\delta(N-1)$ and their signed difference
  at an $N$ with $\delta(N)<\delta(N-1)$, that
  $\delta(N)>e^{-cN}$ infinitely often for every $c>5/6$; a third comment
  claims that if $\delta(N)=e^{-(c+o(1))N}$ holds then
  $c\le1-\sum_{\ell\ge1}\frac{1}{\ell(\ell+1)|Q_\ell|}\approx0.69$, where
  $|Q_\ell|$ is the number of distinct reciprocal subset sums of
  $\{1,\ldots,\ell\}$. None of these arguments is checked in this corpus;
  the count of distinct values is sketched in the comment and not checked.
- For the value of $c$: the two entropy integrals above (1 and 3 July
  2026) are heuristics, not results; the thread's data fit
  $0.52\le c\le0.71$ over $N\le25$ only.
- The connection to Problem 317 (13 January 2026 and 1 July 2026): every
  candidate $1-\sum_{n\in A}1/n$ is a signed harmonic sum with coefficients
  in $\{-1,0,1\}$, so the minimum of
  [[problems/unit_fractions/E0317/_index|Problem 317]] is at most $\delta(N)$, and
  that problem's second question (strict inequality $|\sum\delta_k/k|>
  1/[1,\ldots,n]$ for large $n$) would imply $\delta(N)>1/[1,\ldots,N]$ for
  large $N$, which is itself unproved.

**Formal statements.** Astra's `Erdos311.noPositiveLimit` excludes
all finite positive limits. The formal-conjectures statement only asks
about $(0,1)$.

**Search scope (2026-09-18 UTC).** The problem, discussion and proof-claim
pages; the community database record; the formal-conjectures directory
listing and full tree at the pinned commit and the GitHub API record of
its issue 480; the GitHub API for Tang's repository (commit history, file
listing) and the raw version-2 file; the arXiv API (abstracts naming unit
fractions and
Graham, seven records; Egyptian fractions with subset sums or multisets,
one unrelated record; "Erdos problem" with the problem number, none) and
a Crossref title query for the note (no record); the monograph's p. 40;
one general web search (the formal-conjectures issue and
erdosproblems.com's own pages, nothing else). Not searched: MathSciNet, zbMATH,
Google Scholar full text. On 20 December 2026 the sources examined also
included the formal-conjectures statement, the preprint, its Lean files
and the cited upstream declaration. The review of 22 December 2026
also used the excerpts identified in the
[[problems/unit_fractions/E0311/claims/evidence/verify/whole_claim/_index|whole review record]]
and the
[[problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/_index|focused review record]].

**Remaining gaps.** An independent proof of Lemma 1 would suffice in
place of [AV]. Even with that bound, the argument leaves the lower
limit and the asymptotic size of $\delta(N)$ undetermined. Whether
$\delta(N)>1/\mathrm{lcm}(1,\ldots,N)$ for all large $N$ remains open
in the sources cited here. The thread's arguments about the possible
value of $c$ are unverified.

## Progress and known results

- Erdős and Graham (1980, printed p. 40): the question, with the trivial
  lower bound and the expectation $e^{-(c+o(1))n}$, $0<c<1$.
- Trivial: $\delta(N)\ge1/\mathrm{lcm}(1,\ldots,N)=e^{-(1+o(1))N}$.
- Tang (2026, author note):
  [[../library/unit_fractions/tang_2026_note_problem_311/theorem_4_1|Theorem 4.1]],
  $\delta(N)\le\exp(-c_0N/((\log N)^3(\log\log N)^3))$ for large $N$.
- [[problems/unit_fractions/E0311/claims/2026_12_18_astra|Astra]]
  rules out a positive limiting exponential rate assuming [AV], via
  [[../library/unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|a height bound]]
  for the numerators of errors after clearing denominators.
- Exact values for $N\le25$ (thread, 17 August 2025; recomputed for this
  page).
- Related: the signed sums of [[problems/unit_fractions/E0317/_index|Problem 317]]
  and the near-one subsums of [[problems/unit_fractions/E0314/_index|Problem 314]]
  (consecutive blocks exceeding $1$ by $O(1/n^2)$, a polynomial rather than
  exponential closeness).
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5|sutherland_2026_verification_alpoge_anonymous_claude / erdos_311_tower_condition_5]]
- [[../library/unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/_index|astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one]]
- [[../library/unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one / lemma_1]]
- [[../library/unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/theorem_1|astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one / theorem_1]]
- [[../library/unit_fractions/tang_2026_note_problem_311/_index|tang_2026_note_problem_311]]
- [[../library/unit_fractions/tang_2026_note_problem_311/lemma_3_3|tang_2026_note_problem_311 / lemma_3_3]]
- [[../library/unit_fractions/tang_2026_note_problem_311/theorem_4_1|tang_2026_note_problem_311 / theorem_4_1]]

<!-- END problem library links -->
