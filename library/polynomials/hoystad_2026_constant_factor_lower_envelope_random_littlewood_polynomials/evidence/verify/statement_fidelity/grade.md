---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/statement_fidelity/grade
title: "Problem 524 — Grade of the polynomial envelope review"
desc: |
  Grade for Problem 524. The checks cover the two envelopes and the
  deterministic positive constant. They omit the separate Gaussian estimate.
created: 2026-12-22T02:55:37Z
updated: 2026-12-22T02:55:37Z
---

# Problem 524 — Grade of the polynomial envelope review

***

**PASS.** I accept the report's **refutation-failed** verdict for the claim
and Theorem 1.1. The nine targets answer the full problem under its stated
almost-sure envelope interpretation. The separate Gaussian estimate in
Theorem 1.2 has no registered target here.

## Record and independence

I graded the adjoining `report.md` on 2026-12-22 at 02:45 UTC as an
independent mathematical grader (GPT-6) in a fresh, isolated context.
I was neither the author nor the statement reviewer (GPT-6). The reviewer
records an unchanged extract, separation from authorship and no excluded
exposure. The disclosed parallel reading for Problem 593 supplies no
premise, verdict or direction of attack in this report. I find no
independence defect.

For this problem my allowed and actual reading was `verification.md`,
`subject.md`, the complete `Challenge.lean` and `report.md`. The same four
inputs for Problems 52 and 66 were the only other material in the grading
assignment. Neither supplies evidence here. I received no author discussion
or outside assessment of this subject.

The extract frozen 2026-12-22 at 02:38:51 UTC identifies the following
subject.

- `wiki/problems/polynomials/E0524/_index.md`, lines 27–45, including
  the Formulation, and `wiki/problems/polynomials/E0524/claims/2026_12_08_hoystad.md`,
  lines 33–44.
- In `library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/`,
  `theorem_1_1.md`, lines 19–40, and `theorem_1_2.md`, lines 19–31.
- Registry `PALOMAR-2026-12-09-000027-v1`, archive member `Challenge.lean`,
  the sign definitions in `Erdos.Problem1144` and the definitions and
  nine targets in `Erdos.Problem524`.

## Checks on the verdict

**Polynomial and domain.** The digit recursion doubles the fractional
remainder and subtracts one on the upper half, including equality. Its
Boolean value is true on the lower half. The term at index $j$ in the
finite range uses coordinate $j$ with power $j+1$. For $t=1/4$, the
terminating digits start $0,1,0$, giving $P_2(x)=x-x^2$. The maximum of
its absolute value is two at $-1$, whereas on $[0,1]$ it would be $1/4$.
This tests the sign, indexing, absolute value and negative endpoint
together. Continuity on the real compact interval justifies the supremum
for all $n$. For $n\ge1$ the linear term prevents an identically zero
polynomial. Binary prefixes have the stated uniform lengths, and the
measure is Lebesgue measure restricted to $(0,1)$.

**Scales and filters.** With $s_n=(\log\log n)^{1/3}$ and
$a_*=(3\pi^2/4)^{1/3}$, the two scales are $U_n=\sqrt{2n\log\log n}$
and $\psi_n=\sqrt n\exp(-a_*s_n)$. They are positive from $n=3$ on.
The natural tail discards the earlier inputs. I checked the report's
concern about real extrema. Empty or unbounded sets of eventual bounds
on the relevant side would give the default zero, excluded by the stated
one, positive lower bound or negative logarithmic limit. The raw
frequency bounds also control the lower limit directly.

**All nine targets.** The following comparisons use
$R_n=M_n/\psi_n$ and $Q_n=\log(M_n/\sqrt n)/s_n$.

- `erdos524_upperEnvelope` gives $\limsup M_n/U_n=1$ almost everywhere.
- `erdos524_theta1_bounds` makes $R_n\ge c$ eventual and $R_n\le C$
  recurrent. `erdos524_theta1_liminf` places $\liminf R_n$ in $[c,C]$.
  `erdos524_theta1` joins that interval conclusion to the upper envelope.
  All three choose $0<c\le C$ before the sample. Interval containment
  alone leaves room for different lower limits across samples.
- `erdos524_theta1_exact_liminf` fixes one real $K>0$ before the
  almost-everywhere quantifier. `erdos524_exactConstant` gives this same
  form of equality together with the upper envelope. It covers the
  entire claim without evaluating $K$.
- `erdos524_lowerEnvelope_bounds` gives the eventual lower threshold for
  every $a>a_*$ and the recurrent upper threshold for every $0<a<a_*$
  on one full-measure set. There is no endpoint assertion.
  `erdos524_lowerEnvelope` gives $\liminf Q_n=-a_*$, and `erdos524`
  adds the upper envelope. The report's squares example correctly
  separates these two numerical limits from a positive $\liminf R_n$.
  It makes no claim to realize the example by polynomials.

**Simultaneity and sufficiency.** I checked the report's intersection
argument independently by taking $c=K/2$ and $C=2K$ on the set in
`erdos524_exactConstant`. The strict slack gives the required eventual
and infinitely frequent inequalities even if $R_n$ never takes the value
$K$. Since $Q_n=-a_*+\log R_n/s_n$, the two bounds give exactly the
claimed logarithmic lower limit there. The ratio of the raw threshold to
$\psi_n$ is $\exp((a_*-a)s_n)$. Its two regimes give both threshold
clauses for each such sample. This avoids an uncountable intersection
and requires no cutoff uniform in $a$ or the sample.

**Separate result.** No target addresses independent standard normals,
a supremum over $s\ge0$, or its log probability at $e^{-L}$. Neither
the two-sided $K L^2$ error for $n\ge C_0L^6e^{4L}$ nor the separate
upper estimate for $n\ge e^{4L}$ is covered. The report preserves this
boundary.

## Scope

The report supplies the relevant checks and a substantive attempted
refutation. The comparison uses ordinary real, measure and filter
semantics. No research theorem or computation serves as a premise. I
graded only statements with placeholder bodies. I did not inspect proofs,
imports, build inputs or replay evidence. This grade assigns no tier.
