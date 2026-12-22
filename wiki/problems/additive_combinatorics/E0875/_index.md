---
name: problems/additive_combinatorics/E0875
title: Problem 875
desc: |
  Asks how slowly an infinite set of naturals can grow while its sets of sums of
  $r$ distinct members stay disjoint for different $r$, and for which $c$ its
  gaps can be at most $n^c$.
tags:
- Additive combinatorics
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 875

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0875/claims/_index|claims/]]: The 2 claim pages of Problem 875, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A=\{a_1<a_2<\cdots\}\subset \mathbb{N}$ be an infinite set
such that the sets

$$
S_r = \{ a_1+\cdots +a_r : a_1<\cdots<a_r\in A\}
$$

are disjoint for distinct $r\geq 1$. How fast can such a sequence grow? How
small can $a_{n+1}-a_n$ be? In particular, for which $c$ is it possible that
$a_{n+1}-a_n\leq n^{c}$?

**Formulation.** The erdosproblems.com wording on 2026-09-18 (the page shows no
last-edited date). The condition is admissibility (the
sum of a finite subset determines its size), the infinite form of
[[problems/additive_combinatorics/E0874/_index|Problem 874]]. "How fast can such
a sequence grow" asks how slowly it can grow, that is how large its
counting function $A(x)=|A\cap[1,x]|$ can be; the gap questions ask for
the smallest possible consecutive differences, and the last one for the
exponents $c$ for which some admissible sequence has $a_{n+1}-a_n\le n^c$
for every $n\ge1$ or for all sufficiently large $n$. The wording leaves
this choice open. erdosproblems.com also quotes Erdős (1998) on the
related property $a_{n+1}/a_n\to1$.

**Status.** The exact range is $c\ge(5+\sqrt{17})/2$ for both
the eventual and the all-index gap inequality.
[[problems/additive_combinatorics/E0875/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
also prove that the least $p$ permitting $a_n=O(n^p)$ is $2+2\sqrt2$.
No sequence attains both minima. Consecutive ratios cannot tend
to one.

**Source.** [erdosproblems.com/875](https://www.erdosproblems.com/875),
accessed 2026-09-18: the problem page (labeled OPEN, with the erdosproblems.com
note that the problem cannot be settled by a finite computation; no last-edited
date; source key [Er98]; commentary; indicator "Formalised statement? No"), its
seven-comment discussion thread (24 February 2026 to 11 May 2026) and its empty
proof-claim tab. Cite as: T. F. Bloom, Erdős Problem
#875, https://www.erdosproblems.com/875, accessed 2026-09-18.

**References.**

- [Er98] Erdős, P., Some of my new and almost new problems and results in
  combinatorial number theory. Number theory (Eger, 1996), de Gruyter
  (1998), 169--180. Not held; erdosproblems.com's only key, quoted through the
  erdosproblems.com commentary.
- [ENS91] Erdős, P., Nicolas, J.-L. and Sárközy, A., Sommes de
  sous-ensembles. Sém. Théor. Nombres Bordeaux (2) 3 (1991), no. 1, 55--72,
  doi:10.5802/jtnb.42. Section 5, pp. 65--69: Théorème 2. Library home:
  [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/_index|erdos_1991_sommes_de_sous_ensembles]];
  result page
  [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/theoreme_2|Théorème 2]].
- [DeFr99] Deshouillers, J.-M. and Freiman, G. A., On an additive problem
  of Erdős and Straus, 2. Astérisque 258 (1999), 141--148. Theorem 1,
  p. 142. Library home:
  [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/_index|deshouillers_1999_additive_problem_erdos_straus]];
  result page
  [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/theorem_1|Theorem 1]].
- [DeFr95] Deshouillers, J.-M. and Freiman, G. A., On an additive problem
  of Erdős and Straus, 1. Israel J. Math. 92 (1995), 33--43,
  doi:10.1007/BF02762069. Theorem 1, p. 34: an admissible subset of $[1,N]$
  has at most $2N^{1/2}+CN^{5/12}$ elements, the earlier bound superseded
  by Theorem 1 of [DeFr99] and giving the same $c\ge1$ by the same
  deduction. Library home:
  [[../library/additive_combinatorics/deshouillers_1995_additive_problem_erdos_straus/_index|deshouillers_1995_additive_problem_erdos_straus]];
  result page
  [[../library/additive_combinatorics/deshouillers_1995_additive_problem_erdos_straus/theorem_1|Theorem 1]].
