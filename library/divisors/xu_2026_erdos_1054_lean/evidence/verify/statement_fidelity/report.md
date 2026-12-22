---
name: divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/report
title: "Problem 1054 — Independent review of the 21 theorem statements"
desc: |
  Review for Problem 1054. The universal density-one conclusion uses a
  separate target. The comparison distinguishes ordinary and odd density and
  the convention for missing representations.
created: 2026-12-22T03:06:45Z
updated: 2026-12-22T03:06:45Z
---

# Problem 1054 — Independent review of the 21 theorem statements

***

## Subject and independence

**Verdict — refutation-failed.** The targets together cover the full
three-part question and the supplied claim under the divisor and parameter
conventions below. The universal assertion in part (iii) needs particular
care. The two declarations bearing the part number take the limsup over all
naturals. A separate declaration gives the assertion on every density-one set.

**Reviewer.** Independent mathematical statement reviewer, GPT-6. I examined
the extraction on 2026-12-22 UTC, beginning at 02:24. The stated freeze was
2026-12-22 at 02:23 UTC. The external source is registry
`PALOMAR-2026-10-05-000005-v1`, archive member `erdos-1054/Challenge.lean`
in `linrock/math-proofs`. The module header specifies Lean 4.35.0-rc2 and
the file imports Mathlib. All declaration names below have prefix
`Erdos1054.Palomar.`

**Scope and read set.** I read only the supplied `subject.md` (Registered
targets, Statement, Formulation and Claim), `Challenge.lean` (the four local
definitions, all 21 target types and their descriptions), and
`verification.md` (review contract). These were the allowed materials.
I used the same frozen text throughout. I had no role in creating the subject
and no earlier work relying on it. I reviewed it in a fresh context without
prior judgments, private mathematical discussion, external searches or other
reviewers' findings. There was no excluded exposure.

I checked what the types say and whether those statements would suffice.
The independent derivations and counterexamples are below. I did not inspect
a proof, check an upstream copy, or verify a build. The supplied challenge
has placeholders. No conclusion here concerns their discharge.

## Restatement and conventions

For each positive integer $n$, minimize the positive modulus $m$ over all
nonempty initial segments of its increasing list of positive divisors whose
sum is $n$. Take $f(n)=0$ if no segment works. The formal domain includes
zero. Write $R(n)$ for $f(n)>0$ and $r(n)=f(n)/n$ for $n>0$.

The questions ask whether $r(n)$ tends to zero, whether it does so on
some set of natural density one, and whether its upper limit is infinite.
The claim answers no, no and yes, with the last answer on **every** such
set. It also asserts a lower density bound for large ratios at odd inputs,
a uniform count bound for small positive ratios and two unrepresented
inputs. The ranges for the bounds are made explicit below.

### Weakest step 1 — Does the minimum describe the right objects?

In lines 76–84, `Nat.find` minimizes the outer witness $m$. The inner
witness $k$ can depend on $m$ and must be at least one. The indices in
`Finset.Iio k` run from $0$ through $k-1$. For $m>0$, `Nat.nth` enumerates
the divisor set in increasing order, returning zero beyond the last entry.
For $t$ divisors, replacing $k$ by $\min(k,t)$ therefore gives an ordinary
nonempty prefix with exactly the same sum. Conversely every such prefix
is a permitted choice. In particular padding cannot create a new positive
sum or lower the least positive modulus.

The zero modulus has empty divisor set in this convention, so its padded
sum is always zero. It gives $f(0)=0$ and cannot witness any positive $n$.
Thus $R(n)$ detects representability by a positive modulus. This also
explains why the zero value in each base case is meaningful.

The word “integer” in the problem needs the usual positive-modulus reading.
With signed moduli and positive divisors, every negative modulus would
represent $1$, so there would be no minimum. Giving zero every positive
divisor would also change the problem, since $1+2$ would represent $3$
at zero. Neither variant describes the supplied convention.

### Weakest step 2 — Are the densities and tails genuine?

