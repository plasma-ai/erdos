---
name: problems/integer_sequences/E0489
title: Problem 489
desc: |
  Asks whether, for $A\subseteq\mathbb{N}$ with $|A\cap[1,x]|=o(x^{1/2})$ and
  $b_1<b_2<\cdots$ the integers divisible by no member of $A$, the limit of
  $\frac1x\sum_{b_i<x}(b_{i+1}-b_i)^2$ exists and is finite.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:05:09Z
---

# Problem 489

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0489/claims/_index|claims/]]: The 3 claim pages of Problem 489, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A\subseteq \mathbb{N}$ be a set such that $\lvert A\cap
[1,x]\rvert=o(x^{1/2})$. Let

$$
B=\{ n\geq 1 : a\nmid n\textrm{ for all }a\in A\}.
$$

If $B=\{b_1<b_2<\cdots\}$ then is it true that

$$
\lim \frac{1}{x}\sum_{b_i<x}(b_{i+1}-b_i)^2
$$

exists (and is finite)?

**Formulation.** Erdős posed the question as (I.28.3) of [Er61] for a
sequence $a_1<a_2<\cdots$ with $a_k/k^2\to\infty$, which for an infinite $A$ is
the hypothesis $|A\cap[1,x]|=o(x^{1/2})$, with the same normalization
$\frac1n\sum_{b_i<n}$; he added, without proof, that $a_k<ck^2$ alone does not
make the limit exist. The Statement tacitly excludes $1\in A$, for which $B$ is
empty. A possible zero in $A$ divides no positive integer and may be
discarded. When $1\notin A$ the proof gives infinitely many survivors.
A gap counts in full whenever $b_i<x$, even if $b_{i+1}\ge x$.

