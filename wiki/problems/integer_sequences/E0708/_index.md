---
name: problems/integer_sequences/E0708
title: Problem 708
desc: |
  Asks for bounds on the fewest integers from a run of $\max(A)$ consecutive
  integers whose product is divisible by $\prod_{a\in A}a$, for any set $A$ of
  $n$ integers. Ali Romman and others claim the uniform upper bound $2n$ in
  the at-most formulation.
tags:
- Number theory
parts:
- asymptotic
- uniform
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 708

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0708/claims/_index|claims/]]: The 7 claim pages of Problem 708, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $g(n)$ be minimal such that for any $A\subseteq
[2,\infty)\cap \mathbb{N}$ with $\lvert A\rvert =n$ and any set $I$ of $\max(A)$
consecutive integers there exists some $B\subseteq I$ with $\lvert B\rvert=g(n)$
such that

$$
\prod_{a\in A} a \mid \prod_{b\in B}b.
$$

Is it true that

$$
g(n) \leq (2+o(1))n?
$$

Or perhaps even $g(n)\leq 2n$?

**Statement (modified).** Let $g(n)$ be minimal such that for any
$A\subseteq [2,\infty)\cap \mathbb{N}$ with $\lvert A\rvert =n$ and any set $I$
of $\max(A)$ consecutive integers there exists some $B\subseteq I$ with
$\lvert B\rvert\le g(n)$ such that

$$
\prod_{a\in A} a \mid \prod_{b\in B}b.
$$

Is it true that

$$
g(n) \leq (2+o(1))n?
$$

Or perhaps even $g(n)\leq 2n$?

