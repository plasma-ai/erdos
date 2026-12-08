---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/review
title: "Second-cycle review of the Problem 1163 claim as a full answer"
desc: |
  The second-cycle reviewer's report of 2026-12-07 on the Problem 1163 claim
  taken as a full answer: verdict refutation-failed, the Lean targets found to
  state the property of the Statement as the problem page's Formulation reads
  it, and the question so read found answered, with two changes of wording
  offered for the Covers paragraph.
created: 2026-12-07T22:30:40Z
updated: 2026-12-07T22:30:40Z
---

# Second-cycle review of the Problem 1163 claim as a full answer

***

## Subject and independence

**Reviewer.** An independent reviewer in a fresh context, given only the
assignment
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/full_scope/assignment.md`
and operating instructions that say where files are. The reviewer took no part
in writing the claim, the problem page, the Lean development or the earlier
review, and has not seen the context in which they were written. Model: Claude
Fable 5.2. The reviewer does not grade this report.

**Examination date.** 2026-12-07 (UTC).

**Frozen subject.** As frozen at 2026-12-07T21:57:32Z:

- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/full_scope/mathematical_subject.md`:
  the Statement and Formulation of Problem 1163 and the claim's Claim,
  Submission note and Covers paragraphs;
- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/full_scope/Challenge.lean`:
  the definitions and the seven target statements.

**External source.** The public repository `plasma-ai/erdos-1163` at commit
`2ab8c143282e1bd8b0487968a7ecc90e951d66dd`, on Lean and Mathlib `v4.35.0`. It is
the external version this review relies on. The copy supplied was not built.

**Claim scope and convention.** The claim is the text of the Claim and Covers
paragraphs, read against the Statement as the Formulation reads it. The seven
Lean targets are the theorems of `Challenge.lean` in the namespace `Erdos1163`.
The conventions are those the Lean file fixes; the assignment adds none. This
review asks two things: whether the Lean targets state the Statement's property
in the reading the claim fixes (Finding A), and whether what they prove answers
the Statement's question (Finding B). It does not ask whether the proofs are
correct, who proved the results first, or whether the Formulation is the right
reading of the problem.

**Material allowed.** The assignment; the two files of the frozen subject; in
the external tree `Challenge.lean`, `Solution.lean`, `Erdos1163/Statement.lean`
and `Erdos1163/PalomarOrderModel.lean`; the Mathlib and Lean core sources at the
pinned revision, for the definitions the targets reach; and the rule pages
`docs/verification.md` (in full), `docs/anatomy.md` (sections "Tiers" and
"Problems and claims") and `docs/lean_authoring.md` (sections "Statement
fidelity and data discipline" and "Statement fidelity and validation").

**Material actually read.** All of the above, and nothing else about the
subject. In the external tree: the four files named, in full; the proof text
visible in `Solution.lean` and `Erdos1163/PalomarOrderModel.lean` was seen and
is not audited. In the Mathlib source, the definitions listed under Premises.
No file of the Lean core source was opened. No link of the mathematical subject
was followed. The working tree was not listed or searched, no git command was
run other than the three `git show` commands for the rule pages, and no network
was used.

**Frozen subject unchanged.** The corpus copy of `Challenge.lean` and the
external tree's `Challenge.lean` were compared byte for byte and are equal. What
was read is the frozen text of the two paths above.

**Exposure.** One item reached the reviewer unasked. When the first file of the
working tree was opened, the tooling delivered the repository's root
agent-instruction file into the reviewer's context. It holds general repository
rules: an overview of the corpus layout, build and check commands, and the
numbered binding conventions. It holds no text about Problem 1163, this claim,
its source card, the Lean development or the earlier review. No finding, attack
or sentence of mathematics in this report comes from it. No other excluded
material was received, and no message was exchanged with anyone.

**Independent reasoning and code.** The reasoning is in this report. One program
was written:
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/util/model_check.py`.
It evaluates the finite law $M_n$ of item 4 and compares it with items 1 to 3.
The rerun command and the output are under "Computation" below.

## Restatement

**The Statement's property, as the Formulation reads it.** For each $n$, let
$\mathcal S_n$ be the set of all subgroups of $S_n$, each subgroup one element,
so that two conjugate subgroups that differ as sets are two elements. Let $H$ be
uniform on $\mathcal S_n$. The order $|H|$ is a random positive integer. Its
factorization consists of the random finite set
$\pi(H)=\{p\text{ prime}:p\mid|H|\}$ and, for each prime $p$, the random
exponent $v_p(|H|)$. The question asks for limit laws, as $n\to\infty$, for
$\pi(H)$ and for the exponent of each prime in it.

**The Lean's property.** For $n\in\mathbb N$ the sample space is the type
`Subgroup (Equiv.Perm (Fin n))`: the subgroups of the group of all bijections of
an $n$-element set. `fraction n P` is the number of subgroups $H$ with $P(H)$
divided by the number of all subgroups, as a real number. Write
$\Pr_n(P)$ for it. The order of $H$ is `Nat.card H`, the number of elements of
$H$. Put $R=\lfloor n/2\rfloor$ (natural-number division). The four order laws
say:

1. $\Pr_n(\exists k\in\mathbb N:\ |H|=c_n2^k)\to1$ as $n\to\infty$, where
   $c_n=1$ when $n$ is even and $c_n=3$ when $n$ is odd.
2. $\Pr_n(\text{the finite set of primes dividing }|H|\text{ equals }Q_n)\to1$,
   where $Q_n=\{2\}$ for even $n$ and $Q_n=\{2,3\}$ for odd $n$.
3. There is a sequence $r:\mathbb N\to\mathbb R$ with $r_n>0$ and
   $R=r_n/2+r_n^2/3+r_n^4/96$ for every $n\ge2$, such that for every real $t$,
   $\Pr_n\big((v_2(|H|)-\mu_n)/\sigma_n\le t\big)\to\Phi(t)$, with
   $\mu_n=3R/4+r_n^2/24-r_n/8$, $\sigma_n=r_n/\sqrt{24}$ and $\Phi(t)$ the mass
   that the normal law of mean $0$ and variance $1$ gives to $(-\infty,t]$.
