---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity_2/report
title: "Problem 1110 — Statement fidelity of `ErdosLewin.full_problem`"
desc: |
  Review for Problem 1110. The statement includes both densities, the
  congruence criterion and the infinite coprime family.
created: 2026-12-22T01:08:32Z
updated: 2026-12-22T01:08:32Z
---

# Problem 1110 — Statement fidelity of `ErdosLewin.full_problem`

***

## Subject

An independent mathematical reviewer (GPT-6) examined the subject frozen
2026-12-22 at 01:01 UTC, on 2026-12-22 at 01:04 UTC. The review tests the
whole comparison statement against both result Statements, the included
claim and both questions of the printed problem.

- `wiki/problems/diophantine_problems/E1110/_index.md`, Statement.
- `wiki/problems/diophantine_problems/E1110/claims/2026_12_12_cresswell.md`,
  Claim.
- `library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities.md`,
  Statement.
- `library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem.md`,
  Statement.
- The supplied corpus module `Challenge.lean`, declaration
  `ErdosLewin.full_problem` including all its local definitions. The
  comparison target in the frozen extraction identifies the file. Its
  digest matched.

The independent reasoning and counterexample tests are below. This review
addresses what the proposition says and what would follow from it. It
does not prove the density or existence assertions or certify proof terms.

## Independence and reading

I neither authored nor helped construct this subject. I received it in a
fresh context isolated from the authors' work, with no prior reliance on
the result. The allowed and actual reading for this problem was
`verification.md` (the contract in `docs/verification.md`), `subject.md`
(the frozen extracts above) and `Challenge.lean`. The supplied files
stayed unchanged. I did not consult any solution, imported source, linked
text, prior verdict, status assessment or author explanation. No excluded
communication or search result reached me.

## Restatement

Fix any coprime natural numbers $p,q\ge2$. Let $R$ contain the sums of
finite sets of numbers $p^i q^j$ with $i,j$ nonnegative integers and no
divisibility between distinct members. A natural number $n$ belongs to $L$
if for each positive integer $m$ some $t\in R$ satisfies
$t\equiv n\pmod m$. The witness can depend on $m$.

For a set $T$ write $\delta(T)$ for the limit as $N$ tends to infinity
through the positive integers of $|T\cap[1,N]|/N$. The first two assertions
give $\delta(R)=d$ and $\delta(R^c)=1-d$, with both limits existing.

| Unordered pair | $d$ | $1-d$ |
| --- | ---: | ---: |
| $\{2,3\}$ | $1$ | $0$ |
| $\{2,5\}$ | $1$ | $0$ |
| $\{3,5\}$ | $1$ | $0$ |
| $\{2,7\}$ | $1/2$ | $1/2$ |
| $\{2,9\}$ | $3/4$ | $1/4$ |
| $\{3,4\}$ | $1/3$ | $2/3$ |
| Every other admissible pair | $0$ | $1$ |

There exists a positive integer $A$ for this pair. Put $M=(pq)^A$,
$U=|\{n\in L:1\le n\le M,\ \gcd(n,pq)=1\}|$ and
$e=Upq/(M(p-1)(q-1))$. All the following hold for this same choice.

- For every natural $n$ coprime to $pq$, membership in $L$ is equivalent
  to congruence modulo $M$ to a sum of the specified kind in which every
  term satisfies
  $i<A+(2A+1)\varphi(q^A)$ and $j<A+(2A+1)\varphi(p^A)$.
- $e>0$, both $\delta(L)=e$ and $\delta(L\setminus R)=e-d$ exist, and
  $e=d$ holds if and only if $d>0$.

For $\{p,q\}=\{2,3\}$, all natural numbers belong to $R$. For every other
pair and every positive integer $D$, there exists an infinite pairwise
coprime set $S\subseteq L\setminus R$ whose elements exceed one and are
coprime to $pqD$. For each $n\in S$, every positive integer $m$ and every
natural bound $B$, some $t\in R$ exceeds $B$ and satisfies
$t\equiv n\pmod m$.

## Weakest steps and clause checks

### 1. Domain, representation and the density table

