---
name: problems/ramsey_theory/E1183
title: Problem 1183
desc: |
  Asks how large a monochromatic sublattice or union-closed family each
  two-coloring of the Boolean lattice must contain. Bhattacharjee, Mandal
  and Bhattacharya prove superpolynomial and subexponential growth in the
  union-closed case. The exact orders remain open.
tags:
- Combinatorics
- Ramsey theory
status: solved
claim: proved
erdosproblems_label: open
parts: [superpolynomial, subexponential]
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:40:59Z
---

# Problem 1183

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E1183/claims/_index|claims/]]: The 4 claim pages of Problem 1183, one per claimant's result; the problem's standing derives from them.

[[problems/ramsey_theory/E1183/evidence/_index|evidence/]]: Whole-proof examination and distinct passing grade for eight union-closed-family conclusions, with the upper bounds explicitly relative to Sauer–Shelah.

***

**Statement.** Let $f(n)$ be maximal such that in any $2$-colouring of the
subsets of $\{1,\ldots,n\}$ there is always a monochromatic family of at least
$f(n)$ sets which is closed under taking unions and intersections. Estimate
$f(n)$.

Let $F(n)$ be defined similarly, except that we only require the family be
closed under taking unions. Estimate $F(n)$. In particular, is it true that
$F(n)\geq n^{\omega(n)}$ for some $\omega(n)\to \infty$ as $n\to \infty$, and
$F(n)<(1+o(1))^n$?

**Formulation.** The erdosproblems.com wording (the page shows no last-edited
date). All $2^n$ subsets are colored (Erdős: "Split the $2^n$ subsets of $S$
into two classes"). A family closed under unions and intersections is a
sublattice of the Boolean lattice; the $F$ question asks only for closure under
unions. Erdős's printed conjectures (1978, p. 39) are "$F(n)>n^c$ for every $c$
if $n>n_0(c)$" and "$F(n)<(1+\varepsilon)^n$ for every $\varepsilon>0$ if
$n>n_0(\varepsilon)$"; erdosproblems.com's $F(n)\ge n^{\omega(n)}$ with
$\omega(n)\to\infty$ and $F(n)<(1+o(1))^n$ are the same two statements in
another notation (a remark made here). The two "in particular" questions ask
whether $F(n)$ is superpolynomial and whether it is subexponential;
$f(n)\le F(n)\le2^n$ trivially. The two "in particular" questions are the parts `superpolynomial` and `subexponential`, in order. The two estimates ask for no target rather than definite questions, so they are open-ended: they are not parts, and they never block the standing.

**Status.** Both growth questions have the answer yes.
[[problems/ramsey_theory/E1183/claims/2026_09_30_bhattacharjee_mandal_bhattacharya|Bhattacharjee, Mandal and Bhattacharya]]
prove that $F(n)$ grows faster than every fixed power of $n$ and that
$\log F(n)=O((\log n)^2)$. The upper bound uses the finite Sauer–Shelah
theorem. The exact orders of $F(n)$ and $f(n)$ remain open.

**Source.** [erdosproblems.com/1183](https://www.erdosproblems.com/1183),
accessed 2026-09-18: the problem page (OPEN, with the erdosproblems.com note
that no finite computation can settle it; source key [Er78, p. 39]; no
last-edited date shown), its ten-comment discussion thread (all of 18
March 2026) and its empty proof-claim tab; by 2026-10-06 the thread had eleven
comments and the tab one partial claim, the label and the commentary unchanged.
Cite as: T. F. Bloom, Erdős Problem #1183, https://www.erdosproblems.com/1183,
accessed 2026-09-18.

**References.**

- [Er78] Erdős, P., Problems and results in combinatorial analysis and
  combinatorial number theory. Proceedings of the Ninth Southeastern
  Conference on Combinatorics, Graph Theory, and Computing (Florida Atlantic
  Univ., Boca Raton, Fla., 1978), Congressus Numerantium XXI (1978), 29--40;
  Section 6, printed pp. 39--40. Library home:
  [[../library/extremal_graph_theory/erdos_1978_problems_results_combinatorial_analysis_combinatorial_number/_index|erdos_1978_problems_results_combinatorial_analysis_combinatorial_number]].
- [Ho] Howorka, the author of the restricted-coloring bound $F(n)>n^c$
  that [Er78] reports on p. 40 without a reference. Not identified: a
  Crossref author query on 2026-09-18 found no matching paper.
- [Ch26] Chojecki, P., Monochromatic union-closed and lattice subfamilies of
  the Boolean lattice. Manuscript dated 18 March 2026, nine pages, hosted at
  https://www.ulam.ai/research/erdos1183.pdf (accessed 2026-09-18; 94,159
  bytes). No arXiv identifier, journal or review record was found. Recorded on
  its claim page below; not held in the library.

**Formalization.** The
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/7e4ae77636e471c0c39cebd299132bf239b6eb98/FormalConjectures/ErdosProblems/1183.lean)
links Leung's Palomar registration for part (iii), the two definite
questions about $F(n)$. Star Fleet Math and Bhattacharjee, Mandal and
Bhattacharya also supply Lean developments. None was built here.

