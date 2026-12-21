---
name: problems/divisors/E0872
title: Problem 872
desc: |
  Asks how long a game can be guaranteed to last in which two players
  alternately add integers from $\{2,\ldots,n\}$ to a shared set with no member
  dividing another, and whether it lasts at least $\epsilon n$ or
  $(1-\epsilon)n/2$ moves.
tags:
- Number theory
- Primitive sets
parts:
- order
- i
- ii
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 872

[[problems/divisors/_index|..]]

[[problems/divisors/E0872/claims/_index|claims/]]: The 5 claim pages of Problem 872, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Consider the two-player game in which players alternately choose
integers from $\{2,3,\ldots,n\}$ to be included in some set $A$ (the same set
for both players) such that no $a\mid b$ for $a\neq b\in A$.

The game ends when no legal move is possible. One player wants the game to last
as long as possible, the other wants the game to end quickly. How long can the
game be guaranteed to last for?

At least $\epsilon n$ moves? (For $\epsilon>0$ and $n$ sufficiently large.) At
least $(1-\epsilon)\frac{n}{2}$ moves?

**Status.** The order of growth remains open. With Prolonger first,
Price claims an upper bound of $(23/48+o(1))n$ moves. Buddhdev,
Takeyama and Wijaya claim $o(n)$ moves, which would answer both
threshold questions in the negative. Buddhdev also claims explicit
sublinear bounds for either starting player.

**Source.** [erdosproblems.com/872](https://www.erdosproblems.com/872), accessed
2026-09-04 and 2026-10-07. Cite as: T. F. Bloom, Erdős Problem #872,
https://www.erdosproblems.com/872.

**References.**

- [BPW16] Biró, Csaba and Horn, Paul and Wildstrom, D. Jacob, An upper bound on
  the extremal version of Hajnal's triangle-free game. Discrete Appl. Math.
  (2016), 20-28.
- [Er92c] Erdős, P., Some of my forgotten problems in number theory.
  Hardy-Ramanujan J. 15 (1992), 34-50; the game is on p. 47. Library home:
  [[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|erdos_1992_my_forgotten_problems_number_theory]].
- [FuSe91] Füredi, Zoltán and Reimer, Dave and Seress, Ákos, Hajnal's
  triangle-free game and extremal graph problems. Congr. Numer. (1991), 123-128.

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/872.lean)
defines $L(n)$ by minimax recursion with Prolonger first. As read on
2026-12-20 it links Pauzner's proof of the negative answer to (ii)
and a proof of the $\pi(n)$ bound for terminal sets. It lists (i) as
open. Leung, Takeyama and Wijaya give Lean arguments for (i).
Buddhdev's December Lean package treats both starting players.

## Current assessment

**The question.** The erdosproblems.com formulation quoted above (page last
edited 24 April 2026) asks for the guaranteed length of the game in which two
players alternately add integers from $\{2,\ldots,n\}$ to a
common set that must stay free of divisibility between its members, one
player prolonging and the other shortening, and poses two thresholds,
$\epsilon n$ and $(1-\epsilon)n/2$. Erdős does not say who moves first, and
the erdosproblems.com remarks note that the answer may depend on it; the forum,
the formal-conjectures file and Buddhdev's July manuscript take Prolonger
to move first. Write $L_P(n)=L(n)$ for this value and $L_S(n)$ when
Shortener starts. The headline question asks for the order of growth.
Parts (i) and (ii) ask for the two displayed linear lower bounds.
The game is a number-theoretic form of Hajnal's triangle-free game.
The erdosproblems.com remarks cite [FuSe91] for its $\gg n\log n$ lower
bound and [BPW16] for the upper bound
$(\tfrac{26}{121}+o(1))n^2$ on the graph game, and call the type a
saturation game. Erdős poses the game in [Er92c, p. 47] as a
number-theoretic form of Hajnal's game and says he thinks the prolonging
player can force $(1-\epsilon)\frac n2$ moves but cannot prove even
$\epsilon n$.

**What erdosproblems.com records.** Every maximal set must contain the primes in
$(n/2,n]$, so $L(n)\gg n/\log n$; a discussion-thread comment sharpens
the argument to $L(n)\ge\pi(n)$ by counting the largest prime powers up to
$n$. For the second threshold the erdosproblems.com remarks credit a Shortener
strategy found by GPT-5.2 Pro at Liam Price's prompting (February 2026,
Prolonger first) with the bound $(\tfrac{23}{48}+o(1))n$; that result is the
pending partial claim
[[problems/divisors/E0872/claims/2026_02_14_price|Price's Shortener
strategy]], and a thread comment of 17 February 2026 lowers its constant
by changing the strategy's auxiliary set, as the claim page records.
Buddhdev's manuscript of April 2026, announced on the thread on 23 April
2026, gives $L(n)<0.19n$ together with the lower bound
$L(n)\ge(\tfrac18-o(1))n\log\log n/\log n$; it has no page of its own:
its author's $o(n)$ claim of 24 July 2026 supersedes its upper bound, which
that claim page discloses, and its lower bound settles neither displayed
question. On 12 July 2026 the author posted a note and a revised manuscript
claiming $L(n)\ge c_\delta n(\log\log n)^2/\log n$ for every fixed
$0<\delta<1/4$, after a $K_5$ computation refuted the hypothesis behind the
April manuscript's conditional bound of that order; the claim is unreviewed
and, being $o(n)$, settles neither displayed question, so it has no page. A
note posted on the thread on 29 April 2026 by Jonas Silva (user jonaslsa),
signed with GPT 5.5 Pro, raises the constant to $\tfrac12$,
$L(n)\ge(\tfrac12-o(1))n\log\log n/\log n$, and a thread post of the
erdosproblems.com curator of the same day presents the argument as a game on the
bipartite graph of primes $p\sim q$ with $pq\in(n/2,n]$; neither settles a
displayed question, so neither has a claim page. A Lean
proof of the $23/48$ bound posted on the thread in May 2026 is recorded on
Price's page.

