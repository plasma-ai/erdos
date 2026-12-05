---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 1162 targets"
desc: |
  The reviewer's report of 2026-12-05 on whether the seven Lean targets of the
  Problem 1162 formalization say what the claim page and the card's result
  pages say: verdict refutation-failed, with a finding on each target and each
  Covers sentence, and the claim found full against the problem's Statement.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Statement-fidelity review of the Problem 1162 targets

***

## Subject and independence

I examined the frozen subject on 2026-12-05 UTC as an independent statement
reviewer. I started in a fresh context, took no part in writing the problem
page, claim or Lean development, and had no access to the authors' working
context. My remit was to try to refute the correspondence of seven theorem
statements with the Claim, the three result pages and the Covers paragraph.
The convention is one count per subgroup of permutations of labeled points.
The scope finding concerns both questions in the problem's Statement.

The two corpus paths frozen at 2026-12-05T05:47:42Z are the following
directory and its two indicated files.

```text
library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/
  evidence/assets/statement_fidelity/mathematical_subject.md
  evidence/assets/statement_fidelity/Challenge.lean
```

I read both in full from the supplied extraction. The first preserves the
Statement and Formulation of `wiki/problems/group_theory/E1162/_index.md`,
the Claim and Covers of
`wiki/problems/group_theory/E1162/claims/2026_12_05_plasma_ai.md`,
and the Statement and Source text of `count_asymptotic.md`,
`order_gaussian_law.md` and `order_concentration.md` in the library directory
above. Those extracts were the only versions of the pages examined. The
frozen files stayed unchanged.

The external source is `plasma-ai/erdos-1162` at
`06da04c85f98077d6ae3e5393f5b7a9915169efa`, with Lean and Mathlib
`v4.35.0`. The allowed and actual external-tree reading was `Challenge.lean`
(also compared byte for byte with the frozen copy), `Solution.lean`,
`Erdos1162/Statement.lean`, `Erdos1162/FinalAssembly.lean`,
`comparator.json` and the relevant examples in `scripts/StatementCheck.lean`.
I used the theorem headers, definition bodies and visible applications that
identify an interface. The examples are source text. They supply no run
result for this review.

The remaining permitted material was the assignment, the pinned library
sources for the names reached, and the three rule pages. I read the assignment
in full first, `docs/verification.md` in full, “Tiers” and “Problems and
claims” in `docs/anatomy.md`, and “Statement fidelity and data discipline”
and “Statement fidelity and validation” in `docs/lean_authoring.md`. The
library declarations actually used are listed under Premises. Name searches
in the pinned libraries also displayed neighboring signatures, including
product-filter limits and distances on other metric spaces. I stopped at
those matches. I followed no subject links, opened no other development
module or corpus page, made no outside search and received no excluded
communication or subject material.
The coefficient calculation, denominator checks and limit arguments below are
my own mathematical checks. They require no program.

**Assignment defect.** Sections 3.2 and 3.5 describe a built tree and permit
compilation against it. The supplied tree is unbuilt and the pinned Lean
toolchain is unavailable. I compared source statements throughout. The limit
of that comparison is specified under Verdict and grading.

## Restatement

Let $n$ range over the natural numbers starting at zero. `Fin n` consists of
the labels $0,\ldots,n-1$. `Equiv.Perm (Fin n)` consists of their bijections
to themselves, with composition as multiplication. Write $\mathcal S_n$ for
`Subgroup (Equiv.Perm (Fin n))` and $s_n$ for `Nat.card` of this type. A
subgroup is a carrier closed under multiplication and inversion and
containing the identity. Equality is determined by membership. For
$H\in\mathcal S_n$, `Nat.card H` counts the elements of its carrier.

Each $\mathcal S_n$ is finite because its carriers inject into the power set
of a group of size $n!$. It contains the trivial subgroup, and every $H$
contains the identity. Both $s_n$ and $|H|$ are thus positive, including at
$n=0$. `Nat.card` gives ordinary cardinality on a finite type. Its default
zero for infinite types never intervenes. The subtype in `fraction n P`
pairs each qualifying $H$ with a proof of $P(H)$. Two such pairs with the
same $H$ are equal. Unfolding the real division gives

$$
\operatorname{fraction}(n,P)
    =\frac{|\{H\in\mathcal S_n:P(H)\}|}{s_n}.
$$

This assigns mass $1/s_n$ to each subgroup, including each distinct
conjugate. An empty event has numerator zero. No subgroup order, number of
generators, isomorphism class or conjugacy-class size enters the weight.

