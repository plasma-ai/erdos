---
name: integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/verify/statement_fidelity/report
title: "Problem 796 — Independent Lean statement review"
desc: |
  Review of statement fidelity for Problem 796.
created: 2026-12-22T04:53:58Z
updated: 2026-12-22T04:53:58Z
---

# Problem 796 — Independent Lean statement review

***

## Subject

An independent reviewer (GPT-6), separate from authorship and working in a
fresh context, examined the packet frozen 2026-12-22T04:24:08Z on
2026-12-22 at 04:30 UTC. The question is whether the sole selected type
`Erdos796.erdosProblem796` states each of the following results under the
strict, unordered, distinct-factor convention and natural logarithms.

- `wiki/problems/integer_sequences/E0796/_index.md`, Statement, lines 25–35,
  with lines 38–39 and the variant discussed at lines 48–52.
- `library/integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/erdos_problem_796.md`,
  the proposed result in full.
- `wiki/problems/integer_sequences/E0796/claims/2026_07_15_gajjala.md`,
  lines 38–48, including its additional assertions about the constant.

The comparison files under that library card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`. The analysis and witnesses
below are self-contained. There is no computational leg.

## Independence and reading

I had no role in preparing the target, the proposed result or the proof.
The allowed material was the frozen packet only. I read `subject.md`,
the two comparison files, `verification.md` (the supplied `docs/verification.md`)
and `NOTICE`. I did not read `LICENSE`. I used the supplied extracts for the
page texts. The inputs stayed unchanged during review. I received no prior
verdict, private rationale or other excluded material and made no outside
search.

Under items 5 and 7 of “A separate Lean formalization”, the supplied
`Challenge` is the comparison statement. Its only imports are Mathlib's
`NumberTheory.PrimeCounting`, `Analysis.PSeries` and
`Analysis.SpecialFunctions.Log.Basic`. The configuration pairs it with
`Erdos796.FullProof` and names just `Erdos796.erdosProblem796`, with no
separate definition targets. The packet locates the source declaration in
`Erdos796/FullProof.lean` line 33 and its definitions in `Erdos796/Core.lean`
lines 19, 26–27, 30–31, 36–38 and `Erdos796/Statement.lean` lines 22–23,
26–27, 30–34, 38–39, on Lean 4.30.0. These are supplied locators. I did
not inspect those modules or verify the toolchain.

## Restatement

For every natural $n$, consider all subsets of the integers from $1$ to $n$
inclusive. Keep a subset just when, for every natural $m$, at most two pairs
of its elements $x<y$ satisfy $xy=m$. Let $G(n)$ be the largest cardinality
left. There is a single finite real $c$ such that for every real
$\varepsilon>0$ some natural $N\ge2$ makes

$$
\left|\frac{G(n)\log n}{n}-\log\log n-c\right|<\varepsilon
$$

hold for **every** natural $n\ge N$. In the challenge, `g3` is $G$.
The theorem has type `ErdosProblem796`, which binds $c$ existentially
around `HasSecondOrderConstant c`. The target has no other hypothesis or
conjunct.

## Weakest steps and independent derivations

1. **Representations (lines 18–24).** Reading `Finset.Icc` as inclusive,
   `positiveIcc` gives exactly the permitted elements. In
   `strictProductRepCount` the Cartesian product contains both orientations
   once and every diagonal once. Sorting a two-element subset gives its
   unique increasing orientation. Forgetting order in a surviving pair
   inverts sorting. The product test is exact natural multiplication.
   Thus the filtered cardinality counts precisely the required
   representations. `Admissible` imposes subset membership and the bound
   for every $m$, including products above $n$. Zero has no representation,
   as do all nonpositive or nonintegral values if considered. For a natural
   count, $\le2$ is exactly $<3$. The general $k$ introduces notation only.

2. **Maximum (lines 26–28).** The powerset lists every candidate exactly
   once, and filtering retains exactly the valid ones. The empty subset
   always survives. With ordinary natural-number order and bottom $0$,
   `Finset.sup Finset.card` takes the largest of finitely many cardinalities
   and $0$. Since a surviving subset already has size $0$, this value is
   attained, even at $n=0$. No infinite-set supremum or unattained optimum
   enters the definition.

3. **Normalization (lines 32–48).** Read `Real.log` as natural logarithm,
   all indicated casts, subtraction and division as real arithmetic, and
   `Tendsto` from natural `atTop` to `𝓝 c` in the usual real topology.
   For $n\ge2$, put $S=n/\log n>0$. The functions `leadingTerm` and
   `secondOrderScale` are $L=S\log\log n$ and $S$ respectively.
   The normalized residual is
   $R=(G-L)/S=G\log n/n-\log\log n$. Hence the existential outside the
   limit says exactly what the restatement says. If $R\to c$, take
   $e(n)=R(n)-c$ on this tail. Then $e(n)\to0$ and $G=L+(c+e)S$.
   Conversely, that expansion gives $R=c+e\to c$. Any exceptional initial
   values at $0,1$ under totalized logarithm or division disappear by
   enlarging $N$. Restricting to positive integers gives the same tails.

## Strongest attack and coverage

**Extra information about the limit.** A real limit is unique, but the
type gives no numerical identification or interval. To test a possible
inference from the normalization and cardinality bounds, take
$H_d(n)=\lfloor L(n)+dS(n)\rfloor$ for large $n$ with $d=16$. This is
eventually between $0$ and $n$ since $(\log\log n+d)/\log n\to0$ from
above. Rounding changes its normalized residual by at most $1/S\to0$,
so its limit is $16$. This tests inference from the form alone.
$H_d$ is no substitute for $G$ and gives no disproof of the claimed bounds
for the actual extremal function. Those would require further information
about $G$.

**Square products.** I also tried excluding every square value of $m$.
For $n=36$ and $A=\{1,2,4,9,18,36\}$, the pairs $(1,36),(2,18),(4,9)$
all count for $36$. The other products are $2,4,9,18,8,18,72,72,144,162,324,648$,
none occurring three times. A blanket square exemption would accept this
set. Among unordered factorizations of $a^2$, the condition $a_1<a_2$
excludes only the repeated factorization $(a,a)$. The target counts
all three distinct-factor representations and correctly rejects the set.

**Verdicts by scope**

- **Proposed result and current problem Statement — full equivalence,
  refutation-failed.** Both directions of the limit calculation give
  exactly the expansion with second term scaled by $n/\log n$. The target
  expresses the complete affirmative answer.
- **Historical variant — different scale.** With $n/(\log n)^2$ the
  required convergent quantity would be $R(n)\log n$. Its convergence to
  a finite value would imply $R(n)\to0$. Even a zero limit for $R$ alone
  would lack the rate needed, as $R(n)=1/\sqrt{\log n}$ illustrates.
  The target does not state that variant.
- **Claim excerpt — partial coverage.** The affirmative existence and
  expansion match. Neither a strict nor a closed interval from $1$ to
  $15$ occurs. There is no $M$, compatible-cofactor problem, $\Gamma$,
  formula $c=1+M+\Gamma$, bound $4/15\le\Gamma<13$ or bound $M<933/1000$
  in the selected type. Taken conditionally, the formula and upper bounds
  give $c<14.933$, while $c>1$ would follow from the displayed lower bound
  on $\Gamma$ with, for example, $M>-4/15$. The quoted upper bound on $M$
  alone supplies no such lower bound. I have not checked the README
  attribution or independently established or refuted any of these extras.

## Checklist and premises

- **Quantifiers and scope.** Exact. One $c$ works on the entire tail,
  with no density exceptions, averaging or subsequence.
- **Circularity.** None in the equivalence. No induction or termination
  premise enters. Proof circularity is outside the supplied text.
- **Model and conventions.** The sorting bijection and finite maximum
  preserve the objects. No system extension or relaxed model is used.
- **Finite and statistical overreach.** None. The examples distinguish
  interpretations only. No sampling or statistical inference enters.
- **Uniformity.** $N$ may depend on $\varepsilon$ for the fixed limit.
  There is no uniformity in $k$, error rate or exchange of limits.
- **Extremal conclusions.** Attainment in cardinality units follows above.
  The limit is real, with no sharp numerical bound asserted in Lean.
- **Consequences and composition.** Full for the displayed question.
  The stronger constant assertions are outside the conclusion.
- **Computation and reproduction.** Inapplicable to this reading. No
  numerical enclosure, test harness, cached gate or rerun claim is used.
- **Source and verdict fidelity.** Checked against the supplied texts
  only. Historical and README attributions and prior rulings are outside
  this review.

No local claim, ledger row or external mathematical theorem is taken as
a premise of the comparison. The stated ordinary Mathlib semantics are
assumptions of this source reading. The challenge proof is `sorry`. Neither
that placeholder nor the configuration establishes elaboration, proof
validity, allowed axioms in use, or identity of definitions and theorem
types across modules. Those require separate checks. This verdict concerns
statement fidelity only.