**Sublinear bounds.** In July 2026
[[problems/divisors/E0872/claims/2026_07_24_buddhdev|Buddhdev]]
claimed $L_P(n)=o(n)$ by comparing play on sets of multiples with
a variant allowing extra opening moves. On 3 December
[[problems/divisors/E0872/claims/2026_12_03_takeyama|Takeyama]]
claimed the same conclusion by nesting sets of multiples in levels.
On 8 December
[[problems/divisors/E0872/claims/2026_12_08_buddhdev|Buddhdev]]
announced quantitative bounds for both starting players. On 13 December
[[problems/divisors/E0872/claims/2026_12_13_wijaya|Wijaya]]
claimed $L_P(n)=o(n)$ by counting divisors that Shortener can play.
Sublinear growth would rule out (i), hence also (ii), since (ii) at
$\epsilon=1/2$ requires at least $n/4$ moves.

**Scope of this assessment.** The comparison on 2026-12-20 covered
the Lean statements and selected deductions, Wijaya's manuscript,
Buddhdev's December reports and the Palomar record. The earlier account
uses the erdosproblems.com remarks and discussion, the proof claims and
the theorem and proof outline of Buddhdev's July manuscript. The Lean
developments and numerical certificates have not been replayed here.

## Known Results

With Prolonger first,
[[problems/divisors/E0872/claims/2026_02_14_price|Price]]
claims $L_P(n)\le(23/48+o(1))n$. The later sublinear claims are
stronger. In particular,
[[../library/divisors/wijaya_2026_sublinear_upper_bound_prolonger_first_primitive_set_saturation_game/main_result|Wijaya's theorem]]
states that for every integer $K\ge2$, eventually $K L_P(n)\le8n$.

For $i=P,S$, Buddhdev's
[[../library/divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/repaired_wave_2|computer-assisted argument]]
claims that eventually

$$
\frac{n}{(\log n)^{0.601696}}<L_i(n)
\ll\frac{n}{(\log n)^{20553/34250}}.
$$

His Lean development states the weaker
[[../library/divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/both_log_bound|upper bound]]
$L_i(n)\ll n/(1+\log n)^{1/5000}$ and
[[../library/divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/growing_rank_lower|lower bounds]]
that would imply $L_i(n)\log n/(n(\log\log n)^k)\to\infty$ for every
fixed natural number $k$.

Buddhdev's
[computations](https://github.com/teorth/erdosproblems/issues/708#issuecomment-7733739289)
of 15 December 2026 report values through $n=200$, including
$L_P(200)=69$ and $L_S(200)=57$.

## Finite reductions and uniformity requirements

Every terminal position has at least $\pi(n)$ elements. For each prime $p\le
n$, let $q_p$ be its largest power at most $n$. If $p<q$, then
$q_pq_q>(n/p)q>n$. Maximality forces some chosen element to be comparable by
divisibility with each $q_p$. No chosen element can serve two distinct primes:
dividing both would make it one; being divisible by both would make it exceed
$n$; and mixed comparisons would make one distinct prime divide a power of the
other. This proves the bound. It is sharp for static terminal positions, since
the primes themselves form a maximal primitive set.

At the other extreme, odd-part doubling chains bound any primitive subset by
$\lceil n/2\rceil$, attained by the upper half. Neither static example supplies
a strategy against an opponent. The proposed upper bounds require
control of successive choices by both players.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/biro_2016_upper_bound_extremal_version_hajnal_s/_index|biro_2016_upper_bound_extremal_version_hajnal_s]]
- [[../library/divisors/biro_2016_upper_bound_extremal_version_hajnal_s/theorem_2|biro_2016_upper_bound_extremal_version_hajnal_s / theorem_2]]
- [[../library/divisors/biro_2016_upper_bound_extremal_version_hajnal_s/theorem_3|biro_2016_upper_bound_extremal_version_hajnal_s / theorem_3]]
- [[../library/divisors/buddhdev_2026_divisor_antichain_game_guaranteed_length/_index|buddhdev_2026_divisor_antichain_game_guaranteed_length]]
- [[../library/divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/_index|buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders]]
- [[../library/divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/repaired_wave_2|buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders / repaired_wave_2]]
- [[../library/divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii/_index|pommeret_pauzner_2026_erdos_problem_872_part_ii]]
- [[../library/divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii/l_upper_bound|pommeret_pauzner_2026_erdos_problem_872_part_ii / l_upper_bound]]
- [[../library/divisors/takeyama_2026_erdos_problem_872_part_i_disproof_lean_4/_index|takeyama_2026_erdos_problem_872_part_i_disproof_lean_4]]
- [[../library/divisors/takeyama_2026_erdos_problem_872_part_i_disproof_lean_4/l_o_n|takeyama_2026_erdos_problem_872_part_i_disproof_lean_4 / l_o_n]]
- [[../library/divisors/wijaya_2026_sublinear_upper_bound_prolonger_first_primitive_set_saturation_game/_index|wijaya_2026_sublinear_upper_bound_prolonger_first_primitive_set_saturation_game]]

<!-- END problem library links -->