In `subgroupCountBenchmark` the natural quotient $R=n/2$ and remainder
$e=n\bmod2$ satisfy $n=2R+e$ and $0\le e<2$. Thus $R=\lfloor n/2\rfloor$
and $e=n-2R$. `Fin R → ZMod 2` is the vector space of $R$ binary
coordinates with pointwise operations. `ZMod 2` is the field of two
elements. `Submodule` ranges over all its linear subspaces, of every
dimension, with equality by carrier. Their number $G_R$ is finite by the
same power-set argument and positive because the zero subspace exists.

Write $Q(y)=y/2+y^2/6+y^4/384$. `PowerSeries.C` embeds real constants,
`X` is the indeterminate, `coeff R` selects degree $R$ starting at zero,
and multiplication is the Cauchy product. `exp ℝ` has coefficient $1/k!$
in degree $k$. The dot in `(exp ℝ).subst Q` puts $Q$ into the exponential.
The zero constant coefficient of $Q$ makes this formal substitution valid.
Consequently the benchmark is the real number

$$
M_n=n!\,G_R\,[y^R](1+y/6)^e\exp(Q(y)).
$$

The factorial is taken in the naturals. Its product with the cast cardinal
and coefficient is real. The constants $1/2,1/6,1/384$ are real divisions.
`SubgroupCountingAsymptotic` is the proposition that the real sequence
$s_n/M_n$ tends to $1$. The argument for $M_n>0$ is given under Weakest
steps. Positivity is a fact about the displayed expression.

For the three Gaussian statements take any $r:\mathbb N\to\mathbb R$.
`hpos` and `hsaddle` require, for **every** $n\ge2$,

$$
r_n>0,\qquad R=r_n/2+r_n^2/3+r_n^4/96.
$$

The left side first divides in $\mathbb N$ and then casts to $\mathbb R$.
Unfolding `center n (r n)` and the scale in the event gives

$$
\mu_n=3R/4+r_n^2/24-r_n/8,\qquad \sigma_n=r_n/\sqrt{24}.
$$

These divisions, including division by $4$, are real. Put
$X_n(H)=\log_2|H|$. In Lean this is `Real.logb 2 (Nat.card H)`, the
natural logarithm of the positive real order divided by $\log 2>0$.
For $n\ge2$ put $Z_n(H)=(X_n(H)-\mu_n)/\sigma_n$. Let $A_n(t)$ consist
of the subgroups with $Z_n(H)\le t$. Let $B_n(\eta)$ consist of those with
$|X_n(H)/n-3/8|<\eta$. Lean totalizes the divisions at the initial
indices as detailed below.

`gaussianReal 0 1` has mean zero and variance one. At positive variance
its law has a density, here $\exp(-x^2/2)/\sqrt{2\pi}$. `Set.Iic t` is
$(-\infty,t]$. The measure of this set is at most one, so `ENNReal.toReal`
returns its finite real mass $\Phi(t)$. Its value at infinite mass and the
zero-variance branch of the Gaussian definition are both irrelevant here.

The index filter `atTop` on $\mathbb N$ consists of sets containing a whole
tail. “Eventually” means that there is an $N$ such that the assertion holds
for every $n\ge N$. `Tendsto` to `nhds a` in $\mathbb R$ means that for
each $\rho>0$ the sequence lies within distance $\rho$ of $a$ eventually.
All the target limits are real limits in this sense.

1. The ratio of the number of subgroups to the benchmark tends to one.
2. For every real $\delta>0$, eventually the number of subgroups is at least
   $(1-\delta)M_n$.
3. For every admissible $r$ and every real $t$, the probability of $A_n(t)$
   under uniform choice from $\mathcal S_n$ tends to $\Phi(t)$.
4. For every admissible $r$, every real $t$ and every real $\delta>0$,
   eventually $|A_n(t)|\ge(\Phi(t)-\delta)M_n$.
5. Assuming the ratio limit in item 1, for every admissible $r$ and every
   real $t$ the uniform probability of $A_n(t)$ tends to $\Phi(t)$.
6. For every real $\eta>0$ and every real $\delta>0$, eventually
   $|B_n(\eta)|\ge(1-\delta)M_n$.
7. Assuming the ratio limit in item 1, for every real $\eta>0$ the uniform
   probability of $B_n(\eta)$ tends to one.

## Findings on the targets and the Covers paragraph

### Seven targets

All declaration names here are in `Erdos1162`. The line pairs give the
start of the statement in `Challenge.lean` and `Solution.lean`, in that
order. The item numbers on each result page refer to its own enumeration.

1. `subgroup_count_asymptotic` (102, 20). Faithful to count item 1 and
   the Claim. It settles `asymptotic_formula` by itself. The benchmark
   depends only on $n$, through an explicit coefficient and a finite binary
   subspace count.
2. `subgroup_count_benchmark_lower` (120, 38). Faithful to count item 2
   and the Claim. It gives the eventual lower half for each $\delta>0$.
   A matching upper half is needed to settle `asymptotic_formula`.