Write $D_-(P)$ and $D_+(P)$ for the liminf and limsup of
$\#\{n\le X:P(n)\}/X$ as natural $X$ tends to infinity. These are
absolute densities, including for predicates restricted to odd inputs.
Lines 86–108 use finite initial intervals. The two intersections with
the universal set in `HasDensityOne` leave $\#(S\cap[0,b))/b\to1$.
For $b=X+1$ the numerator uses the same interval as the closed count.
Changing the denominator to $X$ changes the ratio by at most $1/X$ for
$X\ge1$. All these real ratios are bounded on the tail by $1+1/X$.
No value of a quotient at zero affects a limit.

`HasOddDensityOne S` says the number of missing odds up to $X$ is $o(X)$.
Since the odd count is $X/2+O(1)$, this is equivalent to relative density
one among the odds. Every density-one set satisfies it. The odds alone
also satisfy it. In particular the surviving odds are unbounded.

On an unbounded subset of the naturals every numerical threshold is
exceeded by a subtype element, and every subtype threshold is a numerical
one. Thus the ordered subtype filter gives precisely the ordinary tails
inside that set. Real little-o reduces there to $r(n)\to0$ by eventual
positivity of $n$ and nonnegativity of $f$. For the extended-real limsup,
the infimum of the tail suprema is $+\infty$ exactly when every tail
contains ratios above every finite threshold. For positive $n$ the casts
and division give the ordinary finite ratio. A zero denominator cannot
supply an infinite tail.

## Target-by-target findings

### The three answers, their scope and the exceptions

- `answer_i` and `official_answer_i` (113–116, 134–137) deny real
  little-o on all naturals. The equivalence with false is exactly the
  negation of that proposition.
- `answer_ii` and `official_answer_ii` (120–124, 140–144) deny the
  existence of a set $S$ of natural density one with little-o on the
  actual ordered subtype $S$. The negation covers the whole existential.
  The input to both functions is the underlying integer, never its rank
  in $S$.
- `answer_iii` and `official_answer_iii` (128–131, 147–150) assert the
  existence of a density-one $S$ together with infinite **global** limsup.
  The equivalence with true asserts its right-hand side. The limsup binds
  $n$ in the naturals independently of $S$. The universal set witnesses
  the density clause. This is equivalent to the existential restricted
  reading of part (iii) as well. One direction takes the universal set,
  and the other uses the fact that every large ratio on a cofinal subset
  occurs on the full sequence.
- `limsup_on_every_density_one` (155–159) quantifies over every $S$ of
  natural density one and takes the extended-real limsup on $S$ itself.
  This supplies the full strength of the Claim.
- `odd_subtype_limsup` (163–168) takes every $S$ missing $o(X)$ odd
  integers up to $X$ and gives infinite limsup on $S$ intersected with
  the odds. It also suffices for the preceding universal conclusion,
  since surviving odd witnesses occur in the larger subtype.
- `f_undefined_at_2` and `f_undefined_at_5` (172–178) assert zero in
  each case. A one-term prefix gives $1$, two terms give at least $3$,
  and three or more actual divisors give at least $6$. To make $5$ in
  two terms the second divisor would have to be $4$, which forces $2$
  to occur first after $1$. These checks match the sentinel interpretation.
  There is no assertion here that these are the only missing values.

### Strongest attack — Can the density witness be irrelevant?

Yes, in the two numbered part (iii) types. For a test function equal to
$n^2$ on squares and zero elsewhere, the global ratio has infinite
limsup. The nonsquares have density one because only $O(\sqrt X)$ squares
occur up to $X$. On that subtype the ratio is zero. This refutes any
inference from the numbered part (iii) shape alone to the universal claim.

The attack fails against the registered collection. The separate universal
subtype target rules out exactly this escape. It precludes little-o on
each density-one set and, by taking all naturals, globally. Even if one
joins the last two questions into a conjunction, the little-o conjunct is
false. Arbitrarily large ratios on every tail occur at represented inputs,
so extending the partial function differently at missing inputs cannot
remove those witnesses. No assumption about the density of unrepresented
integers is needed for these answers.

### Odd large ratios

Let $P_{S,A}(n)$ mean $n\in S$, $n$ odd and $f(n)>An$. In all four
targets $S$ ranges over sets with `HasOddDensityOne` and $A$ over real
numbers at least one. Put $L(A)=A^3(1+\log A)^4$.

