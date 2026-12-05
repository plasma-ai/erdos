---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 1163 targets"
desc: |
  The reviewer's report of 2026-12-05 on whether the seven Lean targets of the
  Problem 1163 formalization say what the claim page and the two result pages
  say: verdict refutation-failed, the claim partial, with a finding on each
  target and each Covers sentence and two proposed changes to Covers.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Statement-fidelity review of the Problem 1163 targets

***

## Subject and independence

I examined the frozen statements on 2026-12-05 UTC as an independent
reviewer. I had a fresh context, took no part in writing the claim, the
problem page or the Lean development, and had seen none of their authors'
working context. I compared the seven theorem types with the Claim, Covers
and two result-page extracts. The comparison uses actual subgroups of a
labelled symmetric group, uniform counting measure on those subgroups, and
one count per distinct integer in the order set.

The corpus subject paths are relative to the source card directory
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/`.

- `evidence/assets/statement_fidelity/mathematical_subject.md`
- `evidence/assets/statement_fidelity/Challenge.lean`

The freeze is 2026-12-05T05:47:42Z. I read both supplied copies in full.
The filing path under the same card is
`evidence/verify/statement_fidelity/review.md`. The frozen subject
includes the Statement, the source card's three readings, the Claim and
Covers of `wiki/problems/group_theory/E1163/claims/2026_12_05_plasma_ai.md`,
and the sections from `uniform_subgroup_order_laws.md` and
`distinct_order_count.md` of that source card. The frozen text stayed
unchanged throughout the examination.

The external source is `plasma-ai/erdos-1163` at
`80c3d80830119affc30399d66dcc2e5b91eec7b9`, with Lean and Mathlib
`v4.35.0`. My allowed and actual reading comprised the assignment,
the two frozen files, the four external files below, the specified rule
pages, and the relevant pinned library source listed under Premises.

- The external `Challenge.lean` and the frozen copy agree byte for byte.
  I read the seven signatures in `Solution.lean`, the repeated definitions
  in `Erdos1163/Statement.lean` and `Erdos1163/PalomarOrderModel.lean`,
  and the latter file's configuration-law lemma statement. Proof lines
  visible alongside these declarations played no part in the review.
- I read `docs/verification.md` in full. In `docs/anatomy.md` I read
  “Tiers” and “Problems and claims”. In `docs/lean_authoring.md` I read
  “Statement fidelity and data discipline” and “Statement fidelity and
  validation”. All three rule pages were read at the assignment's freeze.
- I received no excluded communication or search material. I followed no
  links and consulted no other project module, README, paper, ledger,
  comparator configuration, mechanical receipt or prior review.

**Assignment defect.** Section 3.2 describes a built tree and section 3.5
offers compilation. The supplied tree is unbuilt and the pinned Lean
toolchain is unavailable here. The review is by source inspection and
mathematical deduction. The elaboration checks this leaves to a built tree
are specified under Premises. All independent reasoning is in this report.

## Restatement

### Objects, counts and limits

`Equiv.Perm (Fin n)` is the group of bijections of the labelled set
$\{0,\ldots,n-1\}$, with multiplication given by composition.
`Subgroup` carries a subset closed under the group operations and
containing the identity. Equality of carriers gives equality of subgroups.
Conjugates with different carriers count separately. The type denoted by
`H` in `Nat.card H` consists of the elements of that carrier.

Let $\mathcal S_n$ be this finite set of subgroups. `fraction n P` is
$\#\{H\in\mathcal S_n:P(H)\}/\#\mathcal S_n$, with both counts cast to
the reals before division. The numerator counts a subtype, with one entry
per satisfying subgroup. There are finitely many subsets of $S_n$.
The trivial subgroup belongs to $\mathcal S_n$, and every member
contains the identity. Both $\#\mathcal S_n$ and $|H|$ are positive.

Write $R=\lfloor n/2\rfloor$. Division in `n / 2` is natural-number
division, including inside the cast in `exponentCenter`. Remainder modulo
two selects $c_n=1,\ Q_n=\{2\}$ in even degree and
$c_n=3,\ Q_n=\{2,3\}$ in odd degree. `goodOrder n m` asks for a
natural $k$ with $m=c_n2^k$, including $k=0$. For $m=|H|>0$,
`m.primeFactors` is the finite set of primes dividing $m$.
`m.factorization 2` counts occurrences of 2 with multiplicity. It gives
$v_2(m)$, including $v_2(1)=0$.

`attainableOrders n` is the range $D_n$ of $H\mapsto |H|$ on
$\mathcal S_n$. Range membership is existential, so repeated values
contribute one integer. The range is finite and contains 1. Cosets of
$H$ partition $S_n$ into blocks of size $|H|$, so $|H|\mid n!$.
`logCount n` is $\log |D_n|$, using `Set.ncard`, the natural-to-real
cast, and `Real.log`, the natural logarithm on positive inputs.

`Filter.Tendsto` from `atTop` to `𝓝 x` here means that every real
neighborhood of $x$ contains the sequence for all sufficiently large
natural $n$. `∀ᶠ n in atTop` means that some $N$ works for all
$n\ge N$. The target topology is on the reals, including after conversion
of a Gaussian probability to a real. All limits run through all degrees.

### The finite model

In `orderModelProbability` the nested pair is
`((((b, v), a), e), s)`. Reading its projections from left to right gives
`p.1.1.1.1`, `p.1.1.1.2`, `p.1.1.2`, `p.1.2` and `p.2`. The four
natural coordinates come from `Finset.range (R + 1)`. The Boolean comes
from `Finset.univ` and `Bool.toNat` sends false to 0 and true to 1.
The product and filter retain exactly the profiles satisfying

$$
  a+2(b+v)+s+4e=R,\qquad s=1\ \Longrightarrow\ n\text{ is odd}.
$$

The equation already bounds each natural coordinate by $R$. Odd degree
permits either marker when the equation allows it. The docstring calls
$b,v,a,e$ the dihedral, Klein, two-point and eight-point orbit counts
and $s$ the three-point marker. The formula uses just these coordinates.
The local function `w d k` is $(1/d)^k/k!$ in the reals. Multiplying at
the five indicated coordinates gives

$$
  w_p=\frac{(1/8)^b}{b!}\frac{(1/24)^v}{v!}
      \frac{(1/2)^a}{a!}\frac{(1/384)^e}{e!}(1/6)^s .
$$

The `letI` takes the additive commutative group from the ring on `ZMod 2`
by `Ring.toAddCommGroup`. Its underlying set is `Fin 2`, with addition
and multiplication modulo 2. Primality of 2 supplies the field structure.
Scalar multiplication on `Fin R → ZMod 2` is coordinatewise field
multiplication. Thus `U` is the set of linear subspaces of
$\mathbb F_2^R$. It is finite as a collection of subsets of a finite
space, and contains the zero subspace. For $u\in U$,
`Module.finrank (ZMod 2) u` is the dimension of the carrier of $u$.
Every independent set in that carrier has size at most $R$.

For each profile, give every $u\in U$ equal mass, and assign it the
natural number $m_p(u)=2^{\dim u+b+e}3^s$. For an arbitrary
$A\subseteq\mathbb N$ the two finite sums in the definition give

$$
 M_n(A)=
 \frac{\sum_p w_p\,\#\{u\in U:m_p(u)\in A\}/\#U}{\sum_p w_p}.
$$

Every weight is positive, including that of $(0,0,R,0,0)$, which is
admissible in every degree. Hence the two divisions define a probability
law. In particular $M_n(\varnothing)=0$ and $M_n(\mathbb N)=1$.

### The seven propositions in mathematical terms

Use $P_n$ for the probability given by `fraction` and put
$f(n)=\sqrt{n/\log n}$ in degrees $n\ge2$.

1. The probability that $|H|$ belongs to
   $\{c_n2^k:k=0,1,\ldots\}$ tends to one.
2. The probability that the set of primes dividing $|H|$ equals
   $Q_n$ tends to one.
3. There exists one real sequence $r$ such that, for each $n\ge2$,
   $r_n>0$ and $R=r_n/2+r_n^2/3+r_n^4/96$. Put
   $\mu_n=3R/4+r_n^2/24-r_n/8$, the value of `exponentCenter n (r n)`,
   and $\sigma_n=r_n/\sqrt{24}$. For each real $t$,

   $$
      P_n\{(v_2(|H|)-\mu_n)/\sigma_n\le t\}\longrightarrow\Phi(t).
   $$

   The parameters of `gaussianReal 0 1` are real mean zero and
   nonnegative real variance one. Its density is $e^{-x^2/2}/\sqrt{2\pi}$.
   `Set.Iic t` is $(-\infty,t]$.
   The measure of this set is finite, so `ENNReal.toReal` gives its usual
   real probability. Both sides use the closed lower tail.
4. For each real $\varepsilon>0$ there exists $N$ such that for every
   $n\ge N$ and every $A\subseteq\mathbb N$,
   $\lvert P_n\{|H|\in A\}-M_n(A)\rvert<\varepsilon$.
5. For some natural $N$, for every $n\ge N$,
   $((\log 2)^2/4)f(n)\le\log |D_n|$.
6. There is a real $C>0$ and then a natural $N$ such that for every
   $n\ge N$, $\log |D_n|\le C f(n)$.
7. For some natural $N$, for every $n\ge N$,
   $\log |D_n|\le125 f(n)$.

## Findings on the numbered questions

### 1 and 2. Correspondence and reading, target by target

All names in this list are in namespace `Erdos1163`. The first four rows
compare with the like-numbered order laws. The last three compare with
distinct-order bounds 1, 2 and 3 respectively.

1. `uniform_subgroup_order` agrees with Claim 1 and its result page.
   It answers the order-form question under reading 1 by a probability
   limit. On this event in odd degree the factor of 3 occurs exactly once.
2. `uniform_subgroup_prime_factors` agrees with Claim 2 and its result
   page. It answers the prime-support question under reading 1 by exact
   set equality with high probability. In $S_9$, two disjoint 3-cycles
   and a disjoint transposition generate a subgroup of order 18. Its
   prime set satisfies item 2's predicate and its order fails item 1's.
3. `uniform_subgroup_exponent_gaussian` agrees with Claim 3 and its result
   page. It answers a distributional question under reading 1. The same
   sequence works for every real threshold. Convergence is pointwise in
   the threshold.
4. `uniform_subgroup_order_total_variation_model` agrees with Claim 4 and
   its displayed finite law on the result page. It answers reading 1 at
   the level of the whole order law by approximation to a moving model.
   One threshold works for all order events, including events varying
   with $n$.
5. `distinct_order_count_lower` agrees with Claim 5 and its result page.
   It gives reading 2 an eventual lower bound on the logarithm of the
   number of distinct orders.
6. `distinct_order_count_upper` agrees with Claim 6 and its result page.
   It gives reading 2 an eventual upper bound on the same quantity, with
   one positive constant independent of degree.
7. `distinct_order_count_upper_explicit` agrees with Claim 7 and its
   result page. It bounds the same quantity in reading 2 with the fixed
   upper constant 125. Taking $C=125$ recovers item 6.

The four laws give no convergence rate. Item 4 states neither an exact
finite-degree equality of laws nor a limiting law for $M_n$ itself.
The three cardinality estimates give no criterion for membership in $D_n$.
None of the seven uses randomly sampled generators.

### 3. “Positive power of two”

On the usual positive-exponent reading the module summary says $k\ge1$.
`goodOrder` says $k\ge0$. At even $n$ the trivial subgroup witnesses
the difference. At odd $n\ge3$ the cyclic subgroup of a 3-cycle does so.
If “positive” refers only to the value of the power, $2^0=1$ is already
positive. On the positive-exponent reading the summary still follows from
items 1 and 2 together. Their intersection has probability tending to one
by the union bound on their complements. There the order has the stated
form and 2 divides it, forcing $k\ge1$. The wording changes no theorem.

### 4. The Erdős–Turán comparison

Let $E_n$ be the set of distinct element orders. The supplied account
of Erdős and Turán (1968, Theorem I) gives
$\log |E_n|\sim (2\pi/\sqrt6)f(n)$. For each permutation $g$ its
order is $|\langle g\rangle|$, so $E_n\subseteq D_n$.
For every fixed $c<2\pi/\sqrt6$ the asymptotic implies eventually
$\log |D_n|\ge\log |E_n|\ge c f(n)$. It need not give the endpoint
inequality by itself. In particular $(\log 2)^2/4<1/4<2\pi/\sqrt6$.
Item 5 supplies a Lean lower-bound statement for subgroup orders with this
smaller constant. It adds no numerical improvement to that consequence.
This comparison uses the theorem as reported in the frozen result page.

### 5. Choices, small degrees and conditions

Positivity and the saddle equation are obligations on an existential
witness. For $n\ge2$ they uniquely fix it, as derived below. Only
$r_0,r_1$ are free. Either scale could vanish there. Real division by
zero returns zero in Lean and changing a finite prefix preserves a limit
at `atTop`. For $n\ge2$ both scale and $\log n$ are positive.

At $n=0,1$ the permutation group and its sole subgroup have order one.
The item 1 probabilities are respectively 1 and 0, and both item 2
probabilities are 0. In both degrees $R=0$, the sole profile has five
zero entries, and the zero-dimensional space has one subspace. Both order
laws in item 4 then put mass one at 1. Also $D_n=\{1\}$ and
`logCount n` is zero. Lean gives $\log 0=\log 1=0$, real $n/0=0$
and $\sqrt{0}=0$. The count bounds may take their thresholds at least 2.

The local group instance is an explicit projection of existing structure.
It binds no algebraic parameter for the user to choose. The positivity
condition on $\varepsilon$ in item 4 is the usual limit quantifier.
All seven results are unconditional in their stated scope. The
order-decomposition hypothesis and the estimates on finite simple groups
mentioned on the result page occur in none of their signatures.

### 6. Hidden assumptions

I found none. `Nat.card` and `Set.ncard` give zero on infinite inputs,
and `Module.finrank` gives zero at infinite rank. Here all the counted
types are finite, each subspace has finite rank, each subgroup order is
positive and the order range is inhabited. Both model denominators are
positive. An arbitrary set $A$ requires only membership in a counted
subtype. The finite support makes every such event meaningful.

### 7. Coverage and the seven sentences of Covers

1. The open-ended Statement and the three proposed readings are supported
   by the Statement and Readings extracts. The sampling rule and the
   history of those readings are distinct facts. Lean fixes the former
   for items 1–4. The discussion attribution comes from the source card.
2. The description of items 1–4 agrees. “Parity class” refers to the form
   selected by the parity of the degree. The order itself is even with
   high probability in both parities by item 2. The seven targets give
   the formula for $M_n$ and its comparison with the actual law. A
   second characterization by uniform labelled configurations belongs
   to a separate lemma.
3. The sentence about 1 and 3 is accurate about the stated high-probability
   events. The parity branches matter. At $n=1$ the numerical predicate
   accepts 3 although the sample contains no subgroup of order 3.
   Items 3 and 4 each also imply that the probability of these orders
   tends to zero. This defeats any exclusivity claim about implications.
   The word “event” and the result page's parity-specific explanation
   support the direct-event reading. An exact edit follows.
4. Items 5 and 7, beyond the larger of their thresholds, put
   $\log |D_n|/f(n)$ between two strictly positive constants. This
   proves the order of magnitude claimed. The seven give neither a
   limiting coefficient nor optimality of either constant. The three
   bounds identify no particular divisor as a subgroup order.
5. The 1968 attribution and element-order asymptotic are external context.
   The stated comparison follows by cyclic subgroups as in question 4.
6. Inspection supports the absence of a random-generator law from the
   seven targets. The README attribution is supplied context. The
   additional assertion about *every* Lean file in the repository extends
   beyond both the targets and the authorized four-file inspection. Its
   truth is unverified here. An exact edit follows.
7. **Partial** is the correct scope against the problem's Statement. The
   first reading gets statistical laws, including approximation uniformly
   over all order events. The second gets bounds on size. The third has
   no target. The problem page selects no single sampling rule.

### Exact wording changes

**Covers, sentence 3, as filed**

> Item 1 allows the zeroth power of $2$, so its event includes the orders
> $1$ and $3$; only item 2 excludes them.

**Replacement**

> Item 1's order predicate allows $1$ in even degree and $3$ in odd degree,
> and item 2 explicitly excludes both from its event of probability tending
> to $1$.

**Covers, sentence 6, as filed**

> No item bears on the third reading, the order of the subgroup generated
> by a few random permutations: the repository's README answers it from
> Dixon's theorem of 1969, and no Lean file of the repository states it.

**Replacement**

> None of the seven Lean targets states an order law for the subgroup
> generated by a few random permutations. The source attributes its answer
> for that sampling rule to an application of Dixon's theorem of 1969 in
> the repository's README.

## Checklist

### Erdős-specific items

1. **Quantifiers and scope.** Faithful. Items 1–3 take limits on all
   natural degrees, item 4 has one eventual quantifier before all sets,
   and items 5–7 assert weak inequalities beyond a threshold. The two
   free initial saddle values and the parity exceptions are accounted for.
2. **Circularity.** Clear in the statements and their definitions. Each
   side is defined using groups, counts, functions or a measure without
   invoking the conclusion. Proof-level circularity or induction lies
   outside the commission.
3. **Model and convention changes.** Faithful. The actual subgroup law
   occurs on the left of item 4. The right is a separately normalized
   mixture. Their relation is precisely the theorem's conclusion.
4. **Finite and statistical overreach.** Clear. Uniform probability is
   an exact finite ratio. The small-degree checks below test which
   objects the formulas count. No sampling inference enters the review.
5. **Uniformity.** Faithful. Item 3's threshold in degree can depend on
   the real test point and the tolerance. Item 4's can depend on the
   tolerance and works for every set. The constants in items 5–7 are
   independent of degree.
6. **Extremal conclusions.** Faithful. The supremum over order events is
   attained for each degree by a subset of finite support. The rank of a
   subspace is bounded and attained by a basis. The two count constants
   are bounds in the stated logarithmic units, with no extremizer or
   sharp constant asserted.
7. **Consequences and composition.** Supported in the mathematical scope
   specified in the seven Covers findings. The intersection of the first
   two events, the cyclic-subgroup inclusion and the common eventual
   threshold for the count bounds justify the stated consequences.
   The repository-wide absence assertion exceeds the inspected material.
8. **Computation.** Inapplicable as an evidence leg. All examples and
   inequalities here are hand deductions from the displayed inputs.
9. **Reproduction.** Inapplicable as a computational rerun. No numerical
   certificate, executable check or stored success result supplies this
   verdict. The unavailable compilation is recorded separately.
10. **Source and verdict fidelity.** The seven signatures, their repeated
    definitions and both result extracts agree at the stated reading
    depth. Historical attributions remain attributed. The verdict covers
    the statement comparison alone.

### Shared canonical failure modes

1. **“Almost all” upgraded to “all.”** Clear. Exceptional subgroups can
   occur in every degree under the probability limits.
2. **Induction presupposing termination.** Inapplicable to these
   definitions and the independent deductions. No proof by induction is
   offered for an asymptotic assertion here.
3. **Probabilistic or averaging heuristics as proofs.** Clear. The
   profile weights define a finite measure. Approximation of the actual
   law is a separate assertion in item 4.
4. **Circular use of an equivalent statement.** Clear at statement level.
   The definitions of the subgroup law, the model and the order range
   can each be evaluated mathematically without any of the seven laws.
5. **Exceptional sets dropped.** Clear on the explicit-event reading.
   The zeroth powers survive item 1. The complement of either of the
   first two events may have positive probability at finite $n$.
6. **Finite checks beyond base-case coverage.** Clear. Examples in small
   degree distinguish conventions and give no evidence of a rate or limit.
7. **Relaxed or averaged convergence substituted for actual objects.**
   Clear. Items 1–3 use actual subgroups, item 4 compares both laws, and
   items 5–7 use the range over actual subgroups.

### Shared named patterns

1. **Model-class transport instead of entailment.** Inapplicable to
   classification of axiom systems here. The transfer actually used for
   item 4 holds for every order event by its explicit quantifiers.
2. **Uniformity over an infinite family from finitely many instances.**
   Clear. The eventual bound ranges over the full power set, and the
   count inequalities quantify over the whole tail of the degree sequence.
3. **Extremal claims in the claim's own units.** Satisfied. The event
   supremum uses a difference of probabilities. The count comparison
   uses $\log |D_n|/f(n)$. No sharpness follows from a slack bound.
4. **Consequence sentences as claim surfaces.** Checked individually in
   question 7. The strongest attack below tests the possible exclusivity
   reading of Covers 3.
5. **Hypotheses carried by quantified arguments.** Satisfied. Subgroup
   and subspace inventories are finite and inhabited, and the positive
   saddle exists for every required degree.
6. **Composition inherits unproved premises.** Clear for fidelity. The
   1968 comparison uses exactly the quoted asymptotic and an elementary
   inclusion. No deduction for random generators is needed by any target.
7. **Reproducibility notes as claims.** Inapplicable. The reviewed Claim
   and Covers give no run command or claimed check total.
8. **Verifier quotations as claims.** Inapplicable. The mathematical
   subject quotes no verifier judgment in support of the seven statements.
9. **Verdict words spelled in full.** Satisfied in the verdict below.
10. **Certified-bracket functions fail loudly.** Inapplicable. The saddle
    root follows from strict monotonicity and continuity. No numerical
    root finder, enclosure or iteration cap is involved.
11. **A harness leg with no failing input.** Inapplicable. No harness is
    an evidence leg. The different finite laws calculated below could
    distinguish a reversed implication or an unintended quotient.
12. **A gate reading cached results.** Inapplicable. This review relies
    on source definitions and deductions and cites no gate result.

## Weakest steps

1. **Is there freedom to fit a Gaussian after seeing the data?**
   Set $F(x)=x/2+x^2/3+x^4/96$. On $[0,\infty)$ it is continuous
   and strictly increasing, $F(0)=0$, and $F(x)\to\infty$.
   Each $R\ge1$ therefore has one and only one positive preimage.
   Even and odd degrees with the same $R$ have the same forced value.
   The existential precedes every $t$ and every subgroup event.
   Moreover $r_n\to\infty$ and $r_n\le(96R)^{1/4}$, so
   $\sigma_n\to\infty$ and $\mu_n=3R/4+O(\sqrt R)\sim3n/8$.
   These last asymptotics are deductions from the equation, outside the
   explicit conclusions of item 3.
2. **Could the model count the wrong objects?** At $n=3$ we have $R=1$.
   Its profiles have either $a=1,s=0$, of weight $1/2$, or
   $a=0,s=1$, of weight $1/6$. All other coordinates vanish.
   The two subspaces have dimensions 0 and 1. Consequently $M_3$
   assigns $3/8$ each to 1 and 2, and $1/8$ each to 3 and 6.
   Requiring $s=1$ whenever the degree is odd would erase the first
   two masses. In the actual $S_3$, three of the six subgroups have
   order 2. Counting conjugacy classes would give $1/4$ in place of
   $3/6$. These values distinguish the two laws and the sampling unit.
   At $n=4,\ R=2$ the single-$b$, single-$v$, and $a=2$ profiles
   have weights $1/8,1/24,1/8$.
   Only the last two permit order 1, each at the zero subspace, one of
   five subspaces. Thus $M_4(\{1\})=(1/24+1/8)/(5\cdot7/24)=4/35$.
   This distinguishes the $b$ and $v$ terms in the order exponent.
3. **Does the event quantifier really give total variation?** At fixed
   $n$ both laws have finite support. Write $d_m$ for their signed
   mass difference at $m$. The total is zero, and the event consisting
   of $m$ with $d_m>0$ attains the maximum absolute difference,
   $\sum_{d_m>0}d_m=\tfrac12\sum_m|d_m|$. Thus the single threshold
   for all $A$ gives convergence of this very maximum to zero.
   A threshold allowed to depend on $A$ would have different scope.

## Strongest attack

I tried to refute “only item 2 excludes them” using item 4 alone. Take
$A=\{1,3\}$. The exponent $\dim u+b+e$ must be zero for a model
order to lie in $A$. In particular $u$ must be the zero subspace.
For each profile the conditional probability is at most $1/\#U$,
and averaging positive weights preserves that bound. The spans of the
first $j$ coordinate vectors for $0\le j\le R$ give $R+1$
different subspaces. Hence $M_n(A)\le1/(R+1)\to0$. Applying item 4
to this fixed event gives $P_n\{|H|\in A\}\to0$ without item 2.

Item 3 gives a second deduction. From the saddle equation,

$$
 \frac{\mu_n}{\sigma_n}
 =\sqrt{24}\left(\frac14+\frac{7r_n}{24}+\frac{r_n^3}{128}\right)
 \longrightarrow\infty .
$$

For any fixed $t$, an order with $v_2=0$ eventually satisfies the
normalized lower-tail inequality at $t$. Hence
$\limsup_n P_n\{v_2(|H|)=0\}\le\Phi(t)$. Sending $t$ to $-\infty$
shows that the probability of an odd order tends to zero.

These deductions defeat exclusivity of *implication*. The sentence in
context compares the explicit high-probability events of items 1 and 2.
Only the latter directly requires a factor of 2 in both parities. An
asymptotically negligible order can still occur. The trivial subgroup
exists in every degree and a 3-cycle exists in every degree at least 3.
The suggested edit states the event comparison unambiguously.

## Premises

I take as given that the supplied Lean files are the named external
repository's files at the specified external commit, as required by the
assignment. I inspected the `Erdos1163` definitions `fraction`,
`goodOrder`, `exponentCenter`, `attainableOrders` and `logCount` in both
`Challenge.lean` and `Erdos1163/Statement.lean`. The defining expressions
match. The full expression for `orderModelProbability`, including the
local instance, recurs in `Erdos1163/PalomarOrderModel.lean`.
`Solution.lean` gives all seven types listed in findings 1 and 2 with the
same binders, predicates, constants and limits as `Challenge.lean`. The
separate `Erdos1163.orderModelProbability_eq_configuration` identifies the
model probability with a configuration probability. Item 4's signature
mentions only the model formula and the actual subgroup probability.

No corpus claim is consumed. There is no live standing, pending premise,
batch order or earlier review cycle to reconcile. The 1968 theorem is
used at the statement level solely for the comparison in question 4.
The attribution to Dixon in the frozen account supplies context for
question 7. Neither literature proof nor the external development's proof
dependencies were audited. The permitted axiom list and comparator
selection reported on the result pages belong to the mechanical record.

### Pinned source register

I read the following defining equations, structure fields and lemma
statements at `v4.35.0` to identify the imported interfaces. The reading
depth for lemmas is their statement specialized as indicated. The
finiteness, normalization and limit deductions in the report are
independent mathematical arguments.

**Lean core.** Paths are relative to the core source root.

- `Init/Prelude.lean` defines `Nat`, `Nat.div`, `Nat.mod`, `Fin`,
  `Bool`, `Prod` with its two projections, and `Subtype`. These fix the
  labels, integer quotient and remainder, nested pairs and counted types.
- `Init/Data/Nat/Div/Basic.lean` gives `Nat.div_add_mod`. At divisor 2
  the quotient is $R$ and the remainder is 0 or 1.
- `Init/Data/Bool.lean` defines `Bool.toNat` and gives `toNat_false` and
  `toNat_true` in that namespace.
- `Init/Data/Fin/Basic.lean` defines `Fin.add` and `Fin.mul` by reduction
  modulo the size. Here the size is 2.

**Mathlib.** Prefix each relative path below with `Mathlib/`. Names sharing
a namespace in an entry are given relative to it where clear.

- `Logic/Equiv/Defs.lean` defines `Equiv` and `Equiv.Perm`.
  `Algebra/Group/End.lean` gives `Equiv.Perm.permGroup` and `mul_apply`.
  `Data/Fintype/Basic.lean` gives `Fin.fintype` and
  `Data/Fintype/Perm.lean` gives `Equiv.instFintype` and
  `Fintype.card_perm`. These specialize to bijections of `Fin n`.
- `Algebra/Group/Submonoid/Defs.lean` defines `Submonoid`.
  `Algebra/Group/Subgroup/Defs.lean` defines `Subgroup`, its `SetLike`
  instance, `Subgroup.ext` and `Subgroup.one_mem`.
  `Algebra/Group/Subgroup/Finite.lean` gives the `Finite K` instance
  for a subgroup of a finite group. `Basic/SetLike/Basic.lean` gives
  `SetLike.coe_injective` and the `CoeSort` instance taking an object to
  its carrier subtype. This applies also to submodules.
- `SetTheory/Cardinal/ToNat.lean` gives `Cardinal.toNat`, `toNat_natCast`
  and `toNat_apply_of_aleph0_le`. `SetTheory/Cardinal/Finite.lean` gives
  `Nat.card`, `card_eq_fintype_card`, `card_eq_zero_of_infinite` and
  `card_pos_iff`. The finite-type counts here have their ordinary values.
- `Data/Set/Operations.lean` gives `Set.range` and `mem_range`.
  `Data/Set/Finite/Range.lean` gives `Set.finite_range`.
  `Data/Set/Card.lean` gives `Set.encard`, `Set.ncard`,
  `Nat.card_coe_set_eq`, `Set.ncard_eq_toFinset_card` and
  `Set.Infinite.ncard`. They specialize to the finite image $D_n$.
- `Data/Nat/Factors.lean` gives `Nat.primeFactorsList`,
  `prod_primeFactorsList` and `mem_primeFactorsList`.
  `Data/Nat/PrimeFin.lean` defines `Nat.primeFactors` by removing
  multiplicities. Its `mem_primeFactors`, `primeFactors_zero` and
  `primeFactors_one` fix the boundary conventions.
  `Data/Nat/Factorization/Defs.lean` gives `Nat.factorization`,
  `support_factorization`, `primeFactorsList_count_eq`,
  `factorization_def` and `factorization_one`. Evaluation at the prime
  2 counts its multiplicity in the order.
- `Basic/Real/Basic.lean` gives `Real.instNatCast`.
  `Analysis/SpecialFunctions/Log/Basic.lean` gives `Real.log`, `log_exp`,
  `log_zero`, `log_one` and `log_pos`. `Analysis/Real/Sqrt.lean` gives
  `NNReal.sqrt`, `Real.sqrt`, `sqrt_eq_zero_of_nonpos` and `sqrt_pos`.
  `Algebra/GroupWithZero/Basic.lean` gives `div_zero`, used at a
  possible zero scale or zero log in the initial degrees.
- `Order/Filter/Defs.lean` defines `Filter.Tendsto` and
  `Filter.Eventually`. `Order/Filter/AtTopBot/Defs.lean` defines `atTop`,
  and `Order/Filter/AtTopBot/Basic.lean` gives `Filter.eventually_atTop`
  and `Filter.tendsto_atTop'`. `Topology/Defs/Filter.lean` defines
  `nhds`. `Topology/MetricSpace/Pseudo/Defs.lean` gives
  `Metric.tendsto_atTop`, `Real.pseudoMetricSpace` and `Real.dist_eq`.
