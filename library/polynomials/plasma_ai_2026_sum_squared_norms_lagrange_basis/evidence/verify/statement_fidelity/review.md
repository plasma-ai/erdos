---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 1131 targets"
desc: |
  The reviewer's report of 2026-12-02 on whether the five Lean targets of the
  Problem 1131 formalization say what the claim page says: verdict
  refutation-failed, with a finding on each target and each Covers sentence.
created: 2026-12-02T23:36:59Z
updated: 2026-12-02T23:36:59Z
---

# Statement-fidelity review of the Problem 1131 targets

***

## Subject and independence

**Reviewer.** Independent statement-fidelity reviewer, working in a fresh
context and given only the assignment. I took no part in writing the claim,
the problem page or the Lean development, and I had not seen the context in
which they were written. Model: Claude Opus 5.5. A grader distinct from me and
from the authors grades this report.

**Date of examination.** 2026-12-02 (UTC), after the freeze time below.

**Frozen corpus subject**, frozen 2026-12-02T23:01:52Z:

- `library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/assets/statement_fidelity/mathematical_subject.md`:
  the problem's Statement and the claim's Claim and Covers paragraphs.
- `library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/assets/statement_fidelity/Challenge.lean`:
  the external statement file.

**External source.** The public repository `plasma-ai/erdos-1131` at commit
`45f16ed254bd0fc300f94413458a817bf5aa706c`, on Lean and Mathlib
`v4.35.0-rc4`, read in an extracted, built copy. The Lean modules read, by
paths relative to that tree: `Challenge.lean`, `Solution.lean`,
`Erdos1131/Statement.lean`, `Erdos1131/FinalAssembly.lean`, all in full. The
`Challenge.lean` of the tree is byte-identical to the frozen copy above
(checked with `cmp`).

**Claim scope and conventions.** The claim is the Claim and Covers paragraphs,
read against the problem's Statement. The assignment's table assigns its
parts to the five theorems `Erdos1131.erdos_1131`,
`Erdos1131.minI_upper_bound`, `Erdos1131.minI_lower_bound`,
`Erdos1131.not_tendsto_one` and
`Erdos1131.lagrangeIntegral_explicit_lower_bound`. The conventions are the
ones the Lean files fix (Restatement below); the assignment adds none. The
question is only whether the targets say what the claim's sentences say. The
correctness of the proofs, priority and novelty are outside this review.

**Allowed material** (assignment, section 3.3): the assignment; the two frozen
files above; in the external tree the four modules listed above; the source
of Mathlib and of Lean's core library at the pinned revisions, for the names
the targets reach; and, at the corpus commit of 2026-12-02T23:01:52Z,
`docs/verification.md` in full, `docs/anatomy.md` sections "Tiers" and
"Problems and claims", and `docs/lean_authoring.md` sections "Statement
fidelity and data discipline" and "Statement fidelity and validation".

**Material actually read.**

- The assignment, in full.
- Both frozen files, in full.
- `Challenge.lean`, `Solution.lean`, `Erdos1131/Statement.lean`,
  `Erdos1131/FinalAssembly.lean` of the external tree, in full. Proof text
  visible in them was read as text and not audited.
- `docs/verification.md` in full; the two sections of `docs/anatomy.md` and
  the two sections of `docs/lean_authoring.md` named above. To find the
  sections I listed the heading lines of those two pages; I read no other
  section.
- Mathlib, paths relative to the Mathlib package root, definitions read in
  full and lemma statements read: see Premises for the list.
- Lean core, paths relative to the Lean source root: `Lean/Environment.lean`
  (`ModuleIdx`, `Environment.getModuleIdxFor?`), `Lean/Util/FoldConsts.lean`
  (`Expr.getUsedConstants`), `Init/Data/Function.lean` (location of
  `Function.Injective`).

**Independence and exposure.** I read nothing about the problem or the result
beyond the material above: no problem or claim page, no source card, no
evidence folder or review record, no part of the external tree outside the
four modules, no web page, and no message. I ran no git command on the corpus
other than `git show` of the three rule pages at the named commit. Two facts
to disclose, neither carrying text about this subject. First, my context held
from the start the organization's and the repository's general instruction
files for coding agents; they state general working rules and say nothing
about Problem 1131, this claim or the Lean development. Second, to find the
report folder I listed the directory names of the claim card's `evidence/`
and `evidence/verify/` folders, which showed the names of files there
(`_index.md`, a replay receipt, `assets`, `util`); I opened none of them. The
`Challenge.lean` and `FinalAssembly.lean` module documentation, which is part
of the allowed read, carries attribution history and an outline of the proof
architecture; I did not rely on either, and they are not under review.

**Frozen subject unchanged.** I read the two frozen files at their paths on
the date of examination, after the freeze time, and did not change them. The
read rules do not let me compare them with the freeze commit. What I can
record is that the frozen `Challenge.lean` is byte-identical to the external
tree's copy, and that the frozen `mathematical_subject.md` states the freeze
time above.

**Independent code.** Three files under
`library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/util/`:

- `ChallengeFidelity.lean` imports `Challenge`. Its command `#dump_targets`
  prints, under `pp.all`, the declaring module, the type and, for a
  definition, the value of the three definitions and five targets, then each
  constant they mention that is not from a `Mathlib`, `Init`, `Std` or `Lean`
  module, with its module. Its theorems, in namespace
  `Erdos1131.FidelityPins`, fix the meaning of the definitions and bound
  shapes: `lagrangeIntegral_nonneg`, `nodeSets_nonempty`, `minI_isGLB`,
  `bounds_iff_tendsto`, `littleO_form_iff` and `bound_targets_iff`.
- `SolutionStatements.lean` imports `Solution` and runs the same
  `#dump_targets`, so that its output can be compared line by line with the
  first file's.
- `constant_decimal.py` computes the decimal value of
  $\Gamma(1/4)^4/(16\pi^2)$ by three routes and exits with status 1 unless they
  agree and the value begins `1.0942198076`.

Rerun commands, from the corpus root, with `<tree>` the extracted external
tree at the pinned commit, built, and `<util>` the folder above:

```sh
lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <util>/ChallengeFidelity.lean > challenge.txt
lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <util>/SolutionStatements.lean > solution.txt
diff challenge.txt solution.txt
python3 -I <util>/constant_decimal.py
```

Give the two `.lean` files by absolute path if `lake env` runs from another
directory. The `+leanprover/lean4:v4.35.0-rc4` selector matters: the plain
form `lake -d <tree> env lean <file>` takes the toolchain of the current
directory, which here was Lean 4.36.0, and that Lean refused the tree's
`.olean` files ("incompatible header"). I record this as a defect of the
compile command in my operating instructions; I worked around it without
touching the tree, and it does not bear on the verdict.

What they printed:

- `ChallengeFidelity.lean`: exit 0, no error and no warning, 35 lines of
  output. Every `module:` line reads `Challenge`, and the only non-library
  constants the eight declarations mention are `Erdos1131.nodeSets`,
  `Erdos1131.lagrangeIntegral` and `Erdos1131.minI`, all from `Challenge`. All
  six pin theorems were accepted by the kernel. Key fragments of the
  `pp.all` output are quoted in the Restatement.
- `SolutionStatements.lean`: exit 0, 35 lines. `diff` against the first
  output shows differences only on the 8 `module:` lines (`Challenge` becomes
  `Erdos1131.Statement` for the three definitions and `Solution` for the five
  theorems) and on the 8 `constant:` lines (the same three definitions, now
  from module `Erdos1131.Statement`). No `type:` or `value:` line differs.
- `constant_decimal.py`: exit 0, printing

  ```text
  pi (Machin)               = 3.14159265358979323846264338327950288419716939937510582097493
  Gamma(1/4) (Stirling)     = 3.62560990822190831193068515586767200097175877864686494119362
  c* double precision       = 1.0942198076132388
  c* Stirling, 60 digits    = 1.09421980761323831941838497035223226918700316276850923200255
  c* AGM, 60 digits         = 1.09421980761323831941838497035223227162968636141278336105963
  routes agree: True; value begins 1.0942198076: True
  ```

  The two 60-digit routes differ in the 36th digit, which is the truncation
  error of the ten-term Stirling series at $1/4+60$.

## Restatement

### The claim

The problem's Statement: for $x_1,\dots,x_n\in[-1,1]$ let
$l_k(x)=\prod_{i\ne k}(x-x_i)/\prod_{i\ne k}(x_k-x_i)$ and
$I=\int_{-1}^1\sum_k|l_k(x)|^2\,dx$. It asks for the minimal value of $I$
and whether $\min I=2-(1+o(1))/n$.

The Claim, in my words. Fix $n$. For $n$ distinct nodes in the closed interval
$[-1,1]$, with Lagrange basis polynomials $l_k$, let
$I=\int_{-1}^1\sum_k l_k(x)^2\,dx$, and let $m_n$ be the infimum of $I$ over
all choices of $n$ distinct nodes. Then:

1. $n(2-m_n)\to c^*=\Gamma(1/4)^4/(16\pi^2)$ as $n\to\infty$, a number whose
   decimal expansion begins $1.0942198076$;
2. equivalently, $m_n=2-c^*/n+o(1/n)$;
3. since $c^*\ne1$, $n(2-m_n)$ does not tend to $1$, so the problem's
   asymptotic $\min I=2-(1+o(1))/n$ is false;
4. for every $n\ge1$ and every choice of $n$ distinct nodes in $[-1,1]$,
   $I\ge2-807/n$.

The Covers paragraph: the claim answers the second question (no); for the
first question it gives the first-order asymptotic of the least value and no
exact value for any fixed $n$; it does not assert that the infimum is
attained; and it gives no rate of convergence and no minimizing nodes.

### The definitions, unfolded

From `Challenge.lean` (identical in `Erdos1131/Statement.lean`):