- `quantitative_odd_sharp_second_moment_logarithmic_endpoint` (186–194)
  gives one real $c>0$ with $D_-(P_{S,A})\ge c/L(A)$ for every $S,A$.
  Taking all naturals gives the bound in the Claim.
- `quantitative_odd_sharp_second_moment_logarithmic_endpoint_eventual_count`
  (198–206) gives one $c>0$ such that for each $S,A$ there is a natural
  cutoff after which every natural $X$ has at least $cX/L(A)$ witnesses
  through $X$, including the endpoint.
- `quantitative_odd_almost_full_three_plus_epsilon` (210–218) gives, for
  every real $\varepsilon>0$, a $c_\varepsilon>0$ valid for every $S,A$
  with $D_-(P_{S,A})\ge c_\varepsilon/A^{3+\varepsilon}$. The exponent
  is real. There is no assertion for $\varepsilon=0$.
- `quantitative_odd_pure_power_six` (223–231) gives a single $c>0$ and
  lower bound $c/A^6$ for every $S,A$. This is the exponent obtained
  by taking $\varepsilon=3$ in the previous bound.

### Weakest step 3 — Uniformity and consequences of the lower bound

The denominator is positive even at $A=1$. Its range matters. Extending
the formula uniformly down toward $A=e^{-1}$ would force an unbounded
lower bound for a density at most $1/2$. The Claim omits parameter ranges,
so I use those stated in the challenge. The lower density is taken among
all integers. Conditioning on odd inputs instead would double it.

A positive liminf lower bound yields an eventual count bound after
halving its constant. The reverse implication follows by dividing by
$X>0$ and taking the liminf. The two existential constants need not
coincide. A cutoff uniform in $S$ would fail since one may delete an
arbitrarily long initial segment and retain odd density one. For the
power bound, $t=\log A\ge0$ gives
$1+t\le\max(1,4/\varepsilon)e^{\varepsilon t/4}$, so absorbing the
fourth power costs only a factor depending on $\varepsilon$.

For a fixed $S$ and any finite threshold, choose $A\ge1$ larger than
that threshold. Positive lower density prevents $P_{S,A}$ from being
bounded. Thus even the odd subtype has ratios above that threshold in
every tail. This argument needs no uniform cutoff or exchange of limits.
Neither the word “sharp” nor the descriptions of proof methods in the
comments yield a matching upper bound, optimal exponent or method claim
from these types.

### Small positive ratios

Let $Q_\delta(n)$ mean $0<f(n)\le\delta n$. The first inequality
excludes all sentinel values. Equality at the upper endpoint counts.

- `small_ratio_count_le_cubic` (238–242) asserts that one real $C>0$
  works for every real $\delta>0$ and every natural $X$, with
  $\#\{n\le X:Q_\delta(n)\}\le C\delta^3X$. This is the claimed
  finite bound, including $X=0$ where both sides vanish. At $X=1$,
  $\delta=1$, the witness $f(1)=1$ forces $C\ge1$. Negative $\delta$
  would make the right side negative for $X>0$ and is excluded.
- `small_ratio_upper_density_le_cubic` (246–252) asserts that some
  $C>0$ works for all real $\delta>0$ with $D_+(Q_\delta)\le C\delta^3$.
  The finite bound gives this by division for $X\ge1$ and passage to
  limsup. The density bound alone gives no finite-cutoff guarantee with
  that same constant.
- `littleO_on_subtype_imp_represented_density_zero` (257–265) takes any
  subset $S$ with real little-o on its subtype and concludes that
  $S\cap\{n:R(n)\}$ has natural density zero in all naturals. A finite
  or empty $S$ has this conclusion regardless of its subtype filter.
  For infinite $S$, fixing $\delta>0$ leaves only finitely many represented
  elements of $S$ outside $Q_\delta$. Their normalized count tends to
  zero. The resulting upper density is bounded by $C\delta^3$ for every
  $\delta>0$, hence is zero. Nonnegativity gives the asserted limit.
  This implication by itself allows a density-one set of unrepresented
  inputs. The large-ratio targets supply the separate obstruction.

### Represented inputs and aliquot values

- `f_sigma_le` (271–273) takes every natural $n\ge1$ and asserts
  $0<f(\sigma(n))\le n$, where $\sigma$ sums all positive divisors.
  The whole divisor list is an allowed prefix, including at $n=1$.
