---
name: problems/primes/E1212/claims/evidence/verify/whole_claim
desc: |
  Written review of Li's theorem on paths through visible lattice points.
created: 2026-12-22T05:06:36Z
updated: 2026-12-22T05:33:45Z
---

# problems/primes/E1212/claims/evidence/verify/whole_claim

[[problems/primes/E1212/claims/evidence/verify/_index|..]]

[[problems/primes/E1212/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1212. The assessment covers Theorem 1.1 and its
application to the question.

[[problems/primes/E1212/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1212. The assessment covers Theorem 1.1 and its
application to the question.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) identifies
the material frozen as `subject.md` on 22 December 2026 at 04:56:46 UTC.
The contract `verification.md` was
[docs/verification.md](../../../../../../../../docs/verification.md).
Both readers had the frozen page extracts and `li.tex.txt`, the
selected ranges of the manuscript source listed in the subject
record. The grader also had the [report](report.md). Each worked
in a fresh context with no reported excluded exposure.

The independent mathematical reviewer (GPT-6) examined the argument
at 05:01:12 UTC and returned **refutation-failed** for Theorem 1.1
and its application. The separate mathematical grader (GPT-6)
gave a [grade](grade.md) of **PASS** at 05:04:31 UTC that day.

## Scope and qualifications

The theorem gives a simple ray with $x_t/y_t\to\alpha$ for almost
every $\alpha\in(4/3,5/3)$. The starting scale can depend on
$\alpha$. The interval has positive measure, and every such ray
escapes every finite set. The proof gives no universal direction
claim, monotonicity or bound on straight runs. The readers also
checked the component consequence in Corollary 7.1.

- The prime number theorem, Mertens' product theorem and the
  uniform Jacobsthal bound in §2 are supplied at statement depth.
  The report derives the other prime estimates, checks the
  specialization to arbitrary block primes and proves the needed
  measure, crossing and tree arguments. It does not authenticate
  the cited articles or their proofs.
- In §3, (7) requires $h>0$. The report exhibits failure for $h=-1$.
  Only primes and products of two primes are substituted.
  A counted integer can equal $N/2$. The report gives an example
  with $N=2pq$. The needed comparison is $t\ge N/2>2z$.
- The rank of the interpolation matrix may drop. Using a row basis
  and adjoining one column to a nonsingular minor still gives a
  nonzero vector. The exceptional intervals cover the leading forms
  of every candidate at each scale. Crossings may depend on the
  direction and need not be monotone.
- No computational input or native claim enters the proof. The
  historical prime route, other manuscript versions, formal proof
  and authorship or priority questions are outside the assessment.

## Filing

Plasma AI compared the supplied TeX excerpts byte for byte with
the ten source ranges listed in the subject record. The full source,
PDF, README and license matched the same public revision in two
local copies. The PDF page numbers and the author's AI disclosure
were checked separately from the review.

The subject record drops the local revision and handling instructions.
It preserves the three page extracts, the manuscript source URL and
the four concluding sentences on external premises. It restates the
scope and the introduction to those premises and gives exact ranges
and PDF page locators in place of attaching the TeX.

Filing added metadata and a separator below each title, rewrapped
one long line in each record and set the four report displays in
double-dollar delimiters with surrounding blank lines and no
indentation. All wording, equations and verdicts are unchanged.