- `Erdos1131.nodeSets n` is the set of maps $x:\{0,\dots,n-1\}\to\mathbb R$
  (`Fin n → ℝ`) that are injective (`Function.Injective`, Lean core
  `Init/Data/Function.lean`) and satisfy $-1\le x_k\le1$ for every $k$
  (`Set.Icc`, Mathlib `Mathlib/Order/Interval/Set/Defs.lean`:
  `{x | a ≤ x ∧ x ≤ b}`, a closed interval). So a node set is an ordered
  $n$-tuple of distinct points of $[-1,1]$, endpoints allowed.
- `Erdos1131.lagrangeIntegral x` is

  ```lean
  intervalIntegral
    (fun t => ∑ k, (Polynomial.eval t (Lagrange.basis univ x k)) ^ 2)
    (-1) 1 volume
  ```

  The `pp.all` value confirms this parse. Abridged, the body of `Finset.sum`
  is

  ```text
  @HPow.hPow Real Nat Real …
    (@Polynomial.eval … t (@Lagrange.basis … (Fin n) … Finset.univ x k)) 2
  ```

  so the square is inside the sum. The endpoints are `-1` and `1` in that
  order, and the measure is `MeasureSpace.volume` of `Real.measureSpace`,
  Lebesgue measure.

  - `Lagrange.basis s v i` (Mathlib `Mathlib/LinearAlgebra/Lagrange.lean`) is
    `∏ j ∈ s.erase i, basisDivisor (v i) (v j)`, and
    `basisDivisor x y = C (x - y)⁻¹ * (X - C y)`. With `s = univ` this is
    $l_k(X)=\prod_{j\ne k}(X-x_j)/(x_k-x_j)$, the problem's polynomial. For
    injective $x$ no factor has a zero denominator; `basisDivisor x x = 0`
    would make the product degenerate, but node sets exclude it. For $n=1$ the
    product is empty and $l_1=1$.
  - `intervalIntegral f a b μ` (Mathlib
    `Mathlib/MeasureTheory/Integral/IntervalIntegral/Basic.lean`) is
    $\int_{(a,b]}f\,d\mu-\int_{(b,a]}f\,d\mu$. With $a=-1\le b=1$ the second
    set is empty, so $I(x)=\int_{(-1,1]}\sum_k l_k(t)^2\,dt$. The integrand is
    a polynomial, so it is integrable on the bounded interval, the endpoint is
    a null set, and the value is the Riemann integral $\int_{-1}^1$. The
    integral returns $0$ for a non-integrable function, a case that never
    arises here.
  - For real $t$, $|l_k(t)|^2=l_k(t)^2$, so the integrand is the problem's.
- `Erdos1131.minI n` is `sInf (lagrangeIntegral '' nodeSets n)` for the real
  `InfSet` instance (Mathlib
  `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`): `sInf s = -sSup (-s)`,
  and `sSup s` is a chosen least upper bound when `s` is nonempty and bounded
  above, and `0` otherwise. So `minI n` is the true infimum when the set of
  values is nonempty and bounded below, and `0` otherwise. The pin
  `Erdos1131.FidelityPins.minI_isGLB` proves that for every $n$ the set is
  nonempty (the node set $k\mapsto1/(k+1)$, `nodeSets_nonempty`) and bounded
  below by $0$ (`lagrangeIntegral_nonneg`), and that `minI n` is its greatest
  lower bound. The default value never applies.
- The constant `Real.Gamma (1 / 4) ^ 4 / (16 * Real.pi ^ 2)`. The `pp.all`
  type shows `Real.Gamma (@HDiv.hDiv Real Real Real … 1 4)`: the argument is
  the real number $1/4$, not natural-number division $1/4=0$. The power is
  applied to $\Gamma(1/4)$, and the denominator is $16\pi^2$. `Real.Gamma s`
  (Mathlib `Mathlib/Analysis/SpecialFunctions/Gamma/Basic.lean`) is the real
  part of `Complex.Gamma s` and equals $\int_0^\infty e^{-x}x^{s-1}\,dx$ for
  $s>0$ (`Real.Gamma_eq_integral`), so $\Gamma(1/4)$ is the usual value.
  `Real.pi` (Mathlib
  `Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`) is twice the
  chosen zero of $\cos$ in $[1,2]$, that is $\pi$. Call this constant $c$.
- In the four asymptotic targets `(n : ℝ)` is `Nat.cast`, the products and
  quotients are real, `Filter.atTop` on `ℕ` is $\bigsqcap_a\mathcal P[a,\infty)$
  (Mathlib `Mathlib/Order/Filter/AtTopBot/Defs.lean`), and `𝓝` is taken in
  the metric topology of $\mathbb R$. The pin `bounds_iff_tendsto` goes
  through `Metric.tendsto_atTop` and `Real.dist_eq`, so `Tendsto … atTop (𝓝 c)`
  there is ordinary convergence of a real sequence.

### The targets in ordinary words

Write $m_n$ for `minI n` and $a_n=n(2-m_n)$.

- `Erdos1131.erdos_1131`: $a_n\to c$ as $n\to\infty$.
- `Erdos1131.minI_upper_bound`: for every real $\varepsilon>0$ there is $N$
  such that $m_n\le2-(c-\varepsilon)/n$ for every $n\ge N$.
