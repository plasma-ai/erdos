---
name: problems/integer_sequences/E0013
title: Problem 13
desc: |
  Asks whether a subset of $\{1,\ldots,N\}$ with no element dividing the sum of
  two larger elements has size at most $N/3+O(1)$. Bedert proved it in 2023 and
  showed that $\lceil N/3\rceil$ is the exact bound for large $N$.
tags:
- Number theory
status: solved
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-07T23:58:38Z
---

# Problem 13

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0013/claims/_index|claims/]]: The 1 claim page of Problem 13, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A\subseteq \{1,\ldots,N\}$ be such that there are no
$a,b,c\in A$ such that $a\mid(b+c)$ and $a<\min(b,c)$. Is it true that $\lvert
A\rvert\leq N/3+O(1)$?

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (page last
edited 8 April 2026), is unambiguous. The condition quantifies over all
$a,b,c\in A$ with $a<\min(b,c)$ and does not require $b\ne c$, so a pair $a<b$
with $a\mid2b$ is also forbidden; this is Bedert's Definition 1 ("no three
numbers $x,y,z\in A$ with $z<x,y$ and $z\mid x+y$") and the formal-conjectures
predicate `IsForbiddenTripleFree`. Erdős's own finite conjecture is a separate
variant, not a reading of the erdosproblems.com wording: it forbids a term
dividing the sum of two *distinct* larger terms. It is the 1970 paper's (1),
$\max A(x)=[\tfrac13x]+1$, attained by the $[\tfrac13x]+1$ largest integers up
to $x$, and the 1975, 1977 and 1980 restatements, each in substance
$k\le[x/3]+1$, with equality for $x=3n$ and the integers $2n,2n+1,\ldots,3n$;
the 1992 paper prints the strict "$k<[x/3]+1$", and the 1997 paper [Er97b]
prints "$\max k\le m/3+0(1)$" [sic] with the example $2m/3<a_i\le m$ (p. 230),
erdosproblems.com's $O(1)$ form with a half-open example that excludes $2m/3$.
The two questions differ when $3\mid N$ (whether they agree otherwise is not
decided by the source): the set $\{2n,\ldots,3n\}$, $N=3n$, has $n+1$ elements
and no term dividing the sum of two distinct larger terms, but $2n\mid3n+3n$ (an
observation made here; it is what Bedert's remark on p. 2 about a "typo" in
Erdős's example amounts to). The standing judges the erdosproblems.com question,
which asks only for $N/3+O(1)$, and Bedert proves that bound. Whether the same
bound holds for Erdős's distinct-terms variant does not follow from Bedert's
theorem as stated, and no result on that variant is recorded. The
erdosproblems.com commentary also records the $r$-fold generalization from the
1992 paper, in which no $a\in A$ divides a sum $b_1+\cdots+b_r$ of $r$ elements
of $A$ larger than $a$, asking whether $|A|\le N/(r+1)+O(1)$, which the
formal-conjectures file carries as the variant `erdos_13.variants.general`;
the 1992 page prints $k\le x/r+O(1)$ with the example $x(1-1/r)\le a_i\le x$, a
form that is inconsistent for $r=2$ (see the 1992 card), so erdosproblems.com's
$N/(r+1)$ is taken as the intended reading. That version is a variant as well:
a result on it settles no instance of the Statement, and "The version with $r$
summands" below records what is known of it.

**Status.** PROVED (LEAN). Bedert's Theorem 1 (2023) gives an absolute constant
$C$ with $|A|\le N/3+C$ for every $N$ and every $A\subseteq\{1,\ldots,N\}$ with
property P. Theorem 2 gives $|A|\le\lceil N/3\rceil$ for all sufficiently
large $N$, which is sharp for the set $\{\lfloor2N/3\rfloor+1,\ldots,N\}$. The
status-defining source is an arXiv preprint (v1, 17 January 2023) for which no
journal record was found on 2026-09-18. Thomas Bloom, the erdosproblems.com
curator, accepted it as the resolution, and named Bedert's paper in the
commentary as the proof that the answer is yes. The formal-conjectures
collection marks the statement `research solved`. An outside Lean proof of the
$N/3+C$ statement, not built here, is linked from the claim page. The claim page
[[problems/integer_sequences/E0013/claims/2023_01_17_bedert|Bedert 2023]]
records the acceptance with this preprint qualification. erdosproblems.com's
(LEAN) suffix is an erdosproblems.com label, explained under Formalization and
the Lean label below.

**Source.** [erdosproblems.com/13](https://www.erdosproblems.com/13), accessed
2026-09-18: the problem page (labeled PROVED (LEAN), with erdosproblems.com's
standard note for that label, that the answer is yes and the proof has been
checked in Lean; a prize; last edited 8 April 2026; source keys [Er73], [Er75b],
[Er77c], [Er80, p. 113], [Er92c], [Er95c], [Er97], [Er97b], [Er97e], [Er98],
with [Be23] cited in the commentary; OEIS A002264), its empty discussion thread
and its empty proof-claim tab. Cite as: T. F. Bloom, Erdős Problem #13,
https://www.erdosproblems.com/13, accessed 2026-09-18.

**References.**

- [Be23] Bedert, B., On a problem of Erdős and Sárközy about sequences with
  no term dividing the sum of two larger terms. arXiv:2301.07065v1 (17
  January 2023), 43 pp.; Definition 1, p. 1; Theorems 1 and 2, p. 2. No
  journal version found. Library home:
  [[../library/integer_sequences/bedert_2023_problem_erdos_sarkozy_about_sequences_no/_index|bedert_2023_problem_erdos_sarkozy_about_sequences_no]].
- [ErSa70] Erdős, P. and Sárközi, A., On the divisibility properties of
  sequences of integers. Proc. London Math. Soc. (3) 21 (1970), no. 1,
  97--101; conjecture (1), p. 97, and the $[\tfrac13x]+1$ example with
  Szemerédi's remark, p. 98. Library home:
  [[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/_index|erdos_1970_divisibility_properties_sequences_integers]].
- [Er92c] Erdős, P., Some of my forgotten problems in number theory.
  Hardy-Ramanujan J. (1992), 34--50; Section 4, printed p. 42: the
  conjecture $k<[x/3]+1$, printed without a prize, and the $r$-fold
  version. Library home:
  [[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|erdos_1992_my_forgotten_problems_number_theory]].
- [Jo26] Jordan, Erdős problem 13 - general. Conjectures.io result record,
  <https://conjectures.io/results/508d0713-66a9-4569-9161-a347994d2807>, read
  2026-12-04: a Lean proof that for every $r$ there is $C$ with
  $|A|\le N/(r+1)+C$; Lean verification passed 19 November 2026, review
  approved 30 November 2026, certified 4 December 2026. Not built here.
- [Po26] Poletti, P., Sharp bounds and extremal configurations for
  divisible-sum-free sets in the upper half. Zenodo, DOI
  10.5281/zenodo.24760882, version 1.0 (2 December 2026), 7 pp.; Theorem 2,
  p. 5, and Theorem 4, p. 6. An AI-assisted preprint, not peer reviewed.
  Library home:
  [[../library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half]].
- [Po26b] Poletti, P., Effective density descent and eventual sharpness for
  large-arity divisibility sets. Preprint (December 2026), 10 pp., in the
  author's repository <https://github.com/PabloPoletti/Erdos-13>, folder
  `paper-2`; Theorem 7, pp. 7--8, and Lemma 3, pp. 3--5. An AI-assisted
  preprint, not peer reviewed. Library home:
  [[../library/integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/_index|poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets]].
- [Po26c] Poletti, P., Eventual sharpness for divisibility sets of
  intermediate arity. Zenodo, DOI 10.5281/zenodo.24946919, version 1.0
  (7 December 2026), 11 pp.; Theorem 1, pp. 1--2, and Lemma 4, pp. 3--7. An
  AI-assisted preprint, not peer reviewed. Library home:
  [[../library/integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/_index|poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity]].
- [Er73] Erdős, P., Problems and results on combinatorial number theory
  (1973), 117--138; printed p. 133: "Probably
  $\max k=x/3+\mathrm o(1)$" [sic], read as $O(1)$ since $\max k$ is an
  integer. Library home:
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]].
- [Er75b] Erdős, P., Problems and results in combinatorial number theory
  (1975), 295--310; printed p. 303: "$n\le[\tfrac X3]+1$. The $n+1$
  integers $2n,2n+1,\ldots,3n$ show that our conjecture, if true, is best
  possible", with Szemerédi's partial result. Library home:
  [[../library/additive_combinatorics/erdos_1975_problems_results_combinatorial_number_theory/_index|erdos_1975_problems_results_combinatorial_number_theory]].