3. `subgroup_order_gaussian` (109, 27). Faithful to Gaussian item 1 and
   the Claim. It settles `order_statistics` under the Formulation without a
   counting hypothesis. The event equivalently tests
   $|H|\le 2^{\mu_n+\sigma_n t}$ for $n\ge2$. It also answers the bare
   question affirmatively.
4. `subgroup_order_count_lower` (128, 46). Faithful to Gaussian item 2
   and the Claim. The lower bound is on the number at or below the fixed
   threshold, measured against $M_n$. This bears on `order_statistics`
   without supplying the uniform law on its own.
5. `subgroup_order_gaussian_of_counting_asymptotic` (140, 58). Faithful
   to Gaussian item 3 and the Claim. Its first hypothesis is exactly item 1
   above. It settles `order_statistics` given that item. Its conclusion has
   the same $r$, hypotheses, event and limit as item 3 above.
6. `subgroup_order_concentration_count_lower` (151, 69). Faithful to
   concentration item 1 and the Claim. The two positive tolerances have
   distinct roles. The interval is open and the lower bound counts
   subgroups relative to $M_n$. By itself it supplies neither named part
   under the Formulation.
7. `subgroup_order_concentration_of_counting_asymptotic` (159, 77).
   Faithful to concentration item 2 and the Claim. Given item 1 above,
   it gives convergence in probability to $3/8$. This is a weaker,
   constant limit law for `order_statistics` when composed with the count.
   The conditional target settles neither part on its own.

The lower-count results about orders also give statistics under the broad
literal wording. The nondegenerate Gaussian law answers even the page's
more specific question about the distribution of a uniform subgroup's
order. Together the targets have **full** scope against the Statement on
either reading. No assumption about a preferred elementary expression or
about the precision of the error term occurs in the question.

### Covers, sentence by sentence

1. The description of the first question agrees with the Statement.
2. The count sentence is correct collectively. The relative limit with the
   specified $M_n$ is an asymptotic formula in the usual relative-error
   sense. The second count target records only its lower side. The word
   “bear” leaves the full answer implicit.
3. The exclusion of Sarid's $O(2^{-cn})$ relative error and his saddle-point
   and elementary approximations of $L_n$ is accurate for the seven types.
   The saddle used to normalize subgroup orders supplies no such count
   approximation. The comparison is with the specification in the extract.
4. Both the bare order question and the page's interpretation of it are
   reported accurately. Uniform choice is realized by `fraction`.
5. The Gaussian sentence is correct collectively. One theorem gives CDF
   convergence at every real threshold with the specified center and scale.
   The other two give the lower count and the implication, respectively.
   The Gaussian CDF is continuous everywhere, so the asserted limit is
   convergence in distribution and settles the interpreted question.
6. The concentration sentence is accurate with its express reference to the
   conditional and lower-count forms. Only the conditional type has a
   probability limit as its conclusion. The unconditional limit follows by
   composition. Reading the lower count itself as a probability limit would
   give an unsupported assertion.
7. The final exclusions are accurate. The seven types specify no limit rate,
   no local probability or lattice-mass asymptotic, and no enumeration of
   conjugacy classes or abstract isomorphism types of subgroups.

No mathematical assertion in Covers fails when read with the Claim's
enumerated items. Attributing the full ratio or full CDF limit to each
member of its group of theorems would exceed the signatures. I would make
three sentences more precise.

**Count sentence, original**

> The two count theorems bear on it: they state $s_n\sim M_n$, a relative
> limit against a leading term defined by a coefficient extraction, with no
> rate of convergence.

**Replacement**

> The limit $s_n/M_n\to1$ gives the requested asymptotic formula with the
> coefficient-defined leading term $M_n$ and no rate of convergence. The other
> count theorem gives its eventual lower bound.

**Gaussian sentence, original**

> Under that reading the three order-law theorems bear on it: they state that
> the standardized $\log_2|H|$ converges in distribution to the standard
> normal law, as convergence of the distribution function at every real
> threshold, with an explicit centering and scale.

**Replacement**

> The Gaussian theorem answers the second question by showing that, with the
> stated centering and scale, the distribution function of standardized
> $\log_2|H|$ tends to $\Phi(t)$ at every real $t$. The other two order-law
> theorems give the threshold count lower bound and the same limit conditional
> on $s_n/M_n\to1$, respectively.

**Concentration sentence, original**

> The two concentration theorems state the weaker law
> $\log_2|H|/n\to3/8$ in probability, in the conditional and lower-count
> forms above.

**Replacement**

