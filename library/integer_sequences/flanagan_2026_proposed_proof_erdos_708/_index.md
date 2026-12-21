---
name: integer_sequences/flanagan_2026_proposed_proof_erdos_708
desc: |
  Maxwell Flanagan claims $g(n)\le2n$ for every positive n and gives
  separate arguments for a sharp second term and an eventual exact value.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/flanagan_2026_proposed_proof_erdos_708

[[integer_sequences/_index|..]]

[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708|erdos708]]: States the bound of two selections per input for every positive interval,
using four estimates for primes as an explicit Lean hypothesis.

[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708_sharp|erdos708_sharp]]: States that the difference between 2n and the least sufficient budget,
divided by the square root of n, tends to the square root of six.

[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/eventual_exact|eventual_exact]]: States that for all sufficiently large n the least sufficient budget is
2n + 1 − w, where w is least with w(w+1) at least 6n.

***

Maxwell Flanagan, [mfflanag1/erdos-708](https://github.com/mfflanag1/erdos-708),
manuscripts and Lean files. *The exact bound in Erdős problem 708*,
[revision 1](https://github.com/mfflanag1/erdos-708/tree/67c87baa52d138f4d74a90188435cb289fb00c2b),
12 December 2026, has no byline. The
[Erdős Problem a Day review](https://www.erdosproblemaday.com/day/708-two-n-for-every-n-flanagan-lean-rebuilt)
identifies Flanagan and lists Neon xHigh, Opus 5.5 and Astra 6.2 from
his submission. The two further preprints name him. Their
[Lean project](https://github.com/mfflanag1/erdos-708/tree/b89ca0eb87e87c4386e7d0cec8fff8c5a0e04f53/eventual)
credits OpenAI Codex for the argument and text and Claude (Fable) for
the formalization.

**The results.** The
[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708|uniform bound]]
uses matching, a fractional cover and estimates of Rosser and Schoenfeld.
The two preprints dated 13 December claim a
[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708_sharp|sharp second term]]
and an
[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/eventual_exact|eventual exact value]].
Their Lean project draws on Denis Paliy's interval estimates and John
Tripodo's SharpBlocks modules. It is separate from the original
formalization.

**License.** No license was found in the repository tree or README on
2026-12-20. No file of this source is held.

**Read status.** Claims checked against p. 1 of each manuscript and the
Lean statements. The proof outlines, final declarations and descriptions
of dependencies were read. No proofs or computations were verified here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], both bounds
  and finer estimates of the same extremal function.
