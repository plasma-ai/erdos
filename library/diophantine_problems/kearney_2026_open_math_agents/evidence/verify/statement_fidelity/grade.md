---
name: diophantine_problems/kearney_2026_open_math_agents/evidence/verify/statement_fidelity/grade
title: "Problem 935 — Grade of the statement fidelity review"
desc: |
  Grade for Problem 935. The three statements concern the powerful part of the
  entire product.
created: 2026-12-22T02:35:23Z
updated: 2026-12-22T02:35:23Z
---

# Problem 935 — Grade of the statement fidelity review

***

**PASS** for [the report](report.md) and its **refutation-failed** verdict
on all three targets. The statements together answer all three questions
affirmatively for each fixed admissible $\ell$.

## Subject and independence

I examined the statements and report on 2026-12-22 at 02:29 UTC as an
independent mathematical grader (GPT-6). The subject was frozen on
2026-12-22 at 02:23 UTC, registry `PALOMAR-2026-12-18-000130-v1`,
archive member `Challenge.lean`. I compared the problem Statement, Claim
and the three result sections `erdos_935_parts_i`, `erdos_935_parts_ii`
and `erdos_935_parts_iii` with the definition and target types.

I worked in a fresh, isolated context distinct from the authors and the
independent statement reviewer (GPT-6). I had no role in producing the
subject or report. The allowed and actual read set was `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 725,
935 and 936. Only the Problem 935 material supplies evidence for this grade.
The reviewer records a separate fresh context, the same three subjects
and review rules, and no reports, proofs, advocacy or outside material.
I found no indication of excluded input or reliance on another verdict.

## Checks

All declarations are in `Erdos935.erdos_935.parts`. In each,
`Finset.Icc n (n + ℓ)` includes both endpoints. The full product
$M=\prod_{j=0}^{\ell}(n+j)$ enters `Erdos367.B 2` (lines 20–21).
For $n\ge1$ its prime factorization has finite support, and filtering
by $2\le v_p(M)$ keeps the entire power $p^{v_p(M)}$. Every powerful
divisor of $M$ omits the other primes and divides this product, which
is itself powerful. This proves that the result pages' largest powerful
divisor is precisely $D=Q_2(M)$.

For example $8\cdot9\cdot10=2^4\cdot3^2\cdot5$ gives $D=144$.
Taking powerful parts separately gives $72$, and dropping the upper
endpoint would also give $72$. The report's example at $24$ separately
tests retention of an odd exponent above two. Its general argument
settles both issues for all positive products.

1. **`i`, lines 26–27.** Every real $\varepsilon>0$ and natural
   $\ell\ge1$ precede the eventual quantifier. The threshold may depend
   on both. The numerator is cast to the reals and the real power
   $n^{2+\varepsilon}$ is the strict upper bound. This is the required
   all-indices tail bound, with no uniformity in $\ell$.
2. **`ii`, lines 30–31.** For each $\ell\ge2$ and real $C$, negating
   eventual failure gives, for every $N$, an $n\ge\max(N,1)$ with
   $D>Cn^2$. Dividing by the positive $n^2$ shows that every positive
   tail of $D/n^2$ is unbounded above. Conversely, failure for a single
   $C$ bounds a tail and forces the extended-real limsup to be finite
   since the ratios are nonnegative. This proves equivalence with infinite
   limsup. A sequence equal to $n$ at even indices and zero at odd indices
   illustrates why the condition would fall short of a limit of $+\infty$.
   The report claims only the limsup.
3. **`iii`, lines 34–36.** For each $\ell\ge2$ the quotient is real,
   the denominator is $n^{\ell+1}$, and convergence to the neighborhoods
   of zero requires every sufficiently late ratio to have absolute value
   below each positive tolerance. The report's cross-check also works at
   $\ell=2$, since part i with $\varepsilon=1/2$ would bound the ratio
   by $n^{3/2-\ell}\le n^{-1/2}$. Part iii is independently present.

The integer ranges for $\ell$ agree with the stated lower bounds.
Natural and integer indices share the entire positive tail. Hence no
convention at zero can supply witnesses arbitrarily far out or affect either
eventual conclusion.

## Basis and limits

The report meets the statement review requirements. It tests plausible
wrong choices of product, exponent and filter, and justifies each limit
in the units the problem uses. The comparison uses standard factorization,
real arithmetic and filter semantics. No claim about Problem 367 is needed.
There is no computational certificate or other premise to verify. I did
not examine source papers, solution files, imported modules, build inputs,
proof terms or replay evidence. This grade concerns the supplied statements
only and confers no tier.