## Current assessment

**The question (erdosproblems.com formulation).** Bloom's catalog labeled
the problem OPEN. The commentary attributes the problem to Erdős and Ulam,
records the trivial $f(n)\ge\frac{n+1}2$ from a chain of $n+1$ nested subsets,
says this appears to be all they knew, repeats from [Er78] Erdős's admission
that he and Ulam could not guess the order of magnitude of $f(n)$ (his sentence
is quoted under Origin below), adds that they had no better guess for $F(n)$,
and reports from [Er78] Howorka's unreferenced theorem that $F(n)>n^{\omega(n)}$
for some $\omega(n)\to\infty$ when all subsets of one size receive the same
color. On 2026-09-18 the thread's ten comments (18 March 2026) concerned
the AI-assisted manuscript and chat record below, the erdosproblems.com
commentary did not mention them, and the proof-claim tab was empty; the partial
claim listed on the tab in October 2026 is also below. The community database
record of 2026-09-18 says open and not formalized.

**Origin.** Section 6 of [Er78], "Work with Ulam and Selfridge" (heading
printed p. 35), reaches the problem on printed p. 39. Erdős presents it as a
problem considered with Ulam: the $2^n$ subsets of an $n$-set $S$ are split
into two classes, and $f(n)$ is the largest integer such that some $f(n)$ sets
of one class always form a family closed under unions and intersections. The
only observation recorded is the trivial $f(n)\ge\frac{n+1}2$, from a chain of
$n+1$ nested subsets, and Erdős writes: "We have no plausible conjecture for
the true order of magnitude of $f(n)$". He then defines $F(n)$ in the same way
with closure under unions alone and states two conjectures, "$F(n)>n^c$ for
every $c$ if $n>n_0(c)$" and, from above, "$F(n)<(1+\varepsilon)^n$ for every
$\varepsilon>0$ if $n>n_0(\varepsilon)$", adding that they have no good guess
about the true order of magnitude of $F(n)$. The page then recalls "An older
result substantially due to R. Rado and J. Sanders" (for every $k$ there is
$n_k$ such that any two-class splitting of the subsets of an $n_k$-set has $k$
disjoint subsets with all $2^k-1$ unions in one class, with "an exorbitantly
fast rate of growth" for $n_k$), and states
[[../library/extremal_graph_theory/erdos_1978_problems_results_combinatorial_analysis_combinatorial_number/theorem_2|Theorem 2]]:
there is a division of the subsets of $S$ into two classes so that if
$A_1,\ldots,A_k\subseteq S$ have all $2^k-1$ unions distinct and in the same
class then $k\le(1+o(1))\log n/\log2$; proved on pp. 39--40 by counting the
$2^{2^n-1}$ divisions against the fewer than $2^{kn}$ choices of the $A_i$ and
the $2^{2^n-2^k+1}$ divisions keeping their unions in one class. Erdős remarks
that no better upper bound is available even for disjoint $A_i$, and that no
acceptable lower bound has been obtained in either case. The paper ends with
the restricted-coloring remark: if subsets of the same size always receive the
same class, then, Erdős reports, Howorka proved that $F(n)>n^c$ for every $c$
and $n>n_0(c)$. No reference is given for Howorka or for Rado and Sanders. The
$2^n$ subsets include the empty set in the problem's statement, while the
count in the proof of Theorem 2 excludes it.