- [Er77c] Erdős, P., Problems and results on combinatorial number theory
  III (1977), 43--72; printed p. 53: "Then $k\le[\tfrac x3]+1$. Equality,
  say, if $x=3n$ and the $a$'s are the integers $2n,2n+1,\ldots,3n$".
  Library home:
  [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]].
- [Er80] Erdős, P., A survey of problems in combinatorial number theory.
  Ann. Discrete Math. 6 (1980), 89--115; printed p. 113: "The conjecture
  $k\le[\tfrac13x]+1$ is still open". Library home:
  [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]].
- [Er97b] Erdős, P., Some old and new problems in various branches of
  combinatorics. Discrete Math. 165/166 (1997), 227--231, DOI
  10.1016/S0012-365X(96)00173-2; item 9, printed p. 230 (PDF p. 4 of the
  publisher's open-archive file): "Let
  $a_1<a_2<\cdots<a_k\le m$ be such that no $a_i$ divides the sum of two
  larger $a$'s. Is it true that $\max k\le m/3+0(1)$ [sic]? The integers
  $2m/3<a_i\le m$ show that our conjecture is the best possible if it is
  true." No prize is printed.
  Library home:
  [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/_index|erdos_1997_some_old_new_problems_various_branches_combinatorics]];
  result page
  [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/section_9|Item 9]].
