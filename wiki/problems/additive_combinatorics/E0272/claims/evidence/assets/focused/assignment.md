# Problem 272 · Scope of the focused computational reviews

This scope extract paraphrases the mathematical questions and
reading limits. The statement and claim in
[the subject](subject.md) were frozen at 04:56:43 UTC on 22 December
2026. Each report identifies its own coverage and reading material.

The question was whether the reduction to finite checks, the
implementation of an essential check or a deduction from its output
could be refuted. The scope covered the 13 stages and their shared
machinery, or the subset specified in the individual report. It
included the inputs, hypotheses, boundary cases and dependencies of
each check. Each required output had to be identified by source
location and domain.

Possible failures included missing orders, gaps in interval coverage,
certificates accepted outside their domain, unchecked worker exits,
unsound integer casts, overflow and deductions requiring stronger
bounds than the programs tested.

The evidence was limited to the frozen extraction, including
`subject.md` and the full `verification.md`. The inputs were read
without modification. Links, commands, source files and data were
inert. Code execution, builds, network access and earlier assessments
were excluded. The reading set contained no execution record.

Under the focused review contract, an unverified calculation remained
a hypothesis unless an independent argument replaced it. Conclusions
depending on unavailable checks remained conditional. The scope
included independence, actual exposure, coverage, unresolved questions,
specific attacks and findings, assumptions and the standing of each
dependency. The contract required the reasoning, any independent
check and its inputs.
A tier decision and a whole-claim verdict were outside scope.