4. For every $\varepsilon>0$ there is $N$ such that for every $n\ge N$ and every
   set $A\subseteq\mathbb N$, $|\Pr_n(|H|\in A)-M_n(A)|<\varepsilon$. Here
   $M_n(A)$ is a quotient of two finite sums over the tuples $(b,v,a,e,s)$ with
   $b,v,a,e\in\{0,\dots,R\}$, $s\in\{0,1\}$, $s=0$ unless $n$ is odd, and
   $a+2(b+v)+s+4e=R$. The denominator is the sum of the weights
   $w=\frac{(1/8)^b}{b!}\frac{(1/24)^v}{v!}\frac{(1/2)^a}{a!}\frac{(1/384)^e}{e!}(1/6)^s$.
   The numerator is the sum of $w$ times the proportion of the linear subspaces
   $u$ of $\mathbb F_2^{\,R}$ with $2^{\dim u+b+e}3^s\in A$.

The three distinct-order bounds concern $D_n$, the set of values of `Nat.card H`
over all subgroups $H$, through $\log|D_n|$ with the natural logarithm: an
eventual lower bound $\frac{(\log2)^2}{4}\sqrt{n/\log n}$, an eventual upper
bound $C\sqrt{n/\log n}$ for some $C>0$, and the eventual upper bound
$125\sqrt{n/\log n}$.

Every limit is a limit of a real sequence indexed by $n\in\mathbb N$ along
$n\to\infty$. No statement carries a rate.

**Side by side.**

| Clause of the Formulation | In the Lean statements |
| --- | --- |
| all the subgroups of $S_n$ | the type `Subgroup (Equiv.Perm (Fin n))` |
| each counted once, conjugates separately | elements of that type; two are equal exactly when their underlying sets are equal |
| drawn uniformly | `fraction`: a count divided by the count of all subgroups |
| the order | `Nat.card H` |
| the set of primes that divide the order | `(Nat.card H).primeFactors`, a finite set of natural numbers |
| the exponent of each | `(Nat.card H).factorization 2` for the prime $2$; no term for another prime |
| limit laws as $n\to\infty$ | `Tendsto … atTop (𝓝 …)` in items 1 to 3; an eventual bound uniform over all sets in item 4 |

## Findings

### Finding A: the target and the Statement

**The Lean definitions state the Statement's property in the reading the claim
fixes.** The sample space, the sampling rule, the statistic and the direction of
the limit are those of the Formulation. No choice found changes which objects
have the property.

The choices fall in two groups.

*Choices the reading makes that the Statement leaves open.* The Statement says
"describe (by statistical means) the arithmetic structure of the orders of
subgroups of $S_n$". It does not say which subgroups, with what weights, which
feature of the order, or what a description is. The Formulation decides all
four: all subgroups, each once; uniform weights; the factorization, as the set
of prime divisors and the exponent of each; limit laws as $n\to\infty$. These
choices define the property. Against the bare Statement they select one question
among several: the other two readings that the Formulation names are about other
objects (the set $D_n$; the subgroup generated by a few random permutations).
Whether this selection is right is not under review. The claim and the Lean make
the same four choices as the Formulation, and the Statement decides none of
them otherwise.

*Choices the claim and the Lean make beyond the Formulation.* None changes the
property.

1. $S_n$ is the group of bijections of `Fin n`. The law of $|H|$ is the same for
   any $n$-element set, since a bijection of the point sets carries subgroups to
   subgroups of the same order.
2. A subgroup is an element of the type `Subgroup …`, a structure whose only
   data is its underlying set (`Mathlib/Algebra/Group/Subgroup/Defs.lean`,
   `Subgroup`). So each subgroup is counted once and conjugates are counted
   separately. The trivial subgroup and $S_n$ itself are included, as "all the
   subgroups" requires.
3. "Uniformly" is a ratio of two `Nat.card` values. The type is finite and
   nonempty, so the denominator is the true count and is at least $1$, and
   $\Pr_n$ is the uniform probability of the event.
4. The set of primes dividing the order is `Nat.primeFactors`, with
   $p\in$ `n.primeFactors` exactly when $p$ is prime, $p\mid n$ and $n\ne0$
   (`Mathlib/Data/Nat/PrimeFin.lean`, `Nat.mem_primeFactors`). The order is
   never $0$, so this is the set $\pi(H)$. Item 2 asserts equality of sets, not
   inclusion.
5. The exponent is `Nat.factorization` at $2$, the multiplicity of $2$ in the
   list of prime factors (`Mathlib/Data/Nat/Factorization/Defs.lean`,
   `Nat.factorization`). It is $0$ for an odd order.
6. The exponent of $3$, and of each prime $p\ge5$, is the subject of no Lean
   term. Its law is carried by item 1 through the shape $c_n2^k$ (Weakest step
   1). This is a choice of how to state the law, and it loses nothing.
7. "Limit law" is taken in three senses. Items 1 and 2: the probability of an
   event that depends on the parity of $n$ tends to $1$. Item 3: after an affine
   normalization the distribution function converges at every real point to a
   continuous limit, which is convergence in distribution. Item 4: the law of
   the order and the law $M_n$ merge in total variation; there is no limit
   object, since $M_n$ changes with $n$.
8. The limits of items 1 and 2 are stated along all $n$ with a target that
   depends on the parity of $n$. This is equivalent to two statements, one along
   even $n$ and one along odd $n$.
9. The normalization of item 3 is given through $r_n$, defined implicitly by the
   saddle equation, and through $R=\lfloor n/2\rfloor$, so $n=2R$ and $n=2R+1$
   share one centering and one scaling. For $n\ge2$ the constraints determine
   $r_n$ (Weakest step 2). For $n\le1$ the values are free and do not affect a
   limit.
