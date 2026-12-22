---
name: problems/unit_fractions/E0301/claims/2026_07_30_della_pietra
title: "Della Pietra: unit-fraction-free sets of density above one half"
desc: |
  Della Pietra constructs sets of size at least
  $(1/2+\varepsilon)N$ for some absolute $\varepsilon>0$ and all
  sufficiently large $N$, avoiding relations of every length.
authors:
- Donald Della Pietra
status: accepted
claim: disproved
scope: partial
settles: [one_half]
evidence:
- reviewed
published: 2026-07-30
submitted: 2026-07-30
links:
- url: https://github.com/donalddellapietra/erdos-301-proof/blob/789c6f045dbc81da3811031247d186a7128dafce/erdos-301-positive-density-della-pietra.pdf
  kind: preprint
  date: 2026-07-30
- url: https://github.com/donalddellapietra/erdos-301-proof/tree/789c6f045dbc81da3811031247d186a7128dafce/lean
  kind: formalization
  date: 2026-07-30
- url: https://www.erdosproblems.com/forum/thread/301/proof-claims#proof-claim-169
  kind: discussion
  date: 2026-07-30
created: 2026-10-07T07:12:56Z
updated: 2026-12-22T05:01:40Z
---

***

**Claim.** Let $f(N)$ be the extremal function of
[[problems/unit_fractions/E0301/_index|Problem 301]].
For an absolute $\varepsilon>0$ and every sufficiently large
integer $N$, Donald Della Pietra constructs a subset of $[1,N]$
of size at least $(1/2+\varepsilon)N$ with no relation

$$
\frac1a=\sum_{i=1}^k\frac1{b_i}
$$

for any $k\ge2$ and pairwise distinct $a,b_1,\ldots,b_k$ in the
set. This is Theorem 1.1 of his draft of 30 July 2026.

**Submission note.** Posted to erdosproblems.com as a proof claim by Donald
Della Pietra (account dondellapietra) on 30 July 2026, giving "GPT 5.6 Sol" as
the AI used:

> There is an absolute $\varepsilon>0$ with $f(N)\geq(1/2+\varepsilon)N$ for all
> large $N$, where $f(N)$ is the largest $A\subseteq{1,\ldots,N}$ with no
> $1/a=1/b_1+\cdots+1/b_k$ for distinct $a,b_1,\ldots,b_k\in A$ and any
> $k\geq2$; this disproves the Erdős–Graham guess $f(N)=(1/2+o(1))N$. Since
> $ak<N$, a set supported in $(N/3,N]$ admits only $k=2$ relations, and making
> the elements added in $(N/3,N/2)$ $L$-rough (hence odd) forces both endpoints
> even, giving coordinates $a=trs$, $b=tr(r+s)$, $c=ts(r+s)$. Imposing centered
> prime-factor regularity, a one-variable mean-value estimate together with a
> three-linear-form theorem bounds the conflicting heads well below the added
> source $\asymp N\rho_L$, $\rho_L=\prod_{p<L}(1-1/p)$, so deleting them leaves
> $|A|\geq N/2+N\rho_L/24$. Notes: The formalization has no project-local
> axioms; it does not formalize Tenenbaum III.3.5 or de la Bretèche–Tenenbaum
> Thm 3.1 as stated, but proves explicit surrogates sufficient here, so the Lean
> and the paper are independent routes to the same theorem. The pinned Mathlib
> is an unmerged Mertens fork branch. Developed using GPT 5.6 Sol.

**Covers.** The bound gives $\liminf f(N)/N>1/2$, disproving
$f(N)=(1/2+o(1))N$. The construction beats the size of
$(N/2,N]\cap\mathbb N$ by a fixed positive proportion of $N$
for all sufficiently large $N$. It leaves open the existence
and value of a limiting density.

**Depends on.** [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/theorem_1_1|Theorem 1.1]]
of the July draft. The review proves the needed one-variable
estimate directly and supplies an independent sieve proof of the
three-form bound. No other claim is a premise.

**Construction.** The set lies in $(N/3,N]$. Distinctness forces
$ak<N$, so every surviving relation has length two and head
$a<N/2$. Add integers from $(N/3,N/2)$ with no prime divisor below
$L>2$ to a subset of $[\lceil N/2\rceil,N]$, imposing the paper's
regularity conditions on both sets. Every added head is odd, so
the two endpoints of a relation must be even and in the top set.
Delete just the low heads that occur in a relation.

Write $\rho_L=\prod_{p<L}(1-1/p)$. For a suitable fixed $L$ the
low set has at least $N\rho_L/12$ elements for all large $N$.
The loss from the top interval and the number of incident heads
are each at most $N\rho_L/48$, giving $\varepsilon=\rho_L/24$.
The losses can be made arbitrarily small relative to $N\rho_L$
by choosing $L$ large first and then taking $N$ sufficiently large.
The number of heads deleted can still grow linearly at fixed $L$.

**Acceptance.** Plasma AI accepted the written lower bound on
22 December 2026 UTC. An independent mathematical reviewer (GPT-6)
returned **refutation-failed** for the theorem and both consequences
in the [[problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/report|report]].
A separate mathematical grader (GPT-6) gave the review a
[[problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/grade|grade]]
of **PASS**. Both worked in fresh contexts.

The [[problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/_index|review record]]
gives the two exact arithmetic checks. The accepted proof uses
displays (4) and (5) only for $Y\ge L$. It specifies the order of
limits and uses the manuscript's deletion of heads. The broader
deletion wording in the frozen Claim also works with the tighter
tolerances established in the report.

**Attribution.** The forum submission names GPT 5.6 Sol. In §8
Della Pietra describes substantial AI assistance and takes
responsibility for the argument. The submission and draft are
both dated 30 July 2026. The manuscript credits work on
[[problems/unit_fractions/E0327/_index|Problem 327]]
as a starting point for the parameter search. Two comments under
the proof claim discuss an expansion of Proposition 4.1 and the
connection with Sawin's framework. The lower bound is also cited in
[[problems/unit_fractions/E0302/claims/2026_08_16_khanukov|Khanukov's claim]]
on Problem 302. Della Pietra's
[[problems/unit_fractions/E0301/claims/2026_07_30_della_pietra_upper|upper bound]]
is a separate claim.

**Formalization.** Section 8 describes a separate Lean 4 argument
using explicit substitutes for the two analytic inputs and a
different parameter choice. It reports a dependency on an unmerged
Mathlib branch. This assessment covers the written argument and its
parameter inequalities only. It gives no formalized evidence.