- `frequently_represented_small_ratio` (278–280) quantifies over every
  real $\varepsilon>0$ and natural $B$, then gives a natural $N\ge B$
  with $0<f(N)<\varepsilon N$. This ensures an unbounded represented
  domain and liminf zero there by nonnegativity. Conversely on such a
  domain a zero liminf must supply a witness on each tail. The preceding
  inequality also suffices for these witnesses. For $n=k!$,
  $\sigma(n)/n=\sum_{d\mid n}1/d\ge\sum_{j=1}^k1/j$, which grows
  without bound since each dyadic block contributes at least $1/2$.
  Take $k$ large enough that $n\ge B$ and the sum exceeds $1/\varepsilon$,
  then take $N=\sigma(n)$.
- Write $s(m)$ for the sum of positive proper divisors. Set
  $U=\{s(2d):d\ge1\}$ and
  $V=\{N:N\text{ even},\ \exists m\ge1,\ N=s(m)\}$ over the naturals.
  `cofactor_two_lower_density_eq_even_aliquot` (285–288) gives
  $D_-(U)=D_-(V)$. `cofactor_two_upper_density_eq_even_aliquot`
  (293–302) gives $D_+(U)=D_+(V)$. In each case one counts distinct
  outputs through $X$ with no bound on the input witnesses. For $2d$
  the largest proper divisor is $d$, so summing the proper divisors is
  exactly the prefix through $d$. Evenness applies to the output in $V$
  and the input in $U$. In fact $s(2)=1$ belongs only to $U$, and
  $s(1)=0$ belongs only to $V$. The equalities imply that if either
  natural density exists, both exist and agree. They assert neither set
  equality nor existence of a density.

## Checklist

These findings concern the statement comparisons and logical transfers
above for all 21 targets.

- **Quantifiers and scope — preserved.** The numbered third answers
  have the global scope detailed above. The separate subtype statement
  supplies “every”. Odd and ordinary exceptional sets, strict and weak
  endpoints, and eventual and all-cutoff bounds remain distinct.
- **Circularity — no circular transfer.** No conclusion is used to define
  its objects. The comparisons require no termination assumption or
  induction. Proof circularity is outside this statement review.
- **Models and conventions — preserved.** Truncation, positive moduli,
  finite counts and cofinal subtype tails give the transfers explicitly.
  No averaged dynamics or model-class extension is involved.
- **Finite or statistical overreach — absent.** No heuristic, sampling,
  independence inference or finite extrapolation supports the conclusion.
  The examples test proposed readings.
- **Uniformity — preserved.** The constants precede the sets, thresholds
  and cutoffs where required. Only the exponent variant permits dependence
  on $\varepsilon$. The eventual bound allows a varying cutoff.
- **Extremal conclusions — preserved within scope.** Minimum, limsup,
  liminf and count normalization are checked in their stated units.
  No optimality assertion is inferred.
- **Consequences and composition — sufficient.** The universal subtype
  target supplies all three answers. The quantitative and exception
  clauses are present separately. No unproved assertion that nearly all
  inputs are represented is used.
- **Computation — inapplicable.** The comparison is mathematical.
  There is no numerical enclosure, capped search or testing harness.
- **Reproduction — inapplicable.** No computation, rerun claim, cached
  result or gate is used as evidence.
- **Source and verdict fidelity — limited to the extraction.** I checked
  every registered name against its type and the supplied prose. For
  additional results absent from the short Claim the comparison is to
  the challenge's own descriptions. No earlier verdict was supplied or
  quoted.

## Premises and limits of the verdict

The only semantic assumptions are the usual meanings of the imported
natural divisor sets, enumeration, least witness, cardinality, casts,
orders, asymptotics and limits used above. I read their uses and the four
local definitions in the challenge. I did not inspect the imported
library, toolchain files, dependency manifest, solution module, original
README or linked formulation. Exact agreement with those separate files
is unexamined. No external proof, local claim ledger row, pending result
or prior acceptance is a premise. The implications between target types
are conditional mathematical checks, with no dependency on acceptance
order.

**Refutation-failed** for statement fidelity and full problem coverage
under the stated conventions. This verdict does not certify any proof,
the identity of a compiled declaration, or the descriptions of how a
proof was obtained.
