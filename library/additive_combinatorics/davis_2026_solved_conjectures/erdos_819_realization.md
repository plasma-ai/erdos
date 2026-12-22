---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization
title: Davis's construction for finite probability vectors
desc: |
  Every fixed probability vector gives a family of quasi-Sidon sets
  at all large interval lengths. The size coefficient depends on the
  peak of the discrete convolution.
created: 2026-12-22T04:51:02Z
updated: 2026-12-22T04:51:02Z
---

***

**Source.** Cinna Davis,
[Sharp asymptotics for the Erdős–Freud sumset problems](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp),
11 December 2026, `README.md`, “Where the lower bound comes from”,
and the three accompanying files. The
[[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/_index|reading record]]
identifies the copies of the four files in the
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]].

**Statement.** Fix $L\ge1$ and nonnegative real numbers
$w_0,\ldots,w_{L-1}$ summing to one. Extend $w$ by zero on the
remaining integers. Put $\lambda=\max_k\sum_i w_iw_{k-i}$.
There are sets $A_N\subseteq\{1,\ldots,N\}$ through all sufficiently
large $N$ with

$$
\frac{|A_N|}{\sqrt N}\longrightarrow\sqrt{\frac{2}{L\lambda}},
\qquad
\frac{2|A_N+A_N|}{|A_N|^2}\longrightarrow1.
$$

The threshold for a given accuracy can depend on the vector.

**Proof outline.** In `sparse.md`, for fixed $t\ge4$, Davis builds
$t$ labelled sets in a cyclic group of order $Q$, each of size
$n\sim\sqrt Q$ with $n^2\le Q$. For distinct labels all but $o(Q)$
input pairs have a unique sum in that product. For any two labels,
even equal ones, the difference set has size $o(\varphi(Q))$.
Mixed-radix digits and prime coordinates allow recovery of the
summands outside the small exceptional set. For differences a
symmetry at positions assigned to the two labels reduces the number
of possible values.

The primes come from a subinterval of length $u^5$ in $[u^8,2u^8)$.
With $H=u^8$, the bound $\pi(2H)-\pi(H)\gg H/\log H$ suffices
by averaging over $u^3$ subintervals. It follows from Johnston
and Yang's
[[primes/johnston_yang_2022_some_explicit_estimates_error_term_prime_number_theorem/corollary_1_3|Corollary 1.3, (1.6)]]
and independently from the central binomial estimate in the review.

In `packing.md` a common random dilation and independent translations
place the labels in cells of length $Q$ chosen with law $w$. Keep
edges between different labels with uniquely represented sums.
Conditional on the dilation, the probability of an exact integer
sum for a fixed pair is at most $\lambda/Q$. Controlling the
variance bounds the cost of capping the multiplicity at
$g=\lceil\binom t2\lambda\rceil$. Sparse differences control the
cost of removing conflicts within intervals of $B$ consecutive sums.

The surviving edges in each interval form a matching and avoid its
last position. The only interval incident to both ends of an edge
is its own. In `lifting.md` each vertex at mark $h$ gives
$F\sim\sqrt{P/g}$ formal points in $[Ph,P(h+1))$. Two residues
per interval identify the representation and resolve a carry.
The remaining linear data recover the inputs. For fixed graph
data all $|E|F^2$ edge sums are distinct and successive available
scales $P$ have ratio tending to one.

In “Lifting and counting” in `packing.md`, translation by one gives
an actual set $A\subseteq[1,LQP]$. Put $m=tnF$. Then

$$
|E|F^2\le |A+A|\le\binom{|A|+1}2\le\binom{m+1}2.
$$

Choose $t,B$ large, then $Q$ large, so $2|E|/(tn)^2$ approaches
one. Thus $|A|/m$ approaches one even if formal points coincide.
For each fixed graph the largest available $P$ with $LQP\le N$
gives $LQP/N\to1$. Increasing the length thresholds as the error
decreases gives both limits since $g/t^2\to\lambda/2$.

**Bears on.** The
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_819|cutoff formula]]
for [[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]]
uses $L=1$. The
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_840|sharp coefficient]]
for [[../wiki/problems/additive_bases/E0840/_index|Problem 840]]
uses a sequence of finite vectors.

**Read status.** Proof verified for all fixed finite probability
vectors in “Shared realization” in the
[[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/review|review]]
and [[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026. The review checked the printed prime estimate
at statement and application depth. Its own weaker lower bound
is sufficient.