- [Er62c] Erdős, P., Számelméleti megjegyzések, III. Mat. Lapok 13 (1962),
  28--38 (Hungarian); the construction (16') on printed p. 34 and the
  English summary, p. 38. Library home:
  [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/_index|erdos_1962_szamelmeleti_megjegyzesek]];
  result page
  [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_iv|Theorem IV]]
  (the construction is recorded there).
- [Ma26] Mazur, L. (with GPT-5.5 Pro listed as first author), On an
  absolute-gap variant of Erdős Problem #875: an infinite admissible set
  with $a_{n+1}-a_n\le n^{3+2\sqrt2}$ and little-o gaps. A note under
  `docs/` of the GitHub repository `lechmazur/erdos_875` (created
  2026-05-07; its head revision of 2026-05-09 is pinned by the links of the
  claim page), beside a Lean development; linked from the thread on 7 May
  2026. Read status: the README, the statement map and the note's
  statements checked; the proofs unread. Claim page:
  [[problems/additive_combinatorics/E0875/claims/2026_05_07_mazur|Mazur's admissible sequence]].
- [HHKK26] Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
  [[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/_index|Sharp growth and gap exponents for admissible sequences]].
  Hexagon 2611.00581v1, 18 November 2026.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/b576d527b271b936f9e61c0e367c302d7386bc80/FormalConjectures/ErdosProblems/875.lean)
uses the eventual inequality according to
[Chan Tin Ping's submission](https://github.com/TheJustinSunPrize/awards/pull/5606).
Chan's Lean theorems state the sharp gap exponent under both readings.
The Lean development in [Ma26] concerns the bound $3+2\sqrt2$.

## Current assessment

**The question (erdosproblems.com formulation of 2026-09-18).** The statement
above; OPEN, with the erdosproblems.com note that the problem cannot be settled
by a finite computation; no last-edited date. The commentary attributes the problem
to Deshouillers and Erdős as the infinite version of Problem 874, notes
the name admissible for such sets, quotes Erdős ([Er98], not held) to the
effect that an admissible sequence with $a_{n+1}/a_n\to1$ takes some work
to find (in erdosproblems.com's bracketed reading of his words), and adds that
the remark leaves open whether the two authors had such a sequence. The
proof-claim tab is empty. The thread (seven comments), oldest first: on 24
February 2026 a thread commenter reports two references found with
GPT-5.2 Thinking, [ENS91] Théorème 2 (an infinite admissible set with
$A(x)\gg x^{5-2\sqrt6}$, from which the comment infers
$\liminf a_{n+1}/a_n=1$) and [DeFr99]
Theorem 1 (whence $A(x)\le(2+o(1))\sqrt x$, $a_n\ge(1+o(1))n^2/4$ and
$c\ge1$ for an eventual gap bound); on 7 May 2026 the account Lech Mazur
posts the note [Ma26], described as lowering the gap exponent extracted
from the Erdős--Nicolas--Sárközy construction from $5+2\sqrt6$ to
$3+2\sqrt2$, generated with GPT-5.5 Pro, with a Lean formalization produced
with Codex of an infinite admissible $A$ with
$a_{n+1}-a_n=o(n^{3+2\sqrt2})$, and stressing that this concerns the gaps
and not $a_{n+1}/a_n\to1$; on 8 May 2026 a second commenter reports that
a ChatGPT check (the shared conversation the comment calls Standard check)
found no issue in the note but that the Lean file
formalized only the $o(\cdot)$ part of the note's Theorem 1, not its
pointwise bound, and remarks that the note's abbreviations for the paper
and for the gap question are not standard; on 9 May 2026 the poster reports
the formalization fixed to state the all-index pointwise bound; the three
remaining comments (8--11 May 2026) discuss the tooling and are not
mathematical. No comment is by the erdosproblems.com maintainer; the label was
OPEN.

**What the primary sources give.** Three statements from refereed papers
and two one-line deductions made on this page.

- Upper density and the necessity of $c\ge1$.
  [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/theorem_1|Theorem
  1]] of [DeFr99] (p. 142): for $N\ge N_0$ every admissible subset of $[1,N]$
  has at most $2\sqrt{N+1/4}-1$ elements. For an infinite admissible
  $A=\{a_1<a_2<\cdots\}$ and $x\ge N_0$ the set $A\cap[1,x]$ is admissible, so
  $A(x)\le2\sqrt{x+1/4}-1$; with $x=a_n$ this reads $n\le2\sqrt{a_n+1/4}-1$,
  that is $a_n\ge n(n+2)/4$ for all large $n$. An eventual gap bound
  $a_{n+1}-a_n\le n^c$ requires $c\ge0$ since each gap is at least one.
  Summing gives $a_n\ll n^{c+1}$, so $a_n\gg n^2$ forces $c\ge1$ under
  either reading.
- Lower density and the sufficiency of every $c>5+2\sqrt6$.
  [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/theoreme_2|Théorème
  2]] of [ENS91] (p. 65): there is an infinite admissible $\mathcal
  A\subset\mathbb N$ with $A(x)\gg x^{5-2\sqrt6}$ for $x>x_0$ (the proof, pp.
  65--69, builds admissible blocks inside the intervals $]x_{N-1},x_N]$ with
  $x_N=40^{((2+\sqrt6)/2)^N}$). Since $(5-2\sqrt6)(5+2\sqrt6)=1$, the $n$th
  element satisfies $a_n\ll n^{5+2\sqrt6}$, and the trivial bound
  $a_{n+1}-a_n<a_{n+1}$ gives $a_{n+1}-a_n\ll n^{5+2\sqrt6}$ with an implied
  constant, so for every $c>5+2\sqrt6$ ($5+2\sqrt6=9.899\ldots$) the bound
  $a_{n+1}-a_n\le n^c$ holds for all large $n$; the deduction gives neither
  $c=5+2\sqrt6$ itself nor any exponent in the reading "for all $n$". The same
  page records the authors' conjecture $\liminf A(x)x^{-1/2}=0$ for every
  infinite admissible set and their question whether $A(x)\gg
  x^{1/2-\varepsilon}$ is possible, and attributes to Erdős (1962) the existence
  of an infinite admissible set with $A(x)>x^{c}$ for an unspecified $c>0$: this
  is the modified construction (16') on p. 34 of [Er62c], recorded on the
  [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_iv|Theorem
  IV page]], whose exponent the paper calls easy to determine without giving it.
