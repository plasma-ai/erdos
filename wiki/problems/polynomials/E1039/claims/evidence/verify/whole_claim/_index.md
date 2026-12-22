---
name: problems/polynomials/E1039/claims/evidence/verify/whole_claim
desc: |
  Written review of the sharp inradius result of Geng and Qiu.
created: 2026-12-22T04:55:01Z
updated: 2026-12-22T05:01:40Z
---

# problems/polynomials/E1039/claims/evidence/verify/whole_claim

[[problems/polynomials/E1039/claims/evidence/verify/_index|..]]

[[problems/polynomials/E1039/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1039. The assessment covers the unrestricted asymptotic
and the exact guarantee at a zero.

[[problems/polynomials/E1039/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1039. The assessment covers the unrestricted asymptotic
and the exact guarantee at a zero.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) identifies
the material frozen as `subject.md` on 22 December 2026 at 04:37:38 UTC.
The contract `verification.md` was
[docs/verification.md](../../../../../../../../docs/verification.md).
The selection `geng-qiu.pdf` supplied §§1–7, the conclusion and
references of [arXiv:2609.06461v1](https://arxiv.org/pdf/2609.06461v1).
The two readers worked in separate fresh contexts. The grader also
had the [report](report.md). Neither reported excluded exposure.

The independent mathematical reviewer (GPT-6) returned
**refutation-failed** after examining the proof from 04:47:49 to
04:51:13 UTC. A separate mathematical grader (GPT-6) gave a
[grade](grade.md) of **PASS** at 04:53:32 UTC the same day.

## Scope and qualifications

For every $n\ge1$, some zero centers an open disk of radius
$2^{1/n}-1>(\log 2)/n$ in the strict sublevel set. This guarantee is
exact for centers at zeros. With unrestricted centers both $nR_n$
and $n\rho(z^n-1)$ tend to $\pi/2$. The uniform lower bound allows
any fixed positive loss in this coefficient for all sufficiently
large degrees. No finite-degree minimizer or universal bound
$R_n\ge\pi/(2n)$ follows.

- In (2.4) maximize on the boundary one variable at a time. The
  report gives an example where a radial move decreases the product.
- The application on p. 15 uses the full strip bound (5.6) of
  Proposition 5.2 as well as the equations listed there.
- The report exhibits a vertical supremum that is never attained.
  Relative near-maximizers suffice for the second limit. For each
  $0<r<\pi/2$ choose one closed disk strictly inside the limiting
  sublevel set before varying the degree in the transfer.
- The six supplied classical analytic statements were taken as
  granted and checked against their applications. Section 2 proves
  the product bound. The review uses no native claim or computation.
- The reviewers checked historical attribution against p. 1 and
  reference [1] on p. 17 only. They did not inspect the cited works,
  forum posts, declarations or formalizations. The review establishes
  no priority claim and certifies no Lean result.

## Filing

Plasma AI matched the 14 complete pages and four selected regions
on pp. 1, 16 and 17 to the cited edition. Separately, Plasma AI
checked the original question and obstruction in [EHP58, p. 134],
the declarations on p. 16 of the preprint and the forum submission
record. These checks were outside the independent review.

The subject record omits the local revision and handling instructions.
It retains the Statement, Claim and six analytic statements verbatim,
restates the scope and exclusions and identifies the supplied paper
by edition, pages and mathematical locators. The bibliographic entry
expands the title and uses the PDF metadata spelling YuJian for
Yujian. No copy of the paper is attached.

Filing added metadata and a separator below each title, separated
display math from prose in the report and wrapped one line of the
grade. The wording, equations and verdicts are unchanged.
