---
name: problems/additive_combinatorics/E0819
title: Problem 819
desc: |
  The maximum number of distinct sums in $[1,N]$ from
  $\lfloor\sqrt N\rfloor$ elements of that interval is asymptotic to $N/2$.
tags:
- Additive combinatorics
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 819

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0819/claims/_index|claims/]]: The 5 claim pages of Problem 819, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(N)$ be maximal such that there exists $A\subseteq
\{1,\ldots,N\}$ with $\lvert A\rvert=\lfloor N^{1/2}\rfloor$ such that $\lvert
(A+A)\cap [1,N]\rvert=f(N)$. Estimate $f(N)$.

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (the page
shows no last-edited date). $A+A$ is the full sumset $\{a+b:a,b\in A\}$, doubles
included; only the sums in $[1,N]$ are counted, and $|A|$ is exactly
$\lfloor N^{1/2}\rfloor$. Since $|A+A|\le\binom{|A|+1}2$,
$f(N)\le N/2+O(N^{1/2})$ trivially (an observation made here, also stated
in the thread's note). The erdosproblems.com source keys are [Er91] and
[ErFr91]. [ErFr91]'s Proposition 1 (p. 203) bounds $T(n)$, the maximal number of
different sums $a_i+a_j$ below $n$ of a set
$1\le a_1<\cdots<a_k\le n$ with $k\le(1+o(1))n^{1/2}$; erdosproblems.com's
$f(N)$ fixes $|A|=\lfloor N^{1/2}\rfloor$ and counts the sums in $[1,N]$, and
the two agree up to $o(N)$, since adding elements of $[1,N]$ loses no sum and
removing $o(N^{1/2})$ elements from a set of $O(N^{1/2})$ loses $o(N)$
sums (a one-line step made here). [Er91] is not held, so the problem's
original wording is known here only as erdosproblems.com states it.

**Status.** [[problems/additive_combinatorics/E0819/claims/2026_12_11_davis|Cinna Davis]]
proves $f(N)\sim N/2$ through all positive integers, attaining the
counting bound to leading order. Discovery Lab and the team of Will
Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer also claim
this asymptotic.
Erdős and Freud proved a lower bound of $(3/8-o(1))N$. Pikhurko's
Lemma 12 implies $(11/24-o(1))N$, and Yu Leon Liu claims a lower
constant of $(16\sqrt2-17)/12\approx0.469$.

**Source.** [erdosproblems.com/819](https://www.erdosproblems.com/819),
accessed 2026-09-18: the problem page (labeled
OPEN, with the erdosproblems.com note that the problem cannot be settled by a
finite computation; no last-edited date; source key [Er91]; commentary citing
[ErFr91] and Problem 840; a
thanks line naming one contributor; OEIS indicator "Possible"), its
two-comment discussion thread (15 and 17 May 2026; new comments suspended
on 2026-10-07) and its empty proof-claim tab. Cite as: T. F. Bloom, Erdős
Problem #819, https://www.erdosproblems.com/819, accessed 2026-10-07.

**References.**

- [ErFr91] Erdős, P. and Freud, R., On sums of a Sidon-sequence. J. Number
  Theory 38 (1991), no. 2, 196--205, DOI 10.1016/0022-314X(91)90083-N (June
  1991; the Crossref record lists the publisher's open-archive license). The
  definition of $T(n)$, Proposition 1 with its proof, Remark 1 and the
  Definition of a quasi-Sidon sequence, printed p. 203; the quasi-Sidon
  construction, the trivial bound (37), the unproved $1.98$, the equivalence
  sentence and Remark 2, p. 204; Lemma 1 on the uniform distribution of
  maximal Sidon sequences, p. 197. Claim page:
  [[problems/additive_combinatorics/E0819/claims/1991_01_01_erdos_freud|Erdős and Freud's lower bound]].
  Library home:
  [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/_index|erdos_freud_1991_sums_sidon_sequence]];
  result pages
  [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/proposition_1|Proposition 1]]
  and
  [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/definition_p203|Definition (p. 203)]].
- [Er91] Erdős, P., Problems and results in combinatorial analysis and
  combinatorial number theory. Graph theory, combinatorics, and
  applications, Vol. 1 (Kalamazoo, MI, 1988) (1991), 397--406. Not held.
- [Pi06] Pikhurko, O., Dense edge-magic graphs and thin additive bases.
  Discrete Math. 306 (2006), 2097--2107, DOI 10.1016/j.disc.2006.05.003;
  library home:
  [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/_index|pikhurko_2006_dense_edge_magic_graphs_thin_additive]].
  Its p. 2098 restates the quasi-Sidon question of [ErFr91] with their
  construction of quasi-Sidon sets of size $(2/\sqrt3+o(1))n^{1/2}$ and
  their promised bound $1.98n^{1/2}$, its Lemma 10 (p. 2104) generalizes
  [ErFr91]'s Lemma 1 (p. 197) on the uniform distribution of maximum Sidon
  sets, and its Lemma 12 (p. 2105) borrows from [ErFr91] the reflected set
  $A\cup(n-A)$ of a Sidon set $A$ (the construction of [ErFr91]'s
  Proposition 1, p. 203, and its enlargement, p. 204). Lemma 12 gives a
  lower bound here by taking the summands in the first half of $[1,N]$.
- [Liu26] Liu, Y. L., Erdős #819: Reflected Sidon lower bound. A note
  dated 15 May 2026, 9 pp., at
  https://leon2k2k2k.github.io/assets/pdf/erdos/erdos819.pdf (the thread
  links https://leon2k2k2k.github.io/erdos819.pdf, which redirects there;
  not held); its Theorem 3
  (p. 1) claims $\liminf f(N)/N\ge(16\sqrt2-17)/12$. Claim page:
  [[problems/additive_combinatorics/E0819/claims/2026_05_15_liu|Liu's lower bound 0.469]].

**Formalization.** Discovery Lab states the limit as `E819.limit_f`
in Lean. Howe and coauthors state the asymptotic equivalence as
`Truncated.erdos_819`. Both use Discovery Lab's finite cyclic theorem.
The authors'
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5759)
also points to a
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9bc65daced6ad17f08f3fada894af359ce75c38b/FormalConjectures/ErdosProblems/819.lean).