- `Order/Interval/Set/Defs.lean` gives `Set.Iic` and `mem_Iic`.
  `Probability/Distributions/Gaussian/Real.lean` gives
  `ProbabilityTheory.gaussianPDFReal`, `gaussianPDF`, `gaussianReal`,
  `gaussianReal_apply_eq_integral` and `instIsProbabilityMeasureGaussianReal`.
  The variance-one branch has the density in the restatement. The
  variance-zero branch is a point mass. `Basic/ENNReal/Basic.lean` gives
  `ENNReal.toNNReal`, `toReal` and `ofReal_toReal`, so the value zero
  assigned to infinity cannot affect a probability in this CDF.
- `Data/Finset/Range.lean` gives `Finset.range` and `mem_range`.
  `Data/Finset/Prod.lean` gives `Finset.product` and `mem_product`.
  `Data/Finset/Filter.lean` gives `Finset.filter` and `mem_filter`.
  `Data/Fintype/Defs.lean` gives `Finset.univ`, `mem_univ` and
  `Bool.fintype`. `Algebra/BigOperators/Group/Finset/Defs.lean` gives
  `Finset.sum` with the single-finite-set binder used in both sums.
  `Data/Nat/Factorial/Basic.lean` gives `Nat.factorial`,
  `factorial_zero` and `factorial_pos`.