10. In item 4 the profile coordinates range over $\{0,\dots,R\}$. The equation
    $a+2(b+v)+s+4e=R$ forces this, so the Claim paragraph's "integers
    $b,v,a,e\ge0$" describes the same set. $M_n$ is a probability law with
    finite support for every $n$: the profile $a=R$, $b=v=e=s=0$ always exists,
    every weight is positive, and $M_n(\mathbb N)=1$.

The claim's description of its reading leaves out none of these in a way that
matters. Items 6 and 8 are the two that a reader could miss, and the Covers
paragraph states both (the exponent of $3$ by item 1; "for even $n$ … for odd
$n$").

### Finding B: the answer

**Yes.** The targets answer the question as the Statement poses it in the
Formulation's reading. Every part of the factorization has its limit law, in
both parities:

| Part of the factorization | Even $n$ | Odd $n$ | Source |
| --- | --- | --- | --- |
| the set of prime divisors | $\{2\}$ w.p. $\to1$ | $\{2,3\}$ w.p. $\to1$ | item 2 |
| the exponent of $2$ | Gaussian after $\mu_n,\sigma_n$ | the same | item 3 |
| the exponent of $3$ | $0$ w.p. $\to1$ | $1$ w.p. $\to1$ | item 1 |
| the exponent of a prime $p\ge5$ | $0$ w.p. $\to1$ | $0$ w.p. $\to1$ | item 1 |
| the joint law of all of these | follows | follows | items 1 to 3 |

("w.p. $\to1$" means with probability tending to $1$.) The joint law follows
because all coordinates but one are asymptotically constant: for the event $E_n$
that the prime set is $Q_n$ and the order is $c_n2^k$, and any real $t$,
$|\Pr_n(E_n,\ T_n\le t)-\Pr_n(T_n\le t)|\le1-\Pr_n(E_n)\to0$, where $T_n$ is
the normalized exponent of $2$. Item 4 goes further than the question asks: it
gives the whole law of the order up to an error that tends to $0$ in total
variation.

The answer is not a restatement. $M_n$ is defined from tuples of integers and
subspaces of $\mathbb F_2^{\,R}$, with no reference to subgroups of $S_n$, and
it can be evaluated: the program below computes it at $n=40001$ in seconds.
Items 1 to 3 are statements about the actual subgroups, not about $M_n$.

What the answer does not contain, none of which the question as read asks for:

- Rates. In odd degree the approach is slow in the model: $M_n$ gives the event
  of item 1 the probabilities $0.404$, $0.549$, $0.648$, $0.741$, $0.813$,
  $0.860$ at $n=21$, $101$, $401$, $2001$, $10001$, $40001$. The exceptional
  mass matches $6/(r_n+6)$, which is of order $n^{-1/4}$. Item 4 has no rate, so
  these numbers are facts about $M_n$ and not about $\Pr_n$ at those degrees.
- A single limit across the two parities for the prime set or the exponent of
  $3$. None exists: $\Pr_n(3\mid|H|)$ tends to $0$ along even $n$ and to $1$
  along odd $n$. The claim states the two limits, which is the complete answer.
- A description of $M_n$ beyond its formula.
- The other two readings of the Statement.

Items 5 to 7 add nothing to an answer to the question as read and take nothing
from it. They depend on $D_n$ only through its size, and the law of a uniform
subgroup does not see most of $D_n$: by items 1 and 3, for any $\omega_n\to
\infty$ the orders $c_n2^k$ with $|k-\mu_n|\le\omega_n\sigma_n$ carry
probability tending to $1$, and there are at most $2\omega_n\sigma_n+1$ of them,
a number of order $\omega_nn^{1/4}$, while by item 5
$|D_n|\ge\exp(0.12\sqrt{n/\log n})$ eventually.

One limit of this finding: the Formulation says that "statistical theorem" is
read "as the page of Problem 1162 reads" it. That page is outside the read set.
The finding is against the words of the Formulation as supplied.

### The sentences of the Covers paragraph

Each asserting sentence, in order.

1. "The problem asks to describe, by statistical means, the arithmetic structure
   of the orders of subgroups of $S_n$." **True**: it is the Statement.
2. "The problem page's Formulation reads it as asking for limit laws … for the
   set of primes that divide the order and for the exponent of each." **True**:
   it is the Formulation's reading, including "each counted once".
3. "Items 1 to 4 answer the question in that reading, without rates." **True**
   (Finding B).
4. "By item 2 the set of primes that divide the order is, with probability
   tending to $1$, $\{2\}$ for even $n$ and $\{2,3\}$ for odd $n$." **True** of
   the target.
5. "By item 1 the order is, with probability tending to $1$, a power of $2$ for
   even $n$ and $3$ times a power of $2$ for odd $n$, so that for odd $n$ the
   exponent of $3$ is $1$." **True** when the consequence is read inside "with
   probability tending to $1$", which is the natural reading. Read outside it,
   the consequence would be false (the trivial subgroup has exponent $0$). A
   replacement that fixes the scope and names the rest of what item 1 gives is
   below.
6. "By item 3 the exponent of $2$ has a Gaussian limit after the centering
   $\mu_n$ and the scaling $\sigma_n$." **True** of the target. The limit is not
   degenerate: $\sigma_n\to\infty$ (Weakest step 2).
7. "By item 4 the whole law of the order approaches the finite law $M_n$ in
   total variation; $M_n$ is given as a formula and not otherwise described."
   **True**. $M_n$ is a probability law with finite support.
8. "Item 1 allows the zeroth power of $2$, so its event includes the order $1$
   in even degree and the order $3$ in odd degree; the event of item 2 excludes
   both." **True**: $1=1\cdot2^0$ and $3=3\cdot2^0$; the prime set of $1$ is
   empty and that of $3$ is $\{3\}$.
9. "The question as read asks for these limit laws; items 1 to 4 give them, and
   this page records the claim as full, so the problem's standing is solved in
   this reading and in no other." The mathematical part, "items 1 to 4 give
   them", is **true**. Items 1 to 3 are the limit laws; item 4 is an
   approximation and not a limit law, and an optional replacement that says so
   is below. The recording as full and the standing are the corpus's decision
   and are not reviewed.
10. "Items 5 to 7 lie outside the question as read." **True**: they are
    statements about the size of the support of the law, not about the law.
11. "They bear on another reading …, the set of subgroup orders, only through
    its size: they give the order of magnitude of $\log|D_n|$, with the separate
    constants $(\log2)^2/4$ and $125$, leave the sharp constant open, and say
    nothing about which divisors of $n!$ are orders." **True**. Items 5 and 7
    bound $\log|D_n|$ between two multiples of $\sqrt{n/\log n}$. Each of items
    5 to 7 holds or fails for $D_n$ exactly as for any other set of the same
    size, so none can say which integers are orders. Item 6 follows from item 7.
12. "The repository says that its lower bound is weaker than a theorem of Erdős
    and Turán of 1968, by which the logarithm of the number of distinct element
    orders of $S_n$ is asymptotic to $(2\pi/\sqrt6)\sqrt{n/\log n}$; element
    orders are orders of cyclic subgroups." **Supported in substance within the
    read set**: the module documentation of `Challenge.lean` says that Erdős and
    Turán's count of distinct element orders implies a stronger lower bound for
    $D_n$, for the reason the sentence gives. The year and the formula are not
    in the files read, and the theorem itself is not under review. The
    arithmetic is consistent: $(\log2)^2/4\approx0.120<2\pi/\sqrt6\approx2.565
    \le125$.
13. "Item 5 adds a formal proof and no new bound: the repository's
    `formalization.yaml` says that this lower bound is known and that its Lean
    proof formalizes the prime-cycle construction of Beals, Chang, Gasarch and
    Torán." **Not checked**: the assignment forbids `formalization.yaml`. "No
    new bound" follows from sentence 12 if the cited theorem is as stated.
14. "No item bears on a third reading proposed there, the order of the subgroup
    generated by a few random permutations: the repository's README answers it
    from Dixon's theorem of 1969, and none of the seven Lean targets states it."
    "No item bears on" and "none of the seven Lean targets states it" are
    **true**: every target is about uniform subgroups or about $D_n$. The clause
    on the README is **not checked**: the assignment forbids the README.
15. "The claim does not address rates of convergence or a description of $M_n$
    beyond its formula." **True**.

No sentence was found false of the targets, and none claims more than they give.

**Replacements offered.** Neither is needed for the paragraph to be true; both
make it more exact. The grader rules on them.

- Sentence 5. Exact sentence: "By item 1 the order is, with probability tending
  to $1$, a power of $2$ for even $n$ and $3$ times a power of $2$ for odd $n$,
  so that for odd $n$ the exponent of $3$ is $1$." Exact replacement: "By item 1
  the order is, with probability tending to $1$, a power of $2$ for even $n$ and
  $3$ times a power of $2$ for odd $n$, so that, with probability tending to
  $1$, the exponent of $3$ is $0$ for even $n$ and $1$ for odd $n$, and no prime
  $p\ge5$ divides the order."
- Sentence 9. Exact sentence: "The question as read asks for these limit laws;
  items 1 to 4 give them, and this page records the claim as full, so the
  problem's standing is solved in this reading and in no other." Exact
  replacement: "The question as read asks for these limit laws; items 1 to 3
  give them, item 4 adds the whole law of the order up to an error that tends to
  $0$ in total variation, and this page records the claim as full, so the
  problem's standing is solved in this reading and in no other."

## Checklist

### Erdos-specific audit checklist

- **Quantifiers and scope.** No failure. Items 1 and 2 are "probability tending
  to $1$", never "all subgroups". Item 3 is for every real $t$, with the
  constraints on $r_n$ for every $n\ge2$. Item 4 is eventual in $n$ and uniform
  over all sets. Items 5 to 7 are eventual. Every limit is a full limit, not a
  limit inferior or superior. The boundary degrees $n\le1$ do not affect a
  limit. The one scope point is Covers sentence 5, treated above.
- **Circularity.** No failure. Proofs are not under review. On the side of the
  answer: $M_n$ is not defined from the law it approximates, and no item is
  stated in terms of another.
- **Model and convention changes.** No failure. $M_n$ is a model; item 4 is the
  statement that transfers from it to the actual subgroups, and items 1 to 3 are
  stated for the actual subgroups through the same `fraction`. The Lean
  conventions that could change a statement were the first cycle's subject; none
  met here changes one.
- **Finite and statistical overreach.** No failure. The claim cites no finite
  case. This report's computation is finite; it is used only to test whether
  items 1 to 3 describe the law that item 4 names, and its numbers are stated as
  facts about $M_n$ only.
- **Uniformity.** No failure. In item 4, $N$ depends on $\varepsilon$ and not on
  the set $A$, and the claim says so. In item 6, $C$ does not depend on $n$.
  Item 3 is pointwise in $t$, as the claim states it.
- **Extremal conclusions.** Not applicable to the targets: no item claims a
  sharp constant, an infimum or an attained value, and the Covers paragraph says
  the sharp constant is open. The constants of item 3 were tested in the claim's
  own units (Weakest step 3).
- **Consequences and composition.** No failure. Each sentence of the Covers
  paragraph was attacked on its own. The bridges the paragraph uses, from item 1
  to the exponent of $3$ and from the items to "answers the question", are
  supplied under Weakest steps 1 and 2 and Finding B.
- **Computation.** The claim rests on none. This report's program uses exact
  rational arithmetic up to $n=401$ and floating point above, cross-checked at
  $n=400$ and $401$; it exits nonzero on any failed leg, and it raises if the
  root-finding does not converge or if truncation loses more than $10^{-12}$ of
  the mass. It returns no certified enclosure.
- **Reproduction.** The subject carries no rerun line. This report's program was
  run from the retained file by the command given below.
- **Source and verdict fidelity.** Sentence 12 was checked against the module
  documentation of `Challenge.lean`. Sentence 13 and one clause of sentence 14
  quote files outside the read set and are not checked. The registry description
  in the Submission note is the registrant's and is not under review.

### Shared canonical failure modes

- **"Almost all" upgraded to "all".** Not found. See Covers sentence 5 for the
  one place where the scope is implicit.
- **Induction that presupposes termination.** Not applicable: no proof is under
  review and the claim makes no inductive argument.
- **Probabilistic or averaging heuristics presented as proofs.** Not found in
  the claim. The saddle-point estimates in this report are heuristics, are
  labelled so, and carry no part of the verdict beyond a consistency test.
- **Circular use of a statement equivalent to the claim.** Not found.
- **Exceptional sets dropped from density arguments.** Not found. The
  exceptional subgroups are kept as a probability tending to $0$.
- **Finite verification cited as more than base-case coverage.** Not found.
- **Convergence of a relaxed or averaged system standing in for the actual
  objects.** Not found. Item 4 states the transfer, and the Covers paragraph
  credits the model with nothing that item 4 does not give.

### Named patterns

- **Model-class transport instead of entailment.** Applied to sentence 11: items
  5 to 7 hold for any set of the size of $D_n$, so they admit every set of
  orders of that size. Applied to the answer: the entailments among the items
  were checked; items 1 and 2 do not imply each other, and item 3 is not implied
  by items 1 and 2.
- **Uniformity over an infinite family asserted from finitely many instances.**
  Not found. No constant of the claim is supported by instances.
- **Extremal claims are audited in the claim's own units.** No extremal claim.
  The centering and scaling of item 3 were tested as the standardized offset and
  the variance ratio, the units in which item 3 is stated.
- **Consequence sentences are claim surfaces.** Done, sentence by sentence.
- **Carry hypotheses actually used by a quantified argument.** The claim carries
  "$n\ge2$" for $r_n$ and "$s=0$ when $n$ is even" for the profiles.
- **A composition inherits its unproved premises.** The claim's use of the seven
  theorems rests on the mechanical record of the build and the kernel, which is
  a premise here. Sentences 13 and 14 rest in part on files not read.
- **Reproducibility notes are claims.** The subject has none. This report's own
  note was rerun as written.
- **Verifier quotations are claims.** Not applicable to the reviewer: the
  subject holds no sentence characterizing a verifier's ruling.
- **Verdict words spelled in full.** Done.
- **Certified-bracket functions fail loudly.** The program certifies no bracket.
  Its bisection and its truncation raise on failure, and two instances were
  derived by hand and are asserted (leg 1).
- **A harness leg with no failing input is decoration.** Leg 1 fails if the law
  at $n=2$ or $n=3$ differs from the hand values. Leg 2 fails if the two
  arithmetic routes differ. Leg 3 fails if a constant of $\mu_n$ or $\sigma_n$
  is altered: the three altered normalizations are computed beside the true one
  and do not converge.
- **A gate that reads caches instead of re-running is defective.** The program
  reads no stored result.

The two neighbouring disciplines: no statistical inference from samples is made,
so correlated samples do not arise; the computation's coverage is stated with
its output.

## Weakest steps

The steps are those of the claim's own argument that items 1 to 4 answer the
question.

**1. From item 1 to "the exponent of each".** No Lean target states a law for
the exponent of $3$. Item 2 alone does not give it: an order $9\cdot2^k$ has
prime set $\{2,3\}$. Item 1 does. If $m=c\,2^k$ with $c\in\{1,3\}$, then
$v_2(m)=k$, $v_3(m)=1$ when $c=3$ and $0$ when $c=1$, and $v_p(m)=0$ for every
prime $p\ge5$. So on the event of item 1 the exponent of $3$ is $1$ in odd
degree and $0$ in even degree, and no prime $p\ge5$ divides the order. The event
has probability tending to $1$. Conversely item 1 does not give item 2, since
its event contains the orders $1$ and $3$. Both items are needed, and together
they give every coordinate of the factorization but the exponent of $2$.

**2. Item 3 is a determined, non-degenerate law.** Let
$f(r)=r/2+r^2/3+r^4/96$. It is continuous and strictly increasing on
$[0,\infty)$ with $f(0)=0$ and $f(r)\to\infty$. For $n\ge2$, $R\ge1$, so
$f(r)=R$ has exactly one positive root. The existential $r$ of item 3 is
therefore forced for $n\ge2$. Since $R\to\infty$, $r_n\to\infty$, and
$r_n^4/96\le R$ with $r_n^4/96=R-O(\sqrt R)$, so $r_n\sim(48n)^{1/4}$. Then
$\sigma_n^2=r_n^2/24\sim\sqrt{n/12}$, so $\sigma_n\to\infty$ and the Gaussian
limit is not degenerate; and $\mu_n=3R/4+\sigma_n^2-(\sqrt{24}/8)\sigma_n$,
which is $3n/8+O(\sqrt n)$, so $\mu_n/\sigma_n\to\infty$. The three terms of
$\mu_n$ are all needed at the scale $\sigma_n$: the term $r_n^2/24$ equals
$\sigma_n^2$, and the term $r_n/8$ equals $0.612\,\sigma_n$.

**3. Items 3 and 4 describe one law, with the stated constants.** If the
centering or scaling of item 3 were off at the scale $\sigma_n$, items 3 and 4
could not both describe the uniform law. A heuristic derivation from the formula
of $M_n$, not a proof: the total weight of the profiles is the coefficient of
$x^R$ in $(1+x/6)\exp(x/2+x^2/8+x^2/24+x^4/384)$ for odd $n$, and without the
first factor for even $n$. The saddle point $x$ of the exponential solves
$x/2+x^2/3+x^4/96=R$, which is the equation of item 3, so $x=r_n$. Near the
saddle the counts $a,b,v,e$ behave as independent Poisson variables of means
$r/2$, $r^2/8$, $r^2/24$, $r^4/384$, conditioned on $T=a+2b+2v+4e$. The
exponent of $2$ is $\dim u+b+e$, and $\dim u=R/2+O(1)$ for a uniform subspace.
Its mean is $R/2+r^2/8+r^4/384+O(1)$, and the saddle equation divided by $4$
turns this into $3R/4+r^2/24-r/8+O(1)=\mu_n+O(1)$. Its variance is that of
$X=b+e$ given $T$: with $\operatorname{Var}X=r^2/8+r^4/384$,
$\operatorname{Cov}(X,T)=r^2/4+r^4/96$ and
$\operatorname{Var}T=r/2+2r^2/3+r^4/24$,
$\operatorname{Var}X-\operatorname{Cov}(X,T)^2/\operatorname{Var}T
=r^2/24+r/32+O(1)$, which is $\sigma_n^2(1+O(1/r_n))$. For odd $n$ the ratio of
consecutive coefficients gives $M_n(s=1)\approx r_n/(r_n+6)$. The computation
below agrees with all three predictions: the mean differs from $\mu_n$ by at
most $0.22$ at every degree tried, the variance ratio falls to $1.030$ at
$n=40000$, and $M_n(s=1)=0.860471$ at $n=40001$ against
$r_n/(r_n+6)=0.860469$.

## Computation

`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/util/model_check.py`
computes the joint law of $(k,s)$, $k=\dim u+b+e$, under $M_n$, by exact
rational arithmetic for $n\le401$ and by floating point in logarithms for
$n\le40001$. For each degree it prints $r_n$, $\mu_n$, $\sigma_n$; $M_n$ of the
events of items 1 and 2; the mean of $k$ minus $\mu_n$; the variance of $k$ over
$\sigma_n^2$; and the Kolmogorov distance between the law of
$(k-\mu_n)/\sigma_n$ under $M_n$ and the standard normal law, followed by the
same distance with $\mu_n$ replaced by $\mu_n+r_n/8$, with $\mu_n$ replaced by
$3n/8$, and with $\sigma_n$ replaced by $r_n/\sqrt{12}$. It needs only the
Python standard library. It says nothing about the actual subgroups of $S_n$.

Command, from the repository root (about 20 seconds):

```sh
python3 -I library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/util/model_check.py
```

Output on 2026-12-07, exit status 0:

```text
leg 1 (hand instances n=2, n=3): pass
exact rational route:
n=     2 r=  1.1242 mu=     0.6621 sigma= 0.2295 | item1=1.000000 item2=0.500000 | mean-mu=-0.1621 var/sigma^2=4.7476 | KS=0.4980 KS[no -r/8]=0.4998 KS[3n/8]=0.4995 KS[sqrt12]=0.4793
n=     3 r=  1.1242 mu=     0.6621 sigma= 0.2295 | item1=0.250000 item2=0.125000 | mean-mu=-0.1621 var/sigma^2=4.7476 | KS=0.4980 KS[no -r/8]=0.4998 KS[3n/8]=0.7070 KS[sqrt12]=0.4793
n=    20 r=  4.0000 mu=     7.6667 sigma= 0.8165 | item1=1.000000 item2=1.000000 | mean-mu=+0.0206 var/sigma^2=2.2666 | KS=0.2308 KS[no -r/8]=0.3614 KS[3n/8]=0.2919 KS[sqrt12]=0.1757
n=    21 r=  4.0000 mu=     7.6667 sigma= 0.8165 | item1=0.403828 item2=0.403828 | mean-mu=-0.1087 var/sigma^2=2.2421 | KS=0.2735 KS[no -r/8]=0.4041 KS[3n/8]=0.3387 KS[sqrt12]=0.1988
n=   100 r=  7.2535 mu=    38.7855 sigma= 1.4806 | item1=1.000000 item2=1.000000 | mean-mu=+0.0151 var/sigma^2=1.4075 | KS=0.1356 KS[no -r/8]=0.3388 KS[3n/8]=0.4110 KS[sqrt12]=0.1268
n=   101 r=  7.2535 mu=    38.7855 sigma= 1.4806 | item1=0.548990 item2=0.548990 | mean-mu=-0.1359 var/sigma^2=1.4075 | KS=0.1702 KS[no -r/8]=0.3700 KS[3n/8]=0.3083 KS[sqrt12]=0.1493
n=   400 r= 11.0261 mu=   153.6873 sigma= 2.2507 | item1=1.000000 item2=1.000000 | mean-mu=+0.0100 var/sigma^2=1.1915 | KS=0.0913 KS[no -r/8]=0.3143 KS[3n/8]=0.6290 KS[sqrt12]=0.1141
n=   401 r= 11.0261 mu=   153.6873 sigma= 2.2507 | item1=0.648038 item2=0.648038 | mean-mu=-0.1602 var/sigma^2=1.1926 | KS=0.1192 KS[no -r/8]=0.3401 KS[3n/8]=0.5613 KS[sqrt12]=0.1318
floating-point route:
n=   400 r= 11.0261 mu=   153.6873 sigma= 2.2507 | item1=1.000000 item2=1.000000 | mean-mu=+0.0100 var/sigma^2=1.1915 | KS=0.0913 KS[no -r/8]=0.3143 KS[3n/8]=0.6290 KS[sqrt12]=0.1141
n=   401 r= 11.0261 mu=   153.6873 sigma= 2.2507 | item1=0.648038 item2=0.648038 | mean-mu=-0.1602 var/sigma^2=1.1926 | KS=0.1192 KS[no -r/8]=0.3401 KS[3n/8]=0.5613 KS[sqrt12]=0.1318
n=  2000 r= 17.1150 mu=   760.0658 sigma= 3.4936 | item1=1.000000 item2=1.000000 | mean-mu=+0.0053 var/sigma^2=1.0927 | KS=0.0608 KS[no -r/8]=0.2905 KS[3n/8]=0.8624 KS[sqrt12]=0.1043
n=  2001 r= 17.1150 mu=   760.0658 sigma= 3.4936 | item1=0.740502 item2=0.740502 | mean-mu=-0.1842 var/sigma^2=1.0933 | KS=0.0814 KS[no -r/8]=0.3093 KS[3n/8]=0.8390 KS[sqrt12]=0.1163
n= 10000 r= 26.0020 mu=  3774.9207 sigma= 5.3076 | item1=1.000000 item2=1.000000 | mean-mu=+0.0026 var/sigma^2=1.0494 | KS=0.0404 KS[no -r/8]=0.2754 KS[3n/8]=0.9826 KS[sqrt12]=0.0974
n= 10001 r= 26.0020 mu=  3774.9207 sigma= 5.3076 | item1=0.812523 item2=0.812523 | mean-mu=-0.2028 var/sigma^2=1.0497 | KS=0.0555 KS[no -r/8]=0.2897 KS[3n/8]=0.9799 KS[sqrt12]=0.1057
n= 40000 r= 37.0012 mu= 15052.4203 sigma= 7.5528 | item1=1.000000 item2=1.000000 | mean-mu=+0.0013 var/sigma^2=1.0303 | KS=0.0286 KS[no -r/8]=0.2653 KS[3n/8]=0.9995 KS[sqrt12]=0.0936
n= 40001 r= 37.0012 mu= 15052.4203 sigma= 7.5528 | item1=0.860471 item2=0.860471 | mean-mu=-0.2150 var/sigma^2=1.0304 | KS=0.0399 KS[no -r/8]=0.2761 KS[3n/8]=0.9995 KS[sqrt12]=0.0994
leg 2 (exact and float routes agree): pass
leg 3 (items 1 to 3 against M_n, with controls): pass
RESULT: PASS
```

Reading. With the claim's normalization the Kolmogorov distance falls along each
parity ($0.091$, $0.061$, $0.040$, $0.029$ along even $n$ from $400$ to
$40000$), at about the rate $1/\sigma_n$ that a lattice variable allows. The
three altered normalizations do not converge: without the term $-r_n/8$ the
distance heads to $2\Phi(0.306)-1=0.241$, with the centering $3n/8$ it heads to
$1$, and with the scale $r_n/\sqrt{12}$ it heads to
$\sup_t|\Phi(\sqrt2\,t)-\Phi(t)|=0.083$. In even degree $M_n$ gives the event of
item 1 probability exactly $1$. In odd degree it gives it $r_n/(r_n+6)$ to five
digits. The thresholds of leg 3 (monotone along each parity; each control worse
than twice the true distance at the largest degree) were written before the
first run and were not changed after it. At $n\le101$ the altered scale does
better than the true one, as the output shows; the leg tests the controls at the
largest degree only.

## Strongest attack

The strongest attempt to show "in part" aimed at the exponent of $3$. The
Formulation asks for a law for "the exponent of each" prime. Only the prime $2$
has a Lean term for its exponent, and item 2, the target that the Covers
paragraph credits with the set of primes, leaves the exponent of $3$ free: every
order $3^j2^k$ with $j,k\ge1$ lies in its event in odd degree. If nothing else
fixed $j$, the claim would answer the question for the prime set and for the
prime $2$ only, and "in part" would be the finding. The attack fails because
item 1 fixes the odd part of the order to exactly $c_n$, with probability
tending to $1$ (Weakest step 1), and the Covers paragraph credits item 1 with
exactly this.

A second attempt aimed at "limit law" itself: that item 3 leaves its
normalization open through an existential $r_n$, or allows a degenerate limit,
or that one of the terms of $\mu_n$ is idle so that the item's form hides a
simpler law. It fails by Weakest steps 2 and 3: $r_n$ is forced, $\sigma_n\to
\infty$, and the controls show that each term is needed.

A third attempt aimed at the content of the answer in odd degree. In the model
the limit of items 1 and 2 is approached only at the rate $n^{-1/4}$: at
$n=40001$ the model still gives probability $0.14$ to orders that are pure
powers of $2$. This shows what "without rates" leaves unsaid. It does not show a
failure: the Formulation asks for limit laws, the limit is as stated, and the
Covers paragraph says that rates are not addressed.

## Premises

**Consumed corpus claims: none.** The Claim and Covers paragraphs name no native
corpus claim, and none was found consumed. The Formulation points to the page of
Problem 1162 for the meaning of "statistical theorem"; that is context for a
reading that is not under review, the page was not read, and it is not a ledger
row. No claim ledger was read.

**Explicit assumptions, taken as given and not reviewed.**

1. The supplied Lean files are the files of the external repository named above
   at its named commit. A separate mechanical record compares them.
2. Each Lean target states the item of the Claim paragraph that the assignment's
   table pairs it with. The earlier review examined this. No mismatch was met:
   in reading the targets for the Restatement, each agreed with its item.

Further premises: that the seven theorems are proved, which the separate
mechanical record of the build and the kernel covers; and the theorem of Erdős
and Turán as sentence 12 states it, which the assignment places outside the
review.

**Lean declarations relied on, with reading depth.**

- `Challenge.lean`: `Erdos1163.fraction`, `goodOrder`, `exponentCenter`,
  `attainableOrders`, `logCount`, `orderModelProbability`, and the seven
  targets. Read in full, definitions unfolded to imported names.
- `Solution.lean`: the seven statements. Read side by side with those of
  `Challenge.lean`; they agree as text. Proof terms seen, not audited.
- `Erdos1163/Statement.lean`: the five repeated definitions agree as text with
  those of `Challenge.lean`.
- `Erdos1163/PalomarOrderModel.lean`: `orderModelProbability` agrees as text
  with the definition in `Challenge.lean`. The theorem
  `orderModelProbability_eq_configuration` was seen; it is outside the seven
  targets.

**Mathlib declarations relied on** (paths relative to the Mathlib source root;
each read at its definition and the lemma named, not further):

- `Mathlib/SetTheory/Cardinal/Finite.lean`: `Nat.card`,
  `Nat.card_eq_fintype_card`, `Nat.card_pos_iff`.
- `Mathlib/Data/Nat/PrimeFin.lean`: `Nat.primeFactors`, `Nat.mem_primeFactors`.
- `Mathlib/Data/Nat/Factorization/Defs.lean`: `Nat.factorization`,
  `Nat.support_factorization`, `Nat.primeFactorsList_count_eq`.
- `Mathlib/Probability/Distributions/Gaussian/Real.lean`: `gaussianReal`,
  `gaussianPDF`, `gaussianPDFReal`.
- `Mathlib/Data/Set/Card.lean`: `Set.ncard`, `Set.encard`.
- `Mathlib/Algebra/Group/Subgroup/Defs.lean`: `Subgroup`.
- `Mathlib/Logic/Equiv/Defs.lean`: `Equiv.Perm`.
- `Mathlib/LinearAlgebra/Dimension/Finrank.lean`: `Module.finrank`.

No file of the Lean core source was read. No batch order applies.

**Points that only compiling would settle.** That the literals `{2}` and
`{2, 3}` of item 2 elaborate as finite sets of natural numbers; which instances
the local `AddCommGroup (ZMod 2)` instance in `orderModelProbability` selects
for the module structure and for `Module.finrank`; that the definitions of
`Challenge.lean` and of the development's modules are equal after elaboration
and not only as text; and that `Solution.lean` proves the statements of
`Challenge.lean` with the permitted axioms only. The mechanical record is the
place for all four.

## Difference from the first cycle

The first cycle compared the targets with the Claim paragraph and with result
pages, tested Lean conventions, the existential $r_n$, vacuity, small degrees of
$M_n$, and the Covers paragraph of that time. This cycle's attacks, and why each
is not one of those:

1. **Comparison with the Formulation, clause by clause** (Finding A). The
   Formulation was not in the first cycle's subject. The comparison is against a
   different text with different clauses ("each counted once", "the exponent of
   each", "limit laws as $n\to\infty$"), not against the Claim items (first
   cycle, attack 1) or a list of three readings (attack 11). The unfolding of
   the definitions that it needs is in the Restatement and is not counted.
2. **Coverage of the factorization** (Finding B, Weakest step 1, Strongest
   attack). Every coordinate of the factorization, in each parity, was searched
   for one with no law. The first cycle did not test the targets against a list
   of what an answer must contain.
3. **Joint law from the marginals** (Finding B). A derivation that the items
   give the joint limit law of the whole factorization. Not attempted before.
4. **Parity subsequences** (Finding A, choice 8; Finding B). Whether "as
   $n\to\infty$" holds along all $n$ or only along each parity, tested on
   $\Pr_n(3\mid|H|)$. The first cycle's filter check (attack 2) asked whether
   the Lean limit is the usual one, not whether a parity-free law exists.
5. **Restatement or answer** (Finding B). Whether item 4 only renames the
   unknown law, tested by what $M_n$ is defined from and by evaluating it at
   large degree.
6. **Large-degree evaluation of $M_n$ against items 1 to 3, with negative
   controls** (Weakest step 3, Computation). A different primitive from the
   first cycle's hand evaluation in small degrees (attack 4), which compared the
   model with the actual subgroups to learn what it counts. This one never looks
   at actual subgroups; it tests the constants of item 3 and the events of items
   1 and 2 against the law of item 4, to $n=40001$, by two arithmetic routes.
7. **Necessity of the normalization** (Weakest step 2, controls). Whether each
   term of $\mu_n$ and the constant of $\sigma_n$ is needed. The first cycle
   asked whether $r_n$ is free (attack 3), not whether the centering could be
   simpler.
8. **Support against law** (Finding B, sentence 10). Items 1, 3 and 5 combined
   to show that the typical orders are a vanishing share of $D_n$, which is why
   items 5 to 7 lie outside the question as read.
9. **The rewritten Covers paragraph, sentence by sentence.** The paragraph the
   first cycle attacked (attack 10) has been rewritten, so its sentences are new
   surfaces. The method for sentence 11, invariance under replacing $D_n$ by a
   set of the same size, was not used before.

Two overlaps are disclosed and not counted as attacks. That item 2 follows from
items 1 and 3 (since $\mu_n/\sigma_n\to\infty$ forces $\Pr_n(v_2=0)\to0$) is
close to the derivation in the first cycle's attack 10. The uniqueness of $r_n$
in Weakest step 2 answers the same question as its attack 3; it is here because
the non-degeneracy argument needs it.

No structurally different attack was found for the comparison of
`Solution.lean` with `Challenge.lean`: without a compiler it can only be read,
which the first cycle did. It is recorded under Premises and not as an attack.

## Assignment defects and limits

- Sentences 13 and 14 of the Covers paragraph quote the external repository's
  `formalization.yaml` and README. The assignment forbids both files, so those
  two clauses could not be checked. The assignment does not list them among what
  is not the claim.
- The Formulation leans on the page of Problem 1162 for "statistical theorem".
  That page is outside the read set. The findings are against the Formulation's
  own words.
- The exposure recorded under "Subject and independence".

No consumed ledger row was found omitted.

## Verdict and grading

**Verdict: refutation-failed.**

Finding A is that the Lean targets state the Statement's property in the reading
the claim fixes. Finding B is **yes**: items 1 to 4 give limit laws for the set
of primes that divide the order and for the exponent of each, in both parities.
The Covers paragraph survived the attacks: no sentence was found false of the
targets, and none claims more than they give.

Limitations.

- Nothing was compiled. The verdict is about the statements as read, on the
  premises listed.
- The verdict is relative to the Formulation. It says nothing on whether the
  Formulation is the right reading of the Statement, and nothing on the other
  two readings.
- Two clauses of the Covers paragraph, on `formalization.yaml` and on the
  README, were not checked.
- The two replacements offered for sentences 5 and 9 are improvements in
  precision. The verdict does not depend on them.
- The answer carries no rates. In the model the odd-degree limit of items 1 and
  2 is approached at the rate $n^{-1/4}$; the numbers given are facts about
  $M_n$ only.
- The computation tests consistency of items 1 to 3 with the law of item 4. It
  is not evidence for any of the seven theorems.

The grading is the grader's.