## Current assessment

**The leading term.** For $k=\lfloor\sqrt N\rfloor$, the
$\binom{k+1}2$ unordered pairs, including doubles, give the upper
bound $N/2+O(\sqrt N)$. Davis's
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization|construction with one cell]]
gives a quasi-Sidon set of $a\sim\sqrt{2M}$ points in $[1,M]$ for
every large $M$, with $|A+A|\sim a^2/2$. Take $M=\lfloor N/2\rfloor$.
All sums fit the cutoff, including $N$ when $N$ is even. Then
$a\sim\sqrt N$. Adding points within $[1,M]$ preserves all sums.
Deleting $o(\sqrt N)$ points loses at most $o(N)$ sums. Thus the
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_819|adjustment to the required size]]
gives the matching lower bound. The general construction also gives
the lower bound for [[problems/additive_bases/E0840/_index|Problem 840]].

**Other approaches.**

- [[problems/additive_combinatorics/E0819/claims/2026_12_12_discovery_lab|Discovery Lab]]
  claims a
  [[../library/additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/theorem_1_1|construction]]
  covering almost all residues in a cyclic group
  of order just below $N/2$. Distinct residues give distinct sums of
  integer representatives.
- [[problems/additive_combinatorics/E0819/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|Howe and coauthors]]
  claim the
  [[../library/additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1|same asymptotic]]
  using the same finite cyclic input with arithmetic progressions of
  pairwise coprime steps after a common factor is removed. Their other
  argument uses quasi-Sidon sets of size $(3/2+o(1))\sqrt M$. The
  inequality $3/2>\sqrt2$ leaves room to delete elements. Both interval
  constructions bear on
  [[problems/additive_bases/E0840/_index|Problem 840]].

**Published lower bound.** As Discovery Lab notes on p. 1, Pikhurko's
[[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/lemma_12|Lemma 12]]
at $c=\sqrt2$ gives sets of $\lfloor\sqrt{2M}\rfloor$ elements in $[1,M]$
with at least $(11/12-o(1))M$ sums. With the same $M$ as above, adding
at most one element of $[1,N]$ gives the required size without losing
any sum. Thus $\liminf f(N)/N\ge11/24$.