- `Erdos1131.minI_lower_bound`: for every real $\varepsilon>0$ there is $N$
  such that $2-(c+\varepsilon)/n\le m_n$ for every $n\ge N$.
- `Erdos1131.not_tendsto_one`: $a_n$ does not tend to $1$.
- `Erdos1131.lagrangeIntegral_explicit_lower_bound`: for every $n\ge1$ and
  every injective $x$ with values in $[-1,1]$, $2-807/n\le I(x)$.

At $n=0$, Lean's $y/0=0$ turns the bound shapes into $m_0\le2$ and $2\le m_0$,
but the bound targets only speak of $n\ge N$ for an $N$ of the prover's
choice, and the explicit bound assumes $n\ge1$. The value $m_0=0$ (the single
empty node set, an empty sum) agrees with the claim's definition and touches
no target.

`Solution.lean` proves five theorems of the same names whose `pp.all` types
are identical to those of `Challenge.lean`, over definitions whose `pp.all`
values are identical (Strongest attack).

## Findings on the claim table

| Part of the Claim paragraph | Lean target | Finding |
| --- | --- | --- |
| The limit of $n(2-m_n)$ | `Erdos1131.erdos_1131` | Faithful |
| The same limit, as an upper bound on $m_n$ | `Erdos1131.minI_upper_bound` | Faithful |
| The same limit, as a lower bound on $m_n$ | `Erdos1131.minI_lower_bound` | Faithful |
| $n(2-m_n)$ does not tend to $1$ | `Erdos1131.not_tendsto_one` | Faithful |
| $I\ge2-807/n$ for every set of $n\ge1$ distinct nodes | `Erdos1131.lagrangeIntegral_explicit_lower_bound` | Faithful |

**Row 1.** The target states that $n(2-m_n)\to\Gamma(1/4)^4/(16\pi^2)$, with
$m_n$ the true infimum of $I$ over $n$ distinct nodes in $[-1,1]$. The claim
takes the infimum over "choices of $n$ distinct nodes" and Lean over ordered
injective tuples. $I$ is symmetric in the nodes: permuting the tuple permutes
the family $(l_k)$, and the sum over $k$ is unchanged. So the two infima are
equal. The constant, the interval, the integrand and the limit agree.

**Rows 2 and 3, and the sentence $m_n=2-c^*/n+o(1/n)$.** Each target says what
its row says: an eventual upper bound $m_n\le2-(c^*-\varepsilon)/n$ and an
eventual lower bound $m_n\ge2-(c^*+\varepsilon)/n$, with $N$ depending on
$\varepsilon$. Taken alone, they say $\liminf a_n\ge c^*$ and
$\limsup a_n\le c^*$. Together they say exactly what the "that is" sentence
says. For $n\ge1$, multiplying by $n>0$, the two bounds read
$c^*-\varepsilon\le a_n\le c^*+\varepsilon$; so having both bounds for every
$\varepsilon>0$ is the same as the limit $a_n\to c^*$. And
$m_n=2-c^*/n+o(1/n)$ means $m_n=2-(c^*+g(n))/n$ with $g(n)\to0$, that is
$g(n)=a_n-c^*\to0$, the same limit. The kernel checks both equivalences for an
arbitrary sequence and constant (`bounds_iff_tendsto`, `littleO_form_iff`),
and `bound_targets_iff` proves that the conjunction of the declared types of
the two bound targets is equivalent to the declared type of
`Erdos1131.erdos_1131`.

**Row 4.** The target states that $a_n$ does not tend to $1$, which is the
claim's sentence. The claim's further clause, that the problem's asymptotic
$\min I=2-(1+o(1))/n$ is false, follows from the same target.
`littleO_form_iff` with constant $1$ proves that
"$m_n=2-(1+g(n))/n$ for $n\ge1$ with $g(n)\to0$" is equivalent to $a_n\to1$.
The consequence also needs $\min I$ read as $m_n$; Weakest step 3 shows that
this reading is sound. "Since $c^*\ne1$": $c^*=1.09421980761\ldots$, so
$c^*\ne1$, and a real sequence has at most one limit.

**Row 5.** The target says that for every $n\ge1$ and every choice of $n$
distinct nodes in $[-1,1]$, $I\ge2-807/n$, with real division. The claim's
sentence does not repeat "in $[-1,1]$", but its $I$ is defined in the Claim's
first sentence for nodes in $[-1,1]$, so the ranges agree. As in the claim, the
inequality has content only for $n\ge404$: for $n\le403$, $2-807/n<0\le I$.
That is a property of the stated bound, not a difference between claim and
target.

**The decimal.** $\Gamma(1/4)^4/(16\pi^2)=1.0942198076132383194\ldots$ by two
60-digit routes and a double-precision route (`constant_decimal.py`). The
rendering $1.0942198076\ldots$ is a correct truncation.

## Findings on the Covers paragraph