**Status.** Yes. The limit exists and is finite. Plasma AI accepted the
[written reconstruction](claims/evidence/assets/whole_claim/derivation.md)
of [[problems/integer_sequences/E0489/claims/2026_07_15_snyder|Colin Snyder's argument]]
after independent review and grading. Snyder submitted the result on
15 July 2026, crediting GPT 5.6 (custom harness). The acceptance covers
the strict real cutoff and gives no verification of the Lean project.

Erdős (1951) proved the limit exists and is finite for the squarefree
numbers, the case $A=\{p^2:p\text{ prime}\}$
([[problems/integer_sequences/E0489/claims/1951_05_04_erdos|Erdős's squarefree case]]),
and Graham's (1993) moment bounds for gaps between $k$-free numbers give the
same for $A=\{p^k:p\text{ prime}\}$, $k\ge2$. A note posted by Przemek
Chojecki on 20 April 2026, made with GPT-5.4 Pro, claims that the limit
always exists in
$[0,+\infty]$ and is finite for a structured class of pairwise coprime $A$
([[problems/integer_sequences/E0489/claims/2026_04_20_chojecki|Chojecki's note]]);
the Current assessment explains a gap in the step that gives a finite limit.

**Source.** [erdosproblems.com/489](https://www.erdosproblems.com/489), copy
saved 2026-12-05: the problem page (source key [Er61]; the remark that Erdős
proved the existence of the limit when $B$ is the squarefree numbers; a
cross-reference to Problem 208; the formalized-statement flag; OEIS A005117
and A076259), its discussion thread (three comments of 20 April 2026) and its
proof-claims tab (one claim). Cite as: T. F. Bloom, Erdős Problem #489,
https://www.erdosproblems.com/489, accessed 2026-12-05.

**References.**

- [Er51] Erdős, P., Some problems and results in elementary number theory.
  Publ. Math. Debrecen 2 (1951), 103--109, DOI 10.5486/pmd.1951.2.2.04;
  Roth's bound (22), Lemma 2 and the conjecture (23), p. 107; the case
  $\alpha=2$ of (23), pp. 108--109; the closing remarks, p. 109. Library home:
  [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/_index|erdos_1951_problems_results_elementary_number_theory]];
  result pages
  [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/equation_23|(23) for α = 2]],
  [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/lemma_2|Lemma 2]]
  and
  [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/remark_p109|the closing remarks]].
- [Er61] Erdős, P., Some unsolved problems. Magyar Tud. Akad. Mat. Kutató
  Int. Közl. 6 (1961), 221--254; item 28 of Part I, (I.28.2) and (I.28.3),
  printed pp. 236--237. Library home:
  [[../library/number_theory/erdos_1961_unsolved_problems/_index|erdos_1961_unsolved_problems]].
- [Gr93] Graham, S. W., Moments of gaps between $k$-free numbers. J. Number
  Theory 44 (1993), no. 1, 105--117, DOI 10.1006/jnth.1993.1039; the main
  theorem as stated in the zbMATH Open review, Zbl 0787.11039.
- [Ch26] *Erdős Problem #489: An extended-limit theorem, a finiteness
  criterion, and broad positive results*, unsigned note linked by P. Chojecki
  in the erdosproblems.com thread on 20 April 2026,
  https://www.ulam.ai/research/erdos489.pdf; Theorem 1 and Corollary 2, p. 2;
  Proposition 8, p. 4; Lemma 9 and the proof of Theorem 1, pp. 5--6; the proof
  of Corollary 2 and the open case, p. 7. Library home:
  [[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/_index|chojecki_2026_erdos_problem_489_extended_limit_theorem]];
  result pages
  [[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/theorem_1|Theorem 1]]
  and
  [[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/corollary_2|Corollary 2]].
- [GMR22] Gorodetsky, O., Mangerel, A. P. and Rodgers, B., Squarefrees are
  Gaussian in short intervals. arXiv:2112.12234v3 (12 December 2022); the
  sieving sets, p. 4; Corollary 6.3, p. 31.
- [FGT15] Filaseta, M., Graham, S. W. and Trifonov, O., Starting with gaps
  between $k$-free numbers. Int. J. Number Theory 11 (2015), no. 5,
  1411--1435, DOI 10.1142/S1793042115400199; the Crossref record only.
- [Sn26] Snyder, C., write-up of Erdős Problem #489 on the Star Fleet Math
  site,
  https://www.starfleetmath.com/solutions/e5d1c3ca-0e42-4e89-84cc-31a603f56468,
  15 July 2026, read 2026-12-05: the result, the Lean theorem shown and the
  report's outline; and the copy of the Lean development in the
  `williamjblair/lean-proofs` repository, linked on the claim page, whose
  `Erdos489.lean` states the final theorem.

**Formalization.** The file
[`ErdosProblems/489.lean`](https://github.com/google-deepmind/formal-conjectures/blob/d9f6ffa8dd7fc2b8b597dd1f7a824d27b12b88af/FormalConjectures/ErdosProblems/489.lean)
of formal-conjectures, pinned to its last change of 2026-10-29 and the same on
main on 2026-12-05, defines `sievedSet A` as the positive integers divisible by
no member of `A` and `GapSumSq A x` as the sum of the squares of the gaps
starting below `x`, and declares
`erdos_489 : ∀ A, (counting function of A on [1,x]) =o[atTop] √x → (sievedSet A).Infinite → ∃ L : ℝ, Tendsto (GapSumSq A x / x) atTop (𝓝 L)`,
with `x` running over the naturals, tagged `question` and
`category research solved`, with proof `sorry` and a `formal_proof` attribute
pointing at the copy of Snyder's Lean proof in the `williamjblair/lean-proofs`
repository; a second declaration, `erdos_489.variants.squarefree`, states the
squarefree case. The erdosproblems.com indicator records a formalized
statement. The written review does not certify the formal statement,
proof, build or axioms.

## Current assessment

**The question.** Erdős asked it in [Er61], item 28 of Part I, straight after
recording his squarefree theorem as (I.28.2). Its setting goes back to the
closing remarks of [Er51] (p. 109): when $\sum_{a\in A}1/a<\infty$, the set $B$
has a density, each gap length $t$ occurs among the $b_i$ with a density, and
gaps longer than a large constant carry an arbitrarily small share of
$\sum_{b_{i+1}\le x}(b_{i+1}-b_i)$. The question is whether the same holds for
the squared gaps, that is, whether long gaps carry a vanishing share of
$\sum_{b_i<x}(b_{i+1}-b_i)^2$. Some sparseness beyond $\sum1/a<\infty$ is
needed: the same remarks give a set $A$ with $\sum1/a<\infty$, the integers
in the intervals $[2^k,2^k(1+1/k^2)]$, for which even the normalized
$(1+\varepsilon)$-th moment of the gaps is unbounded; that set has far more
than $x^{1/2}$ members below $x$, so it does not meet the hypothesis. Bloom's
catalog labeled the problem OPEN, as not resolvable by a finite computation, up
to 6 October 2026.

**Refereed special cases.** Erdős [Er51] proved the case
$A=\{p^2:p\text{ prime}\}$:
[[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/equation_23|the case α = 2 of (23)]]
gives $\sum_{s_{i+1}\le x}(s_{i+1}-s_i)^2=x\sum_{t\ge1}t^2\beta_t+o(x)$ with
$\sum_tt^2\beta_t<\infty$, where $\beta_t$ is the density of the squarefree
$s_i$ followed by a gap of length $t$. The proof, sketched on pp. 108--109,
uses
[[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/lemma_2|Lemma 2]]:
fewer than $cx/(t^2(\log t)^2)$ squarefree numbers below $x$ are followed by a
gap longer than $t$, because such a gap contains many multiples of $p^2$ for
primes $p>t\log t/100$; this makes the long gaps' share of the second moment
uniformly small, and Mirsky's gap densities handle the short ones. The paper's
sum differs from the problem's by at most one term, which is $o(x)$ by Roth's
bound (22) on squarefree gaps. This is the accepted partial claim
[[problems/integer_sequences/E0489/claims/1951_05_04_erdos|Erdős's squarefree case]].
For the $k$-free numbers, Graham [Gr93] proved
$\sum_{s_n\le x}(s_{n+1}-s_n)^\gamma\ll x$ for every
$\gamma<2k-2+4/(k+1)$, an exponent above $2$ for each $k\ge2$; with the gap
densities of the $k$-free numbers, Erdős's truncation then gives the finite
limit for $A=\{p^k:p\text{ prime}\}$ as well. No refereed result was found for
any $A$ outside these prime-power families.

**Chojecki's note.** The note [Ch26], unrefereed and posted with the statement
that it was obtained with GPT-5.4 Pro, claims in
[[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/theorem_1|Theorem 1]]
that for every admissible $A$ the density $q_A(h)$ of windows of $h$
consecutive integers containing no member of $B$ exists, and that the mean
squared gap tends to $1+2\sum_hq_A(h)\in[0,+\infty]$, so that finiteness
amounts to the summability of the $q_A(h)$. In
[[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/corollary_2|Corollary 2]]
it claims a finite limit when $A$ is pairwise coprime and the multiplicative
semigroup generated by $A$ has $x^{\alpha+o(1)}$ members below $x$ for some
$\alpha\in(0,1)$, deducing $q_A(h)\ll h^{-(2-\alpha)}$ from Corollary 6.3 of
[GMR22], which bounds the number of intervals containing no
$\mathcal B$-free integer as the note says. Its ingredients are a periodic
truncation of the
sieve, the bound $o(b_i^{1/2})$ for the gap after $b_i$ (Proposition 8, where
the hypothesis $o(x^{1/2})$ enters) and an exact identity expressing the
squared gaps through empty windows (Lemma 9). Read here on 2026-12-05, the
proof of Theorem 1 has one unsupported step. For summable $q_A(h)$ it bounds the
tail $\sum_{h>H}E_h(x)/x$ by a dyadic sum and takes the limit superior in $x$
term by term (p. 5), with no bound uniform in $x$; the number of terms grows
with the longest gap below $x$. That interchange is the claim that no squared
mass escapes into ever longer gaps, which is the substance of the finiteness
question. Without it, the argument gives that the mean squared gap has limit
inferior at least $1+2\sum_hq_A(h)$, and hence tends to $+\infty$ when that
sum diverges. The identification of the limit for a convergent sum, and with
it the finiteness in Corollary 2, rests on the unsupported step. The note's
bibliography also has an error: it attributes [FGT15] to K. F. Roth. A reply
in the thread on 20 April 2026 reported that an automated check found several
issues and confirmed one about the bibliography. The note itself states that
finiteness under the sparseness hypothesis alone remains open (p. 7).

**Snyder's argument.** The Star Fleet Math report [Sn26] outlines a
uniform bound on the contribution from long gaps. Plasma AI's
[written reconstruction](claims/evidence/assets/whole_claim/derivation.md)
proves this bound and the passage to the limit. Assume $1\notin A$.
For infinite $A$, list its positive elements as $a_1<a_2<\cdots$.
Put $A(t)=|A\cap[1,t]|$ and $G_b=b_{i+1}-b_i$ for $b=b_i$.
For every sufficiently large integer $X$ the interval $(X,2X]$ contains
a survivor, so every gap starting below $X$ ends by $2X$.

In a long gap, choose interior integers in one progression and assign
each a distinct rank $r$ for which $a_r$ divides it. Discard noncoprime
pairs of these integers. A gap of length $G$ yields
at least $\eta^2G^2$ ordered pairs for a fixed $\eta>0$, each with both
ranks at least $\eta G$. For each ordered rank pair, a triangle area
bound counts the corresponding pairs of integers across all gaps at
once. Equation (2) of the reconstruction gives, for sufficiently large
$H$ and $X$,

$$
\frac1X\sum_{\substack{b\in B,\ b<X\\G_b\ge H}}G_b^2
\le\frac{A(2X)^2}{\eta^2X}
+\frac8{\eta^3}\sum_{r,s\ge\eta H}\frac{\min(r,s)}{a_ra_s}.
$$

The first term tends to zero as $X\to\infty$. The second tends to zero
as $H\to\infty$ since $r^2/a_r\to0$. For fixed $H$, the costs for gaps
shorter than $H$ depend only on windows of $H$ consecutive integers.
Periodic finite sieves approximate their averages with arbitrarily small
eventual error. Together these facts give a finite limit. A finite $A$
gives periodic costs directly. For real $x$, taking $X=\lceil x\rceil$
preserves the entire numerator and $X/x\to1$.

The [[problems/integer_sequences/E0489/claims/evidence/verify/whole_claim/report|review]]
and [[problems/integer_sequences/E0489/claims/evidence/verify/whole_claim/grade|grade]]
cover this whole argument. The partial claim of [Ch26] remains pending.
Its proof and its proposed formula for the limit were outside this review.

**Search scope and read depth.** The status search, made on 2026-12-05,
covered: the erdosproblems.com problem page, thread and proof-claims tab
(saved copies of 2026-12-05, with earlier copies of 2026-09-05 and
2026-10-13); the erdosproblems.ai discussion endpoint for the problem, which
lists no claim or comment of its own; the formal-conjectures file and its
commit history; the hosted Lean copy's final file and definitions; arXiv API
queries `abs:"B-free" AND abs:gaps`, `abs:"free integers" AND abs:gaps`,
`abs:squarefree AND abs:moments AND abs:gaps`,
`abs:"free numbers" AND abs:moments AND abs:gaps` and
`all:"Erdos problem 489"`, which found only results on squarefree and $k$-free
gaps; Crossref records of [Gr93], [FGT15] and Chan's 2023 paper on moments of
squarefree gaps; and the zbMATH Open review of [Gr93]. Not searched:
MathSciNet, Google Scholar, Semantic Scholar and X; arXiv was not searched by
the note's title. Read depth: [Er51] at the depth its result pages record
(statements checked, the squarefree proof read through); [Er61] item 28 on the
library's transcription; [Ch26] whole, statements checked and proofs read step
by step; [GMR22] the definition of sieving sets and Corollary 6.3 with its
proof; [Gr93] its zbMATH review only, the paper not read; [Sn26] its statement,
outline and final Lean file. The
[[problems/integer_sequences/E0489/claims/evidence/verify/whole_claim/_index|review record]]
gives the sources and scope of the independent written assessment of
22 December 2026 UTC.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/_index|chojecki_2026_erdos_problem_489_extended_limit_theorem]]
- [[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/corollary_2|chojecki_2026_erdos_problem_489_extended_limit_theorem / corollary_2]]
- [[../library/integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/theorem_1|chojecki_2026_erdos_problem_489_extended_limit_theorem / theorem_1]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/_index|erdos_1951_problems_results_elementary_number_theory]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/equation_23|erdos_1951_problems_results_elementary_number_theory / equation_23]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/lemma_2|erdos_1951_problems_results_elementary_number_theory / lemma_2]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/remark_p109|erdos_1951_problems_results_elementary_number_theory / remark_p109]]

<!-- END problem library links -->