**The growth of $F(n)$.** In Theorems 1.1 and 1.2 and Corollary 1.3 of
[[../library/ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/_index|arXiv:2610.02833v1]],
Bhattacharjee, Mandal and Bhattacharya answer both questions for every
fixed number $k\ge2$ of colors. Write $F_k$ for the corresponding guarantee,
so $F_2=F$. For every integer $t\ge1$ they prove
$F_k(n)\ge c_{k,t}n^{t+1}$ with $c_{k,t}>0$. They average over arrangements
of disjoint blocks to find many monochromatic cubes along a single chain.
The cubes of one color together form a union-closed family, and their
distinct bases give the size bound. Thus $F_k(n)\ge n^t$ eventually for
every fixed $t$.

For each ordered $d$-tuple with $2^d-1$ distinct unions of nonempty
subcollections, the probability that all those unions have the same color
in a uniform random two-coloring is $2^{2-2^d}$. There are at most $2^{nd}$
tuples. When $2^d>nd+2$ the sum of these probabilities is less than one,
so some coloring avoids every such monochromatic system.
If a monochromatic union-closed family shattered a $d$-set, members
realizing its singleton traces would generate just such a system.
The finite Sauer–Shelah theorem therefore gives
$F(n)\le\sum_{j<d}\binom nj$. Allowing unused colors gives $F_k(n)\le F(n)$.
The authors choose $d=O(\log n)$ to get
$\log F(n)=O((\log n)^2)=o(n)$. Then
$\varepsilon(n)=F(n)^{1/n}-1+1/n$ tends to zero and
$F(n)<(1+\varepsilon(n))^n$ for every $n\ge1$.

**Earlier bounds.** From [Er78]: $f(n)\ge\lceil(n+1)/2\rceil$ (the chain;
erdosproblems.com prints $(n+1)/2$), hence $F(n)\ge\lceil(n+1)/2\rceil$; and
Theorem 2, a coloring under which no $k>(1+\varepsilon)\log_2n$ sets have all
their nonempty unions distinct and of one color. Theorem 2 bounds the "free
rank" of a monochromatic union-closed family, the largest number of members with
all nonempty unions distinct, not its size: a union-closed family can be large
while its free rank is small (a chain of any length has free rank $1$), so
Theorem 2 alone bounds no size; Chojecki's manuscript reaches a size bound
only by adding a Sauer--Shelah step. So no upper bound on $F(n)$ or $f(n)$
below the trivial $2^n$ is established by the origin, and Erdős's two
conjectures on $F(n)$ stand as conjectures there. Howorka's
restricted-coloring theorem would settle the superpolynomial question for
colorings constant on each size class, a special case; its source is not
identified, so it is second-hand from [Er78].

**Forum and proof-claim items (recorded on claim pages).**
The thread of 18 March 2026 carries two reports of partial results and the
proof-claim tab one partial claim listed in October 2026, each obtained with AI
assistance according to its authors (the systems are named below) and none
accepted by erdosproblems.com or by a named mathematician:

- A nine-page manuscript by P. Chojecki dated 18 March 2026, hosted at ulam.ai
  and linked in the first comment, obtained with GPT-5.4 Pro according to the
  comment, recorded on
  [[problems/ramsey_theory/E1183/claims/2026_03_18_chojecki|its claim page]],
  which rests on the manuscript's abstract, Definition 1.1, Theorems 1.2 and
  1.3, Proposition 2.1 and Section 5. Its Theorem 1.2 gives
  $F(n)\le n^{\log_2n+O(\log\log n)}$, so $F(n)=(1+o(1))^n$ and the second "in
  particular" question would have the answer yes; its Theorem 1.3 gives
  $f(n)\le(3+o(1))n\log_2n$; its Questions 5.2 and 5.3 leave both orders open.
  The manuscript is not filed in the library and nothing here
  depends on it.
- A second group of three authors (Tang, He and Li, as the comments name
  them) reports in the same thread almost the same partial result, obtained
  with GPT-5.4 Pro as well about a day earlier, and posts its GPT-5.4 Pro
  chat history in a GitHub repository: a PDF of the chat record, whose
  screenshot the comment dates 17 March 2026, and an English translation of
  it. No manuscript was posted; chat records are not citable sources, and a
  thread post without a dated manuscript gets no claim page, so the report
  has none. Further comments compare the two arguments with GPT-5.4
  Thinking and with Gemini 3.1 Pro and call them essentially the same.