- `Data/ZMod/Defs.lean` gives `ZMod`, `ZMod.fintype`, `ZMod.card` and
  `ZMod.commRing`. `Algebra/Field/ZMod.lean` supplies the field instance
  for `ZMod p` under `Fact p.Prime`. `Data/Nat/Prime/Defs.lean` gives
  `Nat.prime_two` and `Nat.fact_prime_two`.
  `Algebra/Ring/Defs.lean` defines `Ring` with the parent projection
  `Ring.toAddCommGroup` and `CommRing` with parent `Ring`.
- `Algebra/Module/Defs.lean` gives `Semiring.toModule` for the scalar
  module on itself. `Algebra/Notation/Pi/Defs.lean` gives `Pi.add_apply`
  and `Pi.smul_apply` by additive translation. `Algebra/Module/Pi.lean`
  gives `Pi.module` for functions with pointwise operations.
  `Algebra/Module/Submodule/Defs.lean` gives `Submodule`,
  `Submodule.setLike`, `Submodule.coe_smul` and `Submodule.module`.
- `LinearAlgebra/Dimension/Basic.lean` gives `Module.rank` as the
  supremum of cardinalities of independent subsets and `rank_le_card`.
  `LinearAlgebra/Dimension/StrongRankCondition.lean` gives
  `Module.Basis.mk_eq_rank''`. `LinearAlgebra/Dimension/Finrank.lean`
  defines `Module.finrank` by `Cardinal.toNat`.
  `LinearAlgebra/Dimension/Constructions.lean` gives `Module.finrank_pi`,
  here with index type `Fin R` and field `ZMod 2`.

