---
name: problems/ramsey_theory/E0129
title: Problem 129
desc: |
  Asks for a constant $C=C(r)>1$ with $R(n;3,r)<C^{\sqrt n}$, where $R(n;3,r)$
  is the least $N$ such that every $r$-coloring of $K_N$ has $n$ vertices with
  no triangle in some color. Girão disproved the bound at two colors and Zhu
  claims an exponential lower bound for each fixed $r\ge2$.
tags:
- Graph theory
- Ramsey theory
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 129

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0129/claims/_index|claims/]]: The 4 claim pages of Problem 129, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $R(n;k,r)$ be the smallest $N$ such that if the edges of
$K_N$ are $r$-coloured then there is a set of $n$ vertices which does not
contain a copy of $K_k$ in at least one of the $r$ colours. Prove that there is
a constant $C=C(r)>1$ such that

$$
R(n;3,r) < C^{\sqrt{n}}.
$$

**Formulation.** The erdosproblems.com wording as accessed 2026-09-18 (the page
shows no last-edited date). The commentary attributes the problem to Erdős and
Gyárfás and credits them with a proof of $R(n;3,r)>C^{\sqrt n}$ for some $C>1$,
records Erdős's expectation that $C_1^{n^{1/k-1}}<R(n;k,r)<C_2^{n^{1/k-1}}$
for all $r,k\ge2$ (the exponent as erdosproblems.com prints it), and notes that
$r=k=2$ gives the classical Ramsey numbers. All three statements are in [Er97b],
item 2 (printed p. 228), quoted below; the Erdős--Gyárfás paper of 1997 on
$(p,q)$-colorings, [ErGy97], does not contain the problem. The erdosproblems.com
commentary guesses that Erdős had a different question in mind, one in which a
random construction yields only $C^{\sqrt n}$, the bound he and Gyárfás
reported, and says that it cannot identify that question; its information box
records that the original source leaves the intended problem ambiguous. The
catalog and [Er97b] agree on the conjecture, including the bound
$C^{\sqrt n}$. The catalog's least forcing order is one more than
Erdős's largest order admitting a counterexample.

