---
name: problems/ramsey_theory/E0949
title: Problem 949
desc: |
  Asks whether the complement of every sum-free set $S\subseteq\mathbb R$
  contains a set $A$ of size continuum with $A+A$ also outside $S$.
  Assuming the consistency of ZFC, this assertion is independent of ZFC.
tags:
- Ramsey theory
status: solved
claim: independent
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 949

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0949/claims/_index|claims/]]: The 5 claim pages of Problem 949, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $S\subset \mathbb{R}$ be a set containing no solutions to
$a+b=c$. Must there be a set $A\subseteq \mathbb{R}\backslash S$ of cardinality
continuum such that $A+A\subseteq \mathbb{R}\backslash S$?

**Formulation.** The erdosproblems.com wording (page last edited 11 January
2026). "No solutions to $a+b=c$" with $a,b,c\in S$ makes $S$ sum-free, $a=b$
included, so $2a\notin S$ for $a\in S$; the formal-conjectures statement encodes
exactly this. $A+A=\{a+a':a,a'\in A\}$ includes the doubles $2a$. Erdős's
1977 wording (printed p. 57, quoted below) asks for a set $\{x_\alpha\}$ "of
power $c$ in the complement of $S$ so that all the sums
$\{x_{\alpha_1}+x_{\alpha_2}\}$ also belong to the complement of $S$"; it
does not say whether $\alpha_1=\alpha_2$ is allowed, and this page follows
erdosproblems.com's $A+A$. The erdosproblems.com discussion records that its
earlier wording asked instead for $A\subseteq\mathbb R\setminus S$ with
$A+A\subseteq A$ (a set closed under addition), that an explicit sum-free $S$
(the union of the intervals $[3n+1,3n+2)$, $n\in\mathbb Z$) refutes that
wording, and that the wording was corrected on 17 and 18 August 2025 to the
present one, which that $S$ does not refute ($A=[0,1/2)$ works for it). The
erdosproblems.com commentary calls $S$ Sidon when the sums $a+b$ with $a,b\in S$
are distinct apart from $a+b=b+a$.

**Status.** Assuming ZFC is consistent, the statement is independent
of ZFC.
[[problems/ramsey_theory/E0949/claims/2026_12_13_neroli|Ziyu Neroli]]
gives the positive argument for a regular continuum and constructs
a model with $\mathfrak c=\aleph_{\omega_1}$ and a symmetric
sum-free counterexample. Both sumsets allow equal summands.

