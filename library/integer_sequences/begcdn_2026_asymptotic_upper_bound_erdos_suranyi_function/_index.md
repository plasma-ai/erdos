---
name: integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function
desc: |
  An anonymous Lean development claims that a budget of $(2+o(1))n$
  suffices in Problem 708, uniformly in the maximum input and the shift.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function

[[integer_sequences/_index|..]]

[[integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/main|main]]: States that for every positive epsilon a single integer budget at most
(2 + epsilon)n works for every input of size n once n is large enough.

***

*An asymptotic upper bound for the Erdős–Surányi function*,
[begcdn/erdos-708](https://github.com/begcdn/erdos-708/tree/bb2a4ae9851a5fb7dca7388cc872395f7dbbe42f),
29 November 2026. The README names the posting account begcdn and credits
OpenAI Codex with assistance. It describes the written proof as anonymous.

**The argument.** The
[[integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/main|Lean theorem]]
uses a fractional cover with a constraint for each prime. For a weighted
sum of prime valuations, the proof compares excess above two on the inputs
with excess above one in the interval. Separate estimates apply according
to the ratio of the maximum input to the number of inputs.

**License.** The repository tree and README showed no license on
2026-12-20. No file of this source is held.

**Read status.** Claims checked in `PrizeStatement.lean`. The README,
`ProofGuide.md` and the end of `AsymptoticCover.lean` were read for the
argument. The development was not built or replayed here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]] asks for this
  asymptotic estimate and a stronger uniform bound.