1. "The second question of Problem 1131: the answer is no." Accurate.
   `Erdos1131.not_tendsto_one` refutes $a_n\to1$, which is equivalent to
   $m_n=2-(1+o(1))/n$ (`littleO_form_iff`). Reading the problem's $\min I$ as
   $m_n$ is sound with or without attainment (Weakest step 3).
2. "For the first question, the least value of $I$, the claim gives the
   first-order asymptotic and not the exact value for any fixed $n$."
   Accurate. `Erdos1131.erdos_1131` gives $m_n=2-c^*/n+o(1/n)$, the expansion
   to first order in $1/n$, which is the order at which the problem poses its
   second question. No target states $m_n$ for any fixed $n$. The module
   documentation's remarks on $m_0$ and $m_1$ are not targets and not the
   claim.
3. "It does not assert that the infimum is attained, and it gives no rate of
   convergence and no minimizing nodes." Accurate. `minI` is an `sInf`, and no
   target asserts attainment. The bound targets give an $N$ for each
   $\varepsilon$ with no bound on $N$, so they give no rate for
   $a_n\to c^*$. No target names a node set. The explicit bound
   $2-m_n\le807/n$ is a uniform one-sided bound of the order $1/n$; it bounds
   no error term of the limit, so it is not a rate in the sentence's sense.

The Covers paragraph claims no more than the targets settle. It omits nothing
that it needs to be accurate: the explicit bound settles no part of the
Statement beyond what the limit already gives.

No sentence needs to change. One optional precision wording: a reader might
take the explicit $O(1/n)$ bound for a "rate of convergence". If the page
wants to rule that reading out, it could replace

> It does not assert that the infimum is attained, and it gives no rate of
> convergence and no minimizing nodes.

with

> It does not assert that the infimum is attained, and it gives no rate for
> the convergence of $n(2-m_n)$ to $c^*$ and no minimizing nodes.

The sentence as it stands is true under its natural reading. This is not a
finding against the claim.

## Checklist

### Erdos audit checklist

- **Quantifiers and scope.** Pass. The limit is a full limit, not a lim inf or
  lim sup. The bound targets are eventual ($\forall\varepsilon\,\exists N\,
  \forall n\ge N$), and $N$ depends on $\varepsilon$, which is what
  $o(1/n)$ asks for. The order $\exists N\,\forall\varepsilon$ would be
  stronger and is not what is written. The explicit bound holds for all
  $n\ge1$ and all node sets, as the claim says. Boundary cases: $n=0$ is
  harmless (Restatement); $n=1$ is in the explicit bound's range, and its
  bound $2-807$ is weak and true; the endpoints $\pm1$ are allowed as nodes,
  matching the closed $[-1,1]$. No almost-all quantifier occurs.
- **Circularity.** Pass at the statement level. No target takes another
  target or an equivalent as a hypothesis. In `Erdos1131/FinalAssembly.lean`,
  `erdos_1131_proved` is derived from the two bound theorems and
  `not_tendsto_one_proved` from `erdos_1131_proved`. These are derivations,
  not circular uses. The proofs behind them are outside this review.
- **Model and convention changes.** Pass. The targets are about the actual
  objects: $I$ is built from Mathlib's Lagrange basis and interval integral,
  and $m_n$ from $I$ directly. Each Lean default was checked: `sInf` of an
  empty or unbounded set (excluded by `minI_isGLB`); division by zero (only at
  $n=0$, excluded); the interval's orientation and endpoints (from $-1$ to
  $1$, closed node range, null endpoint); the natural-number numeral in
  $\Gamma(1/4)$ (real division, by `pp.all`); the sum-of-squares parse (by
  `pp.all` and by the `∑` syntax, whose body is parsed at precedence 67, below
  `^` at 75); the coercion `Nat.cast`; and the filter and topology (ordinary
  convergence, by `bounds_iff_tendsto`).
- **Finite and statistical overreach.** Not applicable. No target and no
  claim sentence rests on finite cases or statistics.
- **Uniformity.** Pass. The constant $807$ is uniform in $n$ and in the nodes,
  and the target quantifies over both. The thresholds $N$ of the bound targets
  depend on $\varepsilon$, and the claim asserts no uniformity for them. No
  exchange of limits occurs in a statement.
- **Extremal conclusions.** Pass. $m_n$ is checked in its own units: it is the
  greatest lower bound of the exact set of values (`minI_isGLB`). The claim
  says "infimum" and, in Covers, does not assert attainment. Weakest step 3
  treats the problem's "min".
- **Consequences and composition.** Pass. The "that is" sentence, "since
  $c^*\ne1$", "does not tend to $1$" and "is false" were each checked on
  their own (Rows 2–4).
- **Computation.** Pass for my own computation. The subject makes no
  computational claim. My Lean pins are kernel-checked. `constant_decimal.py`
  uses 60-digit decimal arithmetic by two independent routes and a
  double-precision route, and exits 1 on disagreement.
- **Reproduction.** Pass. I reran every command I report. The operating
  instructions' compile command needed the toolchain selector to run; this is
  recorded above.
