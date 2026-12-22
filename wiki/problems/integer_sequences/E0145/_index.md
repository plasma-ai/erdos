---
name: problems/integer_sequences/E0145
title: Problem 145
desc: |
  For every real $\alpha\ge0$, the sum of the $\alpha$-th powers of the
  gaps between consecutive squarefree numbers with left endpoint at most
  $x$, divided by $x$, has a finite limit.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:30:34Z
---

# Problem 145

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0145/claims/_index|claims/]]: The 11 claim pages of Problem 145, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $s_1<s_2<\cdots$ be the sequence of squarefree numbers. Is it
true that, for any $\alpha \geq 0$,

$$
\lim_{x\to \infty}\frac{1}{x}\sum_{s_n\leq x}(s_{n+1}-s_n)^\alpha
$$

exists?

**Status.** Yes. The
[[problems/integer_sequences/E0145/claims/2026_12_13_dumbjack|Lean proof]]
posted by `dumbjack` gives a finite limit for every real $\alpha\ge0$.
It formalizes Andrew Granville's implication from abc and supplies the
hypothesis using OpenAI's Lean proof of the required abc bound.

**Source.** [erdosproblems.com/145](https://www.erdosproblems.com/145), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #145,
https://www.erdosproblems.com/145.

**References.**

- [Ch23c] Chan, Tsz Ho, On moments of gaps between consecutive square-free
  numbers. Mosc. J. Comb. Number Theory 12 (2023), no. 4, 287-295,
  doi:10.2140/moscow.2023.12.287; arXiv:2310.08448. Library home:
  [[../library/integer_sequences/chan_2023_moments_gaps_between_consecutive_square_free/_index|chan_2023_moments_gaps_between_consecutive_square_free]].
- [Er51] Erdős, P., Some problems and results in elementary number theory. Publ.
  Math. Debrecen 2 (1951), 103-109, doi:10.5486/pmd.1951.2.2.04. Library
  home:
  [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/_index|erdos_1951_problems_results_elementary_number_theory]].
- [GHH97] Greaves, G. R. H. and Harman, G. and Huxley, M. N. (eds.), Sieve
  Methods, Exponential Sums, and their Applications in Number Theory
  (Cardiff, 1995). London Math. Soc. Lecture Note Ser. 237, Cambridge Univ.
  Press (1997), doi:10.1017/CBO9780511526091. The result erdosproblems.com
  credits under this key is Chapter 11, Huxley, M. N., Moments of differences
  between square-free numbers, pp. 187-204, doi:10.1017/CBO9780511526091.014, a
  chapter by Huxley alone.
- [Gr98] Granville, Andrew, $ABC$ allows us to count squarefrees. Internat.
  Math. Res. Notices 1998, no. 19, 991-1009, doi:10.1155/S1073792898000592.
- [Ho73] Hooley, Christopher, On the intervals between consecutive terms of
  sequences. Proc. Sympos. Pure Math. 24 (1973), 129-140,
  doi:10.1090/pspum/024/0384742. The erdosproblems.com commentary credits the
  range $\alpha\le3$ to Hooley under this key, which the erdosproblems.com
  reference record resolves to this symposium paper; the paper that proves the
  range is Hooley, C., On the distribution of square-free numbers, Canad. J.
  Math. 25 (1973), no. 6, 1216-1223, doi:10.4153/CJM-1973-129-0, whose abstract
  states the result and which Chan's reference list cites for it. The claim page
  cites the Canadian Journal paper.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/145.lean)
