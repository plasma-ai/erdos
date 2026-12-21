---
name: problems/integer_sequences/E0436
title: Problem 436
desc: |
  Asks whether $\Lambda(k,2)$ is finite for all $k$ and $\Lambda(k,3)$ for all
  odd $k$, and how large they are, where $\Lambda(k,m)$ is the limsup over
  primes $p$ of the least start of $m$ consecutive $k$th power residues modulo
  $p$.
tags:
- Number theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 436

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0436/claims/_index|claims/]]: The 4 claim pages of Problem 436, one per claimant's result; the problem's standing derives from them.

***

**Statement.** If $p$ is a prime and $k,m\geq 2$ then let $r(k,m,p)$ be the
minimal $r$ such that $r,r+1,\ldots,r+m-1$ are all $k$th power residues modulo
$p$. Let

$$
\Lambda(k,m)=\limsup_{p\to \infty} r(k,m,p).
$$

Is it true that $\Lambda(k,2)$ is finite for all $k$? Is $\Lambda(k,3)$ finite
for all odd $k$? How large are they?

**Formulation.** The third question, how large $\Lambda(k,2)$ and
$\Lambda(k,3)$ are, is read as the erdosproblems.com commentary reads it: it
asks how $\Lambda(k,2)$ and, for odd $k$, $\Lambda(k,3)$ grow as functions of
$k$. A single exact value fixes no growth and settles no instance of it.

**Status.** Open, the erdosproblems.com label (OPEN; page last edited 25 October
2025). The erdosproblems.com commentary credits Hildebrand (Michigan Math. J. 38
(1991)) with a yes to the first question: $\Lambda(k,2)$ is finite for every
$k$. It credits Lehmer, Lehmer, Mills and Selfridge (Math. Comp. 16 (1962)) with
$\Lambda(3,3)=23532$. It names two questions as remaining: whether
$\Lambda(k,3)$ is finite for every odd $k\geq5$, and how $\Lambda(k,2)$ and
$\Lambda(k,3)$ grow with $k$. Claim pages:
[[problems/integer_sequences/E0436/claims/1991_01_01_hildebrand|Hildebrand 1991]]
(accepted, partial: the first question),
[[problems/integer_sequences/E0436/claims/1962_01_01_lehmer_lehmer_mills_selfridge|Lehmer, Lehmer, Mills and Selfridge 1962]]
(accepted, partial: the case $k=3$ of the second question),
[[problems/integer_sequences/E0436/claims/2026_10_19_plasma_ai|Plasma AI 2026]]
(pending, conditional: a yes to the second question for every odd $k$, assuming
the three-function case of the logarithmically averaged Elliott conjecture,
which is open) and
[[problems/integer_sequences/E0436/claims/2026_12_16_lavi|Lavi 2026]]
(claimed, partial: the case $k=5$ of the second question, in an unrefereed
preprint that gives no explicit bound).

