---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity_2/grade
title: "Problem 1110 — Grade of the statement fidelity review"
desc: |
  Grade for Problem 1110. The statement includes both densities, the
  congruence criterion and the infinite coprime family.
created: 2026-12-22T01:08:32Z
updated: 2026-12-22T01:08:32Z
---

# Problem 1110 — Grade of the statement fidelity review

***

**PASS**. I sustain the **refutation-failed** verdict in `report.md`.
`ErdosLewin.full_problem` expresses the full result Statement, includes
the density result, entails the supplied Claim and answers both questions
of the printed problem.

## Subject and independence

Graded 2026-12-22 01:06 UTC by an independent mathematical grader (GPT-6).
The independent reviewer (GPT-6) examined the 2026-12-22 01:01 UTC freeze
at 01:04 UTC that day. I had no part in preparing the subject or writing
the report. I graded in a fresh context isolated from both authorship and
review. The reviewer records no prior role or reliance, unchanged inputs,
the permitted reading and no excluded exposure. The supplied material
gives no indication of a conflict or contamination.

My permitted and actual reading for this problem was `verification.md`,
`subject.md`, `Challenge.lean` and `report.md`. The comparison file matched
the identifier supplied with the extraction. I checked the declaration
and its local definitions against the following extracts.

- `wiki/problems/diophantine_problems/E1110/_index.md`, Statement.
- `wiki/problems/diophantine_problems/E1110/claims/2026_12_12_cresswell.md`,
  Claim.
- `library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities.md`,
  Statement.
- `library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem.md`,
  Statement.

## Grounds for the grade

- **Domain and representation.** Coprime bases at least two are distinct.
  Interchanging the bases and exponents preserves every term and swaps the
  bounds. Restriction to $p>q$ covers the printed domain. Finite sets of
  values count each summand once, and the antichain excludes divisibility
  in either direction between distinct members. Zero exponents allow the
  singleton $1$. The empty sum represents zero, which is outside every
  density interval.
- **Ordinary densities.** The filters partition $[1,N]$ for every $N>0$,
  and the ratios are real. The declared complement density is zero for
  $\{2,3\},\{2,5\},\{3,5\}$, then $1/2,1/4,2/3$ for
  $\{2,7\},\{2,9\},\{3,4\}$ respectively, and one otherwise. These
  are the complements of the declared limits for $R$. Both limits run
  through all positive integers $N$ tending to infinity. Division at
  $N=0$ cannot affect either.
- **Local test.** The predicate $L$ permits a separate represented
  witness for each positive modulus. One positive $A$ per pair determines
  $M=(pq)^A$. Only for $n$ prime to $pq$ does the declaration assert the
  equivalence with a bounded antichain sum congruent to $n$ modulo $M$.
  Each summand has strict bounds $i<A+(2A+1)\varphi(q^A)$ and
  $j<A+(2A+1)\varphi(p^A)$. At $(4,9)$ and $A=1$, the bounds are
  $19$ and $7$. The report's $4^{18}$ passes only with the correct
  assignment of the two totients. This test needs no claim that this
  $A$ works for the equivalence.
- **Local densities.** The same $M$ defines $U$ by counting members of $L$
  prime to $pq$ in $[1,M]$. The denominator in $e=Upq/(M(p-1)(q-1))$
  is positive even for composite bases, and $1\in R\subseteq L$ ensures
  $U\ge1$. Both limits use all positive integers up to $N$ as the
  reference population. Witnessing locality by the number itself gives
  $R\subseteq L$, hence the difference of counts has the stated sign.
  The declaration includes $e>0$, the limits $e$ and $e-d$, and both
  directions of $e=d\iff d>0$.
- **Exceptional pair and infinite set.** The universal representation
  clause applies only to $\{2,3\}$. At $\{3,5\}$ the number $4$ is excluded
  despite the asserted density one for $R$. For every pair except
  $\{2,3\}$ and every $D>0$, the statement supplies an infinite pairwise
  coprime set $S$. Each $n\in S$ exceeds one, lies outside $R$ and is
  prime to $pqD$. Choosing $D=1$ answers the
  coprimality question. Choosing $B=0$ for each $m>0$ gives membership
  in $L$. The stronger requirement allows $t>B$ to depend on $n,m,B$.
  The report's attack works for every $n\in L\setminus R$. Locality
  modulo $m(n+B+1)$ forces $t>B$, since otherwise this modulus exceeds
  $|t-n|$ and forces $t=n$. Reduction modulo $m$ gives the required
  congruence. A fixed witness for all moduli would fail.

The report covers the checklist, restates each quantifier, rederives the
critical implications and tests changes that would affect the result.
It draws no general conclusion from sampled cases. No computational leg,
external theorem, ledger premise or pending grade is needed for the
comparison.

## Limits

The grade assumes the ordinary meanings of the imported operations. The
first two conjuncts supply the content of the density result. I examined
no separate density declaration. The comparison theorem ends in `sorry`.
This grade establishes statement fidelity only. It certifies no proof,
build, replay or underlying density or existence theorem and confers no
tier.