- A preprint by D. Bhattacharjee, P. Mandal and U. Bhattacharya, first
  deposited on Zenodo on 30 September 2026 and listed on arXiv on 2 October,
  posted in the thread by a reader on 5 October and listed on the tab the same
  day as made using Claude Code, recorded on
  [[problems/ramsey_theory/E1183/claims/2026_09_30_bhattacharjee_mandal_bhattacharya|its claim page]].
  Its written proof gives the two growth bounds above. The authors also
  report a Lean 4 development whose README says the statements it lists are
  proved without `sorry`. The Zenodo deposit says a kernel-evaluated finite
  check replaces two lemmas.

**Other proofs claimed for both questions.** The
[[problems/ramsey_theory/E1183/claims/2026_07_15_snyder|Star Fleet Math bundle]],
public by 15 July 2026, gives the
[[../library/ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_quantitative_lower|lower estimate]]
$F(n)\ge n^k$ for $n\ge2^{2^{2^{k+16}}}$ and the
[[../library/ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_number_le_sqrt_power|upper estimate]]
$F(n)\le n^{\lfloor\sqrt n\rfloor+1}$ for $n\ge121$. The first would
beat each fixed power eventually. The second has logarithm $o(n)$.
[[problems/ramsey_theory/E1183/claims/2026_12_06_leung|Leung]]
claims both conclusions in a
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1183|December formalization]]
using monochromatic cubes for the lower bound and a periodic coloring
by set size for the upper bound. Both developments
were read at statement depth with selected proof steps.

**Lattice estimates.** Bhattacharjee, Mandal and Bhattacharya claim
$f(n)\ge11n/20$ for $n\ge1$ in
[[../library/ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/theorem_7_6|Theorem 7.6 of Zenodo v5]].
The [examination of the arXiv v1 union bounds](evidence/verify/union_closed/_index.md)
did not cover the twenty-level calculation.

**Search scope (18 September 2026).** None of the routes below found a
refereed result on either function, a disproof, or a proof claim on the
erdosproblems.com tab.

- erdosproblems.com: problem page, discussion thread and proof-claim tab; the
  full directory listing of formal-conjectures of 2026-09-18 (no file for this
  problem); the community database of 2026-09-18.
- The primary source: [Er78], printed pp. 35 and 39--40.
- arXiv: the API queries `abs:"union-closed"` with `abs:monochromatic`,
  `abs:Ramsey` or `abs:coloring` in either spelling (three records, none on
  this problem) and `abs:"Erdős and Ulam" OR abs:"Erdos and Ulam" OR
  abs:"Erdős-Ulam" OR abs:"Erdos-Ulam"` (one record, on ideals, unrelated).
- Crossref: an author query for Howorka with the problem's terms (no
  matching record).
- The ulam.ai manuscript, in the parts its claim page lists.

Not searched: MathSciNet, zbMATH, Google Scholar, X, Semantic Scholar. Not
identified: Howorka's paper and the Rado--Sanders paper behind the p. 39
remark.

**Remaining gaps.** The exact orders of $F(n)$ and $f(n)$ remain open.
The examination checked the application of finite Sauer–Shelah in the upper
bound. The original proofs by Sauer and Shelah were unread.
Chojecki's separate manuscript and the chat record remain unreviewed here.
Howorka's theorem and the Rado–Sanders result rest on [Er78]'s unreferenced
attributions. The origin's Theorem 2 is recorded separately and is not silently
substituted for a family-size upper bound.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/erdos_1978_problems_results_combinatorial_analysis_combinatorial_number/_index|erdos_1978_problems_results_combinatorial_analysis_combinatorial_number]]
- [[../library/extremal_graph_theory/erdos_1978_problems_results_combinatorial_analysis_combinatorial_number/theorem_2|erdos_1978_problems_results_combinatorial_analysis_combinatorial_number / theorem_2]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1183|leung_2026_formal_conjectures_proofs / erdos_1183]]
- [[../library/ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/_index|bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families]]
- [[../library/ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/theorem_7_6|bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families / theorem_7_6]]
- [[../library/ramsey_theory/snyder_2026_erdos_problem_1183/_index|snyder_2026_erdos_problem_1183]]
- [[../library/ramsey_theory/snyder_2026_erdos_problem_1183/lattice_ramsey_estimate|snyder_2026_erdos_problem_1183 / lattice_ramsey_estimate]]
- [[../library/ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_number_le_sqrt_power|snyder_2026_erdos_problem_1183 / union_ramsey_number_le_sqrt_power]]
- [[../library/ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_quantitative_lower|snyder_2026_erdos_problem_1183 / union_ramsey_quantitative_lower]]

<!-- END problem library links -->