**Source.** [erdosproblems.com/436](https://www.erdosproblems.com/436), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #436,
https://www.erdosproblems.com/436.

**References.**

- [BLL64] Brillhart, John and Lehmer, D. H. and Lehmer, Emma, Bounds for pairs
  of consecutive seventh and higher power residues. Math. Comp. (1964), 397-407.
- [BiMi63] Bierstedt, R. G. and Mills, W. H., On the bound for a pair of
  consecutive quartic residues of a prime. Proc. Amer. Math. Soc. (1963),
  628-632.
- [Du65] Dunton, M., Bounds for pairs of cubic residues. Proc. Amer. Math. Soc.
  (1965), 330-332.
- [Gr64g] Graham, R. L., On quadruples of consecutive $k$th power residues.
  Proc. Amer. Math. Soc. (1964), 196-197.
- [Hi91] Hildebrand, Adolf, On consecutive $k$th power residues. II. Michigan
  Math. J. (1991), 241-253.
- [LLM63] Lehmer, D. H. and Lehmer, Emma and Mills, W. H., Pairs of consecutive
  power residues. Canadian J. Math. (1963), 172-177.
- [LLMS62] Lehmer, D. H. and Lehmer, E. and Mills, W. H. and Selfridge, J. L.,
  Machine proof of a theorem on cubic residues. Math. Comp. (1962), 407-415.
- [La26] Lavi, Yair, Three consecutive fifth-power residues and the density of
  multiplicative triples. Zenodo, DOI 10.5281/zenodo.25309371, version 1
  (17 December 2026), 25 pp.; Theorem 1.1 and Corollary 1.2, p. 2. A preprint,
  not peer reviewed, whose proofs, it says, were developed by OpenAI's GPT and
  Anthropic's Claude Fable models under the author's guidance (p. 23). Library
  home:
  [[../library/integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/_index|lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples]].
- [LeLe62] Lehmer, D. H. and Lehmer, Emma, On runs of residues. Proc. Amer.
  Math. Soc. (1962), 102-106.

**Formalization.** None recorded.

## Current assessment

The first question is answered yes. Hildebrand's Theorem 1 gives, for every
$k$, a constant $c_0(k)$ such that every sufficiently large prime $p$ has a
pair $r,r+1$ of consecutive $k$th power residues with $1\le r\le c_0(k)$, so
$\Lambda(k,2)\le c_0(k)<\infty$; the paper gives no explicit bound for
$c_0(k)$. The exact values $\Lambda(2,2)=9$ (Lehmer and Lehmer 1962),
$\Lambda(3,2)=77$ (Dunton 1965), $\Lambda(4,2)=1224$ (Bierstedt and Mills
1963), $\Lambda(5,2)=7888$ and $\Lambda(6,2)=202124$ (Lehmer, Lehmer and
Mills 1963) and $\Lambda(7,2)=1649375$ (Brillhart, Lehmer and Lehmer 1964) are
cases of the first question, which Hildebrand's accepted claim covers. Single
values fix no growth in $k$, so they have no claim pages.

The second question is open: no refereed result recorded here decides it for
any odd $k\geq5$, and a preprint claims the case $k=5$. The case $k=3$ is
settled by Theorem 1 of Lehmer, Lehmer, Mills and Selfridge: exactly thirteen
primes have no three consecutive cubic residues, every other prime has such a
run starting at or before $23532$, and infinitely many primes have no earlier
run, so $\Lambda(3,3)=23532$. For $k=5$, Lavi's unrefereed preprint of
December 2026 claims that $\Lambda(5,3)$ is finite
([[../library/integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/corollary_1_2|Corollary 1.2]];
[[problems/integer_sequences/E0436/claims/2026_12_16_lavi|its claim page]]),
from a theorem that the triples of ones of every completely multiplicative
function into the fifth roots of unity have positive lower natural density. If
right, it settles the case $k=5$ without an explicit upper bound for
$\Lambda(5,3)$, and it leaves every odd $k\geq7$ open. No value, and no other
unconditional finiteness result, for an odd $k\geq5$ is recorded. Lehmer and
Lehmer's $\Lambda(k,3)=\infty$ for even $k$ and $\Lambda(k,4)=\infty$ for
$k\le1048909$, and Graham's $\Lambda(k,l)=\infty$ for all $l\ge4$, concern
cases the questions do not ask about (even $k$, runs of four or more), so they
have no claim pages.

The third question, the growth of $\Lambda(k,2)$ and of $\Lambda(k,3)$ for odd
$k$ in the reading of the Formulation, is open. Both accepted claims are
refereed journal publications.
Bloom's catalog labeled the problem OPEN, so its commentary is not acceptance of
the problem, and while Hildebrand's claim answers the first question, only the
case $k=3$ of the second is settled and the third is open, so the derived
standing is open. The community database lists the problem as unformalized as
of its last update. The paragraph below records two outside numerical
lower-bound claims, which do not change these answers.

An [Erdős Problem a Day report](https://www.erdosproblemaday.com/report/436)
dated 2026-07-28 claims $\Lambda(5,3)\ge37{,}329{,}226$, with the same
lower bound for odd multiples of five. It sums prime-exponent labels
modulo five, assigning label zero to $2,5,7$ and one to every other
prime; the report says its first zero triple starts at that number. The transfer uses Mills's
1963 preassigned-character Theorem 3. The report's construction and
argument were read on 2026-10-16, but its exhaustive code was not replayed
and the cited theorem was not checked. No independent acceptance is
recorded. This numerical lower bound decides neither finiteness nor
growth in $k$, and is not used as a premise here. Lavi's preprint (p. 4) cites
a larger computational lower bound, $\Lambda(5,3)\ge3{,}669{,}607{,}237$, from
a Zenodo deposit of E. Sufiyanov
([doi:10.5281/zenodo.25032557](https://doi.org/10.5281/zenodo.25032557)); the
deposit was not read here and the bound was not checked.

Plasma AI's author-recorded
[[research/leads/odd_multiplicative_triples/_index|odd-order triple lead]]
proves that, for odd $k$, $\Lambda(k,3)$ is finite exactly when every
completely multiplicative function from the positive integers into the $k$th
roots of unity takes the value $1$ at three consecutive integers, and that
every such function which weakly pretends to a Dirichlet character does so.
It reduces the remaining non-pretentious case to an open zero-sum correlation
statement. An alternative route would cover every odd $k$ under a precise
spectral hypothesis for a quotient of the function by its bounded-distance
core; that hypothesis is unproved. The lead is unreviewed and does not change
the status of the second question. For $k=5$, Lavi's preprint claims the whole
case, with neither the correlation statement nor the spectral hypothesis. It
gives its own argument for the case of finite distance from a character and
names this lead and E. Sufiyanov as earlier sources for that case;
[[problems/integer_sequences/E0436/claims/2026_12_16_lavi|its claim page]]
gives its credits in detail, among them those to notes in C. Davis's
collection.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/dietzel_2019_theorem_hildebrand/_index|dietzel_2019_theorem_hildebrand]]
- [[../library/integer_sequences/hildebrand_1991_consecutive_kth_power_residues_ii/_index|hildebrand_1991_consecutive_kth_power_residues_ii]]
- [[../library/integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/_index|lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples]]
- [[../library/integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/corollary_1_2|lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples / corollary_1_2]]
- [[../library/integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/proposition_2_2|lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples / proposition_2_2]]
- [[../library/integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1|lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples / theorem_1_1]]
- [[../library/integer_sequences/lehmer_1963_pairs_consecutive_power_residues/_index|lehmer_1963_pairs_consecutive_power_residues]]
- [[../library/integer_sequences/lehmer_1963_pairs_consecutive_power_residues/display_5|lehmer_1963_pairs_consecutive_power_residues / display_5]]
- [[../library/integer_sequences/lehmer_1963_pairs_consecutive_power_residues/display_6|lehmer_1963_pairs_consecutive_power_residues / display_6]]

<!-- END problem library links -->