**Source.** [erdosproblems.com/949](https://www.erdosproblems.com/949),
accessed 2026-09-18: the problem page (OPEN, with the erdosproblems.com note
that no finite computation can settle it; last edited 11 January 2026; source
key [Er77c]), its eight-comment discussion thread (17 August 2025 to 23 January
2026) and its empty proof-claim tab. Cite as: T. F. Bloom, Erdős Problem
#949, https://www.erdosproblems.com/949, accessed 2026-09-18.

**References.**

- [Er77c] Erdős, P., Problems and results on combinatorial number theory.
  III. Number theory day (Proc. Conf., Rockefeller Univ., New York, 1976),
  Lecture Notes in Math. 626, Springer (1977), 43--72; Section 6, printed p.
  57 (p. 15 of the public scan https://users.renyi.hu/~p_erdos/1977-27.pdf). The
  library holds no copy. Library home:
  [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]].

**Formalization.**
[[../library/ramsey_theory/dominik_o22_2026_erdos_949_regular_continuum/erdos_949_of_is_regular|Dominik-O22's Lean theorem]]
takes regularity of $\mathfrak c$ as a hypothesis.
[[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/independence949|Neroli's Lean theorem]]
uses satisfiability of first-order theories and a sentence about all
complete ordered fields in a model of set theory. It does not directly
assert the statement for Lean's $\mathbb R$. The file
[`ErdosProblems/949.lean`](https://github.com/google-deepmind/formal-conjectures/blob/d5ba143cc2fafd48cc6d5b6320a3aab287c38df7/FormalConjectures/ErdosProblems/949.lean)
of formal-conjectures, at the commit the link pins,
declares
`erdos_949 : answer(sorry) ↔ ∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a + b ∉ S) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
under `category research open`, with proof `sorry`, and the variant
`erdos_949.variants.sidon : answer(True) ↔ ∀ S : Set ℝ, IsSidon S → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
under `category research solved`, proved inside the file (lines 44 to 113, no
`sorry`), a proof carried by the collection file itself and recorded on
[[problems/ramsey_theory/E0949/claims/2026_01_06_deepmind|its claim page]].
The file itself has not been built here.

## Current assessment

**Independence.** Write $\Phi$ for the Statement. By
[[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/corollary_8_1|Neroli's Corollary 8.1]],
if ZFC is consistent then so are both $\mathrm{ZFC}+\Phi$ and
$\mathrm{ZFC}+\neg\Phi$. Thus ZFC proves neither answer under this
assumption. No measurability or definability restriction is imposed
on $S$.

**Regular continuum.**
[[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_7_3|Theorem 7.3]]
proves $\Phi$ whenever $\mathfrak c$ is regular. Neroli credits
[[../library/ramsey_theory/dominik_o22_2026_erdos_949_regular_continuum/erdos_949_of_is_regular|Dominik-O22]]
for this argument. The generalized continuum hypothesis gives a
regular continuum $\aleph_1$, so its consistency relative to ZFC
suffices for this direction.

**A singular continuum.**
[[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_6_1|Theorem 6.1]]
starts from the generalized continuum hypothesis and gives a forcing
extension with $\mathfrak c=\aleph_{\omega_1}$ and a sum-free
$S=-S\subseteq\mathbb R$ meeting $A\cup(A+A)$ for every set $A$ of
size $\mathfrak c$. The proof constructs the set in a rational vector
space and transfers it to the reals by a linear isomorphism. This
establishes the consistency of a counterexample at one singular
continuum. It gives no general implication from singularity to
a negative answer.

**The question (erdosproblems.com formulation, accessed 2026-09-18).** The
statement above; OPEN, with the erdosproblems.com note that no finite
computation can settle it, last edited 11 January 2026. The commentary records
Erdős's suggestion that, should the answer be no, one could assume instead that
$S$ is Sidon (all sums $a+b$ with $a,b\in S$ distinct up to the order of the
summands), and states that a comment in the thread (the account YaelDillies)
proves this variant affirmatively, by an argument that AlphaProof found: every
Sidon set $S\subset\mathbb R$ admits $A\subseteq\mathbb R\setminus S$ of
cardinality continuum with $A+A\subseteq\mathbb R\setminus S$. The thread,
oldest first: a comment of 17 August 2025 (the account DesmondWeisenberg)
answering the then-current wording in the negative with
$S=\bigcup_{n\in\mathbb Z}[3n+1,3n+2)$ (sum-free; every $a\notin S$ that is not
a multiple of $3$ has a multiple in $S$, so the subsets of
$\mathbb R\setminus S$ closed under addition are sub-semigroups of $3\mathbb Z$,
all countable), later edited to note that the corrected problem asks for
$A+A\subseteq\mathbb R\setminus S$, which the construction does not resolve, and
rejected as answering a variant on
[[problems/ramsey_theory/E0949/claims/2025_08_17_weisenberg|its claim page]]; a
comment of 17 August 2025 (the account Vjeko_Kovac) pointing out that the
erdosproblems.com wording did not match the original paper (p. 57), giving the
present wording and, for that $S$, $A=\bigcup_{n\ge1}[3n,3n+1/2)$; a reply of 18
August 2025 that the commenter has no counterexample to the corrected
formulation; three comments of 18 and 24 August 2025 (Vjeko_Kovac and another
commenter) on what a nontrivial $S$ would have to look like ($S$ must contain
points arbitrarily close to $0$, else a small ball around $0$ serves as $A$);
the comment of 7 January 2026 (YaelDillies) with the Sidon argument below, which
AlphaProof found, and links to the Lean proof AlphaProof discovered and to a
cleaned-up version of it, after which erdosproblems.com was updated; and a
comment of 23 January 2026 (the account Przemek Chojecki) proving the statement
when $S$ has the property of Baire, remarking that the first case of the Sidon
argument already covers every $S$ with $|S|<\mathfrak c$ without the Sidon
hypothesis, and concluding that a counterexample would have to be very
pathological: not Sidon, not measurable and without the property of Baire. The
proof-claim tab is empty.

**The origin ([Er77c], printed p. 57).** In Section 6, "Problems on infinite
subsets", after the Graham--Rothschild conjecture proved by Hindman (Problem
532) and the question with Galvin's construction that is Problem 948, Erdős
first asks, as a "second possibility" for the real line, whether for every
partition of the reals into two classes there is a sequence $\{x_n\}$ with
$x_n<f(n)$ for infinitely many $n$ all of whose subset sums
$\sum\varepsilon_kx_k$ lie in one class, and then poses the present question:
"Let $S_x$ [sic] be a set of real numbers so that the equation $x+y=z$ is not
solvable in $S$. Is there then a set $\{x_\alpha\}$ of power $c$ in the
complement of $S$ so that all the sums $\{x_{\alpha_1}+x_{\alpha_2}\}$ also
belong to the complement of $S$?", adding that, should the answer be no, one
might instead assume that all the sums $x+y$ with $x,y\in S$ are distinct.
The first "$S$" is printed with a stray subscript $x$, a misprint for the $S$
of the rest of the passage; the closing sentence is the Sidon suggestion of
the erdosproblems.com commentary. The passage poses the question and records
nothing about it.

**The Sidon variant (adopted by the erdosproblems.com commentary, found by
AlphaProof; not the problem).** The argument posted on 7 January 2026 and
carried by the collection's `erdos_949.variants.sidon` at the pinned commit: if
$|S|<\mathfrak c$, Zorn's lemma gives a maximal $A\subseteq S^c$ with
$A+A\subseteq S^c$; maximality means every $x$ outside $S$, outside $S/2$ and
outside $\bigcup_{a\in A}(S-a)$ already lies in $A$, so
$S^c\cap(S/2)^c\subseteq A\cup\bigcup_{a\in A}(S-a)$, and since the left side
has cardinality $\mathfrak c$ while the right has cardinality at most
$|A|+|A|\,|S|$, $|A|<\mathfrak c$ is impossible. This case does not use the
Sidon hypothesis, which is the thread's remark that every $S$ of cardinality
below $\mathfrak c$ is covered. If $|S|=\mathfrak c$, pick $a\in S$, $a\ne0$,
and set $A=((S\setminus\{a\})-a/2)\setminus S$: the Sidon property gives
$|((S\setminus\{a\})-a/2)\cap S|\le1$, so $|A|=\mathfrak c$, and
$A+A\subseteq(S\setminus\{a\})+(S\setminus\{a\})-a$ is disjoint from $S$. Two
elementary steps were checked here as an observation: if $x-a/2=s$ and
$y-a/2=t$ with $x,y,s,t\in S$ then $x+t=y+s$, so the Sidon property forces
$x=y$ (since $x=s$ would give $a=0$); and if $x+y-a=s\in S$ with $x,y\in
S\setminus\{a\}$ then $x+y=s+a$ are two representations of one number as a
sum of two elements of $S$, so the Sidon property forces $\{x,y\}=\{s,a\}$,
contradicting $x,y\ne a$. The erdosproblems.com commentary adopts the result;
the Lean proof in the collection file has no `sorry`, and the corpus has not
built it; no refereed source exists. The thread credits the argument and the
Lean proof to AlphaProof and the cleaning-up to the commenter. The variant is
not the problem, and its claim page records it as a pending partial claim.

**The Baire case (a discussion proof; a lead, not status).** The comment of 23
January 2026: if $\mathbb R\setminus S$ contains a neighborhood
$(-\varepsilon,\varepsilon)$ of $0$, take $A=(0,\varepsilon/2)$; otherwise $0$
is in the closure of $S$, and $S$ is then meagre (if $S$ were comeagre in an
interval $I$, a small $s\in S$ would give $x\in S$ with $x+s\in S$,
contradicting sum-freeness). The
[Erdős Problem a Day report](https://erdosproblemaday.com/report/949)
of 28 July 2026 points out that Mycielski's theorem as used here
controls distinct pairs only. It adds $S/2=\{x:2x\in S\}$ to $S$ as
a set of forbidden individual points. Both are meager, and so is the
relation $x+y\in S$ in the plane. The proposed perfect set avoids the
two individual restrictions and avoids this relation on distinct pairs,
which together would handle all sums. The report also argues the
Lebesgue-measurable case.

**Adjacent question.** [[problems/ramsey_theory/E0965/_index|Problem 965]] asks, for
an arbitrary $2$-coloring of $\mathbb R$, for a set of size $\aleph_1$ whose
sums of distinct pairs are monochromatic, and is answered negatively in ZFC;
here the two classes are a sum-free $S$ and its complement, the sums are
required to fall into the complement, and $A$ itself must lie there.

**Search scope.** In addition to the GitHub developments, Zenodo papers
and Erdős Problem a Day reports above, the following sources were read.

- erdosproblems.com: problem page, discussion thread and proof-claim tab; the
  formal-conjectures file at the pinned commit, including the variant's
  proof; the community database, read 2026-09-18.
- arXiv: the API queries `abs:"sum-free" AND abs:continuum` (no records),
  `abs:"sum-free" AND abs:"real numbers"` (one record, on primitive sets, not
  this problem) and `abs:"pairwise sums" AND (abs:uncountable OR abs:continuum
  OR abs:reals)` (five records; the only relevant one is the
  Hindman--Leader--Strauss paper of Problem 965, which does not treat sum-free
  classes). The API searches titles and abstracts only, so its zeros are weak.
- The primary source: [Er77c] printed p. 57, in the public scan the
  References cite.

Not searched: MathSciNet, zbMATH, Google Scholar, X. The account of the Sidon
variant follows the formal-conjectures file at the linked commit; the claim
page links the pull request that carries AlphaProof's own version. Not held:
[Er77c], of which the library holds no copy; the Mycielski theorem invoked in
the thread is not identified to a paper.

**Proof coverage.** The
[[problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/_index|independent review and grade]]
cover the written proof in
[Neroli's December 2026 paper](https://doi.org/10.5281/zenodo.25158089),
including the preparatory forcing and the regular case as presented
there. The review checks the passage to relative consistency using
finite fragments of ZFC. It relies on standard forcing, reflection
and collapse results and the consistency of the generalized continuum
hypothesis relative to ZFC. The other claim pages retain their own
standing. No Lean code was built or replayed here.

## Known Results

- [[problems/ramsey_theory/E0949/claims/2026_01_06_deepmind|AlphaProof's argument]]
  covers the Sidon variant and sets of size less than $\mathfrak c$.
- [[problems/ramsey_theory/E0949/claims/2026_11_27_davis|Davis]]
  and [[problems/ramsey_theory/E0949/claims/2026_11_30_dominik_o22|Dominik-O22]]
  claim that regularity of the continuum suffices without any extra
  hypothesis on $S$.
- [[problems/ramsey_theory/E0949/claims/2026_12_13_neroli|Neroli]]
  proves independence assuming ZFC is consistent. The negative
  model has a symmetric counterexample and $\mathfrak c=\aleph_{\omega_1}$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_949|davis_2026_solved_conjectures / erdos_949]]
- [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]]
- [[../library/ramsey_theory/dominik_o22_2026_erdos_949_regular_continuum/_index|dominik_o22_2026_erdos_949_regular_continuum]]
- [[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/_index|neroli_2026_sum_free_sets_size_continuum]]
- [[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/corollary_8_1|neroli_2026_sum_free_sets_size_continuum / corollary_8_1]]
- [[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_2_2|neroli_2026_sum_free_sets_size_continuum / theorem_2_2]]
- [[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_6_1|neroli_2026_sum_free_sets_size_continuum / theorem_6_1]]
- [[../library/ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_7_3|neroli_2026_sum_free_sets_size_continuum / theorem_7_3]]

<!-- END problem library links -->