Lines 17–22 require coprimality and lower bounds on both bases. These
exclude equality, since $\gcd(p,p)=p>1$. The problem's $p>q$ is obtained
by restriction. Conversely swapping bases and swapping exponents preserves
every term, hence every admissible sum, congruence and coprimality condition.
The two exponent bounds also swap. The additional order therefore covers
the same unordered cases. Primality is never required.

The finite set contains values, each counted once by `s.sum id`. The
divisibility antichain forbids divisibility for every ordered pair of
distinct members. Distinct occurrences of an equal summand would divide
each other, so omission of repetitions faithfully captures the printed
restriction. The subset condition permits exponent zero for either base.
Even allowing signed integer exponents subject to each term being an
integer would add nothing. A prime dividing a base with a negative exponent
cannot be canceled by the coprime other base. The empty sum gives zero,
which does not affect the positive densities.

Lines 23–30 use the minimum and maximum, so the branches give exactly the
table in both input orders. The fractions have real type. In lines 31–35,
the two filters partition the inclusive interval from 1 to $N$, whose
cardinality for $N\ge1$ is $N$. Casting the numerators before division
makes the second proportion exactly one minus the first on this entire
tail. The value at $N=0$ is immaterial. Convergence to real neighborhoods
along `atTop` gives ordinary natural densities, with neither subsequence
selection nor logarithmic weighting. This gives all of `densities.md`,
the density portion of `full_problem.md` and, by the last column, the
density portion of the Claim.

### 2. The single modulus and local densities

Lines 36–48 choose $A$ before quantifying over $n$. The bounded witness is
a finite antichain again, with a separate exponent witness for each member.
A value cannot have both a bounded and a different unbounded exponent pair.
For a prime factor of $p$ its valuation in the term is $i$ times its
positive valuation in $p$, determining $i$, and a factor of $q$ determines
$j$. The strict bound on $i$ uses $\varphi(q^A)$ and the strict bound
on $j$ uses $\varphi(p^A)$. The sum need only be congruent to $n$.
The equivalence goes in both directions and its coprimality guard applies
only to this test.

The count $U$ filters the whole interval $[1,M]$ by coprimality and the
original all-moduli predicate. There is no circular definition using the
finite test to define $L$. The denominator of $e$ is positive because
$M>0$ and both bases exceed one. Products, subtraction and division in
the formula for $e$ have the required real values. Both limiting proportions
count **all** positive integers in their denominators. Taking $t=n$ for
each modulus gives $R\subseteq L$, so on every interval the count in
$L\setminus R$ is the count in $L$ minus the count in $R$. The fourth
limit has the correct sign and set. The final equivalence requires equality
when $d>0$ and excludes equality when $d=0$. These clauses match
`full_problem.md` including the shared witness $A$.

### 3. The exceptional pair and the infinite set

Lines 49–54 separate only the pair $\{2,3\}$. The first implication gives
universal representation, including zero. The second still applies when
$d=1$ for either of the other two pairs with that density. The set may
depend on $D$ but is fixed before its elements, moduli and bounds are
chosen. Pairwise coprimality applies to all distinct members. Each member
separately satisfies $n>1$, $\gcd(n,pqD)=1$ and $n\notin R$.

The clause in line 53 supplies unbounded witnesses at every positive modulus.
Setting $B=0$ for each modulus proves $n\in L$, giving the subset clause in
`full_problem.md`. Conversely that result's unboundedness sentence gives
the displayed quantifiers directly. This also supplies all remaining
clauses of the Claim. For the printed problem take $D=1$ and restrict
to $p>q$ outside the exception. The same infinite set answers both the
pairwise reading of “coprime” and coprimality to the two bases. The table
gives the exact density asked for independently of the existence claim.

## Strongest attack and counterexamples tested