- The ratio question. A gap bound $a_{n+1}-a_n\le n^c$ with $c<2$ would give
  $a_{n+1}/a_n\le1+n^c/(n(n+2)/4)\to1$. The
  [[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|large-gap lemma of Howe et al.]]
  rules out this limit. The remark in [Er98] is known here from
  erdosproblems.com's quotation.

**The thread note.** The note [Ma26] of 7 May 2026 claims an infinite
admissible sequence with $a_{n+1}-a_n\le n^{3+2\sqrt2}$ for every $n$ and
$a_{n+1}-a_n=o(n^{3+2\sqrt2})$, with a Lean formalization of that
statement; it was generated with GPT-5.5 Pro and formalized with Codex by
its poster, a thread comment reports a ChatGPT check and a corrected
formalization scope, and no mathematician, journal or erdosproblems.com has
accepted it. The note's corollary also claims $a_n=o(n^{4+2\sqrt2})$, that
is $A(x)=\omega(x^{1/(4+2\sqrt2)})$, which would improve the growth
exponent $5-2\sqrt6=0.1010\ldots$ of [ENS91] to
$1/(4+2\sqrt2)=0.1464\ldots$. It has a partial claim page,
[[problems/additive_combinatorics/E0875/claims/2026_05_07_mazur|Mazur's admissible sequence]],
with status claimed. Its exponent $5.828\ldots$ would improve the eventual
exponents $c>5+2\sqrt6=9.899\ldots$ above and would leave the necessary
$c\ge1$ untouched. The 24
February 2026 comment's references are the two papers used above and add
nothing beyond them.

**The sharp exponents.** Put $c_0=(5+\sqrt{17})/2$,
$p_*=2+2\sqrt2$ and $\Delta_n=a_{n+1}-a_n$. By
[[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|Theorem 1.1 of Howe et al.]],
an infinite admissible sequence with $a_n=O(n^p)$ and
$\Delta_n=O(n^c)$ exists exactly for the following real pairs.

$$
c\ge c_0,\qquad
p\ge\begin{cases}
8c/(c-2)^2 & c_0\le c\le p_*,\\
p_* & c\ge p_*.
\end{cases}
$$

At $c=c_0$ the least possible $p$ is $c_0+1$. To achieve $p=p_*$
one needs $c\ge p_*$. For each feasible pair the same sequence can
satisfy both little-oh bounds and $\Delta_n\le n^c$ at every index,
including $\Delta_1=1$. Necessity holds even with an arbitrary
constant in the eventual gap bound.

**Growth.** The largest $\alpha$ for which some admissible sequence
has $A(x)\gg x^\alpha$ for all large $x$ is
$1/p_*=(\sqrt2-1)/2$. Indeed, evaluate the counting bound at $x=a_n$
in one direction and the term bound at $n+1$ when $a_n\le x<a_{n+1}$
in the other. If “how fast” is read literally, there is no upper
limit. Choose each new term above both the prescribed target and the
sum of all earlier terms. The largest term in the symmetric difference
of any two distinct finite subsets forces their sums apart.

**Individual gaps.** For every infinite admissible sequence,
$\Delta_j>\frac14\sum_{i\le j-3}a_i$ at infinitely many $j$.
Moreover $a_n/n^2\to\infty$ and $\Delta_n\to\infty$. The
[[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/pointwise_growth|construction in §7]]
attains the minimum lower logarithmic orders $2$ and $0$ for terms
and gaps on a common subsequence. These are liminf statements. The
answer leaves finer nonpolynomial rates unspecified.

**Verification.** The
[[problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/_index|independent review and grade]]
cover the written argument in [HHKK26]. The lower bounds use
[[../library/integer_sequences/szemeredi_2005_long_arithmetic_progressions_sumsets_thresholds_bounds/theorem_7_1|Szemerédi and Vu's restricted-sum theorem]],
checked at statement depth in arXiv math/0507539v2. The review verifies
the application at dimension parameter five. The separate claim [Ma26]
and the Lean proofs are outside that acceptance.

**Search scope.** The written review of [HHKK26] covers the definitions
and constants on p. 1 and pp. 2–8. Chan's two Lean conclusions were
read on 2026-12-20. The earlier search covered the following sources.

- erdosproblems.com: problem page, discussion thread and proof-claim tab on
  2026-09-18; the community database record; the formal-conjectures
  main branch on 2026-09-18 (no file).
- The primary sources: [ENS91] pp. 65 and 69, [DeFr99] pp. 141--142,
  [Er62c] pp. 34 and 38.
- GitHub API: the repository metadata and head commit of [Ma26].
- Crossref, Numdam and OpenAlex: the records of [ENS91] (three citing
  works listed by OpenAlex) and [DeFr99] (none); zbMATH Open for Straus
  1966.
- arXiv API: the search `abs:admissible AND abs:"subset sums"` sorted by
  date (one record, unrelated).

Not searched: MathSciNet, Google Scholar, X. Not held: [Er98], Straus 1966.
Theorem 1 of the first Deshouillers--Freiman paper [DeFr95] is the weaker
bound recorded in the references and adds nothing to the deductions
above.

**Remaining gaps.** [Er98] is not held. The attribution to Deshouillers
and Erdős and the remark about $a_{n+1}/a_n\to1$ come from
erdosproblems.com. The proofs of Théorème 2 and Theorem 1 were checked for
structure only. No independent Lean replay is recorded here.

## Known Results

- Deshouillers and Freiman imply $c\ge1$. Erdős, Nicolas and Sárközy
  give every $c>5+2\sqrt6$ for the eventual inequality.
- [[problems/additive_combinatorics/E0875/claims/2026_05_07_mazur|Mazur's note]]
  claims $c=3+2\sqrt2$ at all indices.
- [[problems/additive_combinatorics/E0875/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|Howe et al.]]
  give the exact threshold $(5+\sqrt{17})/2$, the sharp counting
  exponent $(\sqrt2-1)/2$ and the joint term and gap bounds.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/deshouillers_1995_additive_problem_erdos_straus/_index|deshouillers_1995_additive_problem_erdos_straus]]
- [[../library/additive_combinatorics/deshouillers_1995_additive_problem_erdos_straus/theorem_1|deshouillers_1995_additive_problem_erdos_straus / theorem_1]]
- [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/_index|deshouillers_1999_additive_problem_erdos_straus]]
- [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/theorem_1|deshouillers_1999_additive_problem_erdos_straus / theorem_1]]
- [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/_index|erdos_1962_szamelmeleti_megjegyzesek]]
- [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_iv|erdos_1962_szamelmeleti_megjegyzesek / theorem_iv]]
- [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/_index|erdos_1991_sommes_de_sous_ensembles]]
- [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/theoreme_2|erdos_1991_sommes_de_sous_ensembles / theoreme_2]]
- [[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/_index|howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences]]
- [[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences / lemma_2_1]]
- [[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/pointwise_growth|howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences / pointwise_growth]]
- [[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences / theorem_1_1]]

<!-- END problem library links -->