> One concentration theorem gives an eventual lower count relative to $M_n$.
> The other gives $\log_2|H|/n\to3/8$ in probability under $s_n/M_n\to1$,
> which the count asymptotic supplies.

## Weakest steps

1. **Is the coefficient the specified one, and can it vanish?** In
   `PowerSeries.subst` the substituent is the first explicit argument in
   prefix notation. The pinned `PowerSeries.coeff_subst'` gives the
   coefficient of `f.subst b` as the sum of `coeff k f` times the
   corresponding coefficient of $b^k$, under `HasSubst b`. This asks that
   the constant term of $b$ be nilpotent. Here $b=Q$ has zero constant
   term, so `HasSubst.of_constantCoeff_zero'` applies.
   Degrees $k>R$ cannot contribute to degree $R$. This rules out both
   reversed composition and the dummy value of general substitution.

   Expanding the finite coefficient, sum over nonnegative $a,b,c,j$ with
   $0\le j\le e$ and $j+a+2b+4c=R$. Each term is
   $1/(2^a\,6^{b+j}\,384^c\,a!\,b!\,c!)$. The multinomial factor in
   $Q^{a+b+c}$ is $(a+b+c)!/(a!b!c!)$. Division by $(a+b+c)!$ gives
   the factorials in the denominator displayed here. The
   parity factor contributes either $1$ or $y/6$. All terms are
   nonnegative, and $j=b=c=0$, $a=R$ gives $1/(2^R R!)>0$, even for
   $R=0$. Hence $M_n>0$ in every degree, with no `hpos` on the benchmark.
   The binary subspace factor is itself explicit. The number of
   $d$-dimensional subspaces equals
   $\prod_{i=0}^{d-1}\frac{2^R-2^i}{2^d-2^i}$ by counting ordered independent
   $d$-tuples and dividing by the number of bases per space. Summing for
   $0\le d\le R$, including the empty product $1$, gives $G_R$. Thus the
   formula specifies a leading term independently of the unknown $s_n$.

   At $n=0,1$ the constant coefficient and $G_0$ are one, so $M_0=M_1=1$.
   At $n=3$, $R=e=1$ and $G_1=2$, giving $M_3=6\cdot2(1/2+1/6)=8$.
   The actual $S_3$ has six subgroups, including the three distinct
   transposition subgroups. A uniform subgroup has order two with
   probability $3/6$, whereas a uniform conjugacy class of subgroups would
   give $1/4$. This tests the counting convention and illustrates the
   distinction between an asymptotic formula and exact equality at each $n$.

2. **Can the choice of saddle make the law empty or change its scale?**
   Define $F(x)=x/2+x^2/3+x^4/96$. For $0\le x<y$ the linear term strictly
   increases and each other term is nondecreasing. For every $n\ge2$,
   $R\ge1$ and $F(0)=0<R<F(2R)$. Continuity gives a root in $(0,2R)$
   and strict increase gives uniqueness there and on the whole positive
   axis. Choosing those roots and any two initial reals gives an admissible
   sequence. `hpos` selects the positive root, and $\sqrt{24}>0$ makes the
   asserted scale strictly positive on the tail.

   At $n=0,1$, $R=0$ would rule out a positive root if the equation were
   imposed. Lean imposes neither saddle hypothesis there. A choice $r_n=0$
   makes the standardized quotient zero by real division by zero. Also,
   $S_0$ and $S_1$ are trivial, and the concentration statistic is zero at
   each, by totalized division at zero and ordinary division at one. For
   example, $B_0(\eta)$ contains its one subgroup exactly when $3/8<\eta$.
   Every eventual assertion and every limit can start at $\max(N,2)$, so
   these conventions lose no asymptotic content.

3. **Does a law of a transformed order answer the question and imply the
   stated concentration?** With $\sigma_n>0$, the real threshold on $Z_n$
   corresponds to the order threshold $2^{\mu_n+\sigma_n t}$. Its CDF is
   exactly $|A_n(t)|/s_n$. Convergence at real thresholds gives convergence
   of the masses of $(a,b]$ by subtracting the two CDF values. The normal
   has a continuous CDF, so these limits give weak convergence by the real
   CDF criterion. In particular, for any $\alpha>0$ we can choose $K>0$ so
   that eventually $\Pr(-K<Z_n\le K)>1-\alpha$, using the normal tails.

   The saddle equation gives $r_n^4\le96R\le48n$, so $r_n^2/n\to0$ and
   $r_n/n\to0$. Since $R/n\to1/2$, we have $\mu_n/n\to3/8$ and
   $\sigma_n/n\to0$. On $-K<Z_n\le K$, the distance from $X_n/n$ to $3/8$
   is at most $|\mu_n/n-3/8|+K\sigma_n/n$, eventually strictly less than
   any fixed $\eta>0$. This proves the concentration consequence of the
   Gaussian statement without a moment assumption. The direct composition
   on the concentration page is simpler still. Supply the count theorem as
   `hcount` in concentration item 2. Alternatively, for $0<\delta<1$, its
   lower-count companion gives eventually
   $1\ge |B_n(\eta)|/s_n\ge(1-\delta)/(s_n/M_n)$. With the count limit,
   letting $\delta$ decrease to zero gives the same probability limit. The
   complement of the open good event is distance $\ge\eta$. Using widths
   $\eta$ and $\eta/2$ gives the equivalent strict-tail formulation of
   convergence in probability to a constant. Both distributional readings
   use the uniform probability at each degree without a choice of coupling.