- **Source and verdict fidelity.** Pass. The claim's quotation of the problem's
  asymptotic, $\min I=2-(1+o(1))/n$, matches the Statement's display. The
  claim quotes no verifier.

### Shared canonical failure modes

- "Almost all" quietly upgraded to "all": not present. No almost-all
  statement occurs; the explicit bound's "every" is the target's
  $\forall x\in$ `nodeSets n`.
- Induction that presupposes termination: not applicable. No statement is
  inductive, and the proofs are outside this review.
- Probabilistic or averaging heuristics presented as proofs: not applicable.
  None occurs.
- Circular use of a statement equivalent to the claim: not present (see
  Circularity).
- Exceptional sets dropped from density arguments: not applicable. There is
  no density argument. The exceptional indices $n=0$ and $n=1$ were checked.
- Finite verification cited as more than base-case coverage: not applicable.
  There is no finite verification.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: not present. `minI` is defined from the actual integral, not from
  a relaxed or discretized surrogate.

### Shared named patterns

- Model-class transport instead of entailment: not applicable, since no axiom
  system or certificate class occurs. In its spirit, I compared the Lean
  objects with the claim's by unfolding and by kernel-checked equivalence, not
  by similar names.
- Uniformity over an infinite family asserted from finitely many instances:
  not present. $807$ is quantified over all $n\ge1$ in the target.
- Extremal claims audited in the claim's own units: done (`minI_isGLB`; the
  limit is in the claim's coordinate $n(2-m_n)$).
- Consequence sentences are claim surfaces: done (Rows 2–4, Covers 1–3).
- Carry hypotheses actually used by a quantified argument: pass. The explicit
  bound carries $n\ge1$ and membership in `nodeSets n`, which are the claim's
  conditions. No hypothesis that the claim needs is missing.
- A composition inherits its unproved premises: not applicable to the
  statements. No corpus claim is consumed, and the Lean proofs fall under the
  separate mechanical record. My finding is conditional on the proofs only in
  that proof correctness is not part of it.
- Reproducibility notes are claims: the subject has none. My own commands
  were rerun as written. The compile-command defect is recorded.
- Verifier quotations are claims: not applicable. The subject quotes no
  verifier, and the card's standing text is outside the subject.
- Verdict words spelled in full: done.
- Certified-bracket functions fail loudly: `constant_decimal.py` returns no
  enclosure. Its loops stop on a tolerance or a cap, and any unconverged result
  would fail the agreement check and exit 1. As the hand-checked anchor, the
  printed $\pi$ agrees with the known expansion of $\pi$ to 58 decimal places
  and the printed $\Gamma(1/4)$ with the known expansion of $\Gamma(1/4)$ to
  35, the accuracy the Stirling truncation predicts.
- A harness leg with no failing input is decoration: each leg has a failing
  input. The comparison fails, with a differing `type:` or `value:` line, if
  `Erdos1131/Statement.lean` defined `minI` with `sSup`, or if a proved type
  used a shadowing name such as `Erdos1131.Real.Gamma` or a different
  instance. (The `diff` always reports the module lines, which are expected to
  differ.) `nodeSets_nonempty` fails if
  the node range were empty, such as `Set.Icc 1 (-1)`. `bound_targets_iff`
  fails if a bound target had the sign of $\varepsilon$ reversed.
  `constant_decimal.py` fails if the value did not begin `1.0942198076`.
- A gate that reads caches instead of re-running is defective: my Lean legs
  re-elaborate my own files, but they read the declarations of `Challenge` and
  `Solution` from the tree's built `.olean` files. That those files were built
  from the sources I read belongs to the mechanical record that the assignment
  takes as given. I also read the sources, and they state the same types.

## Weakest steps

1. **The bound targets, the limit and the $o(1/n)$ form say the same thing.**
   Let $f$ be any real sequence and $c$ any real, and $a_n=n(2-f_n)$. For
   $n\ge1$, $f_n\le2-(c-\varepsilon)/n$ is $c-\varepsilon\le a_n$, and
   $2-(c+\varepsilon)/n\le f_n$ is $a_n\le c+\varepsilon$, by multiplying by
   $n>0$. If both hold for $n\ge N_1$ and $n\ge N_2$, then for
   $n\ge\max(N_1,N_2,1)$, $|a_n-c|\le\varepsilon$. Doing this for
   $\varepsilon/2$ gives the strict inequality that the metric definition
   needs. Conversely, $|a_n-c|<\varepsilon$ for $n\ge N$ gives both bounds for
   $n\ge\max(N,1)$. Choosing $N\ge1$ keeps $n=0$, where Lean's division gives
   $0$, out of the argument. For the $o$-form, put $g_n=a_n-c$; then
   $f_n=2-(c+g_n)/n$ holds identically for $n\ge1$, and the form holds with
   some $g\to0$ exactly when this $g\to0$. The kernel accepted all three
   (`bounds_iff_tendsto`, `littleO_form_iff`, `bound_targets_iff`).