**Notes.** Read as printed, the condition $\lvert B\rvert=g(n)$ asks for a
subset of exactly $g(n)$ elements in every instance, and then no $g(n)$ exists
once $n$ is large: for $A=\{2,\ldots,n+1\}$ and $I=\{1,\ldots,n+1\}$ the
interval has only $n+1$ elements, which caps $g(n)$ at $n+1$, while the 1959
lower bound gives instances that need more than $(2-\varepsilon)n$ selected
elements, so neither displayed bound holds as worded (Progress). The change
replaces $\lvert B\rvert=g(n)$ by $\lvert B\rvert\le g(n)$; nothing else
changes. The evidence is the convention the sources assume:
[[../library/integer_sequences/erdos_1959_megjegyzesek_egy_versenyfeladathoz_remarks_problem_bemerkungen/_index|Erdős and Surányi (1959)]],
section 1, p.39, fixes the interval at the largest given integer and asks how
many of its integers must be selected, and section 9, p.44, and the summaries,
pp.47-48, bound that selected count from below by $(2-\varepsilon)n$;
[[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|Erdős (1992)]],
p.34, uses the same loose exact-number wording for the least number of integers
one can find, and its equation (1) is the same lower bound on that count. Lech
Mazur posted the exact-size failure in
[comment 6301](https://www.erdosproblems.com/forum/thread/708#post-6301), 6 May
2026, attributing the observation to GPT-5.5 Pro. The page's standing judges the
modified Statement.

**Status.** Ali Romman claims that $g(n)\le2n$ for every $n\ge1$, which
would answer both questions of the modified Statement yes. Denis Paliy
claims $g(n)\le2n-1$ and a saving of order $\sqrt n$. John Tripodo,
Rian-T and Maxwell Flanagan also claim the uniform bound. Flanagan further
claims an exact formula for all sufficiently large $n$.

**Source.** [erdosproblems.com/708](https://www.erdosproblems.com/708), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #708,
https://www.erdosproblems.com/708.

**References.**

- [Er92c] Erdős, P., Some of my forgotten problems in number theory.
  Hardy-Ramanujan J. 15 (1992), 34--50.
- [Er92e] Erdős, P., Some unsolved problems in geometry, number theory and
  combinatorics. Eureka 52 (1992), 44--48; one of erdosproblems.com's three
  source keys for the problem. Not held.
- [ErSu59] Erdős, P. and Surányi, J., Megjegyzések egy versenyfeladathoz.
  Mat. Lapok 10 (1959), 39--48 (Hungarian, with Russian and German
  summaries).

**Formalization.** Two drafts of formal-conjectures,
[pull request 8104](https://github.com/google-deepmind/formal-conjectures/pull/8104)
and
[pull request 4388](https://github.com/google-deepmind/formal-conjectures/pull/4388),
use the at-most convention. Tripodo's Lean development includes both
formulations. Romman, Paliy, Tripodo, Rian-T and Flanagan give Lean
developments of the uniform bound. The account begcdn gives one for the
asymptotic question. Haoyu Chen reports formalizing his $12n$ bound.

## Current assessment

With the printed exact-size requirement there is no common budget for
large $n$ (Notes). In the at-most formulation Erdős and Surányi's examples
require more than $(2-\varepsilon)n$ selections for every fixed
$\varepsilon>0$ and all sufficiently large $n$. The claimed uniform upper
bound would therefore give $g(n)/n\to2$. The finer question is the size
of $2n-g(n)$.

The
[[research/arithmetic_construction_interfaces/multiplicative_selection|sign and residue reductions]]
show that positive intervals suffice. Reflect entirely negative intervals
and select $\{0\}$ if zero occurs. For each fixed $A$ it suffices to test
starts modulo $\prod A$. This leaves the size of $A$ unbounded. Romman's
and Tripodo's signed theorems apply directly to all integer shifts.

The sources include the two historical papers, the erdosproblems.com
discussion read on 6 September and proof claims read on 6 October 2026,
and the Lean sources, preprints, Palomar record and Erdős Problem a Day
review read on 20 December 2026. The recent statements and proof outlines
were read without independent proof verification or Lean replay here.

## Progress

For each integer $n\geq1$, the at-most convention lets $g_{\leq}(n)$ denote
the least integer $k$, if one exists, such that every $n$-element set
$A\subseteq[2,\infty)\cap\mathbb N$ and every set $I$ of $\max(A)$ consecutive
integers admit a subset $B\subseteq I$ with

$$
\lvert B\rvert\leq k,
\qquad
\prod_{a\in A}a\mid\prod_{b\in B}b.
$$

This explicitly normalizes the selected cardinality while retaining the
displayed interval domain; it is the $g(n)$ of the modified Statement. It is an
interpretation of the selection question in Erdős and Surányi (1959), section 1,
Theorem II, section 9 and the summaries; neither source prints this exact modern
quantifier formula as an erratum. No general finite bound for this normalized
quantity is proved here.

The exact-size obstruction was recorded by Lech Mazur in
[comment 6301](https://www.erdosproblems.com/forum/thread/708#post-6301),
6 May 2026; the post attributes the wording observation to GPT-5.5 Pro. For
$A=\{2,3,\ldots,n+1\}$ and $I=\{1,2,\ldots,n+1\}$, the reservoir has only
$\max(A)=n+1$ elements. Requiring a subset of exactly $g(n)$ elements in every
instance forces $g(n)\leq n+1$. The source-reported worst-case requirement of
more than $(2-\varepsilon)n$ selections (Erdős and Surányi, 1959, section 9,
p.44, and summaries, pp.47-48) exceeds $n+1$ for each fixed
$0<\varepsilon<1$ and sufficiently large $n$. A common exact cardinality
therefore cannot represent that worst-case selection bound; padding a smaller
witness does not help when the reservoir itself is too small. This is a
formulation-consistency argument using the reported lower bound, whose proof
has not been independently reconstructed here.

## Known Results

### Upper bounds in the at-most convention

[[problems/integer_sequences/E0708/claims/2026_09_05_chen|Haoyu Chen]]
claims $g(n)\le12n$ and the sharper bound $2n$ for sets with
$\max A\ge8n^3$.

[[problems/integer_sequences/E0708/claims/2026_11_27_romman|Ali Romman]]
claims the asymptotic bound in a posting of 27 November 2026 and the
uniform bound in a revision of 28 November. His uniform argument matches
inputs to positions in the interval and uses a weighted comparison to
bound the cost of rounding a fractional selection.

[[problems/integer_sequences/E0708/claims/2026_11_29_begcdn|The account begcdn]]
claims the asymptotic bound by treating dense and sparse sets separately.
Sanjay Keerthan gives
[[../library/integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_explicit_rate|an explicit rate]]
for this argument. His
[[../library/integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_rate8|sharper estimate]]
states $g(n)\le2n+2^{19}n/\sqrt{\log^{(8)}n}$ for
$n\ge\exp^{(8)}(2^{38})$, where the superscripts denote iteration.

[[problems/integer_sequences/E0708/claims/2026_12_11_paliy|Denis Paliy]]
claims that at most $2n-1$ selections suffice for every positive $n$ and
that $2n-g(n)=\Theta(\sqrt n)$. On 12 December
[[problems/integer_sequences/E0708/claims/2026_12_12_tripodo|John Tripodo]],
[[problems/integer_sequences/E0708/claims/2026_12_12_rian_t|Rian-T]] and
[[problems/integer_sequences/E0708/claims/2026_12_12_flanagan|Maxwell Flanagan]]
each claimed $2n$ for all $n$. Flanagan further claims that
$(2n-g(n))/\sqrt n\to\sqrt6$ and, more precisely, that for all sufficiently
large $n$,

$$
g(n)=2n+1-\min\{w\in\mathbb N:w(w+1)\ge6n\}.
$$

### Source formulations and locators

[[../library/integer_sequences/erdos_1959_megjegyzesek_egy_versenyfeladathoz_remarks_problem_bemerkungen/_index|Erdős and Surányi (1959)]]
asks in section 1, p.39, how many integers must be selected from an interval
with as many consecutive integers as the largest given input. The summaries
on pp.47-48 write the inputs as $0<a_1<\cdots<a_n$ and ask for a selected
product divisible by $a_1\cdots a_n$ from $a_n$ consecutive integers.
The reservoir size is fixed; the selected count is the variable.
Section 6, Theorem II, p.42, shows that four selections always suffice for
three given integers: there is a suitable subset of size at most four.
Section 9, p.44, and the summaries on pp.47-48
report that, for every $\varepsilon>0$ and sufficiently large $n$, instances
can require more than $(2-\varepsilon)n$ selected elements. This is a lower
bound on the required selection count, not on the length of the interval.

[[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|Erdős (1992)]]
uses intervals $x+1,\ldots,x+a_n$ with $x\geq0$ in the definition on
p.34. It says that one can find $g(n)$ integers, retaining the loose
exact-number wording. The introductory prose reports $g(3)=4$; equation (1)
is instead the lower bound $g(n)>(2-\varepsilon)n$ for every fixed
$\varepsilon>0$ and all $n>n_0(\varepsilon)$. The paragraph beginning
"Now we asked" on p.35 asks whether, for every $\varepsilon>0$,

$$
g(n)<(2+\varepsilon)n\qquad(n>n_0(\varepsilon)),
$$

or even $g(n)\leq2n$. Reference [1] on p.49 identifies the 1959 paper.
These are source statements, not new bounds proved in this account.

The 1992 domain consists of positive intervals, whereas the displayed
erdosproblems.com statement and the 1959 summaries allow arbitrary consecutive
integers. The sign reduction linked under Current assessment proves equivalence
of those domains for the at-most formulation. It transfers a bound with all its
original hypotheses and standing; it does not verify the external proof.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/_index|begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function]]
- [[../library/integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/main|begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function / main]]
- [[../library/integer_sequences/erdos_1959_megjegyzesek_egy_versenyfeladathoz_remarks_problem_bemerkungen/_index|erdos_1959_megjegyzesek_egy_versenyfeladathoz_remarks_problem_bemerkungen]]
- [[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|erdos_1992_my_forgotten_problems_number_theory]]
- [[../library/integer_sequences/flanagan_2026_proposed_proof_erdos_708/_index|flanagan_2026_proposed_proof_erdos_708]]
- [[../library/integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708|flanagan_2026_proposed_proof_erdos_708 / erdos708]]
- [[../library/integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708_sharp|flanagan_2026_proposed_proof_erdos_708 / erdos708_sharp]]
- [[../library/integer_sequences/flanagan_2026_proposed_proof_erdos_708/eventual_exact|flanagan_2026_proposed_proof_erdos_708 / eventual_exact]]
- [[../library/integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/_index|keerthan_2026_blueprint_explicit_rates_erdos_708]]
- [[../library/integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_explicit_rate|keerthan_2026_blueprint_explicit_rates_erdos_708 / erdos_708_explicit_rate]]
- [[../library/integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_rate8|keerthan_2026_blueprint_explicit_rates_erdos_708 / erdos_708_rate8]]
- [[../library/integer_sequences/paliy_2026_erdos_problem_708/_index|paliy_2026_erdos_problem_708]]
- [[../library/integer_sequences/paliy_2026_erdos_problem_708/strict_cover_signed|paliy_2026_erdos_problem_708 / strict_cover_signed]]
- [[../library/integer_sequences/paliy_2026_erdos_problem_708/unrestricted|paliy_2026_erdos_problem_708 / unrestricted]]
- [[../library/integer_sequences/rian_t_2026_erdos_708/_index|rian_t_2026_erdos_708]]
- [[../library/integer_sequences/rian_t_2026_erdos_708/erdos708_int|rian_t_2026_erdos_708 / erdos708_int]]
- [[../library/integer_sequences/romman_2026_proof_erdos_problem_708/_index|romman_2026_proof_erdos_problem_708]]
- [[../library/integer_sequences/romman_2026_proof_erdos_problem_708/pointwise_resolution|romman_2026_proof_erdos_problem_708 / pointwise_resolution]]
- [[../library/integer_sequences/romman_2026_proof_erdos_problem_708/resolution|romman_2026_proof_erdos_problem_708 / resolution]]
- [[../library/integer_sequences/tripodo_2026_two_sites_per_input/_index|tripodo_2026_two_sites_per_input]]
- [[../library/integer_sequences/tripodo_2026_two_sites_per_input/cover|tripodo_2026_two_sites_per_input / cover]]
- [[../library/integer_sequences/tripodo_2026_two_sites_per_input/signed|tripodo_2026_two_sites_per_input / signed]]
- [[../library/integer_sequences/tripodo_2026_two_sites_per_input/theorem_1|tripodo_2026_two_sites_per_input / theorem_1]]

<!-- END problem library links -->