Additional name lookups returned short references in core
`Init/Data/Nat/Mod.lean` and in the Mathlib files listed below. They
supply no additional premise.

    Algebra/Group/Action/Pi.lean          Basic/ENNReal/Real.lean
    Data/ENNReal/Basic.lean               Data/ENNReal/Real.lean
    Data/Nat/Prime/Basic.lean             Data/Real/Basic.lean
    Data/Set/Finite/Basic.lean            GroupTheory/Perm/Finite.lean
    Topology/MetricSpace/Pseudo/Constructions.lean

### What compilation alone would check

The mathematical readings above use the definitions as written. Textual
agreement cannot certify kernel convertibility of two terms elaborated
under different imports. In particular it cannot display which implicit
instance arguments the elaborator inserted in each copy of the model.

In a built tree I would compile this diagnostic once with
`import Challenge` and once, separately, with `import Solution`.

```lean
import Challenge

set_option pp.all true in
#print Erdos1163.orderModelProbability

example (R : ℕ) :
    (letI : AddCommGroup (ZMod 2) := Ring.toAddCommGroup
     Submodule (ZMod 2) (Fin R → ZMod 2)) =
    Submodule (ZMod 2) (Fin R → ZMod 2) := rfl
```

A successful `rfl` checks definitional equality of the displayed subspace
types with the local and ambient instances in that environment. The print
also exposes the actual arguments to `Submodule` and `Module.finrank`.
A failed reflexivity check would require examining the induced addition,
scalar action and rank. A difference that changed the subspaces or their
dimensions would defeat the item 4 correspondence. An instance name alone
carries no such implication.

For exact cross-module identity, the comparison to run on the compiled
environments is definitional equality of the seven types named in
findings 1 and 2 and the bodies of all six reached project definitions
named under Premises, with implicit arguments included. Agreement would
confirm mechanical identity. A difference would identify the declaration
whose meaning must be re-examined. Failure to elaborate would leave the
mechanical comparison unsettled. No mathematical limit or cardinality
finding here depends on evaluating a Lean term. This diagnostic was not run.

## Verdict and grading

**refutation-failed** on statement fidelity. The seven mathematical
targets express their seven Claim items and result-page statements.
Covers gives the correct partial scope when its comparison of events is
read as written. The two proposed edits distinguish direct exclusion
from asymptotic implication and limit the repository absence claim to
the seven inspected targets. The historical attributions retain their
stated source status. The review supplies no build, kernel or proof
audit and assigns no tier.