2. **`minI` is the infimum for every $n$.** The map $k\mapsto1/(k+1)$ is
   injective with values in $(0,1]$, so `nodeSets n` is nonempty. The
   integrand $\sum_k l_k(t)^2$ is nonnegative and $-1\le1$, so every value
   $I(x)$ is $\ge0$. Hence the image is nonempty and bounded below, and
   Mathlib's `sInf` returns its greatest lower bound rather than the default
   $0$ (`minI_isGLB`). Since the image is nonempty for every $n$, the
   explicit bound's hypothesis `hx` can be satisfied, and that target is not
   vacuous.
3. **Reading the problem's $\min I$ as $m_n$.** The problem's question uses
   "min", and the targets use the infimum, which the Covers paragraph says
   need not be attained. If the minimum exists for every large $n$, it equals
   $m_n$ for those $n$, and the problem's asymptotic statement is word for
   word the statement about $m_n$ that `Erdos1131.not_tendsto_one` refutes.
   If it failed to exist for infinitely many $n$, the question as written
   would not be defined at those $n$, and the infimum would be its only
   meaning. In both cases the targets give the answer no. So "the answer is
   no" in Covers does not depend on attainment.

## Strongest attack

The strongest attack was to show that the statements `Solution.lean` proves
are not the statements `Challenge.lean` writes. `Challenge.lean` elaborates
in a closure of three Mathlib modules, but `Solution.lean` elaborates its five
statements in the much larger closure of `Erdos1131.FinalAssembly`, which
this review may not read. Inside `namespace Erdos1131`, a declaration such as
`Erdos1131.Real.Gamma`, `Erdos1131.Real.pi` or `Erdos1131.Tendsto` in an
unread module would shadow the Mathlib name. A new instance of higher priority
for real division, powers or the measure on $\mathbb R$ could change the
elaborated statement while its source text stayed the same. And
`Erdos1131/Statement.lean`, which supplies `minI`, `nodeSets` and
`lagrangeIntegral` to the proof, could define them differently from
`Challenge.lean`.

It failed. `SolutionStatements.lean` prints the five proved types and the
three definitions, as elaborated in the `Solution` environment, under
`pp.all`, which prints every constant by its full name and every instance and
universe explicitly. These lines are identical to the ones
`ChallengeFidelity.lean` prints from the `Challenge` environment. The only
`Erdos1131` constants they reach are `nodeSets`, `lagrangeIntegral` and
`minI`, declared in `Erdos1131.Statement`, whose `pp.all` values equal those
of `Challenge.lean`. Every other constant comes from a Mathlib, `Init`, `Std`
or `Lean` module. A Mathlib name cannot be redeclared, so equal full names
mean equal objects.

Other attacks, each of which failed:

- **Square of the sum.** If the integrand parsed as
  $(\sum_k l_k(t))^2$, it would be $1$ (Lagrange's
  $\sum_k l_k=1$, `Lagrange.sum_basis`), so $I\equiv2$ and the targets would
  be about a different object. The `pp.all` value places `HPow.hPow … 2`
  inside the `Finset.sum` body.
- **Natural-number $1/4$.** If `1 / 4` were natural-number division, the
  argument would be $0$, Mathlib's $\Gamma(0)=0$ would apply, and the
  constant would be $0$. The `pp.all` type shows real division.
- **Junk infimum.** Ruled out by `minI_isGLB` (Weakest step 2).
- **Junk division at $n=0$.** Harmless (Restatement).
- **Empty hypotheses.** `nodeSets n` is nonempty for every $n$, and $n\ge1$
  can be satisfied, so no target is empty of content.
- **Weakened bound shapes.** A reversed sign of $\varepsilon$, or the swapped
  quantifier order $\exists N\,\forall\varepsilon$, would break the
  equivalence of `bound_targets_iff`. The kernel accepted it as written.
- **Overclaim in Covers.** Each sentence was checked against what the targets
  state (Findings on the Covers paragraph).
- **Wrong decimal.** The decimal is correct to the printed digits.

## Premises

**Consumed corpus claims.** None. The Claim and Covers paragraphs name no
native corpus claim. Their one link is to the problem page, as the target of
the second question, and that is not a consumed premise. I agree with the
assignment's ledger list, so there is no dependency standing to check, and I
did not read the claim ledger.

**Explicit assumptions.**

- As the assignment states: the supplied Lean files are the files of
  `plasma-ai/erdos-1131` at commit `45f16ed254bd0fc300f94413458a817bf5aa706c`.
  A separate mechanical record compares them. Not under review here.
- Under the same record: the built `.olean` files of the extracted tree, from
  which my Lean files read `Challenge` and `Solution`, were built from those
  sources.
- Proof correctness, kernel replay and axioms of the five theorems are covered
  by the separate mechanical record and are not part of this finding.

**Lean declarations relied on, with reading depth.**