## Strongest attack

I tried to turn the difference between the two denominators into a
counterexample to Covers. Consider a benchmark of $m$ and a population of
$2m$ with $m$ objects in the concentration event. The count meets every
lower bound $(1-\delta)m$ for $\delta>0$, yet its fraction is always $1/2$.
Even with the correct total, a limiting CDF $t\mapsto\Phi(t+1)$ satisfies
the Gaussian lower inequality at every $t$ and differs from $\Phi$.
These witnesses distinguish the logical strengths of the proposed
conclusions. They would refute a reading that assigned the probability laws
to the lower-count theorems individually.

The enumerated Claim and result pages give the relevant denominators
explicitly. The count limit has its own target. The standalone Gaussian
and conditional probability limits use $s_n$ in `fraction`. Thus the
stronger inference is unnecessary, and the collective reading of Covers
survives. The proposed wording makes the distinction explicit.

I also tested whether the development changed the population between the
statement and solution. `canonical_subgroup_order_gaussian` in
`Erdos1162/FinalAssembly.lean` really does restrict to the range of an
embedding. `subgroup_order_gaussian` in `Solution.lean` quantifies over the
whole subgroup type through `fraction`. The restricted theorem is absent
from the seven names in `comparator.json`. In `Erdos1162/Statement.lean`
the bodies of `fraction`, `center`, `subgroupCountBenchmark` and
`SubgroupCountingAsymptotic` agree word for word with the frozen four.
Their Mathlib imports agree. The additional `open ProbabilityTheory` in
`Challenge.lean` supplies the Gaussian name in theorem statements and
changes none of these four definitions. All seven public solution headers
repeat the corresponding challenge types.

## Checklist

### Erdős-specific items

1. **Quantifiers and scope.** Checked. Real $t$ is fixed before the limit.
   Each positive error or width is fixed before the eventual index. The
   event includes equality at $t$ and excludes equality at distance $\eta$.
   The count and CDF statements assert limits. The lower counts assert
   one-sided eventual inequalities. Large $\delta$ can make a bound
   trivial, but the quantifiers also require all arbitrarily small
   positive $\delta$.
2. **Circularity.** Absent at statement level. The count theorem has no
   premise. Its application supplies exactly the independent count premise
   of each conditional order conclusion.
3. **Model and convention changes.** Checked. Extensional subgroups,
   labeled points and the denominator $s_n$ give the intended uniform
   population. The canonical-family statement fails this population test
   and is a different declaration.
4. **Finite and statistical overreach.** Absent. The $S_3$ calculation
   distinguishes conventions. The finite-coefficient argument and the
   root argument apply to arbitrary degree. No sampling enters the review.
5. **Uniformity.** Checked. An eventual index can depend on the fixed
   $t,\delta,\eta$ that occur in its statement. Allowed choices of $r$
   coincide from index two. No target specifies a common rate or an error
   bound for thresholds varying with $n$.
6. **Extremal conclusions.** Inapplicable to sharpness and optimization.
   The only distinguished parameter is a positive root. Its existence
   and uniqueness hold in the stated real coordinate by step 2 above.
7. **Consequences and composition.** Checked. The Claim and Covers use
   the distinct lower, conditional and full statements detailed above.
   The independent tightness argument verifies the additional consequence
   on the concentration page.
8. **Computation.** Inapplicable to numerical verification. All arithmetic
   here is exact on paper. The benchmark coefficient has a finite degree
   constraint, and root existence uses continuity.
9. **Reproduction.** Inapplicable to this source-based verdict. It has no
   executable computation, cached comparison or claimed run. The unbuilt
   tree prevents a mechanical replay here.
10. **Source and verdict fidelity.** Checked against the frozen sentences,
    the comparator's named interfaces and the pinned definitions. The
    mechanical receipt, external priority and proof correctness are outside
    the review.

### Shared canonical failure modes

- **Almost all upgraded to all.** Absent. An event whose probability tends
  to one may have exceptions at every $n$.
- **Induction presupposing termination.** Inapplicable. No inductive
  computation or termination claim carries the statement comparison.
