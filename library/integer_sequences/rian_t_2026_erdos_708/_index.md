---
name: integer_sequences/rian_t_2026_erdos_708
desc: |
  Rian-T claims a uniform bound of two selections per input for the
  Erdős–Surányi product problem, using a signed divisor sum and matching.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/rian_t_2026_erdos_708

[[integer_sequences/_index|..]]

[[integer_sequences/rian_t_2026_erdos_708/erdos708_int|erdos708_int]]: States that twice the input size suffices for arbitrary integer shifts
even when one is allowed among the inputs.

***

*Erdős 708*,
[Rian-T/erdos-708](https://github.com/Rian-T/erdos-708/tree/d14b226db70f2bdb6c8d6d23ed21eea59cb3c69f),
12 December 2026, with the manuscript *A 2n bound for the Erdős–Surányi
interval product problem*. The manuscript has no byline. The README says
the account holder directed the work and has not personally verified the
mathematics. `formal/SOURCES.md` credits Claude, Gemini and OpenAI Codex,
including GPT Astra 6.2 and 6.3 and GPT-6.

**The argument.** The
[[integer_sequences/rian_t_2026_erdos_708/erdos708_int|signed interval bound]]
uses two extra terms in a weighted comparison to control rounding.
The README reports that `restore.py` reconstructs nine modules adapted
from the development of
[[integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/main|begcdn]].
The source notes distinguish this reuse from assuming that asymptotic
theorem.

**License.** The tree and README showed no license for the development on
2026-12-20. `formal/SOURCES.md` identifies the formal-conjectures material
as Apache 2.0. No file of this source is held.

**Read status.** Claims checked in `formal/Erdos708.lean` and the
manuscript, p. 1. The proof outline and entry points were read. No
modules were reconstructed, built or replayed here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], both upper
  bounds in the modified Statement.