- External tree: `Challenge.lean` and `Erdos1131/Statement.lean`
  (`Erdos1131.nodeSets`, `Erdos1131.lagrangeIntegral`, `Erdos1131.minI`),
  definitions read in full and their elaborated values printed. The five
  targets in `Challenge.lean` and in `Solution.lean`: statements read in full
  and elaborated types printed. `Erdos1131/FinalAssembly.lean`
  (`minI_upper_bound_proved`, `minI_lower_bound_proved`, `erdos_1131_proved`,
  `not_tendsto_one_proved`, `lagrangeIntegral_explicit_lower_bound_proved`):
  statements read. The proof terms and the modules they cite were not read.
- Mathlib, paths relative to the Mathlib package root:
  - `Mathlib/LinearAlgebra/Lagrange.lean`: `Lagrange.basisDivisor`,
    `Lagrange.basis` (definitions read); `Lagrange.basisDivisor_self`,
    `Lagrange.basis_empty`, `Lagrange.basis_singleton`,
    `Lagrange.eval_basis_self`, `Lagrange.eval_basis_of_ne`,
    `Lagrange.sum_basis` (statements read).
  - `Mathlib/MeasureTheory/Integral/IntervalIntegral/Basic.lean`:
    `intervalIntegral` and its two `∫ … in a..b` notations (read);
    `intervalIntegral.integral_nonneg` (statement read, used in a pin).
  - `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`: the `SupSet ℝ` and
    `InfSet ℝ` instances, `Real.sSup_def`, `Real.sInf_def`,
    `Real.isGLB_sInf`, `Real.sInf_of_not_bddBelow`, `Real.sInf_empty` (read).
  - `Mathlib/Analysis/SpecialFunctions/Gamma/Basic.lean`: `Complex.Gamma`
    (header), `Real.Gamma` (definition), `Real.Gamma_eq_integral` and
    `Real.Gamma_zero` (statements).
  - `Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`: `Real.pi`
    (definition).
  - `Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean`: the `∑` syntax
    declaration (body at precedence 67).
  - `Mathlib/Order/Interval/Set/Defs.lean`: `Set.Icc` (definition).
  - `Mathlib/Order/Filter/AtTopBot/Defs.lean`: `Filter.atTop` (definition);
    `Mathlib/Order/Filter/Defs.lean`: `Filter.Tendsto` (location).
  - `Mathlib/Algebra/Polynomial/Eval/Defs.lean`: `Polynomial.eval`
    (location; meaning relied on as evaluation, confirmed by
    `Lagrange.eval_basis_self`).
  - `Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean`: `Real.volume_Icc`,
    `Real.volume_Ioc` (statements; `volume` is Lebesgue measure).
  - Statements used in the pins, read: `div_le_iff₀`, `le_div_iff₀`
    (`Mathlib/Algebra/Order/GroupWithZero/Basic.lean`), `mul_div_cancel_left₀`
    (`Mathlib/Algebra/GroupWithZero/Defs.lean`), `div_mul_cancel₀`
    (`Mathlib/Algebra/GroupWithZero/Units/Basic.lean`),
    `Metric.tendsto_atTop` (`Mathlib/Topology/MetricSpace/Pseudo/Defs.lean`),
    `Filter.Tendsto.congr'` (`Mathlib/Order/Filter/Tendsto.lean`). The kernel
    checks every other lemma the pins use; I did not read them.
- Lean core, paths relative to the Lean source root:
  `Init/Data/Function.lean` (`Function.Injective`, location; its shape is
  confirmed by its use in `nodeSets_nonempty`), `Lean/Environment.lean` and
  `Lean/Util/FoldConsts.lean` (the metaprogramming used by `#dump_targets`).

**Batch acceptance order.** Not a batch.

## Verdict and grading

**Verdict: refutation-failed.** Each of the five targets states its part of
the Claim paragraph faithfully. That holds for the objects (the Lagrange basis
over distinct nodes in the closed $[-1,1]$, the Lebesgue integral from $-1$ to
$1$ of the sum of squares, and the true infimum), the quantifiers, the
hypotheses, the conventions, the constant $\Gamma(1/4)^4/(16\pi^2)$, the
exceptional cases and the conclusions. The two bound targets together are
equivalent to the limit and to $m_n=2-c^*/n+o(1/n)$, and the kernel checks
this. The statements `Solution.lean` proves are, after elaboration, the
statements `Challenge.lean` writes. Every asserting sentence of the Covers
paragraph is true of the targets. The printed decimal $1.0942198076\ldots$ is
a correct rendering of the constant.

**Limitations.**

- This is a statement-fidelity review. It does not assess whether the proofs
  are correct, whether they use admissible axioms, or whether the result is
  new or first. A separate mechanical record covers the build and the kernel.
- The comparison of proved and written statements reads the built `.olean`
  files of the extracted tree, under the explicit assumption above.
- I could not compare the frozen files with the freeze commit within the read
  rules. I read them at their paths after the freeze time, and the frozen
  `Challenge.lean` equals the external tree's copy.
- Weakest step 3 reads the problem's "min" as the infimum. That reading is
  sound whether or not the minimum is attained, but this review does not
  establish attainment, and the claim does not assert it.
- The optional wording under the Covers findings is a precision suggestion,
  not a correction that the verdict depends on.

Grading is the grader's.