- **Probabilistic or averaging heuristic as proof.** Absent. The probability
  is a ratio of exact finite cardinalities.
- **Circular use of an equivalent statement.** Absent from the compared
  interfaces. Neither conditional theorem assumes its order-law conclusion.
- **Exceptional sets dropped from density arguments.** Absent. Each event
  uses all eligible subgroups and the full denominator for a probability.
  The two initial indices lie outside a common tail.
- **Finite verification beyond base-case coverage.** Absent. The small
  degrees test constants, parity and subgroup identity only.
- **Relaxed or averaged convergence substituted for actual objects.**
  Absent. All seven targets use actual subgroups of the labeled group or
  their counts.

### Shared named patterns

- **Model-class transport instead of entailment.** No axiom-system
  classification applies. Direct comparison of carriers and denominators
  tests the possible transport from the canonical family.
- **Uniformity over an infinite family asserted from finitely many
  instances.** Absent. The arbitrary-degree derivations establish the
  domain and positivity facts. The theorem parameters retain their order.
- **Extremal claims in the claim's own units.** Inapplicable. There is no
  claimed optimum or numerical bracket. The saddle test uses $F(r)=R$.
- **Consequence sentences are claim surfaces.** Checked. Each Covers
  sentence has a finding. Both derivations of unconditional concentration
  on the result page are accounted for.
- **Carry hypotheses actually used by a quantified argument.** Checked.
  The positive saddle is realizable for every required degree. The two
  conditional types expose `hcount`. Neither assumes $M_n>0$.
- **A composition inherits its unproved premises.** Checked. In both
  applications the first count target has exactly the required proposition
  as its conclusion. A lower count alone would leave an upper estimate
  owing.
- **Reproducibility notes are claims.** Inapplicable to the evidence for
  this verdict. The examples and comparator specification are visible
  source interfaces. Their execution and any site's replay history require
  separate evidence.
- **Verifier quotations are claims.** Inapplicable. No other reviewer's
  ruling is used or quoted.
- **Verdict words spelled in full.** Satisfied in the verdict below.
- **Certified-bracket functions fail loudly.** Inapplicable. Existence of
  the saddle uses an analytic bracket with strict endpoint inequalities
  and no iteration limit.
- **A harness leg with no failing input is decoration.** Inapplicable to
  a computational harness. The $S_3$ example separates labeled and
  quotient counts, and the $2m$ example separates counts and fractions.
- **A gate that reads caches instead of re-running is defective.**
  Inapplicable. The verdict uses no gate output or cached result.

## Premises

I assume, as commissioned, that the supplied Lean files are the files of
the named external repository at the named external commit. This review
uses the specified Lean and Mathlib source pins. I found no native corpus
claim consumed by the frozen Claim, Covers or their consequences. Sarid's
$L_n$ names the leading term attributed to his manuscript, and is no ledger
row. There is no standing to look up, pending dependency, batch acceptance
order or prior cycle. For the mathematical compositions the count target is
the supplier and the two conditional targets are the consumers.

The labeling convention and coefficient expression agree with Sarid's count
as specified in the allowed extract and the challenge's module description.
The manuscript and its stronger estimates were outside the read set. My
finding establishes correspondence to the supplied specification. No
external paper result serves as a premise for it.

### Development interfaces

- `Challenge.lean`, lines 75, 81, 87 and 96, and `Erdos1162/Statement.lean`,
  lines 28, 34, 40 and 49, define `fraction`, `center`,
  `subgroupCountBenchmark` and `SubgroupCountingAsymptotic` in that order.
  I read the imports, namespace and bodies in both. I read each of the
  seven types in the challenge and in `Solution.lean` at the locations in
  the findings. The latter imports `Erdos1162.FinalAssembly` and exports
  the theorems using their `_proved` counterparts.
- In `Erdos1162/FinalAssembly.lean`, `fraction_true` has value one on the
  full event. `canonical_subgroup_order_gaussian` has the restricted domain
  discussed above. I read the interfaces of `subgroup_count_asymptotic_proved`,
  `subgroup_count_benchmark_lower_proved`, `subgroup_order_count_lower_proved`,
  `subgroup_order_gaussian_of_counting_asymptotic_proved` and
  `subgroup_order_gaussian_proved`. The last visibly applies the conditional
  theorem to the count. `SubgroupCountUpperBound` and
  `subgroupCountingAsymptotic_iff_upper` are further interfaces outside the
  seven. The latter contains an explicit local use of benchmark positivity.
  For the concentration exports I compared the full types in `Solution.lean`.
  I did not follow their proof references into unlisted modules.