(pinned at the commit of 2026-09-18, the file's last commit on 2026-10-07),
which tags `erdos_145` research open and its variants `le_two`, `le_three` and
`lt_eleven_thirds` research solved, each citing the source erdosproblems.com
credits (for `le_three` erdosproblems.com's [Ho73] key, the symposium paper, not
the Canadian Journal paper on Hooley's claim page), every proof a `sorry` and no
`formal_proof` attribute. The
[[../library/integer_sequences/dumbjack_2026_erdos_145_lean/moments_converge|registered theorem]]
includes the gap crossing $x$ and divides by the real number $x$.
Liu's separate formalization states the single-gap limit. Sutherland's
bridge supplies the zero exponent and real cutoffs. Conjectures.io reports
a check of JenW1N's proof but did not display its source.

## Current assessment

Write $\rho(h)$ for Mirsky's density of squarefree starts with gap $h$.
The expected limit $\sum_{h\ge1}h^\alpha\rho(h)$ converges for each
$\alpha\ge0$. Passing from fixed gap sizes to all gaps requires control of
the contribution from large $h$, uniformly as $x$ grows. Chan's result for
$\alpha<3.75$ includes the earlier ranges of Erdős, Hooley and Huxley and
the intermediate exponents $29/9$, $43/13$ and $59/16$ credited in Chan's
introduction to Filaseta, Filaseta and Trifonov, and Huxley respectively.

The proof posted by `dumbjack` uses the constant form of abc to control
large gaps. Its conclusion gives existence for each fixed exponent
without specifying the limit. Peilin Liu's earlier note claims a formula
for joint moments in short intervals. Liu, Max Guillabert and An Xiru
use unrefereed estimates from OpenAI to control large prime squares in
short intervals. Andrew V. Sutherland uses an estimate in the separate
Alpöge–Anonymous–Claude development. The inputs to JenW1N's proof are
unknown.

Convergence for every positive exponent also gives the first bound in
[[problems/integer_sequences/E0208/_index|Problem 208]]. Fix $\epsilon>0$
and take $\alpha=1/\epsilon$ and $x=s_n$. Since the summands are
nonnegative, the last term satisfies

$$
(s_{n+1}-s_n)^{1/\epsilon}
\le\sum_{s_j\le s_n}(s_{j+1}-s_j)^{1/\epsilon}\ll_\epsilon s_n.
$$

Thus $s_{n+1}-s_n\ll_\epsilon s_n^\epsilon$. As the author-recorded
[[research/covering_prime_interfaces/density_quantifiers|comparison]]
notes, this argument gives no logarithmic bound.

## Known Results

- [[problems/integer_sequences/E0145/claims/1951_01_01_erdos|Erdős 1951]]
  gives the moment asymptotic for $0\le\alpha\le2$.
- [[problems/integer_sequences/E0145/claims/1973_12_01_hooley|Hooley 1973]]
  extends the range to $0\le\alpha\le3$.
- [[problems/integer_sequences/E0145/claims/1997_01_30_huxley|Huxley 1997]]
  states the range $0\le\alpha<11/3$ in the Cardiff proceedings.
- [[problems/integer_sequences/E0145/claims/1998_01_01_granville|Granville 1998]]
  proves the formula for every $\alpha\ge0$ assuming abc.
- [[problems/integer_sequences/E0145/claims/2023_10_12_chan|Chan 2023]]
  proves the formula for $0\le\alpha<3.75$.
- [[problems/integer_sequences/E0145/claims/2026_12_12_liu|Liu, 12 December 2026]]
  claims joint moments in short intervals and gives a Lean argument
  for existence in the single-gap case.
- [[problems/integer_sequences/E0145/claims/2026_12_13_guillabert|Guillabert, 13 December]]
  claims a summable bound for the weighted gap frequencies in Lean.
- [[problems/integer_sequences/E0145/claims/2026_12_13_dumbjack|The proof posted by dumbjack, 13 December]]
  proves convergence for every $\alpha\ge0$ using the constant form of abc.
- [[problems/integer_sequences/E0145/claims/2026_12_13_an|An, 13 December]]
  claims a uniform tail estimate for every integer moment.
- [[problems/integer_sequences/E0145/claims/2026_12_15_jenw1n|JenW1N, 15 December]]
  is credited by Conjectures.io with a Lean proof for all orders.
- [[problems/integer_sequences/E0145/claims/2026_12_16_alpoge_claude|Alpöge–Anonymous–Claude, 16 December]]
  is the source of a claimed rate uniform in bounded positive orders.
  Sutherland's bridge treats order zero and real cutoffs.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/an_2026_erdos_problem_145_lean_4/_index|an_2026_erdos_problem_145_lean_4]]
- [[../library/integer_sequences/an_2026_erdos_problem_145_lean_4/erdos_145|an_2026_erdos_problem_145_lean_4 / erdos_145]]
- [[../library/integer_sequences/chan_2023_moments_gaps_between_consecutive_square_free/_index|chan_2023_moments_gaps_between_consecutive_square_free]]
- [[../library/integer_sequences/dumbjack_2026_erdos_145_lean/_index|dumbjack_2026_erdos_145_lean]]
- [[../library/integer_sequences/dumbjack_2026_erdos_145_lean/moments_converge|dumbjack_2026_erdos_145_lean / moments_converge]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/_index|erdos_1951_problems_results_elementary_number_theory]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/equation_23|erdos_1951_problems_results_elementary_number_theory / equation_23]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/lemma_2|erdos_1951_problems_results_elementary_number_theory / lemma_2]]
- [[../library/integer_sequences/guillabert_2026_crx_erdos_145/_index|guillabert_2026_crx_erdos_145]]
- [[../library/integer_sequences/guillabert_2026_crx_erdos_145/erdos_145|guillabert_2026_crx_erdos_145 / erdos_145]]
- [[../library/integer_sequences/jenw1n_2026_erdos_145_lean_proof/_index|jenw1n_2026_erdos_145_lean_proof]]
- [[../library/integer_sequences/jenw1n_2026_erdos_145_lean_proof/target|jenw1n_2026_erdos_145_lean_proof / target]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_145|liu_2026_number_theory_notes / erdos_145]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_145_corollary_2|liu_2026_number_theory_notes / erdos_145_corollary_2]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_145_theorem_1|liu_2026_number_theory_notes / erdos_145_theorem_1]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|sutherland_2026_verification_alpoge_anonymous_claude]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145|sutherland_2026_verification_alpoge_anonymous_claude / erdos_145]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate|sutherland_2026_verification_alpoge_anonymous_claude / erdos_145_moment_rate]]

<!-- END problem library links -->
