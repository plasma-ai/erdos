---
name: problems/integer_sequences/E0635
title: Problem 635
desc: |
  Asks how large a set $A\subseteq\{1,\ldots,N\}$ can be if $b-a\nmid b$ for all
  $a,b\in A$ with $b-a\ge t$.
tags:
- Number theory
parts:
- maximum_size
- half_bound
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-25T11:43:50Z
---

# Problem 635

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0635/claims/_index|claims/]]: The 2 claim pages of Problem 635, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $t\geq 1$ and $A\subseteq \{1,\ldots,N\}$ be such that
whenever $a,b\in A$ with $b-a\geq t$ we have $b-a\nmid b$. How large can $\lvert
A\rvert$ be? Is it true that

$$
\lvert A\rvert \leq \left(\frac{1}{2}+o_t(1)\right)N?
$$

**Status.** The erdosproblems.com label was OPEN. Its commentary records that
ChatGPT-5.2, prompted by Leeham, answered the second question yes, and that a
positive answer also follows from an inequality of Elliott [El79]. The first
question is open. The pending claims, both on the second question, are
[[problems/integer_sequences/E0635/claims/2026_01_30_leeham|Leeham 2026]] and
[[problems/integer_sequences/E0635/claims/2026_08_17_zheng_zhang_avigad_tetali_welleck|Zheng et al. 2026]].

**Source.** [erdosproblems.com/635](https://www.erdosproblems.com/635), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #635,
https://www.erdosproblems.com/635.

**References.**

- [El79] Elliott, P. D. T. A., Probabilistic number theory. I. (1979),
  xxii+359+xxxiii pp. (2 plates).

**Formalization.** None recorded by erdosproblems.com, and the
formal-conjectures repository has no statement file for the problem. The Lean
file that accompanies Leeham's claim is linked from its claim page and described
under Current assessment. Qin Zhao's Lean development of Theorem C.4.1 of
arXiv:2608.16977 is linked from
[[problems/integer_sequences/E0635/claims/2026_08_17_zheng_zhang_avigad_tetali_welleck|that theorem's claim page]].
This corpus has not built or audited either.

## Current assessment

The erdosproblems.com formulation (accessed 2026-09-04) asks two things: how
large a set $A\subseteq\{1,\ldots,N\}$ can be when no difference $b-a\ge t$ of
two of its elements divides the larger element $b$, and whether
$\lvert A\rvert\le(1/2+o_t(1))N$. The problem page lists these as its two parts,
the maximum size and the half-density bound. The erdosproblems.com commentary,
which attributes the problem to a letter from Erdős to Ruzsa of around 1980,
records Erdős's observations that for $t=1$ the maximum is exactly
$\lfloor(N+1)/2\rfloor$, attained by the odd numbers, and that for $t=2$ the odd
numbers together with the powers $2^k$ with $k$ odd give a set of size at least
$N/2+c\log N$ for some $c>0$. The second question has a pending partial claim: a
proof posted in the erdosproblems.com discussion thread on 30 January 2026 by
the forum account Leeham, produced by GPT-5.2 Pro and formalized in Lean by
Aristotle, with a human-readable write-up
([[problems/integer_sequences/E0635/claims/2026_01_30_leeham|claim page]]). The
erdosproblems.com commentary credits that resolution to ChatGPT-5.2, prompted by
Leeham, and records Tao's observation that a positive answer also follows from
an inequality of Elliott [El79], Lemma 4.7 of that book; the label was OPEN, so
the credit is no acceptance under the corpus's rule, and the claim is `claimed`.
A second pending proof of the second question is Theorem C.4.1 of the arXiv
preprint 2608.16977 (17 August 2026) by Zeyu Zheng, Shengtong Zhang, Jeremy
Avigad, Prasad Tetali and Sean Welleck, a result of their AI pipeline that they
reviewed, with the explicit bound $N/2+3N/\sqrt{\log\log N}$; the paper calls
the result already known and gives Liam Price's (Leeham's) answer priority
([[problems/integer_sequences/E0635/claims/2026_08_17_zheng_zhang_avigad_tetali_welleck|claim page]]).
The first question is open: the known bounds leave a gap between $N/2+c\log N$
and $(1/2+o_t(1))N$, and Tao remarked in the thread that Elliott-type methods
give an $o_t(1)$ term of about $1/\log\log N$ where an accuracy near $\log N/N$
is probably what Erdős sought. The standing derived from the claim pages is open
with claim none, since both claims are pending, and even if accepted they would
settle only the second of the two parts. The community database
(teorth/erdosproblems) lists the problem as open and records no formalized
statement. The erdosproblems.com proof-claim tab lists no claims.

Search scope: the erdosproblems.com problem page (last edited 1 February 2026)
and discussion thread (six comments on 2026-10-07; no proof claims), the
community database, the formal-conjectures repository and the reference listed
above. On that date none of them held another claim on the problem. The arXiv
preprint 2608.16977 and Qin Zhao's Lean development of its Theorem C.4.1 were
read outside that search.


The [[research/divisible_difference_prime_averages|finite-prime reconstruction]]
gives a complete author-recorded proof of the known half-density subanswer.
For any fixed finite set of primes above $t$, admissibility bounds the
weighted count of their divisibilities by half its ambient mean plus a
bounded endpoint term. The exact variance over their common period controls
the discrepancy for every $A$.
First letting $N$ grow with those primes fixed, then increasing their
reciprocal sum, gives $F_t(N)/N\to1/2$. This reconstruction by Plasma AI
does not verify the external manuscript or formalization, determine the
exact maximum or its sharper error, or supply independent acceptance.