- [Er95c], [Er97], [Er97e], [Er98]: Erdős's problem papers of 1995--1998
  cited by erdosproblems.com; not held (see Problem 12 for the entries).

**Formalization.** erdosproblems.com's (LEAN) suffix is an erdosproblems.com
label; see "Formalization and the Lean label" below for the Lean files. The file
[`ErdosProblems/13.lean`](https://github.com/google-deepmind/formal-conjectures/blob/d5ba143cc2fafd48cc6d5b6320a3aab287c38df7/FormalConjectures/ErdosProblems/13.lean)
of formal-conjectures (Apache License 2.0), at the linked revision of 17
September 2026, defines
`IsForbiddenTripleFree (A : Finset ℕ) : Prop := ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, a < min b c → ¬ (a ∣ b + c)`
and declares
`erdos_13 : ∃ C : ℝ, ∀ N : ℕ, ∀ A ⊆ Icc 1 N, IsForbiddenTripleFree A → (A.card : ℝ) ≤ (N : ℝ) / 3 + C`
under `category research solved` with proof `sorry` and no `formal_proof`
attribute, and the variant `erdos_13.variants.general` (the $r$-fold question
with $N/(r+1)+C$), which that revision marks `research open`; a Lean proof of
it was recorded at Conjectures.io in November 2026 ("The version with $r$
summands" below). On 18 September 2026 formal-conjectures registered
Alexeev's `Erdos13.lean` (below) as the statement's `formal_proof`, so the file
on `main` carries that attribute from that date. The community database
(accessed 2026-09-18) lists the problem as "proved (Lean)", the statement as
formalized and `formal_status` as Lean, as of last updates dated 23 August, 2
February and 23 August 2026, without recording when each state changed; it has
no field for a formal proof's location. Nothing was built here.

## Current assessment

**The question (erdosproblems.com formulation of 2026-09-18).** The statement
above; PROVED (LEAN), a prize, last edited 8 April 2026. The commentary
attributes the question to Erdős and Sárközy, notes that the integers in
$(2N/3,N]$ form such a set, and names Bedert's paper [Be23] as the proof that
the answer is yes; it points to Problem 12 for the infinite version, to Problem
131 as related, and to [Er92c] for the $r$-fold version, in which no element of
$A$ divides a sum of $r$ larger elements and the question is whether
$|A|\le N/(r+1)+O(1)$. Thread and proof-claim tab: empty. The erdosproblems.com
OEIS link A002264 is the sequence $\lfloor n/3\rfloor$.

**The origin.** Erdős and Sárközi 1970, p. 97, display (1): "We believe that if
$A$ has property P then $\max A(x)=[\tfrac13x]+1$"; p. 98: "It is perhaps
surprising that we could not prove (1). To show that $\max A(x)\ge[\tfrac13x]+1$
is easy---it suffices to let $A$ be the $[\tfrac13x]+1$ greatest integers not
exceeding $x$. Szemerédi has proved (oral communication) that if
$A(x)>[\tfrac13x]+1$ then there are three distinct terms $a_i,a_j,a_l$ such that
$a_i\mid(a_j+a_l)$ but $(a_j+a_l)/a_i\ne2$", a conclusion Bedert (p. 2) calls
"significantly weaker than what would be needed", since the dividing term need
not be the smallest. Erdős repeated the finite conjecture, in substance
$k\le[x/3]+1$, with the example $2n,\ldots,3n$ in 1975 (p. 303: "The proof
presents difficulties which we have not been able to overcome"), 1977 (p. 53)
and 1980 (p. 113: "still open"), wrote "Probably $\max k=x/3+\mathrm o(1)$"
[sic] in 1973 (p. 133) and "$k<[\tfrac x3]+1$. It is very annoying that we have
not been able to prove or disprove this simple conjecture" in 1992 (p. 42),
where he also asks the $r$-fold version. Bedert's introduction says Erdős
offered a prize in his final open problems paper for the $N/3+C$ form; [Er97b]
(item 9, p. 230) prints the $m/3+O(1)$ form with the example $2m/3<a_i\le m$ and
no prize, so the final open problems paper is another of the 1997--1998 items,
which are not held, and the prize is taken from erdosproblems.com.

**Status-defining source.** Bedert 2023,
[[../library/integer_sequences/bedert_2023_problem_erdos_sarkozy_about_sequences_no/theorem_1|Theorem 1]]
(p. 2): there is an absolute constant $C$ such that
for all $n\in\mathbb N$, if $A\subset\{1,\ldots,n\}$ has property P then
$|A|\le\frac n3+C$; and
[[../library/integer_sequences/bedert_2023_problem_erdos_sarkozy_about_sequences_no/theorem_2|Theorem 2]]:
for all sufficiently large $n$ such an $A$ has $|A|\le\lceil n/3\rceil$,
sharp for $\{\lfloor2n/3\rfloor+1,\ldots,n\}$ (the abstract prints the
large-$n$ bound as $\lfloor n/3\rfloor+1$, the same unless $3\mid n$). The
proof is a case analysis on $|A\cap(\tfrac23n,n]|$ across three regimes
(pp. 4--43). Acceptance evidence: the erdosproblems.com label and commentary
(the page was edited to PROVED before 8 April 2026); the formal-conjectures
entry `research solved`; an external Lean proof of the $N/3+C$ statement
(below). Not found on 2026-09-18: a journal record (arXiv listed none;
Crossref bibliographic query; zbMATH Open, which listed the preprint only), a
citing paper (Semantic Scholar returned none), or any dispute. Read depth:
claims checked for Definition 1 and Theorems 1--2; the 40-page proof was not
read.

**Formalization and the Lean label.** erdosproblems.com's (LEAN) suffix is an
erdosproblems.com label. The formal-conjectures file at the pinned commit is a
statement with a `sorry` body and no `formal_proof` attribute. Boris
Alexeev's collection `lean-proofs` holds, at its revision of 15 September
2026 that the claim page links, `src/latest/ErdosProblems/Erdos13.lean`,
which describes itself as a Lean formalization of a solution to the
problem, names Bedert as the informal author, the formal-conjectures
authors as the statement's authors and Codex and GPT-5.6 Sol as the formal
authors, and proves
`erdos_13 : ∃ C : ℝ, ∀ N : ℕ, ∀ A ⊆ Icc 1 N, IsForbiddenTripleFree A → (A.card : ℝ) ≤ (N : ℝ) / 3 + C`
from an internal `bedert_bound`; the file contains no `sorry`, no `axiom`
declaration and no `native_decide`, and its closing `#print axioms` line
carries no recorded output. It was not built or independently audited
here, and no local kernel credit is claimed. The community database lists
`formal_status` as Lean, as of a last update dated 23 August 2026, and has
no field for a formal proof's location.

**The version with $r$ summands.** Erdős's 1992 question, in the form
erdosproblems.com gives it, asks whether $|A|\le N/(r+1)+O(1)$ when no
$a\in A$ divides a sum of $r$ members of $A$ larger than $a$; the summands may
repeat and there are exactly $r$ of them. It is a variant, so the results on it
are recorded here as known results and carry no claim page. None of the four
has a check of its proof filed in this repository.

- *The bound up to a constant.* Conjectures.io holds a Lean proof, credited
  there to Jordan, of the proposition of formal-conjectures'
  `erdos_13.variants.general`: for every $r$ there is a constant $C$ with
  $|A|\le N/(r+1)+C$ for every $N$ and every such $A\subseteq\{1,\ldots,N\}$
  [Jo26]. The record, read 2026-12-04, says that the proof passed Lean
  verification there on 19 November 2026, was approved in Conjectures.io's
  review on 30 November 2026 and was certified on 4 December 2026. That is
  Conjectures.io's certification; the file was not rebuilt here.
- *The exact bound in the upper half.* For $r\ge3$, a preprint of Poletti
  [Po26], AI-assisted and not peer reviewed, states that a set
  $A\subseteq(M/2,M]$ with maximum $M\ge128r^2(r+1)$ and this property has at
  most $\lceil M/(r+1)\rceil$ members, with equality exactly for the interval
  $[\lfloor rM/(r+1)\rfloor+1,M]$ and, when $M\equiv r\pmod{r+1}$, for
  $[\lfloor rM/(r+1)\rfloor,M]\setminus\{M-1\}$
  ([[../library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_2|Theorem 2]]),
  and that a set with this property and such a maximum $M$ that has at least
  $(1/(r+1)-1/(2r^2(r+1)))M$ members in $(M/2,M]$ has none in $[1,M/2]$
  ([[../library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_4|Theorem 4]]).
  It sharpens the estimate $N/(r+1)+6+r$ that the Lean proof gives for the
  upper half. The proofs were read here and no error was found, but that
  reading is not a filed check; the card says how far it went.
- *The exact bound for all sets, sixteen or more summands.* For $r\ge16$, a
  second preprint of Poletti [Po26b], AI-assisted and not peer reviewed,
  states that there is an explicit threshold $M_0(r)$, with
  $\log M_0=O(r^2(\log r)^2)$, such that every $A\subseteq\{1,\ldots,N\}$ with
  this property has at most $\lceil N/(r+1)\rceil$ members once
  $N\ge(r+1)M_0$, the bound being attained, and that a set with this property
  and maximum $M\ge M_0$ has $\lceil M/(r+1)\rceil$ members exactly when it
  is one of the two sets named above
  ([[../library/integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/theorem_7|Theorem 7]]).
  It is the analogue of Bedert's Theorem 2 for these $r$. The proof uses the
  first preprint's theorems and a local exclusion
  ([[../library/integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/lemma_3|Lemma 3]])
  that rests, for part of its range, on a file of 177 rational certificates,
  which the author has published with a verifier. A program written here from
  the text of the proof confirms in exact arithmetic that every row of that
  file satisfies what the proof asks of it; the card's evidence folder keeps
  the program and the file. The proof was read here and no error was found, but neither
  that reading nor the check of the file is a filed check of the theorem; the
  card says how far each went.
- *The exact bound for all sets, thirteen to fifteen summands.* For
  $r\in\{13,14,15\}$, a further preprint of Poletti [Po26c], AI-assisted and
  not peer reviewed, states the same for an explicit threshold $M_\star(r)$ of
  41 or 42 digits: every $A\subseteq\{1,\ldots,N\}$ with this property has at
  most $\lceil N/(r+1)\rceil$ members once $N\ge(r+1)M_\star$, the bound being
  attained, and a set with this property and maximum $M\ge M_\star$ has
  $\lceil M/(r+1)\rceil$ members exactly when it is one of the two sets named
  above
  ([[../library/integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/theorem_1|Theorem 1]]).
  With the second preprint this states the exact bound for every $r\ge13$.
  The proof uses the first preprint's theorems and a local exclusion
  ([[../library/integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/lemma_4|Lemma 4]])
  that rests, on a bounded range for each $r$, on 861 rational certificate
  records, in files that the author has published with verifiers. A program
  written here from the text of the proof confirms in exact arithmetic that
  every record satisfies what the proof asks of it and that the records cover
  those ranges; the card's evidence folder keeps the program and the files.
  For three of the files the paper does not define the names of the rows, and
  the card's evidence page says how they were read. The proof was read here
  and no error was found, but neither that reading nor the check of the files
  is a filed check of the theorem; the card says how far each went.

Open in this record: whether $\lceil N/(r+1)\rceil$ is the exact bound for all
subsets of $\{1,\ldots,N\}$ and large $N$ when $3\le r\le12$. The first
preprint leaves that question outside its scope, neither of the other two
treats fewer than thirteen summands, and no source recorded here settles it.

**Search scope.** None of the routes below found a
journal version of [Be23] or a review or dispute of its proof. The four
results on the version with $r$ summands are later than the search of
2026-09-18; the first three were read on 2026-12-04, the second preprint
again on 2026-12-06, and the fourth on 2026-12-07.

- erdosproblems.com: problem page, discussion thread and proof-claim tab;
  formal-conjectures at the pinned commit; the community database; the
  external Lean file at the pinned commit.
- arXiv: the API record of 2301.07065 (v1 only, no journal reference);
  the queries `abs:"property P" AND (Sárközy OR Sarkozy OR "two larger")`
  (two records, both library sources) and `abs:"non-dividing" OR abs:"nondividing" OR all:"divides the sum of two larger"`
  (twelve records; only [Be23] on this problem).
- Crossref: a bibliographic query for [Be23]'s title (no record); the
  record of [ErSa70].
- zbMATH Open: a query for [Be23] (one result, the arXiv preprint).
- Semantic Scholar: the citation list of arXiv:2301.07065 (no records).
- The primary sources at the pages stated: [Be23] pp. 1--2, [ErSa70] pp.
  97--98, [Er73] pp. 132--133, [Er75b] pp. 302--303, [Er77c] pp. 52--53,
  [Er80] p. 113 and [Er92c] p. 42.
- On 2026-12-04, for the version with $r$ summands: the Conjectures.io
  record [Jo26]; the preprint [Po26] in its Zenodo edition; erdosproblems.com's
  problem page, discussion thread and proof-claim tab again (last edited 8
  April 2026, no comment and no proof claim, the general version still worded
  as a question); and two web searches for an earlier exact bound for $r\ge3$,
  which found none.
- On 2026-12-06: the second preprint [Po26b] with the certificate file and
  the verifier it names, in the author's repository at the commit its card
  records.
- On 2026-12-07: the preprint [Po26c] in its Zenodo edition, with the
  certificate files of its supplement.

Not searched: MathSciNet, Google Scholar, X. Not held: [Er95c], [Er97],
[Er97e] and [Er98]; [Er97b] is cited from the publisher's open-archive
file (see the reference).

**Remaining gaps.** (1) The status rests on an unrefereed preprint with
documented erdosproblems.com acceptance and an external, unbuilt Lean proof; a
refereed version or an independent review is the reopening condition for the
qualification. (2) The proof is compiled at statement level only. (3) Erdős's
own distinct-terms conjecture, with maximum $[x/3]+1$, is a separate variant
that Bedert's theorem as stated does not decide. (4) For the version with $r$
summands, the bound up to a constant rests on a Lean proof certified at
Conjectures.io and not rebuilt here; the exact bound is stated for sets in the
upper half when $r\ge3$, and for all subsets of $\{1,\ldots,N\}$ beyond an
explicit threshold when $r\ge13$, in three preprints that are not peer
reviewed; and the exact bound for all subsets of $\{1,\ldots,N\}$ is open in
this record for $3\le r\le12$. The source's printed $x/r$ against
erdosproblems.com's $N/(r+1)$ is recorded on the 1992 card.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]]
- [[../library/additive_combinatorics/erdos_1975_problems_results_combinatorial_number_theory/_index|erdos_1975_problems_results_combinatorial_number_theory]]
- [[../library/integer_sequences/bedert_2023_problem_erdos_sarkozy_about_sequences_no/_index|bedert_2023_problem_erdos_sarkozy_about_sequences_no]]
- [[../library/integer_sequences/bedert_2023_problem_erdos_sarkozy_about_sequences_no/theorem_1|bedert_2023_problem_erdos_sarkozy_about_sequences_no / theorem_1]]
- [[../library/integer_sequences/bedert_2023_problem_erdos_sarkozy_about_sequences_no/theorem_2|bedert_2023_problem_erdos_sarkozy_about_sequences_no / theorem_2]]
- [[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/_index|erdos_1970_divisibility_properties_sequences_integers]]
- [[../library/integer_sequences/erdos_1970_divisibility_properties_sequences_integers/conjecture_p98|erdos_1970_divisibility_properties_sequences_integers / conjecture_p98]]
- [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]]
- [[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|erdos_1992_my_forgotten_problems_number_theory]]
- [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/_index|erdos_1997_some_old_new_problems_various_branches_combinatorics]]
- [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/section_9|erdos_1997_some_old_new_problems_various_branches_combinatorics / section_9]]
- [[../library/integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/_index|poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets]]
- [[../library/integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/_index|poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity]]
- [[../library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half]]
- [[../library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_1|poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half / theorem_1]]
- [[../library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_2|poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half / theorem_2]]
- [[../library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_4|poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half / theorem_4]]
- [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]]

<!-- END problem library links -->