**Status.** The printed bound fails already for two colors.
[[problems/ramsey_theory/E0129/claims/2025_10_20_girao|Girão's observation]]
gives $R(n;3,2)\ge A^n$ for some $A>1$ and all sufficiently large $n$.
This exceeds $C(2)^{\sqrt n}$ eventually for every fixed $C(2)>1$.
[[problems/ramsey_theory/E0129/claims/2026_06_18_zhu|Zhu]] claims
$R(n;3,r)>\exp(n/(64r^3))$ for each fixed $r\ge2$ and all sufficiently
large $n$. The curator, T. F. Bloom, explicitly questions whether Erdős
intended the printed formulation. The OPEN label on erdosproblems.com
reflected that uncertainty. No source here identifies a specific
alternative.

**Source.** [erdosproblems.com/129](https://www.erdosproblems.com/129),
accessed 2026-09-18: the problem page (OPEN, with the erdosproblems.com note
that the problem cannot be settled by a finite computation; no last-edited date
shown; source key [Er97b]; no formalized statement; an information box
saying that the original source leaves the problem ambiguous), its
three-comment discussion thread and its empty proof-claim tab. Cite as: T. F.
Bloom, Erdős Problem #129, https://www.erdosproblems.com/129, accessed
2026-09-18.

**References.**

- [Er97b] Erdős, Paul, Some old and new problems in various branches of
  combinatorics. Discrete Math. 165/166 (1997), 227--231,
  doi:10.1016/S0012-365X(96)00173-2. The erdosproblems.com reference text for
  the key (2026-09-18) names this paper, the same one erdosproblems.com cites
  for Problems 130, 131, 133 and 135. Item 2, printed p. 228: the definition of
  $f_k^{(r)}(n)$, the bound (1), the conjecture (2) and the expectation
  (3), quoted below. Library home:
  [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/_index|erdos_1997_some_old_new_problems_various_branches_combinatorics]];
  result page
  [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/section_2|Item 2]].
- [ErGy97] Erdős, P. and Gyárfás, A., A variant of the classical Ramsey
  problem. Combinatorica 17 (1997), no. 4, 459--467, doi:10.1007/BF01195000
  (Crossref record, 2026-09-18; received 15 September 1996). It is not
  erdosproblems.com's [Er97b] and it does not state this problem (below).

**Formalization.**
[[problems/ramsey_theory/E0129/claims/2026_01_01_snyder|Star Fleet Math]]
and
[[problems/ramsey_theory/E0129/claims/2026_11_28_lorddaviddev|Left to Solve]]
each claim a Lean disproof at $r=2$. Both quantify over all natural $n$.
One uses the least forcing order and the other asks for some forcing
order below the proposed bound.

## Current assessment

**The question (erdosproblems.com formulation, 2026-09-18).** The
erdosproblems.com commentary cites [Er97b] and attributes the conjecture
to Erdős and Gyárfás, who proved $R(n;3,r)>C^{\sqrt n}$ for some $C>1$,
notes that $r=k=2$ gives the classical Ramsey numbers, and records Erdős's
expectation of bounds $C_1^{n^{1/k-1}}<R(n;k,r)<C_2^{n^{1/k-1}}$ for all
$r,k\ge2$ with $C_1,C_2>1$ depending only on $r$. It then credits Girão
with the observation that the problem as written fails, with
$R(n;3,2)\ge C^n$: a uniformly random red-blue coloring of $K_N$ makes
every $n$-set contain a red and a blue triangle, because every $n$-set
contains $\gg n^2$ edge-disjoint triangles, as long as $N\le C^n$ for an
absolute $C>1$. It closes with the guess that Erdős had a different
question in mind, one in which a random construction yields only
$C^{\sqrt n}$, and does not identify it. The thread has three
comments: 24 August 2025, a commenter writing that the problem still
puzzles them; 28 February 2026, a restatement of the same argument for
every $r$ through Steiner triple systems, which its poster presents as a
construction produced by GPT-5.2 and which, as a thread post, gets no claim
page; and the curator's reply the same day that this is the construction
already discussed in the remarks and that the curator has no further idea what
was intended. The proof-claim tab is empty. The community database record, read
2026-09-18, says open (31 August 2025), not formalized, with a comment that the
statement is ambiguous.

**The origin, located.** The erdosproblems.com key [Er97b] is Erdős's Discrete
Mathematics problem paper of 1997 (Discrete Math. 165/166 (1997),
doi:10.1016/S0012-365X(96)00173-2; its library card and Item 2 result page are
linked under References); its item 2 (printed p. 228) states the problem:
"Denote by $f_k^{(r)}(n)$ the largest integer for which one can color the edges
of a complete graph of $f_k^{(r)}(n)$ vertices by $r$ colours so that every set
of $n$ vertices contains a complete subgraph of $k$ vertices in each of the $r$
colors." Erdős notes that $r=k=2$ is the ordinary Ramsey problem, says that he
and Gyárfás studied $r=2$, $k=3$, and continues: "We proved by the probability
method that $f_3^{(r)}(n)>\exp(c_1n^{1/2})$. (1) We conjectured but could not
prove $f_3^{(r)}(n)<\exp(c_2n^{1/2})$. (2)". He adds that (2) should be provable
by Ramsey-theoretic methods, which had not succeeded, states the expectation
$\exp(c_1^{(r)}n^{1/k-1})<f_k^{(r)}(n)<\exp(c_2^{(r)}n^{1/k-1})$ as his display
(3), whose lower bound the probabilistic proof will probably give, and promises
a separate paper with Gyárfás on related problems. Since $f_k^{(r)}(n)+1$ is the
least $N$ such that every $r$-coloring of $K_N$ has an $n$-set missing $K_k$ in
some color, erdosproblems.com's $R(n;k,r)$, the erdosproblems.com statement is
(2), the lower bound $R(n;3,r)>C^{\sqrt n}$ it credits to Erdős and Gyárfás is
(1), and its expectation with the exponent printed "$1/k-1$" is (3);
erdosproblems.com transcribes the item faithfully. Girão's observation
gives $f_3^{(2)}(n)\ge\lfloor A^n\rfloor$ for some $A>1$ and all large
$n$. It refutes (2) and strengthens (1) at $r=2$. No proof of (1) is printed.
The 1997 Combinatorica paper of Erdős and Gyárfás, [ErGy97], the natural
candidate for the joint work behind the erdosproblems.com attribution,
studies $f(n,p,q)$, the
least number of colors in an edge-coloring of $K_n$ in which every $K_p$
receives at least $q$ colors (a $(p,q)$-coloring), and the only square roots in
it bound numbers of colors, not orders of complete graphs: "the $o(n)$ upper
bound (*) is improved here to $c\sqrt n$" for $f(n,4,3)$ (p. 460, "a special
case of Theorem 1"), and "it is already noted in (*) that $c\sqrt n\le f(n,4,4)$
because a color class in a $(4,4)$-coloring of $K_n$ can not contain a cycle of
length four" (p. 466). The paper defines no function of the form $R(n;k,r)$,
states no bound of the form $C^{\sqrt n}$ on a Ramsey number, and its problems
(Problems 1--3 and Section 8) concern the linearity and growth of $f(n,p,q)$. So
it is not the origin of the erdosproblems.com statement; the "separate paper"
that item 2 promises is not identified. The ambiguity the erdosproblems.com
commentary records is therefore about what Erdős intended, not about what he
wrote. No source named here supplies another intended form.

## Known results

**Exponential bounds.** To make Girão's two-color bound explicit, take
three disjoint groups of $m=\lfloor n/3\rfloor$ vertices in a fixed
$n$-set. Index each group modulo $m$. The $m^2$ triangles with indices
$(i,j,i+j)$ are edge-disjoint since any two indices determine the third.
With independent fair edge colors, the probability of missing a red
triangle in the set is at most $(7/8)^{m^2}$. For $n\ge3$ we have
$m\ge n/5$. Taking $A=(8/7)^{1/50}$ and $N=\lfloor A^n\rfloor$, the
probability that some $n$-set lacks a red or a blue triangle is at most

$$
2\binom Nn(7/8)^{m^2}\le 2N^n(7/8)^{n^2/25}\le 2(7/8)^{n^2/50}.
$$

For large $n$ this is less than one, so some coloring has a triangle of
each color on every $n$-set. Restricting this coloring to fewer vertices
shows that $R(n;3,2)\ge N+1>A^n$.

Zhu's
[[../library/ramsey_theory/zhu_2026_disproof_erdos_129th_problem/theorem_2_1|Theorem 2.1]]
uses $\lfloor n/3\rfloor^2$ triangles and probability $r^{-3}$ per
triangle for a specified color. His
[[../library/ramsey_theory/zhu_2026_disproof_erdos_129th_problem/theorem_3_1|Theorem 3.1]]
states $R(n;3,r)\le R_2(n,n)<4^n$ by grouping the colors into two classes.

At two colors, Star Fleet Math claims
$2^{\lfloor n/120\rfloor}<R(n;3,2)\le 2^{2n}$ for $n\ge120$.
The Left to Solve proof counts two-colorings without a red triangle
for even $n\ge2000$ and uses a union bound.

**Search scope.** The searches below did not identify a different intended
question. The additional sources read on 2026-12-20 were Zhu's Zenodo
preprint and the Star Fleet Math and Left to Solve developments. The Lean
statements and selected proof steps were read without a build or replay.

- erdosproblems.com: problem page, discussion thread and proof-claim tab; the
  erdosproblems.com reference text for the key [Er97b]; the community database
  record; the formal-conjectures directory (no file 129).
- arXiv: the API searches `all:Erdos AND all:Gyarfas AND all:Ramsey AND
  all:variant` (no records), `abs:Erdos AND abs:Gyarfas AND abs:Ramsey AND
  abs:colors` (no records) and `abs:Ramsey AND abs:"edge-disjoint
  triangles"` (two records, on triangle removal, unrelated). The API
  searches titles and abstracts only, and the diacritics make name queries
  weak, so these zeros are weak.
- Crossref: the bibliographic query identifying [ErGy97]'s record.
- The whole text of [ErGy97], for square roots, "$R(n$", "every set of
  $n$ vertices" and "Problem".

Not searched: MathSciNet, zbMATH, Google Scholar, X. Item 2 of [Er97b], the
passage erdosproblems.com cites, confirms erdosproblems.com's transcription
(above).

**Remaining gaps.** Girão's disproof concerns the printed question.
The joint paper with Gyárfás mentioned in [Er97b] remains unidentified,
and no source here gives a different intended question.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/_index|erdos_1997_some_old_new_problems_various_branches_combinatorics]]
- [[../library/integer_sequences/erdos_1997_some_old_new_problems_various_branches_combinatorics/section_2|erdos_1997_some_old_new_problems_various_branches_combinatorics / section_2]]
- [[../library/ramsey_theory/lorddaviddev_2026_erdos_problem_129/_index|lorddaviddev_2026_erdos_problem_129]]
- [[../library/ramsey_theory/lorddaviddev_2026_erdos_problem_129/oma_disproof|lorddaviddev_2026_erdos_problem_129 / oma_disproof]]
- [[../library/ramsey_theory/snyder_2026_global_exponential_threshold_sandwich/_index|snyder_2026_global_exponential_threshold_sandwich]]
- [[../library/ramsey_theory/snyder_2026_global_exponential_threshold_sandwich/not_literal_problem_129|snyder_2026_global_exponential_threshold_sandwich / not_literal_problem_129]]
- [[../library/ramsey_theory/snyder_2026_global_exponential_threshold_sandwich/r3_two_global_exponential_sandwich|snyder_2026_global_exponential_threshold_sandwich / r3_two_global_exponential_sandwich]]
- [[../library/ramsey_theory/zhu_2026_disproof_erdos_129th_problem/_index|zhu_2026_disproof_erdos_129th_problem]]
- [[../library/ramsey_theory/zhu_2026_disproof_erdos_129th_problem/theorem_2_1|zhu_2026_disproof_erdos_129th_problem / theorem_2_1]]
- [[../library/ramsey_theory/zhu_2026_disproof_erdos_129th_problem/theorem_3_1|zhu_2026_disproof_erdos_129th_problem / theorem_3_1]]

<!-- END problem library links -->
