---
name: arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/statement_fidelity/report
title: "Problem 367, part (i) — statement fidelity"
desc: |
  Review for Problem 367. The proof covers the weak bound for each fixed
  number of factors. The stronger exponent is a separate question.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:00:28Z
---

# Problem 367, part (i) — statement fidelity

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the text on
2026-12-22 at 02:52 UTC. The subject was frozen at 02:51:25 UTC that day.
The target is `Erdos367.erdos_367.parts.i` in archive member
`Challenge.lean` (lines 27–31), with `Erdos367.B` (lines 22–23),
from `max-otc/crx-erdos-367`, registry PALOMAR-2026-12-08-000078-v2.
The question is whether this type suffices for the fixed-length product
bound, and which of the two exponents it covers.

The allowed and actual inputs were the frozen challenge, the mathematical
extract and the verification rules. The extract supplied these passages:

- `wiki/problems/arithmetic_functions/E0367/_index.md`, lines 26–34.
- `wiki/problems/arithmetic_functions/E0367/claims/2026_12_12_guillabert.md`,
  lines 37–40.
- `library/arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i.md`,
  lines 14–24.
- `library/diophantine_problems/openai_2026_abc_conjecture_lean/abc.md`,
  lines 17–18 and 22–28.

I had no role in constructing the subject and read the supplied text in a
fresh context. No revisions, author explanations, proof material, prior
judgments or outside searches informed the comparison. The checks below
are mathematical readings of the fixed text.

## Restatement

For each natural number $k\ge1$ there is a function $e:\mathbb N\to\mathbb R$
tending to zero such that, from some natural $N$ onward, each $n\ge N$ satisfies

$$
\prod_{j=0}^{k-1}\ \prod_{\substack{p\ {\rm prime}\\v_p(n+j)\ge2}}
p^{v_p(n+j)}\ \le\ n^{2+e(n)}.
$$

The inequality compares real numbers. The exponent and the threshold can
depend on $k$. No conjectural hypothesis occurs in the type.

## Weakest steps

1. **Exact prime powers.** For positive $m$, the support of its factorization
   consists of its prime divisors. The filter keeps $v_p(m)\ge2$, and the
   exponent in the product is the full $v_p(m)$. Thus the only deleted factors
   of $m$ are primes dividing exactly once, each deleted once. For $m=24$ the
   value is $8$, distinguishing this definition from both division by the
   radical and taking the largest square divisor. The empty product gives $1$
   at $m=1$ and for every squarefree $m$.
2. **Little-oh.** Against the constant real function $1$, the little-oh
   condition eventually bounds $|e(n)|$ by each positive tolerance.
   This is convergence to zero in both directions, using half the tolerance
   when a strict bound is required. The eventual inequality imposes a second
   tail condition on the same $e$.
3. **Implicit constant.** The displayed inequality implies the first
   question's bound with constant $1$. Conversely, if the bound has a fixed
   positive factor $C_k$ and exponent $2+f(n)$ with $f(n)\to0$, take
   $e(n)=f(n)+\log(\max(1,C_k))/\log n$ for $n\ge2$ and assign arbitrary
   initial values. The added term tends to zero. This removes the factor
   without changing the order of quantifiers.

## Strongest attack

I tried to extract the suggested bound with exponent exactly $2$ from
the convergence of $e$. That would require control of $n^{e(n)}$ by a
constant for fixed $k$. On $n\ge2$, the allowed rate
$e(n)=1/\sqrt{\log n}$ gives $n^{e(n)}=\exp(\sqrt{\log n})$, which is
unbounded. This separates the two estimates as forms of control. It
supplies no counterexample for the particular arithmetic product. The
claim and result excerpt both stop at the first estimate.

## Checklist

- **Quantifiers and scope.** Match. The natural interval `Ico` includes $n$
  and excludes $n+k$, hence has exactly $k$ terms even at $k=1$. At infinity
  one can require $n\ge2$, so factorization at zero and real powers of zero
  cannot change the answer. Every sufficiently large $n$ is covered.
- **Circularity.** No conclusion is assumed. The sole antecedent $1\le k$
  restricts the parameter. There is no induction or termination premise.
- **Model and conventions.** Match. The inner arithmetic and outer finite
  product are in the naturals. The cast of the whole product is exact and
  the exponent is real. There is no averaging, substitution of another
  arithmetic function or exceptional set.
- **Finite and statistical overreach.** Absent. The example checks the
  interpretation of a factor. The correspondence holds prime by prime,
  independently of numerical examples or sampling.
- **Uniformity.** Match for fixed $k$. Neither a single threshold for all
  lengths nor a bound for $k$ varying with $n$ is required.
- **Extremal conclusions.** Inapplicable. Neither an optimal exponent nor
  an attained constant is asserted.
- **Consequences and composition.** The argument removing the constant
  checks both readings of the first question. The second estimate remains
  outside the target.
- **Computation.** Inapplicable. There is no numerical enclosure, statistical
  inference or finite certificate to validate.
- **Reproduction.** Inapplicable. The comparison uses no executable test,
  cached result or reported run.
- **Source and verdict fidelity.** Both supplied result passages agree with
  the type, including its lack of an external hypothesis. No prior review
  finding enters this assessment.

## Premises and limits

The radical and strict abc bound in the extract are absent from the type
and from the definition of $B$. The comparison uses neither as a premise.
There is no local theorem dependency for this reading. I assumed the usual
meanings of the imported mathematical operations. I did not inspect a
solution, verify an import, check the provenance comment or perform a build
or replay. The challenge contains a placeholder for the proof.

## Verdict

**refutation-failed** for the statement fidelity of
`Erdos367.erdos_367.parts.i`. It states the entire claimed answer to the first
question. Coverage of Problem 367 is partial. The proposed $O_k(n^2)$
bound is a separate question.
