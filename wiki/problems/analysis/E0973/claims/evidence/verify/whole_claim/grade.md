---
name: problems/analysis/E0973/claims/evidence/verify/whole_claim/grade
title: "Problem 973 — Grade of the exterior power sum review"
desc: |
  Grade for Problem 973. The review covers the printed question without the
  sharper residual bound.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 973 — Grade of the exterior power sum review

***

**PASS.** I sustain **refutation-failed** for the full mathematical claim in
`973/subject.md`, frozen 2026-12-22 at 00:54:37 UTC. This includes the negative
answer to the printed question and both limits for the infimum.

## Scope and independence

I graded `973/report.md` on 2026-12-22 at 00:58 UTC as an independent
mathematical grader (GPT-6). I had a fresh, isolated context and no role in
authorship, review or prior work relying on the claim. The permitted and
actual read set was `verification.md`, `subject.md` and `report.md` in each
of `973/` and `906/`, relative to the supplied pair. The other problem
supplies no premise or evidence for this grade.

The independent reviewer (GPT-6) records a separate fresh context, the
unchanged subject, the permitted reading and no excluded exposure. The
identified lines match the statement, scope and proof. The report preserves
all quantifiers, addresses all ten checklist items, rederives the three
critical steps and tests ways the argument could fail. Its analytic checks
need no computational reproduction.

## Mathematical findings

- Failure allows equality for arbitrarily large orders at one fixed
  $\lambda>0$. Formal division at zero needs only $F(0)=1$. The coefficient
  of degree $n$ in $F'+p_1F$ is $p_1a_n$ and involves $-p_{n+1}$ on the
  power sum side. The reviewer's truncated exponential tests this endpoint
  sharply. Scaling by a largest-modulus root puts all roots in the closed
  unit disk and one at $1$. The residual is $-u^{n+1}t^n/n!$, so the
  shorter range really can vanish.
- The coefficient bound costs at most $n(n+1)M e^{-3\lambda n/4}/2$.
  Each root is at least $r-1$ from a maximizer on the radius-$r$ circle.
  The stated $\delta$ therefore gives $|F|\ge M e^{-\lambda n/4}$ on
  the moving disk. Compactness supplies a fixed smaller disk along a
  subsequence. The resulting error in $G_n+p_1/n$ is at most
  $(n+1)e^{-\lambda n/2}/2$ there.
- Subtracting at two points cancels the unrestricted first sum. The
  locally uniform limit is constant on that disk, hence throughout the
  connected exterior, and the exterior bound forces zero. On $|t|=2$
  uniform convergence preserves the integral $2\pi i$, since each of the
  $n$ poles counted with multiplicity contributes $2\pi i/n$. Even roots
  approaching zero or lying on the unit circle cannot evade this check.
- Taking $\lambda=\log C$ rules out every proposed $C>1$. Under either
  convention the infimum $m_n$ satisfies $e^{-\lambda n}\le m_n\le n$
  eventually. Taking roots and then letting $\lambda$ decrease to zero
  proves both limits without assuming attainment.

## Limits

No local claim, ledger row or bound from either cited paper is needed.
The review correctly leaves source attribution and the sharper estimate
unchecked. This grade covers the supplied snapshot alone. No repository
revision or underlying page was supplied, so identity with a separate
copy, durable repository filing and a native tier are outside this grade.