**Earlier reports.** The erdosproblems.com commentary credited Erdős and
Freud [ErFr91] with $(\frac38-o(1))N\le f(N)\le(\frac12+o(1))N$.
The thread: on 15 May 2026 the author of [Liu26] reported the lower bound
$(16\sqrt2-17)/12\approx0.469$ with the note, describing the construction
as two reflected copies of a maximum Sidon set with random shifts, taken
along the subsequence $N=4q^2$, controlled by Pikhurko's uniformity lemma,
with the closed-form expected score $F(u)=1-2u^2-(1-2u)^3/12$, maximized
at $u^*=3/2-\sqrt2$, and an interpolation to all large $N$, found with
GPT-5.5 and Rethlas and verified by hand, according to the comment; on
17 May 2026 a second commenter reported having run a standard check,
linking a chat transcript, which found no issue. The proof-claim tab is
empty. The community database lists the problem open as of its last
update, dated 31 August 2025. The refereed lower bound has its own accepted
partial claim page,
[[problems/additive_combinatorics/E0819/claims/1991_01_01_erdos_freud|Erdős and Freud's lower bound]].

**The origin and the bounds.** [Er91], Erdős's Kalamazoo problem paper and
the erdosproblems.com key, is not held. [ErFr91] is the paper erdosproblems.com
credits with the bounds. Its main Theorem (p. 196) concerns Sidon sequences:
$S(n)$, the maximal number of sums $a_i+a_j$ below $n$ of a Sidon sequence in
$[1,n]$, satisfies $1-1/\sqrt2-\varepsilon\le S(n)/n\le1/\pi+\varepsilon$ for
$n$ large. The bounds on this problem are its Proposition 1 (p. 203): for any
set $1\le a_1<\cdots<a_k\le n$ with $k\le(1+o(1))n^{1/2}$ and $T(n)$ the
maximal number of different sums $a_i+a_j$ below $n$, "Given any
$\varepsilon>0$, then for $n$ large enough $3/8-\varepsilon\le T(n)/n\le
1/2+\varepsilon$", with $S(n)\le T(n)$. The one-paragraph proof takes a
maximally dense Sidon sequence $b_1,b_2,\ldots$ in $[1,n/4]$ and adds the
values $3n/4-b_i$: "a set having about $n^{1/2}$ elements, and all sums are
distinct, except the ones $b_i+(3n/4-b_i)$ which all give $3n/4$", every
$b_i+b_j$ and $b_i+(3n/4-b_j)$ lying below $n$; Remark 2 (p. 204) notes
that the bounds hold when only uniquely represented values are counted.
Page 203 then defines a quasi-Sidon sequence, one whose sums give
$(1+o(1))\binom k2$ different values, and p. 204 prints the "one third"
enlargement (a Sidon sequence in $[1,n/3]$ with the values $n-b_i$),
$k\sim(2/\sqrt3)n^{1/2}$, the trivial (37) $k\le(2+o(1))n^{1/2}$, the
unproved "We can replace the coefficient 2 by 1.98 in (37)", and the
sentence behind the erdosproblems.com cross-reference: "any improvement in the
upper bound of Proposition 1 is equivalent to the reduction of this coefficient
in (37) below $\sqrt2$" (no argument printed). [Pi06]'s account (p. 2098)
of the definition, the construction and the promised $1.98$ matches the
paper, and its reflected set $X=A\cup(n-A)$ (p. 2105) is the paper's
construction. An observation made here from that equivalence: [Pi06]'s
quasi-Sidon bound $(1.863\ldots+o(1))n^{1/2}$ lowers the coefficient of
(37) to a value above $\sqrt2\approx1.414$, so by the paper's sentence it
does not improve the upper bound of Proposition 1. The independent
review of Davis's proof does not assess this historical comparison.

**The 2026 thread claim.** [Liu26], Theorem 3
(p. 1): "$\liminf_{N\to\infty}f(N)/N\ge(16\sqrt2-17)/12\approx0.4690$",
"improving the classical Erdős--Freud bound of $3/8=0.375$ and closing
most of the gap to the trivial upper bound $f(N)/N\le1/2+o(1)$"; the note
defines $f(N)$ exactly as erdosproblems.com does (Definition 1), states the
Erdős--Freud lower bound as its display (2) attributed to [2] (the 1991
paper) "given by an explicit construction (a union of an arithmetic
progression and a structured complement)" (the paper's own construction,
p. 203, is the reflected Sidon set $B\cup(3n/4-B)$; the description is the
note's), and proceeds by a reflected two-copy of an asymptotically maximum
Sidon set, each copy shifted by a small random amount, Pikhurko's
uniformity lemma (its Lemma 5, quoting [Pi06]'s Lemma 10) and the
Bose--Chowla construction; its Theorem 20 bounds the expected count of
sums below by $(N/2)F(u)-O(\eta N)-o(N)$ for $u\in(0,1/4)$ and
$\eta\in(0,u/2)$, and its Corollary 25 gives $F(u^*)=(16\sqrt2-17)/6$, so
the constant is $F(u^*)/2$. The argument is not checked in this corpus,
and no acceptance evidence exists (an unrefereed note on a personal site,
not on a preprint server; the erdosproblems.com commentary on 2026-10-07 gives
the bounds $3/8$ and $1/2$ and does not mention it). The claim page
[[problems/additive_combinatorics/E0819/claims/2026_05_15_liu|Liu's lower bound 0.469]]
records this lower bound, which leaves a gap below $1/2$.

**Search scope.** The September and October sources were as follows.

- erdosproblems.com: problem page, discussion thread and proof-claim tab on
  2026-09-18; formal-conjectures (no file for the problem on that date);
  the community database on 2026-09-18.
- Crossref: the bibliographic query identifying [ErFr91]'s record.
- The publisher's open-archive page for [ErFr91].
- arXiv API: the search
  `(abs:Sidon AND abs:Erdős AND abs:Freud) OR abs:"quasi-Sidon"` sorted by
  date (two records: a 2021 paper on extremal Sidon sets being Fourier
  uniform and [Pi06]'s 2003 arXiv version).
- The thread's note [Liu26], at statement depth.
- [Pi06], searched for its Erdős--Freud passages.

Not searched: MathSciNet, zbMATH, Google Scholar, X. Not held: [Er91].

The further sources read on 20 December 2026 were Davis's announcement
and manuscript, the manuscripts and Lean statements of Discovery Lab
and Howe and coauthors, and the latter's prize submission. The
[[problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/_index|independent assessment]]
covers Davis's written argument. The other two December claims and
both Lean developments are outside its scope.

## Limits of the available transfer

The quasi-Sidon comparison in
[[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/_index|Erdős–Freud,
Remark 1]] requires a coefficient strictly below $\sqrt2$ to improve the upper
constant $1/2$. The coefficient supplied by
[[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/_index|Pikhurko's
Theorem 2]] is

$$
\left(\frac14+\frac1{(\pi+2)^2}\right)^{-1/2}>\sqrt2.
$$

It therefore misses the needed threshold; the direct bound at $|A|\sim\sqrt N$
likewise gives no improvement on $N/2$. A full-sumset estimate must also be
checked against this problem's truncated sumset. The source statements and the
local Erdős–Freud construction argument were inspected, without a full
independent audit. The separate Liu proof remains uninspected here; that is a
reading gap, not evidence against its claim.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/_index|erdos_freud_1991_sums_sidon_sequence]]
- [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/definition_p203|erdos_freud_1991_sums_sidon_sequence / definition_p203]]
- [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/proposition_1|erdos_freud_1991_sums_sidon_sequence / proposition_1]]
- [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/_index|pikhurko_2006_dense_edge_magic_graphs_thin_additive]]
- [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/lemma_10|pikhurko_2006_dense_edge_magic_graphs_thin_additive / lemma_10]]
- [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/lemma_12|pikhurko_2006_dense_edge_magic_graphs_thin_additive / lemma_12]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_819|davis_2026_solved_conjectures / erdos_819]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization|davis_2026_solved_conjectures / erdos_819_realization]]
- [[../library/additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/_index|discovery_lab_2026_asymptotic_solution_erdos_problem_819]]
- [[../library/additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|discovery_lab_2026_asymptotic_solution_erdos_problem_819 / proposition_2_2]]
- [[../library/additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/theorem_1_1|discovery_lab_2026_asymptotic_solution_erdos_problem_819 / theorem_1_1]]
- [[../library/additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/_index|howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud]]
- [[../library/additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1|howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud / theorem_1_1]]
- [[../library/additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_2|howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud / theorem_1_2]]

<!-- END problem library links -->