- `comparator.json` names `Challenge`, `Solution` and exactly the seven
  declarations above. It lists `propext`, `Quot.sound` and `Classical.choice`
  as permitted axioms. A specification of permitted axioms says nothing
  about the result of running an audit.
- In `scripts/StatementCheck.lean` the anonymous examples at lines 73, 80,
  94 and 144 restate public interfaces. Lines 121, 126 and 131 state saddle
  sequence existence, positivity in every degree and $M_3=8$. I compared
  those statements with the independent derivations above. None of those
  three facts is a separate target. The unconditional concentration limit
  also has no separate target. The seven contain no rate, local limit, or
  separate upper-bound theorem. The ratio limit entails eventual
  upper bounds $(1+\delta)M_n$ for each $\delta>0$.

The result pages' descriptions of lower counts as using no upper bound are
accurate as to their hypotheses. Their remarks about how proofs proceed,
the existence of other results in the development and the Claim's phrase
“with proofs that no check here has replayed” concern proof or run history.
The seven types specify their premises and conclusions. Proof dependencies
and replay history require separate evidence. No proof was replayed for
this review.

### Pinned library interfaces

The following are the source locators for the mathematical readings above.
I read definitions for their bodies and lemmas for their statements and
specializations. This records interface-level reliance for every listed
entry. Library proofs were outside the audit. For a source-anonymous
instance the class head and line identify the declaration.

**Lean core**, paths from the supplied core source root.

- `Init/Prelude.lean` defines `Fin`, `Subtype`, `Nat.div` and `Nat.mod`.
  `Nat.mod_lt` bounds the remainder for divisor $2$.
- `Init/Core.lean`, `Subtype.ext`, identifies two subtype elements from
  equality of their values, including when the property proofs differ.
- `Init/BinderPredicates.lean`, the bounded-`∀` macro and the `≥`
  `binder_predicate` (lines 49 and 57), expand each saddle hypothesis to
  an implication for every natural $n$.
- `Init/Data/Nat/Div/Basic.lean`, `Nat.div_add_mod`, gives the quotient
  and remainder identity used for both parities.

**Mathlib**, paths below start in the `Mathlib/` directory of its source
root.

- `Logic/Equiv/Defs.lean`, `Equiv` and `Equiv.Perm`, gives the two-sided
  inverse and the specialization to a single set. `Algebra/Group/End.lean`,
  `Equiv.Perm.permGroup` and `Equiv.Perm.mul_apply`, gives composition.
- `Data/Fintype/Basic.lean`, `Fin.fintype`, enumerates the labels.
  `Data/Fintype/Card.lean`, `Fintype.card` and `Fintype.card_fin`, and
  `Data/Fintype/Perm.lean`, `Equiv.instFintype` and `Fintype.card_perm`,
  give finite cardinalities $n$ and $n!$.
- `Algebra/Group/Subgroup/Defs.lean` defines `Subgroup`, its carrier
  `SetLike` instance (line 317), `Subgroup.ext` and `Subgroup.one_mem`.
  `Basic/SetLike/Basic.lean`, `SetLike.instMembership` and the `CoeSort`
  instance (line 125), gives the membership subtype used for `Nat.card H`.
- `Data/Fintype/Powerset.lean`, `Set.instFinite` and `Fintype.card_set`,
  gives the finite power set. `Data/SetLike/Fintype.lean`, the `Fintype`
  and `Finite` instances (lines 24 and 28), uses injectivity of the carrier
  map. `SetTheory/Cardinal/Finite.lean`, `Nat.card`,
  `Nat.card_eq_fintype_card`, `Nat.subtype_card`,
  `Nat.card_eq_zero_of_infinite` and `Nat.card_pos_iff`, fixes the finite,
  empty and infinite cases of the counts.
- `Data/ZMod/Defs.lean`, `ZMod`, `ZMod.fintype` and `ZMod.card`, gives
  residues modulo two. `Data/Nat/Prime/Defs.lean`, `Nat.prime_two` and
  `Nat.fact_prime_two`, specializes the `Field (ZMod p)` instance at line 27
  of `Algebra/Field/ZMod.lean`. `Algebra/Module/Pi.lean`, `Pi.module` and
  its `Function.module` specialization, gives the coordinate operations.
  `Data/Fintype/Pi.lean`, `Pi.instFintype`, gives finite tuples.
  `Algebra/Module/Submodule/Defs.lean`, `Submodule`, `Submodule.setLike`
  and `Submodule.ext`, identifies subspaces by their vectors.
- `Data/Nat/Factorial/Basic.lean`, `Nat.factorial` and `Nat.factorial_pos`,
  supplies $0!=1$ and positivity. `Basic/Real/Basic.lean`,
  `Real.instNatCast` and `Real.instField`, fixes real casts and division.
  `Algebra/GroupWithZero/Basic.lean`, `div_zero`, gives $x/0=0$.
  `Algebra/Order/Group/Unbundled/Abs.lean` defines `abs` as the additive
  version of `mabs` and gives `abs_eq_max_neg` from `mabs_eq_max_inv`.