I tried to separate the implicit membership in $L$ from the requirement of
arbitrarily large witnesses. A single witness independent of the modulus
would necessarily equal $n$ by taking a modulus larger than its distance
from $n$. That would contradict non-representation. Here the witness is
inside both universal quantifiers. In fact for **any** $n\in L\setminus R$,
fix $m>0$ and $B\ge0$ and apply locality at $m(n+B+1)$. A witness $t\le B$
would have $|t-n|<m(n+B+1)$, forcing $t=n$, impossible. Thus $t>B$ and
reduction to modulus $m$ preserves the congruence. Even a reading requiring
unbounded witnesses throughout $L\setminus R$ cannot separate the statements.

Other tests targeted choices that would change the result.

- At $(p,q)=(3,5)$, $1$ is allowed as a singleton. The number $4$ cannot
  be a singleton and its only possible distinct-term sum $1+3$ fails
  divisibility. By contrast $3+5$ is permitted. Thus $d=1$ cannot replace
  the separate universality assertion, and the exception cannot be enlarged
  to all pairs with $d=1$.
- At $(4,9)$, testing the formula with $A=1$ gives $i<19$ and $j<7$.
  The incomparable terms $4^{18},9^6$ both pass and their sum is coprime
  to $36$. Swapping the totients would reject the first term. This tests
  the witness predicate without assuming that $A=1$ works globally.
- At $(9,2)$, integer division would turn the represented fraction $3/4$
  into zero. The real type preserves the fraction.
  Here $(p-1)(q-1)=8$ while $\varphi(pq)=6$. Substitution of the latter
  would alter $e$. The displayed denominator agrees with the result even
  for a composite base.
- The set $\{6,10,15\}$ has collective gcd one and fails the pairwise
  condition. The declaration excludes that weaker reading. A single set
  chosen before all $D$ would also fail, by taking $D$ to be a member.

## Checklist verdicts

| Check | Finding |
| --- | --- |
| Quantifiers, scope and almost-all upgrade | Matched. The density limits and the all-natural-numbers assertion have separate scopes. |
| Induction and termination | Inapplicable. No induction or recursive search is needed for the comparison. |
| Averaging, probability and correlated samples | Inapplicable. The limits are assertions about exact counts. There is no sampling argument. |
| Circularity or equivalent premise | Absent. Representation precedes locality, which precedes the count $U$. No density assertion defines any of these objects. |
| Exceptional sets | Matched. The six unordered cases, default branch and single exception to the infinite-set assertion are all accounted for. |
| Finite or statistical overreach | Absent. The examples test semantic distinctions only. The general comparisons are quantified. |
| Relaxation, model change and entailment | Matched. The local and actual sets are distinguished. Swapping bases preserves all clauses. No axiom extension occurs. |
| Uniformity over infinite families | Matched. One $A$ per pair, one set per pair and $D$, and a witness allowed to vary with $n,m,B$. No uniform convergence in the bases is required. |
| Extremal units, existence and bounds | Matched. Interval counts lie between zero and the interval size. The strict exponent bounds are finite. No least $A$, extremal density or rate of convergence is asserted. |
| Consequences, hypotheses and composition | Matched. The subset, complement, difference and $D=1$ deductions above preserve all guards. Infinitude is stated independently of density. |
| Computation, certified brackets and failing inputs | Inapplicable. The arithmetic examples are exact. No numerical enclosure or computational test supports the verdict. |
| Reproduction, rerun claims and cached gates | Inapplicable. No mathematical computation, claimed run or gate is used. |
| Source and verdict fidelity | Both result Statements, the Claim and the printed questions were compared directly. No outside quotation or prior ruling is a premise. Verifier quotations are outside the subject. |
| Verdict wording | Written in full below. |

## Premises and limits

I assume the standard meanings of the imported operations on finite sets,
divisibility antichains, coprimality, congruence, Euler's totient, real
arithmetic and limits. The supplied statements serve as comparison
standards. No local claim, ledger row, external theorem, batch dependency
or pending promotion supplies a premise. I did not inspect the source
implementations, toolchain, manifest entries or proofs. Only the single
comparison declaration was supplied. Its first two conjuncts express the
density result, without requiring any separate declaration as a premise.

## Verdict

**refutation-failed** for whole-statement fidelity. The target matches
both result Statements, entails every clause of the included Claim and
answers **both parts** of the printed problem. I found no statement defect.
