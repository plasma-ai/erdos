---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_32_log_bound
title: Leung's Lean disproof of the logarithmic bound for prime complements
desc: |
  Leung formalizes Radomskii's claim that no additive complement of the
  primes has counting function $O(\log N)$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Mira Leung, *Disproof of the O(log N) Additive Complement Bound
for Primes (Erdos Problem 32 Variant)*, in
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]].
The
[package](https://github.com/miraleung/formal-conjectures-proofs/tree/bddfca8a6dc44a2b75f85d2d911dd6216cab6ba2/erdos-32-log-bound)
is dated 8 December 2026 and recorded in
[Palomar, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000062&version=1)
on 9 December. Its `formalization.yaml` credits Gemini assistance and gives
the license as Apache-2.0, read on 2026-12-20.

**Statement.** In `Solution.lean`, `Erdos32.erdos_32.variants.log_bound`
states that no $A\subseteq\mathbb N$ satisfies both
$\lvert A\cap[1,N]\rvert=O(\log N)$ as $N\to\infty$ and the condition that
each sufficiently large $n$ equals $p+a$ for a prime $p$ and $a\in A$.
`Erdos32LogBound/Defs.lean` defines the latter condition. The theorem
has no hypotheses.

**Proof pointer.** `Solution.lean` invokes
`erdos_32.variants.log_bound_disproof` in `Erdos32LogBound/Proof.lean`,
lines 5913–6241. Following
[Radomskii](https://arxiv.org/abs/2610.14127), the proof assumes a logarithmic
bound, chooses a long gap in $A$ and sieves the possible differences $n-a$ by
small primes. It applies `large_shift_lemma` to the remaining differences to
obtain an $n$ in the gap with no representation.

**Read status.** Claims checked on 2026-12-20. The definitions and theorem
were read in the package with the setup and closing steps of the proof. The
proof was not checked in full, built or replayed.

**Bears on.**

- [[../wiki/problems/additive_bases/E0032/_index|Problem 32]], the negative
  answer to the second question. The theorem does not state the quantitative
  lower bound of Radomskii's preprint.