- `RingTheory/PowerSeries/Basic.lean`, `PowerSeries` and its `coeff`,
  `constantCoeff`, `C`, `X`, `coeff_C`, `coeff_X`, `constantCoeff_X`
  and `coeff_mul`, gives the ordinary one-variable coefficient calculus.
  `RingTheory/PowerSeries/Exp.lean`, `PowerSeries.exp` and
  `PowerSeries.coeff_exp`, gives the rational factorial coefficients in
  the real algebra.
- `RingTheory/PowerSeries/Substitution.lean`, `PowerSeries.subst`,
  `PowerSeries.HasSubst`, `PowerSeries.HasSubst.of_constantCoeff_zero'`,
  `PowerSeries.coeff_subst_finite'` and `PowerSeries.coeff_subst'`, gives
  substitution and the finite coefficient rule with the exact dot notation.
  `RingTheory/MvPowerSeries/Substitution.lean`, `MvPowerSeries.subst` and
  `MvPowerSeries.coeff_subst`, gives the underlying evaluation and its
  guarded coefficient formula.
- `Analysis/SpecialFunctions/Log/Base.lean`, `Real.logb`, `Real.logb_zero`
  and `Real.logb_one`, fixes the base and argument. In
  `Analysis/SpecialFunctions/Log/Basic.lean`, `Real.log`, `Real.log_of_pos`,
  `Real.log_zero` and `Real.log_pos` supply the positive-argument
  interpretation and the positive denominator at $2$.
  `Analysis/Real/Sqrt.lean`, `Real.sqrt`, `Real.sq_sqrt` and `Real.sqrt_pos`,
  fixes the positive square root at $24$.
- `Order/Filter/Defs.lean`, `Filter.Eventually` and `Filter.Tendsto`,
  defines eventual membership and convergence. `Order/Filter/Tendsto.lean`,
  `Filter.tendsto_def` and `Filter.Tendsto.congr'`, gives the preimage
  characterization and invariance under eventual equality.
  `Order/Filter/AtTopBot/Defs.lean`, `Filter.atTop`, and
  `Order/Filter/AtTopBot/Basic.lean`, `Filter.eventually_atTop`, specialize
  to the natural-number tails.
- `Topology/Defs/Filter.lean`, `nhds`, gives the neighborhood filter.
  `Topology/MetricSpace/Pseudo/Defs.lean`, `Metric.tendsto_nhds` and
  `Real.dist_eq`, gives the positive-radius interpretation on the real line.
  `Order/Interval/Set/Defs.lean`, `Set.Iic` and `Set.mem_Iic`, fixes the
  included endpoint.
- `Probability/Distributions/Gaussian/Real.lean`, in `ProbabilityTheory`,
  defines `gaussianReal`, `gaussianPDF` and `gaussianPDFReal`.
  `gaussianReal_of_var_ne_zero`, `instIsProbabilityMeasureGaussianReal`,
  `gaussianReal_apply_eq_integral` and `nullSingletonClass_gaussianReal`
  give the density branch, unit mass, integral and absence of atoms at
  variance one. `Basic/ENNReal/Basic.lean`, `ENNReal.toNNReal`,
  `ENNReal.toReal`, `ENNReal.toReal_top` and `ENNReal.toReal_ofReal`, fixes
  conversion of the resulting finite masses. `Probability/CDF.lean`,
  `ProbabilityTheory.cdf_eq_real`, `ProbabilityTheory.tendsto_cdf_atBot`
  and `ProbabilityTheory.tendsto_cdf_atTop`, identifies the probability CDF
  and its two tails.

## Verdict and grading

**refutation-failed**. Each of the seven target statements renders its
corresponding Claim and result-page item faithfully. Covers is supported
in its collective reading. The relative count formula and the Gaussian law
give full mathematical scope against the two questions.

No remaining question about the meaning of a challenge statement requires
evaluating a Lean term. Mechanical equality of the *elaborated* solution
and challenge interfaces is a separate matter. To check it one would
compile `Challenge.lean` and `Solution.lean` in separate environments at
the named pin and compare the seven types listed in `comparator.json` and
the declarations in their statement closures, including the four local
definition bodies. Equality would confirm the source correspondence at
kernel level. A difference that changed a carrier, operation, hypothesis
or conclusion would overturn the corresponding finding about the solution
export. A build error alone would leave that mechanical comparison open.
This verdict concerns the mathematical statements. Proof validity, replay
history, priority, numerical tiers and public acceptance fall outside it.
